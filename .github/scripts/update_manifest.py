#!/usr/bin/env python3
"""发行后自动更新 gh-pages 上的 latest.json（更新清单）。

做什么：读 LingVersion.props（或 --version）得到版本号，向 GitHub 查该版本发行（v<版本>）里**实际上传了哪些安装包**，
只给「安装包已在发行页」的平台渠道登记新版本；还没上传包的渠道保持原样（不会被误提醒更新）。

用法（在仓库根执行）：
    python tools/update_manifest.py                 # 预览：只打印将要做的改动，不写文件
    python tools/update_manifest.py --apply         # 写入 latest.json 并在 gh-pages 本地提交
    python tools/update_manifest.py --apply --push  # 同上并推送（闭源项目：推送前请自己确认）

常用选项：
    --version 2.0.3          不读 LingVersion.props，指定版本（发行必须已发布，v3.0.1-rc.1 作为 Latest 发布，其他 beta.N / rc.N 必须标记为预发布，草稿会被拒绝）
    --ghpages ../CruxPlayer-gh-pages   gh-pages 工作副本（默认就是它）

安全约束：版本只升不降；下载页只写本仓库的发行页；写完会再按客户端同样的规则校验一遍。
"""
import argparse
import copy
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = "WanFengnie/CruxPlayer"

# 渠道 → 该版本发行里必须出现的安装包文件名（{v} = 版本号）。与 pack_*.ps1 / pack_*.sh 的产物命名一致。
ASSETS = {
    "windows-x64": "CruxPlayer-v{v}.zip",
    "windows-arm64": "CruxPlayer-v{v}-win-arm64.zip",
    "android": "CruxPlayer-v{v}.apk",
    "macos-arm64": "CruxPlayer-v{v}-mac-arm64.dmg",
    "linux-arm64": "CruxPlayer-v{v}-linux-arm64.tar.gz",
    "linux-x64": "CruxPlayer-v{v}-linux-x64.tar.gz",
    "ios": "CruxPlayer-v{v}.ipa",
}


def read_version(root: Path) -> str:
    text = (root / "LingVersion.props").read_text(encoding="utf-8-sig")
    m = re.search(r"<LingVersion[^>]*>\s*([^<\s]+)\s*</LingVersion>", text)
    if not m or not VERSION_RE.fullmatch(m.group(1)):
        sys.exit("无法从 LingVersion.props 解析版本号")
    return m.group(1)


VERSION_RE = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-(beta|rc)\.([1-9]|[1-3][0-9]|4[0-9]))?")


def ver_tuple(v: str):
    m = VERSION_RE.fullmatch(v)
    if not m:
        raise ValueError(f"版本号格式不对：{v}")
    major, minor, patch, stage, number = m.groups()
    return (int(major), int(minor), int(patch), {"beta": 0, "rc": 1, None: 2}[stage], int(number or 0))


def release_info(tag: str) -> dict:
    out = subprocess.run(
        ["gh", "release", "view", tag, "--repo", REPO, "--json", "assets,body,name,isDraft,isPrerelease,tagName"],
        capture_output=True, text=True, encoding="utf-8",
    )
    if out.returncode != 0:
        sys.exit(f"查不到发行 {tag}（{out.stderr.strip() or '请确认已发行且 gh 已登录'}）")
    data = json.loads(out.stdout)
    expected_prerelease = tag != "v3.0.1-rc.1" and bool(VERSION_RE.fullmatch(tag[1:]).group(4))
    if data.get("tagName") != tag or data.get("isDraft") is not False or data.get("isPrerelease") is not expected_prerelease:
        sys.exit(f"发行 {tag} 的标签或发布状态不匹配，拒绝登记")
    return data


def update_manifest(manifest: dict, version: str, present: set, title: str = "") -> list:
    # Release 标题前缀决定通知档位，未标记为普通，编辑标题可调整同一版本
    title = title.lstrip()
    level = "important-fix" if title.startswith("【重要修复】") else "major" if title.startswith("【大版本】") else None
    ver_tuple(version)
    if manifest.get("schema") != 1 or not isinstance(manifest.get("channels"), dict):
        raise ValueError("latest.json 格式不对（schema 必须为 1）")
    # 旧清单的 channels 是正式版基线，只在首次迁移时复制
    changed = []
    for group in ("channels", "stable", "preview"):
        if group not in manifest:
            manifest[group] = copy.deepcopy(manifest["channels"]) if group == "stable" else {}
            changed.append(group)
        if not isinstance(manifest[group], dict):
            raise ValueError(f"{group} 必须是平台字典")
        for name, entry in manifest[group].items():
            if not isinstance(entry, dict) or not isinstance(entry.get("version"), str):
                raise ValueError(f"{group}/{name} 格式无效")
            ver_tuple(entry["version"])
            if entry.get("url") != f"https://github.com/{REPO}/releases/tag/v{entry['version']}":
                raise ValueError(f"{group}/{name} 的发行链接无效")
    preview = bool(VERSION_RE.fullmatch(version).group(4))
    groups = ["preview"] if preview else ["stable", "channels"]
    if re.fullmatch(r"3\.0\.1-(?:beta|rc)\.[0-9]+", version):
        groups.append("channels")
    url = f"https://github.com/{REPO}/releases/tag/v{version}"
    for channel, pattern in ASSETS.items():
        if pattern.format(v=version) not in present:
            continue
        for group in groups:
            old = manifest[group].get(channel, {}).get("version")
            if old and ver_tuple(old) > ver_tuple(version):
                continue
            entry = dict(manifest[group][channel]) if old == version else {"version": version, "url": url}
            if level:
                entry["level"] = level
            else:
                entry.pop("level", None)
            if entry == manifest[group].get(channel):
                continue
            manifest[group][channel] = entry
            changed.append(f"{group}/{channel}")
            print(f"  登记 {group}/{channel} {old or '（新增）'} → {version}")
    return changed


def sync_release_json(ghp: Path, tag: str, release_data: dict, apply: bool) -> bool:
    """同步 gh-pages/release.json（仅在版本不降级且内容有变化时写入）。"""
    rel_path = ghp / "release.json"
    version = tag.lstrip("v")
    if rel_path.exists():
        try:
            old_data = json.loads(rel_path.read_text(encoding="utf-8"))
            old_tag = str(old_data.get("tag_name") or "").lstrip("v")
            if re.fullmatch(r"\d+\.\d+\.\d+", old_tag) and ver_tuple(old_tag) > ver_tuple(version):
                print(f"  跳过 release.json  当前 {old_tag} 比 {version} 新")
                return False
        except json.JSONDecodeError:
            pass

    assets_out = []
    for a in release_data.get("assets", []):
        item = {"name": a.get("name"), "size": a.get("size")}
        if a.get("digest"):
            item["digest"] = a["digest"]
        assets_out.append(item)

    new_obj = {
        "tag_name": release_data.get("tagName") or tag,
        "body": release_data.get("body") or "",
        "assets": assets_out,
    }
    new_text = json.dumps(new_obj, ensure_ascii=False, indent=2) + "\n"
    old_text = rel_path.read_text(encoding="utf-8") if rel_path.exists() else ""
    if new_text == old_text:
        print(f"  不变 release.json  已是 {tag}")
        return False

    print(f"  同步 release.json  → {tag}（{len(assets_out)} 个附件）")
    if apply:
        rel_path.write_text(new_text, encoding="utf-8", newline="\n")
    return True


def sync_index_html(ghp: Path, version: str, apply: bool) -> bool:
    """同步 gh-pages/index.html 中的静态版本号标签（softwareVersion 与 heroVerTag）。"""
    idx_path = ghp / "index.html"
    if not idx_path.exists():
        return False
    text = idx_path.read_text(encoding="utf-8")
    updated = text

    def replace_ver(pattern: str, repl_fmt: str, src: str) -> str:
        def _cb(m: re.Match) -> str:
            cur = m.group(1)
            if re.fullmatch(r"\d+\.\d+\.\d+", cur) and ver_tuple(cur) > ver_tuple(version):
                return m.group(0)
            return repl_fmt.format(v=version)
        return re.sub(pattern, _cb, src)

    updated = replace_ver(r'"softwareVersion":\s*"([0-9]+\.[0-9]+\.[0-9]+)"', '"softwareVersion": "{v}"', updated)
    m_hero = re.search(r'<span class="chip" id="heroVerTag">v([0-9]+\.[0-9]+\.[0-9]+)</span>', updated)
    if m_hero:
        cur_hero = m_hero.group(1)
        if ver_tuple(cur_hero) <= ver_tuple(version):
            updated = re.sub(
                r'(<span class="chip" id="heroVerTag">v)[0-9]+\.[0-9]+\.[0-9]+(</span>)',
                rf'\g<1>{version}\g<2>',
                updated,
            )

    if updated == text:
        print(f"  不变 index.html    静态版本已是 {version}")
        return False

    print(f"  同步 index.html    静态版本 → {version}")
    if apply:
        idx_path.write_text(updated, encoding="utf-8", newline="\n")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description="更新 gh-pages 的 latest.json")
    ap.add_argument("--version")
    ap.add_argument("--ghpages", default=None)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--push", action="store_true")
    args = ap.parse_args()

    script = Path(__file__).resolve()
    root = script.parents[2] if script.parent.name == "scripts" else script.parents[1]
    if not args.version and not (root / "LingVersion.props").is_file():
        ap.error("此工作副本没有 LingVersion.props，请传入 --version")
    version = args.version or read_version(root)
    if not VERSION_RE.fullmatch(version):
        sys.exit(f"版本号格式不对：{version}")
    tag = f"v{version}"
    ghp = Path(args.ghpages) if args.ghpages else root.parent / "CruxPlayer-gh-pages"
    manifest_path = ghp / "latest.json"
    if not manifest_path.exists():
        sys.exit(f"找不到 {manifest_path}（gh-pages 工作副本不在这里？用 --ghpages 指定）")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    release_data = release_info(tag)
    present = {a["name"] for a in release_data.get("assets", [])
               if a.get("state") == "uploaded" and (a.get("size") or 0) > 0}
    try:
        changed = update_manifest(manifest, version, present, release_data.get("name") or "")
    except ValueError as exc:
        sys.exit(str(exc))

    # 网站首页和 release.json 只展示正式发行
    preview = bool(VERSION_RE.fullmatch(version).group(4))
    release_changed = False if preview else sync_release_json(ghp, tag, release_data, args.apply)
    index_changed = False if preview else sync_index_html(ghp, version, args.apply)

    if not changed and not release_changed and not index_changed:
        print("没有需要更新的内容。")
        return 0
    if not args.apply:
        print("\n这是预览。确认无误后加 --apply 写入并在 gh-pages 本地提交。")
        return 0

    files_to_stage = []
    if changed:
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        files_to_stage.append("latest.json")
    if release_changed:
        files_to_stage.append("release.json")
    if index_changed:
        files_to_stage.append("index.html")

    def git(*a):
        return subprocess.run(["git", "-C", str(ghp), *a], capture_output=True, text=True, encoding="utf-8")

    staged = git("add", "--", *files_to_stage)
    if staged.returncode != 0:
        sys.exit("暂存失败：" + staged.stderr.strip())
    detail = ", ".join(changed) if changed else ", ".join(files_to_stage)
    msg = f"chore: 更新清单 {version}（{detail}）"
    r = git("commit", "-m", msg, "--", *files_to_stage)
    if r.returncode != 0:
        sys.exit("提交失败：" + (r.stdout + r.stderr).strip())
    print(f"\n已在 gh-pages 本地提交：{msg}")
    if args.push:
        r = git("push", "origin", "gh-pages")
        if r.returncode != 0:
            sys.exit("推送失败：" + (r.stdout + r.stderr).strip())
        print("已推送 gh-pages，几十秒后线上生效。")
    else:
        print("还没推送。要上线请在 CruxPlayer-gh-pages 里执行：git push origin gh-pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())

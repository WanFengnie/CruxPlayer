<div align="center">
  <h1>枢音 · Crux Player</h1>
  <p><strong>现代美观的原生跨平台本地音乐播放器</strong></p>
  <p><code>Windows</code> · <code>macOS</code> · <code>Android</code> · <code>iOS</code> · <code>Linux</code></p>
  <p>
    如果你喜欢这个软件，欢迎点击右上角 <strong>⭐ Star</strong> 或在 <a href="https://afdian.com/a/Wanfengnie"><strong>爱发电</strong></a> 支持我持续更新
  </p>
</div>

---
## 界面预览

### 桌面端（Windows / macOS）

<details>
  <summary>展开查看更多桌面端截图</summary>

  #### 整体 UI 与背景风格

  #### 播放页外观

  #### 歌词舞台特效

  #### 玻璃材质与参数调节

</details>

### 手机端（Android / iOS）

<details>
  <summary>展开查看更多手机端截图</summary>
  #### 更多
</details>

### 平板与折叠屏


## 核心特性

### 曲库与声音
- **全格式本地解码**：FLAC、ALAC、WAV、AIFF、APE、MP3、AAC / M4A、OPUS、OGG、WMA。
- **元数据掌控**：内嵌封面与歌词优先读取，支持同目录 `.lrc` / `.ttml`，支持在软件内直接编辑标签并写回文件；仅扫描你手动指定的文件夹。
- **发烧级输出**：支持倍速、无缝播放、淡入淡出、音量均衡、均衡器，以及 **Windows 音频独占**、**Linux PulseSimple / MPRIS2** 与 **Android 14+ USB 解码器直出**。

### 视觉与交互
- **三套空间形态**：扁平、浮岛、画布（自由平铺歌单封面墙，支持滚轮缩放与拖拽排序）。
- **3.0 材质与 3D 唱片墙**：流光、流沙、纯色动态背景；全量 3.0 液态玻璃折射与物理驱动滑块；首页支持 **标准 / 展架 / 弧墙** 切换，呈现光学亚克力 CD 盒藏品感。
- **封面与藏品感**：圆角封面、黑胶唱片、像素点阵三种播放页样式；支持 **2× HiDPI 歌词图片分享卡片** 实时预览与导出。

### 歌词与舞台
- **逐字、对唱与注音**：支持逐字软波前扫光、TTML 对唱左右分列与和声并发、双语翻译对照；日文歌词无外部数据时由内置分词算法自动生成罗马音 / 平假名 / 片假名注音。
- **沉浸舞台**：多种舞台特效、自定义对齐、字号/模糊度精细调节，支持多选复制或导出分享卡片。

### 全平台适配
- **桌面端（Windows / macOS / Linux）**：独立桌面歌词、迷你播放器、系统托盘与媒体键原生集成。
- **移动端（Android / iOS）**：适配手机、平板、折叠屏及悬停形态，支持高刷新率屏幕、系统安全区自适应，以及 **2×2 / 4×2 桌面音乐小组件**。

### 开放扩展（可选）
- 本地播放与曲库管理可完全离线使用；同时支持通过标准 **HTTP REST**、本地或远程 **JS**、**MusicFree 订阅**按需接入自建曲库与个人扩展服务。

---

## 下载

> 原始发布渠道仅限 [GitHub Releases](https://github.com/WanFengnie/CruxPlayer/releases) 与 [CRUX 官网](https://cruxs.net/)。

| 平台 | 架构 | 安装包 | 系统要求 |
| :--- | :--- | :--- | :--- |
| **Windows** | x64 / ARM64 | `CruxPlayer-v*.*.*.zip` / `*-win-arm64.zip` | Windows 10 及以上 |
| **macOS** | Apple Silicon | `CruxPlayer-v*.*.*-mac-arm64.dmg` | macOS 14.0 及以上 |
| **Linux** | x64 / ARM64 | `CruxPlayer-v*.*.*-linux-*.tar.gz` | 主流桌面发行版（需 PulseAudio / PipeWire） |
| **Android** | ARM64 | `CruxPlayer-v*.*.*.apk` | Android 8.0 (API 26) 及以上 |
| **iOS** | ARM64 | `CruxPlayer-v*.*.*.ipa` | iOS 15.0 及以上（侧载安装） |

---

## 安全/首次运行提示

因个人免费项目未购买商业数字签名证书或加入苹果开发者公证计划，Windows SmartScreen、部分杀毒软件或 macOS Gatekeeper 可能将程序标记为“未知发布者”或拦截运行；程序无任何恶意代码或后台后门，可按对应平台说明放行，或自行上传查毒检测

<details>
<summary>Windows 安装与 SmartScreen 放行说明</summary>

首次运行可能出现 “Windows 已保护你的电脑”，并非病毒提示，按下面任一种方式处理即可：

1. **方式一：解除锁定（推荐，只对本程序生效，当前版本永久）**
   - 下载到 zip 后，右键 **压缩包** → **属性** → 底部若出现“此文件来自其他计算机…”，勾选 **解除锁定** → **确定**，再解压运行
   - *若已解压，可对解压目录里的 `CruxPlayer.exe` 做同样的「属性 → 解除锁定」*
2. **方式二：直接放行这一次**
   - 在提示框点 **更多信息 → 仍要运行**（下次启动仍会弹出）
3. **方式三：关闭 SmartScreen**
   - 设置 → 隐私和安全性 → Windows 安全中心 → 应用和浏览器控制 → “基于信誉的保护”设置 → 关闭“检查应用和文件”
   - > ⚠️ 这会对**所有**程序关闭微软下载检查，降低系统防护，仅在你清楚风险时使用

</details>

<details>
<summary>macOS 首次打开放行说明</summary>

项目未加入苹果开发者计划、未经苹果公证，首次打开会被系统拦截（或提示“已损坏无法打开”）：

1. **方式一：只放行本程序（推荐，当前版本永久）**
   - 终端执行：`xattr -cr /Applications/CruxPlayer.app`，之后双击即可打开
   - 或在「应用程序」里右键「枢音」→「打开」→ 再点「打开」（换新版需重做）
2. **方式二：全局关闭来源检查**
   - 终端执行：`sudo spctl --master-disable`，之后系统设置的「隐私与安全性」里会多出「任何来源」选项
   - > ⚠️ 这会对**所有**应用关闭 Gatekeeper 来源检查，降低系统安全性，仅在你清楚风险时使用；系统更新后可能自动恢复

</details>

<details>
<summary>iOS 侧载安装提示</summary>

- 本项目暂未上架 App Store，需下载 `.ipa` 后通过侧载 / 自签工具安装
- 首次打开若提示「未受信任的开发者」或需开启「开发者模式」，请在系统「设置 → 通用 → VPN 与设备管理」中信任对应证书，或在「隐私与安全性」中开启开发者模式后重启生效

</details>


## 隐私处理

- **本地数据存储**：播放配置、歌单、本地曲库索引与播放记忆均保存在当前设备本地目录或应用沙箱内；程序不包含任何遥测（Telemetry）、行为追踪或广告代码。
- **敏感凭据保护**：自定义音源 Token 等本地敏感信息，在 Windows 端使用 DPAPI 当前用户范围加密，仅限当前 Windows 用户解密；macOS / Linux / Android / iOS 端存储在各自系统应用目录或沙箱中。
- **磁盘权限边界**：仅扫描你明确选定或添加的音乐文件夹，不执行全盘遍历；Android 端拒绝存储权限外不影响扩展源功能。
- **网络通信边界**：除你主动添加的扩展音源请求、可选联网元数据补全与更新检查外，软件本身不收集、上传或中转任何个人数据，也不存在任何订单或设备绑定核验。

## 数据存储

| 平台 | 配置、歌单与播放记忆 | 本地曲库索引与缓存 |
| :--- | :--- | :--- |
| **Windows** | `%LOCALAPPDATA%\LingMusic\settings.json` | `%LOCALAPPDATA%\LingMusic\local_library.json`、`covers`、`imgcache` |
| **macOS** | `~/Library/Application Support/LingMusic/settings.json` | `~/Library/Application Support/LingMusic/`（索引与 `covers`、`imgcache`） |
| **Linux** | `~/.local/share/LingMusic/settings.json` | `~/.local/share/LingMusic/`（索引与 `covers`、`imgcache`） |
| **Android** | 应用私有数据目录（`/data/data/io.github.wanfengnie.lingmusic/`） | 位于应用私有数据目录；卸载或清除应用数据即可一并删除 |
| **iOS** | 沙箱 `Library/Application Support/LingMusic/` | 位于沙箱 `Library/Application Support/LingMusic/`；本地音乐可放进「文件」App 可见的 `Documents/Music/` |

> 音频缓存目录可在设置中自定义；卸载应用或删除对应数据目录即可清除所有本地数据。

## 常见问题

- **如何管理本地音频标签与文件？**
  侧边栏内置「歌曲标签」与「文件管理」工作台：支持全字段深度标签读写、封面更换、批量写入、文件名解析与保存重命名，并支持通过 iTunes / Deezer / LRCLIB / MusicBrainz 公开接口自动补全元数据与歌词。
- **软件收费吗？**
  **完全免费。** 本地无损播放、歌曲标签管理、文件管理、3D 唱片盒材质、音质徽章、液态玻璃歌词卡片与开放扩展等**所有功能与界面装饰均全部免费开放**。如果觉得好用，欢迎点亮 GitHub Star 或通过 [爱发电](https://afdian.com/a/Wanfengnie) 进行纯粹自愿的赞赏（不绑定任何权益）。
- **可以直接覆盖升级旧版「泠音乐 · Ling Music」吗？**
  可以。枢音沿用原应用包名与本地数据目录，直接覆盖安装即可无缝继承原有的本地曲库索引、歌单、偏好设置与播放记忆。

## 反馈

问题反馈与功能建议请提交 [Issue](https://github.com/WanFengnie/CruxPlayer/issues)。请勿在 Issue 中提交或传播侵权内容、破解脚本或绕过平台鉴权的工具。

## 开源组件与协议

- 随包分发的独立开源库（Avalonia UI、NAudio、TagLibSharp、SkiaSharp / HarfBuzzSharp、mecab-ipadic 等）按各自原许可证执行，详见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
- 涉及 LGPL 组件的自用修改、重新链接以及为调试修改所需的逆向工程，按随包第三方声明执行。

## 版权

- **枢音（Crux Player）** 程序本体及原创界面、交互设计、美术资产著作权归原作者 [WanFengnie](https://github.com/WanFengnie) 所有，未经许可严禁任何形式的商业分发、二次打包或转售牟利。
- 本软件按现状提供；使用开放扩展接入的第三方内容相关权利归各自权利人所有，由使用者自行负责。

Copyright © 2026 WanFengnie. All rights reserved.
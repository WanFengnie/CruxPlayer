<div align="center">
  <h1>枢音 · Crux Player</h1>
  <p><strong>为本地无损曲库而生的原生跨平台音乐播放器</strong></p>
  <p><code>Windows</code> · <code>macOS</code> · <code>Android</code> · <code>iOS</code></p>
  <p>
    <sub>属于 <a href="https://cruxs.net/">CRUX</a> 系列作品 · 如果喜欢，欢迎 <strong>⭐ Star</strong> 或在 <a href="https://afdian.com/a/Wanfengnie"><strong>爱发电</strong></a> 支持作者持续打磨</sub>
  </p>
</div>

---

## 为什么做「枢音」

在流媒体主导的时代，真正安静、好看、顺手的**本地无损播放器**依然稀缺。

**枢音（Crux Player）** 源自「泠音乐（Ling Music）」在 v3.0.0 归档后的全新出发：剥离掉所有复杂的在线平台包袱，只专注一件事——**把本地音乐的聆听体验、原生渲染质感与歌词舞台做到极致**。

- **纯粹本地**：核心播放、曲库管理、歌词舞台与音效管线完全免费、零广告、零遥测。
- **原生质感**：基于 Avalonia + Skia 原生硬件加速渲染，拒绝套壳 WebView 的卡顿与割裂。
- **开放扩展**：通过标准 HTTP 协议或自定义插件连接自建曲库和个人服务，安装包不附带平台音源或内容。

---

## 核心特性

### 曲库与声音
- **全格式本地解码**：FLAC、WAV、AIFF、APE、MP3、AAC / M4A、OPUS、OGG、WMA。
- **元数据掌控**：内嵌封面与歌词优先读取，支持同目录 `.lrc`，支持在软件内直接编辑标签并写回文件；仅扫描你手动指定的文件夹。
- **发烧级输出**：支持倍速、无缝播放、淡入淡出、音量均衡、均衡器，以及 **Windows 音频独占** 与 **Android 14+ USB 解码器直出**。

### 视觉与交互
- **三套空间形态**：扁平、浮岛、画布（自由平铺歌单封面墙，支持滚轮缩放与拖拽排序）。
- **材质与光影**：流光、流沙、纯色动态背景；实时毛玻璃与液态玻璃折射，支持模糊度/透明度精调与低功耗降级。
- **封面与藏品感**：圆角封面、黑胶唱片、像素点阵三种播放页样式；海报墙与 **3D 唱片展架**。

### 歌词与舞台
- **逐字与注音**：支持逐字高亮、双语翻译对照；日文歌词无外部数据时由内置分词算法自动生成罗马音 / 平假名 / 片假名注音。
- **沉浸舞台**：多种舞台特效、自定义对齐、字号/模糊度精细调节，支持多选复制歌词。

### 全平台适配
- **桌面端（Windows / macOS）**：独立桌面歌词、迷你播放器、系统托盘与媒体键原生集成。
- **移动端（Android / iOS）**：适配手机、平板、折叠屏及悬停形态，支持高刷新率屏幕与系统安全区自适应。

### 开放扩展（可选）
- 本地播放可离线使用。可通过标准 **HTTP REST**、本地或远程 **JS**、**MusicFree 订阅**或**洛雪兼容插件**接入自建曲库和个人服务。

---

## 下载

> 原始发布渠道仅限 [GitHub Releases](https://github.com/WanFengnie/CruxPlayer/releases) 与 [CRUX 官网](https://cruxs.net/)。

| 平台 | 架构 | 安装包 | 系统要求 |
| :--- | :--- | :--- | :--- |
| **Windows** | x64 / ARM64 | `CruxPlayer-v*.*.*.zip` / `*-win-arm64.zip` | Windows 10 及以上 |
| **macOS** | Apple Silicon | `CruxPlayer-v*.*.*-mac-arm64.dmg` | macOS 14.0 及以上 |
| **Android** | ARM64 | `CruxPlayer-v*.*.*.apk` | Android 8.0 (API 26) 及以上 |
| **iOS** | ARM64 | `CruxPlayer-v*.*.*.ipa` | iOS 15.0 及以上（侧载安装） |

---

## 隐私与赞助

- **隐私边界**：配置、曲库索引与缓存全部存储在本地应用目录，零遥测、零行为追踪；Windows 端敏感凭据使用 DPAPI 当前用户范围加密。仅当你主动输入爱发电订单号激活回馈装饰时，才会向核验服务发送订单号、本地设备标识与平台类型用于核对绑定上限（每端最多 2 台设备）。
- **赞助回馈**：本地播放、曲库管理和开放接口免费使用。金色音质徽章、歌词分享玻璃样式、小组件封面取色和 3D 唱片墙材质按 Crux 商品授予。已审核迁移的 Ling Music 订单可领取对应装饰。

---

## 开源组件与协议

- 随包分发的独立开源库（Avalonia UI、NAudio、TagLibSharp、SkiaSharp / HarfBuzzSharp、mecab-ipadic 等）按各自原许可证执行，详见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
- 枢音（Crux Player）程序本体及原创界面、美术资产著作权归 [WanFengnie](https://github.com/WanFengnie) 所有，未经许可严禁商业分发、二次打包或转售牟利。本软件按现状提供，使用开放扩展接入的内容由使用者自行负责。涉及 LGPL 组件的自用修改、重新链接和为调试修改所需的逆向工程，按随包第三方声明执行。

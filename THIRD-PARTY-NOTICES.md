# 第三方开源组件声明

枢音（Crux Player）发行包中随附的下列开源组件按其原许可证分发。

发行包随附本声明和 `licenses/` 目录。该目录含 SkiaSharp、HarfBuzzSharp 原生组件及 .NET 运行时的第三方声明。各组件版权以对应版本的上游许可原文为准。

---

## 1. Avalonia UI 12.2.2

- 项目：https://github.com/AvaloniaUI/Avalonia
- 许可证：**MIT**
- 用途：跨平台 XAML UI 框架与 Skia 硬件加速渲染
- Copyright 2013-2026 © The AvaloniaUI Project

---

## 2. NAudio 3.4.0（Windows）与 2.2.1（Linux）

- 项目：https://github.com/naudio/NAudio
- 许可证：**MIT**
- 用途：Windows 桌面端高质量音频解码、流媒体与实时频域分析
- Copyright © Mark Heath

---

## 3. TagLibSharp 2.3.0（TagLib#）

- 项目：https://github.com/mono/taglib-sharp
- 许可证：**GNU Lesser General Public License v2.1（LGPL-2.1）**
- 用途：读取本地音频标签、内嵌封面与内嵌歌词
- 全文：[licenses/LGPL-2.1.txt](licenses/LGPL-2.1.txt)

Copyright © 2006-2007 Brian Nickel；2009-2020 Other contributors.

对应上游版本：https://github.com/mono/taglib-sharp/tree/TaglibSharp-2.3.0.0  
NuGet：https://www.nuget.org/packages/TagLibSharp/2.3.0

### 按 LGPL-2.1 第 6 条说明

本程序使用未修改的 TagLibSharp 2.3.0。完整 LGPL-2.1 文本见 [licenses/LGPL-2.1.txt](licenses/LGPL-2.1.txt)。

使用 NativeAOT 的正式发行将 TagLibSharp 编入程序。发行压缩包内的 `relink/` 目录随附该版本的库源码、供重新链接的应用输入和操作说明。接收者可以为自用修改程序，按随包说明使用接口兼容的修改版库重新链接，并可进行调试此类修改所需的逆向工程。

---

## 4. 其他随包分发的组件

以下组件由 Avalonia 与 .NET 运行时间接引入，随发行包一同分发（除注明者外均为 **MIT**）：

- **SkiaSharp 3.119.4 / HarfBuzzSharp 8.3.1.3** —— 2D 图形光栅化与文字排版引擎（`libSkiaSharp.dll` / `libHarfBuzzSharp.dll`，Android 侧为同名 `.so`），https://github.com/mono/SkiaSharp
  - 许可证：**MIT** —— Copyright © 2015-2016 Xamarin, Inc.；2017-2018 Microsoft Corporation
  - 这两个库内另外静态链接了 23 项第三方代码（ANGLE、HarfBuzz、skia、etc1、gif、libpng、DNG SDK、expat、freetype、ICU、imgui、jsoncpp、libjpeg-turbo、libwebp、libmicrohttpd、piex、sdl、sfntly、SPIR-V Headers、SPIR-V Tools、zlib），其版权声明与许可原文见
    [licenses/SkiaSharp-HarfBuzzSharp-THIRD-PARTY-NOTICES.txt](licenses/SkiaSharp-HarfBuzzSharp-THIRD-PARTY-NOTICES.txt)
    —— 2,716 行 / 139,775 B，由 `SkiaSharp.NativeAssets.*` 与 `HarfBuzzSharp.NativeAssets.*` 包原样附带，四个 native 包内该文件字节完全相同
- **ANGLE**（`av_libglesv2.dll`，随 `Avalonia.Angle.Windows.Natives 2.1.27548.20260419` 分发）—— 把 OpenGL ES 调用转译为 Direct3D 的图形后端，**BSD-3-Clause** —— Copyright 2018 The ANGLE Project Authors，全文 [licenses/ANGLE-BSD-3.txt](licenses/ANGLE-BSD-3.txt)
- **Tmds.DBus.Protocol** —— D-Bus 协议实现（Tom Deseyn），https://github.com/tmds/Tmds.DBus
- **MicroCom.Runtime** —— COM 互操作运行时（Copyright © 2021 Nikita Tsukanov），https://github.com/AvaloniaUI/Avalonia
- **.NET 运行时与 CsWinRT 投影**（Microsoft）—— 自包含发行包含 .NET 运行时组件，按目标平台和发布模式以内嵌代码或独立文件提供。Windows 还使用 `WinRT.Runtime` 和 Windows SDK 投影
  - .NET 运行时自身引入的第三方库声明（ASP.NET / Slicing-by-8 等）见 [licenses/dotnet-runtime-THIRD-PARTY-NOTICES.txt](licenses/dotnet-runtime-THIRD-PARTY-NOTICES.txt)，随 `System.Security.Cryptography.ProtectedData 10.0.16` 包原样附带

### 第三方音源插件运行时

- **AngleSharp 1.11.2** —— 解析插件访问的 HTML 文档，**MIT**，Copyright (c) 2013 - 2026 AngleSharp，[许可全文](licenses/AngleSharp-MIT.txt)，https://github.com/AngleSharp/AngleSharp
- **Jint 4.18.2** —— 执行 JavaScript 音源插件，**BSD-2-Clause**，Copyright (c) 2013, Sebastien Ros，[许可全文](licenses/Jint-BSD-2.txt)，https://github.com/sebastienros/jint
- **Acornima 1.9.1** —— Jint 使用的 JavaScript 解析器，**BSD-3-Clause**，Copyright (c) Adam Simon，[许可全文](licenses/Acornima-BSD-3.txt)及[第三方声明](licenses/Acornima-NOTICE.txt)，https://github.com/adams85/acornima

### 内嵌字体

- **Inter 3.019** —— 随 Avalonia.Fonts.Inter 内嵌，**SIL Open Font License 1.1**，Copyright 2020 The Inter Project Authors，[许可全文](licenses/Inter-OFL.txt)，[上游版本](https://github.com/rsms/inter/tree/v3.19)

- **Noto Sans SC 2.004** —— 界面与歌词字体，**SIL Open Font License 1.1**，Copyright 2014–2021 Adobe，保留字体名称「Source」，[许可全文](licenses/NotoSansSC-OFL.txt)，[Google Fonts](https://github.com/google/fonts/tree/main/ofl/notosanssc)

## 5. mecab-ipadic 2.7.0-20070801（日语注音词典）

- 项目：https://github.com/taku910/mecab/tree/master/mecab-ipadic
- 许可证：**NAIST / ICOT 许可（允许使用、复制、修改与再分发，须附原版权声明与免责条款）**
- 用途：本地日语注音的分词与读音数据。发行包内不含原始词典文件，而是由 `tools/build_ja_dict.py` 从其 CSV 与 `matrix.def`/`char.def`/`unk.def` 提取表层形、文脈 ID、代价与读音后生成的精简衍生数据，嵌入曲库核心组件
- Copyright 2000, 2001, 2002, 2003 Nara Institute of Science and Technology. All Rights Reserved.
- 全文（含 ICOT Free Software 条款与 NO WARRANTY）：[licenses/IPADIC-NAIST.txt](licenses/IPADIC-NAIST.txt)

---

## 6. Android 发行包另含

Android 版除上述组件外，还在 APK 内捆绑下列库（各个构件以其包内附带的许可文本为准）：

- **AndroidX**（Android Open Source Project）—— **Apache License 2.0**，全文见 https://www.apache.org/licenses/LICENSE-2.0
  - 直接引用：`androidx.core`、`androidx.core.core.ktx`、`androidx.appcompat`、`androidx.media`、`androidx.window`、`androidx.window.windowjava`
  - 传递依赖：`androidx.lifecycle.*`、`androidx.fragment`、`androidx.activity` 等
- **.NET for Android 运行时**（Microsoft）—— **MIT**
- **SkiaSharp / HarfBuzzSharp native 库**（`libSkiaSharp.so`、`libHarfBuzzSharp.so`）—— 与 Windows 侧同一份第三方声明：[licenses/SkiaSharp-HarfBuzzSharp-THIRD-PARTY-NOTICES.txt](licenses/SkiaSharp-HarfBuzzSharp-THIRD-PARTY-NOTICES.txt)

---

## 7. FFmpeg 与 ffprobe（随附 FFmpeg 的 Windows 和 Linux 包）

- Copyright the FFmpeg developers，随附独立命令行工具和共享库，用于本地音频信息读取与解码
- [FFmpeg 源码](https://github.com/FFmpeg/FFmpeg/tree/945159fc5ba05803b630b64bfe62ace6d50b85ad) · [BtbN 构建脚本与依赖](https://github.com/BtbN/FFmpeg-Builds/tree/c749f2e6531ef8ff4b83c5babe7af739d5243aa6) · [二进制发行页](https://github.com/BtbN/FFmpeg-Builds/releases/tag/autobuild-2026-11-30-12-45)
- 工具目录位于 `app/ffmpeg`（Windows NativeAOT 包为 `ffmpeg`），构建版本、下载地址与 SHA-256 见该目录的 `ORIGIN.txt`，FFmpeg 许可为 LGPL v3 或更新版本，见同目录的 `LICENSE.txt` 和 [GNU GPL v3](licenses/GPL-3.0.txt)

---

## 8. LingAudio 中的 FFmpeg（Android、macOS、iOS）

- Copyright the FFmpeg developers，采用 [FFmpeg 8.1.3 原始源码](https://ffmpeg.org/releases/ffmpeg-8.1.3.tar.xz) 构建，仅启用所需的音频读取、解码与采样转换，配置为 LGPL 2.1 或更新版本
- 包内的 `LingAudio-NOTICE.txt` 记录源码地址和校验值，`LingAudio-LGPL-2.1.txt` 为许可证，`LingAudio-source/` 含接口源码、构建脚本及配置，移除各文件末尾附加的 `.txt` 可恢复原文件名

---

## 与本项目协议的关系

本文件只约束随包分发的第三方库。枢音程序本体的使用条件见 [README 中的使用协议与免责声明](README.md#使用协议与免责声明)。二者冲突时：第三方库按其原许可证执行；程序本体按项目协议执行。

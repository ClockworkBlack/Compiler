# mihsian77/wine-proton-builder

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/mihsian77/wine-proton-builder · checked monthly · followed because the research cites it 1 time

## Releases

- [**wine-11.23-auto**](https://github.com/mihsian77/wine-proton-builder/releases/tag/wine-11.23-auto) “Wine 11.23” · 30 Nov 2026 · pre-release · 3 files
  - Wine 11.23（enhanced，x86\_64） 构建信息 · 版本：wine-11.23 · 架构：PE i386 + x86\_64（WOW64），unix 库 x86\_64 · 目标环境：Winlator 类容器（glibc rootfs） · 上游提交：6a4bd25bb9（2026-11-27，Alexandre Julliard） · 构建时间：2026-11-30 08:18 UTC 上游本次更新（摘自 ANNOUNCE） · Support for ARM64 macOS. · Bundled vkd3d upgraded to version 2.2. · AVX …
- [**proton-11.0-3-auto-20261130**](https://github.com/mihsian77/wine-proton-builder/releases/tag/proton-11.0-3-auto-20261130) “Proton 11.0-3 (bionic)” · 30 Nov 2026 · pre-release · 5 files
  - Proton 11.0-3（bionic） 构建信息 · 版本：proton\_11.0-3 · 架构：x86\_64 + arm64ec（PE 侧 llvm-mingw 20250920） · 目标环境：Android bionic，SDK 28，16KB 页对齐 · 上游提交：db338ed2（GameNative/proton-wine，ref proton\_11.0-3） · 构建时间：2026-11-30T02:44:53Z 构建特性 · ✅ 用户态 ntsync（ntsync-android v0.2.0，内核 /dev/ntsync 优先、无则自动回退） · ✅ fsync / …
- [**proton-11.0-2-auto-20261126**](https://github.com/mihsian77/wine-proton-builder/releases/tag/proton-11.0-2-auto-20261126) “Proton 11.0-2 (bionic)” · 26 Nov 2026 · pre-release · 5 files
  - Proton 11.0-2（bionic） 上游来源 · 源码：GameNative/proton-wine，ref proton\_11.0-2，commit 63a4433 · Wine 基底：ValveSoftware/wine，分支 proton\_11.0 · 前缀：GameNative/bionic-prefix-files（prefixPack，含 disable 更新标记） 构建 · 目标环境：Android bionic，SDK 28，x86\_64 / arm64ec，16KB 页对齐 · 依赖环境：Termux 前缀提供 bionic 兼容库；PE 侧 llvm-mingw …
- [**wine-11.22-auto**](https://github.com/mihsian77/wine-proton-builder/releases/tag/wine-11.22-auto) “Wine 11.22” · 25 Nov 2026 · pre-release · 3 files
  - Wine 11.22（enhanced，x86\_64） 上游来源 · 源码：wine-mirror/wine，tag wine-11.22 · 上游公告：winehq.org/announce/11.22 上游本次更新（摘自 ANNOUNCE） · Locale data updated to Unicode CLDR 49. · AVX support in x86 emulation on ARM64. · Address space randomization. · Improved glyph metrics in Tahoma font. · DTD validation …
- [**wine-10.17-zh**](https://github.com/mihsian77/wine-proton-builder/releases/tag/wine-10.17-zh) “Wine 10.17 x86\_64 汉化包” · 23 Nov 2026 · 3 files
  - Wine 10.17（Winlator / x86\_64 WOW64）汉化构建。 Added · wine-10.17.whp：zstd 外层，wine-10.17-/ 与 container-pattern-10.17.tzst · wine-10.17-x86\_64.wcp：zstd 外层 tar，根目录含 profile.json 与 prefixPack.txz（xz） · wine-10.17-x86\_64\_container\_pattern.tzst：独立容器模板，供直接写入 APK assets 的版本使用 Changed · 架构标识由 amd64 改为 x86\_64，符合 …

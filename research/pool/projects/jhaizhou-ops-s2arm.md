# jhaizhou-ops/S2Arm

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/jhaizhou-ops/S2Arm · checked monthly · followed because the research cites it 4 times

## Releases

- [**harmony-test-1218**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/harmony-test-1218) “鸿蒙测试包 0bab877403（测试版，非正式）” · 18 Dec 2026 · pre-release · 1 file
  - 测试版，非正式。 只给帮忙在鸿蒙手机上测试的玩家用，不是正式发布。 这一版在上一个测试包的基础上： · 修了部分较老游戏起局报「平台地址布局失败」的问题：这类游戏要求 36 位地址空间，现在支持了； · 修了需要「游戏自带着色器编译器」的游戏在部分鸿蒙机型上出包到着色器那一步崩溃的问题（JIT 生成了这类处理器不认的指令）； · 游戏页「游戏数据」里新增「导出游戏包」：把出好的一款存成一个 .s2arm 文件，另一台鸿蒙设备用「添加 → 导入现成的游戏包」选它就能玩（存档不在里面）； · 浅色主题下启动器的文字看不清的问题修好了。 · …
- [**harmony-jit-test-1217**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/harmony-jit-test-1217) “鸿蒙 JIT 测试包（测试版，非正式）” · 17 Dec 2026 · pre-release · 1 file
  - 测试版，非正式。 只用来确认鸿蒙手机能不能使用 JIT（即时编译），不是可玩版本，不需要导入游戏，测完可以卸载。 · 文件：S2Arm-HarmonyOS-JIT-test-234af1408e-unsigned.hap（未签名，约 91 MB） · sha256：50e7649210c0ab77a99ab85c4820e5e307b9a1fb6e26929f437c3d85f63e7fd5 帮测步骤： · 用轻启安装器安装这个包。装不上的话，把报错界面原图截下来发在对应的 Issue 里。 · 装上了就打开 …
- [**v0.8.3**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.8.3) · 14 Dec 2026 · 15 files
  - S2Arm v0.8.3 热修版：修复 0.8.0–0.8.2 在 Windows 上出包时，部分游戏缺少提前编好的着色器的问题。 Hotfix: some games built on Windows with 0.8.0–0.8.2 were missing most of their precompiled shaders. 升级须知 · 用 0.8.0、0.8.1 或 0.8.2 在 Windows 上出过包的，升级后请看一下要不要更新。 那几版在 Windows …
- [**v0.8.2**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.8.2) · 13 Dec 2026 · 15 files
  - S2Arm v0.8.2 这一版主要补齐 iPhone 上直接出包 漏掉的按款数据，并修复 0.8.0 / 0.8.1 里大家报得最多的出包、推送和存档问题。 This release mainly restores the per-game data that building directly on iPhone was leaving out, and fixes the packaging, install and save problems reported most in 0.8.0 / 0.8.1. 升级须知 · 用 0.8.0 或 0.8.1 在 iPhone …
- [**v0.8.1**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.8.1) · 13 Dec 2026 · 15 files
  - S2Arm v0.8.1 iPhone 上直接出包和 Linux 电脑出包（iPhone / iPad 包、安卓包 Beta）已通过验收，本版起向所有玩家开放入口。 Building packages directly on iPhone and building packages on a Linux PC (iPhone / iPad packages, Android packages in Beta) have passed acceptance, and from this release the entry points are open to all players. 入口在哪 …
- [**v0.8.0**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.8.0) · 13 Dec 2026 · 10 files
  - S2Arm v0.8.0 这一版的两个重点：iPhone 上直接出包——在 iPhone 上就能把游戏出成包，可以中途退出接着出、切到后台照样跑；Linux 电脑出包——Linux 上可以出 iPhone / iPad 包和安卓包。同时修了一批开局即崩、读存档中止、补帧停摆和 Windows 出包路径过长的问题，即时存档更快更小，安卓 Vulkan 有一大批性能和正确性改进。0.7.4 只更新了安卓，Mac / Windows / iPhone 包与 0.7.3 是同一份，所以对苹果和 Windows 玩家，下面是 0.7.3 之后的全部改动。 \*Two highlights in this …
- [**impactor-v2.7.3-s2a9**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/impactor-v2.7.3-s2a9) “Impactor / plumesign v2.7.3-s2a9（S2Arm 打包用修改版）” · 11 Dec 2026 · pre-release · 16 files
  - S2Arm 启动器随包使用的 Impactor / plumesign 修改版，不是 S2Arm 本身的发布版本。 · 上游：claration/impactor v2.7.3（MIT 许可，作者 Samara M / claration） · 修改：九个补丁（原文附在本页）。 · 0001-anisette-v3-server.patch：默认 anisette 服务器被 Apple 以 SRP -23782 拒绝的账号，才换到备用服务器重试一次，并按数据目录记住（同 s2a1 起）。 · 0002-2fa-coherent-identity-no-loop.patch：发给 Apple …
- [**v0.7.4**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.7.4) · 8 Dec 2026 · 7 files
  - S2Arm v0.7.4 这一版只修一个安卓问题：0.7.3 里安卓的声音明显落后画面。只需更新安卓 App，已装的游戏不用重新出包。安卓仍是 Beta。 This release fixes a single Android issue: in 0.7.3, sound on Android lagged noticeably behind the picture. Just update the Android app — installed games don't need to be rebuilt. Android is still in Beta. 修复 · 安卓：声音延迟回到 …
- [**v0.7.3**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.7.3) · 8 Dec 2026 · 9 files
  - S2Arm v0.7.3 这一版的重点是安卓手机上直接出包：不用电脑，在手机上选好游戏所在的文件夹就能出包、装上就玩。安卓 App 还加了长按删游戏、按款调音量和触控布局预设；同时修了 Windows 解包随机闪退、部分骁龙（Adreno 7xx）手机编译着色器闪退、安卓长时间编译被中止，以及一批画面、手柄、更新与签名问题。安卓仍是 Beta。安卓出包技术全部来自 nx2arm 作者 zFitness（@zFitness）的贡献，特别致谢！ \*The highlight of this release is building game packages directly on your …
- [**v0.7.2**](https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.7.2) · 6 Dec 2026 · 8 files
  - S2Arm v0.7.2 这一版主要是安卓：更多游戏能起来、出包和推送更顺、启动器里的安卓入口补齐；同时修了 iPhone / iPad / Mac 上几处画面和稳定性问题。安卓仍是 Beta。 This release is mostly about Android: more games start, building and pushing packages is smoother, and the Android entries in the launcher are complete; it also fixes several picture and stability …

## Code the research quotes

The latest commit that touched each file on its branch.

- [`graphics/tools/direct/profiles/8e-raw/platform-vkjson.json` on HEAD](https://github.com/jhaizhou-ops/S2Arm/blob/HEAD/graphics/tools/direct/profiles/8e-raw/platform-vkjson.json): 21 Nov 2026 “出库×现编双翻等价门禁（#1836 PR-1）” · quoted in research/adreno-830/notes/translation-layers.md, research/adreno-830/notes/verification/translation-layers.verify.md

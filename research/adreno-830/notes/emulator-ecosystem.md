# What emulator and PC-on-Android communities know about the Adreno 830, and what of it a bare Fold 7 can use

Angle: what Dolphin, Switch emulators, Wine-based launchers (Winlator, GameNative, GameHub, DroidDeck) and other emulators have learned about the Adreno 830 (Snapdragon 8 Elite). Which of it applies to the owner's Galaxy Z Fold 7: SM-F966U1, Android 16, Qualcomm driver 512.800.39 (`0x80320027`), no fan.
Researched 3 December 2026. Every statement comes from one of three places:
- a page opened in this session;
- source code read from git in this session: Dolphin master `44f6a703` of 3 Dec 2026, and PPSSPP master `a21c3f3` of 2 Dec 2026;
- a file in this repository.

Nothing is from memory.
**No measurement from a Galaxy Z Fold 7 exists for any emulator, launcher or game in this note.** Every frame rate below names the device it came from. Most come from fan-cooled AYN handhelds, and those numbers are kept apart from what a bare Fold 7 can hold (key question 5).

## Summary

1. **Dolphin 2609b is the right minimum, and the reason is now in the source.**
   - Qualcomm's own driver ("versions in the v0.7xx.xx+ range") miscompiles Dolphin's colour shaders when a colour input is zero.
   - Dolphin 2609b (tag of 7 Nov 2026) works around it for Qualcomm drivers on Android. The gates are Vulkan driver version `0x802bc000` (512.700.0) and newer, and OpenGL driver 700 and newer.
   - The Fold 7's 512.800.39 is inside that range. So 2609 and 2609a show wrong or flickering colours in affected games, and 2609b should not [inferred from source].
   - The fix cost 0–6 % in two games on a Galaxy S26. Exclusive Ubershaders, the old workaround, cost 6–21 %.
2. **The kit names a menu that Dolphin does not have.** Dolphin has no "GPU driver manager". The setting is **Settings › Graphics Settings › GPU Driver**:
   - it is global only; a driver cannot be chosen per game;
   - it appears only with no game running;
   - an Odin 3 Portal tester saw it only with the Vulkan backend;
   - you install a zip that contains a `meta.json` with **Install driver**;
   - the tester's change saved only when they left the settings with Back.
3. **Dolphin on Android starts on OpenGL, not Vulkan.** The source says: "On Android, we prefer OpenGL over Vulkan due to OpenGL supporting more features."
   - On an AYN Odin 3 Portal Max (fan, Adreno 830), Super Mario Galaxy ran 39–51 fps on OpenGL with the stock driver and held 60 fps at 3x on Vulkan with Turnip Gen8 V39.
   - So Vulkan is the right first try, and custom drivers need it. OpenGL is still a fair A/B.
4. **NFL Street 2 needs EFB access left on.** Dolphin ships a game file for NFL Street 2 (`GN7.ini`, covering GN7E69) that sets:
   - `EFBAccessEnable = True`, "Avoids broken custom character portraits";
   - `ImmediateXFBEnable = False`, "Avoids stuck screens during FMVs".

   The kit's INI leaves both alone, which is right. Do not switch on Hacks › **Skip EFB Access from CPU** for this game.
5. **NFL Street Reborn 3.0 is built around a PC Dolphin fork.**
   - The FAQ lists Windows, Apple-silicon Macs, Steam Deck and Linux only.
   - The 27 Nov 2026 post says: "our Launcher and Dolphin fork has features that Dev Mode simply cannot support".
   - Every Android report found is of a version before 3.0, mostly on Retroid handhelds, and none is verified.
   - Whether 3.0 works in stock Dolphin for Android is unknown.
6. **On the Adreno 830, Turnip must be an A8xx/Gen8 build, and its hangs have known switches.**
   - Generic Turnip v26.0.0 R8 "couldn't start Vulkan" on an Odin 3 Portal Max. Gen8 builds began in March 2026, marked "experimental until mid-July".
   - The newest is StevenMXZ Turnip v27.0.0-R3 (23 Nov 2026), one driver for a6xx, a7xx and a8xx.
   - On an Adreno 830 phone (OnePlus PJZ110, Baldur's Gate 3, DroidDeck):
     - `TU_DEBUG=sysmem,flushall` turned `DEVICE_LOST` crashes into a stable ~35 fps outdoors;
     - `syncdraw` alone halved the frame rate, from ~30 to ~15 fps.
7. **DirectX 12 on Turnip can claim ray tracing it does not have.**
   - In DroidDeck, Hitman crashed on an OPPO Find X8 Ultra: feature level 12_2 "implies DXR 1.1", but the device's ray recursion limit is 0.
   - The fix was `VKD3D_CONFIG=nodxr` with `VKD3D_FEATURE_LEVEL=12_1`.
   - The Fold 7's own probe found no ray tracing. If GTA V Enhanced crashes at start on Turnip, this pair is the first thing to try [inferred].
8. **The community's driver choice on this GPU depends on the app.**

   | App | Driver that worked best | Device |
   |---|---|---|
   | Azahar, PS2, PSP | Stock | AYN Odin 3 Portal Max |
   | Dolphin | Stock as the default, but Turnip Gen8 V39 on Vulkan beat stock on OpenGL in one game | AYN Odin 3 Portal Max |
   | Eden (Switch) | Turnip Gen8. The stock driver crashed Hogwarts Legacy; V39 gave 29–33 fps | AYN Odin 3 Portal Max |
   | Vita3K | Try both: Turnip on the Odin 3 Portal Max, stock on a Retroid Duo | AYN Odin 3 Portal Max; Retroid Duo |
   | PC games | Mixed: "Turnip often fixes graphics bugs … newer Qualcomm packages are sometimes faster in modern DX12 games"; "some Turnip builds lose speed with DXVK newer than 2.4.1" | overclockedhq guide |

9. **For Banana Native, Eden's lessons carry over in kind, not in numbers.**
   - Eden's lead developer names memory barriers and GPU bandwidth compression as the Adreno 8xx trouble spots. Eden is working to "remove the constant dependency towards turnip bit by bit".
   - The one Eden crash workaround on record, "Asynchronous GPU Emulation OFF", is from an Adreno 840 phone (Galaxy Z Fold 8) and has no Banana Native equivalent.
10. **Fan-cooled handheld numbers overstate a bare Fold 7 once it is hot.**
    - An Odin 3 Portal Max kept 94.1 % of its best 3DMark Wild Life Extreme loop over 20 minutes, at 23–26 °C.
    - Published Fold 7 runs keep 45–67 % (median 52 %).
    - Treat handheld frame rates as a ceiling for the first minutes. After about 20 minutes of GPU-bound play, the Fold 7 may hold about half [inferred].
11. **Stay on Android 16, for custom drivers too.**
    - Dolphin's libadrenotools is pinned to `8fae8ce` (10 Sep 2024). It does not have the Android 17 linker-bypass check of libadrenotools PR 27, which is still unmerged.
    - Android 17 phones in the DroidDeck issues still load Turnip, so this is a risk, not a proven failure.
12. **Ship of Harkinian on Android is documented as OpenGL ES 3.0 only.** No driver choice applies to it. Its one setting tip ("don't raise MSAA above 1") fixes black screens and is not Adreno-specific.

## Claims

Grades: measured-fold7 (the owner's phone), measured-fold7-other (another Fold 7, named), measured-same-soc (not a Fold 7), measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.
Short source names are expanded in "Sources" at the end. "ATN" is averagetechnerds.com. "Odin 3 Portal" is the AYN Odin 3 Portal Max tested by ATN: Dragonwing Q8, Adreno 830, 16 GB, fan, stock firmware. The Dragonwing Q8 is "essentially Qualcomm's Snapdragon 8 Elite without its cellular modem" (gardinerbryant).

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| emu-eco-01 | Dolphin's driver bug table applies `BUG_BROKEN_TEV_COLOR_ZERO` to the Qualcomm driver on Android: `{API_VULKAN, OS_ANDROID, VENDOR_QUALCOMM, DRIVER_QUALCOMM, ..., BUG_BROKEN_TEV_COLOR_ZERO, 0x802bc000, -1.0, true}` and the OpenGL twin from `700.0`. | Vulkan gate 0x802bc000 = 512.700.0, no end | read-in-source-or-docs | Dolphin DriverDetails.cpp | 2026-12-03 (master) | Qualcomm binary driver on Android only; Turnip is not matched |
| emu-eco-02 | The bug: "Some Qualcomm Android drivers miscompile specialized TEV pixel shaders when color input A or B is Zero. Use the konst lookup table to provide 0 at runtime and avoid the miscompile." | started at driver 700 | read-in-source-or-docs | Dolphin DriverDetails.h | 2026-12-03 | all Qualcomm drivers on Android from 700 |
| emu-eco-03 | The PR that added it says the bug is in "Qualcomm's Adreno GPU drivers, versions in the v0.7xx.xx+ range", "regardless of video backend". Specialized mode: "the colors will always be wrong". Hybrid: wrong "only when in Specialized mode (and it can cause a flickering effect…)". Exclusive Ubershaders "never presents this issue". "Using a newer mesa turnip driver fixes the issue (obviously only on Vulkan)." Games named: New Super Mario Bros. Wii, Animal Crossing City Folk, Luigi's Mansion. | — | community-report (merged PR) | Dolphin PR #14899 | created 2026-09-30, merged 2026-10-04 | Samsung Galaxy S26 (chip not named) |
| emu-eco-04 | Cost of the fix, unlocked frame rate: Animal Crossing City Folk "Specialized: 267fps", "Exclusive Ubershaders: 251fps", "Specialized with these changes: 266fps". NSMBW: 396, 311 and 371 fps. | fix −0.4 % and −6.3 %; Exclusive −6.0 % and −21.5 % | measured-other-device | Dolphin PR #14899 | 2026-09-30 | Samsung Galaxy S26; resolution not stated |
| emu-eco-05 | The fix ("VideoCommon: Work around Adreno TEV zero input miscompilation") is in release 2609b, not in 2609 (tag 2026-09-23) or 2609a (2026-10-07). It merged to master 57 commits after the 2609 tag. | 2609b tag 2026-11-07 | read-in-source-or-docs | Dolphin git tags 2609, 2609a, 2609b | 2026-11-07 | — |
| emu-eco-06 | Development builds numbered from about 2609-57 on contain the fix. The working: Dolphin names a development build by its count of commits since the release tag; master is 336 commits past 2609, and the Dolphin wiki shows "2609-336 (current)". | ≥ 2609-57 | inferred | Dolphin git; Dolphin wiki | 2026-12-03 | — |
| emu-eco-07 | 2609b also carries "Vulkan: Fetch driverVersion" ("For use with DriverDetails.", `+  driverVersion = properties.driverVersion;`). Without it the Vulkan version gate has no version to compare against. | — | read-in-source-or-docs | Dolphin commit 003c61b7 (master 30 Sep 2026; in 2609b 6 Nov) | 2026-11-06 | — |
| emu-eco-08 | The Fold 7's driver `0x80320027` decodes as 512.800.39 (major<<22, minor<<12, patch). It is above `0x802bc000`, so on the system driver 2609b applies the TEV workaround on the Fold 7, and 2609 or 2609a show the bug in affected games. | 0x80320027 > 0x802bc000 | inferred | emu-eco-01, 05, 07; STATE.md | 2026-12-03 | Fold 7 system driver; not seen on the phone |
| emu-eco-09 | With Turnip, Dolphin classes the driver as Mesa (`VK_DRIVER_ID_MESA_TURNIP` → `VENDOR_MESA`, `DRIVER_FREEDRENO`). The table has no freedreno entries, so none of the Qualcomm workarounds apply; the Android-wide one still does. | 0 Qualcomm workarounds | read-in-source-or-docs | Dolphin VulkanContext.cpp; DriverDetails.cpp | 2026-12-03 | any Turnip build |
| emu-eco-10 | On the Qualcomm Vulkan driver Dolphin still swaps 32-bit depth for D24_S8 ("32-bit depth clears are broken in the Adreno Vulkan driver … which results in a loss of accuracy"). It also applies reversed-depth-range, slow-cached-readback, primitive-restart and Android slow image-to-buffer-copy workarounds. | 5 Qualcomm Vulkan entries | read-in-source-or-docs | Dolphin DriverDetails.cpp/.h | 2026-12-03 | Qualcomm driver |
| emu-eco-11 | A Dolphin developer tested the old workarounds on Adreno drivers "494.0, 676.0, and 800.70" and found "all of them seem to have been fixed at some point" (buffer stream, negated boolean, D32F clear, reversed depth range, slow cached readback). The PR removing them is still open. | open | community-report | Dolphin PR #14819 | updated 2026-11-03 | three Android devices, not named |
| emu-eco-12 | Dolphin's Android build puts OpenGL first: "Emplace the OpenGL backend at the beginning so it takes precedence over Vulkan. On Android, we prefer OpenGL over Vulkan due to OpenGL supporting more features." The OpenGL backend turns on framebuffer fetch from `GL_EXT_shader_framebuffer_fetch` / `GL_ARM_shader_framebuffer_fetch`. The Vulkan backend has no such flag. | default backend OpenGL | read-in-source-or-docs | Dolphin VideoBackendBase.cpp | 2026-12-03 | Android builds |
| emu-eco-13 | On Android, Dolphin flags multithreaded shader pre-compilation as broken for every vendor ("Multi-threaded shader pre-compilation sometimes crashes"). The pre-compiler then uses 1 thread instead of max(cores − 2, 1), so **Compile Shaders Before Starting** runs on one thread on the Fold 7. | 1 thread | inferred | Dolphin DriverDetails.cpp; VideoConfig.cpp | 2026-12-03 | all Android devices |
| emu-eco-14 | The **GPU Driver** item shows only when `gameId.isNullOrEmpty() && NativeLibrary.IsUninitialized() && GpuDriverHelper.supportsCustomDriverLoading()`, i.e. in global settings with no game running. Loading needs `android_get_device_api_level() >= 28` on ARM64. Dialog strings: "Default", "Install driver", "System driver: The GPU driver that is part of the OS." | global only | read-in-source-or-docs | Dolphin SettingsFragmentPresenter.kt; VulkanLoader.cpp; strings.xml | 2026-12-03 | — |
| emu-eco-15 | "Dolphin only shows its GPU Driver option once the backend is Vulkan, and on the Odin 3 it only saved the backend and driver when I left settings with Back. A force-stop lost the change." On an Odin 2, Dolphin "needed it zipped with its meta.json". | — | community-report | ATN fixes | 2026-11-30 | Odin 3 Portal; AYN Odin 2 (8 Gen 2) |
| emu-eco-16 | Dolphin 2609a on the Odin 3 Portal: Rogue Leader 55–59 fps at 3x ("short hitches while new effects load"); F-Zero GX 58–60 fps at 3x; Tatsunoko vs. Capcom and Super Mario Galaxy 60 fps at 3x; Monster Hunter Tri 19–21 fps "against its 30 cap" (at 2x and 3x, on OpenGL and Vulkan; "the cause is still being tracked down"). | 55–60 fps at 3x | measured-same-soc | ATN setup; ATN benchmarks | 2026-11-30; 2026-12-02 | fan-cooled; the pages differ on which driver (stock or Gen8 V39) produced which figure; ATN benchmarks also has an entry with Rogue Leader "60 at 3x" and F-Zero GX "59.7-60" that I could not tie to a device |
| emu-eco-17 | "Super Mario Galaxy ran at 39 to 51 on OpenGL with the stock driver and held 60 at 3x on Vulkan with Gen8 V39". Tatsunoko vs. Capcom on the stock driver ran "with blue speckles on the stage floor". Sonic Colors showed "about 29 FPS … and 100% speed at the same time". | 39–51 → 60 fps | measured-same-soc | ATN fixes; ATN setup | 2026-11-30 | Odin 3 Portal, fan |
| emu-eco-18 | Before 2609b, the Odin 3 fix for Wii colours was: "tap and hold on the game you want to fix > Edit Game Settings > Graphics Settings > Shader Compilation Mode > Exclusive Ubershaders". | — | community-report | Joey's Odin 3 guide | modified 2026-11-04 | AYN Odin 3 (8 Elite, fan) |
| emu-eco-19 | NFL Street 2's wiki page: "There are no reported problems with this title." and "This title does not need non-default settings to run properly." Its only test is on Windows ("Perfect. My NVIDIA would have probably run into VP6 Video issues."). There is no Android test. | 0 Android tests | read-in-source-or-docs | Dolphin wiki, NFL Street 2 | read 2026-12-03 (undated) | Windows PC |
| emu-eco-20 | Dolphin's `GN7.ini` for "GN7E69, GN7P69 - NFL Street 2" sets `EFBAccessEnable = True` ("Avoids broken custom character portraits.") and `ImmediateXFBEnable = False` ("Avoids stuck screens during FMVs."). | 2 settings | read-in-source-or-docs | Dolphin GN7.ini | 2026-12-03 | all platforms |
| emu-eco-21 | Dolphin's defaults: EFB access off (so "Skip EFB Access from CPU" is on), Texture Cache Fast (128 samples), GPU Texture Decoding off, Fast Depth Calculation on, V-Sync off, Backend Multithreading on, Compile Shaders Before Starting off, shader mode Synchronous ("Specialized (Default)"), internal resolution 1x. | — | read-in-source-or-docs | Dolphin GraphicsSettings.cpp | 2026-12-03 | — |
| emu-eco-22 | Dolphin's `ShaderCompilationMode` enum is Synchronous, SynchronousUberShaders, AsynchronousUberShaders, AsynchronousSkipRendering, in that order. The kit's `ShaderCompilationMode = 2` is therefore **Hybrid Ubershaders**. | 2 = Hybrid | read-in-source-or-docs | Dolphin VideoConfig.h; kit/f7kit/nfl.py | 2026-12-03 | — |
| emu-eco-23 | NFL Street Reborn needs "your own copy of NFL Street 2 for the GameCube, and it has to be the US version". Platforms: "A Windows 10 or 11 PC (64-bit), a Mac with Apple silicon (M1 or newer), or a Steam Deck. 64-bit Linux works too." Android is not listed. | no Android | vendor-statement | Reborn FAQ | undated (read 2026-12-02) | — |
| emu-eco-24 | "our Launcher and Dolphin fork has features that Dev Mode simply cannot support" (on the Xbox Dev Mode version). | — | vendor-statement | Reborn blog, Thanksgiving roster update | 2026-11-27 | — |
| emu-eco-25 | Android reports are all older than 3.0 and unverified: a video "NFL Street Reborn DOES work on Android!" ("9 months ago"; "The PS Controls are reversed for square and circle"); a Facebook group post ("works for retroid devices"); a Reddit title "NFL Street Reborn officially works on DolphiniOS". | — | unverified-lead | search snippets (YouTube, Facebook, Reddit) | about early 2026 | Retroid handhelds; iOS |
| emu-eco-26 | "NFL STREET REBORN 3.0 📅 SEPTEMBER 12TH, 2026 ℹ️ AVAILABLE ON PC/DOLPHIN EMULATOR". | 12 Sep 2026 | unverified-lead | X post snippet | 2026-09 | — |
| emu-eco-27 | Eden's driver fetcher, for the "Adreno 830 \| AYN Odin 3", lists "Qualcomm drivers repackaged from GameHub" (stable 0.2.1) and "A community Turnip build, the same one as the 740" (nightly). Path: "Open Settings, then GPU driver manager, and open the GPU driver fetcher … Recommended Driver badge". Stable "has not changed since 1 June". Eden's documentation, as quoted there: Adreno 6xx and 7xx "with Turnip drivers will always have the best compatibility". | — | community-report | heldgames Eden guide | 2026-11-16 | AYN Odin 3 |
| emu-eco-28 | Eden's lead developer: "Adreno 830 can fly around most of the games". Trouble spots: "memory barriers and GPU bandwidth compression". Goal: "remove the constant dependency towards turnip bit by bit". | — | vendor-statement (reported) | gardinerbryant | 2026-11-07 | Odin 3 Portal hands-on |
| emu-eco-29 | "Generic Turnip v26.0.0 R8 couldn't start Vulkan on the Adreno 830. Gen8 support started with V26 in March and was marked experimental until mid-July." | — | measured-same-soc | ATN setup | 2026-11-30 | Odin 3 Portal |
| emu-eco-30 | Eden, Hogwarts Legacy: on the stock driver it "crashed in its opening cutscene"; with Gen8 V39 "it got through the cutscene and the dragon attack into gameplay at 29 to 33 FPS" (ASTC decoding on the CPU, async shaders on). Eden at 2x on V39: Metroid Dread and Celeste 60 fps, Super Mario Odyssey 58 fps. | 29–33 fps | measured-same-soc | ATN fixes; ATN setup | 2026-11-30 | Odin 3 Portal, fan |
| emu-eco-31 | Eden on a Galaxy Z Fold 8 (Snapdragon 8 Elite Gen 5, Adreno 840, Android 17): "Asynchronous GPU Emulation OFF \| Stopped the observed full crashes"; "Extended Dynamic State 3 enabled \| Game failed to load / crashed"; ASTC Recompression "option absent from this Android build"; baseline "Qualcomm Adreno 842.8 (original driver)". | — | measured-other-device | Eden Issue-Reports #753 | 2026-10-26 | Galaxy Z Fold 8 (Adreno 840), not this GPU |
| emu-eco-32 | Kenji NX: "The best choice for Snapdragon 8 Elite devices". Citron Neo "has had no official download since 16 November 2026". | — | community-report | heldgames comparison | page 2026-05-29, updated after 16 Nov 2026 | — |
| emu-eco-33 | StevenMXZ releases:<br>• Turnip v27.0.0-R3 / v40, 23 Nov 2026, Vulkan 1.4.368: "Now, a6xx, a7xx, a8xx, and all patches are built into a single driver".<br>• Gen8 V39 / v27.0.0-R2, 7 Nov 2026, Vulkan 1.4.367: "patched with extra patchs unmerged for AAA games/performance, use unpatched if you have issues".<br>• Gen8 V38 / v27.0.0-R1, 19 Oct 2026, "for A8xx GPUs ( a840, a830, a829, a825, 810)".<br>• Qualcomm v891.7 (5 Oct, "extracted from Honor Firmware"), v891.11 (23 Oct, "extracted from Xiaomi sources"), v891.14 (6 Nov) and v891.17 (24 Nov).<br>• A GameHub-extracted Turnip (14 Oct) "seems to have fixes for some PC games like Uncharted / Cyberpunk / Spiderman". | newest 2026-11-24 | read-in-source-or-docs | StevenMXZ releases | read 2026-12-03 | community builds |
| emu-eco-34 | "Snapdragon 8 Elite GPU Drivers, extracted from GameHub" now lives at eden-emulator/GameHub-8Elite-Drivers. Releases: 842.8 and 842.6 (27 Oct), 800.51, 800.46 and 800.40 (13 Sep), 800.35 (27 May), 800.34 (25 May). | newest 842.8 | read-in-source-or-docs | GameHub-8Elite-Drivers | 2026-10-27 (year inferred) | — |
| emu-eco-35 | Baldur's Gate 3 `DEVICE_LOST` on Turnip:<br>• `flushall` prevents the crashes at a frame-rate cost;<br>• `syncdraw`: "FPS drops from approximately 30 to 15";<br>• `sysmem`: about 60 fps in some scenes, but still `DEVICE_LOST`;<br>• `sysmem,flushall`: stable, "approximately 35 FPS outdoors … the best usable workaround I have found";<br>• `noubwc`, `nolrz` and `nobin` don't fix it.<br>Black Myth: Wukong "runs normally" on the same phone. | 35 fps with sysmem,flushall | measured-same-soc | DroidDeck #2768 | 2026-11-17 | OnePlus PJZ110 (SM8750, "Adreno830v2"), Android 17, DroidDeck 0.7.1, DD-Turnip v0.7.0 |
| emu-eco-36 | Hitman: World of Assassination: "MaxTraceRecursionDepth 1 exceeds device limit of 0". The app sets `VKD3D_FEATURE_LEVEL=12_2` and `VKD3D_SHADER_MODEL=6_9`, and "Feature level 12_2 implies DXR 1.1, so vkd3d-proton reports ray tracing as available". Workaround: `"VKD3D_CONFIG": "nodxr", "VKD3D_FEATURE_LEVEL": "12_1"`. The log also shows "Calibrated timestamps not supported by device". | ray recursion limit 0 | measured-same-soc | DroidDeck #1293 | 2026-10-22 | OPPO Find X8 Ultra (SM8750, 16 GB), Android 17, DroidDeck 0.5.0, WN-Turnip 1.19-b |
| emu-eco-37 | Cyberpunk 2077 at 720p lowest "holds roughly 30-41 FPS", then a reproducible GPU fence hang. Android's report: "stuck due to an unsignaled fence... This potentially indicates a GPU hang". Same on WN-Turnip-1.19-b and Mesa Turnip v27.0.0-20261024-r2-A8xx. ATN says this owner "got past a Cyberpunk freeze with flushall and syncdraw" (the issue's one comment was not read). | 30–41 fps, then hang | measured-same-soc | DroidDeck #1472; ATN fixes | 2026-10-24; 2026-11-30 | Lenovo Legion Y700 Gen 4 (Adreno 830), Android 15 |
| emu-eco-38 | In GameNative, Dishonored ran 28–35 fps against Winlator's 112–130 fps, "limited by the processor" per its overlay. "GameNative's quick-menu 60 FPS limiter is on by default". "Winlator starts with vsync on". In a Cyberpunk benchmark, GameNative, "which draws through the stock driver", averaged 8.18 and then 3.33 fps, while DroidDeck on Turnip hit a GPU fault. | — | measured-same-soc | ATN fixes | 2026-11-30 | Odin 3 Portal, fan |
| emu-eco-39 | "Adreno 8xx (8 Elite / Dragonwing Q8: Odin 3): only use builds labelled a8xx or Gen8, or Qualcomm v8xx." "some Turnip builds lose speed with DXVK newer than 2.4.1. Pair them with 2.4.1 builds." "Turnip often fixes graphics bugs in Switch emulation and older PC games, while newer Qualcomm packages are sometimes faster in modern DX12 games." | DXVK 2.4.1 | community-report | overclockedhq | 2026-11-20 | handhelds generally |
| emu-eco-40 | Mesa lists TU_DEBUG options for debugging GPU hangs: `sysmem`, `gmem`, `nobin`, `forcebin`, `noubwc`, `nolrz`, `flushall`, `syncdraw`, `rast_order`. | — | read-in-source-or-docs | Mesa freedreno docs | undated (read in session) | Turnip only; the Qualcomm driver ignores them |
| emu-eco-41 | "The brand-new Adreno 8xx Turnip has a rare post-unlock race that serializing GPU submission (flushall,syncdraw) tames." The project sets these flags automatically on Adreno 8xx. | — | community-report | Azkali phosh-termux-gpu | undated | Linux desktop on Android; Adreno 8xx |
| emu-eco-42 | Release notes of an older Gen8 build, as reposted: "A830 – works (sysmem-only, GMEM hangs)"; "TU_DEBUG=sysmem,nolrz"; "Use TU_DEBUG=deck_emu if a game won't start"; "Use TU_DEBUG=nolrz if unstable". | — | unverified-lead | Telegram repost (not linked, see Sources) | undated | build a8xx-gen8-V20.2 |
| emu-eco-43 | Odin 3 Portal benchmarks:<br>• Wild Life Extreme 6,658 points (39.87 fps); Steel Nomad Light 2,485 points (18.41 fps);<br>• Wild Life Extreme stress stability 94.1 % (6,625 best, 6,232 lowest, 23–26 °C);<br>• Geekbench 2,310 single-core, 8,137 multi-core; AnTuTu v12 3,397,636. | 94.1 % stability | measured-same-soc | ATN benchmarks; ATN setup | 2026-11-26 (modified 2026-12-02) | fan, stock firmware |
| emu-eco-44 | Published Fold 7 stress runs: lowest loop 45.4–66.9 % of the best (median 52 %); 22 % "when the ambient temperatures were higher"; Sogi Wild Life Extreme 5,417 best, 2,548 lowest (47 %). | 52 % median | measured-fold7-other | repository: device-fold7-thermal-envelope.md | 2026-12 | reviewers' Fold 7 units, not the owner's phone |
| emu-eco-45 | Sustained GPU work: the Odin 3 Portal's lowest stress loop (6,232 points) is 2.4 times the Fold 7's (2,548 points), though the best loops differ by only 1.23 times (6,658 against 5,417). A frame rate a fan-cooled Odin 3 holds in a GPU-bound game can fall to about half on a hot Fold 7. | ×2.4 sustained | inferred | emu-eco-43, 44 | 2026-12-03 | GPU-bound only; CPU-bound emulation is not covered by this benchmark |
| emu-eco-46 | Dolphin's `Externals/libadrenotools` submodule is `8fae8ce` (2024-09-10, "Update linkernsbypass"), libadrenotools master HEAD. PR 27 ("hook_impl: Check linkernsbypass_load_status() before using it", head 2b227dd, 2026-11-09), the Android 17 fix, is not merged. | not merged | read-in-source-or-docs | Dolphin git; libadrenotools PR 27 | 2026-12-03 | — |
| emu-eco-47 | PPSSPP has no Adreno 8xx-specific path:<br>• Qualcomm sets `isTilingGPU = true`; Turnip is detected by "turnip" in the device name;<br>• `SUBPASS_FEEDBACK_BROKEN` is applied to all Adreno ("artifacts on triangle boundaries on Adreno");<br>• the other flags target Adreno 5xx and 6xx;<br>• Qualcomm on Android gets PerfClass SLOW ("The roughest heuristic ever"). | — | read-in-source-or-docs | PPSSPP thin3d_vulkan.cpp; VulkanContext.cpp | 2026-12-02 | — |
| emu-eco-48 | Odin 3 Portal, other emulators:<br>• PPSSPP 1.20.4 at 4x: 60 fps;<br>• ARMSX2 2.8.4 at 3x: God of War II 59.5 fps, Jak and Daxter and Crazy Taxi 60 fps (stock driver);<br>• Vita3K 0.2.1: Street Fighter X Tekken "crashed loading a fight on the stock driver and ran it at 58 to 60 on the optimized one" (2x); on a Retroid Duo "it was the reverse … the stock one ran a clean 60". Dead or Alive 5 Plus draws "untextured black shapes". ATN's setup page instead says Vita, like PS2, GameCube, Wii, Wii U and PSP, "went to their standalone apps with the stock driver";<br>• Azahar: "stock beat the optimized driver on both my Odins";<br>• ARMSX3 1.7 at 720p: Quest for Booty 38–54 fps on stock, about 49 fps on Turnip (SPU block size Mega, loop detection on). | — | measured-same-soc | ATN setup; ATN fixes | 2026-11-30 | Odin 3 Portal, fan |
| emu-eco-49 | Ship of Harkinian Android:<br>• Waterdish: "Supported (probably): Android 7.0+ (OpenGL ES 3.0+ required)", "Tested On: Android 15"; FAQ: "Delete the imgui.ini file and don't raise MSAA above 1".<br>• The linkzenic ports' page (via GlitchMod): "Android requires Android 7 or later and compatible OpenGL ES 3.0 hardware". | OpenGL ES 3.0 | read-in-source-or-docs | Waterdish README; GlitchMod | undated | — |
| emu-eco-50 | A Last of Us Remastered Android port on a RedMagic 10 Pro (8 Elite): "The default Adreno 8xx GPU is Turnip Gen8 V38. Patched". | — | community-report | gamegpu | 2026-11-06 | RedMagic 10 Pro |
| emu-eco-51 | Stale: "Turnip drivers don't yet support the Adreno 830" (April 2026). "upstream Winlator doesn't run out of the box"; Vortek was the workaround (May 2026, Oppo Find N5). Both are overturned by the Gen8 builds that matured after July (emu-eco-29, 33). | — | community-report (stale) | medium; XDA | 2026-04-20; 2026-05-28 | — |
| emu-eco-52 | "The Odin 3's Adreno 830 gets Turnip only through experimental community builds" (Sep 2026). On a Retroid Pocket 6, Dolphin and Azahar used the "System driver" and "I run both on OpenGL"; "GameHub shipped me an old Turnip 25.0.0". | — | community-report | junubgames Thor vs Odin 3; junubgames RP6 | 2026-09-27; 2026-09-24 | the RP6 is an Adreno 740 device, not this GPU |
| emu-eco-53 | Dolphin master only, not yet in a release: PR #14958 (31 Oct 2026) allows custom drivers on Mali; PR #15071 (merged 2 Dec 2026): "We originally only supported loading custom GPU drivers on Adreno devices…" now allows any vendor. PR #14835 makes Vulkan the default on desktop Linux only. | — | read-in-source-or-docs | Dolphin PRs | 2026-12-02 | no change for Adreno |
| emu-eco-54 | Watch Dogs "fails to load when using Qualcomm's stock drivers", and GTA 5 "fails to display" correctly (GameHub, 8 Elite). | — | unverified-lead | gamehelptech | 2026-10-15 | thin, unsourced guide |

## Per-emulator table

| Emulator or app | Recommended driver on the Adreno 830 | Key settings | Known Adreno 830 bugs and workarounds | Source |
|---|---|---|---|---|
| **Dolphin** (GameCube, Wii); NFL Street Reborn | System driver ("Default") first. A Turnip Gen8/A8xx zip as the A/B, which on an Odin 3 Portal beat stock + OpenGL in Super Mario Galaxy | Vulkan (OpenGL is the Android default, so set it); 2609b or newer; Hybrid Ubershaders or Specialized; 2x–3x | **TEV colour bug** on Qualcomm drivers 700+, fixed in 2609b. **D24 depth** in place of D32F on Qualcomm Vulkan (accuracy loss; not with Turnip). The driver must be chosen globally, with no game running, and saved by leaving with Back. Monster Hunter Tri stuck at 19–21 fps on an Odin 3 Portal | emu-eco-01 to 22 |
| **Eden** (Switch) | Stable 0.2.1: GameHub-extracted Qualcomm. Nightly: community Turnip. ATN on an Odin 3 Portal: Turnip Gen8 V39 | Settings › GPU driver manager › GPU driver fetcher (Recommended Driver badge); ASTC decoding on the CPU, async shaders on (Hogwarts Legacy) | Stock driver crashed Hogwarts Legacy; generic Turnip R8 did not start. On an Adreno 840: Asynchronous GPU Emulation off stopped crashes, Extended Dynamic State 3 on crashed | emu-eco-27 to 31 |
| **Kenji NX, Citron Neo** (Switch) | Not found | Citron Neo has a "Snapdragon 8 Elite/Lyb APK" variant; no official download since 16 Nov 2026 | — | emu-eco-31, 32 |
| **Banana Native** (Switch 2 recompiles; for comparison) | Its own documents (repository note): System for Ocarina from driver `0x80320000` | See research/fps/notes/ocarina-adreno830-driver-mesh.md | Eden's Adreno 8xx trouble spots (barriers, bandwidth compression) are the closest carry-over [inferred] | emu-eco-28; repository |
| **GameNative** (Windows; GTA V) | Repository source reading: "Wrapper" with "Turnip Gen8 V30". ATN: "draws through the stock driver" (conflict, see below) | Quick-menu FPS limiter is 60 and on by default; the repository's decision is 30 | Dishonored CPU-limited at 28–35 fps on an Odin 3 Portal; Cyberpunk benchmark 8.18 / 3.33 fps average | emu-eco-38; repository |
| **Winlator** | Gen8/A8xx Turnip (no 830 result with a version read) | Starts with VSync on: set the present mode to mailbox for uncapped play | Upstream did not run on an 8 Elite in May 2026 (Vortek workaround). Stale | emu-eco-38, 51 |
| **GameHub** | Its own extracted Qualcomm 800.xx/842.x packages; one GameHub-extracted Turnip "seems to have fixes for some PC games like Uncharted / Cyberpunk / Spiderman" | Per-game driver (RP6 guide: "Each game's settings → GPU driver") | Thin claims: Watch Dogs and GTA 5 break on stock | emu-eco-33, 34, 52, 54 |
| **DroidDeck** | DD-Turnip v0.7.0, WN-Turnip | Environment variables per game (`game-environment.json`) | `DEVICE_LOST`: `TU_DEBUG=sysmem,flushall` (~35 fps). Ray tracing claimed at 12_2: `VKD3D_CONFIG=nodxr`, `VKD3D_FEATURE_LEVEL=12_1`. Fence hang in Cyberpunk: flushall + syncdraw | emu-eco-35 to 37 |
| **PPSSPP** (PSP) | Stock | 4x: 60 fps on an Odin 3 Portal | No Adreno 8xx-specific code; all-Adreno subpass-feedback workaround | emu-eco-47, 48 |
| **ARMSX2 / NetherSX2** (PS2) | Stock (ARMSX2). NetherSX2-Turnip has its driver "built in" (RP6, Adreno 740) | ARMSX2 2.8.4 at 3x: 59.5–60 fps on an Odin 3 Portal | None found for the Adreno 830 | emu-eco-48, 52 |
| **DuckStation** (PS1) | Not found | — | None found | — |
| **Vita3K** | Try both. Turnip on the Odin 3 Portal, where stock crashed Street Fighter X Tekken; stock on a Retroid Duo, where Turnip corrupted the picture | 2x | Dead or Alive 5 Plus untextured on every driver tried. ATN's two pages disagree on which driver it used | emu-eco-48 |
| **ARMSX3 / aPS3e / RPCSX** (PS3) | Stock and Turnip about even (Quest for Booty 38–54 fps against ~49 fps) | 720p; SPU block size Mega, loop detection on | — | emu-eco-48 |
| **Azahar** (3DS) | Stock ("stock beat the optimized driver") | GPU Driver Manager in the main menu; saves only on Back | — | emu-eco-48 |
| **RetroArch** | — | Video driver Vulkan (OpenGL gave a black picture); N64: Angrylion RDP with the cxd4 RSP | GLideN64 and ParaLLEl-RDP black pictures on an Odin 3 Portal | ATN fixes; Joey's |
| **Ship of Harkinian** (native port) | No driver choice: OpenGL ES 3.0 | MSAA 1 | Black screen: delete `imgui.ini`, MSAA 1 | emu-eco-49 |

## What the Fold 7 can use

**Dolphin, for NFL Street Reborn (NFL Street 2, GN7E69)**
1. Install **Dolphin 2609b** or a newer build from the [Dolphin download page](https://dolphin-emu.org/download/). Development builds from about 2609-57 on also have the colour fix. Do not use 2609 or 2609a.
2. Main screen › **Settings** › **Graphics Settings** › **Video Backend**: **Vulkan**. Dolphin on Android starts on OpenGL. Keep OpenGL as the A/B.
3. Same screen › **GPU Driver**: leave **Default** (the system driver) for the first run. The item appears only on the main Settings screen, with no game running, and after you pick Vulkan. Leave the settings with **Back**: a force-stop lost the change on an Odin 3 Portal.
4. Per game: long-press NFL Street 2 › **Edit Game Settings** › **Graphics Settings**:
   - **Shader Compilation Mode**: **Hybrid Ubershaders**. The kit's `ShaderCompilationMode = 2` is this mode. "Specialized (Default)" is the alternative. Exclusive Ubershaders is no longer needed for colours on 2609b, and it cost up to 21 % on a Galaxy S26.
   - **Compile Shaders Before Starting**: the kit turns it on. On Android this runs on one thread, so a start can take longer once the shader cache has grown.
   - **Enhancements** › **Internal Resolution**: 2x first, 3x as the A/B.
   - **Hacks** › **Skip EFB Access from CPU**: **leave off**. Dolphin's own NFL Street 2 file turns EFB access on to avoid "broken custom character portraits".
   - **Hacks** › **Immediately Present XFB**: leave off (Dolphin's file: "Avoids stuck screens during FMVs").
5. Turnip A/B: Settings › Graphics Settings › GPU Driver › **Install driver**. Pick a Gen8/A8xx zip that contains a `meta.json`, for example StevenMXZ Turnip v27.0.0-R3 or Gen8 V39. Then leave with Back.
   - It applies to every game.
   - With Turnip, Dolphin drops its Qualcomm workarounds, including the lower-accuracy D24 depth.
6. Read Dolphin's **speed percentage** as well as its frame counter. On an Odin 3 Portal, Sonic Colors showed about 29 fps at 100 % speed.

**GameNative and Wine (GTA V)**
- If GTA V Enhanced, or another DirectX 12 game, closes at start on a Turnip driver, add two container environment variables, in the same place as the working `STEAMHOST_LAUNCH_PARAMS`: `VKD3D_CONFIG=nodxr` and `VKD3D_FEATURE_LEVEL=12_1`. These fixed a ray-tracing probe crash on an OPPO Find X8 Ultra.
- If a game hangs, freezes on a fence, or reports `DEVICE_LOST` on a **Turnip** driver:
  1. try `TU_DEBUG=flushall`;
  2. then `TU_DEBUG=sysmem,flushall`.

  Both cost frame rate. Avoid `syncdraw` alone: it halved Baldur's Gate 3 on an Adreno 830 phone. These variables do nothing on Qualcomm's driver.
- Pair Turnip with DXVK 2.4.1 builds ("some Turnip builds lose speed with DXVK newer than 2.4.1").
- GameNative's quick-menu limiter is 60 and on by default (Odin 3 Portal). The repository's decision is 30, so set it every time a new container is made.

**Banana Native (Ocarina)**
- Nothing here changes report 12's run A.
- If a Turnip run crashes or hangs, the community's first switches are `sysmem` and `flushall`. No source read shows how to set `TU_DEBUG` for Banana Native, or for any Android app outside Wine, without root (open question 6).

**Ship of Harkinian**: OpenGL ES only. If it opens to a black screen: delete `imgui.ini` and keep MSAA at 1.

**Heat**: use any handheld number in this note as a ceiling for the first minutes. A hot Fold 7 may hold about half in GPU-bound work (emu-eco-45). Run every test from a cool start, as STATE.md requires.

**Updates**: stay on Android 16. Dolphin's copy of libadrenotools lacks the unmerged Android 17 linker fix.

## Dolphin on the Adreno 830 (NFL Street Reborn)

### Takeaway
Dolphin 2609b is the first release that works around Qualcomm's colour miscompile, and the gate covers the Fold 7's driver. Vulkan must be chosen by hand because Android defaults to OpenGL. The driver picker is global and hidden while a game runs. NFL Street 2 itself has no reported problems, but needs EFB access on. Whether Reborn 3.0 runs on Android is unknown.

### Cited Findings
- **The bug and its gate.** The Vulkan entry for `BUG_BROKEN_TEV_COLOR_ZERO` starts at `0x802bc000`; the OpenGL entry starts at `700.0`; neither has an end — [DriverDetails.cpp](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.cpp) (master, 3 Dec 2026). The header says: "Some Qualcomm Android drivers miscompile specialized TEV pixel shaders when color input A or B is Zero" — [DriverDetails.h](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.h).
- **The PR behind it.**
  - Affected drivers are "Qualcomm's Adreno GPU drivers, versions in the v0.7xx.xx+ range"; the bug happens "regardless of video backend"; Exclusive Ubershaders "never presents this issue"; newer Turnip fixes it — [Dolphin PR #14899](https://github.com/dolphin-emu/dolphin/pull/14899) (merged 4 Oct 2026).
  - Cost on a Galaxy S26, Animal Crossing City Folk: 267 fps Specialized, 251 fps Exclusive Ubershaders, 266 fps Specialized with the fix. NSMBW: 396, 311 and 371 fps — [PR #14899](https://github.com/dolphin-emu/dolphin/pull/14899).
- **Where it shipped.** The fix and "Vulkan: Fetch driverVersion" ("For use with DriverDetails.") are in tag 2609b (7 Nov 2026), and neither is in 2609 or 2609a — [Dolphin git, compare 2609...2609b](https://github.com/dolphin-emu/dolphin/compare/2609...2609b); [commit 003c61b7](https://github.com/dolphin-emu/dolphin/commit/003c61b7). The download page lists 2609b as "Second hotfix for 2609" — [Dolphin download page](https://dolphin-emu.org/download/) (archive copy, 2 Dec 2026).
- **Old workarounds still active.** Dolphin still uses D24_S8 in place of 32-bit depth on Qualcomm Vulkan, "which results in a loss of accuracy" — [DriverDetails.h](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.h). A developer found five Qualcomm workarounds unnecessary on drivers "494.0, 676.0, and 800.70", but the removal PR is still open — [PR #14819](https://github.com/dolphin-emu/dolphin/pull/14819) (updated 3 Nov 2026).
- **Turnip.** Turnip is detected as Mesa/freedreno, and no table entry targets freedreno — [VulkanContext.cpp](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoBackends/Vulkan/VulkanContext.cpp); [DriverDetails.cpp](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.cpp).
- **Default backend.** "On Android, we prefer OpenGL over Vulkan due to OpenGL supporting more features." — [VideoBackendBase.cpp](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoBackendBase.cpp).
- **Menus.** The main menu item is "Settings", and its top level lists "Config", "Graphics Settings", and the GameCube, Wii and hotkey input screens — [menu_game_grid.xml](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/res/menu/menu_game_grid.xml); [SettingsFragmentPresenter.kt](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/ui/SettingsFragmentPresenter.kt). The per-game path is "Edit Game Settings", and the setting names are as in "What the Fold 7 can use" — [strings.xml](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/res/values/strings.xml).
- **GPU Driver item.** It shows only for global settings with no game running, on Android 9 (API 28) or newer on ARM64 — [SettingsFragmentPresenter.kt](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/ui/SettingsFragmentPresenter.kt); [VulkanLoader.cpp](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp).
- **Shader pre-compilation.** It is flagged broken on Android for every vendor, which limits it to one thread — [DriverDetails.cpp](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.cpp); [VideoConfig.cpp](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoConfig.cpp).
- **NFL Street 2.**
  - Dolphin's game file sets `EFBAccessEnable = True` ("Avoids broken custom character portraits.") and `ImmediateXFBEnable = False` ("Avoids stuck screens during FMVs.") — [GN7.ini](https://github.com/dolphin-emu/dolphin/blob/master/Data/Sys/GameSettings/GN7.ini).
  - The wiki: "There are no reported problems with this title"; it has one Windows test and no Android test — [Dolphin wiki, NFL Street 2](https://wiki.dolphin-emu.org/index.php?title=NFL_Street_2) (read 3 Dec 2026).
  - The first NFL Street game "Needs real XFB for intro videos, but the actual game plays great without it" (Windows, build 4.0-4432) — [Dolphin wiki, NFL Street](https://wiki.dolphin-emu.org/forum/NFL%20Street/embed).
- **Odin 3 Portal numbers.**
  - Dolphin 2609a at 3x: Rogue Leader 55–59 fps, F-Zero GX 58–60 fps, Super Mario Galaxy and Tatsunoko vs. Capcom 60 fps, Monster Hunter Tri 19–21 fps against its 30 fps cap — [ATN setup](https://averagetechnerds.com/ayn-odin-3-portal-emulation-setup/) (30 Nov 2026). The benchmark page says the Monster Hunter cause "is still being tracked down" — [ATN benchmarks](https://averagetechnerds.com/handheld-benchmarks/) (modified 2 Dec 2026).
  - Super Mario Galaxy: 39–51 fps on OpenGL with stock, 60 fps at 3x on Vulkan with Gen8 V39. Tatsunoko vs. Capcom on stock: "blue speckles on the stage floor". The GPU Driver item appears only on Vulkan and saves only on Back — [ATN fixes](https://averagetechnerds.com/android-handheld-setup-lessons-fixes/) (30 Nov 2026).
  - The same site's setup page puts GameCube and Wii under "Where I could leave the driver alone": they "went to their standalone apps with the stock driver" — [ATN setup](https://averagetechnerds.com/ayn-odin-3-portal-emulation-setup/). The two pages disagree on the driver behind the 60 fps Super Mario Galaxy result.
- **Older workaround.** The pre-2609b colour workaround on an AYN Odin 3 was Exclusive Ubershaders, set per game — [Joey's Odin 3 guide](https://www.joeysretrohandhelds.com/guides/ayn-odin-3-setup-guide/) (modified 4 Nov 2026).
- **On a Retroid Pocket 6** (Adreno 740), a tester ran Dolphin on the system driver and OpenGL — [junubgames RP6](https://junubgames.com/retroid-pocket-6-turnip-drivers/) (24 Sep 2026).
- **NFL Street Reborn.**
  - Its FAQ lists PC, Apple-silicon Mac, Steam Deck and Linux, and requires the US NFL Street 2 — [Reborn FAQ](https://nflstreetreborn.com/faq).
  - The team's own words: "our Launcher and Dolphin fork has features that Dev Mode simply cannot support" — [Reborn blog, 27 Nov 2026](https://www.nflstreetreborn.com/blog/thanksgiving-roster-update).
  - Android reports are pre-3.0 and come from search snippets only — [YouTube, ImRetroidGaming](https://www.youtube.com/watch?v=g1dnYtkGTp0); [Facebook group post](https://www.facebook.com/groups/1538411606995698/posts/2181046756065510); [Reddit r/NFLStreet](https://www.reddit.com/r/NFLStreet/comments/1skwgkz/nfl_street_reborn_officially_works_on_dolphinios).
  - A PC reviewer praised the "all-in-one installer" — [brandons-journal](https://brandons-journal.com/post/nfl-street-reborn).
  - The first release was covered on 5 Sep 2025 — [retrohandhelds.gg](https://retrohandhelds.gg/nfl-street-reborn-taking-it-to-the-streets).

### Inferences
- **The Fold 7 is inside the gate.** Its driver `0x80320027` (512.800.39) is above `0x802bc000` (512.700.0), and the minor field 800 is the "v0.8xx" series, above the PR's "v0.7xx.xx+". So 2609b's workaround is active on its system driver, and older Dolphin builds would show the bug in affected games. That depends on NFL Street 2 using the affected colour-input pattern, which is unknown.
- **The kit's shader mode and 2609a.** On 2609a, Hybrid Ubershaders would flicker between wrong and right colours in affected games, because the bug hits its specialized shaders. That is a second reason for the 2609b minimum.
- **Turnip's side effect in Dolphin.** With Turnip, Dolphin uses 32-bit float depth, because the Qualcomm D24 workaround is skipped. Any depth-precision artefacts on the system driver are a reason to try the Turnip A/B.
- **EFB cost.** EFB access from the CPU is a GPU readback, and Dolphin marks readback as slow on Qualcomm. Its cost in NFL Street 2 on the Fold 7 is unmeasured, but it should not be turned off, for correctness.
- **Release timing.** Dolphin's releases come at a three-month rhythm: 2512, 2603, 2606, 2609. A 2612 release in December 2026 is plausible but unannounced. If it comes, it, not 2609b, becomes the version to test.

### Gaps
- No Dolphin run of any game on a Fold 7, and no Dolphin run of NFL Street 2 on any Android device, was found.
- No source says whether Reborn 3.0's patched game works in stock Dolphin for Android, or which fork features it needs.
- Whether a per-game `[Core] GFXBackend = Vulkan` in a user game INI is honoured on Android was not checked in source.
- Dolphin's release pages for 2609a and 2609b and the 2609 progress report timed out, and the bug tracker (issue 13782) sits behind a proof-of-work wall, so neither was read. The hotfix contents come from git instead.

## Switch emulators, and what carries over to Banana Native

### Takeaway
- On the Adreno 830, Switch emulation splits by driver. Turnip Gen8 builds (since March 2026, stable since about July) are more compatible; stock or extracted Qualcomm drivers are sometimes faster.
- Eden's lead developer sees the remaining problems in memory barriers and bandwidth compression, and is working to need Turnip less.
- For Banana Native, the carry-over is diagnostic, not a setting: the same Turnip hang switches, and the same caution about driver-specific bugs. No Eden setting maps onto it.

### Cited Findings
- **heldgames Eden guide** — [heldgames Eden guide](https://heldgames.com/guides/eden-setup-guide) (16 Nov 2026):
  - the fetcher's picks for the "Adreno 830 | AYN Odin 3" are "Qualcomm drivers repackaged from GameHub" (stable 0.2.1) and "A community Turnip build, the same one as the 740" (nightly);
  - the path is "Open Settings, then GPU driver manager, and open the GPU driver fetcher";
  - stable "has not changed since 1 June".
- **Eden's lead developer**: "Adreno 830 can fly around most of the games". Problems in "memory barriers and GPU bandwidth compression". Goal: "remove the constant dependency towards turnip bit by bit" — [gardinerbryant](https://gardinerbryant.com/hands-on-with-the-ayn-odin-3-portal-all-you-need/) (7 Nov 2026).
- **ATN on the Odin 3 Portal** — [ATN setup](https://averagetechnerds.com/ayn-odin-3-portal-emulation-setup/); [ATN fixes](https://averagetechnerds.com/android-handheld-setup-lessons-fixes/) (30 Nov 2026):
  - generic Turnip v26.0.0 R8 "couldn't start Vulkan";
  - Gen8 V39 got Hogwarts Legacy to 29–33 fps where stock crashed;
  - Eden at 2x on V39: Metroid Dread and Celeste 60 fps, Super Mario Odyssey 58 fps.
- **Eden on a Galaxy Z Fold 8** (Adreno 840, Android 17) — [Eden Issue-Reports #753](https://github.com/eden-emulator/Issue-Reports/issues/753) (26 Oct 2026):
  - "Asynchronous GPU Emulation OFF" stopped full crashes;
  - Extended Dynamic State 3 on crashed the game;
  - ASTC Recompression is "absent from this Android build";
  - a Citron Neo "Snapdragon 8 Elite/Lyb APK" was also tried.
- **Other Switch emulators.** "Kenji NX … The best choice for Snapdragon 8 Elite devices". Citron Neo "has had no official download since 16 November 2026" — [heldgames comparison](https://heldgames.com/guides/eden-vs-kenji-nx-vs-citron).
- **Experimental status in September.** "The Odin 3's Adreno 830 gets Turnip only through experimental community builds" — [junubgames Thor vs Odin 3](https://junubgames.com/ayn-thor-vs-odin-3/) (27 Sep 2026).
- **Eden's own docs.** Its graphics documentation (last change 13 Nov 2026) names the SGSR filter "Optimized for Adreno devices" and mentions `VK_QCOM_filter_cubic_weights`, but gives no driver advice for the Adreno 830 — [Eden Graphics.md](https://git.eden-emu.dev/eden-emu/eden/src/branch/master/docs/user/Graphics.md).
- **Driver packages.**
  - StevenMXZ Turnip v27.0.0-R3 (23 Nov 2026) is one driver for a6xx, a7xx and a8xx. Gen8 V39 has a patched variant "unmerged for AAA games/performance, use unpatched if you have issues" — [StevenMXZ releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases).
  - GameHub-extracted Qualcomm drivers 842.6 and 842.8 (27 Oct) are the newest in [eden-emulator/GameHub-8Elite-Drivers](https://github.com/eden-emulator/GameHub-8Elite-Drivers).
- **Stale statements.** "Turnip drivers don't yet support the Adreno 830" (April 2026) — [medium](https://medium.com/@Jamesroha/the-state-of-emulation-hardware-in-2026-795e0793158c). "Snapdragon 8 Elite may need a separate APK variant", "no OpenGL fallback on Android" (undated) — [citronneo.org](https://www.citronneo.org/system-requirements).

### Inferences
- **Same direction as Banana Native.** The pattern "stock is faster, Turnip is more compatible" matches what the repository found for Ocarina in Banana Native (System recommended from `0x80320000`).
- **The flicker A/B.** If Banana Native's cave-wall flicker A/B (STATE open item 2) shows that the artefact depends on the driver, Eden's named trouble spots (barriers, bandwidth compression) and DroidDeck's `noubwc` result are the first leads. That is a lead, not a finding.
- **Eden's crash fix does not transfer.** "Asynchronous GPU Emulation OFF" is Eden's switch for its emulated GPU timing. Banana Native runs recompiled code with no equivalent setting, so it does not carry over.

### Gaps
- Eden's `Settings.md` and its driver-fetcher source were not read, so the "Recommended Driver" logic for the Adreno 830 is known only from heldgames. The git clone of Eden was refused by the network proxy; its web API worked.
- No Switch emulator result on a Fold 7, or on any Galaxy with an Adreno 830, was found.

## Winlator, GameNative, GameHub and DroidDeck (Windows games, GTA V)

### Takeaway
- PC games on the Adreno 830 run on two drivers: Gen8/A8xx Turnip and extracted Qualcomm packages.
- Turnip's failure modes on this GPU are documented with fixes. Hangs and `DEVICE_LOST` respond to `TU_DEBUG=flushall` / `sysmem,flushall`, at a frame-rate cost. A false ray-tracing claim at feature level 12_2 is cured by `nodxr` with 12_1.
- The GameNative-specific findings (60 fps limiter on by default, CPU-bound Dishonored) come from one fan-cooled handheld.

### Cited Findings
- **Baldur's Gate 3** on a OnePlus PJZ110 (SM8750, "Adreno830v2", Android 17, DroidDeck 0.7.1, DD-Turnip v0.7.0) — [DroidDeck #2768](https://github.com/Droid-Deck/DroidDeck/issues/2768) (17 Nov 2026):
  - `syncdraw`: "FPS drops from approximately 30 to 15";
  - `sysmem`: about 60 fps in some scenes, but still `DEVICE_LOST`;
  - `sysmem,flushall`: "approximately 35 FPS outdoors … the best usable workaround I have found";
  - Black Myth: Wukong "runs normally".
- **Hitman: World of Assassination** on an OPPO Find X8 Ultra (16 GB, Android 17) — [DroidDeck #1293](https://github.com/Droid-Deck/DroidDeck/issues/1293) (22 Oct 2026):
  - "MaxTraceRecursionDepth 1 exceeds device limit of 0";
  - "Feature level 12_2 implies DXR 1.1, so vkd3d-proton reports ray tracing as available";
  - fix: `"VKD3D_CONFIG": "nodxr", "VKD3D_FEATURE_LEVEL": "12_1"`;
  - the log repeats "Calibrated timestamps not supported by device".
- **Cyberpunk 2077** on a Lenovo Legion Y700 Gen 4 (Android 15) — [DroidDeck #1472](https://github.com/Droid-Deck/DroidDeck/issues/1472) (24 Oct 2026):
  - "holds roughly 30-41 FPS", then a fence hang;
  - the same on WN-Turnip-1.19-b and Mesa Turnip v27.0.0-20261024-r2-A8xx;
  - per ATN, the owner "got past a Cyberpunk freeze with flushall and syncdraw" — [ATN fixes](https://averagetechnerds.com/android-handheld-setup-lessons-fixes/).
- **GameNative on the Odin 3 Portal** — [ATN fixes](https://averagetechnerds.com/android-handheld-setup-lessons-fixes/) (30 Nov 2026):
  - Dishonored ran 28–35 fps in GameNative against 112–130 fps in Winlator;
  - "GameNative's quick-menu 60 FPS limiter is on by default";
  - "Winlator starts with vsync on";
  - in Cyberpunk, GameNative, "which draws through the stock driver", averaged 8.18 and then 3.33 fps, while DroidDeck's Turnip hit a GPU fault.
- **Driver advice.** "only use builds labelled a8xx or Gen8, or Qualcomm v8xx"; "some Turnip builds lose speed with DXVK newer than 2.4.1"; Turnip fixes graphics bugs, while "newer Qualcomm packages are sometimes faster in modern DX12 games" — [overclockedhq](https://overclockedhq.com/guides/gpu-drivers-turnip) (20 Nov 2026).
- **TU_DEBUG.**
  - Mesa lists `sysmem`, `gmem`, `nobin`, `forcebin`, `noubwc`, `nolrz`, `flushall`, `syncdraw` and `rast_order` among its hang-debugging options — [Mesa freedreno docs](https://docs.mesa3d.org/drivers/freedreno.html).
  - "The brand-new Adreno 8xx Turnip has a rare post-unlock race that serializing GPU submission (flushall,syncdraw) tames." — [Azkali/phosh-termux-gpu](https://github.com/Azkali/phosh-termux-gpu).
- **An Odin 3 search snippet** says: "The adreno 830 in the Odin 3 is granted full 12.0 feature level, there is no fix, until full sparse features are enabled in a new Mesa version" — [Reddit snippet](https://www.reddit.com/r/EmulationOnAndroid/comments/1x4ab4z/question_on_droid_deck_need_some_advice) (unverified; page blocked).
- **Stale and weak sources.**
  - May 2026, Oppo Find N5: "upstream Winlator doesn't run out of the box"; Vortek was the workaround; testers recommended "StevenMXZ builds for Snapdragon 8 Elite" — [XDA](https://www.xda-developers.com/tried-playing-pc-games-only-thing-worked-was-community-rebuild-controversial-app/).
  - Watch Dogs "fails to load when using Qualcomm's stock drivers" — [gamehelptech](https://gamehelptech.com/snapdragon-8-elite-mesa-turnip-drivers-in-gamehub/) (15 Oct 2026; thin).
  - A third-party DXVK page admits "We did not test any phone" — [dxvk.dev](https://dxvk.dev/android/).

### Inferences
- **The 12_0 snippet is outdated for the Fold 7.** The Fold 7's own DirectX 12 probe (STATE.md, 2 Dec) found feature level 12_0 real and tiled resources created, which a sparse-memory gap would have stopped (*corrected 5 Dec 2026, chain-inbox GRD7, GRL5: it said "working"; the probe maps no tile*).
- **A ray-tracing probe.** If GTA V Enhanced checks for DXR on a Turnip driver that claims 12_2, it can hit Hitman's crash. `nodxr` with 12_1 is the first fix to try. Whether GameNative's VKD3D defaults claim 12_2 was not checked.
- **`DEVICE_LOST` on Turnip.** A `DEVICE_LOST` in GTA V on Turnip is likely the same family of Adreno 8xx Turnip races. The cheapest test is `TU_DEBUG=flushall`. Measure the cost against the repository's 30 fps cap, because syncdraw alone halved one game.

### Gaps
- No GTA V result on any Adreno 830 device was found in this angle. The repository's own notes cover GTA V; see research/fps/notes/gtav-measurements.md.
- Which GameNative version and driver ATN used was not stated, so the "stock driver" statement cannot be checked against the repository's source reading.

## Other emulators that show driver behaviour, and Ship of Harkinian

### Takeaway
- On the Adreno 830, the stock driver is fine or better for PSP, PS2 and 3DS emulation (Odin 3 Portal).
- Turnip is needed for Vita3K's Street Fighter X Tekken; PS3 is roughly even.
- PPSSPP carries no Adreno 8xx-specific code.
- Ship of Harkinian's Android ports document OpenGL ES 3.0 only, so Vulkan driver work does not reach them.

### Cited Findings
- **Odin 3 Portal results** — [ATN setup](https://averagetechnerds.com/ayn-odin-3-portal-emulation-setup/); [ATN fixes](https://averagetechnerds.com/android-handheld-setup-lessons-fixes/) (30 Nov 2026):
  - PPSSPP 1.20.4 at 4x: 60 fps;
  - ARMSX2 2.8.4 at 3x: God of War II 59.5 fps;
  - Vita3K 0.2.1: Street Fighter X Tekken crashed on stock, ran 58–60 fps on Turnip; Dead or Alive 5 Plus "untextured black shapes";
  - Azahar: "stock beat the optimized driver on both my Odins";
  - ARMSX3 1.7: Quest for Booty 38–54 fps on stock, about 49 fps on Turnip;
  - RetroArch needs the Vulkan video driver; N64 needs Angrylion with cxd4.
- **PPSSPP source** — [PPSSPP thin3d_vulkan.cpp](https://github.com/hrydgard/ppsspp/blob/master/Common/GPU/Vulkan/thin3d_vulkan.cpp); [PPSSPP VulkanContext.cpp](https://github.com/hrydgard/ppsspp/blob/master/Common/GPU/Vulkan/VulkanContext.cpp) (master 2 Dec 2026):
  - Qualcomm is treated as a tiling GPU;
  - one subpass-feedback workaround covers all Adreno;
  - the other flags target Adreno 5xx/6xx;
  - Qualcomm on Android is classed "SLOW" ("The roughest heuristic ever").
- **NetherSX2-Turnip** has the driver "built in" — [junubgames RP6](https://junubgames.com/retroid-pocket-6-turnip-drivers/) (Adreno 740 device).
- **Ship of Harkinian.**
  - Waterdish's port: "Supported (probably): Android 7.0+ (OpenGL ES 3.0+ required)"; FAQ: "Delete the imgui.ini file and don't raise MSAA above 1" — [Waterdish/Shipwright-Android](https://github.com/Waterdish/Shipwright-Android).
  - The linkzenic ports: "Android requires Android 7 or later and compatible OpenGL ES 3.0 hardware" — [GlitchMod page](https://glitchmod.com/games/the-legend-of-zelda-ocarina-of-time/mods/quiver-the-legend-of-zelda-ocarina-of-time-ship-of-harkinian-android); repository: [linkzenic/Shipwright-Ports](https://github.com/linkzenic/Shipwright-Ports).
- **A ported PC game.** A Last of Us Remastered Android port on a RedMagic 10 Pro (8 Elite) defaults to "Turnip Gen8 V38. Patched" for Adreno 8xx — [gamegpu](https://en.gamegpu.com/news/igry/the-last-of-us-remastered-dlya-android-protestirovali-na-snapdragon-8-elite-c-60-fps) (6 Nov 2026).

### Inferences
- **Where the drivers split.** Light emulators that use few modern Vulkan features run fine on Qualcomm's driver. Breakage concentrates where an emulator leans on newer Vulkan features: Vita3K, Switch and PC (DXVK/VKD3D). That fits Vita3K needing Turnip on the Odin 3 Portal while PSP, PS2 and 3DS prefer stock. But on a Retroid Duo the Vita3K result was the reverse, so the pattern is per driver build and per game, not a rule. This is a pattern in ATN's data, not something a developer states.
- **A Vulkan renderer for Ship of Harkinian** is claimed only by a third-party port page (droidports.com, 19 Oct 2026; not linked, unverified). Both port READMEs say OpenGL ES.

### Gaps
- No DuckStation, NetherSX2 or AetherSX2 finding specific to the Adreno 830 was found.
- Ship of Harkinian on an Adreno 830 has no frame-rate report in the sources read.

## Same-chip handhelds against the bare Fold 7

### Takeaway
- Almost every Adreno 830 emulator number comes from the AYN Odin 3 or Odin 3 Portal Max. Both have fans; the Portal Max held 94.1 % of its best GPU score after 20 minutes.
- The Fold 7 holds about half (median 52 %, published runs).
- At peak the two are close (about 1.2 times apart). Sustained, the fan-cooled handheld delivers about 2.4 times the Fold 7's GPU throughput.

### Cited Findings
- **Odin 3 Portal Max** (Dragonwing Q8, 16 GB, stock firmware) — [ATN benchmarks](https://averagetechnerds.com/handheld-benchmarks/) (modified 2 Dec 2026); [ATN setup](https://averagetechnerds.com/ayn-odin-3-portal-emulation-setup/):
  - Wild Life Extreme 6,658 points (39.87 fps);
  - stress stability 94.1 % (6,625 best, 6,232 lowest, 23–26 °C);
  - Steel Nomad Light 2,485 points (18.41 fps);
  - Geekbench 2,310 / 8,137; AnTuTu v12 3,397,636.
- **The Dragonwing Q8** is "essentially Qualcomm's Snapdragon 8 Elite without its cellular modem, combining eight Oryon CPU cores with the Adreno 830 GPU" — [gardinerbryant](https://gardinerbryant.com/hands-on-with-the-ayn-odin-3-portal-all-you-need/).
- **AYN Odin 3 settings advice**: performance mode "Standard or Performance mode unless you'll be doing Switch emulation"; fan "Quiet or Smart, as long as you're in Standard or Performance mode. In High Performance, I would keep it on Smart." — [Joey's Odin 3 guide](https://www.joeysretrohandhelds.com/guides/ayn-odin-3-setup-guide/).
- **On the Odin 3 Portal**, "High Performance mode also changed the fan setting" — [ATN fixes](https://averagetechnerds.com/android-handheld-setup-lessons-fixes/).
- **Fold 7 stress runs** (reviewers' units): lowest loop 45.4–66.9 % of the best (median 52 %), 22 % in heat; Sogi Wild Life Extreme 5,417 best and 2,548 lowest — repository file research/fps/notes/device-fold7-thermal-envelope.md.

### Inferences
- **The working.**
  - Sustained ratio: 6,232 / 2,548 = 2.45.
  - Peak ratio: 6,658 / 5,417 = 1.23.
  - Odin 3 Portal stability: 6,232 / 6,625 = 94 %.
  - Fold 7 (Sogi): 2,548 / 5,417 = 47 %.
- **What that means for frame rates.** A GPU-bound game holding 60 fps with no headroom on an Odin 3 Portal can fall to roughly 25–30 fps on a hot Fold 7 at the same settings. A game with lots of headroom loses less.
- **What the benchmark does not cover.** Dolphin and the PS2/PS3 emulators are often CPU-bound, and Wild Life Extreme does not test CPU throttling. The ratio is a guide for GPU-bound cases only.
- **The Monster Hunter Tri result** (19–21 fps on a cool, fan-cooled Odin 3 Portal, at both 2x and 3x and on both backends) behaves like a CPU or driver limit, not a heat limit, because changing the resolution did not move it. It is a warning that some Dolphin games are slow on this chip regardless of cooling.

### Gaps
- No Ayaneo or Retroid device with the Snapdragon 8 Elite turned up with emulator numbers. The Retroid Pocket 6 in junubgames' guide is an Adreno 740 device.
- No bare 8 Elite phone with sustained Dolphin numbers was found. The Android Authority Galaxy S25 Ultra emulator test was blocked (403).

## Contradictions with the repository

| File | Says | Finding | Source |
|---|---|---|---|
| `kit/manifests/nfl-street-reborn.json` (driver A/B) | "Dolphin > GPU driver manager: Turnip" | Dolphin has no driver manager. Use main screen › Settings › Graphics Settings › GPU Driver › Install driver. It is global only, shows with no game running (and, per one tester, only on Vulkan), and saves on Back. The driver cannot be set per game | emu-eco-14, 15 |
| `kit/manifests/templates/gamecube-dolphin.json` | "a Turnip A8xx build from Dolphin's driver manager only if you see glitches" | Same menu correction. Also, Turnip + Vulkan beat stock + OpenGL in one Odin 3 Portal game, and Turnip avoids the D24 depth workaround. The A/B is worth running even without visible glitches | emu-eco-09, 10, 17 |
| `kit/manifests/nfl-street-reborn.json` (resolution A/B) | "Game properties > Graphics > Internal resolution: 3x" | The path is: long-press the game › Edit Game Settings › Graphics Settings › Enhancements › Internal Resolution | strings.xml; Joey's |
| `kit/manifests/templates/gamecube-dolphin.json` | "Dolphin 2609b or newer (it fixes Adreno texture colours)" | **Confirmed.** The fix is in 2609b, not 2609 or 2609a, and it covers the Fold 7's driver. Precisely, it fixes wrong colour output from Qualcomm's shader compiler, not textures | emu-eco-01 to 08 |
| `kit/f7kit/nfl.py` | `[Core] GFXBackend = Vulkan` in the game INI | Dolphin on Android defaults to OpenGL, so this line matters. Whether Android honours a per-game backend was not verified. Set Vulkan in the global Graphics Settings too | emu-eco-12 |
| `kit/f7kit/nfl.py` | `WaitForShadersBeforeStarting = True` | Not wrong, but on Android this pre-compiles on one thread. Expect a longer start once the cache grows | emu-eco-13 |
| `kit/manifests/nfl-street-reborn.json` `known_issues` | "Reborn 3.0 on Android is unconfirmed" | Strengthened: 3.0 ships with its own launcher and "Dolphin fork", whose features "Dev Mode simply cannot support"; Android is not a listed platform | emu-eco-23, 24 |
| `research/fps/notes/ocarina-adreno830-driver-mesh.md` | driver source "crueter/GameHub-8Elite-Drivers" | The repository is now `eden-emulator/GameHub-8Elite-Drivers`, with newer 842.6 and 842.8 builds (27 Oct) | emu-eco-34 |
| `research/fps/notes/gtav-gamenative-state.md` | GameNative's default on the Adreno 830 is "Wrapper" with "Turnip Gen8 V30" (read in source, 2 Dec) | ATN (30 Nov, Odin 3 Portal) says GameNative "draws through the stock driver". **Unresolved.** The repository's source reading is primary and newer; ATN may describe an older version or a container choice. Check the driver field in the Fold 7's container | emu-eco-38 |
| `kit/manifests/nfl-street-reborn.json` settings | Dolphin's EFB access not mentioned | Add a note: keep Hacks › Skip EFB Access from CPU off. Dolphin's GN7.ini turns EFB access on for this game | emu-eco-20 |

Stale external claims, not in the repository: "Turnip drivers don't yet support the Adreno 830" (medium, 20 Apr 2026) and "upstream Winlator doesn't run out of the box" (XDA, 28 May 2026). Both are overturned by the Gen8 builds of July–November 2026.

## Dead ends

- **dolphin-emu.org.** The release pages for 2609a and 2609b and the 2609 progress report timed out at 60 s; the blog feed returned HTTP 403. The blog and download listings were read through archive copies, and the hotfix contents from git.
- **Dolphin's bug tracker** (bugs.dolphin-emu.org/issues/13782) sits behind a proof-of-work wall and was not read. The wiki opened in a browser session.
- **GitHub's API.** It returned "Bad Gateway" several times through the research proxy, and `gh` is limited to the session's own repositories. Partial git clones in the scratchpad worked instead.
- **Eden's git server.** Cloning git.eden-emu.dev was refused by the network proxy (CONNECT 403); its Forgejo web API worked.
- **Android Authority** (Galaxy S25 Ultra and 8 Elite Gen 6 emulator tests): HTTP 403 or a browser check, so not read. Only a search summary was seen, and it describes a newer chip.
- **Blocked or rate-limited sites.** YouTube was rate-limited (HTTP 429); Reddit, X, Instagram, Facebook and TikTok are blocked by robots.txt or JavaScript. Their content appears here only as snippets graded unverified-lead.
- **The libadrenotools fetch** of `refs/pull/26/head` failed: 26 is an issue, not a PR. PR 27 was fetched instead.
- **Eden's Graphics.md** has no driver recommendation. The Dolphin wiki has no Android test entries for NFL Street 2.

## Open questions

1. Does NFL Street Reborn 3.0's patched NFL Street 2 run in stock Dolphin 2609b for Android, and which Reborn fork features (if any) does it need? Only the Reborn team or a test on the phone can answer this.
2. Is a per-game `[Core] GFXBackend = Vulkan` honoured on Android, or does only the global Video Backend count? This needs a read of Dolphin's Android config layering, or a look at the game's Graphics Settings after the kit writes its INI.
3. What does NFL Street 2 cost on the Fold 7 at 2x and 3x, on Vulkan against OpenGL, and on the system driver against Turnip Gen8? What does EFB access cost there?
4. Will Dolphin PR #14819 merge? It would remove the D24 depth workaround and four others on Qualcomm drivers.
5. Does GameNative on the Fold 7 actually use Turnip Gen8 V30 through the Wrapper, as the repository read in source, or the stock driver, as ATN reports?
6. Can `TU_DEBUG` be set for an Android app such as Banana Native or Dolphin without root? No source read covers this.
7. Why does Monster Hunter Tri run at 19–21 fps on the Odin 3 Portal at any resolution and backend? Is the cause something in Qualcomm's driver that could hit other Dolphin games?
8. When is Dolphin's next release (2612?), and will it carry PR #15071 and any Adreno change?
9. Sustained Dolphin, PSP or PS2 numbers on a bare 8 Elite phone, with no fan, have not been found.
10. Which of these emulators read the Fold 7's 512.800.39 driver as "good" or "bad"? Every published driver note in this angle comes from Odin 3 (512.800.72), S25 or Android 17 phones.

## Sources

Every source was opened in this session (3 Dec 2026) unless marked "snippet". Dates are the source's own.

| Short name | What | URL | Date |
|---|---|---|---|
| Dolphin DriverDetails.cpp / .h | Driver bug table and comments | https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.cpp ; https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.h | master 44f6a703, 2026-12-03 |
| Dolphin VulkanContext.cpp / VulkanLoader.cpp | Driver detection; custom-driver gate | https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoBackends/Vulkan/VulkanContext.cpp ; https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp | 2026-12-03 |
| Dolphin VideoBackendBase.cpp | Android backend order | https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoBackendBase.cpp | 2026-12-03 |
| Dolphin VideoConfig.cpp / .h | Pre-compiler threads; shader mode enum | https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoConfig.cpp ; https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoConfig.h | 2026-12-03 |
| Dolphin GraphicsSettings.cpp | Defaults | https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/Core/Config/GraphicsSettings.cpp | 2026-12-03 |
| Dolphin Android UI | strings.xml, SettingsFragmentPresenter.kt, menu_game_grid.xml | https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/res/values/strings.xml ; https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/ui/SettingsFragmentPresenter.kt ; https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/res/menu/menu_game_grid.xml | 2026-12-03 |
| Dolphin GN7.ini | NFL Street 2 game settings | https://github.com/dolphin-emu/dolphin/blob/master/Data/Sys/GameSettings/GN7.ini | 2026-12-03 |
| Dolphin git tags | 2609 (2026-09-23), 2609a (2026-10-07), 2609b (2026-11-07); compare view | https://github.com/dolphin-emu/dolphin/compare/2609...2609b | 2026-11-07 |
| Dolphin commit 003c61b7 | "Vulkan: Fetch driverVersion" | https://github.com/dolphin-emu/dolphin/commit/003c61b7 | 2026-09-30 (2609b: 2026-11-06) |
| Dolphin PR #14899 | Adreno TEV zero-input workaround | https://github.com/dolphin-emu/dolphin/pull/14899 | 2026-09-30, merged 2026-10-04 |
| Dolphin PR #14819 | Remove old Adreno workarounds (open) | https://github.com/dolphin-emu/dolphin/pull/14819 | updated 2026-11-03 |
| Dolphin PRs #14958, #15071, #14835 | Custom drivers on Mali / any vendor; Vulkan default on Linux | https://github.com/dolphin-emu/dolphin/pull/14958 ; https://github.com/dolphin-emu/dolphin/pull/15071 ; https://github.com/dolphin-emu/dolphin/pull/14835 | 2026-10-31; 2026-12-02 |
| Dolphin download page and blog | Release list; progress reports 2512–2609 | https://dolphin-emu.org/download/ ; https://dolphin-emu.org/blog/ | archive copies of 2026-12-02 |
| Dolphin wiki, NFL Street 2 | Problems, configuration, tests | https://wiki.dolphin-emu.org/index.php?title=NFL_Street_2 | undated (read 2026-12-03) |
| Dolphin wiki, NFL Street | First game's test | https://wiki.dolphin-emu.org/forum/NFL%20Street/embed | undated |
| libadrenotools | Commit 8fae8ce; PR 27 | https://github.com/bylaws/libadrenotools/commit/8fae8ce254dfc1344527e05301e43f37dea2df80 ; https://github.com/bylaws/libadrenotools/pull/27 | 2024-09-10; PR head 2026-11-09 |
| PPSSPP source | thin3d_vulkan.cpp, VulkanContext.cpp | https://github.com/hrydgard/ppsspp/blob/master/Common/GPU/Vulkan/thin3d_vulkan.cpp ; https://github.com/hrydgard/ppsspp/blob/master/Common/GPU/Vulkan/VulkanContext.cpp | master a21c3f3, 2026-12-02 |
| ATN fixes | "Android Handheld Emulator Fixes: Odin 3, Odin 2 and Duo" | https://averagetechnerds.com/android-handheld-setup-lessons-fixes/ | 2026-11-30 |
| ATN setup | "AYN Odin 3 Portal Emulation Setup" | https://averagetechnerds.com/ayn-odin-3-portal-emulation-setup/ | 2026-11-30 |
| ATN benchmarks | Handheld benchmark table | https://averagetechnerds.com/handheld-benchmarks/ | 2026-11-26, modified 2026-12-02 |
| Joey's Odin 3 guide | AYN Odin 3 setup guide | https://www.joeysretrohandhelds.com/guides/ayn-odin-3-setup-guide/ | 2025-11-18, modified 2026-11-04 |
| heldgames Eden guide | Eden setup for Android handhelds | https://heldgames.com/guides/eden-setup-guide | 2026-11-16 |
| heldgames comparison | Eden vs Citron Neo vs Kenji NX | https://heldgames.com/guides/eden-vs-kenji-nx-vs-citron | 2026-05-29 (updated after 2026-11-16) |
| gardinerbryant | Odin 3 Portal hands-on with Eden's lead developer | https://gardinerbryant.com/hands-on-with-the-ayn-odin-3-portal-all-you-need/ | 2026-11-07 |
| Eden Issue-Reports #753 | Galaxy Z Fold 8 (Adreno 840) workarounds | https://github.com/eden-emulator/Issue-Reports/issues/753 | 2026-10-26 |
| Eden Graphics.md | Eden graphics documentation | https://git.eden-emu.dev/eden-emu/eden/src/branch/master/docs/user/Graphics.md | last change 2026-11-13 |
| junubgames Thor vs Odin 3 | Handheld comparison | https://junubgames.com/ayn-thor-vs-odin-3/ | 2026-09-27 |
| junubgames RP6 | Turnip on the Retroid Pocket 6 (Adreno 740) | https://junubgames.com/retroid-pocket-6-turnip-drivers/ | 2026-09-24 |
| StevenMXZ releases | Turnip Gen8 / R3, Qualcomm 891.x | https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases | read 2026-12-03 (newest 2026-11-24) |
| GameHub-8Elite-Drivers | Extracted GameHub Qualcomm drivers | https://github.com/eden-emulator/GameHub-8Elite-Drivers | newest releases 2026-10-27 |
| overclockedhq | Turnip and custom driver guide | https://overclockedhq.com/guides/gpu-drivers-turnip | 2026-11-20 |
| Mesa freedreno docs | TU_DEBUG options | https://docs.mesa3d.org/drivers/freedreno.html | undated |
| Azkali phosh-termux-gpu | Adreno 8xx flushall,syncdraw note | https://github.com/Azkali/phosh-termux-gpu | undated |
| Telegram repost | Gen8 V20.2 release notes ("A830 – works (sysmem-only, GMEM hangs)") | not linked: the channel also lists PC game posts | undated |
| DroidDeck #2768 | Baldur's Gate 3 DEVICE_LOST, OnePlus PJZ110 | https://github.com/Droid-Deck/DroidDeck/issues/2768 | 2026-11-17 |
| DroidDeck #1293 | Hitman ray-tracing crash, OPPO Find X8 Ultra | https://github.com/Droid-Deck/DroidDeck/issues/1293 | 2026-10-22 |
| DroidDeck #1472 | Cyberpunk fence hang, Legion Y700 Gen 4 | https://github.com/Droid-Deck/DroidDeck/issues/1472 | 2026-10-24 |
| XDA | PC games on an Oppo Find N5 (stale) | https://www.xda-developers.com/tried-playing-pc-games-only-thing-worked-was-community-rebuild-controversial-app/ | 2026-05-28 |
| medium | "The state of emulation hardware in 2026" (stale) | https://medium.com/@Jamesroha/the-state-of-emulation-hardware-in-2026-795e0793158c | 2026-04-20 |
| citronneo.org | Citron Neo requirements (possibly unofficial) | https://www.citronneo.org/system-requirements | undated |
| gamehelptech | GameHub Turnip tutorial (thin) | https://gamehelptech.com/snapdragon-8-elite-mesa-turnip-drivers-in-gamehub/ | 2026-10-15 |
| dxvk.dev | Third-party DXVK page ("We did not test any phone") | https://dxvk.dev/android/ | undated |
| gamegpu | Last of Us Remastered Android port | https://en.gamegpu.com/news/igry/the-last-of-us-remastered-dlya-android-protestirovali-na-snapdragon-8-elite-c-60-fps | 2026-11-06 |
| Waterdish README | Ship of Harkinian Android port | https://github.com/Waterdish/Shipwright-Android | undated |
| GlitchMod / linkzenic | Ship of Harkinian ports page; repository | https://glitchmod.com/games/the-legend-of-zelda-ocarina-of-time/mods/quiver-the-legend-of-zelda-ocarina-of-time-ship-of-harkinian-android ; https://github.com/linkzenic/Shipwright-Ports | undated (page shows a build of 2026-08-18) |
| Reborn FAQ | NFL Street Reborn requirements | https://nflstreetreborn.com/faq | undated |
| Reborn blog | Thanksgiving roster update | https://www.nflstreetreborn.com/blog/thanksgiving-roster-update | 2026-11-27 |
| retrohandhelds.gg | First Reborn release | https://retrohandhelds.gg/nfl-street-reborn-taking-it-to-the-streets | 2025-09-05 |
| brandons-journal | Reborn on a PC | https://brandons-journal.com/post/nfl-street-reborn | 2026 (read in session) |
| Snippets (unverified) | YouTube, Facebook, Reddit, X posts on Reborn and the Odin 3 | https://www.youtube.com/watch?v=g1dnYtkGTp0 ; https://www.facebook.com/groups/1538411606995698/posts/2181046756065510 ; https://www.reddit.com/r/NFLStreet/comments/1skwgkz/nfl_street_reborn_officially_works_on_dolphinios ; https://x.com/NFLStreetReborn/status/2096312958615753011 ; https://www.reddit.com/r/EmulationOnAndroid/comments/1x4ab4z/question_on_droid_deck_need_some_advice | snippets only |
| Repository | STATE.md; kit/manifests/nfl-street-reborn.json; kit/manifests/templates/gamecube-dolphin.json; kit/f7kit/nfl.py; research/fps/notes/device-fold7-thermal-envelope.md, gtav-gamenative-state.md, ocarina-adreno830-driver-mesh.md | this repository | 2026-12-02/03 |

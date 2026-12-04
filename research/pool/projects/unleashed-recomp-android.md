# unleashed-recomp-android

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/SansNope/UnleashedRecomp-Android · checked weekly · followed because in kit/watch/projects.json

## Releases

- [**v0.6.1**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.6.1) “Unleashed Recomp Android 0.6.1” · 10 Oct 2026 · 1 file
  - This release adds a bundled driver for Snapdragon 8 Elite, brings back the audio presets that were missing from 0.6.0, fixes DLC imports and GPU hangs, lets each touch control be resized, and redesigns the launcher. Graphics · Adreno 8xx driver for Snapdragon 8 Elite. A source-built Mesa 26.3 …
- [**v0.6.0**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.6.0) “Unleashed Recomp Android 0.6.0” · 30 Sep 2026 · 1 file
  - Fixed DLC imports after the base game is installed, including DLC-only ZIPs/folders and ZIPs left in to\_install by older builds (issue #162). Packs are hash-checked in a temporary tree before replacement; previous packs can be recovered after an interrupted replacement. · Accepted HMM JSON schemas …
- [**v0.5.3**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.5.3) “Unleashed Recomp Android 0.5.3” · 22 Jul 2026 · 1 file
  - small update Vulkan driver profiles · Added Adreno 8xx Experimental (sysmem+flushall) as a separate, non-default launcher choice. · The new profile uses the bundled whitebelyash Mesa 26.2 gen8-capable driver and forces the exact TU\_DEBUG=sysmem,flushall workaround for artifact-prone Adreno 8xx …
- [**v0.5.2**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.5.2) “Unleashed Recomp Android 0.5.2” · 13 Jul 2026 · 1 file
  - The fix for freezing and crashing on some devices (handhelds like AYN and some Android 13 phones) is still on development. We'll release it as soon as possible Version 0.5.2 replaces the withdrawn 0.5.1 APK. It includes every user-facing change from 0.5.1, removes performance instrumentation that …
- [**v0.5.1**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.5.1) “Unleashed Recomp Android 0.5.1 \[REVOKED\]” · 13 Jul 2026 · pre-release
  - \[!WARNING\] This APK has been withdrawn. Install version 0.5.2 instead. Version 0.5.1 unintentionally shipped with always-on GPU performance instrumentation that added per-frame timing-query and logging overhead. Its APK asset was removed to prevent further installations. All legitimate 0.5.1 …
- [**v0.5.0**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.5.0) “Unleashed Recomp Android 0.5.0” · 12 Jul 2026 · 1 file
  - Install the game and mods straight from the app · Install game files (.zip / folder) in the launcher's Game files card: pick your game dump as a ZIP archive or a folder through the system file picker and the app copies everything into place in the background, with progress and cancel. The dump's …
- [**v0.4.0**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.4.0) “Unleashed Recomp Android\_0.4.0” · 12 Jul 2026 · 1 file
  - Touch camera control (issue #50) · The in-game camera can now be controlled from the touch screen. Two modes are available in the launcher's Controls card: Swipe on screen (default — drag anywhere on the free right half of the screen, no extra widget) and Right stick (a dedicated virtual stick, …
- [**v0.3.0**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.3.0) “UnleashedRecompTestBuild\_0.3.0” · 11 Jul 2026 · 1 file
  - IF UPDATING FROM OTHER VERSIONS PLEASE MOVE THE GAME FILES TO NEW PATH Unified Android launcher · Replaced the direct SDL home-screen entry with a lightweight launcher that validates the game installation before startup and provides driver/render-mode, touch-control, FPS, intro-skip, Vulkan …
- [**v0.2.1**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.2.1) “UnleashedRecompTestBuild\_0.2.1” · 11 Jul 2026 · 1 file
  - Experimental Mali GPU support · The game now runs on recent Mali GPUs through the stock system Vulkan driver — no custom driver needed. Requires a Valhall-generation GPU with a Vulkan 1.3 driver (e.g. Mali-G610/G615/G710/G715/G720). Confirmed working on a Dimensity 8300 Ultra (Mali-G615). Older …
- [**v0.1.4**](https://github.com/SansNope/UnleashedRecomp-Android/releases/tag/v0.1.4) “UnleashedRecompTestBuild\_0.1.4” · 8 Jul 2026 · 1 file
  - You will be prompted on where to place the game files. You must place the files using a PC; Android 14+ will simply not allow you to access the "Android" directory. A custom driver is already built into the APK. The list of supported GPUs is a710, a720, a722, a725, a732, a750. Use ONLY A LEGAL COPY …

## Pull requests and issues the research follows

- [#160](https://github.com/SansNope/UnleashedRecomp-Android/pull/160) pull request: **closed** 26 Sep 2026 · “Ring crash follow-ups: ARM correctness fixes and better crash reports” · cited in research/04-native-arm64-builds-vs-avx-translation.md

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#98](https://github.com/SansNope/UnleashedRecomp-Android/issues/98) “Graphical artifacts and image tearing on Snapdragon 8 Elite (Adreno 8xx) / One UI” · closed 15 Jul 2026 · matches adreno-830

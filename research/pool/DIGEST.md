# Source pool: what changed

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

Newest first. The pool reads every source the research relies on and lists what changed, so it is here when you next open the repository. It never edits STATE.md or a report: check a change, then update them (and bump `known` in [registry/projects.yaml](registry/projects.yaml) when a report takes in a new release).

Labels: **[doc]** a project's own release, merge, tag or file · **[vendor]** a company's own channel · **[report]** an issue, an unmerged pull request or a user page, not checked · **[lead]** press, not opened.

**Last change found:** 5 Dec 2026. **What is read:** 281 projects (3 daily, 32 weekly, 246 monthly), 23 pages, 8 news feeds, 1 firmware listing, 2 Steam news, and 1360 other cited pages once a month; 3 projects and 3 pages on sites that refuse automated reading are listed to check by hand. Folders: [projects/](projects/README.md) · [pages/](pages/README.md) · [news/](news/README.md) · [vendor/](vendor/README.md) · [links/](links/README.md) · [data/](data/).

## Sources that could not be read

- **Ph42oN/dxvk-gplasync** (gitlab.com/Ph42oN/dxvk-gplasync): robots.txt asks crawlers not to read it; never read yet

## 5 December 2026

### Needs a look

- **Banana Native** merged #816 “Keep the game's own black screen on a two-screen phone's other display” (4 Dec 2026) [doc] · matches memory https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/816
  - *Why it matters:* Rule memory: Memory can end a session before heat does (FPS 06). Banana Native PR #776 is the memory-map fix in the F7 build.
- **Banana Native** merged #836 “Preserve encoded sRGB colors in Android frame generation” (4 Dec 2026) [doc] · matches qualcomm-driver, frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/836
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm. Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **FEX** released **FEX-2612** “FEX Release FEX-2612” (4 Dec 2026) · newer than the research knows (FEX-2611) [doc] https://github.com/FEX-Emu/FEX/releases/tag/FEX-2612
  - *Why it matters:* GameNative bundles its own FEX builds: a FEX release reaches the phone through a GameNative release. A/B items for GTA V (kit manifest gtav-legacy).
- **vkd3d-proton** released **v3.2** “Version 3.2” (4 Dec 2026) · newer than the research knows (v3.1) [doc] https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.2
  - *Why it matters:* GTA V Enhanced is DirectX 12: ENHANCED.md step 4 names VKD3D 3.1. A newer release is a candidate once Enhanced starts.
- **Wine** tagged **wine-12.0-rc1** (4 Dec 2026) [doc] https://github.com/wine-mirror/wine/releases/tag/wine-12.0-rc1
  - *Why it matters:* Patch 0001 (the lowercase drive letter) is a real Wine bug not yet sent upstream (STATE open item 4). Watch for the same fix landing.
- **Banners-Turnip** released **v27.0.0-20261204-r2** “Turnip v27.0.0-20261204-r2” (4 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261204-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed.
- **Banners-Turnip** released **v27.0.0-20261205** “Turnip v27.0.0-20261205” (5 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261205
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed.
- **Banners-Turnip** released **v27.0.0-20261205-r2** “Turnip v27.0.0-20261205-r2” (5 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261205-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed.
- **Banners-Turnip** released **v27.0.0-20261205-r3** “Turnip v27.0.0-20261205-r3” (5 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261205-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **swap2-native** released **v0.2.2-beta** (pre-release) “Swap2-Native 0.2.2-beta” (5 Dec 2026) [doc] https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.2-beta
  - *Why it matters:* read in source for report 11's fact-check (commit 7325c22)
- **hokkaido** released **android-0.8.1** “Hokkaido 0.8.1” (4 Dec 2026) [doc] https://github.com/pavelgajdo/Hokkaido/releases/tag/android-0.8.1
- **recompia** released **v0.23.0** “Recompia 0.23.0 (build A: Amarok)” (4 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.23.0
- **recompia** released **sources** “Sources of the GPL and LGPL components” (5 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/sources
- **recompia** released **v0.23.1** “Recompia 0.23.1 (build A: Amarok Hotfix a1)” (5 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.23.1
- **roadrash64** released **v1.5.1** “Road Rash 64 Recompiled v1.5.1” (5 Dec 2026) [doc] https://github.com/linkssy2/RoadRash64Recompiled/releases/tag/v1.5.1
- **rexglue-sdk** released **v0.13.0** (4 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/v0.13.0
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **rexglue-sdk** released **nightly-20261205-e912788a** (pre-release) “Nightly 0.13.0.2-dev.ge912788a” (5 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261205-e912788a
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)

### New releases and tags

- **MagicBeanDev/Longshot** released **nightly-1103-5dffd615** (pre-release) “Longshot nightly-1103-5dffd615” (4 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1103-5dffd615
- **MagicBeanDev/Longshot** released **nightly-1109-a66fa5fc** (pre-release) “Longshot nightly-1109-a66fa5fc” (4 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1109-a66fa5fc
- **MagicBeanDev/Longshot** released **nightly-1112-f7d6d3bf** (pre-release) “Longshot nightly-1112-f7d6d3bf” (4 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1112-f7d6d3bf
- **MagicBeanDev/Longshot** released **nightly-1115-f8b54338** (pre-release) “Longshot nightly-1115-f8b54338” (4 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1115-f8b54338
- **MagicBeanDev/Longshot** released **nightly-1116-67fda193** (pre-release) “Longshot nightly-1116-67fda193” (4 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1116-67fda193
- **MagicBeanDev/Longshot** released **nightly-1117-f359e262** (pre-release) “Longshot nightly-1117-f359e262” (4 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1117-f359e262
- **MagicBeanDev/Longshot** released **nightly-1118-3a0f7d8f** (pre-release) “Longshot nightly-1118-3a0f7d8f” (5 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1118-3a0f7d8f
- **MagicBeanDev/Longshot** released **nightly-1119-7bc53f84** (pre-release) “Longshot nightly-1119-7bc53f84” (5 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1119-7bc53f84
- **MagicBeanDev/Longshot** released **nightly-1123-2500534d** (pre-release) “Longshot nightly-1123-2500534d” (5 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1123-2500534d
- **MagicBeanDev/Longshot** released **nightly-1158-9af476a5** (pre-release) “Longshot nightly-1158-9af476a5” (5 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1158-9af476a5

### Merged lately

- **Banana Native** merged #818 “Move small file-backed pools without waiting for flash on the game's thread” (4 Dec 2026) [doc] · matches "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/818
- **Banana Native** merged #830 “Record Yoshi Android coverage and preserve alignment fault reports” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/830
- **Banana Native** merged #831 “Select complete Switch 2 updates and fix Unreal shader discovery” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/831
- **Banana Native** merged #832 “Port exclusive exchange, jump-table and sideways Joy-Con fixes” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/832
- **Banana Native** merged #833 “Pad vertex inputs for split single-stage BNSH shaders” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/833
- **Banana Native** merged #834 “Track writes across overlapping NVN pool pages” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/834
- **Banana Native** merged #835 “Preserve direct triangle-list restart on Android Vulkan” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/835
- **Banana Native** merged #837 “Resolve automatic IDs for Android local-wireless scans” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/837
- **Banana Native** merged #838 “Report Horizon upgrade and application error codes on Android” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/838
- **Banana Native** merged #839 “Update the vendored Ryujinx translator with five Ampere fixes” (4 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/839
- **GameNative** merged #2567 “neuralscale: fix titles behind a launcher, add Automatic mode, retire the XeSS and FSR 4.0 backends, and reach the NPU …” (5 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2567
- **GameNative** merged #2569 “Membership: keep the paid sign-in code when the plans dialog closes” (5 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2569
- **GameNative** merged #2570 “Quick menu suspends the game again under headless Steam” (5 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2570

### Quoted code that changed

- **Banana Native** `android` (android) changed: “Merge pull request 'Keep the game's own black screen on a two-screen phone's other display' (#816) …” (4 Dec 2026) [doc]. Quoted in research/13-banana-native/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android
- **Banana Native** `android/app/src/main/AndroidManifest.xml` (android) changed: “Keep the game's own black screen on a two-screen phone's other display” (4 Dec 2026) [doc]. Quoted in research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/verification/cross-pacing-measurement.verify.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/AndroidManifest.xml
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/GameActivity.java` (android) changed: “Merge pull request 'Keep the game's own black screen on a two-screen phone's other display' (#816) …” (4 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/GameActivity.java
- **Banana Native** `dm/gfx/vk_android/vka_draw.c` (android) changed: “Preserve direct triangle-list restart on Android Vulkan” (4 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_draw.c
- **Banana Native** `dm/host/hle_fs.c` (android) changed: “Report Horizon upgrade and application error codes on Android” (4 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/host/hle_fs.c
- **Banana Native** `docs/advanced_settings.tsv` (android) changed: “Make the second screen opt-in” (4 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv
- **Banana Native** `docs/agents/symptoms.md` (android) changed: “Report Horizon upgrade and application error codes on Android” (4 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md
- **Banana Native** `docs/env_switches.tsv` (android) changed: “Merge pull request 'Keep the game's own black screen on a two-screen phone's other display' (#816) …” (4 Dec 2026) [doc]. Quoted in research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv
- **Banana Native** `docs/reference/frame-rate.md` (android) changed: “Preserve encoded sRGB colors in Android frame generation” (4 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-pacing-measurement.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/frame-rate.md
- **Banana Native** `docs/reference/memory.md` (android) changed: “Merge current Android base into the NVN dirty-page port” (4 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md
- **Banana Native** `docs/reference/nvn-objects.md` (android) changed: “Preserve direct triangle-list restart on Android Vulkan” (4 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md
- **Banana Native** `docs/reference/packing.md` (android) changed: “Select complete Switch 2 updates and fix Unreal shader discovery” (4 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/packing.md
- **Banana Native** `docs/reference/services.md` (android) changed: “Report Horizon upgrade and application error codes on Android” (4 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/services.md
- **Banana Native** `docs/reference/shaders.md` (android) changed: “Update the vendored Ryujinx translator with five Ampere fixes” (4 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md
- **Banana Native** `docs/reference/threads.md` (android) changed: “Port exclusive exchange, jump-table and sideways Joy-Con fixes” (4 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/threads.md
- **GameNative** `app/src/main/java/app/gamenative/PrefManager.kt` (master) changed: “Membership: keep the paid sign-in code when the plans dialog closes (#2569)” (5 Dec 2026) [doc]. Quoted in research/fps/04-gta-v-in-gamenative.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/PrefManager.kt
- **GameNative** `app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java` (master) changed: “neuralscale: fix titles behind a launcher, add Automatic mode, retire the XeSS and FSR 4.0 …” (5 Dec 2026) [doc]. Quoted in research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java
- **GameNative** `app/src/main/res/values/strings.xml` (master) changed: “neuralscale: fix titles behind a launcher, add Automatic mode, retire the XeSS and FSR 4.0 …” (5 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml
- **swap2-native** `dm/games/0400486024DEC000/README.md` (main) changed: “Swap2-Native 0.2.2-beta: a game file check for .nup games, a keep-alive service for suspended …” (5 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/ocarina-adreno830-driver-mesh.md, research/fps/notes/ocarina-measurements.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/fps/notes/verification/ocarina-measurements.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md
- **swap2-native** `docs/reference/memory.md` (main) changed: “Swap2-Native 0.2.2-beta: a game file check for .nup games, a keep-alive service for suspended …” (5 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/memory.md
- **swap2-native** `docs/reference/nvn-objects.md` (main) changed: “Swap2-Native 0.2.2-beta: a game file check for .nup games, a keep-alive service for suspended …” (5 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/nvn-objects.md
- **hokkaido** `README.md` (nx2) changed: “docs: Hokkaido 0.8.1 release notes; README links to Banana Native's new address” (4 Dec 2026) [doc]. Quoted in research/13-banana-native/design-patterns-and-engines/sources.md. https://github.com/pavelgajdo/Hokkaido/blob/nx2/README.md
- **heylisten** `docs/SWITCHES.md` (main) changed: “perf(vk): small render-target images wait longer in the pool (64 MB), the collection skips …” (5 Dec 2026) [doc]. Quoted in research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://github.com/Sacrappy/HeyListen/blob/main/docs/SWITCHES.md

### Pages that changed

- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,262 games tested** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
- **Will Grand Theft Auto V Legacy run on my phone with GameNative? Results on 170 devices** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/
- **Grand Theft Auto V Enhanced - FEX-Emu Wiki** changed (the earlier text was not kept, so no line comparison) [doc] https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced
- **Grand Theft Auto V** changed (the earlier text was not kept, so no line comparison) [report] https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V
- **Recomps — Recompendium** changed (the earlier text was not kept, so no line comparison) [report] https://recompendium.com/en/recomps/

### Issues and pull requests that match our questions

- **Banana Native** #843 “Vulkan replay: evicted images' pool slots get a zero placeholder, and their destroy waits for pending reads” (open, 5 Dec 2026) [report] · matches qualcomm-driver, "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/843
- **Banana Native** #845 “Docs: Ocarina of Time follow-up to #701: Turnip R3 against Banners-AIO, driver lines name the AYN Odin 3 Ultra, #267's …” (open, 5 Dec 2026) [report] · matches "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/845
- **Banana Native** #846 “vk\_android: Keep GPU clock up is the floor only on host-DCVS KGSL” (open, 5 Dec 2026) [report] · matches heat, "GPU clock" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/846
- **GameNative proton-wine** #160 “ntdll: Ignore attempts to set reserved CPSR bits.” (open, 5 Dec 2026) [report] · matches adreno-830, "FEX", "SSBS" https://github.com/GameNative/proton-wine/pull/160
- **Dolphin** #15089 “AudioCommon: Remove OpenSLESStream in favor of just using Cubeb on Android.” (open, 5 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/15089
- **recompia** #1188 “Game crash after reaching below hyrule castle in the beginning and crash just looped.” (open, 5 Dec 2026) [report] · matches heat https://github.com/Dittobyte/Recompia/issues/1188

### Commits that match our words

- **Banana Native** commit 57b47eb5946e “Preserve encoded sRGB colors in Android frame generation” (4 Dec 2026) [doc] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/57b47eb5946e55df0c1b1d648bc2e18e0b2f9dbb
- **Banana Native** commit 429d03826a3f “Merge pull request 'Preserve encoded sRGB colors in Android frame generation' (#836) from …” (4 Dec 2026) [doc] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/429d03826a3f6e2ec5669ced14575ba672efbe38

### News

- GamingOnLinux: “Epic Games Launcher Preview for Linux adds in GE-Proton 11-14” (5 Dec 2026) [lead] · translation https://www.gamingonlinux.com/2026/12/epic-games-launcher-preview-for-linux-adds-in-ge-proton-11-14/
- GamingOnLinux: “VKD3D-Proton version 3.2 out now, should enable more new games to "just work"” (4 Dec 2026) [lead] · translation https://www.gamingonlinux.com/2026/12/vkd3d-proton-version-3-2-out-now-should-enable-more-new-games-to-just-work/

## 4 December 2026

### Needs a look

- **Wick3dPhant0m/BananaNativeFork** is gone: https://git.eden-emu.dev/Wick3dPhant0m/BananaNativeFork answers HTTP 404. The research cites it 1 times [doc]
- **NotRexed/Hookshot** is gone: https://github.com/NotRexed/Hookshot answers HTTP 404. The research cites it 2 times [doc]
- **ravindu644/-android_kernel_sm_s931b** was archived (read-only): no more releases or fixes will come from it. https://github.com/ravindu644/-android_kernel_sm_s931b [doc]
- **Rinto02/RE5-Android-Recomp** is gone: https://github.com/Rinto02/RE5-Android-Recomp answers HTTP 404. The research cites it 1 times [doc]
- **shamonj03/BananaNative** is gone: https://github.com/shamonj03/BananaNative answers HTTP 404. The research cites it 1 times [doc]
- **slickdaddyy/gamehub-oss** was archived (read-only): no more releases or fixes will come from it. https://github.com/slickdaddyy/gamehub-oss [doc]
- **Sporif/dxvk-async** was archived (read-only): no more releases or fixes will come from it. https://github.com/Sporif/dxvk-async [doc]
- **whitebelyash/freedreno_turnip-CI** has moved: https://github.com/whitebelyash/freedreno_turnip-CI now answers as **whitebelyash/AdrenoToolsDrivers**. Update the registry and the citations [doc]
- **whitebelyash/mesa-tu8** was archived (read-only): no more releases or fixes will come from it. https://github.com/whitebelyash/mesa-tu8 [doc]
- **wiki/doitsujin** is gone: https://github.com/wiki/doitsujin answers HTTP 404. The research cites it 1 times [doc]
- **WinNative-Emu/Components** was archived (read-only): no more releases or fixes will come from it. https://github.com/WinNative-Emu/Components [doc]
- **WinNative-Emu/Drivers** was archived (read-only): no more releases or fixes will come from it. https://github.com/WinNative-Emu/Drivers [doc]
- **WinNative-Emu/WinNative** was archived (read-only): no more releases or fixes will come from it. https://github.com/WinNative-Emu/WinNative [doc]
- **xlulx/DroidDeck-Proton** is gone: https://github.com/xlulx/DroidDeck-Proton answers HTTP 404. The research cites it 1 times [doc]
- **zFitness/nx2androidX** has moved: https://github.com/zFitness/nx2androidX now answers as **zFitness/nx2arm**. Update the registry and the citations [doc]
- **GameNative** has 1 release newer than the research knows (v1.4.1, 25 Nov 2026): v1.4.2-prerelease (3 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2-prerelease
  - *Why it matters:* The kit's four GameNative patches apply to master c1dc119: rebase them and rebuild GameNative F7. Read the notes for the FPS limiter, the adaptive cap, power control, the Samsung SDK and anything about Activation Required (STATE open item 3, open item 4).
- **GameNative proton-wine** has 5 releases newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026): proton-11.0-3-20261203 (3 Dec 2026), proton-11.0-3-20261201 (1 Dec 2026), proton-11.0-3-20261130 (30 Nov 2026), proton-11.0-3-20261127 (27 Nov 2026), proton-11.0-3-20261126 (26 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261203
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build).
- **FEX** has 1 release newer than the research knows (FEX-2611): FEX-2611.1 (11 Nov 2026) [doc] https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1
  - *Why it matters:* GameNative bundles its own FEX builds: a FEX release reaches the phone through a GameNative release. A/B items for GTA V (kit manifest gtav-legacy).
- **fex-k1r0h** has moved: https://github.com/K1r0h/FEX now answers as **K1r0h/FEX-xla**. Update the registry and the citations [doc]
- **android/adpf-unreal-plugin** was archived (read-only): no more releases or fixes will come from it. https://github.com/android/adpf-unreal-plugin [doc]
- **aosp-mirror/platform_build** was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_build [doc]
- **aosp-mirror/platform_frameworks_base** was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_frameworks_base [doc]
- **aosp-mirror/platform_packages_apps_Settings** was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_packages_apps_Settings [doc]
- **aosp-mirror/platform_system_core** was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_system_core [doc]
- **catapult-project/catapult** was archived (read-only): no more releases or fixes will come from it. https://github.com/catapult-project/catapult [doc]
- **crueter/GameHub-8Elite-Drivers** has moved: https://github.com/crueter/GameHub-8Elite-Drivers now answers as **eden-emulator/GameHub-8Elite-Drivers**. Update the registry and the citations [doc]
- **gamehublite/gamehub-oss** has moved: https://github.com/gamehublite/gamehub-oss now answers as **slickdaddyy/gamehub-oss**. Update the registry and the citations [doc]
- **gamehublite/gamehub-oss** was archived (read-only): no more releases or fixes will come from it. https://github.com/gamehublite/gamehub-oss [doc]

### Vendor channels

- First reading: Samsung lists SM-F966U1 (USC): **F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2**, Android 17 [vendor]. Compare with the phone's own build (Settings › About phone › Software information)
  - *Why it matters:* STATE: do not update until a cool-start baseline exists. Updates are one-way, and a new GPU driver empties Banana Native's pipeline cache. Before any update, read the new build's Android version and driver, and run report 12's run A on the current firmware first.
- First reading: Samsung lists SM-F966U1 (XAA): **F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2**, Android 17 [vendor]. Compare with the phone's own build (Settings › About phone › Software information)
  - *Why it matters:* STATE: do not update until a cool-start baseline exists. Updates are one-way, and a new GPU driver empties Banana Native's pipeline cache. Before any update, read the new build's Android version and driver, and run report 12's run A on the current firmware first.

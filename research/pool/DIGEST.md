# Source pool: what changed

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

Newest first. The pool reads every source the research relies on and lists what changed, so it is here when you next open the repository. It never edits STATE.md or a report: check a change, then update them (and bump `known` in [registry/projects.yaml](registry/projects.yaml) when a report takes in a new release).

Labels: **[doc]** a project's own release, merge, tag or file · **[vendor]** a company's own channel · **[report]** an issue, an unmerged pull request or a user page, not checked · **[lead]** press, not opened.

**Last change found:** 26 Dec 2026. **What is read:** 281 projects (3 daily, 32 weekly, 246 monthly), 23 pages, 8 news feeds, 1 firmware listing, 2 Steam news, and 1390 other cited pages once a month; 3 projects and 3 pages on sites that refuse automated reading are listed to check by hand. Folders: [projects/](projects/README.md) · [pages/](pages/README.md) · [news/](news/README.md) · [vendor/](vendor/README.md) · [links/](links/README.md) · [data/](data/).

## Sources that could not be read

- **Ph42oN/dxvk-gplasync** (gitlab.com/Ph42oN/dxvk-gplasync): robots.txt asks crawlers not to read it; never read yet
- news feed **Sammy Fans**: the site blocks automated reading; last read 20 Dec 2026

## 26 December 2026

### Needs a look

- **GameNative** released **v1.4.3-prerelease** (pre-release) (25 Dec 2026) · newer than the research knows (v1.4.1, 25 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.3-prerelease
  - *Why it matters:* The kit's four GameNative patches apply to master c1dc119: rebase them and rebuild GameNative F7. Read the notes for the FPS limiter, the adaptive cap, power control, the Samsung SDK and anything about Activation Required (STATE open item 3, open item 4).
- **GameNative proton-wine** released **proton-11.0-3-20261226** “Proton Wine 11.0-3 (proton-11.0-3-20261226)” (26 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261226
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (2 lines added, 2 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 26, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - On the Samsung Galaxy Z Fold7, 1,080 of 1,270 games with enough data (85%) are rated Great or Works; 148 are Unreliable and 42 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 25, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - On the Samsung Galaxy Z Fold7, 1,080 of 1,270 games with enough data (85%) are rated Great or Works; 149 are Unreliable and 41 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,270 games tested** changed (7 lines added, 7 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,080 of 1,270 games with enough data (85%) are rated Great or Works; 148 are Unreliable and 42 are Broken.
  - added: Based on 53,073 play sessions in the 180 days up to December 26, 2026, of which 43,430 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: - Cuphead ✔ Great
  - added: - Persona 5 Royal ✔ Great
  - added: - PUKEY GODDESS SHOT TRICK ✔ Great
  - added: On the Samsung Galaxy Z Fold7, 1,080 of 1,270 games with enough data (85%) are rated Great or Works; 148 are Unreliable and 42 are Broken. These are games people chose to try on the Samsung Galaxy Z …
  - added: Play-session data for the 180 days up to December 26, 2026 . Methodology
  - removed: On the Samsung Galaxy Z Fold7, 1,080 of 1,270 games with enough data (85%) are rated Great or Works; 149 are Unreliable and 41 are Broken.
  - removed: Based on 53,073 play sessions in the 180 days up to December 25, 2026, of which 43,430 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: - Cuphead ✔ Great
  - removed: - Persona 5 Royal ✔ Great
  - removed: - PUKEY GODDESS SHOT TRICK ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,080 of 1,270 games with enough data (85%) are rated Great or Works; 149 are Unreliable and 41 are Broken. These are games people chose to try on the Samsung Galaxy Z …
  - removed: Play-session data for the 180 days up to December 25, 2026 . Methodology
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).

### Merged lately

- **Banana Native** merged #1211 “Add Xenoblade Chronicles 2 - Nintendo Switch 2 Edition” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1211
- **Banana Native** merged #1217 “Keep mounted save roots writable and preserve unreadable swap journals” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1217
- **Banana Native** merged #1218 “Android input: correct persistent gyroscope clock lag after sleep” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1218
- **Banana Native** merged #1219 “Movies: separate CPU video output indices from decoder lookahead” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1219
- **Banana Native** merged #1220 “Super Mario Odyssey: verify initialization and scene stores before patching” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1220
- **Banana Native** merged #1221 “Vulkan: wait for single-invocation buffer writers during async compilation” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1221
- **Banana Native** merged #1222 “Vulkan: expand direct NVN quad strips into triangle lists” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1222
- **Banana Native** merged #1203 “host: loopback TCP sockets work offline (Star Fox crashes at start)” (26 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1203
- **Banana Native** merged #1223 “Speed up Android shader preparation and prewarm Vulkan pipelines during loading” (26 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1223
- **Banana Native** merged #1225 “Mario Kart World on Android: fix slow motion, flickering haze, fog tiles and missing map layers” (26 Dec 2026) [doc] · matches "flicker" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1225
- **Banana Native** merged #1226 “Add experimental Sifu, Moomin and DreadOut profiles and register Hades II 1.0.141667” (26 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1226
- **Banana Native** merged #1227 “Add experimental Arkham Asylum, Arkham City, Spiritfarer and Woodo profiles” (26 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1227
- **Banana Native** merged #1228 “Register eight additional Switch game builds in existing Android profiles” (26 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1228
- **Banana Native** merged #1229 “Register BALL x PIT, Silksong, Outer Wilds and Pikmin 4 updates with independent shader scans” (26 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1229
- **GameNative** merged #2651 “Driver version list: only the drivers for the device's GPU” (24 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2651
- **GameNative** merged #2674 “Steam Controller: gyro conversion styles, Dots per 360 and button chords” (24 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2674
- **GameNative** merged #2691 “feat: in-game keyboard supports other languages and lifts the input box above the keyboard” (24 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2691
- **GameNative** merged #2699 “Restore Wine's d3d10/d3d10\_1 when applying DXVK (stale 1.x d3d10.dll breaks DXVK 2.x)” (24 Dec 2026) [doc] · matches "D3D12" https://github.com/utkarshdalal/GameNative/pull/2699
- **GameNative** merged #2702 “Bump version to 1.4.3-prerelease” (25 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2702
- **GameNative proton-wine** merged #192 “android: skip the case walk for a name absent from a case-folding volume” (26 Dec 2026) [doc] https://github.com/GameNative/proton-wine/pull/192
- **GameNative proton-wine** merged #193 “android: scope the case-insensitive lookup shortcut to the case-folding volume” (26 Dec 2026) [doc] https://github.com/GameNative/proton-wine/pull/193

### Quoted code that changed

- **Banana Native** `wiki/First-Start-and-Prepare.md` (android) changed: “launcher: redesign the screens, the texts and the controller navigation” (23 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/First-Start-and-Prepare.md
- **Banana Native** `wiki/Game-Zelda-Ocarina-of-Time.md` (android) changed: “launcher: redesign the screens, the texts and the controller navigation” (23 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md
- **Banana Native** `wiki/Getting-Higher-FPS.md` (android) changed: “launcher: redesign the screens, the texts and the controller navigation” (23 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Getting-Higher-FPS.md
- **Banana Native** `wiki/Heat-and-Battery.md` (android) changed: “launcher: redesign the screens, the texts and the controller navigation” (23 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Heat-and-Battery.md
- **Banana Native** `wiki/Live-Shader-Building.md` (android) changed: “Group Settings into clear sections, tag changed game settings and make Reset cover all of them” (24 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Live-Shader-Building.md
- **Banana Native** `wiki/Settings-Advanced.md` (android) changed: “Keep every Settings section in sight and list all advanced switches by area” (24 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/06-memory-and-platform-stability.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Settings-Advanced.md
- **Banana Native** `wiki/Settings-Game.md` (android) changed: “Group Settings into clear sections, tag changed game settings and make Reset cover all of them” (24 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Settings-Game.md
- **Banana Native** `wiki/Settings-Overview.md` (android) changed: “Group Settings into clear sections, tag changed game settings and make Reset cover all of them” (24 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Settings-Overview.md
- **Banana Native** `wiki/Settings-Performance.md` (android) changed: “Group Settings into clear sections, tag changed game settings and make Reset cover all of them” (24 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Settings-Performance.md
- **Banana Native** `wiki/Side-Panel-In-Game.md` (android) changed: “Group Settings into clear sections, tag changed game settings and make Reset cover all of them” (24 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Side-Panel-In-Game.md
- **Banana Native** `wiki/Updates.md` (android) changed: “Group Settings into clear sections, tag changed game settings and make Reset cover all of them” (24 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Updates.md
- **GameNative** `app/build.gradle.kts` (master) changed: “Bump version to 1.4.3-prerelease (#2702)” (25 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/build.gradle.kts
- **GameNative** `app/src/main/java/app/gamenative/PrefManager.kt` (master) changed: “Fix the top crash and ANR clusters from Android vitals (1.4.2) (#2687)” (22 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/04-gta-v-in-gamenative.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/PrefManager.kt
- **GameNative** `app/src/main/java/app/gamenative/display/GameNativeDrm.kt` (master) changed: “feat: in-game keyboard supports other languages and lifts the input box above the keyboard (#2691)” (24 Dec 2026) [doc]. Quoted in research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/display/GameNativeDrm.kt
- **GameNative** `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` (master) changed: “Restore Wine's d3d10/d3d10\_1 before applying DXVK (#2699)” (24 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt
- **GameNative** `app/src/main/java/app/gamenative/utils/BestConfigService.kt` (master) changed: “Component updates: logic for moving containers to the newest builds (#2681)” (22 Dec 2026) [doc]. Quoted in research/fps/notes/gap-gtav-enhanced.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/BestConfigService.kt
- **GameNative** `app/src/main/java/app/gamenative/utils/ContainerUtils.kt` (master) changed: “Proton 11.0-3 ARM64ec rebuild 11: manifest entry and default for new containers (#2700)” (24 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt
- **GameNative** `app/src/main/java/app/gamenative/utils/SessionReport.kt` (master) changed: “Fix Android 8 game launch crash from API 29 thermal listener (#2675)” (23 Dec 2026) [doc]. Quoted in research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/SessionReport.kt
- **GameNative** `app/src/main/java/com/winlator/container/Container.java` (master) changed: “Fix the top crash and ANR clusters from Android vitals (1.4.2) (#2687)” (22 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/container/Container.java
- **GameNative** `app/src/main/java/com/winlator/core/DefaultVersion.java` (master) changed: “Default FEX: 2611-gn-14 (#2678)” (22 Dec 2026) [doc]. Quoted in research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/core/DefaultVersion.java
- **GameNative** `app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java` (master) changed: “Fix the top crash and ANR clusters from Android vitals (1.4.2) (#2687)” (22 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java
- **GameNative** `app/src/main/res/values/strings.xml` (master) changed: “Component updates: logic for moving containers to the newest builds (#2681)” (22 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/custom-drivers.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml
- **GameNative** `manifest.json` (master) changed: “Driver version list: only the drivers for the device's GPU (#2651)” (24 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md, research/upstream-dxvk/sources.md. https://github.com/utkarshdalal/GameNative/blob/master/manifest.json

### Pages that changed

- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (2 lines added, 2 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: Based on 8,285 play sessions in the 180 days up to December 26, 2026, of which 4,409 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: Play-session data for the 180 days up to December 26, 2026 . Methodology
  - removed: Based on 8,285 play sessions in the 180 days up to December 25, 2026, of which 4,409 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: Play-session data for the 180 days up to December 25, 2026 . Methodology

### Issues and pull requests that match our questions

- **Banana Native** #1224 “android/lsfg: validate picked Lossless.dll before replacing the working copy” (open, 26 Dec 2026) [report] · matches frame-generation https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1224
- **GameNative proton-wine** #189 “ntdll: report prolonged NW.js renderer waits and critical section recovery for Ambrosia” (open, 25 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/189
- **GameNative proton-wine** #194 “opengl32: stream oversized Arkanoid atlases on 8K contexts and log submission” (open, 26 Dec 2026) [report] · matches "arm64ec" https://github.com/GameNative/proton-wine/pull/194
- **GameNative proton-wine** #195 “ntdll: Recheck contended critical section handoffs in Ambrosia’s 32-bit NW.js renderer” (open, 26 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/195
- **GameNative proton-wine** #197 “mfreadwrite: Limit Silksong system-memory fallback to D3D11 shader resource video” (open, 26 Dec 2026) [report] · matches "arm64ec" https://github.com/GameNative/proton-wine/pull/197

## 25 December 2026

### Needs a look

- **Banana Native** merged #1201 “Android: export Vulkan pipeline lists and prewarm known draws before play” (24 Dec 2026) [doc] · matches qualcomm-driver, "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1201
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (4 lines added, 4 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 25, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,776 of 5,456 sessions ( 69% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 100 of 193 devices with enough data (52%); it is Unreliable on 89 and Broken on 4. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,080 of 1,270 games with enough data (85%) are rated Great or Works; 149 are Unreliable and 41 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 24, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,746 of 5,425 sessions ( 69% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 98 of 193 devices with enough data (51%); it is Unreliable on 91 and Broken on 4. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,077 of 1,269 games with enough data (85%) are rated Great or Works; 150 are Unreliable and 42 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,270 games tested** changed (50 lines added, 50 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,080 of 1,270 games with enough data (85%) are rated Great or Works; 149 are Unreliable and 41 are Broken.
  - added: Based on 53,073 play sessions in the 180 days up to December 25, 2026, of which 43,430 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 190 in total.
  - added: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 150 of 274 sessions playable ( 55% )
  - added: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 29 of 105 sessions playable ( 28% )
  - added: - Dishonored ! Unreliable · 30 of 69 sessions playable ( 43% )
  - added: - Blasphemous ✔ Great
  - added: - Undertale ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,077 of 1,269 games with enough data (85%) are rated Great or Works; 150 are Unreliable and 42 are Broken.
  - removed: Based on 52,938 play sessions in the 180 days up to December 24, 2026, of which 43,289 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 192 in total.
  - removed: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 151 of 275 sessions playable ( 55% )
  - removed: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 33 of 112 sessions playable ( 29% )
  - removed: - Dishonored ! Unreliable · 31 of 70 sessions playable ( 44% )
  - removed: - Blasphemous ✔ Great
  - removed: - Undertale ✔ Great
  - … and 84 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (27 lines added, 27 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 59 of 168 devices with enough data (35%); it is Unreliable on 102 and Broken on 7.
  - added: Based on 8,285 play sessions in the 180 days up to December 25, 2026, of which 4,409 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,062 \| 55% \| 46 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 440 \| 69% \| 43 \|
  - added: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 154 \| 59% \| 59 \|
  - added: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 149 \| 65% \| 58 \|
  - added: \| Samsung SM-F971B · Adreno 840 \| Unreliable \| 134 \| 48% \| 50 \|
  - added: \| nubia NX789J · Adreno 830 \| Works \| 112 \| 58% \| 56 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 58 of 168 devices with enough data (35%); it is Unreliable on 103 and Broken on 7.
  - removed: Based on 8,274 play sessions in the 180 days up to December 24, 2026, of which 4,387 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,069 \| 55% \| 46 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 428 \| 68% \| 42 \|
  - removed: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 159 \| 64% \| 58 \|
  - removed: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 158 \| 58% \| 59 \|
  - removed: \| Samsung SM-F971B · Adreno 840 \| Unreliable \| 130 \| 46% \| 49 \|
  - removed: \| nubia NX789J · Adreno 830 \| Works \| 114 \| 59% \| 56 \|
  - … and 38 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #1208 “Android: import RomFS and DLC mod packs and convert selected Mario Kart mods” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1208
- **Banana Native** merged #1209 “Android: support build-matched IPS, IPS32 and PCHTXT mods” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1209
- **Banana Native** merged #1207 “Super Mario Odyssey: InitSystem finishes before the opening scene starts (crash without a save)” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1207
- **Banana Native** merged #1213 “Android Vulkan: preserve per-vertex ClipDistance in mesh emulation” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1213
- **Banana Native** merged #1214 “Prepare job ownership, and Vulkan and font fixes for Pokopia and Kirby” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1214
- **Banana Native** merged #1215 “Fix game volume on AYN Thor when holding the second screen” (25 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1215

### Quoted code that changed

- **Banana Native** `README.md` (android) changed: “04009B802881A000: Mewgenics is Supported, from 8 GB of RAM” (23 Dec 2026) [doc]. Quoted in research/13-banana-native/design-patterns-and-engines/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/README.md
- **Banana Native** `android` (android) changed: “Keep game volume on the main display when holding the second screen” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/13-banana-native/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android
- **Banana Native** `android/GUI.md` (android) changed: “Keep every Settings section in sight and list all advanced switches by area” (24 Dec 2026) [doc]. Quoted in research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/GUI.md
- **Banana Native** `android/README.md` (android) changed: “Keep pipeline progress and Skip available with startup logging” (24 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/verification/cross-android17-platform.verify.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/README.md
- **Banana Native** `android/SHADERS.md` (android) changed: “Android: reject incompatible shader libraries after a small first batch” (23 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/SHADERS.md
- **Banana Native** `android/TESTING.md` (android) changed: “Group Settings into clear sections, tag changed game settings and make Reset cover all of them” (24 Dec 2026) [doc]. Quoted in research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/TESTING.md
- **Banana Native** `android/app/src/main/AndroidManifest.xml` (android) changed: “Keep game volume on the main display when holding the second screen” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/verification/cross-pacing-measurement.verify.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/AndroidManifest.xml
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/GameActivity.java` (android) changed: “Merge pull request 'Android: export Vulkan pipeline lists and prewarm known draws before play' …” (24 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/GameActivity.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/Prefs.java` (android) changed: “Group Settings into clear sections, tag changed game settings and make Reset cover all of them” (24 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/Prefs.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/Readiness.java` (android) changed: “Android: invite experimental game feedback and preview compatibility reports” (22 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/Readiness.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/SidePanel.java` (android) changed: “Android: fit controller focus rings to controls and leave room for choice labels” (24 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/SidePanel.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/SkipNotice.java` (android) changed: “launcher: redesign the screens, the texts and the controller navigation” (23 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/SkipNotice.java
- **Banana Native** `android/app/src/main/res/values/strings.xml` (android) changed: “Merge pull request 'Android: export Vulkan pipeline lists and prewarm known draws before play' …” (24 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/res/values/strings.xml
- **Banana Native** `dm/games/0400486024DEC000` (android) changed: “Kirby, Pokopia: small block-linear targets are copied back into placed memory, and the font engine …” (25 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000
- **Banana Native** `dm/games/0400486024DEC000/README.md` (android) changed: “Kirby, Pokopia: small block-linear targets are copied back into placed memory, and the font engine …” (25 Dec 2026) [doc]. Quoted in research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md
- **Banana Native** `dm/games/0400486024DEC000/game.tsv` (android) changed: “Android: compensate for lower frame rates in Mario Kart World, Wonder and Sports Resort” (23 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/game.tsv
- **Banana Native** `dm/games/README.md` (android) changed: “Keep pipeline timings paired across rebuilds and exclude patched launches” (24 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/README.md
- **Banana Native** `dm/gfx/vk_android/vka_draw.c` (android) changed: “Vulkan: bind buffer textures that start between two aligned offsets (Qualcomm's driver)” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_draw.c
- **Banana Native** `dm/gfx/vk_android/vka_exec.c` (android) changed: “Keep mesh output alive through replay and freeze each batch’s dispatch count” (23 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_exec.c
- **Banana Native** `dm/gfx/vk_android/vka_memu.c` (android) changed: “Vulkan: preserve up to eight clip distances in compute mesh draws” (25 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_memu.c
- **Banana Native** `dm/gfx/vk_android/vka_memu_draw.inc` (android) changed: “Bind mesh helpers with descriptor sets on older Qualcomm drivers” (23 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_memu_draw.inc
- **Banana Native** `dm/gfx/vk_android/vka_present.c` (android) changed: “linux: the compiling-shaders screen submits only what was recorded” (22 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_present.c
- **Banana Native** `dm/gfx/vk_android/vka_pso.c` (android) changed: “Vulkan: bind buffer textures that start between two aligned offsets (Qualcomm's driver)” (25 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_pso.c
- **Banana Native** `dm/gfx/vk_android/vka_psogate.h` (android) changed: “Android: export Vulkan pipeline lists and prewarm known draws before play” (24 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_psogate.h
- **Banana Native** `dm/gfx/vk_android/vka_qsched.h` (android) changed: “Vulkan: exclude startup pipeline preparation from GPU queue wait timeouts” (22 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_qsched.h
- **Banana Native** `dm/gfx/vk_android/vka_tex.c` (android) changed: “Kirby, Pokopia: small block-linear targets are copied back into placed memory, and the font engine …” (25 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_tex.c
- **Banana Native** `dm/gfx/vk_android/vka_worker.c` (android) changed: “Vulkan indexes synchronization records while flattening submissions” (23 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_worker.c
- **Banana Native** `dm/host/hle_fs.c` (android) changed: “FS: dispatch file operations on SDK-owned RAM disks to their owner” (22 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/host/hle_fs.c
- **Banana Native** `docs/advanced_settings.tsv` (android) changed: “Vulkan: bind buffer textures that start between two aligned offsets (Qualcomm's driver)” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv
- **Banana Native** `docs/agents/symptoms.md` (android) changed: “Keep game volume on the main display when holding the second screen” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md
- **Banana Native** `docs/env_switches.tsv` (android) changed: “Vulkan: bind buffer textures that start between two aligned offsets (Qualcomm's driver)” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv
- **Banana Native** `docs/reference/frame-rate.md` (android) changed: “Reserve display refreshes for movie frames in LSFG and Native FG” (23 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-pacing-measurement.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/frame-rate.md
- **Banana Native** `docs/reference/memory.md` (android) changed: “Keep game volume on the main display when holding the second screen” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md
- **Banana Native** `docs/reference/movies.md` (android) changed: “Run movie decoder entry points on the host stack” (22 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/movies.md
- **Banana Native** `docs/reference/nvn-objects.md` (android) changed: “Vulkan indexes synchronization records while flattening submissions” (23 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md
- **Banana Native** `docs/reference/packing.md` (android) changed: “Prepare: a job belongs to the app that made it, and a finished one is not paused by the game it …” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/packing.md
- **Banana Native** `docs/reference/rendering.md` (android) changed: “Vulkan: bind buffer textures that start between two aligned offsets (Qualcomm's driver)” (25 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md
- **Banana Native** `docs/reference/services.md` (android) changed: “Android: follow the active controller’s button mapping in the in-game menu” (23 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/services.md
- **Banana Native** `docs/reference/shaders.md` (android) changed: “Android: reject incompatible shader libraries after a small first batch” (23 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md
- **Banana Native** `docs/reference/threads.md` (android) changed: “Kirby, Pokopia: small block-linear targets are copied back into placed memory, and the font engine …” (25 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/threads.md

### Issues and pull requests that match our questions

- **Banana Native** #1212 “Audio? Got non on preview 0.4.0” (open, 25 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1212

## 24 December 2026

### Needs a look

- **Banana Native** merged #1176 “Host parks exact 20 µs sleeps and recognizes repeating yield sites” (23 Dec 2026) [doc] · matches frame-cap https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1176
  - *Why it matters:* Rule frame-cap: STATE decisions: GTA V capped at 30 from the first minute with GameNative's limiter; Ocarina's only real caps are 60, 30 and 20.
- **GameNative** merged #2700 “Proton 11.0-3 ARM64ec rebuild 11: manifest entry and default for new containers” (24 Dec 2026) [doc] · matches adreno-830, windows-arm, "Adreno 830", "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2700
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** released **proton-11.0-3-20261224** “Proton Wine 11.0-3 (proton-11.0-3-20261224)” (24 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261224
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Wine** tagged **wine-12.0-rc3** (18 Dec 2026) [doc] https://github.com/wine-mirror/wine/releases/tag/wine-12.0-rc3
  - *Why it matters:* Patch 0001 (the lowercase drive letter) is a real Wine bug not yet sent upstream (STATE open item 4). Watch for the same fix landing.
- **Banners-Turnip** released **v27.0.0-20261222-r3** “Turnip v27.0.0-20261222-r3” (22 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261222-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261222-r4** “Turnip v27.0.0-20261222-r4” (22 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261222-r4
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed.
- **Banners-Turnip** released **v27.0.0-20261223** “Turnip v27.0.0-20261223” (23 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261223
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261223-r2** “Turnip v27.0.0-20261223-r2” (23 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261223-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261223-r3** “Turnip v27.0.0-20261223-r3” (23 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261223-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261223-r4** “Turnip v27.0.0-20261223-r4” (23 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261223-r4
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261223-r5** “Turnip v27.0.0-20261223-r5” (23 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261223-r5
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261224** “Turnip v27.0.0-20261224” (24 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261224
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261224-r2** “Turnip v27.0.0-20261224-r2” (24 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261224-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261224-r3** “Turnip v27.0.0-20261224-r3” (24 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261224-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **droiddeck-drivers** released **DD-Turnip-v1.8.0** “DD-Turnip v1.8.0” (18 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.8.0
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **droiddeck-drivers** released **DD-Turnip-v1.9.0** (pre-release) “DD-Turnip v1.9.0” (24 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.9.0
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **droiddeck-drivers** merged #64 “tu: keep an eighth of RAM out of the memory budget” (24 Dec 2026) [doc] · matches adreno-830, d3d12-arm https://github.com/Droid-Deck/Drivers/pull/64
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule d3d12-arm: GTA V Enhanced runs through vkd3d-proton on ARM64EC (kit/wine/ENHANCED.md).
- **swap2-native** released **v0.2.6-beta** (pre-release) “Swap2-Native 0.2.6-beta” (17 Dec 2026) [doc] https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.6-beta
  - *Why it matters:* read in source for report 11's fact-check (commit 7325c22)
- **swap2-native** released **v0.2.7-beta** (pre-release) “Swap2-Native 0.2.7-beta” (18 Dec 2026) [doc] https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.7-beta
  - *Why it matters:* read in source for report 11's fact-check (commit 7325c22)
- **recompia** released **v0.25.7** “Recompia 0.25.7 (build C: Cetus Hotfix a7)” (18 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.7
- **recompia** released **v0.25.8** “Recompia 0.25.8 (build C: Chupacabra Hotfix a8)” (19 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.8
- **recompia** released **v0.25.9** “Recompia 0.25.9 (build C: Curupira Hotfix a9)” (20 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.9
- **recompia** released **v0.25.10** “Recompia 0.25.10 (build C: Cyclops Hotfix a10)” (21 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.10
- **recompia** released **v0.25.11** “Recompia 0.25.11 (build C: Cerberus Hotfix a11)” (22 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.11
  - *Why it matters:* Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **recompia** merged #1339 “Android: say so when a custom GPU driver does not load” (19 Dec 2026) [doc] · matches qualcomm-driver https://github.com/Dittobyte/Recompia/pull/1339
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **recompia** merged #1410 “Android: FSR 3 as an Upscaler choice for powerful phones” (22 Dec 2026) [doc] · matches frame-generation https://github.com/Dittobyte/Recompia/pull/1410
  - *Why it matters:* Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **recompia** merged #1413 “SGSR 2: sharpening in sqrt space, fewer passes, opt-in exact still-camera test” (22 Dec 2026) [doc] · matches frame-generation https://github.com/Dittobyte/Recompia/pull/1413
  - *Why it matters:* Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **recompia** merged #1422 “Present timing on phones: use VK\_KHR\_present\_wait2 when VK\_KHR\_present\_wait is missing” (23 Dec 2026) [doc] · matches qualcomm-driver https://github.com/Dittobyte/Recompia/pull/1422
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **shipwright-ports** released **v9.3.3-ports.1** “Ship of Harkinian — 9.3.3-ports.1” (20 Dec 2026) [doc] https://github.com/linkzenic/Shipwright-Ports/releases/tag/v9.3.3-ports.1
- **roadrash64** released **v1.5.2** “Road Rash 64 Recompiled v1.5.2” (21 Dec 2026) [doc] https://github.com/linkssy2/RoadRash64Recompiled/releases/tag/v1.5.2
- **lamborghini-recomp** merged #497 “refactor(controls): consolidate pedal bridges” (20 Dec 2026) [doc] · matches heat https://github.com/alondero/automobililamborghini-recomp/pull/497
  - *Why it matters:* Rule heat: Heat is the limit (report 12, FPS 02). GameNative patch 0001's heat step sits at headroom 0.80 until the phone's thresholds are read (STATE open item 1).
- **rexglue-sdk** released **nightly-20261219-98d64e9e** (pre-release) “Nightly 0.15.0-dev.g98d64e9e” (19 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261219-98d64e9e
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (6 lines added, 6 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7 : 183 of 264 play sessions ( 69% ) were playable , with a median of 32 FPS .
  - added: From sessions in the 180 days up to December 24, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,746 of 5,425 sessions ( 69% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 98 of 193 devices with enough data (51%); it is Unreliable on 91 and Broken on 4. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,077 of 1,269 games with enough data (85%) are rated Great or Works; 150 are Unreliable and 42 are Broken. All games on the Samsung Galaxy Z Fold7
  - added: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7: 183 of 264 sessions (69%) were playable, with a median of 32 FPS. A verdict can be worse than the …
  - removed: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7 : 184 of 265 play sessions ( 69% ) were playable , with a median of 32 FPS .
  - removed: From sessions in the 180 days up to December 23, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,725 of 5,397 sessions ( 69% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 96 of 192 devices with enough data (50%); it is Unreliable on 92 and Broken on 4. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,072 of 1,266 games with enough data (85%) are rated Great or Works; 150 are Unreliable and 44 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7: 184 of 265 sessions (69%) were playable, with a median of 32 FPS. A verdict can be worse than the …
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,269 games tested** changed (42 lines added, 42 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,077 of 1,269 games with enough data (85%) are rated Great or Works; 150 are Unreliable and 42 are Broken.
  - added: Based on 52,938 play sessions in the 180 days up to December 24, 2026, of which 43,289 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 192 in total.
  - added: - Grand Theft Auto V Legacy ! Unreliable · 183 of 264 sessions playable ( 69% )
  - added: - Project Zomboid ! Unreliable · 56 of 120 sessions playable ( 47% )
  - added: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 33 of 112 sessions playable ( 29% )
  - added: - The Elder Scrolls IV: Oblivion Game of the Year Edition (2009) ! Unreliable · 24 of 74 sessions playable ( 32% )
  - added: - Dishonored ! Unreliable · 31 of 70 sessions playable ( 44% )
  - removed: On the Samsung Galaxy Z Fold7, 1,072 of 1,266 games with enough data (85%) are rated Great or Works; 150 are Unreliable and 44 are Broken.
  - removed: Based on 52,880 play sessions in the 180 days up to December 23, 2026, of which 43,252 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 194 in total.
  - removed: - Grand Theft Auto V Legacy ! Unreliable · 184 of 265 sessions playable ( 69% )
  - removed: - Project Zomboid ! Unreliable · 57 of 121 sessions playable ( 47% )
  - removed: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 35 of 114 sessions playable ( 31% )
  - removed: - The Elder Scrolls IV: Oblivion Game of the Year Edition (2009) ! Unreliable · 29 of 79 sessions playable ( 37% )
  - removed: - Dishonored ! Unreliable · 32 of 71 sessions playable ( 45% )
  - … and 68 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (29 lines added, 30 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 58 of 168 devices with enough data (35%); it is Unreliable on 103 and Broken on 7.
  - added: Based on 8,274 play sessions in the 180 days up to December 24, 2026, of which 4,387 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: ## Grand Theft Auto V Enhanced by device (168)
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,069 \| 55% \| 46 \|
  - added: \| AYN Odin3 · Adreno 830 \| Unreliable \| 428 \| 59% \| 57 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 428 \| 68% \| 42 \|
  - added: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 228 \| 48% \| 48 \|
  - added: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 158 \| 58% \| 59 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 58 of 169 devices with enough data (34%); it is Unreliable on 104 and Broken on 7.
  - removed: Based on 8,251 play sessions in the 180 days up to December 23, 2026, of which 4,366 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Enhanced by device (169)
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,065 \| 55% \| 48 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Unreliable \| 429 \| 59% \| 57 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 412 \| 67% \| 39 \|
  - removed: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 226 \| 47% \| 49 \|
  - removed: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 159 \| 58% \| 59 \|
  - … and 43 more lines
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.
- **Will Grand Theft Auto V Legacy run on my phone with GameNative? Results on 193 devices** changed (100 lines added, 90 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/
  - added: It depends on the device. Grand Theft Auto V Legacy is rated Great or Works on 98 of 193 devices with enough data (51%); it is Unreliable on 91 and Broken on 4.
  - added: Based on 22,603 play sessions in the 180 days up to December 24, 2026, of which 14,865 (66%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: ## Grand Theft Auto V Legacy by device (193)
  - added: \| AYN Thor · Adreno 740 \| Works \| 4,801 \| 69% \| 32 \|
  - added: \| AYN Odin3 · Adreno 830 \| Works \| 2,832 \| 73% \| 32 \|
  - added: \| Retroid Pocket 6 · Adreno 740 \| Works \| 927 \| 65% \| 31 \|
  - added: \| Retroid Pocket Nova · Adreno 740 \| Great \| 865 \| 72% \| 33 \|
  - added: \| Samsung Galaxy S25 Ultra · Adreno 830 \| Works \| 729 \| 67% \| 31 \|
  - removed: It depends on the device. Grand Theft Auto V Legacy is rated Great or Works on 91 of 184 devices with enough data (49%); it is Unreliable on 90 and Broken on 3.
  - removed: Based on 21,278 play sessions in the 180 days up to December 17, 2026, of which 13,940 (66%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: ## Grand Theft Auto V Legacy by device (184)
  - removed: \| AYN Thor · Adreno 740 \| Works \| 4,571 \| 68% \| 32 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Works \| 2,646 \| 72% \| 32 \|
  - removed: \| Retroid Pocket 6 · Adreno 740 \| Works \| 841 \| 63% \| 31 \|
  - removed: \| Retroid Pocket Nova · Adreno 740 \| Great \| 793 \| 72% \| 34 \|
  - removed: \| Samsung Galaxy S25 Ultra · Adreno 830 \| Works \| 715 \| 68% \| 31 \|
  - … and 174 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **nxnative on Windows, Android or Switch 2? What Is Supported** changed (7 lines added, 7 removed) [report] https://nxnative.org/platforms/
  - added: Short answer: nxnative is Apple-only. It runs on iPhone 15 Pro or newer, M1 iPads and Apple silicon Macs, and the official build runs on a Mac (see community Windows IPA builders in Easy Builder). …
  - added: \| Windows / Linux \| Not supported by the official project; to build and sign iPhone/iPad packages on Windows or Linux without a Mac, see Easy Builder & Windows IPA builders , S2Arm (v0.8.3, Windows & …
  - added: \| Android \| Not supported by the official project; community options: DroidPlay Core (v0.8.14, formerly droidnative, 181 stars), an Android Vulkan port running Switch and Switch 2 games natively, and …
  - added: Apple, Windows, and Linux users can check S2Arm (v0.8.3, 5,120 stars, 197,837+ downloads), which keeps imported games in one iOS 18+ / macOS 15+ / Android (Beta) library app and supports Windows, …
  - added: The tested list contains 682 games, checked December 19, 2026. 66 of them are Switch 2 games: Animal Crossing: New Horizons – Nintendo Switch 2 Edition, Bravely Default Flying Fairy HD Remaster, …
  - added: Yes, on the Mac. As of December 19, 2026, 66 Switch 2 games are in the tested list: Animal Crossing: New Horizons – Nintendo Switch 2 Edition, Bravely Default Flying Fairy HD Remaster, Cyberpunk …
  - added: From the official READMEs, checked December 19, 2026. Back to the nxnative guide.
  - removed: Short answer: nxnative is Apple-only. It runs on iPhone 15 Pro or newer, M1 iPads and Apple silicon Macs, and the official build runs on a Mac (see community Windows IPA builders in Easy Builder). …
  - removed: \| Windows / Linux \| Not supported by the official project; to build and sign iPhone/iPad packages on Windows without a Mac, see Easy Builder & Windows IPA builders , S2Arm (v0.6.9, bundled with …
  - removed: \| Android \| Not supported by the official project; community options: DroidPlay Core (v0.8.13, formerly droidnative, 165 stars), an Android Vulkan port running Switch and Switch 2 games natively; see …
  - removed: Apple and Windows users can check S2Arm (v0.6.9, 3,871 stars, 88,360+ downloads), which keeps imported games in one iOS 18+ / macOS 15+ library app and includes a Windows launcher for building …
  - removed: The tested list contains 461 games, checked December 6, 2026. 25 of them are Switch 2 games: Cyberpunk 2077, Donkey Kong Bananza, Splatoon Raiders, Star Fox, Fast Fusion, Fire Emblem Fortune's Weave, …
  - removed: Yes, on the Mac. As of December 6, 2026, 25 Switch 2 games are in the tested list: Cyberpunk 2077, Donkey Kong Bananza, Splatoon Raiders, Star Fox, Fast Fusion, Fire Emblem Fortune's Weave, Hyrule …
  - removed: From the official READMEs, checked December 6, 2026. Back to the nxnative guide.
  - *Why it matters:* Rule ocarina-picture: Ocarina's picture problems (research/objects): the flicker A/B decides whether Keep cave walls stays on (STATE open item 2).

### Merged lately

- **Banana Native** merged #1174 “vulkan: write the pipeline cache in paced pieces during play” (23 Dec 2026) [doc] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1174
- **Banana Native** merged #1175 “Android Prepare compares shader maps one row at a time” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1175
- **Banana Native** merged #1177 “Tears of the Kingdom clears stale screen picks and matches inlined menu fades” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1177
- **Banana Native** merged #1178 “Vulkan indexes synchronization records while flattening submissions” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1178
- **Banana Native** merged #1179 “Android Prepare identifies empty compressed blocks after decoder failure” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1179
- **Banana Native** merged #1180 “Host routes POSIX operations on live virtual descriptors” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1180
- **Banana Native** merged #1181 “host: DM\_OPMODE takes the words handheld and docked” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1181
- **Banana Native** merged #1182 “linux: a settings file for each console's games” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1182
- **Banana Native** merged #1184 “Android: show the games' states sooner and keep the setup sheet's buttons in sight” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1184
- **Banana Native** merged #1185 “linux: add AAudioStream\_getXRunCount to the AAudio shim, so the host builds again” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1185
- **Banana Native** merged #1187 “Android: keep Home's tiles and the controller's place while its games are checked” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1187
- **Banana Native** merged #1190 “Android: match the in-game menu to the active controller’s buttons” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1190
- **Banana Native** merged #1191 “Android: speed up background checks of older shader libraries” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1191
- **Banana Native** merged #1192 “Android: cover the second built-in screen automatically under memory pressure” (24 Dec 2026) [doc] · matches "low memory" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1192
- **Banana Native** merged #1194 “Reuse game checks on Home, add Rescan games and suppress duplicate add notices” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1194
- **Banana Native** merged #1195 “Keep controller focus on enabled actions across launcher screens” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1195
- **Banana Native** merged #1196 “Keep setup actions visible and continue Play after preparation” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1196
- **Banana Native** merged #1197 “Reduce Fast Fusion race-entry memory on smaller devices and include missing particle shaders” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1197
- **Banana Native** merged #1198 “Retain Vulkan backing images while placeholder views are cached” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1198
- **Banana Native** merged #1199 “Expose second-screen controls and respond earlier to memory pressure” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1199
- **Banana Native** merged #1200 “Use the same viewport origin rounding for XC3 layout and target binds” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1200
- **Banana Native** merged #1202 “Organize Settings, mark per-game overrides and expand Reset to defaults” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1202
- **Banana Native** merged #1204 “Fast Prepare: identify version-exclusive shaders in Mario Kart 8 Deluxe and Pokémon Violet” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1204
- **Banana Native** merged #1205 “Android: dismiss loading on the first game frame and keep focus rings clear of labels” (24 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1205
- **GameNative** merged #2149 “Use Steam's root names for cloud keys and forget replaced entries” (23 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2149
- **GameNative** merged #2696 “System menu: opt in to the foundation API the release build rejects” (23 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2696
- **GameNative** merged #2697 “Steam Cloud: keep unchanged saves on a delta list, skip empty files in uploads” (23 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2697
- **GameNative** merged #2698 “Fix container launch on Android 18: read the process id without the blocked field” (24 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2698
- **GameNative proton-wine** merged #187 “win32u: generate an EDID for the virtual desktop monitor” (24 Dec 2026) [doc] https://github.com/GameNative/proton-wine/pull/187

### Quoted code that changed

- **DXVK** `src/util/config/config.cpp` (master) changed: “\[util\] Ignore default buffer lock range for Halo 2 Vista” (20 Dec 2026) [doc]. Quoted in research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/gtav-measurements.verify.md. https://github.com/doitsujin/dxvk/blob/master/src/util/config/config.cpp
- **Dolphin** `Source/Core/VideoCommon/VideoConfig.cpp` (master) changed: “VideoCommon: Check for bad StereoMode config value and fallback to StereoMode::Off.” (15 Dec 2026) [doc]. Quoted in research/adreno-830/notes/emulator-ecosystem.md. https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoConfig.cpp
- **stevenmxz-drivers** `CREDITS.md` (A8xx) changed: “turnip: add A8xx SP hysteresis and GMEM autotune bandwidth tweak for patched builds” (21 Dec 2026) [doc]. Quoted in research/fps/notes/ocarina-adreno830-driver-mesh.md, research/turnip-adreno830/sources.md. https://github.com/StevenMXZ/Adreno-Tools-Drivers/blob/A8xx/CREDITS.md
- **swap2-native** `dm/games/0400486024DEC000/README.md` (main) changed: “Android pools by parts: an ask across fresh parts grows one part over them” (24 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/ocarina-adreno830-driver-mesh.md, research/fps/notes/ocarina-measurements.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/fps/notes/verification/ocarina-measurements.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md
- **swap2-native** `docs/reference/memory.md` (main) changed: “Memory reference: part growing measured on the POCO” (24 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/memory.md
- **swap2-native** `docs/reference/nvn-objects.md` (main) changed: “Android GPU waits: a CPU wait gives the parks up only once the GPU is idle” (24 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/nvn-objects.md
- **heylisten** `docs/SWITCHES.md` (main) changed: “docs: switch lists regenerated (nn\_audio.c's lines moved by the saturation knee)” (18 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://github.com/Sacrappy/HeyListen/blob/main/docs/SWITCHES.md

### Pages that changed

- **Release Notes — The Mesa 3D Graphics Library latest documentation** changed (1 lines added, 0 removed) [doc] https://docs.mesa3d.org/relnotes.html
  - added: - 26.3.3 release notes

### Issues and pull requests that match our questions

- **Banana Native** #1193 “Kirby air riders” (open, 24 Dec 2026) [report] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1193
- **GameNative** #2169 “Re-arm controller rumble from the current shared-memory value” (open, 23 Dec 2026) [report] · matches "GTA" https://github.com/utkarshdalal/GameNative/pull/2169
- **GameNative** #2699 “Restore Wine's d3d10/d3d10\_1 when applying DXVK (stale 1.x d3d10.dll breaks DXVK 2.x)” (open, 24 Dec 2026) [report] · matches "D3D12" https://github.com/utkarshdalal/GameNative/pull/2699
- **GameNative proton-wine** #188 “msvcrt: let a rethrow with no active exception propagate instead of dereferencing NULL” (open, 24 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/188
- **FEX** #5328 “\[Bug\] WoW Classic (\_anniversary\_) on Winlator+FEX: NoExec instruction in entry block then C0000005 storm” (open, 18 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/FEX-Emu/FEX/issues/5328
- **FEX** #6252 “\[Resident Evil Revelations 2\]: No controller input response” (closed, 23 Dec 2026) [report] · matches "Snapdragon" https://github.com/FEX-Emu/FEX/issues/6252
- **FEX** #6260 “Ace Combat 8: DirectX 12 with Shader Model 6.6 or higher is required to run this game” (open, 24 Dec 2026) [report] · matches d3d12-arm, "Snapdragon" https://github.com/FEX-Emu/FEX/issues/6260
- **Dolphin** #15137 “Android: Support XR glasses via external display output and full-res SBS” (open, 19 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/15137
- **Dolphin** #15143 “\[Android\] Remove deprecated, AndroidX-related Gradle flags” (open, 20 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/15143
- **Dolphin** #15150 “ArmCPUDetect: Detect FEAT\_AFP on Apple platforms” (open, 22 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/15150
- **swap2-native** #41 “\[DMSH\] Resident Evil Requiem (Switch 2): 164 reflection failures (\>64 bindings) and 5 mesh shader translation failures …” (open, 22 Dec 2026) [report] · matches adreno-830 https://github.com/mamcjr/Swap2-Native/issues/41
- **droidplay-core** #573 “fix(vk): add opt-in normalized reciprocal \<=FLT\_MIN guard (DM\_VK\_DIV\_GUARD)” (open, 23 Dec 2026) [report] · matches adreno-830 https://github.com/enjoyerofslop/droidplay-core/pull/573
- **droidplay-core** #574 “perf(vk): add opt-in 32/96 compute workgroup packer for wide-wave GPUs (DM\_SPV\_PACK\_WG)” (open, 23 Dec 2026) [report] · matches adreno-830 https://github.com/enjoyerofslop/droidplay-core/pull/574
- **recompia** #965 “\[Android\] Allow importing and selecting custom Vulkan drivers on Mali GPUs” (closed, 19 Dec 2026) [report] · matches qualcomm-driver https://github.com/Dittobyte/Recompia/issues/965
- **recompia** #508 “Research index: performance, graphics and compatibility findings (reference)” (closed, 21 Dec 2026) [report] · matches frame-cap https://github.com/Dittobyte/Recompia/issues/508
- **heylisten** #177 “fix(vk): the uniform-buffer snapshot copy is made for every binding by default” (open, 18 Dec 2026) [report] · matches ocarina-picture https://github.com/Sacrappy/HeyListen/pull/177
- **zelda64recomp-android** #4 “Unable to start the game - Snapdragon 8 elite” (closed, 23 Dec 2026) [report] · matches adreno-830 https://github.com/linkzenic/Zelda64Recomp-Android/issues/4
- **lamborghini-recomp** #154 “Tidy-up: dedupe pedal-bridge code and shared guest constants (throttle vs brake)” (closed, 20 Dec 2026) [report] · matches heat https://github.com/alondero/automobililamborghini-recomp/issues/154

### Commits that match our words

- **GameNative** commit dd22b79394f9 “Proton 11.0-3 ARM64ec rebuild 11: manifest entry and default for new containers (#2700)” (24 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/commit/dd22b79394f98fbf8a17b0f04b3985949c085d1f

## 23 December 2026

### Needs a look

- **Banana Native** merged #1153 “Vulkan: isolate texture scan results on Adreno” (22 Dec 2026) [doc] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1153
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **Banana Native** merged #1155 “Vulkan: restore Breath of the Wild shrine lighting on older Adreno drivers” (22 Dec 2026) [doc] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1155
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (3 lines added, 3 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 23, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,725 of 5,397 sessions ( 69% ) were playable.
  - added: - On the Samsung Galaxy Z Fold7, 1,072 of 1,266 games with enough data (85%) are rated Great or Works; 150 are Unreliable and 44 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 22, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,698 of 5,364 sessions ( 69% ) were playable.
  - removed: - On the Samsung Galaxy Z Fold7, 1,072 of 1,267 games with enough data (85%) are rated Great or Works; 152 are Unreliable and 43 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,266 games tested** changed (49 lines added, 49 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,072 of 1,266 games with enough data (85%) are rated Great or Works; 150 are Unreliable and 44 are Broken.
  - added: Based on 52,880 play sessions in the 180 days up to December 23, 2026, of which 43,252 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 194 in total.
  - added: - Grim Dawn ! Unreliable · 126 of 192 sessions playable ( 66% )
  - added: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 35 of 114 sessions playable ( 31% )
  - added: - Mewgenics ✔ Great
  - added: - Vampire Survivors ✔ Great
  - added: - Undertale ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,072 of 1,267 games with enough data (85%) are rated Great or Works; 152 are Unreliable and 43 are Broken.
  - removed: Based on 52,724 play sessions in the 180 days up to December 22, 2026, of which 43,091 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 195 in total.
  - removed: - Grim Dawn ! Unreliable · 126 of 193 sessions playable ( 65% )
  - removed: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 38 of 117 sessions playable ( 32% )
  - removed: - Mewgenics ✔ Great
  - removed: - Vampire Survivors ✔ Great
  - removed: - Undertale ✔ Great
  - … and 82 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md.
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 169 devices** changed (19 lines added, 19 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: Based on 8,251 play sessions in the 180 days up to December 23, 2026, of which 4,366 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,065 \| 55% \| 48 \|
  - added: \| AYN Odin3 · Adreno 830 \| Unreliable \| 429 \| 59% \| 57 \|
  - added: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 159 \| 64% \| 58 \|
  - added: \| Samsung SM-S948U · Adreno 840 \| Works \| 48 \| 58% \| 40 \|
  - added: \| AYN Odin3 Portal · Adreno 830 \| Works \| 44 \| 73% \| 58 \|
  - added: \| nubia NX769J · Adreno 750 \| Unreliable \| 30 \| 30% \| - \|
  - added: \| vivo V2536A · Adreno 829 \| Great \| 14 \| 100% \| - \|
  - removed: Based on 8,240 play sessions in the 180 days up to December 22, 2026, of which 4,360 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,052 \| 55% \| 48 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Unreliable \| 430 \| 59% \| 57 \|
  - removed: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 157 \| 63% \| 58 \|
  - removed: \| Samsung SM-S948U · Adreno 840 \| Works \| 46 \| 57% \| 36 \|
  - removed: \| AYN Odin3 Portal · Adreno 830 \| Great \| 38 \| 74% \| 59 \|
  - removed: \| nubia NX769J · Adreno 750 \| Unreliable \| 31 \| 29% \| - \|
  - removed: \| vivo V2536A · Adreno 829 \| Great \| 24 \| 92% \| - \|
  - … and 22 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #1149 “linux: the AppImage waits for every saved shader at a start” (22 Dec 2026) [doc] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1149
- **Banana Native** merged #1151 “NVN: reuse larger command blocks after the pool fills with small ones” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1151
- **Banana Native** merged #1152 “FS: route SDK-owned RAM disks to the SDK so Switch Sports Resort boots” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1152
- **Banana Native** merged #1154 “linux: linux-pack.sh lib builds a library the packer accepts” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1154
- **Banana Native** merged #1156 “Android: match automatic console mode and resolution to the active display” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1156
- **Banana Native** merged #1157 “Vulkan: exclude startup pipeline preparation from GPU queue wait timeouts” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1157
- **Banana Native** merged #1158 “test\_vk\_encoder\_wait: build again after the encoder spin change (#1103)” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1158
- **Banana Native** merged #1159 “host: hash wait buckets, batch uemalloc accounting, and fast-path bigstack init” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1159
- **Banana Native** merged #1162 “linux: stop the AppImage build when appimagetool fails” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1162
- **Banana Native** merged #1109 “hid: a cancelled touch gives the touch mouse no click” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1109
- **Banana Native** merged #1165 “Mewgenics: RAM saver for devices with 12GB RAM or less” (23 Dec 2026) [doc] · matches "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1165
- **Banana Native** merged #1166 “Mewgenics: Change readiness status to Supported, plus README description.” (23 Dec 2026) [doc] · matches "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1166
- **Banana Native** merged #1169 “Launcher redesign, and a 30 fps cap and Hold 60 for games with sead's frame-rate controller” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1169
- **Banana Native** merged #1170 “Xenoblade Chronicles 3 - Nintendo Switch 2 Edition: normal game speed below 60 fps” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1170
- **Banana Native** merged #1171 “linux: an add-on in a file beside the game is linked to that file” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1171
- **Banana Native** merged #1172 “Improve Android game timing for Mario Kart World, Wonder, Sports Resort and Ocarina of Time” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1172
- **Banana Native** merged #1173 “Android: preserve game intervals without a measured step and pace 30 Hz movies” (23 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1173
- **GameNative** merged #2683 “fix: gamescope touchscreen mode and cursor hiding” (22 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2683
- **GameNative** merged #2686 “Map GPU image pixels per CPU access on PowerVR” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2686
- **GameNative** merged #2687 “Fix the top crash and ANR clusters from Android vitals (1.4.2)” (22 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2687
- **GameNative** merged #2675 “Fix Android 8 game launch crash from API 29 thermal listener” (23 Dec 2026) [doc] · matches "thermal" https://github.com/utkarshdalal/GameNative/pull/2675

### Issues and pull requests that match our questions

- **Banana Native** #260 “When riding a horse, 🐎, the race is super slow.” (closed, 21 Nov 2026) [report] · matches "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/260
- **Banana Native** #1174 “vulkan: write the pipeline cache in paced pieces during play” (open, 23 Dec 2026) [report] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1174
- **GameNative** #2691 “feat: in-game keyboard supports other languages and lifts the input box above the keyboard” (open, 23 Dec 2026) [report] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2691

### Commits that match our words

- **Banana Native** commit 90daadb148fc “Merge pull request 'vulkan: pipeline cache saves check the files at the next start instead of waiting for the storage' …” (22 Dec 2026) [doc] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/90daadb148fcd14eae9d567e31fed9d5979f3ff7
- **Banana Native** commit fd8aca7bc7b6 “Merge pull request 'Mewgenics: RAM saver for devices with 12GB RAM or less' (#1165) from …” (23 Dec 2026) [doc] · matches "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/fd8aca7bc7b6e9008c346f4ac8abdf1e5e5b33b9
- **GameNative** commit 4a320d8da07f “fix: gamescope touchscreen mode and cursor hiding (#2683)” (22 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/commit/4a320d8da07f9104d0d0cb65377f65e1c1917a44
- **GameNative** commit 995910e0be45 “Fix Android 8 game launch crash from API 29 thermal listener (#2675)” (23 Dec 2026) [doc] · matches "thermal" https://github.com/utkarshdalal/GameNative/commit/995910e0be45eaefa41ba1df8206b4c7dc5e1b48

## 22 December 2026

### Needs a look

- **Banana Native** merged #1124 “linux: build the FSR 3.1 depth flip shader for the host” (22 Dec 2026) [doc] · matches frame-generation https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1124
  - *Why it matters:* Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **GameNative** merged #2679 “Proton 11.0-3 ARM64ec rebuild 9: manifest entry and default for new containers” (22 Dec 2026) [doc] · matches adreno-830, windows-arm, "Adreno 830", "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2679
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** released **proton-11.0-3-20261222** “Proton Wine 11.0-3 (proton-11.0-3-20261222)” (22 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261222
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** merged #185 “android: use a ucrtbase.dll beside the exe in x64 processes again” (22 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/185
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (4 lines added, 4 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 22, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,698 of 5,364 sessions ( 69% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 96 of 192 devices with enough data (50%); it is Unreliable on 92 and Broken on 4. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,072 of 1,267 games with enough data (85%) are rated Great or Works; 152 are Unreliable and 43 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 21, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,654 of 5,299 sessions ( 69% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 95 of 192 devices with enough data (49%); it is Unreliable on 93 and Broken on 4. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,079 of 1,278 games with enough data (84%) are rated Great or Works; 154 are Unreliable and 45 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,267 games tested** changed (41 lines added, 41 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,072 of 1,267 games with enough data (85%) are rated Great or Works; 152 are Unreliable and 43 are Broken.
  - added: Based on 52,724 play sessions in the 180 days up to December 22, 2026, of which 43,091 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 195 in total.
  - added: - Monster Hunter: World ! Unreliable · 87 of 142 sessions playable ( 61% )
  - added: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 38 of 117 sessions playable ( 32% )
  - added: - Hogwarts Legacy ! Unreliable · 49 of 75 sessions playable ( 65% )
  - added: - Mewgenics ✔ Great
  - added: - DELTARUNE ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,079 of 1,278 games with enough data (84%) are rated Great or Works; 154 are Unreliable and 45 are Broken.
  - removed: Based on 52,756 play sessions in the 180 days up to December 21, 2026, of which 43,123 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 199 in total.
  - removed: - Monster Hunter: World ! Unreliable · 96 of 153 sessions playable ( 63% )
  - removed: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 39 of 118 sessions playable ( 33% )
  - removed: - Hogwarts Legacy ! Unreliable · 51 of 77 sessions playable ( 66% )
  - removed: - Mewgenics ✔ Great
  - removed: - DELTARUNE ✔ Great
  - … and 66 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 169 devices** changed (24 lines added, 23 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 58 of 169 devices with enough data (34%); it is Unreliable on 104 and Broken on 7.
  - added: Based on 8,240 play sessions in the 180 days up to December 22, 2026, of which 4,360 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: ## Grand Theft Auto V Enhanced by device (169)
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,052 \| 55% \| 48 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 412 \| 67% \| 39 \|
  - added: \| Samsung Galaxy S25 Ultra · Adreno 830 \| Unreliable \| 211 \| 60% \| 57 \|
  - added: \| AYN Odin2 Portal · Adreno 740 \| Unreliable \| 177 \| 47% \| 53 \|
  - added: \| Samsung Galaxy S23 Ultra · Adreno 740 \| Unreliable \| 177 \| 48% \| 54 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 57 of 168 devices with enough data (34%); it is Unreliable on 104 and Broken on 7.
  - removed: Based on 8,213 play sessions in the 180 days up to December 21, 2026, of which 4,345 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Enhanced by device (168)
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,052 \| 55% \| 50 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 413 \| 67% \| 39 \|
  - removed: \| Samsung Galaxy S25 Ultra · Adreno 830 \| Unreliable \| 201 \| 58% \| 58 \|
  - removed: \| Samsung Galaxy S23 Ultra · Adreno 740 \| Unreliable \| 175 \| 48% \| 54 \|
  - removed: \| AYN Odin2 Portal · Adreno 740 \| Unreliable \| 171 \| 49% \| 53 \|
  - … and 31 more lines
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #1115 “linux: build the depth copy and ray-query shaders for the host” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1115
- **Banana Native** merged #1116 “linux: decode H.264 movies with FFmpeg's libavcodec” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1116
- **Banana Native** merged #1117 “linux: one host for every game, as the APK's libnxhost.so” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1117
- **Banana Native** merged #1119 “linux: generate the NDSR upscaler headers for the host” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1119
- **Banana Native** merged #1120 “0400A3A01EE4C000: set low\_ram\_place\_part\_mb 256 for 8-12 GB devices” (22 Dec 2026) [doc] · matches "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1120
- **Banana Native** merged #1121 “Native FG: forward-Z depth and RGBA16F motion vectors” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1121
- **Banana Native** merged #1122 “Native FG: the UI layer from the NDSR upscaler's output” (22 Dec 2026) [doc] · matches "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1122
- **Banana Native** merged #1123 “Xenoblade Chronicles 3: Native FG rows” (22 Dec 2026) [doc] · matches "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1123
- **Banana Native** merged #1125 “linux: a compiling-shaders screen with progress and Skip” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1125
- **Banana Native** merged #1128 “Android: include experimental games in releases and warn before launch” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1128
- **Banana Native** merged #1129 “Android: add 432p to 864p scene resolution presets for Yoshi and the Mysterious Book” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1129
- **Banana Native** merged #1130 “linux: decode AAC movie sound with FFmpeg's libavcodec” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1130
- **Banana Native** merged #1131 “Android: add experimental support for Persona 3 Reload (Switch 2)” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1131
- **Banana Native** merged #1135 “Pair backward ARM64 exclusive stores with their retrying load” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1135
- **Banana Native** merged #1136 “Let a game handle Horizon Exit before Android Stop” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1136
- **Banana Native** merged #1137 “Use NVN2 per-thread local memory sizes for compute shaders” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1137
- **Banana Native** merged #1138 “Avoid scanning the serial map for a single original texture” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1138
- **Banana Native** merged #1139 “Retire CPU flush registrations only when a texture serial ends” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1139
- **Banana Native** merged #1140 “Read three stripped Unity Shader layouts by type hash” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1140
- **Banana Native** merged #1141 “Report Switch 2 display tiers to guest Vulkan and OE” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1141
- **Banana Native** merged #1142 “Preserve the written slot when Vulkan colour views repeat” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1142
- **Banana Native** merged #1143 “Keep Tears of the Kingdom screen picks alive through consumption” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1143
- **Banana Native** merged #1144 “Run movie decoder entry points on the host stack” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1144
- **Banana Native** merged #1145 “Feed short AAudio bursts on normal latency streams” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1145
- **Banana Native** merged #1146 “Add 43 provisional Switch profiles from nxnative” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1146
- **Banana Native** merged #1147 “Add 12 provisional Switch 2 profiles from nxnative” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1147
- **Banana Native** merged #1148 “Android: add measured Fast Prepare lists for 19 games and fix shader discovery” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1148
- **Banana Native** merged #1150 “Vulkan: preserve GPU-written textures when Finalize overlaps view creation” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1150
- **Banana Native** merged #946 “shader\_split: filter targeted zip members and stream Viper LZ4 chunks (#888)” (22 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/946
- **GameNative** merged #2508 “Initialize gamepad shared memory when hostname lookup fails” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2508
- **GameNative** merged #2604 “Keep a container's Windows computer name across networks” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2604
- **GameNative** merged #2644 “Avoid blocking controller input on X11 socket writes” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2644
- **GameNative** merged #2672 “Steam Controller: pad click and importer fixes to match Steam” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2672
- **GameNative** merged #2673 “Steam Controller: haptics and rumble match Steam” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2673
- **GameNative** merged #2677 “Manifest: FEX 2611-gn-14” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2677
- **GameNative** merged #2678 “Default FEX: 2611-gn-14” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2678
- **GameNative** merged #2681 “Component updates: logic for moving containers to the newest builds” (22 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2681

### Quoted code that changed

- **Banana Native** `wiki/Device-Reports.md` (android) changed: “Prepare Banana Native 0.4.0 preview and the one-time save migration” (19 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Device-Reports.md
- **Banana Native** `wiki/FAQ.md` (android) changed: “Prepare Banana Native 0.4.0 preview and the one-time save migration” (19 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/FAQ.md
- **Banana Native** `wiki/First-Start-and-Prepare.md` (android) changed: “Prepare Banana Native 0.4.0 preview and the one-time save migration” (19 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/First-Start-and-Prepare.md
- **Banana Native** `wiki/Game-Zelda-Ocarina-of-Time.md` (android) changed: “Prepare Banana Native 0.4.0 preview and the one-time save migration” (19 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md
- **Banana Native** `wiki/Settings-Performance.md` (android) changed: “Add per-game GPU diagnostics and summarize timing samples” (20 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Settings-Performance.md
- **Banana Native** `wiki/Tested-Devices.md` (android) changed: “Prepare Banana Native 0.4.0 preview and the one-time save migration” (19 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Tested-Devices.md
- **Banana Native** `wiki/Updates.md` (android) changed: “Prepare Banana Native 0.4.0 preview and the one-time save migration” (19 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Updates.md

### Issues and pull requests that match our questions

- **Banana Native** #1126 “Dk bananza overheating about 3c° compared with v0.2.3” (open, 22 Dec 2026) [report] · matches heat https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1126
- **Banana Native** #1127 “Pipeline cache saves take seconds on a microSD card since they are fsynced (#1021)” (open, 22 Dec 2026) [report] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1127
- **Banana Native** #1132 “vulkan: pipeline cache saves check the files at the next start instead of waiting for the storage” (open, 22 Dec 2026) [report] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1132
- **Banana Native** #1134 “Linux: wait for the whole startup shader queue instead of 5 s? (DM\_VK\_PREPARE\_MAX\_S)” (open, 22 Dec 2026) [report] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1134
- **Banana Native** #1149 “linux: the AppImage waits for every saved shader at a start” (open, 22 Dec 2026) [report] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1149
- **GameNative** #2675 “Fix Android 8 game launch crash from API 29 thermal listener” (open, 21 Dec 2026) [report] · matches "thermal" https://github.com/utkarshdalal/GameNative/pull/2675
- **GameNative** #2683 “fix: gamescope touchscreen mode and cursor hiding” (open, 22 Dec 2026) [report] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2683

### Commits that match our words

- **GameNative** commit 4d837b92e6ab “Proton 11.0-3 ARM64ec rebuild 9: manifest entry and default for new containers (#2679)” (22 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/commit/4d837b92e6ab2334a83cae5a6304bc60ed48cec3

## 21 December 2026

### Needs a look

- **Banana Native** merged #1086 “NVN: cache prep\_write range lookups and skip clean-page CAS” (20 Dec 2026) [doc] · matches adreno-830, ocarina-picture, "Adreno 830", "occlusion", "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1086
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule ocarina-picture: Ocarina's picture problems (research/objects): the flicker A/B decides whether Keep cave walls stays on (STATE open item 2).
- **Banana Native** merged #1092 “vk\_android\_spv: hoist uniform GMEM\_MAP lookups for straight-line vertex shaders” (20 Dec 2026) [doc] · matches adreno-830, qualcomm-driver, "Adreno 830", "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1092
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **Banana Native** merged #1108 “Android: Fix white grid flicker in Ocarina of Time on Turnip (Adreno 740)” (21 Dec 2026) [doc] · matches ocarina-picture, "flicker", "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1108
  - *Why it matters:* Rule ocarina-picture: Ocarina's picture problems (research/objects): the flicker A/B decides whether Keep cave walls stays on (STATE open item 2).
- **GameNative** merged #2653 “Proton 11.0-3 ARM64ec rebuild 6: manifest entry and default for new containers” (20 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2653
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative** merged #2662 “Manifest: Turnip v27.0.0-GN2 as an optional driver” (21 Dec 2026) [doc] · matches adreno-830, "Adreno 830" https://github.com/utkarshdalal/GameNative/pull/2662
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **GameNative** merged #2668 “Manifest: Proton 11.0-3 ARM64ec rebuild 7” (21 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2668
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative** merged #2671 “Proton 11.0-3 ARM64ec rebuild 8: manifest entry and default for new containers” (21 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2671
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** released **proton-11.0-3-20261221** “Proton Wine 11.0-3 (proton-11.0-3-20261221)” (21 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261221
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (4 lines added, 4 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 21, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,654 of 5,299 sessions ( 69% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 95 of 192 devices with enough data (49%); it is Unreliable on 93 and Broken on 4. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,079 of 1,278 games with enough data (84%) are rated Great or Works; 154 are Unreliable and 45 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 19, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,602 of 5,231 sessions ( 69% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 94 of 187 devices with enough data (50%); it is Unreliable on 90 and Broken on 3. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,066 of 1,265 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 46 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,278 games tested** changed (48 lines added, 48 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,079 of 1,278 games with enough data (84%) are rated Great or Works; 154 are Unreliable and 45 are Broken.
  - added: Based on 52,756 play sessions in the 180 days up to December 21, 2026, of which 43,123 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: - Monster Hunter: World ! Unreliable · 96 of 153 sessions playable ( 63% )
  - added: - The Witcher 3: Wild Hunt — Remastered ! Unreliable · 60 of 132 sessions playable ( 45% )
  - added: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 39 of 118 sessions playable ( 33% )
  - added: - Sleeping Dogs: Definitive Edition ! Unreliable · 61 of 85 sessions playable ( 72% )
  - added: - Hogwarts Legacy ! Unreliable · 51 of 77 sessions playable ( 66% )
  - added: - Hades II ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,066 of 1,265 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 46 are Broken.
  - removed: Based on 52,347 play sessions in the 180 days up to December 19, 2026, of which 42,748 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: - Monster Hunter: World ! Unreliable · 102 of 162 sessions playable ( 63% )
  - removed: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 51 of 130 sessions playable ( 39% )
  - removed: - The Witcher 3: Wild Hunt — Remastered ! Unreliable · 52 of 123 sessions playable ( 42% )
  - removed: - Sleeping Dogs: Definitive Edition ! Unreliable · 52 of 75 sessions playable ( 69% )
  - removed: - Hogwarts Legacy ! Unreliable · 49 of 75 sessions playable ( 65% )
  - removed: - Hades II ✔ Great
  - … and 80 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (29 lines added, 29 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: Based on 8,213 play sessions in the 180 days up to December 21, 2026, of which 4,345 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,052 \| 55% \| 50 \|
  - added: \| AYN Odin3 · Adreno 830 \| Unreliable \| 430 \| 59% \| 57 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 413 \| 67% \| 39 \|
  - added: \| Retroid Pocket 6 · Adreno 740 \| Unreliable \| 340 \| 54% \| 42 \|
  - added: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 226 \| 47% \| 49 \|
  - added: \| POCO X7 Pro · Mali-G720 \| Unreliable \| 213 \| 45% \| 45 \|
  - added: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 160 \| 59% \| 59 \|
  - removed: Based on 8,186 play sessions in the 180 days up to December 19, 2026, of which 4,317 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,050 \| 54% \| 50 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Unreliable \| 431 \| 59% \| 57 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 407 \| 67% \| 39 \|
  - removed: \| Retroid Pocket 6 · Adreno 740 \| Unreliable \| 336 \| 54% \| 42 \|
  - removed: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 227 \| 47% \| 49 \|
  - removed: \| POCO X7 Pro · Mali-G720 \| Unreliable \| 214 \| 45% \| 45 \|
  - removed: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 150 \| 56% \| 57 \|
  - … and 42 more lines
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.
- Samsung lists new firmware for SM-F966U1 (USC): **F966U1UESFCZL7/F966U1OYMFCZL7/F966U1UESFCZL7**, Android 17 (was F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2, Android 17) [vendor]
  - *Why it matters:* STATE: do not update until a cool-start baseline exists. Updates are one-way, and a new GPU driver empties Banana Native's pipeline cache. Before any update, read the new build's Android version and driver, and run report 12's run A on the current firmware first. Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule firmware: STATE: the phone runs Android 16; One UI 9 / Android 17 exists and is not installed. Do not update until a cool-start baseline exists.
- Samsung lists new firmware for SM-F966U1 (XAA): **F966U1UESFCZL7/F966U1OYMFCZL7/F966U1UESFCZL7**, Android 17 (was F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2, Android 17) [vendor]
  - *Why it matters:* STATE: do not update until a cool-start baseline exists. Updates are one-way, and a new GPU driver empties Banana Native's pipeline cache. Before any update, read the new build's Android version and driver, and run report 12's run A on the current firmware first. Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule firmware: STATE: the phone runs Android 16; One UI 9 / Android 17 exists and is not installed. Do not update until a cool-start baseline exists.

### Merged lately

- **Banana Native** merged #1085 “Vulkan: reuse the placed segment list on the recording thread” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1085
- **Banana Native** merged #1087 “Frame generation: preserve the previous input after a failed fence wait” (20 Dec 2026) [doc] · matches "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1087
- **Banana Native** merged #1088 “NVN: index CPU-written textures for large mapped-range flushes” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1088
- **Banana Native** merged #1089 “Vulkan: narrow repeated pending GPU write scans by address” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1089
- **Banana Native** merged #1090 “Vulkan GPU timing checks for impossible calibration and stale query results” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1090
- **Banana Native** merged #1091 “Vulkan: preserve file-backed pool data on allocation failure and address reuse” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1091
- **Banana Native** merged #1093 “Tests: run the Android SPIR-V input rewrite checks” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1093
- **Banana Native** merged #1094 “Bound repeat Turnip startup waits with a matching cache” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1094
- **Banana Native** merged #1098 “Android: limit pipeline memory and fix Bananza rendering on older Qualcomm drivers” (20 Dec 2026) [doc] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1098
- **Banana Native** merged #545 “WIP: Add Linux graphical packer launcher” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/545
- **Banana Native** merged #1003 “Add experimental NVN2 direct ray queries to Android Vulkan replay” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1003
- **Banana Native** merged #1095 “vk\_android: keep dynamic depth/stencil and vertex buffers across pipeline binds on conformant drivers” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1095
- **Banana Native** merged #1114 “Xenoblade Chronicles 3 - Nintendo Switch 2 Edition: capture its geometry-shader particles” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1114
- **Banana Native** merged #561 “linux: shaders while playing (Quick Prepare, layer\_watch.py beside the host)” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/561
- **Banana Native** merged #866 “Shader translator: vector attribute stores from RZ store 0” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/866
- **Banana Native** merged #868 “Add Xenoblade Chronicles 3 - Nintendo Switch 2 Edition” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/868
- **Banana Native** merged #873 “Vulkan: transform feedback from geometry shaders” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/873
- **Banana Native** merged #971 “Add viewport-intersected renderArea narrowing mode (DM\_VK\_RP\_AREA=2)” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/971
- **Banana Native** merged #977 “Prepare: the job starts by itself after the notification question” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/977
- **Banana Native** merged #979 “vk\_android: resolve a pass's resolve attachments again, where a profile asks” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/979
- **Banana Native** merged #980 “vk\_android: aligned buffer-to-image uploads, where a profile asks” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/980
- **Banana Native** merged #981 “vk\_android: the host's pipeline cache for pipelines made without one, where a profile asks” (21 Dec 2026) [doc] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/981
- **Banana Native** merged #982 “vk\_android: give back a pipeline made before with the same content, where a profile asks” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/982
- **Banana Native** merged #984 “launcher: a touch\_mouse profile key, Touch input and Mouse settings” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/984
- **Banana Native** merged #985 “Add Mewgenics (04009B802881A000) on Android at 60 fps” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/985
- **Banana Native** merged #986 “vk\_android + launcher: frame limits 120 and 90 for a Vulkan game whose profile has high\_rate” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/986
- **Banana Native** merged #987 “Mewgenics: 120 and 90 fps, with the game clock at real speed” (21 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/987
- **GameNative** merged #2572 “Controller input: cache device checks and binding lookups, skip per-event allocations” (20 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2572
- **GameNative** merged #2648 “Add Proton 11.0-3 x86-64 (4) to the component manifest” (20 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2648
- **GameNative** merged #2649 “Path of Exile 2: start on the DirectX 12 renderer” (20 Dec 2026) [doc] · matches "DirectX 12" https://github.com/utkarshdalal/GameNative/pull/2649
- **GameNative** merged #2650 “Manifest: RADV Xclipse 27.0.0-devel as an optional driver” (20 Dec 2026) [doc] · matches "Samsung" https://github.com/utkarshdalal/GameNative/pull/2650
- **GameNative** merged #2652 “FEX code caches: stop retrying images whose compile fails or gets stuck” (20 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2652
- **GameNative** merged #2655 “FEX code caches: stop an image at once when the compiler cannot decode its recorded blocks” (20 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2655
- **GameNative** merged #2627 “Detect Ubisoft loaders in Binaries/Win32” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2627
- **GameNative** merged #2657 “System menu: plan strip in the profile card” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2657
- **GameNative** merged #2658 “First run: suggest a first game that works well on this device” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2658
- **GameNative** merged #2659 “First run: an updated install never gets the first game screen” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2659
- **GameNative** merged #2660 “Plan sheet: Manage subscription opens the billing page; plan strip and library tile fixes” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2660
- **GameNative** merged #2661 “First run: first game follow-ups; plan sheet shows what Optimize improved” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2661
- **GameNative** merged #2663 “Manifest: remove Turnip v27.0.0-GN1” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2663
- **GameNative** merged #2664 “Stop forcing D3D12 shader model 6.0 in new containers” (21 Dec 2026) [doc] · matches "vkd3d", "D3D12" https://github.com/utkarshdalal/GameNative/pull/2664
- **GameNative** merged #2666 “System menu: profile card scrolls with the list and is shorter on a paid plan” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2666
- **GameNative** merged #2667 “Workshop: keep the app's files out of item folders” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2667
- **GameNative** merged #2669 “Ubisoft sign-in: keep the session the page stores, and close when none is found” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2669
- **GameNative** merged #2670 “Workshop: tell the Steam client which items are installed” (21 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2670
- **GameNative proton-wine** merged #178 “android: turn off heap pointer tagging in Wine processes” (20 Dec 2026) [doc] https://github.com/GameNative/proton-wine/pull/178
- **GameNative proton-wine** merged #182 “android: stable network card address and a default route” (21 Dec 2026) [doc] https://github.com/GameNative/proton-wine/pull/182
- **GameNative proton-wine** merged #183 “android: scale a game allocator's arena to fit a 39-bit address space” (21 Dec 2026) [doc] https://github.com/GameNative/proton-wine/pull/183

### Quoted code that changed

- **Banana Native** `README.md` (android) changed: “Add Xenoblade Chronicles 3 - Nintendo Switch 2 Edition” (21 Dec 2026) [doc]. Quoted in research/13-banana-native/design-patterns-and-engines/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/README.md
- **Banana Native** `android` (android) changed: “040074F013262001: capture its geometry-shader particles” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/13-banana-native/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android
- **Banana Native** `android/PORTING.md` (android) changed: “Move the preview build to Gradle 9 and NDK r30, repair regression fixtures and expand the release …” (19 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/PORTING.md
- **Banana Native** `android/README.md` (android) changed: “Prepare matching nxnative compute imports before gameplay on 23 Switch 2 profiles” (20 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/verification/cross-android17-platform.verify.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/README.md
- **Banana Native** `android/SHADERS.md` (android) changed: “Merge pull request 'linux: shaders while playing (Quick Prepare, layer\_watch.py beside the host)' …” (21 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/SHADERS.md
- **Banana Native** `android/TESTING.md` (android) changed: “Add per-game GPU diagnostics and summarize timing samples” (20 Dec 2026) [doc]. Quoted in research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/TESTING.md
- **Banana Native** `android/app/src/main/AndroidManifest.xml` (android) changed: “Share the Android runtime across game profiles and compact APK shader tables” (19 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/verification/cross-pacing-measurement.verify.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/AndroidManifest.xml
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/GameActivity.java` (android) changed: “launcher: the frame limits follow Android's refresh setting” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/GameActivity.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/Prefs.java` (android) changed: “launcher: the frame limits follow Android's refresh setting” (21 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/Prefs.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/SidePanel.java` (android) changed: “launcher: one effective frame limit for launch, Game settings and the panel” (21 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/SidePanel.java
- **Banana Native** `android/app/src/main/res/values/strings.xml` (android) changed: “launcher: a touch\_mouse profile key, Touch input and Mouse settings” (21 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/res/values/strings.xml
- **Banana Native** `dm/games/0400486024DEC000` (android) changed: “Avoid white grid flicker on Turnip by disabling compression for sampled D16 arrays on Adreno 740” (21 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000
- **Banana Native** `dm/games/0400486024DEC000/README.md` (android) changed: “Avoid white grid flicker on Turnip by disabling compression for sampled D16 arrays on Adreno 740” (21 Dec 2026) [doc]. Quoted in research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md
- **Banana Native** `dm/games/README.md` (android) changed: “040074F013262001: capture its geometry-shader particles” (21 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/README.md
- **Banana Native** `dm/gfx/vk_android/vka_draw.c` (android) changed: “Vulkan: transform feedback from geometry shaders” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_draw.c
- **Banana Native** `dm/gfx/vk_android/vka_exec.c` (android) changed: “Vulkan: transform feedback from geometry shaders” (21 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_exec.c
- **Banana Native** `dm/gfx/vk_android/vka_memu_draw.inc` (android) changed: “Reconstruct Bananza depth-copy coordinates on older Qualcomm drivers” (20 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_memu_draw.inc
- **Banana Native** `dm/gfx/vk_android/vka_present.c` (android) changed: “Merge pull request 'DLSS stand-in: write RCAS into the output, and an opt-in fit to the screen …” (20 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_present.c
- **Banana Native** `dm/gfx/vk_android/vka_pso.c` (android) changed: “Add experimental NVN2 direct ray queries to Android Vulkan replay” (21 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_pso.c
- **Banana Native** `dm/gfx/vk_android/vka_psogate.h` (android) changed: “Rank idle pipelines by allocation growth, rebuild time and reuse under pressure” (20 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_psogate.h
- **Banana Native** `dm/gfx/vk_android/vka_tex.c` (android) changed: “Avoid white grid flicker on Turnip by disabling compression for sampled D16 arrays on Adreno 740” (21 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_tex.c
- **Banana Native** `dm/host/hle_fs.c` (android) changed: “Validate mount names before mount and commit” (20 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/host/hle_fs.c
- **Banana Native** `dm/third_party/ryujinx/src/Ryujinx.Graphics.Shader/CodeGen/Spirv/CodeGenContext.cs` (android) changed: “Bump Ryujinx Android sources to 2026-12-19.2 to match indexed Vulkan stage interfaces” (19 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/third_party/ryujinx/src/Ryujinx.Graphics.Shader/CodeGen/Spirv/CodeGenContext.cs
- **Banana Native** `dm/third_party/ryujinx/src/Ryujinx.Graphics.Shader/CodeGen/Spirv/Instructions.cs` (android) changed: “Bump Ryujinx Android sources to 2026-12-19.2 to match indexed Vulkan stage interfaces” (19 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/third_party/ryujinx/src/Ryujinx.Graphics.Shader/CodeGen/Spirv/Instructions.cs
- **Banana Native** `docs/advanced_settings.tsv` (android) changed: “Add Xenoblade Chronicles 3 - Nintendo Switch 2 Edition” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv
- **Banana Native** `docs/agents/symptoms.md` (android) changed: “Merge pull request 'linux: shaders while playing (Quick Prepare, layer\_watch.py beside the host)' …” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md
- **Banana Native** `docs/env_switches.tsv` (android) changed: “Vulkan: transform feedback from geometry shaders” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv
- **Banana Native** `docs/guides/pc-mac-packing.md` (android) changed: “Prepare Banana Native 0.4.0 preview and the one-time save migration” (19 Dec 2026) [doc]. Quoted in research/13-banana-native/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/guides/pc-mac-packing.md
- **Banana Native** `docs/reference/frame-rate.md` (android) changed: “Validate GPU clock calibration against submission duration and reject stale part timestamps” (20 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-pacing-measurement.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/frame-rate.md
- **Banana Native** `docs/reference/memory.md` (android) changed: “Fix masked depth prepass flicker on older Qualcomm drivers and guard prewarm history” (20 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md
- **Banana Native** `docs/reference/movies.md` (android) changed: “Movie pictures: convert to RGBA in bands on four threads, hle\_movie.c at -O3” (19 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/movies.md
- **Banana Native** `docs/reference/nvn-objects.md` (android) changed: “Keep inactive meshes out of TLAS traversal during shader reloads” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md
- **Banana Native** `docs/reference/packing.md` (android) changed: “Keep sequential Unreal pak reads in the compressed NUP stream” (20 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/packing.md
- **Banana Native** `docs/reference/rendering.md` (android) changed: “040074F013262001: capture its geometry-shader particles” (21 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md
- **Banana Native** `docs/reference/services.md` (android) changed: “04009B802881A000: Mewgenics on Android at 60 fps” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/services.md
- **Banana Native** `docs/reference/shaders.md` (android) changed: “Merge pull request 'linux: shaders while playing (Quick Prepare, layer\_watch.py beside the host)' …” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md
- **GameNative** `app/src/main/AndroidManifest.xml` (master) changed: “System menu: plan strip in the profile card (#2657)” (21 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md, research/adreno-830/notes/platform-vendor-features.md, research/adreno-830/notes/verification/platform-vendor-features.verify.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-pacing-measurement.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/fps/notes/verification/device-samsung-software-levers.verify.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/AndroidManifest.xml
- **GameNative** `app/src/main/java/app/gamenative/PrefManager.kt` (master) changed: “First run: first game follow-ups; plan sheet shows what Optimize improved (#2661)” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/04-gta-v-in-gamenative.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/PrefManager.kt
- **GameNative** `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` (master) changed: “Controller input: cache device checks and binding lookups, skip per-event allocations (#2572)” (20 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt
- **GameNative** `app/src/main/java/app/gamenative/utils/BestConfigService.kt` (master) changed: “DX wrapper: one DXVK + VKD3D entry (#2630)” (20 Dec 2026) [doc]. Quoted in research/fps/notes/gap-gtav-enhanced.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/BestConfigService.kt
- **GameNative** `app/src/main/java/app/gamenative/utils/ContainerUtils.kt` (master) changed: “Proton 11.0-3 ARM64ec rebuild 8: manifest entry and default for new containers (#2671)” (21 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt
- **GameNative** `app/src/main/java/com/winlator/container/Container.java` (master) changed: “Stop forcing D3D12 shader model 6.0 in new containers (#2664)” (21 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/container/Container.java
- **GameNative** `app/src/main/java/com/winlator/core/DXVKHelper.java` (master) changed: “DX wrapper: one DXVK + VKD3D entry (#2630)” (20 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/06-memory-and-platform-stability.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-measurements.verify.md, research/fps/notes/verification/gtav-settings.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/core/DXVKHelper.java
- **GameNative** `app/src/main/java/com/winlator/core/DefaultVersion.java` (master) changed: “DXVK 3.2.1, VKD3D 3.2 and Turnip v27.0.0-R4 defaults (#2631)” (19 Dec 2026) [doc]. Quoted in research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/core/DefaultVersion.java
- **GameNative** `app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java` (master) changed: “FEX code caches: stop an image at once when the compiler cannot decode its recorded blocks (#2655)” (20 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java
- **GameNative** `app/src/main/res/values/arrays.xml` (master) changed: “DX wrapper: one DXVK + VKD3D entry (#2630)” (20 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/arrays.xml
- **GameNative** `app/src/main/res/values/strings.xml` (master) changed: “System menu: profile card scrolls with the list and is shorter on a paid plan (#2666)” (21 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/custom-drivers.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml
- **GameNative** `manifest.json` (master) changed: “Proton 11.0-3 ARM64ec rebuild 8: manifest entry and default for new containers (#2671)” (21 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md, research/upstream-dxvk/sources.md. https://github.com/utkarshdalal/GameNative/blob/master/manifest.json

### Issues and pull requests that match our questions

- **Banana Native** #1103 “gfx, vk\_android: NEON GOB deswizzle, NVN block recycling, and encoder power tuning” (open, 21 Dec 2026) [report] · matches "heat" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1103
- **Banana Native** #1105 “Android: keep recently needed scratch blocks for a short while” (open, 21 Dec 2026) [report] · matches adreno-830, "8 Elite", "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1105
- **Banana Native** #1111 “Android: console mode, upscaler and compute fixes, conservative early depth bounds” (open, 21 Dec 2026) [report] · matches "occlusion" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1111
- **Banana Native** #1112 “Missing resolutions after latest release” (open, 21 Dec 2026) [report] · matches adreno-830, "8 Elite", "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1112
- **Banana Native** #1113 “linux AppImage: RAM saver off by default with 12 GB of memory and zram; packs record their packer commit” (open, 21 Dec 2026) [report] · matches "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1113
- **GameNative** #2656 “Improve S-Pen stylus support in old Samsung devices (OneUI 5/Android 13 and older)” (open, 21 Dec 2026) [report] · matches "Samsung" https://github.com/utkarshdalal/GameNative/pull/2656
- **GameNative proton-wine** #179 “Retry packaged ARM64 winebus when the prefix driver has the wrong machine” (open, 20 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/179
- **GameNative proton-wine** #181 “dwrite: try Tahoma for unmapped Retroma Vibes punctuation” (open, 21 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/181

### Commits that match our words

- **Banana Native** commit b7edbda55ae1 “Avoid white grid flicker on Turnip by disabling compression for sampled D16 arrays on Adreno 740” (21 Dec 2026) [doc] · matches ocarina-picture, "flicker" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/b7edbda55ae1347f31c92e37d70c6d6b9fb616a8
- **Banana Native** commit 3643c15566d8 “Merge pull request 'Android: Fix white grid flicker in Ocarina of Time on Turnip (Adreno 740)' (#1108) from …” (21 Dec 2026) [doc] · matches ocarina-picture, "flicker" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/3643c15566d8434f3a82773cd7564c2a666a5a13
- **Banana Native** commit 83760a29c318 “Merge pull request 'vk\_android: the host's pipeline cache for pipelines made without one, where a profile asks' (#981) …” (21 Dec 2026) [doc] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/83760a29c318a0482b58e93bb6c5bcd62f4c7d74
- **GameNative** commit db3aae223e59 “Path of Exile 2: start on the DirectX 12 renderer (#2649)” (20 Dec 2026) [doc] · matches "DirectX 12" https://github.com/utkarshdalal/GameNative/commit/db3aae223e5922f530caad31e30f82e326d4725d
- **GameNative** commit aaaee97bdec1 “Proton 11.0-3 ARM64ec rebuild 6: manifest entry and default for new containers (#2653)” (20 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/commit/aaaee97bdec1bf096fc87c67d79ce87061fce42c
- **GameNative** commit f55390a6717d “Stop forcing D3D12 shader model 6.0 in new containers (#2664)” (21 Dec 2026) [doc] · matches "D3D12" https://github.com/utkarshdalal/GameNative/commit/f55390a6717dd016aa9c72b90d205f0deb0e6445
- **GameNative** commit 1a76adeaaea5 “Manifest: Proton 11.0-3 ARM64ec rebuild 7 (#2668)” (21 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/commit/1a76adeaaea5d59b6b25c25659f3211788fa3026
- **GameNative** commit 1ee9f2de0bb7 “Proton 11.0-3 ARM64ec rebuild 8: manifest entry and default for new containers (#2671)” (21 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/commit/1ee9f2de0bb79c6dd3f93cefa88a58ae92beeef4

## 20 December 2026

### Needs a look

- **Banana Native** released **r0.4.0-preview** (pre-release) (19 Dec 2026) · newer than the research knows (v0.3.54, 28 Nov 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/r0.4.0-preview
  - *Why it matters:* Open item 9: the next official release installs as a new app under the new team's key, so back up saves and export the pack first. Then check which of #629, #661, #697 and #776 it contains (the F7 build carries them) and whether Automatic settings (patch 0015) still applies. Rule signing-key: Open item 9: Banana Native's next release installs as a new app under the new key. Back up saves and export the pack first.
- **Banana Native** merged #1067 “Switch: add experimental Iconoclasts, Inscryption and INSIDE profiles” (20 Dec 2026) [doc] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1067
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **GameNative** merged #2637 “Manifest: Turnip v27.0.0-GN1 as an optional driver” (19 Dec 2026) [doc] · matches adreno-830, "Adreno 830" https://github.com/utkarshdalal/GameNative/pull/2637
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **GameNative** merged #2638 “Add Proton 11.0-3 ARM64ec (5) to the component manifest” (19 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2638
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative** merged #2641 “Rockstar helper version from the download server” (19 Dec 2026) [doc] · matches gtav-activation, "Rockstar" https://github.com/utkarshdalal/GameNative/pull/2641
  - *Why it matters:* Rule gtav-activation: GTA V Legacy is blocked at Activation Required: the account, not the code (STATE, open item 3).
- **GameNative** merged #2647 “x64 guest runtime 20261220: Anti-Cheat mode starts on stock Android phones” (20 Dec 2026) [doc] · matches firmware, "Android 17" https://github.com/utkarshdalal/GameNative/pull/2647
  - *Why it matters:* Rule firmware: STATE: the phone runs Android 16; One UI 9 / Android 17 exists and is not installed. Do not update until a cool-start baseline exists.
- **GameNative proton-wine** released **proton-11.0-3-20261219** “Proton Wine 11.0-3 (proton-11.0-3-20261219)” (19 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261219
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** released **proton-11.0-3-20261220** “Proton Wine 11.0-3 (proton-11.0-3-20261220)” (20 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261220
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** merged #177 “android: x86-64 child processes start with the preloader beside the loader” (20 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/177
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (6 lines added, 6 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7 : 184 of 265 play sessions ( 69% ) were playable , with a median of 32 FPS .
  - added: From sessions in the 180 days up to December 19, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,602 of 5,231 sessions ( 69% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 94 of 187 devices with enough data (50%); it is Unreliable on 90 and Broken on 3. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,066 of 1,265 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 46 are Broken. All games on the Samsung Galaxy Z Fold7
  - added: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7: 184 of 265 sessions (69%) were playable, with a median of 32 FPS. A verdict can be worse than the …
  - removed: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7 : 139 of 207 play sessions ( 67% ) were playable , with a median of 32 FPS .
  - removed: From sessions in the 180 days up to November 14, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 1,988 of 2,926 sessions ( 68% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 66 of 135 devices with enough data (49%); it is Unreliable on 64 and Broken on 5. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,035 of 1,242 games with enough data (83%) are rated Great or Works; 150 are Unreliable and 57 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7: 139 of 207 sessions (67%) were playable, with a median of 32 FPS. A verdict can be worse than the …
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,265 games tested** changed (108 lines added, 108 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,066 of 1,265 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 46 are Broken.
  - added: Based on 52,347 play sessions in the 180 days up to December 19, 2026, of which 42,748 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 199 in total.
  - added: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 151 of 275 sessions playable ( 55% )
  - added: - Grand Theft Auto V Legacy ! Unreliable · 184 of 265 sessions playable ( 69% )
  - added: - The Sims™ 4 ! Unreliable · 47 of 200 sessions playable ( 24% )
  - added: - Grim Dawn ! Unreliable · 126 of 193 sessions playable ( 65% )
  - added: - Astral Party ! Unreliable · 94 of 178 sessions playable ( 53% )
  - removed: On the Samsung Galaxy Z Fold7, 1,035 of 1,242 games with enough data (83%) are rated Great or Works; 150 are Unreliable and 57 are Broken.
  - removed: Based on 45,252 play sessions in the 180 days up to November 14, 2026, of which 36,757 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 207 in total.
  - removed: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 115 of 220 sessions playable ( 52% )
  - removed: - Grand Theft Auto V Legacy ! Unreliable · 139 of 207 sessions playable ( 67% )
  - removed: - Monster Hunter: World ! Unreliable · 117 of 182 sessions playable ( 64% )
  - removed: - Grim Dawn ! Unreliable · 108 of 173 sessions playable ( 62% )
  - removed: - Lands Of Lore - Guardians of Destiny ! Unreliable · 82 of 164 sessions playable ( 50% )
  - … and 200 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md.
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (170 lines added, 147 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 57 of 168 devices with enough data (34%); it is Unreliable on 104 and Broken on 7.
  - added: Based on 8,186 play sessions in the 180 days up to December 19, 2026, of which 4,317 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: ## Grand Theft Auto V Enhanced by device (168)
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,050 \| 54% \| 50 \|
  - added: \| AYN Odin3 · Adreno 830 \| Unreliable \| 431 \| 59% \| 57 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 407 \| 67% \| 39 \|
  - added: \| Retroid Pocket 6 · Adreno 740 \| Unreliable \| 336 \| 54% \| 42 \|
  - added: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 227 \| 47% \| 49 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 31 of 148 devices with enough data (21%); it is Unreliable on 111 and Broken on 6.
  - removed: Based on 5,881 play sessions in the 180 days up to November 14, 2026, of which 3,157 (54%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Enhanced by device (148)
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 757 \| 57% \| 51 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Unreliable \| 372 \| 59% \| 56 \|
  - removed: \| Retroid Pocket 6 · Adreno 740 \| Unreliable \| 270 \| 51% \| 42 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Unreliable \| 250 \| 62% \| 43 \|
  - removed: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 181 \| 49% \| 50 \|
  - … and 301 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #1048 “Read Visual Concepts shader archives and add NBA 2K26 updates 1.03 and 1.10” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1048
- **Banana Native** merged #1051 “Match Fast Prepare sources to the installed update of a union profile” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1051
- **Banana Native** merged #1052 “Allow LZNA shader blocks through the desktop pyooz fallback” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1052
- **Banana Native** merged #1053 “Complete Fast Prepare lists for Pokémon Sword, Shield and Kirby’s Return to Dream Land Deluxe” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1053
- **Banana Native** merged #1054 “Prepare shaders by default and warm pipelines after a GPU driver switch” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1054
- **Banana Native** merged #1055 “Credit Android dependencies and check notice links” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1055
- **Banana Native** merged #1056 “Vulkan: protect placement tracking and report memory churn” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1056
- **Banana Native** merged #1057 “Textures: deswizzle large block-linear levels in eight-row bands” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1057
- **Banana Native** merged #1058 “Vulkan: keep replaced replay resources alive through submission” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1058
- **Banana Native** merged #1059 “Switch 1: add four experimental PICROSS S profiles” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1059
- **Banana Native** merged #1060 “Android: prewarm shaders for 120 game profiles with startup progress and Skip” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1060
- **Banana Native** merged #1061 “Prepare NUP updates that keep main.npdm in the base package” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1061
- **Banana Native** merged #1063 “Vulkan: reduce repeated searches for unmapped addresses” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1063
- **Banana Native** merged #1064 “Android: stage only changed save files on shared storage” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1064
- **Banana Native** merged #1065 “Android: reject preparation jobs owned by another app package” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1065
- **Banana Native** merged #1066 “Fast Prepare: add targeted shader file lists for seven Switch builds” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1066
- **Banana Native** merged #1068 “Android: select compute build gates and Vulkan recipes per catalog profile” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1068
- **Banana Native** merged #1069 “Restore the pinned-level and driver recommendation checks on android” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1069
- **Banana Native** merged #1070 “Prepare Unreal shaders without replaying compressed NUP prefixes” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1070
- **Banana Native** merged #1071 “Move shader layer cleanup off the Android launch thread” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1071
- **Banana Native** merged #1072 “Use NVN sparse mappings for GPU transfers and indirect commands” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1072
- **Banana Native** merged #1073 “Add opt-in GPU diagnostics to each game and summarize timing samples” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1073
- **Banana Native** merged #1074 “Host: respect keyboard output capacity and validate mount names” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1074
- **Banana Native** merged #1075 “NVN: validate viewport ranges during recording and replay” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1075
- **Banana Native** merged #1076 “Batch adjacent Vulkan pool joins and update each owner once” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1076
- **Banana Native** merged #1077 “Resolve copied Vulkan uniform handles in command order” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1077
- **Banana Native** merged #1078 “Fire Emblem Engage: match Unity compute kernels and target 182 shader files” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1078
- **Banana Native** merged #1079 “Switch: add experimental profiles for 80's OVERDRIVE, Broforce and Is This Seat Taken?” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1079
- **Banana Native** merged #1081 “Vulkan: restore fast segment cache hits and retain hashed gap lookups” (20 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1081
- **GameNative** merged #2636 “Ubisoft: find a game executable that sits in the working directory” (19 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2636
- **GameNative** merged #2639 “EA sign-out: clear the web session so another account can sign in” (19 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2639
- **GameNative** merged #2640 “Ubisoft sign-in: forget the last account so another one can sign in” (19 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2640
- **GameNative** merged #2643 “Overlay: a drive root is a folder, not a link” (19 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2643
- **GameNative** merged #2629 “refactor: edit container with tabs on the left side and easier navigation with controller” (20 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2629
- **GameNative** merged #2630 “DX wrapper: one DXVK + VKD3D entry” (20 Dec 2026) [doc] · matches "vkd3d", "D3D12" https://github.com/utkarshdalal/GameNative/pull/2630
- **GameNative** merged #2645 “Shader cache: Fossilize layer and replay tool no longer load libandroid.so” (20 Dec 2026) [doc] · matches "Samsung" https://github.com/utkarshdalal/GameNative/pull/2645
- **GameNative** merged #2646 “Processor affinity: cores grouped by cluster, wrapped onto more lines” (20 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2646
- **GameNative proton-wine** merged #174 “build-scripts: ship the ICU 68 DLLs from Valve's Proton” (19 Dec 2026) [doc] https://github.com/GameNative/proton-wine/pull/174

### Issues and pull requests that match our questions

- **Banana Native** #1016 “Crash in vkResetCommandBuffer on the system Qualcomm driver (Dec 2023 build) with DM\_VK\_HOSTMEM\_ARENA on; runs with it …” (open, 19 Dec 2026) [report] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1016
- **Banana Native** #1062 “The Legend of Zelda fails to boot (crashes immediately)” (open, 20 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1062
- **GameNative proton-wine** #176 “ntdll: Detect an ARM64 leaf unwind returning to the same context PC” (open, 20 Dec 2026) [report] · matches windows-arm, "arm64ec", "FEX" https://github.com/GameNative/proton-wine/pull/176

### Commits that match our words

- **GameNative** commit 3f1eaf6c4d3c “Add Proton 11.0-3 ARM64ec (5) to the component manifest (#2638)” (19 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/commit/3f1eaf6c4d3c828266fa1955563a0cde4702b7de
- **GameNative** commit 02f37538362c “Rockstar helper version from the download server (#2641)” (19 Dec 2026) [doc] · matches "Rockstar" https://github.com/utkarshdalal/GameNative/commit/02f37538362c59926e2a4d408c4810ab107fdf3d
- **GameNative** commit aecdfb8f9eb8 “DX wrapper: one DXVK + VKD3D entry (#2630)” (20 Dec 2026) [doc] · matches "vkd3d" https://github.com/utkarshdalal/GameNative/commit/aecdfb8f9eb8f541fe028e796e706e1e4a35b4d0

## 19 December 2026

### Needs a look

- **Banana Native** #224 “Low clocks low fps even at 480p”: open → **closed** (19 Dec 2026) [report]. Cited in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/224
- **Banana Native** #264 “Cpu gpu clock going up when in menu and dropping when playing ocerina of time”: open → **closed** (19 Dec 2026) [report]. Cited in research/12-fold7-heat-fix/evidence/L2-the-runners-gpu-clock-floor.md, research/12-fold7-heat-fix/evidence/L5-the-runner-projects-own-guidance-and-device-reports.md, research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/264
- **Banana Native** #792 “No update of banana native???”: open → **closed** (19 Dec 2026) [report]. Cited in research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/792
- **Banana Native** #851 “Skip a pipeline cache save whose blob is the file already written, and save after prewarm”: open → **merged** (19 Dec 2026) [doc]. Cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/851
- **GameNative** merged #2631 “DXVK 3.2.1, VKD3D 3.2 and Turnip v27.0.0-R4 defaults” (19 Dec 2026) [doc] · matches qualcomm-driver, "vkd3d" https://github.com/utkarshdalal/GameNative/pull/2631
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (6 lines added, 6 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7 : 139 of 207 play sessions ( 67% ) were playable , with a median of 32 FPS .
  - added: From sessions in the 180 days up to November 14, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 1,988 of 2,926 sessions ( 68% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 66 of 135 devices with enough data (49%); it is Unreliable on 64 and Broken on 5. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,035 of 1,242 games with enough data (83%) are rated Great or Works; 150 are Unreliable and 57 are Broken. All games on the Samsung Galaxy Z Fold7
  - added: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7: 139 of 207 sessions (67%) were playable, with a median of 32 FPS. A verdict can be worse than the …
  - removed: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7 : 167 of 244 play sessions ( 68% ) were playable , with a median of 32 FPS .
  - removed: From sessions in the 180 days up to December 17, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,510 of 5,105 sessions ( 69% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 93 of 185 devices with enough data (50%); it is Unreliable on 89 and Broken on 3. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,061 of 1,261 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 47 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7: 167 of 244 sessions (68%) were playable, with a median of 32 FPS. A verdict can be worse than the …
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,242 games tested** changed (106 lines added, 106 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,035 of 1,242 games with enough data (83%) are rated Great or Works; 150 are Unreliable and 57 are Broken.
  - added: Based on 45,252 play sessions in the 180 days up to November 14, 2026, of which 36,757 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 207 in total.
  - added: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 115 of 220 sessions playable ( 52% )
  - added: - Grand Theft Auto V Legacy ! Unreliable · 139 of 207 sessions playable ( 67% )
  - added: - Monster Hunter: World ! Unreliable · 117 of 182 sessions playable ( 64% )
  - added: - Grim Dawn ! Unreliable · 108 of 173 sessions playable ( 62% )
  - added: - Lands Of Lore - Guardians of Destiny ! Unreliable · 82 of 164 sessions playable ( 50% )
  - removed: On the Samsung Galaxy Z Fold7, 1,061 of 1,261 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 47 are Broken.
  - removed: Based on 51,884 play sessions in the 180 days up to December 17, 2026, of which 42,319 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 200 in total.
  - removed: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 151 of 275 sessions playable ( 55% )
  - removed: - Grand Theft Auto V Legacy ! Unreliable · 167 of 244 sessions playable ( 68% )
  - removed: - The Sims™ 4 ! Unreliable · 47 of 200 sessions playable ( 24% )
  - removed: - Grim Dawn ! Unreliable · 122 of 189 sessions playable ( 65% )
  - removed: - Astral Party ! Unreliable · 94 of 178 sessions playable ( 53% )
  - … and 196 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 148 devices** changed (146 lines added, 169 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 31 of 148 devices with enough data (21%); it is Unreliable on 111 and Broken on 6.
  - added: Based on 5,881 play sessions in the 180 days up to November 14, 2026, of which 3,157 (54%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: ## Grand Theft Auto V Enhanced by device (148)
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 757 \| 57% \| 51 \|
  - added: \| AYN Odin3 · Adreno 830 \| Unreliable \| 372 \| 59% \| 56 \|
  - added: \| Retroid Pocket 6 · Adreno 740 \| Unreliable \| 270 \| 51% \| 42 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Unreliable \| 250 \| 62% \| 43 \|
  - added: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 181 \| 49% \| 50 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 58 of 168 devices with enough data (35%); it is Unreliable on 103 and Broken on 7.
  - removed: Based on 8,162 play sessions in the 180 days up to December 17, 2026, of which 4,302 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Enhanced by device (168)
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,051 \| 54% \| 50 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Works \| 426 \| 59% \| 57 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 407 \| 67% \| 39 \|
  - removed: \| Retroid Pocket 6 · Adreno 740 \| Unreliable \| 336 \| 54% \| 42 \|
  - removed: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 228 \| 47% \| 49 \|
  - … and 299 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #842 “Docs: Fast Fusion's GRAPHICS modes take effect once confirmed with A; all five measured on the AYN Odin 3 Ultra” (19 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/842
- **Banana Native** merged #891 “nn::codec: VP8 / VP9 on the phone's hardware decoder (Android MediaCodec), libvpx after a failure” (19 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/891
- **Banana Native** merged #961 “Add the ELDEN RING Tarnished Edition Switch 2 profile” (19 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/961
- **Banana Native** merged #965 “Demote early OpKill selections ahead of implicit derivatives in fragment shaders” (19 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/965
- **Banana Native** merged #993 “Update Ryujinx shader sources for Ampere AL2P and SURED and Maxwell PIXLD coverage” (19 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/993
- **Banana Native** merged #996 “Reduce Ampere jump-table branches and fold redundant shader min/max operations” (19 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/996
- **Banana Native** merged #997 “Keep per-location interpolation on indexed Vulkan fragment inputs” (19 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/997
- **GameNative** merged #2632 “Known configs on Adreno 6xx keep their DXVK version” (19 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2632
- **GameNative** merged #2633 “A vkd3d container with an old DXVK loads the default DXVK” (19 Dec 2026) [doc] · matches "vkd3d" https://github.com/utkarshdalal/GameNative/pull/2633
- **GameNative** merged #2634 “Best config request sends the app version name” (19 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2634
- **GameNative** merged #2635 “Async follows the DXVK that is loaded, not the stored keys” (19 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2635

### Issues and pull requests that match our questions

- **Banana Native** #1010 “Mario Kart World on Mali-G1-Ultra (PanVK): killed for low memory while the race loads, game process at 10 GB rss” (open, 18 Dec 2026) [report] · matches "RAM saver", "low memory" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1010
- **Banana Native** #1011 “vk\_android: run Lossless Scaling 4's DXBC frame generation” (open, 19 Dec 2026) [report] · matches "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1011
- **Banana Native** #177 “\[Pokopia\] Proposal: optional Link Play with PC (Wi-Fi / Tailscale)” (closed, 19 Dec 2026) [report] · matches the-phone, adreno-830, "Adreno 830", "Fold 7", "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/177
- **Banana Native** #207 “Donkey Kong Bananza skips drawing some shaders + the game randomly speeds up” (closed, 19 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/207
- **Banana Native** #287 “Add cheats to Fortune Weave” (closed, 19 Dec 2026) [report] · matches "gold" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/287
- **Banana Native** #289 “Random Black Bars With Frame Generation” (closed, 19 Dec 2026) [report] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/289
- **Banana Native** #306 “MKW performance very low last version Banana” (closed, 19 Dec 2026) [report] · matches adreno-830, "8 Elite", "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/306
- **Banana Native** #334 “Mario Kart World - Black Screen, HUD/Map working” (closed, 19 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/334
- **Banana Native** #372 “Underclock switch 2 games log” (open, 19 Dec 2026) [report] · matches "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/372
- **Banana Native** #439 “Stuck on build” (closed, 19 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/439
- **Banana Native** #474 “All games don't work” (closed, 19 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/474
- **Banana Native** #514 “\*DK Bananza\* slow controls” (closed, 19 Dec 2026) [report] · matches firmware, adreno-830, "8 Elite", "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/514
- **Banana Native** #632 “Hyrule Warriors: Age of imprisonment crashing after first loading screen” (open, 19 Dec 2026) [report] · matches "low memory" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/632
- **Banana Native** #638 “Runs with no crashes but lags” (closed, 19 Dec 2026) [report] · matches "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/638
- **GameNative** #2630 “DX wrapper: one DXVK + VKD3D entry” (open, 19 Dec 2026) [report] · matches "vkd3d", "D3D12" https://github.com/utkarshdalal/GameNative/pull/2630

### Commits that match our words

- **Banana Native** commit 028232c0a683 “Merge pull request 'Skip a pipeline cache save whose blob is the file already written, and save after prewarm' (#851) …” (19 Dec 2026) [doc] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/028232c0a6833dd86317e241b39002640f8f31b9
- **GameNative** commit ebfc85ecb85c “DXVK 3.2.1, VKD3D 3.2 and Turnip v27.0.0-R4 defaults (#2631)” (19 Dec 2026) [doc] · matches "vkd3d" https://github.com/utkarshdalal/GameNative/commit/ebfc85ecb85c26d7116757ff67c9b782d61be40c
- **GameNative** commit 9b4ea3a16bce “A vkd3d container with an old DXVK loads the default DXVK (#2633)” (19 Dec 2026) [doc] · matches "vkd3d" https://github.com/utkarshdalal/GameNative/commit/9b4ea3a16bceee345d20036cd366a92455008a47

## 18 December 2026

### Needs a look

- **GameNative** merged #2624 “Windows Media: Wine's decoders on arm64ec Proton 11; Proton 11.0-3 rebuild 4 is the default” (18 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2624
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative** merged #2626 “DXVK 3.2.1 in the manifest; its ARM64EC build is used on ARM64EC Proton” (18 Dec 2026) [doc] · matches windows-arm, "vkd3d", "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2626
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative** merged #2628 “VKD3D 3.2 ARM64EC build on ARM64EC Proton; Turnip v27.0.0-R4 and Gen8 V41 in the manifest, V41 default on Adreno 83x” (18 Dec 2026) [doc] · matches d3d12-arm, windows-arm, "vkd3d", "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2628
  - *Why it matters:* Rule d3d12-arm: GTA V Enhanced runs through vkd3d-proton on ARM64EC (kit/wine/ENHANCED.md). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** released **proton-11.0-3-20261218** “Proton Wine 11.0-3 (proton-11.0-3-20261218)” (18 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261218
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** merged #172 “android: build winedmo with FFmpeg on arm64ec” (18 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/172
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Digger1955/dxvk-gplall** has moved: https://github.com/Digger1955/dxvk-gplall now answers as **Digger1955/dxvk-all**. Update the registry and the citations [doc]
- **iannitram/ACNH-Universal** is gone: https://github.com/iannitram/ACNH-Universal answers HTTP 404. The research cites it 1 times [doc]
- **loopnull3/Hokkaido** is gone: https://github.com/loopnull3/Hokkaido answers HTTP 404. The research cites it 1 times [doc]
- **loopnull3/loopnull2** is gone: https://github.com/loopnull3/loopnull2 answers HTTP 404. The research cites it 1 times [doc]
- **mamcjr/Swap2-Turnip** released **v0.1.2** (pre-release) “Swap2-Turnip 0.1.2 (Mesa 2648b2059f)” (13 Dec 2026) [doc] https://github.com/mamcjr/Swap2-Turnip/releases/tag/v0.1.2
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **mihsian77/wine-proton-builder** released **proton-11.0-3-auto-20261207** (pre-release) “Proton 11.0-3 (bionic)” (7 Dec 2026) [doc] https://github.com/mihsian77/wine-proton-builder/releases/tag/proton-11.0-3-auto-20261207
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **mihsian77/wine-proton-builder** released **proton-11.0-3-20261209** “Proton 11.0-3 (bionic)” (9 Dec 2026) [doc] https://github.com/mihsian77/wine-proton-builder/releases/tag/proton-11.0-3-20261209
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **MythosOfs/Orchid** is gone: https://github.com/MythosOfs/Orchid answers HTTP 404. The research cites it 1 times [doc]
- **ProDanTe69/GameNative67** released **v1.7-unofficial-testkey** (pre-release) “Unofficial GameNative 1.7 - Manual LSFG DLL Picker” (15 Dec 2026) [doc] https://github.com/ProDanTe69/GameNative67/releases/tag/v1.7-unofficial-testkey
  - *Why it matters:* Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **sargunv/orbis** was archived (read-only): no more releases or fixes will come from it. https://github.com/sargunv/orbis [doc]
- **The412Banner/Nightlies** released **vkd3d-proton-nightly-20261210-221844** “VKD3D-Proton Nightly Build - 2026-12-10 22:18:44 UTC” (10 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/vkd3d-proton-nightly-20261210-221844
  - *Why it matters:* Rule d3d12-arm: GTA V Enhanced runs through vkd3d-proton on ARM64EC (kit/wine/ENHANCED.md). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **The412Banner/proton-wine** released **build-bionic-layers-20261206-wine12-rc1** (pre-release) “Wine 12.0-rc1 arm64ec — test layer: upstream Wine 12 · v19 patch set · v19 …” (6 Dec 2026) [doc] https://github.com/The412Banner/proton-wine/releases/tag/build-bionic-layers-20261206-wine12-rc1
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **The412Banner/proton-wine** released **build-bionic-layers-20261212-ogxbox-stablemac** (pre-release) “DroidDeck-Proton 11.0-14.1 arm64ec (bionic), ogxbox + stable MAC …” (12 Dec 2026) [doc] https://github.com/The412Banner/proton-wine/releases/tag/build-bionic-layers-20261212-ogxbox-stablemac
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **The412Banner/proton-wine** released **build-bionic-layers-20261212-v20** “Bionic layers v20 — arm64ec layers ~300 MB smaller · Plague Tale save fix · 6 …” (13 Dec 2026) [doc] https://github.com/The412Banner/proton-wine/releases/tag/build-bionic-layers-20261212-v20
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **thebcd69/bcd-games** released **v0.1.1009** “BCD 0.1.1009 (Beta)” (10 Dec 2026) [doc] https://github.com/thebcd69/bcd-games/releases/tag/v0.1.1009
  - *Why it matters:* Rule gtav-activation: GTA V Legacy is blocked at Activation Required: the account, not the code (STATE, open item 3). Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md.
- **utkarshdalal/vkd3d-proton** released **v3.2-arm64ec** “vkd3d-proton 3.2 ARM64EC (GameNative)” (18 Dec 2026) [doc] https://github.com/utkarshdalal/vkd3d-proton/releases/tag/v3.2-arm64ec
  - *Why it matters:* Rule d3d12-arm: GTA V Enhanced runs through vkd3d-proton on ARM64EC (kit/wine/ENHANCED.md). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (3 lines added, 3 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,510 of 5,105 sessions ( 69% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 93 of 185 devices with enough data (50%); it is Unreliable on 89 and Broken on 3. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,061 of 1,261 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 47 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,507 of 5,102 sessions ( 69% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 91 of 184 devices with enough data (49%); it is Unreliable on 90 and Broken on 3. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,062 of 1,262 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 47 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,261 games tested** changed (49 lines added, 49 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,061 of 1,261 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 47 are Broken.
  - added: Based on 51,884 play sessions in the 180 days up to December 17, 2026, of which 42,319 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: - The Sims™ 4 ! Unreliable · 47 of 200 sessions playable ( 24% )
  - added: - Monster Hunter: World ! Unreliable · 105 of 165 sessions playable ( 64% )
  - added: - Project Zomboid ! Unreliable · 57 of 121 sessions playable ( 47% )
  - added: - Sleeping Dogs: Definitive Edition ! Unreliable · 52 of 75 sessions playable ( 69% )
  - added: - Hogwarts Legacy ! Unreliable · 49 of 75 sessions playable ( 65% )
  - added: Showing the 60 most-played of 1,261 games with at least 5 sessions on this device . Verdicts are the app's own. They can be lower than the playable share suggests (explained above). For …
  - removed: On the Samsung Galaxy Z Fold7, 1,062 of 1,262 games with enough data (84%) are rated Great or Works; 153 are Unreliable and 47 are Broken.
  - removed: Based on 51,709 play sessions in the 180 days up to December 17, 2026, of which 42,182 (82%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: - The Sims™ 4 ! Unreliable · 39 of 170 sessions playable ( 23% )
  - removed: - Monster Hunter: World ! Unreliable · 107 of 167 sessions playable ( 64% )
  - removed: - Project Zomboid ! Unreliable · 55 of 119 sessions playable ( 46% )
  - removed: - Sleeping Dogs: Definitive Edition ! Unreliable · 55 of 80 sessions playable ( 69% )
  - removed: - Hogwarts Legacy ! Unreliable · 52 of 79 sessions playable ( 66% )
  - removed: Showing the 60 most-played of 1,262 games with at least 5 sessions on this device . Verdicts are the app's own. They can be lower than the playable share suggests (explained above). For …
  - … and 82 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (15 lines added, 14 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 58 of 168 devices with enough data (35%); it is Unreliable on 103 and Broken on 7.
  - added: Based on 8,162 play sessions in the 180 days up to December 17, 2026, of which 4,302 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: ## Grand Theft Auto V Enhanced by device (168)
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,051 \| 54% \| 50 \|
  - added: \| AYN Odin3 · Adreno 830 \| Works \| 426 \| 59% \| 57 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 407 \| 67% \| 39 \|
  - added: \| Samsung Galaxy S23 Ultra · Adreno 740 \| Unreliable \| 173 \| 49% \| 54 \|
  - added: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 137 \| 63% \| 59 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 57 of 167 devices with enough data (34%); it is Unreliable on 103 and Broken on 7.
  - removed: Based on 8,144 play sessions in the 180 days up to December 17, 2026, of which 4,292 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Enhanced by device (167)
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,052 \| 54% \| 50 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Works \| 428 \| 60% \| 57 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 400 \| 67% \| 39 \|
  - removed: \| Samsung Galaxy S23 Ultra · Adreno 740 \| Unreliable \| 169 \| 49% \| 54 \|
  - removed: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 136 \| 63% \| 59 \|
  - … and 13 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### New releases and tags

- **MagicBeanDev/Longshot** released **nightly-1662-6e5bb819** (pre-release) “Longshot nightly-1662-6e5bb819” (17 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1662-6e5bb819
- **MagicBeanDev/Longshot** released **nightly-1667-27a47cfe** (pre-release) “Longshot nightly-1667-27a47cfe” (17 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1667-27a47cfe
- **MagicBeanDev/Longshot** released **nightly-1669-ffd5379c** (pre-release) “Longshot nightly-1669-ffd5379c” (18 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1669-ffd5379c
- **MagicBeanDev/Longshot** released **nightly-1670-2134a0a2** (pre-release) “Longshot nightly-1670-2134a0a2” (18 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1670-2134a0a2
- **MagicBeanDev/Longshot** released **nightly-1675-12a3b300** (pre-release) “Longshot nightly-1675-12a3b300” (18 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1675-12a3b300
- **MagicBeanDev/Longshot** released **nightly-1676-52eda508** (pre-release) “Longshot nightly-1676-52eda508” (18 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1676-52eda508
- **MagicBeanDev/Longshot** released **nightly-1677-8a2fe0ce** (pre-release) “Longshot nightly-1677-8a2fe0ce” (18 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1677-8a2fe0ce
- **MagicBeanDev/Longshot** released **nightly-1679-ca22c9bd** (pre-release) “Longshot nightly-1679-ca22c9bd” (18 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1679-ca22c9bd
- **MagicBeanDev/Longshot** released **nightly-1680-1766156b** (pre-release) “Longshot nightly-1680-1766156b” (18 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1680-1766156b
- **MagicBeanDev/Longshot** released **nightly-1681-b890b20e** (pre-release) “Longshot nightly-1681-b890b20e” (18 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1681-b890b20e
- **bryanthaboi/gen1recomp** released **v0.4.17** “0.4.17” (17 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.17
- **bryanthaboi/gen1recomp** released **v0.4.18** “0.4.18” (17 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.18
- **Darkaxt/Shipwright-Android-Dual-Screen-Bleeding-Edge** released **9.3.2.1** “Ship of Harkinian 9.3.2.1 - Android Dual Screen” (16 Dec 2026) [doc] https://github.com/Darkaxt/Shipwright-Android-Dual-Screen-Bleeding-Edge/releases/tag/9.3.2.1
- **DeathThoughts/OneOS-test** released **oneos-build-49076703164** (pre-release) “OneOS debug build 49076703164” (13 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/oneos-build-49076703164
- **DeathThoughts/OneOS-test** released **oneos-build-49114037949** (pre-release) “OneOS debug build 49114037949” (13 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/oneos-build-49114037949
- **DeathThoughts/OneOS-test** released **oneos-build-49119018619** (pre-release) “OneOS debug build 49119018619” (13 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/oneos-build-49119018619
- **DeathThoughts/OneOS-test** released **oneos-build-49144870463** (pre-release) “OneOS debug build 49144870463” (13 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/oneos-build-49144870463
- **DeathThoughts/OneOS-test** released **oneos-build-49146344619** (pre-release) “OneOS debug build 49146344619” (13 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/oneos-build-49146344619
- **DeathThoughts/OneOS-test** released **oneos-build-49217608002** (pre-release) “OneOS debug build 49217608002” (14 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/oneos-build-49217608002
- **DeathThoughts/OneOS-test** released **oneos-build-49339950235** (pre-release) “OneOS debug build 49339950235” (14 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/oneos-build-49339950235
- **DeathThoughts/OneOS-test** released **oneos-build-49652609155** (pre-release) “OneOS debug build 49652609155” (15 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/oneos-build-49652609155
- **DeathThoughts/OneOS-test** released **evox12.4-treble-s23-experimental-20261201** (pre-release) “Evolution X 12.4 Treble — Galaxy S23 (Experimental)” (17 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/evox12.4-treble-s23-experimental-20261201
- **DeathThoughts/OneOS-test** released **evox-dm1q-payloads-v1** (pre-release) “Fork patch payloads · evox-dm1q-payloads-v1” (17 Dec 2026) [doc] https://github.com/DeathThoughts/OneOS-test/releases/tag/evox-dm1q-payloads-v1
- **Digger1955/dxvk-gplall** released **DXVK-ALL-2.6.10-1** “2.6.10-1” (15 Dec 2026) [doc] https://github.com/Digger1955/dxvk-all/releases/tag/DXVK-ALL-2.6.10-1
- **Dreamucxe/GameCore** released **v5.18.0** “GameCore 5.18.0 — faster startup and clearer copy” (9 Dec 2026) [doc] https://github.com/Dreamucxe/GameCore/releases/tag/v5.18.0
- **Dreamucxe/GameCore** released **v5.18.1** “GameCore 5.18.1 — the plugin theme arrives at once” (14 Dec 2026) [doc] https://github.com/Dreamucxe/GameCore/releases/tag/v5.18.1
- **Droid-Deck/DroidDeck** released **0.8.0** “DroidDeck 0.8.0” (7 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck/releases/tag/0.8.0
- **Droid-Deck/DroidDeck** released **0.8.0085** “DroidDeck 0.8.0085” (11 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck/releases/tag/0.8.0085
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Proton-11-14.5** “DroidDeck-Proton 11-14.5” (7 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Proton-11-14.5
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Bionic-14.1-r192** (pre-release) “DroidDeck-Bionic 14.1 r192 (test build)” (9 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Bionic-14.1-r192
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Bionic-14.1-r223** (pre-release) “DroidDeck-Bionic 14.1 r223 (test build)” (10 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Bionic-14.1-r223
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Proton-11-14.6** “DroidDeck-Proton 11-14.6” (11 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Proton-11-14.6
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Bionic-14.1-r289** (pre-release) “DroidDeck-Bionic 14.1 r289 (test build)” (12 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Bionic-14.1-r289
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Bionic-14.1-r297** (pre-release) “DroidDeck-Bionic 14.1 r297 (test build)” (12 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Bionic-14.1-r297
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Proton-11-14.7** “DroidDeck-Proton 11-14.7” (13 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Proton-11-14.7
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Proton-11-14.8** “DroidDeck-Proton 11-14.8” (14 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Proton-11-14.8
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Bionic-19.1-r1** “DroidDeck-Bionic 19.1 r1” (16 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Bionic-19.1-r1
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Proton-11-19.1** “DroidDeck-Proton 11-19.1” (16 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Proton-11-19.1
- **edde746/plezy** released **3.0.0-beta.6** (pre-release) “Plezy 3.0.0 beta 6” (9 Dec 2026) [doc] https://github.com/edde746/plezy/releases/tag/3.0.0-beta.6
- **edde746/plezy** released **3.0.0-beta.7** (pre-release) “Plezy 3.0.0 beta 7” (11 Dec 2026) [doc] https://github.com/edde746/plezy/releases/tag/3.0.0-beta.7
- **edde746/plezy** released **3.0.0-beta.8** (pre-release) “Plezy 3.0.0 beta 8” (12 Dec 2026) [doc] https://github.com/edde746/plezy/releases/tag/3.0.0-beta.8
- **edde746/plezy** released **3.0.0-beta.9** (pre-release) “Plezy 3.0.0 beta 9” (14 Dec 2026) [doc] https://github.com/edde746/plezy/releases/tag/3.0.0-beta.9
- **edde746/plezy** released **3.0.0-beta.10** (pre-release) “Plezy 3.0.0 beta 10” (15 Dec 2026) [doc] https://github.com/edde746/plezy/releases/tag/3.0.0-beta.10
- **edde746/plezy** released **3.0.0-beta.11** (pre-release) “Plezy 3.0.0 beta 11” (17 Dec 2026) [doc] https://github.com/edde746/plezy/releases/tag/3.0.0-beta.11
- **faux123/turnip-faux123-driver** released **v1.3.1** “turnip\_faux123 v1.3.1 turbo” (10 Dec 2026) [doc] https://github.com/faux123/turnip-faux123-driver/releases/tag/v1.3.1
- **frankea/Whisky** released **v4.9.0-beta.1** (pre-release) “Wine Libraries v4.9.0-beta.1 (GPTK, Wine 11.23)” (13 Dec 2026) [doc] https://github.com/frankea/Whisky/releases/tag/v4.9.0-beta.1
- **frankea/Whisky** released **app-v3.10.6** “Whisky 3.10.6” (15 Dec 2026) [doc] https://github.com/frankea/Whisky/releases/tag/app-v3.10.6
- **ggml-org/llama.cpp** released **b13411** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13411
- **ggml-org/llama.cpp** released **b13412** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13412
- **ggml-org/llama.cpp** released **b13413** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13413
- **ggml-org/llama.cpp** released **b13414** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13414
- **ggml-org/llama.cpp** released **b13415** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13415
- **ggml-org/llama.cpp** released **b13417** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13417
- **ggml-org/llama.cpp** released **b13418** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13418
- **ggml-org/llama.cpp** released **b13432** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13432
- **ggml-org/llama.cpp** released **b13433** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13433
- **ggml-org/llama.cpp** released **b13435** (pre-release) (17 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13435
- **google-ai-edge/LiteRT** released **v2.4.2** (11 Dec 2026) [doc] https://github.com/google-ai-edge/LiteRT/releases/tag/v2.4.2
- **google-ai-edge/LiteRT** released **v2.5.0** (17 Dec 2026) [doc] https://github.com/google-ai-edge/LiteRT/releases/tag/v2.5.0
- **GrapheneOS/platform_build_release** tagged **2026120600** (no date) [doc] https://github.com/GrapheneOS/platform_build_release/releases/tag/2026120600
- **GrapheneOS/platform_build_release** tagged **2026121000** (no date) [doc] https://github.com/GrapheneOS/platform_build_release/releases/tag/2026121000
- **GrapheneOS/platform_build_release** tagged **2026121600** (no date) [doc] https://github.com/GrapheneOS/platform_build_release/releases/tag/2026121600
- **GrapheneOS/platform_frameworks_native** tagged **2026120600** (no date) [doc] https://github.com/GrapheneOS/platform_frameworks_native/releases/tag/2026120600
- **GrapheneOS/platform_frameworks_native** tagged **2026121000** (no date) [doc] https://github.com/GrapheneOS/platform_frameworks_native/releases/tag/2026121000
- **GrapheneOS/platform_frameworks_native** tagged **2026121600** (no date) [doc] https://github.com/GrapheneOS/platform_frameworks_native/releases/tag/2026121600
- **home-assistant/android** released **2026.12.2** (pre-release) (10 Dec 2026) [doc] https://github.com/home-assistant/android/releases/tag/2026.12.2
- **home-assistant/android** released **2026.12.3** (pre-release) (15 Dec 2026) [doc] https://github.com/home-assistant/android/releases/tag/2026.12.3
- **hrydgard/ppsspp** released **v2.0** (9 Dec 2026) [doc] https://github.com/hrydgard/ppsspp/releases/tag/v2.0
- **hrydgard/ppsspp** released **v2.0.1** (16 Dec 2026) [doc] https://github.com/hrydgard/ppsspp/releases/tag/v2.0.1
- **igawa6/peanuts-native** released **kits-0.2** (pre-release) “Build kits 0.2” (10 Dec 2026) [doc] https://github.com/igawa6/peanuts-native/releases/tag/kits-0.2
- **igawa6/peanuts-native** released **v0.2.0-1** “Peanuts Native 0.2.0 - Peanut Butter” (10 Dec 2026) [doc] https://github.com/igawa6/peanuts-native/releases/tag/v0.2.0-1
- **igawa6/peanuts-native** released **v0.2.1-1** “Peanuts Native 0.2.1” (12 Dec 2026) [doc] https://github.com/igawa6/peanuts-native/releases/tag/v0.2.1-1
- **igawa6/peanuts-native** released **v0.2.2-1** (pre-release) “Peanuts Native 0.2.2 - Beta” (15 Dec 2026) [doc] https://github.com/igawa6/peanuts-native/releases/tag/v0.2.2-1
- **igawa6/peanuts-native** released **v0.2.2.1-1** “Peanuts Native 0.2.2” (15 Dec 2026) [doc] https://github.com/igawa6/peanuts-native/releases/tag/v0.2.2.1-1
- **jhaizhou-ops/S2Arm** released **v0.7.3** (8 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.7.3
- **jhaizhou-ops/S2Arm** released **v0.7.4** (8 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.7.4
- **jhaizhou-ops/S2Arm** released **impactor-v2.7.3-s2a9** (pre-release) “Impactor / plumesign v2.7.3-s2a9（S2Arm 打包用修改版）” (11 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/impactor-v2.7.3-s2a9
- **jhaizhou-ops/S2Arm** released **v0.8.0** (13 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.8.0
- **jhaizhou-ops/S2Arm** released **v0.8.1** (13 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.8.1
- **jhaizhou-ops/S2Arm** released **v0.8.2** (13 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.8.2
- **jhaizhou-ops/S2Arm** released **v0.8.3** (14 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.8.3
- **jhaizhou-ops/S2Arm** released **harmony-jit-test-1217** (pre-release) “鸿蒙 JIT 测试包（测试版，非正式）” (17 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/harmony-jit-test-1217
- **jhaizhou-ops/S2Arm** released **harmony-test-1218** (pre-release) “鸿蒙测试包 0bab877403（测试版，非正式）” (18 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/harmony-test-1218
- **KhronosGroup/Vulkan-Docs** tagged **v1.4.371** (no date) [doc] https://github.com/KhronosGroup/Vulkan-Docs/releases/tag/v1.4.371
- **KhronosGroup/Vulkan-Docs** tagged **v1.4.372** (no date) [doc] https://github.com/KhronosGroup/Vulkan-Docs/releases/tag/v1.4.372
- **KhronosGroup/Vulkan-Headers** tagged **vulkan-sdk-1.4.370.0** (no date) [doc] https://github.com/KhronosGroup/Vulkan-Headers/releases/tag/vulkan-sdk-1.4.370.0
- **KhronosGroup/Vulkan-Headers** tagged **v1.4.371** (no date) [doc] https://github.com/KhronosGroup/Vulkan-Headers/releases/tag/v1.4.371
- **KhronosGroup/Vulkan-Headers** tagged **v1.4.372** (no date) [doc] https://github.com/KhronosGroup/Vulkan-Headers/releases/tag/v1.4.372
- **KhronosGroup/Vulkan-Loader** tagged **vulkan-sdk-1.4.370.0** (no date) [doc] https://github.com/KhronosGroup/Vulkan-Loader/releases/tag/vulkan-sdk-1.4.370.0
- **KhronosGroup/Vulkan-Loader** tagged **v1.4.371** (no date) [doc] https://github.com/KhronosGroup/Vulkan-Loader/releases/tag/v1.4.371
- **KhronosGroup/Vulkan-Loader** tagged **v1.4.372** (no date) [doc] https://github.com/KhronosGroup/Vulkan-Loader/releases/tag/v1.4.372
- **lfdevs/mesa-for-android-container** released **panvk-27.0.0-devel-20261025-r1-amd64** (pre-release) “\[AMD64 BUILD\] panvk-27.0.0-devel-20261025-r1-amd64” (12 Dec 2026) [doc] https://github.com/lfdevs/mesa-for-android-container/releases/tag/panvk-27.0.0-devel-20261025-r1-amd64
- **llvm/llvm-project** released **llvmorg-23.1.8** “LLVM 23.1.8” (15 Dec 2026) [doc] https://github.com/llvm/llvm-project/releases/tag/llvmorg-23.1.8
- **MastaG/linux-cachyos-bc250** released **test-issue20-3** (pre-release) “Test kernel for #20 (opt-in relink mode detour), 7.3.9” (17 Dec 2026) [doc] https://github.com/MastaG/linux-cachyos-bc250/releases/tag/test-issue20-3
- **metalsharp/MetalSharp-Wine** released **v14.0** “MetalSharp Wine 14.0” (7 Dec 2026) [doc] https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v14.0
- **metalsharp/MetalSharp-Wine** released **v15.0** “MetalSharp Wine 15.0” (13 Dec 2026) [doc] https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v15.0
- **metalsharp/MetalSharp-Wine** released **v15.5** “MetalSharp Wine 15.5” (15 Dec 2026) [doc] https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v15.5
- **metalsharp/MetalSharp-Wine** released **v16.0** “MetalSharp Wine 16.0” (16 Dec 2026) [doc] https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v16.0
- **MisterAlex95/Xrecomp** released **xrecomp-v0.19.6** “XRecomp v0.19.6” (10 Dec 2026) [doc] https://github.com/MisterAlex95/Xrecomp/releases/tag/xrecomp-v0.19.6
- **MisterAlex95/Xrecomp** released **xrecomp-v0.19.7** “XRecomp v0.19.7” (14 Dec 2026) [doc] https://github.com/MisterAlex95/Xrecomp/releases/tag/xrecomp-v0.19.7
- **MisterAlex95/Xrecomp** released **xrecomp-v0.19.8** “XRecomp v0.19.8” (16 Dec 2026) [doc] https://github.com/MisterAlex95/Xrecomp/releases/tag/xrecomp-v0.19.8
- **MisterAlex95/Xrecomp** released **xrecomp-v0.19.9** “XRecomp v0.19.9” (16 Dec 2026) [doc] https://github.com/MisterAlex95/Xrecomp/releases/tag/xrecomp-v0.19.9
- **MisterAlex95/Xrecomp** released **xrecomp-v0.19.10** “XRecomp v0.19.10” (17 Dec 2026) [doc] https://github.com/MisterAlex95/Xrecomp/releases/tag/xrecomp-v0.19.10
- **MrPurple666/purple-turnip** released **vturnip\_mrpurple\_T31-toasted.adpkg** “turnip\_mrpurple\_T31-toasted.adpkg” (10 Dec 2026) [doc] https://github.com/MrPurple666/purple-turnip/releases/tag/vturnip_mrpurple_T31-toasted.adpkg
- **MrPurple666/purple-turnip** released **vturnip\_mrpurple\_T31v2-toasted.adpkg** “turnip\_mrpurple\_T31v2-toasted.adpkg” (11 Dec 2026) [doc] https://github.com/MrPurple666/purple-turnip/releases/tag/vturnip_mrpurple_T31v2-toasted.adpkg
- **niceandeevee/GameNative** released **fex-2611-bp-lto** (pre-release) “FEX 2611-bp-lto” (6 Dec 2026) [doc] https://github.com/niceandeevee/GameNative/releases/tag/fex-2611-bp-lto
- **niceandeevee/GameNative** released **fex-2611-tuned** (pre-release) “FEX 2611-tuned” (10 Dec 2026) [doc] https://github.com/niceandeevee/GameNative/releases/tag/fex-2611-tuned
- **niceandeevee/GameNative** released **fex-2611-generic** (pre-release) “FEX 2611-generic” (11 Dec 2026) [doc] https://github.com/niceandeevee/GameNative/releases/tag/fex-2611-generic
- **official-stockfish/Stockfish** released **stockfish-dev-20261213-84eda064** (pre-release) “Stockfish dev-20261213-84eda064” (13 Dec 2026) [doc] https://github.com/official-stockfish/Stockfish/releases/tag/stockfish-dev-20261213-84eda064
- **OTPR26/Ocarina-ReTuned** released **v0.9.2** (pre-release) “Ocarina ReTuned Preview 0.9.2” (7 Dec 2026) [doc] https://github.com/OTPR26/Ocarina-ReTuned/releases/tag/v0.9.2
- **PetarKirov/sparkles** released **nightly-20261214-0902f20e3** (pre-release) “Nightly 2026-12-14 (0902f20e3)” (14 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261214-0902f20e3
- **PetarKirov/sparkles** released **nightly-20261214-02250dbdc** (pre-release) “Nightly 2026-12-14 (02250dbdc)” (14 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261214-02250dbdc
- **PetarKirov/sparkles** released **nightly-20261217-7cbb6d62b** (pre-release) “Nightly 2026-12-17 (7cbb6d62b)” (17 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261217-7cbb6d62b
- **PetarKirov/sparkles** released **nightly-20261217-dec5bb455** (pre-release) “Nightly 2026-12-17 (dec5bb455)” (17 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261217-dec5bb455
- **PetarKirov/sparkles** released **nightly-20261217-4c305fbf8** (pre-release) “Nightly 2026-12-17 (4c305fbf8)” (17 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261217-4c305fbf8
- **PetarKirov/sparkles** released **nightly-20261217-0bb000224** (pre-release) “Nightly 2026-12-17 (0bb000224)” (17 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261217-0bb000224
- **PetarKirov/sparkles** released **nightly-20261218-64eedfcde** (pre-release) “Nightly 2026-12-18 (64eedfcde)” (18 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261218-64eedfcde
- **phforner0/Xendroid-Plus** released **XenDroid-v222-b0faeae4** “Xendroid+ 0.5.1” (10 Dec 2026) [doc] https://github.com/phforner0/Xendroid-Plus/releases/tag/XenDroid-v222-b0faeae4
- **phforner0/Xendroid-Plus** released **XenDroid-v241-0d281097** “Xendroid+ 0.5.2” (14 Dec 2026) [doc] https://github.com/phforner0/Xendroid-Plus/releases/tag/XenDroid-v241-0d281097
- **phforner0/Xendroid-Plus** released **XenDroid-v247-b02ef697** “Xendroid+ 0.5.3” (14 Dec 2026) [doc] https://github.com/phforner0/Xendroid-Plus/releases/tag/XenDroid-v247-b02ef697
- **phforner0/Xendroid-Plus** released **XenDroid-v250-33a6acbe** “Xendroid+ 0.5.4” (15 Dec 2026) [doc] https://github.com/phforner0/Xendroid-Plus/releases/tag/XenDroid-v250-33a6acbe
- **phforner0/Xendroid-Plus** released **XenDroid-v256-88bf4d48** “Xendroid+ 0.5.5” (15 Dec 2026) [doc] https://github.com/phforner0/Xendroid-Plus/releases/tag/XenDroid-v256-88bf4d48
- **phforner0/Xendroid-Plus** released **XenDroid-v261-6e5400e6** “Xendroid+ 0.5.6” (15 Dec 2026) [doc] https://github.com/phforner0/Xendroid-Plus/releases/tag/XenDroid-v261-6e5400e6
- **PickleHik3/tlstore** released **2026.12.13-2** “tlstore 2026.12.13-2” (13 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/2026.12.13-2
- **PickleHik3/tlstore** released **bins-2026.12.14** (pre-release) “Binaries bins-2026.12.14” (14 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/bins-2026.12.14
- **PickleHik3/tlstore** released **bins-2026.12.15** (pre-release) “Binaries bins-2026.12.15” (15 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/bins-2026.12.15
- **PickleHik3/tlstore** released **2026.12.15** “tlstore 2026.12.15” (15 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/2026.12.15
- **PickleHik3/tlstore** released **bins-2026.12.17** (pre-release) “Binaries bins-2026.12.17” (17 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/bins-2026.12.17
- **PickleHik3/tlstore** released **2026.12.17** “tlstore 2026.12.17” (17 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/2026.12.17
- **PickleHik3/tlstore** released **bins-2026.12.17-2** (pre-release) “Binaries bins-2026.12.17-2” (17 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/bins-2026.12.17-2
- **PickleHik3/tlstore** released **2026.12.17-2** “tlstore 2026.12.17-2” (17 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/2026.12.17-2
- **PickleHik3/tlstore** released **bins-2026.12.17-3** (pre-release) “Binaries bins-2026.12.17-3” (17 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/bins-2026.12.17-3
- **PickleHik3/tlstore** released **2026.12.17-3** “tlstore 2026.12.17-3” (17 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/2026.12.17-3
- **Pipetto-crypto/mesa** released **v0.0.3** (17 Dec 2026) [doc] https://github.com/Pipetto-crypto/mesa/releases/tag/v0.0.3
- **pixl27/ProjectReLink** released **build-tools** (pre-release) (7 Dec 2026) [doc] https://github.com/pixl27/ProjectReLink/releases/tag/build-tools
- **pixl27/ProjectReLink** released **v0.7.9.5-rc1** (pre-release) (7 Dec 2026) [doc] https://github.com/pixl27/ProjectReLink/releases/tag/v0.7.9.5-rc1
- **pixl27/ProjectReLink** released **v0.7.9.5** (7 Dec 2026) [doc] https://github.com/pixl27/ProjectReLink/releases/tag/v0.7.9.5
- **pythonlover02/DXVK-Sarek** released **v1.15.0** “1.15.0 Released” (13 Dec 2026) [doc] https://github.com/pythonlover02/dxvk-sarek/releases/tag/v1.15.0
- **qemu/qemu** tagged **v11.2.0-rc4** (no date) [doc] https://github.com/qemu/qemu/releases/tag/v11.2.0-rc4
- **qemu/qemu** tagged **v11.2.0** (no date) [doc] https://github.com/qemu/qemu/releases/tag/v11.2.0
- **qualcomm-linux/kgsl** released **v2.0.4** (7 Dec 2026) [doc] https://github.com/qualcomm-linux/kgsl/releases/tag/v2.0.4
- **sabamdarif/termux-desktop** released **panvk-kbase-v26.3.1** “PanVK-kbase 26.3.1” (12 Dec 2026) [doc] https://github.com/sabamdarif/termux-desktop/releases/tag/panvk-kbase-v26.3.1
- **seedds/nxnative** released **gui-v1.0.202612180711** “nxnative macOS GUI 1.0.202612180711” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612180711
- **seedds/nxnative** released **gui-v1.0.202612180718** “nxnative macOS GUI 1.0.202612180718” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612180718
- **seedds/nxnative** released **gui-v1.0.202612180722** “nxnative macOS GUI 1.0.202612180722” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612180722
- **seedds/nxnative** released **gui-v1.0.202612180904** “nxnative macOS GUI 1.0.202612180904” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612180904
- **seedds/nxnative** released **gui-v1.0.202612181014** “nxnative macOS GUI 1.0.202612181014” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612181014
- **seedds/nxnative** released **gui-v1.0.202612181232** “nxnative macOS GUI 1.0.202612181232” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612181232
- **seedds/nxnative** released **gui-v1.0.202612181242** “nxnative macOS GUI 1.0.202612181242” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612181242
- **seedds/nxnative** released **gui-v1.0.202612181252** “nxnative macOS GUI 1.0.202612181252” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612181252
- **seedds/nxnative** released **gui-v1.0.202612181346** “nxnative macOS GUI 1.0.202612181346” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612181346
- **seedds/nxnative** released **gui-v1.0.202612181541** “nxnative macOS GUI 1.0.202612181541” (18 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612181541
- **shader-slang/slang** released **v2026.24** (11 Dec 2026) [doc] https://github.com/shader-slang/slang/releases/tag/v2026.24
- **shader-slang/slang** released **v2026.24.1** (15 Dec 2026) [doc] https://github.com/shader-slang/slang/releases/tag/v2026.24.1
- **shirai91/nx2android** released **v0.5.0** “nx2android v0.5.0” (7 Dec 2026) [doc] https://github.com/shirai91/nx2android/releases/tag/v0.5.0
- **stenzek/duckstation** released **v0.1-13119** (6 Dec 2026) [doc] https://github.com/stenzek/duckstation/releases/tag/v0.1-13119
- **stenzek/duckstation** released **v0.1-13173** (12 Dec 2026) [doc] https://github.com/stenzek/duckstation/releases/tag/v0.1-13173
- **termux/termux-packages** released **bootstrap-2026.12.13-r1+apt.android-7** “Bootstrap archives for Termux application (apt.android-7)” (13 Dec 2026) [doc] https://github.com/termux/termux-packages/releases/tag/bootstrap-2026.12.13-r1%2Bapt.android-7
- **The412Banner/Bannerlator** released **3.3.2** “Bannerlator 3.3.2” (13 Dec 2026) [doc] https://github.com/The412Banner/Bannerlator/releases/tag/3.3.2
- **The412Banner/Bannerlator** released **3.4.0** “Bannerlator 3.4.0” (15 Dec 2026) [doc] https://github.com/The412Banner/Bannerlator/releases/tag/3.4.0
- **The412Banner/Bannerlator** released **3.4.1** “Bannerlator 3.4.1” (17 Dec 2026) [doc] https://github.com/The412Banner/Bannerlator/releases/tag/3.4.1
- **The412Banner/Nightlies** released **dxvk-3.2.1** “DXVK 3.2.1 Stable — all flavors” (8 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/dxvk-3.2.1
- **The412Banner/Nightlies** released **nightly-20261217-152425** “Emulation Nightly Build - 2026-12-17 15:24:25 UTC” (17 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261217-152425
- **The412Banner/Nightlies** released **nightly-20261217-161522** “Emulation Nightly Build - 2026-12-17 16:15:22 UTC” (17 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261217-161522
- **The412Banner/Nightlies** released **nightly-20261217-205927** “Emulation Nightly Build - 2026-12-17 20:59:27 UTC” (17 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261217-205927
- **The412Banner/Nightlies** released **nightly-20261218-000833** “Emulation Nightly Build - 2026-12-18 00:08:33 UTC” (18 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261218-000833
- **The412Banner/Nightlies** released **nightly-20261218-061018** “Emulation Nightly Build - 2026-12-18 06:10:18 UTC” (18 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261218-061018
- **The412Banner/Nightlies** released **nightly-20261218-133610** “Emulation Nightly Build - 2026-12-18 13:36:10 UTC” (18 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261218-133610
- **The412Banner/Nightlies** released **nightly-20261218-152029** “Emulation Nightly Build - 2026-12-18 15:20:29 UTC” (18 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261218-152029
- **The412Banner/proton-wine** released **build-bionic-layers-20261215-ge1119** (pre-release) “DroidDeck-Proton 11.0-19.1 (bionic), GE-Proton11-19 base (DroidDeck-Bionic test)” (16 Dec 2026) [doc] https://github.com/The412Banner/proton-wine/releases/tag/build-bionic-layers-20261215-ge1119
- **thebcd69/bcd-games** released **v0.1.1005** “BCD 0.1.1005 (Beta)” (8 Dec 2026) [doc] https://github.com/thebcd69/bcd-games/releases/tag/v0.1.1005
- **thebcd69/bcd-games** released **v0.1.1012** “BCD 0.1.1012 (Beta)” (14 Dec 2026) [doc] https://github.com/thebcd69/bcd-games/releases/tag/v0.1.1012
- **thebcd69/bcd-games** released **v0.1.1014** “BCD 0.1.1014 (Beta)” (16 Dec 2026) [doc] https://github.com/thebcd69/bcd-games/releases/tag/v0.1.1014
- **torvalds/linux** tagged **v7.4-rc6** (no date) [doc] https://github.com/torvalds/linux/releases/tag/v7.4-rc6
- **torvalds/linux** tagged **v7.4-rc7** (no date) [doc] https://github.com/torvalds/linux/releases/tag/v7.4-rc7
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-496850-20261217-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-496850-20261217-pf461d7-wf39672-d882df4-vf5210c
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-496865-20261217-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-496865-20261217-pf461d7-wf39672-d882df4-vf5210c
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-496885-20261217-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-496885-20261217-pf461d7-wf39672-d882df4-vf5210c
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-496902-20261217-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-496902-20261217-pf461d7-w4d0bb5-d882df4-vf5210c
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-497358-20261217-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-497358-20261217-pf461d7-w69ecdf-d882df4-vf5210c
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-497396-20261217-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-497396-20261217-pf461d7-w27c390-d882df4-vf5210c
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-497640-20261218-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-497640-20261218-pf461d7-w5b126e-d882df4-vf5210c
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-497650-20261218-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-497650-20261218-pf461d7-w7d4911d-d882df4-vf5210c
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-497677-20261218-pf461d7 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-497677-20261218-pf461d7-w7f4bef-d882df4-vf5210c
- **YurNayt/YurNLator** released **v1.3.0** “YurNLator v1.3.0” (15 Dec 2026) [doc] https://github.com/YurNayt/YurNLator/releases/tag/v1.3.0
- **YurNayt/YurNLator** released **v1.3.1** “YurNLator v1.3.1” (17 Dec 2026) [doc] https://github.com/YurNayt/YurNLator/releases/tag/v1.3.1
- **ZeldaWWHDRecomp/ZeldaWWHDRecomp** released **v0.6.0** (8 Dec 2026) [doc] https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp/releases/tag/v0.6.0
- **ZeldaWWHDRecomp/ZeldaWWHDRecomp** released **v0.6.1** (8 Dec 2026) [doc] https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp/releases/tag/v0.6.1
- **ZeldaWWHDRecomp/ZeldaWWHDRecomp** released **v0.6.2** (10 Dec 2026) [doc] https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp/releases/tag/v0.6.2
- **zFitness/nx2androidX** released **v0.5.0-alpha01** “nx2Arm v0.5.0-alpha01” (8 Dec 2026) [doc] https://github.com/zFitness/nx2arm/releases/tag/v0.5.0-alpha01
- **zortos293/Lichii** released **build-596** “Lichii nx2 build 596 (bacd3ee)” (8 Dec 2026) [doc] https://github.com/zortos293/Lichii/releases/tag/build-596
- **zortos293/Lichii** released **nightly** (pre-release) “Nightly · 18 Dec 2026 · 12:42 UTC” (10 Dec 2026) [doc] https://github.com/zortos293/Lichii/releases/tag/nightly
- **zortos293/Lichii** released **build-650** “Lichii nx2 build 650 (4c0e80c)” (10 Dec 2026) [doc] https://github.com/zortos293/Lichii/releases/tag/build-650
- **zortos293/Lichii** released **build-715** “Lichii 2026.12.1” (16 Dec 2026) [doc] https://github.com/zortos293/Lichii/releases/tag/build-715

### Quoted code that changed

- **chaotic-cx/mesa-mirror** `docs/android.rst` (main) changed: “docs/android: Use versioned target triple for bindgen” (15 Dec 2026) [doc]. Quoted in research/adreno-830/notes/verification/custom-drivers.verify.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/android.rst
- **chaotic-cx/mesa-mirror** `docs/envvars.rst` (main) changed: “anv: add debug tracking of dirty gfx bits” (16 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/envvars.rst
- **chaotic-cx/mesa-mirror** `docs/relnotes/new_features.txt` (main) changed: “pco, pvr: add support for depth clamping” (18 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/custom-drivers.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/new_features.txt
- **chaotic-cx/mesa-mirror** `src/freedreno/common/freedreno_dev_info.h` (main) changed: “ir3: Wire up bffmad\_mixed\_ir3” (17 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/silicon-architecture.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_dev_info.h
- **chaotic-cx/mesa-mirror** `src/freedreno/common/freedreno_dev_info.py` (main) changed: “tu/a8xx: Add and handle QCTDD11454083\_indexed\_draw\_degenerate\_prims quirk” (11 Dec 2026) [doc]. Quoted in research/adreno-830/notes/silicon-architecture.md, research/adreno-830/notes/verification/silicon-architecture.verify.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_dev_info.py
- **chaotic-cx/mesa-mirror** `src/freedreno/common/freedreno_devices.py` (main) changed: “ir3: Wire up bffmad\_mixed\_ir3” (17 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/silicon-architecture.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/silicon-architecture.verify.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_devices.py
- **chaotic-cx/mesa-mirror** `src/freedreno/ir3/ir3.c` (main) changed: “freedreno,ir3: model dual wave pair dispatch of A8XX FS” (9 Dec 2026) [doc]. Quoted in research/adreno-830/notes/silicon-architecture.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/ir3/ir3.c
- **chaotic-cx/mesa-mirror** `src/freedreno/ir3/ir3_compiler.c` (main) changed: “ir3: Wire up bffmad\_mixed\_ir3” (17 Dec 2026) [doc]. Quoted in research/adreno-830/notes/silicon-architecture.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/ir3/ir3_compiler.c
- **chaotic-cx/mesa-mirror** `src/freedreno/vulkan/tu_autotune.cc` (main) changed: “tu: move fence\_before helper into tu\_knl.h” (8 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/silicon-architecture.md, research/adreno-830/notes/verification/silicon-architecture.verify.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_autotune.cc
- **chaotic-cx/mesa-mirror** `src/freedreno/vulkan/tu_cmd_buffer.cc` (main) changed: “freedreno: Document mesh shading registers” (17 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/silicon-architecture.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_cmd_buffer.cc
- **chaotic-cx/mesa-mirror** `src/freedreno/vulkan/tu_device.cc` (main) changed: “freedreno,tu: Disable raytracing on A810/A812” (12 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/silicon-architecture.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/silicon-architecture.verify.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_device.cc
- **chaotic-cx/mesa-mirror** `src/freedreno/vulkan/tu_pass.cc` (main) changed: “tu/lrz: Disable LRZ write when FS reads input attachments” (15 Dec 2026) [doc]. Quoted in research/adreno-830/notes/silicon-architecture.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_pass.cc
- **chaotic-cx/mesa-mirror** `src/freedreno/vulkan/tu_util.cc` (main) changed: “tu: Check the FDM tile aspect ratio against the final tile height” (7 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/silicon-architecture.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/silicon-architecture.verify.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_util.cc
- **DeathThoughts/OneOS-test** `docs/dead-ends.md` (debug) changed: “docs: the Galaxy S23 LineageOS port, its dead ends and how a device build becomes a guest” (13 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md, research/12-fold7-heat-fix/sources.md. https://github.com/DeathThoughts/OneOS-test/blob/debug/docs/dead-ends.md
- **DeathThoughts/OneOS-test** `switcher/assets/fold8_coloros.sh` (debug) changed: “Add a Light performance profile like One UI's” (13 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md, research/12-fold7-heat-fix/sources.md. https://github.com/DeathThoughts/OneOS-test/blob/debug/switcher/assets/fold8_coloros.sh
- **DeathThoughts/OneOS-test** `switcher/assets/oneos_switch.sh` (debug) changed: “Use the battery heat cap fallback only without a SKIN sensor” (15 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md, research/12-fold7-heat-fix/sources.md. https://github.com/DeathThoughts/OneOS-test/blob/debug/switcher/assets/oneos_switch.sh
- **GameNative/mesa** `src/vulkan/wrapper` (HEAD) changed: “wrapper: move per-vertex built-ins into gl\_PerVertex blocks on Mali by default” (12 Dec 2026) [doc]. Quoted in research/adreno-830/notes/translation-layers.md, research/adreno-830/notes/verification/translation-layers.verify.md. https://github.com/GameNative/mesa/blob/HEAD/src/vulkan/wrapper
- **GameNative/mesa** `src/vulkan/wrapper/wrapper_physical_device.c` (HEAD) changed: “wrapper: hide VK\_EXT\_descriptor\_buffer from vkd3d-proton on Mali” (12 Dec 2026) [doc]. Quoted in research/adreno-830/notes/verification/translation-layers.verify.md. https://github.com/GameNative/mesa/blob/HEAD/src/vulkan/wrapper/wrapper_physical_device.c
- **google/perfetto** `CHANGELOG` (main) changed: “tp: Flag merged classes for R8 mapping format 2.4 (#9503)” (17 Dec 2026) [doc]. Quoted in chain-inbox/2026-12-05-expert-measurement-gaps/data.md, research/14-expert-measurement-gaps/README.md. https://github.com/google/perfetto/blob/main/CHANGELOG
- **google/perfetto** `docs/data-sources/gpu.md` (main) changed: “gpu: Add standard render stage metadata (protos, TraceProcessor, docs) (#9306)” (17 Dec 2026) [doc]. Quoted in research/13-measurement-gaps/claims-ledger.md, research/13-measurement-gaps/notes/gap-gpu-clock-readers.md, research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md. https://github.com/google/perfetto/blob/main/docs/data-sources/gpu.md
- **google/perfetto** `src/trace_processor/importers/common/tracks_common.h` (main) changed: “tp: Use sequence-independent GPU hardware queue IDs for render stages (#9465)” (17 Dec 2026) [doc]. Quoted in research/13-measurement-gaps/claims-ledger.md, research/13-measurement-gaps/notes/gap-gpu-clock-readers.md, research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md. https://github.com/google/perfetto/blob/main/src/trace_processor/importers/common/tracks_common.h
- **hrydgard/ppsspp** `Common/GPU/Vulkan/VulkanContext.cpp` (master) changed: “Merge pull request #23438 from hrydgard/play-crash-fixes-2.0-scan2” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/emulator-ecosystem.md. https://github.com/hrydgard/ppsspp/blob/master/Common/GPU/Vulkan/VulkanContext.cpp
- **hrydgard/ppsspp** `Common/GPU/Vulkan/thin3d_vulkan.cpp` (master) changed: “Vulkan: Create shader modules and pipelines one at a time on PowerVR” (12 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/emulator-ecosystem.md. https://github.com/hrydgard/ppsspp/blob/master/Common/GPU/Vulkan/thin3d_vulkan.cpp
- **igawa6/peanuts-native** `AGENTS.md` (main) changed: “Docs: CONTRIBUTING and AGENTS give the contributor steps without naming Banana Native outside its …” (10 Dec 2026) [doc]. Quoted in research/09-gemini-fact-check-of-report-08.md. https://github.com/igawa6/peanuts-native/blob/main/AGENTS.md
- **KhronosGroup/Vulkan-Docs** `ChangeLog.adoc` (main) changed: “Change log for December 18, 2026 Vulkan 1.4.372 spec update:” (18 Dec 2026) [doc]. Quoted in research/adreno-830/notes/horizon.md, research/adreno-830/notes/verification/horizon.verify.md. https://github.com/KhronosGroup/Vulkan-Docs/blob/main/ChangeLog.adoc
- **KhronosGroup/Vulkan-Headers** `include/vulkan/vulkan_core.h` (main) changed: “Update for Vulkan-Docs 1.4.372” (18 Dec 2026) [doc]. Quoted in research/adreno-830/notes/platform-vendor-features.md, research/adreno-830/notes/verification/platform-vendor-features.verify.md. https://github.com/KhronosGroup/Vulkan-Headers/blob/main/include/vulkan/vulkan_core.h
- **Pipetto-crypto/mesa** `src/vulkan/wrapper` (HEAD) changed: “Address comments for check\_dedicated\_allocate\_info\_for by lifting the handle check up to …” (17 Dec 2026) [doc]. Quoted in research/adreno-830/notes/translation-layers.md. https://github.com/Pipetto-crypto/mesa/blob/HEAD/src/vulkan/wrapper
- **Pipetto-crypto/mesa** `src/vulkan/wrapper/wrapper_physical_device.c` (HEAD) changed: “Add legacy ion interface handling and non-qcom heap mask fallback by leegao” (17 Dec 2026) [doc]. Quoted in research/adreno-830/notes/verification/translation-layers.verify.md. https://github.com/Pipetto-crypto/mesa/blob/HEAD/src/vulkan/wrapper/wrapper_physical_device.c
- **seedds/nxnative** `README.md` (main) changed: “games/star-wars-outlaws: port Star Wars Outlaws (Switch 2) with Snowdrop v43 and NVN2 fixes” (18 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/13-banana-native/design-patterns-and-engines/sources.md. https://github.com/seedds/nxnative/blob/main/README.md
- **seedds/nxnative** `dm/games/0400486024DEC000/README.md` (main) changed: “docs/ocarina: add iPhone Duo A20 Pro Metal 4 archive measurements (#4156)” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://github.com/seedds/nxnative/blob/main/dm/games/0400486024DEC000/README.md
- **seedds/nxnative** `docs/reference/nvn-objects.md` (main) changed: “games/star-wars-outlaws: port Star Wars Outlaws (Switch 2) with Snowdrop v43 and NVN2 fixes” (18 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://github.com/seedds/nxnative/blob/main/docs/reference/nvn-objects.md
- **seedds/nxnative** `docs/reference/rendering.md` (main) changed: “nvn/upscaler: make one MetalFX scaler per input box” (18 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/04-test-and-diagnosis.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://github.com/seedds/nxnative/blob/main/docs/reference/rendering.md
- **The412Banner/Bannerlator** `README.md` (main) changed: “3.4.1 notes and README (controller hot fix)” (17 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md. https://github.com/The412Banner/Bannerlator/blob/main/README.md
- **The412Banner/Nightlies** `PROGRESS_LOG.md` (main) changed: “PROGRESS\_LOG: cross86 in the FEXCore catalog list” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/09-gemini-fact-check-of-report-08.md. https://github.com/The412Banner/Nightlies/blob/main/PROGRESS_LOG.md
- **torvalds/linux** `arch/arm64/boot/dts/qcom/sm8750.dtsi` (master) changed: “arm64: dts: qcom: sm8750: Make the ADSP remote heap no-map” (7 Nov 2026) [doc]. Quoted in research/13-fold7-firmware-and-android/sources.md, research/13-measurement-gaps/notes/gap-cpu-heat-budget.md. https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/qcom/sm8750.dtsi
- **ZeldaWWHDRecomp/ZeldaWWHDRecomp** `docs/android.md` (main) changed: “Android setup: a run Android ended is noticed, logged and capped instead of restarting silently …” (9 Dec 2026) [doc]. Quoted in research/04-native-arm64-builds-vs-avx-translation.md. https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp/blob/main/docs/android.md

### Issues and pull requests that match our questions

- **Banana Native** #1006 “Zelda ocarina of time on galaxy s21 ultra(runs)” (open, 17 Dec 2026) [report] · matches "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1006

### Commits that match our words

- **GameNative** commit 392edaa1509f “Windows Media: Wine's decoders on arm64ec Proton 11; Proton 11.0-3 rebuild 4 is the default (#2624)” (18 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/commit/392edaa1509f3e9cd5bc51e8e3a3515276653c15
- **GameNative** commit af24bbae3e98 “DXVK 3.2.1 in the manifest; its ARM64EC build is used on ARM64EC Proton (#2626)” (18 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/commit/af24bbae3e9828987d67259fa4f0753a1a2ce85d
- **GameNative** commit 2ff40e1829e9 “VKD3D 3.2 ARM64EC build on ARM64EC Proton; Turnip v27.0.0-R4 and Gen8 V41 in the manifest, V41 default on Adreno 83x …” (18 Dec 2026) [doc] · matches windows-arm, "vkd3d", "arm64ec" https://github.com/utkarshdalal/GameNative/commit/2ff40e1829e9002b90af8fc2a211ec580a62446d
- **GameNative proton-wine** commit 7f5cae2098e1 “android: build winedmo with FFmpeg on arm64ec (#172)” (18 Dec 2026) [doc] · matches "arm64ec" https://github.com/GameNative/proton-wine/commit/7f5cae2098e15c5f9cb6b35e38b3f7c8007a7b6e

## 17 December 2026

### Needs a look

- **Banners-Turnip** released **v27.0.0-20261215-r2** “Turnip v27.0.0-20261215-r2” (15 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261215-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261216** “Turnip v27.0.0-20261216” (16 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261216
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261216-r2** “Turnip v27.0.0-20261216-r2” (16 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261216-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261216-r3** “Turnip v27.0.0-20261216-r3” (16 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261216-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261217** “Turnip v27.0.0-20261217” (17 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261217
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261217-r2** “Turnip v27.0.0-20261217-r2” (17 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261217-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **droiddeck-drivers** released **DD-Turnip-v1.7.0** “DD-Turnip v1.7.0” (16 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.7.0
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **recompia** released **v0.25.6** “Recompia 0.25.6 (build C: Charybdis Hotfix a6)” (16 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.6
- **athei/mach9** #260 “GTA V Enhanced reports no DirectX 12 adapter at start (ERR\_GFX\_D3D\_NOD3D12)”: open → **closed** (7 Dec 2026) [report]. Cited in research/13-wine-proton/01-deep-research-report.md, research/fps/08-claims-ledger.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-measurements.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/athei/mach9/issues/260
  - *Why it matters:* Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md.

### New releases and tags

- **MagicBeanDev/Longshot** released **nightly-1628-bf188f41** (pre-release) “Longshot nightly-1628-bf188f41” (16 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1628-bf188f41
- **MagicBeanDev/Longshot** released **nightly-1632-48d3a759** (pre-release) “Longshot nightly-1632-48d3a759” (16 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1632-48d3a759
- **MagicBeanDev/Longshot** released **nightly-1636-6461cf69** (pre-release) “Longshot nightly-1636-6461cf69” (16 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1636-6461cf69
- **MagicBeanDev/Longshot** released **nightly-1637-e94c4481** (pre-release) “Longshot nightly-1637-e94c4481” (16 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1637-e94c4481
- **MagicBeanDev/Longshot** released **nightly-1639-0c2331c7** (pre-release) “Longshot nightly-1639-0c2331c7” (17 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1639-0c2331c7
- **MagicBeanDev/Longshot** released **nightly-1642-6ab0675f** (pre-release) “Longshot nightly-1642-6ab0675f” (17 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1642-6ab0675f
- **MagicBeanDev/Longshot** released **nightly-1644-14651b34** (pre-release) “Longshot nightly-1644-14651b34” (17 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1644-14651b34
- **MagicBeanDev/Longshot** released **nightly-1647-bcf43b3d** (pre-release) “Longshot nightly-1647-bcf43b3d” (17 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1647-bcf43b3d
- **MagicBeanDev/Longshot** released **nightly-1648-b0630a1b** (pre-release) “Longshot nightly-1648-b0630a1b” (17 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1648-b0630a1b
- **MagicBeanDev/Longshot** released **nightly-1650-2fa0c8fb** (pre-release) “Longshot nightly-1650-2fa0c8fb” (17 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1650-2fa0c8fb
- **aidencantcode/SwitchUNative** released **v0.1.0** “SwitchUNative v0.1.0 (Upstream Peanuts 0.1.10)” (8 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v0.1.0
- **aidencantcode/SwitchUNative** released **v0.1.1** “SwitchUNative v0.1.1 (Upstream Peanuts 0.1.10)” (8 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v0.1.1
- **aidencantcode/SwitchUNative** released **v1.0.0-pre1** (pre-release) “SwitchUNative 1.0.0 pre-release 1 (Welcome U to SwitchUNative preview)” (10 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v1.0.0-pre1
- **aidencantcode/SwitchUNative** released **v1.0.0-pre2** (pre-release) “SwitchUNative v1.0.0 pre-release 2 (Upstream Peanuts 0.1.10)” (10 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v1.0.0-pre2
- **aidencantcode/SwitchUNative** released **v1.0.0-pre3** (pre-release) “SwitchUNative v1.0.0 pre-release 3 (Upstream Peanuts 0.1.10)” (10 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v1.0.0-pre3
- **aidencantcode/SwitchUNative** released **v1.0.0-pre4** (pre-release) “SwitchUNative v1.0.0 pre-release 4 (Upstream Peanuts 0.1.10)” (11 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v1.0.0-pre4
- **aidencantcode/SwitchUNative** released **v1.0.1** “SwitchUNative v1.0.1 (Upstream Peanuts 0.1.10)” (15 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v1.0.1
- **aidencantcode/SwitchUNative** released **v1.0.2** “SwitchUNative v1.0.2: Bug fix update – save states, better performance, Zelda …” (16 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v1.0.2
- **aidencantcode/SwitchUNative** released **v1.0.25** “SwitchUNative v1.0.25: My Little Puppy at 120 fps, liquid glass game menus” (16 Dec 2026) [doc] https://github.com/aidencantcode/SwitchUNative/releases/tag/v1.0.25
- **athei/mach9** released **v0.7.0** (7 Dec 2026) [doc] https://github.com/athei/mach9/releases/tag/v0.7.0
- **athei/mach9** released **v0.8.0** (14 Dec 2026) [doc] https://github.com/athei/mach9/releases/tag/v0.8.0
- **athei/mach9** released **v0.8.1** (16 Dec 2026) [doc] https://github.com/athei/mach9/releases/tag/v0.8.1
- **azahar-emu/azahar** released **2127.1.1** “Azahar 2127.1.1” (14 Dec 2026) [doc] https://github.com/azahar-emu/azahar/releases/tag/2127.1.1
- **azahar-emu/azahar** released **2128.0-alpha1** (pre-release) “Azahar 2128.0 Alpha 1” (15 Dec 2026) [doc] https://github.com/azahar-emu/azahar/releases/tag/2128.0-alpha1
- **bottlesdevs/Bottles** released **67.12** (13 Dec 2026) [doc] https://github.com/bottlesdevs/Bottles/releases/tag/67.12
- **brunodev85/winlator** released **v11.3.0** “Winlator 11.3” (10 Dec 2026) [doc] https://github.com/brunodev85/winlator/releases/tag/v11.3.0
- **bryanthaboi/gen1recomp** released **v0.4.10** “0.4.10” (7 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.10
- **bryanthaboi/gen1recomp** released **v0.4.11** “0.4.11” (13 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.11
- **bryanthaboi/gen1recomp** released **v0.4.12** “0.4.12” (13 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.12
- **bryanthaboi/gen1recomp** released **v0.4.13** “0.4.13” (14 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.13
- **bryanthaboi/gen1recomp** released **v0.4.14** “0.4.14” (16 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.14
- **bryanthaboi/gen1recomp** released **v0.4.15** “0.4.15” (16 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.15
- **bryanthaboi/gen1recomp** released **v0.4.16** “0.4.16” (16 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.16

### Merged lately

- **Banana Native** merged #973 “Grow submission command-buffer slots dynamically and retire idle slots” (16 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/973
- **Banana Native** merged #1000 “Add Android bring-up for Overcooked! 2 Switch 2 Edition” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1000
- **Banana Native** merged #1001 “Bring up Jamboree TV Switch 2 Edition on Android” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1001
- **Banana Native** merged #1002 “Vulkan: honor RGB9E5 compression limits on mixed-format Turnip storage images” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1002
- **Banana Native** merged #1004 “Bring #995 patch discovery reuse into Android” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/1004
- **Banana Native** merged #959 “Wire domain-shader c0 storage buffer slots for Vulkan tessellation” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/959
- **Banana Native** merged #976 “Prepare: no shaders step for a game with no NVN shaders” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/976
- **Banana Native** merged #978 “vk\_android: a guest\_vk profile key; the surface lists MAILBOX where a profile asks” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/978
- **Banana Native** merged #983 “hid: let the touch screen drive an emulated mouse through Nmouse” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/983
- **Banana Native** merged #989 “Signal writable OutputStreams, honor forced lookups and preserve fd zero” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/989
- **Banana Native** merged #990 “Rewrite split ARM64 exclusive windows across unconditional branches” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/990
- **Banana Native** merged #991 “Match SDK memory allocators structurally and pack small alias regions from below” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/991
- **Banana Native** merged #992 “Read launch Smash archives, external Frostbite manifests and CryEngine and Saber shader caches” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/992
- **Banana Native** merged #994 “Give guest AudioOut producers time to refill short blocks” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/994
- **Banana Native** merged #995 “Reuse the unwind index and lazy executable text snapshot during patch discovery” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/995
- **Banana Native** merged #998 “Share Vulkan raw load lookups across noncontiguous structure fields” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/998
- **Banana Native** merged #999 “Skip NVN page scans when a texture pool has no newer writes” (17 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/999

### Quoted code that changed

- **Banana Native** `android` (android) changed: “Prepare: no shaders step for a game with no NVN shaders” (16 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/13-banana-native/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android
- **Banana Native** `android/SHADERS.md` (android) changed: “Prepare: no shaders step for a game with no NVN shaders” (16 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/SHADERS.md
- **Banana Native** `dm/games/0400486024DEC000` (android) changed: “Respect RGB9E5 compression limits on Turnip storage images instead of disabling UBWC per game” (17 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000
- **Banana Native** `dm/games/0400486024DEC000/README.md` (android) changed: “Respect RGB9E5 compression limits on Turnip storage images instead of disabling UBWC per game” (17 Dec 2026) [doc]. Quoted in research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md
- **Banana Native** `dm/games/README.md` (android) changed: “Merge pull request 'Bring up Jamboree TV Switch 2 Edition on Android' (#1001) from …” (17 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/README.md
- **Banana Native** `dm/gfx/vk_android/vka_draw.c` (android) changed: “Grow submission command-buffer slots dynamically and retire idle slots” (16 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_draw.c
- **Banana Native** `dm/gfx/vk_android/vka_exec.c` (android) changed: “Grow submission command-buffer slots dynamically and retire idle slots” (16 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_exec.c
- **Banana Native** `dm/gfx/vk_android/vka_tex.c` (android) changed: “Respect RGB9E5 compression limits on Turnip storage images instead of disabling UBWC per game” (17 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_tex.c
- **Banana Native** `dm/host/hle_fs.c` (android) changed: “Initialize filesystem logging before exercising descriptor zero” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/host/hle_fs.c
- **Banana Native** `docs/advanced_settings.tsv` (android) changed: “Merge pull request 'hid: let the touch screen drive an emulated mouse through Nmouse' (#983) from …” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv
- **Banana Native** `docs/agents/symptoms.md` (android) changed: “Merge pull request 'Vulkan: honor RGB9E5 compression limits on mixed-format Turnip storage images' …” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md
- **Banana Native** `docs/env_switches.tsv` (android) changed: “Merge pull request 'hid: let the touch screen drive an emulated mouse through Nmouse' (#983) from …” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv
- **Banana Native** `docs/reference/memory.md` (android) changed: “Keep deferred SDK placement fixups out of Apple packs” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md
- **Banana Native** `docs/reference/nvn-objects.md` (android) changed: “Bring up Jamboree TV Switch 2 Edition on Android” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md
- **Banana Native** `docs/reference/packing.md` (android) changed: “Read launch Smash archives, external Frostbite manifests and CryEngine and Saber shader caches” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/packing.md
- **Banana Native** `docs/reference/rendering.md` (android) changed: “Respect RGB9E5 compression limits on Turnip storage images instead of disabling UBWC per game” (17 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md
- **Banana Native** `docs/reference/services.md` (android) changed: “Merge pull request 'Signal writable OutputStreams, honor forced lookups and preserve fd zero' …” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/services.md
- **Banana Native** `docs/reference/shaders.md` (android) changed: “Merge pull request 'Read launch Smash archives, external Frostbite manifests and CryEngine and …” (17 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md
- **vkd3d-proton** `libs/vkd3d/device.c` (master) changed: “vkd3d: Assign hash\_fnv1\_iterate\_u32() return value for QA checks” (16 Dec 2026) [doc]. Quoted in research/adreno-830/notes/silicon-architecture.md, research/adreno-830/notes/translation-layers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/silicon-architecture.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md. https://github.com/HansKristian-Work/vkd3d-proton/blob/master/libs/vkd3d/device.c
- **airidosas252/turnip-patches** `README.md` (main) changed: “patches: rebase onto mesa 982133830f1 and add a preamble fix” (8 Dec 2026) [doc]. Quoted in research/adreno-830/notes/silicon-architecture.md. https://github.com/airidosas252/turnip-patches/blob/main/README.md
- **airidosas252/turnip-patches** `patches/mesh_shader/0009-tu-Use-the-native-mesh-path-only-when-the-kernel-ena.patch` (main) changed: “patches: rebase onto mesa 982133830f1 and add a preamble fix” (8 Dec 2026) [doc]. Quoted in research/adreno-830/notes/silicon-architecture.md. https://github.com/airidosas252/turnip-patches/blob/main/patches/mesh_shader/0009-tu-Use-the-native-mesh-path-only-when-the-kernel-ena.patch

### Pages that changed

- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,262 games tested** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 167 devices** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
- **Will Grand Theft Auto V Legacy run on my phone with GameNative? Results on 184 devices** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/
- **Grand Theft Auto V Enhanced - FEX-Emu Wiki** changed (the earlier text was not kept, so no line comparison) [doc] https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced
- **Grand Theft Auto V** changed (the earlier text was not kept, so no line comparison) [report] https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V
- **Grand Theft Auto V Enhanced** changed (the earlier text was not kept, so no line comparison) [report] https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced
- **Recomps — Recompendium** changed (the earlier text was not kept, so no line comparison) [report] https://recompendium.com/en/recomps/
- **Memory Limiter \| Android OS core topics \| Android Open Source Project** changed (the earlier text was not kept, so no line comparison) [doc] https://source.android.com/docs/core/perf/memory-limiter
- **Thermal mitigation \| Android OS core topics \| Android Open Source Project** changed (the earlier text was not kept, so no line comparison) [doc] https://source.android.com/docs/core/power/thermal-mitigation
- **Codenames, tags, and build numbers \| Android Open Source Project** changed (the earlier text was not kept, so no line comparison) [doc] https://source.android.com/docs/setup/reference/build-numbers
- **Freedreno — The Mesa 3D Graphics Library latest documentation** changed (the earlier text was not kept, so no line comparison) [doc] https://docs.mesa3d.org/drivers/freedreno.html

### Issues and pull requests that match our questions

- **Banana Native** #981 “vk\_android: the host's pipeline cache for pipelines made without one, where a profile asks” (open, 17 Dec 2026) [report] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/981
- **vkd3d-proton** #3583 “GTA V Enhanced (3240220): Xid 13 MMU Fault / Xid 109 on NVIDIA (no\_descriptor\_heap) from OOB 0x00FFFFFF bindless fetch …” (open, 16 Dec 2026) [report] · matches gtav-enhanced, "GTA", "Rockstar" https://github.com/HansKristian-Work/vkd3d-proton/issues/3583
- **vkd3d-proton** #3586 “For Turnip avoid disabling image compression and unnecessary adding VK\_IMAGE\_CREATE\_MUTABLE\_FORMAT\_BIT” (open, 17 Dec 2026) [report] · matches "Turnip" https://github.com/HansKristian-Work/vkd3d-proton/issues/3586
- **Banners-Turnip** #10 “a8xx-winnative 0005: IB alias above 4 GB undoes Mesa's 32-bit rollover workaround (CP opcode errors after preemption)” (open, 17 Dec 2026) [report] · matches adreno-830, d3d12-arm, "Adreno 830" https://github.com/The412Banner/Banners-Turnip/pull/10
- **Dolphin** #15127 “Android: Automatically assign Gaming Control Center gamepads” (closed, 16 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/15127

## 16 December 2026

### Needs a look

- **eden-emu/eden** #4759 “\[video\_core\] Fence counter reports left over at the end of a command list”: open → **merged** (9 Dec 2026) [doc]. Cited in research/objects/sources.md. https://git.eden-emu.dev/eden-emu/eden/pulls/4759
- **eden-emu/eden** #4807 “\[texture\_cache\] async ASTC-decode writes to an image already removed”: open → **merged** (9 Dec 2026) [doc]. Cited in research/objects/sources.md. https://git.eden-emu.dev/eden-emu/eden/pulls/4807
- **MagicBeanDev/Longshot** #2042 “Game: Lavender plants fade out as Link approaches in Hyrule Field”: open → **closed** (12 Dec 2026) [report]. Cited in research/objects/sources.md. https://git.magicbean.dev/MagicBeanDev/Longshot/issues/2042
- **MagicBeanDev/Longshot** #584 “Menu 3D previews show speckled/dotted holes across models (Link, Slingshot, Deku Stick)”: open → **closed** (11 Dec 2026) [report]. Cited in research/objects/sources.md. https://git.magicbean.dev/MagicBeanDev/Longshot/issues/584
  - *Why it matters:* Rule ocarina-picture: Ocarina's picture problems (research/objects): the flicker A/B decides whether Keep cave walls stays on (STATE open item 2).
- Android Authority: “Motorola Razr Fold’s Android 17 update is now rolling out in the US” (15 Dec 2026) [lead] · firmware https://www.androidauthority.com/motorola-razr-fold-android-17-update-us-3746598/
  - *Why it matters:* Rule firmware: STATE: the phone runs Android 16; One UI 9 / Android 17 exists and is not installed. Do not update until a cool-start baseline exists.

### New releases and tags

- **MagicBeanDev/Longshot** released **nightly-1535-72553833** (pre-release) “Longshot nightly-1535-72553833” (14 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1535-72553833
- **MagicBeanDev/Longshot** released **nightly-1536-336ce320** (pre-release) “Longshot nightly-1536-336ce320” (14 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1536-336ce320
- **MagicBeanDev/Longshot** released **nightly-1537-db977e25** (pre-release) “Longshot nightly-1537-db977e25” (14 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1537-db977e25
- **MagicBeanDev/Longshot** released **nightly-1538-d172fc0f** (pre-release) “Longshot nightly-1538-d172fc0f” (14 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1538-d172fc0f
- **MagicBeanDev/Longshot** released **nightly-1539-74de38be** (pre-release) “Longshot nightly-1539-74de38be” (14 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1539-74de38be
- **MagicBeanDev/Longshot** released **nightly-1542-8517336a** (pre-release) “Longshot nightly-1542-8517336a” (14 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1542-8517336a
- **MagicBeanDev/Longshot** released **nightly-1587-c3c6161d** (pre-release) “Longshot nightly-1587-c3c6161d” (16 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1587-c3c6161d
- **MagicBeanDev/Longshot** released **nightly-1588-f7f7f5a2** (pre-release) “Longshot nightly-1588-f7f7f5a2” (16 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1588-f7f7f5a2
- **MagicBeanDev/Longshot** released **nightly-1594-52c9fdf8** (pre-release) “Longshot nightly-1594-52c9fdf8” (16 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1594-52c9fdf8
- **MagicBeanDev/Longshot** released **nightly-1595-861e0447** (pre-release) “Longshot nightly-1595-861e0447” (16 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1595-861e0447

### Merged lately

- **GameNative** merged #2621 “neuralscale: upscaling supports any container resolution and enable NPU option on AYN / Retroid Devices (Odin 3, RP …” (15 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2621
- **GameNative** merged #2623 “fix: GNAudio resume issue and more games to support” (15 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2623
- **GameNative** merged #2625 “NeuralScale: upscaling is detected on download and Edit Container, no first launch needed” (16 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2625
- **Banana Native** merged #940 “Read controller motion from a DSU server on Android” (15 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/940
- **Banana Native** merged #958 “Scan embedded FromSoftware CGSB shaders and skip non-shader DCX assets” (15 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/958
- **Banana Native** merged #963 “Start Vulkan occlusion counting on the first SAMPLES\_PASSED report” (15 Dec 2026) [doc] · matches "occlusion" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/963

### Quoted code that changed

- **GameNative** `app/src/main/java/app/gamenative/PrefManager.kt` (master) changed: “neuralscale: upscaling supports any container resolution and enable NPU option on AYN / Retroid …” (15 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/04-gta-v-in-gamenative.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/PrefManager.kt
- **GameNative** `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` (master) changed: “neuralscale: upscaling supports any container resolution and enable NPU option on AYN / Retroid …” (15 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt
- **GameNative** `app/src/main/java/app/gamenative/utils/ContainerUtils.kt` (master) changed: “neuralscale: upscaling supports any container resolution and enable NPU option on AYN / Retroid …” (15 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt
- **GameNative** `app/src/main/res/values/strings.xml` (master) changed: “neuralscale: upscaling supports any container resolution and enable NPU option on AYN / Retroid …” (15 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/custom-drivers.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml
- **Banana Native** `dm/gfx/vk_android/vka_exec.c` (android) changed: “Start Vulkan occlusion counting on the first SAMPLES\_PASSED report” (14 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_exec.c
- **Banana Native** `docs/advanced_settings.tsv` (android) changed: “Merge pull request 'Read controller motion from a DSU server on Android' (#940) from …” (15 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv
- **Banana Native** `docs/agents/symptoms.md` (android) changed: “Merge pull request 'Read controller motion from a DSU server on Android' (#940) from …” (15 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md
- **Banana Native** `docs/env_switches.tsv` (android) changed: “Merge pull request 'Read controller motion from a DSU server on Android' (#940) from …” (15 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv
- **Banana Native** `docs/reference/rendering.md` (android) changed: “Start Vulkan occlusion counting on the first SAMPLES\_PASSED report” (14 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md
- **Banana Native** `docs/reference/services.md` (android) changed: “Give each player one DSU slot” (15 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/services.md
- **eden-emu/eden** `src/common/settings.h` (master) changed: “\[common\] C++20 Named Modules port (#4883)” (14 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md. https://git.eden-emu.dev/eden-emu/eden/src/branch/master/src/common/settings.h

### Pages that changed

- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,256 games tested** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 167 devices** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
- **Will Grand Theft Auto V Legacy run on my phone with GameNative? Results on 183 devices** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/
- **Grand Theft Auto V Enhanced - FEX-Emu Wiki** changed (the earlier text was not kept, so no line comparison) [doc] https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced
- **Grand Theft Auto V** changed (the earlier text was not kept, so no line comparison) [report] https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V
- **Grand Theft Auto V Enhanced** changed (the earlier text was not kept, so no line comparison) [report] https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced
- **Recomps — Recompendium** changed (the earlier text was not kept, so no line comparison) [report] https://recompendium.com/en/recomps/
- **NFL Street Reborn** changed (the earlier text was not kept, so no line comparison) [doc] https://www.nflstreetreborn.com/
- **Blog · NFL Street Reborn** changed (the earlier text was not kept, so no line comparison) [doc] https://www.nflstreetreborn.com/blog
- **Memory Limiter \| Android OS core topics \| Android Open Source Project** changed (the earlier text was not kept, so no line comparison) [doc] https://source.android.com/docs/core/perf/memory-limiter

### Commits that match our words

- **Banana Native** commit 851916bdf8ee “Start Vulkan occlusion counting on the first SAMPLES\_PASSED report” (14 Dec 2026) [doc] · matches "occlusion" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/851916bdf8ee3e91969b9a9096ea30b447bfdcf8
- **Banana Native** commit 9d7d16d4114e “Merge pull request 'Start Vulkan occlusion counting on the first SAMPLES\_PASSED report' (#963) from …” (15 Dec 2026) [doc] · matches "occlusion" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/9d7d16d4114e25a082f3f2772b18958203d30253

### News

- GamingOnLinux: “GE-Proton 11-19 hotfix released to fix up missing patches” (15 Dec 2026) [lead] · translation https://www.gamingonlinux.com/2026/12/ge-proton-11-19-hotfix-released-to-fix-up-missing-patches/

## 15 December 2026

### Needs a look

- **GameNative** merged #2622 “Add Proton 11.0-3 rebuild 3 to the manifest” (14 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2622
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Banners-Turnip** released **v27.0.0-20261213** “Turnip v27.0.0-20261213” (13 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261213
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261213-r2** “Turnip v27.0.0-20261213-r2” (13 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261213-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261213-r3** “Turnip v27.0.0-20261213-r3” (13 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261213-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261214** “Turnip v27.0.0-20261214” (14 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261214
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261215** “Turnip v27.0.0-20261215” (15 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261215
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **stevenmxz-drivers** released **v27-r4** “Turnip Gen8 V41 / Turnip v27.0.0-R4” (13 Dec 2026) [doc] https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v27-r4
  - *Why it matters:* Turnip Gen8 V-series and v27 R-builds (GameNative's default for Adreno 83x, Turnip Gen8 V30, comes from here) and extracted Qualcomm drivers: a new R-build based on Mesa main after 24 Nov 2026 is a GTA V driver A/B arm
- **stevenmxz-drivers** released **v27.0.0-R4-patch** “Turnip v27.0.0-R4-patched” (13 Dec 2026) [doc] https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v27.0.0-R4-patch
  - *Why it matters:* Turnip Gen8 V-series and v27 R-builds (GameNative's default for Adreno 83x, Turnip Gen8 V30, comes from here) and extracted Qualcomm drivers: a new R-build based on Mesa main after 24 Nov 2026 is a GTA V driver A/B arm
- **droiddeck-drivers** released **DD-Turnip-v1.6.0** “DD-Turnip v1.6.0” (13 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.6.0
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **swap2-native** released **v0.2.5-beta** (pre-release) “Swap2-Native 0.2.5-beta” (13 Dec 2026) [doc] https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.5-beta
  - *Why it matters:* read in source for report 11's fact-check (commit 7325c22) Rule ocarina-picture: Ocarina's picture problems (research/objects): the flicker A/B decides whether Keep cave walls stays on (STATE open item 2).
- **recompia** released **v0.25.5** “Recompia 0.25.5 (build C: Caladrius Hotfix a5)” (15 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.5
- **shipwright-ports** released **v9.3.2-ports.3** “Ship of Harkinian — 9.3.2-ports.3” (13 Dec 2026) [doc] https://github.com/linkzenic/Shipwright-Ports/releases/tag/v9.3.2-ports.3
- **rexglue-sdk** released **v0.15.0** (13 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/v0.15.0
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)

### Merged lately

- **Banana Native** merged #929 “vk\_android: let vka\_tex\_gw\_read skip the lock and the scan when no pending write reaches the read” (14 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/929
- **Banana Native** merged #957 “Report NVN1 and NVN2 texture storage classes from GetStorageClass” (14 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/957
- **Banana Native** merged #960 “Support FromSoftware CSFlipper frame-time table unlocking on Android” (14 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/960
- **Banana Native** merged #962 “Charge SetHeapSize against used\_beside\_heap() consistently” (14 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/962
- **Banana Native** merged #964 “Count sampled cube-view layer ranges in cubes on Android Vulkan” (14 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/964
- **Banana Native** merged #966 “Route whole depth/stencil clears through a render pass on Qualcomm” (14 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/966
- **Banana Native** merged #969 “Raise submission command-buffer slot ring to 64 (DM\_VK\_SUB\_SLOTS)” (14 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/969
- **Banana Native** merged #970 “Compare render targets by texture serial so repeated SetRenderTargets keeps passes open” (14 Dec 2026) [doc] · matches "occlusion" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/970
- **Banana Native** merged #972 “vk\_android: keep GSR 2's history alive through a NaN texel” (14 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/972
- **GameNative** merged #2611 “Open the keyboard when a Steam game asks for it” (14 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2611
- **GameNative** merged #2620 “Record managed methods for 32-bit .NET Framework games (Wine Mono)” (14 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2620

### Quoted code that changed

- **Banana Native** `README.md` (android) changed: “0400453019AA8001: Xenoblade Chronicles X: Definitive Edition - Nintendo Switch 2 Edition on Android” (13 Dec 2026) [doc]. Quoted in research/13-banana-native/design-patterns-and-engines/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/README.md
- **Banana Native** `android` (android) changed: “Route whole depth/stencil clears through a render pass on Qualcomm” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/13-banana-native/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android
- **Banana Native** `android/README.md` (android) changed: “Route whole depth/stencil clears through a render pass on Qualcomm” (13 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/verification/cross-android17-platform.verify.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/README.md
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/GameActivity.java` (android) changed: “android/input: add per-controller button mappings and quick face-layout presets (#634)” (12 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/GameActivity.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/Prefs.java` (android) changed: “launcher: fps\_own merges a game's own rate into one choice, Default, \<fps\> fps” (13 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/Prefs.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/SidePanel.java` (android) changed: “0400453019AA8001: window\_row keeps sides of 2 or more; the panel checks Default, 60 fps; …” (13 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/SidePanel.java
- **Banana Native** `android/app/src/main/res/values/strings.xml` (android) changed: “launcher: fps\_own merges a game's own rate into one choice, Default, \<fps\> fps” (13 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/res/values/strings.xml
- **Banana Native** `dm/games/0400486024DEC000` (android) changed: “Report NVN1 and NVN2 texture storage classes from GetStorageClass” (13 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000
- **Banana Native** `dm/games/0400486024DEC000/README.md` (android) changed: “Report NVN1 and NVN2 texture storage classes from GetStorageClass” (13 Dec 2026) [doc]. Quoted in research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md
- **Banana Native** `dm/games/README.md` (android) changed: “Charge SetHeapSize against used\_beside\_heap() consistently” (13 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/README.md
- **Banana Native** `dm/gfx/vk_android/vka_draw.c` (android) changed: “Merge pull request 'Raise submission command-buffer slot ring to 64 (DM\_VK\_SUB\_SLOTS)' (#969) from …” (14 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_draw.c
- **Banana Native** `dm/gfx/vk_android/vka_exec.c` (android) changed: “Merge pull request 'Raise submission command-buffer slot ring to 64 (DM\_VK\_SUB\_SLOTS)' (#969) from …” (14 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_exec.c
- **Banana Native** `dm/gfx/vk_android/vka_memu.c` (android) changed: “Raise submission command-buffer slot ring to 64 (DM\_VK\_SUB\_SLOTS)” (13 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_memu.c
- **Banana Native** `dm/gfx/vk_android/vka_tex.c` (android) changed: “Merge pull request 'vk\_android: let vka\_tex\_gw\_read skip the lock and the scan when no pending …” (14 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_tex.c
- **Banana Native** `dm/host/hle_fs.c` (android) changed: “Register Mario Kart 8 Deluxe Switch 2 and support its movie and Mii data” (12 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/host/hle_fs.c
- **Banana Native** `docs/advanced_settings.tsv` (android) changed: “Merge pull request 'Raise submission command-buffer slot ring to 64 (DM\_VK\_SUB\_SLOTS)' (#969) from …” (14 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv
- **Banana Native** `docs/agents/symptoms.md` (android) changed: “Merge pull request 'Route whole depth/stencil clears through a render pass on Qualcomm' (#966) from …” (14 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md
- **Banana Native** `docs/env_switches.tsv` (android) changed: “Merge pull request 'Raise submission command-buffer slot ring to 64 (DM\_VK\_SUB\_SLOTS)' (#969) from …” (14 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv
- **Banana Native** `docs/reference/frame-rate.md` (android) changed: “Support FromSoftware CSFlipper frame-time table unlocking on Android” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-pacing-measurement.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/frame-rate.md
- **Banana Native** `docs/reference/memory.md` (android) changed: “Charge SetHeapSize against used\_beside\_heap() consistently” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md
- **Banana Native** `docs/reference/nvn-objects.md` (android) changed: “Report NVN1 and NVN2 texture storage classes from GetStorageClass” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md
- **Banana Native** `docs/reference/packing.md` (android) changed: “Keep Windows shader discovery and Oodle pipe handling portable” (12 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/packing.md
- **Banana Native** `docs/reference/rendering.md` (android) changed: “Merge pull request 'Route whole depth/stencil clears through a render pass on Qualcomm' (#966) from …” (14 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md
- **Banana Native** `docs/reference/services.md` (android) changed: “0400453019AA8001: Xenoblade Chronicles X: Definitive Edition - Nintendo Switch 2 Edition on Android” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/services.md
- **Banana Native** `docs/reference/shaders.md` (android) changed: “0400453019AA8001: Xenoblade Chronicles X: Definitive Edition - Nintendo Switch 2 Edition on Android” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md
- **Banana Native** `docs/reference/threads.md` (android) changed: “Keep Android thread names safe for MediaTek touch boosting” (12 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/threads.md
- **GameNative** `app/src/main/java/app/gamenative/PrefManager.kt` (master) changed: “Membership: plan and purchase steps in usage analytics (#2619)” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/04-gta-v-in-gamenative.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/PrefManager.kt
- **GameNative** `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` (master) changed: “Open the keyboard when a Steam game asks for it (#2611)” (14 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt
- **GameNative** `app/src/main/java/app/gamenative/utils/ContainerUtils.kt` (master) changed: “Open the keyboard when a Steam game asks for it (#2611)” (14 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt
- **GameNative** `app/src/main/java/com/winlator/container/Container.java` (master) changed: “Open the keyboard when a Steam game asks for it (#2611)” (14 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/container/Container.java
- **GameNative** `app/src/main/res/values/strings.xml` (master) changed: “Open the keyboard when a Steam game asks for it (#2611)” (14 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/custom-drivers.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml
- **GameNative** `manifest.json` (master) changed: “Add Proton 11.0-3 rebuild 3 to the manifest (#2622)” (14 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md, research/upstream-dxvk/sources.md. https://github.com/utkarshdalal/GameNative/blob/master/manifest.json
- **stevenmxz-drivers** `CREDITS.md` (A8xx) changed: “turnip: add A7xx gen1 MR !45752 and RE Engine A6xx/A7xx workarounds” (13 Dec 2026) [doc]. Quoted in research/fps/notes/ocarina-adreno830-driver-mesh.md, research/turnip-adreno830/sources.md. https://github.com/StevenMXZ/Adreno-Tools-Drivers/blob/A8xx/CREDITS.md
- **swap2-native** `dm/games/0400486024DEC000/README.md` (main) changed: “Swap2-Native 0.2.5-beta: Asterwake memory and mesh ideas, Banana / peanuts texture and occlusion …” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/ocarina-adreno830-driver-mesh.md, research/fps/notes/ocarina-measurements.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/fps/notes/verification/ocarina-measurements.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md
- **swap2-native** `docs/reference/memory.md` (main) changed: “Swap2-Native 0.2.5-beta: Asterwake memory and mesh ideas, Banana / peanuts texture and occlusion …” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/memory.md
- **swap2-native** `docs/reference/nvn-objects.md` (main) changed: “Swap2-Native 0.2.5-beta: Asterwake memory and mesh ideas, Banana / peanuts texture and occlusion …” (13 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/nvn-objects.md
- **heylisten** `docs/SWITCHES.md` (main) changed: “docs: switch lists regenerated (vk\_texture.cpp's lines moved by the zero check's comment)” (14 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://github.com/Sacrappy/HeyListen/blob/main/docs/SWITCHES.md

### Pages that changed

- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,251 games tested** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 167 devices** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
- **Will Grand Theft Auto V Legacy run on my phone with GameNative? Results on 183 devices** changed (the earlier text was not kept, so no line comparison) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/
- **Grand Theft Auto V Enhanced - FEX-Emu Wiki** changed (the earlier text was not kept, so no line comparison) [doc] https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced

### Issues and pull requests that match our questions

- **GameNative** #2621 “neuralscale: upscaling supports any container resolution and enable NPU option on AYN / Retroid Devices (Odin 3, RP …” (open, 14 Dec 2026) [report] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2621
- **GameNative** #2624 “Windows Media: decode with Wine's decoders on arm64ec Proton 11” (open, 14 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2624
- **FEX** #6237 “Implement x87 precision control for reduced precision mode” (open, 14 Dec 2026) [report] · matches "GTA" https://github.com/FEX-Emu/FEX/pull/6237
- **FEX** #6238 “Implement full x86-64-v4 (AVX-512F/CD/DQ/BW/VL) support with tests” (closed, 14 Dec 2026) [report] · matches "AVX" https://github.com/FEX-Emu/FEX/pull/6238
- **vkd3d-proton** #3575 “Navi 14 (RDNA1): compute pipeline creation fails with E\_INVALIDARG, barycentrics unsupported — UI presents but 3D scene …” (closed, 14 Dec 2026) [report] · matches "GTA" https://github.com/HansKristian-Work/vkd3d-proton/issues/3575
- **vkd3d-proton** #3577 “Navi 14 (RDNA1): compute pipeline creation fails with E\_INVALIDARG, barycentrics unsupported — UI presents but 3D scene …” (open, 14 Dec 2026) [report] · matches "GTA" https://github.com/HansKristian-Work/vkd3d-proton/issues/3577
- **Dolphin** #15107 “Android: Adjust custom RTC date picker end year to 2099 to match GameCube and Qt UI.” (open, 13 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/15107
- **Dolphin** #15117 “Increase fast forward speed limit range to 400%” (open, 15 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/15117

## 14 December 2026

### Needs a look

- **GameNative** merged #2613 “Gamescope: lower CPU and GPU usage, fix start-up and HDR on Android 17, and support the Qualcomm driver for DX11 titles” (13 Dec 2026) [doc] · matches adreno-830, qualcomm-driver, "Adreno 830", "8 Elite", "Android 17", "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2613
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **GameNative proton-wine** released **proton-11.0-3-20261213** “Proton Wine 11.0-3 (proton-11.0-3-20261213)” (13 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261213
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** merged #168 “android: take the Windows language from LC\_ALL” (13 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/168
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).

### Merged lately

- **Banana Native** merged #892 “Xenoblade Chronicles X: Definitive Edition - Nintendo Switch 2 Edition on Android” (13 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/892
- **GameNative** merged #2619 “Membership: plan and purchase steps in usage analytics” (13 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2619

### Issues and pull requests that match our questions

- **Banana Native** #963 “Start Vulkan occlusion counting on the first SAMPLES\_PASSED report” (open, 13 Dec 2026) [report] · matches "occlusion" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/963
- **Banana Native** #970 “Compare render targets by texture serial so repeated SetRenderTargets keeps passes open” (open, 13 Dec 2026) [report] · matches "occlusion" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/970

### Commits that match our words

- **GameNative** commit 1bcd8bd07e03 “Gamescope: lower CPU and GPU usage, fix start-up and HDR on Android 17, and support the Qualcomm driver for DX11 titles …” (13 Dec 2026) [doc] · matches qualcomm-driver, "Android 17", "Gamescope" https://github.com/utkarshdalal/GameNative/commit/1bcd8bd07e032d6a1d403115fc51427d1e0a7d6e

## 13 December 2026

### Needs a look

- **Banana Native** merged #948 “Pad the Vulkan command ring for Qualcomm driver reads” (12 Dec 2026) [doc] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/948
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **GameNative** merged #2615 “wrapper-gamenative 20261212: vkd3d-proton 3.2 and DXVK 3 on Mali, PowerVR and Xclipse” (12 Dec 2026) [doc] · matches d3d12-arm, "vkd3d", "D3D12", "Android 17" https://github.com/utkarshdalal/GameNative/pull/2615
  - *Why it matters:* Rule d3d12-arm: GTA V Enhanced runs through vkd3d-proton on ARM64EC (kit/wine/ENHANCED.md).
- **FEX** released **FEX-2612.1** “FEX Release FEX-2612.1” (11 Dec 2026) · newer than the research knows (FEX-2611) [doc] https://github.com/FEX-Emu/FEX/releases/tag/FEX-2612.1
  - *Why it matters:* GameNative bundles its own FEX builds: a FEX release reaches the phone through a GameNative release. A/B items for GTA V (kit manifest gtav-legacy).
- **FEX** merged #6222 “Signals: Update sa\_mask correctly when entering and leaving signal handlers.” (10 Dec 2026) [doc] · matches gtav-activation, "Rockstar" https://github.com/FEX-Emu/FEX/pull/6222
  - *Why it matters:* Rule gtav-activation: GTA V Legacy is blocked at Activation Required: the account, not the code (STATE, open item 3).
- **FEX** merged #6232 “Errata: Break false data dependency on Oryon-3” (11 Dec 2026) [doc] · matches adreno-830, "Oryon" https://github.com/FEX-Emu/FEX/pull/6232
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **DXVK** released **v3.2.1** “Version 3.2.1” (8 Dec 2026) · newer than the research knows (v3.2, 26 Nov 2026) [doc] https://github.com/doitsujin/dxvk/releases/tag/v3.2.1
  - *Why it matters:* Legacy runs on DXVK 2.4.1-gplasync. A 3.x release matters only if it brings the frame-rate limit back or fixes Adreno.
- **Wine** tagged **wine-12.0-rc2** (11 Dec 2026) [doc] https://github.com/wine-mirror/wine/releases/tag/wine-12.0-rc2
  - *Why it matters:* Patch 0001 (the lowercase drive letter) is a real Wine bug not yet sent upstream (STATE open item 4). Watch for the same fix landing.
- **Banners-Turnip** released **v27.0.0-20261208-r3** “Turnip v27.0.0-20261208-r3” (8 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261208-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261209** “Turnip v27.0.0-20261209” (9 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261209
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261209-r2** “Turnip v27.0.0-20261209-r2” (9 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261209-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261210** “Turnip v27.0.0-20261210” (10 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261210
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed.
- **Banners-Turnip** released **v27.0.0-20261210-r2** “Turnip v27.0.0-20261210-r2” (10 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261210-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261210-r3** “Turnip v27.0.0-20261210-r3” (10 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261210-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261211** “Turnip v27.0.0-20261211” (11 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261211
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed.
- **Banners-Turnip** released **v27.0.0-20261212** “Turnip v27.0.0-20261212” (12 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261212
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed.
- **Banners-Turnip** released **v27.0.0-20261212-r2** “Turnip v27.0.0-20261212-r2” (12 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261212-r2
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banners-Turnip** released **v27.0.0-20261212-r3** “Turnip v27.0.0-20261212-r3” (12 Dec 2026) [doc] https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261212-r3
  - *Why it matters:* A driver A/B arm: ignore unless a fix for the Adreno 830 is listed. Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **droiddeck-drivers** released **DD-Turnip-v1.3.0** “DD-Turnip v1.3.0” (6 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.3.0
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **droiddeck-drivers** released **DD-Turnip-v1.3.1** “DD-Turnip v1.3.1” (7 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.3.1
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **droiddeck-drivers** released **DD-Turnip-v1.4.0** “DD-Turnip v1.4.0” (7 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.4.0
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **droiddeck-drivers** released **DD-Turnip-v1.4.1** “DD-Turnip v1.4.1” (8 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.4.1
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **droiddeck-drivers** released **DD-Turnip-v1.4.2** “DD-Turnip v1.4.2” (9 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.4.2
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **droiddeck-drivers** released **DD-Turnip-v1.5.0** “DD-Turnip v1.5.0” (12 Dec 2026) [doc] https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v1.5.0
  - *Why it matters:* weekly DD-Turnip from Mesa main (GPL-3.0) with Android gralloc and A8xx patches; the DD-Turnip-Emu zip is the adrenotools package
- **droiddeck-drivers** merged #52 “patches: A830 / A831 Cyberpunk 2077 hang workaround (Mesa issue #17166)” (8 Dec 2026) [doc] · matches adreno-830 https://github.com/Droid-Deck/Drivers/pull/52
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **swap2-native** released **v0.2.3-beta** (pre-release) “Swap2-Native 0.2.3-beta” (6 Dec 2026) [doc] https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.3-beta
  - *Why it matters:* read in source for report 11's fact-check (commit 7325c22)
- **swap2-native** released **v0.2.4-beta** (pre-release) “Swap2-Native 0.2.4-beta” (8 Dec 2026) [doc] https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.4-beta
  - *Why it matters:* read in source for report 11's fact-check (commit 7325c22)
- **swap2-native** released **v0.2.4.1-beta** (pre-release) “Swap2-Native 0.2.4.1-beta” (9 Dec 2026) [doc] https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.4.1-beta
  - *Why it matters:* read in source for report 11's fact-check (commit 7325c22)
- **recompia** released **world-server-test-2** (pre-release) “World server tester build 2” (9 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/world-server-test-2
- **recompia** released **world-server-test-3** (pre-release) “World server tester build 3” (9 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/world-server-test-3
- **recompia** released **world-server-test-4** (pre-release) “World server tester build 4” (9 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/world-server-test-4
- **recompia** released **world-server-test-5** (pre-release) “World server tester build 5” (9 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/world-server-test-5
- **recompia** released **world-server-test-6** (pre-release) “World server tester build 6” (9 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/world-server-test-6
- **recompia** released **v0.25.0** “Recompia 0.25.0 (build C: Chimera)” (10 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.0
- **recompia** released **v0.25.1** “Recompia 0.25.1 (build C: Cockatrice Hotfix a1)” (11 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.1
- **recompia** released **v0.25.2** “Recompia 0.25.2 (build C: Centaur Hotfix a2)” (11 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.2
- **recompia** released **v0.25.3** “Recompia 0.25.3 (build C: Cerberus Hotfix a3)” (11 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.3
- **recompia** released **v0.25.4** “Recompia 0.25.4 (build C: Cyclops Hotfix a4)” (12 Dec 2026) [doc] https://github.com/Dittobyte/Recompia/releases/tag/v0.25.4
- **heylisten** #93 “Flickering at night / dark scene”: open → **closed** (10 Dec 2026) [report]. Cited in research/objects/sources.md. https://github.com/Sacrappy/HeyListen/issues/93
- **shipwright-ports** released **v9.3.2-ports.1** “Ship of Harkinian — 9.3.2” (7 Dec 2026) [doc] https://github.com/linkzenic/Shipwright-Ports/releases/tag/v9.3.2-ports.1
- **shipwright-ports** released **v9.3.2-ports.2** “Ship of Harkinian — 9.3.2-ports.2” (11 Dec 2026) [doc] https://github.com/linkzenic/Shipwright-Ports/releases/tag/v9.3.2-ports.2
- **lamborghini-recomp** released **v0.12.0** “Automobili Lamborghini Recompiled v0.12.0” (9 Dec 2026) [doc] https://github.com/alondero/automobililamborghini-recomp/releases/tag/v0.12.0
- **lamborghini-recomp** merged #481 “fix(android): stop with a message when the driver rejects RT64 pipelines” (10 Dec 2026) [doc] · matches qualcomm-driver, d3d12-arm https://github.com/alondero/automobililamborghini-recomp/pull/481
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm. Rule d3d12-arm: GTA V Enhanced runs through vkd3d-proton on ARM64EC (kit/wine/ENHANCED.md).
- **rexglue-sdk** released **v0.13.1** (5 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/v0.13.1
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **rexglue-sdk** released **nightly-20261206-d6138745** (pre-release) “Nightly 0.13.0.13-dev.gd6138745” (6 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261206-d6138745
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **rexglue-sdk** released **nightly-20261207-1067d550** (pre-release) “Nightly 0.14.0-dev.g1067d550” (7 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261207-1067d550
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **rexglue-sdk** released **nightly-20261208-47f1115b** (pre-release) “Nightly 0.14.0-dev.g47f1115b” (8 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261208-47f1115b
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **rexglue-sdk** released **v0.14.0** (9 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/v0.14.0
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **rexglue-sdk** released **nightly-20261212-1f288172** (pre-release) “Nightly 0.14.0-dev.g1f288172” (12 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261212-1f288172
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **rexglue-sdk** released **nightly-20261212-9882047b** (pre-release) “Nightly 0.15.0-dev.g9882047b” (13 Dec 2026) [doc] https://github.com/rexglue/rexglue-sdk/releases/tag/nightly-20261212-9882047b
  - *Why it matters:* SDK update: games built on its template inherit its release matrix (Linux ARM64, no Android)
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (4 lines added, 4 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 12, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,375 of 4,924 sessions ( 69% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 94 of 183 devices with enough data (51%); it is Unreliable on 86 and Broken on 3. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,048 of 1,251 games with enough data (84%) are rated Great or Works; 155 are Unreliable and 48 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 11, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,300 of 4,823 sessions ( 68% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 92 of 180 devices with enough data (51%); it is Unreliable on 85 and Broken on 3. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,043 of 1,247 games with enough data (84%) are rated Great or Works; 156 are Unreliable and 48 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,251 games tested** changed (45 lines added, 45 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,048 of 1,251 games with enough data (84%) are rated Great or Works; 155 are Unreliable and 48 are Broken.
  - added: Based on 50,842 play sessions in the 180 days up to December 12, 2026, of which 41,391 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 203 in total.
  - added: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 146 of 268 sessions playable ( 54% )
  - added: - Grim Dawn ! Unreliable · 122 of 189 sessions playable ( 65% )
  - added: - Monster Hunter: World ! Unreliable · 117 of 179 sessions playable ( 65% )
  - added: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 56 of 136 sessions playable ( 41% )
  - added: - Hades ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,043 of 1,247 games with enough data (84%) are rated Great or Works; 156 are Unreliable and 48 are Broken.
  - removed: Based on 50,559 play sessions in the 180 days up to December 11, 2026, of which 41,135 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 204 in total.
  - removed: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 144 of 264 sessions playable ( 55% )
  - removed: - Grim Dawn ! Unreliable · 123 of 191 sessions playable ( 64% )
  - removed: - Monster Hunter: World ! Unreliable · 121 of 185 sessions playable ( 65% )
  - removed: - FINAL FANTASY TACTICS - The Ivalice Chronicles ! Unreliable · 53 of 130 sessions playable ( 41% )
  - removed: - Hades ✔ Great
  - … and 74 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 167 devices** changed (16 lines added, 16 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 57 of 167 devices with enough data (34%); it is Unreliable on 104 and Broken on 6.
  - added: Based on 8,022 play sessions in the 180 days up to December 12, 2026, of which 4,239 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,042 \| 55% \| 50 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 386 \| 67% \| 37 \|
  - added: \| OnePlus CPH2747 · Adreno 840 \| Unreliable \| 85 \| 52% \| 53 \|
  - added: \| AYN Odin3 Portal · Adreno 830 \| Great \| 26 \| 77% \| 59 \|
  - added: \| Samsung SM-F968U1 · Adreno 830 \| Works \| 11 \| 64% \| - \|
  - added: \| Adreno 740 \| Unreliable \| 2,203 \| 54% \| 49 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 58 of 167 devices with enough data (35%); it is Unreliable on 103 and Broken on 6.
  - removed: Based on 7,983 play sessions in the 180 days up to December 11, 2026, of which 4,220 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,040 \| 55% \| 51 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 385 \| 67% \| 37 \|
  - removed: \| OnePlus CPH2747 · Adreno 840 \| Works \| 55 \| 55% \| 26 \|
  - removed: \| AYN Odin3 Portal · Adreno 830 \| Great \| 22 \| 77% \| 59 \|
  - removed: \| Samsung SM-F968U1 · Adreno 830 \| Works \| 9 \| 78% \| - \|
  - removed: \| Adreno 740 \| Unreliable \| 2,201 \| 54% \| 49 \|
  - … and 16 more lines
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.
- **Will Grand Theft Auto V Legacy run on my phone with GameNative? Results on 183 devices** changed (115 lines added, 101 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/
  - added: It depends on the device. Grand Theft Auto V Legacy is rated Great or Works on 94 of 183 devices with enough data (51%); it is Unreliable on 86 and Broken on 3.
  - added: Based on 20,314 play sessions in the 180 days up to December 12, 2026, of which 13,306 (66%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: ## Grand Theft Auto V Legacy by device (183)
  - added: \| AYN Thor · Adreno 740 \| Works \| 4,402 \| 69% \| 32 \|
  - added: \| AYN Odin3 · Adreno 830 \| Works \| 2,565 \| 72% \| 33 \|
  - added: \| Retroid Pocket Nova · Adreno 740 \| Great \| 783 \| 72% \| 34 \|
  - added: \| Retroid Pocket 6 · Adreno 740 \| Works \| 775 \| 62% \| 31 \|
  - added: \| Samsung Galaxy S25 Ultra · Adreno 830 \| Works \| 707 \| 68% \| 31 \|
  - removed: It depends on the device. Grand Theft Auto V Legacy is rated Great or Works on 83 of 170 devices with enough data (49%); it is Unreliable on 82 and Broken on 5.
  - removed: Based on 18,005 play sessions in the 180 days up to December 5, 2026, of which 11,668 (65%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Legacy by device (170)
  - removed: \| AYN Thor · Adreno 740 \| Works \| 3,946 \| 68% \| 33 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Works \| 2,419 \| 71% \| 35 \|
  - removed: \| Retroid Pocket Nova · Adreno 740 \| Great \| 730 \| 72% \| 35 \|
  - removed: \| Retroid Pocket 6 · Adreno 740 \| Works \| 705 \| 61% \| 31 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Unreliable \| 540 \| 58% \| 35 \|
  - … and 200 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].

### Merged lately

- **Banana Native** merged #861 “android/input: add per-controller button mappings and quick face-layout presets (#634)” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/861
- **Banana Native** merged #949 “Keep Android thread names safe for MediaTek touch boosting” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/949
- **Banana Native** merged #950 “Keep Windows shader discovery and Oodle pipe handling portable” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/950
- **Banana Native** merged #951 “Stream UnityFS bundles during shader discovery” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/951
- **Banana Native** merged #952 “Stream shader split results and keep scan checkpoints on disk” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/952
- **Banana Native** merged #953 “Add Android bring-up for Prince of Persia: The Lost Crown 1.4.2” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/953
- **Banana Native** merged #954 “Register Animal Crossing: New Horizons Switch 2 Edition 3.0.3” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/954
- **Banana Native** merged #955 “Register Mario Kart 8 Deluxe Switch 2 and support its movie and Mii data” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/955
- **Banana Native** merged #956 “Fix Android tool suite failures on Windows” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/956
- **GameNative** merged #2617 “Manage DLC: list owned DLC that has no download as included with the game” (12 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2617
- **FEX** merged #6215 “CPUID: properly report 07h subleaf 1” (8 Dec 2026) [doc] · matches "AVX" https://github.com/FEX-Emu/FEX/pull/6215

### Quoted code that changed

- **DXVK** `src/dxvk/dxvk_adapter.cpp` (master) changed: “\[dxvk\] Reuse driver memory budget for 10ms in getMemoryHeapInfo” (10 Dec 2026) [doc]. Quoted in research/adreno-830/notes/verification/silicon-architecture.verify.md. https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_adapter.cpp
- **DXVK** `src/dxvk/dxvk_adapter.h` (master) changed: “\[dxvk\] Reuse driver memory budget for 10ms in getMemoryHeapInfo” (10 Dec 2026) [doc]. Quoted in research/adreno-830/notes/verification/silicon-architecture.verify.md. https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_adapter.h
- **DXVK** `src/dxvk/dxvk_device.cpp` (master) changed: “\[dxvk\] Re-enable compute mip gen on Nvidia” (7 Dec 2026) [doc]. Quoted in research/fps/notes/gtav-translation-stack.md. https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_device.cpp
- **DXVK** `src/dxvk/dxvk_device_info.cpp` (master) changed: “\[dxvk\] Temporarily disable descriptor heaps on Blackwell” (7 Dec 2026) [doc]. Quoted in research/adreno-830/notes/translation-layers.md. https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_device_info.cpp
- **stevenmxz-drivers** `CREDITS.md` (A8xx) changed: “turnip: build A7xx, A7xx OneUI, A8xx, A8xx Patched and Unified” (12 Dec 2026) [doc]. Quoted in research/fps/notes/ocarina-adreno830-driver-mesh.md, research/turnip-adreno830/sources.md. https://github.com/StevenMXZ/Adreno-Tools-Drivers/blob/A8xx/CREDITS.md
- **swap2-native** `dm/games/0400486024DEC000/README.md` (main) changed: “Swap2-Native 0.2.4-beta” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/ocarina-adreno830-driver-mesh.md, research/fps/notes/ocarina-measurements.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/fps/notes/verification/ocarina-measurements.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md
- **swap2-native** `docs/reference/memory.md` (main) changed: “Swap2-Native 0.2.4-beta” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/memory.md
- **swap2-native** `docs/reference/nvn-objects.md` (main) changed: “Swap2-Native 0.2.4-beta” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/nvn-objects.md
- **heylisten** `docs/SWITCHES.md` (main) changed: “perf(vk): Windows' all-zero check skips the pages nothing touched (after Longshot de091ae29)” (12 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://github.com/Sacrappy/HeyListen/blob/main/docs/SWITCHES.md
- **shipwright-ports** `README.md` (main) changed: “Add verified Apple app source and installation guidance” (11 Dec 2026) [doc]. Quoted in research/adreno-830/notes/platform-vendor-features.md. https://github.com/linkzenic/Shipwright-Ports/blob/main/README.md

### Pages that changed

- **nxnative on Windows, Android or Switch 2? What Is Supported** changed (4 lines added, 4 removed) [report] https://nxnative.org/platforms/
  - added: Short answer: nxnative is Apple-only. It runs on iPhone 15 Pro or newer, M1 iPads and Apple silicon Macs, and the official build runs on a Mac (see community Windows IPA builders in Easy Builder). …
  - added: The tested list contains 461 games, checked December 6, 2026. 25 of them are Switch 2 games: Cyberpunk 2077, Donkey Kong Bananza, Splatoon Raiders, Star Fox, Fast Fusion, Fire Emblem Fortune's Weave, …
  - added: Yes, on the Mac. As of December 6, 2026, 25 Switch 2 games are in the tested list: Cyberpunk 2077, Donkey Kong Bananza, Splatoon Raiders, Star Fox, Fast Fusion, Fire Emblem Fortune's Weave, Hyrule …
  - added: From the official READMEs, checked December 6, 2026. Back to the nxnative guide.
  - removed: Short answer: nxnative is Apple-only. It runs on iPhone 15 Pro or newer, M1 iPads and Apple silicon Macs, and the official build runs on a Mac (see community Windows IPA builders in Easy Builder). …
  - removed: The tested list contains 374 games, checked December 3, 2026. 23 of them are Switch 2 games: Cyberpunk 2077, Donkey Kong Bananza, Splatoon Raiders, Star Fox, Fast Fusion, Fire Emblem Fortune's Weave, …
  - removed: Yes, on the Mac. As of December 3, 2026, 23 Switch 2 games are in the tested list: Cyberpunk 2077, Donkey Kong Bananza, Splatoon Raiders, Star Fox, Fast Fusion, Fire Emblem Fortune's Weave, Hyrule …
  - removed: From the official READMEs, checked December 3, 2026. Back to the nxnative guide.
- **Release Notes — The Mesa 3D Graphics Library latest documentation** changed (1 lines added, 0 removed) [doc] https://docs.mesa3d.org/relnotes.html
  - added: - 26.3.2 release notes

### Issues and pull requests that match our questions

- **GameNative proton-wine** #168 “android: take the Windows language from LC\_ALL” (open, 12 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/GameNative/proton-wine/pull/168
- **FEX** #5932 “\[Diablo II: Resurrected\]: \[fails to start\]” (open, 9 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/FEX-Emu/FEX/issues/5932
- **vkd3d-proton** #3573 “Workaround meant for UE5 globally disables mesh shaders if there is no bary support ("Mesh shaders are supported, but …” (open, 11 Dec 2026) [report] · matches "mesh" https://github.com/HansKristian-Work/vkd3d-proton/issues/3573
- **DXVK** #6102 “Feature request: Don't require storageBuffer8BitAccess/storageBuffer16BitAccess for SWVP to make latest DXVK run on …” (closed, 8 Dec 2026) [report] · matches "Adreno" https://github.com/doitsujin/dxvk/issues/6102
- **Dolphin** #15100 “Nextgen/android ci baseline” (closed, 7 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/15100
- **Dolphin** #14561 “Android: Improve NAND import progress dialog” (open, 8 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/14561
- **Dolphin** #14721 “Android: Set refresh rate to match the game” (open, 8 Dec 2026) [report] · matches "Android" https://github.com/dolphin-emu/dolphin/pull/14721
- **stevenmxz-drivers** #15 “Crash on startup with Adreno 825 using Rutabaga v3 drivers” (open, 11 Dec 2026) [report] · matches adreno-830 https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/15
- **stevenmxz-drivers** #16 “\[Bug\] Dying Light 2: Ray Traced Shadows broken on Adreno 840 (missing shadows, neon green/orange light bleed)” (open, 11 Dec 2026) [report] · matches adreno-830, d3d12-arm, ocarina-picture https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/16
- **hokkaido** #60 “\[Feature Request\] LSFG for Banana Native” (open, 9 Dec 2026) [report] · matches frame-generation https://github.com/pavelgajdo/Hokkaido/issues/60
- **recompia** #1289 “Android: game exits by itself about 2 s after start on 3.0.0 (no crash), OnePlus 15” (open, 11 Dec 2026) [report] · matches adreno-830, qualcomm-driver https://github.com/Dittobyte/Recompia/issues/1289
- **lamborghini-recomp** #419 “Android: JP weather package startup SIGSEGV on SM-T720” (open, 5 Dec 2026) [report] · matches d3d12-arm https://github.com/alondero/automobililamborghini-recomp/issues/419
- **lamborghini-recomp** #367 “\[BUG\] Adreno 750 system driver rejects RT64 shaders then crashes binding a null pipeline” (open, 11 Dec 2026) [report] · matches qualcomm-driver https://github.com/alondero/automobililamborghini-recomp/issues/367

### Commits that match our words

- **Banana Native** commit 9229607e6360 “Pad the Vulkan command ring for Qualcomm driver reads” (12 Dec 2026) [doc] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/9229607e6360cc9cfba959a6becc9b84b63808f2
- **Banana Native** commit 5950236170e9 “Merge pull request 'Pad the Vulkan command ring for Qualcomm driver reads' (#948) from …” (12 Dec 2026) [doc] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/5950236170e9ed9ddf1eeba4908a87508344028f
- **GameNative** commit b4854de66993 “wrapper-gamenative 20261212: vkd3d-proton 3.2 and DXVK 3 on Mali, PowerVR and Xclipse (#2615)” (12 Dec 2026) [doc] · matches d3d12-arm, "vkd3d" https://github.com/utkarshdalal/GameNative/commit/b4854de669932a1f3bd769c5604389cf614d6d4a

### News

- GamingOnLinux: “GE-Proton 11-18 brings improvements for Controllers, Wayland, Video Playback” (12 Dec 2026) [lead] · translation https://www.gamingonlinux.com/2026/12/ge-proton-11-18-brings-improvements-for-controllers-wayland-video-playback/

## 12 December 2026

### Needs a look

- **Banana Native** #703 “vk\_android,android: opt-in AMD FSR 4.0.2 ML Frame Generation on Hexagon HTP NPU (with ADPF & …”: open → **closed** (11 Dec 2026) [report]. Cited in research/12-fold7-heat-fix/evidence/L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build.md, research/12-fold7-heat-fix/evidence/L5-the-runner-projects-own-guidance-and-device-reports.md, research/12-fold7-heat-fix/sources.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703
  - *Why it matters:* Rule heat: Heat is the limit (report 12, FPS 02). GameNative patch 0001's heat step sits at headroom 0.80 until the phone's thresholds are read (STATE open item 1). Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **GameNative** merged #2609 “Rockstar helper archive 20261211: sign-in on Social Club 2.4.0.319” (11 Dec 2026) [doc] · matches gtav-activation, "Rockstar", "GTA" https://github.com/utkarshdalal/GameNative/pull/2609
  - *Why it matters:* Rule gtav-activation: GTA V Legacy is blocked at Activation Required: the account, not the code (STATE, open item 3).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (4 lines added, 4 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 11, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,300 of 4,823 sessions ( 68% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 92 of 180 devices with enough data (51%); it is Unreliable on 85 and Broken on 3. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,043 of 1,247 games with enough data (84%) are rated Great or Works; 156 are Unreliable and 48 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 10, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,238 of 4,751 sessions ( 68% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 92 of 180 devices with enough data (51%); it is Unreliable on 83 and Broken on 5. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,043 of 1,250 games with enough data (83%) are rated Great or Works; 159 are Unreliable and 48 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,247 games tested** changed (39 lines added, 39 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,043 of 1,247 games with enough data (84%) are rated Great or Works; 156 are Unreliable and 48 are Broken.
  - added: Based on 50,559 play sessions in the 180 days up to December 11, 2026, of which 41,135 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 204 in total.
  - added: - Monster Hunter: World ! Unreliable · 121 of 185 sessions playable ( 65% )
  - added: - Lands Of Lore - Guardians of Destiny ! Unreliable · 86 of 168 sessions playable ( 51% )
  - added: - Astral Party ! Unreliable · 84 of 166 sessions playable ( 51% )
  - added: - Terraria ! Unreliable · 31 of 96 sessions playable ( 32% )
  - added: - Sleeping Dogs: Definitive Edition ! Unreliable · 55 of 80 sessions playable ( 69% )
  - removed: On the Samsung Galaxy Z Fold7, 1,043 of 1,250 games with enough data (83%) are rated Great or Works; 159 are Unreliable and 48 are Broken.
  - removed: Based on 50,456 play sessions in the 180 days up to December 10, 2026, of which 41,029 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 207 in total.
  - removed: - Monster Hunter: World ! Unreliable · 116 of 179 sessions playable ( 65% )
  - removed: - Lands Of Lore - Guardians of Destiny ! Unreliable · 84 of 166 sessions playable ( 51% )
  - removed: - Astral Party ! Unreliable · 82 of 164 sessions playable ( 50% )
  - removed: - Terraria ! Unreliable · 31 of 98 sessions playable ( 32% )
  - removed: - Sleeping Dogs: Definitive Edition ! Unreliable · 50 of 74 sessions playable ( 68% )
  - … and 62 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 167 devices** changed (29 lines added, 29 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 58 of 167 devices with enough data (35%); it is Unreliable on 103 and Broken on 6.
  - added: Based on 7,983 play sessions in the 180 days up to December 11, 2026, of which 4,220 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,040 \| 55% \| 51 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 385 \| 67% \| 37 \|
  - added: \| POCO X7 Pro · Mali-G720 \| Unreliable \| 214 \| 45% \| 45 \|
  - added: \| Samsung Galaxy S23 Ultra · Adreno 740 \| Unreliable \| 152 \| 51% \| 54 \|
  - added: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 150 \| 56% \| 57 \|
  - added: \| nubia NX809J · Adreno 840 \| Unreliable \| 123 \| 48% \| 39 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 57 of 167 devices with enough data (34%); it is Unreliable on 104 and Broken on 6.
  - removed: Based on 7,949 play sessions in the 180 days up to December 10, 2026, of which 4,202 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,037 \| 55% \| 51 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 379 \| 68% \| 38 \|
  - removed: \| POCO X7 Pro · Mali-G720 \| Unreliable \| 210 \| 46% \| 45 \|
  - removed: \| Samsung Galaxy S23 Ultra · Adreno 740 \| Unreliable \| 160 \| 50% \| 54 \|
  - removed: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 148 \| 57% \| 57 \|
  - removed: \| Samsung Galaxy S25+ · Adreno 830 \| Unreliable \| 120 \| 64% \| 65 \|
  - … and 42 more lines
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #934 “Read KPKA v4.2 hash tables before archive blocks” (11 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/934
- **Banana Native** merged #935 “Inherit the guest creator floating-point state in CreateThread” (11 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/935
- **Banana Native** merged #936 “Fix Kirby Air Riders rendering setup and expose native resolutions” (11 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/936
- **Banana Native** merged #939 “Restore indexed RomFS mounts for flattened Xenoblade X packs” (11 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/939
- **Banana Native** merged #941 “Support Pokopia 3.0.0 alongside 2.0.1” (11 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/941
- **Banana Native** merged #942 “Drop obsolete shader prewarm records” (11 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/942
- **Banana Native** merged #943 “Fix the Android translator NativeAOT build” (11 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/943
- **Banana Native** merged #944 “Add Android bring-up for Tears of the Kingdom Switch 2 Edition” (12 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/944
- **GameNative** merged #2605 “Ubisoft helper 20261211: Rayman Legends Retold” (11 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2605
- **GameNative** merged #2607 “Ubisoft helper 20261211.1 and vkd3d-proton 3.2 in the manifest” (11 Dec 2026) [doc] · matches "vkd3d" https://github.com/utkarshdalal/GameNative/pull/2607
- **GameNative** merged #2608 “Gamescope: send the 32-bit CPU list only when it was set explicitly” (11 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2608

### Quoted code that changed

- **Banana Native** `android` (android) changed: “Add Android bring-up for Tears of the Kingdom Switch 2 Edition” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/13-banana-native/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/GameActivity.java` (android) changed: “Restore indexed RomFS mounts for flattened Xenoblade X packs” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/GameActivity.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/Prefs.java` (android) changed: “Launcher: Frame generation is Off, Native FG or LSFG” (9 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/Prefs.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/SidePanel.java` (android) changed: “Translate the resolution labels and notes” (11 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/SidePanel.java
- **Banana Native** `android/app/src/main/res/values/strings.xml` (android) changed: “Translate the resolution labels and notes” (11 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/res/values/strings.xml
- **Banana Native** `dm/games/README.md` (android) changed: “Add Android bring-up for Tears of the Kingdom Switch 2 Edition” (11 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/README.md
- **Banana Native** `dm/gfx/vk_android/vka_draw.c` (android) changed: “Fix Unreal allocator and Vulkan compute replay on Android” (10 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_draw.c
- **Banana Native** `dm/gfx/vk_android/vka_exec.c` (android) changed: “Vulkan: share zeroed linear backing for sparse texture fallbacks” (10 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_exec.c
- **Banana Native** `dm/gfx/vk_android/vka_present.c` (android) changed: “Keep experimental display pacing separate from VRR capability” (9 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_present.c
- **Banana Native** `dm/gfx/vk_android/vka_pso.c` (android) changed: “Drop prewarm records of an earlier shader library without a skipped-draw line” (11 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_pso.c
- **Banana Native** `dm/gfx/vk_android/vka_tex.c` (android) changed: “Use integer-compatible samplers for Vulkan combined image bindings” (10 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_tex.c
- **Banana Native** `dm/gfx/vk_android/vka_worker.c` (android) changed: “GPU breadcrumbs: print from a locked copy, and drop the verdict” (9 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_worker.c
- **Banana Native** `dm/host/hle_fs.c` (android) changed: “Restore indexed RomFS mounts for flattened Xenoblade X packs” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/host/hle_fs.c
- **Banana Native** `docs/advanced_settings.tsv` (android) changed: “Merge pull request 'Port Unity vblank and Android display pacing' (#925) from …” (9 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv
- **Banana Native** `docs/agents/symptoms.md` (android) changed: “Add Android bring-up for Tears of the Kingdom Switch 2 Edition” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md
- **Banana Native** `docs/env_switches.tsv` (android) changed: “Vulkan: share zeroed linear backing for sparse texture fallbacks” (10 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv
- **Banana Native** `docs/reference/memory.md` (android) changed: “Vulkan: share zeroed linear backing for sparse texture fallbacks” (10 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md
- **Banana Native** `docs/reference/movies.md` (android) changed: “Preserve H.264 parameter sets in decoder initialization” (10 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/movies.md
- **Banana Native** `docs/reference/nvn-objects.md` (android) changed: “Fix Kirby Air Riders rendering setup and expose its native resolutions” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md
- **Banana Native** `docs/reference/packing.md` (android) changed: “Add Android bring-up for Tears of the Kingdom Switch 2 Edition” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/packing.md
- **Banana Native** `docs/reference/rendering.md` (android) changed: “Drop prewarm records of an earlier shader library without a skipped-draw line” (11 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md
- **Banana Native** `docs/reference/services.md` (android) changed: “Restore indexed RomFS mounts for flattened Xenoblade X packs” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/services.md
- **Banana Native** `docs/reference/shaders.md` (android) changed: “Add Android bring-up for Tears of the Kingdom Switch 2 Edition” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md
- **Banana Native** `docs/reference/threads.md` (android) changed: “Inherit the guest creator floating-point state in CreateThread” (11 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/threads.md
- **GameNative** `app/src/main/AndroidManifest.xml` (master) changed: “Save upload waits for a connection after an offline exit (#2595)” (9 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md, research/adreno-830/notes/platform-vendor-features.md, research/adreno-830/notes/verification/platform-vendor-features.verify.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-pacing-measurement.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/fps/notes/verification/device-samsung-software-levers.verify.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/AndroidManifest.xml
- **GameNative** `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` (master) changed: “Fix tModLoader and other games that depend on a base game (#2600)” (10 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt
- **GameNative** `app/src/main/java/com/winlator/container/Container.java` (master) changed: “Epic: x86-64 processes setting for Epic games (#2599)” (10 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/container/Container.java
- **GameNative** `app/src/main/res/values/strings.xml` (master) changed: “Fix tModLoader and other games that depend on a base game (#2600)” (10 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/custom-drivers.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml
- **GameNative** `manifest.json` (master) changed: “Ubisoft helper 20261211.1 and vkd3d-proton 3.2 in the manifest (#2607)” (11 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md, research/upstream-dxvk/sources.md. https://github.com/utkarshdalal/GameNative/blob/master/manifest.json

### Issues and pull requests that match our questions

- **GameNative** #2612 “Emulation: run cross86 in place of FEXCore on arm64ec prefixes” (open, 11 Dec 2026) [report] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2612
- **GameNative** #2613 “Gamescope: lower CPU and GPU usage, and fix start-up and HDR on Android 17” (open, 11 Dec 2026) [report] · matches adreno-830, "Adreno 830", "8 Elite", "Android 17", "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2613
- **GameNative proton-wine** #167 “ntdll: retry free-area search within the effective address bounds” (open, 12 Dec 2026) [report] · matches "arm64ec" https://github.com/GameNative/proton-wine/pull/167

### Commits that match our words

- **GameNative** commit 2be517fb5469 “Ubisoft helper 20261211.1 and vkd3d-proton 3.2 in the manifest (#2607)” (11 Dec 2026) [doc] · matches "vkd3d" https://github.com/utkarshdalal/GameNative/commit/2be517fb5469b527d0d07c781a20afbe6e8a88e2
- **GameNative** commit 90447ce0cdad “Gamescope: send the 32-bit CPU list only when it was set explicitly (#2608)” (11 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/commit/90447ce0cdadadea2888af36bb2e144c51aeb100
- **GameNative** commit 54d010e741b1 “Rockstar helper archive 20261211: sign-in on Social Club 2.4.0.319 (#2609)” (11 Dec 2026) [doc] · matches gtav-activation, "Rockstar" https://github.com/utkarshdalal/GameNative/commit/54d010e741b1aa274b1fe5304a06b57fb0cf7857

## 11 December 2026

### Needs a look

- **GameNative** merged #2601 “HTML5 C3 pack: run effect shaders at high precision” (10 Dec 2026) [doc] · matches adreno-830, "Adreno 830" https://github.com/utkarshdalal/GameNative/pull/2601
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **GameNative** merged #2603 “Rockstar helper archive 20261210: Social Club 2.4.0.319” (10 Dec 2026) [doc] · matches gtav-activation, "Rockstar", "GTA" https://github.com/utkarshdalal/GameNative/pull/2603
  - *Why it matters:* Rule gtav-activation: GTA V Legacy is blocked at Activation Required: the account, not the code (STATE, open item 3).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (4 lines added, 4 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 10, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,238 of 4,751 sessions ( 68% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 92 of 180 devices with enough data (51%); it is Unreliable on 83 and Broken on 5. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,043 of 1,250 games with enough data (83%) are rated Great or Works; 159 are Unreliable and 48 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 9, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,163 of 4,656 sessions ( 68% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 87 of 176 devices with enough data (49%); it is Unreliable on 84 and Broken on 5. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,053 of 1,258 games with enough data (84%) are rated Great or Works; 157 are Unreliable and 48 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,250 games tested** changed (37 lines added, 37 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,043 of 1,250 games with enough data (83%) are rated Great or Works; 159 are Unreliable and 48 are Broken.
  - added: Based on 50,456 play sessions in the 180 days up to December 10, 2026, of which 41,029 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 207 in total.
  - added: - Monster Hunter: World ! Unreliable · 116 of 179 sessions playable ( 65% )
  - added: - Terraria ! Unreliable · 31 of 98 sessions playable ( 32% )
  - added: - Hades ✔ Great
  - added: - Left 4 Dead 2 ✔ Great
  - added: - Fallout 4 ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,053 of 1,258 games with enough data (84%) are rated Great or Works; 157 are Unreliable and 48 are Broken.
  - removed: Based on 50,301 play sessions in the 180 days up to December 9, 2026, of which 40,899 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 205 in total.
  - removed: - Monster Hunter: World ! Unreliable · 116 of 181 sessions playable ( 64% )
  - removed: - Terraria ! Unreliable · 31 of 99 sessions playable ( 31% )
  - removed: - Hades ✔ Great
  - removed: - Left 4 Dead 2 ✔ Great
  - removed: - Fallout 4 ✔ Great
  - … and 58 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 167 devices** changed (26 lines added, 24 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 57 of 167 devices with enough data (34%); it is Unreliable on 104 and Broken on 6.
  - added: Based on 7,949 play sessions in the 180 days up to December 10, 2026, of which 4,202 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: ## Grand Theft Auto V Enhanced by device (167)
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,037 \| 55% \| 51 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 379 \| 68% \| 38 \|
  - added: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 136 \| 63% \| 59 \|
  - added: \| Lenovo TB321FU · Adreno 750 \| Unreliable \| 46 \| 52% \| 58 \|
  - added: \| Samsung Galaxy Z Fold4 · Adreno 730 \| Unreliable \| 45 \| 44% \| 49 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 57 of 166 devices with enough data (34%); it is Unreliable on 103 and Broken on 6.
  - removed: Based on 7,901 play sessions in the 180 days up to December 9, 2026, of which 4,173 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Enhanced by device (166)
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,033 \| 55% \| 51 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 381 \| 68% \| 38 \|
  - removed: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 128 \| 62% \| 58 \|
  - removed: \| Samsung SM-S948U · Adreno 840 \| Works \| 44 \| 61% \| 36 \|
  - removed: \| Lenovo TB321FU · Adreno 750 \| Works \| 43 \| 56% \| 58 \|
  - … and 34 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #910 “Add the Silksong Switch 2 build profile” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/910
- **Banana Native** merged #911 “Read Red Dead Redemption Switch 2 shaders and register its build” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/911
- **Banana Native** merged #914 “Discover and read Unreal Switch 2 shader containers” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/914
- **Banana Native** merged #915 “Port Unreal Switch 2 Vulkan and Opus runtime fixes” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/915
- **Banana Native** merged #916 “Add the Hogwarts Legacy, Persona 3 Reload and Stellar Blade Switch 2 profiles” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/916
- **Banana Native** merged #920 “Vulkan: share zeroed linear backing for sparse texture fallbacks” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/920
- **Banana Native** merged #926 “Add experimental Android support for Super Mario Odyssey Switch 2 Edition” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/926
- **Banana Native** merged #927 “Avoid unnecessary triangle-list index compaction in Vulkan replay” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/927
- **Banana Native** merged #928 “Correct Android resolution labels for three Switch 2 games” (10 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/928
- **GameNative** merged #2598 “Epic: launch the executable and arguments the manifest names” (10 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2598
- **GameNative** merged #2599 “Epic: x86-64 processes setting for Epic games” (10 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2599
- **GameNative** merged #2600 “Fix tModLoader and other games that depend on a base game” (10 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2600
- **GameNative** merged #2602 “HTML5 C3 pack: fix the shader precision test” (10 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2602

### Issues and pull requests that match our questions

- **Banana Native** #930 “vk\_android,android: relieve the GPU clock floor and the encoder spin when the phone is hot” (open, 10 Dec 2026) [report] · matches heat, frame-generation, "thermal", "GPU clock", "clock floor", "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/930
- **Banana Native** #932 “vk\_android: FSR 4.1.1 upscaling and ML frame generation on the Hexagon NPU” (open, 10 Dec 2026) [report] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/932

### Commits that match our words

- **GameNative** commit 8b250a80f35e “Rockstar helper archive 20261210: Social Club 2.4.0.319 (#2603)” (10 Dec 2026) [doc] · matches gtav-activation, "Rockstar" https://github.com/utkarshdalal/GameNative/commit/8b250a80f35edb34a92c20f5eff63e96ba201c62

## 10 December 2026

### Needs a look

- **Banana Native** #571 “Fire Emblem: Fortune's Weave: Frame generation under the game's UI layer, and a scene cut guard”: open → **merged** (9 Dec 2026) [doc]. Cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/571
  - *Why it matters:* Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **Banana Native** #572 “Native FG: frame generation from the game's own motion vectors and depth, for games on the DLSS …”: open → **merged** (9 Dec 2026) [doc]. Cited in research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572
- **Banana Native** #869 “Write back a profile's GPU-drawn thumbnail target”: open → **merged** (9 Dec 2026) [doc]. Cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/869
- **Banana Native** #870 “Keep large memory pools placed by parts on low-RAM devices”: open → **merged** (9 Dec 2026) [doc]. Cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/870
- **Banana Native** #872 “Flip a forward-Z DLSS call's depth before the FSR 3.1 passes”: open → **merged** (9 Dec 2026) [doc]. Cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/872
  - *Why it matters:* Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **Banana Native** #877 “vk\_android: NDSR stand-ins take an RGBA8 output and the network's rectangles”: open → **merged** (9 Dec 2026) [doc]. Cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/877
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7].
- **Banana Native** merged #879 “GPU breadcrumbs: cover the present's command buffers” (9 Dec 2026) [doc] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/879
  - *Why it matters:* Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (3 lines added, 3 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 9, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,163 of 4,656 sessions ( 68% ) were playable.
  - added: - On the Samsung Galaxy Z Fold7, 1,053 of 1,258 games with enough data (84%) are rated Great or Works; 157 are Unreliable and 48 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 8, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,112 of 4,597 sessions ( 68% ) were playable.
  - removed: - On the Samsung Galaxy Z Fold7, 1,043 of 1,251 games with enough data (83%) are rated Great or Works; 159 are Unreliable and 49 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,258 games tested** changed (38 lines added, 38 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,053 of 1,258 games with enough data (84%) are rated Great or Works; 157 are Unreliable and 48 are Broken.
  - added: Based on 50,301 play sessions in the 180 days up to December 9, 2026, of which 40,899 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 205 in total.
  - added: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 144 of 264 sessions playable ( 55% )
  - added: - KINGDOM HEARTS -HD 1.5+2.5 ReMIX- ✓ Works
  - added: - FINAL FANTASY RESONANCE ✔ Great
  - added: - Undertale ✔ Great
  - added: - Darkest Dungeon® ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,043 of 1,251 games with enough data (83%) are rated Great or Works; 159 are Unreliable and 49 are Broken.
  - removed: Based on 50,029 play sessions in the 180 days up to December 8, 2026, of which 40,668 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 208 in total.
  - removed: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 145 of 265 sessions playable ( 55% )
  - removed: - KINGDOM HEARTS -HD 1.5+2.5 ReMIX- ✔ Great
  - removed: - FINAL FANTASY RESONANCE ✔ Great
  - removed: - Undertale ✔ Great
  - removed: - Mina the Hollower ✔ Great
  - … and 60 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 166 devices** changed (27 lines added, 28 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 57 of 166 devices with enough data (34%); it is Unreliable on 103 and Broken on 6.
  - added: Based on 7,901 play sessions in the 180 days up to December 9, 2026, of which 4,173 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: ## Grand Theft Auto V Enhanced by device (166)
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,033 \| 55% \| 51 \|
  - added: \| AYN Odin3 · Adreno 830 \| Unreliable \| 424 \| 59% \| 57 \|
  - added: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 231 \| 47% \| 49 \|
  - added: \| AYN Odin2 Portal · Adreno 740 \| Unreliable \| 172 \| 49% \| 53 \|
  - added: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 148 \| 57% \| 57 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 56 of 167 devices with enough data (34%); it is Unreliable on 105 and Broken on 6.
  - removed: Based on 7,895 play sessions in the 180 days up to December 8, 2026, of which 4,153 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Enhanced by device (167)
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,031 \| 55% \| 51 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Unreliable \| 425 \| 59% \| 57 \|
  - removed: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 229 \| 47% \| 49 \|
  - removed: \| AYN Odin2 Portal · Adreno 740 \| Unreliable \| 170 \| 49% \| 53 \|
  - removed: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 144 \| 57% \| 57 \|
  - … and 39 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #871 “Add a window\_table profile row: the window crop from the display and Resolution” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/871
- **Banana Native** merged #876 “vk\_android: copy back one-GOB block-linear textures after any GPU write” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/876
- **Banana Native** merged #884 “Write the docked index and render factor of a window\_table quality row” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/884
- **Banana Native** merged #885 “Show Resolution and Upscaling quality rows for window-table games” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/885
- **Banana Native** merged #886 “linux: Prepare stops when the pack tools could not be downloaded; the repository's new address” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/886
- **Banana Native** merged #894 “Match the PAK2 variant before scanning shader resources” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/894
- **Banana Native** merged #895 “Complete AudioOut release notifications and polling streams” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/895
- **Banana Native** merged #896 “Preserve ownership of an already mounted writable save” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/896
- **Banana Native** merged #897 “Recover a NUP program RomFS when its index is omitted” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/897
- **Banana Native** merged #898 “Read LZ4B extents in NUP containers” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/898
- **Banana Native** merged #899 “Return the starting text when the inline keyboard appears” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/899
- **Banana Native** merged #900 “Resolve automatic local wireless IDs from control.nacp” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/900
- **Banana Native** merged #901 “Update the vendored translator for Ampere FP64 and shadow registers” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/901
- **Banana Native** merged #902 “Update shader interpolation, trig rounding and exact float guards” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/902
- **Banana Native** merged #903 “Replay first-invocation compute stores before Vulkan dispatch” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/903
- **Banana Native** merged #904 “Preserve NVN sampler LOD precedence on Vulkan” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/904
- **Banana Native** merged #905 “Validate NVN descriptor pool ranges and registrations” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/905
- **Banana Native** merged #906 “Resolve host return-address frames to the call site” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/906
- **Banana Native** merged #907 “Keep steady-clock contexts stable across host restarts” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/907
- **Banana Native** merged #908 “Mount read-only mod overlays for individual DLC indexes” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/908
- **Banana Native** merged #909 “Read Unity NVN2 shader programs” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/909
- **Banana Native** merged #912 “Resolve NVN2 tessellation modes for Vulkan patch draws” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/912
- **Banana Native** merged #917 “Read DRP v4, DMXM, VPAK and loose NVN shader resources” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/917
- **Banana Native** merged #918 “Read BioShock Infinite UE3 caches and id Tech IDCL render programs” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/918
- **Banana Native** merged #921 “Back large Android module BSS with sparse files on request” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/921
- **Banana Native** merged #922 “Apply explicit WriteTexels regions to GPU-written Vulkan images” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/922
- **Banana Native** merged #923 “Support sibling program assets in Android packs” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/923
- **Banana Native** merged #924 “Port elapsed-time stepping for Zelda” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/924
- **Banana Native** merged #925 “Port Unity vblank and Android display pacing” (9 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/925
- **GameNative** merged #2593 “x64 guest runtime 20261209 and gamescope payload 20261209” (9 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/pull/2593
- **GameNative** merged #2595 “Save upload waits for a connection after an offline exit” (9 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2595

### Quoted code that changed

- **Banana Native** `wiki/Game-Zelda-Ocarina-of-Time.md` (android) changed: “Docs: OoT driver lines name the AYN Odin 3 Ultra, other devices may vary; #267's reproducing scenes” (5 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md

### Issues and pull requests that match our questions

- **Banana Native** #1 “Adding Polish in the game” (closed, 12 Nov 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/1
- **Banana Native** #888 “Star Fox: Prepare is killed by lmkd ("critical pressure") at 3.4–4.8 GB on a 16 GB AYN Thor with ~12 GB free” (open, 9 Dec 2026) [report] · matches memory https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/888
- **Banana Native** #890 “Shader translator at \`608df60c\`: median +28.4 % ir3 instructions across 20 Ocarina pixel shaders” (open, 9 Dec 2026) [report] · matches adreno-830, "Adreno 830", "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/890

### Commits that match our words

- **GameNative** commit ba49dac26023 “x64 guest runtime 20261209 and gamescope payload 20261209 (#2593)” (9 Dec 2026) [doc] · matches "Gamescope" https://github.com/utkarshdalal/GameNative/commit/ba49dac26023a0d9214ce97d23c295f22600273f

## 8 December 2026

### Needs a look

- **GameNative** merged #2590 “Proton 11.0-3 rebuild 2 in the manifest and the default for new containers” (8 Dec 2026) [doc] · matches windows-arm, "arm64ec" https://github.com/utkarshdalal/GameNative/pull/2590
  - *Why it matters:* Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **GameNative proton-wine** released **proton-11.0-3-20261208** “Proton Wine 11.0-3 (proton-11.0-3-20261208)” (8 Dec 2026) · newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261208
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (4 lines added, 4 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 8, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,112 of 4,597 sessions ( 68% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 87 of 176 devices with enough data (49%); it is Unreliable on 84 and Broken on 5. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,043 of 1,251 games with enough data (83%) are rated Great or Works; 159 are Unreliable and 49 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 7, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,098 of 4,583 sessions ( 68% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 86 of 175 devices with enough data (49%); it is Unreliable on 84 and Broken on 5. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,047 of 1,252 games with enough data (84%) are rated Great or Works; 156 are Unreliable and 49 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,251 games tested** changed (46 lines added, 46 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,043 of 1,251 games with enough data (83%) are rated Great or Works; 159 are Unreliable and 49 are Broken.
  - added: Based on 50,029 play sessions in the 180 days up to December 8, 2026, of which 40,668 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 208 in total.
  - added: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 145 of 265 sessions playable ( 55% )
  - added: - Grim Dawn ! Unreliable · 123 of 191 sessions playable ( 64% )
  - added: - Astral Party ! Unreliable · 82 of 164 sessions playable ( 50% )
  - added: - Project Zomboid ! Unreliable · 53 of 125 sessions playable ( 42% )
  - added: - BALL x PIT ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,047 of 1,252 games with enough data (84%) are rated Great or Works; 156 are Unreliable and 49 are Broken.
  - removed: Based on 49,710 play sessions in the 180 days up to December 7, 2026, of which 40,408 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 205 in total.
  - removed: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 135 of 252 sessions playable ( 54% )
  - removed: - Grim Dawn ! Unreliable · 121 of 189 sessions playable ( 64% )
  - removed: - Astral Party ! Unreliable · 81 of 162 sessions playable ( 50% )
  - removed: - Project Zomboid ! Unreliable · 47 of 114 sessions playable ( 41% )
  - removed: - BALL x PIT ✔ Great
  - … and 76 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 167 devices** changed (25 lines added, 26 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 56 of 167 devices with enough data (34%); it is Unreliable on 105 and Broken on 6.
  - added: Based on 7,895 play sessions in the 180 days up to December 8, 2026, of which 4,153 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: ## Grand Theft Auto V Enhanced by device (167)
  - added: \| AYN Odin3 · Adreno 830 \| Unreliable \| 425 \| 59% \| 57 \|
  - added: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 229 \| 47% \| 49 \|
  - added: \| POCO X7 Pro · Mali-G720 \| Unreliable \| 210 \| 46% \| 45 \|
  - added: \| Samsung Galaxy S25 Ultra · Adreno 830 \| Unreliable \| 204 \| 58% \| 58 \|
  - added: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 144 \| 57% \| 57 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 56 of 168 devices with enough data (33%); it is Unreliable on 106 and Broken on 6.
  - removed: Based on 7,885 play sessions in the 180 days up to December 7, 2026, of which 4,142 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: ## Grand Theft Auto V Enhanced by device (168)
  - removed: \| AYN Odin3 · Adreno 830 \| Unreliable \| 426 \| 59% \| 57 \|
  - removed: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 231 \| 47% \| 49 \|
  - removed: \| POCO X7 Pro · Mali-G720 \| Unreliable \| 211 \| 45% \| 45 \|
  - removed: \| Samsung Galaxy S25 Ultra · Adreno 830 \| Unreliable \| 202 \| 58% \| 58 \|
  - removed: \| Xiaomi 25102PCBEG · Adreno 840 \| Unreliable \| 138 \| 55% \| 57 \|
  - … and 35 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #767 “Reclaim unstarted guest threads and validate scheduler back-off” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/767
- **Banana Native** merged #768 “Prepare: recover interrupted and multi-pass rewrites” (1 Dec 2026) [doc] · matches "thermal", "heat" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/768
- **Banana Native** merged #769 “Shaders: port engine readers, Vulkan support, and Prepare cache checks” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/769
- **Banana Native** merged #770 “Prepare: refresh cooldown controls and detect failed rewrite workers” (1 Dec 2026) [doc] · matches "thermal" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/770
- **Banana Native** merged #771 “Runtime: complete the Peanuts font, legacy SDK, allocator, and pool ports” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/771
- **Banana Native** merged #773 “Prepare: reuse shader scans across updates and parallelize Windows x18 scans” (1 Dec 2026) [doc] · matches "thermal" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/773
- **Banana Native** merged #774 “Reject cross-mount renames and clean save-sync fixtures without a shell” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/774
- **Banana Native** merged #775 “Preserve Unreal allocator constructor stores after installing the host allocator” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/775
- **Banana Native** merged #778 “Super Mario Galaxy 1 and 2 on Android: the 1.2.0 updates' builds, bring-up status” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/778
- **Banana Native** merged #779 “Check Android shader translator sources inside tools.zip” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/779
- **Banana Native** merged #780 “Decode compressed shader archives during Android Prepare” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/780
- **Banana Native** merged #880 “Bind Android acquire fences to the presents they track” (8 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/880
- **GameNative** merged #2496 “Steam: never treat the install root as a game folder” (24 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2496
- **GameNative** merged #2492 “HTML5: Wendy Quest no longer hangs on the load screen” (25 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2492
- **GameNative** merged #2494 “HTML5: tilemap seams on Mali, more Get AI help diagnostics” (25 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2494
- **GameNative** merged #2500 “Optimize: a declined fps hold moves on to the next step” (25 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2500
- **GameNative** merged #2504 “Optimize: a session too short to judge gives no verdict” (25 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2504
- **GameNative** merged #2588 “Epic: ask to accept pending terms at sign-in and before launch” (8 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2588
- **GameNative** merged #2591 “x64 guest runtime 20261208” (8 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2591
- **GameNative proton-wine** merged #164 “android: reserve the part of a fixed reservation that fits below the host address limit” (8 Dec 2026) [doc] · matches "arm64ec" https://github.com/GameNative/proton-wine/pull/164

### Quoted code that changed

- **Banana Native** `android` (android) changed: “Merge pull request 'Frame generation: keep the display at the generated rate, and present times on …” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/13-banana-native/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android
- **Banana Native** `android/README.md` (android) changed: “Merge pull request 'Keep player values out of the launcher's \[adv\], env, build and arg log lines' …” (7 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/verification/cross-android17-platform.verify.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/README.md
- **Banana Native** `android/TESTING.md` (android) changed: “Test runs: the stall watchdog counts no stall while a library applet waits for the player” (5 Dec 2026) [doc]. Quoted in research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/TESTING.md
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/GameActivity.java` (android) changed: “Merge pull request 'Frame generation: keep the display at the generated rate, and present times on …” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/GameActivity.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/Prefs.java` (android) changed: “vk\_android: Keep GPU clock up is the floor only on host-DCVS KGSL” (5 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/Prefs.java
- **Banana Native** `android/app/src/main/java/dev/nxnative/android/Readiness.java` (android) changed: “launcher: keep player values out of the \[adv\], env, build and arg log lines” (6 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/app/src/main/java/dev/nxnative/android/Readiness.java
- **Banana Native** `dm/games/0400486024DEC000` (android) changed: “Merge pull request 'Rewrite half-subgroup shuffles of a constant lane as broadcasts on Turnip' …” (7 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000
- **Banana Native** `dm/games/0400486024DEC000/README.md` (android) changed: “Merge pull request 'Rewrite half-subgroup shuffles of a constant lane as broadcasts on Turnip' …” (7 Dec 2026) [doc]. Quoted in research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-framegen-upscaling.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md
- **Banana Native** `dm/games/README.md` (android) changed: “hle\_fpslock: a mode pair row needs both setters' gates” (7 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/README.md
- **Banana Native** `dm/gfx/vk_android/vka_memu.c` (android) changed: “Rewrite half-subgroup shuffles of a constant lane as broadcasts on Turnip” (6 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_memu.c
- **Banana Native** `dm/gfx/vk_android/vka_present.c` (android) changed: “Merge pull request 'Frame generation: keep the display at the generated rate, and present times on …” (8 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_present.c
- **Banana Native** `dm/gfx/vk_android/vka_tex.c` (android) changed: “Find a texture cache prune's texture IDs in one registry pass” (6 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_tex.c
- **Banana Native** `dm/gfx/vk_android/vka_worker.c` (android) changed: “Bind Android acquire fences to the presents they track” (8 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_worker.c
- **Banana Native** `docs/advanced_settings.tsv` (android) changed: “Merge pull request 'Frame generation: keep the display at the generated rate, and present times on …” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv
- **Banana Native** `docs/agents/symptoms.md` (android) changed: “Merge pull request 'Frame generation: keep the display at the generated rate, and present times on …” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md
- **Banana Native** `docs/env_switches.tsv` (android) changed: “Merge pull request 'Frame generation: keep the display at the generated rate, and present times on …” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv
- **Banana Native** `docs/reference/frame-rate.md` (android) changed: “Merge pull request 'Frame generation: keep the display at the generated rate, and present times on …” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-pacing-measurement.md, research/fps/notes/verification/cross-framegen-upscaling.verify.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/frame-rate.md
- **Banana Native** `docs/reference/memory.md` (android) changed: “Find a texture cache prune's texture IDs in one registry pass” (6 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/verification/cross-memory-stability.verify.md, research/memory-maps/facts.json, research/memory-maps/sources.md, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md
- **Banana Native** `docs/reference/rendering.md` (android) changed: “Merge pull request 'Keep player values out of the launcher's \[adv\], env, build and arg log lines' …” (7 Dec 2026) [doc]. Quoted in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/08-claims-ledger.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md
- **Banana Native** `docs/reference/services.md` (android) changed: “Test runs: the stall watchdog counts no stall while a library applet waits for the player” (5 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/services.md
- **Banana Native** `docs/reference/shaders.md` (android) changed: “Rewrite half-subgroup shuffles of a constant lane as broadcasts on Turnip” (6 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/01-symptoms-causes-fixes.md, research/objects/03-settings-profile.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md
- **GameNative** `app/build.gradle.kts` (master) changed: “bumped version code again for google play (#2582)” (7 Dec 2026) [doc]. Quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/build.gradle.kts
- **GameNative** `app/src/main/java/app/gamenative/PrefManager.kt` (master) changed: “Fix four main-thread stalls reported as ANRs (#2578)” (6 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/04-gta-v-in-gamenative.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/PrefManager.kt
- **GameNative** `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` (master) changed: “Redistributables: give VC++ 2005/2008 OpenMP and MFC their side-by-side assembly (#2579)” (6 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/cross-pacing-measurement.verify.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt
- **GameNative** `app/src/main/java/app/gamenative/utils/ContainerUtils.kt` (master) changed: “Proton 11.0-3 rebuild 2 in the manifest and the default for new containers (#2590)” (8 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/08-claims-ledger.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/gtav-translation-stack.md, research/fps/notes/verification/gtav-gamenative-state.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt
- **GameNative** `app/src/main/res/values/strings.xml` (master) changed: “Epic: ask to accept pending terms at sign-in and before launch (#2588)” (8 Dec 2026) [doc]. Quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/adreno-830/notes/custom-drivers.md, research/fps/04-gta-v-in-gamenative.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gtav-gamenative-state.verify.md. https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml
- **GameNative** `manifest.json` (master) changed: “Proton 11.0-3 rebuild 2 in the manifest and the default for new containers (#2590)” (8 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/gtav-gamenative-state.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md, research/upstream-dxvk/sources.md. https://github.com/utkarshdalal/GameNative/blob/master/manifest.json

### Issues and pull requests that match our questions

- **Banana Native** #878 “Donkey Kong Bananza on Adreno 830: 42 -\> 58 fps with two runtime switches and a decor-distance overlay” (open, 8 Dec 2026) [report] · matches adreno-830, "Adreno 830", "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/878
- **Banana Native** #879 “GPU breadcrumbs: cover the present's command buffers” (open, 8 Dec 2026) [report] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/879

### Commits that match our words

- **Banana Native** commit ec7612a9f0f3 “Frame generation: keep the part of a refresh between present times” (8 Dec 2026) [doc] · matches "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/ec7612a9f0f36a24590adddcdd6966c464ff65cb
- **Banana Native** commit 2c4edc88af98 “Frame generation: check the display mode again when the rate changes” (8 Dec 2026) [doc] · matches "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/2c4edc88af98d0ec0da547148cc8820be38d6feb
- **Banana Native** commit 64159838d676 “Merge pull request 'Frame generation: keep the display at the generated rate, and present times on the refresh grid' …” (8 Dec 2026) [doc] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/64159838d676097e3f5b982d75edf06f3013ce79

### News

- Phoronix: “DXVK 3.2.1 Released To Workaround NVIDIA Driver Issue On Blackwell” (8 Dec 2026) [lead] · translation https://www.phoronix.com/news/DXVK-3.2.1
- GamingOnLinux: “DXVK 3.2.1 brings improvements for Dawn of War 4, DayZ, Warhammer 40k: Darktide and more” (8 Dec 2026) [lead] · translation https://www.gamingonlinux.com/2026/12/dxvk-3-2-1-brings-improvements-for-dawn-of-war-4-dayz-warhammer-40k-darktide-and-more/

## 7 December 2026

### Needs a look

- **Banana Native** #845 “Docs: Ocarina of Time follow-up to #701: Turnip R3 against Banners-AIO, driver lines name the AYN …”: open → **merged** (7 Dec 2026) [doc]. Cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/845
- **Banana Native** #846 “vk\_android: Keep GPU clock up is the floor only on host-DCVS KGSL”: open → **merged** (7 Dec 2026) [doc]. Cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/846
  - *Why it matters:* Rule heat: Heat is the limit (report 12, FPS 02). GameNative patch 0001's heat step sits at headroom 0.80 until the phone's thresholds are read (STATE open item 1).
- **Banana Native** merged #785 “Prepare All-Stars subprograms and capture guest Vulkan shaders on Android” (1 Dec 2026) [doc] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/785
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **Banana Native** merged #867 “Show the Shaders dialog's choices” (7 Dec 2026) [doc] · matches qualcomm-driver https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/867
  - *Why it matters:* Rule qualcomm-driver: The phone has Qualcomm driver 512.800.39 (0x80320027). A driver change is a separate A/B arm.
- **GameNative** released **v1.4.2** (7 Dec 2026) · newer than the research knows (v1.4.1, 25 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2
  - *Why it matters:* The kit's four GameNative patches apply to master c1dc119: rebase them and rebuild GameNative F7. Read the notes for the FPS limiter, the adaptive cap, power control, the Samsung SDK and anything about Activation Required (STATE open item 3, open item 4). Rule frame-generation: Frame generation adds displayed frames, not rendered ones: keep it off while proving a floor (FPS 05).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (6 lines added, 6 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7 : 167 of 244 play sessions ( 68% ) were playable , with a median of 32 FPS .
  - added: From sessions in the 180 days up to December 7, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 3,098 of 4,583 sessions ( 68% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 86 of 175 devices with enough data (49%); it is Unreliable on 84 and Broken on 5. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,047 of 1,252 games with enough data (84%) are rated Great or Works; 156 are Unreliable and 49 are Broken. All games on the Samsung Galaxy Z Fold7
  - added: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7: 167 of 244 sessions (68%) were playable, with a median of 32 FPS. A verdict can be worse than the …
  - removed: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7 : 154 of 230 play sessions ( 67% ) were playable , with a median of 32 FPS .
  - removed: From sessions in the 180 days up to December 6, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 2,989 of 4,449 sessions ( 67% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 82 of 172 devices with enough data (48%); it is Unreliable on 85 and Broken on 5. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,047 of 1,254 games with enough data (83%) are rated Great or Works; 157 are Unreliable and 50 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: With GameNative, Grand Theft Auto V Legacy is rated Unreliable on the Samsung Galaxy Z Fold7: 154 of 230 sessions (67%) were playable, with a median of 32 FPS. A verdict can be worse than the …
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,252 games tested** changed (45 lines added, 45 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,047 of 1,252 games with enough data (84%) are rated Great or Works; 156 are Unreliable and 49 are Broken.
  - added: Based on 49,710 play sessions in the 180 days up to December 7, 2026, of which 40,408 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 205 in total.
  - added: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 135 of 252 sessions playable ( 54% )
  - added: - Grand Theft Auto V Legacy ! Unreliable · 167 of 244 sessions playable ( 68% )
  - added: - Grim Dawn ! Unreliable · 121 of 189 sessions playable ( 64% )
  - added: - Fallout: New Vegas ✔ Great
  - added: - Slay the Spire ✓ Works
  - removed: On the Samsung Galaxy Z Fold7, 1,047 of 1,254 games with enough data (83%) are rated Great or Works; 157 are Unreliable and 50 are Broken.
  - removed: Based on 49,567 play sessions in the 180 days up to December 6, 2026, of which 40,267 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: The 20 most-played games rated Unreliable or Broken on the Samsung Galaxy Z Fold7 , out of 207 in total.
  - removed: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 131 of 247 sessions playable ( 53% )
  - removed: - Grand Theft Auto V Legacy ! Unreliable · 154 of 230 sessions playable ( 67% )
  - removed: - Grim Dawn ! Unreliable · 122 of 190 sessions playable ( 64% )
  - removed: - Fallout: New Vegas ✔ Great
  - removed: - Slay the Spire ✓ Works
  - … and 74 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (30 lines added, 30 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 56 of 168 devices with enough data (33%); it is Unreliable on 106 and Broken on 6.
  - added: Based on 7,885 play sessions in the 180 days up to December 7, 2026, of which 4,142 (53%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,031 \| 55% \| 51 \|
  - added: \| AYN Odin3 · Adreno 830 \| Unreliable \| 426 \| 59% \| 57 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 381 \| 68% \| 38 \|
  - added: \| Retroid Pocket 6 · Adreno 740 \| Unreliable \| 340 \| 54% \| 42 \|
  - added: \| AYN Odin2 Portal · Adreno 740 \| Unreliable \| 170 \| 49% \| 53 \|
  - added: \| Retroid Pocket Nova · Adreno 740 \| Unreliable \| 139 \| 53% \| 61 \|
  - removed: It depends on the device. Grand Theft Auto V Enhanced is rated Great or Works on 56 of 168 devices with enough data (33%); it is Unreliable on 105 and Broken on 7.
  - removed: Based on 7,810 play sessions in the 180 days up to December 6, 2026, of which 4,093 (52%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,032 \| 55% \| 51 \|
  - removed: \| AYN Odin3 · Adreno 830 \| Unreliable \| 424 \| 59% \| 56 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 353 \| 69% \| 37 \|
  - removed: \| Retroid Pocket 6 · Adreno 740 \| Unreliable \| 330 \| 53% \| 42 \|
  - removed: \| AYN Odin2 Portal · Adreno 740 \| Unreliable \| 172 \| 48% \| 53 \|
  - removed: \| Retroid Pocket Nova · Adreno 740 \| Unreliable \| 133 \| 51% \| 66 \|
  - … and 44 more lines
  - *Why it matters:* Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### Merged lately

- **Banana Native** merged #781 “Decode Scimitar v27 LZO1X in Android Prepare” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/781
- **Banana Native** merged #782 “Reuse completed Android shader scans during fallback” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/782
- **Banana Native** merged #783 “Use the measured Android shader translation defaults” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/783
- **Banana Native** merged #786 “Generate provisional Android profiles from a dump” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/786
- **Banana Native** merged #826 “hle\_fpslock: VMODE\_I32, a frame interval with a 60 fps mode byte” (7 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/826
- **Banana Native** merged #844 “Test runs: the stall watchdog counts no stall while a library applet (the controller join screen) waits for the player” (7 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/844
- **Banana Native** merged #847 “NVN submit: copy runs of records whole and expand compact records in place” (7 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/847
- **Banana Native** merged #852 “Find a texture cache prune's texture IDs in one registry pass” (7 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/852
- **Banana Native** merged #862 “nxlaunch: read all start arguments first and refuse a missing or unreadable one” (7 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/862
- **Banana Native** merged #863 “Keep player values out of the launcher's \[adv\], env, build and arg log lines” (7 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/863
- **GameNative** merged #2505 “Bump version to 1.4.1” (25 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2505
- **GameNative** merged #2507 “Point README download links at v1.4.1” (25 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2507
- **GameNative** merged #2510 “Optimize: Potato is done when Performance is done” (26 Nov 2026) [doc] · matches "FPS limiter" https://github.com/utkarshdalal/GameNative/pull/2510
- **GameNative** merged #2512 “HTML5: Electron apps whose main serves the page over https” (26 Nov 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2512
- **GameNative** merged #2371 “download: survive a mainland-China network (CDN fallback, pre-flight probe, host cooldown)” (7 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2371
- **GameNative** merged #2582 “bumped version code again for google play” (7 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2582
- **GameNative** merged #2583 “Point README download links at v1.4.2” (7 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2583
- **GameNative** merged #2584 “XR builds check for updates and get the XR APK” (7 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2584

### Issues and pull requests that match our questions

- **Banana Native** #523 “vk\_android: look ahead across RenderControl conditions in mesh compute emulation” (open, 6 Dec 2026) [report] · matches "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/523
- **Banana Native** #864 “Log changed Game settings as \[adv\] lines” (open, 7 Dec 2026) [report] · matches "RAM saver" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/864
- **Banana Native** #869 “Write back a profile's GPU-drawn thumbnail target” (open, 7 Dec 2026) [report] · matches qualcomm-driver, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/869
- **Banana Native** #870 “Keep large memory pools placed by parts on low-RAM devices (Xenoblade Chronicles 3 - NS2)” (open, 7 Dec 2026) [report] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/870
- **Banana Native** #872 “Flip a forward-Z game's depth before the FSR 3.1 passes” (open, 7 Dec 2026) [report] · matches qualcomm-driver, frame-generation https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/872
- **Banana Native** #875 “Frame generation: keep the display at the generated rate, and present times on the refresh grid” (open, 7 Dec 2026) [report] · matches "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/875
- **Banana Native** #877 “vk\_android: NDSR stand-ins take an RGBA8 output and the network's rectangles” (open, 7 Dec 2026) [report] · matches adreno-830, "Adreno 830" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/877

### Commits that match our words

- **Banana Native** commit 2380edc70105 “Merge pull request 'vk\_android: Keep GPU clock up is the floor only on host-DCVS KGSL' (#846) from …” (7 Dec 2026) [doc] · matches "GPU clock" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/commit/2380edc7010525cbabc52a4418def2d8dd95e92d

### News

- GamingOnLinux: “GE-Proton 11-17 brings plenty more Wayland fixes” (7 Dec 2026) [lead] · translation https://www.gamingonlinux.com/2026/12/ge-proton-11-17-brings-plenty-more-wayland-fixes/

## 6 December 2026

### Needs a look

- **metalsharp/MetalSharp-Wine** released **v13.0** “MetalSharp Wine 13.0” (6 Dec 2026) [doc] https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v13.0
  - *Why it matters:* Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md.
- **The412Banner/Nightlies** released **vkd3d-proton-3.2** “VKD3D-Proton 3.2 Stable — all flavors” (4 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/vkd3d-proton-3.2
  - *Why it matters:* Rule d3d12-arm: GTA V Enhanced runs through vkd3d-proton on ARM64EC (kit/wine/ENHANCED.md). Rule windows-arm: F7 Wine is GameNative's Proton 11.0-2 arm64ec plus kit/wine patches; an upstream change may make a patch unnecessary (STATE open item 6).
- **Will Grand Theft Auto V Legacy run on the Samsung Galaxy Z Fold7? Rated Unreliable with GameNative** changed (4 lines added, 4 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/
  - added: From sessions in the 180 days up to December 6, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - added: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 2,989 of 4,449 sessions ( 67% ) were playable.
  - added: - Grand Theft Auto V Legacy is rated Great or Works on 82 of 172 devices with enough data (48%); it is Unreliable on 85 and Broken on 5. Grand Theft Auto V Legacy on every device
  - added: - On the Samsung Galaxy Z Fold7, 1,047 of 1,254 games with enough data (83%) are rated Great or Works; 157 are Unreliable and 50 are Broken. All games on the Samsung Galaxy Z Fold7
  - removed: From sessions in the 180 days up to December 5, 2026 . A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. That is a low bar: playable does not mean smooth. …
  - removed: - Across all devices with the same GPU (Adreno 830), Grand Theft Auto V Legacy is rated Works : 2,933 of 4,360 sessions ( 67% ) were playable.
  - removed: - Grand Theft Auto V Legacy is rated Great or Works on 83 of 170 devices with enough data (49%); it is Unreliable on 82 and Broken on 5. Grand Theft Auto V Legacy on every device
  - removed: - On the Samsung Galaxy Z Fold7, 1,055 of 1,262 games with enough data (84%) are rated Great or Works; 157 are Unreliable and 50 are Broken. All games on the Samsung Galaxy Z Fold7
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Someone reported GTA V Legacy on the owner's exact phone. Telemetry medians are not gameplay rates (FPS 04).
- **Will GameNative run on the Samsung Galaxy Z Fold7? 1,254 games tested** changed (51 lines added, 51 removed) [report] https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/
  - added: On the Samsung Galaxy Z Fold7, 1,047 of 1,254 games with enough data (83%) are rated Great or Works; 157 are Unreliable and 50 are Broken.
  - added: Based on 49,567 play sessions in the 180 days up to December 6, 2026, of which 40,267 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 131 of 247 sessions playable ( 53% )
  - added: - Grim Dawn ! Unreliable · 122 of 190 sessions playable ( 64% )
  - added: - The Settlers® 2: Gold Edition ! Unreliable · 35 of 68 sessions playable ( 51% )
  - added: The same 40 games appear on every page, so you can compare devices. On the Samsung Galaxy Z Fold7 : 39 Great or Works, 1 Unreliable or Broken, 0 without enough data.
  - added: - Hollow Knight: Silksong ✔ Great
  - added: - Fallout 4 ✔ Great
  - removed: On the Samsung Galaxy Z Fold7, 1,055 of 1,262 games with enough data (84%) are rated Great or Works; 157 are Unreliable and 50 are Broken.
  - removed: Based on 49,351 play sessions in the 180 days up to December 5, 2026, of which 40,124 (81%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: - Grand Theft Auto IV: The Complete Edition ! Unreliable · 132 of 248 sessions playable ( 53% )
  - removed: - Grim Dawn ! Unreliable · 123 of 192 sessions playable ( 64% )
  - removed: - Slay the Spire ! Unreliable · 71 of 145 sessions playable ( 49% )
  - removed: The same 40 games appear on every page, so you can compare devices. On the Samsung Galaxy Z Fold7 : 38 Great or Works, 2 Unreliable or Broken, 0 without enough data.
  - removed: - Hollow Knight: Silksong ✔ Great
  - removed: - Slay the Spire ! Unreliable
  - … and 86 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs).
- **Will Grand Theft Auto V Enhanced run on my phone with GameNative? Results on 168 devices** changed (25 lines added, 25 removed) [report] https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
  - added: Based on 7,810 play sessions in the 180 days up to December 6, 2026, of which 4,093 (52%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - added: \| AYN Thor · Adreno 740 \| Unreliable \| 1,032 \| 55% \| 51 \|
  - added: \| Samsung SM-S948B · Adreno 840 \| Works \| 353 \| 69% \| 37 \|
  - added: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 231 \| 47% \| 49 \|
  - added: \| Xiaomi 26077PC53G · Adreno 840 \| Unreliable \| 136 \| 57% \| 30 \|
  - added: \| Retroid Pocket Nova · Adreno 740 \| Unreliable \| 133 \| 51% \| 66 \|
  - added: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 120 \| 60% \| 59 \|
  - added: \| Retroid Pocket 5 · Adreno 650 \| Unreliable \| 63 \| 51% \| 62 \|
  - removed: Based on 7,728 play sessions in the 180 days up to December 5, 2026, of which 4,041 (52%) were playable. A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better. …
  - removed: \| AYN Thor · Adreno 740 \| Unreliable \| 1,022 \| 55% \| 49 \|
  - removed: \| Samsung SM-S948B · Adreno 840 \| Works \| 354 \| 69% \| 37 \|
  - removed: \| Samsung Galaxy S24 Ultra · Adreno 750 \| Unreliable \| 229 \| 48% \| 49 \|
  - removed: \| Xiaomi 26077PC53G · Adreno 840 \| Unreliable \| 132 \| 55% \| 30 \|
  - removed: \| Retroid Pocket Nova · Adreno 740 \| Unreliable \| 131 \| 51% \| 66 \|
  - removed: \| Samsung Galaxy Z Fold7 · Adreno 830 \| Works \| 83 \| 63% \| 59 \|
  - removed: \| Retroid Pocket 5 · Adreno 650 \| Unreliable \| 57 \| 47% \| 63 \|
  - … and 34 more lines
  - *Why it matters:* Rule the-phone: About the owner's phone itself. Check it against STATE's phone facts (from its own logs). Rule adreno-830: Same chip and GPU as the Fold 7: a measurement here is [8E] at best, never [F7]. Rule gtav-enhanced: Enhanced is next (STATE open item 3): the DirectX 12 probe passed on Wine 7014; download and first start follow kit/wine/ENHANCED.md. Nobody had shown Enhanced reaching gameplay in GameNative (FPS 04): a working report changes STATE open item 3.

### New releases and tags

- **MagicBeanDev/Longshot** released **nightly-1179-bb5a5682** (pre-release) “Longshot nightly-1179-bb5a5682” (5 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1179-bb5a5682
- **MagicBeanDev/Longshot** released **nightly-1217-74cb12ba** (pre-release) “Longshot nightly-1217-74cb12ba” (6 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1217-74cb12ba
- **MagicBeanDev/Longshot** released **nightly-1219-4891753a** (pre-release) “Longshot nightly-1219-4891753a” (6 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1219-4891753a
- **MagicBeanDev/Longshot** released **nightly-1226-6c06d981** (pre-release) “Longshot nightly-1226-6c06d981” (6 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1226-6c06d981
- **MagicBeanDev/Longshot** released **v4.0.0** “Longshot v4.0.0” (6 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/v4.0.0
- **MagicBeanDev/Longshot** released **nightly-1227-568c1307** (pre-release) “Longshot nightly-1227-568c1307” (6 Dec 2026) [doc] https://git.magicbean.dev/MagicBeanDev/Longshot/releases/tag/nightly-1227-568c1307
- **athei/mach9** released **v0.6.0** (5 Dec 2026) [doc] https://github.com/athei/mach9/releases/tag/v0.6.0
- **bottlesdevs/Bottles** released **67.8** (5 Dec 2026) [doc] https://github.com/bottlesdevs/Bottles/releases/tag/67.8
- **bottlesdevs/Bottles** released **67.9** (5 Dec 2026) [doc] https://github.com/bottlesdevs/Bottles/releases/tag/67.9
- **bottlesdevs/Bottles** released **67.10** (5 Dec 2026) [doc] https://github.com/bottlesdevs/Bottles/releases/tag/67.10
- **bottlesdevs/Bottles** released **67.11** (6 Dec 2026) [doc] https://github.com/bottlesdevs/Bottles/releases/tag/67.11
- **bryanthaboi/gen1recomp** released **v0.4.9** “0.4.9” (4 Dec 2026) [doc] https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.9
- **Dreamucxe/GameCore** released **v5.17.0** “GameCore 5.17.0 — scheduled backups and a stats tile” (5 Dec 2026) [doc] https://github.com/Dreamucxe/GameCore/releases/tag/v5.17.0
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Proton-11-14.3** (pre-release) “DroidDeck-Proton 11-14.3” (5 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Proton-11-14.3
- **Droid-Deck/DroidDeck-Proton** released **DroidDeck-Proton-11-14.4** “DroidDeck-Proton 11-14.4” (5 Dec 2026) [doc] https://github.com/Droid-Deck/DroidDeck-Proton/releases/tag/DroidDeck-Proton-11-14.4
- **edde746/plezy** released **3.0.0-beta.5** (pre-release) “Plezy 3.0.0 beta 5” (5 Dec 2026) [doc] https://github.com/edde746/plezy/releases/tag/3.0.0-beta.5
- **frankea/Whisky** released **v4.8.11** “Wine Libraries v4.8.11 (GPTK, Wine 11.19)” (5 Dec 2026) [doc] https://github.com/frankea/Whisky/releases/tag/v4.8.11
- **frankea/Whisky** released **app-v3.10.5** “Whisky 3.10.5” (5 Dec 2026) [doc] https://github.com/frankea/Whisky/releases/tag/app-v3.10.5
- **ggml-org/llama.cpp** released **b13017** (pre-release) (5 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13017
- **ggml-org/llama.cpp** released **b13018** (pre-release) (5 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13018
- **ggml-org/llama.cpp** released **b13019** (pre-release) (5 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- **ggml-org/llama.cpp** released **b13023** (pre-release) (5 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13023
- **ggml-org/llama.cpp** released **b13024** (pre-release) (6 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13024
- **ggml-org/llama.cpp** released **b13026** (pre-release) (6 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13026
- **ggml-org/llama.cpp** released **b13028** (pre-release) (6 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13028
- **ggml-org/llama.cpp** released **b13029** (pre-release) (6 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13029
- **ggml-org/llama.cpp** released **b13030** (pre-release) (6 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13030
- **ggml-org/llama.cpp** released **b13032** (pre-release) (6 Dec 2026) [doc] https://github.com/ggml-org/llama.cpp/releases/tag/b13032
- **google-ai-edge/LiteRT** released **litert-quantizer-v0.12.0** “LiteRT Quantizer 0.12.0” (4 Dec 2026) [doc] https://github.com/google-ai-edge/LiteRT/releases/tag/litert-quantizer-v0.12.0
- **GrapheneOS/platform_build_release** tagged **2026120400** (no date) [doc] https://github.com/GrapheneOS/platform_build_release/releases/tag/2026120400
- **GrapheneOS/platform_frameworks_native** tagged **2026120400** (no date) [doc] https://github.com/GrapheneOS/platform_frameworks_native/releases/tag/2026120400
- **jhaizhou-ops/S2Arm** released **v0.7.0** (5 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.7.0
- **jhaizhou-ops/S2Arm** released **v0.7.1** (5 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.7.1
- **jhaizhou-ops/S2Arm** released **v0.7.2** (6 Dec 2026) [doc] https://github.com/jhaizhou-ops/S2Arm/releases/tag/v0.7.2
- **lfdevs/mesa-for-android-container** released **turnip-27.0.0-devel-20261129-r1** (5 Dec 2026) [doc] https://github.com/lfdevs/mesa-for-android-container/releases/tag/turnip-27.0.0-devel-20261129-r1
- **lfdevs/mesa-for-android-container** released **mesa-27.0.0-devel-20261129-r1** “27.0.0-devel-20261129-r1” (5 Dec 2026) [doc] https://github.com/lfdevs/mesa-for-android-container/releases/tag/mesa-27.0.0-devel-20261129-r1
- **lfdevs/mesa-for-android-container** released **panvk-27.0.0-devel-20261025-r1** (pre-release) (5 Dec 2026) [doc] https://github.com/lfdevs/mesa-for-android-container/releases/tag/panvk-27.0.0-devel-20261025-r1
- **metalsharp/MetalSharp-Wine** released **v12.0** “MetalSharp Wine 12.0” (4 Dec 2026) [doc] https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v12.0
- **PetarKirov/sparkles** released **nightly-20261205-125805f26** (pre-release) “Nightly 2026-12-05 (125805f26)” (5 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261205-125805f26
- **PetarKirov/sparkles** released **nightly-20261205-130921e58** (pre-release) “Nightly 2026-12-05 (130921e58)” (5 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261205-130921e58
- **PetarKirov/sparkles** released **nightly-20261205-cda383d05** (pre-release) “Nightly 2026-12-05 (cda383d05)” (5 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261205-cda383d05
- **PetarKirov/sparkles** released **nightly-20261205-6960fb251** (pre-release) “Nightly 2026-12-05 (6960fb251)” (5 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261205-6960fb251
- **PetarKirov/sparkles** released **nightly-20261206-1d714dec2** (pre-release) “Nightly 2026-12-06 (1d714dec2)” (6 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261206-1d714dec2
- **PetarKirov/sparkles** released **nightly-20261206-5827819f7** (pre-release) “Nightly 2026-12-06 (5827819f7)” (6 Dec 2026) [doc] https://github.com/PetarKirov/sparkles/releases/tag/nightly-20261206-5827819f7
- **phforner0/Xendroid-Plus** released **XenDroid-v202-55120644** “Xendroid+ 0.5.0” (6 Dec 2026) [doc] https://github.com/phforner0/Xendroid-Plus/releases/tag/XenDroid-v202-55120644
- **PickleHik3/tlstore** released **2026.12.06** “tlstore 2026.12.06” (6 Dec 2026) [doc] https://github.com/PickleHik3/tlstore/releases/tag/2026.12.06
- **seedds/nxnative** released **gui-v1.0.202612061504** “nxnative macOS GUI 1.0.202612061504” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061504
- **seedds/nxnative** released **gui-v1.0.202612061527** “nxnative macOS GUI 1.0.202612061527” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061527
- **seedds/nxnative** released **gui-v1.0.202612061543** “nxnative macOS GUI 1.0.202612061543” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061543
- **seedds/nxnative** released **gui-v1.0.202612061556** “nxnative macOS GUI 1.0.202612061556” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061556
- **seedds/nxnative** released **gui-v1.0.202612061706** “nxnative macOS GUI 1.0.202612061706” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061706
- **seedds/nxnative** released **gui-v1.0.202612061727** “nxnative macOS GUI 1.0.202612061727” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061727
- **seedds/nxnative** released **gui-v1.0.202612061733** “nxnative macOS GUI 1.0.202612061733” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061733
- **seedds/nxnative** released **gui-v1.0.202612061740** “nxnative macOS GUI 1.0.202612061740” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061740
- **seedds/nxnative** released **gui-v1.0.202612061745** “nxnative macOS GUI 1.0.202612061745” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061745
- **seedds/nxnative** released **gui-v1.0.202612061804** “nxnative macOS GUI 1.0.202612061804” (6 Dec 2026) [doc] https://github.com/seedds/nxnative/releases/tag/gui-v1.0.202612061804
- **simdjson/simdjson** released **v5.4.1** “Version 5.4.1” (5 Dec 2026) [doc] https://github.com/simdjson/simdjson/releases/tag/v5.4.1
- **stenzek/duckstation** released **v0.1-12870** (26 Nov 2026) [doc] https://github.com/stenzek/duckstation/releases/tag/v0.1-12870
- **termux/termux-packages** released **bootstrap-2026.12.06-r1+apt.android-7** “Bootstrap archives for Termux application (apt.android-7)” (6 Dec 2026) [doc] https://github.com/termux/termux-packages/releases/tag/bootstrap-2026.12.06-r1%2Bapt.android-7
- **The412Banner/Nightlies** released **FEXCore-2612** “FEXCore 2612 (Stable)” (5 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/FEXCore-2612
- **The412Banner/Nightlies** released **nightly-20261205-173232** “Emulation Nightly Build - 2026-12-05 17:32:32 UTC” (5 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261205-173232
- **The412Banner/Nightlies** released **nightly-20261205-214540** “Emulation Nightly Build - 2026-12-05 21:45:40 UTC” (5 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261205-214540
- **The412Banner/Nightlies** released **nightly-20261206-025924** “Emulation Nightly Build - 2026-12-06 02:59:24 UTC” (6 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261206-025924
- **The412Banner/Nightlies** released **nightly-20261206-111853** “Emulation Nightly Build - 2026-12-06 11:18:53 UTC” (6 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261206-111853
- **The412Banner/Nightlies** released **nightly-20261206-173110** “Emulation Nightly Build - 2026-12-06 17:31:10 UTC” (6 Dec 2026) [doc] https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261206-173110
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-487389-20261204-pd6b5d3 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-487389-20261204-pd6b5d3-w66fd96-d06ecda-v16ff74
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-487450-20261204-pd6b5d3 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-487450-20261204-pd6b5d3-w66fd96-d06ecda-v16ff74
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-487531-20261204-pd6b5d3 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-487531-20261204-pd6b5d3-w66fd96-d06ecda-v16ff74
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-487819-20261205-pd6b5d3 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-487819-20261205-pd6b5d3-w66fd96-d2af99a-v16ff74
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-487944-20261205-pd6b5d3 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-487944-20261205-pd6b5d3-w66fd96-d2af99a-v16ff74
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-488128-20261206-pd6b5d3 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-488128-20261206-pd6b5d3-w66fd96-d2af99a-v16ff74
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-488150-20261206-pd6b5d3 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-488150-20261206-pd6b5d3-w66fd96-d2af99a-v16ff74
- **ValveSoftware/dxvk** tagged **experimental-dxvk-bleeding-edge-11.0-488228-20261206-pd6b5d3 …** (no date) [doc] https://github.com/ValveSoftware/dxvk/releases/tag/experimental-dxvk-bleeding-edge-11.0-488228-20261206-pd6b5d3-w66fd96-d2af99a-v16ff74
- **WinterSnowfall/d7vk** released **v2.5** “Version 2.5” (5 Dec 2026) [doc] https://github.com/WinterSnowfall/d7vk/releases/tag/v2.5

### Merged lately

- **Banana Native** merged #787 “Bundle Duskbloods local online settings and regulation data on Android” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/787
- **Banana Native** merged #789 “Add qualified games to the Android experimental roster” (1 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/789
- **Banana Native** merged #570 “Game profiles: fg\_\* rows for frame generation, and the engine choice” (2 Dec 2026) [doc] · matches "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/570
- **Banana Native** merged #651 “DRAGON BALL FighterZ (0100A250097F0000): playable on Android, at any picture shape” (2 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/651
- **Banana Native** merged #671 “Fire Emblem Fortune's Weave: 21:9 and wider, World Map roads at every shape (builds on #587)” (2 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/671
- **Banana Native** merged #788 “Port the Metroid Prime 4 profile to Android” (2 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/788
- **Banana Native** merged #796 “Fix Mario Kart 8 Deluxe flicker and missing Arceus characters on Android” (2 Dec 2026) [doc] · matches "flicker" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/796
- **Banana Native** merged #797 “Fix NVN command-memory exhaustion in Pokémon Legends: Arceus” (2 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/797
- **Banana Native** merged #798 “Clean up partial RomFS files when packing fails” (2 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/798
- **Banana Native** merged #799 “Keep the game frame fence on generated Vulkan presents” (2 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/799
- **Banana Native** merged #800 “Follow display rotation for phone motion while playing” (2 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/800
- **Banana Native** merged #801 “Preserve the NVN window origin through Android presentation” (2 Dec 2026) [doc] https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/801
- **GameNative** merged #2574 “EA: old-format titles install and launch” (6 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2574
- **GameNative** merged #2575 “Optimize: say what each plan includes, how long to play, and where to report a game with no fix” (6 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2575
- **GameNative** merged #2576 “Bumped version for 1.4.2 release” (6 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2576
- **GameNative** merged #2577 “Privacy policy: GameNative accounts, membership and Optimize data” (6 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2577
- **GameNative** merged #2578 “Fix four main-thread stalls reported as ANRs” (6 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2578
- **GameNative** merged #2579 “Redistributables: give VC++ 2005/2008 OpenMP and MFC their side-by-side assembly” (6 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2579
- **GameNative** merged #2580 “Pre-install: install XNA 3.x and older from the game's own redistributable” (6 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2580
- **GameNative** merged #2581 “Library: keep the top bar clear of side navigation buttons” (6 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/pull/2581

### Quoted code that changed

- **chaotic-cx/mesa-mirror** `docs/relnotes/new_features.txt` (main) changed: “asahi: support cl\_ext\_buffer\_device\_address” (6 Dec 2026) [doc]. Quoted in research/adreno-830/notes/custom-drivers.md. https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/new_features.txt
- **hrydgard/ppsspp** `Common/GPU/Vulkan/VulkanContext.cpp` (master) changed: “Vulkan: Set the Adreno stencil discard workaround on the 7xx and 8xx” (4 Dec 2026) [doc]. Quoted in research/adreno-830/notes/emulator-ecosystem.md. https://github.com/hrydgard/ppsspp/blob/master/Common/GPU/Vulkan/VulkanContext.cpp
- **hrydgard/ppsspp** `Common/GPU/Vulkan/thin3d_vulkan.cpp` (master) changed: “Vulkan: Turn off per-sample shading with MSAA on Adreno 7xx, 8xx and X” (5 Dec 2026) [doc]. Quoted in research/adreno-830/notes/emulator-ecosystem.md. https://github.com/hrydgard/ppsspp/blob/master/Common/GPU/Vulkan/thin3d_vulkan.cpp
- **seedds/nxnative** `README.md` (main) changed: “game/shaders: port Tears of the Kingdom Switch 2 Edition 1.4.3 and read bare roulibr networks” (6 Dec 2026) [doc]. Quoted in research/13-banana-native/design-patterns-and-engines/sources.md. https://github.com/seedds/nxnative/blob/main/README.md
- **seedds/nxnative** `dm/games/0400486024DEC000/README.md` (main) changed: “games/ocarina: keep Vert+ per view with LRU and shade menus to edges (PR #3769)” (6 Dec 2026) [doc]. Quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://github.com/seedds/nxnative/blob/main/dm/games/0400486024DEC000/README.md
- **seedds/nxnative** `docs/reference/nvn-objects.md` (main) changed: “nvn/shaders: fix bindless family flicker and optimize tessellation, sparse storage, and mid-pass …” (6 Dec 2026) [doc]. Quoted in research/objects/sources.md. https://github.com/seedds/nxnative/blob/main/docs/reference/nvn-objects.md
- **seedds/nxnative** `docs/reference/rendering.md` (main) changed: “game: port Assassin's Creed The Ezio Collection 1.3” (6 Dec 2026) [doc]. Quoted in research/objects/04-test-and-diagnosis.md, research/objects/05-upstream-work.md, research/objects/sources.md. https://github.com/seedds/nxnative/blob/main/docs/reference/rendering.md
- **The412Banner/Nightlies** `PROGRESS_LOG.md` (main) changed: “PROGRESS\_LOG: VKD3D-Proton 3.2 stable published” (4 Dec 2026) [doc]. Quoted in research/09-gemini-fact-check-of-report-08.md. https://github.com/The412Banner/Nightlies/blob/main/PROGRESS_LOG.md

### Pages that changed

- **Grand Theft Auto V Enhanced** changed (the earlier text was not kept, so no line comparison) [report] https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced

### Issues and pull requests that match our questions

- **Banana Native** #159 “Mario Kart World graphics not render properly” (closed, 6 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/159
- **Banana Native** #282 “Ocarina of Time: in-game sound has a feedback-like distortion (Odin 3, both drivers, since the music came back in …” (closed, 6 Dec 2026) [report] · matches adreno-830, qualcomm-driver, "Adreno 830", "8 Elite", "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/282
- **Banana Native** #292 “\[Android\]\[Adreno 750\]\[Turnip\] Low FPS and graphical texture issues in The Legend of Zelda: Ocarina of Time” (open, 6 Dec 2026) [report] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/292
- **Banana Native** #571 “Fire Emblem: Fortune's Weave: Frame generation under the game's UI layer, and a scene cut guard” (open, 6 Dec 2026) [report] · matches frame-generation, "frame generation" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/571
- **Banana Native** #635 “MKW crash GPU stop” (open, 6 Dec 2026) [report] · matches adreno-830, "8 Elite", "Samsung" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/635
- **Banana Native** #849 “Donkey Kong Bananza white screen” (open, 6 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/849
- **Banana Native** #850 “Rewrite half-subgroup shuffles of a constant lane as broadcasts on Turnip” (open, 6 Dec 2026) [report] · matches "Kokiri" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/850
- **Banana Native** #851 “Skip a pipeline cache save whose blob is the file already written, and save after prewarm” (open, 6 Dec 2026) [report] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/851
- **Banana Native** #855 “vk/mem,pso: Android 15 mincore fileback scan and TLS pipeline cache” (open, 6 Dec 2026) [report] · matches "pipeline cache" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/855
- **Banana Native** #857 “android/vk: SM8750 2+6 cluster affinity and Release ThinLTO” (open, 6 Dec 2026) [report] · matches adreno-830, "8 Elite" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/857
- **Banana Native** #858 “vk/pass: subresource barrier checks, natural chunking, LRZ folding” (open, 6 Dec 2026) [report] · matches adreno-830, "Adreno 830" https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/858

### News

- Phoronix: “D7VK 2.5 Adds Glide Compatibility Mode To Fake A "3dfx Voodoo 4 4500" For Old Games” (6 Dec 2026) [lead] · translation https://www.phoronix.com/news/D7VK-2.5-Released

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

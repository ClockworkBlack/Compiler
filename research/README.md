# Research index

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

Every piece of research in this repository, in one place. Start with [STATE.md](STATE.md) (what is true now and what is open). Then come here to find the document that holds the detail.

**To follow the reasoning from the first question to today,** read [../chain/](../chain/README.md): the same material as a chain of thought in nineteen links, each step with its data, logic and conclusions. Links 1–9 are the reasoning as it ran; links 10–19 take one layer each: the phone, the GPU and its driver, Turnip, Wine and FEX, DXVK, VKD3D-Proton, GameNative (the app, then its settings), Banana Native, and Dolphin with the native ports. `python3 kit/f7.py chain` asks it questions (`find`, `trace`, `uses`, `open`).

**Reading order for a question:** STATE.md, then the newest report on the topic (the dates below), then its evidence. Older reports were corrected in place, but newer ones overrule them, and the [corrections log](../README.md#corrections-log) lists every change. Three folders of 2 December carry the number 13 (Banana Native, firmware and Android, Wine and Proton): they are parallel tracks, cited elsewhere as "report 13, <topic>".

## Newest first

| Folder or file | Date | Read it for |
|---|---|---|
| [STATE.md](STATE.md) | kept current | The phone's facts, each game's status, fixes and whether they work, decisions, open items |
| [STALE-FIXED.md](STALE-FIXED.md) | kept current | Every stale statement newer work overturned, and where it was corrected (moved out of STATE.md on 3 Dec) |
| [13-fold7-firmware-and-android/](13-fold7-firmware-and-android/README.md) | 2 Dec | **The phone itself: firmware, Android architecture, how it is programmed, coding for it.** The locked boot chain; every SM-F966U1 build and its bootloader binary; the kernel per One UI version; the Adreno driver (Vulkan 1.3.284 on the owner's phone) and the unused updatable-driver hook; the app sandbox; toolchains; profiling without root; an adb [command reference](13-fold7-firmware-and-android/05-reference-commands-glossary.md); the [open questions answered](13-fold7-firmware-and-android/06-open-questions-answered.md) with one adb session for the rest; a [ledger](13-fold7-firmware-and-android/07-verification-ledger.md) of 122 checked claims |
| [13-banana-native/design-patterns-and-engines/](13-banana-native/design-patterns-and-engines/README.md) | 2 Dec | **Design patterns and engines**: the 14 Banana Native patterns worth copying, each engine's launch intents, config and logs, what one Android app can and cannot do to another, the `f7.launch@1` / `f7.status@1` contract, a manifest@3 sketch, shared services, the licence correction (Banana Native's app is GPL-3.0-or-later as a whole) and a roadmap |
| [13-banana-native/](13-banana-native/README.md) | 2 Dec | **Banana Native in depth**: identity and lineage (nxnative, Peanuts Native, Hokkaido), how it works, the Fold 7's hardware and thermals, setup with APK checksums, drivers, compatibility, bleeding edge, alternatives, troubleshooting, and the patterns the Compiler project can borrow ([09](13-banana-native/09-compiler-project-relevance.md)). From public sources only: its status box lists where STATE.md overrules it |
| [gamenative/](gamenative/README.md) | 2 Dec | **GameNative on the Fold 7**: which build to run (1.4.1, the 1.4.2 prerelease tagged 2 Dec, our F7 build on it), what the app sets on an Adreno 830 by itself, every driver, Wine, FEX, DXVK and VKD3D build sorted for this GPU, every feature with its menu path, the new anti-cheat mode, what the app uploads, what is about to land, and an [action plan](gamenative/08-action-plan.md) |
| [turnip-adreno830/](turnip-adreno830/README.md) | 2 Dec | **Turnip on the Adreno 830, for the Fold 7.** Upstream Mesa read from source (the A830 entry, what is in which release, open merge requests); Samsung's SM8750 kernel GPU driver; GameNative's default driver (Turnip Gen8 V30, 1 May 2026) and its `TU_DEBUG` handling; every active A8xx builder on 2 Dec; per-app advice with menu paths; known A830 bugs; a no-root driver A/B ([06](turnip-adreno830/06-test-plan.md)); a watch list |
| [vulkan/](vulkan/README.md) | 2 Dec | **Vulkan itself**, a separate track: the API at 1.4.369 (no 1.5), Roadmap 2026, every 2025–2026 extension, descriptor heaps, present timing, shaders (SPIR-V, Slang, HLSL), Mesa and Qualcomm drivers, DXVK and vkd3d-proton requirements, Android and the Adreno 830, a performance playbook, and [what it means for the Fold 7](vulkan/11-what-it-means-for-the-fold-7.md) |
| [13-wine-proton/](13-wine-proton/README.md) | 2 Dec | **Wine and Proton for the Fold 7, December 2026.** A deep-research report (raw) and [20 open questions answered](13-wine-proton/02-open-questions-answered.md) from the projects' own git history. Main findings: F7 Wine lacks GameNative's semaphore patch (#142; fix: `base_ref` `63a44331fa`, dry run clean. *Corrected 3 Dec 2026 ([02](13-wine-proton/02-open-questions-answered.md), question 9):* all 12 F7 patches apply, and one of the build's 93 patches fails, the same way without them); the Enhanced hook fix is in VKD3D 3.1 but not in Valve's Proton 11.0-3; Turnip V38 or newer for DX12; no `/dev/ntsync`, no hardware TSO and no GPU Linux VM on this phone; One UI 9 still unproven. [03](13-wine-proton/03-error-433-upstream-and-default-build.md) settles the last two checks: the error-433 bug was never reported to WineHQ and nothing fixes it upstream (with a draft for filing it), and GameNative's default `proton-11.0-2-arm64ec-13` contains #142 while F7 7014 does not (shown inside the packages) |
| [adreno-830/](adreno-830/README.md) | 3 Dec | **What the Fold 7's GPU can use**, per app: GTA V Legacy and Enhanced in GameNative, Ocarina in Banana Native, NFL Street in Dolphin, Ship of Harkinian. The chip, the drivers (the DirectX 12 probe passed on Turnip Gen8 V30, not on Qualcomm's driver), the settings, measuring the GPU without root, One UI 9, 15 tests cheapest first and the repository corrections. [notes/](adreno-830/notes/README.md) holds 8 research angles plus their fact-checks |
| [fps/](fps/README.md) | 2 Dec | **Holding 30 fps** in Ocarina (Banana Native) and GTA V (GameNative). [01 action plan](fps/01-action-plan.md) is the "what to do" page. [07](fps/07-proving-a-30-fps-floor.md) covers how to prove a floor and the kit's gaps. [08](fps/08-claims-ledger.md) is the claims ledger. [notes/](fps/notes/README.md) holds 16 research angles plus their fact-checks |
| [12-fold7-heat-fix/](12-fold7-heat-fix/README.md) | 2 Dec | **Heat on the Fold 7.** The 1 December logs; the [start-cool checklist](12-fold7-heat-fix/02-start-cool-checklist.md); the runner cool profile; build changes; Samsung settings; cooling and charging; power budget; the [proof plan](12-fold7-heat-fix/08-proof-plan.md) (runs A–K); [evidence/](12-fold7-heat-fix/evidence/README.md) (17 angles); the heat-governor patch in [banana-f7/](12-fold7-heat-fix/banana-f7/README.md); [HANDOFF](12-fold7-heat-fix/HANDOFF.md) |
| [objects/](objects/README.md) | 2 Dec | **Ocarina's picture**: pop-in, flicker and gold flashes in Banana Native. A symptom catalogue, a gold-flash ranking, a settings profile, a test plan and upstream work |
| [../banana/research/2026-12-02-build3/](../banana/research/2026-12-02-build3/README.md) | 2 Dec | The analysis behind Banana Native F7 build 3 (heat, frame rate, flicker), with the patch reviews (JSON) |
| [upstream-dxvk/](upstream-dxvk/README.md) | 2 Dec | **Upstream DXVK**, a separate track: how DXVK works inside (from its source at 3.2+16), every release, Vulkan requirements, memory, shaders (dxbc-spirv), pipelines, descriptors, pacing, all 111 options and 258 game profiles, builds (ARM64X), forks; [20](upstream-dxvk/20-dxvk-on-the-fold-7.md) is what it means on the Fold 7 (keep 2.4.1-gplasync, Turnip for pipeline libraries, reading DXVK's log) |
| [11](11-claude-fact-check-of-gemini-f7rk-unified.md) | 30 Nov | Fact-check of Gemini's F7RK plan. The architecture decision (thin shell plus separate apps), the "what not to build" list, a ranked build list |
| [10](10-gemini-fact-check-of-research-archive.md), [09](09-gemini-fact-check-of-report-08.md) | 30 Nov | **Raw, unchecked Gemini output.** Report 11 checks it; don't act on it directly |
| [08](08-claude-build-plan-fold7-runtime-layer.md) | 30 Nov | The runtime-layer build plan (B0–B13). Partly superseded by 11 and 12 |
| [07](07-closing-open-challenges-banana-anka.md) | 30 Nov | Banana Native and Anka Native: mesh shaders, drivers, memory, shaders |
| [06](06-switch-2-games-natively-alongside-windows-stack.md) | 30 Nov | Switch 2 runners compared; coexisting with the Windows stack |
| [05](05-day-one-system-for-new-recompilations.md) | 30 Nov | The day-one ladder for new recompiles; manifest v2 |
| [04](04-native-arm64-builds-vs-avx-translation.md) | 30 Nov | AVX translation cost; native ARM64 builds |
| [03](03-running-recompiled-ports-and-open-questions.md) | 30 Nov | Recompiled-port paths; answers to the open questions B1–B14 |
| [02](02-cutting-edge-fixes-build-vs-use-roadmap.md) | 30 Nov | Driver order, the reliability playbook, build vs. use |
| [01](01-windows-pc-games-on-galaxy-z-fold-7.md) | 30 Nov | First survey: GTA V, GTA VI, NFL Street |

## Device runs and operational notes (outside this folder)

These hold the device results and how-tos; they are not opinion.

| File | Read it for |
|---|---|
| [../kit/wine/README.md](../kit/wine/README.md) | F7 Wine patches 0001–0012 and every GTA V device run (7001–7013), in order |
| [../kit/wine/ENHANCED.md](../kit/wine/ENHANCED.md) | The GTA V Enhanced plan and the DirectX 12 probe |
| [../kit/wine/results/](../kit/wine/results) | Raw device output from the kit's Wine tools (the DirectX 12 probe, 2 Dec: passed) |
| [../kit/gamenative/README.md](../kit/gamenative/README.md) | GameNative F7 patches; the "Activation Required" investigation |
| [../kit/gamenative/upstream-report-gta5-activation.md](../kit/gamenative/upstream-report-gta5-activation.md) | Two reports ready to file with GameNative (not filed): the Rockstar launcher fixes, and Activation Required |
| [../kit/gamenative/FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md) | Starting GTA V Legacy once through Valve's full Steam client on the phone: the 2 s exit, one logging run, the patch it decides. *Corrected 3 Dec 2026 ([FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "Status" and "Two ways past it"):* the logging run is done (2 Dec, F7 Wine 7013) and shows no 2 s exit: Steam stays up but waits on a refused download, so it never starts the game. Route A (wait) failed on 3 Dec; route C (let the client update itself) is next, then patch 0005, whose APK `GameNative-F7-51f07a6` is built and not yet run |
| [../kit/tools/steam-cdkey/README.md](../kit/tools/steam-cdkey/README.md) | Asking Steam for a game's CD key |
| [../banana/README.md](../banana/README.md) | Banana Native F7: what each pick and patch does, install, signing, the flicker A/B |
| [../kit/README.md](../kit/README.md) | The `f7` command line |
| [../kit/manifests/](../kit/manifests) | Per-game settings and the `results` measured so far |
| [12-fold7-heat-fix/logs/](12-fold7-heat-fix/logs) | The one session log stored here (1 Dec, 23:30) |

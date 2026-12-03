# GameNative on the Galaxy Z Fold 7: what the phone can use

> *Corrected 3 Dec 2026:* 13 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 for the owner's Samsung Galaxy Z Fold 7 (SM-F966U1, Snapdragon 8 Elite for Galaxy, Adreno 830, 16 GB, Android 16 / SDK 36, Qualcomm driver 512.800.39, no root). The question: what in **GameNative** (its builds, its components, its features and the work about to land) this phone can use now, and what is coming. Read with [STATE.md](../STATE.md); where they disagree, STATE.md and the phone's own logs win. General information, not legal advice. Nothing in this folder was run on the phone; the owner's own results are quoted from the repository and marked **[F7]**.

## The short answer

1. **Newest:** v1.4.1 (25 Nov) is the newest release. **v1.4.2-prerelease was tagged on 2 December** (`645da3f`), 42 changes on top. For a Fold 7 it brings: no crash on Android 17 when a custom driver loads; USB-C drives as install targets on Samsung phones, with Steam downloads that finish on them; **GNAudio**, a lower-CPU audio driver; FEX 2611-gn-13; Proton 11.0-3; and an experimental anti-cheat mode **[doc]** ([01](01-builds-and-versions.md)). *Corrected 3 Dec 2026 ([01](01-builds-and-versions.md), section 5; chain D16.2, D16.46):* on 3 Dec the tag moved five commits on, to `f674209` (#2555, the anti-cheat mode's sync, among them), with the same default versions, and the prerelease's only APK was built there. *Corrected 3 Dec 2026 ([01](01-builds-and-versions.md), section 3; chain D1.28):* Proton 11.0-3 and FEX 2611-gn-13 are not new downloads in 1.4.2. The download lists come from the manifest on GameNative's master branch, which 1.4.1 also reads, at most once a day, so 1.4.1 already lists both. What 1.4.2 adds is gn-13 as the default for new containers and the anti-cheat switch that needs 11.0-3.
2. **Our F7 build can move to 1.4.2 today.** All four GameNative patches apply to `645da3f` without conflicts (checked 2 Dec; not built). *Corrected 3 Dec 2026 ([kit/gamenative/README.md](../../kit/gamenative/README.md)):* there are five patches now. The fifth, 0005 (the full Steam client gets Steam's current redistributables manifest), came on 3 Dec, and the build of all five on `c1dc119`, `GameNative-F7-51f07a6`, is not yet signed with the owner's key or run. 0005 applies to `645da3f` too (3 Dec: plain `git am` of all five on the files they touch, fetched at `645da3f`; its two files are the same at both commits; not built). The *GameNative F7 build* workflow takes the commit as an input **[doc]**. Keep the official 1.4.1 for the GTA V tests in progress ([08](08-action-plan.md)).
3. **What GameNative picks for a Fold 7 by itself:** bionic container, Proton 11.0-2 ARM64EC (rebuild 13), FEXCore Intermediate, **Turnip Gen8 V30**, DXVK 2.4.1-gplasync, VKD3D 2.14.1, Gamescope, headless Steam, Vulkan 1.3. Power Control and Automatic FPS reduction start off **[doc]**. The owner's DirectX 12 probe ran on exactly that driver **[F7]**. *Corrected 3 Dec 2026 ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md), device result of 2 December):* that is the set-up as recorded; the probe's file names no driver, and its `TU_DEBUG=noconform,nolrz` proves only a "gen8" driver name. By the code's screen rule a new container should get 1280x960 when GameNative was started on the inner screen and 1280x720 when it was started folded **[inferred]** ([02](02-what-gamenative-sets-on-a-fold-7.md)).
4. **Newer parts are offered, not used by default:** Turnip Gen8 V38, Qualcomm's own 8 Elite drivers up to 800.64 (the phone ships 512.800.39), Proton 11.0-3, VKD3D 3.1, DXVK 3.1.1. Newer still, outside the app: DXVK 3.2 (26 Nov) and community Turnip builds from 23 Nov to 2 Dec, which import through the Driver Manager **[doc]** ([03](03-components-for-the-adreno-830.md)).
5. **Do not make DXVK 3.x a default yet.** DXVK 3.0 and later need a Vulkan 1.4 driver; GameNative's Vulkan Version setting stops at 1.3, and on the owner's phone the wrapper reported 1.3.284 **[doc]** **[F7]**. Use VKD3D 3.1 for DirectX 12 games: the owner's probe passed with it **[F7]**. *Corrected 3 Dec 2026 ([DXVK track, 03](../upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1; [kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)):* DXVK's code asks for Vulkan 1.3 plus 53 required features, not 1.4, so the wrapper's 1.3.284 passes and GameNative's 1.3 does not block a DXVK 3.x test; a missing feature would show as a `Skipping:` line in DXVK's log. Keep 2.4.1-gplasync until a GTA V baseline exists, then try newer versions one at a time ([DXVK track, 20](../upstream-dxvk/20-dxvk-on-the-fold-7.md), section 7). The probe's file does not record the VKD3D version: 3.1 is the set-up as recorded. *Corrected 3 Dec 2026 ([02](02-what-gamenative-sets-on-a-fold-7.md), section 2; chain D17.16):* a Bionic container, the Fold 7's, shows no Vulkan Version setting in 1.4.1 or 1.4.2 (`GraphicsTab.kt` at `14c5905` and `f674209`): only Glibc containers with Vortek-type drivers get one. The 1.3 is the container's stored default, and GameNative adds the system driver's patch number, so the wrapper reports 1.3.284.
6. **Other Fold 7 owners' results are good for light games, mixed for heavy ones.** GameNative's statistics for the Fold7: 1,250 games, 84% Great or Works, 81% of 48,738 sessions "playable" (a low bar: over 60 s at 15 fps). GTA V Legacy, The Witcher 3, Monster Hunter: World and Hogwarts Legacy are Unreliable; Cyberpunk 2077 is Great at a median 32 fps **[F7]** (crowd telemetry; settings unknown) ([04](04-features-and-settings.md), section 9).
7. **The anti-cheat mode is real but costly and risky.** It runs a Steam game's 64-bit programs as x86-64 Wine under FEX with Valve's EAC and BattlEye Proton runtimes, needs Proton 11.0-3, and turns esync, fsync and ntsync off; GameNative itself warns of bans **[doc]**. *Corrected 3 Dec 2026 ([05](05-anti-cheat-mode.md), sections 1 and 3; chain D17.24, D13.50):* ntsync off holds only for builds from before #2555, such as `645da3f` or GameNative's test APKs of 1–2 Dec, and no release APK was built from them. The prerelease's APK (3 Dec, from `f674209`) keeps userspace ntsync on in this mode and turns esync and fsync off. What that saves is unmeasured. It is not a route to GTA Online, whose BattlEye does not allow Proton **[report]** ([05](05-anti-cheat-mode.md)).
8. **Check the uploads.** "Upload FEX code data" is on by default and now sends pages of the game's own code, a list of its program files and file hashes; turning it off also turns off FEX code caches, which are experimental and off by default anyway. Session reports (phone model, firmware build, heat and frame-time figures, the container's settings) are always sent **[doc]** ([06](06-privacy-and-uploads.md)).
9. **A measurement tool was already in the app.** **Export last run metrics** writes each run's frame rate per 5 minutes, frame-time percentiles, thermal status changes, time to throttle, battery temperature, charging and panel refresh rate as JSON, without adb **[doc]**. It fills several of STATE.md's "not read yet" items for GameNative ([08](08-action-plan.md), step 2).
10. **Coming next** (branches, not in any build): a faster anti-cheat mode, an Xbox store with Game Pass, a Power Control GPU floor. *Corrected 3 Dec 2026 ([07](07-bleeding-edge-and-upstream.md), section 1; chain D13.49, D13.50):* the faster anti-cheat mode is no longer a branch: it was merged on 3 Dec (#2555) and is in the moved prerelease tag `f674209` and its APK. Qualcomm is reported to be making its own PC-gaming drivers, shown only on a next-generation chip **[doc]** **[report]** ([07](07-bleeding-edge-and-upstream.md)).

## Reports

| # | Report | What it answers |
|---|---|---|
| 01 | [Which GameNative to run](01-builds-and-versions.md) | Release line, the GitHub and Play builds, what 1.4.2 adds, our F7 build on 1.4.2, how to get each build without losing games |
| 02 | [What GameNative sets on a Fold 7](02-what-gamenative-sets-on-a-fold-7.md) | How the app recognises an Adreno 830, every default, the screen-size rule for a foldable, power defaults, Samsung-only rules that skip this phone |
| 03 | [Components for the Adreno 830](03-components-for-the-adreno-830.md) | Every driver, Wine, FEX, DXVK, VKD3D and Box64 build in GameNative's list, sorted for this GPU; newer ones outside the app; the DXVK 3.x and Vulkan 1.4 catch (*corrected 3 Dec 2026:* DXVK's code gate is Vulkan 1.3, so there is no such catch) |
| 04 | [Features and settings](04-features-and-settings.md) | Screen, frame rate, heat and power, caches, audio, stores and saves, storage, controls and second screens, HTML5 games, other Fold 7 owners' results, help |
| 05 | [The anti-cheat mode](05-anti-cheat-mode.md) | How "Enable anti-cheat" works, what it needs and costs, the ban warning, what it cannot do (*corrected 3 Dec 2026:* the APK built from `f674209` shows the switch as "Enable Anti-Cheat", GameNative #2561) |
| 06 | [Uploads and privacy](06-privacy-and-uploads.md) | What is sent always, what by default, the switches, and the run file you can export |
| 07 | [What is about to land](07-bleeding-edge-and-upstream.md) | GameNative branches in flight, its roadmap, upstream Proton, FEX, DXVK, vkd3d-proton, drivers, Qualcomm's reported plans, Android 17 |
| 08 | [Action plan](08-action-plan.md) | What to do on the Fold 7, in order, with menu paths; experiments one per cool start; what not to do |
| | [sources.md](sources.md) | Every source with its date, the pull requests cited, and what was checked by running something |

## How sure is this

Every statement carries one of the repository's labels.

| Label | Meaning |
|---|---|
| **[F7]** | Measured on a Galaxy Z Fold 7: the owner's phone, or GameNative's crowd statistics for Fold 7 phones where the text says so |
| **[8E]** | Measured on another Snapdragon 8 Elite / Adreno 830 device, which the text names |
| **[other]** | Measured on different hardware, which the text names |
| **[doc]** | Read in a project's source, release notes, commit messages or official documentation |
| **[vendor]** | A vendor's statement about its own product |
| **[report]** | A user report, guide or article without a stated method |
| **[inferred]** | Reasoning from sourced facts, with the working shown |
| **[lead]** | Unverified |

How it was done:
- GameNative's repository was cloned read-only and read at the `v1.4.2-prerelease` tag (`645da3f`, 2 Dec 2026): the component list, the defaults code, the GPU rules, Power Control, the anti-cheat mode, the upload code, the session report, the settings texts. The defaults were compared at the `v1.4.0` and `v1.4.1` tags. Every commit between `v1.4.1` and `v1.4.2-prerelease` was read, and the unmerged branches were listed by date.
- Our four GameNative patches were applied to `645da3f` with `git am`.
- GameNative's FEX and Proton repositories, its nightly compatibility worklist and its public statistics were read; upstream FEX, DXVK, vkd3d-proton, Box64, Proton and the driver projects were checked for their newest tags.
- Articles and guides were used for what the code cannot show (Play Store presence, prices, Qualcomm's plans); each is labelled **[report]**.
- Everything was cross-checked against this repository: [STATE.md](../STATE.md), the [FPS notes on GameNative](../fps/notes/gtav-gamenative-state.md), [kit/gamenative/README.md](../../kit/gamenative/README.md) and [kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md). Where those already had a finding, this folder links to it rather than repeating it.

## What this changes in the earlier reports

| Earlier position | Now |
|---|---|
| GameNative v1.4.0 shipped **Turnip Gen8 V38** as the default A8xx driver (report 02) | New containers on an Adreno 830 get **Turnip Gen8 V30** in 1.4.0, 1.4.1 and the 1.4.2 prerelease. V38 has been in the download list since 4 Nov 2026 but is not a default on any GPU (source, [02](02-what-gamenative-sets-on-a-fold-7.md)). Fixed in report 02's status note and in the corrections log |
| No GameNative release after v1.4.1; FEX 2611-gn-11 is the default for new containers (FPS notes, written earlier on 2 Dec) | Later that day `v1.4.2-prerelease` was tagged, and FEX 2611-gn-13 became the default. The notes are a dated snapshot and were left as they are. *Corrected 3 Dec 2026 ([gtav-gamenative-state.md](../fps/notes/gtav-gamenative-state.md), points 1–2, claims 01 and 04):* they now carry dated corrections where they stand, pointing to [01](01-builds-and-versions.md) for both facts |
| A new container's screen size is 1280x720 (FPS notes, claim 07) | 1280x720 only when GameNative started on a 16:9-or-wider screen; on the Fold 7's inner screen the rule gives 1280x960 ([02](02-what-gamenative-sets-on-a-fold-7.md), section 3; not yet seen on the phone) |

## Next steps

1. The owner: the privacy switches and the run-file habit of [08](08-action-plan.md), steps 1–2.
2. Run the *GameNative F7 build* workflow on `645da3f` (step 3), then the experiments of step 5, one per cool start. *Corrected 3 Dec 2026 ([01](01-builds-and-versions.md), section 5):* the tag moved; run it on `f674209e7dc2130f4f1495d51a1d7cb7da7550b1`, the official APK's commit, written out in full (the five patches apply there; not built).
3. A session with the owner's first exported run file: write a reader for it in the kit, next to `f7 heat log`, so GameNative runs get the same cool-start verdict as Banana Native runs.

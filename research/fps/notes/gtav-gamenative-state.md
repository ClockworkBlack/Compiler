# GameNative: current state and every performance-relevant feature and setting (GTA V track)

> *Corrected 3 Dec 2026:* 20 statements below were overturned by later work; each is marked where it stands.

Researcher angle: "GameNative: current state and every performance-relevant feature and setting".
Read date for every source below: 2 December 2026. "master" means the GameNative master branch whose newest commit was beb443b (1 Dec 2026, 16:06 UTC).
Nothing here was measured by me. Device figures are GameNative's own telemetry roll-up, not controlled tests.

## Summary

1. No release after v1.4.1 (25 Nov 2026). The Android 17 fix (PR #2520) is still master-only, and its own text says "Android 17 is not tested" and that custom drivers on an Adreno device with Android 17 are unverified. *Corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), sections 1 and 3):* later on 2 Dec v1.4.2-prerelease was tagged (`645da3f`, 42 commits on top of v1.4.1), and #2520 is in it; v1.4.1 is still the newest stable release.
2. Master moved on 28 Nov - 1 Dec: FEX 2611-gn-11 is the default for new containers (*corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), section 3):* 2611-gn-13 since PRs #2549, #2550 and #2552 of 1–2 Dec, as shipped in v1.4.2-prerelease; existing containers keep their FEX), an experimental "Enable anti-cheat" switch runs a game's 64-bit programs as x86-64 Wine processes (needs Proton 11.0-3, turns NTSYNC off; *corrected 3 Dec 2026 ([GameNative 05](../../gamenative/05-anti-cheat-mode.md), section 3; chain D17.24, D16.4):* NTSYNC off only in builds from before #2555, such as `645da3f`: the prerelease's APK, built on 3 Dec from `f674209`, keeps userspace ntsync on in this mode), a lower-CPU audio driver (GNAudio), FEX code caches on every arm64ec container, and several Optimize changes.
3. Defaults on Adreno 830, read in source: Bionic container, proton-11.0-2-arm64ec-13, FEXCore (preset Intermediate), driver "Wrapper" with "Turnip Gen8 V30", DXVK 2.4.1-gplasync, VKD3D 2.14.1, Gamescope display server, 1280x720. *Corrected 3 Dec 2026 ([GameNative 02](../../gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 3):* 1280x720 only when GameNative was started on a screen of ratio 1.7 or wider (`PluviaApp.getDefaultScreenSize`); by that rule the inner screen (ratio 1.11) gives 1280x960 and the cover screen (2.33) 1280x720 (inferred; not yet seen on the phone).
4. Newer parts are offered but not default: Turnip Gen8 V34/V37/V38, Turnip v27.0.0-R1, MrPurple T30, DXVK 3.1.1, DXVK-GPLASYNC 2.7.1-1, VKD3D 3.1, Proton 11.0-3. DXVK 3.2 is not in the manifest.
5. On a Fold 7 the power features start OFF. The device gate lists only Retroid Pocket 6 and Nova, so "In-Game Power Control" and "Automatic FPS reduction" (the adaptive cap) must be switched on by hand.
6. The adaptive cap ladder is cap, 3/4 cap, 1/2 cap, never below 20 fps. It steps down after 30 cycles more than 3 fps under the cap. A 40 cap gives 40/30/20, a 60 cap gives 60/45/30, a 30 cap gives 30/23.
7. The Samsung driver sets only CPU, GPU and bus levels 0-4 through Samsung's Performance SDK, and a failed SDK start only logs a warning. The app manifest on master has no uses-native-library entry; the SDK is a plain JAR. Flavors: legacy targets SDK 28, modern targets SDK 36.
8. "Use FEX code caches (experimental)" is OFF by default and cannot be on unless "Upload FEX code data" is on (ON by default). "Upload shader caches" is ON by default and switching it off also stops the shared-cache download.
9. Compatibility database (180 days to 1 Dec 2026): GTA V Legacy on the Galaxy Z Fold7 = 219 sessions, 67% playable, median 32 FPS, verdict "Unreliable". "Playable" only means more than 60 s at 15 FPS or better.
10. GTA V Enhanced on the Fold7 = 67 sessions, 57% playable, median 108 FPS (the earlier reports recorded 148). The FEX wiki rates Enhanced "Unplayable" on arm64ec Wine because the game patches DXGI vtable functions; "Fully emulating Wine can work around the problem."
11. Frame generation exists (LSFG-VK, needs Lossless Scaling in the Steam library). The FPS limiter then caps the base rate, so it does not help a rendered-frame floor.

## Claims

Grades: measured-fold7, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.

| id | statement | value | grade | source | source date | device / conditions |
|---|---|---|---|---|---|---|
| gamenative-state-01 | The newest GameNative release is still v1.4.1; no release carries PR #2520 (Android 17 fix), which is master-only. *Corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), section 3):* v1.4.2-prerelease, tagged later on 2 Dec (`645da3f`), carries #2520; no stable release does yet | v1.4.1, 25 Nov 2026 14:36 UTC | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/releases.atom | 2026-11-25 (feed read 2026-12-02) | Release feed lists 10 items, newest v1.4.1 |
| gamenative-state-02 | PR #2520 moves the adrenotools linker-namespace bypass out of a library constructor; it was not run on Android 17, does not cover libvortekrenderer.so, and replaces five wrapper archives that an existing install downloads once at next launch | "wrapper-20261127.tzst" and four siblings | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2520 | 2026-11-27 | Reported crash was a Pixel 10 Pro XL on an Android 17 beta build; tested only on AYN Odin 3 (Android 15, Adreno 830, "Turnip Gen8 V30") |
| gamenative-state-03 | Master changes 28 Nov - 1 Dec 2026 that touch performance: #2550, #2549 (FEX gn-11, gn-10), #2548 (x86-64 processes), #2476 (GNAudio, "lower cpu usage"), #2538 (FEX maps and caches on every arm64ec container), #2539/#2531/#2530/#2528 (Optimize), #2532 (libredirect off by default), #2537/#2540 (code-page uploads) | 20 commits in feed | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/commits/master.atom | 2026-11-28 to 2026-12-01 | Feed shows only the last 20 commits |
| gamenative-state-04 | FEX 2611-gn-11 is the default for new containers; existing containers keep their version; with the new record off gn-11 generates the same code as gn-10; a container that moves to gn-11 rebuilds its FEX code caches once. *Corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), section 3):* the default became 2611-gn-13 (PRs #2549, #2550 and #2552, 1–2 Dec), as shipped in v1.4.2-prerelease | DefaultVersion.FEXCORE = "2611-gn-11" | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2550 | 2026-12-01 | PR says a session with the new bit on was not tested on a device |
| gamenative-state-05 | Experimental per-game switch (shown as "Enable anti-cheat") starts the game directory's 64-bit programs as x86-64 Wine processes under FEX inside the ARM64EC container; needs Proton 11.0-3, downloads about 65 MB, turns NTSYNC off for that launch. *Corrected 3 Dec 2026 ([GameNative 05](../../gamenative/05-anti-cheat-mode.md), section 3; chain D17.24, D16.4, D13.50):* "turns NTSYNC off" holds for builds from before #2555, such as `645da3f`, where the prerelease tag pointed on 2 Dec, and GameNative's test APKs of 1–2 Dec; no release APK was built from them. #2555 and #2558 (3 Dec) changed it, the tag moved to `f674209`, and the prerelease's only APK was built there: the switch now keeps userspace ntsync on (`PROTON_NO_KERNEL_NTSYNC=1`) and turns esync and fsync off | about 65 MB; proton-11.0-3-arm64ec-1 / x86_64-1 | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2548 | 2026-12-01 | Tested by the author on an AYN Odin 3 only; default Proton unchanged |
| gamenative-state-06 | Defaults for an Adreno 83x device in source: Bionic container, Wine "proton-11.0-2-arm64ec-13", graphics driver "Wrapper", driver version "Turnip Gen8 V30", DXVK "2.4.1-gplasync", VKD3D "2.14.1", headless Steam, emulator FEXCore, FEXCore preset Intermediate; DirectX 12 Steam games get the vkd3d wrapper automatically | see statement | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt | master, read 2026-12-02 | isAdreno8Elite matches renderer "adreno ... 83x/84x/85x"; 84x/85x are caught earlier by other branches |
| gamenative-state-07 | Default container values: screen size 1280x720 (16:9) (*corrected 3 Dec 2026 ([GameNative 02](../../gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 3):* that is `Container.java`'s value; a new container takes its size from `PluviaApp.getDefaultScreenSize`, which gives 1280x960 on the inner screen and 1280x720 on the cover screen, inferred and not yet seen on the phone), display renderer "vulkan", renderer present mode "fifo", Compatibility Mode on, DXVK frame rate 0, vkd3d level 12_1, env vars include WINEESYNC=1, MESA_VK_WSI_PRESENT_MODE=mailbox, TU_DEBUG=noconform, VKD3D_SHADER_MODEL=6_0 | see statement | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/container/Container.java | master, read 2026-12-02 | Screen size default may be replaced by device detection (PluviaApp.getDefaultScreenSize) |
| gamenative-state-08 | Drivers offered for download include Turnip Gen8 V38, V37, V34, V30, V28, V25, V23, Turnip v27.0.0-R1, Turnip v26.3.0-R6/R3, "Turnip v26.2.0_R4_OneUI", MrPurple T30 and T26, Rutabaga-26.10.10, qcom-849, v805, v762; the 8 Elite default stays "Turnip Gen8 V30"; "System" (the phone's own driver) is also selectable | default "Turnip Gen8 V30" | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/manifest.json | master, read 2026-12-02 (file field updatedAt 2026-11-25 is stale) | In-app tip names "Turnip Gen8 V25/V30 or MrPurple T26" for 8 Elite |
| gamenative-state-09 | DXVK builds offered: up to "DXVK 3.1.1" and "DXVK-GPLASYNC 2.7.1-1"; DXVK 3.2 is not offered. VKD3D offered: "VKD3D 3.1" (vkd3d-proton-3.1-gn1), 3.0.1, 3.0b, 2.13, 2.12, 2.6; defaults stay 2.4.1-gplasync and 2.14.1 | newest DXVK 3.1.1; newest VKD3D 3.1 | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/manifest.json | master, read 2026-12-02 | The two defaults are not in the manifest, so they ship inside the app |
| gamenative-state-10 | Proton builds offered: 10.0, 10.0-4, 11.0-1, 11.0-2 (rebuilds 1, 9, 12, 13) and 11.0-3 (1), each as ARM64ec and x86-64; FEX 2601 to 2611-gn-11 (*corrected 3 Dec 2026 ([GameNative 03](../../gamenative/03-components-for-the-adreno-830.md), section 3):* at `645da3f` the list runs to 2611-gn (13), the new default); Box64 0.4.4 and WOWBox64 0.4.4/0.3.6 are still offered and the container UI still has "64-bit Emulator", "32-bit Emulator", "Box64 Version", "Box64 Preset" | default proton-11.0-2-arm64ec-13 | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/manifest.json | master, read 2026-12-02 | |
| gamenative-state-11 | FEXCore presets and their variables: Stability, Compatibility, Intermediate (default), Performance, Extreme, Denuvo, plus custom presets (table below) | 6 built-in presets | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/fexcore/FEXCorePresetManager.java | master, read 2026-12-02 | Default preset set in Container.java (FEXCorePreset.INTERMEDIATE) |
| gamenative-state-12 | "Display Server" is "X11" or "Gamescope"; Gamescope is the default when the GPU is Adreno and Android is API 29 or later, only in Bionic containers; containers saved before the setting existed stay on X11. Gamescope tab: "Scaling Mode" (Auto, Integer, Fit, Stretch, Fill), "Scaling Filter" (Linear, Nearest, FSR, NIS, Integer, SGSR), "Sharpness", "Upscaling Resolution", "HDR Output (Beta)", "ReShade Effects", "OpenGL Driver" (Zink, Kopper); changes apply at next launch | GAMESCOPE_MIN_SDK = 29 | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/res/values/strings.xml | master, read 2026-12-02 | Default logic in Container.defaultDisplayServer; a Fold 7 on Android 17 gets Gamescope |
| gamenative-state-13 | Quick menu "Screen Effects": "Scaling mode" values No scaling, Nearest, Linear, Fill, Stretch, FSR, FSR Fit, DLS, Natural; "FSR 1.0" (EASU + RCAS at a lower internal render resolution) with "FSR quality" Ultra Quality, Quality, Balanced, Performance and "FSR sharpness" 0-5; "Launch sharpness" (CAS and DLS through vkBasalt, next launch) | see statement | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/res/values/strings.xml | master, read 2026-12-02 | In-app tip 19 recommends lower resolution plus FSR from the quick menu |
| gamenative-state-14 | The frame limiter is "FPS limiter" with "Target FPS" (or "Unlimited"), in the Performance HUD group of strings; with frame generation it caps the base rate; under Gamescope the cap is sent to "the shim" (icd_shim in gamenative-drm), whose gate uses the panel's period | "Max: %1$d Hz" | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2484 | 2026-11-22 (in v1.4.1) | From commit titles and strings.xml; the mechanism on the X11 path was not read |
| gamenative-state-15 | Adaptive cap ("Automatic FPS reduction"): rungs are the user cap, round(3/4 cap), round(1/2 cap), none below 20 fps; one rung down after 30 consecutive cycles more than 3 fps under the cap; one rung up is probed after 60 cycles at the cap with clock headroom; failed probes back off 300, 600, 1200 cycles | cap 40 gives 40/30/20; cap 60 gives 60/45/30; cap 30 gives 30/23 | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/AdaptiveFpsCap.kt | master, read 2026-12-02 | CYCLES_PER_MINUTE = 60, so about one cycle per second (inferred); it reads fps only, not temperature |
| gamenative-state-16 | On a Fold 7 the power features start off: the device gate lists only "retroid pocket 6" and "retroid pocket nova"; the Samsung driver's default profile takes enablePowerControl and adaptiveFpsCapEnabled from that gate and sets auto-tuning, per-cluster tuning and game pinning to false | all four off by default | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/DeviceGate.kt | master, read 2026-12-02 | Gate "decides the defaults", not availability; PrefManager.powerControlDefaultEnabled defaults to the same gate |
| gamenative-state-17 | SamsungPerformanceDriver calls Samsung's Performance SDK (com.samsung.sdk.sperf): it can set minimum and maximum CPU level, GPU level and bus (RAM) level, each 0-4; no MHz values or governors. If SPerf.initialize throws, it only logs "Samsung Performance SDK not available" and reports the driver as unsupported | levels 0-4 for CPU, GPU, bus | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/drivers/SamsungPerformanceDriver.kt | master, read 2026-12-02 | No root involved (plain SDK calls); what a level maps to on SM8750 is not stated |
| gamenative-state-18 | The app manifest on master has no uses-native-library element; the Samsung SDK is linked as a plain JAR (perfsdk-v1.0.0.jar), which cannot add one; build flavors are legacy/legacyXr (targetSdk 28) and modern/modernXr (minSdk 29, targetSdk 36) | 0 uses-native-library entries | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml | master, read 2026-12-02 | build.gradle.kts read for flavors; consequence on the modern flavor is inferred from the rule quoted in kit patch 0002 |
| gamenative-state-19 | The clock and governor controls (CPU Governor, Min/Max CPU Frequency, GPU Frequency) belong to a path that "Requires PServer service"; Android Authority says the v1.2.0 controls "work on Samsung Galaxy devices as well as AYN and Retroid handhelds" but the author only confirmed a Retroid Pocket G2; presets Power Save, Balanced, Performance, WALT | 4 presets | community-report | https://www.androidauthority.com/gamenative-update-cpu-gpu-controls-3700303/ | 2026-08-19 | Article read through an Internet Archive copy of 16 Nov 2026; it does not mention root or what a Galaxy phone can set |
| gamenative-state-20 | Container settings "Processor Affinity" and "Processor Affinity (32-bit apps)": the default is every core for 64-bit and the upper half of the cores for 32-bit (WoW64); "Game Pinning" ("Keeps the game on the fast CPU cores") is a separate power-control option, off by default for the Samsung driver | all cores | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/PrefManager.kt | master, read 2026-12-02 | Container.getFallbackCPUList / getFallbackCPUListWoW64 |
| gamenative-state-21 | "Performance HUD" metrics: Frame rate, FPS graph, CPU usage, GPU usage, RAM usage, Battery level, Power draw, Runtime left, Battery temperature, Clock time, CPU temperature, GPU temperature, "Limiting factor" (heat, cpu, gpu; added in v1.4.0, PR #2315), plus "Show tuner clock caps" | 4 presets named 1-4 | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/res/values/strings.xml | master, read 2026-12-02 | Most metrics default to shown (PrefManager) |
| gamenative-state-22 | Optimize (v1.4.1, PR #2363): goals "Balanced", "Performance", "Quality", "Power and heat"; it tries game settings files and registry values, DXVK options through DXVK_CONFIG, drirc levers, a different processor core setup, other components and an fps hold ("Hold %s at %d fps?"); it judges against the newest run with 10 minutes of gameplay, undoes a step that crashes or freezes, and is server-driven (sends container env vars, dxwrapper config, a device hash, clock measurements); it is a membership feature with a free trial on a limited number of games | 4 goals | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2363 | 2026-11-11 | Commit titles and strings.xml; the PR body was not returned by the reader |
| gamenative-state-23 | Shared shader cache (v1.4.1, PR #2356): pipelines are recorded with Fossilize, uploaded on exit and replayed before launch ("Preparing shaders"); the setting "Upload shader caches" is on by default and switching it off also stops the download of shared caches | default on | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2356 | 2026-11-07 | Default read in PrefManager.sharedShaderCache |
| gamenative-state-24 | "Use FEX code caches (experimental)" is off by default and is forced off whenever "Upload FEX code data" is off; the upload is on by default and sends which code blocks ran and the code FEX translated, "Usually less than 5 MB per game"; the cache may use a few hundred MB per game | cache default off; upload default on | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/PrefManager.kt | master, read 2026-12-02 | Since PR #2538 (30 Nov) caches run on every arm64ec container |
| gamenative-state-25 | Known-good configurations: "Auto-apply known config" is on by default (Steam games, first launch); labels "Known config works / should work / may work on your GPU"; a "Community configs" browser sorts by "Highest rated", "Newest", "Same device"; "Import config" and "Export config" exist | default on | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/res/values/strings.xml | master, read 2026-12-02 | The content of GTA V's known config was not obtained |
| gamenative-state-26 | Frame generation is LSFG-VK: "Enable LSFG-VK frame generation", "Frame multiplier", "Flow scale", "Performance mode", "Present mode" (Mailbox recommended), "Backend" ("Legacy (layer)" or "Native (renderer)"); it needs a Bionic container and Lossless Scaling in the user's Steam library; native pipeline default since v1.3.0 (PR #1968); works under Gamescope (PR #2220, fixes in #2484) | "Only known to work on Adreno 6xx and above" | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/res/values/strings.xml | master, read 2026-12-02 | A "Bionic FG (AI) Frame Generation" comment exists in strings.xml with no strings seen |
| gamenative-state-27 | Compatibility database method: app telemetry, 180 days to 1 Dec 2026; a session is "playable" when the game ran more than 60 seconds at 15 FPS or better; verdict needs 5 sessions: Broken under 10% playable, Unreliable under 50%, Great at 70% or more with a median of 25 FPS or more, else Works; recent sessions count double; the app may lower a verdict | 6,422,148 sessions, 1,327 devices | read-in-source-or-docs | https://gamenative.app/will-it-run/ | snapshot 2026-12-01 | The page does not say whether menu, loading or frame-generated frames count |
| gamenative-state-28 | GTA V Legacy on the Samsung Galaxy Z Fold7: 147 of 219 sessions playable (67%), median 32 FPS, rated "Unreliable" | 219 sessions; 67%; 32 FPS | measured-fold7 | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/ | snapshot 2026-12-01 | Uncontrolled telemetry; settings, caps, session length, cooling and Android version unknown; model variants merged |
| gamenative-state-29 | GTA V Legacy on other Adreno 830 devices: AYN Odin3 2,272 sessions 70% 36 FPS; Galaxy S25 Ultra 490, 63%, 31; Galaxy S25 120, 50%, 30; Galaxy S25+ 52, 58%, 32; Galaxy S25 Edge 46, 89%, 46; HONOR Magic V5 161, 83%, 31; nubia NX789J 213, 54%, 44; OnePlus PLQ110 51, 80%, 54; nubia NX799J 37, 70%, 63 | medians 30-63 FPS | measured-same-soc | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/ | snapshot 2026-12-01 | Same telemetry and caveats; full table below |
| gamenative-state-30 | Legacy medians bunch at 30-32 FPS on devices of very different GPU power (Adreno 740, 830, 840), while a few Adreno 830 devices show 44-63 FPS; this fits a 30 fps cap in common use (the game's own half-rate VSync or a limiter) better than a hardware ceiling near 32 | 30-32 FPS cluster | inferred | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/ | snapshot 2026-12-01 | Inferred from the table; the database does not publish settings |
| gamenative-state-31 | GTA V Enhanced on the Galaxy Z Fold7: 67 sessions, 57% playable, median 108 FPS, rated "Works"; Galaxy S25 Ultra 193 sessions, 56%, 59 FPS; S25+ 108, 62%, 78; S25 Edge 32, 31%, no median; S25 13, 85%, no median; AYN Odin3 412, 58%, 57 | Fold7: 67; 57%; 108 FPS | measured-fold7 | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ | snapshot 2026-12-01 | Uncontrolled telemetry; a 108 FPS median for a DX12 game on a phone is not credible as rendered in-game frames; cause unknown |
| gamenative-state-32 | Device-level roll-up: Galaxy Z Fold7 84% of 1,250 games rated Great or Works; S25 Ultra 82% of 2,116; S25 84% of 1,154; S25+ 85% of 733; S25 Edge 87% of 253; all Adreno 830 devices: 64 devices, 85% of 7,438 games, 83% of 1,006,172 sessions playable | Fold7 84% | measured-fold7 | https://gamenative.app/will-it-run/ | snapshot 2026-12-01 | Mostly lighter or older games, as the page itself warns |
| gamenative-state-33 | GTA V and Rockstar work in the tracker since October: Rockstar support in v1.3.0 ("tested with RDR2, GTA V Legacy, GTA IV, LA Noire", headless Steam required); PRs #2099 and #2126 (title activation), #2424, #2426, #2491 (launch without internet, in v1.4.1), #2509 and #2519 (Rockstar titles owned on Epic; "Epic copies of GTA V start", merged 26 Nov, after v1.4.1). A tracker search for "GTA V" returned 18 results, all pull requests; none is about frame rate, stutter, memory or an Adreno 830 crash | 18 results | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/issues?q=GTA+V+sort%3Aupdated-desc | 2026-10-08 to 2026-11-26 | PR bodies for #2099 and #2519 were not returned by the reader |
| gamenative-state-34 | The FEX wiki rates GTA V Enhanced "Unplayable": the game hooks and patches DXGI vtable functions, which needs vkd3d-proton changes and does not work in arm64ec Wine; "Fully emulating Wine can work around the problem" | Compatibility: Unplayable | read-in-source-or-docs | https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced | page undated; its test entry is FEX-2603-93 | Tested on an AmpereOne with a Radeon RX 9070 ("Crashes before the launcher"), not on Android |
| gamenative-state-35 | In another Wine setup (mach9 0.4.0 on a MacBook Pro M3 Pro), GTA V Enhanced 1.0.1158.16 stops with ERR_GFX_D3D_NOD3D12 because vkd3d-proton's d3d12.dll loads D3D12Core.dll only on the first D3D12CreateDevice, while the game checks for the module first | D3D12SDKVersion 619 | measured-other-device | https://github.com/athei/mach9/issues/260 | 2026-11-30 | macOS, not GameNative; shows a start-up check that any vkd3d-proton stack must pass |
| gamenative-state-36 | The master-only switch "Enable anti-cheat" is described as for "games that have opted in to Proton (Steam Deck) support" and warns that the account could be banned; nothing read says GTA Online works with it. *Corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), section 3):* no longer master-only: it ships in v1.4.2-prerelease (tagged 2 Dec at `645da3f`), at the game's menu › **Edit container** › General › **Enable anti-cheat** ([GameNative 05](../../gamenative/05-anti-cheat-mode.md)); v1.4.1 does not have it | not verified for GTA V | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/res/values/strings.xml | master, read 2026-12-02 | Whether GTA V is an opted-in title was not checked |
| gamenative-state-37 | Release-note history of the display path: Gamescope became the default renderer in v1.4.0-prerelease (22 Oct), limited to Adreno in v1.4.0 (6 Nov); v1.4.1-prerelease says it uses "less memory and CPU" and fixes tearing; v1.4.1 fixes its fps limit and LSFG | 4 releases | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0 | 2026-10-22 to 2026-11-25 | No frame-rate comparison of Gamescope against X11 was published |

## Verbatim quotes (25 words or fewer)

- Fold7 Legacy page: "147 of 219 play sessions (67%) were playable, with a median of 32 FPS."
- Method: "A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better."
- Method: "Great when at least 70% were playable and the median FPS is 25 or more, otherwise Works."
- Method: "Recent sessions, which use a stricter check, count double."
- strings.xml, adaptive cap: "Lowers the FPS cap when the game cannot reach it, for stable pacing. Verified on Retroid Pocket 6."
- strings.xml, "In-Game Power Control": "Take over CPU/GPU clock control from the OS"
- strings.xml, power control: "Control CPU frequency scaling and governor settings. Requires PServer service."
- strings.xml, settings: "Enable in-game power control by default (enabled on tested devices: AYN Odin 3, Retroid Pocket 6/Nova)"
- strings.xml, limiter with LSFG: "Caps the base rate. On-screen rate is the cap times the LSFG multiplier."
- strings.xml, FEX caches: "Can speed up launches and reduce CPU usage, may use a few hundred MB per game and adds an additional step when launching games"
- strings.xml, shader cache: "Turning this off also stops downloading the shared caches that reduce stutter"
- strings.xml, tip 18: "Tip: Use the Turnip Gen8 V25/V30 or MrPurple T26 driver if you are on an 8 Elite device."
- strings.xml, "Compatibility Mode": "Turn off for better performance. Keep on to fix inverted colors and prevent crashes."
- strings.xml, LSFG: "Generate intermediate frames using Lossless Scaling's Vulkan layer. Only known to work on Adreno 6xx and above."
- DeviceGate.kt: "The list decides the defaults a fresh profile starts with, never whether a feature is available"
- PrefManager.kt, FEX caches: "Needs the maps, so it is off whenever the upload is."
- PR #2520: "Android 17 is not tested. No test device here runs it."
- PR #2520: "Custom drivers on an Adreno device with Android 17 are unverified."
- PR #2548: "The switch needs Proton 11.0-3 and turns NTSYNC off for that launch." *Corrected 3 Dec 2026 (chain D13.49, D17.24):* true of #2548 and of a build of `645da3f`; #2555 and #2558 (3 Dec), in `f674209`, where the tag points now, and in the prerelease's APK, keep userspace ntsync on.
- FEX wiki: "The game hooks dxgi vtable functions and tries to patch them. Needs vkd3d-proton changes. Which makes it not work in arm64ec Wine."
- FEX wiki: "Fully emulating Wine can work around the problem."
- Android Authority: "These controls work on Samsung Galaxy devices as well as AYN and Retroid handhelds."

## Measurement tables

All rows: GameNative play-session telemetry, 180 days to 1 Dec 2026, snapshot generated 1 Dec 2026. Settings, caps, cooling, session length and Android version are not published. "-" means no median shown.

### GTA V Legacy (Steam 271590), Snapdragon 8 Elite / Adreno 830 devices

| device | verdict | sessions | playable | median FPS |
|---|---|---|---|---|
| AYN Odin3 | Works | 2,272 | 70% | 36 |
| Samsung Galaxy S25 Ultra | Unreliable | 490 | 63% | 31 |
| **Samsung Galaxy Z Fold7** | Unreliable | 219 | 67% | 32 |
| nubia NX789J | Unreliable | 213 | 54% | 44 |
| HONOR Magic V5 | Great | 161 | 83% | 31 |
| Samsung Galaxy S25 | Unreliable | 120 | 50% | 30 |
| Samsung Galaxy S25+ | Unreliable | 52 | 58% | 32 |
| OnePlus PLQ110 | Great | 51 | 80% | 54 |
| Lenovo TB322FC | Great | 50 | 78% | 35 |
| Samsung Galaxy S25 Edge | Great | 46 | 89% | 46 |
| AYANEO Pocket FIT Elite | Unreliable | 43 | 63% | 32 |
| Xiaomi 2510DPC44G | Unreliable | 42 | 60% | 52 |
| AYN Odin3 Portal | Great | 39 | 77% | 31 |
| OnePlus Pad 3 | Unreliable | 38 | 53% | 31 |
| nubia NX799J | Works | 37 | 70% | 63 |
| Xiaomi 15 | Unreliable | 24 | 38% | - |
| Xiaomi 25091RP04G | Unreliable | 22 | 55% | 32 |
| HONOR Magic7 Pro | Unreliable | 20 | 20% | - |
| OnePlus Pad 2 Pro (listed in Chinese) | Great | 18 | 72% | 29 |
| Lenovo TB522FU | Great | 16 | 81% | 56 |
| Samsung SM-F968N | Great | 16 | 81% | 42 |
| OnePlus 13 | Unreliable | 15 | 33% | 53 |
| OnePlus 13s | Works | 15 | 53% | 20 |
| HONOR Magic7 | Unreliable | 15 | 33% | - |
| Poco F7 Ultra | Broken | 14 | 14% | - |
| ZTE NP05J | Works | 12 | 58% | - |

Comparison rows from other GPUs on the same page: AYN Thor (Adreno 740) 3,737 sessions, 67%, 34 FPS; Samsung SM-S948B (Adreno 840) 540, 57%, 37; Samsung SM-S948U1 (Adreno 840) 129, 67%, 30; Xiaomi 2512BPNDAG (Adreno 840) 156, 92%, 30; Samsung SM-F971U1 (Adreno 840) 60, 78%, 31; nubia NX809J (Adreno 840) 375, 68%, 52.

### GTA V Enhanced (Steam 3240220), Adreno 830 devices

| device | verdict | sessions | playable | median FPS |
|---|---|---|---|---|
| AYN Odin3 | Unreliable | 412 | 58% | 57 |
| Samsung Galaxy S25 Ultra | Unreliable | 193 | 56% | 59 |
| Samsung Galaxy S25+ | Unreliable | 108 | 62% | 78 |
| nubia NX789J | Unreliable | 82 | 52% | 53 |
| OnePlus PLQ110 | Unreliable | 69 | 41% | 38 |
| **Samsung Galaxy Z Fold7** | Works | 67 | 57% | 108 |
| OnePlus Pad 3 | Works | 60 | 65% | 42 |
| Lenovo TB322FC | Unreliable | 48 | 33% | 119 |
| Xiaomi 2510DPC44G | Unreliable | 33 | 45% | - |
| ZTE NP05J | Unreliable | 33 | 55% | 63 |
| AYANEO Pocket FIT Elite | Unreliable | 32 | 56% | 53 |
| Samsung Galaxy S25 Edge | Unreliable | 32 | 31% | - |
| HONOR Magic V5 | Unreliable | 32 | 50% | 47 |
| HONOR Magic7 Pro | Works | 32 | 69% | 34 |
| nubia NX799J | Unreliable | 31 | 58% | 55 |
| Samsung Galaxy S25 | Works | 13 | 85% | - |
| realme GT 7 Pro | Great | 13 | 92% | 29 |
| Samsung SM-F968U1 | Works | 9 | 78% | - |
| Xiaomi 15 | Works | 9 | 67% | - |
| OnePlus 13 | Works | 8 | 63% | - |

### FEXCore presets (FEXCorePresetManager.java, master)

| preset | TSOENABLED | VECTORTSO | MEMCPYSETTSO | HALFBARRIERTSO | X87REDUCEDPRECISION | MULTIBLOCK | extra |
|---|---|---|---|---|---|---|---|
| Stability | 1 | 1 | 1 | 1 | 0 | 0 | |
| Compatibility | 1 | 1 | 1 | 1 | 0 | 1 | |
| Intermediate (default) | 1 | 0 | 0 | 1 | 1 | 1 | |
| Performance | 0 | 0 | 0 | 0 | 1 | 1 | |
| Extreme | 0 | 0 | 0 | 0 | 1 | 1 | FEX_SMALLTSCSCALE=1, FEX_VOLATILEMETADATA=1 |
| Denuvo | 0 | 0 | 0 | 0 | 1 | 1 | Extreme plus FEX_SMCCHECKS=full, FEX_HIDEHYPERVISORBIT=1 |

All variable names carry the prefix FEX_ and the suffix shown (for example FEX_TSOENABLED, FEX_VECTORTSOENABLED, FEX_MEMCPYSETTSOENABLED, FEX_HALFBARRIERTSOENABLED). Per-container fields "TSO Mode", "x87 Mode" and "Multiblock" also exist.

### Adaptive cap ladder (AdaptiveFpsCap.kt, master)

| user cap (FPS limiter) | rungs |
|---|---|
| 60 | 60, 45, 30 |
| 45 | 45, 34, 23 |
| 40 | 40, 30, 20 |
| 36 | 36, 27 |
| 30 | 30, 23 |

Constants: DEFICIT_FPS_MARGIN 3 fps, CYCLES_BEFORE_STEP 30, HEADROOM_CYCLES_BEFORE_PROBE 60, PROBE_WATCH_CYCLES 15, PROBE_GRACE_CYCLES 3, HEADROOM_FPS_MARGIN 1 fps, MIN_CAP_FPS 20, BACKOFF_CYCLES 300/600/1200, CYCLES_PER_MINUTE 60. Rungs computed by me from ladderFor().

## Levers

| lever | how to apply it on a Fold 7 | expected effect on a 30 fps floor | grade | risk |
|---|---|---|---|---|
| Use a build that contains PR #2520 | No release has it. Options are a master build or waiting for the next release. *Corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), section 3):* v1.4.2-prerelease (tagged 2 Dec at `645da3f`) has it; no stable release does yet | Stability on Android 17 only; no fps change | read-in-source-or-docs | The fix is untested on Android 17; Turnip loading on Android 17 is unverified |
| Switch the adaptive cap on by hand | In the app's "Power Control" panel: "In-Game Power Control" on, then "Automatic FPS reduction" on (exact menu path not verified) | Falls to the next rung instead of oscillating when the game misses the cap for about 30 s | read-in-source-or-docs | Verified by the project only on Retroid Pocket 6; whether it runs when the Samsung SDK fails to load is unknown |
| Pick the cap so that a rung lands on 30 | "FPS limiter", "Target FPS" 40 gives rungs 40/30/20; 60 gives 60/45/30; 30 gives 30/23 | With 40 the first fallback is exactly 30; with 30 the only fallback is 23, below the floor | inferred (from AdaptiveFpsCap.kt) | A 40 cap makes more heat early in the session than 30; 40 paces evenly only at 120 Hz |
| Check that the Samsung Performance SDK loaded | Logcat tag SamsungPerformanceDriver: "Samsung Performance SDK initialized successfully" or "Samsung Performance SDK not available" | None by itself; decides whether CPU/GPU/bus levels 0-4 exist at all | read-in-source-or-docs | The manifest has no uses-native-library entry; on a targetSdk 36 build the load can fail silently |
| A/B Samsung CPU/GPU/bus levels | Power Control profile: min/max CPU level, min/max GPU power, min/max RAM level (0-4) | Unknown; a lower GPU or CPU maximum may slow heat build-up | read-in-source-or-docs | No published mapping of levels to clocks; untested on SM8750 |
| Keep 1280x720 and upscale | Container screen size 1280x720. *Corrected 3 Dec 2026 ([GameNative 02](../../gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 3):* a new container starts at 1280x720 only when GameNative was started on the cover screen; started on the inner screen it should get 1280x960 [inferred]. Check **Screen Size** (the game's menu › **Edit container** › General) and set 1280x720. Gamescope tab "Scaling Filter" FSR or SGSR, or quick menu "Screen Effects" FSR | Lower GPU load than native resolution; size of gain not measured | read-in-source-or-docs | Softer image; Gamescope options apply at next launch |
| A/B display server | Container "Display Server": Gamescope (default) or X11; on X11 try "Compatibility Mode" off | Unknown; release notes claim low latency and less memory and CPU for Gamescope, no numbers | read-in-source-or-docs | Compatibility Mode off can give inverted colors or crashes |
| A/B graphics driver | "Graphics Driver Version": Turnip Gen8 V30 (default) against Gen8 V38, V37, V34, Turnip v27.0.0-R1 or MrPurple T30. *Corrected 3 Dec 2026 ([Adreno 830 report](../../adreno-830/README.md), section 3.2; [Turnip track 03](../../turnip-adreno830/03-community-builds.md), section 6):* drop Turnip v27.0.0-R1: its own label reads "27.0.0-1 for a6xx/a7xx". The planned A/B is V30 against a Banners-Turnip "Banners-AIO" zip dated 24 Nov or later, imported, with StevenMXZ's Turnip v27.0.0-R3 as second choice ([Turnip track 06](../../turnip-adreno830/06-test-plan.md)) | Unknown; no Fold 7 or GTA V measurement found | read-in-source-or-docs | Newer Turnip builds can regress; on Android 17 any custom driver depends on PR #2520 |
| A/B DXVK | DX Wrapper version: 2.4.1-gplasync (default) against DXVK 3.1.1 or DXVK-GPLASYNC 2.7.1-1 | Unknown; DXVK 3.2 cannot be tested because it is not offered | read-in-source-or-docs | Losing the async patch can add shader-compile hitches |
| A/B FEXCore preset | "FEXCore Preset": Intermediate (default) against Performance or Extreme | Less CPU translation overhead with TSO off; size not measured for GTA V | read-in-source-or-docs | TSO off can crash or corrupt multithreaded games |
| Turn on FEX code caches | Settings: "Use FEX code caches (experimental)" on; needs "Upload FEX code data" on | Fewer JIT hitches and less CPU after the first sessions; not measured | read-in-source-or-docs | Uploads code data; a few hundred MB per game; extra launch step; rebuilt when the FEX version changes |
| Keep shared shader caches | Settings: leave "Upload shader caches" on | Fewer shader-compile stutters (dips below 30) in early sessions | read-in-source-or-docs | Uploads recorded pipelines |
| Try a known or community config | The "use known config" action named in the release notes; "Community configs" sorted by "Same device" | Unknown; brings a setup other Fold 7 owners rated | read-in-source-or-docs | A config can pin old components |
| Let Optimize tune, goal "Power and heat" or "Performance" | Optimize, offered after a session; needs an account; limited free trial | Automated steps including a held frame rate; judged on 10-minute runs | read-in-source-or-docs | Server-driven, sends config and clock data; paid beyond the trial |
| Leave frame generation off for the floor | LSFG-VK tab: "Enable LSFG-VK frame generation" off | LSFG adds displayed frames, not rendered ones, and costs GPU time | inferred (from the limiter text) | With LSFG on, HUD and database numbers stop meaning rendered frames |
| For Enhanced that will not start on ARM64EC | Container Wine version "Proton 11.0-2 x86-64" (whole Wine under FEX), or on master the experimental x86-64 process switch with Proton 11.0-3. *Corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), section 3):* the switch is no longer master-only: it ships in v1.4.2-prerelease (tagged 2 Dec at `645da3f`) as **Enable anti-cheat**; v1.4.1 does not have it. *Corrected 3 Dec 2026 (GameNative's `BionicProgramLauncherComponent.java`, `GlibcProgramLauncherComponent.java` and `EmulationTab.kt` at `14c5905`, which is 1.4.1, and at `f674209`; chain C13.10):* the whole Wine is not under FEX but under Box64: GameNative starts an x86-64 Wine as `box64 <wine command>`, in a Bionic container and in a Glibc one, and in a Bionic container the Emulation tab locks both Emulator fields to Box64 for it. FEX plays no part there; FEX runs a whole x86-64 Wine only for the switch's programs, through its Linux frontend | Makes the game start, at a CPU cost that lowers the frame rate; not measured | inferred (from the FEX wiki and PR #2548) | Slower; the switch turns NTSYNC off and was tested on an Odin 3 only. *Corrected 3 Dec 2026 (chain D17.24):* NTSYNC off only in builds from before #2555, such as `645da3f`; the prerelease's APK (`f674209`) keeps userspace ntsync on in this mode |
| Lower-CPU audio (master only) | Container audio driver "GNAudio" | Small CPU saving claimed in PR #2476; not measured | read-in-source-or-docs | New on 30 Nov; not in a release. *Corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), section 3):* in v1.4.2-prerelease (2 Dec), Bionic containers only |

## Contradictions with the earlier reports

- Digest: "Turnip Gen8 V30 as the default driver". Confirmed in source, but the manifest also offers Turnip Gen8 V34, V37 and V38 and Turnip v27.0.0-R1 (v1.4.0 notes, PR #2343). The earlier reports did not list these as A/B candidates. *Corrected 3 Dec 2026 ([Adreno 830 report](../../adreno-830/README.md), section 3.2):* R1 is not a candidate for this phone: its own label reads "27.0.0-1 for a6xx/a7xx".
- Digest: A/B "DXVK version" with DXVK 3.2 "once offered". As of 2 Dec the newest DXVK in the manifest is 3.1.1; 3.2 is not offered. VKD3D 3.1 (a GameNative build, "3.1-gn1") is offered while the default stays 2.14.1.
- Digest: "FEX 2611-gn-x". Now exact: v1.4.1 notes name 2611-gn-8; master made gn-10 and then gn-11 the default for new containers on 1 Dec.
- Digest: GameNative "already has" an adaptive cap. True, but on a Fold 7 it is off by default together with power control, because the device gate lists only Retroid Pocket 6 and Nova. The earlier reports did not say this.
- Report 11 (D14a, E7): "a default of all cores but the 2 slowest". The defaults read today (PrefManager.cpuList and Container.getFallbackCPUList) are all cores for 64-bit and the upper half for 32-bit. The earlier wording may come from a launch-time path that I did not read; it was not found in these two files.
- Report 11: "Whether upstream GameNative declares it was not verified" (uses-native-library for the Samsung SDK). Verified: not declared in app/src/main/AndroidManifest.xml on master. New nuance: the legacy flavor targets SDK 28, where the declaration rule quoted in kit patch 0002 does not apply; the modern flavor targets SDK 36, where it does.
- Report 11 (section 6, item 9) says to "keep GameNative's caches local-only". The app has no local-only mode: in source the code cache is forced off whenever "Upload FEX code data" is off. The kit's patch 0003, which turns the upload off by default, therefore also turns the code cache off (its own commit message says so). A local-only cache needs a code change, not a setting.
- Digest: Fold 7 Enhanced "57 sessions, 56% playable and an unreliable 148 fps median". Now 67 sessions, 57%, median 108 FPS. A swing from 148 to 108 with 10 more sessions confirms that this median is unstable. Legacy moved from 217 to 219 sessions with the same 67% and 32 FPS.
- Digest: Enhanced through VKD3D-Proton "may be the edition that can actually start". The FEX wiki says Enhanced does not work in arm64ec Wine (vtable patching) and that fully emulated Wine is the workaround. GameNative's default container is ARM64EC, so the default path is the one the wiki calls broken; the database still shows 57% of Fold 7 sessions playable, so some configuration works. Which one is not known.

## Dead ends

- gamenative.app/compatibility (user-submitted configs with notes and settings) is a script-driven search form; the static page has no data, no per-game link and no visible API. The most common working configuration for GTA V was not obtained.
- gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/samsung-galaxy-z-fold7/ returns HTTP 404; only the Legacy title has a Fold 7 page.
- The "How these numbers work" section does not say whether menu time, loading screens or frame-generated frames count toward the median FPS.
- github.com/utkarshdalal/GameNative/compare/v1.4.1...master did not render a commit list. The commit feed holds only the last 20 commits (back to 28 Nov 01:59 UTC), so commits between 25 Nov and 28 Nov were seen only through PR numbers (#2507, #2509, #2512, #2515, #2519, #2520).
- The live commits page fell back to a May 2026 archive copy; use the Atom feed instead.
- Tracker search "GTA V": 18 results, all pull requests about the Rockstar launcher stand-in. No issue or discussion about GTA V frame rate, stutter, memory, an Adreno 830 crash, or "Activation Required" was found.
- No maintainer statement about expected GTA V performance on Snapdragon 8 Elite was found.
- PR pages #2363, #2356, #2519, #2099 and #2538 returned commit titles but not their descriptions.
- Web search found no GameNative coverage dated December 2026 at Android Authority or Notebookcheck, and no public summary of the project's Discord.
- Android Authority's 19 Aug 2026 article does not say whether root is needed or what a Galaxy phone can set; its author saw the feature on a Retroid Pocket G2 only.
- The session's direct fetch tool cannot resolve gamenative.app; the OpenResearch reader can. It rate-limits after parallel calls.

## Open questions

1. Is the GitHub "Standard build" APK the legacy flavor (targetSdk 28) or the modern flavor (targetSdk 36)? This decides whether the Samsung Performance SDK can load without a manifest declaration.
2. On a Fold 7 with One UI 9, does SPerf.initialize succeed for a third-party app, and what clocks do CPU, GPU and bus levels 0-4 map to?
3. Does "Automatic FPS reduction" run when no supported power driver is present, or only with a working driver?
4. Does the crash that PR #2520 fixes occur on the Fold 7's Android 17 build (it depends on the layout of libdl.so), and does Turnip load there after the fix?
5. Do the database medians count LSFG frames, menus or the launcher? Why is the Fold 7 Enhanced median 108 FPS when the S25 Ultra shows 59?
6. Which configuration do the playable Fold 7 Enhanced sessions use: ARM64EC or x86-64 Proton, and which VKD3D build?
7. What does GTA V's "known config" contain for Adreno 830, and does it carry a frame cap?
8. Does GTA V Enhanced need a shader model above the default VKD3D_SHADER_MODEL=6_0?
9. When does the next release ship with PR #2520, FEX 2611-gn-11 and GNAudio?
   *Corrected 3 Dec 2026 ([GameNative 01](../../gamenative/01-builds-and-versions.md), sections 1 and 3):* partly answered: v1.4.2-prerelease, tagged on 2 Dec (`645da3f`), carries #2520, GNAudio (#2476) and FEX 2611-gn-13 as the default for new containers; a stable 1.4.2 has no published date.

## Sources

- GameNative releases feed, read 2 Dec 2026: https://github.com/utkarshdalal/GameNative/releases.atom
- GameNative release notes: v1.4.1 (25 Nov 2026) https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1 ; v1.4.1-prerelease (19 Nov 2026) https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1-prerelease ; v1.4.0 (6 Nov 2026) https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0 ; v1.4.0-prerelease (22 Oct 2026) https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0-prerelease ; v1.3.0 (14 Oct 2026) https://github.com/utkarshdalal/GameNative/releases/tag/v1.3.0 ; v1.2.1 (13 Sep 2026) https://github.com/utkarshdalal/GameNative/releases/tag/v1.2.1 ; v1.2.0-prerelease (19 Aug 2026) https://github.com/utkarshdalal/GameNative/releases/tag/v1.2.0-prerelease
- GameNative master commit feed (28 Nov - 1 Dec 2026): https://github.com/utkarshdalal/GameNative/commits/master.atom
- Pull requests: #2520 https://github.com/utkarshdalal/GameNative/pull/2520 ; #2550 (1 Dec 2026) https://github.com/utkarshdalal/GameNative/pull/2550 ; #2548 (1 Dec 2026) https://github.com/utkarshdalal/GameNative/pull/2548 ; #2538 (30 Nov 2026) https://github.com/utkarshdalal/GameNative/pull/2538 ; #2484 (22 Nov 2026) https://github.com/utkarshdalal/GameNative/pull/2484 ; #2363 (11 Nov 2026) https://github.com/utkarshdalal/GameNative/pull/2363 ; #2356 (7 Nov 2026) https://github.com/utkarshdalal/GameNative/pull/2356 ; #2519 (26 Nov 2026) https://github.com/utkarshdalal/GameNative/pull/2519 ; #2099 (9 Oct 2026) https://github.com/utkarshdalal/GameNative/pull/2099
- Tracker searches (2 Dec 2026): https://github.com/utkarshdalal/GameNative/issues?q=GTA+V+sort%3Aupdated-desc ; https://github.com/utkarshdalal/GameNative/pulls?q=is%3Apr+%28GTA+OR+Rockstar%29+sort%3Aupdated-desc
- GameNative source on master, read 2 Dec 2026 (all under https://raw.githubusercontent.com/utkarshdalal/GameNative/master/): app/src/main/res/values/strings.xml ; app/src/main/java/com/winlator/core/DefaultVersion.java ; app/src/main/java/com/winlator/fexcore/FEXCorePresetManager.java ; app/src/main/java/app/gamenative/utils/ContainerUtils.kt ; app/src/main/java/com/winlator/container/Container.java ; app/src/main/java/com/winlator/core/GPUInformation.java ; app/src/main/java/app/gamenative/powercontrol/autotuning/AdaptiveFpsCap.kt ; app/src/main/java/app/gamenative/powercontrol/autotuning/DeviceGate.kt ; app/src/main/java/app/gamenative/powercontrol/drivers/SamsungPerformanceDriver.kt ; app/src/main/java/app/gamenative/PrefManager.kt ; app/src/main/AndroidManifest.xml ; app/build.gradle.kts ; manifest.json
- GameNative compatibility database (snapshot 1 Dec 2026): https://gamenative.app/will-it-run/ ; https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/ ; https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/ ; https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/ ; https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ ; https://gamenative.app/compatibility/
- FEX-Emu wiki, Grand Theft Auto V Enhanced (undated; test entry FEX-2603-93): https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced
- athei/mach9 issue #260 (30 Nov 2026): https://github.com/athei/mach9/issues/260
- Android Authority, "GameNative now lets you adjust CPU, GPU clock speeds on Galaxy devices" (19 Aug 2026; Internet Archive copy of 16 Nov 2026): https://www.androidauthority.com/gamenative-update-cpu-gpu-controls-3700303/
- Repository files: research/11-claude-fact-check-of-gemini-f7rk-unified.md (30 Nov 2026); kit/gamenative/patches/0002-Declare-Samsung-s-Performance-SDK-library-for-Samsun.patch (30 Nov 2026)
- Snippet-only leads, not opened: Tom's Hardware on GameNative multi frame generation; androidpctv.com on GameNative 1.4.1; PhoneArena interview with GameNative's author.

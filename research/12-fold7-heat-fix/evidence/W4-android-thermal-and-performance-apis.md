# Evidence W4: Android thermal and performance APIs

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W4-1 | Headroom = (T - (T_severe - 30)) / 30 in the thermal HAL's degrees; 0.1 is 3 degrees. Like for like, the pace lines fell from 1.13 to 1.05 in about 1.8 minutes (17 s to 123 s): 2.4 degrees, about 1.3 degrees a minute, then flat for the last 26 s. The 1.16 at launch is a 10-second forecast call and is not comparable. The vendor HAL may supply the forecast on Android 16. | read in source | Android general (formula read in AOSP android16-release; Samsung could patch it). Fold 7 direct for the log's numbers; the degree conversion is my arithmetic. | corrected | — |
| W4-2 | Android's guidance says apps should cut power at MODERATE and that CRITICAL means lowest capacity. On this Fold 7 the caps moved within status 4 (CPU 1.0 to 2.0 GHz), and status 2 already capped CPU near 1.4 GHz and GPU at 525 MHz. So MODERATE is not a safe state here: the 30-minute target most likely needs status 0 or 1, to be confirmed by measurement. | documented | Android general | corrected | — |
| W4-3 | On Android the runner only shows heat and slows shader builds; its 30 fps thermal cap is iOS code. Google's ADPF sample drops to 30 fps at status MODERATE. Google's Unreal plugin steps quality down at headroom 0.75, 0.85 and 0.95. Samsung's own sample sets 60, 30 and 15 fps for no warning, throttling imminent and throttling. Netmarble found resolution the strongest lever on heat. | read in source | Android general (Google and Samsung sample code); our build (runner source). The thresholds are sample defaults, not tuned for the Fold 7. | confirmed | Add an Android thermal governor to our build: poll headroom, step down near 0.85 and 0.95 (compile threads first, then 3D resolution, then cap 30 to 20), and step back up only after 30 to 60 s cooler. |
| W4-4 | One hobby project reports S25 Ultra skin thresholds of 40 / 42 / 45 / 47 C (headroom 0.83 / 0.90 / 1.00 / 1.07). The Fold 7 probably differs or adds hysteresis, because status 4 persisted at headroom 1.04-1.05. Using the current reading (1.13), the start would be about 48.9 C on that scale. Only `dumpsys thermalservice` on the phone settles it. | user reports | same chip (Snapdragon 8 Elite / Adreno 830), Samsung One UI: Galaxy S25 Ultra, from a hobby project's patch notes. Not verified for the Fold 7; the headroom values are my conversion. | corrected | — |
| W4-5 | Performance hints lower clocks as well as raise them. Google: hints help "lower the clocks quickly when the workload is complete". Pixel's Power HAL lowers a session's boost when reports are under target. Upstream measured it on an Odin 3 (same chip, same game): light reports walked the system's GPU cap from 734 to 389-525 MHz in a menu; CPU-only reports let the CPU fall to 1996 MHz (20-24 fps). | measured | same chip (Snapdragon 8 Elite / Adreno 830): upstream's own measurement on an AYN Odin 3, 6 runs, sysfs sampled once a second. Samsung's Power HAL on the Fold 7 is not verified. | confirmed | Keep the hint session, and keep 'Keep GPU clock up' off (upstream: its cost is heat). Never under-report: a report must cover the frame's whole critical path. Confirm Samsung's behaviour on the Fold 7 by A/B. |
| W4-6 | In menus and the opening (30 fps held) every hint report read exactly on target, so the session could never see slack. In the 3D scene at 3-5 fps the reports read 6 to 10 times over the 33.3 ms target, asking for more clock while the phone was at status 4. The reports never said 'ahead of target' at any point. | read in source | Fold 7 direct (session log) and our build (runner source). The span mode is marked "Not phone-checked" upstream. | corrected | — |
| W4-7 | The Fold 7 reported its own ADPF support in the log: "sessions 1, power efficiency 1, surface binding 0, graphics pipeline 0, auto CPU 0, auto GPU 0". Android 16's new session modes are absent. Hint sessions and Android 15's power-efficiency mode ("prefer power saving over performance, great for long-running background workloads") are offered, though the framework assumes that mode for an older Power HAL, so its effect is unproven. | measured | Fold 7 direct (the app's APerformanceHint_isFeatureSupported query, printed in the session log). What Samsung's Power HAL does with the mode is unverified. | confirmed | Put the four prewarm/compile threads in their own hint session with setPreferPowerEfficiency(true) and measure CPU clocks, heat and compile time. Spend nothing on graphics-pipeline or auto timing for this phone. |
| W4-8 | The runner votes with FIXED_SOURCE, which AOSP's compositor does not spare from touch boost; DEFAULT is the value for games. The panel read about 120 Hz in 8 of 15 gameplay lines, but four follow the unfold to the main screen and two a swapchain re-make, so touch boost is plausible, not shown. The panel power saving is unquantified for the Fold 7. | inferred | Android general (AOSP rule and NDK text read in source); Fold 7 direct for the log. Whether Samsung's compositor follows the AOSP rule, and whether the player used touch controls, is not verified. Power figure: Galaxy S21 Ultra, 2021. | corrected | — |
| W4-9 | Android 16 has per-game overrides (`cmd game set --downscale 0.3-0.9 --fps N <package>`), but only for apps declared android:appCategory="game". Google quotes up to 30% GPU power saved by downscaling and up to 50% by an fps limit. One user's test on a Samsung (Galaxy A54, One UI 7) found the downscale accepted but not applied. Samsung's supported route is Game Booster's per-game FPS and resolution. Our manifest's category is unverified. | read in source | Android general (AOSP android16-release source and Google docs). Samsung One UI general for the single user report (different chip, One UI 7) and the Samsung support page. Not verified on the Fold 7. | confirmed | Run `adb shell cmd game list-modes dev.nxnative.android.f7`. Keep the runner's own resolution and frame cap as the main levers, try Game Booster's per-game FPS and resolution as a second layer, and do not depend on `cmd game`. |
| W4-10 | Published cases agree on the levers. Gameloft's 30 fps battery mode cut power "by up to 70%" with "35% longer play time". Kakao's six-step fidelity ladder raised FPS stability from 75% to 96% and moved throttling from 16 to 22 minutes. MediaTek's demo used 12% less power. Netmarble kept headroom under 1.0 with dynamic resolution and a 30 fps floor. Google says to test 15 minutes or longer. | documented | other (other games, phones and chips; vendor and Google success stories, methods mostly not stated) | confirmed | Expect the large gains from the frame cap and 3D resolution, not from hints alone. Prove the fix with 30-minute runs from a cool start, logging fps, status, headroom and clocks. |
| W4-11 | Android 16 adds a headroom listener (called on threshold crossings and threshold changes; repeats held back 5 s unless headroom moved 0.03; forecast 10 s ahead), lets thresholds change at run time, and adds optional CPU and GPU headroom queries (0-100). Polling rules: a forecast needs three one-per-second samples, samples are dropped after 10 s without a call, forecastSeconds must be 0-60, Java returns NaN under 500 ms. | read in source | Android general (NDK reference and AOSP android16-release). On the Fold 7 the native call every 5 s returned a number in all 26 pace lines; CPU/GPU headroom support there is unknown. | confirmed | Poll AThermal_getThermalHeadroom(10) every 2 to 5 s from one thread, keep a status listener, and add the API 36 headroom listener when present. Treat NaN as 'no reading', never as cool. |
| W4-12 | Heat and hints can be read and tested without root: `dumpsys thermalservice` (temperatures, status, thresholds), `cmd thermalservice headroom N`, `dumpsys performance_hint` (sessions, target, power-efficient flag). `cmd thermalservice override-status N` only changes what Android tells apps ("sets and locks the thermal status"); temperatures and clock caps stay. It is a way to test our governor, not a fix: it would blind the app while the hardware keeps throttling. | read in source | Android general (AOSP android16-release). `dumpsys thermalservice` over adb is also shown working on a Samsung One UI 7 phone in one user report. The `performance_hint` service name was not re-read or tried on the phone. | confirmed | Add these commands to the test kit: capture thermalservice and performance_hint before and after each run (confirm the hint service's name with `service list`), and use override-status 2 or 3, then reset, to test the governor on a cool phone. |

## Sources and re-check notes

**W4-1**

- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java (AOSP android16-release, read 2026-12-02): "private static final float DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f;" and "// headroom to temperature conversion: 3C every 0.1 headroom difference"
- https://developer.android.com/ndk/reference/group/thermal (read 2026-12-02): "Values may exceed 1.0, but there is no implied mapping to specific thermal levels beyond that point."
- session log:123 "throttle red: thermal status 4, headroom 1.16"; line 1574 "thermal 4, headroom 1.04"
- https://source.android.com/docs/core/power/thermal-mitigation (read 2026-12-02): "The temperature value returned from a sensor reading doesn't have to be the actual temperature, as long as it accurately reflects the corresponding severity threshold."
- Re-check (corrected): Formula confirmed in AOSP android16-release ThermalManagerService: "DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f", "3C every 0.1 headroom difference"; NDK: "Values may exceed 1.0". The cooling rate is wrong: 1.16 is the Java overlay's getThermalHeadroom(10) (Overlay.java:157), pace lines use AThermal_getThermalHeadroom(mgr, 0); the session was 149 s, not 4.5 min; the last pace line (log:1590) reads 1.05. Grade: read-in-source; Android general, Fold 7 direct for the log.
  - https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java
  - https://developer.android.com/ndk/reference/group/thermal
  - session log:484,1590
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:157

**W4-2**

- https://source.android.com/docs/core/power/thermal-mitigation (read 2026-12-02), table 'Use thermal status codes': "THERMAL_STATUS_MODERATE ... Thermal mitigation impacts foreground activities, so apps should reduce power immediately." and "THERMAL_STATUS_CRITICAL ... The device thermal mitigation software has placed all components to run at their lowest capacity."
- https://developer.android.com/games/optimize/adpf/thermal (read 2026-12-02): "Once the device overheats, the workload must drop below the sustainable performance level in order to dissipate heat."
- session log:484 "thermal 4, headroom 1.13; CPU MHz 960/960 1017/1017; GPU MHz 160/160" (all 26 pace lines read thermal 4)
- Re-check (corrected): Both table quotes and the games-guide quote are verbatim (source.android.com thermal-mitigation; developer.android.com adpf/thermal, read 2 Dec 2026). But the table is "suggested ways to use the thermal status codes" for manufacturers, not Samsung's behaviour: in the log the CPU cap rose from 960/1017 to 1996/1958 MHz while status stayed 4, and the earlier status-2 run already had CPU near 1.4 GHz and GPU 525 MHz. Grade: documented; Android general.
  - https://source.android.com/docs/core/power/thermal-mitigation
  - https://developer.android.com/games/optimize/adpf/thermal
  - session log:484,1444

**W4-3**

- Banana Native F7 source: docs/reference/frame-rate.md:35 (section 'A thermally serious iPhone holds 30 fps'): "while the device is serious or worse, `fps_step_cap` holds 30 fps"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:46 "red: thermal status MODERATE or worse" (a dot only); LayerGuard.java:119 "static final float HEADROOM_WARM = 0.85f;" (shader build workers only)
- https://github.com/android/games-samples/blob/main/agdk/adpf/app/src/main/cpp/demo_scene.cpp lines 94-101 (read 2026-12-02): "// Set target frame rate to 30 FPS when the thermal status is 'moderate' or worse." "auto constexpr kThrottlingThreshold = 2;"
- https://github.com/android/adpf-unreal-plugin/blob/main/AndroidPerformance/Source/AndroidPerformance/Private/ADPFManager.cpp lines 399-416 (read 2026-12-02): "if(head_room < 0.75f) { ... target_quality_level = 3; } else if(head_room < 0.85f) { ... 2; } else if(head_room < 0.95f) { ... 1; } else { ... 0; }"
- https://developer.samsung.com/codelab/gamedev/adaptive-performance-unity.html (undated, read 2026-12-02): "case WarningLevel.ThrottlingImminent: Application.targetFrameRate = 30;" ... "case WarningLevel.Throttling: Application.targetFrameRate = 15;"
- https://developer.android.com/stories/games/netmarble-got-adpf (undated, read 2026-12-02): "resolution scaling had the most significant impact on GPU load and thermal output"
- Re-check (confirmed): All re-read. frame-rate.md:35 (iOS cap), hle_nvn.c:2043 "dm_thermal_now ... Default (Mac); overridden by iOS", LayerGuard.java:119 HEADROOM_WARM 0.85. games-samples demo_scene.cpp "kThrottlingThreshold = 2"; adpf-unreal-plugin saveQualityLevel 0.75/0.85/0.95; Samsung codelab 60/30/15; Netmarble quote verbatim. Caveat: Google's 0.85/0.95 heuristic is given for older devices; with the S25 Ultra list (LIGHT 0.83, MODERATE 0.90) those steps act after Samsung has started throttling. Grade: read-in-source; Android general, sample defaults.
  - https://raw.githubusercontent.com/android/games-samples/main/agdk/adpf/app/src/main/cpp/demo_scene.cpp
  - https://raw.githubusercontent.com/android/adpf-unreal-plugin/main/AndroidPerformance/Source/AndroidPerformance/Private/ADPFManager.cpp
  - https://developer.samsung.com/codelab/gamedev/adaptive-performance-unity.html
  - https://developer.android.com/stories/games/netmarble-got-adpf
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043

**W4-4**

- https://github.com/DeathThoughts/OneOS-test/pull/49.patch (commit 606e634, dated 2026-11-18, read 2026-12-02): "Samsung's thermal HAL in the guest lists SKIN hot thresholds [38, 40, 42, 45, 47, 60, 90] (diag_90_thermal.txt), so 47 C is its CRITICAL point"
- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java (read 2026-12-02): dump prints "Temperature static thresholds from HAL:" and "Temperature headroom thresholds:"; "if (severity == ThrottlingSeverity.SEVERE) { mHeadroomThresholds[severity] = 1.0f;"
- https://github.com/sodrooome/debloat-samsung-and-genshin README (tests dated 2026-10-25; Galaxy A54, One UI 7, no root): table row "`AP`, `SKIN`, `BAT` / `dumpsys thermalservice` / SoC, surface and battery temperature (°C)"
- Re-check (corrected): Quote is verbatim in the patch (commit 606e634, 18 Nov 2026): "SKIN hot thresholds [38, 40, 42, 45, 47, 60, 90] (diag_90_thermal.txt), so 47 C is its CRITICAL point". It is a hobby project's AI-written commit; the raw dump was not seen, and no second source was found. The log argues against a plain match: status 4 held at headroom 1.04-1.05, below that list's CRITICAL (1.067). A Galaxy A54 report shows status 4 with skin at most 46.2 C. Grade: user-reports; same chip, not Fold 7.
  - https://github.com/DeathThoughts/OneOS-test/pull/49.patch
  - https://raw.githubusercontent.com/sodrooome/debloat-samsung-and-genshin/main/README.md
  - session log:1464-1590

**W4-5**

- https://source.android.com/docs/core/perf/performance-hint-api (read 2026-12-02): "This helps the system ramp up more aggressively (improving performance) and lower the clocks quickly when the workload is complete (saving power usage)."
- https://android.googlesource.com/platform/hardware/google/pixel/+/refs/heads/android16-release/power-libperfmgr/aidl/PowerHintSession.cpp (read 2026-12-02): "int64_t error = ns_to_100us(actualDurationNanos - targetDurationNanos);" ... "next_min = std::max(static_cast<int>(uclampMinFloor), next_min);"
- Banana Native F7 source: docs/reference/frame-rate.md:579 "0.3 ms of GPU against 16.7 ms in a menu walked the cap down to level 9-12 (389-525 MHz) in 5 of 6 runs"; :580 "the session then let the replay's CPU drop to 1996 MHz and OoT ran at 20-24 fps in 6 of 6"; :581 "Its cost is heat"
- https://docs.qualcomm.com/bundle/publicresource/80-PK177-134/topics/google_adpf_and_qape.md ("Last Published: Nov 14, 2024"): "set_desired_content_rate(), based on the target work duration, this API will call for content rate." (Qualcomm's public mapping names no report call)
- Re-check (confirmed): source.android.com quote verbatim. Pixel PowerHintSession.cpp: PID on "actualDurationNanos - targetDurationNanos" clamps uclamp.min between floor and ceiling, so under-target reports only remove a boost. frame-rate.md:579-581 quotes verbatim (Odin 3: cap to "level 9-12 (389-525 MHz) in 5 of 6 runs"; CPU to 1996 MHz, 20-24 fps). The only evidence of a clock cap moving down is upstream's own measurement on a non-Samsung device. Qualcomm page not re-read. Grade: measured (upstream); same chip, not Samsung.
  - https://source.android.com/docs/core/perf/performance-hint-api
  - https://android.googlesource.com/platform/hardware/google/pixel/+/refs/heads/android16-release/power-libperfmgr/aidl/PowerHintSession.cpp
  - Banana Native F7 source: docs/reference/frame-rate.md:579

**W4-6**

- session log:484 "GPU clock floor KGSL 100 % (0); ADPF present period against 33.3 ms" (same text in all 26 pace lines)
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:101-104 "every report reads "exactly on target" whatever the work took ..., so the session can neither see slack to give back nor a frame it is about to miss"
- Banana Native F7 source: docs/env_switches.tsv:477 "ADPF reports each frame's span ... against p % of the game's shortest period (`DM_VK_GPU_FLOOR_PERIOD`) instead of the period against the period"; :562 "`33.3` the cap before 2026-11-05"
- Re-check (corrected): Pace-line text and the vka_perf.c:101-104 comment are verbatim. But the code reports `wd_total(w - w0)`, the wall time between two presents, against max(period, 1/cap) = 33.3 ms. That equals the target only while the game holds 30 fps. In the 3D scene (3-5 fps) each report was 200-350 ms against 33.3 ms: 6 to 10 times over target, a request for more clock. The claim's last sentence is wrong. Grade: read-in-source; Fold 7 direct.
  - Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:101
  - session log:484,1297
  - Banana Native F7 source: docs/env_switches.tsv:477

**W4-7**

- session log:172 "[dm] [vk] ADPF features: sessions 1,power efficiency 1,surface binding 0,graphics pipeline 0,auto CPU 0,auto GPU 0; report with GPU time yes"
- https://developer.android.com/about/versions/15/features (read 2026-12-02): "A power-efficiency mode for hint sessions to indicate that their associated threads should prefer power saving over performance, great for long-running background workloads."
- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/hint/HintManagerService.java (read 2026-12-02): "// Hal V5 has 1 mode which it assumes is supported, so we represent that by having the first bit set"
- https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/include/android/performance_hint.h (read 2026-12-02): "int APerformanceHint_setPreferPowerEfficiency(...) __INTRODUCED_IN(__ANDROID_API_V__);"; "void ASessionCreationConfig_setGraphicsPipeline(...) __INTRODUCED_IN(36);"
- https://android.googlesource.com/platform/hardware/google/pixel/+/refs/heads/android16-release/power-libperfmgr/aidl/PowerSessionManager.cpp (read 2026-12-02; Pixel only): setPreferPowerEfficiency re-applies uclamp with "config->mUclampMaxEfficientBase, config->mUclampMaxEfficientOffset"
- Re-check (confirmed): Log line 172 verbatim. Android 15 features quote verbatim ("On supported devices"). performance_hint.h API marks confirmed. HintManagerService: "Hal V5 has 1 mode which it assumes is supported ... supportInfo.sessionModes = 1". The log's pattern (power efficiency 1, all Android 16 modes 0) is exactly that fallback, so the mode is most likely assumed by the framework, not reported by Samsung. Pixel PowerSessionManager not re-read. Grade: measured (log) plus read-in-source; Fold 7 direct.
  - session log:172
  - https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/hint/HintManagerService.java
  - https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/include/android/performance_hint.h
  - https://developer.android.com/about/versions/15/features

**W4-8**

- Banana Native F7 source: dm/gfx/vk_android/vka_present.c:804 "set_rate(g_win, (float)fps, ANATIVEWINDOW_FRAME_RATE_COMPATIBILITY_FIXED_SOURCE)"
- https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/surfaceflinger/Scheduler/RefreshRateSelector.cpp (read 2026-12-02): "// This accounts for cases such as games that use `setFrameRate` with Default compatibility to limit the frame rate, which should not have touch boost." and "// Layers with ExplicitExactOrMultiple expect touch boost"
- https://developer.android.com/ndk/reference/group/a-native-window (read 2026-12-02): DEFAULT "This value should be used when displaying game content."; FIXED_SOURCE "This value should be used for video content."
- https://developer.android.com/reference/android/view/Window (read 2026-12-02): setFrameRateBoostOnTouchEnabled "Added in API level 35 ... When enabled, the frame rate will be boosted when a user touches the Window."
- session log:572 "window 30 fps, panel 30.17 Hz"; :1297 "window 30 fps, panel 120.72 Hz" (120 Hz at lines 1246, 1297, 1382, 1401, 1518, 1546, 1574, 1590)
- https://web.archive.org/web/20211221054527/https://www.anandtech.com/show/16469/investigating-the-galaxy-s21-ultra-display (AnandTech, 2021-02-02): "the 120Hz mode comes at a huge 300mW cost in baseline power"; 60 Hz "469 to 481mW" against 120 Hz "558mW" with the low-frequency drive working
- Re-check (corrected): vka_present.c:804 and both RefreshRateSelector quotes are verbatim; 8 of 15 gameplay lines at 120 Hz is right. But 4 of the 8 follow the unfold to the main screen (new swapchain, log:1469-1479), 2 follow a swapchain re-make (1234-1235), and only 2 are a jump with no swapchain event (1375). On-screen controls are logged as shown at line 1468. The Window API page and the AnandTech figure were not re-read (tool errors). Grade: inferred.
  - Banana Native F7 source: dm/gfx/vk_android/vka_present.c:804
  - https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/surfaceflinger/Scheduler/RefreshRateSelector.cpp
  - session log:1234,1375,1468,1478

**W4-9**

- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/app/GameManagerShellCommand.java (read 2026-12-02): "it must specify game category in the manifest as android:appCategory=\"game\""; "--fps: Integer value to set app to run at the specified fps, if supported. 0 to disable."
- https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions (read 2026-12-02): "Enabling resize can result in a reduction of up to 30% of GPU and 10% of overall system power usage."
- https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling (read 2026-12-02): "FPS throttling can result in up to a 50% GPU power reduction and a 20% system power reduction."
- https://github.com/sodrooome/debloat-samsung-and-genshin README section 8.6 (test dated 2026-10-25, Galaxy A54 SM-A546E, One UI 7): "Android accepted the command, but ... The game window was full size (2340 x 1080). It had no compatibility scale."
- https://www.samsung.com/uk/support/apps-services/updates-to-game-booster-settings-and-features-on-the-samsung-galaxy-devices/ ("Updated : 19th March, 2026"): "Customisation for individual games allows you to configure the game optimisation level, frames per second (FPS), screen resolution, and frame booster settings."
- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/hint/HintManagerService.java (read 2026-12-02): "case ApplicationInfo.CATEGORY_GAME -> tag = SessionTag.GAME;" (a declared game's hint sessions reach the vendor tagged GAME)
- Re-check (confirmed): GameManagerShellCommand (android16-release): "it must specify game category in the manifest as android:appCategory=\"game\""; set help text verbatim. Docs: "up to 30% of GPU and 10% of overall system power"; "up to a 50% GPU power reduction and a 20% system power reduction". A54 README section 8.6 verbatim (one game, One UI 7; the game may ignore it). Samsung page "Updated : 19th March, 2026" verbatim. No One UI 8 report found. The snapshot has no manifest. Grade: read-in-source; Android general.
  - https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/app/GameManagerShellCommand.java
  - https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions
  - https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling
  - https://raw.githubusercontent.com/sodrooome/debloat-samsung-and-genshin/main/README.md
  - https://www.samsung.com/uk/support/apps-services/updates-to-game-booster-settings-and-features-on-the-samsung-galaxy-devices/

**W4-10**

- https://developer.android.com/stories/games/gameloft-gamemode (undated, read 2026-12-02): "Battery mode reduced Asphalt 9's power consumption by up to 70%, resulting in 35% longer play time on average and a cooler device in the player's hand."
- https://developer.android.com/stories/games/kakaogames-adaptability (undated, read 2026-12-02): "FPS stability has increased from 75% to 96%."; "throttling happened after about 16 minutes of gameplay ... throttling doesn't occur until around 22 minutes"
- https://developer.android.com/stories/games/mediatek-adpf (undated, read 2026-12-02): "improved frame rates by 8.5fps, reduced power consumption by 12%, and enabled longer game sessions by 25 minutes or more"
- https://developer.android.com/stories/games/netmarble-got-adpf (undated, read 2026-12-02): "The thermal headroom value never exceeded 1.0"; "Netmarble set the minimum scalable FPS to 30"
- https://developer.android.com/games/optimize/adpf/best-practices-adpf (read 2026-12-02): "Ensure testing includes extended playtime (15+ minutes) to observe sustained load performance and thermal stabilization"
- Re-check (confirmed): Gameloft, Kakao, MediaTek and Netmarble quotes are verbatim on the undated developer.android.com story pages (read 2 Dec 2026). Nuances: Gameloft's Battery mode is a 30 fps cap plus removed ray tracing, depth of field and simpler shaders, "on some mobile devices"; Netmarble's headroom fell from 1.04 to 0.92. The best-practices page ("15+ minutes") was not re-read. Vendor success stories with unstated methods. Grade: documented; other devices.
  - https://developer.android.com/stories/games/gameloft-gamemode
  - https://developer.android.com/stories/games/kakaogames-adaptability
  - https://developer.android.com/stories/games/mediatek-adpf
  - https://developer.android.com/stories/games/netmarble-got-adpf

**W4-11**

- https://developer.android.com/ndk/reference/group/thermal (read 2026-12-02): AThermal_registerThermalHeadroomListener "Available since API level 36."; "Starting in Android 16, this polling API may return different results when called depending on the device."
- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java (read 2026-12-02): "HEADROOM_CALLBACK_MIN_INTERVAL_MILLIS = 5000", "HEADROOM_CALLBACK_MIN_DIFFERENCE = 0.03f", "DEFAULT_FORECAST_SECONDS = 10", "MINIMUM_SAMPLE_COUNT = 3", "INACTIVITY_THRESHOLD_MILLIS = 10000", "MAX_FORECAST_SEC = 60"
- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/core/java/android/os/PowerManager.java (read 2026-12-02): "private static final int MINIMUM_HEADROOM_TIME_MILLIS = 500;"
- https://developer.android.com/ndk/reference/group/system-health (read 2026-12-02): ASystemHealth_getGpuHeadroom "Each valid value ranges from [0, 100], where 0 indicates no more gpu resources can be granted." "ENOTSUP if API or requested params is unsupported."
- https://developer.android.com/games/optimize/adpf/thermal (read 2026-12-02): "If the initial value of GetThermalHeadroom() is NaN, the API is not available on the device"
- Re-check (confirmed): NDK thermal page: registerThermalHeadroomListener "Available since API level 36"; "Starting in Android 16, this polling API may return different results". ThermalManagerService constants all verbatim (5000 ms, 0.03f, 10 s, 3 samples, 10000 ms, 0-60). PowerManager.java (aosp-mirror android16-release): "MINIMUM_HEADROOM_TIME_MILLIS = 500". system-health page: [0, 100], ENOTSUP. Note the games guide still says no more than once every 10 seconds, for older devices. Grade: read-in-source; Android general.
  - https://developer.android.com/ndk/reference/group/thermal
  - https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/android/os/PowerManager.java
  - https://developer.android.com/ndk/reference/group/system-health

**W4-12**

- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java (read 2026-12-02): help text "override-status STATUS ... sets and locks the thermal status of the device to STATUS."; code "mIsStatusOverride = true; setStatusLocked(status);"; "Only shell is allowed to call thermalservice shell commands"; "headroom FORECAST_SECONDS ... gets the thermal headroom forecast in specified seconds"
- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/hint/HintManagerService.java (read 2026-12-02): dump prints "Hint Session Support: ", "Active Sessions:", "SessionTargetDurationNanos: ", "PowerEfficient: "
- https://github.com/sodrooome/debloat-samsung-and-genshin README (2026-10-25, Galaxy A54, One UI 7): "`thermal_status` / Same [dumpsys thermalservice] / Android thermal status. 0 is normal. 4 is critical"
- https://developer.samsung.com/codelab/gamedev/adaptive-performance-unity.html (undated, read 2026-12-02): "GPUWatch is a profiling tool for observing GPU activity in your app"
- Re-check (confirmed): ThermalManagerService: help text "sets and locks the thermal status of the device to STATUS", code "mIsStatusOverride = true; setStatusLocked(status);", "Only shell is allowed to call thermalservice shell commands", dump headings all verbatim. HintManagerService publishes Context.PERFORMANCE_HINT_SERVICE. Caveat: setStatusLocked notifies every status listener, system services included, so an override is not app-only; the headroom-thresholds dump line depends on a feature flag. Not tried on the Fold 7. Grade: read-in-source; Android general.
  - https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java
  - https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/hint/HintManagerService.java
  - https://raw.githubusercontent.com/sodrooome/debloat-samsung-and-genshin/main/README.md

## Found by the re-check

- In the 3D scene the hint session was asking for more clock, not less: vka_perf.c reports wall time between presents (200-350 ms) against a 33.3 ms target, 6 to 10 times over. Honest reports can only save heat where frames are light (menus, loading); read-in-source, vka_perf.c vka_perf_frame.
- The Fold 7's ADPF feature line matches the framework's fallback for a Power HAL at version 5, which also sets headroom.isCpuSupported and isGpuSupported to false. Android 16's CPU and GPU headroom queries are therefore most likely unsupported on this phone (inferred from AOSP HintManagerService android16-release).
- Sample thresholds 0.85 and 0.95 sit above the S25 Ultra list's LIGHT (0.83) and MODERATE (0.90). A governor using them would act after Samsung has begun throttling. The first step should be below the phone's own LIGHT headroom value, read from dumpsys thermalservice (inferred).
- A Galaxy A54 report (One UI 7, 25 Oct 2026) shows a clip-on cooler held skin at 44.6 C and status 3, against 46.2-46.7 C and status 4 without it, with big-core caps down to 533-960 MHz. Samsung's critical point there is below 47 C (user report, github sodrooome/debloat-samsung-and-genshin README section 7.2).
- On-screen touch controls are logged as shown only after the unfold (log line 1468); the main panel first read 30.00 Hz (lines 1469, 1474), then 120.05 Hz and stayed there for the last four pace lines. That is the best single test case for the touch-boost theory: repeat with a controller.

## Open questions

- What are the Fold 7's real skin thresholds and how much margin does its thermal HAL keep before releasing a level? The log shows status 4 held down to headroom 1.04. `adb shell dumpsys thermalservice` on the phone answers this.
- What does Samsung's Power HAL on the Fold 7 do with hint reports: does it move the GPU cap and CPU clocks as upstream saw on the Odin 3, and does power-efficiency mode change anything? Needs the A/B in claim W4-6 and W4-7.
- Does Banana Native's manifest declare android:appCategory="game"? The source snapshot has no manifest. If it does not, would declaring it help (Game Booster per-game controls, hint sessions tagged GAME) or hurt (Samsung's Game Optimizing Service)?
- Were the 120 Hz spells in gameplay caused by touches on the screen, and does Samsung's compositor follow the AOSP touch-boost rule? The log does not say whether touch controls or a controller were used.
- Do `cmd game set --fps` and `--downscale` take effect on One UI 8 for a sideloaded game? The only Samsung report found (Galaxy A54, One UI 7) says the downscale was accepted but not applied.
- Does the Fold 7 support Android 16's CPU and GPU headroom queries (ASystemHealth_getCpuHeadroom / getGpuHeadroom)? Not tested.
- No measured power figure was found for the Fold 7 cover panel at 30 Hz against 120 Hz; the 0.1 to 0.3 W figure is from a 2021 Galaxy S21 Ultra test.
- One UI 9 (Android 17) was rolling out in autumn 2026 and a Fold 7 build was reported; the phone was still on Android 16 on 1 December. Thresholds and Power HAL behaviour should be measured again after any system update.
- Sources that could not be read directly in this session: the NCSoft Lineage W story and Google's adaptability codelab (tool errors), Unity's Samsung-provider changelog (search extract only), and the live Android games page for the Performance Hint API (archive copy of June 2025 read instead).

# Evidence W11: Hidden heat sources and cooling down

One research pass gathered these findings. **The skeptical second pass did not run for this file**, so treat each line as a lead and follow its sources.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W11-1 | No cool-down curve is published for the Fold 7 or its chip. Five older phones at rest took 30 to 55 minutes for the battery reading to settle at room temperature (by my arithmetic, time constants near 10 to 18 minutes); a Nexus S battery measured 19. From 45 to 35 °C that means about 6 to 17 minutes; an open Fold or a fan is faster by model only. | measured | Android general (five older phones and a Nexus S); the Fold 7 figures are model only | — | Gate every start on readings, not minutes. Plan 15 to 30 minutes after a hot stop when folded or cased. Log one cool-down curve per posture with `f7 heat wait` to replace the model. |
| W11-2 | Android's own work after a sideload lasts seconds (10 s verifier timeout, small dex file, no library extraction). Stock Android 16 holds all scheduled jobs but the foreground app's from thermal status 3 and most from 2; background dexopt also needs idle plus charging and stops at status 2. Status 4 at launch therefore points at the previous run's compile burst, a charger or cable, or the runner's own jobs. | read in source | Android general (AOSP Android 16; Samsung's own changes to these files are unknown) | — | Stop looking for an Android housekeeping culprit. Log battery temperature, plug state and minutes since the last run at every start, so the next hot start names its cause. |
| W11-3 | Test labs rest phones before and between runs. UL: restart, wait 2 minutes, close apps, wait 15 minutes. MLPerf Mobile: up to 5 minutes between tests, 10 between suites, room at 20 to 25 °C, an air gap around the phone, on battery. 91mobiles: 10 minutes and a restart, device under 30 °C. Chromium's lab waits until the battery reads 35 °C or less, checking every 3 minutes. | documented | Android general | — | Make this the start rule: restart, 2 minutes, open nothing, rest until thermal status 0 and battery at or under 35 °C. Never run tests back to back. Tune 35 °C against the phone's resting value. |
| W11-4 | The longest work after installing a new build is the runner's own. When the rewriter or shader keys changed it rewrites the game's code ("a few minutes") and checks or updates shaders in a separate process on up to four cores, and the game may start beside it. The setting Update shaders automatically (Settings, System; on by default) stops the shader part. | read in source | Fold 7 direct (our build of the runner) | — | After each install open the launcher, wait for plain Ready, then cool before playing. Turn Update shaders automatically off on test evenings. Pick upstream pull request 655 so the packer pauses while a game runs. |
| W11-5 | The runner already runs a readiness check before every game start that can stop a start ("Try anyway"), but it reads no thermal status, battery temperature or charger state and reports free memory as information only. On 1 December it ran, warned only that the game is still being brought up, and let it start at status 4 with 4.4 GiB available. | read in source | Fold 7 direct (our build; the log of 1 Dec 2026) | — | Put the hot-start notice into this check: thermal status, headroom, battery temperature, plug state, memory available and swap in use, re-read every few seconds, with Try anyway. It replaces starting the game to read the overlay. |
| W11-6 | Compressed swap costs CPU and watts. On a Pixel 7, zram raised memory-reclaim CPU time 2.6 times and whole-phone energy by 12 to 20 % (about 0.4 to 0.75 W) while apps were switched. On 1 December 7.8 GiB went into zram in two minutes; by LZ4 and zstd reference speeds that is a quarter of a core to one whole capped core (my estimate). | measured | Android general (Pixel 7 measurement); the Fold 7 figure is an estimate from its log | — | Restart before a session and open nothing. Start only with 8 GiB or more available and under 4 GiB in swap (the kit's rule). Keep the game in front. Keep the memory lines in the log. |
| W11-7 | A phone resting on a charger with the screen off meets Google's stated conditions for Play auto-updates (Wi-Fi, charging, idle, app not in front; installed one at a time) and for ART's daily background compile (idle and charging). Jobs that Android held while the phone was hot are released as it cools. Samsung's own step is to disconnect the charger and wait. | documented | Android general; Samsung One UI general | — | Charge well before the session, then cool unplugged and off any USB cable (use wireless debugging). Check Play Store and Galaxy Store for pending updates before the rest period, not after. |
| W11-8 | Readings without a computer: the runner's overlay has a battery temperature and level item and a throttle dot (red from status 2 or headroom 1.0), and Samsung's Thermal Guardian shows temperature against its threshold. Samsung documents no battery temperature screen: Device care diagnostics lists only "Battery status". One tech site says the dialler code *#0228# no longer works on One UI 8. | read in source | Fold 7 direct (our build); Samsung One UI general for the Samsung items | — | Tell the user to switch on the overlay's battery and CPU items and to take green dot plus 35 °C or less as the go signal. Offer Thermal Guardian as the gauge between sessions. Do not rely on dialler codes. |
| W11-9 | Samsung says foldables may be stored only at -10 to 50 °C and used at 0 to 35 °C, and that a phone exposed to extremes should adjust before use. A freezer is outside that range; a fridge is below the dew point of room air. A repair shop quoted by the BBC in July 2026 traces "internal moisture damage" to phones cooled in fridges and freezers. | documented | Fold 7 direct (Samsung's wording names foldable models) | — | Cool toward room temperature only: case off, unfolded, standing with air on both faces, screen off, a desk fan if there is one. No fridge, freezer, ice pack or pre-chilled plate. Never charge a chilled phone. |
| W11-10 | RAM Plus is compressed memory, not storage: adb readings on a Galaxy S25 Ultra show the setting only moves a compression target, with a 3 GB floor even when off. No controlled heat or battery test exists; one Samsung-watching site expects owners of 12 and 16 GB phones to feel nothing. This Fold 7 reports 20 GiB of swap. Android notes that less swap brings memory kills sooner. | measured | same chip (Galaxy S25 Ultra, One UI 7); not confirmed on the Fold 7 | — | Do not count RAM Plus as part of the fix. Once cool starts work, A/B default against off (Settings, Device care, Memory, RAM Plus, restart): swap volume, memory kills, headroom slope. Record /proc/swaps first. |
| W11-11 | Samsung lists hotspot, weak signal, roaming and heavy cloud sync as heat sources. Google's declared Pixel 9 Pro XL figures: awake modem about 0.6 W, up to 1.7 W transmitting; idle Wi-Fi 0.12 W; Android's example for Bluetooth is about 10 mA. Screen recorders add a second composition of every frame plus a video encoder (Android documentation); their cost, and a recorder overlay's, is known only from user reports. | documented | Samsung One UI general (Samsung's list); other (Pixel power figures); Android general (recording) | — | For measured sessions use aeroplane mode and switch Bluetooth back on for the controller. No hotspot, recording, mirroring or DeX. Pause cloud backup. Do downloads and file copies before the rest period. |
| W11-12 | Neither Samsung nor Android publishes a battery-temperature limit for play. Samsung gives 0 to 35 °C for the room, says warmth in use "won't affect the device's lifespan or performance", then warns, slows the phone, stops charging, closes apps and powers off, without stating degrees. Android's documentation says skin temperature is what the system tracks; its default battery shutdown is 68 °C. | documented | Samsung One UI general; Android general | — | Quote Samsung's 0 to 35 °C room range and its warning ladder as the safety lines. Label 35 °C battery as a test-lab start convention, not a Samsung or Android limit. |

## Sources and re-check notes

**W11-1**

- https://none.cs.umass.edu/papers/pdf/buildsys19.pdf (Breda et al., BuildSys '19, 13-14 Nov 2019), section 3.1: "typically lasting anywhere from 30 to 55 minutes depending on the device and ambient temperature"; method: five phones, "1 sample/minute", HOBO logger
- https://mpedram.com/Papers/DTM-Batt-AppProc-Coupling-iccad13.pdf (Xie et al., ICCAD 2013), Table I: "Cbat 150.2 J/K", "Rbat −amb 7.58 K/W"; "heat it up to 50 ◦C, and then move it to the room temperature of 25 ◦C"
- the research notes:347 "Time constant = 180 / 0.27 = about 11 minutes folded in still air, about 6 minutes unfolded" (model)
- the research notes sections 4.3 and 4.6 (arithmetic and table)

**W11-2**

- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/apex/jobscheduler/service/java/com/android/server/job/restrictions/ThermalStatusRestriction.java lines 40-41: "The threshold at which we start restricting ALL jobs." `UPPER_THRESHOLD = PowerManager.THERMAL_STATUS_SEVERE`
- https://raw.githubusercontent.com/aosp-mirror/platform_build/android16-release/target/product/runtime_libart.mk lines 95-99, 117: "The thermal cutoff value is currently set to THERMAL_STATUS_MODERATE."; `pm.dexopt.install?=speed-profile`
- https://raw.githubusercontent.com/LineageOS/android_art/lineage-23.0/libartservice/service/java/com/android/server/art/BackgroundDexoptJob.java lines 140-143: `.setRequiresDeviceIdle(true) .setRequiresCharging(true)`
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/pm/VerificationUtils.java line 43: `DEFAULT_VERIFICATION_TIMEOUT = 10 * 1000`
- Banana Native F7 source: android/app/build.gradle:318 "jniLibs { useLegacyPackaging false }"
- https://source.android.com/docs/core/power/thermal-mitigation (undated, read 2 Dec 2026): "when a system undergoes thermal stress, jobscheduler jobs get throttled"

**W11-3**

- https://benchmarks.ul.com/en/support/how-to-benchmark (undated, read 2 Dec 2026): "Wait 2 minutes for startup to complete." ... "Wait for 15 minutes."
- https://support.benchmarks.ul.com/support/solutions/articles/44002199257-how-to-benchmark-the-performance-of-your-mobile-device- (undated): "we recommended waiting 15 minutes before and after PCMark runs to allow the device to cool down"
- https://ar5iv.labs.arxiv.org/html/2012.02328 (MLPerf Mobile paper, arXiv 2012.02328), section 6.1: "If the suite is to run multiple times, we recommend a 10-min break."
- https://www.91mobiles.com/testing-methodology (undated, read 2 Dec 2026): "mandatory cooldown period of 10 minutes and system restarts to eliminate thermal carry-over"
- https://raw.githubusercontent.com/catapult-project/catapult/main/telemetry/telemetry/internal/story_runner.py lines 119-125: `'--max-battery-temp', default=35`; devil/devil/android/battery_utils.py line 508: `LetBatteryCoolToTemperature(self, target_temp, wait_period=180)`

**W11-4**

- Banana Native upstream: wiki/Updates.md:46 "Only the changed shaders are translated, in the background, from your dump on the phone, and you can keep playing with the old shaders meanwhile."
- Banana Native upstream: wiki/Updates.md:49 "Settings > System > **Update shaders automatically** (on by default) stops these background updates and the quick check, at start and at Play."
- Banana Native upstream: wiki/First-Start-and-Prepare.md:21 "only rewrite code when its key changes (a few minutes)"
- Banana Native upstream: docs/reference/packing.md:381 "`PackService` sets the count to the big and mid cores, at most 4"
- the research notes:398 (upstream issue 627) "374 s of CPU inside a 300 s window"

**W11-5**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/ReadinessActivity.java:43-50 "The same check runs before every game starts (GameActivity), on that game's own driver, and stops a start that would fail with a sentence and Try anyway."
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/ReadinessActivity.java:396-398 `Readiness.Status.INFO ... "%.1f GiB free now%s."`
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:504-506, 616 (readinessHold)
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Readiness.java:180 `"Status on Android"), Status.WARNING, ... "This game is still being brought up on Android"` (what the log's WARN was)
- /root/.claude/uploads/9b125f40-dfcc-513a-87c2-1c304e3d3a5a/c4108ea0-0400486024DEC000-20261201-233021.txt:47 "[readiness] 0400486024DEC000: WARN; ... RAM 14.7 GiB, Android SDK 36; missing (degraded): Status on Android"; :123 "thermal status 4, headroom 1.16"

**W11-6**

- https://arxiv.org/html/2502.12826v1 (Liang et al., HPCA 2025; arXiv Feb 2025): "ZRAM increases CPU usage of memory reclamation by an average of 2.6×"; "ZRAM increases energy consumption by 12.2% under light workloads and 19.5% under heavy workloads"; Table 2: 178.8 J against 200.7 J, 231.8 J against 277.0 J in 60 s
- https://raw.githubusercontent.com/lz4/lz4/dev/README.md (fetched 2 Dec 2026): "LZ4 default (v1.11.1) / 2.113 / 780 MB/s / 5060 MB/s"; "Zstandard 1.5.7 -1 / 2.896 / 512 MB/s / 1570 MB/s"
- the research notes:228 and :235 "swap in use 625 of 20480 MiB (zram)" at 12 s, "swap in use 8443 of 20480 MiB (zram)" at 131 s
- https://developer.android.com/topic/performance/memory/guide/kswapd-lmkd-interaction (Last updated 2026-10-23 UTC): "kswapd spends more CPU to reclaim a given amount of free memory than lmkd"

**W11-7**

- https://support.google.com/googleplay/work/answer/9350374 (Managed Google Play Help, undated, read 2 Dec 2026): "The device is charging." "The device is idle (not actively used)." ... "App updates are queued and installed one at a time."
- https://raw.githubusercontent.com/LineageOS/android_art/lineage-23.0/libartservice/service/java/com/android/server/art/BackgroundDexoptJob.java lines 140-143: `.setPeriodic(JOB_INTERVAL_MS) .setRequiresDeviceIdle(true) .setRequiresCharging(true)`
- https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/ (Updated 4 August 2026): "disconnect the charger from the device and close any running apps. Wait for the device to cool down"
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/apex/jobscheduler/service/java/com/android/server/job/restrictions/ThermalStatusRestriction.java lines 72-73: "Take care of transitions from the 2nd or 3rd bucket to the 1st bucket (thus exiting any restrictions we started enforcing)."

**W11-8**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:62 `{"battery", Tx.s(R.string.game_battery_temperature_and_level)}`; :164 `BatteryManager.EXTRA_TEMPERATURE`; :46 "red: thermal status MODERATE or worse ... or thermal headroom >= 1.0"
- https://www.samsung.com/us/support/answer/ANS10003632/ (20 Aug 2026): "Device care diagnostics are available on Galaxy devices running Android 12 or later."; its list of tests includes "Battery status" and "Cable charging"; the page mentions no temperature
- https://gadgets.beebom.com/guides/samsung-secret-codes-list (20 May 2026): "The Samsung battery reset code is *#0228# (doesn't work on One UI 8 or later)"
- the research notes:127 (Samsung Germany, 7 Nov 2024) "Einblicke in die CPU-Auslastung, die Temperaturwerte und den Schwellenwert"

**W11-9**

- https://www.samsung.com/uk/support/basic-product-guide-phone/ (24 June 2025): "(For foldable models, store the device at an ambient temperature of -10 °C to 50 °C.)"
- https://www.samsung.com/levant/support/galaxy-battery/care-and-maintenance/ (26 May 2026): "let the device adjust to the optimal usage temperature (0°- 35°C) before use"
- https://www.bbc.com/news/articles/clywkjwmw2jo (14 July 2026): "lots of the devices had arrived with \"internal moisture damage\", which he believed was from them being put in fridges or freezers"
- https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (4 Aug 2026): "you should absolutely avoid forcing your phone to cool down with appliances like the fridge"
- the research notes:253-254 (dew point table, that researcher's calculation)

**W11-10**

- https://www.androidauthority.com/phone-out-of-ram-3565667/ (28 June 2025; Internet Archive copy read in the first pass, not reopened in the second): "This strongly indicates RAM Plus only affects the zRAM target size, not on-storage swap."; "Samsung doesn't let you go below a 3GB zRAM target, even if you disable RAM Plus"
- https://www.samsung.com/ca/support/mobile-devices/use-ram-plus-on-your-samsung-galaxy/ (3 Nov 2026): "More virtual memory is not always better"; "Tap Restart. This is required for the new virtual memory setting to take effect."
- https://developer.android.com/topic/performance/memory/guide/kswapd-lmkd-interaction (Last updated 2026-10-23 UTC): "ZRAM capacity heavily impacts how fast swap fills up and triggers LMKD kills."
- https://www.sammyfans.com/2026/11/09/is-samsung-ram-plus-damaging-your-phone/ (9 Nov 2026): "There is no controlled battery test in the supplied evidence establishing that RAM Plus causes significant battery drain."
- https://www.sammyfans.com/2026/03/10/is-galaxy-s26-ultras-16gb-ram-plus-feature-actually-useful/ (10 Mar 2026; opinion, not a test): "If you bought the base Galaxy S26 Ultra with 12GB of actual memory or went ahead for the 1TB model with 16GB, you probably won’t feel a thing."
- the research notes:228 "swap in use 625 of 20480 MiB (zram)"

**W11-11**

- https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/ (Updated 4 August 2026): "When using the mobile hotspot and tethering feature." "When using the device in areas with weak signals or no reception."
- https://raw.githubusercontent.com/LineageOS/android_device_google_caimito/lineage-22.2/caiman/overlay/frameworks/base/core/res/res/xml/power_profile.xml lines 170-178, 187: `modem.controller.idle 156`, tx 153 to 471 (mA at 3700 mV), `wifi.controller.idle 31`
- https://source.android.com/docs/core/graphics/layers-displays (undated, read 2 Dec 2026): "Virtual displays can be used to record the screen or send the screen over a network."; "On nonsupporting implementations, virtual displays are always composited using GLES."
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/res/res/xml/power_profile.xml line 57: `<item name="bluetooth.active">0.1</item> <!-- Bluetooth data transfer, ~10mA -->` (an example value in a comment, not a measurement)
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:257 "drawn with a TextView styled as the on-screen one but never attached, into a bitmap" (the runner's own overlay is part of the game frame, no extra layer)
- https://www.notebookcheck.net/WiFi-vs-5G-Test-shows-major-differences-in-battery-drain.1223624.0.html (10 Feb 2026): "While calling and messaging didn't show any different in battery life consumption between the two"

**W11-12**

- https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/ (Updated 4 August 2026): "Your Galaxy phone may get warm while using the device, but it won't affect the device's lifespan or performance."
- https://www.samsung.com/uk/support/basic-product-guide-phone/ (24 June 2025): "The device can be used in locations with an ambient temperature of 0 °C to 35 °C."
- https://source.android.com/docs/core/power/thermal-mitigation (undated, read 2 Dec 2026): "The device skin temperature is the most important system to track to keep the device surface temperature within specified thermal limits."
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/res/res/values/config.xml lines 1441-1442: "Shutdown if the battery temperature exceeds (this value * 0.1) Celsius." `config_shutdownBatteryTemperature` 680

## Open questions

- How long does this Fold 7 take from status 4 to status 0 and 35 °C battery: folded in its case, folded bare, open bare, open with a fan? Nothing published; one logged run of `f7 heat wait` per posture answers it.
- What are this phone's resting battery temperature and headroom in the room used for play? If it idles near headroom 0.70 the kit's start rule never passes.
- What preceded the 23:30 start: minutes since the second run, and was the phone on a USB cable or charger in between? Only the user can say; the log records neither.
- Did that evening's sideloaded builds change the rewriter or shader chain, which would have started the runner's background packer jobs?
- How is the 20 GiB of swap on this Fold 7 made up (base zram plus which RAM Plus size), and which compressor does it use? `/proc/swaps` and the RAM Plus screen settle the first.
- Does One UI 8 keep AOSP's job restriction by thermal status and the dexopt thermal cutoff of 2? `getprop` and `dumpsys jobscheduler` on the phone would show.
- Does *#0228# open on this phone, and does Thermal Guardian show degrees on a Fold 7?
- Hosts this session could not read (so their papers are cited only through other notes or not at all): nmsl.kaist.ac.kr, ic.kaist.ac.kr, www-users.cse.umn.edu, par.nsf.gov, rtcl.eecs.umich.edu, journals.ametsoc.org; androidauthority.com and its archive copy could not be reopened in the second pass.

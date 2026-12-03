# Evidence W11: Hidden heat sources and cooling down

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W11-1 | No cool-down curve is published for the Fold 7 or its chip. Five older phones took 30 to 55 minutes for the battery reading to settle (measured). Body time constants of about 7 to 19 minutes are derived, not measured on any current phone. From 45 to 35 °C that is roughly 4 to 17 minutes; open or fanned figures are model only. | measured | Android general (five older phones and a Nexus S); the Fold 7 figures are model only | corrected | — |
| W11-2 | Android's own work after a sideload lasts seconds. Stock Android 16 holds JobScheduler jobs from thermal status 3 (top-app jobs excepted) and most from 2; ART's background dexopt needs 31 minutes idle plus charging and is cancelled by JobScheduler at status 2. Foreground services are not held. Android housekeeping is an unlikely cause of status 4 (inferred); Samsung's changes are unknown. | read in source | Android general (AOSP Android 16; Samsung's own changes to these files are unknown) | corrected | — |
| W11-3 | Test labs rest phones before and between runs. UL: restart, wait 2 minutes, close apps, wait 15 minutes. MLPerf Mobile: up to 5 minutes between tests, 10 between suites, room at 20 to 25 °C, an air gap around the phone, on battery. 91mobiles: 10 minutes and a restart, device under 30 °C. Chromium's lab waits until the battery reads 35 °C or less, checking every 3 minutes. | documented | Android general | confirmed | Make this the start rule: restart, 2 minutes, open nothing, rest until thermal status 0 and battery at or under 35 °C. Never run tests back to back. Tune 35 °C against the phone's resting value. |
| W11-4 | After a new build the runner may rewrite the game's code ("a few minutes") and update shaders in a packer service: up to four cores when cool, one worker from status 3, never paused by heat in our build. A game can start beside it. The quick shader check stops when a game starts. Our build has no "Update shaders automatically" switch. | read in source | Fold 7 direct (our build of the runner) | corrected | — |
| W11-5 | The runner checks readiness before every game start, but that check reads only GPU facts, total RAM and the Android level. It stops a start (Try anyway) only on a failed GPU requirement and shows nothing for warnings. It reads no thermal status, battery temperature, charger state or free memory. On 1 December it wrote one log line and started at status 4. | read in source | Fold 7 direct (our build; the log of 1 Dec 2026) | corrected | — |
| W11-6 | Compressed swap costs CPU and watts. On a Pixel 7, zram raised memory-reclaim CPU time 2.6 times and whole-phone energy by 12 to 20 % (about 0.4 to 0.75 W) while apps were switched. On 1 December 7.6 GiB (7,818 MiB) went into zram in about two minutes; by LZ4 and zstd reference speeds that is a quarter of a core to one whole capped core (my estimate). | measured | Android general (Pixel 7 measurement); the Fold 7 figure is an estimate from its log | confirmed | Restart before a session and open nothing. Start only with 8 GiB or more available and under 4 GiB in swap (the kit's rule). Keep the game in front. Keep the memory lines in the log. |
| W11-7 | A phone resting on a charger with the screen off meets Google's default conditions for Play auto-updates (Wi-Fi, charging, idle, app not in front), though Google says idle and charging may be waived. After about 31 minutes (AOSP default) it also meets ART's daily compile conditions. Held jobs are re-evaluated as the phone cools. Samsung's step is to disconnect the charger and wait. | documented | Android general; Samsung One UI general | corrected | — |
| W11-8 | Readings without a computer: the runner's overlay has a battery temperature and level item and a throttle dot (red from status 2 or headroom 1.0), and Samsung's Thermal Guardian shows temperature against its threshold. Samsung documents no battery temperature screen: Device care diagnostics lists only "Battery status". One tech site says the dialler code *#0228# no longer works on One UI 8. | read in source | Fold 7 direct (our build); Samsung One UI general for the Samsung items | confirmed | Tell the user to switch on the overlay's battery and CPU items and to take green dot plus 35 °C or less as the go signal. Offer Thermal Guardian as the gauge between sessions. Do not rely on dialler codes. |
| W11-9 | Samsung says foldables may be stored only at -10 to 50 °C and used at 0 to 35 °C, and that a phone exposed to extremes should adjust before use. A freezer is outside that range; a fridge is below the dew point of room air. A repair shop quoted by the BBC in July 2026 traces "internal moisture damage" to phones cooled in fridges and freezers. | documented | Fold 7 direct (Samsung's wording names foldable models) | confirmed | Cool toward room temperature only: case off, unfolded, standing with air on both faces, screen off, a desk fan if there is one. No fridge, freezer, ice pack or pre-chilled plate. Never charge a chilled phone. |
| W11-10 | RAM Plus is compressed memory, not storage: adb readings on a Galaxy S25 Ultra show the setting only moves a compression target, with a 3 GB floor even when off. No controlled heat or battery test exists; one Samsung-watching site expects owners of 12 and 16 GB phones to feel nothing. This Fold 7 reports 20 GiB of swap. Android notes that less swap brings memory kills sooner. | measured | same chip (Galaxy S25 Ultra, One UI 7); not confirmed on the Fold 7 | confirmed | Do not count RAM Plus as part of the fix. Once cool starts work, A/B default against off (Settings, Device care, Memory, RAM Plus, restart): swap volume, memory kills, headroom slope. Record /proc/swaps first. |
| W11-11 | Samsung lists hotspot, weak signal, roaming and heavy cloud sync as heat sources. Google's declared Pixel 9 Pro XL figures: awake modem about 0.6 W, up to 1.7 W transmitting; idle Wi-Fi 0.12 W; Android's example for Bluetooth is about 10 mA. Screen recorders add a second composition of every frame plus a video encoder (Android documentation); their cost, and a recorder overlay's, is known only from user reports. | documented | Samsung One UI general (Samsung's list); other (Pixel power figures); Android general (recording) | confirmed | For measured sessions use aeroplane mode and switch Bluetooth back on for the controller. No hotspot, recording, mirroring or DeX. Pause cloud backup. Do downloads and file copies before the rest period. |
| W11-12 | Neither Samsung nor Android publishes a battery-temperature limit for play. Samsung gives 0 to 35 °C for the room, says warmth in use "won't affect the device's lifespan or performance", then warns, slows the phone, stops charging, closes apps and powers off, without stating degrees. Android's documentation says skin temperature is what the system tracks; its default battery shutdown is 68 °C. | documented | Samsung One UI general; Android general | confirmed | Quote Samsung's 0 to 35 °C room range and its warning ladder as the safety lines. Label 35 °C battery as a test-lab start convention, not a Samsung or Android limit. |

## Sources and re-check notes

**W11-1**

- https://none.cs.umass.edu/papers/pdf/buildsys19.pdf (Breda et al., BuildSys '19, 13-14 Nov 2019), section 3.1: "typically lasting anywhere from 30 to 55 minutes depending on the device and ambient temperature"; method: five phones, "1 sample/minute", HOBO logger
- https://mpedram.com/Papers/DTM-Batt-AppProc-Coupling-iccad13.pdf (Xie et al., ICCAD 2013), Table I: "Cbat 150.2 J/K", "Rbat −amb 7.58 K/W"; "heat it up to 50 ◦C, and then move it to the room temperature of 25 ◦C"
- the research notes:347 "Time constant = 180 / 0.27 = about 11 minutes folded in still air, about 6 minutes unfolded" (model)
- the research notes sections 4.3 and 4.6 (arithmetic and table)
- Re-check (corrected): Breda's "30 to 55 minutes" quote is real. The Nexus S "19" is not a measurement: it is the product of two fitted parameters, and the paper says "We take the battery from the smartphone" for that fit. A 2010 handset paper gives 400 to 530 s (search snippet only). Tom's Guide: on the open Fold heat "struggled to bypass the hinge". My search found no Fold 7 curve either.
  - https://none.cs.umass.edu/papers/pdf/buildsys19.pdf
  - https://mpedram.com/Papers/DTM-Batt-AppProc-Coupling-iccad13.pdf
  - https://www.sciencedirect.com/science/article/abs/pii/S1359431110002498
  - https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened

**W11-2**

- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/apex/jobscheduler/service/java/com/android/server/job/restrictions/ThermalStatusRestriction.java lines 40-41: "The threshold at which we start restricting ALL jobs." `UPPER_THRESHOLD = PowerManager.THERMAL_STATUS_SEVERE`
- https://raw.githubusercontent.com/aosp-mirror/platform_build/android16-release/target/product/runtime_libart.mk lines 95-99, 117: "The thermal cutoff value is currently set to THERMAL_STATUS_MODERATE."; `pm.dexopt.install?=speed-profile`
- https://raw.githubusercontent.com/LineageOS/android_art/lineage-23.0/libartservice/service/java/com/android/server/art/BackgroundDexoptJob.java lines 140-143: `.setRequiresDeviceIdle(true) .setRequiresCharging(true)`
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/pm/VerificationUtils.java line 43: `DEFAULT_VERIFICATION_TIMEOUT = 10 * 1000`
- Banana Native F7 source: android/app/build.gradle:318 "jniLibs { useLegacyPackaging false }"
- https://source.android.com/docs/core/power/thermal-mitigation (undated, read 2 Dec 2026): "when a system undergoes thermal stress, jobscheduler jobs get throttled"
- Re-check (corrected): All cited lines exist (ThermalStatusRestriction 35-41, registered at JobSchedulerService.java:2729; verifier 10 s; build.gradle:318). But the dexopt cutoff property has no reader in Android 16 (BackgroundDexOptService.java is 404); AOSP's ART page says "thermal control of the background dexopt job is performed by Job Scheduler". The hold covers JobScheduler jobs only, not foreground services. The "therefore" is inference.
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/apex/jobscheduler/service/java/com/android/server/job/restrictions/ThermalStatusRestriction.java
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/apex/jobscheduler/service/java/com/android/server/job/JobSchedulerService.java
  - https://source.android.com/docs/core/runtime/configure/art-service
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/res/res/values/config.xml

**W11-3**

- https://benchmarks.ul.com/en/support/how-to-benchmark (undated, read 2 Dec 2026): "Wait 2 minutes for startup to complete." ... "Wait for 15 minutes."
- https://support.benchmarks.ul.com/support/solutions/articles/44002199257-how-to-benchmark-the-performance-of-your-mobile-device- (undated): "we recommended waiting 15 minutes before and after PCMark runs to allow the device to cool down"
- https://ar5iv.labs.arxiv.org/html/2012.02328 (MLPerf Mobile paper, arXiv 2012.02328), section 6.1: "If the suite is to run multiple times, we recommend a 10-min break."
- https://www.91mobiles.com/testing-methodology (undated, read 2 Dec 2026): "mandatory cooldown period of 10 minutes and system restarts to eliminate thermal carry-over"
- https://raw.githubusercontent.com/catapult-project/catapult/main/telemetry/telemetry/internal/story_runner.py lines 119-125: `'--max-battery-temp', default=35`; devil/devil/android/battery_utils.py line 508: `LetBatteryCoolToTemperature(self, target_temp, wait_period=180)`
- Re-check (confirmed): UL: "Restart ... Wait 2 minutes for startup to complete ... Wait for 15 minutes." MLPerf 6.1: "break setting of 0–5 minutes", "a 10-min break", "between 20 and 25 °C", "air gap", "battery powered". 91mobiles: "mandatory cooldown period of 10 minutes and system restarts", "under 30°C". catapult story_runner.py:118-125 `--max-battery-temp default=35`; battery_utils.py:508 `wait_period=180`. All are rules for short tests from a cool start.
  - https://benchmarks.ul.com/en/support/how-to-benchmark
  - https://ar5iv.labs.arxiv.org/html/2012.02328
  - https://www.91mobiles.com/testing-methodology
  - https://raw.githubusercontent.com/catapult-project/catapult/main/telemetry/telemetry/internal/story_runner.py

**W11-4**

- Banana Native upstream: wiki/Updates.md:46 "Only the changed shaders are translated, in the background, from your dump on the phone, and you can keep playing with the old shaders meanwhile."
- Banana Native upstream: wiki/Updates.md:49 "Settings > System > **Update shaders automatically** (on by default) stops these background updates and the quick check, at start and at Play."
- Banana Native upstream: wiki/First-Start-and-Prepare.md:21 "only rewrite code when its key changes (a few minutes)"
- Banana Native upstream: docs/reference/packing.md:381 "`PackService` sets the count to the big and mid cores, at most 4"
- the research notes:398 (upstream issue 627) "374 s of CPU inside a 300 s window"
- Re-check (corrected): Wiki quotes are real but are upstream's current wiki. Our build has no such switch: MainActivity.java:893-905 and src/android/README.md:91 end System at "keep the screen on while preparing". Our README:97: the quick check runs "never beside a game". Our packing.md:279: "heat never pauses a job now; from SEVERE a step starts with one worker". The 1 December log shows no packer line.
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/MainActivity.java:893
  - Banana Native F7 source: android/README.md:91
  - Banana Native F7 source: android/README.md:97
  - Banana Native F7 source: docs/reference/packing.md:279

**W11-5**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/ReadinessActivity.java:43-50 "The same check runs before every game starts (GameActivity), on that game's own driver, and stops a start that would fail with a sentence and Try anyway."
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/ReadinessActivity.java:396-398 `Readiness.Status.INFO ... "%.1f GiB free now%s."`
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:504-506, 616 (readinessHold)
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Readiness.java:180 `"Status on Android"), Status.WARNING, ... "This game is still being brought up on Android"` (what the log's WARN was)
- /root/.claude/uploads/9b125f40-dfcc-513a-87c2-1c304e3d3a5a/c4108ea0-0400486024DEC000-20261201-233021.txt:47 "[readiness] 0400486024DEC000: WARN; ... RAM 14.7 GiB, Android SDK 36; missing (degraded): Status on Android"; :123 "thermal status 4, headroom 1.16"
- Re-check (corrected): The pre-start check is not the Settings screen's. GameActivity.java:660-693 evaluates only Vulkan facts, total RAM (`m.totalMem`) and SDK; it never reads free memory. Lines 690-692: "warnings only ... no notice at the start", then `start()`. Try anyway appears only for a failed requirement (line 689). The "free now" INFO row is in Settings only (ReadinessActivity.java:396). Log lines 47, 123 and 368 confirmed.
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:660
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/ReadinessActivity.java:396
  - /root/.claude/uploads/9b125f40-dfcc-513a-87c2-1c304e3d3a5a/c4108ea0-0400486024DEC000-20261201-233021.txt:47

**W11-6**

- https://arxiv.org/html/2502.12826v1 (Liang et al., HPCA 2025; arXiv Feb 2025): "ZRAM increases CPU usage of memory reclamation by an average of 2.6×"; "ZRAM increases energy consumption by 12.2% under light workloads and 19.5% under heavy workloads"; Table 2: 178.8 J against 200.7 J, 231.8 J against 277.0 J in 60 s
- https://raw.githubusercontent.com/lz4/lz4/dev/README.md (fetched 2 Dec 2026): "LZ4 default (v1.11.1) / 2.113 / 780 MB/s / 5060 MB/s"; "Zstandard 1.5.7 -1 / 2.896 / 512 MB/s / 1570 MB/s"
- the research notes:228 and :235 "swap in use 625 of 20480 MiB (zram)" at 12 s, "swap in use 8443 of 20480 MiB (zram)" at 131 s
- https://developer.android.com/topic/performance/memory/guide/kswapd-lmkd-interaction (Last updated 2026-10-23 UTC): "kswapd spends more CPU to reclaim a given amount of free memory than lmkd"
- Re-check (confirmed): Ariadne 2.3: "2.6×", "12.2% under light workloads and 19.5% under heavy", Table 2 joules, Pixel 7; arithmetic gives 0.37 and 0.75 W. Log lines 384 and 1487: 625 then 8443 of 20480 MiB. Left out: the paper's zram was 3 GB, reclaim CPU was "only a small percentage of the total CPU usage", and its baseline had no swap. The core estimate is the researcher's, labelled so.
  - https://arxiv.org/html/2502.12826v1
  - https://raw.githubusercontent.com/lz4/lz4/dev/README.md
  - https://developer.android.com/topic/performance/memory/guide/kswapd-lmkd-interaction
  - /root/.claude/uploads/9b125f40-dfcc-513a-87c2-1c304e3d3a5a/c4108ea0-0400486024DEC000-20261201-233021.txt:1487

**W11-7**

- https://support.google.com/googleplay/work/answer/9350374 (Managed Google Play Help, undated, read 2 Dec 2026): "The device is charging." "The device is idle (not actively used)." ... "App updates are queued and installed one at a time."
- https://raw.githubusercontent.com/LineageOS/android_art/lineage-23.0/libartservice/service/java/com/android/server/art/BackgroundDexoptJob.java lines 140-143: `.setPeriodic(JOB_INTERVAL_MS) .setRequiresDeviceIdle(true) .setRequiresCharging(true)`
- https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/ (Updated 4 August 2026): "disconnect the charger from the device and close any running apps. Wait for the device to cool down"
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/apex/jobscheduler/service/java/com/android/server/job/restrictions/ThermalStatusRestriction.java lines 72-73: "Take care of transitions from the 2nd or 3rd bucket to the 1st bucket (thus exiting any restrictions we started enforcing)."
- Re-check (corrected): Play conditions and "queued and installed one at a time" are real, from the Managed Google Play page, which adds: "The system may relax idle, charging, and battery constraints if they are not met within a reasonable time frame." AOSP config.xml:4516 sets JobScheduler idle at 1860000 ms (31 minutes), so ART's job is not eligible in a 15 to 30 minute rest. Samsung quote confirmed.
  - https://support.google.com/googleplay/work/answer/9350374
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/res/res/values/config.xml
  - https://raw.githubusercontent.com/LineageOS/android_art/lineage-23.0/libartservice/service/java/com/android/server/art/BackgroundDexoptJob.java
  - https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/

**W11-8**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:62 `{"battery", Tx.s(R.string.game_battery_temperature_and_level)}`; :164 `BatteryManager.EXTRA_TEMPERATURE`; :46 "red: thermal status MODERATE or worse ... or thermal headroom >= 1.0"
- https://www.samsung.com/us/support/answer/ANS10003632/ (20 Aug 2026): "Device care diagnostics are available on Galaxy devices running Android 12 or later."; its list of tests includes "Battery status" and "Cable charging"; the page mentions no temperature
- https://gadgets.beebom.com/guides/samsung-secret-codes-list (20 May 2026): "The Samsung battery reset code is *#0228# (doesn't work on One UI 8 or later)"
- the research notes:127 (Samsung Germany, 7 Nov 2024) "Einblicke in die CPU-Auslastung, die Temperaturwerte und den Schwellenwert"
- Re-check (confirmed): Overlay.java:62, :164 and :46-48 read as quoted. Samsung ANS10003632 lists "Battery status" and mentions no temperature. Beebom says the code "doesn't work on One UI 8 or later" but its own table still lists it; no second source found. Thermal Guardian rests on W2, not re-opened. The overlay exists only once a game runs, and green allows headroom up to 0.85.
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:46
  - https://www.samsung.com/us/support/answer/ANS10003632/
  - https://gadgets.beebom.com/guides/samsung-secret-codes-list

**W11-9**

- https://www.samsung.com/uk/support/basic-product-guide-phone/ (24 June 2025): "(For foldable models, store the device at an ambient temperature of -10 °C to 50 °C.)"
- https://www.samsung.com/levant/support/galaxy-battery/care-and-maintenance/ (26 May 2026): "let the device adjust to the optimal usage temperature (0°- 35°C) before use"
- https://www.bbc.com/news/articles/clywkjwmw2jo (14 July 2026): "lots of the devices had arrived with \"internal moisture damage\", which he believed was from them being put in fridges or freezers"
- https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (4 Aug 2026): "you should absolutely avoid forcing your phone to cool down with appliances like the fridge"
- the research notes:253-254 (dew point table, that researcher's calculation)
- Re-check (confirmed): Samsung UK (24 June 2025): "(For foldable models, store the device at an ambient temperature of -10 °C to 50 °C.)" Samsung Levant (26 May 2026): "let the device adjust to the optimal usage temperature (0°- 35°C) before use". BBC (14 July 2026): "internal moisture damage", "which he believed". Tom's Guide quote confirmed. The fridge and freezer sentences are the researcher's reading, not Samsung's words.
  - https://www.samsung.com/uk/support/basic-product-guide-phone/
  - https://www.samsung.com/levant/support/galaxy-battery/care-and-maintenance/
  - https://www.bbc.com/news/articles/clywkjwmw2jo

**W11-10**

- https://www.androidauthority.com/phone-out-of-ram-3565667/ (28 June 2025; Internet Archive copy read in the first pass, not reopened in the second): "This strongly indicates RAM Plus only affects the zRAM target size, not on-storage swap."; "Samsung doesn't let you go below a 3GB zRAM target, even if you disable RAM Plus"
- https://www.samsung.com/ca/support/mobile-devices/use-ram-plus-on-your-samsung-galaxy/ (3 Nov 2026): "More virtual memory is not always better"; "Tap Restart. This is required for the new virtual memory setting to take effect."
- https://developer.android.com/topic/performance/memory/guide/kswapd-lmkd-interaction (Last updated 2026-10-23 UTC): "ZRAM capacity heavily impacts how fast swap fills up and triggers LMKD kills."
- https://www.sammyfans.com/2026/11/09/is-samsung-ram-plus-damaging-your-phone/ (9 Nov 2026): "There is no controlled battery test in the supplied evidence establishing that RAM Plus causes significant battery drain."
- https://www.sammyfans.com/2026/03/10/is-galaxy-s26-ultras-16gb-ram-plus-feature-actually-useful/ (10 Mar 2026; opinion, not a test): "If you bought the base Galaxy S26 Ultra with 12GB of actual memory or went ahead for the 1TB model with 16GB, you probably won’t feel a thing."
- the research notes:228 "swap in use 625 of 20480 MiB (zram)"
- Re-check (confirmed): Samsung Canada (3 Nov 2026), both SammyFans quotes, the Android kills sentence and log line 384 (20480 MiB) confirmed directly. Android Authority returned HTTP 403 and its archive copy timed out: the 3 GB floor was seen only in a search summary and in SammyFans' retelling. SammyFans adds: "this finding should not be generalized to every Galaxy phone."
  - https://www.samsung.com/ca/support/mobile-devices/use-ram-plus-on-your-samsung-galaxy/
  - https://www.sammyfans.com/2026/11/09/is-samsung-ram-plus-damaging-your-phone/
  - https://www.sammyfans.com/2026/03/10/is-galaxy-s26-ultras-16gb-ram-plus-feature-actually-useful/
  - https://www.androidauthority.com/phone-out-of-ram-3565667/

**W11-11**

- https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/ (Updated 4 August 2026): "When using the mobile hotspot and tethering feature." "When using the device in areas with weak signals or no reception."
- https://raw.githubusercontent.com/LineageOS/android_device_google_caimito/lineage-22.2/caiman/overlay/frameworks/base/core/res/res/xml/power_profile.xml lines 170-178, 187: `modem.controller.idle 156`, tx 153 to 471 (mA at 3700 mV), `wifi.controller.idle 31`
- https://source.android.com/docs/core/graphics/layers-displays (undated, read 2 Dec 2026): "Virtual displays can be used to record the screen or send the screen over a network."; "On nonsupporting implementations, virtual displays are always composited using GLES."
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/res/res/xml/power_profile.xml line 57: `<item name="bluetooth.active">0.1</item> <!-- Bluetooth data transfer, ~10mA -->` (an example value in a comment, not a measurement)
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:257 "drawn with a TextView styled as the on-screen one but never attached, into a bitmap" (the runner's own overlay is part of the game frame, no extra layer)
- https://www.notebookcheck.net/WiFi-vs-5G-Test-shows-major-differences-in-battery-drain.1223624.0.html (10 Feb 2026): "While calling and messaging didn't show any different in battery life consumption between the two"
- Re-check (confirmed): Samsung's list, the AOSP Bluetooth comment (line 57), the virtual-display text and Overlay.java:257 read as quoted. One slip: the cited file is caiman, and `lineage_caiman.mk` line 21 says "Pixel 9 Pro", not Pro XL. The Pro XL file (komodo) carries the same modem and Wi-Fi idle values, so the watts stand. No recording-cost measurement found.
  - https://raw.githubusercontent.com/LineageOS/android_device_google_caimito/lineage-22.2/caiman/overlay/frameworks/base/core/res/res/xml/power_profile.xml
  - https://raw.githubusercontent.com/LineageOS/android_device_google_caimito/lineage-22.2/lineage_caiman.mk
  - https://source.android.com/docs/core/graphics/layers-displays
  - https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/

**W11-12**

- https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/ (Updated 4 August 2026): "Your Galaxy phone may get warm while using the device, but it won't affect the device's lifespan or performance."
- https://www.samsung.com/uk/support/basic-product-guide-phone/ (24 June 2025): "The device can be used in locations with an ambient temperature of 0 °C to 35 °C."
- https://source.android.com/docs/core/power/thermal-mitigation (undated, read 2 Dec 2026): "The device skin temperature is the most important system to track to keep the device surface temperature within specified thermal limits."
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/res/res/values/config.xml lines 1441-1442: "Shutdown if the battery temperature exceeds (this value * 0.1) Celsius." `config_shutdownBatteryTemperature` 680
- Re-check (confirmed): Samsung UK (4 Aug 2026): "it won't affect the device's lifespan or performance"; the warning ladder gives no degrees. Basic Product Guide: "0 °C to 35 °C". AOSP: "The device skin temperature is the most important system to track". config.xml:1441-1442 `config_shutdownBatteryTemperature` 680. The "no published limit" part is a negative; nothing read contradicts it.
  - https://www.samsung.com/uk/support/mobile-devices/what-to-do-when-your-phone-heats-up/
  - https://www.samsung.com/uk/support/basic-product-guide-phone/
  - https://source.android.com/docs/core/power/thermal-mitigation
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/res/res/values/config.xml

## Found by the re-check

- Our build has no "Update shaders automatically" switch: Settings > System ends at "keep the screen on while preparing" (Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/MainActivity.java:893-905; src/android/README.md:91). The switch is in upstream's current wiki only, so that action needs a pick first.
- Our build's packer is never paused by heat: src/docs/reference/packing.md:279 "heat never pauses a job now; from SEVERE a step starts with one worker". Upstream now pauses at CRITICAL (upstream/docs/reference/packing.md:373). It is a foreground service (build.gradle:51), so Android's job hold does not touch it.
- The pre-start check has no phone card and shows nothing for warnings (GameActivity.java:660-693; the non-required form of readinessDialog at line 714 has no caller). A heat and memory gate is a new branch with its own dialog and re-read loop, not one more row.
- AOSP's JobScheduler counts a phone idle after 31 minutes (config.xml:4516-4522, 1860000 ms plus 300000 ms window). ART's background compile cannot start in a short gap between runs. Google's Play page: "The system may relax idle, charging, and battery constraints", so unplugging does not rule updates out.
- A measured handset figure on the fast side: Grimes et al. 2010, PCB and front cover time constants "400 s and 530 s ... similar time constants during the cooling phase" (search snippet only, https://www.sciencedirect.com/science/article/abs/pii/S1359431110002498). On the open Fold, heat stays in the right half (Tom's Guide, 4 Aug 2026).

## Open questions

- How long does this Fold 7 take from status 4 to status 0 and 35 °C battery: folded in its case, folded bare, open bare, open with a fan? Nothing published; one logged run of `f7 heat wait` per posture answers it.
- What are this phone's resting battery temperature and headroom in the room used for play? If it idles near headroom 0.70 the kit's start rule never passes.
- What preceded the 23:30 start: minutes since the second run, and was the phone on a USB cable or charger in between? Only the user can say; the log records neither.
- Did that evening's sideloaded builds change the rewriter or shader chain, which would have started the runner's background packer jobs?
- How is the 20 GiB of swap on this Fold 7 made up (base zram plus which RAM Plus size), and which compressor does it use? `/proc/swaps` and the RAM Plus screen settle the first.
- Does One UI 8 keep AOSP's job restriction by thermal status and the dexopt thermal cutoff of 2? `getprop` and `dumpsys jobscheduler` on the phone would show.
- Does *#0228# open on this phone, and does Thermal Guardian show degrees on a Fold 7?
- Hosts this session could not read (so their papers are cited only through other notes or not at all): nmsl.kaist.ac.kr, ic.kaist.ac.kr, www-users.cse.umn.edu, par.nsf.gov, rtcl.eecs.umich.edu, journals.ametsoc.org; androidauthority.com and its archive copy could not be reopened in the second pass.

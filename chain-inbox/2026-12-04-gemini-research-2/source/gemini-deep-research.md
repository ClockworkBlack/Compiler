# Gemini Deep Research report, 4 December 2026 (as pasted by the owner)

Context only, never evidence. Transcribed from the owner's paste. The tables, quotes, commands and script are copied as pasted; formulas that the paste had broken into one symbol per line are rewritten on one line in plain text. A shorter non-Deep-Research answer to the same prompt was also pasted; it is not kept, because this report covers everything it said.

Prompt: the three-part prompt of 4 Dec 2026 (Samsung's SKIN estimator; repeat-run design; one read-only platform sitting), IDs K, P, S.

---

## Summary (as written)

Sustaining 30 fps indoors and 20 fps outdoors for 30 minutes in Ocarina of Time on a locked Galaxy Z Fold 7 (SM-F966U1, Snapdragon 8 Elite SM8750, One UI 8.0) is governed not by Android's coarse thermal status (mStatus), which trips SEVERE at 45 °C (headroom = 1.0), but by Samsung's virtual SKIN channel, which begins stepping down cpufreq_limit and kgsl clock caps at headroom = 0.64–0.80 (34.2–39.0 °C). Across recent Samsung firmware, SKIN behaves not as a battery-weighted surface average, but as a regional hot-spot envelope: Android 16 logs from Samsung's native vendor.samsung.hardware.thermal-service (thermal_core: pivot(AP) : 306, skin : 313) and userspace SDHMS logs (SIOP:: SKIN, SKINF, SKINB, AP2, WIFI2, CHG2) show virtual skin tracking the hottest subsystem anchored to the Application Processor thermistor (AP). Because the Fold 7 separates its upper SoC logic board from the battery cell across a split foldable chassis, clamping the Black Shark BR62 Peltier cooler over the battery chills BAT to 16 °C while leaving the uncooled AP-coupled SKIN estimator at 31.7 °C. Furthermore, SamsungSIOPCrypt reports that although One UI 8 encrypts SIOP policy XML tables with AES-256-CBC, the key is simply the SHA-256 hash of the policy name defined in etc/floating_feature.xml (SEC_FLOATING_FEATURE_SYSTEM_CONFIG_SIOP_POLICY_FILENAME)—meaning SamsungDeviceHealthManagerService.apk can be pulled over adb and decrypted offline without root.

To evaluate cooler placement, Game Optimizing Service (com.samsung.android.game.gos) behavior, or runner settings at two 30-minute runs per night in an uncontrolled 20–21 °C room, fps and wall-clock frame interval cannot serve as primary metrics because the 60/30/20 frame cap censors gains below step boundaries. Pairing mean active GPU ms/frame and mean thermal headroom over minutes 10–30 across counterbalanced AB / BA / BA / AB nights cancels linear Run-1-to-Run-2 carry-over and absorbs night-to-night room drift, outperforming unpaired analysis whenever within-night correlation exceeds ρ* = 0.37 (at n = 4 nights). Recomputed exact non-central t sample sizes show that detecting a 30% or 15% effect at 80% power (two-sided α = 0.05) requires 3 to 5 paired nights across 2%–8% run-to-run coefficients of variation (bracketing MLPerf Mobile's 5% reproducibility margin), whereas detecting a 5% effect takes 4 to 10 paired nights at 2%–5% CV and climbs to 23 nights if throttled CV reaches 8%. Below n = 6 nights, inference must use the paired t-test and Fieller's exact paired ratio confidence interval, because the Wilcoxon signed-rank test has an exact two-sided minimum p-value of 2 / 2^n (p ≥ 0.125 at n = 4; p ≥ 0.0625 at n = 5) and cannot reach α = 0.05.

Finally, a single 30-minute read-only adb sitting on retail Android 16 can capture the missing GPU clock, power, memory, and game-mode telemetry without writing anywhere on the phone except /data/misc/perfetto-traces. AOSP SELinux (private/shell.te and private/perfetto.te) and Android 16 CDD [7.1.4.6/A-1-4] confirm that shell can capture a 20-second Perfetto linux.ftrace trace of power/gpu_frequency (bypassing the kgsl gpuclk sysfs denial), query dumpsys powerstats, dumpsys performance_hint, dumpsys meminfo, and dumpsys battery (where Fold 7 current now is in microamps, voltage in millivolts, and temperature in tenths of °C), and inspect logd for thermal_core and SemGameManager.isGamePackage(). Conversely, AOSP genfs_contexts explains why /proc/swaps (proc_swaps), /proc/sys/vm/max_map_count (proc_max_map_count), and /sys/block/zram0/mm_stat (sysfs_zram, omitted from private/shell.te) are denied on retail builds, while every vendor-specific node without verified retail access is explicitly flagged "untested: may be denied".

## Part 1. Samsung's SKIN Estimator

### Estimator process architecture, sensor inputs, and hysteresis mechanism (prose, as written)

Samsung's thermal architecture on modern Snapdragon phones differs fundamentally from Google Pixel or Qualcomm reference ThermalHAL setups. Whereas reference Qualcomm configurations expose raw on-die TSENS zones and kernel cooling devices to Android, Samsung's HAL on the Fold 7 exposes seven board-level channels (AP, BAT, SUBBAT, SKIN, USB, CP, PA) and zero kernel cooling devices, steering clocks directly via /sys/devices/system/cpu/cpufreq_limit and kgsl power levels. Across kernel and userspace, three layers participate:

Kernel Board Thermistors (sec_thermistor): Samsung's sec_thermistor hwmon driver (sec_thermistor.ko / drivers/hwmon/sec_thermistor.o) probes board NTC thermistors such as sec-ap-thermistor (sec_thermistor@0, PCB adjacent to the SoC) and sec-cf-thermistor (sec_thermistor@4), exposing deci-Celsius integers (e.g., 385 = 38.5 °C) under /sys/class/sec/sec-*-thermistor/temperature. No evidence in Samsung SM8550/SM8750 sources shows Qualcomm qti-virtual-sensor computing Samsung's HAL SKIN channel.

Native Vendor Thermal HAL (vendor.samsung.hardware.thermal-service / ISehThermal): Runs as system (UID 1000) and serves both standard Android IThermal (ThermalHAL 2.0) and Samsung's proprietary vendor.samsung.hardware.thermal@1.0::ISehThermal interface. On an Android 16 Snapdragon Galaxy S26 (SM-S942Q, SM8850), logcat from the exact same PID and thread (PID 4445, TID 4557) shows an internal component tagged thermal_core printing pivot(AP) : 306, skin : 313 at the identical millisecond vendor.samsung.hardware.thermal-service prints index = -7.000000. Community debugging on a custom-ROM Galaxy S20+ (SM-G986J) also observed /vendor/bin/hw/vendor.samsung.hardware.thermal@1.0-service holding /sys/power/cpufreq_max_limit open directly.

Userspace Device Health Manager (com.sec.android.sdhms, SamsungDeviceHealthManagerService.apk): Hosts SSRM/SIOP, binds to ISehThermal, and emits SIOP:: logcat lines at Info (I) priority in tenths of °C. In public Samsung logs, SIOP:: prints physical inputs (AP, BAT, USB, CHG, PA, CP, WIFI, CF, BLK, SUBBAT, and on some models LRPTHM) alongside virtual skin channels (SKIN, front SKINF, back SKINB, LRP, LRF, LRB, LRP2, LRF2, LRB2) and per-source virtual skin sub-estimates (AP2, CHG2, MEM2, WIFI2, UANT2, DANT2, RCV2, SPK2, FCAM, UPSPK, DNSPK). Without decompiling the proprietary binaries on F966U1, public sources cannot prove whether thermal_core inside vendor.samsung.hardware.thermal-service computes SKIN autonomously in C++ or mirrors parameters pushed by SDHMS over ISehThermal, nor does any primary source expand the acronym LRP (though Samsung's health HAL also queries /sys/class/power_supply/battery/lrp on Galaxy A71 5G, showing lrp has a kernel battery-driver counterpart).

Across logged SIOP:: snapshots on Samsung phones, SKIN tracks the spatial maximum over front and back virtual hot-spot estimates (SKIN = max(SKINF, SKINB) or max(LRP, LRP2)), dominated under compute load by the AP-driven branch (AP2 / pivot(AP)) rather than BAT. For instance, in fyne #4499, BAT:267 (26.7 °C) sits 2.2 °C cooler than SKIN:289 (28.9 °C), which equals max(SKINF:281, SKINB:289) driven by AP2:285 and WIFI2:289; on the Android 16 Galaxy S26, skin : 313 (31.3 °C) even exceeds pivot(AP) : 306 (30.6 °C) by +0.7 °C. As for reading SIOP:: over adb without root on One UI 8: AOSP private/shell.te grants read_logd(shell), and LiteRT #10300 confirms thermal_core and vendor.samsung.hardware.thermal-service log at Info level on retail Android 16, whereas whether SDHMS emits SIOP:: at Info level on retail US One UI 8 (F966U1) without debug properties is unconfirmed and tested directly in Part 3.

On One UI 8, SamsungSIOPCrypt reports that Samsung began encrypting SIOP policy XML files using AES-256-CBC with the SHA-256 hash of the policy name as the key. That policy name is declared in /system/etc/floating_feature.xml or /vendor/etc/floating_feature.xml under SEC_FLOATING_FEATURE_SYSTEM_CONFIG_SIOP_POLICY_FILENAME (formatted as siop_<codename>_<soc>, e.g., siop_dm1q_sm8550 in S23/S24 port logs). Port documentation (clangsdorff/patches_oneui9_a16port) shows SIOP tables are packaged in SamsungDeviceHealthManagerService.apk (alongside ssrm.jar and SohService.apk), and SamsungSIOPCrypt's CLI help (-o, --out OUT output file path (default: <policy_name>.xml / siop_model)) indicates the encrypted blob is named siop_model (or <policy_name>), although the siopcrypt Python script body, repository issues, and a verbatim decrypted XML could not be opened.

### Quantitative estimator model and status-hold rule (prose, as written; formula re-typed)

A two-timescale regional-maximum model anchored to pivot(AP) reconciles all Fold 7 thermal observations without root:

T_SKIN(t) = max over z in {F, B} of ( T_rest + ΔT_bulk,z(t) + ΔT_AP,fast,z(t) )

At ~8 W average play power, warming the entire ~200 g phone (~160–180 J/K) by 4 °C in 10 s is physically impossible (~0.45 °C max bulk rise); a 4 °C jump in 10 s requires a small local thermal capacitance C_local ≈ (8 W × 10 s) / 4 K = 20 J/K, corresponding to the local SM8750 package, heat spreader, and upper PCB island sensed by sec-ap-thermistor (AP). Parameterizing the fast AP-coupled term with τ_fast = 10.5 s and step amplitude +6.5 °C plus a slow chassis-soak term with τ_bulk = 540 s (9 min) and steady-state amplitude +9.5 °C above T_rest = 29.0 °C reproduces all three behaviors:

- +4 °C rise in 10 s (virtual lead over outer glass): At 10 s into a heavy scene step, 6.5 × (1 − exp(−10 / 10.5)) = +3.99 °C. Because SKIN weights pivot(AP) directly with minimal low-pass lag, it leads outer display/back-cover equilibrium during power bursts, pulling down cpufreq_limit at headroom 0.64–0.78 to prevent surface overshoot.
- 45 °C to 36 °C drop in 3 minutes alongside a 9-minute tail: Stopping play at 45.0 °C (29.0 °C rest + 6.5 °C fast AP gradient + 9.5 °C bulk soak), the fast term decays to <0.001 °C within 180 s while the 9-minute bulk soak decays to 9.5 × exp(−180 / 540) = 6.81 °C, giving T_SKIN(180 s) = 35.81 °C—matching the observed 36 °C at 3 minutes while following τ_bulk = 9 min thereafter.
- BAT = 16 °C vs SKIN = 31.7 °C under the BR62 Peltier cooler: Because the Fold 7 isolates the upper AP PCB from the battery pouch (BAT / SUBBAT) and SKIN takes the hot-spot maximum (max(SKINF, SKINB)) anchored to AP, refrigerating the battery half leaves AP and SKIN uncooled.

Why mStatus stays SEVERE (3) down to 42.0 °C: AOSP ThermalManagerService.java does not compare SKIN mValue against hotThrottlingThresholds to set mStatus; instead, it copies t.getStatus() directly from Samsung's HAL, and its updateTemperatureThresholdLocked loop starts at ThrottlingSeverity.LIGHT (index 1), leaving index 0 (NONE) as NaN in mHeadroomThresholds. Samsung populated all seven hotThrottlingThresholds indices on the Fold 7 as [38, 40, 42, 45, 47, 60, 90] °C ([NaN, 0.833, 0.90, 1.0, 1.067, 1.5, 2.5] headroom). Placing 38 °C in slot 0 (NONE) indicates 3.0 °C downward hysteresis in Samsung's HAL below SEVERE (45 °C upward trip, clearing only once SKIN < 42.0 °C), and either a one-slot-down hysteresis rule (MODERATE 42 -> 40 °C; LIGHT 40 -> 38 °C, 2.0 °C each) or a uniform 3.0 °C HAL hysteresis delta—distinguishable in 4 minutes by observing whether mStatus drops 2 -> 1 at 39.9 °C or 38.9 °C.

Cheapest No-Root Confirmation Tests on This Fold 7: (1) Read SEC_FLOATING_FEATURE_SYSTEM_CONFIG_SIOP_POLICY_FILENAME from floating_feature.xml, adb pull SamsungDeviceHealthManagerService.apk (pm path com.sec.android.sdhms), list its entries with unzip -l to grab siop_model, and decrypt it offline on the Chromebook with SamsungSIOPCrypt; (2) run a 60-second heavy scene twice from 29 °C rest while polling dumpsys thermalservice at 1 Hz—once with the BR62 over BAT and once held over the upper backplate beside the camera housing (AP)—to confirm SKIN drops with AP; and (3) poll dumpsys thermalservice at 1–2 s for 4 minutes after stopping from >45.2 °C to measure SKIN − AP collapse (τ_fast) and exact mStatus downward clear points.

### A. Findings (Part 1)

| ID | Claim | Label | Source (URL, date, exact quote) | Device |
|---|---|---|---|---|
| K1 | On Android 16 Snapdragon Galaxy firmware, thermal_core executes inside the vendor.samsung.hardware.thermal-service process/thread (UID 1000, PID 4445, TID 4557) and logs pivot(AP) alongside skin in tenths of °C, with skin (313 = 31.3 °C) reading 0.7 °C above pivot(AP) (306 = 30.6 °C). | [other] | https://github.com/google-ai-edge/LiteRT/issues/10300 (no post date shown; log 09-29, build BP4A.251205.006.S942QOPS1AZH9): "thermal_core: pivot(AP) : 306, skin : 313" and "vendor.samsung.hardware.thermal-service: index = -7.000000" | Samsung Galaxy S26 (SM-S942Q, Snapdragon SM8850, Android 16) |
| K2 | Samsung's SM8750 Android 16 software stack runs the native thermal HAL service vendor.samsung.hardware.thermal-service. | [8E] | https://github.com/microsoft/onnxruntime/issues/28899 (no date shown): "vendor.samsung.hardware.thermal-service: 0% user + 0% kernel" | Samsung Galaxy S25 (pa1q, SM-S931B, SM8750, Android 16 userdebug) |
| K3 | On a custom One UI 9 port, /vendor/bin/hw/vendor.samsung.hardware.thermal@1.0-service holds CPU max-frequency limit sysfs open directly and logs missing threshold/cooling warnings when the device SIOP file is absent. | [report] | https://xdaforums.com/t/rom-17-x1q-y2q-z3q-minsos-2-0-0-beta6-one-ui-9-for-the-galaxy-s20-s20-and-s20-ultra-11-27-2026.4807179/post-90835450 (11/27/2026): "it is written by /vendor/bin/hw/vendor.samsung.hardware.thermal@1.0-service, which holds that file open." | Samsung Galaxy S20+ (SM-G986J / SCG02, Snapdragon 865, MinsOS One UI 9 port) |
| K4 | Samsung declares a proprietary vendor HAL vendor.samsung.hardware.thermal (v1.0) exposing interface ISehThermal alongside standard Android IThermal. | [doc] | https://github.com/LineageOS/android_device_samsung_gta4l-common/blob/lineage-24.0/framework_compatibility_matrix.xml (repo LineageOS/android_device_samsung_gta4l-common, file framework_compatibility_matrix.xml, `<hal>` entry for ISehThermal, branch lineage-24.0): "vendor.samsung.hardware.thermal" and "ISehThermal" | Samsung Galaxy Tab A7 (gta4l-common, Snapdragon 662) |
| K5 | SDHMS emits SIOP:: logcat lines at Info (I) level with deci-Celsius physical sensors (AP, BAT, USB, CHG, PA, CP, WIFI, BLK, SUBBAT) and virtual front/back/component skin channels (SKIN, SKINF, SKINB, LRP, LRF, LRB, LRP2, LRF2, LRB2, AP2, CHG2, WIFI2, UANT2, DANT2, RCV2, SPK2, FCAM), where SKIN matches the regional maximum (289 = SKINB) rather than BAT (267). | [report] | https://community.samsung.com/de/conversations/galaxy-a-serie/galaxy-a25-5g-wlan-extrem-instabil/eu_11197370 (no date shown): "12-08 11:46:13.195 4198 5816 I SDHMS:C : SIOP:: AP:294 BAT:271 USB:269 CHG:300 PA:283 CP:283 WIFI:289 BLK:0 SUBBAT:0 SKIN:293 SKINF:288 SKINB:293 LRP:293"; https://github.com/fyne-io/fyne/issues/4499: "SKINF:281 SKINB:289 LRP:289 LRP2:289 LRF2:281 LRB2:289 AP2:285 CHG2:282 WIFI2:289 UANT2:282 DANT2:268 RCV2:286 SPK2:272 FCAM:257"; https://github.com/jitsi/jitsi-meet/issues/14700: "SKIN:224 SKINF:215 SKINB:224 LRP:224 LRF:215 LRB:224" | Galaxy A25 5G (eu_11197370) & Samsung Android devices (fyne #4499, jitsi-meet #14700) |
| K6 | Search-indexed SDHMS logs point to LRPTHM in SIOP:: and ATC ambient/skin component logs (F_AP, F_RF, B_AP, B_RF, B_WIFI), but the underlying Gist and Scribd pages could not be opened. | [lead] | Full pages could not be opened: https://gist.github.com/MrJanuzi/d2c8df1ec3389fd1dbb466943e68dcb8 and https://www.scribd.com/document/843633045/logs-2025325-9558 (unconfirmed pointers; no reconstructed quotes) | Unconfirmed Samsung Galaxy models |
| K7 | Samsung's health HAL attempts to open /sys/class/power_supply/battery/lrp, showing lrp also exists in Samsung's sec_battery kernel interface, though no primary source defines what LRP stands for. | [report] | https://github.com/firerpa/lamda/issues/31 (October 29, 2023): "02-23 18:38:28.556 5841 5841 E android.hardware.health@2.1-service-samsung: Could not open /sys/class/power_supply/battery/lrp" | Samsung Galaxy A71 5G (SM-A7160, Exynos 980, Android 12) |
| K8 | Starting with One UI 8, Samsung encrypts SIOP policy XML tables using AES-256-CBC keyed by the SHA-256 hash of the policy name, decrypted by SamsungDeviceHealthManager. | [report] | https://github.com/PeterKnecht93/SamsungSIOPCrypt (commit a74f4ca, README.md, no calendar date shown): "Starting with One UI 8, Samsung began encrypting their SIOP policies using AES-256-CBC encryption, with a SHA-256 hash of the policy name serving as the encryption key. This script is based on the code that SamsungDeviceHealthManager uses to decrypt these XML tables." | Samsung One UI 8+ devices |
| K9 | The SIOP policy name is read from SEC_FLOATING_FEATURE_SYSTEM_CONFIG_SIOP_POLICY_FILENAME in /system/etc/floating_feature.xml or /vendor/etc/floating_feature.xml (with default encrypted/decrypted filenames siop_model / <policy_name>.xml); SamsungSIOPCrypt's Python source and /issues pages could not be opened. | [report] | https://github.com/PeterKnecht93/SamsungSIOPCrypt (commit a74f4ca, README.md): "The required policy name can be obtained from etc/floating_feature.xml in your firmware's system or vendor partition." and "-o, --out OUT output file path (default: <policy_name>.xml / siop_model)" (siopcrypt blob and /issues unavailable) | Samsung One UI 8+ devices |
| K10 | One UI packages SIOP and DVFS tables inside SamsungDeviceHealthManagerService.apk (alongside ssrm.jar and SohService.apk in ROM ports). | [report] | https://github.com/clangsdorff/patches_oneui9_a16port (README.md, no date shown): "ssrm.jar / SamsungDeviceHealthManagerService.apk / SohService.apk – DVFS, SIOP and battery tables retargeted to s5e3830 (Exynos 850)." | Samsung Galaxy A16 (SM-A166B) One UI 9 port to Galaxy A14 4G (SM-A145F) |
| K11 | AOSP ThermalManagerService derives global mStatus solely from t.getStatus() reported by the HAL on TYPE_SKIN sensors, and starts mHeadroomThresholds normalization at ThrottlingSeverity.LIGHT (leaving index 0 NONE as NaN). | [doc] | https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/android/server/power/ThermalManagerService.java (updateTemperatureThresholdLocked & status loop, branch master / commit 284ecc71fda8): "if (t.getType() == Temperature.TYPE_SKIN && t.getStatus() >= newStatus) {" and "for (int severity = ThrottlingSeverity.LIGHT;" | AOSP Android framework (applies to Fold 7) |
| K12 | Samsung's HAL implements a 3.0 °C downward hysteresis below SEVERE (45 °C trip held until < 42.0 °C), and placing 38 °C in hotThrottlingThresholds[0] (NONE) points to adjacent-slot clear floors (42.0, 40.0, 38.0 °C) in Samsung's HAL. | [inferred] | Follows from K11 and Fold 7 premises (SKIN thresholds 38, 40, 42, 45, 47, 60, 90 C, headroom NaN, 0.833, 0.90, 1.0, 1.067, 1.5, 2.5, live SKIN = 42.0 C with mStatus = 3). | Galaxy Z Fold 7 (SM-F966U1) |
| K13 | Decomposing Fold 7 SKIN into a fast AP-coupled transient (τ_fast = 10.5 s, +6.5 °C step) plus slow bulk soak (τ_bulk = 540 s, +9.5 °C above 29.0 °C rest) explains the +3.99 °C rise in 10 s, the drop from 45.0 °C to 35.81 °C at 3 min, and SKIN = 31.7 °C when BAT = 16 °C. | [inferred] | Follows from K1 (pivot(AP)), K5 (SIOP:: SKINF/SKINB/AP2), quantitative verification, and Fold 7 premises. | Galaxy Z Fold 7 (SM-F966U1) |
| K14 | The Galaxy Z Fold 7 (SM-F966U / SM-F966U1 / SM-F966B) uses board codename q7q. | [report] | https://github.com/BuSung-dev/Root-My-Galaxy-Payloads/blob/main/support/targets-v3.json (branch main): `"payloadId": "q7q-F966USQU9BZDN", "displayName": "Galaxy Z Fold 7 \| Kernel 6.6.98", "models": ["SM-F966U", "SM-F966U1"]` | (not given) |
| K15 | SM-F966* does not appear on Samsung Open Source's static mobile upload page, and opensource.samsung.com search pages (which index SM-S938B_17_Opensource.zip and SM-S936B_17_Opensource.zip for S25 Ultra/S25+) could not be opened directly. | [lead] | https://opensource.samsung.com/uploadList?menuItem=mobile&classification1=mobile_phone (opened; SM-F966 absent); https://opensource.samsung.com/uploadSearch?searchValue=s938b failed to open in full (unconfirmed search pointer; no reconstructed quote). | Galaxy Z Fold 7 (q7q) & Galaxy S25+/Ultra (pa2q/pa3q) |
| K16 | Samsung kernels probe board thermistors via sec_thermistor (sec-ap-thermistor) and expose deci-Celsius readings at /sys/class/sec/sec-ap-thermistor/temperature. | [report] | https://xdaforums.com/t/rom-16-gts7xlwifi-gts7lwifi-gts7xl-gts7l-minsos-1-2-3-one-ui-8-5-for-the-galaxy-tab-s7-and-s7-10-24-2026.4796642/page-12 (10-24-2026): "cat /sys/class/sec/sec-ap-thermistor/temperature. It prints tenths of a degree, so 385 means 38.5." | Samsung Galaxy Tab S7 (gts7xl, Snapdragon 865) |

### B. Tests and Commands (Part 1)

| Command | Needs | Access confirmed? | Expected output | What it decides |
|---|---|---|---|---|
| `adb -s "$ADDR" shell grep -E 'SIOP_POLICY_FILENAME' /system/etc/floating_feature.xml /vendor/etc/floating_feature.xml` | adb only | untested: may be denied (0644 reported on older One UI, unconfirmed on F966U1) | `<SEC_FLOATING_FEATURE_SYSTEM_CONFIG_SIOP_POLICY_FILENAME>siop_q7q_sm8750</...>` | Exact Fold 7 SIOP policy name (SHA-256 decryption key for SamsungSIOPCrypt). |
| `adb -s "$ADDR" shell pm path com.sec.android.sdhms` then `adb -s "$ADDR" pull <path> ./sdhms.apk` and host `unzip -l ./sdhms.apk` | adb only | yes (private/shell.te r_dir_file(shell, apk_data_file)) | Pulls SamsungDeviceHealthManagerService.apk and lists siop_model / policy resource path | Obtains the encrypted One UI 8 SIOP XML for offline decryption without root. |
| 1-Hz `adb -s "$ADDR" shell dumpsys thermalservice` for 60 s with BR62 cooler on upper AP backplate vs lower BAT backplate | cool phone + game running | yes ([F7] premise) | AP, BAT, SUBBAT, and SKIN trajectories in °C | Confirms or refutes whether SKIN is driven by pivot(AP) rather than BAT on the Fold 7. |
| 1–2 s `adb -s "$ADDR" shell dumpsys thermalservice` for 240 s after stopping play from SKIN > 45.2 °C | game running -> cool-down | yes ([F7] premise) | SKIN, AP, and mStatus (3 -> 2 -> 1 -> 0) vs elapsed time | Measures τ_fast collapse and distinguishes slot-shifted clear thresholds (42.0 / 40.0 / 38.0 °C) from a uniform 3.0 °C delta. |

### C. Not Found (Part 1)

- Primary-source acronym expansion of LRP: Searched Samsung open-source kernel repositories on GitHub (GoRhanHee/android_kernel_samsung_sm8550, daglaroglou/android_kernel_samsung_a54x, LineageOS/android_kernel_samsung_sm7325, LineageOS/android_kernel_samsung_s5e9925), Google Patents ("Samsung Electronics" + "LRP" + "thermistor" / "temperature" / "battery" / "Linear Regression"), and Samsung issue logs. No primary source defines LRP.
- SamsungSIOPCrypt Python code (siopcrypt), repository issues, exact internal APK path, and a decrypted SIOP XML sample: Opened https://github.com/PeterKnecht93/SamsungSIOPCrypt, which returned the full README and file list, but sub-links to siopcrypt, commit diffs, and /issues were inaccessible, and no public repo provided a verbatim decrypted One UI 8 SIOP XML.
- Exact SM-F966* (q7q) open-source zip name and pa1q/pa2q/pa3q/q7q .dtsi thermal-zone definitions: Checked https://opensource.samsung.com/uploadList?menuItem=mobile&classification1=mobile_phone, https://opensource.samsung.com/uploadSearch?searchValue=s938b (inaccessible), etonedemid/pa2q-pmos (notes pure GKI 6.6 contains no SM8750 DTS), yucca-a/kernel_samsung_sm8750 (Code tab inaccessible), SavedByLight/android_device_samsung_pa3q, and WildKernels/Samsung_KernelSU_SUSFS.

## Part 2. Repeat Runs: A Test Design That Can Be Trusted

### Published sustained mobile benchmark variation (prose, as written)

- MLPerf Mobile Inference Benchmark (Reddi et al., MLSys 2022): Tests commercial phones on battery power (full charge recommended beforehand to avoid power-saving modes) in a controlled 20 °C to 25 °C room with an air gap and no flush surface contact, measuring single-stream 90th-percentile latency over ≥1,024 samples and ≥60 seconds, with 0 to 5 minute breaks between individual tests and a 10-minute cooldown between full suites. Under those controls, MLPerf Mobile sets its independent reproduction audit margin at ±5% of vendor-reported latency and throughput.
- 3DMark Stress Tests (UL Solutions & Fold 7 Sustained Data): UL's Wild Life Extreme and Solar Bay Stress Tests run 20 continuous loops over ~20 minutes without loading breaks and report within-run Frame Rate Stability = (fpsLow / fpsHigh) × 100, requiring ≥97% to pass, without publishing a cross-run CV table. On the Galaxy Z Fold 7 (SM8750), BandicootLab's test (Updated June 4, 2026) reports a peak Wild Life Extreme score of 6,615 dropping to 48.1% sustained stability over 20 loops.
- Academic Mobile Studies: Neural-latency benchmark suites suppress thermal drift by attaching physical cooling fans to the back of each phone, locking clocks, and averaging 256 GPU kernel dispatches, while benchmark methodology papers warn that three repetitions only bound the median and observed range rather than characterizing the run-to-run distribution. Combining MLPerf Mobile's 5% reproducibility bound with this Fold 7's measured within-run noise (0.1–1.2% unthrottled; 5–8% throttled) brackets realistic single-arm sustained run-to-run CV (σ) between 2%–3% (smooth metrics under strict start gating) and 5%–8% (throttled metrics under uncontrolled HVAC drift).

### Metric selection, pairing math, sample sizes, and choice of statistic (prose, as written; formulas re-typed)

Because Banana Native enforces discrete 60 / 30 / 20 fps steps, fps and wall-clock frame interval (1000 / fps) censor all GPU improvements that stay within a cap step (e.g., cutting outdoor GPU render time from 48 ms to 35 ms still logs 20.0 fps) and jump discontinuously at step boundaries (20 -> 30 fps). Use two continuous co-primary metrics averaged over steady-state minutes [10, 30] (240 five-second windows per run, discarding the [0, 10 min) warm-up transient): (1) mean active GPU ms/frame (verifying on Night 1 that GPU ms moves continuously below 50.0 ms when capped at 20 fps, rather than including VSync sleep), and (2) mean thermal headroom over minutes 10–30 (H = (SKIN − 15) / 30). Avoid time to thermal status as a primary metric because an effective cooler right-censors runs that never reach LIGHT (40 °C) or SEVERE (45 °C), and treat headroom slope and clock caps as secondary diagnostics.

Let each arm have single-arm relative run-to-run SD σ (CV) and within-night correlation ρ between Run 1 and Run 2. Across n paired nights (n runs per arm), nightly differences D_i = Y_B,i − Y_A,i have SD σ_D = σ√(2(1 − ρ)) and degrees of freedom ν = n − 1 (versus SE_unp = σ√(2/n) and ν = 2n − 2 when unpaired). Using the exact non-central t cumulative distribution F_t,ν,λ, the required runs per arm n for relative effect δ at two-sided α = 0.05 and power 1 − β = 0.80 is the smallest integer satisfying:

1 − F_t,ν,λ(t_0.975,ν) + F_t,ν,λ(−t_0.975,ν) ≥ 0.80, λ_paired = δ√n / (σ√(2(1 − ρ))), ν = n − 1

Because pairing sacrifices degrees of freedom (n − 1 vs 2n − 2), pairing lowers the minimum detectable effect at 80% power if and only if within-night correlation exceeds:

ρ*(n) = 1 − ½ (d_unp(n) / d_z,paired(n))²

which evaluates to 0.557 at n = 3, 0.374 at n = 4, 0.276 at n = 5, and 0.217 at n = 6. Scheduling nights in counterbalanced AB / BA / BA / AB blocks ensures any constant Run-1-to-Run-2 warm-soak or battery-voltage carry-over cancels identically in the mean difference.

### Deliverable: runs per arm (nights) vs detectable effect size (two-sided α = 0.05)

| Single-Arm Run-to-Run CV (σ) | Target Effect (δ) | Unpaired (80% Power, df = 2n − 2) | Paired ρ = 0.0 (80%, df = n − 1) | Paired ρ = 0.50 (80%) | Paired ρ = 0.75 (80%) | Paired ρ = 0.50 (90%) | Practical Schedule |
|---|---|---|---|---|---|---|---|
| 2.0% | 5% | 4 | 5 | 4 | 3 | 5 | 4 nights (AB/BA/BA/AB) |
| 2.0% | 15% | 2 | 3 | 3 | 3 | 3 | 4 nights (AB/BA/BA/AB) |
| 2.0% | 30% | 2 | 3 | 2 | 2 | 2 | 2–4 nights (AB/BA) |
| 3.0% | 5% | 7 | 8 | 6 | 4 | 7 | 6 nights (AB/BA/BA/AB/AB/BA) |
| 3.0% | 15% | 3 | 3 | 3 | 3 | 3 | 4 nights (AB/BA/BA/AB) |
| 3.0% | 30% | 2 | 3 | 3 | 2 | 3 | 4 nights (AB/BA/BA/AB) |
| 5.0% | 5% | 17 | 18 | 10 | 7 | 13 | 8–10 nights (balanced pairs) |
| 5.0% | 15% | 4 | 5 | 4 | 3 | 4 | 4 nights (AB/BA/BA/AB) |
| 5.0% | 30% | 2 | 3 | 3 | 3 | 3 | 4 nights (AB/BA/BA/AB) |
| 6.5% | 5% | 28 | 29 | 16 | 9 | 20 | 16 nights (prefer headroom metric) |
| 6.5% | 15% | 5 | 6 | 4 | 4 | 5 | 4 nights (AB/BA/BA/AB) |
| 6.5% | 30% | 3 | 4 | 3 | 3 | 3 | 4 nights (AB/BA/BA/AB) |
| 8.0% | 5% | 42 | 43 | 23 | 13 | 29 | Infeasible on noisy metric |
| 8.0% | 15% | 6 | 7 | 5 | 4 | 6 | 6 nights (AB/BA/BA/AB/AB/BA) |
| 8.0% | 30% | 3 | 4 | 3 | 3 | 4 | 4 nights (AB/BA/BA/AB) |

Statistic & Worked Example: Use the paired t-test for hypothesis testing and absolute CIs, plus Fieller's exact paired confidence interval for percentage change (R − 1) × 100%, where R = μ_B / μ_A. Never use Wilcoxon signed-rank below n = 6 pairs (minimum exact two-sided p = 2 / 2^n is 0.250 at n = 3, 0.125 at n = 4, and 0.0625 at n = 5, first reaching 0.03125 at n = 6), and avoid small-sample bootstrap percentile CIs below n = 8 (undercoverage). With R̂ = Ȳ_B / Ȳ_A, t* = t_0.975,n−1, v11 = s_A² / n, v22 = s_B² / n, v12 = s_AB / n, and g = t*² v11 / Ȳ_A², Fieller's exact limits are:

R_low,high = [ (R̂ − t*² v12 / Ȳ_A²) ∓ √( (R̂ − t*² v12 / Ȳ_A²)² − (1 − g)(R̂² − t*² v22 / Ȳ_A²) ) ] / (1 − g)

Worked Example (n = 6 nights, AB / BA / BA / AB / AB / BA, mean active GPU ms/frame over min 10–30): Let Control A = [48.2, 49.6, 47.5, 50.1, 48.9, 49.3] ms (mean 48.93 ms, SD 0.952 ms, CV 1.95%) and Treatment B = [41.0, 42.5, 40.6, 42.8, 41.9, 42.0] ms (mean 41.80 ms, SD 0.851 ms, CV 2.04%). Between-night room drift gives r_AB = 0.9899, yielding paired differences D = [−7.2, −7.1, −6.9, −7.3, −7.0, −7.3] ms (mean −7.13 ms, SD 0.163 ms). Report as: "Across n = 6 counterbalanced nights, Treatment B lowered steady-state active GPU frame time (min 10–30) from 48.93 ± 0.95 ms to 41.80 ± 0.85 ms, a paired change of −7.13 ms (95% t-CI: [−7.30, −6.96] ms; t(5) = −107.0, p < 0.0001), or −14.58% (95% Fieller CI: [−14.85%, −14.31%]; Wilcoxon W = 0, exact two-sided p = 0.03125)."

### Deliverable: one-page protocol for the Fold 7 owner (as written)

- Pre-Series Shader Warm-Up (Do Not Discard Nightly Run 1): Discarding the first run of each night cuts two runs/night down to one unpaired run/night and doubles calendar time. Instead, whenever changing runner build, GPU driver, or settings, play the exact benchmark save-state route once for 3 minutes to populate the Vulkan shader/pipeline cache, then cool down for ≥40 minutes before Night 1 Run 1.
- Design & Battery Window: Run 4 counterbalanced nights (AB / BA / BA / AB) for 15%–30% effects (extending to 6 nights + AB / BA if Night 1–4 paired differences exceed 3% SD). Start Run 1 at 85%–90% battery and do not charge between Run 1 and Run 2 (charging heats BAT/CHG and alters PMIC thermal state; two 30-min runs at ~8 W use ~8 Wh of the 4,400 mAh / ~17 Wh battery, ending near 35%–40% above power-saver limits).
- Posture & Cycling-AC Control: Mount the unfolded Fold 7 in an open-frame stand with a full air gap underneath, shielded from direct HVAC vents, manual screen brightness locked, Adaptive Brightness OFF, Airplane Mode ON + Wi-Fi ON (wireless adb only). Because a 15–30 minute HVAC cycle can put Run 1 in cooling and Run 2 in heating (driving ρ < 0.37), trigger every run exactly 2 minutes after the AC/heater compressor cycles off (or hold the thermostat fixed during the 30-minute run).
- Mandatory Pre-Run Start Gate ("Same Start" Definition):
  - Time since last run: ≥40 minutes unplugged with screen off (4.44τ at τ = 9 min reduces exponential residual from a 45 °C run to ≤0.19 °C / +0.006 headroom).
  - Headroom & battery temperature gate: headroom inside [0.45, 0.50] (SKIN 28.5–30.0 °C), Run 2 headroom within ±0.015 (±0.45 °C) of Run 1, AND both BAT and SUBBAT in dumpsys thermalservice within ±0.5 °C of Run 1 (verifies deep battery-core equilibrium and records pre-run ambient proxy T_0).
  - RAM & process gate: Run adb shell am force-stop <PKG>, wait 10 s on the home screen, and log pre-run dumpsys meminfo (Free RAM) without rebooting between Run 1 and Run 2.
- Analysis Rule: Compute means over [10 min, 30 min] (240 five-second windows) for active GPU ms/frame and headroom. Report paired t-test + Fieller 95% ratio CI; if observed nightly r_AB < ρ*(n) due to room drift, analyze via unpaired ANCOVA with pre-run rested BAT temperature T_0 as covariate.

### A. Findings (Part 2)

| ID | Claim | Label | Source (URL, date, exact quote) | Device |
|---|---|---|---|---|
| P1 | MLPerf Mobile Inference requires battery-powered testing in a 20–25 °C room with an air gap, ≥1,024 samples and ≥60 s per workload, 0–5 min inter-test and 10 min inter-suite cooldowns, and audits independent reproducibility within a 5% margin. | [doc] | https://proceedings.mlsys.org/paper_files/paper/2022/file/a2b2702ea7e682c5ea2c20e8f71efb0c-Paper.pdf (2022, MLSys): "measures the 90th-percentile latency over at least 1,024 samples for a minimum run time of 60 seconds to achieve a stable performance result." (plus 20–25 °C ambient and 5% audit rule in Sec. 6.2) | Commercial Android & iOS smartphones |
| P2 | 3DMark Stress Tests execute 20 continuous loops over ~20 minutes and calculate within-run Frame Rate Stability = (fpsLow / fpsHigh) * 100, requiring ≥97% to pass, without specifying a cross-run CV figure. | [vendor] | https://support.benchmarks.ul.com/support/solutions/articles/44002134931-stress-test-result-screen (no date shown): "To pass the test, your system's frame rate stability must be at least 97% and all loops must be completed." and https://support.benchmarks.ul.com/support/solutions/articles/44002569553-how-to-run-a-benchmark-using-3dmark-for-macos: "Stress tests take 20 minutes, looping the benchmark 20 times." | Android, iOS, macOS, and Windows devices |
| P3 | In the 20-loop 3DMark Wild Life Extreme Stress Test, the Galaxy Z Fold 7 peaks at 6,615 and throttles to 48.1% within-run stability. | [F7] | https://bandicootlab.com/guide/samsung-galaxy-z-fold-7-vs-google-pixel-10-pro-fold (Updated June 4, 2026): "Stability tells a different story: the Pixel holds 77% of its peak GPU performance under sustained load, while the Samsung drops to 48.1%." | Samsung Galaxy Z Fold 7 (SM8750) vs Google Pixel 10 Pro Fold |
| P4 | Academic mobile latency suites attach rear cooling fans, enforce maximum CPU/GPU clocks, and average 256 dispatches per GPU kernel to prevent thermal drift across runs. | [doc] | https://par.nsf.gov/servlets/purl/10600099 (no date shown): "Moreover, to mitigate the impact of thermal throttling, we attach a physical cooling fan to the back of each" | Pixel 4, Mi 8 SE, Galaxy S10, Galaxy A03s, iPhone XS, iPhone 7 |
| P5 | A search-indexed smartphone inference paper points to single-frame latency mean and run-to-run SD measurements on a commodity smartphone, but the document could not be opened to verify thermal state or sample size. | [lead] | Full page could not be opened: https://arxiv.org/html/2609.07600v1 (unconfirmed pointer; no reconstructed quote) | Unconfirmed commodity smartphone |
| P6 | Three benchmark repetitions support reporting only the median and observed range and do not characterize the run-to-run variance distribution. | [doc] | https://arxiv.org/html/2609.34524v1 (no date shown; arXiv:2609.34524v1): "Three repetitions support reporting of the median and observed range but do not characterize the full run-to-run distribution." | Benchmark methodology |
| P7 | Under a discrete 60/30/20 fps cap, fps and wall-clock frame time censor sub-step render improvements; steady-state active GPU ms/frame and mean headroom over [10 min, 30 min] retain continuous sensitivity. | [inferred] | Follows from Fold 7 premises (60/30/20 fps steps; clock caps falling at headroom 0.64–0.80) and K11/P1 (headroom = (SKIN - 15)/30). | Galaxy Z Fold 7 (SM-F966U1) |
| P8 | At two runs per night (n nights = n runs/arm), within-night pairing beats unpaired testing at 80% power if and only if ρ > ρ*(n) (0.557 at n = 3, 0.374 at n = 4, 0.217 at n = 6), and AB / BA / BA / AB counterbalancing cancels linear Run-1-to-Run-2 carry-over. | [inferred] | Follows from exact non-central t calculations and P1/P6. | Statistical design for Fold 7 |
| P9 | Wilcoxon signed-rank has an exact minimum two-sided p-value of 2 / 2^n (0.250 at n = 3, 0.125 at n = 4, 0.0625 at n = 5), requiring paired t + Fieller's paired ratio CI for 4–5 night designs. | [inferred] | Follows from exact signed-rank combinatorics and Fieller's theorem verified numerically. | Statistical inference for Fold 7 |
| P10 | With Fold 7 cool-down τ = 9 min from a 45 °C peak to 29 °C rest (ΔT = 16 °C), a ≥40-minute (4.44τ) unplugged cool-down bounds residual thermal carry-over to ≤0.19 °C (+0.006 headroom). | [inferred] | Follows from Fold 7 premises (τ = 9 min, rested SKIN = 29 °C, SEVERE = 45 °C) and exponential decay math. | Galaxy Z Fold 7 (SM-F966U1) |

### B. Tests and Commands (Part 2)

| Command | Needs | Access confirmed? | Expected output | What it decides |
|---|---|---|---|---|
| `adb -s "$ADDR" shell dumpsys thermalservice` and `adb -s "$ADDR" shell dumpsys battery` after ≥40 min rest | cool phone | yes ([F7] premise) | SKIN in 28.5–30.0 °C (headroom 0.45–0.50), BAT & SUBBAT within ±0.5 °C of prior run, battery 85%–90% before Run 1 | Enforces the start-state thermal/battery gate and records local room ambient proxy T_0. |
| Check Banana Native 5-second log while capped at 20 fps outdoors (fps == 20.0) | game running | yes (runner log premise) | GPU ms varying below 50.0 ms (e.g., 34–46 ms) rather than pinned to 50.0 ms | Verifies GPU ms logs active GPU execution time rather than VSync-padded frame interval. |
| `adb -s "$ADDR" shell am force-stop <PKG>` then `adb -s "$ADDR" shell dumpsys meminfo` | cool phone | yes (private/shell.te service_manager) | Clean runner exit; baseline Free RAM and ZRAM usage logged | Standardizes pre-run RAM state across Run 1 and Run 2 without rebooting. |

### C. Not Found (Part 2)

Published cross-run CV numbers from GameBench or official UL 3DMark technical whitepapers: Searched UL support documentation (44002134931-stress-test-result-screen, 44002134915-stress-tests-screen, using-3dmark-to-measure-sustained-performance—inaccessible) and research archives (arxiv.org, usenix.org, pmc.ncbi.nlm.nih.gov, par.nsf.gov). Neither UL nor public GameBench pages provided numeric multi-run CVs for thermally throttled smartphone runs.

## Part 3. One Read-Only Platform Sitting (adb, no root, Android 16, One UI 8)

### SELinux access architecture and Samsung platform nuances (prose, as written)

- Perfetto power/gpu_frequency Bypass: Although /sys/class/kgsl/kgsl-3d0/gpuclk is denied to shell on this Fold 7, private/shell.te grants domain_auto_trans(shell, perfetto_exec, perfetto), traced_consumer socket access, and r_file_perms + unlink on /data/misc/perfetto-traces (perfetto_traces_data_file), while private/perfetto.te grants create_file_perms. Android 16 CDD [7.1.4.6/A-1-4] requires devices supporting graphics.gpu.profiler.support to emit power/gpu_frequency ftrace events (debugfs_tracing in genfs_contexts), providing exact Adreno 830 clock transitions during play.
- Why /proc/swaps, max_map_count, and zram0 Sysfs Fail: genfs_contexts labels /proc/swaps as proc_swaps, /proc/sys/vm/max_map_count as proc_max_map_count, and /devices/virtual/block/zram0 as sysfs_zram. While private/domain.te grants all domains read access to sysfs_devices_system_cpu (/sys/devices/system/cpu/*), private/shell.te contains no sysfs_zram rule (sysfs_zram is restricted to system_server, mmd, and gmscore_app). Reading dumpsys meminfo (executed by system_server) supplies the ZRAM compressed vs virtual swap totals cleanly.
- Samsung dumpsys battery Units & Updatable GPU Driver Keys: AOSP BatteryService prints voltage in millivolts (mV) and temperature in tenths of °C (0.1 °C), while on this Fold 7 current now is established to be in microamps (µA) (so instantaneous battery power is P = |I_µA| × V_mV × 10⁻⁹ W; note that some older Samsung phones such as the Galaxy S21 FE and A52s reported small milliamp-scale integers in current now, so never apply mA scaling on the Fold 7). Likewise, AOSP GraphicsEnvironment.java defines com.android.graphics.developerdriver.enable (METADATA_DEVELOPER_DRIVER_ENABLE) strictly as an app <meta-data> manifest flag opting into pre-release driver APKs (com.qualcomm.qti.gpudrivers.sun.api35 on SM8750), not a GPU profiling switch.
- Which Apps One UI Treats as Games: Alongside Android's cmd game list-modes, Samsung's Game Optimizing Service (com.samsung.android.game.gos) runs SemGameManager.isGamePackage() (SGM:SemGameManager) on app focus changes, logging pkgName=<pkg>, ret=true or ret=false.

### A. Findings (Part 3)

| ID | Claim | Label | Source (URL, date, exact quote) | Device |
|---|---|---|---|---|
| S1 | Android CDD [7.1.4.6] requires handhelds to declare GPU profiling support via graphics.gpu.profiler.support and, when supported ([7.1.4.6/A-1-4] in Android 16 CDD), report power/gpu_frequency tracepoints. | [doc] | https://source.android.com/docs/compatibility/16/android-16-cdd (no date shown): "MUST report a GPU Frequency tracepoint as specified by the format: power/gpu_frequency." and https://source.android.com/docs/compatibility/12/android-12-cdd: "via a system property graphics. gpu. profiler. support" | Android 16 compatible devices (applies to Fold 7) |
| S2 | Perfetto records GPU frequency on Android through the linux.ftrace data source using ftrace_events: "power/gpu_frequency" (and GPU memory via gpu_mem/gpu_mem_total). | [doc] | https://perfetto.dev/docs/data-sources/gpu (no date shown): "GPU frequency is collected via ftrace:" and "ftrace_events: \"power/gpu_frequency\"" | Android / Perfetto |
| S3 | AOSP SELinux transitions shell to perfetto, allows perfetto to create trace files in /data/misc/perfetto-traces, and allows shell to read and unlink them. | [doc] | https://android.googlesource.com/platform/system/sepolicy/+/main/private/shell.te (Perfetto rules, blob 492d8f5da2658cfdc6c96334583c448f4f975476 on main): "domain_auto_trans(shell, perfetto_exec, perfetto)" and "allow shell perfetto_traces_data_file:file { r_file_perms unlink };"; https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android15-release/private/perfetto.te (blob 07d43996c843c474851729c88387cc564d14b76e on android15-release): "allow perfetto perfetto_traces_data_file:file create_file_perms;" | AOSP SEPolicy |
| S4 | AOSP private/shell.te grants shell read_logd(shell) for logcat and service_manager find across non-excluded services (power, powerstats, IPowerStats/default, performance_hint, batterystats, battery, activity, gpu). | [doc] | https://android.googlesource.com/platform/system/sepolicy/+/main/private/shell.te (logd & service_manager rules, blob 492d8f5da2658cfdc6c96334583c448f4f975476 on main): "read_logd(shell)" and "allow shell servicemanager:service_manager list;" (service labels in private/service_contexts, blob 67c84d5de4174c963054a4ec6251d86c1369a3dd) | AOSP SEPolicy |
| S5 | dumpsys powerstats checks DumpUtils.checkDumpPermission and outputs available PowerEntities, available Channels, available EnergyConsumers, and PowerStatsLogger stats. | [doc] | https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/powerstats/PowerStatsService.java (function dump(), blob 89fa9b61b7457609219aa2d8b7c0c4c3d7241342 on refs/heads/main): "if (!DumpUtils.checkDumpPermission(mContext, TAG, pw)) return;" and "PowerStatsService dumpsys: available EnergyConsumers" | AOSP Android framework |
| S6 | BatteryStatsService supports --model power-profile to force PowerProfile estimation even when measured energy rails exist, and CDD [8.4/H-0-4] mandates dumpsys batterystats access for shell. | [doc] | https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/android/server/am/BatteryStatsService.java (help text, branch master): " --model power-profile: use the power profile model" and CDD [8.4/H-0-4] (https://android.googlesource.com/platform/compatibility/cdd/+/refs/heads/android11-prebuilt-test/2_device-types/2_2_handheld-reqs.md) | AOSP Android framework |
| S7 | dumpsys performance_hint (HintManagerService, labeled hint_service) checks DumpUtils.checkDumpPermission, allowing shell to inspect active ADPF hint sessions. | [doc] | https://android.googlesource.com/platform/frameworks/base/+/aml_ase_351412000%5E1..aml_ase_351412000/ (file services/core/java/com/android/server/power/hint/HintManagerService.java, dump, tag aml_ase_351412000): "DumpUtils.checkDumpPermission(getContext(), TAG, pw))" and private/service_contexts (main): "performance_hint u:object_r:hint_service:s0" | AOSP Android framework |
| S8 | AOSP genfs_contexts labels /sys/devices/system/cpu as sysfs_devices_system_cpu, and private/domain.te grants read access (r_dir_file) to all domains including shell (subject to DAC file permissions and vendor labels). | [doc] | https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/genfs_contexts (blob 3d361489dea9eec85f67e11ff8deb5065078fbaa on refs/heads/main): "genfscon sysfs /devices/system/cpu u:object_r:sysfs_devices_system_cpu:s0" and https://android.googlesource.com/platform/system/sepolicy/+/master/private/domain.te (master): "r_dir_file(domain, sysfs_devices_system_cpu)" | AOSP SEPolicy |
| S9 | AOSP genfs_contexts isolates /devices/virtual/block/zram0 as sysfs_zram, /proc/swaps as proc_swaps, and /proc/sys/vm/max_map_count as proc_max_map_count, with no sysfs_zram allow rule in private/shell.te. | [doc] | https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/genfs_contexts (blob 3d361489dea9eec85f67e11ff8deb5065078fbaa on refs/heads/main): "genfscon sysfs /devices/virtual/block/zram0 u:object_r:sysfs_zram:s0" and "genfscon proc /swaps u:object_r:proc_swaps:s0" (zram absent from private/shell.te) | AOSP SEPolicy |
| S10 | CachedAppOptimizer.dump() outputs compaction/freezer configuration, Performed / Requested: (Some and Full), throttle counts, and Total Delta Anon RSS (KB). | [doc] | https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/android/server/am/CachedAppOptimizer.java (function dump(PrintWriter pw), branch master): "pw.println(\" Performed / Requested:\");" and "pw.println(\" Total Delta Anon RSS (KB) : \" + mTotalDeltaAnonRssKBs);" | AOSP Android framework |
| S11 | ThermalManagerService implements cmd thermalservice headroom accepting forecast seconds in [0, 60] (DEFAULT_FORECAST_SECONDS = 10). | [doc] | https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/android/server/power/ThermalManagerService.java (constants & shell switch, branch master): "public static final int DEFAULT_FORECAST_SECONDS = 10;" and "case \"headroom\":" | AOSP Android framework |
| S12 | BatteryService reports voltage in millivolts (mV) and temperature in tenths of °C (0.1 °C), while on the Fold 7 dumpsys battery "current now" is in microamps (µA). | [doc] | https://android.googlesource.com/platform/frameworks/base/+/33f5ddd/services/core/java/com/android/server/BatteryService.java (class javadoc, commit 33f5ddd): "\"voltage\" - int, current battery voltage in millivolts" (plus Fold 7 current now in µA premise) | AOSP framework & Galaxy Z Fold 7 (SM-F966U1) |
| S13 | com.android.graphics.developerdriver.enable is an application manifest <meta-data> constant in GraphicsEnvironment.java opting into pre-release GPU driver APKs (com.qualcomm.qti.gpudrivers.sun.api35 on SM8750), not a profiling property. | [doc] | https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/java/android/os/GraphicsEnvironment.java (METADATA_DEVELOPER_DRIVER_ENABLE, commit b27fecd0ffb3): "private static final String METADATA_DEVELOPER_DRIVER_ENABLE = \"com.android.graphics.developerdriver.enable\";" and https://github.com/microsoft/onnxruntime/issues/28899: "Pre-release Game Driver: com.qualcomm.qti.gpudrivers.sun.api35" | AOSP framework & Galaxy S25 (SM8750) |
| S14 | GpuService.cpp dispatches cmd gpu vkjson (cmdVkjson) to dump Vulkan instance/device capabilities as JSON, though its shell permission check could not be opened in full. | [doc] | https://android.googlesource.com/platform/frameworks/native/+/main/services/gpuservice/GpuService.cpp (function cmdVkjson, branch main / commit 1bcbf26f6c31294962930216798720c389af2561): "cmdVkjson(out, err);" | AOSP native gpuservice |
| S15 | One UI identifies game packages through Samsung Game Optimizing Service (com.samsung.android.game.gos) calling SemGameManager.isGamePackage(), logging ret=true or ret=false under SGM:SemGameManager. | [report] | https://oddity.oddineers.co.uk/2026/06/26/deconstructing-one-ui-mapping-the-screen-interception-and-telemetry-inside-the-samsung-browser/ (June 2026): "06-23 19:24:58.666 9600 10083 D SGM:SemGameManager: isGamePackage(), pkgName=com.sec.android.app.sbrowser, ret=false" | Samsung One UI device |
| S16 | The kernel ntsync driver (drivers/misc/ntsync.c, /dev/ntsync) ships in Android's android16-6.12 common kernel and custom kernel backports rather than stock 6.6.57-android15-8. | [doc] | https://android.googlesource.com/kernel/common/+/refs/tags/android16-6.12-2025-06_r51/drivers/misc/ntsync.c (header comment, tag android16-6.12-2025-06_r51): "ntsync.c - Kernel driver for NT synchronization primitives." | Android Common Kernel 6.12 vs Fold 7 6.6.57 |

### B. Tests and Commands (Part 3; ordered cool-idle first, static inventory second, active game third, cool-down fourth)

| Command | Needs | Access confirmed? | Expected output | What it decides |
|---|---|---|---|---|
| dumpsys thermalservice | cool phone (Phase 1) | yes ([F7] premise) | AP, BAT, SUBBAT, SKIN, USB, CP, PA temperatures, mStatus, and thresholds | Establishes rested baseline (SKIN ~29 °C, headroom ~0.47) before waking big cores. |
| cmd thermalservice headroom 0 and cmd thermalservice headroom 10 | cool phone (Phase 1) & game running (1–2 s poll) | untested: may be denied (runHeadroom() permission check unverified) | Float headroom (0.467) and 10 s forecast, or SecurityException | Whether low-overhead cmd polling works and how Android's 10 s forecast tracks SKIN ramps. |
| dumpsys battery | cool phone (Phase 1) & game running (1–2 s poll) | yes ([F7] premise + BatteryService.java) | level, voltage (mV), temperature (0.1 °C), current now (µA), charge counter | Measures real idle and active board wattage (P = (truncated in the paste) |
| cat /sys/devices/system/cpu/cpufreq/policy*/{related_cpus,scaling_max_freq} | cool phone (Phase 1) & game running (1–2 s poll) | yes (domain.te sysfs_devices_system_cpu + [F7] logged caps premise) | Core masks (0–5 at 3.53 GHz, 6–7 at 4.47 GHz) and live kHz ceilings | Tracks exact rows of the 23-row limit,max_table vs thermal headroom. |
| cat /sys/devices/system/cpu/cpufreq/policy*/stats/time_in_state and /sys/devices/system/cpu/cpufreq_limit/* | cool phone (Phase 1) & game running | untested: may be denied (DAC file modes / vendor SELinux labels unconfirmed) | Per-OPP residency ticks and active cpufreq_limit client votes, or Permission denied | Whether CPU frequency residency and Samsung limiter votes are readable without Perfetto. |
| cat /sys/class/kgsl/kgsl-3d0/{thermal_pwrlevel,max_pwrlevel} | cool phone (Phase 1) & game running (1–2 s poll) | yes ([F7] premise: both 0 at rest) | Integer power level (0 = 1,200 MHz peak; >0 = throttled) | Zero-overhead GPU thermal cap index during play. |
| cat /sys/class/kgsl/kgsl-3d0/{gpubusy,max_gpuclk,gpu_clock_stats} and /sys/kernel/gpu/* | cool phone (Phase 1) & game running | untested: may be denied (gpuclk denied per [F7] premise; sysfs_kgsl / /sys/kernel/gpu unconfirmed) | GPU busy/total µs, MHz ceiling, OPP residency, or Permission denied | Which non-Perfetto GPU utilization and clock cap nodes are readable on retail One UI 8. |
| cat /sys/class/sec/sec-*-thermistor/temperature and /sys/class/thermal/thermal_zone*/{type,temp} | cool phone (Phase 1) | untested: may be denied (vendor sysfs labels unconfirmed) | Deci-Celsius / milli-Celsius physical thermistors and TSENS zones, or Permission denied | Enumerates physical thermistors (sec-ap-thermistor) and thermal zones on q7q. |
| getprop graphics.gpu.profiler.support & getprop persist.traced.enable | adb only (Phase 2) | yes (CDD [7.1.4.6] & [6.1/H-0-6]) | true and 1 | Confirms GPU profiling compliance and traced daemon readiness. |
| getprop filtered for ro.gfx.driver.*, graphics.gpu.*, siop, sdhms, ssrm + floating_feature.xml grep | adb only (Phase 2) | untested: may be denied (vendor property_contexts may hide keys) | ro.gfx.driver.* package name and SIOP policy filename | Identifies updatable GPU driver hooks and the Fold 7's SIOP policy key. |
| pm path com.qualcomm.qti.gpudrivers.sun.api35 (plus com.sec.android.sdhms, com.samsung.android.game.gos) | adb only (Phase 2) | yes (private/shell.te apk_data_file) | package:/vendor/app/... or empty stdout | Checks whether a pre-release SM8750 (sun) GPU driver APK is installed and locates SDHMS/GOS APKs. |
| cmd gpu vkjson | adb only (Phase 2) | untested: may be denied (GpuService.cpp permission guard unverified) | Full Vulkan JSON profile (driver 0800.39, extensions, limits) | Reveals exact Adreno 830 Vulkan feature/extension support for Banana Native. |
| ls -laZ /dev/ntsync | adb only (Phase 2) | untested: may be denied (shell.te allows /dev getattr; device node likely absent on 6.6.57) | Device node context or No such file or directory | Confirms whether kernel NT sync primitives exist on stock 6.6.57-android15-8. |
| dumpsys power, dumpsys powerstats, dumpsys batterystats --model power-profile | adb only (Phase 2) | yes (private/shell.te + PowerStatsService + BatteryStatsService) | Wake locks, PowerEntities, EnergyConsumers, and PowerProfile mAh estimates | Determines whether SM8750 exposes hardware energy rails (EnergyConsumers) to Android. |
| dumpsys batterystats --power-profile, dumpsys batterystats --measured-energy, dumpsys android.hardware.power.stats.IPowerStats/default, dumpsys vendor.perfservice | adb only (Phase 2) | untested: may be denied (standalone flags and vendor/HAL binder dumps unverified) | Component power dump / Qualcomm perf lock state, or Unknown option / Permission denied | Tests direct measured-energy flags and vendor perf-boost visibility. |
| dumpsys meminfo, /sys/block/zram0/{mm_stat,io_stat}, dumpsys activity cao (plus dumpsys activity settings fallback) | adb only (Phase 2) & game running (Phase 3) | dumpsys meminfo & activity yes; zram0/* & cao arg untested: may be denied (sysfs_zram omitted from shell.te) | RAM breakdown, ZRAM compression ratio, and CachedAppOptimizer compaction/freezer counts | Checks whether 16 GB RAM incurs any ZRAM swap I/O or background compaction CPU load. |
| cmd game list-modes <PKG>, dumpsys game, and logcat -d filtered for SGM / SemGameManager | game running (Phase 3) | dumpsys game & logd read yes; cmd game list-modes & retail SGM tag emission untested: may be denied | Game modes [1, 2, 3] and SGM:SemGameManager: isGamePackage(), pkgName=..., ret=true/false | Settles whether Android and Samsung GOS treat Banana Native as a game. |
| dumpsys performance_hint | game running (Phase 3) | yes (HintManagerService checkDumpPermission) | Active ADPF hint sessions, target/actual durations (ns), thread TIDs | Shows whether Banana Native submits Android ADPF CPU/GPU boost hints. |
| 20 s perfetto -c - --txt -o /data/misc/perfetto-traces/f7_gpu_20s.pftrace (power/gpu_frequency, power/cpu_frequency_limits, thermal/thermal_temperature, gpu_mem/gpu_mem_total) | game running (Phase 3) | yes (private/shell.te + private/perfetto.te + CDD [7.1.4.6/A-1-4]) | Binary .pftrace pulled to host and deleted from /data/misc/perfetto-traces | Measures true live Adreno 830 GPU clock frequencies (MHz) under heavy scene load. |
| logcat -d -b main,system -v threadtime filtered for SDHMS, SIOP::, ATC, thermal_core, vendor.samsung.hardware.thermal | game running (Phase 3) & cool-down (Phase 4) | logd read yes (read_logd(shell)); retail SIOP::/ATC emission untested: may be denied | thermal_core: pivot(AP) : ..., skin : ... and/or SIOP:: sub-channels | Reveals live pivot(AP) and SKINF/SKINB values without root. |

### Deliverable: single Linux host shell script (f7_sitting.sh), as written

```bash
#!/usr/bin/env bash
# 30-minute read-only platform sitting for Galaxy Z Fold 7 (SM-F966U1, Android 16, One UI 8.0)
# Usage: ADDR="192.168.1.50:39123" PKG="org.banana.native" ./f7_sitting.sh
# Writes ONLY to local host directory ./f7_sitting_<timestamp>/, except the 20s Perfetto trace
# in /data/misc/perfetto-traces/f7_gpu_20s.pftrace (pulled and unlinked immediately).

set -u

ADDR="${ADDR:-${1:-}}"
PKG="${PKG:-${2:-}}"
POLL_DURATION_SEC="${POLL_DURATION_SEC:-1080}"        # 18 min active play polling (2 s interval)
COOLDOWN_DURATION_SEC="${COOLDOWN_DURATION_SEC:-240}" # 4 min post-stop hysteresis sweep

if [[ -z "$ADDR" ]]; then
  echo "ERROR: Pass device address as ADDR=<ip:port_or_serial> [PKG=<runner_pkg>]." >&2
  exit 1
fi

TS="$(date +%Y%m%d_%H%M%S)"
OUTDIR="./f7_sitting_${TS}"
mkdir -p "$OUTDIR"
MANIFEST="${OUTDIR}/00_summary_manifest.tsv"
printf "FILE\tACCESS_NOTE\tBYTES\tRESULT\n" > "$MANIFEST"

adb_sh() {
  adb -s "$ADDR" shell "$@"
}

capture_cmd() {
  local fname="$1"
  local access_note="$2"
  local remote_cmd="$3"
  local outpath="${OUTDIR}/${fname}"

  adb_sh "$remote_cmd" > "$outpath" 2>&1
  local rc=$?
  local bytes
  bytes=$(wc -c < "$outpath" | tr -d ' ')
  local result="OK"

  if grep -qiE "permission denied|securityexception|avc: denied|cannot open|inaccessible" "$outpath"; then
    result="DENIED_OR_PARTIAL"
  elif grep -qiE "no such file|can't find service|service .* does not exist|unknown option|unknown command" "$outpath"; then
    result="MISSING_NODE_OR_FLAG"
  elif [[ "$bytes" -eq 0 || "$rc" -ne 0 ]]; then
    result="EMPTY_OR_RC_${rc}"
  fi

  printf "%s\t%s\t%s\t%s\n" "$fname" "$access_note" "$bytes" "$result" >> "$MANIFEST"
  printf "[%s] %-45s -> %-20s (%s B)\n" "$(date +%H:%M:%S)" "$fname" "$result" "$bytes"
}

echo "=== Checking ADB connection to $ADDR ==="
adb -s "$ADDR" get-state >/dev/null || { echo "ERROR: Cannot reach $ADDR over adb." >&2; exit 1; }

# PHASE 1 (00:00 - 02:00): COOL, IDLE PHONE BASELINE (MUST RUN FIRST)
echo "=== PHASE 1: Cool, Idle Phone Baseline ==="
capture_cmd "01_idle_thermalservice.txt" "confirmed" "dumpsys thermalservice"
capture_cmd "02_idle_headroom_0s.txt" "untested: may be denied" "cmd thermalservice headroom 0"
capture_cmd "03_idle_headroom_10s.txt" "untested: may be denied" "cmd thermalservice headroom 10"
capture_cmd "04_idle_battery.txt" "confirmed (current now=uA, voltage=mV, temperature=0.1C)" "dumpsys battery"
capture_cmd "05_idle_cpufreq_scaling_and_cpus.txt" "confirmed" \
  "for p in /sys/devices/system/cpu/cpufreq/policy*; do echo \"=== \$p ===\"; cat \"\$p/related_cpus\" 2>&1; cat \"\$p/scaling_max_freq\" 2>&1; done"
capture_cmd "06_idle_cpufreq_time_in_state.txt" "untested: may be denied" \
  "for p in /sys/devices/system/cpu/cpufreq/policy*; do echo \"=== \$p/stats/time_in_state ===\"; cat \"\$p/stats/time_in_state\" 2>&1; done"
capture_cmd "07_idle_cpufreq_limit_samsung.txt" "untested: may be denied" \
  "ls -laZ /sys/devices/system/cpu/cpufreq_limit/ 2>&1; for f in /sys/devices/system/cpu/cpufreq_limit/*; do echo \"=== \$f ===\"; cat \"\$f\" 2>&1; done"
capture_cmd "08a_idle_kgsl_thermal_pwrlevel.txt" "confirmed" \
  "cat /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel; cat /sys/class/kgsl/kgsl-3d0/max_pwrlevel"
capture_cmd "08b_idle_kgsl_gpubusy.txt" "untested: may be denied" "cat /sys/class/kgsl/kgsl-3d0/gpubusy"
capture_cmd "08c_idle_kgsl_max_gpuclk.txt" "untested: may be denied" "cat /sys/class/kgsl/kgsl-3d0/max_gpuclk"
capture_cmd "08d_idle_kgsl_gpu_clock_stats.txt" "untested: may be denied" "cat /sys/class/kgsl/kgsl-3d0/gpu_clock_stats"
capture_cmd "09_idle_sys_kernel_gpu.txt" "untested: may be denied" \
  "ls -laZ /sys/kernel/gpu/ 2>&1; for f in /sys/kernel/gpu/*; do echo \"=== \$f ===\"; cat \"\$f\" 2>&1; done"
capture_cmd "10_idle_sec_thermistors_and_tz.txt" "untested: may be denied" \
  "for f in /sys/class/sec/sec-*-thermistor/temperature; do echo \"=== \$f ===\"; cat \"\$f\" 2>&1; done; for z in /sys/class/thermal/thermal_zone*; do echo -n \"\$z: \"; cat \"\$z/type\" 2>&1 | tr '\n' ' '; cat \"\$z/temp\" 2>&1; done"

# PHASE 2 (02:00 - 06:00): STATIC PROPERTIES, DRIVERS, POWER & MEMORY INVENTORY
echo "=== PHASE 2: Static Properties, Drivers, Power & Memory Inventory ==="
capture_cmd "11_prop_gpu_profiler_support.txt" "confirmed" "getprop graphics.gpu.profiler.support; getprop persist.traced.enable"
capture_cmd "12_props_siop_sdhms_ssrm_gfx.txt" "untested: may be denied" "getprop | grep -iE 'ro\.gfx\.driver|graphics\.gpu|siop|sdhms|ssrm'"
capture_cmd "13_floating_feature_siop_key.txt" "untested: may be denied" "grep -iE 'SIOP|SSRM' /system/etc/floating_feature.xml /vendor/etc/floating_feature.xml"
capture_cmd "14_pm_path_sun_prerelease_driver.txt" "confirmed" "pm path com.qualcomm.qti.gpudrivers.sun.api35; pm path com.sec.android.sdhms; pm path com.samsung.android.game.gos"
capture_cmd "15_cmd_gpu_vkjson.json" "untested: may be denied" "cmd gpu vkjson"
capture_cmd "16_dev_ntsync.txt" "untested: may be denied" "ls -laZ /dev/ntsync"
capture_cmd "17_dumpsys_power.txt" "confirmed" "dumpsys power"
capture_cmd "18_dumpsys_powerstats.txt" "confirmed" "dumpsys powerstats"
capture_cmd "19_dumpsys_ipowerstats_hal.txt" "untested: may be denied" "dumpsys android.hardware.power.stats.IPowerStats/default"
capture_cmd "20a_batterystats_model_power_profile.txt" "confirmed" "dumpsys batterystats --model power-profile"
capture_cmd "20b_batterystats_power_profile_flag.txt" "untested: may be denied" "dumpsys batterystats --power-profile"
capture_cmd "20c_batterystats_measured_energy_flag.txt" "untested: may be denied" "dumpsys batterystats --measured-energy"
capture_cmd "21_dumpsys_vendor_perfservice.txt" "untested: may be denied" "dumpsys vendor.perfservice"
capture_cmd "22_idle_dumpsys_meminfo.txt" "confirmed" "dumpsys meminfo"
capture_cmd "23a_zram0_mm_stat.txt" "untested: may be denied" "cat /sys/block/zram0/mm_stat"
capture_cmd "23b_zram0_io_stat.txt" "untested: may be denied" "cat /sys/block/zram0/io_stat"
capture_cmd "24a_dumpsys_activity_cao.txt" "untested: may be denied" "dumpsys activity cao"
capture_cmd "24b_dumpsys_activity_settings.txt" "confirmed" "dumpsys activity settings"

# PHASE 3 (06:00 - 26:00): ACTIVE GAMEPLAY, GOS, 20s PERFETTO & 2s POLLING
echo ""
echo ">>> ACTION REQUIRED: Launch Banana Native (Ocarina of Time heavy outdoor scene) NOW."
echo ">>> Waiting 20 seconds for gameplay, GOS, and ADPF sessions to stabilize..."
sleep 20

if [[ -z "$PKG" ]]; then
  PKG="$(adb_sh "dumpsys window | grep -E 'mCurrentFocus|mFocusedApp'" 2>/dev/null | grep -oE '[a-zA-Z0-9_]+(\.[a-zA-Z0-9_]+)+' | head -n1)"
  echo "Detected foreground package: ${PKG:-none}"
fi

if [[ -n "$PKG" ]]; then
  capture_cmd "25_cmd_game_list_modes.txt" "untested: may be denied" "cmd game list-modes $PKG"
fi

capture_cmd "26_dumpsys_game.txt" "confirmed" "dumpsys game"
capture_cmd "27_active_dumpsys_performance_hint.txt" "confirmed" "dumpsys performance_hint"
capture_cmd "28_logcat_gos_game_check.txt" "untested: may be denied" \
  "logcat -d -b main,system -v threadtime | grep -E 'SGM|SemGameManager|PkgDataHelper|com\.samsung\.android\.game\.gos'"

echo "=== Capturing 20-second Perfetto GPU-frequency & thermal trace ==="
TRACE_REMOTE="/data/misc/perfetto-traces/f7_gpu_20s.pftrace"
TRACE_LOCAL="${OUTDIR}/29_f7_gpu_20s.pftrace"

cat << 'EOF' | adb -s "$ADDR" shell perfetto -c - --txt -o "$TRACE_REMOTE" > "${OUTDIR}/29_perfetto_cli.txt" 2>&1
buffers: {
  size_kb: 32768
  fill_policy: RING_BUFFER
}
duration_ms: 20000
data_sources: {
  config {
    name: "linux.ftrace"
    ftrace_config {
      ftrace_events: "power/gpu_frequency"
      ftrace_events: "power/gpu_work_period"
      ftrace_events: "power/cpu_frequency_limits"
      ftrace_events: "thermal/thermal_temperature"
      ftrace_events: "gpu_mem/gpu_mem_total"
    }
  }
}
data_sources: {
  config {
    name: "android.power"
    android_power_config {
      battery_poll_ms: 500
      collect_power_rails: true
      collect_energy_estimation_breakdown: true
    }
  }
}
EOF

if adb -s "$ADDR" pull "$TRACE_REMOTE" "$TRACE_LOCAL" >/dev/null 2>&1; then
  adb_sh "rm -f $TRACE_REMOTE" >/dev/null 2>&1
  TBYTES=$(wc -c < "$TRACE_LOCAL" | tr -d ' ')
  printf "29_f7_gpu_20s.pftrace\tconfirmed\t%s\tOK_PULLED_AND_UNLINKED\n" "$TBYTES" >> "$MANIFEST"
else
  adb_sh "rm -f $TRACE_REMOTE" >/dev/null 2>&1
  printf "29_f7_gpu_20s.pftrace\tconfirmed\t0\tPULL_FAILED\n" >> "$MANIFEST"
fi

echo "=== Polling thermal headroom, sensors, clocks & battery every 2s (${POLL_DURATION_SEC}s) ==="
POLL_TSV="${OUTDIR}/30_poll_2s_timeseries.tsv"
printf "epoch_s\tphase\theadroom_0s\theadroom_10s\tskin_c\tap_c\tbat_c\tsubbat_c\tstatus\tbatt_ua\tbatt_mv\tbatt_temp_dC\tpol0_max_khz\tpol6_max_khz\tkgsl_th_pwrlvl\tsys_gpu_max\n" > "$POLL_TSV"

poll_once() {
  local phase_tag="$1"
  adb_sh '
    NOW=$(date +%s)
    HR0=$(cmd thermalservice headroom 0 2>/dev/null | tr -d "\r\n" | sed "s/.* //")
    HR10=$(cmd thermalservice headroom 10 2>/dev/null | tr -d "\r\n" | sed "s/.* //")
    TH=$(dumpsys thermalservice)
    SKIN=$(echo "$TH" | grep "mName=SKIN," | head -n1 | sed -n "s/.*mValue=\([0-9.-]*\).*/\1/p")
    STAT=$(echo "$TH" | grep "mName=SKIN," | head -n1 | sed -n "s/.*mStatus=\([0-9-]*\).*/\1/p")
    AP=$(echo "$TH" | grep "mName=AP," | head -n1 | sed -n "s/.*mValue=\([0-9.-]*\).*/\1/p")
    BAT=$(echo "$TH" | grep "mName=BAT," | head -n1 | sed -n "s/.*mValue=\([0-9.-]*\).*/\1/p")
    SUB=$(echo "$TH" | grep "mName=SUBBAT," | head -n1 | sed -n "s/.*mValue=\([0-9.-]*\).*/\1/p")
    BT=$(dumpsys battery)
    CUR=$(echo "$BT" | sed -n "s/.*current now: *\([-0-9]*\).*/\1/p" | head -n1 | tr -d "\r")
    VOLT=$(echo "$BT" | sed -n "s/^  voltage: *\([0-9]*\).*/\1/p" | head -n1 | tr -d "\r")
    BTMP=$(echo "$BT" | sed -n "s/^  temperature: *\([-0-9]*\).*/\1/p" | head -n1 | tr -d "\r")
    P0=$(cat /sys/devices/system/cpu/cpufreq/policy0/scaling_max_freq 2>/dev/null || echo NA)
    P6=$(cat /sys/devices/system/cpu/cpufreq/policy6/scaling_max_freq 2>/dev/null || cat /sys/devices/system/cpu/cpufreq/policy2/scaling_max_freq 2>/dev/null || echo NA)
    KPWL=$(cat /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel 2>/dev/null || echo NA)
    GMAX=$(cat /sys/kernel/gpu/gpu_max_clock 2>/dev/null || cat /sys/class/kgsl/kgsl-3d0/max_gpuclk 2>/dev/null || echo NA)
    printf "%s\t'"$phase_tag"'\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" \
      "$NOW" "${HR0:-NA}" "${HR10:-NA}" "${SKIN:-NA}" "${AP:-NA}" "${BAT:-NA}" "${SUB:-NA}" "${STAT:-NA}" \
      "${CUR:-NA}" "${VOLT:-NA}" "${BTMP:-NA}" "$P0" "$P6" "$KPWL" "$GMAX"
  ' >> "$POLL_TSV" 2>/dev/null
}

END_PLAY=$(( $(date +%s) + POLL_DURATION_SEC ))
while [[ $(date +%s) -lt $END_PLAY ]]; do
  poll_once "PLAY"
  sleep 2
done

capture_cmd "31_hot_dumpsys_meminfo.txt" "confirmed" "dumpsys meminfo ${PKG:-}"
capture_cmd "32_hot_logcat_sdhms_siop_thermal.txt" "untested: may be denied" \
  "logcat -d -b main,system -v threadtime | grep -E 'SDHMS|SIOP::|ATC|thermal_core|vendor\.samsung\.hardware\.thermal'"

# PHASE 4 (26:00 - 30:00): CLOSE GAME -> 4-MIN COOL-DOWN & HYSTERESIS CLEAR SWEEP
echo ""
echo ">>> ACTION REQUIRED: Exit Banana Native to home screen NOW for 4-minute cool-down sweep."
END_COOL=$(( $(date +%s) + COOLDOWN_DURATION_SEC ))
while [[ $(date +%s) -lt $END_COOL ]]; do
  poll_once "COOLDOWN"
  sleep 2
done

PBYTES=$(wc -c < "$POLL_TSV" | tr -d ' ')
printf "30_poll_2s_timeseries.tsv\tconfirmed dumpsys/cpufreq/thermal_pwrlevel; headroom & max_gpuclk untested: may be denied\t%s\tOK\n" "$PBYTES" >> "$MANIFEST"

capture_cmd "33_post_cpufreq_time_in_state.txt" "untested: may be denied" \
  "for p in /sys/devices/system/cpu/cpufreq/policy*; do echo \"=== \$p/stats/time_in_state ===\"; cat \"\$p/stats/time_in_state\" 2>&1; done"

echo ""
echo "================ SITTING COMPLETE: SUMMARY ================"
column -t -s $'\t' "$MANIFEST" 2>/dev/null || cat "$MANIFEST"
echo "Saved all sitting outputs to: $OUTDIR"
```

### C. Not Found (Part 3)

- Samsung's proprietary SM-F966U1 vendor SELinux policy (vendor_sepolicy.cil) and file modes: Checked AOSP system/sepolicy (private/shell.te, private/perfetto.te, private/genfs_contexts, private/service_contexts, private/domain.te), which cannot reveal Samsung vendor SELinux rules on /sys/kernel/gpu/*, /sys/devices/system/cpu/cpufreq_limit/*, /sys/class/kgsl/kgsl-3d0/gpubusy, or vendor.perfservice.
- Exact permission checks inside GpuService::shellCommand (cmd gpu vkjson), ThermalShellCommand::runHeadroom, and BatteryStatsService standalone --measured-energy / --power-profile flags: Checked GpuService.cpp (full body unavailable), ThermalManagerService.java (truncated before runHeadroom()), and BatteryStatsService.java (flag switch unavailable); all are labeled "untested: may be denied".

## Uncertainty audit and plan-changing findings (as written)

### The 10 claims we are least sure of

1. K12 (Exact clear thresholds below MODERATE and LIGHT: slot-shifted 40.0 / 38.0 °C vs uniform 3.0 °C hysteresis): Inferred from hotThrottlingThresholds = [38, 40, 42, 45, ...] and mStatus = 3 at 42.0 °C without disassembling vendor.samsung.hardware.thermal-service; Phase 4's cool-down sweep resolves this directly.
2. K13 (Two-pole filter form and exact time constants τ_fast = 10.5 s, +6.5 °C and τ_bulk = 540 s, +9.5 °C): Reproduces all measured Fold 7 transients, but Samsung's encrypted SIOP XML could implement piecewise-linear step offsets or moving-average windows rather than exponential IIR poles.
3. K1 / K5 (Exact boundary between thermal_core in vendor.samsung.hardware.thermal-service and SDHMS): Android 16 logs confirm thermal_core logs pivot(AP) and skin inside the HAL process while SDHMS logs SIOP:: SKIN/SKINF/SKINB, leaving open whether thermal_core runs standalone or consumes SDHMS updates via ISehThermal.
4. K9 / K10 (Exact internal entry path of the encrypted SIOP file inside SamsungDeviceHealthManagerService.apk): Because SamsungSIOPCrypt's Python code and /issues could not be opened, siop_model is inferred from the README's -o help text (default: <policy_name>.xml / siop_model) until unzip -l is run on the pulled APK.
5. K6 (ATC F_AP/B_AP and LRPTHM emission on retail One UI 8): Sourced from search-indexed Gist/Scribd logs whose full pages could not be opened, and retail US firmware (F966U1) may silence SDHMS debug/info tags in logd.
6. K15 (Whether SM-F966* kernel source is currently posted on opensource.samsung.com): uploadSearch on opensource.samsung.com could not be opened directly, leaving q7q archive availability unverified.
7. P5 (Published smartphone single-run inference CV): arxiv.org/html/2609.07600v1 could not be opened to verify thermal equilibrium or run count, so it remains an unconfirmed [lead].
8. P7 (Whether Banana Native's GPU ms excludes VSync presentation wait when capped at 20/30 fps): Must be verified on Night 1 by checking that GPU ms moves below 50.0 ms during 20-fps-capped scenes.
9. S11 (cmd thermalservice headroom 0 access on retail user builds): runHeadroom()'s permission check was truncated in ThermalManagerService.java; f7_sitting.sh includes a dumpsys thermalservice fallback in poll_once().
10. S14 (cmd gpu vkjson access on retail One UI 8): GpuService.cpp's shellCommand permission check could not be opened, so retail user builds could block cmd gpu.

### The 5 findings that would most change our plan

1. Moving the BR62 Peltier Cooler from the Battery Half (BAT) to the Upper SoC Half (AP): Because SKIN tracks an AP-anchored hot-spot envelope (pivot(AP) / AP2) rather than BAT, chilling BAT to 16 °C leaves SKIN uncooled. Placing a magnetic plate over the upper backplate next to the camera housing to cool AP directly is the single highest-leverage change to hold headroom < 0.64 and keep clocks uncapped.
2. Offline Decryption of the Fold 7's Own One UI 8 SIOP Policy (SamsungSIOPCrypt): Because One UI 8 encrypts SIOP XMLs with AES-256-CBC keyed simply by SHA-256(policy_name) from floating_feature.xml, pulling SamsungDeviceHealthManagerService.apk over adb and decrypting it on the Chromebook replaces reverse-engineering guesswork with the Fold 7's exact q7q virtual sensor weights and throttling tables.
3. Whether GOS (SemGameManager.isGamePackage) Classifies Banana Native as ret=true or ret=false (Step 28): If One UI's com.samsung.android.game.gos returns ret=false for sideloaded Banana Native, Game Booster settings (such as "Pause USB Power Delivery" bypass charging and alternate game performance management) are completely inactive during play—changing how power and thermal profiles must be configured.
4. Perfetto power/gpu_frequency Live Adreno 830 Clocks (Step 29): If the 20-second Perfetto trace shows Adreno 830 clocking well below its 900–967 MHz thermal cap during 20 fps outdoor drops while Oryon prime cores sit pinned against cpufreq_limit, outdoor frame drops are CPU-thread limited rather than GPU-limited—shifting optimization away from render resolution toward CPU thread/JIT settings.
5. The Wilcoxon n < 6 Ceiling and Cycling-AC Pairing Threshold ρ*(n) (Part 2): Knowing that Wilcoxon signed-rank cannot reach p < 0.05 below 6 nights (p ≥ 0.125 at 4 nights) and that cycling HVAC noise makes pairing worse than unpaired analysis whenever nightly correlation drops below 0.37 at n = 4 anchors our experimental plan on 4 counterbalanced AB/BA/BA/AB nights phase-locked to the AC compressor's off-cycle and evaluated with paired t + Fieller's ratio CI.

# Evidence W3: Samsung's heat manager and what adb can change

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W3-1 | The Fold 7's CPU caps are very likely a Samsung userspace vote (pairs match the vote table), driven mainly by skin temperature with some load sensitivity. One S25 user at status 2 (about 42 C) saw GPU 222 MHz and CPU 0.96-1.40 GHz with kernel cooling devices at 0; closing the app raised the ceilings within seconds, but only to 832 MHz and 3.07/3.51 GHz. A heat-independent per-app clamp is shown only on a Tab S8 Ultra. | measured | same chip (Snapdragon 8 Elite / Adreno 830): one user's Galaxy S25 on Android 17, read over adb; same pattern on a One UI 8 Tab S8 Ultra | corrected | — |
| W3-2 | Every CPU cap pair in the Fold 7 log (960/1017, 1152/1401, 1363/1401, 1555/1689, 1785/1689, 1996/1958 MHz) is a row of the 'limit,max_table' in the Galaxy S25+ kernel's cpufreq_limit node. One number written to /sys/devices/system/cpu/cpufreq_limit/cpufreq_max_limit by Samsung's framework becomes both clusters' maximum; -1 releases it. Status 4 was not even the lowest row (performance cluster 748 MHz). | read in source | same chip (Galaxy S25+ kernel source, SM8750); matched to the Fold 7 log on six of six cap pairs (Fold 7 table itself not published) | confirmed | Have the kit and the runner log the cap pair as a step number (row of this table) every few seconds; define success as the step never dropping below a chosen row for 30 minutes. |
| W3-3 | Two third-party S25 Ultra notes give SKIN thresholds light 40, moderate 42, severe 45, critical 47 C. If the Fold 7 uses the same severe threshold, the session ran from about 48.9 C (headroom 1.13; the 1.16 was a 10 s forecast) down to about 46.5 C (1.05). Status appears to clear late, by an unknown margin. The Fold 7's own table is unread. | user reports | same chip (Galaxy S25 Ultra); Fold 7 thresholds unconfirmed; the headroom formula is Android general (read in AOSP source) | corrected | — |
| W3-4 | 160 MHz is the lowest Adreno 830 clock level in every speed bin of the S25+ source (tops 900 to 1200 MHz; bottoms ... 342, 222, 160). Samsung's /sys/kernel/gpu/gpu_max_clock sets KGSL's thermal power level, and an app's KGSL power constraint is resolved to the highest level still allowed under it, never above. The runner's GPU floor therefore only pins the GPU at Samsung's ceiling. | read in source | same chip (Galaxy S25+ kernel and Adreno 830 device tree); the 160 MHz reading itself is Fold 7 direct | confirmed | Ship our build with the KGSL floor off by default, as upstream now does: it adds heat in light scenes and cannot raise a capped GPU. Confirm with an A/B 30-minute trace. |
| W3-5 | On One UI 8 (Galaxy Tab S8 Ultra) none of these moved the sustained clamp: Game Booster 'Performance' with the app added to Gaming Hub, renaming the package to pubg or antutu, pm disable-user of GOS, settings put global restricted_device_performance 0,0, cmd game mode performance. pm disable-user com.sec.android.sdhms is accepted but the package re-enables within about a minute. | user reports | Samsung One UI general (One UI 8, Android 16, on a Tab S8 Ultra with an older chip); not tested on a Fold 7 | confirmed | Leave GOS or SDHMS disabling, package-name spoofing and hidden settings keys out of the plan; list them as dead ends already tried elsewhere so nobody spends a session on them. |
| W3-6 | No root is needed to see the cause. The runner itself read status, headroom, both CPU caps and the GPU clock on this Fold 7. Over adb on One UI 8 and an S25, users read dumpsys thermalservice, scaling_max_freq, kgsl max_gpuclk and devfreq max_freq, gpu_busy_percentage, cooling_device cur_state, getprop sys.siop.level and dumpsys vendor.perfservice. Shell access to cpufreq_max_limit and gpu_max_clock is unconfirmed. | measured | Fold 7 direct for the app's own readouts; same chip (S25) and Samsung One UI general (One UI 8 tablet) for the adb nodes | confirmed | Build the proof step on these readouts: sample every 5 s for 30 minutes (skin, status, CPU step, GPU ceiling, GPU busy, battery temperature and charging) and keep the trace with each test. |
| W3-7 | cmd thermalservice override-status only sets a flag and the framework's reported status ('mIsStatusOverride = true; setStatusLocked(status)'); the HAL, cpufreq and KGSL limits are untouched. Normally the status is simply the highest status the vendor HAL gives any SKIN sensor. inject-temperature with SHUTDOWN status makes the framework power the phone off. | read in source | Android general (AOSP main; Samsung's copy may differ in detail) | confirmed | Use override-status only to test the runner's own reactions (force 3, check the fallback, then run 'cmd thermalservice reset'). Never present it as cooling, and never inject temperatures. |
| W3-8 | No current no-root way to switch off or rewrite Samsung's heat limits is known: limit nodes need root, the SIOP table is obscured inside SDHMS since One UI 8, and the One UI 6 hidden-activity route is reported dead on One UI 7. The only sanctioned raise is Thermal Guardian's plus 1 or 2 C where offered, which should not be used on a phone reaching status 4. | documented | Android general (status definitions); same chip (S25 Ultra threshold table); Samsung One UI general (policy file) | corrected | — |
| W3-9 | Samsung's documented cooling levers are the Light performance profile (stated not to affect games) and Power saving with a CPU speed limit; on one Snapdragon 8 Elite Galaxy, Power saving wrote CPU vote 2246400. Thermal Guardian's threshold slider is documented only from 2021 and USB PD pause is not listed for the Fold 7: check both on the phone before planning on them. | documented | Samsung One UI general; availability of each switch on the Fold 7 not confirmed; the Power saving option names were seen only in search summaries of Samsung pages | corrected | — |
| W3-10 | cmd game does nothing unless the APK is categorised as a game ('No-op for attempt to set game mode for non-game app'), and its interventions are only downscaling and frame-rate limits. cmd power set-fixed-performance-mode-enabled asks the Power HAL for fixed clocks 'except if the device is under thermal throttling' and 'should only be used during development'. Neither touches Samsung's heat limits. | read in source | Android general; whether Samsung's Power HAL on the Fold 7 accepts fixed-performance mode is unverified | confirmed | Do not list cmd game or cmd power as fixes; the runner already owns resolution and frame rate. At most, try fixed-performance once on a cool phone as a diagnostic and record the clocks. |
| W3-11 | Samsung documents the overheating response only in general terms: 'the screen may get dimmer, the device may slow down, charging may pause, and apps will be automatically closed'; Wi-Fi and cellular may disconnect; the camera closes. Its cooling advice: remove the case, unplug the charger, close running apps. No official per-level table and nothing official on 5G to LTE was found. | documented | Samsung One UI general (US support pages, not model-specific) | confirmed | Start sessions unplugged, case off, other apps closed. When the runner is killed while hot, record the thermal status at exit: Samsung may close apps for heat, not only for memory. |
| W3-12 | Samsung offers no app API that lifts a heat cap. GameSDK (apps setting CPU/GPU levels) is deprecated: Unity's Samsung provider says 'deprecated. Please use Android provider instead' (July 2025). The Galaxy Performance SDK lets an app set its own minimum and maximum CPU/GPU frequencies but 'excessive calls can be limited or rejected'. Samsung's own advice is to cap clocks early to avoid throttling. | documented | Samsung One UI general; behaviour of the Performance SDK on the Fold 7 under heat not tested | confirmed | In our build, use heat signals to self-limit early (lower clocks and frame rate before throttling, as in Samsung's Call of Duty write-up). If SPerf is used at all, set a maximum with it, never a boost. |

## Sources and re-check notes

**W3-1**

- https://github.com/Droid-Deck/DroidDeck/issues/64#issuecomment-6545762881 (comment dated 2026-10-31, Galaxy S25 SM-S931B, Adreno830v2): "thermal status MODERATE, SKIN ~42 C, and every `/sys/class/thermal/cooling_device*/cur_state` at 0 for kgsl and the cpu policies — the kernel thermal framework was not applying it"
- same comment: "`scaling_max_freq`: policy0 0.96-1.36 GHz (hardware 3.53), policy6 1.40 GHz (hardware 4.47)" and "Differential with the session stopped ... GPU ceiling 342 -> 660 -> 734 ... 832 MHz, CPU ceilings 3.07/3.51 GHz ... the clamp is applied in-session, not by temperature."
- https://github.com/Droid-Deck/DroidDeck/issues/64 (issue dated 2026-09-28, Tab S8 Ultra, One UI 8): "`dumpsys vendor.perfservice` → **Active Clients** shows `com.sec.android.sdhms` (SSRM) holding Qualcomm perf-HAL locks"
- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log line 484: "thermal 4, headroom 1.13; CPU MHz 960/960 1017/1017; GPU MHz 160/160"
- Re-check (corrected): The S25 comment (cadusouza, Oct 31 2026, Android 17) is real and quoted correctly. But it is one self-reported comment; with the session stopped the ceilings rose only to GPU 832 of 1200 MHz and CPU 3.07/3.51 GHz, and load fell at the same moment. In the Fold 7 log the caps follow headroom and dropped back to 960/1017 when the heavy scene began. Grade: user-reports plus inferred.
  - https://github.com/Droid-Deck/DroidDeck/issues/64#issuecomment-6545762881
  - research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log lines 803, 1131, 1185, 1444

**W3-2**

- https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/blob/main/kernel_platform/msm-kernel/drivers/cpufreq/cpufreq_limit.c lines 545-547 (read 2026-12-02): "freq_qos_update_request(&max_req[param.perf_first][type], param.max_table[idx].perf);" ... "} else if (new_max == LIMIT_RELEASE) {"
- https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/blob/main/kernel_platform/msm-kernel/arch/arm64/boot/dts/samsung/pa/pa2q/pa2q_kor_singlex_w00_r10.dts lines 756-762: "compatible = \"cpufreq_limit\";" and "limit,max_table = <0x444300 0x444300 0x35e800 ..." (decoded rows include vfreq 1958400: prime 1958400, perf 1996800; vfreq 998400: prime 1017600, perf 960000 kHz)
- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log line 123: "CPU caps (MHz) 960/3532 1017/4473"; line 1444: "CPU MHz 1996/1996 1958/1958; GPU MHz 222/222"
- https://raw.githubusercontent.com/DeathThoughts/OneOS-test/debug/switcher/assets/oneos_switch.sh (read 2026-12-02): "Samsung's own CPU ceiling (cpufreq_limit/cpufreq_max_limit, SSRM's vote) outlives One UI's framework"
- Re-check (confirmed): I downloaded cpufreq_limit.c and the pa2q device tree and decoded limit,max_table (23 rows). All six log pairs are rows, including odd pairings (perf 1785 with prime 1689). Lines 545-547 and LIMIT_RELEASE -1 are as quoted. Caveats: S25+ table, not the Fold 7's; the kernel file does not say who writes the node; nothing shows the 748 MHz rows are ever used. Grade: read-in-source, same chip.
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/kernel_platform/msm-kernel/drivers/cpufreq/cpufreq_limit.c
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/kernel_platform/msm-kernel/arch/arm64/boot/dts/samsung/pa/pa2q/pa2q_kor_singlex_w00_r10.dts
- Added 3 Dec 2026 (re-read for chain D5.49): the same 23-row `limit,max_table` is in the Galaxy S25's board tree (pa1q_eur_openx_w00_r11.dts lines 789-796 in the GitHub mirror android_kernel_samsung_pa1q, branch ORSC, f43746fc, March 2025), and the S25+ file's lines 756-763 read the same at the mirror's import commit aa4ef59 ("Import S936NKSU5BYI3 Kernel Source"; its later commits change only build files and configs). cpufreq_limit.c is the same blob (60cf0437) at aa4ef59 and in the S25 SM-S931B release (the GitHub mirror -android_kernel_sm_s931b, f51ca7b1); lines 545-547 as quoted. Decoded, the rows run from 4,473.6/4,473.6/3,532.8 to 374.4/1,017.6/748.8 MHz (vfreq/prime/perf); row 1,958.4 gives perf 1,996.8 and prime 1,958.4. The 2 Dec 14:39 session's 2,227/2,246 is a row too, so seven of seven logged pairs match.

**W3-3**

- https://github.com/igorcv88/DFReroot-S25U/pull/69 (PR body, boot dated 2026-10-14): "the same dump shows SKIN `mHotThrottlingThresholds = [38.0, 40.0, 42.0, 45.0, 47.0, 60.0, 90.0]` and the device reading **39.5 °C (HAL) / 40.0 °C (cached), both `mStatus=1`**"
- https://github.com/DeathThoughts/OneOS-test/pull/49 (merged 2026-11-18): "Samsung's thermal HAL lists SKIN [38, 40, 42, 45, 47, 60, 90], 47 C is CRITICAL"; its script adds "gave the guest status 3 (SEVERE) from 43.2 C skin"
- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/power/ThermalManagerService.java (read 2026-12-02): "private static final float DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f;" and "float severeThreshold = threshold.hotThrottlingThresholds[ThrottlingSeverity.SEVERE];"
- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log line 123: "thermal status 4, headroom 1.16"; line 1574: "thermal 4, headroom 1.04"
- Re-check (corrected): Both S25 Ultra sources contain the array [38, 40, 42, 45, 47, 60, 90] (PR 69 body; oneos_switch.sh lines 4977-4980). Android 16 source confirms 30 degrees per unit at the severe threshold. Arithmetic is right. Weak: both are third-party notes, not published dumps; the 2 C hysteresis is a guess from single readings; 1.16 is a 10-second forecast, so the start is nearer 48.9 C (1.13); the log ends at 1.05.
  - https://github.com/igorcv88/DFReroot-S25U/pull/69
  - https://raw.githubusercontent.com/DeathThoughts/OneOS-test/debug/switcher/assets/oneos_switch.sh
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java lines 1931-1936, 2046-2091

**W3-4**

- https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/blob/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c lines 90-106 (read 2026-12-02): "Apply thermal and max/min limits first. Then force the level with a constraint if one exists." ... "case KGSL_CONSTRAINT_PWR_MAX: return max_pwrlevel;"
- same file lines 980-984 and 1258: "You would think this would set max_pwrlevel but the legacy behavior is that it set thermal_pwrlevel instead" ... "static GPU_SYSFS_ATTR(gpu_max_clock, 0644, _max_clock_mhz_show,"
- https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/blob/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi lines 157 and 168: "qcom,gpu-freq = <222000000>;" then "qcom,gpu-freq = <160000000>;" (last level of each bin)
- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log line 484: "GPU clock floor KGSL 100 % (0) ... GPU MHz 160/160"
- Re-check (confirmed): Read in source: every Adreno 830 table ends 342, 222, 160 MHz (tops 900 to 1200); _adjust_pwrlevel returns max_pwrlevel for KGSL_CONSTRAINT_PWR_MAX after applying thermal and PM QoS limits (lines 93-106). One correction: /sys/kernel/gpu/gpu_max_clock is Qualcomm KGSL's node, not Samsung-only, and devfreq max_freq, max_gpuclk or a cooling device set the same ceiling; which one Samsung used is not shown. The conclusion holds either way.
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c lines 84-106, 339-352, 980-984, 1258, 1935-1951
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi lines 157, 168

**W3-5**

- https://github.com/Droid-Deck/DroidDeck/issues/64 (2026-09-28, SM-X900, build X900XXSBEZH3): "Tried, and none of it moved the sustained clamp" ... "`pm disable-user --user 0 com.samsung.android.game.gos` (re-enabled afterwards)" ... "`cmd game mode performance <pkg>`"
- same issue: "`pm disable-user com.sec.android.sdhms` is accepted (\"new state: disabled-user\"), but the persistent process keeps running and keeps its locks, and the package is back to enabled within about a minute."
- https://github.com/Droid-Deck/DroidDeck/issues/64#issuecomment-6094774890 (maintainer, 2026-10-10): "We have no path to Samsung's SSRM or GameSDK in the app, so what Game Booster allows is the only sanctioned route we know of."
- Re-check (confirmed): Issue body (Sep 28 2026, SM-X900, One UI 8, build X900XXSBEZH3) read in full; every item in the 'Tried, and none of it moved the sustained clamp' list and the SDHMS re-enable sentence are there, and the maintainer's Oct 10 reply is as quoted. Scope: one user, one cool tablet (thermal status 0) with an older chip; it tests a per-app clamp, not heat limits. Grade: user-reports, Samsung One UI general.
  - https://github.com/Droid-Deck/DroidDeck/issues/64
  - https://github.com/Droid-Deck/DroidDeck/issues/64#issuecomment-6094774890

**W3-6**

- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log line 123: "[nxlaunch] [overlay] throttle red: thermal status 4, headroom 1.16, CPU caps (MHz) 960/3532 1017/4473"
- https://github.com/Droid-Deck/DroidDeck/issues/64 (2026-09-28, One UI 8): "Read over ADB from sysfs about once a second" (`scaling_max_freq` / `max_gpuclk`) and "the clamp is identical at `sys.siop.level` 0, 1 and 2"
- https://github.com/Droid-Deck/DroidDeck/issues/64#issuecomment-6545762881 (2026-10-31, Galaxy S25): "`kgsl-3d0/max_freq` = `cur_freq` = 222 MHz out of a 1200 MHz table" and "`gpu_busy_percentage` 96-98%"
- https://github.com/rdevz-ph/FPS-Meter-Android/issues/15 (2026-10-12, Samsung SM-X910, Android 13, "Shell Identity: uid=2000(shell)"): thermal zones readable, e.g. "cpu-1-2: 56200"; "Temperature{mValue=40.0, mType=3, mName=SKIN, mStatus=2}"
- Re-check (confirmed): Log line 123 shows the runner reading status, headroom and CPU caps on the Fold 7; five-second lines carry GPU MHz. The Tab S8 Ultra issue says 'Read over ADB from sysfs about once a second'; the FPS-Meter issue shows uid 2000 reading thermal zones and dumpsys thermalservice (SM-X910, Android 13). The S25 comment does not say its reads were over adb. Fold 7 shell access itself remains untested.
  - research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log line 123
  - https://github.com/Droid-Deck/DroidDeck/issues/64
  - https://github.com/rdevz-ph/FPS-Meter-Android/issues/15

**W3-7**

- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/power/ThermalManagerService.java (read 2026-12-02), runOverrideStatus: "synchronized (mLock) { mIsStatusOverride = true; setStatusLocked(status); }"; help text: "sets and locks the thermal status of the device to STATUS."
- same file, onTemperatureMapChangedLocked: "if (t.getType() == Temperature.TYPE_SKIN && t.getStatus() >= newStatus) { newStatus = t.getStatus(); }" and "// Do not update if override from shell"
- same file, shutdownIfNeeded: "powerManager.shutdown(false, PowerManager.SHUTDOWN_THERMAL_STATE, false);"
- https://source.android.com/docs/core/power/thermal-mitigation (read 2026-12-02): "Only a trusted system service, such as an Android API or device manufacturer API, can access the detailed thermal sensor and thermal event information."
- Re-check (confirmed): Read in the android16-release branch (GitHub mirror; googlesource is blocked here): lines 1020-1023 'mIsStatusOverride = true; setStatusLocked(status);', lines 356-362 status is the highest SKIN status with '// Do not update if override from shell', line 998 inject-temperature calls onTemperatureChanged, which calls shutdownIfNeeded (lines 423-445). Samsung's own copy cannot be read. Grade: read-in-source, Android general.
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java

**W3-8**

- https://source.android.com/docs/core/power/thermal-mitigation (read 2026-12-02): "`THERMAL_STATUS_CRITICAL` (`0x00000004`) / Platform has done everything to reduce power. The device thermal mitigation software has placed all components to run at their lowest capacity." and "While you can add your own extensions, you shouldn't disable the thermal mitigation function."
- https://github.com/PeterKnecht93/SamsungSIOPCrypt (README, read 2026-12-02): "Starting with One UI 8, Samsung began encrypting their SIOP policies using AES-256-CBC encryption" ... "based on the code that SamsungDeviceHealthManager uses to decrypt these XML tables."
- https://www.mjdousti.com/papers/thermal/therminator-islped14.pdf (ISLPED 2014): "most people experience a sensation of heat pain when they touch an object hotter than 45˚C" and "in Galaxy S4, the thermal governor throttles the CPU, GPU, and memory operating frequency such that the skin temperature will not exceed 45˚C"
- https://raw.githubusercontent.com/DeathThoughts/OneOS-test/debug/switcher/assets/fold8_coloros.sh (rooted-only tool, read 2026-12-02): "[ -w /sys/devices/system/cpu/cpufreq_limit/cpufreq_max_limit ] && [ -w /sys/kernel/gpu/gpu_max_clock ] // return 1"
- Re-check (corrected): AOSP page, SIOPCrypt README and fold8_coloros.sh line 46 read and quoted correctly (the Therminator PDF timed out, not re-read). Two stretches: the AOSP 'shouldn't disable' sentence is addressed to device makers, and Thermal Guardian's plus 2 C is itself a no-root raise where offered. XDA posts (Mar-Apr 2025) say the old no-root SDHMS limit switch no longer works on S25 / One UI 7. The SIOP key derives from the policy name: obscured, not secret.
  - https://source.android.com/docs/core/power/thermal-mitigation
  - https://raw.githubusercontent.com/PeterKnecht93/SamsungSIOPCrypt/main/README.md
  - https://xdaforums.com/t/display-dimming-to-200-nits-if-battery-temp-over-42-celsius-solutions.4674356/page-3

**W3-9**

- https://www.samsung.com/ca/support/mobile-devices/light-performance-profile-on-your-samsung-galaxy/ (updated 2026-06-02): "your phone slightly reduces its maximum processing speed to limit heat generation and improve battery efficiency" and "The Light performance profile does not affect game performance."
- https://www.sammobile.com/news/new-galaxy-labs-update-lets-you-tweak-phone-cpu-cooling/ (2021-02-22, modified 2024-11-14): "Users can decrease the value by one or two degrees to make the CPU throttle earlier, or they can increase the thermal threshold by up to two degrees"; https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-thermal-guardian/ : "v8.0.07 - Support OneUI 8.0"
- https://raw.githubusercontent.com/DeathThoughts/OneOS-test/debug/docs/dead-ends.md (read 2026-12-02): "One UI's power saving (`settings global low_power=1`) sets `cpufreq_max_limit`" ... "2246400 -> -1, 3.53/4.47 GHz"
- https://www.samsung.com/us/support/answer/ANS10002536/ (2026-01-14): "You can pause charging your battery and dedicate the charger to powering your game by tapping the **switch** next to Pause USB PD charging when gaming."
- Re-check (corrected): Light profile (Samsung Canada, Jun 2 2026), Pause USB PD (Samsung US, Jan 14 2026) and the dead-ends.md power-saving passage read and quoted correctly. But the Thermal Guardian slider text is from a 2021 article; the USB PD list stops at the S24 and Fold4; and dead-ends.md does not tie 2246400 to the '70%' option (it is about 50 % of 4473 MHz, 63 % of 3532 MHz).
  - https://www.samsung.com/ca/support/mobile-devices/light-performance-profile-on-your-samsung-galaxy/
  - https://www.samsung.com/us/support/answer/ANS10002536/
  - https://www.sammobile.com/news/new-galaxy-labs-update-lets-you-tweak-phone-cpu-cooling/
  - https://raw.githubusercontent.com/DeathThoughts/OneOS-test/debug/docs/dead-ends.md lines 17-22

**W3-10**

- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerService.java (read 2026-12-02): "Slog.d(TAG, \"No-op for attempt to set game mode for non-game app: \" + packageName);" and "return applicationInfo.category == ApplicationInfo.CATEGORY_GAME;"
- https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions (read 2026-12-02): "Game Mode interventions are game-specific optimizations set by original equipment manufacturers (OEMs)" ... "Using WindowManager backbuffer resize."
- https://android.googlesource.com/platform/hardware/interfaces/+/refs/heads/main/power/aidl/android/hardware/power/Mode.aidl (read 2026-12-02): "should complete in a repeatable amount of time (except if the device is under thermal throttling)."
- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/power/PowerManagerShellCommand.java (read 2026-12-02): "note: this will affect system performance and should only be used during development"
- Re-check (confirmed): Read in android16-release: GameManagerService.java line 1181 'No-op for attempt to set game mode for non-game app', line 1049 'applicationInfo.category == ApplicationInfo.CATEGORY_GAME'; PowerManagerShellCommand.java lines 309-312 'should only be used during development'. Mode.aidl was not re-read (googlesource blocked). Whether our APK declares the game category is unknown; the project tree has no manifest to check.
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/app/GameManagerService.java
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/power/PowerManagerShellCommand.java

**W3-11**

- https://www.samsung.com/us/support/answer/ANS10002887/ (published 2024-07-24): "You can still use your device, but the screen may get dimmer, the device may slow down, charging may pause, and apps will be automatically closed."
- https://www.samsung.com/us/support/troubleshoot/TSG10004885/ (published 2025-03-24): "Running apps may be closed. Overall performance may be limited. Charging may stop. Wi-Fi and cellular networks may be disconnected." and "Remove cases or covers you may be using. Unplug it from the charger."
- Re-check (confirmed): Both Samsung US pages read. ANS10002887 (2024-07-24): 'the screen may get dimmer, the device may slow down, charging may pause, and apps will be automatically closed'. TSG10004885 (2025-03-24): 'Running apps may be closed... Wi-Fi and cellular networks may be disconnected' and 'Remove cases or covers you may be using. Unplug it from the charger.' Neither gives temperatures or per-level steps. Grade: documented, Samsung One UI general.
  - https://www.samsung.com/us/support/answer/ANS10002887/
  - https://www.samsung.com/us/support/troubleshoot/TSG10004885/

**W3-12**

- https://docs.unity3d.com/Packages/com.unity.adaptiveperformance.samsung.android@5.1/changelog/CHANGELOG.html : "[5.1.0] - 2025-07-16 ... Samsung provider was deprecated. Please use Android provider instead."
- https://developer.samsung.com/galaxy-performance/overview.html (SDK 1.0.0, May 15, 2020): "Minimum and maximum operating frequencies for the CPU, GPU, and RAM" and "the system resource management can limit resource utilization without notifying the application"
- https://developer.samsung.com/galaxy-performance/faq.html (read 2026-12-02): "Excessive calls can be limited or rejected to protect the device hardware."
- https://developer.samsung.com/galaxy-gamedev/gamedev-blog/cod.html (read 2026-12-02, undated): "limits the maximum allowed clock speeds which can avoid situations where the operating system throttles the frequency of the CPU and GPU to cool down the device"
- Re-check (confirmed): All four pages read and quoted correctly: Unity changelog '[5.1.0] - 2025-07-16 ... Samsung provider was deprecated'; Galaxy Performance SDK overview (1.0.0, May 15 2020) and FAQ 'Excessive calls can be limited or rejected'; the Call of Duty article on setLevelWithScene. Note: Unity deprecating its provider is not a Samsung statement about GameSDK, and 'no API lifts a heat cap' is an absence of evidence.
  - https://docs.unity3d.com/Packages/com.unity.adaptiveperformance.samsung.android@5.1/changelog/CHANGELOG.html
  - https://developer.samsung.com/galaxy-performance/overview.html
  - https://developer.samsung.com/galaxy-performance/faq.html
  - https://developer.samsung.com/galaxy-gamedev/gamedev-blog/cod.html

## Found by the re-check

- Fold 7 log, full series: the CPU cap rose in the light menu (960/1017 to 1785/1689 as headroom fell 1.13 to 1.09), fell back to 960/1017 when the heavy scene began (headroom 1.10-1.11), then climbed again. Headroom 1.09 gave three different rows. Temperature-led with dynamics, not a status lookup. Source: session log lines 484-1590.
- XDA (posts Oct 2024 to Apr 2025): One UI 6 had a no-root route to SDHMS 'Limit control' via Shizuku and SystemUI Tuner; users report it gone on One UI 7 ('on oneui 7 and s25 it doesn't work') and 'S25 Ultra... throttles the CPU as soon as the temperature passes around 40 degrees'. https://xdaforums.com/t/display-dimming-to-200-nits-if-battery-temp-over-42-celsius-solutions.4674356/page-3
- Samsung (UAE, 2025-03-01): 'In One UI 7, the Performance Management Mode previously available in Labs has been removed.' Samsung Canada (2026-06-13): Game Booster 'Customisations for individual games' sets per-game optimisation level, FPS and resolution. https://www.samsung.com/ae/support/mobile-devices/why-is-performance-management-mode-missing-in-labs-after-one-ui-7-update/
- S25 report details the claim omits: with the app closed at about 42 C the GPU ceiling stopped at 832 of 1200 MHz ('no time above 832 MHz since boot'); and 720p plus HDR off plus a clock pin moved the in-session ceiling to 443-734 MHz and 8 to 88 fps (not ablated). https://github.com/Droid-Deck/DroidDeck/issues/64#issuecomment-6545762881
- Android 16 computes a forecast headroom from the HAL's own forecastSkinTemperature when supported and one SKIN threshold exists; otherwise from its own samples. So the overlay's 10-second 1.16 is a forecast, not a current temperature. Source: ThermalManagerService.java android16-release lines 2073-2091 (aosp-mirror on GitHub).

## Open questions

- What is the Fold 7's own SKIN threshold array and status hysteresis? One 'adb shell dumpsys thermalservice' cool and one hot would settle it; all degree figures here use the S25 Ultra table.
- Can the Fold 7's adb shell read /sys/devices/system/cpu/cpufreq_limit/cpufreq_max_limit, /sys/kernel/gpu/gpu_max_clock, thermal zones and getprop sys.siop.level, or only scaling_max_freq and the kgsl nodes?
- Does Samsung's manager clamp the runner on a cool Fold 7 (status 0-1) the way it clamped DroidDeck on the S25 and Tab S8 Ultra? Needs a cool-start trace of the CPU step and GPU ceiling for the first three minutes, including the launch boost.
- Does Samsung treat the Banana Native build as a game (manifest category, Gaming Hub listing), and does that change the clamp or stop the Light profile from applying?
- Is the Thermal Guardian threshold slider offered on the Fold 7 with One UI 8, and what does minus 2 do to the CPU step trace?
- Does the Fold 7's Power HAL accept FIXED_PERFORMANCE or SUSTAINED_PERFORMANCE, and which clocks do they give?
- Which exact CPU and GPU values does Power saving set on the Fold 7 (2246400 was seen on another Snapdragon 8 Elite Galaxy), and can the game hold 30 fps under them?
- What triggers the 'apps will be automatically closed' step: was the second run's kill memory only, or also heat?

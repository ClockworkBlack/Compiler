# Report 13: claims ledger

> Compiled on 4 December 2026 for the Galaxy Z Fold 7 (SM-F966U1). This is the audit trail behind [README.md](README.md): every claim a researcher marked as decisive, as it stands after an independent fact-check that re-opened its source and tried to refute it. Labels: **[F7]** measured on the owner's Fold 7 · **[F7-other]** measured on another Galaxy Z Fold 7, named in the text · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · **[other]** measured on other hardware · **[doc]** read in source, release notes or official documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## How to read it

- **confirmed**: the source says it as stated.
- **corrected**: true with a correction; the text shown is the corrected statement.
- **refuted**: the source says otherwise; none here.
- **not confirmed**: the source could not be opened; none here.

Long statements are cut short here and end in […]; the fact-check file linked under each heading has the full corrected text, what the source actually says, and the date. The format is the same as [the FPS claims ledger](../fps/08-claims-ledger.md), so the sections below can be appended to it unchanged if the two are ever joined.

Only the decisive claims were fact-checked (12 per angle). The notes hold 166 claims in all; the others keep the grade their researcher gave them. Nothing in this folder was measured on the phone by this study.

## Summary

| Angle | Claims in notes | Decisive | Checked | Confirmed | Corrected | Refuted | Not confirmed |
|---|---|---|---|---|---|---|---|
| [Error bars on derived numbers](notes/gap-error-bars.md) | 56 | 12 | 12 | 9 | 3 | 0 | 0 |
| [The CPU side of the heat budget](notes/gap-cpu-heat-budget.md) | 58 | 12 | 12 | 7 | 5 | 0 | 0 |
| [Other ways to read the GPU clock](notes/gap-gpu-clock-readers.md) | 52 | 12 | 12 | 11 | 1 | 0 | 0 |
| **All** | 166 | 36 | 36 | 27 | 9 | 0 | 0 |

## Gap-fill round of 4 December 2026

### Error bars on derived numbers

Notes: [notes/gap-error-bars.md](notes/gap-error-bars.md) · fact-check, with the full corrected statements and 14 further findings: [notes/verification/gap-error-bars.verify.md](notes/verification/gap-error-bars.verify.md). 56 claims in the notes, 12 marked decisive.

- **`error-bars-03`** · confirmed · [doc] — The standard rule for combining uncertainties is a straight-line approximation. The GUM (JCGM 100:2008, 5.1.2, NOTE) says: "When the nonlinearity of f is significant, higher-order terms in the Taylor series expansion must be included". That applies to every ratio here whose bottom number has a wide range (a budget of 3 to 6 W; […]  
  *Source:* <https://ncc.nesdis.noaa.gov/documents/documentation/JCGM_100_2008_E.pdf> (pages 19 and 26 of the document) (2008 ; read 2026-12-04)
- **`error-bars-06`** · confirmed · [doc] — The GUM's first supplement (JCGM 101:2008, Introduction) says a Monte Carlo calculation "has value when a) linearization of the model provides an inadequate representation, or b) the probability density function (PDF) for the output quantity departs appreciably from a Gaussian distribution ... e.g. due to marked asymmetry"; in […]  
  *Source:* <https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf> (page vii) (2008 ; read 2026-12-04)
- **`error-bars-12`** · confirmed · [doc] — In Android's source, on the main branch and on the Android 16 release branch, headroom uses a 30-degree scale (`DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f`; "3C every 0.1 headroom difference"): 1.0 is the severe threshold of a skin sensor and 0.01 is 0.3 °C. Skin sensors are read once a second into a store of 30 samples; a reading […]  
  *Source:* <https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/power/ThermalManagerService.java> (branches read 2026-12-04)
- **`error-bars-13`** · confirmed · [doc] — Android tells device makers that the reported temperature "doesn't have to be the actual temperature, as long as it accurately reflects the corresponding severity threshold", and gives the example of reporting 72 °C when the real temperature is 65 °C. So headroom converts to degrees of the value Samsung reports, not to degrees […]  
  *Source:* <https://source.android.com/docs/core/power/thermal-mitigation> (undated ; read 2026-12-04)
- **`error-bars-25`** · confirmed · [F7] — In the 1 December log (owner's Fold 7, thermal status 4 throughout), 11 five-second windows are heavy (GPU busy median over 200 ms, 15 to 24 frames each). The 7 marked 160 MHz read 210 to 305 ms; the 4 marked 222 MHz read 209 to 346 ms. The clock on each line is one read at the moment the line is written (runner source), the […]  
  *Source:* research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log (lines 59 to 61, 183, 1246 to 1590) (log 2026-12-01 ; read 2026-12-04)
- **`error-bars-26`** · corrected · [inferred] — The log cannot give the full-clock frame time of the heavy scene. Outer bound, if each window ran somewhere between 160 and 222 MHz and time went exactly with 1/clock: 28 to 64 ms at 1,200 MHz (16 to 36 fps before the runner rounds to 20 or 30). If the clock label is simply one window late, every window gives 38 to 47 ms, which […]  
  *Source:* same log (2026-12-04)
- **`error-bars-29`** · confirmed · [doc] — A distribution-free interval for a median runs between two ranks of the sorted readings. Hoefler and Belli (SC '15, quoting Le Boudec) give rank ⌊(n − z√n)/2⌋ to rank ⌈1 + (n + z√n)/2⌉, say that such measures "require independent and identically distributed (iid) measurements" and that "n > 5 measurements are needed". The […]  
  *Source:* <https://htor.inf.ethz.ch/publications/img/hoefler-scientific-benchmarking.pdf> (2015-11 (author update 2017-01-25) ; read 2026-12-04)
- **`error-bars-39`** · confirmed · [inferred] — The strict floor test ("at most 1 % late in every minute") is stricter than it reads. If late frames were independent, with 1,800 frames a minute and 29 judged minutes, a run whose true late share is 0.5 % would fail by chance 7 % of the time, 0.6 % would fail 35 % of the time, and 0.7 % would fail 80 % of the time. A 15 to 20 […]  
  *Source:* kit/f7kit/stats.py (`floor_test`, lines 88 to 185) (2026-12-04)
- **`error-bars-41`** · confirmed · [doc] — Kalibera and Jones (ISMM 2013; Java and SPEC CPU on desktop machines): the interval for a result "uses only the variance estimate at the highest level" of repetition, counts of fewer than 5 top-level repetitions "could hardly be used to get the variance estimate right", and "Always provide effect size confidence intervals". Of […]  
  *Source:* <https://kar.kent.ac.uk/33611/45/p63-kaliber.pdf> (2013-06 ; read 2026-12-04)
- **`error-bars-46`** · confirmed · [inferred] — An exact two-sided rank test cannot go below p = 2 / C(n+m, n), and reaches that only when the two arms do not overlap at all: 0.10 for 3 runs against 3, 0.057 for 3 against 4, 0.029 for 4 against 4, 0.008 for 5 against 5. A paired sign-flip test cannot go below 2 / 2^n: 0.0625 for 5 pairs, 0.031 for 6. So "three runs per arm" […]  
  *Source:* <https://en.wikipedia.org/wiki/Mann%E2%80%93Whitney_U_test> (modified 2026-11-10 ; read 2026-12-04)
- **`error-bars-48`** · corrected · [inferred] — The kit's A/B rule (medians differ by more than 5 % and by more than the larger interquartile range) calls a winner between two identical setups in about 7 % of trials with 3 runs per arm when runs scatter normally by 3 %, 21 % at 5 % scatter and 28 % at 10 %; with 5 runs per arm 2 %, 9 % and 14 %. The rate falls to under 1 % […]  
  *Source:* kit/f7kit/stats.py (`compare`, lines 263 to 284; `percentile`, lines 22 to 28) (2026-12-04)
- **`error-bars-54`** · corrected · [inferred] — Report 12's case C (outdoors at a 20 cap) needs 3.6 to 5.6 W by its own ranges. Against its best-estimate budget of 3.5 W that is 1.03 to 1.6 times, as it prints. Against its 3 to 4 W range the corners are 0.9 to 1.9 times; against FPS report 02's 3 to 6 W they are 0.6 to 1.9 times, with the need inside the budget for about […]  
  *Source:* research/12-fold7-heat-fix/07-power-budget.md sections 1 and 4 (2026-12-04)

### The CPU side of the heat budget

Notes: [notes/gap-cpu-heat-budget.md](notes/gap-cpu-heat-budget.md) · fact-check, with the full corrected statements and 10 further findings: [notes/verification/gap-cpu-heat-budget.verify.md](notes/verification/gap-cpu-heat-budget.verify.md). 58 claims in the notes, 12 marked decisive.

- **`cpu-heat-01`** · confirmed · [report] — One tuner's file for the standard Snapdragon 8 Elite (helloklf/scheduler, `scene9/9.0/ep/sun/8GEN4`) lists whole-phone power ("整机功耗") with six threads on the performance cores: 1.7 W at 0.75 GHz, 2.1 W at 1.15, 2.8 W at 1.56, 3.7 W at 2.0, 4.8 W at 2.4, 5.7 W at 2.75, 7.2 W at 2.92, "8.8w+" at 3.07, "10w+" at 3.32 GHz. The […]  
  *Source:* <https://raw.githubusercontent.com/helloklf/scheduler/master/scene9/9.0/ep/sun/8GEN4> (file read 2026-12-04 ; date from the repository, not re-checked)
- **`cpu-heat-05`** · corrected · [inferred] — Estimate only: if the same file's prime-core rows (1.4 W at 1.02 GHz to 10 W at 4.09 GHz; no heading, thread count not stated) were taken with both prime cores loaded, and the idle phone drew about 1.0 W, one busy prime core adds about 0.85 W at 1.96 GHz (0.75 to 0.95 W for a base of 1.2 to 0.8 W), 1.25 W at 2.44, 1.9 W at […]  
  *Source:* same file as 01 (read 2026-12-04)
- **`cpu-heat-08`** · corrected · [inferred] — At about 2 GHz one busy prime core adds roughly twice the watts of one busy performance core (about 0.85 W against 0.45 W, both divided out of one tuner's table for the standard chip). How much faster it is per clock is not settled. Qualcomm's reference device tree rates it 5.7 % higher (1894 against 1792), but that is a […]  
  *Source:* same file as 01 (read 2026-12-04 ; binding undated ; 2024-10-24 ; 2024-10-26 and 2024-10-27)
- **`cpu-heat-09`** · confirmed · [doc] — Qualcomm's reference device tree for the SM8750 (`sun.dtsi`, model "Qualcomm Technologies, Inc. Sun", as carried by LineageOS on branch lineage-22.2) gives CPUs 0-5 `capacity-dmips-mhz = <1792>` and `dynamic-power-coefficient = <238>`, and CPUs 6-7 `<1894>` and `<588>`: a power coefficient 2.47 times larger at equal voltage and […]  
  *Source:* <https://raw.githubusercontent.com/LineageOS/android_kernel_qcom_sm8750-devicetrees/lineage-22.2/qcom/sun.dtsi> (read 2026-12-04)
- **`cpu-heat-12`** · corrected · [8E] — Three write-ups put a Geekbench 6 single-core run on a standard Snapdragon 8 Elite (4.32 GHz) at about 6 to 7.6 W: AiFei via Notebookcheck (2024-10-23), "almost 5% more" than the Apple A18 Pro's 6.6 W, so about 6.9 W; Xiaobai via Beebom (2024-10-22), "close to 7.6W"; Beebom's own Realme GT7 Pro test (2024-11-04), "around 6W to […]  
  *Source:* <https://www.notebookcheck.net/Snapdragon-8-Elite-fails-to-match-A18-Pro-in-CPU-efficiency-Dimensity-9400-lags-even-further-behind.906617.0.html> (2024-10-23 ; 2024-10-22 (modified 2025-10-15) ; 2024-11-04)
- **`cpu-heat-19`** · confirmed · [other] — Google's developer story on Wuthering Waves (Kuro Games): on a Pixel 6 or later (model and chip not named; rails read with the on-device rail monitor over 30-second sessions) at High quality, 30 FPS and low brightness, the three CPU rails drew 474.158 + 470.916 + 438.662 = 1,384 mW, 42.8 % of the 3,233 mW total of monitored […]  
  *Source:* <https://developer.android.com/stories/games/kuro-powerprofiler> (page read 2026-12-04 ; the researcher's "last updated 2025-01-15" was not visible in the copy read)
- **`cpu-heat-24`** · corrected · [inferred] — In the Fold 7's 1 December log, in one heavy 3D scene that the log cannot name, the runner's two frame threads each needed about 43 to 63 ms of core time a frame with both clusters capped at 1,785 / 1,689 to 1,996 / 1,958 MHz: replay thread 43.0 to 48.1 ms, encoder 48.2 to 62.9 ms over seven samples (corrected 5 Dec 2026: not all at 1,996 / 1,958). They work as a pipeline, so the slower […]  
  *Source:* research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log (lines 1402-1591) (log of 2026-12-01 ; read 2026-12-04)
- **`cpu-heat-30`** · confirmed · [doc] — On stock Android 16 an unrooted adb shell may read `/proc/stat` and any process's `/proc/<pid>` files, including each thread's `task/<tid>/stat`: the shell policy allows it ("allow shell domain:{ file lnk_file } { open read getattr };"), `/proc` is mounted `hidepid=2` with the `readproc` group that adbd gives the shell, and the […]  
  *Source:* <https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/shell.te> (read 2026-12-04)
- **`cpu-heat-36`** · confirmed · [doc] — Android 16's `dumpsys batterystats` accepts `--power-profile` ("dump the power profile constants"), `--cpu` ("dump cpu stats for debugging purpose"), `--usage`, `--reset` and a package name; `--sample` exists only behind a flag. The parser also accepts `--measured-energy`, which the help text does not list. Read on Google's […]  
  *Source:* <https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/am/BatteryStatsService.java> (mirror copy: lines 3037-3065, 3326-3360) (read 2026-12-04)
- **`cpu-heat-40`** · confirmed · [doc] — Android 16's power-stats interface has eight energy-consumer types: OTHER, BLUETOOTH, CPU_CLUSTER, DISPLAY, GNSS, MOBILE_RADIO, WIFI, CAMERA. There is a CPU-cluster type and no GPU type (Google's `android16-release` branch). Whether the Fold 7's power HAL reports any consumer at all is unknown.  
  *Source:* <https://android.googlesource.com/platform/hardware/interfaces/+/refs/heads/android16-release/power/stats/aidl/android/hardware/power/stats/EnergyConsumerType.aidl> (read 2026-12-04)
- **`cpu-heat-43`** · confirmed · [doc] — On Android 16, `adb shell dumpsys performance_hint` ends with "CPU Headroom Supported: true | false" and "GPU Headroom Supported: true | false"; when supported it adds "CPU headroom: " and "GPU headroom: " with the device-wide value or "N/A" (Google's `android16-release` branch). Run the command fresh with `grep -i headroom`: […]  
  *Source:* <https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/hint/HintManagerService.java> (mirror copy: lines 1850-1905) (read 2026-12-04)
- **`cpu-heat-53`** · corrected · [inferred] — Estimate, every input an estimate or from a hot session: in menus and light scenes at 30 fps the CPU is about 0.1 to 0.5 W of 1.0 to 1.9 W. In a heavy scene at the roughly 2 GHz ceiling and about 19 to 20 fps (the most the logged sample allows) the two frame threads keep about two cores busy: about 1.0 W if they sit on […]  
  *Source:* notes file research/13-measurement-gaps/notes/gap-cpu-heat-budget.md (table D) (inference of 2026-12-04 ; inputs from the log of 2026-12-01)

### Other ways to read the GPU clock

Notes: [notes/gap-gpu-clock-readers.md](notes/gap-gpu-clock-readers.md) · fact-check, with the full corrected statements and 10 further findings: [notes/verification/gap-gpu-clock-readers.verify.md](notes/verification/gap-gpu-clock-readers.verify.md). 52 claims in the notes, 12 marked decisive.

- **`gpu-clock-01`** · confirmed · [doc] — Android 16's init file (AOSP `android16-release`, `atrace.rc`) sets mode 0666 on the enable switch of `power/gpu_frequency`, `power/gpu_work_period`, `power/cpu_frequency`, `power/cpu_frequency_limits` and `power/clock_set_rate` at every boot, on every build type, and says "Access control to these files is now entirely in […]  
  *Source:* <https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/cmds/atrace/atrace.rc> (branch android16-release, read 2026-12-04)
- **`gpu-clock-02`** · confirmed · [doc] — Android 16's platform SELinux policy labels the `power/gpu_frequency`, `power/gpu_work_period`, `power/clock_set_rate`, `power/cpu_frequency_limits`, `thermal/thermal_temperature` and `thermal/cdev_update` trace events `debugfs_tracing`, the label that is usable on user builds. Everything in tracefs without its own line, which […]  
  *Source:* <https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/genfs_contexts> (branch android16-release, read 2026-12-04)
- **`gpu-clock-03`** · confirmed · [doc] — On an Android 16 user build both `shell` (adb) and Perfetto's `traced_probes` may read and write `debugfs_tracing` files; write access to `debugfs_tracing_debug` files exists only on userdebug and eng builds. Shell may still list the debug-labelled folders, so `ls` shows the `kgsl` events even where they cannot be switched on. […]  
  *Source:* <https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/shell.te> (branch android16-release, read 2026-12-04)
- **`gpu-clock-05`** · confirmed · [doc] — The Android 16 compatibility document obliges a handheld to state GPU-profiling support in the property `graphics.gpu.profiler.support` ([7.1.4.6/H-0-1]) and, only if it declares support, to "report a GPU Frequency tracepoint as specified by the format: power/gpu_frequency" ([7.1.4.6/H-1-4]) together with GPU counters and […]  
  *Source:* <https://source.android.com/docs/compatibility/16/android-16-cdd> (Android 16 CDD, read 2026-12-04)
- **`gpu-clock-07`** · confirmed · [doc] — In the Galaxy S25+ kernel source (same chip; mirror commit `72b1dfeb`, 2026-09-20) Qualcomm's KGSL driver sends `power/gpu_frequency` with the new clock in kHz and GPU id 0 at every power-level change, again on wake, and with 0 when the GPU goes to sleep. The Fold 7's own kernel is unread and Qualcomm's own repository could not […]  
  *Source:* <https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c> (commit 72b1dfeb, 2026-09-20)
- **`gpu-clock-10`** · confirmed · [doc] — Perfetto turns the event into one counter per GPU with the SQL name `gpufreq` and unit kHz. In the Perfetto window it appears inside the GPU group as "… Frequency" and is drawn in Hz; the name `gpufreq` is only for queries. Perfetto feeds KGSL's duplicate event (`kgsl/kgsl_gpu_frequency`) into the same counter after multiplying […]  
  *Source:* <https://raw.githubusercontent.com/google/perfetto/main/src/trace_processor/importers/common/tracks_common.h> (main, read 2026-12-04)
- **`gpu-clock-11`** · confirmed · [doc] — Perfetto documents GPU frequency as one line in the ftrace source (`name: "linux.ftrace"`, `ftrace_events: "power/gpu_frequency"`), and its standard library has the module `android.gpu.frequency` with the table `android_gpu_frequency(ts, dur, gpu_id, gpu_freq, prev_gpu_freq, next_gpu_freq)`; `gpu_freq` is in kHz. Every config […]  
  *Source:* <https://raw.githubusercontent.com/google/perfetto/main/docs/data-sources/gpu.md> (main and android16-release, read 2026-12-04)
- **`gpu-clock-14`** · confirmed · [doc] — KGSL has an event for the cap itself, `kgsl/kgsl_thermal_constraint` ("Thermal max freq=…"), sent when a PM-QoS limit changes the level and when the kernel cooling device changes state (S25+ kernel source). It is in the `kgsl` group, which neither Android's nor Qualcomm's reference policy opens on user builds, so expect it to […]  
  *Source:* same kernel mirror, `kgsl_trace.h`, `kgsl_pwrctrl.c` (72b1dfeb, 2026-09-20 ; 86025b5c, 2026-01-14)
- **`gpu-clock-15`** · confirmed · [doc] — Samsung's S25+ kernel source sends "Gpu Utilization", "Gpu Min Limit" and "Gpu Max Limit" (Hz) through the user-reachable `power/clock_set_rate` event, but the code is compiled only when `CONFIG_SAMSUNG_PRODUCT_SHIP` is not defined. A retail phone is expected to be a shipping build (inferred; no config file was read), so expect […]  
  *Source:* same kernel mirror, `kgsl_pwrctrl.c` (72b1dfeb, 2026-09-20 ; main)
- **`gpu-clock-17`** · confirmed · [doc] — In the S25+ kernel source `max_gpuclk` prints, in Hz, the frequency of the slower of two levels: the thermal level and the PM-QoS level. `thermal_pwrlevel` prints the same thing as a level index (higher index = slower). `gpuclk` prints the frequency of the level the driver is set to; unlike the trace event it does not drop to 0 […]  
  *Source:* same kernel mirror, `kgsl_pwrctrl.c`, `kgsl_pwrctrl.h` (lines 220-229) (72b1dfeb, 2026-09-20)
- **`gpu-clock-22`** · corrected · [inferred] — Banana Native F7 (an ordinary app with `targetSdk 35`) read both `gpuclk` and `max_gpuclk` on the Fold 7 (log of 1 December 2026). Qualcomm's reference policy for this chip would refuse a modern app both files, so Samsung's policy is wider than the reference for apps. What adb's `shell` user gets is a separate question that […]  
  *Source:* LineageOS/android_device_qcom_sepolicy_vndr `generic/vendor/common/{domain.te,untrusted_app_25.te,shell.te,file_contexts,genfs_contexts,thermal-engine.te,surfaceflinger.te}` (86025b5c, 2026-01-14 ; repository 2026-12-02 ; AOSP read 2026-12-04)
- **`gpu-clock-26`** · confirmed · [doc] — In the S25+ kernel source, writing `/sys/kernel/gpu/gpu_max_clock` (or `max_clock_mhz`) sets a PM-QoS maximum-frequency request, which KGSL turns into its PM-QoS level; reading the node back gives, in MHz, the same "slower of thermal and PM-QoS level" that `max_gpuclk` gives in Hz. The node is Qualcomm's code, mode 0644 (only […]  
  *Source:* same kernel mirror, `kgsl_pwrctrl.c`, `kgsl.c` (72b1dfeb, 2026-09-20)

## Further findings from the fact-checkers

The fact-checkers found 34 things the researchers had missed (14, 10 and 10). They are listed in section 3 of each fact-check file, and [README.md](README.md) uses the ones that change a recommendation: the two camera views inside the eleven heavy windows of the 1 December log, the real device path for the KGSL files, the track names in the Perfetto window, the `--measured-energy` flag, and the prime core's real speed advantage.

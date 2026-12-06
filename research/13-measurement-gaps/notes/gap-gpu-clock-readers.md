# Other ways to read the GPU clock: Perfetto, thermal service, sysfs and vendor tools, without root

Researcher notes, gap-fill track. Written 4 December 2026. Every figure, policy line and quote comes from a page or source file opened in this session (URL, branch or commit, and date given), from a file in the repository (path given), or is marked as my own inference with the working shown. Nothing here is taken from memory. **Nothing in this note was run on the Fold 7**: every statement about what the phone will answer is "untested on the Fold 7" unless the repository's own logs show it.

## Summary

1. **The best untried route is Perfetto's `power/gpu_frequency` event, and it needs no root and no debuggable app.** Android 16's own init file opens that event to every user (`chmod 0666 …/events/power/gpu_frequency/enable`), Android's SELinux policy labels it with the user-build tracing label (`debugfs_tracing`), and both `shell` and Perfetto's `traced_probes` may write that label on user builds. It is a kernel-wide event, so it records the clock while GameNative or Dolphin is in front. Untested on the Fold 7.
2. **Qualcomm's driver does emit it.** In the Galaxy S25+ kernel source (same chip), KGSL calls `trace_gpu_frequency(freq, gpu_id)` at every level change with the clock in kHz and GPU id 0, again when the GPU wakes, and with 0 when it goes to sleep. Android 16's compatibility document makes the event mandatory for a handheld that declares `graphics.gpu.profiler.support`. Whether the Fold 7 declares it is one `getprop` away.
3. **The event gives the clock now, not the thermal cap.** The cap has its own event, `kgsl/kgsl_thermal_constraint` ("Thermal max freq=…"), but it sits in the `kgsl` trace group, which Android's base policy leaves on the debug-only label, so a user build should refuse it unless Samsung relabelled it. Samsung's kernel also has ready-made "Gpu Max Limit" and "Gpu Utilization" trace lines, but they are compiled out of shipping builds (`#if !defined(CONFIG_SAMSUNG_PRODUCT_SHIP)`).
4. **The cap can still be read three other ways, each one command:** `max_gpuclk` and `thermal_pwrlevel` in `/sys/class/kgsl/kgsl-3d0/` (the runner reads `max_gpuclk` on this phone already), `/sys/kernel/gpu/gpu_max_clock` (mode 0644 in the kernel source), and the KGSL cooling device, which the kernel registers under the name `kgsl` and which reports the cap as a level index, not MHz. `dumpsys thermalservice` prints the same index under "Current cooling devices from HAL" if Samsung's thermal HAL lists it.
5. **Why an app can read what adb may not: the two run under different SELinux domains.** In Qualcomm's reference policy for this chip, `gpuclk` has its own label that only old-target apps may read (`allow untrusted_app_25 vendor_sysfs_kgsl_gpuclk:file r_file_perms;`), `gpubusy` and `gpu_model` are readable by every domain, and everything else in the folder (including `max_gpuclk`) has a label that neither `shell` nor apps are granted. The runner read both `gpuclk` and `max_gpuclk` on the Fold 7, which the reference policy would not allow a modern app, so Samsung's policy is wider than Qualcomm's, and what `shell` gets on this phone is simply unknown. The kit's statement that "this firmware does not let adb read the GPU clock" has never been measured on the Fold 7.
6. **The kit asks for the wrong busy file.** It reads `gpu_busy_percentage`; the file Qualcomm's policy opens to every domain is `gpubusy` (two numbers, busy and total). `/sys/kernel/gpu/gpu_busy` (mode 0444) is a third spelling. All three should be tried.
7. **Perfetto's polling sources are weaker here.** `linux.sys_stats` has a `gpufreq_period_ms` poll that reads exactly `/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq`, and a `devfreq_period_ms` poll, but `traced_probes` is only granted Android's own devfreq labels and Qualcomm labels these files with vendor labels, so both polls are expected to return nothing on a user build. The `gpu.counters` and `gpu.renderstages` sources need Qualcomm's producer inside a debuggable app; Android GPU Inspector's device list stops at the Galaxy S21 and Adreno 660.
8. **A 30-minute trace is cheap.** Frequency, thermal and battery events are sparse; with no scheduler events the file should stay in the low megabytes. Perfetto's long-trace mode (`write_into_file: true`) writes to `/data/misc/perfetto-traces`, which `shell` may read and delete. A full config, the commands and the SQL are in "Recipes" below (the SQL was written against Perfetto's source, not run).
9. **No graphics API gives the clock.** Android 16's `getGpuHeadroom` returns a 0 to 100 "available capacity" figure, may answer `NaN`, and may be unsupported; it is a proxy for busy, not for MHz. `PowerMonitor` (API 35) lists a "GPU" energy consumer only on phones with on-device rail monitors, and delivers an empty list otherwise.
10. **Vendor tools add little.** Samsung's GPUWatch overlay shows FPS and CPU/GPU load, no clock. Android GPU Inspector needs a debuggable app. Qualcomm's site (Snapdragon Profiler) could not be opened from this session, so its 2026 status is not established here.
11. **Indirect reading works only when the GPU is saturated.** KGSL holds the clock at or under the cap, so under full load the highest clock seen in a trace is the cap. In menus and capped light scenes the governor sits below the cap and the cap is invisible to this method.
12. **Recommended order for the owner (5 minutes, cool phone, wireless adb):** the probe sequence in "The five-minute probe". Its first three commands decide everything else.

Decisive claims (a fact-checker should re-open these): gpu-clock-01, gpu-clock-02, gpu-clock-03, gpu-clock-05, gpu-clock-07, gpu-clock-10, gpu-clock-11, gpu-clock-14, gpu-clock-15, gpu-clock-17, gpu-clock-22, gpu-clock-26.

## Claims

Grades: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead. "S25+ kernel" means the Samsung open-source kernel tree for the Galaxy S25+ (SM8750) mirrored at `GoRhanHee/android_kernel_samsung_sm8750_pa2q`, commit `72b1dfeb` of 2026-09-20; it is not the Fold 7's kernel. "Qualcomm reference policy" means `device/qcom/sepolicy_vndr` as mirrored by LineageOS, branch `lineage-23.0-caf-sm8750`, commit `86025b5c` of 2026-01-14; Samsung ships its own policy, which was not read. "AOSP 16" means branch `android16-release`. All sources read 2026-12-04.

| id | Statement | Value | Grade | Source | Source date | Device and conditions |
| --- | --- | --- | --- | --- | --- | --- |
| gpu-clock-01 | Android 16's init file makes the GPU frequency trace event switchable by any user, on every build type | `chmod 0666 /sys/kernel/tracing/events/power/gpu_frequency/enable` (and the same for `power/gpu_work_period`, `power/cpu_frequency`, `power/cpu_frequency_limits`, `power/clock_set_rate`, `thermal/thermal_temperature`, `thermal/cdev_update`) | read-in-source-or-docs | https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/cmds/atrace/atrace.rc | AOSP 16 branch | Android general. The file's own comment: "Access control to these files is now entirely in selinux policy". Samsung's copy unread; untested on the Fold 7 |
| gpu-clock-02 | Android 16's SELinux policy puts those events under the user-build tracing label, not the debug-only one | `genfscon tracefs /events/power/gpu_frequency/ u:object_r:debugfs_tracing:s0`; same label for `/events/power/gpu_work_period/`, `/events/power/clock_set_rate/`, `/events/power/cpu_frequency_limits/`, `/events/thermal/thermal_temperature/`, `/events/thermal/cdev_update/`. The rest of tracefs: `genfscon tracefs / u:object_r:debugfs_tracing_debug:s0` | read-in-source-or-docs | https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/genfs_contexts (the catch-all line read in LineageOS's copy, `lineage-23.0`, line 195) | AOSP 16 branch | Android general. A vendor may add labels but platform labels are part of the system image; untested on the Fold 7 |
| gpu-clock-03 | On a user build, `shell` and Perfetto's `traced_probes` may use the user-build label and may not write the debug-only one | `allow shell debugfs_tracing:file rw_file_perms;` and `allow traced_probes debugfs_tracing:file rw_file_perms;` are unconditional. `allow shell debugfs_tracing_debug:file rw_file_perms;` and `allow traced_probes debugfs_tracing_debug:file rw_file_perms;` are inside `userdebug_or_eng(…)` | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_system_sepolicy/lineage-23.0/private/shell.te (lines 6-15) ; …/private/traced_probes.te (lines 13-29) | LineageOS's copy of AOSP system/sepolicy for Android 16 | Android general (a fork's copy; the two AOSP files themselves were not opened). Untested on the Fold 7 |
| gpu-clock-04 | Android 16 requires the `perfetto` binary for the shell user on handhelds | "[6.1/H-0-2] MUST expose a `/system/bin/perfetto` binary to the shell user"; "[6.1/H-0-6] The perfetto traced daemon MUST be enabled by default (system property `persist.traced.enable`)" | read-in-source-or-docs | https://source.android.com/docs/compatibility/16/android-16-cdd | Android 16 CDD | Android general; Samsung passes CTS to ship Google apps, so the binary should be present (inferred). Untested on the Fold 7 |
| gpu-clock-05 | Android 16 makes `power/gpu_frequency` mandatory only for handhelds that declare GPU profiling support | "[7.1.4.6/H-0-1] MUST report whether the device supports the GPU profiling capability via a system property `graphics.gpu.profiler.support`." If declared: "[7.1.4.6/H-1-4] MUST report a GPU Frequency tracepoint as specified by the format: power/gpu_frequency." | read-in-source-or-docs | same CDD page | Android 16 CDD | Android general. Whether SM-F966U1 sets the property to true is unread: `adb shell getprop graphics.gpu.profiler.support` |
| gpu-clock-06 | The per-app GPU work event is mandatory from Android 14, with a vendor test | Test comment: "Tracepoint MUST exist on devices released with Android 14 or later"; `@VsrTest(requirements={"VSR-3.3-004"})`; path `/sys/kernel/tracing/events/power/gpu_work_period/format`. CDD 16 [6.1/C-0-13]: "MUST implement the shell command `dumpsys gpu --gpuwork`" | read-in-source-or-docs | https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/gpuservice/vts/src/com/android/tests/gpuservice/GpuWorkTracepointTest.java ; CDD page | AOSP 16 branch | Android general. The Fold 7 runs Android 16 (STATE.md); its vendor API level, which decides whether the test applies, is unread (`getprop ro.vendor.api_level`) |
| gpu-clock-07 | KGSL emits `power/gpu_frequency` at every power-level change, in kHz, GPU id 0 | `KGSL_TRACE_GPU_FREQ(pwrlevel->gpu_freq/1000, 0);` right after `trace_kgsl_pwrlevel(...)` in `kgsl_pwrctrl_pwrlevel_change`; the macro is `trace_gpu_frequency(freq, gpu_id); trace_kgsl_gpu_frequency(freq, gpu_id);` | read-in-source-or-docs | https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c (lines 263-268) ; kgsl_trace.h (lines 26-30) | commit 72b1dfeb, 2026-09-20 | S25+ kernel (same chip). The same macro is in Qualcomm's code as carried by LineageOS for the OnePlus SM8750 (`kgsl_trace.h` lines 23-27, commit f316df10, 2026-10-08). Fold 7 kernel unread |
| gpu-clock-08 | The event is also sent when the GPU wakes (current clock) and when it sleeps (0) | Wake path: `KGSL_TRACE_GPU_FREQ(pwr->pwrlevels[pwr->active_pwrlevel].gpu_freq/1000, 0);`. `_slumber`: `KGSL_TRACE_GPU_FREQ(0, 0);` in two branches | read-in-source-or-docs | same kgsl_pwrctrl.c (lines 2410, 2501, 2511) | commit 72b1dfeb | S25+ kernel. So a trace holds many 0 kHz stretches: those are the GPU powered down between frames, not a 0 MHz level |
| gpu-clock-09 | The event's two fields are named `state` and `gpu_id`; Qualcomm added it to KGSL in 2019 to match Perfetto | `TP_printk("state=%lu gpu_id=%lu", …)` in trace system `power`. Commit message: "Format for this is identical to cpu_frequency event and compatible with Android tools such as Perfetto." | read-in-source-or-docs | S25+ kernel `kgsl_power_trace.h` (lines 57-75) ; https://android.googlesource.com/kernel/msm/+/05fe60fb845b2d3d5514355b2c2c52cc78a4a182 | 72b1dfeb ; commit authored 2019-10-09 | S25+ kernel; the 2019 commit is Google's msm kernel for Pixel |
| gpu-clock-10 | Perfetto turns the event into a counter named `gpufreq` with unit kHz, one per GPU | `kGpuFrequencyBlueprint = tracks::CounterBlueprint("gpu_frequency", tracks::StaticUnitBlueprint("kHz"), …, tracks::StaticNameBlueprint("gpufreq"))`; `ParseGpuFreq` pushes `freq.state()` | read-in-source-or-docs | https://raw.githubusercontent.com/google/perfetto/main/src/trace_processor/importers/common/tracks_common.h (lines 166-171) ; …/importers/ftrace/ftrace_parser.cc (lines 1939-1946) | main branch, read 2026-12-04 | Perfetto general. The phone only records; parsing happens in the UI or `trace_processor` on the computer, so the phone's older Perfetto does not matter for this |
| gpu-clock-11 | Perfetto's documented config for GPU frequency is one ftrace event, and its standard library has a ready table | Docs: `name: "linux.ftrace"` with `ftrace_events: "power/gpu_frequency"`. SQL module `android.gpu.frequency` creates `android_gpu_frequency(ts, dur, gpu_id, gpu_freq, prev_gpu_freq, next_gpu_freq)` from tracks where `t.name = 'gpufreq'` | read-in-source-or-docs | https://raw.githubusercontent.com/google/perfetto/main/docs/data-sources/gpu.md ; …/src/trace_processor/perfetto_sql/stdlib/android/gpu/frequency.sql | main branch | Perfetto general |
| gpu-clock-12 | Perfetto's atrace category `freq` already includes the GPU event, and `thermal` the two thermal events | `InsertEvent("power", "gpu_frequency", &events);` in the freq list with `cpu_frequency`, `clock_set_rate`, `cpu_frequency_limits`; `tracepoints["thermal"]` = `thermal/thermal_temperature`, `thermal/cdev_update` | read-in-source-or-docs | https://raw.githubusercontent.com/google/perfetto/main/src/traced/probes/ftrace/predefined_tracepoints.cc (lines 199-208, 380-381, 410, 424) | main branch | Perfetto general. The phone's own traced_probes is whatever Samsung built for Android 16; its list may be older |
| gpu-clock-13 | Perfetto also knows KGSL's own duplicate event, but that one sits in the `kgsl` group | `ParseKgslGpuFreq`: "Source data is frequency / 1000, so we correct that here"; kernel: `TRACE_EVENT(kgsl_gpu_frequency, … TP_printk("gpu_freq=%luKhz gpu_id=%lu"` in `TRACE_SYSTEM kgsl` | read-in-source-or-docs | perfetto ftrace_parser.cc (lines 1948-1957) ; S25+ kernel kgsl_trace.h (lines 10-11, 326-343) | main ; 72b1dfeb | No `/events/kgsl/` line exists in AOSP 16's genfs_contexts or in Qualcomm's reference policy for this chip (grep of `generic/vendor/common` and `generic/vendor/sun`), so the group falls under `debugfs_tracing_debug`: refused on a user build unless Samsung relabelled it (inferred) |
| gpu-clock-14 | The thermal cap has its own KGSL trace event, in the `kgsl` group | `TRACE_EVENT(kgsl_thermal_constraint, … TP_printk("Thermal max freq=%d"`; fired from the PM-QoS max-frequency notifier (`trace_kgsl_thermal_constraint(max_freq);`) and from the cooling device (`freq = pwr->pwrlevels[state].gpu_freq; trace_kgsl_thermal_constraint(freq);`) | read-in-source-or-docs | S25+ kernel kgsl_trace.h (lines 1440-1456) ; kgsl_pwrctrl.c (lines 1953, 1997) | 72b1dfeb | S25+ kernel. Same reachability as claim 13: expected refused on a user build (inferred); test with `ls -Z /sys/kernel/tracing/events/kgsl` |
| gpu-clock-15 | Samsung's kernel has ready-made cap and utilisation trace lines through the user-reachable `clock_set_rate` event, but only on non-shipping builds | `#if !defined(CONFIG_SAMSUNG_PRODUCT_SHIP)` … `trace_clock_set_rate("Gpu Utilization", busy_percent, 0); trace_clock_set_rate("Gpu Min Limit", …); trace_clock_set_rate("Gpu Max Limit", pwr->pwrlevels[max_pwrlevel].gpu_freq, 0);` | read-in-source-or-docs | S25+ kernel kgsl_pwrctrl.c (lines 1290-1317) | 72b1dfeb | S25+ kernel (Samsung addition; not in the LineageOS OnePlus copy). A retail phone is a shipping build, so expect none of these counters. Checking costs nothing: include `power/clock_set_rate` in the first trace and look for those three names |
| gpu-clock-16 | Other KGSL power events exist, all in the `kgsl` group | `kgsl_pwrlevel` ("d_name=%s pwrlevel=%d freq=%d prev_pwrlevel=%d prev_freq=%d"), `kgsl_gpubusy` ("d_name=%s busy=%u elapsed=%d"), `kgsl_clk`, `kgsl_buslevel`, `kgsl_pwr_set_state`, `kgsl_constraint` | read-in-source-or-docs | S25+ kernel kgsl_trace.h (lines 238, 289-321, 345, 375-398) ; kgsl_pwrctrl.c (lines 195, 263, 1343, 1360, 2609) | 72b1dfeb | S25+ kernel. User-build reachability as in claim 13 |
| gpu-clock-17 | What `max_gpuclk` means: the lower of the thermal level and the PM-QoS level, in Hz. `gpuclk` is the active clock | `u32 max_pwrlevel = max_t(u32, READ_ONCE(pwr->thermal_pwrlevel), READ_ONCE(pwr->pmqos_max_pwrlevel));` then `pwrlevels[max_pwrlevel].gpu_freq`; `gpuclk_show` prints `kgsl_pwrctrl_active_freq(...)`. `thermal_pwrlevel_show` prints the same max as an index | read-in-source-or-docs | S25+ kernel kgsl_pwrctrl.c (lines 374-384, 532-542, 567-575) | 72b1dfeb | S25+ kernel. A higher index is a slower level. The userspace `max_pwrlevel` cap is not part of `max_gpuclk` (agrees with L2-12) |
| gpu-clock-18 | Which files the runner reads, and that the read works on this phone | `'GPU MHz now/cap' is KGSL gpuclk / max_gpuclk` (runner source `dm/gfx/vk_android/vka_perf.c:194-210`); the Fold 7 log shows `GPU MHz 160/160` and `222/222` | measured-fold7 | research/12-fold7-heat-fix/evidence/L2-the-runners-gpu-clock-floor.md (lines 140-143) ; banana/research/2026-12-02-build3/dossiers.json (line 890) | 2026-12-01 log, 2026-12-02 analysis | Fold 7, Banana Native (an ordinary installed app), thermal status 4. So an app on this firmware can read both files |
| gpu-clock-19 | Qualcomm's reference policy gives `gpuclk` its own label and grants it only to apps targeting SDK 25 or lower | file_contexts: `/sys/devices(/platform)?/soc/[a-f0-9]+.qcom,kgsl-3d0/kgsl/kgsl-3d0/gpuclk u:object_r:vendor_sysfs_kgsl_gpuclk:s0`; `allow untrusted_app_25 vendor_sysfs_kgsl_gpuclk:file r_file_perms;` (the only grant for that label in `generic/vendor/common`) | read-in-source-or-docs | https://github.com/LineageOS/android_device_qcom_sepolicy_vndr branch lineage-23.0-caf-sm8750: generic/vendor/common/file_contexts (line 610), untrusted_app_25.te (line 28) | commit 86025b5c, 2026-01-14 | Qualcomm reference policy for SM8750. Samsung's policy unread |
| gpu-clock-20 | The same policy opens `gpu_model` and `gpubusy` to every domain, and the rest of the folder to none of shell or apps | `allow { domain - isolated_app_all } vendor_sysfs_kgsl:dir search;` / `… vendor_sysfs_kgsl_gpu_model:file r_file_perms;` / `… vendor_sysfs_kgsl_gpubusy:file r_file_perms;`. genfs: `/class/kgsl` and `/devices/virtual/kgsl` are `vendor_sysfs_kgsl`; `…/kgsl-3d0/gpubusy u:object_r:vendor_sysfs_kgsl_gpubusy:s0`. Readers of `vendor_sysfs_kgsl:file` are vendor daemons (`vendor_thermal-engine … rw_file_perms`, `vendor_qti_init_shell`) | read-in-source-or-docs | same repo: generic/vendor/common/domain.te (lines 61-64), genfs_contexts (lines 157-167), thermal-engine.te (lines 68-69) | 86025b5c | Qualcomm reference policy. Under it `shell` could read `gpubusy` and `gpu_model` but not `gpuclk`, `max_gpuclk`, `gpu_busy_percentage`, `thermal_pwrlevel` or `gpu_clock_stats` |
| gpu-clock-21 | Android's base policy forbids ordinary apps from reading files with the generic `sysfs` label, so any sysfs file an app reads must carry a special label | `neverallow all_untrusted_apps sysfs:file no_rw_file_perms;` ; apps do get `allow { appdomain -isolated_app_all } sysfs_gpu:file r_file_perms;` with `genfscon sysfs /class/gpu u:object_r:sysfs_gpu:s0` | read-in-source-or-docs | LineageOS copy of AOSP system/sepolicy `lineage-23.0`: private/app_neverallows.te (line 124), private/app.te (line 395), private/genfs_contexts (line 129) | Android 16 copy | Android general. `shell` is not an app domain, so a grant written for apps does not reach adb, and the reverse |
| gpu-clock-22 | The runner's successful read of `max_gpuclk` cannot be explained by Qualcomm's reference policy, so Samsung's policy differs and adb's access is unknown either way | Under claims 19-20 a modern app is granted neither `gpuclk` nor `max_gpuclk`; the Fold 7 log shows both read (claim 18). Either Samsung labels these files differently, or grants `vendor_sysfs_kgsl` to apps, or the runner targets SDK 25 or lower (which would explain `gpuclk` only) | inferred | claims 18, 19, 20 | 2026-12-04 | Fold 7 for the read; the policy reasoning is from the reference policy. The runner's target SDK was not checked. Decided by `adb shell ls -lZ /sys/class/kgsl/kgsl-3d0/` and one `cat` |
| gpu-clock-23 | The kit's "this firmware does not let adb read the GPU clock" is a test fixture, not a Fold 7 measurement | `kit/tests/test_tools.py:138` holds the text `cat: /sys/class/kgsl/kgsl-3d0/gpuclk: Permission denied`; STATE.md open item 1 says `f7 doctor` has not been run cool on the phone; no run file in the repository records a GPU read over adb | read-in-source-or-docs | kit/tests/test_tools.py ; kit/README.md (symptom table, "GPU columns empty") ; research/STATE.md | 2026-12-02 | Repository. W3-6 cites other Samsung devices on One UI 8 where `max_gpuclk` was "Read over ADB from sysfs about once a second" (Tab S8 Ultra) |
| gpu-clock-24 | The busy file the kit reads is not the one the reference policy opens | Kit: `cat /sys/class/kgsl/kgsl-3d0/gpu_busy_percentage`. Policy: only `…/gpubusy` is labelled `vendor_sysfs_kgsl_gpubusy`. `gpubusy_show` prints `"%7d %7d\n", stats->busy_old, stats->total_old`; `gpu_busy_percentage` prints `"%d %%\n"` | read-in-source-or-docs | kit/f7kit/bench.py (line 55) ; claim 20 sources ; S25+ kernel kgsl_pwrctrl.c (lines 625-639, 870-897) | 2026-12-02 ; 72b1dfeb | Repository and S25+ kernel. Busy % from `gpubusy` = first number ÷ second number × 100 (0 0 when the GPU is off) |
| gpu-clock-25 | KGSL also publishes `/sys/kernel/gpu/` with world-readable modes at the kernel level | `GPU_SYSFS_ATTR(gpu_busy, 0444, …)`, `gpu_clock, 0444`, `gpu_freq_table, 0444`, `gpu_tmu, 0444`, `gpu_max_clock, 0644`, `gpu_min_clock, 0644`; created by `kobject_init_and_add(&device->gpu_sysfs_kobj, &kgsl_gpu_sysfs_ktype, kernel_kobj, "gpu")` | read-in-source-or-docs | S25+ kernel kgsl_pwrctrl.c (lines 1255-1263) ; kgsl.c (lines 5136-5137) | 72b1dfeb | S25+ kernel; also in the Qualcomm code LineageOS carries (6 `GPU_SYSFS_ATTR` lines). No label for `/sys/kernel/gpu` appears in the reference policy's common or sun files, so it would be generic `sysfs`: SELinux, not the file mode, decides, and `shell` has only `allow shell sysfs:dir r_dir_perms;` in base policy (inferred: expect "Permission denied" unless Samsung labelled it) |
| gpu-clock-26 | `/sys/kernel/gpu/gpu_max_clock` and `max_clock_mhz` set the thermal limit through a PM-QoS request, and reading them back gives the cap in MHz | `_max_clock_mhz_store`: "You would think this would set max_pwrlevel but the legacy behavior is that it set thermal_pwrlevel instead"; `kgsl_pwrctrl_set_thermal_limit` calls `dev_pm_qos_update_request(&pwr->sysfs_thermal_req, …)`; the notifier then sets `pmqos_max_pwrlevel` and traces `kgsl_thermal_constraint` | read-in-source-or-docs | S25+ kernel kgsl_pwrctrl.c (lines 339-353, 965-988, 1929-1962) | 72b1dfeb | S25+ kernel. Confirms W3-4's re-check: the node is Qualcomm's, and every cap route ends in the same two level fields that `max_gpuclk` reports |
| gpu-clock-27 | KGSL registers one kernel cooling device, named `kgsl`; its state is a level index | `const char *name = "kgsl";` … `thermal_of_cooling_device_register(np, name, device, &kgsl_cooling_ops);` ; `get_max_state`: `num_pwrlevels - 1` ; `get_cur_state`: `READ_ONCE(pwr->thermal_pwrlevel)` | read-in-source-or-docs | S25+ kernel kgsl_pwrctrl.c (lines 1964-2030) | 72b1dfeb | S25+ kernel. `cur_state` 0 = no cap; `cur_state` N = capped to level N of `gpu_available_frequencies`. It shows only the cooling-device route, not a PM-QoS cap |
| gpu-clock-28 | Qualcomm's reference policy lets every domain read `/sys/class/thermal` | `r_dir_file({domain - isolated_app_all}, sysfs_thermal);` with `genfscon sysfs /class/thermal u:object_r:sysfs_thermal:s0` and `/devices/virtual/thermal` | read-in-source-or-docs | sepolicy_vndr generic/vendor/common/domain.te (line 36), genfs_contexts (lines 106-107) | 86025b5c | Qualcomm reference policy. So `cat /sys/class/thermal/cooling_device*/{type,cur_state,max_state}` should work from adb on a phone that keeps this rule; a Galaxy S25 user did read "every `/sys/class/thermal/cooling_device*/cur_state` at 0 for kgsl and the cpu policies" (W3 line 24, method not stated). Untested on the Fold 7 |
| gpu-clock-29 | On that S25 the kernel cooling devices stayed at 0 while the GPU was capped, so Samsung's cap does not come through them | "thermal status MODERATE, SKIN ~42 C, and every `/sys/class/thermal/cooling_device*/cur_state` at 0 for kgsl and the cpu policies"; "`kgsl-3d0/max_freq` = `cur_freq` = 222 MHz out of a 1200 MHz table" | community-report | research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md (lines 24, 76), citing a GitHub issue comment | 2026-10-31 | Galaxy S25 SM-S931B, One UI 8. Implies the cap arrives as a PM-QoS or devfreq limit, so `cooling_device` and `dumpsys thermalservice` may read 0 on the Fold 7 while `max_gpuclk` reads a cap |
| gpu-clock-30 | `dumpsys thermalservice` prints the HAL's cooling devices, and the value is a throttle state, not a frequency | Dump prints "Current cooling devices from HAL:". HAL type: "Current throttle state of the cooling device. The value can any unsigned integer numbers between 0 and max_state defined in its driver … 0 means device is not in throttling, higher value means deeper throttling." | read-in-source-or-docs | https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java ; https://android.googlesource.com/platform/hardware/interfaces/+/refs/heads/android16-release/thermal/aidl/android/hardware/thermal/CoolingDevice.aidl | AOSP 16 branch | Android general. Which cooling devices Samsung's HAL lists, and under what names, is unread on the Fold 7 (STATE.md: `dumpsys thermalservice` not yet read) |
| gpu-clock-31 | The kernel's `thermal/cdev_update` event fires only when the kernel's own thermal governor moves a cooling device, not when userspace writes `cur_state` | `__thermal_cdev_update`: `thermal_cdev_set_cur_state(cdev, target); trace_cdev_update(cdev, target);`. `cur_state_store` calls `cdev->ops->set_cur_state(cdev, state)` directly, with no trace call | read-in-source-or-docs | https://raw.githubusercontent.com/torvalds/linux/v6.6/drivers/thermal/thermal_helpers.c (lines 167-180) ; …/thermal_sysfs.c (line 634) | Linux v6.6 | Mainline Linux 6.6; the Fold 7's kernel version was not checked. With claim 29, expect few or no `kgsl` cdev_update lines on a Samsung phone. Perfetto names the counter "<type> Cooling Device" (tracks_common.h lines 188-193) |
| gpu-clock-32 | Perfetto has a GPU-frequency poll that reads exactly the Adreno devfreq node | `// For Adreno GPUs.` `ReadFileToUInt64("/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq")` → `add_gpufreq_mhz((*freq) / 1'000'000)`; config field `gpufreq_period_ms`: "Polls device-specific GPU frequency info every X ms, if non-zero. This is required to be > 10ms" | read-in-source-or-docs | https://raw.githubusercontent.com/google/perfetto/main/src/traced/probes/sys_stats/sys_stats_data_source.cc (lines 433-438) ; …/protos/perfetto/config/sys_stats/sys_stats_config.proto (lines 91-93) | main branch | Perfetto main. Whether the Fold 7's built-in traced_probes already has this field is unread; an unknown field is ignored |
| gpu-clock-33 | That poll, and the devfreq poll, are expected to be refused by SELinux on a Qualcomm user build | traced_probes is granted only `sysfs_devfreq_dir:dir r_dir_perms` and `sysfs_devfreq_cur:file r_file_perms`. Qualcomm labels `/class/devfreq` as `vendor_sysfs_devfreq` and the kgsl folder as `vendor_sysfs_kgsl`; no rule in the reference policy's common files names `traced_probes` (grep) | inferred | LineageOS copy of AOSP private/traced_probes.te (lines 95-97) ; sepolicy_vndr genfs_contexts (lines 77, 157-158) | Android 16 copy ; 86025b5c | Reference policy; Samsung's unread. Cheap to test: add `gpufreq_period_ms: 1000` and `devfreq_period_ms: 1000` and see whether a "gpufreq" counter from `sys_stats` appears |
| gpu-clock-34 | Perfetto's thermal poll reads only zone temperatures, not cooling devices | `thermal_period_ms`: "Polls /sys/class/thermal/* every X ms"; the code skips entries that do not start with `thermal_zone` and reads `temp` and `type` | read-in-source-or-docs | perfetto sys_stats_data_source.cc (lines 326-352) ; sys_stats_config.proto (lines 83-85) | main branch | Perfetto main. Needs traced_probes access to `sysfs_thermal`, which the reference policy grants to every domain (claim 28) |
| gpu-clock-35 | `gpu.counters` and `gpu.renderstages` come from a GPU-vendor producer, and Android GPU Inspector, the tool built on them, needs a debuggable app | Perfetto: "GPU producers commonly register data sources with a hardware-specific suffix, e.g. `gpu.counters.adreno`". AGI: "Your Android app must be debuggable … This attribute enables proper instrumentations from the graphics driver." | read-in-source-or-docs | perfetto docs/data-sources/gpu.md ; https://developer.android.com/agi/start | main ; page read 2026-12-04 | Android general. GameNative, Dolphin and the official Banana Native are release apps. The repository's own F7 builds could be made debuggable, which changes what is measured |
| gpu-clock-36 | AGI's supported-device list does not reach this chip | Newest Samsung row: "Samsung Galaxy S21 series: Qualcomm Adreno 660 and Arm Mali G78". Text: "The devices listed below and new devices with Android 12 (except some Android-Go devices) are expected to pass this validation check"; AGI needs "A USB cable" | vendor-statement | https://developer.android.com/agi/supported-devices ; https://developer.android.com/agi/start | read 2026-12-04 | Google's list. No S25, Fold 7 or Adreno 830 row. USB charges the phone, which the project's rules exclude for heat runs |
| gpu-clock-37 | Long traces: Perfetto writes the buffer to the file periodically; the documented pattern is 30 minutes | "to capture a long trace just set `write_into_file:true`, set a long `duration_ms` and use an in-memory buffer size of 32MB or more"; `file_write_period_ms` "Overrides the default drain period (5s)"; sample config: `duration_ms: 1800000`, `file_write_period_ms: 2500`, `flush_period_ms: 20000` | read-in-source-or-docs | https://raw.githubusercontent.com/google/perfetto/main/docs/concepts/config.md (lines 235-273) ; …/test/configs/long_trace.cfg | main branch | Perfetto general |
| gpu-clock-38 | On a non-rooted phone the trace must be written under `/data/misc/perfetto-traces`, which shell may read and delete; configs may sit in `/data/misc/perfetto-configs` since Android 12 | `allow shell perfetto_traces_data_file:file { r_file_perms unlink };` ; `allow shell perfetto_configs_data_file:file create_file_perms;` ; docs: "Since Android 12 `/data/misc/perfetto-configs` can be used for storing configs" | read-in-source-or-docs | LineageOS copy of AOSP private/shell.te (lines 64-76) ; perfetto docs/concepts/config.md (lines 580-587) | Android 16 copy ; main | Android general |
| gpu-clock-39 | Ctrl-C does not stop `adb shell perfetto`; use the background mode | "Ctrl+C, which normally causes a graceful termination of the trace, is not propagated by ADB when using `adb shell perfetto`"; "use `PID=$(perfetto --background)` and then `kill $PID` to stop" | read-in-source-or-docs | perfetto docs/concepts/config.md (lines 576-590) | main | Perfetto general. Matters over wireless adb: a background trace survives a dropped connection (inferred) |
| gpu-clock-40 | Battery counters are a Perfetto data source polled through the health HAL | `android.power` with `battery_poll_ms`, `BATTERY_COUNTER_CAPACITY_PERCENT`, `_CHARGE`, `_CURRENT`, `_VOLTAGE`; "The presence and the resolution of these counters depends on the device manufacturer"; power rails "available on most Google Pixel smartphones" | read-in-source-or-docs | https://raw.githubusercontent.com/google/perfetto/main/docs/data-sources/battery-counters.md | main | Perfetto general. Rails (`collect_power_rails`) are not expected on a Samsung/Qualcomm phone (inferred from "most Google Pixel"); the current counter carries the same sign and unit doubts as the kit's `power_w` (gap-power-budget.md, claim on `current_now`) |
| gpu-clock-41 | CPU frequency has the same two routes, and the event route is change-only | `power/cpu_frequency` ftrace event, or `cpufreq_period_ms` polling `scaling_cur_freq`; "The event is emitted only when the frequency changes. This might not happen for long periods of times." | read-in-source-or-docs | https://raw.githubusercontent.com/google/perfetto/main/docs/data-sources/cpu-freq.md | main | Perfetto general. The same holds for `gpu_frequency` (KGSL traces on level change, wake and sleep), so a flat line is a held clock, not missing data |
| gpu-clock-42 | `power/cpu_frequency_limits` is in the user set too: it is the CPU-side counterpart of the missing GPU cap event | chmod 0666 and `debugfs_tracing` label, as in claims 1-2 | read-in-source-or-docs | claims 1-2 sources | AOSP 16 | Android general. Whether Samsung's `cpufreq_limit` path (W3-2) makes the kernel emit it is unread |
| gpu-clock-43 | The on-phone System Tracing app records Perfetto traces with no computer; it offers categories, not single events | "Devices running Android 9 (API level 28) or higher include a system-level app called System Tracing"; "Optionally, select **Long traces** … set limits for the **Maximum long trace size** and **Maximum long trace duration**"; traces "can be opened in the Perfetto UI"; pull with `adb pull /data/local/traces/ .` | read-in-source-or-docs | https://developer.android.com/topic/performance/tracing/on-device | read 2026-12-04 | Google's page for Pixel-style Android. Whether One UI 8 shows the entry (Developer options › System Tracing) and which category names it lists is unread on the Fold 7. The category to tick is the CPU-frequency one, since claim 12 puts the GPU event in `freq` (inferred) |
| gpu-clock-44 | Android 16's GPU headroom API is a capacity estimate from 0 to 100, with a device-chosen minimum interval, and may be unsupported | "Provides an estimate of available GPU capacity headroom of the device"; "a single value headroom or a `Float.NaN` if it's temporarily unavailable. Each valid value ranges from [0, 100], where 0 indicates no more cpu resources can be granted"; "may return cached result if called more frequent than the interval"; throws `UnsupportedOperationException` "if the API is unsupported". Added in API level 36 | read-in-source-or-docs | https://developer.android.com/reference/android/os/health/SystemHealthManager | read 2026-12-04 | Android 16 general. Only callable from an app, so it needs an APK. It says how full the GPU is under the current cap, not the clock; Samsung's support is unread |
| gpu-clock-45 | `PowerMonitor` can expose a "GPU" energy consumer, only where the phone has rail monitors | "A PowerMonitor represents either an ODPM rail (on-device power rail monitor) or a modeled energy consumer"; "Energy consumer have more human-readable names, e.g. \"GPU\", \"MODEM\""; "If ODPM is unsupported on this device this method delivers an empty list". Added in API level 35 | read-in-source-or-docs | https://developer.android.com/reference/android/os/PowerMonitor ; SystemHealthManager page (`getSupportedPowerMonitors`) | read 2026-12-04 | Android general. Support on SM-F966U1 unread; energy, not clock |
| gpu-clock-46 | Samsung's GPUWatch overlay shows load and FPS, not the clock | Categories: "FPS (Surface): FPS drawn by SurfaceFlinger"; "Load: Load of processor. 0% means idle, 100% means fully loaded. -CPU: CPU load of all cores. -GPU: GPU load."; "Context Information" (API, resolution, driver type). Path: "Settings ⇒ Developer Options ⇒ GPUWatch ON" | vendor-statement | https://developer.samsung.com/galaxy-gamedev/gpuwatch-userguide/gpuwatch_v2.html ; https://developer.samsung.com/galaxy-gamedev/gpuwatch.html | undated; device table ends at Android R | Samsung's guide for GPUWatch 2.0 ("any Galaxy device with Android R"). Presence and behaviour on One UI 8 unread |
| gpu-clock-47 | The repository's Fold 7 logs already give four cap readings by thermal status | Thermal 4: `GPU MHz 160/160` and `222/222`. Thermal 3: 443 and 525 MHz. Thermal 2: the menu cap fell from 660 to 525 MHz | measured-fold7 | research/12-fold7-heat-fix/evidence/L2-…md (line 143) ; banana/research/2026-12-02-build3/dossiers.json (lines 873, 901-907) | 2026-12-01 logs | Fold 7, Banana Native, hot starts. A status-to-cap table from four hot sessions is a lower bound per status, not Samsung's table |
| gpu-clock-48 | Under full GPU load the highest clock in a frequency trace equals the cap | KGSL: "Apply thermal and max/min limits first. Then force the level with a constraint if one exists." (L2 source list); the Fold 7 log: "GPU now equals cap in every one" of 26 lines | inferred | research/12-fold7-heat-fix/evidence/L2-…md (lines 67, 143) | 2026-12-02 | Kernel source (same chip) plus Fold 7 log. Fails when the GPU is not the limit: the governor then sits below the cap and the trace shows no cap at all |
| gpu-clock-49 | KGSL keeps a time-at-each-level counter in sysfs | `gpu_clock_stats_show` prints one `%llu` per power level from `pwr->clock_times[]`, filled from `ktime` deltas for the active level | read-in-source-or-docs | S25+ kernel kgsl_pwrctrl.c (lines 661-679) ; kgsl_pwrscale.c (lines 110-116) | 72b1dfeb | S25+ kernel. Label would be plain `vendor_sysfs_kgsl` (claim 20). If readable, two reads (before and after a session) give the whole time-at-frequency table with zero tracing; the unit was not confirmed |
| gpu-clock-50 | Shizuku and `run-as` add nothing here | Shizuku-based tools run as uid 2000 (the FPS-Meter issue in W3 line 78 shows "uid 2000 reading thermal zones and dumpsys thermalservice"); `run-as` needs a debuggable package | inferred | research/12-fold7-heat-fix/evidence/W3-…md (line 78) ; AGI page for the debuggable rule | 2026-12-02 | Android general. Shizuku is the shell domain without a computer: whatever adb can read, a Shizuku overlay can read on the sofa |
| gpu-clock-51 | A project-owned APK can read what the runner reads, so the F7 GameNative build could log the clock itself | Follows from claim 18: an installed app on this firmware reads `gpuclk` and `max_gpuclk`. GameNative F7 already carries four patches and its own run file (`.gamenative/runs/<time>.json`) | inferred | claim 18 ; research/STATE.md (GameNative F7 patches) ; research/fps/07-proving-a-30-fps-floor.md (measurement table) | 2026-12-04 | Fold 7 for the read. Caveat from claim 22: if the grant depends on the app's target SDK, a modern-target APK may get `gpuclk` refused; test before writing a patch |
| gpu-clock-52 | Snapdragon Profiler's present status could not be established | www.qualcomm.com did not resolve from this session's network; a search listing shows the product page and a separate "Qualcomm Profiler" page exist | unverified-lead | https://www.qualcomm.com/developer/software/snapdragon-profiler (not opened) | 2026-12-04 | No claim made about Linux support, root or metrics |

## Verbatim quotes

Android 16 init, `atrace.rc` (AOSP `android16-release`):
> chmod 0666 /sys/kernel/tracing/events/power/gpu_frequency/enable
> chmod 0666 /sys/kernel/tracing/events/thermal/cdev_update/enable

Android 16 SELinux, `private/genfs_contexts` (AOSP `android16-release`):
> genfscon tracefs /events/power/gpu_frequency/ u:object_r:debugfs_tracing:s0
> genfscon tracefs /events/power/clock_set_rate/ u:object_r:debugfs_tracing:s0
> genfscon tracefs /events/thermal/cdev_update/ u:object_r:debugfs_tracing:s0

`private/traced_probes.te` (LineageOS copy, Android 16):
> # TODO(primiano): temporarily I/O tracing categories are still
> # userdebug only until we nail down the denylist/allowlist.
> userdebug_or_eng(`
> allow traced_probes debugfs_tracing_debug:dir r_dir_perms;
> allow traced_probes debugfs_tracing_debug:file rw_file_perms;
> ')

Android 16 CDD, section 2.2.1:
> [7.1.4.6/H-1-4] MUST report a GPU Frequency tracepoint as specified by the format: power/gpu_frequency.

S25+ kernel, `kgsl_trace.h`:
> #define KGSL_TRACE_GPU_FREQ(freq, gpu_id) \
> 	do { \
> 		trace_gpu_frequency(freq, gpu_id); \
> 		trace_kgsl_gpu_frequency(freq, gpu_id); \
> 	} while (0)

S25+ kernel, `kgsl_pwrctrl.c`:
> 	KGSL_TRACE_GPU_FREQ(pwrlevel->gpu_freq/1000, 0);

> #if !defined(CONFIG_SAMSUNG_PRODUCT_SHIP)
> void kgsl_pwrctrl_trace_busy_time(struct kgsl_device *device, u64 time, u64 busy)
> …
> 	trace_clock_set_rate("Gpu Max Limit", pwr->pwrlevels[max_pwrlevel].gpu_freq, 0);

> 	freq = pwr->pwrlevels[state].gpu_freq;
> 	trace_kgsl_thermal_constraint(freq);
> 	WRITE_ONCE(pwr->thermal_pwrlevel, state);

Qualcomm reference policy (SM8750), `untrusted_app_25.te` and `domain.te`:
> allow untrusted_app_25 vendor_sysfs_kgsl_gpuclk:file r_file_perms;

> # Allow all context to read gpu model
> allow { domain - isolated_app_all } vendor_sysfs_kgsl_gpu_model:file r_file_perms;
> allow { domain - isolated_app_all } vendor_sysfs_kgsl_gpubusy:file r_file_perms;

> r_dir_file({domain - isolated_app_all}, sysfs_thermal);

Perfetto, `sys_stats_data_source.cc`:
> // For Adreno GPUs.
> auto freq = ReadFileToUInt64("/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq");

Android thermal HAL, `CoolingDevice.aidl`:
> 0 means device is not in throttling, higher value means deeper throttling.

Android GPU Inspector quickstart:
> Your Android app must be debuggable; the debuggable attribute in the Android manifest of the app must be set to `true`.

## What each source can and cannot show

| Source | Clock now | Thermal cap | Busy | Works with GameNative / Dolphin in front | Expected on a retail user build |
| --- | --- | --- | --- | --- | --- |
| `power/gpu_frequency` ftrace event (Perfetto or `atrace`) | Yes, every change, kHz; 0 = GPU asleep | No. Only as "highest clock seen while saturated" | No | Yes (kernel-wide) | Yes by Android's policy (claims 1-3); the driver emits it (claim 7). Untested on the Fold 7 |
| `power/gpu_work_period` | No | No | Per app: active nanoseconds per period of at most 1 s | Yes | Yes by policy; mandatory since Android 14 (claim 6) |
| `kgsl/kgsl_thermal_constraint`, `kgsl/kgsl_pwrlevel`, `kgsl/kgsl_gpubusy` | Yes | Yes ("Thermal max freq") | Yes | Yes | Probably no: debug-only label unless Samsung relabelled (claims 13, 14, 16) |
| `power/clock_set_rate` "Gpu Max Limit" / "Gpu Utilization" | No | Yes | Yes | Yes | Probably no: compiled out of shipping builds (claim 15) |
| `thermal/cdev_update` | No | Only kernel-governor moves of the `kgsl` cooling device, as a level index | No | Yes | Event reachable; probably silent for the GPU on Samsung (claims 29, 31) |
| `/sys/class/kgsl/kgsl-3d0/gpuclk`, `max_gpuclk` over adb | Yes (Hz) | Yes (Hz) | No | Yes, polled | Unknown: app-readable on the Fold 7; shell denied under the reference policy; other Samsung devices read `max_gpuclk` over adb (claims 18-23) |
| `…/gpubusy` | No | No | Yes (busy, total) | Yes, polled | Probably yes: every domain under the reference policy (claim 20) |
| `…/devfreq/cur_freq`, `max_freq`, `trans_stat` | Yes | Yes (`max_freq`) | No | Yes, polled | Unknown; an S25 user read `kgsl-3d0/max_freq` and `cur_freq`, method not stated (claim 29) |
| `/sys/kernel/gpu/gpu_clock`, `gpu_max_clock`, `gpu_busy`, `gpu_freq_table` | Yes (MHz) | Yes (MHz) | Yes | Yes, polled | Unknown, leaning no: mode allows it, SELinux label unread (claim 25) |
| `/sys/class/thermal/cooling_device*/` | No | Level index for the `kgsl` device | No | Yes, polled | Probably readable (claim 28); probably 0 on Samsung even when capped (claim 29) |
| `dumpsys thermalservice` | No | Level index, if the HAL lists a GPU cooling device | No | Yes, polled | Command works for shell (the kit uses it); GPU entry unread |
| Perfetto `linux.sys_stats` `gpufreq_period_ms` / `devfreq_period_ms` | Would be yes (MHz / Hz) | No | No | Yes | Probably no: SELinux (claim 33) |
| Perfetto `gpu.counters`, `gpu.renderstages`; Android GPU Inspector | Vendor counters | No | Yes | No: needs a debuggable app and USB | No for release apps (claims 35, 36) |
| Banana Native log | Yes, every 5 s | Yes | GPU ms per frame | Banana Native only | Yes: measured on the Fold 7 (claim 18) |
| `getGpuHeadroom` (API 36) | No | No | Capacity 0-100 | Only inside an app that calls it | Unknown; may throw unsupported (claim 44) |
| Samsung GPUWatch overlay | No | No | GPU load % | Yes, on screen only | Unknown on One UI 8 (claim 46) |

## Recipes

None of these was run on a phone in this session. The config uses only fields read in Perfetto's source today; the SQL was written against the standard-library module and the track name in claim 10 and 11 and was not executed.

### A. The 30-minute low-overhead trace (GPU clock, CPU clock, thermal, battery)

Save as `gpu-clock.pbtx` on the Chromebook:

```
# 30 minutes, written to the file every 5 s so a dropped link loses little.
duration_ms: 1800000
write_into_file: true
file_write_period_ms: 5000
flush_period_ms: 30000

buffers {
  size_kb: 8192
  fill_policy: RING_BUFFER
}

data_sources {
  config {
    name: "linux.ftrace"
    ftrace_config {
      ftrace_events: "power/gpu_frequency"
      ftrace_events: "power/gpu_work_period"
      ftrace_events: "power/cpu_frequency"
      ftrace_events: "power/cpu_frequency_limits"
      ftrace_events: "power/clock_set_rate"
      ftrace_events: "thermal/thermal_temperature"
      ftrace_events: "thermal/cdev_update"
      # Expected to be refused on a user build; harmless to ask (claims 13-16).
      ftrace_events: "kgsl/kgsl_thermal_constraint"
      ftrace_events: "kgsl/kgsl_pwrlevel"
      buffer_size_kb: 2048
      drain_period_ms: 1000
    }
  }
}

data_sources {
  config {
    name: "linux.sys_stats"
    sys_stats_config {
      cpufreq_period_ms: 1000
      thermal_period_ms: 5000
      # Expected to be empty on this phone (claim 33); they cost nothing.
      gpufreq_period_ms: 1000
      devfreq_period_ms: 1000
    }
  }
}

data_sources {
  config {
    name: "android.power"
    android_power_config {
      battery_poll_ms: 1000
      battery_counters: BATTERY_COUNTER_CAPACITY_PERCENT
      battery_counters: BATTERY_COUNTER_CHARGE
      battery_counters: BATTERY_COUNTER_CURRENT
      battery_counters: BATTERY_COUNTER_VOLTAGE
    }
  }
}
```

Buffer sizing (inferred): Perfetto's "~1-4 MB/s" and "32MB or more" figures are for traces with scheduler events. This config has none; the GPU event fires on level change, wake and sleep, which at 30 fps is at most a few hundred small records per second. 8 MB between 5-second writes is generous. If the UI reports data loss, raise `size_kb` to 32768 as the docs say.

Start it in the background, play, then pull the file:

```sh
adb push gpu-clock.pbtx /data/local/tmp/gpu-clock.pbtx
adb shell 'cat /data/local/tmp/gpu-clock.pbtx | perfetto --txt -c - --background -o /data/misc/perfetto-traces/gpu-clock.pftrace'
# ... play for up to 30 minutes; the trace stops by itself ...
adb pull /data/misc/perfetto-traces/gpu-clock.pftrace .
adb shell rm /data/misc/perfetto-traces/gpu-clock.pftrace
```

`perfetto --background` prints a process id; `adb shell kill <pid>` stops the trace early (claim 39). The stdin form is Perfetto's documented way for non-rooted phones; from Android 12 the config may instead be placed in `/data/misc/perfetto-configs/`.

Or let Perfetto's helper do the push, record and pull in one step (it opens the trace in the browser unless told not to):

```sh
curl -O https://raw.githubusercontent.com/google/perfetto/main/tools/record_android_trace
python3 record_android_trace -c gpu-clock.pbtx -o gpu-clock.pftrace --no-open
```

The helper stays attached to adb for the whole run, so over wireless debugging the background form above is the safer one (inferred from claim 39).

### B. The 20-second smoke test (no config file)

```sh
adb shell perfetto -o /data/misc/perfetto-traces/probe.pftrace -t 20s power/gpu_frequency power/cpu_frequency power/clock_set_rate thermal/cdev_update
adb pull /data/misc/perfetto-traces/probe.pftrace .
```

The `FTRACE_GROUP/FTRACE_NAME` form is in Perfetto's command-line reference ("`adb shell perfetto --out FILE sched/sched_switch`"). Open the file at https://ui.perfetto.dev (the page loads the file locally in the browser) and look for a track named `gpufreq`.

### C. SQL (in the Perfetto UI's query box, or `trace_processor_shell`)

Time at each frequency:

```sql
INCLUDE PERFETTO MODULE android.gpu.frequency;

SELECT
  gpu_freq / 1000 AS mhz,          -- the counter is in kHz; 0 = GPU asleep
  SUM(dur) / 1e9 AS seconds,
  ROUND(100.0 * SUM(dur) / (SELECT SUM(dur) FROM android_gpu_frequency WHERE gpu_id = 0), 1) AS percent
FROM android_gpu_frequency
WHERE gpu_id = 0
GROUP BY gpu_freq
ORDER BY gpu_freq DESC;
```

Per-second clock (highest and lowest level touched in each second, and the number of changes):

```sql
SELECT
  (c.ts - trace_start()) / 1000000000 AS second,
  MAX(c.value) / 1000 AS max_mhz,
  MIN(CASE WHEN c.value > 0 THEN c.value END) / 1000 AS min_awake_mhz,
  COUNT(*) AS changes
FROM counter c
JOIN gpu_counter_track t ON t.id = c.track_id
WHERE t.name = 'gpufreq'
GROUP BY 1
ORDER BY 1;
```

A second with no row means no change in that second: the clock held its previous value (claim 41). The cap estimate for a saturated minute is the `max_mhz` of that minute (claim 48).

Did the cap events come through at all:

```sql
SELECT name, COUNT(*) FROM counter_track
JOIN counter ON counter.track_id = counter_track.id
WHERE name LIKE 'Gpu %' OR name LIKE '%Cooling Device' OR name = 'gpufreq'
GROUP BY name;
```

### D. Without a computer

Developer options › System Tracing, if One UI 8 shows it (unread on the Fold 7): pick the CPU-frequency and thermal categories, turn on **Long traces**, record, then share the `.perfetto-trace` file and open it at ui.perfetto.dev in the phone's browser. The app chooses categories, not single events, so the GPU event comes only if Samsung's `freq` category includes it (claims 12, 43).

### E. Overhead and heat of tracing

Perfetto's docs give no watt figure. What they say: buffers are "highly optimized for low-overhead writing"; periodic file writing is "at the cost of extra I/O overhead"; shorter write periods "increase the performance intrusiveness of tracing". The expensive sources are scheduler events and `function_graph`, neither of which is in recipe A. My estimate (inferred, not measured): a few hundred records a second and one 5-second file write are far below the kit's own once-a-second adb polling in cost. Treat a traced run as a separate arm from an untraced one until one A/B on the phone shows no difference in temperature slope.

## The five-minute probe

Cool phone, unplugged, wireless debugging, any game or just the home screen. Run in this order; stop reading as soon as one gives the clock.

| # | Command | What the output means |
| --- | --- | --- |
| 1 | `adb shell getprop graphics.gpu.profiler.support` | `true`: Samsung declares GPU profiling, so `power/gpu_frequency` is a compatibility requirement on this phone (claim 5). Empty or `false`: the event may still exist (the driver has it), go on |
| 2 | `adb shell 'ls -Z /sys/kernel/tracing/events/power/ \| grep gpu; cat /sys/kernel/tracing/events/power/gpu_frequency/format'` | Two folders (`gpu_frequency`, `gpu_work_period`) labelled `debugfs_tracing` and a format with `state` and `gpu_id`: recipe B will work. "No such file": the kernel lacks the event, Perfetto cannot give the clock |
| 3 | `adb shell 'ls -lZ /sys/class/kgsl/kgsl-3d0/ \| head -60'` then `adb shell 'cd /sys/class/kgsl/kgsl-3d0 && for f in gpuclk max_gpuclk gpubusy gpu_busy_percentage thermal_pwrlevel max_pwrlevel num_pwrlevels gpu_available_frequencies gpu_clock_stats devfreq/cur_freq devfreq/max_freq; do echo "== $f"; cat $f 2>&1; done'` | The labels show Samsung's policy at a glance. Any file that prints a number is usable by the kit as it is. `gpuclk` and `max_gpuclk` in Hz: now and cap. `thermal_pwrlevel` 0: no cap. `gpubusy`: busy and total. "Permission denied" on a file: note which ones; that list is the answer the kit has been assuming |
| 4 | `adb shell 'for f in /sys/kernel/gpu/*; do echo "== $f"; cat $f 2>&1; done'` | Numbers: `gpu_clock` and `gpu_max_clock` in MHz, `gpu_busy` in %, `gpu_freq_table` the level list. "Permission denied": expected (claim 25) |
| 5 | `adb shell 'for d in /sys/class/thermal/cooling_device*; do echo "$(cat $d/type 2>&1) $(cat $d/cur_state 2>&1)/$(cat $d/max_state 2>&1)"; done'` | A line `kgsl 0/N`: the cooling device exists, N+1 levels, no kernel-side cap now. Non-zero when hot: cap level index. Still 0 when `max_gpuclk` shows a cap: Samsung caps by PM-QoS, as on the S25 (claim 29) |
| 6 | `adb shell dumpsys thermalservice \| sed -n '/Current cooling devices from HAL/,/Temperature static thresholds/p'` | Lists the HAL's cooling devices with `mValue` (a state, 0 = not throttling), type and name. Also closes STATE.md's open item 1 if the whole dump is saved |
| 7 | Recipe B (20 s), then open the file | A `gpufreq` track that moves: the method works for GameNative and Dolphin. Tracks named "Gpu Max Limit" or "kgsl Cooling Device": a bonus cap reading. An error naming `kgsl/…` events is expected and harmless |
| 8 | `adb shell dumpsys gpu --gpuwork` | Per-app GPU active time (claim 6). Not a clock; shows which uid loads the GPU, for example the game against SurfaceFlinger |

## Levers

| Lever | What it would give the project | Cost | Risk |
| --- | --- | --- | --- |
| Run the five-minute probe | Settles adb's real access to the KGSL files, which every later choice depends on | 5 min, owner | None; read-only |
| Add `gpubusy`, `thermal_pwrlevel`, `/sys/kernel/gpu/*` and `devfreq/*` to `f7 doctor`'s probe list, and record which files answer | The kit stops assuming and starts recording the phone's answer; GPU busy probably starts working (claim 24) | Small code change, after the probe | None |
| A `f7 trace` wrapper around recipe A, run alongside `f7 bench` | GPU clock for GameNative and Dolphin sessions, on the same time base as frames (Perfetto records boot-time clocks) | Half a day once step 7 of the probe passes | Tracing is one more thing running; needs one A/B for heat (recipe E) |
| Log `gpuclk` / `max_gpuclk` from the GameNative F7 build (a fifth patch) | Clock and cap in GameNative's own run file, no adb needed, same numbers the Banana Native log has | A small Kotlin patch; first check claim 51's caveat with a throw-away read | If the grant is tied to target SDK, the read is refused |
| Derive the cap from the trace under load | A cap reading even if every sysfs file is closed to adb | Free once a trace exists | Wrong when the GPU is not saturated (claim 48) |
| Build the status-to-cap table from Banana Native logs of cool-start runs | A lookup for apps that only expose thermal status | Free; needs run A | Four hot sessions are not a table (claim 47) |

## Contradictions with the earlier reports

| Earlier statement | Where | What this note found |
| --- | --- | --- |
| "GPU columns empty: This firmware does not let adb read the GPU clock; frame and thermal data still work" | kit/README.md (symptom table); kit/f7kit/bench.py warning text | Stated as a fact about the firmware, but it comes from a test fixture, not a Fold 7 read (claim 23). Qualcomm's reference policy does support a denial for `gpuclk`, yet the runner reads files on this phone that the same policy would deny a modern app, and other Samsung devices on One UI 8 gave `max_gpuclk` to adb. Status: unknown until the probe. *Corrected 5 Dec 2026:* it is a live read after all: `f7 doctor` was refused `gpuclk` on 2 and 3 Dec (chain D11.12; inbox RD4), while `max_pwrlevel` and `thermal_pwrlevel` were readable |
| Perfetto is "Not usable for these games" | research/fps/07-proving-a-30-fps-floor.md (line 65); research/fps/notes/cross-pacing-measurement.md (table row "Perfetto FrameTimeline") | True for FrameTimeline only ("SurfaceViews are currently not supported"). The GPU-frequency, CPU-frequency, thermal and battery sources do not depend on the app at all (claims 1-3, 7, 11) |
| The kit reads GPU busy from `gpu_busy_percentage` | kit/f7kit/bench.py line 55 | The file Qualcomm's policy opens to every domain is `gpubusy` (claim 24) |
| "Samsung's /sys/kernel/gpu/gpu_max_clock sets KGSL's thermal power level" | research/12-fold7-heat-fix/evidence/W3 (W3-4; already corrected in its re-check) | Confirmed as corrected: the node is in Qualcomm's own KGSL code; it works through a PM-QoS request, and the read-back is the cap in MHz (claims 25, 26) |
| For GameNative and Dolphin "the GPU clock and its thermal cap are invisible" (the premise of this angle) | task brief; implied by research/fps/07 measurement table | The clock is very likely visible through `power/gpu_frequency`. The cap is the hard part: its direct events are debug-only or compiled out, leaving sysfs (access unknown) and inference under load (claims 13-15, 48) |
| Android GPU Inspector "needs a debuggable app" | research/fps/07 (line 65) | Confirmed, and its device list also stops at the Galaxy S21 / Adreno 660 (claim 36) |

No statement in research/STATE.md is overturned. Its "Not read yet" list could gain one line: the SELinux labels of `/sys/class/kgsl/kgsl-3d0/` as adb sees them.

## Dead ends

- **Samsung's SELinux policy for the Fold 7 or any S25-family phone.** Searched GitHub for firmware dumps by codename (`q7q`, `pa1q`, `pa2q`, `pa3q`, `SM-F966`) and for `vendor_sysfs_kgsl_gpuclk` in `vendor_sepolicy.cil`; found only Xiaomi and older dumps. Samsung's labels and grants for the KGSL files are therefore unread; every "expected" in this note about sysfs access rests on Qualcomm's reference policy.
- **Qualcomm's site.** `www.qualcomm.com` did not resolve from this session, so Snapdragon Profiler's current version, Linux or ChromeOS support, root or debuggable requirements, and any "Qualcomm Profiler" successor are not established. Adreno GPU Inspector and the Snapdragon Game Toolkit were not reached either.
- **CodeLinaro.** `git.codelinaro.org` did not answer; Qualcomm's KGSL and sepolicy were read from the LineageOS mirrors named in the claims.
- **AOSP `shell.te` and `traced_probes.te` on android.googlesource.com.** Only `genfs_contexts` and `atrace.rc` were opened there; the two `.te` files were read in LineageOS's copy.
- **`atrace_userdebug.rc`.** Read (LineageOS copy): it opens `set_event`, `workqueue`, `regulator`, `filemap`, syscall filters and kprobes on userdebug builds only. Nothing GPU-related; no route to the `kgsl` group for a user build.
- **A compatibility requirement that names `gpu_frequency` unconditionally.** Not found: the only text is the conditional CDD line (claim 5). No VTS test for `gpu_frequency` was found; the VTS test found is for `gpu_work_period`.
- **Perfetto documentation of tracing overhead in watts or percent.** None found in the pages read.
- **statsd atoms** (thermal throttling, cooling device, GPU work per uid) through Perfetto's `android.statsd` source or `cmd stats`: not opened; whether shell may subscribe on a user build was not checked.
- **Samsung services** (`dumpsys sdhms`, `dumpsys ssrm`, logcat tags of the heat manager) that might print the GPU limit: nothing beyond what W3 already holds (`getprop sys.siop.level`, `dumpsys vendor.perfservice`); no primary source found.
- **GPUWatch on One UI 8.** Samsung's pages stop at Android R; one forum report of GPU load stuck at 0% on an S23 was seen in a search listing only and is not used.
- **Arm Streamline, eBPF, simpleperf.** Streamline targets Mali; eBPF programs need root; simpleperf profiles CPU. None gives the Adreno clock on this phone; not researched further.
- **Vulkan or EGL.** No extension giving the GPU clock was looked for beyond the runner's own finding that `VK_QCOM_queue_perf_hint` is absent on this driver (L2-1); the APIs read (claim 44, 45) give capacity and energy, not frequency.

## Open questions

1. What does `adb shell ls -lZ /sys/class/kgsl/kgsl-3d0/` print on SM-F966U1, and which of `gpuclk`, `max_gpuclk`, `gpubusy`, `thermal_pwrlevel`, `gpu_clock_stats`, `devfreq/max_freq` can shell read? (Probe step 3.)
2. Does `getprop graphics.gpu.profiler.support` return `true`, and does a `gpufreq` track appear in a 20-second trace? (Probe steps 1, 2, 7.)
3. Did Samsung relabel the `kgsl` trace group, so that `kgsl_thermal_constraint` is recordable on a user build? (`ls -Z /sys/kernel/tracing/events/kgsl`.)
4. Which route does Samsung's heat manager use for the GPU cap on the Fold 7: the `kgsl` cooling device, `gpu_max_clock`, or devfreq `max_freq`? Probe step 5 hot against step 3 hot answers it.
5. What target SDK does Banana Native declare, and does a modern-target app get `gpuclk` on this phone? This decides whether a GameNative F7 logging patch can work.
6. Does One UI 8 show Developer options › System Tracing, and does its frequency category carry the GPU event?
7. Does `getGpuHeadroom` work on One UI 8, and what minimum interval does it report?
8. What is the unit of `gpu_clock_stats`, and does it count time asleep?
9. Does tracing with recipe A change the temperature slope of a 30-minute session? One A/B on a cool phone.
10. Is Snapdragon Profiler still distributed, for which host systems, and does it show system GPU frequency on a retail phone without a debuggable app?

## Sources

- AOSP, `frameworks/native/cmds/atrace/atrace.rc`, branch android16-release, read 2026-12-04: https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/cmds/atrace/atrace.rc
- AOSP, `system/sepolicy/private/genfs_contexts`, branch android16-release, read 2026-12-04: https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/genfs_contexts
- LineageOS copy of AOSP `system/sepolicy`, branch lineage-23.0 (Android 16), read 2026-12-04: https://raw.githubusercontent.com/LineageOS/android_system_sepolicy/lineage-23.0/private/shell.te ; …/private/traced_probes.te ; …/private/app.te ; …/private/app_neverallows.te ; …/private/genfs_contexts
- LineageOS copy of AOSP `frameworks/native`, branch lineage-23.0: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/cmds/atrace/atrace.rc ; …/atrace_userdebug.rc
- Android 16 Compatibility Definition, read 2026-12-04: https://source.android.com/docs/compatibility/16/android-16-cdd
- AOSP, `GpuWorkTracepointTest.java`, branch android16-release: https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/gpuservice/vts/src/com/android/tests/gpuservice/GpuWorkTracepointTest.java
- AOSP, `gpuWork.c` (the driver contract for `gpu_work_period`), branch android16-release: https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/gpuservice/gpuwork/bpfprogs/gpuWork.c
- AOSP, `ThermalManagerService.java`, branch android16-release: https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java
- AOSP, thermal HAL `CoolingDevice.aidl`, branch android16-release: https://android.googlesource.com/platform/hardware/interfaces/+/refs/heads/android16-release/thermal/aidl/android/hardware/thermal/CoolingDevice.aidl
- Google msm kernel, commit 05fe60fb "msm: kgsl: Add gpu_frequency tracepoint to power trace system", authored 2019-10-09: https://android.googlesource.com/kernel/msm/+/05fe60fb845b2d3d5514355b2c2c52cc78a4a182
- Samsung Galaxy S25+ kernel source mirror (SM8750), commit 72b1dfeb of 2026-09-20, files `kgsl_pwrctrl.c`, `kgsl_trace.h`, `kgsl_power_trace.h`, `kgsl_pwrscale.c`, `kgsl.c`, `kgsl_sysfs.h`: https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/tree/main/vendor/qcom/opensource/graphics-kernel
- Qualcomm KGSL as carried by LineageOS for the OnePlus SM8750, branch lineage-23.2, commit f316df10 of 2026-10-08: https://github.com/LineageOS/android_kernel_oneplus_sm8750-modules/tree/lineage-23.2/qcom/opensource/graphics-kernel
- Qualcomm `sepolicy_vndr` as mirrored by LineageOS, branch lineage-23.0-caf-sm8750, commit 86025b5c of 2026-01-14, files under `generic/vendor/common/` (`file.te`, `file_contexts`, `genfs_contexts`, `domain.te`, `untrusted_app_25.te`, `shell.te`, `thermal-engine.te`) and `generic/vendor/sun/genfs_contexts`: https://github.com/LineageOS/android_device_qcom_sepolicy_vndr/tree/lineage-23.0-caf-sm8750
- Linux v6.6, `drivers/thermal/thermal_helpers.c`, `thermal_sysfs.c`, `include/trace/events/thermal.h`: https://raw.githubusercontent.com/torvalds/linux/v6.6/drivers/thermal/thermal_helpers.c
- Perfetto, main branch, read 2026-12-04: docs/data-sources/gpu.md, cpu-freq.md, battery-counters.md; docs/concepts/config.md; docs/reference/perfetto-cli.md; docs/learning-more/android.md; docs/getting-started/system-tracing.md; test/configs/long_trace.cfg; tools/record_android_trace; protos/perfetto/config/sys_stats/sys_stats_config.proto; protos/perfetto/config/power/android_power_config.proto; protos/perfetto/trace/ftrace/power.proto and kgsl.proto; src/traced/probes/sys_stats/sys_stats_data_source.cc; src/traced/probes/ftrace/predefined_tracepoints.cc; src/trace_processor/importers/ftrace/ftrace_parser.cc and thermal_tracker.cc; src/trace_processor/importers/common/tracks_common.h; src/trace_processor/perfetto_sql/stdlib/android/gpu/frequency.sql. Base: https://raw.githubusercontent.com/google/perfetto/main/
- Android Developers, AGI supported devices and quickstart, read 2026-12-04: https://developer.android.com/agi/supported-devices ; https://developer.android.com/agi/start
- Android Developers, "Capture a system trace on a device", read 2026-12-04: https://developer.android.com/topic/performance/tracing/on-device
- Android Developers, `SystemHealthManager` and `PowerMonitor` reference, read 2026-12-04: https://developer.android.com/reference/android/os/health/SystemHealthManager ; https://developer.android.com/reference/android/os/PowerMonitor
- Samsung Developer, GPUWatch and GPUWatch 2.0 user guide, undated, read 2026-12-04: https://developer.samsung.com/galaxy-gamedev/gpuwatch.html ; https://developer.samsung.com/galaxy-gamedev/gpuwatch-userguide/gpuwatch_v2.html
- Not opened (network): https://www.qualcomm.com/developer/software/snapdragon-profiler ; https://git.codelinaro.org/clo/la/platform/vendor/qcom/opensource/graphics-kernel
- Repository: kit/f7kit/bench.py, heat.py, doctor.py; kit/tests/test_tools.py; kit/README.md; research/STATE.md; research/fps/07-proving-a-30-fps-floor.md; research/fps/notes/cross-pacing-measurement.md, gap-power-budget.md; research/12-fold7-heat-fix/01-log-analysis.md; research/12-fold7-heat-fix/evidence/L2-the-runners-gpu-clock-floor.md, W3-samsungs-heat-manager-and-what-adb-can-change.md, W4-android-thermal-and-performance-apis.md; banana/research/2026-12-02-build3/dossiers.json

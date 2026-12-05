# The CPU side of the heat budget: what the processor cores cost in watts, and how to read it without root

Researcher notes, gap-fill track. Written 4 December 2026. Every figure comes from a page or source file opened in this session (URL and date given; all were read on 4 December 2026), from a file in the repository (path given), or is marked as my own inference with the working shown. Nothing here is taken from memory; the few items I could not open are graded `unverified-lead` or listed under Dead ends.

## Summary

1. **Nobody has measured CPU watts on a Fold 7, in any game.** No per-core power curve for the "for Galaxy" chip was found either. The best public numbers are one tuner's whole-phone table for the standard Snapdragon 8 Elite (device and method not stated) and two reviewers' single-core figures. Everything below about the Fold 7 is an estimate until the owner takes the readings in the last section.
2. **At about 2.0 GHz, where Samsung appears to hold Banana Native, a busy core is cheap.** From the tuner's table (my division, base 1.0 W): about 0.45 W for one fully busy performance core at 2.0 GHz, about 0.85 W for one prime core at 1.96 GHz. All eight cores loaded at that clamp would add about 4.4 W; two busy threads add 0.9 to 1.7 W.
3. **The top of the curve is where the heat is.** One performance core costs about 1.0 W at 2.9 GHz and 1.5 W or more at 3.3 GHz. One prime core costs about 2.75 W at 3.5 GHz, 4.5 W at 4.1 GHz and, from reviewers' single-core runs, 5.9 to 6.6 W at the top clock. Power rises with about the 2.3rd power of the clock. The same work costs about twice the energy at 3.3 GHz as at 2.0 GHz on a performance core, and nearly five times on a prime core at 4.1 GHz.
4. **A prime core costs about twice a performance core at the same clock, for about 6 % more speed.** The tuner's table gives 1.8 to 2.0 times; Qualcomm's reference device tree gives the prime core a power coefficient 2.47 times larger (588 against 238) and a capacity only 5.7 % higher (1894 against 1792). Under a 2.0 GHz clamp, each busy thread that sits on a prime core wastes about 0.4 W.
5. **Under a 30 fps cap the CPU can be the biggest part the game controls.** Google's own case study of a heavy game at 30 fps on a Pixel (measured rails): three CPU rails 1.38 W (43 % of 3.2 W), the GPU rail 0.35 W (11 %). That is another phone and chip, but it is the only rail-level split of a capped game found.
6. **Ocarina outdoors, estimate:** held to 20 fps at the 2.0 GHz clamp, the CPU is about 1.0 to 1.8 W of a 3.3 to 5.7 W total: roughly a third, with the GPU the larger part. The background compile thread adds 0.45 to 0.85 W while it runs, 10 to 19 % of a 4.5 W budget. In the one heavy frame the phone has logged, the two frame threads needed about 98 ms of core time at about 2 GHz, so at that clamp the CPU alone holds the scene near 19 to 22 fps: the CPU, not only the GPU, blocks 30 fps outdoors.
7. **GTA V at a 30 cap, estimate:** CPU about 1.0 to 1.7 W if the clocks sit near 2 GHz, 1.6 to 3.3 W if the governor is free to run the same work at 3 GHz or more; GPU 0.3 to 1.4 W. The CPU is 28 to 59 % of the total, the largest controllable part. This rests on a profile from an older chip and is the weakest row in the note.
8. **An unrooted adb shell can read almost everything needed for a CPU watt estimate** (Android 16 source): cpufreq files including `stats/time_in_state`, `/proc/stat`, every thread's CPU time and last CPU in `/proc/<pid>/task/*/stat`, `dumpsys thermalservice` (CPU sensors and cooling devices), `dumpsys batterystats --power-profile` and `--cpu`, `dumpsys powerstats`, and `dumpsys performance_hint`, which on Android 16 prints whether CPU and GPU headroom are supported and their current values. What Samsung's firmware allows is untested on the Fold 7.
9. **A measured CPU rail is not expected.** Rail monitors are documented for Pixel 6 and later only. Android's energy-consumer list has a CPU-cluster type and no GPU type. Expect `dumpsys powerstats` to list nothing useful on the Fold 7 (untested).
10. **The kit does not read the CPU side today.** `f7 bench` samples one current clock per cluster. It does not read the ceilings, time at each clock, or per-thread CPU time, so it cannot tell a clamp from an idle governor or a prime core from a performance core.
11. **Levers, in order of expected saving:** finish shader compiles before play; keep busy threads off the two prime cores (an A/B, about 0.4 W per busy thread at the clamp); cap from the first minute; leave boost modes off; then the small ones (sleep throttles, spin switches).
12. Nothing dated after 30 November 2026 was found on this angle. Nothing was found that compares the 8 Elite with the 8 Elite Gen 5 at low or middle clocks.

Decisive claims (re-open these first): cpu-heat-01, cpu-heat-05, cpu-heat-08, cpu-heat-09, cpu-heat-12, cpu-heat-19, cpu-heat-24, cpu-heat-30, cpu-heat-36, cpu-heat-40, cpu-heat-43, cpu-heat-53.

## Claims

Grades: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead. "Whole phone" means the display is included. "The tuner's table" is the file of claim 01. "Report 12" is `research/12-fold7-heat-fix/`.

| id | Statement | Value | Grade | Source | Source date | Device and conditions |
| --- | --- | --- | --- | --- | --- | --- |
| cpu-heat-01 | A tuner's table of whole-phone power with the six performance cores loaded, by clock | 748800 kHz 1.7 W; 960000 1.9; 1152000 2.1; 1363200 2.5; 1555200 2.8; 1785600 3.2; 1996800 3.7; 2227200 4.2; 2400000 4.8; 2745600 5.7; 2918400 7.2; 3072000 "8.8w+"; 3321600 "10w+" | community-report | https://raw.githubusercontent.com/helloklf/scheduler/master/scene9/9.0/ep/sun/8GEN4 | first added 2024-11-11 (date from report 12, evidence W5) | Standard Snapdragon 8 Elite ("sun"). Heading "mix2 6t", column "整机功耗" (whole-device power). Device, load, screen state and meter are not stated |
| cpu-heat-02 | Same file, prime cores (CPU 6-7) | 1017600 kHz 1.4 W; 1209600 1.7; 1401600 1.9; 1689600 2.3; 1958400 2.7; 2246400 3.2; 2438400 3.5; 2649600 3.85; 2841600 4.2; 3072000 4.8; 3283200 5.6; 3513600 6.5; 3801600 8.3; 4089600 10 | community-report | same as 01 | same | Thread count not stated. No rows for the 4204800 and 4320000 steps the file lists, and none for the Galaxy part's 4.47 GHz |
| cpu-heat-03 | The table's base draw (phone on, cores idle) is about 1.0 W | Straight line through the two lowest rows: 0.2 W per 211.2 MHz for six cores; 1.7 W - 748.8 x 0.000947 = 0.99 W | inferred | from 01 | - | Plausible range 0.8 to 1.2 W. Notebookcheck measured 0.69 to 0.79 W idle at 150 cd/m² on S25 phones (`research/fps/notes/gap-power-budget.md`, claim 09) |
| cpu-heat-04 | Added whole-phone watts for one fully busy performance core | (row - 1.0) / 6: 0.12 W at 0.75 GHz; 0.18 at 1.15; 0.30 at 1.56; 0.45 at 2.00; 0.53 at 2.23; 0.63 at 2.40; 0.78 at 2.75; 1.03 at 2.92; 1.3 or more at 3.07; 1.5 or more at 3.32 | inferred | from 01, 03 | - | Assumes six equal loads and a linear split. With base 0.8 to 1.2 W the 2.0 GHz figure is 0.42 to 0.48 W |
| cpu-heat-05 | Added whole-phone watts for one fully busy prime core | (row - 1.0) / 2: 0.20 W at 1.02 GHz; 0.45 at 1.40; 0.85 at 1.96; 1.10 at 2.25; 1.25 at 2.44; 1.60 at 2.84; 1.90 at 3.07; 2.30 at 3.28; 2.75 at 3.51; 3.65 at 3.80; 4.50 at 4.09 | inferred | from 02, 03, 12 | - | Assumes two threads, one per prime core. Reason: one thread at 4.09 GHz costing 9 W would exceed the 5.9 to 6.6 W measured for a single-core run at the top clock (claim 12). With base 0.8 to 1.2 W the 1.96 GHz figure is 0.75 to 0.95 W |
| cpu-heat-06 | Core power rises with about the 2.3rd power of the clock in the upper half of each table | Performance core 2.00 to 3.32 GHz: ln(1.5 / 0.45) / ln(1.664) = 2.37 (a floor, the top row is "10w+"). Prime core 1.96 to 4.09 GHz: ln(4.5 / 0.85) / ln(2.088) = 2.26 | inferred | from 04, 05 | - | Report 12 used 2.45 with a 1.1 W base; same shape |
| cpu-heat-07 | Energy for the same work (watts per GHz, which is nanojoules per clock cycle) | Performance core: 0.16 at 0.75 GHz; 0.225 at 2.00; 0.26 at 2.40; 0.35 at 2.92; 0.45 or more at 3.32. Prime core: 0.20 at 1.02; 0.43 at 1.96; 0.51 at 2.44; 0.62 at 3.07; 0.78 at 3.51; 1.10 at 4.09 | inferred | from 04, 05 | - | Work done at 3.3 GHz on a performance core costs 2.0 times the energy of the same work at 2.0 GHz; on a prime core at 4.09 GHz, 4.9 times |
| cpu-heat-08 | At about 2 GHz a prime core costs about twice a performance core and is about 6 % faster | 0.85 W against 0.45 W = 1.9 times (1.8 to 2.0 over the base range); capacity 1894 against 1792 = +5.7 % per MHz. Each fully busy thread on a prime core at the clamp costs about 0.4 W more than on a performance core | inferred | from 04, 05, 09 | - | The watt ratio is from the tuner's table; the speed ratio is from the reference device tree. Not measured on a Fold 7 |
| cpu-heat-09 | Qualcomm's reference device tree for this chip gives each core a power coefficient and a capacity | CPU0-5: `capacity-dmips-mhz = <1792>`, `dynamic-power-coefficient = <238>`. CPU6-7: `capacity-dmips-mhz = <1894>`, `dynamic-power-coefficient = <588>`. Ratio 2.47 | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_kernel_qcom_sm8750-devicetrees/lineage-22.2/qcom/sun.dtsi (lines 56-179) | branch lineage-22.2, read 2026-12-04 | Qualcomm's SM8750 ("sun") device tree as carried by LineageOS. Whether Samsung's Fold 7 tree keeps these values was not read (the Samsung tree could not be listed in this session) |
| cpu-heat-10 | What the coefficient means | "units of uW/MHz/V^2"; "Pdyn = dynamic-power-coefficient * V^2 * f where voltage is in V, frequency is in MHz" | read-in-source-or-docs | https://raw.githubusercontent.com/torvalds/linux/master/Documentation/devicetree/bindings/arm/cpus.yaml (lines 319-332) | master, read 2026-12-04 | Linux device-tree binding. Dynamic power only: no leakage, memory or regulator loss |
| cpu-heat-11 | The device-tree model and the tuner's table can only agree at voltages that look too high, so the table's per-core watts include more than the core's switching power | To match claim 04 and 05 the model needs 0.97 V at 2.0 GHz and 1.38 V at 3.32 GHz (performance), 0.86 V at 1.96 GHz and 1.37 V at 4.09 GHz (prime). Example: 450,000 / (238 x 1996.8) = 0.947 V², so 0.97 V | inferred | from 04, 05, 09, 10 | - | The chip's voltage table was not found, so this is not a test. If the real voltages are well below these, the rest is memory, shared logic, leakage and regulator loss that rise with CPU load. Use the table for phone heat and the coefficients only for the prime-to-performance ratio |
| cpu-heat-12 | Whole-phone power of a single-core benchmark on this chip, two testers | AiFei: A18 Pro 6.6 W, the 8 Elite "almost 5% more" (about 6.9 W). Xiaobai: "SD 8 Elite consumed close to 7.6W". Less a 1.0 W base: 5.9 to 6.6 W for one prime core at its top clock, 13 to 15 times a performance core at 2.0 GHz | measured-same-soc | https://www.notebookcheck.net/Snapdragon-8-Elite-fails-to-match-A18-Pro-in-CPU-efficiency-Dimensity-9400-lags-even-further-behind.906617.0.html ; https://beebom.com/snapdragon-8-elite-vs-a18-pro/ | 2024-10-23 ; 2024-10-22 | Launch-period standard 8 Elite devices (4.32 GHz); both are second-hand reports of videos; whether the display is included is not stated; the subtraction is mine |
| cpu-heat-13 | Multi-core: the last tenth of the score costs about 7 W | Geekbench 6 multi-core 16.5 W (Notebookcheck) or "up to 17W" for "over 10,000 points"; "under 10W, the Snapdragon 8 Elite scores around 9,000 points" | measured-same-soc | same two pages as 12 | 2024-10-23 ; 2024-10-22 | Geekerwan's test on Qualcomm's reference device, as reported |
| cpu-heat-14 | The next chip draws more at full CPU load; no low- or middle-clock comparison was found | "around 19 watts of power at full CPU load ... or the 17 watts of the Snapdragon 8 Elite" | measured-other-device | https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-Gen-5-vs-Dimensity-9500-and-Apple-A19-Pro-in-efficiency-analysis.1123883.0.html | 2025-09-25 | Geekerwan's figures for the Snapdragon 8 Elite Gen 5, as reported. A reader comment says the two chips are "roughly equal at low power"; seen only in a search summary |
| cpu-heat-15 | Pre-launch rumour: the newer process gives about 5 % at the same power | "a mere 5 percent performance improvement over the same power consumption" (TSMC N3P against the 8 Elite's process) | unverified-lead | https://wccftech.com/snapdragon-8-elite-gen-5-power-consumption-the-same-as-snapdragon-8-elite/ | 2025-09-01 | Wccftech relaying a Weibo leaker; no measurement |
| cpu-heat-16 | Core idle states in the reference device tree | Per-core "ret": minimum residency 560 µs (performance), 686 µs (prime), exit latency 129 and 130 µs. Cluster power-down "ret-pll-off": entry 2,150 µs, exit 1,983 µs, minimum residency 9,144 µs | read-in-source-or-docs | same file as 09 (lines 222-262) | read 2026-12-04 | Reference tree; Samsung's values not read |
| cpu-heat-17 | A thread that wakes more often than about every 9 ms keeps its cluster from powering down between frames | Banana Native's fixed tickers run at 200, 233 and 500 Hz (every 2 to 5 ms); a 30 fps frame is 33 ms. Single cores can still drop into "ret" (0.56 to 0.69 ms) | inferred | from 16 ; tickers from `research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md` (L4-8) | - | Size of the effect in watts unknown; no idle-power figure for this chip was found |
| cpu-heat-18 | The chip's own temperature limits are far above the skin limit, so sustained play is limited by the shell, not by the silicon | CPU sensor trips in the reference tree: 95 °C (thermal HAL), 108 °C (pause that core), 110 °C (take it offline), 115 °C (reset monitor). Skin "severe" is reported near 45 °C on an S25 Ultra | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_kernel_qcom_sm8750-devicetrees/lineage-22.2/qcom/sun-thermal.dtsi (lines 319-364) ; skin figure from report 12, evidence W3-3 | read 2026-12-04 | Reference tree. The skin thresholds of the Fold 7 are unread |
| cpu-heat-19 | Measured power rails of a heavy game capped at 30 fps | Wuthering Waves, High quality, 30 FPS, low brightness: `power.rail.cpu.big` 474.158 mW (14.70 %), `cpu.mid` 470.916 mW (14.60 %), `cpu.little` 438.662 mW (13.60 %), `power.rail.gpu` 346.761 mW (10.70 %). CPU sum 1,384 mW = 42.9 % of about 3,226 mW; CPU is 4.0 times the GPU rail | measured-other-device | https://developer.android.com/stories/games/kuro-powerprofiler | last updated 2025-01-15 | A Pixel 6 or later (model not named), on-device rail monitor, 30-second sessions. Total and sums are my arithmetic. Different chip: Fold 7 shares will differ |
| cpu-heat-20 | The same studio's CPU-side fixes and their result | "Changing the CPU core scheduling strategy and adjusting priority of different threads to reduce the workload of big cores"; "Pre-compiling the PSO ... to reduce the runtime shader compiling workload of CPU"; total "from 3233mW ... to 2920mW" (9.68 %) | vendor-statement | same as 19 | 2025-01-15 | The gain is for four changes together (two CPU, two GPU) |
| cpu-heat-21 | Rail monitors are a Pixel feature | "ODPM data is currently only available for Pixel 6 and higher devices"; Perfetto: "This hardware is not yet available on most production phones" | read-in-source-or-docs | same as 19 ; https://perfetto.dev/docs/data-sources/battery-counters | 2025-01-15 ; undated, read 2026-12-04 | Android and Perfetto documentation. Nothing found about any Samsung phone |
| cpu-heat-22 | GTA V under translation used about four busy cores, with no thread filling one | Main thread 74-78 % of a core, render thread 49-59 %, one worker in a sleep loop 42-49 %, whole CPU about 380-400 % of one core, GPU 40-60 % busy | measured-other-device | `research/fps/04-gta-v-in-gamenative.md`, section 2 | 10 October 2026 | AYN Thor (Snapdragon 8 Gen 2, fan), GameNative 1.3.0, Legacy at 1280x720 all Low, uncapped at 42 to 57 fps, TSO off. The clocks during the profile are not recorded |
| cpu-heat-23 | Where Banana Native used the CPU in the 1 December log | One compile thread: 51.98 of 178.09 CPU-seconds (29 %) by the first pause, then 98-99 % of a core; process 1.6 cores in the steady scene. Menus: replay and encoder threads about 1.7 and 1.6 ms of core time a frame, 10 % of one core at 30 fps | measured-fold7 | report 12, evidence L4-1 and L4-6 | 1 December 2026 | Hot phone (thermal status 4), CPU caps 960 to 1,996 MHz |
| cpu-heat-24 | In the logged heavy frame the two frame threads needed about 98 ms of core time at about 2 GHz, so at that clamp the CPU alone limits the scene to about 19 to 22 fps | "replay thread on a core 45.8 ms ... encoder on a core 52.5 ms" at caps 1996/1958 MHz. 1000 / 52.5 = 19 fps, 1000 / 45.8 = 22 fps. For 33.3 ms the replay thread needs 45.8 / 33.3 x 2.0 = 2.75 GHz and the encoder 3.15 GHz | inferred | log lines quoted in report 12, evidence W5-7 | 1 December 2026 | Fold 7, throttled and swapping, one frame sample: the per-frame cost on a cool phone may be lower. Linear scaling with clock is assumed |
| cpu-heat-25 | Same game, same chip, another device: about 2 GHz gave 20 to 24 fps | "let the replay's CPU drop to 1996 MHz and OoT ran at 20-24 fps in 6 of 6 with the GPU at full clock" | measured-same-soc | runner notes quoted in report 12, evidence W5-3 and W4-5 | not dated in the repo | AYN Odin 3, fan-cooled. Agrees with 24: 42 to 50 ms a frame on the slowest thread at 2 GHz |
| cpu-heat-26 | Moving one worker thread onto the prime cores heated a same-chip handheld for no gain | 52.1 against 51.5 fps and +9 °C in DOOM 2016 | measured-same-soc | `research/fps/04-gta-v-in-gamenative.md`, section 5, row "Processor Affinity" | 2026 | AYN Odin 3, GameNative; one comparison |
| cpu-heat-27 | A Samsung owner reports that Game Booster's balanced mode keeps the CPU clock low and performance mode boosts it | GOS 4.2.00.3, One UI 8 beta 4: balanced mode, CPU "대부분 900~1100MHz", GPU 220~604 MHz by load; "성능 모드는 여전히 CPU클럭이 부스팅되서 비추천합니다"; Wuthering Waves at full options held 50-60 FPS for over an hour in a 28 °C room; frame interpolation made the CPU clock jump | community-report | https://community.samsung.com/kr/conversations/galaxy/oneui-8-4%EC%B0%A8-%EB%B2%A0%ED%83%80-%EC%8A%A4%EC%BC%80%EC%A4%84%EB%9F%AC-%EC%99%84%EB%B2%BD%ED%95%98%EB%84%A4%EC%9A%94/r1_34490377 | 2025-08-05 | Phone model not stated (the GPU steps quoted are close to the Adreno 830's 222 and 607 MHz, my observation). A game Samsung knows, not a sideloaded runner |
| cpu-heat-28 | What `time_in_state` holds | "<frequency> <time>" per line; "usertime units here is 10mS" | read-in-source-or-docs | https://docs.kernel.org/cpu-freq/cpufreq-stats.html | undated, read 2026-12-04 | Linux. It is time the cluster spent at each clock, busy or idle (my reading: the page does not exclude idle time), so it needs per-CPU busy time beside it |
| cpu-heat-29 | Android 16 policy lets every process, the adb shell included, read the CPU sysfs tree | `r_dir_file(domain, sysfs_devices_system_cpu)`; `genfscon sysfs /devices/system/cpu u:object_r:sysfs_devices_system_cpu:s0` | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_system_sepolicy/lineage-23.0/private/domain.te (line 205) ; .../private/genfs_contexts (line 126) | branch lineage-23.0, read 2026-12-04 | LineageOS's copy of the Android 16 system policy. Covers `cpufreq/policy*/scaling_cur_freq`, `scaling_max_freq`, `stats/time_in_state`. Samsung's policy was not read; the runner already reads the caps on this Fold 7 from inside the app |
| cpu-heat-30 | The adb shell may read any process's `/proc/<pid>` files and `/proc/stat` | `allow shell domain:dir { search open read getattr };` `allow shell domain:{ file lnk_file } { open read getattr };` and a list with `proc_stat`, `proc_loadavg`, `proc_interrupts` | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_system_sepolicy/lineage-23.0/private/shell.te (lines 389-417) | read 2026-12-04 | Same caveat as 29. So per-thread CPU time of a non-debuggable app is readable from the shell: untested on the Fold 7 |
| cpu-heat-31 | The per-thread fields | `/proc/<pid>/task/<tid>/stat`: "(14) utime", "(15) stime ... measured in clock ticks", "(39) processor ... CPU number last executed on". `/proc/<pid>/schedstat`: "time spent on the cpu (in nanoseconds)", "time spent waiting on a runqueue" | read-in-source-or-docs | https://man7.org/linux/man-pages/man5/proc_pid_stat.5.html ; https://docs.kernel.org/scheduler/sched-stats.html | undated, read 2026-12-04 | Linux. Whether Samsung's kernel builds in schedstat is unknown |
| cpu-heat-32 | No shell rule was found for the per-UID CPU files or for thermal sysfs | `/proc/uid_cputime/show_uid_stat` (`proc_uid_cputime_showstat`), `/proc/uid_time_in_state`, `sysfs_thermal`: no match in `shell.te` or `domain.te` | read-in-source-or-docs | same files as 29, 30 | read 2026-12-04 | Absence in two files, not a proof of denial. Report 12 (W3-6) records S25 users reading `cooling_device` `cur_state` over adb, so Samsung's policy may be wider. Use `dumpsys` routes first |
| cpu-heat-33 | The shell cannot pin another app's threads; an app can pin its own | `sched_setaffinity`: "EPERM ... The caller needs an effective user ID equal to the real user ID or effective user ID of the thread identified by pid, or it must possess the CAP_SYS_NICE capability" | read-in-source-or-docs | https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html | undated, read 2026-12-04 | Linux. So affinity has to come from inside the app: `DM_VK_AFF_ALL` in Banana Native, the container's **Processor Affinity** in GameNative. Whether One UI then keeps the mask is untested (report 12, L4-10) |
| cpu-heat-34 | What `dumpsys thermalservice` prints on Android 16 | "Cached temperatures:", "Current temperatures from HAL:", "Current cooling devices from HAL:", "Temperature static thresholds from HAL:", "Temperature headroom thresholds:"; temperature types include CPU, GPU, BATTERY, SKIN, SOC, NPU, DISPLAY, MODEM | read-in-source-or-docs | https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java (lines 822-956) | branch android16-release, read 2026-12-04 | AOSP. Which sensors and cooling devices Samsung's HAL reports on the Fold 7 is unread (open item 1 in `research/STATE.md`) |
| cpu-heat-35 | Sensor and cooling-device names in the reference device tree | Zones `cpu-0-0-0` to `cpu-0-5-1` (six performance cores, two sensors each), `cpu-1-0-0` to `cpu-1-1-1` (prime), `cpuss-0-0`, `cpuss-1-1`, `gpuss-0` to `gpuss-4`, `ddr`; cooling devices `thermal-pause-1` ..., `cpu-hotplug0` ... | read-in-source-or-docs | same file as 18 | read 2026-12-04 | Reference tree; Samsung may rename or hide them |
| cpu-heat-36 | `dumpsys batterystats` has options that print the power profile and CPU statistics | "--cpu: dump cpu stats for debugging purpose"; "--power-profile: dump the power profile constants"; "--usage: write battery usage stats" with "--model power-profile: use the power profile model"; "--sample" behind a flag | read-in-source-or-docs | https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/am/BatteryStatsService.java (lines 3034-3062, 3329-3358) | read 2026-12-04 | AOSP Android 16. Output on One UI 8 untested on the Fold 7 |
| cpu-heat-37 | Android 16 takes per-app CPU time at each clock from an eBPF counter, and collects nothing when the kernel lacks it | `#include <cputimeinstate.h>`, `android::bpf::getUidsUpdatedCpuFreqTimes`; in the collector: `if (!mIsPerUidTimeInStateSupported) { return null; }` | read-in-source-or-docs | .../android16-release/services/core/jni/com_android_server_power_stats_CpuPowerStatsCollector.cpp (lines 19-99) ; .../services/core/java/com/android/server/power/stats/CpuPowerStatsCollector.java (lines 116, 330) | read 2026-12-04 | AOSP. In which Android release the eBPF counter replaced `/proc/uid_time_in_state` was not established in this session |
| cpu-heat-38 | How Android turns CPU time into estimated power | Three parts: "CPU consumes some power when it's on - no matter which cores are running"; "every cluster consumes some power when any of its cores are running"; "additional power is consumed depending on the frequency scaling" step, times the time at that step. Where CPU-cluster rails exist the measured energy is spread over the same brackets instead | read-in-source-or-docs | .../android16-release/services/core/java/com/android/server/power/stats/processor/CpuPowerStatsProcessor.java (lines 236-253, 359-384) | read 2026-12-04 | AOSP |
| cpu-heat-39 | The power profile is the maker's own table, in milliamps at the battery, and the stock file is a placeholder | "power profile values are given in current (amps)"; `cpu.active`: "Set the max speed in the kernel to each of the allowed speeds and peg the CPU at that speed"; stock file: "The default values are deliberately incorrect values. OEM's must measure and provide actual values" | read-in-source-or-docs | https://source.android.com/docs/core/power/values ; .../android16-release/core/res/res/xml/power_profile.xml (lines 20-29) | undated ; read 2026-12-04 | AOSP. Whether Samsung's Fold 7 profile holds measured per-step values is unknown: `--power-profile` shows it |
| cpu-heat-40 | Android's list of energy-consumer types has a CPU-cluster entry and no GPU entry | `enum EnergyConsumerType { OTHER, BLUETOOTH, CPU_CLUSTER, DISPLAY, GNSS, MOBILE_RADIO, WIFI, CAMERA, }` | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_hardware_interfaces/lineage-23.0/power/stats/aidl/android/hardware/power/stats/EnergyConsumerType.aidl | branch lineage-23.0, read 2026-12-04 | LineageOS's copy of the AOSP interface. A GPU consumer, where a phone has one, is a maker-named entry of type OTHER (my reading) |
| cpu-heat-41 | `dumpsys powerstats` lists what the phone's power HAL offers, and a HAL without measuring hardware offers nothing | Dump headings: "available PowerEntities", "available Channels", "available EnergyConsumers". Docs: "If you implement IPowerStats.hal without power-monitoring hardware, getRailInfo(), getEnergyData(), and streamEnergyData() return NOT_SUPPORTED" | read-in-source-or-docs | .../android16-release/services/core/java/com/android/server/powerstats/PowerStatsService.java (lines 239-276) ; https://source.android.com/docs/core/power/power-stats-hal | read 2026-12-04 ; undated | AOSP. Not tried on any Samsung phone in anything read |
| cpu-heat-42 | Android 16 adds CPU and GPU headroom queries for apps | `getCpuHeadroom`: "Each valid value ranges from [0, 100], where 0 indicates no more cpu resources can be granted"; `Float.NaN` when "temporarily unavailable ... or not enough user CPU workload"; `UnsupportedOperationException` "if the API is unsupported"; it "can also be used with the thermal status and headroom to determine if reducing the CPU bound workload can help reduce the device temperature" | read-in-source-or-docs | https://developer.android.com/reference/android/os/health/SystemHealthManager | API level 36, read 2026-12-04 | Android documentation. It is a share of capacity, not watts |
| cpu-heat-43 | The adb shell can see whether the phone supports those queries, and the current device-wide values | `dumpsys performance_hint` prints "CPU Headroom Supported: ", then "CPU headroom: " with the global value (or "N/A"), and the same two lines for GPU | read-in-source-or-docs | .../android16-release/services/core/java/com/android/server/power/hint/HintManagerService.java (lines 1872-1905) | read 2026-12-04 | AOSP Android 16. `kit/f7kit/doctor.py` already saves the first 200 lines of this dump, so an existing doctor file may already answer it. Untested on the Fold 7 |
| cpu-heat-44 | The Fold 7 reported hint sessions and the power-efficiency mode, and no automatic CPU or GPU timing | "sessions 1, power efficiency 1, surface binding 0, graphics pipeline 0, auto CPU 0, auto GPU 0" | measured-fold7 | report 12, evidence W4-7 | 1 December 2026 | The app's own query in the session log. Headroom support was not queried |
| cpu-heat-45 | The kernel's own per-clock energy table (the scheduler's energy model) is not readable from a user-build shell | The table sits in debugfs | unverified-lead | https://docs.kernel.org/power/energy-model.html (opened; the passage on debugfs was not in the part read) | read 2026-12-04 | From memory, not confirmed in this session |
| cpu-heat-46 | Google's thermal guidance names moving to smaller cores as a first response | "the game can shift to smaller cores, reduce the frame rate, or lower fidelity" | read-in-source-or-docs | https://developer.android.com/games/optimize/adpf/thermal | undated, read 2026-12-04 | Android documentation. This chip has no small cores; the nearest move is prime to performance (claim 08) |
| cpu-heat-47 | FEX's developers call memory-model emulation their largest cost | "The biggest performance hit with FEX's x86 emulation has always been emulating the memory model of x86"; "emulating x86's memory model can have near a 10x performance hit"; vector TSO "has a HUGE performance impact even on latest generation hardware"; FEAT_LRCPC3: "No hardware today supports this extension" | vendor-statement | https://fex-emu.com/FEX-2404/ | April 2024 release notes | FEX project. No figure for Oryon cores, and no power figure, was found anywhere |
| cpu-heat-48 | TSO on cost about 8 % of frame rate in GTA V on the one device that tried both | 52.5 fps on against 57.1 off; at a fixed 30 cap that is about 9 % more CPU time for the same frames (57.1 / 52.5), roughly 0.1 W at the clamp | measured-other-device | `research/fps/04-gta-v-in-gamenative.md`, section 5 | October 2026 | AYN Thor (Snapdragon 8 Gen 2), one run each, inside the 10 % run spread. The watt figure is my inference from 54 |
| cpu-heat-49 | NTSYNC waits sleep in the kernel | "It exists because implementation in user-space, using existing tools, cannot match Windows performance while offering accurate semantics"; with no timeout "the function will sleep until an object is signaled" | read-in-source-or-docs | https://docs.kernel.org/userspace-api/ntsync.html | undated, read 2026-12-04 | Linux. Turning it off cost 62 % of frame rate on a Xiaomi 17T Pro (`research/fps/04-gta-v-in-gamenative.md`). No power comparison of ntsync against esync or fsync was found |
| cpu-heat-50 | A sleep throttle cut one render thread's CPU by a fifth of a core at a locked frame rate | `WINE_SLEEP0_THROTTLE=100,50`: 64.0 % to 42.8 % of a core at a locked 60 fps. 0.21 core is about 0.10 W on a performance core at 2.0 GHz, 0.18 W on a prime core at 1.96 GHz, 0.3 W or more at 3.3 GHz | measured-same-soc | `research/fps/04-gta-v-in-gamenative.md`, section 5 | 2026 | AYN Odin 3, another game, one launch each; the watts are my inference from 04 and 05 |
| cpu-heat-51 | The sleep-loop worker seen in GTA V is worth about 0.2 to 0.4 W if it behaves the same on this chip | 42-49 % of a core: 0.19 to 0.22 W on a performance core at 2.0 GHz, 0.36 to 0.42 W on a prime core | inferred | from 04, 05, 22 | - | Thor profile; whether the loop exists under Proton 11 on the Fold 7 is unknown |
| cpu-heat-52 | Banana Native's own threads sleep rather than spin; the spin that is left is small | Encoder and replay threads wait at most 200 µs when their ring empties; `DM_VK_ENC_SPIN=0` is worth "about 3 % of one core in menus": 0.01 to 0.03 W by claims 04 and 05 | inferred | report 12, evidence L4-8 | 1 December 2026 | Fold 7 log and runner source; the watts are mine |
| cpu-heat-53 | Estimated split of an Ocarina frame budget on the Fold 7 | Menus and light scenes at 30 fps: CPU 0.1 to 0.5 W, GPU under 0.2 W in menus, total 1.2 to 1.9 W. Heavy outdoor scene held to 20 fps at the 2.0 GHz clamp: CPU 1.0 to 1.8 W, GPU 1.4 to 2.7 W, base 0.9 to 1.2 W, total 3.3 to 5.7 W; CPU share 20 to 44 %. The same scene at 30 fps with free clocks: CPU 2.2 to 3.9 W, GPU 6 to 8 W | inferred | from 04, 05, 23, 24 ; GPU and base figures from `research/12-fold7-heat-fix/07-power-budget.md`, section 4 | - | Working in table D. Every input is an estimate or from a hot session |
| cpu-heat-54 | Estimated split of a GTA V frame budget at a 30 cap on the Fold 7 | CPU 1.0 to 1.7 W with clocks near 2 GHz, 1.6 to 3.3 W with free clocks; GPU 0.3 to 1.4 W; base 0.9 to 1.2 W; total 2.2 to 4.3 W (clamped) or 2.8 to 5.9 W (free); CPU share 28 to 59 % | inferred | from 04, 05, 07, 22 ; GPU figures scaled from report 12 | - | Rests on a Snapdragon 8 Gen 2 profile whose clocks are unknown; treat as an order of magnitude |
| cpu-heat-55 | What the background compile thread costs | One compile thread at the 2.0 GHz clamp: 0.45 W (performance core) to 0.85 W (prime core), 10 to 19 % of a 4.5 W budget, for as long as the list is unfinished. Four threads at free clocks: 6 W or more (4 x 1.5) | inferred | from 04, 05, 23 ; four-thread case as in report 12, W5-11 | - | In the logged session short memory left one compile at a time and the list never finished |
| cpu-heat-56 | The clamp also caps CPU heat | Every core fully busy at 1,996 / 1,958 MHz: 6 x 0.45 + 2 x 0.85 = 4.4 W above base. The same eight cores at free clocks: 16.5 to 17 W whole phone | inferred | from 04, 05, 13 | - | So under the clamp the CPU alone can still fill the whole budget, but cannot overshoot it many times over |
| cpu-heat-57 | What the kit reads from the CPU today | `f7 bench` samples `scaling_cur_freq` per cluster with thermal, battery and GPU readings; `f7 doctor` reads `related_cpus`, `cpuinfo_max_freq`, `cpu_capacity` and `dumpsys performance_hint`. Neither reads `scaling_max_freq`, `time_in_state` or per-thread CPU time | read-in-source-or-docs | `kit/f7kit/bench.py` (lines 52-56), `kit/f7kit/doctor.py` (lines 35-49) | repository, 4 December 2026 | - |
| cpu-heat-58 | Dolphin: no CPU power figure was found | Search summaries say Dolphin splits work over two threads (console CPU and DSP; GPU) and keeps that mode on by default on Android | unverified-lead | search summaries of forums.dolphin-emu.org and Android Authority (pages not opened: HTTP 403 and time-outs) | - | By claims 04 and 05, two busy threads cost 0.9 to 1.7 W at about 2 GHz and 3 to 9 W at top clocks; nothing measured |

## Verbatim quotes

- Tuner's table, performance cores: "mix2 6t / 频率 整机功耗 / ... 1996800 3.7w / 2227200 4.2w / 2400000 4.8w / 2745600 5.7w / 2918400 7.2w / 3072000 8.8w+ / 3321600 10w+".
- Same file, its own note under that table: "6c x 748800 和 4c x 1152000 性能接近，功耗后者还略低一丝" (six cores at 748 MHz and four at 1,152 MHz perform about the same, the latter using slightly less power).
- Same file, prime cores: "1958400 2.7w ... 2438400 3.5w ... 3513600 6.5w / 3801600 8.3w / 4089600 10w".
- Reference device tree, CPU0: "capacity-dmips-mhz = <1792>; dynamic-power-coefficient = <238>;". CPU6: "capacity-dmips-mhz = <1894>; dynamic-power-coefficient = <588>;".
- Linux binding: "Pdyn = dynamic-power-coefficient * V^2 * f where voltage is in V, frequency is in MHz."
- Beebom: "the A18 Pro delivers around 10% better performance than the Snapdragon 8 Elite while drawing only 6.6W. SD 8 Elite consumed close to 7.6W."
- Beebom: "the Snapdragon 8 Elite goes even further, consuming up to 17W ... gaining over 10,000 points on Geekbench. And under 10W, the Snapdragon 8 Elite scores around 9,000 points."
- Android developer story: "power.rail.cpu.big High 30 Low 474.158mW 14.70% power.rail.cpu.mid High 30 Low 470.916mW 14.60% power.rail.cpu.little High 30 Low 438.662mW 13.60% power.rail.gpu High 30 Low 346.761mW 10.70%".
- Same page: "ODPM data is currently only available for Pixel 6 and higher devices, but improvements can be seen on all Android devices through other metrics including CPU Usage, GPU Usage and Batterystats."
- Android 16 shell policy: "allow shell domain:dir { search open read getattr }; allow shell domain:{ file lnk_file } { open read getattr };".
- Android 16 domain policy: "# Lots of processes access current CPU information / r_dir_file(domain, sysfs_devices_system_cpu)".
- BatteryStatsService help text: "--power-profile: dump the power profile constants".
- HintManagerService dump: `pw.println("CPU Headroom Supported: " + mSupportInfo.headroom.isCpuSupported);`.
- Samsung community post: "게임 부스터에서 균형 모드 설정시 기존에 급발진 하던 CPU클럭이 타 제조사들 처럼 대부분 900~1100MHz를 유지하며 GPU클럭은 220~604MHz까지 부하에 따라 자동으로 조절해주네요. (성능 모드는 여전히 CPU클럭이 부스팅되서 비추천합니다.)"
- Android thermal guidance: "For example, the game can shift to smaller cores, reduce the frame rate, or lower fidelity."
- FEX 2404: "Even with this set of extensions, emulating x86's memory model can have near a 10x performance hit."

## Measurement and working tables

### A. One busy core, by clock (inferred from the tuner's table, base 1.0 W)

| Clock | Performance core, added W | nJ per cycle | Prime core, added W | nJ per cycle |
| --- | --- | --- | --- | --- |
| about 1.0 GHz | 0.15 (960 MHz) | 0.16 | 0.20 (1,018 MHz) | 0.20 |
| about 1.4 GHz | 0.25 (1,363 MHz) | 0.18 | 0.45 (1,402 MHz) | 0.32 |
| about 2.0 GHz, Samsung's apparent clamp | 0.45 (1,997 MHz) | 0.225 | 0.85 (1,958 MHz) | 0.43 |
| about 2.4 GHz | 0.63 (2,400 MHz) | 0.26 | 1.25 (2,438 MHz) | 0.51 |
| about 2.8 GHz | 0.78 (2,746 MHz) | 0.29 | 1.60 (2,842 MHz) | 0.56 |
| about 3.0 GHz | 1.3 or more (3,072 MHz) | 0.42 or more | 1.90 (3,072 MHz) | 0.62 |
| about 3.4 GHz | 1.5 or more (3,322 MHz) | 0.45 or more | 2.75 (3,514 MHz) | 0.78 |
| about 4.1 GHz | not a step | - | 4.50 (4,090 MHz) | 1.10 |
| top clock, single-core benchmark | - | - | 5.9 to 6.6 (claim 12) | about 1.4 to 1.5 at 4.32 GHz |

How to read it: watts are what one fully busy core adds to the phone's battery draw. A thread that is busy 40 % of the time costs about 40 % of the figure. The table comes from a standard 8 Elite of unknown model; the Fold 7's "for Galaxy" part adds a 4.47 GHz prime step and a 3.53 GHz performance step (Fold 7 log, report 12, L4-10), for which no power figure exists.

Two answers fall out of the table:

- **Prime at 2.4 GHz or performance at 2.75 GHz for the replay thread?** (An open question in report 12, evidence W5.) Work is clock times capacity: 2,438 x 1,894 = 4.62 million against 2,746 x 1,792 = 4.92 million. The performance core does 6 % more work for 0.78 W against 1.25 W. By this table the performance core wins by about 0.5 W.
- **Is 3 GHz worth it?** From 2.0 to 2.9 GHz a performance core gives 46 % more work for 2.3 times the power. From 2.9 to 3.3 GHz it gives 14 % more for at least 45 % more.

### B. Device-tree model against the tuner's table (inferred)

| Core and clock | Tuner-derived W | Voltage the model would need | Model at 0.7 V | Model at 1.0 V |
| --- | --- | --- | --- | --- |
| Performance, 1,996.8 MHz | 0.45 | 0.97 V | 0.23 W | 0.48 W |
| Performance, 3,321.6 MHz | 1.5 or more | 1.38 V or more | 0.39 W | 0.79 W |
| Prime, 1,958.4 MHz | 0.85 | 0.86 V | 0.56 W | 1.15 W |
| Prime, 4,089.6 MHz | 4.5 | 1.37 V | 1.18 W | 2.40 W |

Working: model watts = coefficient x V² x MHz / 1,000,000, for example 238 x 0.49 x 1,996.8 = 0.23 W. The 0.7 V and 1.0 V columns are illustrations only: the chip's real voltage at each step was not found. The point of the table is that no single believable voltage makes the two sources agree at both ends, so the tuner's increments must include power outside the core (memory, shared logic, leakage, regulator loss). For heat in the phone that is the right thing to count.

### C. What an unrooted adb shell can read (Android 16 source; all untested on the Fold 7 unless marked)

| Reading | Command or file | Allowed by | What it gives | Limit |
| --- | --- | --- | --- | --- |
| Clock now and ceiling, per cluster | `/sys/devices/system/cpu/cpufreq/policy*/scaling_cur_freq`, `scaling_max_freq`, `cpuinfo_max_freq` | claim 29 | Clamp against free clocks | The kit's bench reads only `scaling_cur_freq`. The app reads the caps on this Fold 7 already (measured-fold7, from inside the app) |
| Time at each clock | `.../policy*/stats/time_in_state` | claims 28, 29 | The clock mix over a run, in 10 ms units | Per cluster, includes idle time; needs the kernel's cpufreq-stats option |
| Busy time per CPU | `/proc/stat` | claim 30 | Busy share of CPUs 0-5 and 6-7 | Whole phone, not per app |
| CPU time per thread, and the CPU it last ran on | `/proc/<pid>/task/*/stat` fields 14, 15, 39; `schedstat` | claims 30, 31 | Core-seconds per thread, prime or performance | Field 39 is a snapshot; sample it often |
| Temperatures and cooling devices | `dumpsys thermalservice` | claim 34 | CPU, GPU, SKIN sensors; cooling-device states; thresholds | Samsung's HAL decides which appear |
| Power profile | `dumpsys batterystats --power-profile` | claim 36 | Samsung's own mA per cluster and clock step, if it filled them in | May be placeholders (claim 39) |
| Per-app CPU estimate | `dumpsys batterystats --cpu`, `--usage`, or `dumpsys batterystats <package>` after `--reset` | claims 36-38 | Android's own CPU mAh estimate for the app | Only as good as the profile; no accuracy study was found |
| Rails | `dumpsys powerstats` | claim 41 | Measured energy per rail where the hardware exists | Documented for Pixel 6 and later only |
| CPU and GPU headroom | `dumpsys performance_hint` | claim 43 | Supported or not; device-wide value 0 to 100 | A capacity share, not watts |
| Pin a thread | `taskset` from the shell | claim 33 | Nothing: not permitted for another app's threads | Use the app's own switch |

### D. Worked estimates (inferred; every input labelled)

Inputs:

| Input | Value | Label |
| --- | --- | --- |
| Base: screen at moderate brightness, radios, audio, idle chip | 0.9 W (report 12) to 1.2 W (`research/fps/notes/gap-power-budget.md`) | inferred from measured-fold7-other runtimes (Notebookcheck's review unit) |
| One busy performance core at 2.0 GHz / prime core at 1.96 GHz | 0.45 W / 0.85 W | inferred from a community table, same chip, device unknown |
| Ocarina heavy frame: replay 45.8 ms and encoder 52.5 ms of core time at caps 1,996 / 1,958 MHz | 98.3 ms a frame | measured-fold7, hot and swapping |
| Ocarina other threads in a heavy scene | 0.15 to 0.25 core (1.6 cores, less one compile core, less 0.37 to 0.45 for the two frame threads) | measured-fold7, at 3 to 5 fps |
| Ocarina GPU and memory at a 20 cap outdoors / at 30 fps as rendered today | 1.4 to 2.7 W / 6 to 8 W | inferred, report 12 |
| GTA V busy cores, uncapped at about 50 fps | 3.8 to 4.0 | measured-other-device (Snapdragon 8 Gen 2) |
| GTA V GPU at a 30 cap, 1280x720 Low | 0.3 to 1.4 W | inferred: between report 12's figures for menus and for the 443 to 525 MHz steps |

Ocarina:

| Case | CPU working | CPU W | GPU W | Base W | Total W | CPU share |
| --- | --- | --- | --- | --- | --- | --- |
| Menus, title, light scenes, 30 cap | Frame threads 0.10 core (0.05 to 0.09 W); other threads unknown, capped here at one core-equivalent on a performance core | 0.1 to 0.5 | under 0.2 (menus; light 3D rooms unknown) | 0.9 to 1.2 | 1.2 to 1.9 | 5 to 40 % |
| Heavy outdoor scene, 20 fps, 2.0 GHz clamp | At 20 fps the frame threads need 98.3 ms of each 50 ms: 1.97 cores. Plus 0.15 to 0.25 core. All on performance cores: 2.2 x 0.45 = 1.0 W. Frame threads on the prime cores: 2 x 0.85 + 0.2 x 0.45 = 1.8 W | 1.0 to 1.8 | 1.4 to 2.7 | 0.9 to 1.2 | 3.3 to 5.7 | 20 to 44 %, about a third |
| The same with the compile thread still running | plus one core: 0.45 to 0.85 W | 1.5 to 2.7 | 1.4 to 2.7 | 0.9 to 1.2 | 3.8 to 6.6 | 27 to 54 % |
| Heavy outdoor scene, 30 fps, clocks free (not reachable if the clamp is real) | Replay at 2.75 GHz, encoder at 3.15 GHz. Performance cores: 0.78 + about 1.35 = 2.1 W. Prime cores: about 1.5 + 2.05 = 3.6 W. Plus 0.1 to 0.3 W for the rest | 2.2 to 3.9 | 6 to 8 | 0.9 to 1.2 | 9 to 13 | 20 to 35 % |

GTA V Legacy, 30 cap, 1280x720, reduced settings:

| Case | CPU working | CPU W | GPU W | Base W | Total W | CPU share |
| --- | --- | --- | --- | --- | --- | --- |
| Clocks near 2 GHz (Samsung clamps GameNative as it appears to clamp Banana Native: unknown) | 3.9 busy cores at about 50 fps scale to 2.3 at 30 fps if all the work follows the frame rate, 2.7 to 2.9 if one core-equivalent (sleep loop, helpers) does not. On performance cores: 2.3 to 2.9 x 0.45 = 1.0 to 1.3 W. With the main and render threads on the prime cores: 0.8 x 0.85 + 1.5 to 2.1 x 0.45 = 1.4 to 1.65 W | 1.0 to 1.7 | 0.3 to 1.4 | 0.9 to 1.2 | 2.2 to 4.3 | 28 to 59 %, about 45 % |
| Clocks free (governor runs the same work near 3 GHz or more part of the time) | Energy per cycle 0.35 to 0.45 against 0.225 nJ: 1.6 to 2 times the row above | 1.6 to 3.3 | 0.3 to 1.4 | 0.9 to 1.2 | 2.8 to 5.9 | 38 to 73 % |

The large assumption in the GTA V rows: an Oryon performance core at 2.0 GHz is taken to do what one of the Thor's cores did at clocks nobody recorded. It could be off by a factor of 1.5 either way. The only cross-check is the Pixel rail data of claim 19: a heavy native game at 30 fps, 3.2 W total, CPU 43 %, GPU 11 %.

What remains unknown, plainly: every CPU watt figure for the Fold 7; whether the 2.0 GHz ceiling exists on a cool phone and for GameNative; which cores the busy threads land on; the per-frame CPU time of an outdoor Ocarina scene on a cool phone; the chip's voltage table; idle and leakage power; GPU watts per clock step; and the CPU cost of FEX on Oryon cores.

## Levers

Ranked by the CPU watts they are expected to save. All without root. The savings are estimates from table A.

| Rank | Lever | How to apply it on the Fold 7 | Expected CPU saving | Grade | Risk |
| --- | --- | --- | --- | --- | --- |
| 1 | Finish shader and pipeline compiles before the timed session | Ocarina: the manual warm-up of report 12, then a cool-down, then play; check the log shows the compile list finished | 0.45 to 0.85 W for as long as one compile thread would have run; 6 W or more if four run at free clocks on a cool phone | inferred | A warm-up heats the phone: it needs its own cool-down before run A |
| 2 | Keep the busy threads off the two prime cores | Ocarina: `DM_VK_AFF_ALL=63` in Extra environment (CPUs 0-5), as an A/B. GTA V: the container's **Processor Affinity** set to cores 0 to 5, as an A/B | About 0.4 W per fully busy thread at the clamp: up to 0.8 W outdoors in Ocarina, 0.3 to 0.4 W in GTA V. Speed cost about 6 % per clock | inferred, with one same-chip measurement pointing the same way (claim 26) | One UI may ignore the mask (untested). If the performance cluster is clamped lower than the prime cluster, frame rate may fall |
| 3 | Cap from the first minute | GameNative **FPS limiter** at 30; Ocarina 30, and 20 before open areas (decisions already in `research/STATE.md`) | CPU time follows the frame rate: about 40 % of the frame-bound CPU against an uncapped 50 fps, 0.4 to 0.7 W at the clamp. More with free clocks, because the governor also drops the clock and energy per cycle falls by up to half | inferred | None new |
| 4 | Leave every boost off | Game Booster's performance mode off for these apps; Keep GPU clock up off; frame generation off while proving a floor | Avoids clocks above 3 GHz, where the same work costs 2 to 5 times the energy (claim 07). One owner reports performance mode and frame interpolation both raise CPU clocks (claim 27) | community-report | Samsung's modes may not apply to a sideloaded app at all |
| 5 | Cut draws and render passes outdoors (Ocarina) | Draw distance Medium or Short, as build 4's Automatic settings does | Passes are 55-62 % of the encoder thread's CPU (report 12, L4-3), so the lever saves CPU as well as GPU: perhaps 0.2 to 0.5 W of the 1.0 to 1.8 W | inferred | Visual range |
| 6 | Stop sleep loops from burning a core (GTA V) | `WINE_SLEEP0_THROTTLE=100,50` in the container's **Environment Variables**, as an A/B at the same cap | 0.1 to 0.2 W at the clamp, 0.3 W or more at free clocks (claims 50, 51) | inferred from a same-chip measurement in another game | The default Wine build may not honour the variable |
| 7 | Keep TSO and ntsync on | Already decided | TSO costs about 0.1 W at a 30 cap (claim 48): not worth the crashes. ntsync off would cost far more CPU | inferred | - |
| 8 | Spin switches in the runner | `DM_VK_ENC_SPIN=0` | 0.01 to 0.03 W | inferred | Not worth a test slot |

## Readings to take once, on a cool phone

Take them unplugged over wireless adb, phone at thermal status 0. None needs root. Each is untested on the Fold 7; if a command prints "Permission denied", note it and go on.

1. **Core map, governor and steps** (answers the "cpufreq core numbering" item in `research/STATE.md`):

   ```sh
   adb shell 'for p in /sys/devices/system/cpu/cpufreq/policy*; do echo "$p cpus=$(cat $p/related_cpus) gov=$(cat $p/scaling_governor) hw=$(cat $p/cpuinfo_max_freq) max=$(cat $p/scaling_max_freq)"; cat $p/scaling_available_frequencies; done'
   ```

   Expect two lines of clusters: CPUs 0-5 with `hw=3532800` and CPUs 6-7 with `hw=4473600` (from the Fold 7's own log). It decides whether the steps match the tuner's table, so table A can be used as it stands.

2. **Is there a 2.0 GHz ceiling on a cool phone, and for which app?** Read the ceilings before launch, 30 s after the game is in front, and after closing it:

   ```sh
   adb shell 'cat /sys/devices/system/cpu/cpufreq/policy*/scaling_max_freq; dumpsys thermalservice | grep -m 1 "Thermal Status"'
   ```

   Idle, expect the hardware maximum. With Banana Native in front at status 0, `1996800` and `1958400` would confirm the policy clamp; full values would overturn it. Repeat with GameNative: nobody has read it there.

3. **The clock mix over five minutes of play:**

   ```sh
   adb shell 'cat /sys/devices/system/cpu/cpufreq/policy*/stats/time_in_state' > tis-start.txt
   # play five minutes in one scene, cap fixed
   adb shell 'cat /sys/devices/system/cpu/cpufreq/policy*/stats/time_in_state' > tis-end.txt
   ```

   Each line is "clock time", time in 10 ms units. Subtract start from end. Time above 2.0 GHz means the clamp is not holding; most time on the lowest steps means the cap is doing its job.

4. **Which threads burn the CPU, and on which cores:**

   ```sh
   adb shell 'P=$(pidof dev.nxnative.android.f7); cd /proc/$P/task && for t in *; do echo "$t $(cat $t/comm) $(sed "s/.*) //" $t/stat | cut -d" " -f12,13,37)"; done' > threads-1.txt
   ```

   Run it twice, 60 s apart. The three numbers are user ticks, kernel ticks (assumed 100 a second; check with `adb shell getconf CLK_TCK`) and the CPU last used (0-5 performance, 6-7 prime). The difference divided by 6,000 is the share of one core. It decides lever 2: if the two or three busiest threads sit on CPUs 6-7 while the ceiling is near 2 GHz, the affinity A/B is worth a session. For GameNative, find the game's process first with `adb shell ps -A | grep -i -E "gta|wine"`.

5. **Estimated CPU watts** = for each busy thread, its share of a core times the table A figure for the cluster and clock it ran at (from readings 3 and 4). Compare with reading 8.

6. **CPU sensors and cooling devices:** `adb shell dumpsys thermalservice`, cool and right after a session (already open item 1). Look under "Current temperatures from HAL" for CPU-type entries and under "Current cooling devices from HAL" for CPU entries. Cooling states at 0 with low ceilings mean Samsung's software vote, not the kernel.

7. **Three one-line checks:**

   ```sh
   adb shell 'dumpsys performance_hint | grep -i headroom'
   adb shell 'dumpsys powerstats | head -n 60'
   adb shell 'dumpsys batterystats --power-profile | grep -i -E "cpu|cluster"'
   ```

   The first shows "CPU Headroom Supported: true" or "false" (check an existing doctor file first). The second shows whether any rail or energy consumer exists; expect none. The third shows whether Samsung's profile has real per-step CPU values; if every cluster shows the same round numbers, ignore batterystats' estimate.

8. **The differential test, which needs no model.** Same scene, same cap, phone cool, three minutes per arm, `f7 bench --sample-s 1`: arm A as normal, arm B with one CPU lever changed (compile finished against running; `DM_VK_AFF_ALL=63` against unset). The difference in mean `power_w` over minutes 2 and 3 is that lever's watts. Differences under about 0.2 W are inside the battery gauge's noise (`research/fps/notes/gap-power-budget.md`, claim 41); repeat in the order A, B, B, A.

Worth adding to the kit later (not done here): `scaling_max_freq` and a `time_in_state` snapshot in `f7 bench`, and the per-thread reading of step 4 at the start and end of a run.

## Contradictions with the earlier reports

1. **`research/12-fold7-heat-fix/evidence/L4` (L4-6) and report 12's cool profile: "Replay and encoder threads use little CPU at these frame rates."** True at the 3 to 5 fps of the hot session. The same log's per-frame cost (45.8 + 52.5 ms of core time at about 2 GHz) means that at 20 fps both threads are busy nearly all the time: about two full cores, 1.0 to 1.8 W. "Little CPU" does not carry over to a cool phone outdoors.
2. **Report 12, `07-power-budget.md` section 3 and the heat work in general treat 30 fps outdoors as a GPU problem with a CPU footnote.** By claim 24 the CPU clamp alone holds the logged scene to about 19 to 22 fps. Cutting GPU work will not reach 30 fps outdoors unless the per-frame CPU time also falls by about a third or the ceiling is higher on a cool phone. The footnote in section 4 ("the CPU side is bounded too") is right and deserves equal weight.
3. **Report 12, evidence L4-10: `DM_VK_AFF_ALL=63` is "a late A/B".** By claim 08 it is the second-largest CPU lever in the estimate (up to 0.8 W outdoors), and a same-chip handheld measured +9 °C for the opposite move (claim 26). It deserves an early A/B, after run A.
4. **Report 12, evidence W5, open question: "Is a prime core at about 2.5 GHz cheaper than a performance core at about 3 GHz for the replay thread? No published per-core figure."** The tuner's table the same file cites answers it once divided per core: the performance core at 2.75 GHz does slightly more work for about 0.5 W less (table A). Still a community table, not a measurement.
5. **`research/12-fold7-heat-fix/07-power-budget.md` section 2: "a prime core costs roughly 1.75 to 2 times a performance core at the same clock."** Confirmed from the table (1.8 to 2.0), and Qualcomm's own device-tree coefficients say 2.47. The speed side was missing: only 5.7 % more work per clock.
6. **`research/fps/notes/gap-power-budget.md`, claim 34: at a 30 cap the main thread "needs roughly 60% of the work, which by the square law is roughly a third of the power".** The square law holds only if the clock falls with the work. Under a ceiling near 2 GHz the clock is already low and power falls in step with busy time, to about 60 %. The same claim's "6.6 to 6.9 W" for a saturated prime core is one tester's figure; a second tester gives "close to 7.6W".
7. **`research/12-fold7-heat-fix/07-power-budget.md` section 4, case A: CPU 0.5 to 1.0 W in menus.** The logged frame threads use 10 % of one core there, about 0.05 to 0.09 W; even a whole extra core-equivalent of other threads gives 0.5 W. The row's upper half looks high. Small either way.
8. **`research/12-fold7-heat-fix/07-power-budget.md` section 6 lists the readings that replace the estimate: watts, GPU cycles, GPU clock, headroom, cool-down.** No CPU reading is on the list. Readings 2 to 4 above fill that gap.
9. **The brief for this note assumed energy-consumer types named CPU_CLUSTER, GPU and DISPLAY.** Android's list has CPU_CLUSTER and DISPLAY and no GPU type (claim 40).
10. Not contradicted: the cap pairs and the apparent 2.0 GHz ceiling (`research/fps/02-fold-7-heat-power-and-samsung-limits.md`, section 3) stay as that report left them, including its doubt (2,227 MHz was read in one window at thermal status 2). Reading 2 settles it.

## Dead ends

- Geekerwan's per-core SPEC power curves for the 8 Elite: only second-hand summaries were reachable; the video frames with the curves were not. A forum transcription of its SPEC scores (AnandTech) sits behind a browser check.
- SoCPK, Golden Reviewer, and any per-core curve for the "for Galaxy" bin or its 4.47 GHz step: nothing found.
- A low- or middle-clock efficiency comparison of the 8 Elite and the 8 Elite Gen 5: only a reader comment in a search summary.
- Idle or leakage power of this chip, and its voltage at each clock step: not found. The reference device tree holds coefficients, not voltages.
- Samsung's own SM8750 kernel tree (for the Fold 7's coefficients, idle states and thermal trips): the repository listing was refused (HTTP 403 from the API) and two guessed file paths returned 404.
- `android.googlesource.com`: refused by this session's proxy (HTTP 403). AOSP files were read from the `aosp-mirror` GitHub mirror (frameworks/base, branch android16-release) and from LineageOS's lineage-23.0 copies (system/sepolicy, hardware/interfaces). The LineageOS copies can differ from Google's in places.
- Any study of how accurate batterystats' CPU estimate is against a power meter: none found in two searches.
- A CPU-against-GPU power split for any game on a Snapdragon 8 Elite, for any emulator, or for Wine and FEX: none found. The DAC 2014 paper on CPU-GPU power in mobile games (Odroid-XU+E) was opened; the part read has the method, not a split.
- FEX translation overhead in watts, or the cost of TSO on Oryon cores: none found. The Hackaday piece of 19 September 2026 on FEX's memory model gives no figure; the kernel-list post said to cite a 9 % cost of global TSO is blocked by robots.txt.
- Power of a busy-wait frame limiter against a sleeping one (DXVK, MangoHud, Gamescope): no measurement found.
- Whether Samsung implements the power-stats HAL with any rail on any Galaxy: nothing found.
- Samsung's Game Optimizing Service and per-app CPU ceilings on One UI 8 for sideloaded apps: only 2022 coverage and the one community post of claim 27.
- Dolphin on Android, CPU power or clocks: forum pages and Android Authority tests could not be opened (HTTP 403, time-outs, archive refused).
- The open-research search tool returned no results in this session (its engines failed); searches were done with the other web search tool, and pages were then opened one by one.
- Anything dated after 30 November 2026 on this angle: nothing found.

## Open questions

1. Does the Fold 7 hold Banana Native at 1,996 / 1,958 MHz at thermal status 0, and does it do the same to GameNative? (Reading 2.)
2. On which cores do the replay, encoder, compile and (in GTA V) main and render threads run? (Reading 4.)
3. Does One UI keep an affinity mask the app sets on itself, and does moving the frame threads to CPUs 0-5 lower `power_w` at the same frame rate? (Reading 8.)
4. What is the per-frame CPU time of the first outdoor Ocarina scene on a cool phone: near the 98 ms of the hot log, or well under it?
5. Do `time_in_state`, `/proc/<pid>/task/*/stat`, `dumpsys batterystats --power-profile` and `dumpsys powerstats` work from the shell on One UI 8, and does Samsung's power profile hold real per-step values?
6. Does the Fold 7 support Android 16's CPU and GPU headroom queries? (Reading 7, or an existing doctor file.)
7. What are the real watts of one busy core at each step on this phone? A one-thread load pinned from inside an app, at two or three ceilings, read with `power_w`, would replace table A. No tool in the kit does this today.
8. Does the Fold 7's device tree keep the reference coefficients (238 and 588), idle states and CPU trip points?
9. What does a prime core cost at 4.47 GHz, the step only the Galaxy part has?
10. How much CPU power does FEX add for GTA V on Oryon cores against the Thor's profile, and does the sleep-loop worker exist under Proton 11?

## Sources

- helloklf/scheduler, `scene9/9.0/ep/sun/8GEN4` (tuner's power table for the Snapdragon 8 Elite), read 2026-12-04: https://raw.githubusercontent.com/helloklf/scheduler/master/scene9/9.0/ep/sun/8GEN4
- LineageOS, android_kernel_qcom_sm8750-devicetrees, branch lineage-22.2, `qcom/sun.dtsi`, read 2026-12-04: https://raw.githubusercontent.com/LineageOS/android_kernel_qcom_sm8750-devicetrees/lineage-22.2/qcom/sun.dtsi
- Same repository, `qcom/sun-thermal.dtsi`, read 2026-12-04: https://raw.githubusercontent.com/LineageOS/android_kernel_qcom_sm8750-devicetrees/lineage-22.2/qcom/sun-thermal.dtsi
- Same repository, `qcom/sun-walt.dtsi` (opened; holds only the scheduler's cycle-counter node), read 2026-12-04
- Linux kernel, `Documentation/devicetree/bindings/arm/cpus.yaml`, master, read 2026-12-04: https://raw.githubusercontent.com/torvalds/linux/master/Documentation/devicetree/bindings/arm/cpus.yaml
- Linux kernel, `arch/arm64/boot/dts/qcom/sm8750.dtsi`, master (cores are "qcom,oryon"; no power coefficients), read 2026-12-04: https://raw.githubusercontent.com/torvalds/linux/master/arch/arm64/boot/dts/qcom/sm8750.dtsi
- Linux kernel documentation, cpufreq statistics, read 2026-12-04: https://docs.kernel.org/cpu-freq/cpufreq-stats.html
- Linux kernel documentation, energy model, read 2026-12-04: https://docs.kernel.org/power/energy-model.html
- Linux kernel documentation, scheduler statistics, read 2026-12-04: https://docs.kernel.org/scheduler/sched-stats.html
- Linux kernel documentation, NT synchronization primitive driver, read 2026-12-04: https://docs.kernel.org/userspace-api/ntsync.html
- man7.org, proc_pid_stat(5), read 2026-12-04: https://man7.org/linux/man-pages/man5/proc_pid_stat.5.html
- man7.org, sched_setaffinity(2), read 2026-12-04: https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html
- Notebookcheck, Snapdragon 8 Elite CPU efficiency (Geekerwan, AiFei), 2024-10-23: https://www.notebookcheck.net/Snapdragon-8-Elite-fails-to-match-A18-Pro-in-CPU-efficiency-Dimensity-9400-lags-even-further-behind.906617.0.html
- Notebookcheck, Snapdragon 8 Elite Gen 5 efficiency analysis, 2025-09-25: https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-Gen-5-vs-Dimensity-9500-and-Apple-A19-Pro-in-efficiency-analysis.1123883.0.html
- Beebom, Snapdragon 8 Elite against A18 Pro, 2024-10-22 (modified 2025-10-15): https://beebom.com/snapdragon-8-elite-vs-a18-pro/
- Wccftech, Snapdragon 8 Elite Gen 5 power consumption rumour, 2025-09-01: https://wccftech.com/snapdragon-8-elite-gen-5-power-consumption-the-same-as-snapdragon-8-elite/
- Android Developers, "Kuro Games reduces 9.68% power consumption through Android Studio Power Profiler and ODPM for Wuthering Waves", last updated 2025-01-15: https://developer.android.com/stories/games/kuro-powerprofiler
- Android Developers, Power Profiler, read 2026-12-04: https://developer.android.com/studio/profile/power-profiler
- Android Developers, Thermal API (ADPF), read 2026-12-04: https://developer.android.com/games/optimize/adpf/thermal
- Android Developers, SystemHealthManager reference (API level 36), read 2026-12-04: https://developer.android.com/reference/android/os/health/SystemHealthManager
- Android Developers, CpuHeadroomParams reference, read 2026-12-04: https://developer.android.com/reference/android/os/CpuHeadroomParams
- Android Open Source Project, "Measure power values", read 2026-12-04: https://source.android.com/docs/core/power/values
- Android Open Source Project, "Power stats HAL", read 2026-12-04: https://source.android.com/docs/core/power/power-stats-hal
- Perfetto, power data sources, read 2026-12-04: https://perfetto.dev/docs/data-sources/battery-counters
- AOSP frameworks/base (GitHub mirror), branch android16-release, read 2026-12-04, under https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/ : `services/core/java/com/android/server/am/BatteryStatsService.java`; `services/core/java/com/android/server/power/stats/CpuPowerStatsCollector.java`; `services/core/java/com/android/server/power/stats/processor/CpuPowerStatsProcessor.java`; `services/core/jni/com_android_server_power_stats_CpuPowerStatsCollector.cpp`; `services/core/java/com/android/server/powerstats/PowerStatsService.java`; `services/core/java/com/android/server/power/hint/HintManagerService.java`; `services/core/java/com/android/server/power/ThermalManagerService.java`; `core/java/com/android/internal/os/PowerProfile.java`; `core/res/res/xml/power_profile.xml`
- LineageOS, android_system_sepolicy, branch lineage-23.0, `private/shell.te`, `private/domain.te`, `private/genfs_contexts`, read 2026-12-04: https://raw.githubusercontent.com/LineageOS/android_system_sepolicy/lineage-23.0/private/shell.te
- LineageOS, android_hardware_interfaces, branch lineage-23.0, `EnergyConsumerType.aidl`, read 2026-12-04: https://raw.githubusercontent.com/LineageOS/android_hardware_interfaces/lineage-23.0/power/stats/aidl/android/hardware/power/stats/EnergyConsumerType.aidl
- Samsung Members community (Korea), "OneUI 8 4차 베타 스케줄러 완벽하네요", 2025-08-05: https://community.samsung.com/kr/conversations/galaxy/oneui-8-4%EC%B0%A8-%EB%B2%A0%ED%83%80-%EC%8A%A4%EC%BC%80%EC%A4%84%EB%9F%AC-%EC%99%84%EB%B2%BD%ED%95%98%EB%84%A4%EC%9A%94/r1_34490377
- FEX-Emu, FEX 2404 release notes, April 2024: https://fex-emu.com/FEX-2404/
- Hackaday, "Emulating Memory Access: How Hard Can It Be?", 2026-09-19 (no figures): https://hackaday.com/2026/09/19/emulating-memory-access-how-hard-can-it-be/
- Pathania, Jiao, Prakash, Mitra, "Integrated CPU-GPU Power Management for 3D Mobile Games", DAC 2014 (method only in the part read): https://www.comp.nus.edu.sg/~tulika/DAC14.pdf
- Repository: `research/12-fold7-heat-fix/07-power-budget.md`, `01-log-analysis.md`, `05-samsung-settings.md`; `research/12-fold7-heat-fix/evidence/` W3, W4, W5, L4; `research/fps/02-fold-7-heat-power-and-samsung-limits.md`; `research/fps/04-gta-v-in-gamenative.md`; `research/fps/notes/gap-power-budget.md`; `research/STATE.md`; `kit/f7kit/bench.py`, `thermal.py`, `doctor.py`

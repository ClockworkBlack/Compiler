# Evidence L1: The session log of 1 December 2026

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| L1-1 | Heavy scene: frame rate equals GPU busy time (303 ms at 160 MHz = 3.0-3.3 fps; 210 ms at 222 MHz = 4.5-4.6 fps), the two lowest Adreno 830 levels. Linear scaling gives 41-44 ms at 1,100 MHz, so 50 ms needs about 950 MHz. The Odin 3's 28.8 ms (lower vegetation, driver 891.14, Kokiri Forest, clock not stated) is a different driver and view. Test the first GPU number, not the second. | measured | Fold 7 direct | corrected | — |
| L1-2 | Thermal status 4 was read at the first overlay tick (line 123), before the Vulkan device, swapchain and first frame existed, and on all 26 pace lines from 16.7 s to 149.2 s. This session's rendering did not cause it. Android derives the status from skin-temperature sensors; status 4 means 'Platform has done everything to reduce power'. | measured | Fold 7 direct | confirmed | Add a start gate: the launcher reads the thermal status before starting a game and refuses or warns from status 2, with a cool-down hint. Habit until then: start only on a green dot. *Corrected 3 Dec 2026 ([02](../02-start-cool-checklist.md), "The start check" and "Do not go by the dot"; [banana/README.md](../../../banana/README.md), the patch 0014 row; chain D5.24, C5.7):* the warning exists since F7 build 3 (patch 0014: a notice at thermal status 2 or more or headroom 0.85 or more, with "Start anyway" always there). Do not go by the dot: Samsung's 2.0 GHz ceiling for the app is under the dot's red mark, so it is expected to be red even on a cool phone. Start on the start check instead. |
| L1-3 | Pace headroom (0 s): 1.13 for 20 s, 1.09 by 57 s, 1.11 in the scene load, 1.05 by 123 s, then 1.04-1.05 for 26 s. The overlay's 1.16 came from getThermalHeadroom(10), but a first call may return the current value, so a real 1.16 to 1.13 fall is possible. Cooling while playing throttled was slow (0.08 in 107 s); a balance point is not shown. | measured | Fold 7 direct | corrected | — |
| L1-4 | The prewarm never finished. Of 3,469 keys, 1,930 pipelines were made when the user stopped and no completion line was printed. The first 1,670 came from the cache in 3.6 s; then 199 cache misses took 120.8 s (median 453 ms, longest 6.4 s), one at a time, busy about 94 % of the time after 21 s. One prewarm thread used 52 of 178 CPU-seconds by 85 s. | measured | Fold 7 direct | confirmed | Finish prewarm before play: a warm-up run that waits for the 'prewarm: N of M pipeline keys in' line, then a cool-down. In our build, pause prewarm from thermal status 3 and run one thread at status 2. |
| L1-5 | CPU caps: 960/1,017 MHz (27 %/23 % of top; the prime cluster's lowest step) until 42 s and again at 78-92 s, 1,785/1,689 by 57 s, 1,996/1,958 by 123 s. At 1.7-2.0 GHz the replay's CPU side took 75-94 ms a frame in this session (prewarm running, memory short). The same chip ran this game at 20-24 fps at 1,996 MHz in the runner's notes, so the cap alone costs less. | measured | Fold 7 direct | corrected | — |
| L1-6 | The scene load was the hottest stretch: from 66 to 92 s the process averaged 2.6 busy cores, 3 to 5 at first (7.56 s of CPU inside the 1.58 s first 3D frame), read 563 MB of files and uploaded 660 MB of textures while prewarm kept compiling. Only then did headroom rise (1.09 to 1.11), and the CPU caps fell back from 1,785 to 960 MHz. | measured | Fold 7 direct | confirmed | Hold prewarm compiles while a scene loads, and do not judge frame rate in the first 30 s after a load. Expect a clock dip after each load on a warm phone. |
| L1-7 | Memory was short: MemAvailable 4,502 of 15,103 MiB at the first frame, 909 MiB at 72 s; zram in use 625, 3,994, 8,443 MiB; at 131 s the game had 4,421 MiB in swap and 1,145 MiB resident (whether the 7 s away caused that is not measured). Under about 4.6 GiB available our build compiles one pipeline at a time. The game added about 6 GiB after its first frame. | measured | Fold 7 direct | corrected | — |
| L1-8 | A low GPU clock is not always heat: on an Odin 3 the system lowered a userspace cap from the app's ADPF reports (389-525 MHz; pace line '734/1100': first number low, second at the top). Here both numbers read 160 or 222, and the second is the kernel's thermal cap, so this cap was thermal. The earlier run's 525 MHz is thermal if its second number was also 525. | inferred | same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| L1-9 | Pace line: 'CPU MHz a/b' is scaling_cur_freq / scaling_max_freq per policy. 'GPU MHz a/b' is gpuclk / max_gpuclk: a is the running clock under every cap, b only the thermal (or maximum-frequency) cap, the top clock when there is none. The overlay line's CPU pair is cap / top. Clocks, status and headroom are sampled once at the end of each 5 s window; the overlay line prints on a colour change. | read in source | Android general | corrected | — |
| L1-10 | The '[nvn] on-screen' lines print 'thermal -1' and 'brightness -1.00' because the Android host never defines dm_thermal_now and dm_brightness_now (weak defaults; only the iOS front end overrides them), so the 30 fps thermal cap cannot engage on Android. The log holds no temperature in degrees, no charging state, no headroom thresholds and no fold state. The pace, rss and prewarm-completion lines are on by default. | read in source | Android general | confirmed | In our build define both hooks and log battery temperature, plugged state and AThermal_getThermalHeadroomThresholds. Until then capture 'adb shell dumpsys thermalservice' and battery once a minute beside the game log. |
| L1-11 | The log covers about 150 s (2.5 minutes), not 4.5: last pace line at 149.2 s, last audio line 'at 149.7 s'. It ends with 'stopped by the user', no crash or kill. The picture was on the 1080x2520 cover screen until about 129 s, then the window became 2184x1968 (the inner screen: unfolded). At about 85 s the app spent 7 s in the background. | measured | Fold 7 direct | confirmed | Run the proof for 30 full minutes in one screen state (note folded or unfolded), without leaving the app. Two and a half throttled minutes say nothing about a 30-minute hold. |
| L1-12 | The GPU clock floor read 'KGSL 100 % (0)' on every pace line, but cost nothing measurable here: the cap was already the lowest operating point. Boot screens, movie and menus needed 0.4-7.9 ms of GPU a frame at 160 MHz (under 4 % of a full-clock GPU) and held 28-30 fps. The movie used the hardware AV1 decoder; audio took 2-7 % of a core. | measured | Fold 7 direct | confirmed | Set DM_VK_GPU_FLOOR=0 or DM_VK_GPU_FLOOR_AUTO=2 (both live) for the fix, and check on a cool phone that GPU 'now' sits below 'cap' in menus. Leave movie and audio alone. |

## Sources and re-check notes

**L1-1**

- session log:1341 'pace up to frame 1735 (5.2 s): interval 2 100 %; 3.3 fps; GPU busy p50/p90 303.5/305.8 ms … 2667 draws … GPU MHz 160/160'
- session log:1464 '4.6 fps; GPU busy p50/p90 210.7/219.8 ms … 2455 draws … GPU MHz 222/222'
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:194 '"now/cap" MHz of the GPU (KGSL: gpuclk and max_gpuclk in Hz, the cap lowered by thermal limits'
- Banana Native F7 source: dm/games/0400486024DEC000/README.md:354 'The median GPU times were 31.23/28.77/31.23/28.76 ms. The scene was 960x540 with 1280x720 output through SGSR1' (Odin 3, Adreno 830)
- https://github.com/LineageOS/android_kernel_oneplus_sm8750-devicetrees/blob/d77b6851f0db0d2dcf8cae500489316353ee51d6/qcom/graphics/gpu/sun-v2-gpu-pwrlevels.dtsi (Qualcomm file, copyright 2023-2024, fetched 2026-12-02): '/* Low_SVS_D3 */ … qcom,gpu-freq = <160000000>;' and '/* Low_SVS_D2 */ … <222000000>'
- Re-check (corrected): Lines 1297/1341/1359 (303-305 ms, 3.0-3.3 fps, 160/160) and 1444/1464 (209-211 ms, 4.5-4.6 fps, 222/222) re-read; the cited device tree, fetched, has 222 and 160 MHz as the last two levels of all six bins. But README.md:354 gives no clock, driver 891.14 and a Kokiri Forest view; 28.77 ms is its lower-vegetation figure. By the log's own scaling 1,000 MHz gives 49 ms and 700 MHz 69 ms. No web search was possible this run; pages were fetched directly.
  - session log:1297,1341,1359,1444,1464
  - Banana Native F7 source: dm/games/0400486024DEC000/README.md:354 'four alternating 112-frame samples … 30.29/33.36/30.30/33.39 FPS (full/lower/full/lower). The median GPU times were 31.23/28.77/31.23/28.76 ms'
  - Banana Native F7 source: docs/reference/frame-rate.md:578 'GPU busy p50 39 ms against 28 ms (1050 / 734 = 1.43)'
  - https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm8750-devicetrees/d77b6851f0db0d2dcf8cae500489316353ee51d6/qcom/graphics/gpu/sun-v2-gpu-pwrlevels.dtsi (fetched 2026-12-02): '/* Low_SVS_D2 */ … qcom,gpu-freq = <222000000>;' '/* Low_SVS_D3 */ … <160000000>;'

**L1-2**

- session log:123 '[overlay] throttle red: thermal status 4, headroom 1.16, CPU caps (MHz) 960/3532 1017/4473' (the Vulkan device line is 163, frame 1 is line 390 at 11.73 s)
- session log:484 'thermal 4, headroom 1.13; CPU MHz 960/960 1017/1017; GPU MHz 160/160' (first of 26 pace lines, all 'thermal 4')
- https://developer.android.com/reference/android/os/PowerManager (last updated 2026-08-03 UTC): 'THERMAL_STATUS_CRITICAL … Thermal status code: Platform has done everything to reduce power. Constant Value: 4'
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/master/services/core/java/com/android/server/power/ThermalManagerService.java (GitHub copy of AOSP, fetched 2026-12-02, line 339): 'if (t.getType() == Temperature.TYPE_SKIN && t.getStatus() >= newStatus)'
- Re-check (confirmed): Line 123 precedes the game's Vulkan device (163), swapchain (183) and frame 1 (line 390, 11.73 s); Overlay.java:204-211, 324-332 print at the first tick. 26 of 26 pace lines read thermal 4. The PowerManager page (updated 2026-08-03) and AOSP ThermalManagerService (master line 339; android-16.0.0_r1 line 356), both fetched, say what is quoted. The AOSP skin-sensor rule was not checked on One UI 8.
  - session log:123,163,183,390,484-1590
  - https://developer.android.com/reference/android/os/PowerManager (Last updated 2026-08-03 UTC): 'Thermal status code: Platform has done everything to reduce power. Constant Value: 4 (0x00000004)'
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-16.0.0_r1/services/core/java/com/android/server/power/ThermalManagerService.java:356 'if (t.getType() == Temperature.TYPE_SKIN && t.getStatus() >= newStatus) {'

**L1-3**

- session log:712 'headroom 1.13' (36.7 s); :1208 'headroom 1.11; CPU MHz 960/960 1017/1017' (83.5 s); :1444, 1464, 1518, 1546, 1574, 1590 'headroom 1.05 … 1.05 … 1.05 … 1.05 … 1.04 … 1.05'
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:157 'headroom = power.getThermalHeadroom(10);'
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:181 '*headroom = mgr && hr ? hr(mgr, 0)'
- https://developer.android.com/reference/android/os/PowerManager (last updated 2026-08-03 UTC): 'A value of 1.0 indicates that the device is (or will be) throttled at THERMAL_STATUS_SEVERE'
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/master/services/core/java/com/android/server/power/ThermalManagerService.java (fetched 2026-12-02, line 1964): 'private static final float DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f;' (0.01 of headroom = 0.3 °C if Samsung keeps this; not verified on the Fold 7)
- Re-check (corrected): Pace series re-read: exact. But Android's reference and AOSP (android-16.0.0_r1 lines 2058, 2148-2165: fewer than 3 samples, 'Don't try to forecast, just use the latest one we have') return the current value on a first call, and line 123 is the process's first call: 1.16 may be real. The flat last 26 s coincide with the unfold at about 129 s (lines 1466-1478) and with returned clock; six samples do not show a balance.
  - session log:123,484-1590,1466-1478
  - https://developer.android.com/reference/android/os/PowerManager (Last updated 2026-08-03 UTC): 'during this time, no forecasting will occur, and the current headroom will be returned regardless of the value of forecastSeconds'
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-16.0.0_r1/services/core/java/com/android/server/power/ThermalManagerService.java:2058 'private static final int MINIMUM_SAMPLE_COUNT = 3;' and :1881 'INACTIVITY_THRESHOLD_MILLIS = 10000'

**L1-4**

- session log:365 'prewarm: 3469 pipeline keys of earlier runs made ahead on 4 background threads'
- session log:581 '1271 graphics + 399 compute pipelines … 3571 ms creating'; :1413 '95861 ms creating … background compiles 1 at once (by memory, DM_VK_PSO_SLOTS)'; :1585 '(1930 pipelines made this run)'
- session log:654 'took 6395 ms (prewarm) (pipeline cache miss' (first of 199 misses, lines 654-1597, sum 120,752 ms)
- session log:1229 "threads' CPU since the process started 178.09 s (143 threads); busiest: 'vk-prewarm' 51.98 s"
- Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:1303 'prewarm: %u of %u pipeline keys in %.1f s on %d threads' (this line is absent from the log); :662 'if (atomic_fetch_add(&n, 1) < 200)' (the took-line cap)
- Re-check (confirmed): Re-counted: 200 took-lines, 199 misses, 120,752 ms, median 453, longest 6,395 ms; no 'pipeline keys in' line; lines 365, 581, 1413, 1585 as quoted; line 1229 counts per thread id (input_android.c:545-571). Small print: 1,930 is the count at the last cache save and seven more compiles follow; 94 % is wall time inside compiles; the took-line cap of 200 (vka_pso.c:662) was reached on the log's last line.
  - session log:365,497,581,654,1229,1413,1585,1597
  - Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:662,1232,1237,1303
  - Banana Native F7 source: dm/host/android/input_android.c:545-571

**L1-5**

- session log:123 'CPU caps (MHz) 960/3532 1017/4473'; :803 'CPU MHz 1785/1785 1689/1689'; :1444 'CPU MHz 1996/1996 1958/1958'
- session log:1591 "recording 285.0 ms = … (waiting for a command buffer slot's GPU work 194.8 … replay thread on a core 46.6 ms … encoder on a core 61.2 ms"
- Banana Native F7 source: docs/reference/frame-rate.md:580 "let the replay's CPU drop to 1996 MHz and OoT ran at 20-24 fps in 6 of 6 with the GPU at full clock" (Odin 3)
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:52 'the game runs 30 fps with the main cluster at 2.5 GHz or more and drops to 20 fps at the 2.0-2.23 GHz caps'
- Banana Native upstream: wiki/Game-Zelda-Ocarina-of-Time.md:31 'about 2,600 objects drawn a frame at Auto against about 1,400 at Medium in one field walk'
- https://github.com/helloklf/scheduler/blob/ab497b638c046247df13728ce1dfba5c05fb791e/scene9/9.0/ep/sun/8GEN4 (community notes, no date or method, fetched 2026-12-02): '# CPU 0 ~ 5 384000 556800 748800 960000 1152000 …' and for CPU 6-7 '量产: 1017600 1209600 1401600 …' (1,017.6 MHz is the prime cluster's lowest step)
- Re-check (corrected): Caps and the 75-94 ms figures re-computed (pace cost lines 1402-1591); frame-rate.md:580 and the CPU step table (fetched) say what is quoted. But the same-chip note gives 20-24 fps at 1,996 MHz, twice this session's 11-13: here a prewarm thread was compiling and under 1.2 GiB was available. The 2.5 GHz line is another game on another chip (Overlay.java:51-53). The caps fell back to 960/1017 at 78-92 s.
  - session log:123,803,1185,1402,1444,1465,1519,1547,1575,1591
  - Banana Native F7 source: docs/reference/frame-rate.md:580
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:51-53 'On the Honor PNM-N49 (cpu0-5 up to 3.63 GHz, cpu6-7 up to 4.61 GHz)'
  - https://raw.githubusercontent.com/helloklf/scheduler/ab497b638c046247df13728ce1dfba5c05fb791e/scene9/9.0/ep/sun/8GEN4 (fetched 2026-12-02; community notes, no date or method)

**L1-6**

- session log:1004 "frame 1613 (67.92 s) whole frame 1584.5 ms … busiest threads over 1788 ms: '0x105d Optimize' 1674, 'vk-prewarm' 1647, 'vk-replay' 1392 … process CPU 7562.6; page faults 7959 major"
- session log:1000-1275 (60 [longframe] lines, frames 1612-1701: summed process CPU 56,076 ms over 21,724 ms of frames; files read 563.4 MB; texture uploads 660.5 MB; 130,230 major page faults)
- session log:853 'headroom 1.09; CPU MHz 1785/1785 1689/1689' (61.7 s); :1185 'headroom 1.10; CPU MHz 960/960 1017/1017' (77.8 s); :1208 'headroom 1.11' (83.5 s)
- Re-check (confirmed): Sums re-computed from the 60 [longframe] lines of frames 1612-1701: 56,076 ms of CPU over 21,724 ms, 563.4 MB read, 660.5 MB uploaded, 130,230 major faults; line 1004 as quoted. Without the paused 6.95 s frame the load averaged 3.4 cores. Headroom 1.09, 1.10, 1.10, 1.11; caps down to 960/1017 at line 1185. The 0.02 rise is two reading steps, so the measured CPU and GPU work is the firmer evidence.
  - session log:1000-1275,853,961,1131,1185,1208

**L1-7**

- session log:368 'MemTotal 15103 MiB, MemAvailable 4502 MiB'; :384 'swap in use 625 of 20480 MiB (zram)'
- session log:1124 'rss: total 4093 MiB (pss 3997, in swap 1130) … MemAvailable 909 of 15103 MiB, swap in use 3994 of 20480 MiB (zram)'
- session log:1487 'rss: total 1145 MiB (pss 1075, in swap 4421) … guest 424/424/3765 MiB … swap in use 8443 of 20480 MiB (zram)'
- session log:380 'background pipeline compiles: 1 at once (was 1): MemAvailable 4374 MiB'; :1275 'frame 1701 (91.97 s) whole frame 6954.4 ms … page faults 30887 major'
- Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:1231 'Banana Native F7: 4096 (upstream 2048), so on a phone whose other apps hold several GB the extra threads wait'
- Re-check (corrected): All readings confirmed (lines 368, 380, 384, 1124, 1275, 1487; vka_pso.c:922, 1232; vka_psogate.h:18-31). Not shown: that the pause caused the 4.3 GiB (4,421 MiB) in swap (no reading between 72 s and 131 s; 99,343 major faults before the pause). The clock caps stretched the compile too (1.0-1.2 s a pipeline at 960 MHz, 0.6-0.7 s near 2 GHz). The game added about 6 GiB after its first frame, so 8 GiB at the start leaves about 2.
  - session log:368,380,384,714-723,1124,1275,1483,1487,1577-1583
  - Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:922,1232
  - Banana Native F7 source: dm/gfx/vk_android/vka_psogate.h:18-19,31

**L1-8**

- Banana Native F7 source: docs/reference/frame-rate.md:579 'the system caps the GPU from userspace (`/sys/class/kgsl/kgsl-3d0/max_pwrlevel`) … 0.3 ms of GPU against 16.7 ms in a menu walked the cap down to level 9-12 (389-525 MHz) in 5 of 6 runs'
- session log:147 'host DCVS: highest clock only'; :484 'GPU MHz 160/160' (16.7 s); :1359 '3.0 fps … ADPF present period against 33.3 ms … GPU MHz 160/160'
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:162 'H.wd_start(wd, w0); H.wd_total(wd, w - w0);' (each report's total is the wall time between two presents)
- Banana Native upstream: wiki/Game-Zelda-Ocarina-of-Time.md:30 'Keep GPU clock up … Fixes that case; the phone runs warmer in menus'
- Re-check (corrected): Quote confirmed (frame-rate.md:579). Stronger evidence exists: KGSL's max_gpuclk, the pace line's second number, is the clock of max(thermal_pwrlevel, pmqos_max_pwrlevel) and ignores the userspace max_pwrlevel (kgsl_pwrctrl.c max_gpuclk_show, Galaxy S25+ and LineageOS sm8750 trees, fetched; corrected 3 Dec 2026: the first is the S25+ tree, not the S25 Ultra's, see the next line). The Odin's capped line read '734/1100' (frame-rate.md:578). So '160/160' is a thermal cap, and the earlier run can be settled from its second number. The action's test must change accordingly.
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c:532-542 (GitHub copy of Samsung's Galaxy S25+ (pa2q) source, fetched 2026-12-02; corrected 3 Dec 2026: not the S25 Ultra's, as the mirror's name and its root commit `aa4ef59`, 'Import S936NKSU5BYI3 Kernel Source', a Korean S25+ build, show; chain D10.49): 'u32 max_pwrlevel = max_t(u32, READ_ONCE(pwr->thermal_pwrlevel), READ_ONCE(pwr->pmqos_max_pwrlevel));'
  - https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm8750-modules/lineage-23.0/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c:511-521 (fetched 2026-12-02)
  - Banana Native F7 source: docs/reference/frame-rate.md:578-579 '`GPU MHz 734/1100` or lower' … '`thermal_pwrlevel` (0 throughout)'
  - session log:484-1590

**L1-9**

- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:184 'static void pace_cpu(char *b, size_t n) {   // "now/cap" MHz of each cpufreq policy'; :188 'policy%d/scaling_cur_freq'; :194 '"now/cap" MHz of the GPU (KGSL: gpuclk and max_gpuclk in Hz'
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:329 "c.append(' ').append(k.capKHz / 1000).append('/').append(k.maxKHz / 1000)"; :326 'if (level == noted // now - notedAt < 10000) return;'
- session log:768 'CPU MHz 1152/1555 1689/1689' (now under cap); :1401 'GPU busy p50/p90 221.4/353.9 ms … GPU MHz 160/160' (two clocks inside one window)
- Banana Native F7 source: docs/env_switches.tsv:653 'DM_VK_PACE_LOG … `=<ms>` (Android, live, 5000) a `[vk] pace` line every that many ms'
- Re-check (corrected): vka_perf.c:184-208, 259-261 and Overlay.java:142-157, 326-329 read as described; line 768 shows now under cap. Correction: the GPU's second number (max_gpuclk) is only the thermal or maximum-frequency cap and equals the bin's top clock when none is set; a userspace max_pwrlevel cap shows in the first number only (kgsl_pwrctrl.c, fetched; Odin '734/1100'). The overlay's first headroom may be a current value, not a forecast.
  - Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:184-208,259-261
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:142,152,157,326,329
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c:93-120,394-420,532-542 (fetched 2026-12-02)

**L1-10**

- session log:583 'on-screen up to frame 300: 249 frames, dropped 21 (discarded 0), p99 82.87 ms; footprint 2935 MiB; brightness -1.00; thermal -1'
- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043 '__attribute__((weak)) int dm_thermal_now(void) { return -1; }   // Default (Mac); overridden by iOS front_ios.m'; :2040 '__attribute__((weak)) double dm_brightness_now(void) { return -1; }'; :2288 'int th = dm_thermal_now();' then 'if (th >= 2) { … capped = 1;'
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:164 'b.getIntExtra(BatteryManager.EXTRA_TEMPERATURE, Integer.MIN_VALUE)' (shown on screen, never logged)
- Banana Native F7 source: docs/env_switches.tsv:153 'DM_MEM_RSSLOG … (Android, restart, default 60; `0` off)'
- https://developer.android.com/ndk/reference/group/thermal (last updated 2026-08-27 UTC): 'AThermal_getThermalHeadroomThresholds … Gets the thermal headroom thresholds for all available thermal status.'
- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/master/services/core/java/com/android/server/power/ThermalManagerService.java (fetched 2026-12-02, lines 815-829): 'pw.println("Current temperatures from HAL:");' … 'pw.println("Temperature headroom thresholds:");' (the dumpsys output; not checked on One UI 8)
- Re-check (confirmed): hle_nvn.c:2040 and 2043 are the only definitions in src/; upstream's diff adds none; 2288-2289 is the cap's test. The log has no match for temperature, battery, charging, threshold or fold words. env_switches.tsv:653 and 153 give the defaults. The NDK thermal page (updated 2026-08-27), fetched, is quoted correctly. Note for the hook: 'th >= 2' is Apple's scale; Android's 2 is MODERATE.
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2040,2043,2288-2289
  - session log:583,682,731,777,865,1415
  - https://developer.android.com/ndk/reference/group/thermal (Last updated 2026-08-27 UTC): 'Gets the thermal headroom thresholds for all available thermal status.'

**L1-11**

- session log:1593 'audren: renderer 0 rendered 27000 frames … at 149.7 s'; :1590 'pace up to frame 1910 (5.1 s)' (26 windows sum to 137.5 s after the first present at 11.74 s); :1598 '[nxlaunch] stopped by the user'
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/SidePanel.java:396 'Native.note("stopped by the user"); ExitWatch.stopped(); android.os.Process.killProcess('
- session log:183 'swapchain 1080x2520'; :1468 'on-screen controls: 15 in a 2184x1968 view'; :1469 'swapchain 1968x2184, 4 images'
- session log:1229 '[lifecycle] background'; :1231 'foreground, paused: the game waits for a tap'; :1275 'frame 1701 (91.97 s) whole frame 6954.4 ms'
- https://news.samsung.com/global/samsung-galaxy-z-fold7-raising-the-bar-for-smartphones (read only through a search summary on 2026-12-02; the page was blocked here): main display 2184 x 1968, cover display 2520 x 1080
- Re-check (confirmed): Stamps 149.2 s (pace window sums) and 149.7 s (line 1593); line 1598 'stopped by the user' (SidePanel.java:396). Swapchain 1080x2520 until line 1466, then 2184x1968; Samsung's page, read directly this time (modified 2026-05-14), lists main 2184 x 1968 and cover 2520 x 1080. Detail: out of focus about 7 s (frame 1701), suspended for 4.1 s of it (line 1236).
  - session log:183,1229-1236,1275,1466-1478,1590,1593,1598
  - https://news.samsung.com/global/samsung-galaxy-z-fold7-raising-the-bar-for-smartphones (published 2025-07-09, modified 2026-05-14): 'Main Screen 8.0-inch QXGA+ … (2184 x 1968)', 'Cover Screen 6.5-inch FHD+ … (2520 x 1080, 21:9)'
  - Banana Native F7 source: dm/host/android/input_android.c:574-585,603-607

**L1-12**

- session log:240 'GPU clock floor (KGSL): 100 % (highest): 0'; :484 '27.7 fps; GPU busy p50/p90 0.4/0.5 ms'; :803 '30.0 fps; GPU busy p50/p90 7.9/9.6 ms … GPU MHz 160/160'
- session log:529 '[movie] AV1: c2.qti.av1.decoder (hardware) decoding 1920x1080, profile 0 level 9'; :718 'audren: render time mean 0.15 ms / max 4.28 ms (5 ms budget per frame'
- Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1350 'kg_set(g_kg[k].fd, g_kg[k].id, 1, s >= 100 // g_kg_host ? 1u : (unsigned)(s < 2 ? 2 : s))'; :1359 'the % last given (-1: none yet) and that call's result (0 = taken)'
- Banana Native F7 source: docs/env_switches.tsv:555 'DM_VK_GPU_FLOOR … `=<pct>` (Android, live, default 100) … (`0` the driver's governor)'; :557 '`2`: the floor only while a submission with draws is on the GPU, the governor otherwise'
- Re-check (confirmed): 26 of 26 pace lines read 'KGSL 100 % (0)'; lines 147 and 240 as quoted. GPU busy p50 0.4-7.9 ms on lines 484-961 at 27.7-30.2 fps (21.6 at line 961, as the scene load began; corrected 3 Dec 2026); 7.9 ms at 160 MHz is 3.4 % of a 33.3 ms frame at 1,100 MHz. Line 529 names the hardware AV1 decoder; audio render mean 0.08-0.33 ms of 5 ms. vka_dev.c:1350 and env_switches.tsv:555, 557 as quoted.
  - session log:147,240,484-961,529,527-1576
  - Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1350,1359
  - Banana Native F7 source: docs/env_switches.tsv:555,557

## Found by the re-check

- The pace line's second GPU number (KGSL max_gpuclk) is the clock of max(thermal_pwrlevel, pmqos_max_pwrlevel); a userspace max_pwrlevel cap does not lower it (kgsl_pwrctrl.c max_gpuclk_show, Samsung Galaxy S25+ (pa2q) tree on GitHub and LineageOS sm8750 modules, fetched 2026-12-02; corrected 3 Dec 2026: the S25+ tree, root commit `aa4ef59`, not the S25 Ultra's (chain D10.49); Odin 3 read '734/1100', src/docs/reference/frame-rate.md:578). A pass test must use the first number.
- A cool start is not enough outdoors: in the runner's Hyrule Field test (system driver, 2026-11-16) 'The phone reached thermal status 3 within 5 minutes in every run, even after cooling to 40 degrees C first' (src/dm/games/0400486024DEC000/README.md:121). The phone is not named there; neighbouring sections name an Adreno 840 test phone.
- Cool-phone rates outdoors in the runner's notes are 20-26 fps, not 30: Adreno 840, Kokiri Forest, Performance, 39.0 ms GPU, 24.4 fps, and 'the frame step holds 3 vsyncs (20 fps) until the frame costs under about 33 ms' (README.md:67); Hyrule Field 21.6 fps at Auto, 26.5 at Draw distance 150 (README.md:132).
- The launcher's shader build (Prepare) never pauses for heat: 'critical or not: one worker, never none' (src/android/app/src/main/java/dev/nxnative/android/LayerGuard.java:130-137; upstream/wiki/Heat-and-Battery.md:17). L1's note that it waits at status 4 quotes a stale comment. It is no precedent for pausing prewarm, and it can keep heating the phone.
- Memory: after its first frame the game added about 4.0 GiB of rss plus swap (1,506 to 5,566 MiB, log lines 384, 1487) and 2.1 GiB of GPU images (lines 368, 1483). Starting with 8 GiB available leaves about 2 GiB, not 4; keeping 4 GiB needs about 10 GiB available at the first frame.

## Open questions

- At which headroom does this Fold 7 leave thermal status 4, 3 and 2, and which GPU cap goes with each status? This log only gives status 4 = 160-222 MHz; the app never asks for the thresholds.
- Was the earlier run's 525 MHz GPU cap at status 2 a thermal cap or the system's cap moved by the ADPF reports (389-525 MHz after a menu on an Odin 3 with no heat)? That log was not read here.
- Is the heavy scene the title's own 3D scene or gameplay, and which area? The log has no scene names or button presses, so it cannot be matched to the game notes' Kokiri Forest and Hyrule Field figures.
- Does linear scaling from 160-222 MHz over-state the full-clock GPU time (41-44 ms against 28.8-31.2 ms measured on an Odin 3)? A cool run's pace lines in the same scene would settle whether this phone reaches 30 or only 20 fps there.
- How long does the phone take to fall from headroom 1.05-1.16 to under 0.85 with the game closed, folded and unfolded? The log only has the rate with the game running throttled (about 0.09-0.10 a minute at best, then zero).
- How many of the 1,540 prewarm keys not yet reached are cache misses? It decides whether a warm-up run takes one minute or ten.
- Was the phone charging or in a case, and what was the battery temperature? Nothing in the log says.
- What took the app to the background for 7 s at about 85 s, and why did the cover panel go to 120 Hz at about 111 s with no change of window?

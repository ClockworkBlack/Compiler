# Evidence L4: Where the runner uses the CPU, and the cool profile

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| L4-1 | One vk-prewarm thread used 51.98 of 178.09 CPU-seconds (29 %) by the first pause, about 79 s in, and 98-99 % of a core in the two steady-scene samples (process 1.6 cores). The list was unfinished: 1,930 pipelines made on all paths, 1,674 of them cache hits in the first 32 s; the 200 logged slow compiles averaged 604 ms. Prewarm stops by itself at 50 % of the memory-map limit (48 % at the end), so over 30 minutes it costs the first minutes only. | measured | Fold 7 direct | corrected | — |
| L4-2 | DM_VK_GPU_FLOOR=0 is the profile's first line and is live. Our build defaults to 100, which on this kernel can only mean the highest clock. Upstream made 0 the default for this case after v0.3.54, from a run on an Adreno 830: 832 to 342 MHz at a 30 fps cap, still 30.1 fps. This log cannot confirm it: GPU MHz read 160/160 or 222/222 in every pace line. | measured | same chip (Snapdragon 8 Elite / Adreno 830), measured with the Turnip driver; not yet measured on the Fold 7 | confirmed | Add DM_VK_GPU_FLOOR=0 to Extra environment. Accept it only when the next log reads 'GPU clock floor (KGSL): 0 % (default governor)' and, cool, GPU MHz below its cap in menus. |
| L4-3 | On an AYN Odin 3 (Adreno 830, Qualcomm 0x80320048, Performance preset, standing still) Hyrule Field ran 20.1 fps with no occlusion split and 18.2 at every 4th report; a second sweep, warm at thermal status 3, gave 17.2 at every 4th and 16.2 at every 3rd, our F7 default. Our log shows 1,370-1,819 pass begin, end and clear calls a frame (about 700-900 passes), 55-62 % of the encoder's CPU. So 20 fps outdoors likely needs fewer passes or draws even on a cool phone. | measured | same chip (Snapdragon 8 Elite / Adreno 830): another device and driver build (0x80320048); the pass count is Fold 7 direct | corrected | — |
| L4-4 | Draw distance is the strongest existing per-frame lever. Upstream measured Hyrule Field at 2,345 draws and 27.5 ms of GPU time on Auto, 1,110 and 16.3 ms at distance 100; a walk test drew 2,600-2,760 a frame on Auto, 1,445 at 150 and 981 at 80. Shadow range 100 or 50 drew 10-20 % fewer; Foliage and Model detail showed no drop. All live sliders. | measured | other (upstream's Adreno 840 phone, Qualcomm's system driver); the switches and their gates are in our build | confirmed | Outdoors set Draw distance Medium (150) with Fog at the cut Light and Shadow range Medium in the in-game panel; leave Foliage and Model detail on Auto. Check the pace line's draws. |
| L4-5 | A 30 fps cap measurably cools: in Link's house upstream's phone went 51 to 62-64 °C capped against 50 to 74 °C uncapped, and a 67 °C phone cooled under the cap. Outdoors the same project's phone reached thermal status 3 within 5 minutes in every Hyrule Field run. For this game the limit holds whole vsyncs, 60, 30 or 20 fps, and the in-game panel offers 20. | measured | other (Honor PNM-N49, Adreno 840) for the temperatures; Fold 7 direct for the limit's steps | confirmed | Keep the cap at 30 indoors and in menus; switch it to 20 in the in-game panel before open areas, so the frame rate is steady instead of wandering between 20 and 30. |
| L4-6 | Replay and encoder threads use little CPU at these frame rates. Menus: about 1.7 and 1.6 ms of core time a frame, 10 % of one core at 30 fps. Heavy scene: 43-72 and 48-75 ms a frame, 0.37-0.45 core at 2.8-4.6 fps; 62-69 % of the 215-351 ms recording is the replay thread waiting for the GPU, 14-16 % waiting for the encoder. | measured | Fold 7 direct | confirmed | Do not tune thread priorities (DM_VK_REPLAY_NICE) for heat. Their CPU per second rises with the frame rate, so cut draws and passes first and re-read these two figures in each new log. |
| L4-7 | DM_VK_PREPARE, the boot hold that finishes the prewarm list before play, is not in our build: it is an upstream change after v0.3.54, with a Compiling shaders screen and Skip. A line with it only earns a [RED] unknown-switch note. Our pipeline compiles have no heat gate; only the shader layer's builds are paced by thermal status (LayerGuard). | read in source | Fold 7 direct (our build) | confirmed | Build change: pick upstream's boot hold and add a heat gate to speculative compiles (none from thermal status 2). Until then use the manual warm-up and DM_VK_PREWARM=0. |
| L4-8 | Host threads sleep rather than spin. What is left: the encoder and replay threads wait on WFE for at most 200 µs each time their ring empties (0.9 of the encoder's 1.5 ms a frame in menus), guest yields run 2 ms before backing off to 10-250 µs sleeps, and spin gates poll 2 ms. Fixed tickers: vsync 60 Hz, audio 200 and 500 Hz, sensors 200 and 233 Hz. | read in source | Android general (this build); the figures are Fold 7 direct | confirmed | Optional last step: DM_VK_ENC_SPIN=0 (live), about 3 % of one core in menus. Never set DM_SPIN=0 or DM_YIELD_BACKOFF=0. DM_MOTION=0 stops only the gyroscope. |
| L4-9 | The Android log has no periodic per-thread CPU or power line (the power line is Apple-only). Two existing probes fill the gap: every Pause or Resume prints the process's CPU since the last one and its six busiest threads, and frames of 100 ms or more name their three busiest. Paused, the process used 2.09 s of CPU in 4.1 s, 1.77 s of it a compile finishing. | read in source | Fold 7 direct (existing build, no root) | confirmed | In each 30-minute test pause for two seconds every 5 minutes and compare CPU seconds per wall second and the busiest list between runs; use Pause as a cool-down break. |
| L4-10 | The two prime cores are CPUs 6 and 7 (mask 192) and the six performance cores CPUs 0-5 (mask 63): the log's first cpufreq policy tops out at 3532 MHz and the second at 4473, and mainline's sm8750 device tree groups cpu0-5 and cpu6-7. DM_VK_AFF_ALL=63 (live, diagnostic) pins every thread to CPUs 0-5. Whether that lowers heat, or One UI keeps the mask, is untested. | read in source | same chip (Snapdragon 8 Elite / Adreno 830) for the numbering, which the Fold 7 log agrees with; the heat effect is unverified | confirmed | Treat DM_VK_AFF_ALL=63 as a late A/B on a cool phone only. Check for 'DM_VK_AFF_ALL=0x3f: N threads' and the prime cluster's clock in the pace lines. |
| L4-11 | There is no lower player preset than Performance (1280x720 window, 960x540 scene): the window cannot go below 1280x720, and smaller 3D scenes exist only as tester rows (fixed scales 0.46875, 0.4167, 0.3125). The removed Max performance preset (640x360) gave 37.2 against 39.0 ms of GPU time in Kokiri Forest on an Adreno 840, about 5 %. | read in source | Fold 7 direct for what the build offers; the GPU-time figures are other (Adreno 840) | confirmed | Do not count on resolution for heat. Keep Performance; try a tester 3D scale only if the GPU is still the limit after the other steps. |
| L4-12 | Small background costs in the log: the pipeline cache file was rewritten 8 times (538 MiB) in 2.5 minutes; the thread sampler read 143 threads' run times four times a second (0.10 s of CPU in 4.1 s); one smaps pass a minute took 316-535 ms; a memory-map count every 5 s took 16-99 ms. Each has a switch, but the last three are the measurements a proof needs. | measured | Fold 7 direct | confirmed | Add DM_VK_PCACHE_SAVE_S=120 now. Add DM_LONGFRAME_THREADS=0 and DM_MEM_RSSLOG=0 only after the profile is proven; leave DM_VK_MAPS on (it guards the map limit). |

## Sources and re-check notes

**L4-1**

- session log:1229 "threads' CPU since the process started 178.09 s (143 threads); busiest: 'vk-prewarm' 51.98 s"
- session log:1521 "busiest threads over 508 ms: 'vk-prewarm' 503, 'vk-enc' 98, 'vk-replay' 76" (whole frame 287.9 ms, "process CPU 464.0")
- session log:363 "3469 pipeline keys (3469 of earlier runs on this device" and :1585 "(1930 pipelines made this run)"
- Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:1316 "int nt = VKA_ENV(\"DM_VK_PREWARM\", V.qcom_old ? 0 : 4);"
- Re-check (corrected): Log 1229, 1521, 1533, 1585 and 363 read as quoted; the CPU line is per thread id (input_android.c:527-547), so it is one prewarm thread, 29 % of the process. But 604 ms is the mean of only the 200 logged slow compiles (over 50 ms, log capped at 200). And prewarm is held at 50 % of the map limit (vka_psogate.h:22, 47); the log ended at 48 % (line 1488). Grade: measured, Fold 7 direct.
  - session log:1229
  - session log:1488 "memory maps: 31694 of 65530 (vm.max_map_count, 48 %)"
  - Banana Native F7 source: dm/gfx/vk_android/vka_psogate.h:22 "VKPG_SPEC_PCT = 50"
  - Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:1232 "VKA_ENV(\"DM_VK_PREWARM_MEM_MB\", 4096)"
  - Banana Native F7 source: dm/host/android/input_android.c:527

**L4-2**

- Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1388 "static int floor_top(void) { int s = VKA_ENV(\"DM_VK_GPU_FLOOR\", 100);"
- Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1350 "s >= 100 // g_kg_host ? 1u"
- https://git.eden-emu.dev/moceure/BananaNative/issues/683 (fetched 2026-12-02; the run is dated 2026-11-26 in upstream frame-rate.md) "`DM_VK_GPU_FLOOR` from 100 to 0 took the GPU from 832 to 342 MHz within 5 s, GPU busy p50 from 9.8 to 19.4 ms, still 30.1 fps."
- Banana Native upstream: docs/reference/frame-rate.md:681 "with `DM_VK_GPU_FLOOR` unset the floor is 0, the driver's governor, where it is the KGSL constraint on a host-DCVS kernel"
- session log:240 "GPU clock floor (KGSL): 100 % (highest): 0"
- Re-check (confirmed): vka_dev.c:1388 and :1350 as quoted; the switch is re-read each frame (vka_dev.c:1402-1412). Log 147 says "host DCVS: highest clock only". Upstream frame-rate.md:681-683 and issue #683 (fetched 2 Dec 2026) carry the exact quote. The run was Xenoblade X on a REDMAGIC Astra with Turnip V39, not Ocarina and not Qualcomm's driver. All 26 pace lines read GPU MHz 160/160 or 222/222. Grade: read-in-source for our build; measured on the same chip, another phone and driver.
  - Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1388
  - session log:147 "host DCVS: highest clock only"
  - https://git.eden-emu.dev/moceure/BananaNative/issues/683 (resolves to Wick3dPhant0m/BananaNative; fetched 2026-12-02) "REDMAGIC Astra (NP05J), Snapdragon 8 Elite (Adreno 830) … Turnip Gen8 V39"
  - Banana Native upstream: docs/reference/frame-rate.md:683

**L4-3**

- Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:131 "every 4th cut the field's render passes from about 1,565 to 573 a frame (12.5 -> 18.2 fps; 20.1 with no"
- Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:133 "(16.2 against 17.2 fps, 763 against 610"
- Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:111 "option.DM_VK_OQ_SPLIT_PASS=on"
- session log:1591 "encoder on a core 61.2 ms" … "passes 34.23 (1625)"
- Re-check (corrected): game.tsv:131-135 quotes are real and the session had the split on (log 18, 58). But upstream's README:296 says the 16.2 and 17.2 fps sweep was taken with "the phone warm, thermal status 3", a different sweep from the 20.1 and 18.2 one; all were measured standing still at the Performance preset. The log's "passes" count is begin, end and clear calls (vka_enc.c:573), so about 700-900 passes a frame; the range is 1,370-1,819 calls. Grade: measured, same chip.
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:296 "one sweep, the phone warm, thermal status 3): 17.2 fps and 610 passes at n = 4, 16.2 and 763 at n = 3"
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:282 "/ no split / 30 fps, 181 passes / 20.0, 140 / 20.1, 136 / 22 /"
  - Banana Native F7 source: dm/gfx/vk_android/vka_enc.c:573
  - Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:131

**L4-4**

- Banana Native F7 source: dm/games/0400486024DEC000/README.md:81 "Hyrule Field: Auto 2345 / 27.5 ms" … "100 → 1110 / 16.3, 50 → 692 / 14.9"
- Banana Native F7 source: dm/games/0400486024DEC000/README.md:129 "/ Draw distance 150 / 80 / 1,445 / 981 /" and :127 "/ Shadow range 100 / 50 / 2,382 / 2,093 (10-20 % fewer) /"
- session log:398 "oot far: projection near 0.100 far 1000.0 (draw distance 0)" (the lever's gate is in this pack)
- Re-check (confirmed): README:81 and :121-132 read as quoted, and the five slider rows end in "live" (advanced_settings.tsv:305-314). The same section adds "21.6 fps at Auto against 26.5 at 150" in the first, valid windows. Limits: Adreno 840 phone; Shadow range, Foliage and Model detail are marked "not phone-checked" apart from the draw counts. Grade: measured, other device.
  - Banana Native F7 source: dm/games/0400486024DEC000/README.md:81
  - Banana Native F7 source: dm/games/0400486024DEC000/README.md:132 "the draw distance gave 21.6 fps at Auto against 26.5 at 150"
  - Banana Native F7 source: docs/advanced_settings.tsv:305

**L4-5**

- Banana Native F7 source: dm/games/0400486024DEC000/README.md:9 "the phone 51 → 62-64 C over a run, where uncapped it ran 37-38 fps from cool and 27-32 hot (p95 38.5, max 56.5 ms) and warmed 50 → 74 C; a hot phone (67 C) cools under the cap (→ 63 C)"
- Banana Native F7 source: dm/games/0400486024DEC000/README.md:121 "The phone reached thermal status 3 within 5 minutes in every run, even after cooling to 40 degrees C first"
- Banana Native F7 source: dm/host/hle_fpslock.c:737 "static int limit_step(int l) { return l >= 60 ? 60 : l >= 30 ? 30 : l >= 20 ? 20 : 0; }"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Prefs.java:178 "static final int[] PACE_CAPS = {0, 45, 40, 30, 20};"
- Re-check (confirmed): README:9 and :121 read as quoted; hle_fpslock.c:737 and its comment ("in whole vsyncs: 60, 30 or 20 fps") and Prefs.java:178 match, and SidePanel.java:668-677 builds the in-game cap buttons from that list. Limits: README:9 does not name the phone or the sensor behind the 51-74 C figures; the Honor PNM-N49 is taken from another file. Grade: measured, other device; read-in-source for the steps.
  - Banana Native F7 source: dm/games/0400486024DEC000/README.md:9
  - Banana Native F7 source: dm/host/hle_fpslock.c:737
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/SidePanel.java:668

**L4-6**

- session log:713 "replay thread on a core 1.7 ms, waited for a core 0.3 ms, 13 blocked / 2 preempted switches; encoder on a core 1.5 ms"
- session log:1591 "recording 285.0 ms" … "waiting for a command buffer slot's GPU work 194.8" … "replay thread on a core 46.6 ms, waited for a core 0.3 ms"
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:238 "on a core %.1f ms, waited for a core %.1f ms, %.0f blocked / %.0f preempted switches" (from /proc schedstat, :220)
- Re-check (confirmed): Recomputed from all 26 pace cost lines. Menus: replay 1.4-2.1 ms, encoder 1.4-2.2 ms, 0.09-0.13 core. Steady scene (10 windows): replay 43.0-72.2, encoder 48.2-74.7 ms, 0.37-0.45 core, recording 215-351 ms, slot wait 62-69 %, encoder drain 13-16 %. Left out: the loading windows used 0.65-0.82 core. Caveat: the encoder's 48-75 ms a frame is already over a 20 fps frame's 50 ms at these clock caps. Grade: measured, Fold 7 direct.
  - session log:713
  - session log:1591
  - Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:238

**L4-7**

- Banana Native upstream: docs/env_switches.tsv:728 "`0` (Android, restart, 1) no boot hold: the prewarm list"
- Banana Native upstream: docs/reference/rendering.md:1860 "The boot hold (`DM_VK_PREPARE`, default on): when the prewarm threads start, at the game's first pipeline, the frame path's next pipeline call waits until every key is taken"
- grep -rn DM_VK_PREPARE a working file : no match (2026-12-02); the string 'thermal' does not occur in src/dm/gfx/vk_android/vka_pso.c
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:33 "light keeps one worker, moderate and severe run one worker ({@link #pace}), critical pauses"
- Banana Native F7 source: android/README.md:194 "A user line whose `DM_` name no part of the build reads gets a `[RED]` line in the game's log"
- Re-check (confirmed): grep finds no DM_VK_PREPARE anywhere in our src; upstream env_switches.tsv:728 and rendering.md:1860 read as quoted. No code in vka_pso.c or vka_psogate.h reads the thermal status. One slip: the word "thermal" does occur once in vka_pso.c, in a comment at line 675. hle_nvn.c:2043 returns -1 for the thermal state off iOS. LayerGuard.java:33 and README.md:194 as quoted. Grade: read-in-source, Fold 7 direct.
  - Banana Native upstream: docs/env_switches.tsv:728
  - Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:675
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043

**L4-8**

- Banana Native F7 source: dm/gfx/vk_android/vka_enc.c:68 "A thread on WFE still runs: it counts as CPU time, keeps its core" and :540 "VKA_ENV(\"DM_VK_ENC_SPIN\", 200)"
- Banana Native F7 source: dm/host/hle_thread.c:842 "after that each yield sleeps an eighth of the run so far, between 10 and 250 µs" and :889 "polls on for its first DM_SPIN_POLL µs (2000, the yield back-off's start)"
- session log:291 "burst 96 frames, buffer 480 frames (asked 480), low latency" and :439 "phone gyroscope: 233 samples a second"
- session log:687 "command encoder per frame: 78 calls (0 made directly to keep order), busy 0.57 ms" against :713 "encoder on a core 1.5 ms"
- Re-check (confirmed): Spot-checked: vka_enc.c:68-71 and :540 (200 µs WFE, live), hle_thread.c:842 and :889, input_android.c:428-429 (accelerometer and gyroscope registered at 5000 µs; DM_MOTION=0 drops only the gyroscope), log 291 and 439. The 0.9 ms WFE share is on-core 1.5 minus busy 0.57, an inference. Not re-read: the vsync thread and the audio tick code. Grade: read-in-source.
  - Banana Native F7 source: dm/gfx/vk_android/vka_enc.c:540
  - Banana Native F7 source: dm/host/android/input_android.c:428
  - Banana Native F7 source: dm/host/hle_thread.c:842

**L4-9**

- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2077 "task_power_info has no Android counterpart yet (android/PORTING.md)"
- Banana Native F7 source: dm/host/android/input_android.c:570 "threads' CPU since the last pause or resume %.2f s in %.1f s (%d threads)"
- session log:1236 "threads' CPU since the last pause or resume 2.09 s in 4.1 s (143 threads); busiest: 'vk-prewarm' 1.77 s"
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:297 "A frame of at least 100 ms posts a request at its end; the sampler takes a fresh reading"
- Re-check (confirmed): hle_nvn.c:2077, input_android.c:570, vka_perf.c:297 and log 1236 read as quoted. Log 1230, a prewarm pipeline that "took 2659 ms" right after the background line, supports the compile-finishing reading. One limit: the pause line counts only threads still alive, so CPU of threads that exited is missing. Grade: read-in-source and measured, Fold 7 direct.
  - Banana Native F7 source: dm/host/android/input_android.c:570
  - session log:1236
  - session log:1230

**L4-10**

- Banana Native F7 source: dm/gfx/vk_android/vka_worker.c:58 "Core placement experiments (live, CPU masks as decimal numbers, 0 = leave as is: 192 = cpus 6-7)"
- session log:123 "CPU caps (MHz) 960/3532 1017/4473"
- https://patchew.org/linux/20251211-sm8750-cpufreq-v1-0-394609e8d624@oss.qualcomm.com/20251211-sm8750-cpufreq-v1-2-394609e8d624@oss.qualcomm.com/ (patch dated 2025-12-11) cpu0 to cpu5: "<&scmi_dvfs 0>"; cpu6 and cpu7: "power-domains = <&cpu_pd6>, <&scmi_dvfs 1>;"
- https://browser.geekbench.com/v5/cpu/23894680 (uploaded 2025-11-09, SM-F966U; read from the search summary only) "Cluster 1 is 6 Cores @ 3.53 GHz and Cluster 2 is 2 Cores @ 4.47 GHz"
- Re-check (confirmed): The patchew page (patch of 2025-12-11, fetched 2 Dec 2026) puts cpu0-cpu5 on "<&scmi_dvfs 0>" and cpu6, cpu7 on "<&scmi_dvfs 1>". vka_perf.c:184-193 prints cpufreq policies in ascending number and the log lists the 3532 MHz cluster first. vka_worker.c:58-72 as quoted; 63 is 0x3f, 192 is 0xc0. The Geekbench page was not opened. Heat effect untested, as the claim says. Grade: read-in-source, same chip.
  - https://patchew.org/linux/20251211-sm8750-cpufreq-v1-0-394609e8d624@oss.qualcomm.com/20251211-sm8750-cpufreq-v1-2-394609e8d624@oss.qualcomm.com/
  - Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:184
  - Banana Native F7 source: dm/gfx/vk_android/vka_worker.c:58

**L4-11**

- Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:71 "goes below 1280x720, so they take the smallest row, 1280x720 (Profile.resolutionEnv)"
- Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:116 "scene_scale	540p	0.46875	fixed	Fixed 0.46875" (rows :114-118; presets :93-95)
- Banana Native F7 source: dm/games/0400486024DEC000/README.md:46 "Resolution Max performance 37.2 ms < Performance 39.0 < Quality 42.7"
- Re-check (confirmed): game.tsv:70-71, :93-95 and README:46 read as quoted; 37.2 against 39.0 ms is 4.6 %. Small slip: Performance is 0.75 of the 1280x720 window (game.tsv:85-90), so four tester scales are smaller, 0.6133 as well as 0.46875, 0.4167 and 0.3125 (game.tsv:114-118). Grade: read-in-source for our build; the GPU times are from an Adreno 840.
  - Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:114 "scene_scale	720p	0.6133	fixed	Fixed 0.6133"
  - Banana Native F7 source: dm/games/0400486024DEC000/README.md:46

**L4-12**

- session log:1585 "pipeline cache: 77277694 bytes written" (8 such lines: 383, 678, 786, 1128, 1227, 1358, 1463, 1585)
- session log:1236 "'dm-lfthreads' 0.10 s"
- session log:1487 "read in 316 ms (periodic, DM_MEM_RSSLOG)" and :384 "read in 535 ms (first frame, DM_MEM_RSSLOG)"
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:330 "v = e ? atoi(e) : 250" (DM_LONGFRAME_THREADS) and vka_mem.c:1558 "int period = e && *e ? atoi(e) : 60;"
- Re-check (confirmed): Re-summed: 8 cache writes, 564,514,033 bytes (538.4 MiB); smaps passes 535, 338 and 316 ms; six map-count lines of 15.6-99.0 ms; 'dm-lfthreads' 0.10 s in 4.1 s. The action is weak: the 8 writes took 2.2 s in total, and a 120 s interval loses up to two minutes of compiles if Android closes the game, as it did in the second run that evening. Grade: measured, Fold 7 direct.
  - session log:1585
  - session log:1236
  - Banana Native F7 source: docs/env_switches.tsv (DM_VK_PCACHE_SAVE_S: "live, 20")

## Found by the re-check

- Prewarm stops itself: speculative compiles wait once the process holds 50 % of vm.max_map_count (vka_psogate.h:22, 47; vka_pso.c:940-948). The log ended at 31,694 of 65,530 maps, 48 % (line 1488). So DM_VK_PREWARM=0 saves a core for the first minutes only, and the one-off warm-up will need several restarts.
- At the log's clock caps (1.4-2.0 GHz) the encoder thread alone used 48-75 ms of core time a frame in the 3D scene, over the 50 ms a 20 fps frame allows (log 1342-1591). 55-62 % of it is render-pass begin and end calls. Read-in-log, Fold 7 direct.
- Same chip, Qualcomm's driver, Performance preset, standing still (AYN Odin 3): with the occlusion split off Hyrule Field ran 20.1 fps, Kokiri village 20.0, Castle Town market 22 (upstream dm/games/0400486024DEC000/README.md:280-286). So 20 fps outdoors is at the edge even with Keep cave walls off.
- Issue #683 (fetched 2 Dec 2026) also reports Ocarina of Time, Kokiri Forest, "GPU-bound at 17.4 fps" on a REDMAGIC Astra (Adreno 830, Turnip V39), and that DM_VK_GPU_FLOOR_AUTO=1 kept the floor at 100 % on every frame there.
- The log's pace-cost "passes (N)" figure counts begin, end and clear calls (vka_enc.c:573), about twice the render passes. Use the "replay up to frame …: per frame … render passes" line (log 1419) when comparing with upstream's pass counts (136 no split, 763 at every 3rd).

## Open questions

- Does the KGSL 'highest clock' constraint actually hold on Qualcomm's system driver 512.800.39 when the phone is cool, and how far does the clock fall at DM_VK_GPU_FLOOR=0 in this game? The 1 December log cannot show it: GPU MHz was at its cap (160 or 222) in every line.
- How many of the 3,469 prewarm keys are still uncompiled, and how long does the one-off warm-up take on a cool phone? The driver's compiles leave memory maps behind and prewarm holds at 50 % of the map limit (the run ended at 48 %), so it may need more than one start.
- No watt or battery-current reading exists in the Android build, so the levers are ranked by CPU time, clock and frames only. A measurement angle should add battery current.
- Does One UI 8 honour sched_setaffinity, nice -8 and the ADPF session for this sideloaded app, and does keeping work off CPUs 6-7 lower heat? Not in the tree.
- The Odin 3 figures (20.1 fps without the occlusion split, 16.2 with our default) are from another device, driver build 0x80320048 and an unknown resolution; the Fold 7's own figure for Keep cave walls on and off is not measured.
- What 'Use fast cores' (Native.pinThreads) does: its native source (nxlaunch) is not in the review tree.
- Whether guest threads such as '0x105d Optimize…' (50-65 % of a core in the first seconds of the 3D scene) work or poll: the Android log has no per-thread yield or CPU line.
- Kernel-side CPU is invisible in the log: after 4 s in the background the game's RSS fell from 4,093 to 1,145 MiB with 4,421 MiB in swap (log lines 1124, 1487), so zram work ran while the phone was at status 4.
- The brief gives the session as about 4.5 minutes; the log's own clock ends at 149.7 s (line 1593), and the swapchain changed to 1968x2184 at about 125 s (line 1469), so the phone was unfolded near the end. Not resolved.

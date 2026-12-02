# Evidence L5: The runner project's own guidance and device reports

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| L5-1 | GPU time scaled about inversely with GPU clock on an Adreno 830 between 734 and 1,050 MHz (39 against 28 ms, Odin 3). Extrapolated, the Fold 7's 209-346 ms equals about 32-73 ms at 1,050 MHz: a normal open scene with Keep cave walls on. The GPU cap was the main limit, not the only one: CPU caps of 1.15-2.0 GHz would have held that scene under about 20 fps. | inferred | Fold 7 direct (inference); the scaling measurement is same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| L5-2 | On an Odin 3 with a fan (Performance preset, v0.3.51) Kokiri standing needs 30.0-31.9 ms of GPU at 1,050 MHz: 30 fps with no usable margin (frame p50 34.1 ms at a 30 cap). Paths and the Deku Tree hold 30 fps at 23-26 ms. Kokiri village, Hyrule Field and the market sit at 20-22 fps without the cave-wall split. Other Odin 3 runs gave 24-26 fps in Kokiri. | measured | same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| L5-3 | After v0.3.54 upstream turned the GPU clock floor off by default on host-DCVS KGSL (PR #710, merged 2026-11-30), the Fold 7's log state. Measured on a REDMAGIC Astra (Adreno 830, Turnip) in Xenoblade X: 832 to 342 MHz at 30.1 fps. In Ocarina's forest that phone was GPU-bound, so floor 0 saves heat only in light scenes. Untested on Qualcomm's system driver; a game can settle at 20 fps. | read in source | Fold 7 direct (code path matches the log); the measurement is same chip (Snapdragon 8 Elite / Adreno 830) on Turnip | corrected | — |
| L5-4 | Draw distance is the one large GPU lever. Adreno 840: Hyrule Field 2,345 draws and 27.5 ms at Auto against 1,110 and 16.3 ms at 100; a walk gave 21.6 fps at Auto, 26.5 at 150. Odin 3: five distance switches took Kokiri from 30.0 to 19.9 ms. Resolution presets and Full vegetation barely move GPU time (39.0 against 42.7 ms; 41.0 against 42.7). | measured | same chip (Snapdragon 8 Elite / Adreno 830) for the Odin 3 figure; other (Adreno 840) for the field figures | confirmed | Outdoors use Draw distance Medium or Short with Fog at the cut and Shadow range Short (live sliders). Keep the Performance preset; do not count on resolution for thermal margin. |
| L5-5 | Keep cave walls, which our F7 build recommends on, costs frame rate outdoors. Odin 3, standing, split at every 4th report: Hyrule Field 20.1 to 18.2 fps, Kokiri village 20.0 to 17.8, Castle market 22 to 18.8; every 3rd (our value) is about 1 fps lower again. Upstream keeps it off by default: split at every report, an Adreno 840 ran 5.4 fps against 22-26. | measured | same chip (Snapdragon 8 Elite / Adreno 830); the session log shows it was on (DM_VK_OQ_SPLIT_PASS=1) | confirmed | For the 20 fps outdoor target, test Keep cave walls off outdoors (it is a live switch) or pair it with a shorter draw distance. Correct our profile comment, which understates the cost against off. |
| L5-6 | A 30 fps cap is upstream's main heat lever, with one measurement: Link's house on an Adreno 840 held 30.0 fps and warmed 51 to 62-64 C, against 50 to 74 C uncapped; a 67 C phone cooled to 63 C under the cap. The game's limit list also has 20 fps (3 vsyncs). With the fixed 100 % floor the GPU stays at top clock even when capped. | measured | other (Adreno 840 measurement); the cap and floor behaviour is Fold 7 direct | confirmed | Keep the 30 cap and try the 20 cap outdoors. Pair the cap with floor 0, otherwise the cap saves CPU work but leaves the GPU at its highest clock. |
| L5-7 | Phones on this runner warm within minutes, but the reports are not like-for-like. The maintainers' Adreno 840 phone read thermal status 3 within 5 minutes in Hyrule Field; on that Honor, status 3 starts near 44 C skin with the GPU at full clock. A Galaxy Z Fold 8 read status 2 with the CPU near 2.5 GHz after an 8-minute first run of Ocarina of Time. | measured | Samsung One UI general (Fold 8 reports); other (Honor foldable, Adreno 840) | corrected | — |
| L5-8 | Upstream v0.3.54 makes the prewarm list on 4 background threads beside the game; a pipeline takes 30-60 ms at full clocks and 150-500 ms at a 1 GHz cap, and a cold start needed 220 s to reach gameplay (Adreno 840). In our build's session the memory gate allowed one compile at a time and most keys were cache hits. Upstream's later boot hold is not proven on Qualcomm's driver. | measured | Fold 7 direct for the 4 threads (log); Android general for the timings (measured on Adreno 840) | corrected | — |
| L5-9 | Upstream's heat advice is short and unmeasured: lower the frame cap, Performance preset, Full vegetation off, no frame generation when hot, leave Keep GPU clock up off, 'Take the phone out of a case or let it cool between sessions', 'a phone cooler helps'. Nothing covers charging while playing, a start temperature, or cooling after Prepare. Watts are 'not measured yet'. | documented | Android general | confirmed | Write our own start checklist (green dot, headroom under 0.85, case off, cooler on) and measure it. Take charging and start-temperature rules from the other research angles, not from upstream. |
| L5-10 | Prepare takes 20 minutes to over an hour on the phone and 'heats the phone'; a PC or Mac is 'much faster'. Live shader building 'can get warmer'. One report shows the packer process using 374 s of CPU in 300 s beside a running Ocarina of Time session. The pipeline cache is made by the phone's GPU driver, so that part stays on the phone. | documented | Android general | confirmed | Prepare on a computer or the day before. Before each session confirm no Prepare or shader update job is running; consider turning Update shaders automatically off. |
| L5-11 | On Android nothing lowers the game's frame rate or pauses prewarm for heat: the 30 fps thermal cap is iOS-only, also on upstream's branch of 2 December. The app shows a throttle dot and slows only its own shader building and Prepare by thermal status. Open PR #703 adds a thermal relief for the GPU clock floor (from status 1 or headroom 0.80), not a frame cap. | read in source | Android general; Fold 7 direct | corrected | — |
| L5-12 | No Galaxy Z Fold 7 is in Tested-Devices or Device-Reports. The nearest rows are Samsung SM-F971B (a Galaxy Z Fold 8, Adreno 840, Ocarina of Time log median 28.7 fps) and SM-S931B (Galaxy S25, Adreno 830, log median 30). The next upstream release is the first on a new signing key, at least two weeks after 28 November. | documented | Samsung One UI general | confirmed | Do not wait for upstream: pick PR #710 and the boot hold into our build now. If the user agrees, the Fold 7 log would be upstream's first system-driver host-DCVS report. |

## Sources and re-check notes

**L5-1**

- Banana Native upstream: docs/reference/frame-rate.md:695 "GPU busy p50 39 ms against 28 ms (1050 / 734 = 1.43)" (measured, AYN Odin 3, System Driver v800.72, 2026-11-18)
- session log pace lines: "GPU busy p50/p90 303.5/305.8 ms ... 2667 draws ... thermal 4, headroom 1.08 ... GPU MHz 160/160" (the conversion to full clock is my arithmetic)
- Banana Native upstream: docs/reference/frame-rate.md:734 "The player's frames ran the same work 4-7 times slower after about 15 minutes of play: thermal state 3 ... Still open: the player's 150-230 ms with about 2,100 draws a frame."
- Re-check (corrected): frame-rate.md:695 and game README:270 confirm 39 against 28 ms (Odin 3, 2026-11-18). Fold 7 log lines 1297-1590: GPU busy p50 209-346 ms, about the whole frame. But 'GPU MHz' is one sysfs sample a line (160 in seven windows, 222 in four; vka_perf.c:197), giving 32-73 ms at 1,050 MHz. Pace cost lines: encoder thread on a core 48-75 ms a frame, 28-41 ms of it in 1,370-1,819 pass calls, CPU capped at 1.15-2.0 GHz.
  - Banana Native upstream: docs/reference/frame-rate.md:695
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:270
  - session log:1297-1591
  - Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:197
  - Banana Native F7 source: dm/gfx/vk_android/vka_enc.c:573

**L5-2**

- Banana Native upstream: dm/games/0400486024DEC000/README.md:171-173 "GPU at 1050 MHz p50"; "GPU busy p50 **30.0 ms** (frame time p50 33.47 ms, 30.2 pace fps, pinned to two vsyncs at 60 Hz)" (2026-11-26)
- same file :178 "31.9 ms on v0.3.51 (34.148 ms frame p50" (30 fps cap)
- same file :282 "/ no split / 30 fps, 181 passes / 20.0, 140 / 20.1, 136 / 22 / geometry lost /" (columns: Deku Tree B1, Kokiri village, Hyrule Field, Castle Town market)
- same file :299 "the Kokiri path 202-204 and 25.9-26.2 against 178-179 and 25.7-25.8; the forest's exit to the field 218-220 and 23.9-24.1" (passes and GPU ms, 30 fps). Headroom percentages are my arithmetic. Link's house was not measured on an Adreno 830.
- Re-check (corrected): Game README:171-173, :178, :282-284 and :299 read as quoted (Odin 3 with a fan, stock v0.3.51, 23-26 November). Limits: at the 30 cap the frame p50 was 34.148 ms, over the 33.3 ms period; other Odin 3 runs at 1,050 MHz gave 24-26 fps (android/README.md:268, rendering.md:1849); the 23-26 ms figures had the split on; a Galaxy S25 player reports 9-17 fps in Kokiri (issue #636, 2026-11-25).
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:171-178
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:278-299
  - Banana Native upstream: android/README.md:268
  - Banana Native upstream: docs/reference/rendering.md:1849
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/636

**L5-3**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710 (merged 2026-11-30 14:09 +01:00): "With `DM_VK_GPU_FLOOR` unset, the floor is 0 (the driver's governor) where it is the KGSL constraint on a host-DCVS kernel"; "Not run: ... Qualcomm's drivers: nothing changes there."
- Banana Native upstream: diff-base-to-android.patch.gz (vka_dev.c): "static int floor_def(void) { return g_kg_n && g_kg_host && !VKA_ENV(\"DM_VK_ADPF_SPAN_ANY\", 0) ? 0 : 100; }"; our tree still has VKA_ENV("DM_VK_GPU_FLOOR", 100) at Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1388
- session log:146-147 "GPU clock floor (VK_QCOM_queue_perf_hint): not on this device"; "host DCVS: highest clock only"
- Banana Native upstream: docs/reference/frame-rate.md:683 "took the GPU from 832 to 342 MHz within 5 s, GPU busy p50 9.8 → 19.4 ms, still 30.1 fps"; :666 "At 20 fps the GPU idles a third of the time, its governor lowers the clock ... a stable state"
- Re-check (corrected): PR #710 text, issue #683 (closed with commit 024b2509 on 2026-11-30 14:09 +01:00), upstream floor_def and our vka_dev.c:1388 and :1404 all read as quoted; log :146-147 matches the code path. But the 832 to 342 MHz figure is Xenoblade X on Turnip (GPU busy 9.8 of 33.3 ms). Issue #683: Ocarina's Kokiri Forest on that phone was 'GPU-bound at 17.4 fps ... with the same fps and GPU time as the fixed floor'.
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683
  - Banana Native upstream: diff-base-to-android.patch.gz
  - Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1388
  - session log:146-147
  - Banana Native upstream: docs/reference/frame-rate.md:696

**L5-4**

- Banana Native upstream: dm/games/0400486024DEC000/README.md:116 "Hyrule Field: Auto 2345 / 27.5 ms, 300 → 2186 / 24.5 ..., 100 → 1110 / 16.3, 50 → 692 / 14.9"
- same file :167 "the draw distance gave 21.6 fps at Auto against 26.5 at 150 (GPU 24.8 ms against 33 ms)"; :126 "the draw-distance cut above is worth 26-40 % of GPU time"
- same file :175 "The five switches from issue #636 together: −10.1 ms GPU busy p50 (19.9 ms, +2.2 pace fps; lower in 9 of 9 pairs"; :102 "GPU 42.7 ms a frame at 22 fps; Performance 39.0 ms (24.4 fps) ... Full vegetation off 41.0 ms"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/636 (2026-11-24): "DM_OOT_DRAW_DISTANCE=80 ... DM_OOT_FOG_AT_CUT=3 ... DM_OOT_FOLIAGE_DISTANCE=35 ... DM_OOT_LOD_SCALE=0.5 ... DM_OOT_SHADOW_RANGE=50"
- Re-check (confirmed): Game README:116, :126, :167, :175 and :102 read as quoted; issue #636 (2026-11-24) lists the five switches. Limits: the field and market figures are Adreno 840; the walk's 21.6 and 26.5 fps are 'first, valid-looking windows' of runs that reached thermal status 3; the Odin 3 figure costs 'bare distance' and 'a thick white haze'. A second measured lever: foliage distance 25 alone, −3.8 ms (README:174).
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:102-175
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/636
  - Banana Native F7 source: docs/env_switches.tsv:303-312

**L5-5**

- Banana Native upstream: dm/games/0400486024DEC000/README.md:282-284 "/ no split / 30 fps, 181 passes / 20.0, 140 / 20.1, 136 / 22 /" and "/ 4 / 30 (cap), 313 / 17.8, 939 / 18.2, 573 / 18.8 /" (AYN Odin 3, Qualcomm 0x80320048, 2026-11-23)
- same file :299 "17.2 fps and 610 passes at n = 4, 16.2 and 763 at n = 3"; :277 "ran at 5.4 fps with 88 ms GPU busy (p50) with the key on and at 22-26 fps with 36-38 ms"
- Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:110-111 "for about 1 ms of GPU time at the 30 cap and about 1 fps uncapped in the field"; "recommend driver.id=8,driver.version>=0x80320000 option.DM_VK_OQ_SPLIT_PASS=on"
- Banana Native upstream: wiki/Game-Zelda-Ocarina-of-Time.md:40 "About 3 fps in the field on an Odin 3"
- Re-check (confirmed): Game README:277, :282-284 and :299, src game.tsv:110-111 and :135, upstream game.tsv:124 and the wiki's 'About 3 fps in the field on an Odin 3' read as quoted. The Fold 7 log adds a CPU cost: 1,370-1,819 render-pass begin and end calls a frame took 28-41 ms of encoder-thread time under the CPU caps (pace cost lines 1342-1591). Unknown: whether driver 0x80320027 loses the geometry at all.
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:277-299
  - Banana Native F7 source: dm/games/0400486024DEC000/game.tsv:107-111
  - Banana Native upstream: wiki/Game-Zelda-Ocarina-of-Time.md:40
  - session log:1342-1591

**L5-6**

- Banana Native upstream: dm/games/0400486024DEC000/README.md:9 "30.0 fps in every window ... the phone 51 → 62-64 C over a run, where uncapped it ran 37-38 fps from cool and 27-32 hot ... and warmed 50 → 74 C; a hot phone (67 C) cools under the cap (→ 63 C)" (Honor PNM-N49, 2026-11-10; sensor not named)
- Banana Native upstream: wiki/Side-Panel-In-Game.md:22 "A game's frame limit list is 60, 45, 40, 30, 20 fps"; our launcher: Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Prefs.java:178 "PACE_CAPS = {0, 45, 40, 30, 20}"
- Banana Native upstream: docs/reference/frame-rate.md:679 "832 MHz in Xenoblade Chronicles X ... at a 30 fps cap ..., GPU busy 9.8 ms of a 33.3 ms frame; Ocarina of Time the same."
- Re-check (confirmed): Game README:9, Side-Panel-In-Game.md:22, Prefs.java:178 and frame-rate.md:679 read as quoted; vka_dev.c:1402-1411 sends the fixed floor whatever the cap. Limits: the measurement is Link's house, which ran 37-38 fps uncapped ('Kokiri Forest runs below 30 anyway'), so outdoors a 30 cap does not bind. It was made on Qualcomm's driver, whose queue hint ran at 100 (frame-rate.md:668), so the cap saved heat with the floor on. The sensor is not named.
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:9
  - Banana Native upstream: wiki/Side-Panel-In-Game.md:22
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Prefs.java:178
  - Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1402
  - Banana Native upstream: docs/reference/frame-rate.md:668

**L5-7**

- Banana Native upstream: dm/games/0400486024DEC000/README.md:156 "The phone reached thermal status 3 within 5 minutes in every run, even after cooling to 40 degrees C first" (project measurement, 2026-11-16)
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/53 (2026-11-09, user report): "The phone throttled at the end (thermal status 2, CPU capped at ~2.5 GHz), which explains the 20–25 fps dips."
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/14 (closed 2026-11-09, user report, Samsung Galaxy Z Fold 8 SM-F971B): "throttle red: thermal status 1, headroom 0.90, CPU caps (MHz) 2227/3628 2227/4742"; "60 at the start, then 25-35 once throttled. No phone cooler."
- Banana Native upstream: android/README.md:152 "the PNM-N49's unfolded inner screen (2352x2172, nearly square"
- Re-check (corrected): Game README:156, issue #53 (2026-11-09) and issue #14 read as quoted. Limits: README:154-156 does not name the phone. Honor flags status 3 'at about 44 C' skin 'while the SoC has room' (LayerGuard.java:109) and its GPU still ran 1,200 MHz at status 3 (frame-rate.md:668). The Fold 8 Ocarina run had about 705 s of pipeline compiles; the Mario Kart run was a second session in a row. None tested cooling settings.
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:154-156
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/53
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/14
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:109
  - Banana Native upstream: docs/reference/frame-rate.md:668

**L5-8**

- Banana Native upstream: docs/reference/rendering.md:1726 "per pipeline 30-60 ms at full clocks and 150-500 ms with the CPU thermally capped at 1 GHz"
- same file :1739 "Qualcomm cold reached Kokiri Forest gameplay at 220 s with 141 s of long frames" (Honor PNM-N49, 2026-11-08); :1859 "the frame path's next pipeline call waits until every key is taken" (boot hold, DM_VK_PREPARE, absent from our base)
- session log:365 "prewarm: 3469 pipeline keys of earlier runs made ahead on 4 background threads"; :863 "42512 ms creating"
- Banana Native upstream: wiki/Getting-Higher-FPS.md:10 "A hot phone makes this slower ... Do not tune a game during this period."
- Re-check (corrected): rendering.md:1726, :1739 and :1860, Getting-Higher-FPS.md:10 and log :365 read as quoted. But log :380 says 'background pipeline compiles: 1 at once' (our memory patch), 1,670 pipelines were cache hits made in 3.6 s by frame 300 (:581), and status 4 was read before any of it (:123). The boot hold is 'Not yet run' on Qualcomm's driver (rendering.md:1861); commit 45d461cf: imported keys compiled in the hold 'stalled a cold Qualcomm run'.
  - Banana Native upstream: docs/reference/rendering.md:1726
  - Banana Native upstream: docs/reference/rendering.md:1860-1861
  - session log:380
  - session log:581
  - banana branch file: 0003-Banana-Native-F7-compile-less-at-once-when-the-phone.patch
  - Banana Native upstream: patches-since-base.txt.gz (commit 45d461cf, 2026-12-02)

**L5-9**

- Banana Native upstream: wiki/Heat-and-Battery.md:24-31 "The savings are **not measured yet** in watts"; "Do not run frame generation if the phone is already hot"; "Take the phone out of a case or let it cool between sessions"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Heat-and-Battery (page edited 2026-11-22; same text)
- Banana Native upstream: wiki/Troubleshooting.md:47 "Let it cool; a phone cooler helps"; Banana Native upstream: wiki/Installation.md:11 "Recommended: a phone cooler (strongly for Mario Kart World)"
- The gaps were checked by searching wiki/ and docs/ for charge, battery, case, cool, start: no line on charging during play or a start temperature.
- Re-check (confirmed): Heat-and-Battery.md:3 and :24-31, Troubleshooting.md:47 and Installation.md:11 read as quoted; the online page says 'moceure edited this page 2026-11-22 02:11:29 +03:00' with the same text. A search for 'charg' over the wiki and the player guides finds charging only for Prepare and shader updates; nothing on a start temperature or on cooling after Prepare. One measurement does appear in the advice: the Link's house cap (Game-Zelda-Ocarina-of-Time.md:41).
  - Banana Native upstream: wiki/Heat-and-Battery.md:24-31
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Heat-and-Battery
  - Banana Native upstream: wiki/Troubleshooting.md:47
  - Banana Native upstream: wiki/Installation.md:11

**L5-10**

- Banana Native upstream: wiki/Quick-Start.md:16 "This takes from 20 minutes to over an hour, once per game. Keep the phone on the charger."
- Banana Native upstream: wiki/Heat-and-Battery.md:18 "Preparation heats the phone; keep it charged"; Banana Native upstream: wiki/First-Start-and-Prepare.md:3 "on a Windows PC or a Mac, which is much faster"
- Banana Native upstream: wiki/Live-Shader-Building.md:10 "the phone does extra work in the background and can get warmer"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/627 (2026-11-23, user report, AYN Thor): "excessive CPU — 374 s of CPU inside a 300 s window"; "Today nothing in `PackService` asks whether a game is running."
- Re-check (confirmed): Quick-Start.md:16, Heat-and-Battery.md:18, First-Start-and-Prepare.md:3, Live-Shader-Building.md:10 and issue #627 (AYN Thor, 2026-11-23) read as quoted. Updates: PR #655, 'pause Prepare (:pack) while a game (:game) is running', merged into android 2026-11-30 13:25 +01:00, not in our base. packing.md:404: 'Mario Tennis Fever's 35,045 shaders in about 14 minutes on a Galaxy Z Fold 7'. packing.md:373: Prepare now pauses at CRITICAL.
  - Banana Native upstream: wiki/Quick-Start.md:16
  - Banana Native upstream: wiki/Live-Shader-Building.md:10
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/627
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/655
  - Banana Native upstream: docs/reference/packing.md:404
  - Banana Native upstream: docs/reference/packing.md:373

**L5-11**

- Banana Native upstream: docs/env_switches.tsv:484 "DM_THERMAL_CAP ... holds the frame step at 30 fps while iOS reports a serious or critical thermal state"
- Banana Native upstream: diff-base-to-android.patch.gz (hle_nvn.c context): "// Thermal cap (iOS): while the device is thermally serious or worse"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:183 "if (thermal >= PowerManager.THERMAL_STATUS_MODERATE // headroom >= 1.0f // cap < 0.65f) lv = 2;"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703 (open; commit of 2026-11-28 titled "add thermal-aware NPU/GPU/CPU throttling relief"; the commit page returned HTTP 403)
- Re-check (corrected): upstream env_switches.tsv:484, hle_nvn.c:2272 and Overlay.java:183 read as quoted; dm_thermal_now() is a weak stub returning -1 with no Android definition (hle_nvn.c:2043), so the cap never fires. But LayerGuard.java:157-160 cuts the live shader build to one worker when warm. PR #703 is readable at pulls/703.patch: DM_VK_GPU_FLOOR_THERMAL 'caps GPU clock floor at 75 %' from status LIGHT or headroom 0.80. It is a floor relief, open, on preview.
  - Banana Native upstream: docs/env_switches.tsv:484
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2272
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:183
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:157
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703.patch

**L5-12**

- Banana Native upstream: wiki/Tested-Devices.md:26 "Samsung SM-F971B / Adreno 840 / 17 / Ocarina of Time, Donkey Kong Bananza"
- Banana Native upstream: wiki/Device-Reports.md:25 "samsung SM-F971B / 17 / 840 / system / ... / 0.2.5 / Runs / 28.7"; :35 "samsung SM-S931B / 16 / 830 / system / ... / Runs / 30"; :10 the median "includes loading and stalls"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/14 (closed 2026-11-09): "Samsung Galaxy Z Fold 8 (SM-F971B)". A tracker search for "Fold 7" on 2026-12-02 found no Fold 7 report.
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases (v0.3.54, 2026-11-28): "It comes at least two weeks after this one, and its date is announced first."; "678 commits to android since this release"
- Re-check (confirmed): Tested-Devices.md:26, Device-Reports.md:25, :35 and :10 and the releases page (v0.3.54, 2026-11-28 15:10 +01:00, '678 commits to android since this release') read as quoted; no 'F966' in either list. Two corrections to its notes: upstream's reference pages do mention a Fold 7 (packing.md:404, memory.md:880), and Galaxy S25 system-driver logs already show the KGSL floor line (issues #264 and #338), so a Fold 7 log would not be the first.
  - Banana Native upstream: wiki/Tested-Devices.md:26
  - Banana Native upstream: wiki/Device-Reports.md:25
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/264
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338
  - Banana Native upstream: docs/reference/memory.md:880

## Found by the re-check

- CPU caps bound the Fold 7 scene too. Log pace cost lines 1342-1591: encoder thread on a core 48-75 ms a frame, 28-41 ms of it in 1,370-1,819 render-pass begin and end calls (Keep cave walls at every 3rd report; vka_enc.c:573), CPU capped at 1.15-2.0 GHz. A full-clock GPU alone would have given under about 20 fps (inferred).
- Same-chip Samsung reports. Issue #636, comment of 2026-11-25: 'on S25 ... Kokiri forest i was getting 30fps and now between 9-17'. Issue #264 (Galaxy S25, v0.3.22, 2026-11-14): thermal status 2 throughout, CPU 'goes down to 1.7 Ghz' in play, log median 30 fps. Odin 3 figures (with a fan) are an upper bound for a fanless Samsung.
- PR #655 'android: pause Prepare (:pack) while a game (:game) is running' was merged into android on 2026-11-30 13:25 +01:00 (git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/655). Our v0.3.54 base lacks it (no ACTION_GAME_START in src/android), so a Prepare or shader job can still run beside the game in our build.
- PR #703's thermal commit is readable at pulls/703.patch (patch 6/8, 2026-11-28): a cached thermal reading in the host (vka_thermal_cached) and DM_VK_GPU_FLOOR_THERMAL, which from status LIGHT or headroom 0.80 caps the floor at 75 % and makes it adaptive, releasing at 0.72. Prior art for our own rule; on host-DCVS KGSL 75 % is still the highest clock.
- Thermal status numbers are maker-specific. Honor test phone: severe (3) 'at about 44 C' skin 'while the SoC has room' (LayerGuard.java:109), GPU still 1,200 MHz at status 3 (frame-rate.md:668), status 2 'within 2 minutes of the game alone' (LayerGuard.java:118). Fold 7: status 4 with the GPU at 160 MHz. Compare clocks, not status numbers, across phones.

## Open questions

- With DM_VK_GPU_FLOOR=0 on the Fold 7's system driver, does Ocarina of Time still reach 30 fps in light scenes, or does the governor settle at 20 fps? Upstream never ran floor 0 on a Qualcomm system driver (PR #710: "Not run").
- Which GPU clock cap does the Fold 7 apply at thermal status 0, 1 and 3? Our logs give only status 2 (525 MHz) and status 4 (160-222 MHz).
- What does Link's house cost on an Adreno 830? Upstream measured it only on an Adreno 840 (18.8-25.5 ms).
- Does Keep cave walls cost the same 2-3 fps outdoors on driver 512.800.39 as on the Odin 3's 512.800.72?
- Does the ADPF session on One UI move a userspace GPU cap in menus, as it did on the Odin 3 (734 MHz down to 389-525 MHz)?
- Was a Prepare, shader update or packer job running during the earlier runs of the evening (6-7 GB in zram)? The game's own log cannot show it.
- What does the thermal relief in open PR #703 do? The commit page was blocked (HTTP 403).
- How long does a Fold 7 take to fall from status 4 to status 0, and does a cooler hold status 1 or lower for 30 minutes in Hyrule Field? Nothing upstream measures a phone without a fan for 30 minutes on this chip.

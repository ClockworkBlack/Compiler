# Run E, 4 December 2026: the same route with the Black Shark Magnetic Cooler 6 Pro

The owner's notes and readings for [2026-12-04-030731-fold7-oot-run-e-cooler.log](2026-12-04-030731-fold7-oot-run-e-cooler.log). Same build, settings and route as [run A](2026-12-04-run-a-notes.md); the one planned change is the cooler.

## Set-up

- Charged 28 % to 50 % (about 16 W, battery 33–34 °C while charging), unplugged at 2:44, rested screen off. At 3:01: skin 29.1 °C, headroom 0.47, battery 26.1 °C (a near-rested reading; run A started at 0.70).
- Cooler on its own magnetic sheet on the camera-side back, its own 40 W charger, Intelligent mode, lights off; attached after the start check passed. Phone unplugged, open, on a stand.
- Room 69 °F (20.6 °C). **The apartment's AC ran for about 4–5 minutes before 3:34 and blew toward the phone**: a confound for the porch minutes 3:29–3:34.

## Times (local)

| Time | What |
|---|---|
| 3:05–3:06 | Game started; restarted at 3:07 with the cap set to 30 |
| 3:08 | Headroom 0.61 at the title screen |
| 3:10 | Cooler on; 3:11 in Link's house (save loaded 03:11 by the log) |
| 3:12–3:13 | Overlay battery 21 °C, 48 % |
| 3:14, 3:15, 3:21 | Cooler re-seated (it slid on the sheet; once moved for a clearer air path) |
| 3:19 | Battery 19 °C, 42 % |
| 3:23 | Headroom 0.77; 30–31 fps in the house |
| 3:24–3:25 | Cap set to 20; cooler re-seated; on Link's porch facing the village |
| 3:29 | 11 fps, battery 24 °C (the cooler had likely slid) |
| 3:30 | Cooler re-seated; battery 17 °C, 33 % |
| 3:29–3:34 | AC blowing toward the phone; off at 3:34 |
| 3:41 | Game stopped; 3:42 cooler off, the glass under it dry |

## Read from the log

| Log time | Thermal | Headroom | GPU cap | CPU caps | fps | View |
|---|---|---|---|---|---|---|
| 03:12–03:14 | 0 | 0.75–0.78 | 1,050–1,200 | 2.0–2.2 GHz | 25–26 | house, cap 30 |
| 03:15–03:24 | 0 | 0.76–0.80 | 900–967 | 2.4–2.7 GHz | 26–30 | house |
| 03:25–03:33 | 2 | 0.85–0.94 | 967–1,200 | 2.7–3.5 GHz | 12–15 | porch, cap 20 |
| 03:34 | 1 | 0.83 | 1,200 | 3.5 / 4.5 GHz | 12 | porch |
| 03:35–03:41 | 0 | 0.69–0.74 | **1,200** | **3.5 / 4.5 GHz** | **12** | porch |

*Checked at the log, 5 Dec 2026 (the audit):* the porch's first minute, 03:25:04–03:26:04, read 15.0–19.9 fps with cpu6–7 at their cap; 03:26–03:33 read 10.7–15.3 (median 11.9).

| View | Run A (no cooler) | Run E (cooler) |
|---|---|---|
| Inside Link's house, cap 30 (about 1,025 draws) | 21.9 fps at status 3, GPU cap 660 MHz | **28.8 fps** median at status 0, GPU cap 900–1,200 MHz; 29–30 fps from 3:16 |
| Porch facing the village, cap 20 (about 3,090 draws) | 12.2 fps at status 3, GPU 76 ms at 734 MHz | **about 12 fps** even at status 0 with every cap at its top: GPU 48.5 ms at 1,200 MHz; the host's frame (the replay thread's recording) 84 ms a frame, 43 of its own CPU work and 41 waiting for the encoder thread, which ran 61 ms a frame |
| Worst thermal status | 3 from minute 3, held for 27 min | 2 for 9 min on the porch (while the cooler was slipping), then 0 |
| After stopping | skin 42.0 °C, status 3, battery 36.4 °C | skin 29.9–31.7 °C, status 0, battery 16.1–21.1 °C |

*Corrected 4 Dec 2026:* the porch row gave "host CPU about 43 ms a frame". That figure is the replay thread's own CPU time only ("its CPU" on the pace line). The host's frame was 84 ms: 43 ms of work plus 41 ms waiting for the encoder thread to drain ("encoder drain" on the pace cost line), and the encoder thread was on a core 61 ms a frame, 33 ms of it in 1,822 pass calls (about 909 render passes; *corrected 5 Dec 2026:* the cost line's "passes" counts begin, end and clear calls) (medians of the status-0 windows, 03:35–03:41; [timeline.tsv](../../../chain-inbox/2026-12-04-fold7-runs/timeline.tsv)). At 11.9 fps a frame lasts 84 ms, the recording's length: the host, not the GPU's 48.5 ms, set the frame.

Also in this log: the GPU clock floor read `KGSL 100 % (0)` in every play window; MemAvailable fell to 922 MiB (line 1244; 1,289 in the `[mem]` lines; *corrected 5 Dec 2026* from 1,289), 5,167 MiB of the game in compressed swap, swap in use 2,898 to 8,829 MiB.

## After

`2026-12-04-0342-thermalservice-after-run-e.txt` (its "Cached temperatures" block repeats run A's values except the skin, 37.6 °C at status 0 against run A's 45.0 °C at status 3, and is stale; the "Current" block is this run): status 0, skin 31.7 °C, chip 29.8 °C, battery cell under the cooler 16.1 °C, the other cell 25.6 °C. The cool-down check at 3:43 read READY at once: skin 29.9 °C, headroom 0.50, battery 21.1 °C.

## Also stored

`2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log` and its digest: an 85-second session of 2 Dec 16:24 that started at thermal status 2 (headroom 0.89, battery 35 °C; the warm-start notice was shown and the game started after 8 s) and that Android closed in the background for memory.

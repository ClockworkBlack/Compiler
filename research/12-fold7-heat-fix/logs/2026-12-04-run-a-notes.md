# Run A, 4 December 2026: the baseline (bare phone, no cooler)

The owner's notes and readings for [2026-12-04-013335-fold7-oot-run-a.log](2026-12-04-013335-fold7-oot-run-a.log) (Banana Native F7 build `3924821`, Ocarina of Time, settings as on 1 December: Draw distance Auto, Keep cave walls on, Automatic settings off).

## Set-up

- Phone charged to 57 %, unplugged, restarted; heat check READY after 2.5 min (skin 35.6 °C, headroom 0.69, battery 33.3 °C; 4,706 MiB in compressed swap minutes after the restart; *corrected 5 Dec 2026:* this said "still", but zram starts empty at boot, so the swap had refilled [inferred]).
- Open, on a stand, out of its case, no cooler. Room 70 °F (21.1 °C) at 21:18, 69 °F (20.6 °C) at the end.

## Times (local)

| Time | What |
|---|---|
| 1:33 | All other apps closed; game started (log 01:33:35) |
| 1:35–1:42 | Title screen; headroom 0.72–0.74, down to 0.70 at 1:42 (start check passed, `GPU MHz 160/1200`) |
| 1:45 | In Link's house, cap 30 (save loaded at 1:44:13 by the log) |
| 1:46–1:47 | Saved; saved again with the view inside the house |
| 1:56 | The Fold's taskbar came up briefly over the game |
| 1:57 | Back near the bottom of the camera noticeably warm; 19 fps, then 23 at 1:58 (outdoors, cap still 30) |
| 1:59–2:00 | On Link's porch facing the village; cap set to 20 |
| 2:13 | Headroom 1.00 |
| 2:14 | 12 fps at the 20 cap; game stopped |

## Read from the log

| Log time | Thermal | Headroom | What |
|---|---|---|---|
| 01:44:13 | 0 | 0.71 | Save loads: GPU to 1,200 MHz, CPU caps one step under the top (3,321 / 4,089), falling to 2,227 / 2,246 over the next 10 s, floor 100 % (corrected 5 Dec 2026) |
| 01:44:23 | 1 | 0.84 | 10 s later |
| 01:44:48 | 2 | 0.92 | 35 s after the load |
| 01:47:08 | 3 | 1.00 | 3 min after the load |
| 01:47 to 02:14 | 3 | 0.96–1.00 | Held at the severe line for 27 min: GPU cap 607–900 MHz, CPU caps 1,785–2,745 MHz |

| View, at thermal status 3 | Draws | fps | GPU ms (at cap) | Replay thread's CPU ms | GPU cap |
|---|---|---|---|---|---|
| Inside Link's house, cap 30 | about 1,055 | 21.9 | 36.0 | 33.0 | 660 MHz |
| Link's porch facing the village, cap 20 | about 3,250 | 12.2 | 76.0 | 40.8 | 734 MHz |

*Corrected 4 Dec 2026:* the fifth column was headed "Host CPU ms". It is only the replay thread's own CPU time ("its CPU" on the pace line). The host's frame, the replay's recording, was 45.5 ms in the house and 82.1 ms on the porch, of which 11.3 and 39.2 ms were spent waiting for the encoder thread ("encoder drain"); the encoder thread was on a core 22.1 and 58.1 ms a frame (medians; [timeline.tsv](../../../chain-inbox/2026-12-04-fold7-runs/timeline.tsv)). On the porch both sides were near the frame (82 ms at 12.2 fps): the host's 82 ms and the GPU's 76 ms.

Scaled by clock to 1,200 MHz the porch view needs about 46 ms of GPU a frame, the house about 20 ms.

Other lines: the warm-up held (prewarm finished in 3.5 s; no slow compiles); the GPU clock floor read `KGSL 100 % (0)` in every play window; MemAvailable fell to 1,090 MiB and 5,190 MiB of the game's own memory went to compressed swap (swap in use 3,610 to 6,878 MiB).

## After

`2026-12-04-0214-thermalservice-after-run-a.txt`: thermal status 3; skin 45.0 °C at the peak, 42.0 °C seconds after the stop; AP 50.3 °C; battery 32.7 to 36.4 °C.

Cool-down (`heat wait`, phone open, screen off, unplugged): skin 42.0, 40.2, 39.9, 38.3, 37.4, 36.7, then 36.0 °C and READY after 3.0 min; battery 36.4 to 33.1 °C.

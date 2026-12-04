# Data: the Fold 7 sittings of 3 and 4 December 2026

Staged for the chain (see [README.md](README.md)). Every line is [F7]: measured on the owner's Galaxy Z Fold 7, SM-F966U1, F7 build `3924821`, Ocarina of Time, Qualcomm system driver 512.800.39. A dash in the Source column marks a line that records missing data. Times are local.

Short source names: **A** = `research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log`, **E** = `…/2026-12-04-030731-fold7-oot-run-e-cooler.log`, **W** = `…/2026-12-03-204735-fold7-oot-title-warmup.log`, **T** = [timeline.tsv](timeline.tsv) (one row a five-second pace line of W, A and E), **R** = [readings.tsv](readings.tsv), **C** = [charging-events.tsv](charging-events.tsv), **notes A / E** = the owner's run notes in that logs folder.

## The phone's own heat table and platform

| ID | Data | Label | Source |
|---|---|---|---|
| RD1 | Skin thresholds (`mHotThrottlingThresholds`): 38.0, 40.0, 42.0, 45.0, 47.0, 60.0, 90.0 °C. Headroom thresholds: NaN, 0.8333, 0.90, 1.00, 1.0667, 1.5, 2.5. So light 40 °C, moderate 42, severe 45, critical 47; headroom = (skin − 15) / 30 | [F7] | `logs/2026-12-03-thermalservice.txt` lines 33–35; the same in both later dumps |
| RD2 | Battery thresholds: emergency 55 °C, shutdown 85 °C; no lower battery steps | [F7] | same file, line 32 |
| RD3 | The skin sensor reports status 1 from about 38 °C (38.7 °C current, 39.8 cached, `mStatus=1`) | [F7] | same file, lines 18, 27 |
| RD4 | `f7 doctor`, 3 Dec 20:45: kernel `6.6.57-android15-8-…-4k`, page size 4096; `gpuclk` Permission denied, `max_pwrlevel` 0 and `thermal_pwrlevel` 0 readable; GameNative's game modes `standard, custom`; Samsung's `libperfsdk.performance.samsung.so` present | [F7] | owner's doctor bundle `20261203-204501-doctor` (raw files 0002, 0003, 0015, 0018, 0014; not stored here) |
| RD5 | `/proc/meminfo`, 3 Dec: MemTotal 15,465,172 kB, MemAvailable 9,021,800 kB, SwapTotal 20,971,516 kB, SwapFree 16,640,764 kB (4.1 GiB in use), a `zram0` line 1,408,068 kB. `/proc/swaps`: Permission denied | [F7] | `logs/2026-12-03-meminfo.txt` |
| RD6 | Over adb: `/sys/class/power_supply/battery/current_now` Permission denied; `dumpsys battery` prints `current now` (4,032,812 µA while charging) and per-event `current_avg`, voltage and temperature | [F7] | owner's terminal (chat, 4 Dec 02:4x); C |
| RD7 | A restart left 4,706 MiB in compressed swap (heat check at 01:28 after a fresh restart) | [F7] | R, RR3 |

## The clocks against headroom, at thermal status 0

| ID | Data | Label | Source |
|---|---|---|---|
| RD8 | CPU caps rise as headroom falls, all at status 0: 2,745 / 2,649–3,072 MHz at 0.77–0.78; 3,072 / 3,513–3,840 at 0.75; the top clocks 3,532 / 4,473 at 0.73 and under | [F7] | W overlay lines 244, 845; T (warmup-3dec rows) |
| RD9 | GPU cap at status 0: 1,200 MHz at headroom up to about 0.75; 1,050–1,200 at 0.75–0.78; **900–967 MHz at 0.76–0.80** (Link's house, run E, 03:15–03:24) | [F7] | T (run-e rows 03:12–03:24) |
| RD10 | At the title screen with the floor at 0 the GPU ran 160 of 1,200 MHz (`GPU MHz 160/1200`) | [F7] | T (all three runs' title rows); owner's screen, 01:42 |

## Warm-up, charging and rest

| ID | Data | Label | Source |
|---|---|---|---|
| RD11 | The pipeline warm-up finished: `prewarm: 3286 of 3476 pipeline keys in 4.7 s` (3 Dec), `in 3.5 s` (run A); no `took … ms (prewarm)` line in either | [F7] | W line 501; A line 460 |
| RD12 | Charging on the owner's wall charger: `current_avg` 3.9–4.0 A at 4.17–4.20 V (about 16.5 W), battery 33.1–34.1 °C, `hvc:true` | [F7] | C rows 02:42–02:43 |
| RD13 | Between 02:41:00 and 02:41:38 the charger connection dropped and came back 8 times | [F7] | C |
| RD14 | Unplugged at 02:43:47, screen off, open: battery 34.1 → 25.2 °C by 02:57 (room 20.6 °C); rest draw 63–90 mA at 3.9 V, about 0.3 W | [F7] | C |
| RD15 | 03:01, after 15 min unplugged, screen off: thermal 0, skin 29.1 °C, headroom 0.47, battery 26.1 °C | [F7] | R, RR6 |
| RD16 | 21:18 (3 Dec), on the charger, screen off: skin 34.3 °C, headroom 0.64, battery 31.7 °C, room 21.1 °C | [F7] | R, RR2 |
| RD17 | A heat check at READY idle does not hold at the title screen: 0.69 idle (01:28) rose to 0.72–0.74 at the title screen and took about 8 min to fall back to 0.70 | [F7] | R, RR3; notes A 1:35–1:42; T (run-a rows 01:34–01:43) |

## Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20)

| ID | Data | Label | Source |
|---|---|---|---|
| RD18 | Start: headroom 0.70 at 01:43:23 (title screen), after a restart; room 20.6–21.1 °C; phone open on a stand, case off, unplugged | [F7] | T; notes A |
| RD19 | The save loaded at 01:44:13. Status 1 at +10 s (headroom 0.84), status 2 at +35 s (0.92), status 3 at +2 min 55 s (1.00) | [F7] | T (run-a rows 01:44:13–01:47:08) |
| RD20 | From 01:47 to 02:14 thermal status 3 held, headroom 0.96–1.00; GPU cap 607–1,050 MHz (mostly 607–734), CPU caps 1,785 / 1,689 to 2,745 / 2,841 MHz | [F7] | T |
| RD21 | Link's house, cap 30, about 1,055 draws, at status 3: 21.9 fps median, GPU 36.0 ms a frame at a 660 MHz cap; the host's frame (the replay thread's recording) 45.5 ms: its own CPU 33.0, waiting for the encoder thread 11.3, for the GPU 2.1; the encoder thread 22.1 ms on a core, 13.9 of it in 576 render passes. *Corrected 4 Dec:* the 33.0 ms was called "host CPU"; it is the replay thread's CPU alone | [F7] | T (run-a rows with 1,000–1,100 draws; medians) |
| RD22 | Link's porch facing the village, cap 20, about 3,250 draws, at status 3: 12.2 fps, GPU 76.0 ms at a 734 MHz cap; the host's frame (the replay's recording) 82.1 ms: its own CPU 40.8, waiting for the encoder 39.2, for the GPU 1.5; the encoder thread 58.1 ms on a core, 31.8 of it in 1,869 render passes. *Corrected 4 Dec:* the 40.8 ms was called "host CPU" | [F7] | T (run-a rows with 3,200–3,400 draws; medians) |
| RD23 | The GPU clock floor read `KGSL 100 % (0)` in every play window, `0 %` at the title screen | [F7] | T (floor column) |
| RD24 | MemAvailable fell to 1,090 MiB; 5,190 MiB of the game's own memory in compressed swap; swap in use 3,610 → 6,878 MiB | [F7] | A `[mem] rss` lines (`f7 heat log`) |
| RD25 | End (02:14): thermal 3, skin 45.0 °C cached / 42.0 now, chip (AP) 50.3 / 43.0, battery 32.7 / 36.4 | [F7] | R, RR4 |
| RD26 | Cool-down, open, screen off, unplugged: skin 42.0 → 36.0 °C, headroom 0.90 → 0.70, battery 36.4 → 33.1 °C; READY after 3.0 min | [F7] | R, RR5 |
| RD27 | The owner felt the back near the bottom of the camera "noticeably warm" at 1:57 | [F7] | notes A |

## Run E: as run A, plus the Black Shark Magnetic Cooler 6 Pro

| ID | Data | Label | Source |
|---|---|---|---|
| RD28 | Cooler BR62 on its magnetic sheet over the camera-side back, its own 40 W charger, Intelligent mode, lights off, attached after the title-screen check; phone unplugged, open, on a stand | [F7] | notes E; the cooler's manual |
| RD29 | Start: headroom 0.60 at the overlay's first line (03:0x), battery 27 °C; the phone had rested about 20 min after a charge | [F7] | E line 244 (overlay); RD15 |
| RD30 | Confounds written down by the owner: the cooler slid and was re-seated at 3:14, 3:15, 3:21, 3:24–3:25, 3:30; the apartment's AC ran about 3:29–3:34 and blew toward the phone | [F7] | notes E |
| RD31 | Link's house, cap 30, about 1,025 draws, 03:12–03:24: status 0 throughout, headroom 0.75–0.80, GPU cap 1,200 then 900–967, CPU caps 2.0–2.7 GHz; **28.8 fps median, 29–30 fps from 03:16**; GPU 21–27 ms; the host's frame (the replay's recording) 32–41 ms (median 34.5): its own CPU 24–32, waiting for the encoder 8–9; the encoder thread 16–20 ms on a core. *Corrected 4 Dec:* "host CPU 24–33 ms" was the replay thread's CPU alone | [F7] | T (run-e rows 03:12–03:24; ranges p10–p90) |
| RD32 | Porch, cap 20, about 3,090 draws: 03:25–03:33 status 2 (headroom 0.85–0.94); 03:34 status 1; **03:35–03:41 status 0, headroom 0.69–0.74, GPU cap 1,200 and CPU caps 3,532 / 4,473 (every clock at its top; two windows at 03:36:33–38 read 1,050–1,100 MHz and 2,918 / 3,283), 11.8–12.3 fps; GPU 48.5 ms a frame; the host's frame (the replay's recording) 84 ms: its own CPU 43, waiting for the encoder 41, for the GPU 0.1; the encoder thread 61 ms on a core, 33 of it in 1,822 render passes; recording start to GPU end 94 ms** (medians). *Corrected 4 Dec:* "host CPU 42–44 ms" was the replay thread's CPU alone | [F7] | T (run-e rows 03:25–03:41) |
| RD33 | Battery temperature on the overlay during play: 21 °C (3:12), 19 (3:19), 24 (3:29, the cooler had slid), 17 (3:30); 18–20 °C in the overlay's log lines; room 20.6 °C | [F7] | notes E; E overlay lines |
| RD34 | End (03:42): thermal 0, skin 31.7 °C, chip 29.8 °C, battery cell under the cooler 16.1 °C, the other cell 25.6 °C; the glass under the cooler dry | [F7] | R, RR7; notes E |
| RD35 | Cool-down check at 03:43: READY at once: skin 29.9 °C, headroom 0.50, battery 21.1 °C | [F7] | R, RR8 |
| RD36 | Battery 51 % at 03:07, 24 % at 03:41: 27 % in 34 min | [F7] | E overlay lines 244 ff.; the 03:41:15 log's overlay line |
| RD37 | Floor `KGSL 100 % (0)` in every play window; MemAvailable fell to 1,289 MiB; 5,167 MiB of the game in compressed swap; swap in use 2,898 → 8,829 MiB | [F7] | T; E `[mem] rss` lines |

## Other

| ID | Data | Label | Source |
|---|---|---|---|
| RD38 | 2 Dec 16:24: start at thermal 2, headroom 0.89, battery 35 °C; the warm-start notice was shown and the game was started after 8 s; Android closed it in the background for memory after about 85 s | [F7] | `logs/2026-12-02-162444-…log` line 47 and its digest |
| RD39 | Shark Arsenal (`com.blackshark.flutter_toolbox`, Google Play, developer MYGT): install-time grants include `AD_ID`, `ACCESS_ADSERVICES_AD_ID`, `ACCESS_ADSERVICES_ATTRIBUTION`, `freemme.permission.msa`, `RECEIVE_BOOT_COMPLETED`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`; no runtime permission granted when read | [F7] | owner's `dumpsys package` output (chat, 4 Dec) |
| RD40 | The cooler's manual: modes Overclocking (the default when unconfigured), Intelligent, Silent, Custom; one press cycles, double press switches lighting, long press turns off; needs a charger of 40 W or more; for phones without magnets, stick the included plate on the hot area | [vendor] | the printed manual (owner's photos, 4 Dec) |
| RD41 | Wireless debugging switched itself off several times during the night; `adb pair` plus `adb connect` lists the phone twice and the kit then refuses to pick | [F7] | owner's terminal (chat) |
| RD42 | The game page's Share log sends only the newest log; older logs are readable with `adb shell ls` and `adb pull` in `/sdcard/Android/data/dev.nxnative.android.f7/files/logs/` | [F7] | owner's terminal (chat, 4 Dec) |
| RD43 | — Not measured: room humidity; the room temperature at the phone during the AC minutes; battery watts during play (the kit's bench was not run); the fully rested values after hours | — | — |

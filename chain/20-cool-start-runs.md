# Link 20: the runs of 3–4 December: heat table, clocks, memory and the cooler

**Question.** With the phone's own heat table read, a finished warm-up and the first runs from a cool start, bare (run A) and with the Black Shark cooler (run E), what limits Ocarina on this phone, and what does a cool start buy?

**Rests on:** links 5, 7, 10, 11 and 18, chiefly D5.38, L5.22, C5.12, C5.13, L5.25, C5.4, L11.3, C11.5, S5.1 and the open items O9.1, O9.2, O9.5, O9.8 and O9.11 it answers in whole or part. **Leads to:** [link 21](21-measuring-on-the-phone.md) (how these numbers are measured and how far they can be trusted), [link 9](09-next-data.md), and back into links 5, 7 and 11, whose rows name the lines here that replace them.

**Read in full:** [the tables of the runs](../research/12-fold7-heat-fix/runs-2026-12-04/README.md), the stored [logs and the owner's run notes](../research/12-fold7-heat-fix/logs/), and [report 14](../research/14-expert-measurement-gaps/README.md) (where the lines here differ from it, the lines win: they were computed from the windows, the report from summaries). The memory-map lines come from [the memory-maps track](../research/memory-maps/README.md).

**How the sources are written.** **W** is the [title-screen warm-up log of 3 Dec](../research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log), **A** the [run A log](../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log), **E** the [run E log](../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log), with a line number; **T** is [timeline.tsv](../research/12-fold7-heat-fix/runs-2026-12-04/timeline.tsv) (one row a five-second pace line of W, A and E), **R** [readings.tsv](../research/12-fold7-heat-fix/runs-2026-12-04/readings.tsv), **C** [charging-events.tsv](../research/12-fold7-heat-fix/runs-2026-12-04/charging-events.tsv), **dv** [derived.tsv](../research/14-expert-measurement-gaps/derived.tsv) (95 % intervals by stationary bootstrap over the windows, [derive.py](../research/14-expert-measurement-gaps/derive.py)); **notes A** and **notes E** are the owner's [run A](../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md) and [run E](../research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md) notes. Times are the phone's local clock. All on F7 build `3924821` (build 4's line), Ocarina of Time, Qualcomm's system driver 512.800.39.

Folded in on 8 December 2026 from the staged lines of 4–5 December (runs RD, RL, RC, RO; expert pass XD, XL, XC, XO; merged branches MD, MO). Each [F7] line was checked again at T, R, C or the log it names on 5 or 8 December; the memory-map lines (D20.49–D20.53) were checked at the memory-maps reports on 8 Dec.

## Data

### The phone's own heat table and platform

| ID | Fact | Label | Source |
|---|---|---|---|
| D20.1 | `dumpsys thermalservice`, 3 Dec: the skin sensor's `mHotThrottlingThresholds` are 38.0, 40.0, 42.0, 45.0, 47.0, 60.0, 90.0 °C, and the headroom thresholds NaN, 0.8333, 0.90, 1.00, 1.0667, 1.5, 2.5. In Android's order (none, light, moderate, severe, critical, emergency, shutdown): light 40, moderate 42, severe 45, critical 47 °C; the first slot, none, holds 38.0. The same in both later dumps (after run A and after run E) | [F7] | [thermalservice, 3 Dec](../research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt), lines 33–35; [after run A](../research/12-fold7-heat-fix/logs/2026-12-04-0214-thermalservice-after-run-a.txt); [after run E](../research/12-fold7-heat-fix/logs/2026-12-04-0342-thermalservice-after-run-e.txt) |
| D20.2 | Battery thresholds in the same dump: emergency 55 °C, shutdown 85 °C; no lower battery steps | [F7] | thermalservice, 3 Dec, line 32 |
| D20.3 | The skin sensor reported status 1 at 38.7 °C (cached 39.8 °C, `mStatus=1`), below the light line of D20.1: Samsung's sensor raises status 1 from about 38 °C, the value of the table's first slot | [F7] | thermalservice, 3 Dec, lines 18 and 27 |
| D20.4 | `f7 doctor`, 3 Dec: kernel `6.6.57-android15-8-…-4k`, page size 4,096; `gpuclk` Permission denied, while `max_pwrlevel` (0) and `thermal_pwrlevel` (0) are readable; GameNative's game modes `standard, custom`; Samsung's `libperfsdk.performance.samsung.so` present | [F7] | the owner's doctor bundle of 3 Dec (raw files 0002, 0003, 0014, 0015, 0018; not stored, as it holds the package list) |
| D20.5 | `/proc/meminfo`, 3 Dec: MemTotal 15,465,172 kB, MemAvailable 9,021,800 kB, SwapTotal 20,971,516 kB, SwapFree 16,640,764 kB (4.1 GiB in use), a `zram0` line of 1,408,068 kB. `/proc/swaps`: Permission denied | [F7] | [meminfo, 3 Dec](../research/12-fold7-heat-fix/logs/2026-12-03-meminfo.txt) |
| D20.6 | Over adb, `/sys/class/power_supply/battery/current_now` is Permission denied; `dumpsys battery` prints `current now` (4,032,812 µA while charging) and, per event, `current_avg`, voltage and temperature | [F7] | the owner's terminal (4 Dec); C |
| D20.7 | A restart did not empty the swap: the heat check right after a fresh restart read 4,706 MiB still in swap | [F7] | R, row RR3 |
| D20.8 | Samsung's firmware server lists build `F966U1UESECZK2` (Android 17) for this model on the XAA and USC channels, first read on 4 Dec | [vendor] | [the source pool's firmware page](../research/pool/vendor/firmware.md), "SM-F966U1" |

### The clocks against headroom, at thermal status 0

| ID | Fact | Label | Source |
|---|---|---|---|
| D20.9 | The CPU caps rise as headroom falls, all at status 0: 2,745 / 2,649–3,072 MHz at 0.77–0.78; 3,072 / 3,513–3,840 at 0.75; the top clocks 3,532 / 4,473 at 0.73 and under | [F7] | W, overlay lines 244 and 845; T, warm-up rows |
| D20.10 | The GPU cap at status 0: 1,200 MHz at headroom up to about 0.75; 1,050–1,200 at 0.75–0.78; 900–967 MHz at 0.76–0.80 (Link's house, run E, 03:15–03:24) | [F7] | T, run E rows 03:12–03:24 |
| D20.11 | The prime cluster's caps include 3,840 and 4,281 MHz as well as 4,473: the warm-up prints `1017/3840` at headroom 0.74 | [F7] | W, lines 870 and 890; T, warm-up rows |
| D20.12 | Run E's porch at status 0: `CPU MHz 2745/3532 1017/4473` (now/cap) on 58 of the run's 400 pace lines: the performance cluster ran 2,745 MHz under its top cap, the prime cluster sat at 1,017 MHz | [F7] | E, the `CPU MHz` fields |
| D20.13 | At the title screen, with the clock floor at 0, the GPU ran 160 of 1,200 MHz (`GPU MHz 160/1200`) in all three logs | [F7] | T, the title rows of W, A and E |

### Warm-up, charging and rest

| ID | Fact | Label | Source |
|---|---|---|---|
| D20.14 | The pipeline warm-up finished: `prewarm: 3286 of 3476 pipeline keys in 4.7 s` on 3 Dec and `in 3.5 s` in run A, each "3285 made, 1 already there, 0 dropped"; no `took … ms (prewarm)` line in either | [F7] | W, line 501; A, line 460 |
| D20.15 | Charging on the owner's wall charger: `current_avg` 3.9–4.0 A at 4.17–4.20 V (about 16.5 W), battery 33.1–34.1 °C, `hvc:true`; in 38 s the charger connection dropped and came back 8 times | [F7] | C, the charge rows |
| D20.16 | Unplugged, screen off, open: the battery fell from 34.1 to 25.2 °C in about 13 minutes (room 20.6 °C); rest draw 63–90 mA at 3.9 V, about 0.3 W | [F7] | C, the rest rows |
| D20.17 | After 15 minutes unplugged, screen off: thermal 0, skin 29.1 °C, headroom 0.47, battery 26.1 °C. Earlier, on the charger with the screen off: skin 34.3 °C, headroom 0.64, battery 31.7 °C, room 21.1 °C | [F7] | R, rows RR6 and RR2 |
| D20.18 | A heat check at READY idle does not hold at the title screen: 0.69 idle rose to 0.72–0.74 at the title screen and took about 8 minutes to fall back to 0.70 | [F7] | R, row RR3; notes A; T, run A rows 01:34–01:43 |

### Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20)

| ID | Fact | Label | Source |
|---|---|---|---|
| D20.19 | Start: headroom 0.70 at 01:43:23 at the title screen, after a restart; room 20.6–21.1 °C; phone open on a stand, case off, unplugged | [F7] | T; notes A |
| D20.20 | The save loaded at 01:44:13. Status 1 at +10 s (headroom 0.84), status 2 at +35 s (0.92), status 3 at +2 min 55 s (1.00) | [F7] | T, run A rows 01:44:13–01:47:08 |
| D20.21 | From 01:47 to 02:14 thermal status 3 held (331 of 332 pace lines), headroom 0.96–1.00; GPU cap 607–1,050 MHz (mostly 607–734), CPU caps 1,785 / 1,689 to 2,745 / 2,841 MHz | [F7] | T |
| D20.22 | Link's house, cap 30, about 1,055 draws, at status 3: 21.9 fps (95 % 21.6–22.2, 127 windows); GPU 36.0 ms a frame at a 660 MHz cap; recording thread 33.0 ms | [F7] | T, run A rows with 1,000–1,100 draws; dv, rows A_house |
| D20.23 | The porch facing the village, cap 20, about 3,243 draws, at status 3: 12.2 fps (11.8–12.4); GPU 76.0 ms a frame (74.8–81.5, 191 windows) with the window clock at a median of 734 MHz (interquartile 660–734); recording thread 40.8 ms (39.2–42.7) at CPU caps near 2.0 GHz | [F7] | T, rows with 3,200–3,400 draws; dv, rows A_porch |
| D20.24 | The GPU clock floor read `KGSL 100 % (0)` in every play window of runs A and E, `0 %` at the title screen | [F7] | T, the floor column |
| D20.25 | Memory in run A: MemAvailable fell to 1,090 MiB; 5,190 MiB of the game's own memory in compressed swap; swap in use rose from 3,610 to 6,878 MiB | [F7] | A, the `[mem] rss` lines (`f7 heat log`) |
| D20.26 | End: thermal 3, skin 45.0 °C cached / 42.0 now, chip (AP) 50.3 / 43.0, battery 32.7 / 36.4 °C | [F7] | R, row RR4 |
| D20.27 | Cool-down, open, screen off, unplugged: skin 42.0 → 36.0 °C, headroom 0.90 → 0.70, battery 36.4 → 33.1 °C; the heat check read READY after 3.0 minutes | [F7] | R, row RR5 |
| D20.28 | The owner felt the back near the bottom of the camera "noticeably warm" 13 minutes after the save loaded | [F7] | notes A |
| D20.29 | Run A's overlay logged eight battery readings, 51 % to 45 %, the last at status 3: its drain cannot be turned into watts | [F7] | A, the overlay lines |

### Run E: as run A, plus the Black Shark Magnetic Cooler 6 Pro

| ID | Fact | Label | Source |
|---|---|---|---|
| D20.30 | The cooler (model BR62) on its magnetic sheet over the camera-side back, on its own 40 W charger, Intelligent mode, lights off, attached after the title-screen check; phone unplugged, open, on a stand | [F7] | notes E |
| D20.31 | Start: headroom 0.60 at the overlay's first line, battery 27 °C; the phone had rested about 20 minutes after a charge (D20.17) | [F7] | E, line 244 |
| D20.32 | Confounds the owner wrote down: the cooler slid and was re-seated five times (3:14, 3:15, 3:21, 3:24–3:25, 3:30); the room's air conditioning ran about 3:29–3:34 and blew toward the phone | [F7] | notes E |
| D20.33 | Link's house, cap 30, about 1,022 draws, 03:12–03:24: status 0 throughout, headroom 0.75–0.80, GPU cap 1,200 then 900–967 MHz, CPU caps 2.0–2.7 GHz; 28.9 fps (95 % 27.2–29.9, 155 windows), 29–30 fps from 03:16; GPU 27.0 ms (25.1–27.1) at a median window clock of 900 MHz; recording thread 26.1 ms | [F7] | T, run E rows 03:12–03:24; dv, rows E_house |
| D20.34 | The porch, cap 20, about 3,084 draws: 03:25–03:33 status 2 (headroom 0.85–0.94); 03:34 status 1; 03:35–03:41 status 0, headroom 0.69–0.74, GPU at 1,200 MHz and CPU caps mostly 3,532 / 4,473: 11.9 fps (11.8–12.0); GPU 48.6 ms (48.5–48.6, 72 windows); recording thread 42.9 ms (42.6–43.2). At status 2 the same: 11.9 fps, 48.6 ms | [F7] | T, run E rows 03:25–03:41; dv, rows E_porch_s0 and E_porch_s2 |
| D20.35 | A pace-cost line of run E's porch at status 0: the encoder on a core 58.9 ms a frame, the replay thread 43.8 ms; the recording took 82.4 ms, of which "commit" 40.8 ms (encoder drain 39.0) | [F7] | E, line 14550 (`pace cost`) |
| D20.36 | Across all porch pace-cost lines the encoder's on-core time had a median of 61.0 ms a frame in run E (192 lines, range 31.9–65.8) and 58.1 ms in run A (194 lines, 39.6–83.2) | [F7] | A and E, every `pace cost` line after a pace line of over 2,500 draws |
| D20.37 | Run E's porch pace lines read "interval 3 100 %" with "window 20 fps, panel 60.00 Hz" | [F7] | E, lines 13759 and 13788 |
| D20.38 | The panel rate changed within a run: run E's pace lines read 30.00–30.01 Hz 194 times and 60.00–60.02 Hz 182 times; run A's also 120.03–120.04 Hz 70 times | [F7] | A and E, counts of `panel N Hz` |
| D20.39 | Battery temperature on the overlay during play: 21 °C (3:12), 19 (3:19), 24 (3:29, the cooler had slid), 17 (3:30); 18–20 °C in the overlay's log lines; room 20.6 °C | [F7] | notes E; E, overlay lines |
| D20.40 | End: thermal 0, skin 31.7 °C, chip 29.8 °C, the battery cell under the cooler 16.1 °C, the other cell 25.6 °C; the glass under the cooler dry. One minute later the heat check read READY at once: skin 29.9 °C, headroom 0.50, battery 21.1 °C | [F7] | R, rows RR7 and RR8; notes E |
| D20.41 | Battery 51 % at the start, 24 % 34 minutes later; the percent moved in steps of up to 4 % (50 → 46, 43 → 39) | [F7] | E, overlay lines from line 244 |
| D20.42 | Memory in run E: MemAvailable fell to 1,289 MiB; 5,167 MiB of the game in compressed swap; swap in use rose from 2,898 to 8,829 MiB | [F7] | E, the `[mem] rss` lines |

### The cooler and the tools around the runs

| ID | Fact | Label | Source |
|---|---|---|---|
| D20.43 | The cooler's printed manual: modes Overclocking (the default when unconfigured), Intelligent, Silent and Custom; one press cycles the mode, a double press switches the lighting, a long press turns it off; it needs a charger of 40 W or more; for phones without magnets, stick the included plate on the hot area | [vendor] | the printed manual (the owner's photos, 4 Dec) |
| D20.44 | Its app, Shark Arsenal (`com.blackshark.flutter_toolbox`, Google Play, developer MYGT), holds install-time grants including `AD_ID`, `ACCESS_ADSERVICES_AD_ID`, `ACCESS_ADSERVICES_ATTRIBUTION`, `freemme.permission.msa`, `RECEIVE_BOOT_COMPLETED` and `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`; no runtime permission was granted when read | [F7] | the owner's `dumpsys package` output (4 Dec) |
| D20.45 | Wireless debugging switched itself off several times during the night; `adb pair` plus `adb connect` lists the phone twice, and the kit then refuses to pick one | [F7] | the owner's terminal (4 Dec) |
| D20.46 | The game page's Share log sends only the newest log; older logs are readable with `adb shell ls` and `adb pull` in `/sdcard/Android/data/dev.nxnative.android.f7/files/logs/` | [F7] | the owner's terminal (4 Dec) |
| D20.47 | 2 Dec, 16:24: a start at thermal 2, headroom 0.89, battery 35 °C; the warm-start notice showed and the game was started after 8 s; Android closed it in the background for memory after about 85 s | [F7] | [that log](../research/12-fold7-heat-fix/logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log), line 47, and [its digest](../research/12-fold7-heat-fix/logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.digest.txt) |
| D20.48 | — Not measured: room humidity; the air temperature at the phone during the air-conditioning minutes; battery watts during play (the kit's `bench` was not run); the fully rested values after hours | — | — |

### Memory maps (from the branches merged on 4 Dec)

| ID | Fact | Label | Source |
|---|---|---|---|
| D20.49 | Apps are refused the per-process memory-map limit (`max_map_count`, errno 13 in the log), so Banana Native assumes the kernel's default, 65,530; `adb shell` is expected to be refused too, untried | [F7] (the refusal); [inferred] (the limit) | [memory-maps 02](../research/memory-maps/02-the-fold-7-limit.md), "3. Why nobody can read it" |
| D20.50 | The kernel uses 4 KiB pages with Android's 16 KB compatibility on, so Banana Native's map count includes at least 631 `[page size compat]` lines that are not maps: its "N of 65530" reads about 1 point high | [F7] | [memory-maps 02](../research/memory-maps/02-the-fold-7-limit.md), "4. Lines that are not maps" |
| D20.51 | The driver arena (#776) worked on the phone: in the 1 Dec 23:30 test build (`775548b`) it held 2,236 blocks at 95 s and refused none, saving about 4,500 maps [inferred]; of 31,694 lines, 31,063 were real maps (47 % of 65,530), 18,271 of them (58 %) Banana Native's own guest memory | [F7] | [memory-maps 03](../research/memory-maps/03-the-fold-7-map-budget.md), "1. The six readings" and "2. What the 31,694 lines were at the end" |
| D20.52 | "About 2.6 host blocks a pipeline" is an AYN Odin 3 figure (driver 512.800.72), not this phone's; with the arena this phone had 0.63–0.68 arena blocks a live pipeline while pipelines were made and 1.13–1.19 at an area load. `/kgsl-3d0` held 3,613 maps at 95 s; which driver object owns them is not proven | [other] (the Odin 3); [F7] | [memory-maps 01](../research/memory-maps/01-why-the-maps-fill.md), "3. The driver's host blocks: the 2.6 figure" and "5. What fills the maps on the Fold 7 with the arena" |
| D20.53 | The kit's `f7 maps log` reads a Banana Native log's maps without the lines that are not maps; `f7 maps limit --probe f7-maplimit` measures the limit; the probe has run only on Linux test machines, not on the phone | [doc] | [kit/f7kit/maps.py](../kit/f7kit/maps.py); [the maplimit probe](../kit/tools/maplimit/README.md); [memory-maps 02](../research/memory-maps/02-the-fold-7-limit.md), "6. How to measure it: f7-maplimit" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L20.1 | D20.1, D20.3, D20.9, D20.10 | Samsung's clock cuts begin at about 38 °C skin (headroom 0.77), inside thermal status 0: the CPU caps step down between 0.73 and 0.78, and the GPU cap falls to 900–967 MHz by 0.80. Thermal status lags the cuts; headroom says more about the clocks than status does |
| L20.2 | L20.1, D20.9, D20.17, D5.42, D5.16 | The 1,996 / 1,958 MHz pair read at status 0 on 2 Dec (D5.42) is the step of a warm skin (headroom about 0.80), not a fixed ceiling for the app: below 0.73 the same app got 3,532 / 4,473 MHz. This replaces C5.13's "policy, not heat" |
| L20.3 | D20.20, D20.27, D20.18, D20.40 | The skin value follows the chip's load within seconds: +0.13 headroom (about 4 °C) 10 s after the save loaded, and 42 to 36 °C within 3 minutes of stopping. A start at 0.70 buys about a minute under this game's load, and a fast READY after stopping does not mean the whole body is cool |
| L20.4 | D20.22, D20.33, D20.32, D20.19, D20.31 | In Link's house at a 30 cap the cooled session ran at status 0 and 28.9 fps where the bare one ran at status 3 and 21.9: a gain of 7.0 fps (95 % 5.3–8.1, dv row house_E_minus_A). It is a difference between two sessions, not yet the cooler's effect: one session each, a cooler start (0.60 against 0.70), and the slipping mount; the air conditioning came only after the house part |
| L20.5 | D20.23, D20.34, L11.3 | The village view is limited by work, not heat: at status 0 with the GPU at 1,200 MHz it still ran 11.9 fps. GPU time follows the clock more slowly than 1/f: with each run's clock the harmonic mean of its windows, time ∝ clock^−α gives α = 0.86 (95 % 0.83–0.98); per draw (run E had 5 % fewer) 0.76 (0.73–0.88). At α = 1, run A predicts 45.1 ms at 1,200 MHz (44.3–48.0); run E measured 48.6. The GPU step also moves the memory-clock vote, so α mixes core and memory clock [inferred] |
| L20.6 | D20.22, D20.33, L20.5 | Link's house gives the same: α = 0.81 (0.72–1.06), per draw 0.72 (0.64–0.95). Both scenes put α a little under 1 [inferred] |
| L20.7 | D20.23, D20.34, D20.37, D20.38, D7.33 | 12 fps is 60 Hz over five refreshes (83.3 ms). Both porch runs sit on that multiple, so their frame rates could not show the 36 % fall in GPU time, and the panel itself changed rate within a run. Frame rates on this phone are rounded to whole refreshes [inferred] |
| L20.8 | D20.23, D20.34, D20.35, D20.36 | In run A the porch was GPU-bound (76 ms of GPU against an encoder at 58 ms); in run E, with the GPU at 48.6 ms, the encoder at about 59–61 ms became the slowest stage. Both exceed the 50 ms a 20 cap allows, so 20 fps there needs both under 50 ms [inferred] |
| L20.9 | D20.36, D20.12, D20.23, D20.34 | The encoder's on-core time did not shrink with more CPU clock: 58 ms in run A at caps near 2.0 GHz, 61 ms in run E with the performance cluster at 2,745 MHz. A thread bound by clock alone would have fallen to about 42 ms (58.1 × 1,996.8 / 2,745.6). So it waits on memory, the driver or page faults, or ran on other cores; raising its clock is not shown to help [inferred] |
| L20.10 | D20.23, D20.34, L20.9, L5.25 | The recording thread behaves the same: 40.8 → 42.9 ms while the caps rose about 1.8×. At the porch the CPU work is not limited by the caps, so Samsung's 2.0 GHz step is not what holds the porch to 12 fps, and L5.25's "about 20 fps on a cool phone" from the CPU side does not hold there [inferred] |
| L20.11 | D20.33, D20.34, L20.5 | A two-point fit from the house (27.0 ms at 900 MHz, about 21.1 ms at 1,200 at α 0.86, for 1,022 draws) and the porch (48.6 ms for 3,084 draws) gives GPU time ≈ 7.5 ms + 0.0133 ms a draw at 1,200 MHz. 25–30 ms of GPU would need about 1,300–1,700 draws at the porch, a cut of 45–58 %. The scenes differ in pixels, so this is a lead to test, not a forecast [inferred] |
| L20.12 | D20.15, D20.16, D20.17 | The owner's charger warms the battery only to 33–34 °C at 16.5 W, and 15 minutes unplugged brings it within 5 °C of the room. Truly rested, the phone sits near headroom 0.47 (29 °C skin), about 7 °C below the 0.70 start mark |
| L20.13 | D20.7, D20.25, D20.42, D20.5, D20.47, D21.17 | Memory runs short in every session: about 5 GiB of the game goes to compressed swap and MemAvailable falls to 1.1–1.3 GiB; a restart does not empty the swap (4.7 GiB stayed), and a warm start of 2 Dec was closed for memory within 85 s. Compressing memory is CPU work beside the game: on a Pixel 7, zram cost 12–20 % more energy than DRAM (D21.17, other hardware) [inferred] |
| L20.14 | D20.24, D20.13 | The clock floor that follows the frame (build 4) sits at 100 % in every play window, because these frames always miss their slot; only at the title screen does it drop to 0. What it costs is still unmeasured |
| L20.15 | D20.39, D20.40, D20.30 | The cooler in Intelligent mode chilled the battery cell under it to 16–19 °C, 1–5 °C below the room, with no water on the glass at 20.6 °C room. A colder mode or a humid room moves that toward the dew point [inferred] |
| L20.16 | D20.14 | The warm-up is done on this install: compiles were not a heat source in runs A and E |
| L20.17 | D20.41, D20.29 | Run E's 51 → 24 % in 34 minutes, from a pack of about 17.1 Wh (4,400 mAh at a nominal 3.88 V, an assumption), is about 8.2 W, 95 % about 6.8–9.5 W with the 4 % steps and ±10 % on the pack's energy (uniform, Type B). Run A gives no watts. Battery percent bounds power only loosely [inferred] |
| L20.18 | D20.11, D21.4 | The prime cluster's caps 3,840, 4,281 and 4,473 MHz are not in the CQ8725S table (D21.4), which stops at 4,089.6: the Galaxy part has its own top steps, and tables from another SM8750 device cannot list this phone's top rows [inferred] |
| L20.19 | D20.49, D20.50, D20.51, D20.47 | With the arena, 31,063 real maps at 95 s is under half the assumed limit; what has ended a session on this phone so far is Android's memory killer (D20.47), not the map limit. The limit itself stays unread [inferred] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C20.1 | L20.3, L20.12, D20.18, C5.7 | Keep the start check (thermal 0, headroom 0.70 or less, GPU cap 1,200, battery 35 °C or less) as "cool enough". For a paired comparison, start both arms from the same state, read at the title screen once it settles. A restart does not empty the swap; note MemAvailable and swap at each start | Holds, from one bare and one cooled start; replaces the "it empties the swap" of C5.12 |
| C20.2 | L20.4, L20.15, D20.30 | Use the cooler for play, in Intelligent mode, on a firmer mount: it held light 3D rooms at about 29 fps from a cool start | Provisional: one run, confounded (L20.4); the clean A/B is O20.2 |
| C20.3 | L20.5, L20.8, L20.9, L20.10 | The village view at Draw distance Auto cannot hold 20 fps on this phone however cool it is: at status 0 with the clocks at their top, GPU 48.6 ms and the encoder about 60 ms a frame. The next lever is less work a frame (fewer draws: Draw distance, shadows; or a change in the encoder), not more cooling or more clock | Holds for the GPU (one cool run); provisional for the encoder (O20.1, O21.1) |
| C20.4 | L20.2, L20.1 | Samsung's CPU caps for Banana Native follow the skin's headroom at status 0: 3.5 / 4.5 GHz below about 0.73, the 2.0 GHz pair near 0.80. Gate on headroom, not on the CPU pair: a first overlay number of 3.5 means a rested skin, 2.0 a warm one | Holds, from runs A and E; replaces C5.13 |
| C20.5 | L20.13 | Treat memory as a standing load: note MemAvailable and swap at the start of every run, and A/B RAM Plus off once cool starts work (O20.6) | Provisional |
| C20.6 | L20.5, L20.6 | GPU time follows the clock with α about 0.85 (porch 0.83–0.98), not exactly 1/f. Scaling a hot run's GPU time to 1,200 MHz by 1/f underestimates it by about 7 % at the porch | Holds, from two scenes; O20.8 separates the memory clock |

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|
| S20.1 | The Black Shark Magnetic Cooler 6 Pro, in Intelligent mode | On its magnetic sheet over the camera-side back, case off, on its own charger of 40 W or more; one press of its button cycles the modes (Overclocking is the default when unconfigured), a long press turns it off. Firmer than run E's mount, which slid five times | Run E held Link's house at status 0 and 29 fps and chilled the battery cell under it to 16 °C at a 20.6 °C room; never Overclocking or a colder Custom in a humid room, and never to pre-chill the phone (D5.51) | in use: one run (run E); the clean A/B is O20.2 | D20.30, D20.33, D20.39, D20.40, D20.43, L20.4, L20.15 |

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|
| B20.1 | `f7 heat log`: count Link's house (about 1,022 draws) as a light scene, not an open one judged against 20 fps; make the floor warning name the build whose floor follows the frame, not v0.3.54 | D20.22, D20.33, D20.24 | `heat log` on the run A and run E logs puts the house in the light row and prints no v0.3.54 warning for build 4 | idea |
| B20.2 | `f7 heat check` and `f7 doctor`: read the GPU's thermal level from `thermal_pwrlevel`, which adb can read on this firmware | D20.4, C11.5 | The heat check prints the thermal level beside headroom on the phone | idea |
| B20.3 | `f7 bench`: read watts from `dumpsys battery` (`current now` and voltage) during a run, as the sysfs file is refused | D20.6, L20.17 | A bench run on the phone logs current and voltage every few seconds, and its sign agrees with charging or not (D21.13) | idea |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O20.1 | Run C: the village view with less work a frame | The porch facing the village, cap 20, the cooler in Intelligent mode on a firm mount, air conditioning off. In the in-game panel: Draw distance Short, Fog at the cut Light, Shadow range Medium; under the game's Extra environment `DM_VK_GPU_FLOOR=0`. 20 minutes; read GPU ms, encoder ms and fps from the pace lines; then one step shorter if 20 is not held | phone, cooler, cool start | About 1,300–1,700 draws give 25–30 ms of GPU (L20.11) [inferred: draw-distance sweeps on an Adreno 840 phone cut GPU time 41–46 %]; no gain in fps until the encoder is also under 50 ms (L20.8) | C20.3: whether outdoor 20 fps is reachable, and at which distance |
| O20.2 | A clean cooler A/B | Run A again and run E again, the same night, each from the same rested start (title-screen headroom about 0.50 once it settles), air conditioning off, the cooler firmly mounted, house 12 minutes then porch 15; better, the ABBA blocks of O21.6 | phone, cooler, two cool starts | House: bare reaches status 2 to 3 within minutes, cooled holds about 29 at status 0; the difference is the cooler alone [inferred from L20.4] | C20.2 without the air and mount confounds |
| O20.3 | The fully rested values | An overnight loop (heat check, `dumpsys thermalservice`, `dumpsys battery` every 15 minutes), screen off, unplugged; read again in the morning | Chromebook, adb, a night | Skin 27–29 °C, headroom 0.40–0.47, battery within 2–4 °C of the room [inferred: D20.17 after 15 minutes] | C20.1, C5.7: whether 0.70 and 35 °C are the right start marks, or a lower "rested" mark is needed for paired runs |
| O20.4 | What the clock floor costs (run B) | The house view, cap 30, cooler on, `DM_VK_GPU_FLOOR=0` against no line, 10 minutes each, same start. "No difference" needs an equivalence test with its margin set first (L21.4) | phone, cooler | Same fps; a lower first `GPU MHz` number and a gentler headroom slope with 0 [inferred: 832 against 342–443 MHz at the same 30.1 fps on another Adreno 830 phone]. With fewer than about 17 pairs, "inconclusive" | Whether `DM_VK_GPU_FLOOR=0` joins the cool profile; the rest of O9.5 |
| O20.5 | Charging while playing (run G) | The house view with the cooler, three arms: unplugged; plugged with Battery protection 80 % holding (battery above 80 %); plugged and charging; `dumpsys battery` every 5 minutes. Each its own arm, never pooled (L21.7) | phone, charger, cooler | Charging adds heat in the half that holds the chip [inferred]; at 80 % holding, little | C5.1, L21.7: whether playing plugged in is ever acceptable |
| O20.6 | Memory as a load | Note MemAvailable and swap at each start. Then one A/B: RAM Plus at its default against off (Settings › Device care › Memory › RAM Plus, restart), house view, same start | phone | Less swap traffic and slightly lower recording-thread CPU with RAM Plus off, or memory kills sooner [inferred: Android notes that less swap brings kills sooner] | C20.5, C10.5 |
| O20.7 | Humidity, and the cooler's coldest safe mode | A thermometer-hygrometer logging during runs; a dry run of each mode on a plate, off the phone | a hygrometer | Intelligent stays dry below about 60 % humidity at 21 °C [inferred: L20.15] | S20.1's mode advice |
| O20.8 | GPU time at two clocks with the same memory-clock vote | Two GPU steps from 1,050 MHz up (both ask for the same DDR speed), same spot | a way to hold the GPU step (the app's clock floor) | α nearer 1 than 0.86, as the memory clock no longer moves with it [inferred] | How much of α is memory-bound (C20.6) |
| O20.9 | Encoder time against draw count at a fixed clock | The porch at Draw distance Auto and one shorter setting, same spot, cool phone, cooler on (rides on O20.1) | F7 build, cooler | The encoder drain falls about in proportion to draws, as "commit" and "encoder drain" grow with the scene (house against porch) [inferred] | O20.1, and whether fewer draws reach 20 fps |
| O20.10 | The phone's real memory-map limit | `python3 kit/f7.py maps limit --probe f7-maplimit` (D20.53) | phone, adb | 65,530, the kernel default (D20.49) [inferred] | D20.49, L20.19 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M20.1 | The runs' tables | [runs-2026-12-04](../research/12-fold7-heat-fix/runs-2026-12-04/README.md) | timeline.tsv (976 five-second rows), readings.tsv (RR1–RR8), charging-events.tsv, and the script that rebuilds the timeline from the logs |
| M20.2 | The logs and notes | [logs/](../research/12-fold7-heat-fix/logs/) | The three Banana Native logs, the three thermal dumps, meminfo, and the owner's notes of runs A and E; `python3 kit/f7.py heat log <file> --table` prints the five-second lines |
| M20.3 | The intervals | [report 14](../research/14-expert-measurement-gaps/README.md), section A2 | The stationary bootstrap behind every interval here; derive.py reruns it from the timeline (fixed seed) |
| M20.4 | Memory maps | [the memory-maps track](../research/memory-maps/README.md) | Why the maps fill, this phone's limit, the map budget with the arena, and what to watch |

## Changes to earlier links

- O9.1 is answered (D20.1, D20.3), O9.2 is answered from a 0.70 start, not a rested one (D20.19–D20.29), and O9.5, O9.8 and O9.11 in part; link 9 grades each prediction.
- C5.13 is replaced by C20.4; D5.38 is partly replaced by D20.1; C5.12 and C5.4 partly by C20.1 and C20.3; L5.25 partly by L20.10; S20.1 sets S5.1's cooler (S5.1 and S18.16 now read in use); C5.8 now holds with a finished warm-up (D20.14).
- L11.3 and C11.6 are partly replaced by L20.5, C20.3 and C20.6; C11.5 now names D20.4 (`thermal_pwrlevel` is readable). C7.1's "20 before open areas" is partly replaced by C20.3.

# Link 7, page 2: holding 30 fps, continued

Page 2 of [link 7](07-thirty-fps-floor.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 7's numbering (`python3 kit/f7.py chain next 7` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D7.40 | On the Fold 7 (4 Dec 2026) adb cannot read `/sys/class/power_supply/battery/current_now` (Permission denied). Refines D7.37: over adb the sysfs file is refused, and dumpsys battery prints the current. | [F7] | owner's terminal (chat, 4 Dec 02:4x) |
| D7.41 | On the Fold 7 (4 Dec 2026) `dumpsys battery` over adb prints `current now` (4,032,812 µA while charging, at about 02:42) and per event `current_avg`, voltage and temperature | [F7] | owner's terminal (chat, 4 Dec 02:4x); [charging-events.tsv](../chain-inbox/2026-12-04-fold7-runs/charging-events.tsv) |
| D7.42 | **Replaced by D7.50.** Was: "`stats.compare` decides 'B wins' whenever B's median is higher, for every metric, and `f7 compare` passes it `frametime_stdev_ms`, where lower is better" | [doc] | [kit/f7kit/stats.py](../kit/f7kit/stats.py) |
| D7.43 | `f7 report` recomputes `summary.json` through `summarise_dir` without the capture's overrun count, which reaches the floor verdict only at capture (`bench.py`, `extra={"overruns": …}`), so a verdict voided by overruns is recomputed as if no frames were lost | [doc] | [kit/f7kit/bench.py](../kit/f7kit/bench.py) |
| D7.44 | The kit writes each log record's time with the local UTC offset (`log.py`, `_now()`: `datetime.now().astimezone().isoformat()`), and the bundle's redaction leaves it | [doc] | [kit/f7kit/log.py](../kit/f7kit/log.py) |
| D7.45 | The kit's `bench` cannot record battery power on this phone: its sample script reads `/sys/class/power_supply/battery/current_now`, which the Fold 7 refuses to the adb shell, so `power_w` stays empty. The kit's `power_watts` also takes any current below 20,000 as mA, which on this µA phone would read a current under 20 mA as up to 20 A (kit as of 5 Dec) | [doc] (the kit's code) | [kit/f7kit/bench.py](../kit/f7kit/bench.py) `SAMPLE_SCRIPT` (`cat /sys/class/power_supply/battery/current_now`); [kit/f7kit/thermal.py](../kit/f7kit/thermal.py) `power_watts`: "values below 20,000 are taken as mA"; fact-check: [verify-T4](../chain-inbox/2026-12-04-gemini-research/verification/verify-T4.md), test 'Kit bench.py', new 5 |
| D7.46 | On the same Xiaomi 17T Pro (built-in benchmark, single runs, spread about 1 fps), core pinning, FEX's L1/L2 cache switches, DXVK async and heap prefault gave no gain, and the FEX code cache was about 8 fps slower in both runs. Its Wine, proton-11.0-2-arm64ec-1 under GameNative 1.3.0, had no esync (no 11.0-2 release has, D13.56) and no WINEFSYNC, so ntsync off (18.7 against 49.9 fps) meant the wineserver, not esync Refines D7.7: the levers that gave nothing, and what ntsync off fell back to. | [other] (Xiaomi 17T Pro); [inferred] (the fallback) | D7.7's own sources; [research/fps/notes/gtav-measurements.md](../research/fps/notes/gtav-measurements.md), gtav-measurements-26 and -27 (lines 51–52), from GameNative discussion #2173; [research/fps/notes/verification/gtav-measurements.verify.md](../research/fps/notes/verification/gtav-measurements.verify.md), gtav-measurements-26 (line 24: 'single-run spread is about ±1 FPS') |
| D7.47 | Run E's house at a 30 cap on a 30 Hz panel, late frames estimated per minute from the pace lines as m = 30 / fps - 1, which is the late share when no frame misses twice (at a 30 cap on a 30 Hz panel every frame lasts a whole number of 33.3 ms periods): 03:11-03:15 10-23 % (minute means 24.3-27.4 fps); 03:16-03:20 2.0-4.4 %; 03:21-03:23 0.0-0.6 %; 03:24, part of a minute, 1.5 %; about 2.2 % over 03:16-03:24 (105 windows, minute means 28.7-30.0 fps). Each miss is a 66.7 ms frame. Had a bench run: strict fails (over 1 % in at least five minutes), and the kit's practical fails too, on its P99 of at most 50 ms (over 1 % of frames at 66.7 ms), though its 5 % overall and 10 % per minute hold; 9 minutes are too few for any verdict | [F7] (the pace lines); [inferred] (the estimator and the verdicts) | [chain-inbox/2026-12-04-fold7-runs/timeline.tsv](../chain-inbox/2026-12-04-fold7-runs/timeline.tsv), run-e rows 03:11-03:24 with cap_fps 30 and 900-1,200 draws, each joined to its pace line's panel value in [research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log](../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log) (computed 5 Dec); [audit/2026-12-04-grading/03-platform-heat-measurement.md](../audit/2026-12-04-grading/03-platform-heat-measurement.md), M1 (lines 286-298); [kit/f7kit/stats.py](../kit/f7kit/stats.py), floor_test (the practical rules, lines 177-189) |
| D7.48 | Banana Native v0.3.54's present path (`vka_present.c`): with `VK_GOOGLE_display_timing`, a desired present time is set only when the game's period exceeds 1.5 panel refreshes; it is the previous target plus the period, or now if that is past, so a late image goes out at the next refresh and the chain restarts from it. Without that condition (30 fps on 30 Hz, 60 on 60) it is plain FIFO. Refines D7.33: the present side of a late frame: D7.48. | [doc] | Wick3dPhant0m/BananaNative at 41b24b4 (v0.3.54), `dm/gfx/vk_android/vka_present.c` L1009–1014; read 5 Dec 2026 at the source |
| D7.49 | On Android, Banana Native v0.3.54's `dm_thermal_now()` is the weak default that returns -1 ("Default (Mac); overridden by iOS front_ios.m"); no Android file defines it. In the five Fold 7 Ocarina logs of 1-4 Dec, all 358 of the app's `[nvn]` on-screen lines read `thermal -1`, while the same logs record Android thermal status 2 (131 lines), 3 (331) and 4 (26). So the runner's 30 fps heat cap never engages on this phone, and a 30 fps hold in these logs is the player's cap, not heat. Refines D5.25: the hook is a weak default on Android: 358 of 358 lines read -1 in 1-4 Dec's logs (D7.49). | [doc] (the code); [F7] (the logs) | Wick3dPhant0m/BananaNative at 41b24b4 (v0.3.54), `dm/gfx/nvn/hle_nvn.c` L2043, L2091–2092, L2144; [logs](../research/12-fold7-heat-fix/logs) (the five `*-fold7-oot-*.log` files); read 5 Dec 2026 at the source |
| D7.50 | `stats.compare`, as the kit's code reads after the merge of 6 Dec 2026: lower is better for frame-time spread and the late-frame share (`LOWER_IS_BETTER`), higher for the other figures, so `f7 compare` no longer names the arm with the larger spread; an arm is ahead past 5 % and past the runs' spread, as before, and with fewer than 4 runs in either arm (`MIN_RUNS_FOR_WINNER`) it names no winner, only the arm ahead; under a cap it does not judge the 1 % low. `f7 ab` runs 4 per arm by default, in the order A B A B … unless `--shuffle`. Replaces D7.42 | [doc] (the kit's code) | [stats.py](../kit/f7kit/stats.py), `compare`, `LOWER_IS_BETTER`, `MIN_RUNS_FOR_WINNER`, `CAPPED_SKIP`; [cli.py](../kit/f7kit/cli.py), `cmd_ab` and the `ab` arguments; `chain verify` V12 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L7.29 | D7.5 | A cap on the CPU clock slows Dolphin's CPU thread and GTA V's main thread only in their CPU-bound share of the frame; for GTA V that share was well under 100 % on the one profiled device, an AYN Thor (32–38 % of the main thread's samples were waits) [inferred] |
| L7.30 | L7.20, D7.5, L7.24, L7.15, L7.2 | GTA V's pace was set by its main thread on the one profiled device (the AYN Thor), with the GPU only 40-60 % busy, so resolution and GPU-only settings cut heat but cannot lift that floor (L7.24). So L7.20's break-even holds only should the phone turn GPU-bound: a CPU-bound 30 cap needs about 37-54 fps cold at the Fold 7's reviewed CPU share (L7.15), a GPU-bound one about 58 (L7.2) Refines L7.20: the CPU-bound break-even beside the GPU-bound one. |
| L7.31 | D7.5, D13.3, D13.263, D1.9, D1.29, L7.19, O13.3, S13.3 | For GTA V's 30 fps floor the CPU lever is work cut at the same frame rate, not peak speed: the main thread spends about 38 % of its samples signalling or waiting (D7.5); #142 took a Unity game from 30-31 to 40-44 fps and its wineserver from about 20 % to 1.1 % of a core (D13.3), and the Sleep(0) throttle a render thread from 64.0 % to 42.8 % at the same 60 fps (D13.263), while TSO off and pinning raise peak fps at best (D1.9, D1.29), and even the fan-cooled Odin 3 sat at about 100 C. So #142 (the rebuild, O13.3) and a throttle A/B (S13.3) come before any FEX or affinity arm, each judged on late frames at the 30 cap from cool starts over 21 minutes or more [inferred]. |
| L7.32 | D7.4, D7.14, C7.8, D5.30, D5.91, D5.92, D5.93 | A good stretch is not a floor. Run E's house held 29-30 fps only from 03:16 to 03:24, 9 minutes (minute means 28.7-30.0 fps), after 5 minutes at 24.3-27.4 (D5.91, D5.92, D5.93); 9 minutes is where a bare Galaxy S25 Edge in a sibling runner held 30 and then declined (D7.4). The kit voids a run under 20 judged minutes (D7.14), report 12 says a shorter try can fail a target but cannot prove one, and a floor needs two passing 30-minute runs on different occasions (C7.8). So no run under 30 minutes, and no single run, supports a 30 fps target in STATE |
| L7.33 | D7.48, D7.33, D7.34, D7.49 | At a 30 cap on a 60 or 120 Hz panel, a late frame in Banana Native v0.3.54 costs one refresh of delay and restarts the present chain; nothing in the present path or the frame step lowers the rate to 20. A sub-30 window in a Fold 7 log is late frames, unless a 20 cap is set (the heat cap never engages on Android: D7.49) |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O7.2 | What Banana Native's `android` branch (f906fa0) changed for pacing in `vka_present.c` (+144 lines), `nvn_fstep.h` (+187) and `hle_nvn.c` (+1,020), before the first new-key release | `git diff 41b24b42 f906fa0b -- dm/gfx/vk_android/vka_present.c dm/gfx/nvn/nvn_fstep.h dm/gfx/nvn/hle_nvn.c` | a desk read | Unknown: a desk read; the size of the changes says pacing may have moved | whether D7.33 and L7.33 still hold on the next release |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

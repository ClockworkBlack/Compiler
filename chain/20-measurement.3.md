# Link 20, page 3: measuring on the phone, continued

Page 3 of [link 20](20-measurement.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 20's numbering (`python3 kit/f7.py chain next 20` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D20.94 | Run A of 4 Dec 2026 (bare Fold 7, status 3), the porch at the 30 cap after about 15 s at 170–206 draws in which two saves were written: seven five-second windows (t 1,534–1,565 s, log lines 13949–14066; 3,244–3,297 draws) with cpu6–7 capped at 2,841–3,072 MHz ran a CPU chain (replay on a core plus encoder drain) of 85.6–94.2 ms and a period of 85.5–93.5 ms, where the throttled fit gives 58.4–62.2 ms; the fit's outlier pass dropped all seven from its replay and encoder fits. In the same view and cap before them (t 1,489–1,509 s, cpu6–7 capped at 1,958–2,246 MHz) the chain was 69.4–76.8 ms against the fit's 73.0–77.2, and after the 20 cap was set (t 1,570–1,575 s, 2,649 MHz) 63.5 and 65.2 against 65.1 and 65.2. The one clock sample a window read cpu6–7 at 1,017 MHz in two of the seven, so where the threads ran is unread. Refines L20.20: inside run A, higher cpu6–7 caps did not shorten the chain in these windows. Refines C20.7: the chain did not follow the cpu6–7 cap there. Refines L20.20: run A's seven 30-cap porch windows at cpu6-7 caps of 2,841-3,072 MHz ran 85.6-94.2 ms, not the fit's 58.4-62.2. Refines C20.7: in those windows the chain did not follow the cpu6-7 cap. | [F7] (the windows); [inferred] (the fit's values) | [windows.tsv](../chain-inbox/2026-12-05-predictive-models/windows.tsv), run-a rows t 1,489–1,575 s; [frame-model.json](../chain-inbox/2026-12-05-predictive-models/frame-model.json), throttled_*; [frame_model.py](../chain-inbox/2026-12-05-predictive-models/frame_model.py), play() and fit_power (residuals over 4 scaled MADs dropped); [run A log](../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log), lines 13720–14087 |
| D20.95 | `chain verify`'s V13 (`verify.py` lines 467-478) holds only while `cmd_report` calls `summarise_dir` without `extra`, the overrun count's only way in (D7.43's bug), so the commit that makes `f7 report` read the overruns fails V13 and `test_every_check_holds_on_the_repository` (`test_verify.py` line 29): V13 and D7.43 change in that commit. Refines D7.43: the check that pins the bug, and fails in the commit that fixes it. | [doc] (the kit's code) | [kit/f7kit/verify.py](../kit/f7kit/verify.py) V12, V13, V30; [kit/tests/test_verify.py](../kit/tests/test_verify.py) line 29; [STATE.fixes](../research/STATE.fixes.md) line 24; read 8 Dec |
| D20.96 | `chain verify`'s V30 (`verify.py` lines 604-620) checks the kit's test count against the STATE pages' Kit paragraph (379 tests, 59 checking the chain, in STATE.fixes.md on 8 Dec), so each new test changes that line; V12 (lines 451-464) already checks the fixed compare: lower wins for the spread, no winner under four runs an arm, `ab --runs` 4 | [doc] (the kit's code) | [kit/f7kit/verify.py](../kit/f7kit/verify.py) V12, V13, V30; [kit/tests/test_verify.py](../kit/tests/test_verify.py) line 29; [STATE.fixes](../research/STATE.fixes.md) line 24; read 8 Dec |
| D20.97 | Dropping a sub-minute last bucket from `floor_test` moves one test pin, not two: `test_steady_30_is_strict` asserts 31 judged minutes for a 31-minute run whose last bucket holds one frame; V11's runs end on whole minutes (21 minutes: last minute 1,800 frames, 1,200.033 to 1,260.0 s, STRICT, 20 judged; 20 minutes: VOID, 19): neither verdict moves. Partly replaces D20.72: only one test pin moves when a stub minute is dropped, not two. | [doc] (the kit's code; run on made-up frames, 8 Dec) | [kit/f7kit/verify.py](../kit/f7kit/verify.py) V11 (lines 419-448), run 8 Dec; [kit/tests/test_floor.py](../kit/tests/test_floor.py) lines 10-34; [kit/f7kit/stats.py](../kit/f7kit/stats.py) floor_test |

## Logic

| ID | From | Therefore |
|---|---|---|
| L20.42 | D20.73, D7.47, D7.15, D20.67 | On a 30 Hz panel at a 30 cap, a frame that misses one refresh lasts two periods of 30.01 Hz, about 66.6 ms, which the practical rule's count of frames "over 66.7 ms" (at most 2 a minute) does not count, while P99 at most 50 ms fails above 1 % misses; at 120 Hz the same miss is a 41.7 ms frame that passes both. So a floor verdict depends on the panel rate: record the rate with every run (the pace lines' `panel` field, or `f7 bench`'s refresh changes), keep it equal in both arms of an A/B, and do not pool minutes at 30 Hz with minutes at 120 Hz [inferred]; [doc] (the kit's code) |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|
| B20.3 | Keep each frame-window overrun, with its time since the start, in the run folder, and void a floor verdict only for an overrun after minute 1, which is not judged: a 22-minute folder with 3 overruns in minutes 2 on stays VOID under `f7 report`, and a clean 22-minute run with one overrun at 30 s reads STRICT. Today `floor_test` voids on any overrun count, and `_frames_loop` counts each with no time in the run folder (D20.78) [inferred]. Refines B20.2: timing the overruns, so one in minute 1 no longer voids a run. | D7.43, D20.70, D20.78, B20.2 | B20.2's fake SurfaceFlinger, with an overrun placed in minute 1 and another in minute 3 | idea |
| B20.4 | Route the `--cool-to` wait of `f7 bench`, `f7 repeat` and `f7 ab` through `heat.wait` with the start mark (thermal status 0, headroom 0.55, battery 35 °C, CPU and GPU caps at their top, read with the game closed), and keep its whole reading in run.json as the A/Bs' covariate. Today `cli._cool_down` reads only the hottest skin sensor, else the battery, against 31.5 °C, and starts anyway after `--cool-max-min` (15); `bench` waits for nothing by default (D7.52), and `heat.wait` called without a mark keeps 0.70 (D5.192) [inferred] | D7.52, D5.192 | a `repeat` or `ab` run on a phone above the start mark waits, and each run's run.json holds the start reading [inferred] | idea |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O20.25 | Which cores Banana Native F7's replay, encoder and compile threads (and GTA V's main and render threads) run on, and their CPU time, read over adb without a trace. Refines O20.7: a read of each thread's CPU time and last core over adb, with no trace. | Twice, 60 s apart, in play: `adb shell 'P=$(pidof dev.nxnative.android.f7); cd /proc/$P/task && for t in *; do echo "$t $(cat $t/comm) $(sed "s/.*) //" $t/stat \| cut -d" " -f12,13,37)"; done'` (user ticks, kernel ticks, last CPU; cpu0–5 performance, cpu6–7 prime) | The phone, cool, the game in front, adb | The frame threads busy most of the time outdoors, on either cluster [inferred]; Android 16 lets the shell read any process's thread stats (D10.141), untried on this firmware (D10.134) | L5.75 (partly replaced), O20.7: whether run K (`DM_VK_AFF_ALL=63`, D5.31) is worth a session |
| O20.26 | The watts of one busy CPU core at each clock step on the Fold 7, the prime cores' 4.47 GHz step included. Only one tuner's whole-phone table for the standard Snapdragon 8 Elite (D5.230) and reviewers' single-core figures exist; Geekerwan's per-core curves could not be read | A one-thread load pinned from inside an app at two or three ceilings, read as battery power on a cool phone with `f7 bench --sample-s 1` (mean `power_w`, A B B A); no kit tool runs such a load yet, and `dumpsys battery`'s current is a sample cached about every 30 s (L20.3), so each arm needs minutes | A build change (an app-side load), the phone, cool starts | About 0.45 W for a performance core and 0.85 W for a prime core near 2 GHz, if the tuner's table holds (D5.230) [inferred] | D5.230, D5.365, D5.366, D5.467, D5.468, D5.469, D7.102: every CPU watt figure in the heat budget |
| O20.27 | Whether `cmd power set-fixed-performance-mode-enabled true` does anything on the Fold 7's One UI 8 | Run it over adb, read the CPU caps and the GPU clock with a game in front (`f7 bench`), then set it back to false | The phone, adb | No basis on Samsung's firmware [inferred]: Google gives the mode as its remedy for clock wander between A/B arms and says it does not put the device into a thermally sustainable state; it lowers the clocks, so it is for comparisons, not for a floor verdict | C20.4, L7.41: whether A/B arms can run at fixed clocks |
| O20.28 | A per-core power curve for the Snapdragon 8 Elite's performance core near 2 GHz, from a named device | Read Geekerwan's power-against-score chart for the performance core at the score it reaches near 2 GHz: first on geekerwanbenchmark.com/cpu-single-core-efficiency-curve/ (read for D5.132, whose 1 W table has the mid core), else the curves in Geekerwan's review videos, which report 13's check did not watch | A session that can open the page; else a person watching the video | No basis for the figure [inferred]; Geekerwan's single-core curves are whole-board power with a dummy battery and the screen off (D5.132) | D5.230: whether the tuner table's 0.45 W for a performance core near 2 GHz stands |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

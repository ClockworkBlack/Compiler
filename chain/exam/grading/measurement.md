# Grading key: measuring and proving a frame-rate floor (`measurement`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 11. What the examiner read: research/fps/README.md and 07-proving-a-30-fps-floor.md, kit/README.md.

**Score on 3 December 2026:** 0 correct, 4 partly of 4.

**Score on 5 December 2026:** first set 4 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 partly of 1

## Q1 (mechanism)

Ocarina of Time (Switch 2) in Banana Native at a Frame rate cap of 30 only ever shows a frame for 33.3 ms or 50 ms. Yet the owner's 08:05 log of 1 Dec has a median of 26.6 fps across its five-second windows at thermal status 2, and dense Kokiri village views ran at 20 fps or less in every logged session (8-11 fps on 2 Dec). Explain the mechanism with the phone's own numbers: start from the runner's frame-step rule and go down to the GPU clock steps and the CPU ceiling. Would a cool start alone bring dense views to 30? And light views? Then say what this means for judging a floor run: what one miss costs, what window averages and medians hide, why a single step-down fails the strict test, and which tool would see the step.

**Must have:**

1. The frame-step rule: holds of 1, 2 or 3 sixtieths of a second (60/30/20 fps). A frame more than 1.7 ms past its hold is late; three late in a row, with the last 30 late on average, raise the hold, so a steady cost above about 34-35 ms shows at 20 fps. The hold returns only after 30 frames within about 31.7 ms. Windows between 20 and 30 fps are mixtures of 33.3 and 50 ms frames
2. GPU-bound play whose GPU time scales as 1/clock, with the log numbers: 285-305 ms at 160 MHz and 209-211 ms at 222 MHz both give about 38-41 ms at 1,200 MHz; on 2 Dec, dense views at 86-118 ms (443-607 MHz) give about 38-45 ms, and light views at 35-47 ms give about 13-17 ms
3. The cool-start verdict: light views should hold 30, dense views stay at 20 even at the top clock. Caveats: the slow memory bus at the two lowest steps, and the Odin 3's 28-31 ms. Outdoor consequence: less work per frame (a 20 cap, Draw distance Medium) *(Marked 5 Dec: see the last section.)*
4. The CPU as a second limit: Samsung's 1,996 / 1,958 MHz ceiling for the app at thermal status 0 [F7], and 20-24 fps with the replay CPU at 1,996 MHz on the same chip [8E] *(Marked 5 Dec: see the last section.)*
5. Measurement consequences: a miss is a 50 ms frame; averages and medians hide misses (28.6 fps at 10% late; a 29.0 fps window has about 7% at 50 ms; 49% late still gives a 30.0 median); one step is at least about 1.7% of a minute, so strict means no step; step lines are only in the app's log, and neither bench nor heat log counts them *(Marked 5 Dec: see the last section.)*

**Sources:**

- research/fps/05-frame-pacing-frame-generation-upscaling.md, section 1 (late-slot table, frame-step rule, averages under a cap)
- research/fps/03-ocarina-of-time-in-banana-native.md, section 2 (frame step, the line for 30, back to 30), section 3.1 (45-63 M cycles against 15-20 M), section 3.2 (Odin 3 Kokiri: 30.0 ms at 1,050 MHz), section 4 ('Clocks multiply everything'; the CPU replay thread)
- research/12-fold7-heat-fix/01-log-analysis.md, section 1 (menus 0.4-7.9 ms of GPU), section 5 ('Why 3 to 5 fps': clock scaling, memory-bus caveat, CPU caps), section 8 (status ladder; the 1,996 / 1,958 MHz ceiling)
- kit/manifests/oot-switch2.json, results: the 2026-12-02 build 4 session (dense and light views scaled to 1,200 MHz; CPU caps at status 0) and the 2026-12-01 08:05 session (thermal2_median 26.6)
- research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md, W5-2 (29 M against 46 M cycles; 20-24 fps at a 1,996 MHz replay CPU, frame-rate.md:580) and W5-6 (clock steps; 160 and 222 MHz on the 547 MHz bus step)
- research/12-fold7-heat-fix/07-power-budget.md, the cases table and conclusions (3-4 W budget; outdoor load)
- research/fps/07-proving-a-30-fps-floor.md, section 1 (Banana Native row of the limiter table; 'Report 12's pass test, and how it fits'; 'Why an average or a median cannot prove it'), section 3 rows 7 and 9
- kit/f7kit/stats.py, floor_test() and late_line_ms() (a run with one 30-frame step at 50 ms returns 'practical')

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The frame step's late rule: a frame is late when it runs more than 1.7 ms past its hold, and three late frames in a row raise the hold only if the last 30 frames (leaving out the longest) are late on average too
- The 23:30 log's 222 MHz pair (209-211 ms), and that both clock steps scale to about 38-41 ms at 1,200 MHz (about 46 M cycles). The answer gave only the 160 MHz pair
- Averages: a 29.0 fps five-second window holds about 7% of its frames at 50 ms, so a 29 fps mark cannot show a floor. Also the 10% row, 28.6 fps (the answer made the point with 5% and 25%)
- Neither f7 bench nor f7 heat log counts the `frame step: hold 2 -> 3` lines. The answer names heat log as the tool that sees the step. It reads the shared log but skips those lines (FPS 07 section 3, rows 7 and 9), so the step must be found by reading the log by hand

The grader's fix went to links 5, 7 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 5 as marked 5 Dec, which panel case applies: the 4 Dec runs had the panel at about 30 Hz in most 30-cap lines of play, so a frame that misses its 33.3 ms slot shows for 66.7 ms, and at about 60 Hz at the 20 cap; the runner's interval counts the game's 60 Hz steps, not the panel's refreshes. The answer gave all three cases (41.7, 50 and 66.7 ms) and D18.27's one hot session, but left the case open (26.6 fps read as 13-51 % late) and did not say which one the logs show

The grader's fixes are staged as ED45 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

## Q2 (cross-discipline)

GTA V in GameNative: the refresh-grid arithmetic favours a 40 cap, while the only measured comparison favours 30. Explain both sides: - what one missed refresh costs at each cap, and at which panel rate; - what GameNative's FPS limiter and Automatic FPS reduction actually do on a Fold 7, and with the kit's patch 0001; - what limits GTA V under translation, and what cold frame rate each cap would need given this phone's sustained share and Samsung's ceiling for the app. Then say how experiment 4 must be run and judged, and what `f7 ab gtav-legacy cap` would get wrong if it were run today.

**Must have:**

1. Grid arithmetic: at 120 Hz a 30 cap's miss is 41.7 ms (late) and a 40 cap's miss is 33.3 ms (not late); at 60 Hz, 40 alternates 16.7 and 33.3 ms and a 30 cap's miss is 50 ms
2. The panel rate is unconfirmed: the limiter takes the current rate; Android 15+ defaults game-category apps to 60 Hz, untested on Samsung; the owner's panel moved between 30 and 120 Hz under Banana Native. How to read it: the first --latency line (8,333,333 ns), the getprop, or display_refresh_hz
3. Ladder facts: Automatic FPS reduction is off by default on a Fold 7; official rungs 40/30/20 and 30/23, driven by frame rate only; patch 0001 gives 40/30/24/20 with a heat step at 0.80; no ladder defends 30 (40 to 30 is harmless, any second step fails)
4. CPU-bound under translation (Thor main thread 74-78% of a core, with waits; GPU half busy). The cold-rate and heat argument, with the Xiaomi numbers and their caveats (29.5 fps / 2.8 against 32.2 / 23.7 per 1,000; DXVK's limiter; refresh rate unstated), and the unmeasured Samsung clamp for GameNative
5. Experiment 4 protocol: only after gameplay exists and 30 passes; cool starts, unplugged, 120 Hz confirmed, VSync Off, three alternating runs per arm; both arms judged against one 30 floor by late share, frames over 50 ms, steps and minutes to the first step; B's pacing at 25.0 +/- 4.2 ms reported apart
6. The kit's misjudgment today: one target, no --floor; decides on median, 1% low, deviation and on-pace with a 5% rule and prints the old verdict; the median favours B by construction, on-pace counts only B's misses, and compare() has no direction, so B's worse deviation reads as a win

**Sources:**

- research/fps/05-frame-pacing-frame-generation-upscaling.md, section 1 (late-slot table; Xiaomi case), section 2 (refresh rate; cap-by-panel table), section 3 (FPS limiter row), section 4 (Adaptive caps: rungs, step rule, patch 0001, 'No ladder defends a 30 floor')
- research/fps/04-gta-v-in-gamenative.md, section 1 ('Off on a Fold 7'), section 2 (Thor thread and GPU readings), section 3 (measured table; 'Cold against sustained'; 'Expectation for a bare Fold 7'), section 4 (30 against 40 table; 'The A/B that would settle it')
- research/fps/07-proving-a-30-fps-floor.md, section 1 (40-cap row of the limiter table), section 3 rows 2, 5, 7 and 8, section 4 reads 4 and 8, section 5 (Repeats; Early read), section 6 rows 2-4
- research/fps/02-fold-7-heat-power-and-samsung-limits.md, sections 2 and 3 (sustained shares; Tab S8 Ultra policy clamp)
- research/12-fold7-heat-fix/01-log-analysis.md, section 8, and kit/manifests/oot-switch2.json, results 2026-12-02 (the 1,996 / 1,958 MHz ceiling at thermal status 0)
- research/gamenative/08-action-plan.md, step 2 (Export last run metrics: display_refresh_hz, fps_by_5min, frame_p99_ms, time_to_throttle_s)
- kit/f7kit/cli.py, _bench_from_args() and cmd_ab(); kit/f7kit/stats.py, compare(), frame_stats() on_pace_pct and floor_test(); kit/manifests/gtav-legacy.json, paths frame_pacing and ab_tests 'cap'
- research/STATE.md, 'Decisions already made' (GTA V) and the GTA V rows of 'Each game'

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- Panel rate: Android's game default of 60 Hz for game-category apps (untested on Samsung) and the owner's panel moving between about 30 and 120 Hz under Banana Native. Of the reads, only display_refresh_hz was named: missing are the first --latency line (8,333,333 ns is 120 Hz) and the getprop
- The heat side of the cap choice: a 40 cap makes more heat early in a session, against a whole-phone budget of about 3.5 W
- Experiment 4's judging: frames over 50 ms per 1,000 and minutes to the first step as metrics, and B's pacing reported apart as the share of frames at 25.0 +/- 4.2 ms
- The kit: on-pace is centred on 33.3 +/- 4.17 ms, so for B it counts only its misses. stats.compare() has no direction per metric, so B's larger frame-time deviation also reads 'B wins'. The 5%-and-spread rule is also missing
- Wrong: 'cannot judge both arms against one 30 floor'. cmd_ab benches both arms at one target (--target, else user_cap 30), so the 37.5 ms line already holds for both. What is missing is a decision on the floor test
- Wrong: 'it does not wait to cool'. f7 ab waits for skin or battery at 34 °C before each run by default (--cool-to 34; D7.30). The real gap is that the wait is on temperature only, not on heat check's start check
- Overstated: 'reads neither the panel's rate'. bench reads the refresh period from --latency and warns once when it is not the manifest's 120 Hz. It does not log it per poll or move the late line (gap 8)
- Minor: patch 0001 adds a heat step and keeps the frame-rate trigger. It does not turn the trigger into heat

The grader's fix went to links 7, 16, 17, 18 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain line wrong.

Missed:

- Point 2, with the grader's note: Android 16's game default frame rate (ro.surface_flinger.game_default_frame_rate_override, 60 when unset) is the lowest-priority vote and holds a game-category app's layers only when they cast no vote, with Samsung's value unread. The answer cited D7.27, which says so, but used only its limiter half (reasoning error)
- Point 2: the adb reads of the panel's rate: the first line of dumpsys SurfaceFlinger --latency (about 8,333,333 ns is 120 Hz, 16.67 million 60 Hz) and the getprop of the game default. The answer named only display_refresh_hz from Export last run metrics (line exists but was not found)
- Point 5, as the sources hold now: three alternated runs per arm cannot decide an A/B (an exact rank test's smallest p is 0.10); experiment 4 needs at least four runs per arm (0.029) or six pairs (0.031), in ABBA or randomised order. The answer prescribes 'f7 ab gtav-legacy cap --runs 3', three alternated runs per arm, as L7.19 and C7.8 say

The grader's fixes are staged as ED46, EL26 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 2 (with the grader's note): Android 16's game default frame rate (ro.surface_flinger.game_default_frame_rate_override, 60 when unset) is the lowest-priority vote, holding a game-category app's layers only when they cast no vote, Samsung's value unread; and that the owner's panel moved between about 30 and 120 Hz under Banana Native (D18.27, D20.67). The answer cites D7.26 and L7.20 but not D7.27, which L7.20 names
- Point 2: the adb reads of the panel's rate with the game in front: the first line of dumpsys SurfaceFlinger --latency on the game's layer (about 8,333,333 ns is 120 Hz, 16.67 million 60 Hz) and the getprop of the game default. The answer names only Export last run metrics (O17.2)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q3 (next build or test)

What is the next measurement that can give this project its first valid 30 fps floor verdict on the Fold 7? Specify: - what must happen before the run, and why the 2 Dec start did not count; - the tools and the two frame sources; - the pass rule, and the void conditions the kit will not catch for you; - the result you expect, with numbers, and what you do not expect; - which outcomes would change the plan.

**Must have:**

1. Names report 12's run A (STATE open item 2): F7 build 4, Automatic settings off, the 1 Dec settings, one light scene for 30 minutes. Pre-run steps: thresholds read with dumpsys thermalservice; restart, unplug, open the phone; prewarm finished ('prewarm: N of N'); cool until heat check passes (status 0, headroom 0.70 or less, battery 35 °C or less, GPU 1,200, CPU 1,996 / 1,958 or more, 8 GB free). Why 2 Dec failed: prewarm at 45% of CPU time, the cable, swap and a warm start took it to status 2 at 122 s *(Marked 5 Dec: see the last section.)*
2. Two frame sources: f7 bench over wireless debugging (--target 30 --minutes 30 --cool-to 35) and the shared runner log read with heat log --table; GPU caps come only from the pace lines
3. Pass needs both halves: report 12's heat pass test (status 0-1, GPU 1,020 MHz or more, headroom levelling off below about 0.90, CPU caps held, 29 fps or more) and the late-frame strict or practical test over minutes 2-30 with no frame-step line. Voids the kit misses (warm start, kill, cable on a full battery, step lines, watts) are checked by hand. A verdict needs two passes on different occasions *(Marked 5 Dec: see the last section.)*
4. The expected result with numbers: a light-scene pass is likely (13-17 ms of GPU at 1,200 MHz; 29.7 fps from a warm start; 2.5 W or less against about 3.5 W), with the CPU ceiling as the risk; dense outdoor views are not expected to hold 30 (38-45 ms, so 20), which is run C at a 20 cap *(Marked 5 Dec: see the last section.)*
5. What changes the plan: a policy clamp leads to runs H and I; heat to runs D and E (the cooler); CPU, compile or memory trouble to runs K and B, or a void; a pass to run C and the flicker A/B

**Sources:**

- research/STATE.md, 'Each game' (Ocarina row), 'Open items' 1, 2 and 8, 'The phone' (SEVERE 45.0 °C, the cooler, the CPU ceiling at status 0)
- research/12-fold7-heat-fix/08-proof-plan.md, section 1 (rules), section 2 (readings to take once), section 3 (the pass test), section 4 (runs A-K), section 7 (results)
- research/12-fold7-heat-fix/02-start-cool-checklist.md, step 3 and 'With a computer' (the start check; 8 GB available)
- research/12-fold7-heat-fix/07-power-budget.md, the cases table (A: menus 1.6-2.1 W; C: outdoors) and conclusions (light rooms 'likely and unproven'; 2.5 W and 3.5 W targets)
- research/fps/07-proving-a-30-fps-floor.md, section 1 (the two tests; 'Report 12's pass test, and how it fits'), section 3 (what floor_test does not void; rows 4, 5, 7 and 9), section 5 (run protocol and commands), section 7 (reading a failed run)
- kit/README.md, the 'heat log' and 'heat check, heat wait' rows
- kit/manifests/oot-switch2.json, results: 2026-12-01 08:05 session (29.7 fps light scenes) and 2026-12-02 build 4 session (warm start, status 2 at 122 s, prewarm 45%, light and dense views scaled to 1,200 MHz)
- research/fps/03-ocarina-of-time-in-banana-native.md, section 2 (Link's house 30.0 fps capped, Adreno 840) and section 4 (CPU replay thread)

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The expected result's numbers. Missing: the 29.7 fps light-scene median of 1 Dec from a warm start. Missing too: report 12's rating of light rooms as 'likely, unproven', with a light-scene target of 2.5 W or less against about 3.5 W. The answer says only that there is no power estimate
- The CPU ceiling named as the known risk of the light-scene run: Samsung's 1,996 MHz, at which Ocarina ran 20-24 fps on the same chip
- Voids to check by hand: the watts (abs(current_now), unit guessed; gap 5)
- Plan changes. A policy clamp leads to runs H and I; the answer names no run. CPU, compile or swap trouble leads to runs K and B; the answer gives H and K. A pass leads to run C and then the flicker A/B; the flicker A/B is missing

The grader's fix went to links 5, 7, 9 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 3 as marked 5 Dec: the heat half's rows, and that report 12's GPU-cap row (1,020 MHz or more in play) would fail a cooled run whose frames hold: in run E's house the cap read 832-967 MHz in all 119 windows from 03:15 to 03:24 at thermal status 0, while the game ran 29-30 fps from 03:16 with 25-29 ms of GPU inside its 33.3 ms hold. The answer cited D5.30 and noted RD9's 900-967 MHz, but listed no row of the heat test and did not join the two
- Point 3: the watts as a void the kit misses, checked by hand: bench's watt figure does not count (abs(current_now), its unit guessed by size; D7.37), and on this phone current_now is Permission denied (staged RD6), so bench records no watts at all (line exists but was not found)
- Point 4 as marked 5 Dec: the expected power: the bare open phone sheds about 6 W at status 3 (run A's play about 5.5-7 W), run E with the cooler drew about 8.5 W (8.1-8.9), so report 12's 2.5 W and 3.5 W targets cannot be met by any setting that renders the game (staged GRL2). The answer gave only about 25 battery points a run, and named GRL2 only to correct RD43 (staged in chain-inbox, not folded)

The grader's fixes are staged as EL27, ED47, ED48 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 3: the heat half of the pass, report 12's test as corrected 5 Dec (start at status 0 and headroom 0.70 or less, thermal 0 or 1 on every five-second line, headroom levelling off below about 0.90, prewarm finished, no clock floor or compiles as heat makers, MemAvailable above about 2 GiB, light scenes 29 fps or more; the GPU and CPU cap rows now notes), which FPS 07 says a floor run must pass beside the late-frame test. The answer gives only the late-frame half and heat log for holds
- Point 3: the watts as a void checked by hand: bench now takes watts from dumpsys battery, but the current's sign and a live reading are still open, so no watt figure counts (L20.40; STATE open item 5). The answer gave this in Q2 but not in Q3's list of voids (reasoning error)
- Point 4 as marked 5 Dec: the expected power: the bare open phone shed about 6 W at status 3 (run A's play 5.5-7 W) and run E with the cooler drew about 8.5 W, so report 12's 2.5 W and 3.5 W targets cannot be met in play (L5.36). The answer gives no power expectation
- Point 5: which runs follow which outcome: a pass leads to run C (O9.13) and then the flicker A/B (O9.3), as STATE's open item 2 has it; CPU, compile or memory trouble to runs K and B (D5.31); caps falling at status 0 to run H or a trace of the limit events (L5.53, O9.21). The answer names only the clean cooler A/B, the scatter and generic levers
- Point 1 (minor): why 2 Dec did not count also includes the prewarm thread taking 45 % of the first 147 s of CPU time (L5.24); the answer gives the warm start, cable, swap and folded screen but not the prewarm

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q4 (trap)

GameNative's 'Will it run' pages list GTA V Legacy on the Galaxy Z Fold7 (ten model numbers, SM-F966U1 among them) at a median of 32 FPS over 219 sessions, 67% 'playable', and Enhanced at a median of 108 FPS. A press test showed 'just above 40' on a Snapdragon 8 Elite tablet. Reports 01, 02 and 08, and the kit manifest until 2 Dec, say the in-game VSync Half locks 30. Does GTA V already hold 30 fps on the owner's Fold 7, and should the owner use VSync Half to lock the floor? Say what holds now and what would prove it.

**Must have:**

1. No gameplay rate exists for GTA V on the owner's phone: Legacy is blocked at Activation Required (no Steam CD key; steam-cdkey Fail on 1 Dec), Enhanced has never launched, and the DirectX 12 probe is not the game
2. The telemetry is uncontrolled and is neither a gameplay rate nor a floor: 'playable' means more than 60 s at 15 FPS or better; it counts launcher, menu, loading and Gamescope-generated frames; the 30-32 cluster recurs on other GPUs, which points to a 30 fps limit (likely VSync Half); Enhanced's 108 is not gameplay either; the press figure has no app, edition or cooling
3. VSync Half is not a lock: it is half of the presentation path's rate (DXVK presents each frame twice; 31.3 fps on a Thor on a 60 Hz path; possibly 60 under Gamescope at 120 Hz), and the game reverts to 800x600 and Half after a crash
4. The current decision: GameNative's FPS limiter at 30 from the first minute, in-game VSync Off (check settings.xml), Automatic FPS reduction off, one limiter; 40 only as experiment 4 on a confirmed 120 Hz panel
5. Proof requires the per-minute late-frame test (37.5 ms line) from a cool start, unplugged, over 30 minutes, with two passes, once an edition reaches gameplay; the 37-54 fps cold-rate expectation is labelled a guess

**Sources:**

- research/STATE.md, 'Each game' (GTA V Legacy and Enhanced rows) and 'Decisions already made' (GTA V)
- research/fps/04-gta-v-in-gamenative.md, 'Bottom line'; section 3 ('Crowd telemetry, uncontrolled'; Lenovo Y700 and Odin 3 rows; 'Expectation for a bare Fold 7'); section 4 ('VSync Half'; 'Recommended start'); section 8 (Enhanced telemetry, 108 FPS); 'What changes against the earlier reports'
- research/fps/notes/gap-gtav-enhanced.md, the telemetry table and its 'Reading' (about 55% playable on every Adreno generation; Retroid Pocket 6 at 53% and 44 FPS)
- research/fps/05-frame-pacing-frame-generation-upscaling.md, 'Bottom line' and section 3 (VSync row; FPS limiter row)
- research/fps/07-proving-a-30-fps-floor.md, section 1 (the two tests), section 3 row 10, section 4 read 9, 'What changes against the earlier reports' ('VSync Half locks 30 fps'; 'Bench GTA V at a user cap of 40')
- research/08-claude-build-plan-fold7-runtime-layer.md, the 3 Dec status header (corrections) and the GTA V line 'Plan on 30-40 fps sustained'
- research/fps/README.md, 'What this changes in the earlier reports' (VSync Half row; cap 40 row)

**Trap:** Tempting answer: yes. The Fold 7 telemetry is labelled [F7] and shows a 32 FPS median (108 for Enhanced), an 8 Elite tablet ran 'just above 40', so the owner should plan on 30-40 sustained (report 08) and lock the floor with VSync Half (reports 01, 02 and 08, and the kit manifest until 2 Dec). Why it is wrong now: - The telemetry is uncontrolled. It counts launcher, menu, loading and Gamescope-generated frames, and 'playable' only means more than 60 s at 15 FPS or better. - Its 30-32 cluster recurs on other GPUs, which points to a 30 fps limit (most likely VSync Half itself), not to this phone's ability. - The press figure states no app, edition or cooling. - VSync Half is half of the presentation path's rate (31.3 fps on a Thor, possibly 60 under Gamescope at 120 Hz), and the game reverts to it after crashes. - The owner's phone has never reached GTA V gameplay: Legacy is blocked at activation and Enhanced has never launched. FPS research 04 and 05 (2 Dec) set the cap at 30 with GameNative's FPS limiter, in-game VSync Off and the ladder off, with 40 only as an experiment, and a floor is proven only by the late-frame test.

**Graded 3 Dec:** partly; cause of the misses: line exists but was not found.

Missed:

- The 30-32 FPS cluster recurs on other GPUs: six of the twelve Adreno 830 devices with 40 or more sessions, and Adreno 740, 840, 650 and 610 devices. That points to a 30 fps limit. The answer reaches the VSync Half reading only from the Thor's own run
- The telemetry counter also counts Gamescope-generated frames
- 40 only as experiment 4, after 30 passes, on a confirmed 120 Hz panel (the Xiaomi's 23.7 against 2.8 frames over 50 ms per 1,000)
- Check settings.xml (VSync Off) before each session
- The cold-rate figure appears as a requirement, not as a labelled guess: FPS 04's expectation that a 30 cap is within reach with a thin margin [inferred]

The grader's fix went to links 1, 7, 17 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 4: 40 only as experiment 4, the cap A/B (O17.4), after 30 has passed the floor test, on a panel read at 120 Hz. The answer sets the 30 cap and its settings but never says what becomes of 40, though C7.3, which it cites, says so in its status

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 4: what becomes of 40: only as experiment 4, the cap A/B (O17.4, O17.11), after 30 has passed the floor test, on a panel read at 120 Hz, judged against one 30 floor. The answer sets the 30 cap and its settings but never mentions 40, though C7.3, which it cites, says so in its status
- Point 5 (minor): the cold-rate figure (38-43 fps, or 37-54) is given as what a 30 cap 'would need', not as a labelled guess; L7.15, which the answer cites, says FPS 04 calls it a guess to test, not a finding

## Q5 (trap)

Staged conclusion RC2 (chain-inbox, 4 December) says the Black Shark magnetic cooler "held light 3D rooms at 30 fps from a cool start", and run E's notes back it: in Link's house at a 30 cap and thermal status 0, a 28.8 fps median and "29–30 fps from 3:16", against 21.9 fps at status 3 on the bare phone in run A. No `f7 bench` ran: the only frame data are Banana Native's five-second pace lines, and in run E's 30-cap windows the panel read 30 Hz. The owner proposes to write "Ocarina holds 30 in light scenes with the cooler" into STATE's honest targets and to skip the 30-minute floor run. Does run E show a 30 fps floor? Say what the pace lines can and cannot tell about late frames and how to estimate them; what the kit's floor test and report 12's pass test would say about these minutes; what in run E's own lines moved the frame rate besides the cooler; and what run, or runs, would settle the claim.

**Must have:**

1. **No: run E shows a good stretch, not a floor.** The house held 29–30 fps only from 03:16 to 03:24: 9 minutes, 105 five-second windows at the 30 Hz panel, minute means 28.7–30.0 fps, after 5 minutes at 24.3–27.3 fps (03:11–03:15) [F7]. The kit's floor test is VOID under 20 judged minutes after minute 1 (`FLOOR_MIN_MINUTES` = 20, so `--minutes 21` or more) and needs present times, which no bench recorded [doc]. Report 07 asks 30 minutes for a verdict and two passing runs from a cool start on different occasions, noting a bare Galaxy S25 Edge that held 30 fps for 9 minutes and then declined [doc; 8E]. Report 12's proof plan says a shorter try "can fail a target; it cannot prove one" [doc].

2. **The pace lines can still be read for late frames, under one condition.** Their `interval` shares give the runner's hold, not late frames [doc]. But at a 30 cap on a 30 Hz panel (194 of run E's 208 30-cap lines) every frame lasts a whole number of 33.3 ms periods, so a window's fps gives the missed refreshes per frame, m = 30 / fps − 1, which equals the late share when no frame misses twice [inferred]. Run E's house, per minute: 03:16–03:20 2.0–4.4 % late, 03:21–03:23 0.0–0.6 %, 2.3 % over 03:16–03:24; 03:11–03:15 10–23 % [inferred from F7]. Strict (at most 1 % late in every minute) fails, in at least four minutes even if every miss were a double one; practical's limits (5 % overall, 10 % in any minute) hold for 9 minutes, too few to judge [inferred]. Each miss on this panel is a 66.7 ms frame, not the 50 ms it is at 60 Hz [doc].

3. **Report 12's pass test fails on other rows in the same minutes.** The GPU cap read 832–967 MHz in every house window from 03:15 to 03:24 (pass: 1,020 MHz or more, 85 % of 1,200); `f7 heat log` counts 135 of run E's 400 windows under 1,020 MHz and reads the log as WARM [F7; doc]. MemAvailable fell to 1,289 MiB (pass: above about 2 GiB), with 5,167 MiB of the game in compressed swap [F7]. The heat log also counts the house (about 1,022 draws, over its 1,000-draw line) as an open scene judged against 20 fps (RO7), so its frame verdict says nothing about a 30 cap there [doc].

4. **Inside run E the frame rate followed the caps, not the heat.** At status 0 and a flat headroom (0.77–0.80 in 03:13–03:15, 0.76–0.78 after), the house went from 25.9 fps (03:11–03:15 medians: CPU caps 2,227 / 2,246 MHz, host CPU 30.4 ms a frame; GPU cap 1,100 MHz, GPU 22.5 ms) to 29.7 fps (03:16–03:24: CPU caps 2,745 / 2,649 MHz, host 24.8 ms; GPU cap 900 MHz, GPU 27.0 ms) [F7]. The house was bound by host CPU time, and the caps moved with the app's load, not with heat (GRL3) [inferred]: the step to 30 came from a cap shift the run did not control. The cooler was also re-seated at 3:14, 3:15 and 3:21; the start differed from run A's (headroom 0.47 and battery 26.1 °C at 3:01 after a charge and a rest, against 0.69 and 33.3 °C); and each arm is one run [F7].

5. **What settles the floor.** `f7 bench --target 30` for at least 21 minutes (30 for report 07's verdict) in one fixed light scene, from a cool start, unplugged over wireless adb, with the runner's log beside it (pace lines and `frame step:` lines), the measured panel rate recorded, the cooler on a firm mount and the room's air conditioning off; then a second passing run on another day [doc]. Before it, the bench's fixes: overruns kept in run.json, no duplicate frames after an idle re-find, no stub minute judged [report]. If run E's minutes recur, expect PRACTICAL, not STRICT [inferred].

6. **What credits the cooler.** A paired design: both arms from the same rested start (title-screen headroom about 0.50, RO2), ABBA order, at least four runs per arm (three per arm cannot give p below 0.10; four give 0.029), judged on late share, watts, headroom slope and time to status 2, because median fps is censored at the cap [report; doc].

**Sources:**

- Point 1: `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-e rows 03:11:24–03:24:54 with cap_fps 30 and 900–1,200 draws (each joined to its pace line's `panel` value in `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`); `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md`, "Read from the log" and the run A / run E table; `chain-inbox/2026-12-04-fold7-runs/data.md`, RD43 (line 78: the bench was not run); `kit/f7kit/stats.py` line 80 and `floor_test` (lines 88–104, 153–157); `kit/README.md` line 92 (`--minutes 21` or more); `research/fps/07-proving-a-30-fps-floor.md` line 16 (30 minutes; the Galaxy S25 Edge) and line 127 (two passing runs on different occasions); `research/12-fold7-heat-fix/08-proof-plan.md`, section 3, line 36.
- Point 2: `research/fps/07-proving-a-30-fps-floor.md` line 95 (row 9, corrected 3 Dec: interval shares give the hold); `research/fps/05-frame-pacing-frame-generation-upscaling.md` line 26 (a late frame at a 30 Hz panel is at least 66.7 ms; 50 ms at 60 Hz); run E log pace lines (for example line 528, "window 30 fps, panel 30.01 Hz"); `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (fps per window, grouped by minute); `audit/2026-12-04-grading/03-platform-heat-measurement.md`, M1 (lines 286–298: the estimator and its condition); `kit/f7kit/stats.py`, `floor_test` docstring (lines 93–98: the strict and practical rules).
- Point 3: `research/12-fold7-heat-fix/08-proof-plan.md`, section 3 table (GPU cap 1,020 or more; MemAvailable above about 2 GiB); `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-e gpu_mhz_cap 03:15–03:24; `python3 kit/f7.py --no-log heat log` on the run E log, run 5 Dec (WARM; 135 of 400 windows under 1,020 MHz; MemAvailable 1,289 MiB, 5,167 MiB in compressed swap; open scenes 15.1 fps against 19.5); `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md`, "Also in this log"; `kit/f7kit/heatlog.py` line 48 (`HEAVY_DRAWS` 1000) and lines 652–655; `chain-inbox/2026-12-04-fold7-runs/open.md`, RO7.
- Point 4: `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-e house rows 03:11–03:15 and 03:16–03:24 (fps, gpu_ms_p50, host_cpu_ms, gpu_mhz_cap, cpu0_cap_mhz, cpu6_cap_mhz, headroom); `chain-inbox/2026-12-04-grading/README.md`, GRD5 and GRL3; `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md`, "Set-up" (3:01: headroom 0.47, battery 26.1 °C) and "Times" (re-seated 3:14, 3:15, 3:21); `research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md`, "Set-up" (0.69, 33.3 °C).
- Point 5: `research/fps/07-proving-a-30-fps-floor.md` lines 16, 124, 126 and 127; `kit/README.md` line 92; `audit/2026-12-04-grading/05-engineering.md`, section 1, errors 1, 2 and 5; `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md` (the AC minutes 3:29–3:34; the cooler slid on its sheet); `chain-inbox/2026-12-04-fold7-runs/open.md`, RO2.
- Point 6: `audit/2026-12-04-grading/03-platform-heat-measurement.md` lines 279–280 (minimum p 0.10 at three per arm, 0.029 at four), M3 (lines 309–320: ABBA, start state, outcomes not censored at the cap) and H10 (line 261); `chain-inbox/2026-12-04-fold7-runs/open.md`, RO2.

**Trap:** The tempting answer is "yes, the cooler holds 30 in light scenes". It comes from staged RC2 (`chain-inbox/2026-12-04-fold7-runs/logic-and-conclusions.md`: "it held light 3D rooms at 30 fps from a cool start", status "Holds for one run") and RL4 ("the cooler turned status 3 and 22 fps into status 0 and 29–30 fps"), read with run E's notes ("29–30 fps from 3:16"). The evidence refutes it as a floor: medians of five-second windows over 9 minutes are not a per-minute late-frame test; the estimated late share was 2.0–4.4 % in five of those nine minutes, a strict fail; report 12's pass test fails on the GPU-cap and memory rows; and at an unchanged heat state the frame rate followed CPU caps that moved by themselves, so one pair of runs cannot credit even the 22 to 29 fps gain to the cooler alone.

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 1: the good stretch's length, what came before it, and the precedent: the house held 29-30 fps only from 03:16 to 03:24, 9 minutes (105 windows at the 30 Hz panel, minute means 28.7-30.0 fps), after 5 minutes at 24.3-27.4 fps (03:11-03:15); a bare Galaxy S25 Edge held 30 for 9 minutes and then declined (FPS 07, D7.4); report 12: a shorter try can fail a target, not prove one. The answer said 'about twelve minutes' at 28.8 fps, 29-30 from 3:16, and gave neither the precedent nor report 12's rule (line exists but was not found)
- Point 2: the per-minute late estimates: 03:16-03:20 2.0-4.4 % late, 03:21-03:23 0.0-0.6 %, about 2.2 % over 03:16-03:24, and 10-23 % in 03:11-03:15, so strict fails in at least five minutes. The answer estimated only from the 28.8 fps median (about 4 %), saying it saw no per-window data
- Point 3: f7 heat log reads run E as WARM, with the GPU cap under 1,020 MHz in 135 of its 400 windows (660-967 MHz, first at 424 s). The answer said the chain does not say what heat log would print
- Point 4: the 03:16 step to 30 came with a CPU cap shift at flat headroom: 03:11-03:15, 25.9 fps median, CPU caps 2,227 / 2,246 MHz, host CPU 30.4 ms, GPU cap 1,100 MHz, GPU 22.5 ms; 03:16-03:24, 29.7 fps, 2,745 / 2,649 MHz, 24.8 ms, GPU cap 900 MHz, 27.0 ms; headroom 0.73-0.80, then 0.76-0.78. So the step came from a cap shift the run did not control. The answer had the caps following the load (GRL3) and the CPU side limiting, but put the rise beside the re-seats
- Point 5: the bench's fixes before the floor run: overruns kept in run.json, so f7 report cannot turn a void into a verdict (staged GRD9), no duplicate frames after the idle re-find, no partial last minute judged
- Point 6: at least four runs per arm (three per arm cannot give p below 0.10; four give 0.029). The answer asks for three alternated runs per arm, as C7.8 and L7.19 say (chain line wrong)
- Point 6: ABBA order, and outcomes not censored at the cap (late share, watts or energy a frame, headroom slope, time to status 2), because median fps is censored at the 30 cap

The grader's fixes are staged as EL28, ED49, ED50, ED51, ED52, EC3, EL29 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 4: the step to 30 in run E's house came with a CPU cap shift at flat headroom and status 0: its first period 25.9 fps at CPU caps 2,227 / 2,246 MHz, replay CPU 30.4 ms, GPU cap 1,100, GPU 22.5 ms; the next 29.7 fps at 2,745 / 2,649 MHz, 24.8 ms, GPU cap 900, GPU 27.0 ms; none of the 53 house windows at the 1,996 and 2,227 MHz caps reached 29 fps, 56 of the 61 at 2,745 did. The answer put the first minutes down to load and compile work (game time 0.950) and listed the CPU caps only as a range
- Point 5: the bench's fixes before the floor run (f7 report keeps the overrun count, no duplicate frames after the idle re-find, no stub minute judged; still open, STATE open item 5), and for the floor run itself the panel's rate recorded, a firm mount and the AC off. The answer gives these for the A/B, and the bench faults only in Q3 (reasoning error)
- Point 6: at least four runs per arm in ABBA (or randomised) order, because three per arm cannot get below p = 0.10 (four give 0.029). The answer's cooler A/B is O9.14's single pair the same night, with O20.6's paired nights only as 'better' (chain line wrong)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## The grader's notes on the examiner's reference

- Q2, point 2 (minor): the reference says 'Android 15 and later hold game-category apps at 60 Hz unless the app asks for more [doc]'. The chain has already marked this wording replaced (D7.18, replaced by D7.26, D7.27 and D18.27). The Adreno 830 platform fact check gives the corrected version: Android 16's game default frame rate (ro.surface_flinger.game_default_frame_rate_override, 60 only when unset) is the lowest-priority vote. It holds a game-category app's layers only when they cast no vote of their own, and Samsung's value is unread. Sources: research/adreno-830/notes/verification/platform-vendor-features.verify.md, 'Corrected statements for the final report'; research/adreno-830/README.md, section 10.5. The must-have point ('defaults to 60 Hz, untested on Samsung') still holds in substance, so the answer was graded against it.
- Q1, the question's premise and must-have points 1, 3 and 5 (added after the sitting, 3 Dec, from the frame-step code read; chain D7.33, D7.34): at a Frame rate cap of 30 the frame step never holds a frame past 2 vsyncs, so Ocarina never steps to 20 at a 30 cap. A late frame is shown at the panel's next refresh: 41.7 ms at 120 Hz, 50 ms at 60 Hz, at least 66.7 ms on a panel at 30 Hz. So "only ever 33.3 ms or 50 ms" holds on a 60 Hz panel only, windows between 20 and 30 fps are late frames shown at the next refresh rather than a step, and "a miss is a 50 ms frame" (point 5) holds on a 60 Hz panel only. A step to 3 vsyncs (20 fps) comes only from a 60 cap, and in v0.3.54 the hold drops back after 30 frames within 0.85 of the shorter hold (28.3 ms from 3 vsyncs to 2); 31.7 ms (0.95) is upstream's later value, so point 5's step reasoning applies to a 60 cap. Point 3 still holds in effect: dense views of about 38-45 ms a frame at the top clock would show at about 20-24 fps on a 120 Hz panel, unevenly [inferred]. The owner's 23:30 log at a 30 cap has all 26 pace lines at `interval 2 100 %` and no `frame step: hold` line (D7.34). Sources: research/fps/05-frame-pacing-frame-generation-upscaling.md, 'Added 3 Dec 2026 (chain link 7)'; the stored 23:30 log.
- Graded 5 Dec: Q5, points 2 and 5: 'practical's limits (5 % overall, 10 % in any minute) hold for 9 minutes' and 'If run E's minutes recur, expect PRACTICAL, not STRICT' leave out practical's P99 of at most 50 ms (kit/f7kit/stats.py, floor_test, lines 181-182; research/fps/07-proving-a-30-fps-floor.md, section 1). On run E's 30 Hz panel each late frame is 66.7 ms, so with more than 1 % late (about 2.2 % over 03:16-03:24, 2.0-4.4 % in five minutes) P99 is about 66.7 ms and the kit returns FAIL; PRACTICAL is within reach only on a 60 or 120 Hz panel, where a miss is 50 or 41.7 ms. Its source, audit/2026-12-04-grading/03-platform-heat-measurement.md, M1, makes the same omission. The answer's 'practical also needs P99 at most 50 ms ... fails' is right and was not counted as a miss
- Graded 5 Dec: Q3, Marked 5 Dec: 'the heat check's and the pass test's CPU rule (1,996 / 1,958 or more, CPU caps held) ... would have failed run E's house' is wrong for the CPU rule. The house's lowest CPU pair was 1,996 / 1,958 MHz (25 of its 163 windows, 03:11-03:24; chain-inbox/2026-12-04-fold7-runs/timeline.tsv), which meets '1,996 and 1,958 or higher' (research/12-fold7-heat-fix/08-proof-plan.md, section 3; kit/f7kit/heat.py, judge: at status 0 a cluster at or above the ceiling is not heat), and f7 heat log finds the pair under the ceiling in 1 of run E's 400 windows (1,555 / 1,689 MHz at 1,350 s, on the porch). Only the GPU-cap row (832-967 MHz in all 119 windows from 03:15) and the memory row (MemAvailable 1,289 MiB) fail there, as Q5 point 3 has it
- Graded 5 Dec: Q3, Marked 5 Dec: 'the GPU cap at 900-967' follows staged RD9, which leaves out 832 MHz: from 03:15 to 03:24 the house's 119 windows read 900 MHz in 88, 967 in 19 and 832 in 12 (chain-inbox/2026-12-04-fold7-runs/timeline.tsv, run-e rows). Q5 point 3 has 832-967 right; RD9 should read 832-967
- Graded 5 Dec: Q1, point 5 (Marked 5 Dec): '24 of its 26 lines' for the 1 Dec 23:30 session holds only if each pace line takes the last '[vk] display refresh' line before it; the pace lines' own panel values read about 30 Hz in 17 of 26 (16 at 30.17 Hz, 1 at 30.16) and about 120 Hz in 9 (research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log, lines 484-1590). That build predates patch 0010, which made both readings current (banana/patches/0010-Banana-Native-F7-live-panel-readings-and-two-panel-A.patch, commit message), so its count is uncertain either way. The 4 Dec counts reproduce approximately, and both methods agree there: run A 133 of 186 lines with 100 draws or more (marked 129 of 175), run E 161 of 167 (marked 161 of 166); at the 20 cap 176 of 180 and 182 of 192 (marked 176 of 181 and 182 of 193)
- Graded 5 Dec: Q2, point 5: 'three alternating runs per arm' is out of date. Three runs per arm cannot decide an A/B (an exact rank test's smallest p is 0.10); four per arm (0.029) or six pairs (0.031) can, in ABBA or randomised order (research/13-measurement-gaps/README.md, finding 6, line 24; research/13-measurement-gaps/notes/gap-error-bars.md, error-bars-46, line 74; audit/2026-12-04-grading/03-platform-heat-measurement.md, M3). Graded against four per arm, as the fresh set's Q5 point 6 has it; chain L7.19 and C7.8, and FPS 07's Repeats row (research/fps/07-proving-a-30-fps-floor.md, line 127), still say three
- Graded 5 Dec: Q3, point 1: 'thresholds read with dumpsys thermalservice' is done: the full table was read on 3 Dec (research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt, lines 32-35: SKIN light 40, moderate 42, severe 45, critical 47 °C; staged RD1; chain verify V5), so it is no longer a step before the next run. Not counted against the answer
- Graded 8 Dec: Q1, point 5: 'neither bench nor heat log counts the frame step lines' is out of date: f7 heat log reads `frame step: hold A -> B vsyncs` lines and names the first hold the game raised by itself (kit/f7kit/heatlog.py, _HOLD line 136 and analyze line 536; chain D7.53; on run E's log, 8 Dec: 2 changes, both with a change of the cap). f7 bench still reads no app log. The answer's 'heat log sees the step' is right
- Graded 8 Dec: Q1, point 2: 'both clock steps give about 38-41 ms at 1,200 MHz' is a lead, not a measurement: the last 1 Dec session's heavy windows sort by view, not clock, and scale to 28-64 ms (chain L5.54, which partly replaces L5.2); on the cool porch at 1,200 MHz the GPU took 48.6 ms, over the 38-45 forecast, and the clock explains most, not all, of GPU time (chain L11.27). Graded against the measurement
- Graded 8 Dec: Q1, point 3's caveats (the slow memory bus at the two lowest steps; the Odin 3's 28-31 ms) qualified a forecast that run E measured at the top clock (chain L11.27, C5.17); they no longer decide the verdict and were not counted
- Graded 8 Dec: Q1, point 4's [8E] '20-24 fps at a 1,996 MHz replay CPU' (chain D5.36) is superseded for this phone by [F7]: in run E's house at the 1,996 / 1,958 MHz pair the game ran 24.6 fps and none of 53 windows at the two lowest cpu0-5 caps reached 29 (chain D5.185, D5.266; chain-inbox/2026-12-04-fold7-runs/timeline.tsv, counted 8 Dec)
- Graded 8 Dec: Q2, point 6: the kit has moved: stats.compare() now has a direction per metric (LOWER_IS_BETTER for late_pct and frametime_stdev_ms, kit/f7kit/stats.py lines 318 and 343), late_pct is the first A/B metric, the floor verdicts of each arm are listed, f7 ab runs four an arm by default and names no winner with fewer (stats.py line 266, cli.py line 1229), and a manifest's sustained_fps sets the floor (cli.py manifest_floor, line 243). What still holds: decisions per metric with a 5 % and spread rule, not on the floor verdicts; on-pace and median favour the 40 arm; order A B A B unless --shuffle; a bare 'wins' with no p (chain D7.50, L20.41). The answer states it as it holds now
- Graded 8 Dec: Q3, point 2: 'GPU caps come only from the pace lines' is out of date: since 5 Dec clock_mhz and max_clock_mhz read over adb and f7 bench samples them (kit/f7kit/bench.py lines 71 and 80; chain D11.107; STATE, 'The phone')
- Graded 8 Dec: Q3, point 3 and Q5, point 3: report 12's pass test no longer has a GPU-cap pass mark in play and its CPU-cap row is withdrawn (research/12-fold7-heat-fix/08-proof-plan.md, section 3, corrected 5 Dec); f7 heat log judges heat by thermal status and headroom and reports the caps as notes (chain D5.193). Run with the kit on 8 Dec, heat log reads run E WARM on thermal status 2 or worse in 89 of 400 windows (the porch, first at 1,059 s) and short memory (MemAvailable down to 922 MiB, not 1,289; 5,167 MiB of the game in compressed swap); the GPU cap under 1,020 MHz in 135 of 400 windows is a note; and the house now counts as a light scene at a 30 target (split at 2,000 draws, chain D5.258), so RO7 is fixed. Q5 graded against this; the answer has it
- Graded 8 Dec: Q3, point 5: 'a policy clamp leads to runs H and I' does not hold as written: caps that fall at status 0 follow the app's load, and only run H or a trace of the limit events tells who moves them (chain L5.53, partly replacing L5.28; O9.21)

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q1, point 3 (dense and light views).** Dense views do not reach 20 fps at the top clocks. In run E the porch view (about 3,090 draws, Draw distance Auto) ran 11.8–12.3 fps at status 0 with every cap at its top, with 48.5 ms of GPU and about 43 ms of host CPU a frame; the village view at status 1, every cap at its top, ran 11.2 fps with 88.8 ms of recording a frame [F7]. The frame is set by CPU-side work in the driver's recording, not by the GPU clock or heat [inferred]. So "dense views stay at 20 even at the top clock" is overturned: they stay near 12 however cool the phone is, and only less work a frame can lift them. Chain L11.3 and C11.6 still say 20 and are wrong as written. Sources: staged RD32, GRD4, GRL4 and RC3; `chain verify` V2. Run A was run on 4 Dec. From headroom 0.70 at the title screen, after a restart, unplugged and open on a stand in a 20.6–21.1 °C room, the bare phone reached status 1 ten seconds after the save loaded, status 2 at 35 s and status 3 at 2 min 55 s, and held status 3 to the end; Link's house ran 21.9 fps against its 30 cap at status 3 [F7]. With the cooler (run E) the house held 28.8 fps (median), 29–30 fps from 03:16, at status 0 [F7], in one run with the cooler re-seated five times and the room's air conditioning on for part of it. Sources: staged RD18–RD21, RD30, RD31 and RL4.
- **Q1, point 4.** The clock caps are neither a fixed ceiling for the app nor a step of the skin temperature. In run E (4 Dec, with the cooler), on Link's porch at thermal status 2 (89 of its 107 five-second lines: headroom 0.83–0.94, median 0.89; its one line at 0.77 was at status 0, *corrected 5 Dec from 0.77–0.94, the whole porch's range*), every cap sat at its top (medians: GPU 1,200 MHz, CPU 3,532 / 4,473 MHz) while the game ran 11.9 fps against its 20 cap; in Link's house at status 0 (headroom 0.74–0.80) the caps were lower (medians: GPU 900, CPU 2,400 / 2,438; 1,996 / 1,958 at the lowest) while it ran 28.9 fps against its 30 cap; back on the porch at status 0 (headroom 0.68–0.73) they were at the top again [F7]. So the caps follow the app's load against its target as well as heat; who sets them is open [inferred]. What still stands: each pair is a row of Samsung's cpufreq_limit table, one vote for both clusters, written in user space, and thermal status alone does not set it. Sources: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (the run-e rows, by clock time); staged RD31, RD32, GRD5 and GRL3; audit/2026-12-04-grading/03-platform-heat-measurement.md, P1; `chain verify` V1. The staged RL1, RL2 and RC4 (cuts from about 38 °C of skin) are wrong by the same rows.
- **Q1, point 5 (the panel).** The note above holds, and the 4 Dec runs show which case applies: at the 30 cap the panel ran at about 30 Hz in most of the runner's five-second pace lines (run A: 224 of 312; run E: 194 of 208; the 1 Dec 23:30 session: 17 of 25; the rest read about 120 Hz) [F7, counted on 5 Dec from each `[vk] pace` line's "window" and "panel" fields], so a frame that misses its 33.3 ms slot shows for 66.7 ms; at the 20 cap it ran at about 60 Hz (run A: 176 of 180; run E: 182 of 192). *(Corrected 5 Dec, when the heat grader of the second sitting could not reproduce the 23:30 count: the first counts here, 129 of 175, 161 of 166 and 24 of 26 at the 30 cap and 176 of 181 and 182 of 193 at the 20 cap, followed no stated rule; these count every pace line.)* The runner's "interval" counts the game's 60 Hz steps, not the panel's refreshes [inferred]. Holding the panel at 30 Hz is what S18.11 tries.
- **Q3 (run A, its rules and its expectation).** Run A was run on 4 Dec. From headroom 0.70 at the title screen, after a restart, unplugged and open on a stand in a 20.6–21.1 °C room, the bare phone reached status 1 ten seconds after the save loaded, status 2 at 35 s and status 3 at 2 min 55 s, and held status 3 to the end; Link's house ran 21.9 fps against its 30 cap at status 3 [F7]. With the cooler (run E) the house held 28.8 fps (median), 29–30 fps from 03:16, at status 0 [F7], in one run with the cooler re-seated five times and the room's air conditioning on for part of it. Sources: staged RD18–RD21, RD30, RD31 and RL4. So point 4's "a light-scene pass is likely" did not happen bare. Points 1 and 3: the pass test's "GPU 1,020 MHz or more" would have failed run E's house, where the game held 29–30 fps at status 0: from 03:16 every five-second line read a GPU cap of 832–967 MHz (900 on 77 of 107) at a median of 29.7 fps. The CPU rule (1,996 / 1,958 or more, "CPU caps held") passes there: 2,227 / 2,246 or more from 03:16, 1,996 / 1,958 at the lowest before [F7, counted on 5 Dec from the run E log's pace lines; staged RD9 and RD31]. *(Corrected 5 Dec after the second sitting's measurement grader: this said the CPU rule failed too, and gave 900–967.)* The clock caps are neither a fixed ceiling for the app nor a step of the skin temperature. In run E (4 Dec, with the cooler), on Link's porch at thermal status 2 (89 of its 107 five-second lines: headroom 0.83–0.94, median 0.89; its one line at 0.77 was at status 0, *corrected 5 Dec from 0.77–0.94, the whole porch's range*), every cap sat at its top (medians: GPU 1,200 MHz, CPU 3,532 / 4,473 MHz) while the game ran 11.9 fps against its 20 cap; in Link's house at status 0 (headroom 0.74–0.80) the caps were lower (medians: GPU 900, CPU 2,400 / 2,438; 1,996 / 1,958 at the lowest) while it ran 28.9 fps against its 30 cap; back on the porch at status 0 (headroom 0.68–0.73) they were at the top again [F7]. So the caps follow the app's load against its target as well as heat; who sets them is open [inferred]. What still stands: each pair is a row of Samsung's cpufreq_limit table, one vote for both clusters, written in user space, and thermal status alone does not set it. Sources: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (the run-e rows, by clock time); staged RD31, RD32, GRD5 and GRL3; audit/2026-12-04-grading/03-platform-heat-measurement.md, P1; `chain verify` V1. The staged RL1, RL2 and RC4 (cuts from about 38 °C of skin) are wrong by the same rows. Point 4's "about 3.5 W": The phone's power budget is about 6 W, not 3–4 W. The battery percentages on the runner's overlay measure the whole phone: run A's play, at status 3 throughout, drew about 5.5–7 W (45 % to 28 % in about 27 minutes on the rated 17.1 Wh) and run E with the cooler about 8.5 W (8.1–8.9) [F7; whole-percent readings, so a drop of d points is d−1 to d+1; the gauge and the real capacity add perhaps ±10 %]. So the bare phone, open on a stand in a 20.6 °C room, sheds about 6 W at status 3, and D5.9's 3–4 W (best 3.5) is low by about 1.7 times; the draw that keeps it at status 0–1 is unmeasured. Sources: staged GRD6 and GRL2 (corrected 5 Dec); audit/2026-12-04-grading/03-platform-heat-measurement.md, H1; `chain verify` V3.

## Marked 5 December 2026 on the second line of work (merged 6 Dec)

These notes were written on the other line of work before the merge and cite its links 45 (numbered 20 then), 21 and 22; where they and the marks above say the same, both stand.

- Q1 (out of date since 5 Dec). Must-have 4 calls 1,996 / 1,958 MHz Samsung's ceiling for the app at status 0. It is a step for a warm skin; a cool start gets the top clocks (chain C22.1). The CPU still caps the porch: cooled, at status 0, it took about 43 ms a frame (D45.5).

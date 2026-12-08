# Link 7, continued: holding 30 fps

The rest of [link 7](07-thirty-fps-floor.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 7 and number on from that file's (`python3 kit/f7.py chain next 7`); the two files are one link, read in order. `f7 chain link 7` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D7.40 | Frame rates in runs A and E sit on whole refreshes: the porch read 12.2 fps in run A (95 % 11.8–12.4) and 11.9 in run E at status 0 (11.8–12.0), 60 Hz over 5 refreshes (83.3 ms), though its GPU time fell 36 % (D11.53); run E's porch pace lines read `interval 3 100 %` with `window 20 fps, panel 60.00 Hz`. The panel changed rate within a run: run E's pace lines read 30.00–30.01 Hz 194 times and 60.00–60.02 Hz 182 times; run A's also 120.03–120.04 Hz 70 times | [F7] (the owner's phone) | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "The phone's figures" (XD4, XD6, XD7); [run E log](../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log), lines 13759 and 13788; [derived.tsv](../research/14-expert-measurement-gaps/staged-2026-12-05/derived.tsv); checked at the source 5 Dec |
| D7.41 | The encoder at the porch, from Banana Native's `pace cost` lines. Run E at status 0 (line 14550): the encoder thread on a core 58.9 ms a frame, the replay thread 43.8 ms; the recording took 82.4 ms, of which commit 40.8 ms (encoder drain 39.0). Over every porch `pace cost` line (after a pace line of over 2,500 draws) the encoder's time on a core had a median of 61.0 ms in run E (192 lines, 31.9–65.8) and 58.1 ms in run A (194 lines, 39.6–83.2). Of its calls, render passes took a median of 33.2 ms for about 1,820 passes a frame in run E (31.8 ms, about 1,870 in run A) and part submits about 15 ms; at line 14550 draws took 2.7 ms (3,068) and push descriptors 5.2 ms | [F7] (the owner's phone) | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "The phone's figures" (XD8, XD9); [run E log](../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log), line 14550 and every porch `pace cost` line; [run A log](../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log), the same lines; the pass and submit medians read 8 Dec |
| D7.42 | The five-second windows are strongly autocorrelated: lag-1 autocorrelation of GPU time 0.84–0.95 in four of the five scenes of runs A and E (0.55 in run E's porch at status 0), with automatic block lengths of 2.6–18.4 windows | [F7] (the owner's phone) | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "The phone's figures" (XD12); [derived.tsv](../research/14-expert-measurement-gaps/staged-2026-12-05/derived.tsv), columns `acf_lag1` and `block_len` |
| D7.43 | Report 13 (measurement gaps, 4 Dec), by its own arithmetic: the strict floor's "no minute over 1 % late" passes reliably only at a true late share of about 0.5 % or less (at 0.6 % a 30-minute run fails by chance about one time in three), and one Banana Native step-up, about 30 frames, fails a minute on its own; three runs per arm cannot decide an A/B (smallest p 0.10), four per arm (0.029) or six pairs (0.031) can; `compare()` names a false winner between identical set-ups in about 7 % of trials at 3 % run scatter and 21 % at 5 %, and under a cap the 1 % low reads only 30, 24 or 20. It proposes a Wilson interval and a late-event count in `floor_test()`, no 1 % low in `compare()` and `repeatability()` under a cap, and no "wins" below four runs per arm | [inferred] (the arithmetic); [doc] (the smallest p-values) | [report 13, measurement gaps](../research/13-measurement-gaps/README.md), section 1 (points 5 and 6); the same, section 2 |
| D7.44 | The sign of battery current in Perfetto: its trace proto calls positive `current_ua` current drained from the battery, while its own battery page shows negative `batt.current_ua` while discharging and positive on USB, as does a 2026 guide | [doc] | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "Outside sources" (XD24): Perfetto's trace proto, its battery-counters page and androidperformance.com (4 May 2026); checked at the sources 5 Dec |
| D7.45 | GameNative's crowd telemetry to 7 Dec 2026 (180 days): Enhanced is Great or Works on 56 of 168 devices with enough data (33 %), Unreliable on 106, Broken on 6; of 7,885 sessions 4,142 (53 %) were playable. AYN Odin3 (Adreno 830): Unreliable, 426 sessions, 59 %, median 57 fps; Samsung SM-S948B (Adreno 840): Works, 381 sessions, 68 %, median 38. Legacy on the Fold7: Unreliable, 167 of 244 sessions (68 %) playable, median 32 fps; across Adreno 830 devices Works, 3,098 of 4,583 (68 %); Great or Works on 86 of 175 devices | [F7] (other owners' Fold 7s, crowd telemetry, uncontrolled); [8E] (AYN Odin 3); [other] (SM-S948B, Adreno 840 and the other devices) | [DIGEST](../research/pool/DIGEST.md), "7 December 2026" (gamenative.app is not reachable from here) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L7.29 | D7.40, D7.33, D11.53 | A frame rate rounds to whole refreshes: both porch runs sit on 5 refreshes of 60 Hz (83.3 ms), so their fps could not show a 36 % fall in GPU time, and the panel changed rate inside a run. Report a frame's parts (GPU, encoder, recording) first, and the share of frames at each refresh count, never fps averaged across panel changes [inferred] |
| L7.30 | D11.53, D7.41, D5.67, D5.73 | At the porch run A was GPU-bound (76 ms of GPU against about 58 ms of encoder); in run E, with the GPU at 48.6 ms, the encoder at about 59–61 ms became the slowest stage. Both exceed the 50 ms a 20 cap allows, so 20 fps there needs both under 50 ms [inferred] |
| L7.31 | D7.41, D6.33, D5.64 | Most of the encoder's time at the porch goes to render passes (about 32–33 ms for about 1,820–1,870 a frame) and part submits (about 15 ms), little to draws (about 3 ms). Both runs had Keep cave walls on (D5.64), the setting the build 3 analysis expects to cut passes 75–90 % in dense village frames and 36–42 ms of encoder CPU (D6.33). So the encoder has a named lever, which O9.3's dense-village arm already measures; a shorter draw distance cuts draws and may leave most passes [inferred] |
| L7.32 | D7.42, D7.36 | With lag-1 autocorrelation of 0.84–0.95, 127–191 windows carry the information of about 4–17 independent ones (n(1−ρ)/(1+ρ)), so an interval that treats windows as independent is about three to five times too narrow; intervals on window figures use the block bootstrap of the long form's derive.py [inferred] |
| L7.33 | D7.14, D7.15, D7.43 | Late frames come in runs, so the minute, not the frame, is the unit: at 0.5 % late over 21 minutes at 30 fps (37,800 frames) the 95 % interval is about 0.43–0.57 % if frames are independent and 0.34–0.66 % if late frames come five at a time. One run cannot place a result on either side of a 0.5 % threshold [inferred] |
| L7.34 | D7.43, D7.36, L7.28 | Report 13's four per arm or six pairs is the least that can show anything, not enough: an exact sign-flip test on n pairs cannot go below p = 2/2ⁿ (0.125 at 4 pairs, 0.031 at 6), and 4 against 4 unpaired not below 0.029. At a session-to-session spread of 1.5 fps (assumed, unmeasured: O9.22) a 2 fps change needs about 9 pairs. "No difference" (run B, O9.5) needs an equivalence test with its margin set first: at ±1.5 fps about 17 pairs; with fewer, report "inconclusive", not "no effect" [inferred] |
| L7.35 | D5.53, D7.14 | Bypass charging takes the battery's charge heat away but keeps the charger's conversion losses, and the phone keeps reading "charging" (D5.53), which the floor test voids (D7.14): a bypass run is an arm of its own, never pooled with unplugged runs [inferred] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C7.10 | L7.29 | Report a frame's parts and each frame's refresh count first, fps second: fps alone hid the porch's 36 % fall in GPU time | Holds (8 Dec) |
| C7.11 | L7.32, L7.33, L7.34 | Every interval on window or frame figures uses a block bootstrap or minute clusters; sample sizes come from a measured session spread, 6 pairs being the least that can show anything; "no effect" needs an equivalence margin set before the runs | Holds (8 Dec); the spread is O9.22. The kit's `f7 ab` and `floor_test()` do none of this yet (D7.36, D7.43) |

## Corrected on 3 December 2026

The morning's line-by-line check changed these lines; it overturned none, so it replaced no ID (the replacements came later that day: last section).

- D7.2 said "stock settings": the path, forest-exit and Deku Tree readings had Keep cave walls at every third report, and the outdoor readings' cap and heat are not stated. The handheld is named: an AYN Odin 3.
- D7.4 now says which build held 30 (a development build of DroidPlay Core) and that the source is a fact-checker's find.
- D7.5 adds the profile's limits: "CPU-bound" held only with the GPU at its top clock.
- D7.6 adds that the 30 cap was DXVK's limiter, not GameNative's, and what the post leaves unstated.
- D7.7: the 62% is one benchmark run each way on a Xiaomi 17T Pro; Multiblock and TSO are added.
- D7.9 describes the old rule, which stopped being the kit's verdict on 2 Dec (D7.14).
- D7.10 names the AYN Thor behind the cost figures.
- D7.11 names the AYN Odin 2 (Adreno 740, Turnip); its six kills were a debugging sequence.
- D7.12: the "Galaxy tablet" is a Galaxy Tab S8 Ultra; the Galaxy S25 and the owner's caps in play are added.
- D7.13 said GTA V was "not measured on a Fold 7 at all": uncontrolled crowd telemetry exists, but it is not a gameplay rate.
- C7.3's status said "the game does not start yet": Legacy starts and stops at "Activation Required"; Enhanced has not been launched.
- C7.6's status now says what the kit's floor test checks and what it does not.

Later that day the source check of the added lines added D7.32 (the limiter's default of 60) and corrected L7.20, L7.21, C7.3 and L7.4's mark (`DXVK_CONFIG` still reaches DXVK's limiter), L7.22, L7.23, L7.26, L7.27, C7.7, C7.9, B7.1, D7.27 and D7.31.

The exam then partly replaced D7.1 and D7.17 by D7.33 and D7.34 (no step at a 30 cap; 28.3 ms, not 31.7), moving L7.1, L7.6, L7.7, L7.11, L7.16 and C7.1; D7.29 regained the crash's base dependence; D7.5, D7.13, D7.16, L7.5, L7.8, L7.15, L7.20, L7.27 and C7.3 gained what it found.

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|
| S7.1 | Measure over wireless debugging, with the cable out | Settings › Developer options › Wireless debugging › on, then Pair device with pairing code; on the Chromebook `adb pair IP:PORT`, then `adb connect IP:PORT` with the address on the Wireless debugging screen; pull the cable before the run | A USB cable charges the phone, adds heat and spoils the watt readings (D7.30). The floor verdict voids a run only when a sample's battery status reads charging, so a cable on a full battery still passes (D7.14): unplug by hand | in use: the standing rule (C5.1); the 2 Dec Ocarina session was on the cable and is not a measurement (D5.40) | D7.30, D7.14, C5.1 |

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|
| B7.1 | One log digest per engine, over adb (later through Shizuku): engine version, driver, profile, the app's last log lines and its thermal trace for GameNative, Banana Native F7 and Dolphin, plus `cmd game list-modes` for each, so a floor verdict comes with the app's own step-down, kill and heat lines | D7.28, L7.11, D7.14 | The same digest comes out for all three engines after one run each, and beside a bench verdict it shows the step-down and kill lines L7.11 asks for (parts of kit gaps 7–9, O9.6) | idea: the design study's digest (05, "Diagnostics") and its roadmap items 4 and 5 (08); nothing written; B18.5's doctor would ask `list-modes` too |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O7.1 | Does Samsung step GameNative's CPU cap with the skin as it stepped Banana Native's (the top clocks below headroom 0.73, 1,996 / 1,958 MHz at headroom 0.82: C5.17)? | At GTA V's first start (O9.4), cool and unplugged: `f7 heat check`, then with the game in front read `adb shell cat /sys/devices/system/cpu/cpufreq/policy0/scaling_max_freq /sys/devices/system/cpu/cpufreq/policy6/scaling_max_freq` every few seconds for two minutes (the caps `f7 heat check` reads; not yet recorded over adb on this phone), beside `f7 bench`, which logs only the current clocks | phone, adb, cool start, game running | The same steps by headroom as Banana Native's (D5.58) [inferred], so the top clocks only while the skin stays under headroom 0.73; on a tablet a launcher was held at 62% within 14 s (D7.12) [other]; whether the policy keys on the app, its category or its load is unread | C7.7, L7.15, C7.3: whether GTA V's main thread gets the top clocks at all; a held ceiling makes the 43 fps stop rule harder to pass |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M7.1 | Reading the panel's rate with a game in front | [FPS 05](../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 2 | The three adb reads (the modes, Android's game default, the refresh period of the game's layer) and the table of which caps pace evenly at 120 and at 60 Hz |

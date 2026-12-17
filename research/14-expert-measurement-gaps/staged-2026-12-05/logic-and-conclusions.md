# Logic and conclusions: expert pass on the measurement gaps (5 Dec)

Staged on 5 Dec; folded into the chain on 8 Dec (see the README's table "Folded into the chain"). Where these lines disagree with the [research report](../README.md), these win: they were computed from the phone's windows, the report from summaries.

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XL1 | GPU time against clock at the porch, α in time ∝ clock^−α, with each run's clock taken as the harmonic mean of its windows: α = 0.86, 95 % 0.83–0.98 (stationary bootstrap of both runs). Per draw (run E had 5 % fewer): 0.76 (0.73–0.88) [inferred] | XD1, XD2, XD3 | link 11; corrects RL5 |
| XL2 | The same in Link's house: α = 0.81, 95 % 0.72–1.06; per draw 0.72 (0.64–0.95). Both scenes agree on α a little under 1 [inferred] | XD5, XD12 | link 11; adds to L11.3 |
| XL3 | At α = 1, run A's porch predicts 45.1 ms at 1,200 MHz (95 % 44.3–48.0); run E measured 48.6, just outside. So GPU time follows the clock, but more slowly than 1/f: RL5's "confirms" is too strong, and "follows the clock, α about 0.85" replaces it. The GPU step also moves the DDR vote, so α mixes core and memory clock [inferred] | XL1, XD2 | link 11; newer than RL5; adds to L11.3, C11.6 |
| XL4 | 12 fps is 60 Hz over 5 refreshes (83.3 ms). Both porch runs sit on that multiple, so their frame rates cannot show the 36 % fall in GPU time. A frame rate is rounded to whole refreshes, and the panel itself changed rate within a run: report frame-time parts first, and the share of frames at each refresh count, never fps averaged over panel changes [inferred] | XD4, XD6, XD7 | link 7; adds to D7.33, L7.2 |
| XL5 | In run A the porch was GPU-bound (76 ms of GPU against an encoder at 58 ms); in run E, with the GPU at 48.6 ms, the encoder at about 59–61 ms became the slowest stage. Both exceed the 50 ms a 20 cap allows, so 20 fps needs both under 50 ms [inferred] | XD1, XD2, XD8, XD9 | link 7; newer than RL5 and RC3 |
| XL6 | The encoder's on-core time did not shrink with more CPU clock: 58 ms in run A at caps near 2.0 GHz, 61 ms in run E with the performance cluster at 2,745 MHz. A thread bound by clock alone would have fallen to about 42 ms (58.1 × 1,996.8 / 2,745.6). So it waits on memory, the driver or page faults, or it ran on other cores; raising its clock is not shown to help [inferred] | XD9, XD10, XD11 | link 5; overrules the research report's XL6 and XC2 |
| XL7 | The recording thread behaves the same: 40.8 → 42.9 ms while the caps rose about 1.8×. At the porch the CPU work is not limited by the caps, so Samsung's 2.0 GHz ceiling (C5.13) is not what holds the porch to 12 fps [inferred] | XD11 | link 5; adds to C5.13, L5.25 |
| XL8 | A two-point fit from the house (27.0 ms at 900 MHz, scaled to 1,200 at α 0.86: about 21.1 ms for 1,022 draws) and the porch (48.6 ms for 3,084 draws) gives GPU time ≈ 7.5 ms + 0.0133 ms a draw at 1,200 MHz. RO1's 25–30 ms needs about 1,300–1,700 draws, a cut of 45–58 %. The scenes differ in pixels, so this is a lead to test, not a forecast [inferred] | XD2, XD5, XL1 | link 11; adds to RO1 |
| XL9 | Run E's 51 → 24 % in 34 min from a pack of about 17.1 Wh (4,400 mAh at a nominal 3.88 V, an assumption) is about 8.2 W, 95 % about 6.8–9.5 W with the 4 % steps and ±10 % on the pack's energy (uniform distributions, Type B). Run A gives no watts. Battery percent bounds power only loosely; the charge counter or current × voltage at 1 s is needed [inferred] | XD13, XD14 | link 5; corrects RD36 |
| XL10 | The windows' lag-1 autocorrelation of GPU time, 0.84–0.95, means 127–191 windows carry the information of about 4–17 independent ones (n(1−ρ)/(1+ρ)). Any interval that treats windows as independent is about three to five times too narrow; use the block bootstrap of derive.py [inferred] | XD12 | link 9; adds to D7.36 |
| XL11 | Late frames come in runs, so the minute, not the frame, is the unit: at 0.5 % late over 21 minutes at 30 fps (37,800 frames), the 95 % interval is about 0.43–0.57 % if frames are independent and 0.34–0.66 % if late frames come 5 at a time. One run cannot place a result on either side of a 0.5 % threshold [inferred] | arithmetic | link 7; adds to D7.14, D7.15 |
| XL12 | An exact sign-flip test on n pairs cannot go below p = 2/2ⁿ: 0.125 at 4 pairs, 0.031 at 6; 4 against 4 unpaired cannot go below 0.029. At a session-to-session spread of 1.5 fps (assumed, unmeasured), finding a 2 fps change needs about 9 pairs and a 3 fps change about 4 [inferred] | arithmetic | link 9; corrects Report 13's "four per arm or six pairs" from a sufficient size to a minimum |
| XL13 | "No difference" (RO4, the GPU clock floor) needs an equivalence test with its margin set first; at ±1.5 fps and the spread above, about 17 pairs. With fewer, report "inconclusive", not "no effect" [inferred] | XL12 | link 9; adds to RO4 |
| XL14 | The cooler's house gain inside these two sessions is 7.0 fps (95 % 5.3–8.1). It is a difference between two sessions, not yet the cooler's effect: one session each, a cooler start (0.60 against 0.70), the AC and the slipping cooler (RD30) [inferred] | XD5 | link 5; adds to RL4, D5.51 |
| XL15 | One Fold 7 review unit's stress result moved from 52 % to 22 % with warmer air, and units of one model differ by up to 10 %: a comparison without logged room temperature, or across phones, cannot be read [inferred] | XD27, XD29 | link 5; adds to D5.8 |
| XL16 | The phone's prime-cluster caps 3,840, 4,281 and 4,473 MHz are not in the CQ8725S table, which stops at 4,089.6: the Galaxy part has its own top steps. RD8's 3,840 stands; tables from another SM8750 device cannot list this phone's top rows [inferred] | XD15, XD16 | link 10; adds to D10.51 |
| XL17 | No per-core watt figure for the Snapdragon 8 Elite's Oryon cores survives checking. The patch's ratio, (588 / 238) / (1,894 / 1,792) = 2.34× the energy per unit of work on a prime core, rests on values identical to the SM8650's Cortex-X4 and A720 entries, unexplained and unmerged, so it says nothing about Oryon. The forum points name no clock or phone and mix two chips. Report 13's per-core watts and the research report's 2.3× stay unproven: only a measurement on this phone (Wattson, XO4) can give them [inferred] | XD17, XD18, XD31 | link 5; overrules the research report's XL7 and its prime-core heat cost |
| XL18 | Bypass charging removes the battery's charge heat but keeps the conversion losses, and the floor test voids a charging sample: a bypass run is a separate arm, never pooled with unplugged runs [inferred] | XD25 | link 5; adds to D7.14 |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| XC1 | XL1, XL2, XL3 | GPU time follows the clock with α about 0.85 (porch 0.83–0.98), not exactly 1/f | Holds; RL5 to be reworded |
| XC2 | XL5, XL6, XL7 | The cooled porch is held by the encoder (about 60 ms on a core a frame), and more CPU clock did not shorten it. The next lever is less encoder work a frame (fewer draws, or a change in the encoder), not more cooling or more clock | Provisional; XO1, XO2 test it. Refines RC3 |
| XC3 | XL4 | Report frame-time parts and the refresh count of each frame; fps alone hides changes | Holds |
| XC4 | XL9 | Battery percent gives about 8 W (6.8–9.5) at best; measure with the charge counter | Holds |
| XC5 | XL10, XL11, XL12, XL13 | Every interval uses a block bootstrap or minute clusters; sample sizes come from a measured spread, with 6 pairs the least that can show anything | Holds |
| XC6 | XL14, XL15 | The cooler's house gain is real between those two sessions, but not yet the cooler's effect | Open: XO7 |

## What this changes, when folded in

| Chain or staged line | Change | From |
|---|---|---|
| Staged RL5 | "confirms" becomes "follows the clock, α 0.86 (0.83–0.98); 1/f predicts 45.1 ms (44.3–48.0) against 48.6 measured" | XL1, XL3 |
| Staged RC3 | Keep "less work a frame, not more cooling", and name the encoder: at status 0 it, not the GPU, is the slowest stage | XL5, XL6 |
| L11.3 | Scaling by clock holds with α about 0.85, not 1 | XL3 |
| Staged RD36 | Add the interval 6.8–9.5 W and the 4 % steps | XL9 |
| Staged RO1 | Expect about 1,300–1,700 draws for 25–30 ms of GPU, and no gain in fps until the encoder is also under 50 ms | XL8, XL5 |
| Staged RO4 | Needs an equivalence margin set first, else "inconclusive" | XL13 |
| D7.33, L7.2 | Frame rates sit on whole refreshes; break-even figures should name the refresh count | XL4 |
| D7.14 | A bypass-charging run is its own arm | XL18 |
| D10.51 | The Galaxy part's prime steps above 4,089.6 MHz are its own | XL16 |
| C5.13 | At the porch the 2.0 GHz ceiling is not what limits the frame | XL7 |
| Report 13, sample sizes and per-core watts | Minimums, not sufficient; watts only as a ratio bound [lead] | XL12, XL17 |

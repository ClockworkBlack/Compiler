# Logic and conclusions: expert pass on the measurement gaps (5 Dec)

Staged, not in the chain. Where these lines disagree with the [research report](../../research/14-expert-measurement-gaps/README.md), these win: they were computed from the phone's windows, the report from summaries.

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XL4 | 12 fps is 60 Hz over 5 refreshes (83.3 ms). Both porch runs sit on that multiple, so their frame rates cannot show the 36 % fall in GPU time. A frame rate is rounded to whole refreshes, and the panel itself changed rate within a run: report frame-time parts first, and the share of frames at each refresh count, never fps averaged over panel changes [inferred] | XD4, XD6, XD7 | link 7; adds to D7.33, L7.2 |
| XL5 | In run A the porch was GPU-bound (76 ms of GPU against an encoder at 58 ms); in run E, with the GPU at 48.6 ms, the encoder at about 59–61 ms became the slowest stage. Both exceed the 50 ms a 20 cap allows, so 20 fps needs both under 50 ms [inferred] | XD1, XD2, XD8, XD9 | link 7; newer than RL5 and RC3 |
| XL6 | The encoder's on-core time did not shrink with more CPU clock: 58 ms in run A at caps near 2.0 GHz, 61 ms in run E with the performance cluster at 2,745 MHz. A thread bound by clock alone would have fallen to about 42 ms (58.1 × 1,996.8 / 2,745.6). So it waits on memory, the driver or page faults, or it ran on other cores; raising its clock is not shown to help [inferred] | XD9, XD10, XD11 | link 5; overrules the research report's XL6 and XC2 |
| XL7 | The recording thread behaves the same: 40.8 → 42.9 ms while the caps rose about 1.8×. At the porch the CPU work is not limited by the caps, so Samsung's 2.0 GHz ceiling (C5.13) is not what holds the porch to 12 fps [inferred] | XD11 | link 5; adds to C5.13, L5.25 |
| XL8 | A two-point fit from the house (27.0 ms at 900 MHz, scaled to 1,200 at α 0.86: about 21.1 ms for 1,022 draws) and the porch (48.6 ms for 3,084 draws) gives GPU time ≈ 7.5 ms + 0.0133 ms a draw at 1,200 MHz. RO1's 25–30 ms needs about 1,300–1,700 draws, a cut of 45–58 %. The scenes differ in pixels, so this is a lead to test, not a forecast [inferred] | XD2, XD5, XL1 | link 11; adds to RO1 |
| XL17 | No per-core watt figure for the Snapdragon 8 Elite's Oryon cores survives checking. The patch's ratio, (588 / 238) / (1,894 / 1,792) = 2.34× the energy per unit of work on a prime core, rests on values identical to the SM8650's Cortex-X4 and A720 entries, unexplained and unmerged, so it says nothing about Oryon. The forum points name no clock or phone and mix two chips. Report 13's per-core watts and the research report's 2.3× stay unproven: only a measurement on this phone (Wattson, XO4) can give them [inferred] | XD17, XD18, XD31 | link 5; overrules the research report's XL7 and its prime-core heat cost |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| XC2 | XL5, XL6, XL7 | The cooled porch is held by the encoder (about 60 ms on a core a frame), and more CPU clock did not shorten it. The next lever is less encoder work a frame (fewer draws, or a change in the encoder), not more cooling or more clock | Provisional; XO1, XO2 test it. Refines RC3 |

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

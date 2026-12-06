# research/fps, link 7: counting, memory, the floor's definition and order, and the earlier ledgers

> **Slice:** `research-fps-link7-02` · **Prefix:** `XX` · **Sections:** 13 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 3 of 6)

> **Folded into the chain on 6 Dec 2026:** XXD1 is chain D3.27, XXD2 is D7.62, XXD3 is D7.63, XXD4 is D5.193, XXD5 is D7.64; XXL1 is L7.38 (with D5.213, the figures from RD24 and RD37), XXL4 is L7.39. XXD6 and XXL5 are held by D5.72, D5.74, D18.42, L7.36 and O9.40; XXL2 by D5.30, L20.37, D5.195, D5.76, D5.82; XXL3 by L5.65 and L5.80 (M23.5). Sections that staged nothing new are cited from M23.2 and M23.3.

The most important finding: report 12's pass test, which FPS 07 makes half of every Ocarina floor verdict, cannot be passed as written in a 30-minute session on this phone. Its GPU rule (a cap of 1,020 MHz or more in play) fails from headroom about 0.76, inside thermal status 0, and its memory rule (MemAvailable above about 2 GiB) failed in both runs of 3–4 December, including the cooler run that held Link's house at 29–30 fps. Second: the staged run A used Draw distance Auto, not the proof plan's run A settings (Draw distance 150, Fog Light), so its village figures say nothing about Medium. The two prior-research ledgers still mark as "current" the cap list 60/30/20/15 and the 20 fps step at a 30 cap, both overturned by D7.33.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Counting frames honestly | [fps/05-frame-pacing-frame-generation-upscaling](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 7 | nothing new: the counters, the 127-frame ring, the run file, the crowd medians and the VSync Half double count are held | D7.10, D7.13, D7.8, D16.26, D7.14 (and XVD10, XVD11 in this queue) |
| What changes against the earlier reports | [fps/05-frame-pacing-frame-generation-upscaling](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), "What changes against the earlier reports" | XXD1 | D7.8, D7.17, D7.19, D7.28, D3.13, D3.8, D7.33, D16.32 |
| 3.1 The measured kills | [fps/06-memory-and-platform-stability](../../research/fps/06-memory-and-platform-stability.md), section 3.1 | XXD2, XXL1 | D7.11, D5.12, L7.8 |
| 3.3 Merged but unreleased | [fps/06-memory-and-platform-stability](../../research/fps/06-memory-and-platform-stability.md), section 3.3 | XXD3 | D7.11, D7.23 |
| Bottom line | [fps/07-proving-a-30-fps-floor](../../research/fps/07-proving-a-30-fps-floor.md), "Bottom line" | XXL2 | C7.6, C7.8, D7.14, D7.15, D7.37, D5.30, D7.4, D7.11 |
| 1. The definition | [fps/07-proving-a-30-fps-floor](../../research/fps/07-proving-a-30-fps-floor.md), section 1 | XXD4, XXL2 | D7.15, D7.16, D7.14, D7.33, D5.30, D7.4 |
| 6. The order of experiments | [fps/07-proving-a-30-fps-floor](../../research/fps/07-proving-a-30-fps-floor.md), section 6 | XXD6, XXL3, XXL5 | D7.5, D7.12, D5.8, D7.6, D7.3, D5.51, D7.2, D7.7, D5.53, D18.23, O9.2, O9.8 |
| What changes against the earlier reports | [fps/07-proving-a-30-fps-floor](../../research/fps/07-proving-a-30-fps-floor.md), "What changes against the earlier reports" | nothing new: each row's current reading is held | D7.9, C7.3, D7.8, D7.12, D7.33, D18.23, S7.1, D5.1, D16.26, D7.28 |
| Summary | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Summary" | XXD5 | D7.33, D7.34, D7.16, D18.23, D7.17, C7.3, D7.8, D14.28, D7.28 |
| F. Refresh rate and frame pacing | [fps/notes/prior-device](../../research/fps/notes/prior-device.md), "F. Refresh rate and frame pacing" | nothing new: an earlier ledger; its live rows are held, two stale ones are under Corrections | D7.17, D16.32, D7.32, D14.28, D7.33, D18.27, L10.14 |
| Summary: the earlier position on holding 30 fps | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), "Summary: the earlier position on holding 30 fps" | XXL4 | D3.8, D3.13, D3.14, D7.20, D7.23, D5.1, D7.33, C5.4 |
| 5. Frame caps and game speed | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 5 | XXL4 | D3.14, D3.23, D7.33, D6.23, L3.26 |
| Inconsistencies between reports | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), "Inconsistencies between reports" | nothing new: the reports of 30 November are reconciled or replaced in the chain (the frame step, the cap list, the driver name, Android 16, the run protocol, the pass rule, the map fix); the Adreno 840 GPU-time against fps mismatch (items 3–5) stays unreconciled | D7.33, D18.27, D3.8, D5.1, C7.8, D7.14, D7.23, D16.5 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XXD4 | `f7 heat log` (kit/f7kit/heatlog.py) judges heat with `HEADROOM_PASS = 0.90` (commented "where the moderate step begins on a Galaxy S25 Ultra's thresholds", line 39) and `CAP_FREE = 0.85` (a GPU cap under 85 % of 1,200, so under 1,020 MHz, counts as cut, lines 40 and 550–551). Its comment on the CPU pair (lines 49–51) already records that the pair is "not a fixed ceiling": on 3 Dec the caps rose to 3,532 / 4,473 at headroom 0.75 and under. | [doc] | repo | [fps/07-proving-a-30-fps-floor](../../research/fps/07-proving-a-30-fps-floor.md), section 1 | link 5: the kit is newer than C5.13 here; the 0.90 line now matches the Fold 7's own table (RD1, staged) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XXL2 | Report 12's pass test cannot be passed as written in a 30-minute Ocarina session on this phone: its GPU rule (1,020 MHz or more in play) fails from headroom about 0.76 at thermal status 0 (900–967 MHz, RD9), and its memory rule (MemAvailable above about 2 GiB) failed in both runs (RD24, RD37). Run E's Link's house failed both while holding 29–30 fps at status 0 (RD31). Since FPS 07 makes this test half of every Ocarina verdict, a floor can never be proven until the GPU and memory rules are re-set from this phone's runs, or read as warnings beside the late-frame test. | XXD4, D5.30, D7.15, C7.8 | link 5: contradicts D5.30's GPU and memory marks as pass rules (the chain line is older); link 7: C7.8 |
| XXL3 | FPS 07's experiment 2 ("does One UI hold the app's clocks down at any temperature?") is answered for Banana Native: at thermal status 0 and headroom 0.73 or less the app got the top clocks, 3,532 / 4,473 MHz and 1,200 MHz (RD8, RD32), so cold rates are the hardware's and the heat rows apply. Experiment 6 (a cooler) has a first answer: Link's house from 21.9 fps at status 3 to 29–30 at status 0, the village view unmoved at about 12 (RD21, RD31, RD32), single runs with confounds (RD30). GameNative's side (O7.1) is still open. | XXD4, D7.12, L7.22, C5.13 | link 7: L7.22; link 5: contradicts C5.13 (as XUL2 in this queue) |
| XXL5 | The village figures of 3–4 Dec are for Draw distance Auto. Draw distance 150 is Medium, which FPS 03 finds works in Hyrule Field but barely changes the market, so whether 150 brings the village to 20 at the top clocks is unmeasured; the staged run C (RO1: Draw distance Short, Fog at the cut Light, Shadow range Medium) is the next read, and a run A at the plan's own settings is not needed for that question. | XXD6, D6.8, L7.16 | link 5: O9.2 (answered for Auto only); link 7: L7.16 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Report 12's pass test (chain D5.30; `research/12-fold7-heat-fix/08-proof-plan.md`, section 3), as used by FPS 07 section 1: its GPU mark (1,020 MHz or more in play) and memory mark (MemAvailable above about 2 GiB) were failed by every 30-minute run on this phone, including run E at thermal status 0 with Link's house at 29–30 fps (staged RD9, RD24, RD31, RD37). Staged as XXL2.
- The staged run A (`chain-inbox/2026-12-04-fold7-runs`) is not the proof plan's run A: the plan (08-proof-plan line 60, corrected 3 Dec) sets Draw distance 150 and Fog at the cut Light; the run used Draw distance Auto. The staged data file names the settings in its run A heading; the plan was not followed on that point. Staged as XXD6, XXL5.
- `research/fps/notes/prior-device.md`, rows prior-device-74 (caps 60 / 30 / 20 / 15, 40 and 45 refused) and prior-device-76 (a miss at the 30 cap shows as 20), and `research/fps/notes/prior-ocarina.md`, row prior-ocarina-60 (the same cap list), are still marked "current" without a correction note; chain D7.33 and FPS 03 section 2 give the list as 60 / 45 / 40 / 30 / 20 (45 and 40 run at 30) and no step to 20 at a 30 cap. prior-ocarina-66 ("no automatic cap ladder for this game") is superseded by build 4's opt-in Automatic settings (D6.23). prior-ocarina-69 ("clocks fall within about 10–15 minutes") is overturned on this phone: status 3 within about 3 minutes of play from headroom 0.70 (RD19). Not staged as lines (ledger housekeeping).

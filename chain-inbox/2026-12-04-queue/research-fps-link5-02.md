# research/fps, link 5: telling heat from policy, posture, and the tools and open questions of a floor run

> **Slice:** `research-fps-link5-02` · **Prefix:** `XV` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 5 of 15)

> **Folded into the chain on 6 Dec 2026:** XVD1 is chain D7.67; XVD2 is D5.233; XVD3 is D5.234; XVD4 is D5.235; XVD5 is D5.236; XVD6 is D5.237; XVD7 is D5.238; XVD8 is D5.239; XVD9 is D5.240; XVD10 is D7.68; XVD11 is D7.69; XVD12 is D5.241; XVD13 is D7.70; XVD14 is D7.71; XVD15 is D5.242 (its session is the stored log of 1 Dec, `2026-12-01-233021-fold7-oot-banana-f7.log`, lines 1124–1487). XVD1's "never the ceilings" no longer holds: since 5 Dec `f7 bench` also samples the ceilings (D7.67). XVD9's longest record is now runs A and E, about 30 minutes of play each. XVL1 is L20.7, L11.34, D20.39, C20.6; XVL2 and XVL3 are held by D5.251, D11.107, C5.30 and L5.80 and cited from M24.2. The kit line numbers in XVD1 and XVD12 had moved (bench.py 65–66, heatlog.py 64 and 72); XVD5 and XVD6 are [other], not [F7], as they are reviewers' units. The sections "What changes against the earlier reports", the open-question sections and "The short answer" staged nothing new and are cited from M24.2.

These sections mostly restate link 5's hot sessions, start check and run plan; what they add is the method of a run (which counters see what, the benchmark's own files, the ceiling log for GameNative) and the reviewers' posture data. The main finding is that the phone's runs of 3–4 December (staged in `chain-inbox/2026-12-04-fold7-runs`) already answer several of these sections' open questions: the heat table (RD1), what adb can read on this firmware (RD4, RD6), the cool-down time from status 3 (RD26), and the first cool start (RD18–RD22). One measured fact also bounds Ocarina's village by GPU work alone: about 56–58 million GPU cycles a frame whether hot or with every cap at its top, against 40 million for 30 fps at 1,200 MHz.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.2 Telling policy from heat on the owner's phone | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 3.2 | XVD1, XVD2, XVD3 | D5.54, D7.12, D11.12, D5.39, O7.1, L7.22 |
| 7. Passive measures and posture | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 7 | XVD4, XVD5, XVD6 | D5.2, D5.7, D5.32, D7.20, D5.8, D7.21, D5.44, D5.34, S5.2 |
| What changes against the earlier reports | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), "What changes against the earlier reports" | nothing new: each row's current reading is held (Android 16, the 52 % median, the first-minutes throttling, SSRM's 14 s clamp, the refresh grid, the Performance SDK, bypass charging) | D5.1, D5.8, D5.6, D7.12, D5.47, D7.17, D17.45, D5.53, L5.8 |
| Open questions and what would settle them | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), "Open questions and what would settle them" | XVD7, XVL2 | O9.1, O9.2, O9.8, O7.1, O11.4, D5.53 |
| 3.1 The owner's Fold 7, 1 December 2026: every session started hot [F7] | [fps/03-ocarina-of-time-in-banana-native](../../research/fps/03-ocarina-of-time-in-banana-native.md), section 3.1 | XVD8, XVL1 | D5.2, D5.3, D5.4, D5.5, D5.6, D5.12, D5.21, D5.32, D5.55 |
| 3.4 Thermal records, and how short they are | [fps/03-ocarina-of-time-in-banana-native](../../research/fps/03-ocarina-of-time-in-banana-native.md), section 3.4 | XVD9 | D5.33, D7.4, L5.16 |
| Open questions and what would settle them | [fps/03-ocarina-of-time-in-banana-native](../../research/fps/03-ocarina-of-time-in-banana-native.md), "Open questions and what would settle them" | XVL2 | O9.2, O9.3, C5.13, L7.16, D7.11 |
| 2. Tools without root | [fps/07-proving-a-30-fps-floor](../../research/fps/07-proving-a-30-fps-floor.md), section 2 | XVD10, XVD11, XVD12, XVD13 | D7.10, D7.14, D7.35, D16.26, D10.32, D10.33, D10.34, D7.5 |
| 5. The run protocol | [fps/07-proving-a-30-fps-floor](../../research/fps/07-proving-a-30-fps-floor.md), section 5 | XVD14, XVD15 | C5.7, D5.23, L7.19, C7.8, D7.14, D7.36, D5.52, D7.25, L7.7 |
| Open questions and what would settle them | [fps/07-proving-a-30-fps-floor](../../research/fps/07-proving-a-30-fps-floor.md), "Open questions and what would settle them" | XVL2 | O7.1, O9.1, O9.6, O9.8, D7.26 |
| The short answer | [fps/README](../../research/fps/README.md), "The short answer" | XVL3 | D5.2, D5.3, D5.8, D5.9, L7.2, C7.3, C7.1, D7.2, D7.3, D7.4, D5.4, D7.12, D5.12, D7.11, D7.10, C8.3 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XVL1 | Ocarina's village view is bound by GPU work, not by heat alone: about 56 million cycles a frame hot (76.0 ms at a 734 MHz cap, RD22) and about 58 million with every cap at its top at status 0 (48.5 ms at 1,200 MHz, RD32), against 40 million for 30 fps and 60 million for 20 fps at 1,200 MHz. So a cooler cannot bring that view to 30, and 20 needs the full clock; the distance settings (D7.3) are the lever there. | XVD8, D5.21, D7.3, L7.16 | link 7: C7.1 (20 before open areas); link 5: C5.4 |
| XVL2 | Of these sections' open questions, the phone's own runs of 3–4 Dec answer four: the thresholds (RD1), what adb may read (RD4: no `gpuclk`; RD6: `dumpsys battery` but no `current_now`), the cool-down from status 3 to READY (3.0 min open, screen off, RD26) and how soon a cool start heats (status 3 about 3 minutes after the save loaded, RD19). Still open: the refresh mode under each app hot and cold, GameNative's ceilings (O7.1), and minutes 20–30 at a cap on the bare phone outdoors. | XVD2, XVD7, O9.1, O9.8, O7.1 | link 5: O9.1, O9.8 (both answered in part; the staged runs are newer) |
| XVL3 | FPS README's "Ocarina only from hot starts" no longer holds: run A started at headroom 0.70 and still reached status 3 within about 3 minutes, Link's house at 21.9 fps median under a 30 cap (RD18–RD21); with a clip-on cooler the same room held 29–30 fps at status 0 (RD31). A light scene at 30 on the bare phone is therefore not "likely" as C5.4 says; it needs moving air or a cooler. | XVD9, C5.4, C7.1, L5.16 | link 5: contradicts C5.4's "30 in light scenes (likely)" (the chain line is older) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- FPS README, "The short answer" item 4, and chain C5.4: 30 fps in light scenes is called likely from a cool start on the bare phone. Run A of 3–4 December started at headroom 0.70 and held Link's house at 21.9 fps median at status 3 under a 30 cap; only run E, with a cooler, held 29–30 (`chain-inbox/2026-12-04-fold7-runs/data.md`, RD19–RD21, RD31). Staged as XVL3.

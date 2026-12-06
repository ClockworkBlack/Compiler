# research/adreno-830, link 5: the power note's corrections to the heat reports

> **Slice:** `research-adreno-830-link5` · **Prefix:** `XM` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 3 data lines

> **Folded into the chain on 6 Dec 2026:** XMD1 is chain D24.66 (labelled [other]: it is a reviewer's unit, not the owner's; the review page was not re-opened); XMD2 is D24.67; XMD3 is D24.68. XML1 is L24.12. The section's two overtaken statements (the perf-mode tag from 1,050 MHz, the untested adb side) are held by D11.8 and D11.12.

The Fold 7's 5,575 at Notebookcheck is Wild Life Extreme **Unlimited** (offscreen), not an on-screen run; on screen the review unit scored 6,126 against a 6,722 average for "for Galaxy" phones, 10 % behind rather than 19 %. The section's other rows are held in link 11 (the memory votes per step, `max_gpuclk`'s two caps, the 1-second busy window), but two of its statements are themselves overtaken: its "perf-mode tag from 1,050 MHz" is wrong by the chain's own reading (D11.8: the bit is set from DDR 2,736 MHz, so from 734 MHz up), and its "the adb side is still untested" is wrong by the phone's doctor runs (D11.12, RD4).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Contradictions with the repository | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Contradictions with the repository" | XMD1, XMD2, XMD3 | D11.6, D11.8, D11.10, D11.11, D10.34, D10.33, D11.12 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XMD1 | Notebookcheck's Galaxy Z Fold 7 review unit (review of 21 Aug 2025, not this phone): 5,575 points is its 3DMark Wild Life Extreme **Unlimited** (offscreen) score, range 5,575–6,955 over n = 5 "for Galaxy" phones with an average of 6,651 (+19 %); its on-screen Wild Life Extreme score is 6,126 against an average of 6,722 (+10 %). | [F7-other] (Notebookcheck's review unit) | report | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Contradictions with the repository" | link 11 (and 5); beside D11.40 (the same unit's stability); corrects report 12's evidence W1, line 156 ("on-screen … 5575") |
| XMD2 | The Galaxy S25+ kernel source (same chip) has no `/sys/kernel/gpu/gpu_governor` or `gpu_available_governor` node, so the GPU governor cannot be read or switched through Samsung's `/sys/kernel/gpu` folder on this chip. | [doc] | report | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Contradictions with the repository" | link 11; beside D11.9 (msm-adreno-tz decides in TrustZone) |
| XMD3 | Android GPU Inspector also needs a validated device: the Snapdragon 8 Elite is not on its list, and Samsung Qualcomm phones failed without root in 2022 (AGI issue 1113); FrameTimeline still does not support SurfaceViews (3 Dec 2026). | [doc] | report | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Contradictions with the repository" | link 10; adds to D10.34 and D10.33: AGI is no route on the Fold 7 even with a debuggable app |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XML1 | Against the "for Galaxy" field the Fold 7's peak GPU score is about 10 % behind on screen and 19 % offscreen, while its sustained loss (D11.40) is far larger, so its gap is mostly cooling, not silicon; a cooler is the larger lever than any setting. | XMD1, D11.40 | link 5 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/adreno-830/notes/performance-power-observability.md`, "Contradictions with the repository", row W5-12: says the memory bus is pinned at its top step "with a perf-mode tag, from 1,050 MHz". The chain's own source read (D11.8, Galaxy S25+ kernel source) and the note's fact-check (statement 25) say the memory performance-mode bit is set from DDR 2,736 MHz, so on every step from 734 MHz up; from 1,050 MHz only the DDR vote is fixed at its top (4,761 MHz). Held by D11.8; staged in slice `research-adreno-830-link10` as XND1's correction.
- The same section, last row: "The adb side is still untested". `f7 doctor` read it on 2 Dec (D11.12) and 3 Dec (RD4: `gpuclk` Permission denied, `thermal_pwrlevel` and `max_pwrlevel` readable). Staged in slice `research-13-measurement-gaps-link7` as XHD1.

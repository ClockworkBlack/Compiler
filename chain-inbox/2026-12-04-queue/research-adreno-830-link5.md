# research/adreno-830, link 5: the power note's corrections to the heat reports

> **Slice:** `research-adreno-830-link5` · **Prefix:** `XM` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 0 of 3)

> **Folded into the chain on 6 Dec 2026:** XMD1 is chain D11.92 (labelled [other]: it is a reviewer's unit, not the owner's; the review page was not re-opened); XMD2 is D11.93; XMD3 is D10.143. XML1 is L5.77. The section's two overtaken statements (the perf-mode tag from 1,050 MHz, the untested adb side) are held by D11.8 and D11.12.

The Fold 7's 5,575 at Notebookcheck is Wild Life Extreme **Unlimited** (offscreen), not an on-screen run; on screen the review unit scored 6,126 against a 6,722 average for "for Galaxy" phones, 10 % behind rather than 19 %. The section's other rows are held in link 11 (the memory votes per step, `max_gpuclk`'s two caps, the 1-second busy window), but two of its statements are themselves overtaken: its "perf-mode tag from 1,050 MHz" is wrong by the chain's own reading (D11.8: the bit is set from DDR 2,736 MHz, so from 734 MHz up), and its "the adb side is still untested" is wrong by the phone's doctor runs (D11.12, RD4).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Contradictions with the repository | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Contradictions with the repository" | XMD1, XMD2, XMD3 | D11.6, D11.8, D11.10, D11.11, D10.34, D10.33, D11.12 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/adreno-830/notes/performance-power-observability.md`, "Contradictions with the repository", row W5-12: says the memory bus is pinned at its top step "with a perf-mode tag, from 1,050 MHz". The chain's own source read (D11.8, Galaxy S25+ kernel source) and the note's fact-check (statement 25) say the memory performance-mode bit is set from DDR 2,736 MHz, so on every step from 734 MHz up; from 1,050 MHz only the DDR vote is fixed at its top (4,761 MHz). Held by D11.8; staged in slice `research-adreno-830-link10` as XND1's correction.
- The same section, last row: "The adb side is still untested". `f7 doctor` read it on 2 Dec (D11.12) and 3 Dec (RD4: `gpuclk` Permission denied, `thermal_pwrlevel` and `max_pwrlevel` readable). Staged in slice `research-13-measurement-gaps-link7` as XHD1.

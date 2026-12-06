# research/adreno-830, link 10: the Fold 7 GPU bin's voltage corners and boot level

> **Slice:** `research-adreno-830-link10` · **Prefix:** `XN` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 1)
>
> **Folded into the chain on 5 Dec 2026:** XND1 is chain D11.91 (re-read in the GoRhanHee mirror's dtsi on 5 Dec: all 15 corners and the ACD levels agree), XNL1 is L11.38 and XNL2 is L5.67 (its pointer to XGD2 is replaced by L5.54, D5.112, which holds the same range). The report's "perf-mode tag on the top three steps" is wrong and stays corrected by D11.8; nothing folded from it.

Re-read in the Galaxy S25+ device tree (`sun-v2-gpu-pwrlevels.dtsi`, the GoRhanHee mirror's main branch, fetched 4 Dec outside the four pinned trees), the 1,200 MHz bin's table holds: each of its 15 steps has its own voltage corner (TURBO_L4 at 1,200 MHz down to LOW_SVS_D3 at 160 MHz), adaptive clock distribution (ACD) on levels 0–11 only, and level 13 (222 MHz) as the boot level. The memory votes per step are already D11.6; the section's claim that the top three steps carry a "perf-mode tag" is wrong for this GPU (its own fact-check, statement 25, and D11.8): the performance-mode bit comes from the GMU's DDR table on every DDR level of 2,736 MHz or more, so from 734 MHz up.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Clock steps, voltage corners and memory votes (bin 5, the Fold 7's 1,200 MHz part) | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Clock steps, voltage corners and memory votes (bin 5, the Fold 7's 1,200 MHz part)" | XND1 | D11.3, D11.6, D11.8, D11.9, D11.46 |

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

- `research/adreno-830/notes/performance-power-observability.md`, this section, row 0 ("4,761 only (perf-mode tag)") and "Top three steps" ("From 1,050 MHz up the memory bus sits at its maximum and is tagged performance mode"): the note's own fact-check (`verification/performance-power-observability.verify.md`, statement 25) found that KGSL's interconnect perf-mode tag is not used on the Adreno 830 (gen8, hardware scheduling); the GMU's DDR vote table sets the GPU performance-mode bit on every DDR level of 2,736 MHz or more, so by default on every step from 734 MHz up. The correct fact is held by D11.8.

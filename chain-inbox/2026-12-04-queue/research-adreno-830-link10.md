# research/adreno-830, link 10: the Fold 7 GPU bin's voltage corners and boot level

> **Slice:** `research-adreno-830-link10` · **Prefix:** `XN` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines
>
> **Folded into the chain on 5 Dec 2026:** XND1 is chain D22.43 (re-read in the GoRhanHee mirror's dtsi on 5 Dec: all 15 corners and the ACD levels agree), XNL1 is L22.14 and XNL2 is L22.15 (its pointer to XGD2 is replaced by D22.7, which holds the same range). The report's "perf-mode tag on the top three steps" is wrong and stays corrected by D11.8; nothing folded from it.

Re-read in the Galaxy S25+ device tree (`sun-v2-gpu-pwrlevels.dtsi`, the GoRhanHee mirror's main branch, fetched 4 Dec outside the four pinned trees), the 1,200 MHz bin's table holds: each of its 15 steps has its own voltage corner (TURBO_L4 at 1,200 MHz down to LOW_SVS_D3 at 160 MHz), adaptive clock distribution (ACD) on levels 0–11 only, and level 13 (222 MHz) as the boot level. The memory votes per step are already D11.6; the section's claim that the top three steps carry a "perf-mode tag" is wrong for this GPU (its own fact-check, statement 25, and D11.8): the performance-mode bit comes from the GMU's DDR table on every DDR level of 2,736 MHz or more, so from 734 MHz up.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Clock steps, voltage corners and memory votes (bin 5, the Fold 7's 1,200 MHz part) | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Clock steps, voltage corners and memory votes (bin 5, the Fold 7's 1,200 MHz part)" | XND1 | D11.3, D11.6, D11.8, D11.9, D11.46 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XND1 | Galaxy S25+ kernel source (same SM8750; GoRhanHee mirror, main, `vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi`, the bin from line 901 with `qcom,sku-codes` FC_AC and FC_UNKNOWN and `qcom,initial-pwrlevel = <13>`): voltage corners by level, 0 1,200 MHz TURBO_L4, 1 1,100 TURBO_L3, 2 1,050 TURBO_L1, 3 967 NOM_L1, 4 900 NOM, 5 832 SVS_L2, 6 734 SVS_L1, 7 660 SVS_L0, 8 607 SVS, 9 525 LOW_SVS_L1, 10 443 LOW_SVS, 11 389 LOW_SVS_D0, 12 342 LOW_SVS_D1, 13 222 LOW_SVS_D2 (the boot level), 14 160 LOW_SVS_D3; `qcom,acd-level` is set on levels 0–11 and absent on 12–14. Its bus indices match D11.6. | [doc] | src | [research/adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Clock steps, voltage corners and memory votes (bin 5, the Fold 7's 1,200 MHz part)" | link 11 (and 10); adds the corners and ACD to D11.3 and D11.6; the Fold 7's own device tree is unread (D10.51) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XNL1 | From 1,050 MHz up the DDR vote is fixed at its top (D11.8), so 1,050 → 1,200 MHz moves only the voltage corner, TURBO_L1 to TURBO_L4: the last 14 % of clock is bought with voltage alone, the costliest gain in heat per frame; a cap at level 2 (1,050 MHz) loses little speed for a memory-bound frame [inferred]. | XND1, D11.6, D11.8 | link 5 |
| XNL2 | The 222 and 160 MHz steps the fourth 1 Dec session sat on (D5.5) are LOW_SVS_D2 and D3 with a 547 MHz memory vote and no ACD, against 4,761 MHz and ACD at 1,200 MHz, so frame time need not scale with 1/clock between those steps and the top one; that is one more reason the hot log's full-clock projection is only a bound (XGD2 in slice `research-13-measurement-gaps-link5`) [inferred]. | XND1, D11.6, D5.5 | link 5 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/adreno-830/notes/performance-power-observability.md`, this section, row 0 ("4,761 only (perf-mode tag)") and "Top three steps" ("From 1,050 MHz up the memory bus sits at its maximum and is tagged performance mode"): the note's own fact-check (`verification/performance-power-observability.verify.md`, statement 25) found that KGSL's interconnect perf-mode tag is not used on the Adreno 830 (gen8, hardware scheduling); the GMU's DDR vote table sets the GPU performance-mode bit on every DDR level of 2,736 MHz or more, so by default on every step from 734 MHz up. The correct fact is held by D11.8.

# research/adreno-830, link 7: the power note's inferences on the GPU clock governor

> **Slice:** `research-adreno-830-link7` · **Prefix:** `UV` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (marked `src` or `repo`)

Every fact in this section is already in the chain or staged: the 50 ms busy burst and KGSL's clamp to the strictest cap are D11.9, the two heat paths and what `max_gpuclk` shows are D11.10 and D5.19, `mod_percent` is staged as XOD6 and the GMU thermal profile's unknown units as UFD8 and UFO2. The section's one strong claim, that a shader compile or loading stall sends the GPU to 1,200 MHz, is not supported by the code (its own verification, row 20): it is recorded under "Corrections found", not staged.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Inferences | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "DCVS and the power machinery that sets the clock", under Inferences | nothing new: the burst rule is D11.9, the two ceilings D11.10 and D5.19 (a user `max_pwrlevel` cap lowers only the clock now), `mod_percent` staged as XOD6, the GMU profile's units as UFD8 and UFO2 | D11.9, D11.10, D5.19, D11.50 |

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

- The section says a busy stretch over 50 ms (a shader compile, a loading stall, a resume) "sends the GPU to 1,200 MHz with DDR at 4,761 MHz, whatever the game's frame cap". Its verification (performance-power-observability.verify.md, row perf-power-obs-20, Galaxy S25+ kernel source) finds the jump is clamped by KGSL to the user cap and both heat caps, needs one governor run delayed by more than 50 ms of GPU work, and that waking from slumber clears the statistics first; that a compile or a load triggers it is not shown. The chain already states it so (D11.9).

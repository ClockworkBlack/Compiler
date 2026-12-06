# research/13-measurement-gaps, link 7: the bottom line of the measurement-gaps study

> **Slice:** `research-13-measurement-gaps-link7` · **Prefix:** `XH` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 3 data lines

> **Folded into the chain on 6 Dec 2026:** XHD1 is chain D23.13, XHD2 is D23.14, XHD3 is D23.15; XHL1 is L23.18. XHD3's clause on Qualcomm's device tree (XGD13) is not in this source and was left out.

The bottom line's second point is wrong on the record: it says adb's read of the GPU clock was never tried and that the kit's "not readable" line comes from a test fixture, but `f7 doctor` read the driver files on the phone on 2 Dec (D11.12, gpuclk unreadable) and again on 3 Dec (RD4 in the fold7-runs inbox: `gpuclk` Permission denied, `max_pwrlevel` and `thermal_pwrlevel` readable), and the kit prints that line from the real read. Its other points are staged in this study's link 5 and link 11 slices (XG, XJ); new here are the compile thread's share of the budget and the lead on the prime core's speed per clock.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Bottom line | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 1 | XHD1, XHD2, XHD3; points 1, 4–8 are staged in slices `research-13-measurement-gaps-link11` (XJD1–XJD5) and `research-13-measurement-gaps-link5` (XGD1–XGD6, XGD15, XGD16) | D10.32, D10.33, D11.12, C11.5, D5.5 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XHD1 | The kit's line "GPU clock not readable over adb on this firmware: bench GPU columns stay empty" is printed by `f7 doctor` (`kit/f7kit/doctor.py`, line 201) when its own adb read of the KGSL files returns no number or "denied", and `f7 bench` warns "GPU clock is not readable on this firmware (kgsl sysfs denied)" (`bench.py`, line 319) from its live read; neither line comes from a test fixture. | [doc] | repo | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 1 | link 11; backs D11.12 and C11.5 against the section's point 2 |
| XHD2 | While Banana Native's background pipeline-compile thread runs, it adds about 0.45–0.85 W (one thread near the 2 GHz ceiling, on a performance or a prime core), a tenth to a fifth of a 4 W budget; finishing compiles before play is report 12's step D. | [inferred] | report | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 1 | link 5; adds a watt figure to the compile lever (D5.31's run list) |
| XHD3 | The Snapdragon 8 Elite's prime core is a different, wider design than its performance cores and may be up to about 1.4 times as fast per clock; Qualcomm's own device tree rates it only 5.7 % higher (XGD13). | [lead] | report | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 1 | link 10; why moving threads off the prime cores is an A/B, not a saving |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XHL1 | On the owner's firmware adb cannot read `gpuclk` but can read `thermal_pwrlevel` and `max_pwrlevel`, so the cap (as a level index) is readable without root and the clock now is the part still missing for GameNative and Dolphin; Perfetto's `power/gpu_frequency` (D10.32) is the remaining no-root route for it. | XHD1, D11.12, D10.32, C11.5 | link 11 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/13-measurement-gaps/README.md`, section 1, point 2 (and section 5's table): says "whether adb may read them has never been tested" and that the kit's "not readable" line "comes from a test fixture, not from the phone". The phone says otherwise: `f7 doctor` found `gpuclk` unreadable over adb on 2 Dec (chain D11.12) and on 3 Dec read `gpuclk` Permission denied with `max_pwrlevel` 0 and `thermal_pwrlevel` 0 readable (RD4, `chain-inbox/2026-12-04-fold7-runs/data.md`); the kit prints the line from that live read. Staged as XHD1.

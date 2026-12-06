# research/13-measurement-gaps, link 13: the CPU-heat levers in watts

> **Slice:** `research-13-measurement-gaps-link13` · **Prefix:** `JF` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 4 data lines (marked `src` or `repo`)

The CPU-heat note ranks eight no-root levers by estimated CPU watts saved. Four of them are already staged with their figures (finishing compiles XHD2, keeping busy threads off the prime cores XGL4 and YBD6, the encoder spin TAL3, the Sleep(0) throttle's measured effect YBD8); new here are the note's watt estimates for capping from the first minute, for cutting draws outdoors, for the throttle and for TSO. All four are the note's arithmetic on a standard-8 Elite tuner table (XGD12), not measurements; the one surprise is how cheap TSO is at a 30 cap (about 0.1 W), which supports the standing decision to keep it on.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Levers | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Levers" | JFD1–JFD4; ranks 1, 2 and 8 staged as XHD2, XGL4 (with YBD6) and TAL3; rank 4's Samsung report as THD15 | D1.9, D7.7, C7.3, D5.31, L13.20, S13.3 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JFD1 | Estimate: capping from the first minute cuts the frame-bound CPU time to about 60 % of an uncapped 50 fps (30 against 50), about 0.4–0.7 W at the 2.0 GHz clamp on the Fold 7, and more with free clocks, because the governor then also lowers the clock and the energy per cycle falls by up to half (tuner's standard-8 Elite table, XGD12). | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Levers" | link 7 (and 13); a CPU watt figure for C7.3's cap from the first minute |
| JFD2 | Estimate: in Ocarina outdoors, Draw distance Medium or Short also saves CPU, because render-pass calls were 55–62 % of the encoder thread's CPU in the hot 1 Dec log (evidence L4-3; the pass counts staged as TKD9); perhaps 0.2–0.5 W of the scene's 1.0–1.8 W of CPU (JED2). | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Levers" | link 6 (and 5); adds a CPU side to the draw lever behind build 4's Automatic settings |
| JFD3 | Estimate: `WINE_SLEEP0_THROTTLE=100,50` would save about 0.1–0.2 W at the 2 GHz clamp and 0.3 W or more at free clocks, scaling the AYN Odin 3's 64.0 → 42.8 % of a core (staged YBD8, another game) by the tuner's per-core watts; whether GTA V's sleeping worker calls Sleep(0) is unknown (staged YBO1). | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Levers" | link 13; adds a watt figure to S13.3 (untested) |
| JFD4 | Estimate: TSO costs about 0.1 W at a fixed 30 cap on the Fold 7: the AYN Thor's 57.1 fps with TSO off against 52.5 on (about 9 % more CPU time per frame, D1.9) applied to the CPU's 1.0–1.7 W at the clamp (JED4). | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Levers" | link 13 (and 7); supports C7.3's "TSO on" (TSO off crashed on a Xiaomi 17T Pro, D7.7) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| JFL1 | Of the CPU levers, the cap and finishing compiles each save about half a watt or more, keeping threads off the prime cores up to about 0.8 W outdoors, while TSO, the Sleep(0) throttle and the spin switch save a tenth of a watt or less; so a heat A/B slot is worth spending on the affinity mask before any of the small switches, and TSO stays on [inferred; every figure an estimate from one tuner's table]. | JFD1, JFD3, JFD4, D1.9, C7.3 | link 13 (and 5) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

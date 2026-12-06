# research/fps, link 10: day-one reads, charging, memory, process limits and the firmware

> **Slice:** `research-fps-link10` · **Prefix:** `XZ` · **Sections:** 12 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines (as staged: 3 of 27)

> **Folded into the chain on 6 Dec 2026:** XZD1 is chain D10.144, XZD2 D20.81, XZD3 D20.82, XZD4 D5.244, XZD5 D5.245, XZD6 D5.246, XZD7 D5.247, XZD8 D17.55, XZD10 D18.104, XZD11 D7.73, XZD12 D7.74, XZD13 D18.105, XZD14 D18.106, XZD15 D10.145, XZD16 D17.56, XZD17 D17.57 (corrected: the doctor reads the persist flag since 5 Dec, commit d646c78), XZD18 D10.146, XZD19 D18.108, XZD21 D10.147, XZD22 D10.148, XZD23 D10.149, XZD24 D16.63, XZD25 D10.150, XZD26 D11.95, XZD27 D18.107, XZL1 L17.16, XZL2 L7.42 (with D7.72); XZD9 is held by D17.17, D14.71 and D14.14, XZD20 by D3.21, L3.25 and D11.14, XZO1 by O17.12 (all cited from M25.2).

Most of these sections' phone facts are already chain lines (firmware D10.1, D10.4; memory D7.23, D7.11, D10.15; Android 17 D7.29; charging D5.53, D5.35; day-one reads D7.27, D10.35, D7.37). New here: other devices' memory failures beyond the kill on 12 GB (paging, page faults, cache thrash), Samsung's Auto Blocker and background rules, and one finding that bears on a chain line: the kit's `doctor` reads only the global setting for the phantom-process limit, not the `persist.` flag that Developer options › Disable child process restrictions writes, so D17.31's "the switch is off" may be the doctor's misreading.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1.2 Once: read the phone | [fps/01](../../research/fps/01-action-plan.md), section 1.2 | XZD1, XZD2 | D10.1, D10.14, D11.14, D5.16, L5.20, D7.27, D10.35, D7.37, D18.27 |
| 6. Charging | [fps/02](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 6 | XZD3, XZD4, XZD5, XZD6, XZD7 | D5.53, D5.35, L5.18, D7.37 |
| What changes against the earlier reports | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), "What changes against the earlier reports" | XZD8 | D1.9, L7.21, D16.32, D7.7, D13.56, D16.8, D17.28, D7.15, C7.6, D7.13, D15.28 |
| Bottom line | [fps/06](../../research/fps/06-memory-and-platform-stability.md), "Bottom line" | XZD9 | D10.15, D7.11, D7.23, D7.29, D10.1, D17.31, XYD1 (staged) |
| 1. Why memory belongs in a frame-rate study | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 1 | XZD10, XZD11, XZD12, XZD13, XZD14, XZD15 | D7.11, D10.15, D10.16, D10.48 |
| 5. Process and background limits | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 5 | XZD16, XZD17, XZD18, XZD19, XZL1, XZO1 | D13.32, D17.31, D7.23 |
| 6.1 Where the owner's phone stands, and what an update does | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 6.1 | XZD20 | D10.1, D10.4, D11.14, D11.15, D10.40, D3.21, L3.25, C10.1 |
| 6.2 The Android base and the driver after an update to One UI 9 | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 6.2 | XZD21 | D11.14, D7.29 |
| 6.4 Auto Blocker and sideloading rules | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 6.4 | XZD22, XZD23, XZD24 | D16.8 |
| 6.5 What Android 17 would and would not add for performance | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 6.5 | XZD25, XZD26 | D7.29 |
| What changes against the earlier reports | [fps/06](../../research/fps/06-memory-and-platform-stability.md), "What changes against the earlier reports" | XZD27 | D7.23, D7.11, D7.29, L10.5, D10.1 |
| 4. Day-one reads | [fps/07](../../research/fps/07-proving-a-30-fps-floor.md), section 4 | XZD2 (the current unit), XZL2 | D5.38, D10.1, D10.14, D7.27, D10.35, D7.12, D7.37, D17.27, L7.21, D11.14 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XZD9 | FPS 06: GameNative's DXVK memory-budget setting does not reach DXVK. | [doc] | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), "Bottom line" | link 14; fits D14.14 (DXVK never evicts on a phone; `dxvk.maxMemoryBudget` is a debug cap): no memory lever in that field |
| XZD20 | One UI 8.5's stock GPU driver is a 512.800.64 build and One UI 9's the June 2026 one; by Banana Native's source a new driver empties its pipeline cache while the prewarm list stays, so the first sessions after an update compile every listed pipeline again. | [doc]; [inferred] (the update's effect) | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 6.1 | link 10; held in substance by D11.14 and L3.25; staged only for the prewarm-list detail behind C10.1 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/fps/01-action-plan.md`, section 1.2, read 1, and `research/fps/06-memory-and-platform-stability.md`, section 6.1, call the phone "most likely One UI 8.0 [inferred]"; the doctor read it on 2 Dec (One UI 8.0, F966U1UES5AYJ3, D10.1). Confirmation, not a contradiction.
- XZD17: `kit/f7kit/doctor.py` reads only the global setting for the phantom-process limit, so chain D17.31 ("the switch is off") may be wrong (XZL1, XZO1).

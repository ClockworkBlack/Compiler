# expert/dolphin, link 19 (queued under link 12): how Dolphin tells Qualcomm's driver from Turnip on the Fold 7

> **Slice:** `expert-dolphin-link12` · **Prefix:** `QL` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 5 of 7) (src)

How Dolphin classes the Adreno 830's two drivers and what the class changes, re-read at the pinned tree (`44f6a703cbf2`). It belongs to link 19 (and S19.3's driver A/B), touching link 12 for the Turnip side. The chain holds the outcome (D19.13: Turnip is Mesa/freedreno, no Qualcomm rows); new here are the mechanism's edge cases: Dolphin reads `driverID` only from a device reporting Vulkan 1.2 or later, so a Turnip build reporting 1.1 would be classed as Qualcomm's driver, and the game screen is recreated on every fold because `EmulationActivity` declares no configuration changes.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.4 Identifying the driver | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.4 | QLD1–QLD3 | D19.13 (Turnip maps to Mesa/freedreno) |
| 4.3 Qualcomm's driver against Turnip, on the Fold 7 | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.3 | QLD4, QLD5 | D19.13, D19.14, D19.4 (`0x80320027` inside the gate) |
| By symptom on the phone | [expert/dolphin/README](../../expert/dolphin/README.md), "By symptom on the phone" | QLD6, QLD7 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QLD7 | The expert notes route Dolphin symptoms on the phone: first-effect stutter to shader compilation (`05`), a difference between drivers to the workaround table (`06`), a custom driver that does not load to `06` and `07`, a fold problem to `07`, an ignored per-game setting to `08` | [doc] | report | [expert/dolphin/README](../../expert/dolphin/README.md), "By symptom on the phone" | link 19: an M line pointer rather than data |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

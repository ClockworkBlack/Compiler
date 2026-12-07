# research/adreno-830, link 15: GTA V Enhanced's DirectX 12 settings and the 12_2 trap

> **Slice:** `research-adreno-830-link15` · **Prefix:** `XR` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 0 of 4)

> **Folded into the chain on 6 Dec 2026:** XRD1 is chain D15.61, XRD2 D17.59, XRD3 D15.60, XRD4 D17.58 (its list of menu levels is not folded: the report gives only 12_1 as default and 12_2 as pickable), XRL1 L15.27; "Per app" staged nothing new and is cited from M25.4.

Link 15 already holds the substance of all three sections: Turnip Gen8 V30 behind the Wrapper, Feature Level 12_0, VKD3D-Proton 3.1, the stock driver stopping at 11_1, and the DroidDeck Hitman case with `nodxr`. What it lacks is the exact failure a forced 12_2 produces in VKD3D-Proton's log, which lets a first-start log say at once whether the level setting caused a crash, and the 3.0 Turnip render-pass fix as one more reason to keep 3.1. No section contradicts the chain; the VKD3D-Proton source lines were read only by the fact-check (no VKD3D-Proton tree is pinned here).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Per app | [adreno-830/README](../../research/adreno-830/README.md), "Per app" | nothing new: each item is held (Enhanced on V30 at 12_0, the stock driver at 11_1, Legacy's default, Ocarina on System, Dolphin 2609b, Ship of Harkinian on OpenGL ES) | D8.27, C15.1, C15.2, C15.3, L15.1, L12.17, L11.9, D17.3, C3.1, L3.15, D19.4, D19.17, D19.21, D19.44, L19.13 |
| GTA V Enhanced (DirectX 12) | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "GTA V Enhanced (DirectX 12)" | XRD1, XRD2 | C15.3, C15.4, C15.7, S17.5, D17.16, L15.16, L15.19, S17.11, L14.13, D1.14 |
| 2. DroidDeck's nodxr + VKD3D_FEATURE_LEVEL=12_1, and GTA V Enhanced at 12_0 | [adreno-830/verification/translation-layers.verify](../../research/adreno-830/notes/verification/translation-layers.verify.md), section 2 | XRD3, XRD4, XRL1 | D17.13, D17.14, L15.7, S15.9, C15.3, D15.44 |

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

None.

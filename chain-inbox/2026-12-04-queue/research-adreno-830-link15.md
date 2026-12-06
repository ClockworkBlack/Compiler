# research/adreno-830, link 15: GTA V Enhanced's DirectX 12 settings and the 12_2 trap

> **Slice:** `research-adreno-830-link15` · **Prefix:** `XR` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 4 data lines

> **Folded into the chain on 6 Dec 2026:** XRD1 is chain D25.72, XRD2 D25.73, XRD3 D25.71, XRD4 D25.70 (its list of menu levels is not folded: the report gives only 12_1 as default and 12_2 as pickable), XRL1 L25.7; "Per app" staged nothing new and is cited from M25.4.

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
| XRD1 | VKD3D-Proton 3.0's notes list fixes for "misc rendering bugs reported on e.g. Turnip" in render passes on tiled GPUs; GameNative's bundled default for the 8 Elite, VKD3D-Proton 2.14.1, predates them, as it predates 3.1's Qualcomm fixes. | [doc] | report | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "GTA V Enhanced (DirectX 12)" | link 15: one more reason for C15.4 and L15.12 (keep 3.1 for Enhanced, never 2.14.1) |
| XRD2 | Hiding any entry under GameNative's Exposed Vulkan Extensions can lower what VKD3D-Proton reaches (a feature level or a shader model), since its levels rest on extension and feature checks; leave every extension exposed for Enhanced. | [inferred] | report | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "GTA V Enhanced (DirectX 12)" | link 17: a setting no chain line names; part of C15.7's "nothing else changed" |
| XRD3 | VKD3D-Proton's 12_2 override raises the reported ray-tracing tier to at least 1.1 whatever the GPU has (`if (fl_override >= D3D_FEATURE_LEVEL_12_2)` … `RaytracingTier = max(…, D3D12_RAYTRACING_TIER_1_1)`, libs/vkd3d/device.c lines 10145–10147), and a ray-tracing pipeline then fails with "MaxTraceRecursionDepth %u exceeds device limit of %u." and E_INVALIDARG (raytracing_pipeline.c lines 2582–2591): the log line of DroidDeck's Hitman crash read "… exceeds device limit of 0". | [doc] | report | [adreno-830/verification/translation-layers.verify](../../research/adreno-830/notes/verification/translation-layers.verify.md), section 2 | link 15: the mechanism and log string behind D17.14 and L15.7 |
| XRD4 | GameNative's VKD3D Feature Level offers 12_2, 12_1, 12_0, 11_1 and 11_0, with 12_1 as the default (`DXVKHelper.java` line 73); 12_2 appears only when picked. `nodxr` (`VKD3D_DECL_CONFIG("nodxr", NO_DXR)`) switches off only the six ray-tracing Vulkan extensions (device.c lines 71–76), not 12_2's tier claim. | [doc] | report | [adreno-830/verification/translation-layers.verify](../../research/adreno-830/notes/verification/translation-layers.verify.md), section 2 | link 17: adds the menu's range to D17.13; S15.9's "nodxr does not undo 12_2" by its code |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XRL1 | If Enhanced's first start stops in Direct3D 12 and its VKD3D-Proton log holds "MaxTraceRecursionDepth … exceeds device limit of 0", the container's level is 12_2 (picked by hand or carried over) and the cure is Feature Level 12_0, not `nodxr` and not another driver; at 12_0 that line cannot appear, because the tier stays the hardware's 0. Add the string to D15.42's key to the logs. | XRD3, XRD4, L15.7, C15.3, D15.42 | link 15: C15.6, C15.7 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

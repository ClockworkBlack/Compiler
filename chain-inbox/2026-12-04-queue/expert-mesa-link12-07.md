# expert/mesa, link 12: Turnip's GMEM and sysmem choice, the autotuner, binning, LRZ and DXVK's render passes

> **Slice:** `expert-mesa-link12-07` · **Prefix:** `WQ` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 25 of 29)

These sections cover how Turnip decides between tiled (GMEM) and direct (sysmem) rendering and what it does in each, at Mesa's pin `d6cc2dc2e495` (3 Dec 2026). The finding that matters most: under DXVK and VKD3D-Proton almost no pass reaches GMEM on any build the chain names, because passes with fewer than 5 draws go to sysmem before the `prefer_sysmem` rule is even read, so tile counts, binning and concurrent binning barely touch GTA V; and on the Adreno 830 Turnip never uses conditional tile loads and stores at all. Also: GameNative's `nolrz` is read once at device creation, so on a gen8-named driver no image even gets an LRZ buffer and `TU_DEBUG_FILE` cannot bring it back; the source dates confirm that V30's base falls inside the window in which upstream ran concurrent binning by default.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Choosing GMEM or sysmem | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 4 | WQD1, WQD2, WQD3 | D15.15 (prefer_sysmem for DXVK and vkd3d); D12.61; L15.17 |
| 5. The autotuner | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 5 | WQD4, WQD5, WQD6, WQD7 | D12.42 and S15.11 (TU_AUTOTUNE_ALGO) |
| 6. GMEM allocation and tile layout | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 6 | WQD8, WQD9, WQD10 | D11.52 (10,032 KiB usable; tile counts on the phone's screens) |
| 7. Binning, the visibility stream and concurrent binning | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 7 | WQD11, WQD12, WQD13 | D12.20 (concurrent binning off upstream); D12.59, D17.40 (V30 bins concurrently) |
| 8. Loads, stores, clears and resolves | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 8 | WQD14, WQD15, WQD16, WQD17 | — |
| 9. LRZ | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 9 | WQD18, WQD19, WQD20 | L17.2 (LRZ always off on gen8 names); L12.10; D12.60 (V30 lacks the 4 Nov LRZ fast-clear fix) |
| 10. Secondaries, suspend/resume and DXVK's render passes | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 10 | WQD21, WQD22 | — |
| 11. Queries across tiles | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 11 | WQD23 | — |
| 12. Fragment density maps, multiview and input attachments | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 12 | nothing new: FDM, multiview and input-attachment patching are VR and native-Vulkan features that neither DXVK nor VKD3D-Proton turn on for GTA V; FDM forcing GMEM is in WQD4 | — |
| Invariants | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), "Invariants" | nothing new: code rules for Turnip developers (I1–I8); I4 (every DXVK pass comes from a secondary) is WQD21 | — |
| Pitfalls | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), "Pitfalls" | nothing new: fixed developer bugs; their dates and the builds they reach are in WQD15, WQD19 and WQD12 (P11) | — |
| How to change it | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), "How to change it" | nothing new: recipes for mode rules, drirc entries, LRZ rules and GMEM allocation; the project builds no Turnip of its own | — |
| How to check | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), "How to check" | WQD24, WQD25 | S12.9, O12.5 (TU_DEBUG_FILE); D17.9 (TU_DEBUG names) |
| In flux at the pin | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), "In flux at the pin" | WQD26 | — |
| Terms | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), "Terms" | nothing new: vocabulary (GMEM, sysmem, bin, VSC, BV and BR, blit event, generic clear, CCU, LRZ, divisor, MSRTSS, FDM) | — |
| Not covered | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), "Not covered" | nothing new: points to note 06 and to FDM, custom-resolve and A6XX-only code | — |
| 1. The model in one screen | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 1 | WQD27, WQD28 | — |
| 2. Map | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 2 | nothing new: a file map of Turnip's image, format and blit code | — |
| 3. Tile modes and the layout | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 3 | WQD29 | — |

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

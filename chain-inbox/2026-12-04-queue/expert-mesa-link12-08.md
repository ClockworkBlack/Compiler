# expert/mesa, link 12: Turnip's UBWC, image layout, formats, copies and sampling, and the ir3 compiler's front half

> **Slice:** `expert-mesa-link12-08` · **Prefix:** `WR` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 21 of 24)

> **Folded into the chain on 6 Dec 2026:** WRD1 to WRD11 are chain D12.240, D12.241, D14.52, D12.242–D12.249; WRD12 is D12.117, D12.118, D12.369; WRD13 to WRD24 are D12.250, D12.251, D12.115, D12.370, D12.252–D12.256, D12.83, D12.257, D12.258, D12.262; WRL1 is held by L12.53 (its open question is O12.26); WRL2 is L15.5, L15.28, WRL3 is L15.22, WRL4 is L12.58, L12.54; WRO1 is O12.26. Sections that staged nothing new are cited from M30.2 and M30.3.

These sections cover Turnip's images, formats, copies and samplers and the first part of the ir3 shader compiler, at Mesa's pin `d6cc2dc2e495` (3 Dec 2026). The finding that matters most: before `9a247643ebd` (merged 13 May 2026), an application that enabled `customBorderColorWithoutFormat` cost sampled D24S8 depth images their UBWC compression, "a major performance loss" in the commit's words; DXVK at its pin enables that feature whenever the driver offers it, and V30's base (Mesa main of 25 Apr 2026) is before the fix, so V30 may run DXVK's sampled D24S8 depth uncompressed where V38 and later do not. Also: on the A8XX the texel-buffer and storage-buffer ranges meet D3D12's, so Turnip's vkd3d range emulation never applies on the phone; and the phone's DirectX 12 probe, run on V30, implies that Turnip's KGSL sparse probe passes on its kernel.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. UBWC: when it is on and what turns it off | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 4 | WRD1, WRD2, WRD3, WRD4, WRD5 | D11.39 (UBWC 5 on the A830); D12.33 (UBWC versions Mesa accepts) |
| 5. Forced linear, and the other per-image decisions | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 5 | WRD6 | — |
| 6. Image views and the per-view state | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 6 | nothing new: which hardware format and descriptor words each view gets, and where A8XX moved the swizzle field; no switch, figure or version for the phone | — |
| 7. Formats and their feature bits | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 7 | WRD7, WRD8, WRD9 | D11.39 (BC textures native in both drivers) |
| 8. Copies, blits, resolves and clears | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 8 | WRD10, WRD11 | — |
| 9. Buffers, buffer views, sparse and external memory | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 9 | WRD12, WRD13, WRD14 | D8.27 (tiled resources work in the phone's DirectX 12 probe) |
| 10. Samplers and border colours | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 10 | WRD15 | — |
| 11. Sample locations and MSAA outside the tiles | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), section 11 | nothing new: custom sample locations at 2× and 4× and the sysmem MSAA resolve path; the sample counts are WRD7 | — |
| Invariants | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), "Invariants" | nothing new: code rules for Turnip developers (I1–I7) | — |
| Pitfalls | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), "Pitfalls" | WRD4 (P1); P2–P12 are fixed developer bugs on other chips or paths the phone's DXVK and VKD3D-Proton use do not reach | — |
| How to change it | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), "How to change it" | nothing new: recipes for formats, UBWC rules and blit paths; the project builds no Turnip of its own | — |
| How to check | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), "How to check" | WRD16 | D17.9 (TU_DEBUG names) |
| In flux at the pin | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), "In flux at the pin" | WRD17 | — |
| Terms | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), "Terms" | nothing new: vocabulary (UBWC, tile mode, linear fallback, swap, mutable, r2d and r3d, staging copy, HIC, MSRTSS) | — |
| Not covered | [expert/mesa/08](../../expert/mesa/08-turnip-images-formats-blits.md), "Not covered" | nothing new: points elsewhere; states that nothing in note 08 was measured on the phone | — |
| 1. The model in one screen | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 1 | WRD18 | — |
| 2. Map | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 2 | nothing new: a file map of ir3 | — |
| 3. The pipeline, in the order it runs | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 3 | WRD19, WRD20, WRD21, WRD22, WRD23 | — |
| 4. The IR | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 4 | WRD24 | — |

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

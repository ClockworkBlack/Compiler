# expert/mesa, link 12: Mesa outside the tree, and the routine Turnip changes that decide what a build has

> **Slice:** `expert-mesa-link12-12` · **Prefix:** `WV` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 10 of 13)

> **Folded into the chain on 6 Dec 2026:** WVD1 is chain D30.74 (labelled [lead]: headlines only); WVD2 is D30.75; WVD3 and WVD4 are D30.13 and D30.14; WVD5 to WVD12 are D30.76 to D30.83; WVD13 is held by D22.29; WVL1 is L30.7 and WVL2 is L30.8; WVO1 is O30.8. Sections that staged nothing new are cited from M30.1 and M30.5.

The recipes are written for Mesa authors, but their exemplar commits date fixes that separate V30 (Mesa main of 25 Apr 2026) from current Turnip. The most important finding: a DirectX 12 game on Turnip needs a 2 GiB storage-buffer range, which upstream gives the A830 only since 10 Jun 2026 (WSD32), and the SSBO-emulation fallback that hides the smaller limit (games such as DOOM Eternal draw "All enemies ... invisible" without it) never acts on an A8xx and did not exist before 10 Jun either (WVD3, WVD4), so V30 most likely has neither. The 12 file's own rule, that dates are landing dates, confirms the author-date corrections of the slices `expert-mesa-link12-09` and `-10`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 13. Outside the tree | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 13 | WVD1 | D12.7 (gen 8 in Mesa 26.0) |
| Pitfalls | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "Pitfalls" | WVD2 | D12.12, L12.3 (fixes without a trailer stay on main) |
| How to check | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "How to check" | nothing new: the commands restate WUD6 (slice `expert-mesa-link12-11`) | — |
| In flux at the pin | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "In flux at the pin" | nothing new: 26.3.2 untagged, the A8xx table and the vis-stream change are held | D12.66, WUD15 |
| Terms | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "Not covered" | nothing new: the fuse is read for V30's name | D12.73 |
| 1. The model in one screen | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 1 | nothing new: the cache-key rule restates WUD4 and WSD14 | — |
| 2. Map | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 2 | nothing new: a table of recipes | — |
| 3. A TU_DEBUG flag | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 3 | WVD5 | — |
| 4. A drirc option and a per-application workaround | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 4 | WVD3, WVD4, WVD6 | D15.15 (drirc prefer_sysmem by engine) |
| 6. A dynamic state | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 6 | WVD7 | — |
| 7. A device id or a hardware quirk | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 7 | WVD8 | D12.18, D12.72 (device names) |
| 8. A register definition fix | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 8 | WVD9 | — |
| 9. A NIR lowering pass in the Turnip/ir3 path | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 9 | WVD10, WVD11 | — |
| 11. A tracepoint | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 11 | WVD12 | — |
| 12. A tiling or LRZ bug fix | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 12 | WVD13 | D12.12, D12.60 (LRZ fixes on main only), WUD15 |
| 13. A CI expectation or flake | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 13 | nothing new: no A8xx expectation files, as WUD1 says | — |
| 14. A stable backport | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 14 | nothing new: the pick process; its consequence for the phone is L12.3 | L12.3 |
| Invariants | [expert/mesa/13](../../expert/mesa/13-recipes.md), "Invariants" | nothing new: rules for writing the file | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WVD8 | Mesa named the A830 differently per kernel until `712e23c1b30` (landed 25 Nov 2026): drm/msm's fuse-less `0xffff44050001` was "Adreno (TM) 830v1", KGSL's `0x44050001` "Adreno (TM) 830"; the device name is also the Vulkan device name that drirc rules and tools may match. | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 7 | link 12; no effect under KGSL, where the name was always "Adreno (TM) 830" (D12.18, D12.72 hold) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

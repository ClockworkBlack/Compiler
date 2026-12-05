# expert/mesa, link 12: Turnip and ir3 bugs counted, and the late-2026 fixes no driver in use carries

> **Slice:** `expert-mesa-link12-13` · **Prefix:** `WW` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 7 of 10 data lines

The taxonomy is for Mesa authors, but its examples name fixes for DirectX games under DXVK that landed on Mesa main only between 26 Nov and 2 Dec 2026: occlusion-query ordering, zeros loaded into constant `c0` for every pipeline without a fragment shader ("Fixes Assassin's Creed Rogue on A660"), and an ir3 signedness folding fault. No Turnip build named in link 12 carries them unless it is from 2 Dec or later (WWD3–WWD5). Two A8xx fixes of late April and May 2026 (CCHE invalidation order, A8xx border colour) postdate V30's base by days to weeks (WWD6, WWD7).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Pitfalls | [expert/mesa/13](../../expert/mesa/13-recipes.md), "Pitfalls" | nothing new: advice to Mesa authors (old exemplars, generated files) | — |
| How to change it | [expert/mesa/13](../../expert/mesa/13-recipes.md), "How to change it" | nothing new: how to add a recipe | — |
| How to check | [expert/mesa/13](../../expert/mesa/13-recipes.md), "How to check" | nothing new: the quirk command is WTD11 (slice `expert-mesa-link12-10`) | — |
| In flux at the pin | [expert/mesa/13](../../expert/mesa/13-recipes.md), "In flux at the pin" | nothing new: drirc generator (WVD6) and register renames with no phone effect | — |
| Terms | [expert/mesa/13](../../expert/mesa/13-recipes.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/mesa/13](../../expert/mesa/13-recipes.md), "Not covered" | nothing new: lists what the recipes leave out | — |
| 1. The model in one screen | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 1 | WWD1 | — |
| 2. Map | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 2 | nothing new: the commands behind WWD1 | — |
| 3. The taxonomy, counted | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 3 | WWD2 | — |
| 4. Turnip's classes, with lessons | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 4 | WWD3, WWD4, WWD6, WWD7 | WUD15 (`0bcc50d880b`), WUD16 (autotuner ordering), WVD9 (`7ea5e51c8a3`) |
| 5. ir3's classes, with lessons | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 5 | WWD5 | WSD7, WSD26 (staged: `a4a7807c0c5`, `7e40a350598`, `b2a44da9e94`) |
| 6. The common, register and layout classes | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 6 | WWD8 | D12.10 (the 1 GiB buffer fix, backported) |
| 7. What the trailers themselves get wrong | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 7 | WWD9 | L12.3, WVD2 |
| 8. Before you hand over a patch | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 8 | nothing new: an author's checklist; its one phone fact (no KGSL or A8xx CI) is WUD1 | — |
| 9. Reviewing someone else's Turnip or ir3 patch | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 9 | nothing new: a reviewer's checklist | — |
| Invariants | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), "Invariants" | nothing new: the 275 parseable trailers are WWD1 | — |
| Pitfalls | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), "Pitfalls" | WWD10 | — |
| How to change it | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), "How to change it" | nothing new: how to redo the count | — |
| How to check | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), "How to check" | nothing new: the commands behind WWD1 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WWD1 | Since 1 Jan 2025, 275 commits to Mesa's `src/freedreno/` Vulkan, ir3, common, registers and fdl paths carry a `Fixes:` trailer the stable script can parse (286 with any `Fixes:` line); by the file's hand classification ir3 accounts for 86 and Turnip for 167. ir3 bugs show as wrong shader results, often in one game, rather than hangs. | [doc] | src | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 1 | link 12; context for reading a Turnip picture fault on the phone as a likely ir3 class (WTD26) |
| WWD2 | The largest class of Turnip and ir3 fixes since 2025 is a wrong number or flag for one GPU generation or part (48 of 286, 43 of them in 2026); features that change how coordinates map to bins (MSRTSS, bin offsets, subsampled images) and new instruction forms (aliases) keep producing fixes for about a year. | [inferred] | report | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 3 | link 12; supports L12.8: a new part (the A830, properties since Feb 2026) is the most fix-prone case |
| WWD3 | Turnip loaded a block of zeros into constant `c0` for every pipeline without a fragment shader, because its singleton empty fragment shader was zero-filled (`dynamic_offset_loc` 0 instead of `UINT32_MAX`); `5de9701e081` "Fixes Assassin's Creed Rogue on A660", landed on Mesa main 2 Dec 2026, in no release. | [doc] | src | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 4 | link 12 and link 14; a DXVK game fault on Adreno 6xx; every Turnip in link 12 but a build of main from 2 Dec most likely has the bug [inferred]; GTA V's depth-only passes would be the pipelines concerned [inferred] |
| WWD4 | Turnip wrote occlusion-query availability before the accumulated result landed ("WFI/WFM/WAIT_FOR_MEM_WRITES don't wait for that write"); `62c89fff00a` and `98d1136247d` fixed the ordering, landed on main 26 Nov 2026, in no release. | [doc] | src | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 4 | link 12 and link 14; a DirectX occlusion-query race under DXVK that V30, V38, R3 and AIO of 24 Nov lack the fix for, by date [inferred] |
| WWD5 | ir3's constant-folding pass could fold a conversion with the wrong signedness when two uses of one value differed (`175382d00f4`, landed 26 Nov 2026, reproducer `uint16_t s = a + b; out[0] = uint(s);` with a signed use); a wrong-value fault, main only. | [doc] | src | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 5 | link 12; joins WSD7 and WSD8: ir3 correctness fixes of 25 Nov–2 Dec that no build in link 12 but one of 2 Dec carries |
| WWD6 | Turnip did not apply `CP_CCHE_INVALIDATE` (the CCHE cache added with the A740) at the right point, because the packet "is just a plain register write underneath" and needs a wait-for-idle first; `c2e78f1b225` landed 29 Apr 2026, in 26.2. | [doc] | src | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 4 | link 12; four days after V30's base (25 Apr, D12.60), so V30 most likely lacks it unless its fork picked it [inferred] |
| WWD7 | Turnip read the border colour back from an A8xx sampler descriptor from the wrong field (`FASTBORDERCOLOR` instead of `BCOLOR`); `ea8de0742bc` (`Fixes:` the gen8 sampler commit) landed 13 May 2026, in 26.2. | [doc] | src | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 4 | link 12; V30 most likely lacks it [inferred]: a wrong border colour on A830 textures is a V30-only suspect |
| WWD8 | A8xx buffer descriptors wrapped at 2^30 elements, so a 2 GiB storage buffer "as vkd3d-proton creates" read zeros past 1 GiB; `5b2db4b8e3e` (landed 4 Nov 2026) was picked into 26.3.0 and 26.2.7. | [doc] | src | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 6 | link 12 and link 15; the fix D12.10 names; with WSD32, it matters only on a Turnip that reports more than 1 GiB, which V30 most likely does not [inferred] |
| WWD9 | Mesa's stable script honours only the first `Fixes:` line; a `Fixes:` naming a commit outside the branch silences `Backport-to:` and `Cc: mesa-stable`; `Cc: mesa-stable` stopped being documented on 27 Nov 2026 (`b04ce90cac2`) but is still parsed. | [doc] | report | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), section 7 | link 12; why A8xx and KGSL fixes without a single broken commit stay on main (L12.3) |
| WWD10 | Mesa's fix counts under-count KGSL and A8xx fixes, which often have no single broken commit to name, and two hang fixes in the list (`ebdcf841005`, `63243bcc3ea`) were for code that ran without visible harm on other parts for years. | [inferred] | report | [expert/mesa/14](../../expert/mesa/14-pitfalls-and-review-checklist.md), "Pitfalls" | link 12; with L12.8: a Turnip that passes on another phone can still hang on the A830 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WWL1 | For a DXVK or VKD3D-Proton game, the Turnip with the most upstream fixes is a build of Mesa main from 2 Dec 2026 or later: it alone has the empty-fragment-shader `c0` fix, the occlusion-query ordering, ir3's sync and folding fixes and the jump-sync fix. A Banners-AIO of 24 Nov has the A830 private-memory fix (D12.11) but none of these. | WWD3, WWD4, WWD5, WSD7, WSD8, L12.6 | link 12; refines L12.6 and C12.6's cut-off (with WSL1) |
| WWL2 | V30 (main of 25 Apr 2026) lacks, by date, a run of A8xx and Adreno 7xx-era fixes that landed between late April and June 2026 (CCHE invalidation, A8xx border colour, real buffer limits); so a V30-only picture fault in GTA V points first at the driver's age, and the A/B against a current Turnip (O12.2) is the test. | WWD6, WWD7, WSD32, D12.60, O12.2 | link 12; supports C12.3's A/B |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

None of its own: WSO2 (slice `expert-mesa-link12-09`) asks which builds carry the late-November fixes.

## Corrections found

None.

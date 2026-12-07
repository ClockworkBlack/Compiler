# expert/mesa, link 12: ir3 on the Adreno 830, and the device table that feeds it

> **Slice:** `expert-mesa-link12-09` · **Prefix:** `WS` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 27 of 33)

> **Folded into the chain on 6 Dec 2026:** WSD1 to WSD28 are chain D12.259–D12.272, D12.359, D12.274–D12.283, D12.91, D12.284 in order, except WSD5 is D12.83, WSD32 is D12.117, D12.369 and WSD10 and WSD33 are D12.267 and D12.287; WSD30 is D12.168, D12.371 and WSD31 is D12.286; WSD29 is held by D17.15 (section 1 of expert/mesa/10 is cited from M30.1); WSL1 to WSL4 are L12.55–L12.58, L12.54; WSO1 is O12.27 and WSO2 is O12.28. Sections that staged nothing new are cited from M30.1 and M30.3. Not found in the report and kept only as the staging session's reads of Mesa: the landing dates and hashes in D12.359 (WSD16) and the date of `cd6564aba7d` in D12.270.

These sections give the chain its first source-level facts about Turnip's shader compiler (ir3) and the device table on the Adreno 830: upstream Mesa never runs 128-wide waves on any A8xx (Turnip forces the single wave size, subgroup 64), and a drirc switch that clamps 128-wide subgroups exists because one game banded on them, but only from 27 May 2026, after V30's base. The most important correction: the report dates commits by author date, and several ir3 fixes it places in early or mid November landed on Mesa main only on 25 Nov or 2 Dec 2026, so a Banners-AIO of 24 Nov lacks them (WSD7, WSD8). The A830's 22 magic registers do not include the register the UBWC flag hint patches, which is the source mechanism behind D12.41.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. The instruction set and isaspec | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 5 | WSD1, WSD2 | — |
| 6. Register allocation | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 6 | WSD3, WSD4, WSD5 | D12.46 (Turnip spills heavily; this is the mechanism) |
| 7. Scheduling, delay slots and legalisation | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 7 | WSD6, WSD7, WSD8 | — |
| 8. Constants, UBOs and the preamble | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 8 | WSD9, WSD10, WSD11, WSD12, WSD13 | — |
| 9. Variants, keys and caches | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 9 | WSD14 | — |
| 10. Wave size, the register file and occupancy | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 10 | WSD15, WSD16, WSD17, WSD18 | D12.9, D15.16, D11.38 (the occupancy table) |
| 11. Stage specifics | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 11 | WSD19 | D12.16, D12.73 (ray queries need the KGSL fuse, and the name suffix) |
| 12. What changes with the generation | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 12 | WSD20, WSD21, WSD22 | — |
| 13. Debugging switches | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 13 | WSD23, WSD24 | — |
| Invariants | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), "Invariants" | WSD25 | — |
| Pitfalls | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), "Pitfalls" | WSD7, WSD26 | — |
| How to change it | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), "How to change it" | nothing new: file lists and exemplar commits for Mesa authors; no fact about the phone's drivers | — |
| How to check | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), "How to check" | WSD27, WSD28 | — |
| In flux at the pin | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), "In flux at the pin" | WSD7, WSD8 (the dates corrected) | — |
| Terms | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), "Not covered" | nothing new: its one phone item, the ray-tracing fuse, is answered for V30 by D12.73 | D12.73 |
| 1. The model in one screen | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 1 | WSD29 | D17.15 (FD_DEV_FEATURES is read into the table) |
| 2. Map | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 2 | nothing new: a file map | — |
| 4. The device table | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 4 | WSD30, WSD31, WSD32, WSD33 | D11.52 (10,032 KiB usable GMEM) |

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

- [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), "In flux at the pin", says `a4a7807c0c5` "landed on 30 Nov"; Pitfalls P1 and P9 date `a4a7807c0c5` and `7e40a350598` 30 and 28 Nov. Mesa's history gives those as author dates: both landed on main on 2 Dec 2026 (WSD7).
- Same file, section 7: "Three fixes on 6 Nov 2026 corrected exactly these predicates". Written 6 Nov, landed 25 Nov 2026; and section 8 dates `8d91b02391e` "Nov 2026" (in flux: "24 Nov"), landed 25 Nov (WSD8, WSD12). The difference moves a build-date cut-off across L12.6's 24 Nov line.
- Same file, section 12: the quirks section `a3c6dff67a6` "(Jul 2026)"; it landed 23 Sep 2026 (WSD21). Section 8: `cd6564aba7d` "(Jun 2026)"; it landed 26 Aug 2026 (WSD13).

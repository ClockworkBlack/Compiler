# research, link 16: the fold-ins, the exam and the desk reads of open items

> **Slice:** `research-link16` · **Prefix:** `XB` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines
>
> **Folded into the chain on 5 Dec 2026:** XBD1 is chain D22.29, XBL1 is L22.9; the fold-ins section is cited by M22.3.

Both sections are corrections the chain itself made, so nearly all of their content is already in the chain. The one fact staged is the detail of Mesa's A8XX partial-LRZ fast-clear fix that the desk reads name for the T30/Rutabaga row: per-slice fast-clear bits, a game named in its message ("Conan Exiles"), a companion pitch fix the same day, and neither in Mesa's 26.3.0 or 26.3.1 release notes. Nothing in these sections is contradicted by its source.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Stale statements fixed on 3 December 2026 by the chain's fold-ins and the exam | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 by the chain's fold-ins and the exam" | nothing new: every row restates a chain line it cites | C12.3, O12.2, D1.28, L1.19, D17.22, D17.28, D19.55, D12.26, D12.19, D12.59, D17.39, D17.40, D17.41, D17.44, D10.49, L5.19, D5.4, D5.20, D10.50, D10.4, D10.5, D18.9, D16.46, D16.47, D16.48, D13.49, D13.50, D13.51, D15.37, D15.38, D15.39, D15.40, D15.41, D17.3, D17.16, D17.19, L17.12, D17.8, D16.15, D12.28, D12.10, D2.33, D2.34, D12.62, D12.63, D12.69, D13.46, D13.47, D13.48, D10.19, D10.20 |
| Stale statements fixed on 3 December 2026 by the desk reads of the chain's open items | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 by the desk reads of the chain's open items" | XBD1 | D17.41, O12.2, D12.62 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XBD1 | Mesa commit 2ce86eedc5 "tu/lrz: Fix partial LRZ fast-clear on A8XX" (authored 3 Nov, committed 4 Nov 2026, MR !45918): on A8XX each LRZ slice has its own fast-clear bits (one bit per 128 bytes of the slice, padded to 256 bits, layers padded to 512 bits), and when a fast clear needs more bits than the flag RAM holds, only the slices that fit get any; its message says it "Fixes e.g. 'Conan Exiles'". A companion commit the same day, e1852a339b, aligns the LRZ pitch to 32 instead of 64 on A8XX. Neither is in Mesa's `docs/relnotes/26.3.0.rst` or `26.3.1.rst`, so at the pin (d6cc2dc2e4) both are only on main. | [doc] | src | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 by the desk reads of the chain's open items" | link 12; adds to D17.41 (the fix's date) and O12.2 (arm B2, LRZ on): a Turnip without both commits can draw wrong depth on a partly fast-cleared LRZ on the A830 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XBL1 | A Turnip build for the Fold 7 carries the A8XX LRZ fixes only if it is built from Mesa main after 4 Nov 2026; no 26.3.x release has them, so O12.2's LRZ-on arm (B2) should name the build's Mesa commit, and a depth glitch there with LRZ on points at a missing fix before it points at the game. | XBD1, D17.41, O12.2 | link 12 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

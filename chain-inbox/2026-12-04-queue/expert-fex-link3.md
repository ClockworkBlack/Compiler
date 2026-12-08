# expert/fex, link 13 (indexed as link 3): FEX's test runners and the CPU class an 8 Elite falls into

> **Slice:** `expert-fex-link3` · **Prefix:** `VR` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 2 of 3)

> **Folded into the chain on 6 Dec 2026:** VRD1 is chain D13.271, VRD2 and VRD3 are D13.272; VRL1 is L13.60; VRO1 is O13.26. VRD1's list of ARMv8.4 features (asimddp, flagm, ilrcpc, uscat) is not in the note and was left out; "Terms" is cited from M23.7. The queue's link guess 3 is wrong: the lines concern link 13.

These two sections belong to link 13 (Wine and FEX), not link 3 (Ocarina's runner), as the index guessed. They add how FEX's own test runners treat known failures and which CPU class a Snapdragon 8 Elite gets in FEX's test lists. Nothing here touches a game on the phone directly: FEX's tests prove nothing about this phone's CPU beyond the ARMv8.4 class.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. The runners: known failures, disabled tests, flakes | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 7 | VRD1, VRD2, VRD3 | — |
| Terms | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "Terms" | nothing new: definitions of the runner terms used in VRD1 to VRD3 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VRD3 | FEX's whole-program runner (`Scripts/guest_test_runner.py`) allows a flaky test up to five tries and exits 125 for a disabled one; in guest mode a test that needs AVX exits 0 when FEX lacks AVX, a check first wired up by `8f0f22cfb` (3 Nov 2026, in FEX-2611). | [doc] | src | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 7 | link 13; FEX releases before 2611 ran AVX guest tests without that check |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None. (The index's link 3 is corrected to link 13.)

# expert/fex, link 13 (indexed as link 3): FEX's test runners and the CPU class an 8 Elite falls into

> **Slice:** `expert-fex-link3` · **Prefix:** `VR` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 3 data lines

> **Folded into the chain on 6 Dec 2026:** VRD1 is chain D23.44, VRD2 and VRD3 are D23.45; VRL1 is L23.15; VRO1 is O23.5. VRD1's list of ARMv8.4 features (asimddp, flagm, ilrcpc, uscat) is not in the note and was left out; "Terms" is cited from M23.7. The queue's link guess 3 is wrong: the lines concern link 13.

These two sections belong to link 13 (Wine and FEX), not link 3 (Ocarina's runner), as the index guessed. They add how FEX's own test runners treat known failures and which CPU class a Snapdragon 8 Elite gets in FEX's test lists. Nothing here touches a game on the phone directly: FEX's tests prove nothing about this phone's CPU beyond the ARMv8.4 class.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. The runners: known failures, disabled tests, flakes | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 7 | VRD1, VRD2, VRD3 | — |
| Terms | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "Terms" | nothing new: definitions of the runner terms used in VRD1 to VRD3 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VRD1 | FEX's `Scripts/ClassifyCPU.py` (pin efe2bb7) classes a host from the `Features` line of `/proc/cpuinfo` and stops at ARMv8.4 ("We don't care beyond 8.4 right now"); ARMv8.4 needs asimddp, flagm, ilrcpc and uscat on top of 8.3. A Snapdragon 8 Elite, which lists ilrcpc and uscat (D13.23), therefore takes FEX's ARMv8.4 known-failure and disabled-test lists. | [doc] | src | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 7 | link 13; refines D13.23: FEX's tests treat the phone's CPU as ARMv8.4, so no FEX test targets its ARMv9 features (asimddp and flagm on the phone are unread [inferred]) |
| VRD2 | In FEX's assembly-test runner (`Scripts/testharness_runner.py`) a known failure is inverted: it passes when the harness fails and fails when it passes, so a fix must also delete the list entry; disabled tests exit 125. | [doc] | report | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 7 | link 13; for anyone testing a private FEX change (the owner's builds only, FEX takes no AI-written code) |
| VRD3 | FEX's whole-program runner (`Scripts/guest_test_runner.py`) allows a flaky test up to five tries and exits 125 for a disabled one; in guest mode a test that needs AVX exits 0 when FEX lacks AVX, a check first wired up by `8f0f22cfb` (3 Nov 2026, in FEX-2611). | [doc] | src | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 7 | link 13; FEX releases before 2611 ran AVX guest tests without that check |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VRL1 | FEX's CI and lists say nothing specific about the 8 Elite: its class stops at ARMv8.4, so a passing FEX release is not evidence for this phone's CPU beyond the features of that class; only runs on the phone are. | VRD1, D13.23, D13.22 | link 13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VRO1 | The Fold 7's own `Features` line (whether it lists asimddp and flagm, so ARMv8.4 in FEX's class, and the LRCPC flags of D13.23) | `adb shell cat /proc/cpuinfo` over wireless debugging | phone, adb | VRD1's class for this phone, and D13.23's "the Fold 7's own line is unread" |

## Corrections found

None. (The index's link 3 is corrected to link 13.)

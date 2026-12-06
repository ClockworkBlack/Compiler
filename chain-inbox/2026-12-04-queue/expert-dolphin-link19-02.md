# expert/dolphin, link 19, part 2: Dolphin's pause and stop, cross-thread rules, CoreTiming, save states and the JIT's analyser

> **Slice:** `expert-dolphin-link19-02` · **Prefix:** `QR` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 10 of 17) (src)

> **Folded into the chain on 6 Dec 2026:** QRD1–QRD17 are chain rows: QRD1 is D19.166, QRD2 is D19.167, QRD3 is D19.168, QRD4 is D19.169, QRD5 is D19.170, QRD6 is D19.171, QRD7 is D19.172, QRD8 is D19.173, QRD9 is D19.174, QRD10 is D19.175, QRD11 is D19.176, QRD12 is D19.177, QRD13 is D19.178, QRD14 is D19.179, QRD15 is D19.180, QRD16 is D19.181, QRD17 is D19.182; QRL1 is L19.39, QRL2 L19.40; QRO1 is O19.16. Sections 10.1, 10.2, 12, "How to change it", "In flux at the pin", "Terms" and "Not covered" of note 02, and section 2 of note 03, staged nothing new and are cited from M42.2 and M42.3.

The second half of Dolphin's core model and the JIT's overview, re-read at the pinned tree (`44f6a703cbf2`). The finding that matters on the Fold 7: Dolphin refuses any save state whose `STATE_VERSION` differs from its own, with no migration, and the version was 177 at the 2603 tag and 192 at 2609 (read at each tag), so the owner's NFL Street save states from the installed 2603a will not load in 2609b; only in-game memory-card saves cross the update (S19.1). Also: a game stopped while it is still booting hung Dolphin until `0436c9f6` (3 Nov 2026), which is after 2609b; and the boot log's "CPU Thread separate = Yes/No" line shows whether dual core was on.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4.2 Pause, resume, frame step | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 4.2 | QRD1 | QOD14 (background pause, slice `expert-dolphin-link17-02`) |
| 4.3 Stop and shut-down | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 4.3 | QRD2 | — |
| 6. Touching state from another thread | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 6 | QRD3 | — |
| 7. Determinism as a host switch | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 7 | QRD4 | QND16 (a determinism change clears the JIT cache) |
| 8. CoreTiming as software | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 8 | QRD5, QRD6 | QJD1–QJD4 (slice `expert-dolphin-link5`: the throttle) |
| 10.1 PointerWrap | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 10.1 | nothing new: the serialisation framework's modes; its one user-visible effect is QRD8 | — |
| 10.2 The order of the top-level pass | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 10.2 | nothing new: the order of `DoState()` blocks, emulated behaviour | — |
| 10.3 Saving and loading | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 10.3 | QRD7–QRD10 | QND8 (slice `expert-dolphin-link17-01`), S19.1 |
| 12. The emulated-behaviour directories: a map only | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 12 | nothing new: a map of emulated code, out of bounds for changes; zones in QQD2 | QMD6 |
| 13. The host interface | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 13 | QRD11 | QND6 (Android's `Run()` loop) |
| Pitfalls | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "Pitfalls" | QRD12 | — |
| How to change it | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "How to change it" | nothing new: host-side recipes; a state change bumps `STATE_VERSION` (QND8) | — |
| How to check | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "How to check" | QRD13, QRD14 | QNL3 (`top -H`) |
| In flux at the pin | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "In flux at the pin" | nothing new: the thread rework commits are QQD14 and QRD3 | — |
| Terms | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "Terms" | nothing new: definitions | — |
| Not covered | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "Not covered" | nothing new: "Nothing here was measured on the Fold 7" (as QPD7) | — |
| 1. The model in one screen | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 1 | QRD15 | QND9, QND16, QND18 |
| 2. Map | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 2 | nothing new: a file map of the JIT; `MemArenaAndroid.cpp` is in QND18 | — |
| 5. The analyser as a producer of data | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 5 | QRD16, QRD17 | QND13 (`JITFollowBranch`) |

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

None. (QND8 in slice `expert-dolphin-link17-01` was tightened from "may not" to "does not" with QRD8's tag readings.)

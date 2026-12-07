# expert/dxvk, link 14: DXVK's thread and presenter fixes, its bug taxonomy, hand-over rules, and the folder index

> **Slice:** `expert-dxvk-link14-13` · **Prefix:** `VQ` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines (as staged: 6 of 6)

These sections are mostly upstream process (recipes, checklists, the folder index); what they add for the phone is a few version facts behind C14.4's arms. DXVK 3.2 is the first release that bounds how far the game thread can run ahead of `dxvk-cs` (256 queued chunks), and the unified-memory allocation bug that DXVK 2.6's notes say hit Qualcomm's driver was introduced with 2.5's allocator and fixed in 2.6 (`866228a3`), so GameNative's 2.4.1-gplasync never had it. No contradiction with the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 10. A presenter fix | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 10 | VQD1 | — |
| 11. A CS-thread or queue-thread change | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 11 | VQD2, VQD3 | D14.16 |
| 12. What broke in 2025–2026: a taxonomy | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 12 | VQD4, VQD5, VQD6 | — |
| 13. Commit conventions, as the log shows them | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 13 | nothing new: subject prefixes, `Fixes #NNNN`, and the AI-trailer ban since `626ca91f`, staged in slice `expert-dxvk-link14-12` | D14.34 |
| 14. Checklist: before handing a DXVK patch to the owner | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 14 | nothing new: reproducer, bisect, builds (x64, x32, arm64x), a run with and without `dxvk.tilerMode = False`, no AI trailer, the owner writes and files; the chain's rule is that anything for upstream goes only from the owner, by hand | D14.34, C14.11, B14.7 |
| 15. Checklist: reviewing someone else's DXVK patch | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 15 | nothing new: a review list built from the commits in sections 3 to 12 | — |
| Invariants | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), "Invariants" | nothing new: options read once, features decided in one place, tracking, compiling patterns, no AI trailer; each staged in sibling slices | — |
| Pitfalls | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), "Pitfalls" | nothing new: half-pushed series, warm-cache testing, desktop-only testing, copying reporters' workarounds | — |
| How to change it | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), "How to change it" | nothing new: points back to the recipes | — |
| How to check | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), "How to check" | nothing new: the taxonomy's grep (its count is checked in VQD4) | — |
| In flux at the pin | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), "In flux at the pin" | nothing new: `AGENTS.md`, PR #5929, the presenter and dxbc-spirv; staged in a sibling slice | — |
| Terms | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), "Terms" | nothing new: definitions only | — |
| The files | [expert/dxvk/README](../../expert/dxvk/README.md), "The files" | nothing new: an index of files 01 to 12; its framing (x86-64 DXVK under FEX, on Turnip or Qualcomm's driver, default 2.4.1-gplasync) is held | D14.18, D15.41, D14.22 |
| Facts that hold across the folder | [expert/dxvk/README](../../expert/dxvk/README.md), "Facts that hold across the folder" | nothing new: Vulkan 1.3 with maintenance5 and 6, state cache gone in 2.7, 12_0 at most on Turnip, the dump path turning the cache off; held or staged | D14.1, D14.2, D14.19 |
| How these files were checked | [expert/dxvk/README](../../expert/dxvk/README.md), "How these files were checked" | nothing new: a second reader per file and the folder's labels; this slice's lines carry their own Checked column | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VQD1 | DXVK `efeb15ed` (11 Feb 2025, first in v2.6) removed a potential deadlock on swap-chain recreation with Reflex: the frame thread had waited for the queue worker to signal a frame before present-waiting it; since then whichever of the two finishes last signals the frame (`Presenter::signalFrame()`, `runFrameThread()`). 2.4.1 predates it; the deadlock needs Reflex, which no Adreno driver offers. (Labels: [doc]; the Adreno clause [inferred].) | [doc] | src | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 10 | link 14; no effect on the phone's default arm; upstream presenter tests do not cover Wine on Android's compositor [inferred] |
| VQD4 | Of DXVK's commits under `src/` since 1 Jan 2025 (to the pin), 228 have a fix-like subject (fix, workaround, regression, crash, race, leak, hang, derp, broken); the expert file classes 159 of them as fixes: shader translation 27, barriers and layouts 20, crashes and integers 18, render-pass ordering 17, lifetime 14, front-end semantics 14, core logic 13, driver workarounds 11, presentation 9, state comparison 8, threading 5, profiles 3. (Labels: [doc]; the classes [inferred].) | [doc] | src | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 12 | link 14; the 2025–2026 rewrites (3.0's compiler, tiler mode) are where newer DXVKs break; context for C14.4's one-change-per-session rule |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

None beyond the chain's O14.4 and O14.6.

## Corrections found

None.

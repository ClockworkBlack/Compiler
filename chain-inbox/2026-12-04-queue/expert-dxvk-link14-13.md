# expert/dxvk, link 14: DXVK's thread and presenter fixes, its bug taxonomy, hand-over rules, and the folder index

> **Slice:** `expert-dxvk-link14-13` · **Prefix:** `VQ` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 6 data lines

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
| VQD2 | DXVK `508ad04f` ("Throttle CS chunk submission", 31 Oct 2026, first in v3.2): `DxvkCsThread::dispatchChunk()` synchronises once more than `MaxQueuedCsChunks` (256, `src/dxvk/dxvk_cs.h`) chunks are queued, because the "Main thread can run away otherwise"; before 3.2 only Present's frame-latency wait (`SyncFrameLatency`) and staging-memory throttling bounded how far the game thread ran ahead of `dxvk-cs` within a frame. | [doc] | src | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 11 | link 14; refines D14.16: the 3.1.1 → 3.2 step of C14.4 also changes CS back-pressure, relevant if GTA V is CPU-bound (O14.4) |
| VQD3 | DXVK `7e03c549` (18 Oct 2026, v3.2) makes the CS thread wake every waiter (`notify_all()`), as `injectCsChunk` could hang when the immediate context waited on another thread; `736e80be` (2 Dec 2026, after 3.2, in no release) starts the submission queue's threads only after their members are initialised (#6092, a start-up race found by stress testing). | [doc] | src | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 11 | link 14; 3.1.1 can carry the CS hang, 3.2 the start-up race; a hang or crash at start on those arms is a known class |
| VQD4 | Of DXVK's commits under `src/` since 1 Jan 2025 (to the pin), 228 have a fix-like subject (fix, workaround, regression, crash, race, leak, hang, derp, broken); the expert file classes 159 of them as fixes: shader translation 27, barriers and layouts 20, crashes and integers 18, render-pass ordering 17, lifetime 14, front-end semantics 14, core logic 13, driver workarounds 11, presentation 9, state comparison 8, threading 5, profiles 3. (Labels: [doc]; the classes [inferred].) | [doc] | src | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 12 | link 14; the 2025–2026 rewrites (3.0's compiler, tiler mode) are where newer DXVKs break; context for C14.4's one-change-per-session rule |
| VQD5 | DXVK `866228a3` (24 Feb 2025, first in v2.6, "Fixes potential memory allocation issues on unified memory setups that have unique memory types for different resources") fixed memory-type selection in the allocator 2.5 introduced (`m_memTypesByPropertyFlags`, absent at v2.4.1). It is most likely the 2.5 UMA regression on Qualcomm's driver named in 2.6's notes. (Labels: [doc]; the match with the notes [inferred].) | [doc] | src | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 12 | link 14; 2.4.1-gplasync never had the bug; 2.5.x had it, which VOL3 (slice `expert-dxvk-link14-11`) avoids |
| VQD6 | Two DXVK fixes from mobile use: `0cfe0898` (28 Oct 2026, v3.2), different vertex-input states comparing equal, found "when running d3d8 traces on Android with DXVK natively compiled via clang"; `c42bd323` (23 Feb 2026, v3.0), an out-of-bounds index when a device has no sparse queue, introduced five days earlier by `9157dcc0`, so no release carried it. A staging-allocation infinite loop (`3200bb10`, fixed 5 Oct 2026) likewise lived only inside the 3.2 cycle (introduced by `d6e0e947`, 30 Sep). | [doc] | src | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), section 12 | link 14; 3.1.1 carries the vertex-input comparison bug (wrong pipelines reused), 3.2 does not; snapshot builds from inside a cycle can carry bugs no release had |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VQL1 | DXVK 3.2 differs from every earlier arm of C14.4 in CS-thread back-pressure (256 queued chunks) and in two CS and pipeline-state fixes, so a frame-time change on the 3.1.1 → 3.2 step of a CPU-bound GTA V can come from the CS path, not only from present timing (which C14.6 rules out here). Read the HUD's `cs` item in both arms. | VQD2, VQD3, VQD6, C14.4, C14.6, O14.4, S14.2 | link 14; refines O14.6's reading |
| VQL2 | Use tagged releases (or hub packages built from tags) for C14.4's arms: snapshot builds from inside a cycle carried bugs no release had (the staging loop, the sparse-queue index, the broken profile pattern). | VQD6, VOD2, C14.4 | link 14 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

None beyond the chain's O14.4 and O14.6.

## Corrections found

None.

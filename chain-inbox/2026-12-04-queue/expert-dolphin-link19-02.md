# expert/dolphin, link 19, part 2: Dolphin's pause and stop, cross-thread rules, CoreTiming, save states and the JIT's analyser

> **Slice:** `expert-dolphin-link19-02` · **Prefix:** `QR` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 10 of 17 data lines (src)

> **Folded into the chain on 6 Dec 2026:** QRD1–QRD17 are chain rows: QRD1 is D42.18, QRD2 is D42.19, QRD3 is D42.20, QRD4 is D42.21, QRD5 is D42.22, QRD6 is D42.23, QRD7 is D42.24, QRD8 is D42.25, QRD9 is D42.26, QRD10 is D42.27, QRD11 is D42.28, QRD12 is D42.29, QRD13 is D42.30, QRD14 is D42.31, QRD15 is D42.32, QRD16 is D42.33, QRD17 is D42.34; QRL1 is L42.2, QRL2 L42.3; QRO1 is O42.2. Sections 10.1, 10.2, 12, "How to change it", "In flux at the pin", "Terms" and "Not covered" of note 02, and section 2 of note 03, staged nothing new and are cited from M42.2 and M42.3.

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
| QRD1 | A pause stops Dolphin's "adjacent systems" too: `RunAdjacentSystems(false)` stops the FIFO and the sound stream; frame step waits for the video thread's queue to empty ("This hurts the performance a little") | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 4.2 | link 19 |
| QRD2 | A stop that arrived while a game was still booting overwrote the `PowerDown` state and hung Dolphin until `0436c9f6` (3 Nov 2026, "CPU: Fix quickly-stopped games hanging Dolphin") | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 4.3 | link 19: the fix is on master after the 2609 tag; whether 2609b carries it is unread [inferred: not in 2609b's hotfix list, QPD13]. Backing out of NFL Street right after launch may hang 2609b |
| QRD3 | `Core::RunOnCPUThread()` no longer waits for its job (since `201aa659`, 3 Feb 2026) but still pauses the CPU thread briefly; save and load run through it | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 6 | link 19 |
| QRD4 | Determinism is on only while a movie or NetPlay runs; a change logs "Want determinism <- true/false" (NOTICE, COMMON) and clears the JIT cache; an off-thread event while it is on logs "This is likely to cause a desync" (`Core.cpp`, `CoreTiming.cpp`) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 7 | link 19: never set in a plain NFL Street session |
| QRD5 | Dolphin runs the emulated CPU in slices of at most `MAX_SLICE_LENGTH` = 20000 cycles (`CoreTiming.cpp`); `Advance()` at each slice checks config changes, runs due events and re-sets the slice | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 8 | link 19 |
| QRD6 | `Core/SyncOnSkipIdle` defaults to true (`MainSettings.cpp`): when the CPU idles, Dolphin first flushes the GPU; Android's "Synchronize GPU Thread" maps one three-way choice onto `SyncGPU` and `SyncOnSkipIdle` | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 8; [07](../../expert/dolphin/07-android-app.md), section 8 | link 19 |
| QRD7 | Dolphin rejects a save state whose `STATE_VERSION` is not its own (`loaded_version != STATE_VERSION`, `State.cpp`); there is no migration | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 10.3 | link 19 |
| QRD8 | `STATE_VERSION` at each tag: 175 at 2512, 177 at 2603, 191 at 2606, 192 at 2609 and at the pin ("Last changed in PR 14646") | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 10.3 (read with `git show refs/tags/<tag>:Source/Core/Core/State.cpp`) | link 19: the installed 2603a (S19.1) writes 177, 2609b reads only 192 [inferred: hotfixes keep their release's version] |
| QRD9 | Save states live in `StateSaves/<GameID>.s01` to `.s10` (`NUM_STATES` 10), with `lastState.sav` as the undo backup; the buffer is sized at 110 % of the last state, then LZ4-compressed on the "Savestate Worker" thread | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 10.3 | link 19 |
| QRD10 | Loading a state is refused during NetPlay and in RetroAchievements hardcore mode, and a state from another game ID is rejected | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 10.3 | link 19 |
| QRD11 | On Android `Host_Message(WMUserJobDispatch)` sets `s_update_main_frame_event` for the `Run()` loop, and `WMUserStop` queues `Core::Stop` as a host job (`MainAndroid.cpp`) | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 13 | link 19 |
| QRD12 | An Android build (RelWithDebInfo without `FASTLOG`) compiles out debug-level logs and `DEBUG_ASSERT` | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "Pitfalls" (P8) | link 19: QRD14's line never shows in a release APK |
| QRD13 | Dolphin's boot log (type BOOT, Info): "Starting core = GameCube mode" and "CPU Thread separate = Yes" or "No" (`Core.cpp`) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "How to check" | link 19: the log line that proves dual core on in a session (QND3) |
| QRD14 | "Core can not keep up with timings! [relaxing timings by … us]" is a DEBUG-level line (`CoreTiming.cpp`) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "How to check" | link 19: not available on the phone's release build (QRD12); use the speed overlay |
| QRD15 | The expert names three things that decide Dolphin's JIT speed: whether the JIT runs at all (it can fall back to the interpreter), whether fastmem is on, and how often the code cache is cleared | [inferred] | report | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 1 | link 19: QND10, QND16, QND18 give the checks |
| QRD16 | Dolphin's analyser follows at most `BRANCH_FOLLOWING_THRESHOLD` (2) unconditional branches per block (`PPCAnalyst.cpp`); JitArm64 sets `OPTION_CONDITIONAL_CONTINUE`, `OPTION_CARRY_MERGE` and `OPTION_BRANCH_FOLLOW` (`JitArm64/Jit.cpp`) and never the branch-merge or cror-merge options Jit64 uses | [doc] | src | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 5 | link 19 |
| QRD17 | The analyser's liveness masks decide register flushes in `DoJit()`, so a wrong mask is a correctness bug; they are emulated behaviour and no place for experiments | [doc] | report | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 5 | link 19 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QRL1 | Before updating Dolphin from 2603a to 2609b for NFL Street, save in the game to the memory card; the 2603a save states (version 177) will be refused by 2609b (version 192), so a session that relies on a state must start from an in-game save | QRD7, QRD8, S19.1, QND8 | link 19: S19.1 |
| QRL2 | In 2609b, leaving NFL Street while it is still loading may hang Dolphin (fixed on master on 3 Nov); in a test, wait for the title screen before backing out, and treat a hang there as the known bug, not as a Fold 7 fault | QRD2 | link 19: O19.2 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QRO1 | Whether 2609b holds `0436c9f6` | Read 2609b's commits on GitHub (the tag's history), or a Dolphin clone with `refs/tags/2609b` | a PC | QRL2 |

## Corrections found

None. (QND8 in slice `expert-dolphin-link17-01` was tightened from "may not" to "does not" with QRD8's tag readings.)

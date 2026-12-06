# expert/dolphin, link 19 (queued under link 17, part 1): Dolphin's threads, JIT settings, fastmem, shader modes, texture cache and metrics

> **Slice:** `expert-dolphin-link17-01` · **Prefix:** `QN` · **Sections:** 17 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 8 data lines (as staged: 31 of 44) (src; 1 more at repo)

> **Folded into the chain on 6 Dec 2026:** QND1 is chain D19.88, QND2 is chain D19.89, QND3 is chain D19.90, QND4 is chain D19.91, QND5 is chain D19.92, QND7 is chain D19.93, QND9 is chain D19.94, QND10 is chain D19.95, QND11 is chain D19.96, QND12 is chain D19.97, QND13 is chain D19.98, QND14 is chain D19.99, QND15 is chain D19.100, QND16 is chain D19.101, QND17 is chain D19.102, QND18 is chain D19.103, QND19 is chain D19.104, QND20 is chain D19.105, QND21 is chain D19.106, QND24 is chain D19.107, QND26 is chain D19.108, QND27 is chain D19.109, QND28 is chain D19.110, QND29 is chain D19.111, QND30 is chain D19.112, QND31 is chain D19.113, QND32 is chain D19.114, QND33 is chain D19.115, QND34 is chain D19.116, QND35 is chain D19.117, QND36 is chain D19.118, QND37 is chain D19.119, QND38 is chain D19.120, QND39 is chain D19.121, QND40 is chain D19.122, QND41 is chain D19.122, QND42 is chain D19.123; QNL1 is L19.29, QNL2 is L19.30 (with QPL1), QNL3 is L19.31, QNO1 is O19.9; QND8 is held by D19.67 (save-state versions); QND23 was folded as D26.20 and removed at the first check as held by D19.192 and D19.193; QND22, QND25, QND43 and QND44 were not folded (recipes and a block-destroy rule with no Fold 7 bearing) and are cited from M26.1; sections 6.2, "Invariants" and "How to change it" are cited from M26.1 and M26.4. The page-table fastmem dates are folded as months only (the notes give no days). QND4's "DSP LLE thread is always on" is corrected in D19.91: the setting is on after each boot, but DSP HLE is the default, so no DSP thread runs by default. QND35's 15.1 GiB is corrected to 14.75 GiB (about 7,550 MiB budget) in D19.117. QND21's chain home is D19.106.

Dolphin's host-side machinery as it bears on running NFL Street on the Fold 7, re-read at the pinned tree (`44f6a703cbf2`). Every line belongs to link 19 (Dolphin), not to GameNative's settings link 17 that the queue guessed. The findings that matter most: on Android Dolphin runs dual core by default and turns the DSP thread on at every boot on an 8-core phone; changing any of 25 JIT settings mid-game throws away all compiled code; the JIT reserves 14 GiB of address space and up to 256 MiB of code memory; the expert note's open question on the page size is answered by the Fold 7's own reading (4,096 bytes, so the small-page fastmem path); "Prefetch Custom Textures" preloads every custom texture into a cache whose budget is about half the phone's memory, a risk on a phone that already runs short of memory; and `LogRenderTimeToFile` is the frame-time log to collect.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. Data/Sys | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 5 | QND1, QND2 | D19.55 (GN7.ini), QMD3 (configure-time copy, slice `expert-dolphin-link16`) |
| 6.2 Presets | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 6.2 | nothing new: desktop CMake presets (Ninja, Visual Studio 18 2026); no bearing on an Android build | — |
| 5. Threads at run time | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 5 | QND3–QND6 | — |
| Invariants | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "Invariants" | QND7, QND8 | — |
| 3. The CPU cores, and how one is chosen | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 3 | QND9–QND11 | — |
| 4. JitBase: options, state and the settings it watches | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 4 | QND12–QND15 | — |
| 7. Invalidation and full clears: which event clears what | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 7 | QND16, QND17 | — |
| 9. Fastmem as a host mechanism | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 9 | QND18–QND21 | — |
| Invariants | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "Invariants" | QND22 | — |
| Pitfalls | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "Pitfalls" | QND23, QND24 | — |
| How to change it | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "How to change it" | QND25 | — |
| 4. The instruction table and the interpreter fallback | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 4 | QND26, QND27 | — |
| 8.2 Compilation modes | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.2 | QND28, QND29 | D19.9 (the four modes and their numbers), S19.4 |
| 10. The texture cache as a cache | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 10 | QND30–QND33 | — |
| 13. Custom textures, assets and graphics mods | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 13 | QND34–QND37 | S19.8 (Load and Prefetch Custom Textures on), D19.53 (texture folders) |
| 15. Performance metrics and statistics | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 15 | QND38–QND42 | — |
| How to change it | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "How to change it" | QND43, QND44 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QND6 | On Android the host thread is the Java thread that calls `NativeLibrary.Run`, which loops in `Run()` of `MainAndroid.cpp` on `s_update_main_frame_event` and `Core::HostDispatchJobs()` | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 5 | link 19 |
| QND8 | `State.cpp` holds `STATE_VERSION = 192` ("Last changed in PR 14646"); every `DoState()` must read what it writes, and a change bumps the version, so save states do not cross Dolphin versions that differ in it | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), "Invariants" (I6) | link 19: a save state made in 2603a (version 177) does not load in 2609b (192, QRD8 in slice `expert-dolphin-link19-02`); use in-game saves across the update (S19.1) |
| QND22 | `JitArm64BlockCache::WriteDestroyBlock()` overwrites only a destroyed block's first instruction and queues its memory for `FreeRanges()` at the next `Jit()`, because the CPU may still run inside it | [doc] | report | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "Invariants" (I4) | link 19 |
| QND23 | "Enable Jit Block Profiling" needs `DebugModeEnabled` as well (`IsProfilingEnabled()` returns `m_enable_profiling && m_enable_debugging`); before `31ba2af9` (18 Sep 2025) the mismatch crashed at game start | [doc] | src | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "Pitfalls" (P1) | link 19 |
| QND25 | A new JIT setting goes in `MainSettings.h`/`.cpp`, a `JitBase.h` member and a `JIT_SETTINGS` pair (raising the array size in both files), then the desktop menu and Android's `BooleanSetting.kt`; exemplars `989a95a1`, `97a9c46a` (3 Apr 2026), `4aaecbb1`; tests `PageFaultTest` and `PageTableHostMappingTest` (`Source/UnitTests/Core/`) | [doc] | src | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "How to change it" | link 19 |
| QND41 | "Show Frame Times" prints the average frame time, its standard deviation and "ofs", the latest actual present time minus the intended one (`bf61c890`) | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 15 | link 19 |
| QND43 | Adding a Dolphin graphics setting: an `Info` in `GraphicsSettings.cpp`, a member read in `VideoConfig::Refresh()`, the use, the UI; a change that rebuilds something is compared in `CheckForConfigChanges()`; exemplar `fb4ff3e5` | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "How to change it" | link 19 |
| QND44 | Test a change to Dolphin's async compiler with `Settings/ShaderCompilerThreads` at 0 (synchronous fallback), 1 and −1; changing a UID struct bumps `GX_PIPELINE_UID_VERSION` (`e5eabd08`) | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "How to change it" | link 19 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `expert/dolphin/03-jit-infrastructure.md`, section 9, leaves the Fold 7's page size as a lead (`adb shell getconf PAGE_SIZE`). The phone's own doctor run of 3 Dec read 4,096 bytes (runs data RD4) and the memory-map work found 16 KB compatibility on (QBD6). Staged as QND21.

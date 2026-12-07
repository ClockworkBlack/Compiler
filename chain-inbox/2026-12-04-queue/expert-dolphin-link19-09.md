# expert/dolphin, link 19: the end of the testing note, and Dolphin in 2026: releases, the Android app's year, the JIT, video, core threads, build, security, policy and open pull requests

> **Slice:** `expert-dolphin-link19-09` · **Prefix:** `QY` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 8 of 12 data lines (as staged: 16 of 23)

These sections place every Dolphin change of 2026 against the releases, which is what the chain needs to say what the phone's 2609b has. The findings that matter: 2609b's hotfix commits are not in the clone, so anything about 2609b beyond tag 2609 rests on the release notes; the change most often remembered as "in 2609b" for this phone, the Adreno TEV workaround, is there, while the hotkey battery fix, the security wave's FIFO-log and save-state bounds and the Mali/any-vendor driver change are master-only; and `847ac88a` removed Dolphin's unused `forceMaxGpuClocks` JNI hook, so no Dolphin release has a GPU-clock control on the phone. The 2026 numbers in the note (934 non-merge commits, 583 first-parent merges, 336 commits from 2609 to the pin) check out in the clone.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How to check | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "How to check" | QYD1 | — |
| In flux at the pin | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "In flux at the pin" | QYD2 | — |
| Terms | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "Not covered" | QYD3 | — |
| 1. The model in one screen | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 1 | QYD4, QYD5 | D19.2, D19.4 (2609b and the TEV workaround; the gate covers 0x80320027) |
| 2. Map | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 2 | nothing new: an index of areas to the other notes, each staged from its own note | — |
| 3. How releases are cut, and what the clone holds | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 3 | QYD6, QYD7, QYD8 | D19.7 (2609b's date) |
| 4.1 The Android app | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.1 | QYD9, QYD10, QYD11, QYD12 | — |
| 4.3 The ARM64 JIT and the shared JIT code | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.3 | QYD13 | — |
| 4.4 Video infrastructure | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.4 | QYD14 | — |
| 4.5 The core's host-side structure | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.5 | QYD15, QYD16 | — |
| 4.6 Build system and dependencies | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.6 | QYD17 | — |
| 4.7 The desktop user interface | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.7 | nothing new: desktop Qt only, not used on the phone | — |
| 4.8 Tooling and tests | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.8 | nothing new: staged with release status in `expert-dolphin-link19-08` (QXD10, QXD17) | — |
| 4.9 The security wave | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.9 | QYD18 | — |
| 4.10 Project policy | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.10 | QYD19 | — |
| 6. Open at the pin: pull requests that show direction | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 6 | QYD20, QYD21 | D19.15 (#14819) |
| 7. Who works on what (2026, non-merge commits) | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 7 | QYD22 | — |
| Invariants | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "Invariants" | QYD23 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QYD2 | Dolphin's logging was made cheaper in November 2026 (`d02fc5f4`, `05576739`, `43c95acd`, `5c3b7f75`), `SPSCQueue` changed shape (`17d24c62`, 12 Nov 2026) and FIFO-log bounds were added (`a95137ad`); all are after tag 2609, so 2609b has none of them. | [doc] | src | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "In flux at the pin" | link 19; refines D19.7 |
| QYD3 | Nothing in the testing note was run: no test, script or profiler, on the Fold 7 or elsewhere; what the CI bots run is not in the tree. | [doc] | report | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "Not covered" | link 19; agrees with D19.31 |
| QYD5 | Dolphin in 2026 to the pin: 934 non-merge commits and 583 first-parent merges; `Source/Android/` had 132 non-merge commits, the Vulkan back end 11 and `JitArm64/` 25 (`git rev-list`, `git log` in the pinned clone). | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 1 | link 19; new: Android and video change far more often than the ARM64 JIT |
| QYD14 | Dolphin's presentation settings Rush Frame Presentation (`16260040`) and Smooth Early Presentation (`c2a1dce2`) arrived in Nov 2025 and have no Android UI entry at the pin, like `PrecisionFrameTiming`; the ARM64 texture decoder (`6103e4f5`, merge `97b33a25`, 31 Oct 2026) is master-only. | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.4 | link 19; agrees with QUD25 and QWD14 |
| QYD15 | Dolphin's thread roles changed in three steps: any non-core thread may drive start and stop (`458bb05a`, `068947e2`, merged Nov 2025); in dual core `EmuThread()` spawns the video thread and becomes the CPU thread (`6416b0a6`, in 2512); `RunOnCPUThread()` never blocks (`201aa659`, in 2603). | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.5 | link 19; agrees with QSD19 (the CPU on `s_emu_thread`) |
| QYD16 | `System::GetInstance()` appears 399 times in Dolphin's `Source/` at tag 2609 and 405 at the pin (`git grep`): the global accessor is still spreading. | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.5 | link 19; new |
| QYD17 | Dolphin's build moved to C++23 (`cc2db2ce`, in 2603) and CMake replaced the Visual Studio solution (merge `707d3c7a`, in 2609); FetchContent externals and the ALSA/PulseAudio removal (merge `89799f7b`, 28 Nov 2026) are master-only, and configure then needs network access. | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.6 | link 19; new: building a Dolphin APK from master needs the network at configure time |
| QYD18 | From June 2026 Dolphin bounded sizes and offsets read from untrusted input (GCZ, DOL and ELF loaders, NetPlay LZO and packets, NAND import, save-state LZO, restored FIFO pointers `f5438ce0`, FIFO-log updates `a95137ad`); the 2609 report counts more than ten security reports in 2026 and attributes the rise to AI-assisted scanning. `f5438ce0` and `a95137ad` are not in tag 2609. | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.9 | link 19; new: NFL Street Reborn images and save states come from a mod; 2609b lacks the latest bounds checks |
| QYD20 | Open Dolphin pull requests on 3 Dec 2026 that bear on the phone: #14819 (fixed versions for old Adreno bugs), #15076 (driver meta.json with missing fields), #14483 (an Android Vulkan crash moving from windowed to full screen), #13495 ('Sync to Host Refresh Rate', RFC), #15032 (Immediately Present XFB falls back to normal presentation when no XFB copy happened). Only titles and dates were read. | [doc] | report | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 6 | link 19; adds to D19.15 |
| QYD21 | Dolphin had 502 open pull requests on 3 Dec 2026; #12035 ('closed-loop latency control for Vulkan vsync') has been open since 6 Jul 2023. | [doc] | report | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 6 | link 19; new |
| QYD22 | Dolphin's most active 2026 authors: Jordan Woyak (205 non-merge commits), JosJuice (143), Joshua Vandaële (90); in `Source/Android/` Tom Pratt (55), Simonx22 (30), JosJuice (25); in the Vulkan back end JosJuice (3) and one each by eight others. | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 7 | link 19; new: whose commits to read for an Android or Vulkan question |
| QYD23 | A driver bug that changes Dolphin's generated shader text but no `ShaderHostConfig` bit is not part of any shader-cache file name (`GetDiskShaderCacheFileName()`); `BUG_BROKEN_TEV_COLOR_ZERO` is such a bug, so a cache made without it is reused with it until cleared (the note's inference). | [inferred] | report | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "Invariants" | link 19; adds to L19.4: after a driver A/B, delete the game's specialised caches before judging colours |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QYL1 | The 2609b release that C19.1 asks for carries the TEV workaround and the driver-version fetch, but not the master-only changes of Oct–Dec 2026 (security bounds, hotkey battery fix, cheaper logging, Mali and any-vendor drivers); none of those changes a reason to pick a development build over 2609b for NFL Street. | QYD2, QYD7, QYD11, QYD18, D19.2, C19.1, QWD6 | link 19; supports C19.1 |
| QYL3 | By Dolphin's quarterly cadence a 2612 release is due about now; it will carry the master-only changes and possibly #14819, which D19.15 and L19.19 say changes Qualcomm workarounds; a release after 2609b needs its Qualcomm entries re-read before it replaces 2609b on the phone. | QYD4, QYD20, D19.15, L19.19 | link 19; adds to C19.3 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QYO1 | What 2609b holds beyond tag 2609, by commit | Fetch tag 2609b from GitHub into the Dolphin clone (`git fetch origin tag 2609b`) and list `git log refs/tags/2609..refs/tags/2609b --oneline` | network access to GitHub | Every line here and in the other Dolphin slices that says 'not in tag 2609' for a fix the release notes might have picked |

## Corrections found

None in the source notes. The note's own section 8 (not in this slice) names hotkey battery-aware polling (`f0ef8001`) among things to watch on the phone; that commit is not in tag 2609, so the phone's 2609b polls hotkeys every 5 ms (QWD6 in `expert-dolphin-link19-07`).

# expert/dolphin, link 19: the end of the 2026 note, the recipes for host-side changes, and the folder's index

> **Slice:** `expert-dolphin-link19-10` · **Prefix:** `QZ` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 17 of 21 data lines

These sections close the Dolphin folder: the pitfalls and checks of the 2026 note, the recipe note's rules for helping with a Dolphin change, and the facts the index says hold across the folder. Two things in them matter on the phone: `EmulationActivity` declares no `configChanges`, so every fold or unfold of the Fold 7 recreates the emulation screen, and the frame-time log Dolphin writes is `render_times.txt`, not the `render_time.txt` its settings name. One date in the 2026 note's "In flux" list is off by two days.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Pitfalls | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "Pitfalls" | QZD1, QZD2 | — |
| How to check | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "How to check" | nothing new: `git` commands for release membership, used for the release checks in `expert-dolphin-link19-03` to `-09` | — |
| In flux at the pin | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "In flux at the pin" | QZD3, QZD4 | — |
| Terms | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "Not covered" | QZD5 | D19.31 (no Fold 7 run) |
| 1. The model in one screen | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 1 | QZD6, QZD7 | — |
| 3.4 An Android lifecycle fix | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.4 | QZD8, QZD9, QZD10 | — |
| 3.5 An Android storage or file-access fix | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.5 | QZD11, QZD12 | — |
| 3.7 A unit test for a host-side utility | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.7 | QZD13, QZD14 | — |
| 5. Checklist before handing an AI-assisted change to the owner | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 5 | QZD15 | — |
| Invariants | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "Invariants" | QZD16 | D19.14 (Qualcomm workaround entries) |
| Pitfalls | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "Pitfalls" | nothing new: each pitfall restates a lesson staged here (QZD10, QZD11, QZD12, QZD14, QZD15) or in `expert-dolphin-link19-06` | — |
| How to change it | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "How to change it" | nothing new: a method, no data | — |
| How to check | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "How to check" | nothing new: `git`, `Tools/lint.sh` and `cmake` commands; the lint behaviour is QZD15 | — |
| In flux at the pin | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "In flux at the pin" | QZD17 | — |
| Terms | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "Not covered" | QZD18 | — |
| Facts that hold across the folder | [expert/dolphin/README](../../expert/dolphin/README.md), "Facts that hold across the folder" | QZD19, QZD20 | — |
| How these files were checked | [expert/dolphin/README](../../expert/dolphin/README.md), "How these files were checked" | QZD21 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QZD1 | A Dolphin commit's author date does not give its release: `4602199f` (Contributing.md's LLM policy) was written on 8 Mar 2026, before tag 2603, but its first release is 2606; release membership must come from `git merge-base --is-ancestor` or `git tag --contains`. | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "Pitfalls" | link 19; the method behind every "in tag 2609" line in the Dolphin slices |
| QZD2 | Dolphin's `847ac88a` ('Android: Allow custom drivers regardless of GPU vendor') only deletes code: 77 lines out of `GpuDriverHelper.kt`, `GpuDriver.cpp` and `VulkanLoader.cpp`; for Adreno it changes nothing but the removal of the unused clock hook. | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "Pitfalls" | link 19; agrees with QYD10 |
| QZD3 | Merge dates in the Dolphin clone: `847ac88a` by `6b78bcf3` on 2 Dec 2026, the day before the pin; `5e03c37c` (the Android menu hotkey) by `1c5badad` on 29 Nov 2026, four days before it; `4fb368cf` (draw calls split into commit and render steps) by `d182533d` on 1 Nov; `44a1e006` (Jit64 register cache) on 25 Nov; `19018c42` (cubeb update, with `126e725e` 'CMake: Set up FetchContent for Externals') on 15 Nov. None is in tag 2609. | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "In flux at the pin" | link 19; corrects the note's 'six days before' for `5e03c37c` |
| QZD4 | Dolphin's security fixes went on after the pin: pull request #15083 ('Netplay: zero-initialize packet-relay structs') was opened on 3 Dec 2026; three bounds fixes merged in November 2026. | [doc] | report | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "In flux at the pin" | link 19; adds to QYD18 |
| QZD5 | The 2026 note read no hotfix diff and no open pull request's diff, and measured nothing on the phone. | [doc] | report | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "Not covered" | link 19; agrees with D19.31 and QYO1 |
| QZD6 | Dolphin's `AGENTS.md` at the pin: 'We accept contributions from humans, not from AI agents. Pull requests submitted by AI agents are not accepted and will be closed'; AI agents must not change emulated-console behaviour and 'must include 🤖 in every pull request title and commit message'. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 1 | link 19; adds to link 4: a Claude session may prepare a host-side Dolphin patch for the owner but never submit it |
| QZD7 | Dolphin's `Contributing.md`: 'If a non-trivial part of your contribution is generated using AI, you need to disclose which parts are generated', and no use of LLMs 'to make changes related to the behavior of the emulated console or … to obtain information related to the console'. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 1 | link 19; adds to link 4 |
| QZD8 | Since `c3be0495` (first in 2509) Dolphin for Android always pauses when the app goes to the background: `EmulationFragment.onPause()` overrides the RetroAchievements pause restriction, while a pause from the in-game menu still obeys it. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.4 | link 19; new: switching apps on the Fold 7 pauses NFL Street, which 2609b has |
| QZD9 | `480968f0` (in tag 2609) stops `EmulationFragment` from restoring its temporary save state while NetPlay is launching; its message says that after process death the game resumes single-player and that NetPlay drifts further out of sync with each rotation. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.4 | link 19; new |
| QZD10 | Dolphin's `AndroidManifest.xml` declares `EmulationActivity` with no `android:configChanges`, so a rotation or a fold recreates the activity and reruns its restore path. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.4 | link 19; new: folding or unfolding the Fold 7 mid-game recreates Dolphin's emulation screen |
| QZD11 | `b1e360e1` (first in tag 2609, so in 2609b) repaired a crash loading NFC figures: `GetContent()` URIs did not grant the write access the native `r+b` open needs; the fix returned to `OpenDocument()` and replaced a `!!` with a check and a toast. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.5 | link 19; new |
| QZD12 | Since `9883235c` (first in 2512) `DirectIOFile` refuses to create a file on a `content://` path (`ASSERT_MSG` 'DirectIOFile doesn't support creating SAF files', then failure); files under the Storage Access Framework are created by the system picker. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.5 | link 19; new: a Dolphin user folder on shared storage must have its files made by the picker |
| QZD13 | Every Dolphin unit test is an OBJECT library linked into one `tests` executable by `add_dolphin_test()`; the `unittests` target builds it and runs `ctest --output-on-failure` (`Source/UnitTests/CMakeLists.txt`). | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.7 | link 19; agrees with QYD1 |
| QZD14 | The recipe's test exemplars by release: `46369ef1` (AtomicMutex, SpinMutex) first in 2512, `1d9e4751` (TransferableSharedMutex) first in 2603, `17d24c62` (SPSCQueue) and `3c72f4d5` (a test made independent) master-only; the Visual Studio files a pre-2026 example names were removed by `707d3c7a` (in 2609). | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.7 | link 19; new |
| QZD15 | Dolphin requires clang-format 19.1 (`Contributing.md`); `Tools/lint.sh` refuses another major version without `--force` and by default checks the staged changes (`--cached`); Kotlin is not linted and follows Android Studio's official Kotlin style. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 5 | link 19; new |
| QZD16 | In `VulkanContext::Create()` Dolphin calls `InitDriverDetails()` (which calls `DriverDetails::Init()`) before `CreateDevice()`, which calls `SelectDeviceExtensions()`; so a workaround gate may decide which device extensions are enabled. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "Invariants" | link 19; adds to D19.14: a Qualcomm entry can switch off a Vulkan extension on the Fold 7 at device creation |
| QZD17 | No commit message in the pinned Dolphin clone contains 🤖 (`git log --format=%s`: 0); `AGENTS.md` was three weeks old at the pin. | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "In flux at the pin" | link 19; new |
| QZD18 | None of the recipe note's commands was run on the owner's Chromebook. | [doc] | report | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), "Not covered" | link 19; new |
| QZD19 | Dolphin's Android native code is built `RelWithDebInfo` (`build.gradle.kts`), and debug-level log lines exist only with `_DEBUG` or `DEBUGFAST` (`Common/Logging/Log.h`), so the Android release writes no debug-level log lines. | [doc] | src | [expert/dolphin/README](../../expert/dolphin/README.md), "Facts that hold across the folder" | link 19; new: a Dolphin log from the phone carries Info level at most |
| QZD20 | Dolphin's 'Log Render Time to File' setting says it writes `User/Logs/render_time.txt` (Android `strings.xml`, desktop `AdvancedWidget.cpp`), but the tracker writes `render_times.txt` (`VideoCommon/PerformanceMetrics.h`). | [doc] | src | [expert/dolphin/README](../../expert/dolphin/README.md), "Facts that hold across the folder" | link 19; new: the file to pull from the phone for NFL Street frame times |
| QZD21 | Each Dolphin note was written from the pinned tree and checked claim by claim by a second reader; note 11 had a second full pass; unread statements carry a label. | [doc] | report | [expert/dolphin/README](../../expert/dolphin/README.md), "How these files were checked" | link 19; new |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QZL1 | A first NFL Street session on the Fold 7 should fold and unfold once right after the game starts, and once mid-game: each recreates Dolphin's emulation screen, and the restore path behind it has broken before. | QZD9, QZD10, D19.31 | link 19; adds to O19.1 (the first run) |
| QZL2 | A frame-time log from Dolphin on the phone is `User/Logs/render_times.txt`; a kit step that pulls `render_time.txt`, as the setting's text says, would find nothing. | QZD20 | link 19; for any future `f7 nfl` measuring step |
| QZL3 | A Dolphin change prepared in this project is the owner's to submit, with 🤖 in each commit subject and a list of the generated parts; a session never opens the pull request. | QZD6, QZD7, QZD15 | link 19; adds to link 4 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QZO1 | Whether Dolphin 2609b keeps NFL Street running smoothly through a fold and an unfold on the Fold 7 | During the first session, fold and unfold once after boot and once in a game, and note any restart, black screen or lost state | the phone, Dolphin 2609b, NFL Street Reborn | Whether to play NFL Street only in one posture |

## Corrections found

- QZD3: [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), "In flux at the pin", says `5e03c37c` merged "six days before" the pin; its merge `1c5badad` is dated 29 Nov 2026, four days before the pin (3 Dec).

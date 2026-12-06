# expert/dolphin, link 19, part 1: Dolphin's tree, build, contribution rules and boot sequence

> **Slice:** `expert-dolphin-link19-01` · **Prefix:** `QQ` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 12 of 18) (src)

> **Folded into the chain on 6 Dec 2026:** QQD2–QQD18 are chain D42 rows: QQD2 is D19.149, QQD3 is D19.150, QQD4 is D19.151, QQD5 is D19.152, QQD6 is D19.153, QQD7 is D19.154, QQD8 is D19.155, QQD9 is D19.156, QQD10 is D19.157, QQD11 is D19.158, QQD12 is D19.159, QQD13 is D19.160, QQD14 is D19.161, QQD15 is D19.162, QQD16 is D19.163, QQD17 is D19.164, QQD18 is D19.165; QQL1 is L19.38; QQO1 is O19.15 (corrected on 6 Dec against the Dolphin clone: the 20 ms latency figure does not apply to OpenSL ES, so the chain row drops it). QQD1 (one CMake, C++23, YYMM names) staged nothing new and is cited from M42.1; sections 2, 8, "How to change it", "In flux at the pin", "Terms" and "Not covered" of note 01 are cited from M42.1, and sections 2, 10.1, 10.2, 12 and the closing sections of note 02 from M42.2.

Dolphin's tree, build and rules, and the first half of its core model, re-read at the pinned tree (`44f6a703cbf2`, `2609-336`). Little here bears on the Fold 7 directly; what does: Dolphin's Android audio never uses AAudio (the cubeb build forces it off because Dolphin targets Android 7.0, so sound goes through OpenSL ES), a debug APK is a separate app with its own user folder and settings, and the pinned clone holds no 2609a or 2609b tag because hotfixes are tagged on release-prep branches, so "read at 2609b" needs a fetch of that tag. The thread that boots a game becomes Dolphin's CPU thread (since `6416b0a6`, 25 Oct 2025), so the thread names on the phone are "CPU thread" and "Video thread".

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. The model in one screen | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 1 | QQD1 | QMD1, QMD2 (slice `expert-dolphin-link16`) |
| 2. Map | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 2 | nothing new: a directory map of the tree | — |
| 3. The zone table: which library is on which side | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 3 | QQD2 | QMD6 (no AI-written emulated-behaviour code) |
| 4. Externals | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 4 | QQD3, QQD4 | QID5 (slice `expert-dolphin-link4`: `Externals/licenses.md`), D19.35 (libadrenotools commit) |
| 6.1 CMake: requirements and the options that matter | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 6.1 | QQD5 | — |
| 6.3 Android through Gradle | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 6.3 | QQD6, QQD7 | QMD2, QMD4, QMD7, QMD10, QMD13 (slice `expert-dolphin-link16`), QND20 (flexible page sizes) |
| 7. The legal rules, and what they mean in practice | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 7 | QQD8 | QPD17, QPD19 (slice `expert-dolphin-link17-03`) |
| 8. Coding style | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 8 | nothing new: clang-format 19 and naming rules, held as QMD1 | QMD1 |
| 9. Pull requests, commit messages and releases | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 9 | QQD9, QQD10 | D19.7 (2609b's date) |
| Pitfalls | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Pitfalls" | QQD11 | — |
| How to change it | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "How to change it" | nothing new: where to add a CMake option, an external or an Android build setting (`aeb3fec0`, held as QMD7) | QMD7 |
| How to check | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "How to check" | QQD12 | — |
| In flux at the pin | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "In flux at the pin" | nothing new for Android: ALSA and PulseAudio removal is desktop; the AI rules are QPD17 | — |
| Terms | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Terms" | nothing new: definitions | — |
| Not covered | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Not covered" | nothing new: the desktop front ends, wiki build pages and history before 2024 | — |
| 1. The model in one screen | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 1 | QQD13, QQD14 | QND5, QND8 (slice `expert-dolphin-link17-01`) |
| 2. Map | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 2 | nothing new: a file map of the core | — |
| 3. Core::System and what it owns | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 3 | QQD15 | QND7 (boot-time copies) |
| 4.1 Boot sequence | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 4.1 | QQD16–QQD18 | QND10 (boot in interpreter mode) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QQD1 | Dolphin builds every platform from one root `CMakeLists.txt`; on Android Gradle calls it and packages `libmain.so`. C++23; releases are named YYMM with a letter for a hotfix | [doc] | report | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 1 | link 19 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QQO1 | Dolphin's audio on the Fold 7 through OpenSL ES at the default `AudioBufferSize` of 80 ms (the Mixer reads it); the default `AudioLatency` of 20 ms is read only by the OpenAL and WASAPI streams, not by `OpenSLESStream.cpp`, so it does not apply | Play NFL Street with Show Speed on and listen for crackle; `adb shell dumpsys media.audio_flinger` during play shows the track's buffer | phone | whether `AudioBufferSize` needs changing in GN7E69.ini |

## Corrections found

None.

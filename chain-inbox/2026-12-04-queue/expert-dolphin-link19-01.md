# expert/dolphin, link 19, part 1: Dolphin's tree, build, contribution rules and boot sequence

> **Slice:** `expert-dolphin-link19-01` · **Prefix:** `QQ` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 12 of 18 data lines (src)

> **Folded into the chain on 6 Dec 2026:** QQD2–QQD18 are chain D42 rows: QQD2 is D42.1, QQD3 is D42.2, QQD4 is D42.3, QQD5 is D42.4, QQD6 is D42.5, QQD7 is D42.6, QQD8 is D42.7, QQD9 is D42.8, QQD10 is D42.9, QQD11 is D42.10, QQD12 is D42.11, QQD13 is D42.12, QQD14 is D42.13, QQD15 is D42.14, QQD16 is D42.15, QQD17 is D42.16, QQD18 is D42.17; QQL1 is L42.1; QQO1 is O42.1 (corrected on 6 Dec against the Dolphin clone: the 20 ms latency figure does not apply to OpenSL ES, so the chain row drops it). QQD1 (one CMake, C++23, YYMM names) staged nothing new and is cited from M42.1; sections 2, 8, "How to change it", "In flux at the pin", "Terms" and "Not covered" of note 01 are cited from M42.1, and sections 2, 10.1, 10.2, 12 and the closing sections of note 02 from M42.2.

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
| QQD2 | The expert zone table splits Dolphin into host-side code (Vulkan and OpenGL back ends, AudioCommon, InputCommon, UICommon, the Android app, config) and emulated behaviour (`HW/`, `IOS/`, `PowerPC/` including the JIT infrastructure, DSP, HLE, Boot); `MemTools.cpp` counts as emulated | [inferred] | report | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 3 | link 19: a Dolphin fault on the Fold 7 in the JIT or the DSP is diagnose-only for a session |
| QQD3 | `.gitmodules` lists 33 submodules (libadrenotools among them); the pinned clone has none checked out | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 4 | link 19: QOD6 |
| QQD4 | Dolphin's cubeb is fetched at configure time and built with `USE_AAUDIO` forced off ("Requires Android >= 8.0 and we target 7.0", `Externals/cubeb/CMakeLists.txt`); the Android default sound back end is OpenSL ES | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 4 | link 19: on the Fold 7 Dolphin's audio never takes AAudio's low-latency path; with QJD11 |
| QQD5 | The arm64 build adds `-march=armv8-a+crc` (the CRC32 texture hash, QND30); `ENABLE_SDL` defaults off on Android and `USE_DISCORD_PRESENCE` is forced to 0; `USE_UPNP` is on | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 6.1 | link 19 |
| QQD6 | Dolphin's Android build at the pin: `compileSdk` and `targetSdk` 37, NDK `30.0.15729638`, `jniLibs.useLegacyPackaging = true` (`build.gradle.kts`) | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 6.3 | link 19: targetSdk 37 is above the Fold 7's Android 16 (SDK 36); the app still installs (minSdk 24, QMD13) |
| QQD7 | The debug build type adds `.debug` to the application id (`org.dolphinemu.dolphinemu.debug`, label "Dolphin Debug"), so it installs beside the release app with its own external files folder, user folder and settings [inferred for the folders] | [doc] | report | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 6.3 and "Pitfalls" (P7) | link 19: the kit's NFL Street push (B19.1) targets `org.dolphinemu.dolphinemu`; a debug build needs its own push |
| QQD8 | Dolphin's AI rules came in two commits: `Contributing.md`'s generative-AI section (`4602199f`, 8 Mar 2026) and `AGENTS.md` (`46db2fde`, 9 Nov 2026, "Add AGENTS.md.") | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 7 | link 19: QPD17 gives the merge |
| QQD9 | At the pin `CMake/ScmRevGen.cmake` says `DOLPHIN_VERSION_MAJOR` "2609", `MINOR` "0"; the clone's tags run 2407 to 2609 with 2503a and 2506a, and no 2603a, 2606a, 2609a or 2609b: hotfix tags are made on release-prep branches | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 9 | link 19: any "read at 2609b" claim (D19.9, D19.10, D19.13) needs that tag fetched; QOO1, QPO1 |
| QQD10 | GitHub's tags page (read 3 Dec 2026 by the expert) dates 2609a 8 Oct 2026 and 2609b 8 Nov 2026 ("Second hotfix for 2609") | [doc] | report | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 9 | link 19: matches D19.7 (8 Nov in UTC) |
| QQD11 | Some Dolphin tag names are also valid abbreviated hashes, so `git log 2609` warns "refname is ambiguous"; use `refs/tags/2609` | [doc] | report | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Pitfalls" (P4) | link 19: for QOO1 and QPO1 |
| QQD12 | Dolphin's C++ unit tests run on a phone with `Tools/run-unit-tests-android.sh`, which pushes each test binary to `/data/local/tmp/dolphin-emu-tests` over adb | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "How to check" | link 19: a way to run `PageFaultTest` on the Fold 7 without root [inferred] |
| QQD13 | `Core::State` has five values (`Uninitialized`, `Paused`, `Running`, `Stopping`, `Starting`); config callbacks may run on any thread; Dolphin's save state is one LZ4-compressed buffer versioned by `STATE_VERSION` | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 1 | link 19 |
| QQD14 | Since `6416b0a6` (25 Oct 2025) the emulation thread spawns the video thread in dual core and becomes the CPU thread itself; it starts as "Emuthread - Starting" and renames itself "CPU thread" (dual core) or "CPU-GPU thread" (single core) (`Core.cpp`) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 1 | link 19: the names to find in `top -H` (QNL3) |
| QQD15 | `System::Initialize()` copies `MAIN_CPU_THREAD`, `MAIN_MMU`, `MAIN_PAUSE_ON_PANIC` and the memory size at boot; `PerformanceMetrics` moved into `System` in `f9c3f06f` (14 Mar 2026) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 3 | link 19: QND7 |
| QQD16 | `Core::Init()` repopulates the back-end info "in case a GameINI overrides the video backend setting" before starting the emulation thread | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 4.1 | link 19: confirms D19.17's mechanism at master |
| QQD17 | Boot order on the emulation thread: config check, controllers, movie, sound stream, `HW::Init()`, video (the video thread starts the back end and the emulation thread waits for it), DSP, boot in interpreter mode, then the JIT per `MAIN_CPU_CORE`, then the CPU loop; the fault handler is installed at `CpuThread()` start | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 4.1 | link 19 |
| QQD18 | Each start-up step holds a `Common::ScopeGuard`, so shut-down runs in reverse order and a failed boot unwinds only what started; `BootManager::RestoreConfig()` runs only after the hardware has shut down | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 4.1 | link 19 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QQL1 | Several chain lines read Dolphin "at 2609b" (D19.9, D19.10, D19.13); the expert clone cannot show 2609b, since its hotfix tags live on release-prep branches. Those lines rest on the Adreno 830 report's own reading, not on the expert pin, and any new 2609b claim needs `refs/tags/2609b` fetched into a separate clone | QQD9, QQD11, D19.7 | link 19 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QQO1 | Dolphin's audio on the Fold 7 through OpenSL ES at the default `AudioBufferSize` of 80 ms (the Mixer reads it); the default `AudioLatency` of 20 ms is read only by the OpenAL and WASAPI streams, not by `OpenSLESStream.cpp`, so it does not apply | Play NFL Street with Show Speed on and listen for crackle; `adb shell dumpsys media.audio_flinger` during play shows the track's buffer | phone | whether `AudioBufferSize` needs changing in GN7E69.ini |

## Corrections found

None.

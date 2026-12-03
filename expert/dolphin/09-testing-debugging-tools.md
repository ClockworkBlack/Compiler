# Testing, debugging and tools: unit tests, logs, recorders, profilers, and finding a host-side fault on a phone

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** running or adding a unit test; reading a Dolphin log on desktop or from an Android phone; a game stutters, runs slowly, crashes or shows wrong graphics on the Fold 7 and the layer at fault is not yet known; profiling the JIT or the video back end; bisecting between development builds; writing a bug report.
> **Read first:** [01](01-tree-build-contributing.md) (the build), [07](07-android-app.md) (the Android app). For the statistics overlay, [05](05-videocommon.md#15-performance-metrics-and-statistics).
> **Covers:** `Source/UnitTests/`, `Tools/`, `Contributing.md`, `Readme.md`, `Source/Core/Common/Logging/`, `Source/Core/Core/FifoPlayer/`, `Source/Core/Core/Movie.h`, `Source/Core/Core/Debugger/`, `Source/Core/DolphinQt/Debugger/`, `Source/Core/Core/PowerPC/GDBStub.cpp`, `Source/Core/Common/JitRegister.cpp`, `Source/Core/Core/PowerPC/JitInterface.cpp`, `Source/Core/VideoCommon/PerformanceMetrics.h`, `Source/Core/VideoCommon/FrameDumper.cpp`, `Source/Core/DolphinTool/`, `Source/DSPTool/`, `CMake/ScmRevGen.cmake`, `Source/Android/app/build.gradle.kts`.

**Which side each area is on.** The test harness, CI and lint, the logging machinery, the recorders and players as programs, the debugger and GDB stub as interfaces, every profiler and dumper, the tools, and the fault-finding method are **host-side**: an AI may help a human, who discloses it. The *content* of the tests under `Source/UnitTests/Core/DSP/`, `Source/UnitTests/Core/PowerPC/`, `Source/UnitTests/Core/IOS/`, `Source/UnitTests/VideoCommon/` and `MMIOTest.cpp` encodes how the console behaves: that is **emulated behaviour**. An AI may read it to diagnose and does not write or change it. What the debugger *shows* (registers, threads, memory) is emulated state; this file names the features only.

## 1. The model in one screen

```
 Unit tests    one gtest executable "tests" (EXCLUDE_FROM_ALL), built from OBJECT libraries
               declared with add_dolphin_test(); target "unittests" builds it and runs ctest.
               Android: the Gradle build is meant to compile it (section 5, a lead);
               Tools/run-unit-tests-android.sh runs it over adb.
 Checks        Tools/lint.sh (clang-format 19.1 on Source/**/*.cpp|h|mm, end-of-file newline,
               Java via Android Studio's format.sh). No CI configuration is in the tree.
 Logs          LogManager -> listeners: file (User/Logs/dolphin.log), console (logcat tag
               "Dolphinemu" on Android), log window (Qt). Each log type is off by default;
               verbosity defaults to notice; debug level exists only in _DEBUG / FASTLOG builds.
 Recorders     FIFO recorder -> .dff (graphics commands + memory); FIFO player boots a .dff.
               Movie -> .dtm (input). Both are host-side programs that carry emulated data.
 Debugger      Core/Debugger (back end) + DolphinQt/Debugger (widgets); GDB stub over TCP or a
               Unix socket. Desktop only for the widgets.
 Performance   statistics overlay; render_times.txt / vblank_times.txt; JIT block profiling
               (dump to Dump/Debug/JitBlocks/<id>.txt, Android has a button); perf map
               (perf-<pid>.map); Vulkan validation; frame dumps (desktop, FFmpeg).
 Versions      git describe: <tag>-<commits since tag>. Android versionCode = 2 x first-parent
               commit count, +1 when HEAD is not exactly a tag.
```

A reader who stops here: run tests with the `unittests` target, read Android logs with `adb logcat -s Dolphinemu`, turn on the specific log type you need in Settings › Config › Log, and isolate a phone problem one layer at a time with section 13.

## 2. Map

| Path | What lives there | Start at |
|---|---|---|
| `Source/UnitTests/CMakeLists.txt` | The `tests` executable, the `unittests` target, `add_dolphin_test` | the macro |
| `Source/UnitTests/UnitTestsMain.cpp` | `main()`, `TestMsgHandler` | `main` |
| `Source/UnitTests/StubHost.cpp` | Empty `Host_*` callbacks for a test binary | `Host_Message` |
| `Source/UnitTests/Core/StubJit.h` | `StubJit`, `StubBlockCache` for tests that need a JIT object | `StubJit` |
| `Tools/run-unit-tests-android.sh` | Pushes and runs test binaries over adb | the loop |
| `Tools/lint.sh` | Pre-commit style check | whole script |
| `Contributing.md` | clang-format version, the hook, the clean filter | "clang-format" |
| `Source/Core/Common/Logging/Log.h` | `LogType`, `LogLevel`, `MAX_EFFECTIVE_LOGLEVEL`, the `INFO_LOG_FMT` family of macros | `GENERIC_LOG_FMT` |
| `Source/Core/Common/Logging/LogManager.cpp` | Short names, listeners, the `[Options]` keys | `LogManager::LogManager` |
| `Source/Core/Common/Logging/ConsoleListenerDroid.cpp` | Android console listener → logcat | `ConsoleListener::Log` |
| `Source/Core/Core/FifoPlayer/` | `FifoRecorder`, `FifoPlayer`, `FifoDataFile` | `FifoPlayer::Open` |
| `Source/Core/Core/Movie.h` | `MovieManager`, `DTMHeader` | `MovieManager::PlayInput` |
| `Source/Core/Core/Debugger/` | Debugger back end | `PPCDebugInterface.h` |
| `Source/Core/DolphinQt/Debugger/` | Debugger widgets | `CodeWidget.cpp` |
| `Source/Core/Core/PowerPC/GDBStub.cpp` | GDB remote protocol server | `GDBStub::Init` |
| `Source/Core/Common/JitRegister.cpp` | perf map and VTune registration | `Common::JitRegister::Init` |
| `Source/Core/Core/PowerPC/JitInterface.cpp` | `JitInterface::JitBlockLogDump` | that function |
| `Source/Core/VideoCommon/PerformanceMetrics.h` | Frame and VBlank trackers | `PerformanceMetrics` |
| `Source/Core/VideoCommon/FrameDumper.cpp` | Frame dump (video or images) | `FrameDumper::IsFrameDumping` |
| `Source/Core/DolphinTool/` | `dolphin-tool` command-line program | `ToolMain.cpp` |
| `Source/DSPTool/DSPTool.cpp` | DSP assembler and disassembler | the usage text |
| `CMake/ScmRevGen.cmake` | Version strings from git | `DOLPHIN_WC_DESCRIBE` |

## 3. The unit test harness (host-side)

**One executable, not many.** `Source/UnitTests/CMakeLists.txt` adds a single executable `tests` with `EXCLUDE_FROM_ALL`, built from `UnitTestsMain.cpp` and `StubHost.cpp` and linked with `gtest::gtest`, `core` and `uicommon`. Each `add_dolphin_test(name sources...)` creates an `OBJECT` library and links it into `tests`; it does not make a separate binary. `add_test(NAME tests COMMAND tests)` registers the whole executable as one ctest test.

**Two targets.** `tests` builds the executable. `unittests` is a custom target that depends on `tests` and runs `${CMAKE_CTEST_COMMAND} --output-on-failure` as a post-build step. Because `tests` is excluded from `all`, a plain build does not compile any test [inferred from `EXCLUDE_FROM_ALL`].

**Output and data.** The runtime output directory gets `/Tests` appended, and a post-build step on `tests` removes and re-copies `Data/Sys` into `<output>/Tests/Sys`. Tests that load files from Sys find them there; a stale Sys from an older build is replaced on every build of `tests`.

**The switch and the framework.** `ENABLE_TESTS` defaults to ON in the root `CMakeLists.txt`. gtest comes from the system through `dolphin_find_optional_system_library_pkgconfig` or from `Externals/gtest`.

**Panic alerts fail the test.** `UnitTestsMain.cpp` registers `TestMsgHandler` with `Common::RegisterMsgAlertHandler`. The handler prints the text, calls `ADD_FAILURE()` and returns true, so any `PanicAlertFmt` or failed `ASSERT` reached during a test marks the current test failed and answers yes to the question instead of blocking.

**Architecture-dependent content.** `Source/UnitTests/Common/CMakeLists.txt` adds `x64EmitterTest` only under `_M_X86_64` and `Arm64EmitterTest` only under `_M_ARM_64`. `Source/UnitTests/Core/CMakeLists.txt` builds `PowerPCTest` from the `Source/UnitTests/Core/PowerPC/Jit64Common/` sources on x86-64, from the `Source/UnitTests/Core/PowerPC/JitArm64/` sources on Arm64, and from `DivUtilsTest.cpp` and `PageTableHostMappingTest.cpp` alone elsewhere. So a run on the phone tests the Arm64 emitter and the JitArm64 helpers; a run on an x86-64 desktop does not touch them.

**State per test.** Tests that need a running core build it themselves. `CoreTimingTest.cpp`'s `ScopeInit` creates a temporary user directory (`File::CreateTempDir`, `UICommon::SetUserDirectory`), declares the CPU thread, initialises `Config`, `SConfig`, `PowerPC` with the interpreter and `CoreTiming`, and shuts them down in reverse order. `FileSystemTest.cpp`, `SkylandersTest.cpp` and `FileUtilTest.cpp` also use temporary directories.

## 4. What each test directory covers

| Directory / file | Covers | Side |
|---|---|---|
| `Source/UnitTests/Common/` | Bit utilities (`BitFieldTest.cpp`, `BitSetTest.cpp`, `BitUtilsTest.cpp`), containers and threads (`SPSCQueueTest.cpp`, `FixedSizeQueueTest.cpp`, `WorkQueueThreadTest.cpp`, `BlockingLoopTest.cpp`, `MutexTest.cpp`, `EventTest.cpp`, `FlagTest.cpp`, `BusyLoopTest.cpp`), strings and files (`StringUtilTest.cpp`, `FileUtilTest.cpp`, `NandPathsTest.cpp`), maths (`MathUtilTest.cpp`, `FloatUtilsTest.cpp`, `SwapTest.cpp`), `Source/UnitTests/Common/Crypto/`, the host code emitters (`x64EmitterTest.cpp`, `Arm64EmitterTest.cpp`), `AssemblerTest.cpp`, `CWDemanglerTest.cpp`, `SettingsHandlerTest.cpp`, `LazyMemoryRegionBitSetTest.cpp` | host-side; `AssemblerTest.cpp` assembles guest code, so its expected outputs are emulated behaviour [inferred] |
| `Source/UnitTests/Core/CoreTimingTest.cpp` | The event scheduler as software: order, shared slots, lateness, chaining | host-side mechanism ([02](02-core-threads-timing-state.md#8-coretiming-as-software)) |
| `Source/UnitTests/Core/PageFaultTest.cpp` | Host page-fault handling cost | host-side |
| `Source/UnitTests/Core/PatchAllowlistTest.cpp` | The RetroAchievements patch allowlist file in Sys | host-side |
| `Source/UnitTests/Core/MMIOTest.cpp` | The MMIO handler framework | emulated behaviour |
| `Source/UnitTests/Core/DSP/` | DSP accelerator, assembler round trips (`DSPTestText.cpp`, `HermesText.cpp` and their binaries) | emulated behaviour |
| `Source/UnitTests/Core/IOS/` | `Source/UnitTests/Core/IOS/ES/FormatsTest.cpp`, `Source/UnitTests/Core/IOS/FS/FileSystemTest.cpp`, `Source/UnitTests/Core/IOS/USB/SkylandersTest.cpp` | emulated behaviour |
| `Source/UnitTests/Core/PowerPC/` | `DivUtilsTest.cpp`, `PageTableHostMappingTest.cpp`, the per-JIT `Fres.cpp`, `Frsqrte.cpp`, conversion tests, `FPRF.cpp`, `MovI2R.cpp`; `TestValues.h` | emulated behaviour for the expected values; `MovI2R.cpp` tests a host emitter helper [inferred from the name] |
| `Source/UnitTests/VideoCommon/TextureDecoderTest.cpp` | Compares `TexDecoder_Decode` (per-ISA implementations) against `TexDecoder_DecodeTexel` [log: `d57e2686`] | the comparison is host-side; the decoded formats are emulated behaviour |
| `Source/UnitTests/VideoCommon/VertexLoaderTest.cpp` | Vertex loader UIDs and loaders | emulated behaviour |

There are no Kotlin unit or instrumented tests: `Source/Android/app/src/` holds only main/, although `build.gradle.kts` sets `testInstrumentationRunner`. The `benchmark` module holds `BaselineProfileGenerator.kt` and `StartupBenchmarks.kt` ([07](07-android-app.md)).

## 5. Running the tests

**Desktop.** From a configured CMake build directory, build the target `unittests`: it builds `tests` and runs ctest with `--output-on-failure`. To run one test, build `tests` and run the binary from `<build>/Binaries/Tests/` (the root `CMakeLists.txt` sets `CMAKE_RUNTIME_OUTPUT_DIRECTORY` to `$<1:${CMAKE_BINARY_DIR}/Binaries>` for every platform, the generator expression keeping multi-config generators from adding a configuration folder, and `Source/UnitTests/CMakeLists.txt` appends `/Tests`) with a gtest filter, for example `--gtest_filter=CoreTiming.*`.

**Android.** The Gradle native build in `Source/Android/app/build.gradle.kts` has no `targets(...)` line; a commented one carries the note "Uncomment the line below if you don't want to build the C++ unit tests", so an ordinary Gradle build also builds `tests` [doc: that comment; that the Android Gradle plugin builds an `EXCLUDE_FROM_ALL` executable when no targets are listed is a [lead], verify by looking for the binary]. Then:

1. `cd` into the test output directory, Source/Android/app/.cxx/cmake/debug/arm64-v8a/Binaries/Tests according to the script's own comment [lead: that layout may predate the current Android Gradle plugin's .cxx/ folder names; find the directory that holds `tests`].
2. Run `Tools/run-unit-tests-android.sh` from there. For each entry (`for path in *`) it runs `adb push` to `/data/local/tmp/dolphin-emu-tests/`, `chmod 775`, runs it with `adb shell`, adds the exit status of that chain to `RESULT`, and deletes it with `rm`.
3. It prints "Total failed tests: N" and exits with N. N is the sum of the exit statuses, not a count of failing gtest cases: gtest exits 1 when any case fails, so the single `tests` binary adds at most 1.

Every entry in the directory is pushed, including Sys/ (the `tests` post-build step copies it there): the script does not filter. It also tries to run Sys/ as a program and `rm` without `-r` cannot delete it, so N is probably non-zero even when every test passes [inferred from the script, not run]. On the phone this runs the Arm64 emitter and JitArm64 tests under Android's own libc, which no desktop run covers.

## 6. Adding a test

1. Put the source next to its neighbours under `Source/UnitTests/<Common|Core|VideoCommon>/`.
2. Add add_dolphin_test(MyTest MyTest.cpp) (illustrative name) to that directory's `CMakeLists.txt`; wrap it in `_M_X86_64` / `_M_ARM_64` if it uses one emitter.
3. Use `TEST(Suite, Name)`. If it needs the core, copy the `ScopeInit` pattern from `CoreTimingTest.cpp`, with its own temporary user directory.
4. Make it pass when run alone and in any order: `3c72f4d5` fixed `CoreTiming.SharedSlot`, which passed only after another test had advanced the scheduler, by calling `core_timing.Advance()` before scheduling [log].
5. Use clocks that cannot go backwards for timing assertions: `52d5313e` replaced `high_resolution_clock` in `PageFaultTest.cpp` with a guaranteed monotonic clock [log].

Exemplar: `d57e2686` (add `TextureDecoderTest.cpp` and one line in `Source/UnitTests/VideoCommon/CMakeLists.txt`) [log]. A test whose expected values describe the console is emulated behaviour: a human writes those values.

## 7. Continuous integration and automated checks (host-side)

- **No CI configuration is in the tree.** There is no `.github/` directory and no other pipeline file at the pin [src: absent]. `Readme.md` links the Buildbot at https://dolphin.ci/ [doc: `Readme.md`]. What the bots build and which checks a pull request must pass is not readable here [lead: read dolphin.ci or a recent pull request's checks].
- **Formatting.** `Contributing.md` names clang-format 19.1 and says clang-format wins over the written guide. It gives three ways to apply it: format staged files, the pre-commit hook `ln -s ../../Tools/lint.sh .git/hooks/pre-commit`, and a git clean filter.
- **`Tools/lint.sh`.** Checks staged files, or a commit given as an argument. For `.cpp`, `.h` and `.mm` under `Source/` it requires clang-format 19.1 (the `--force` argument skips the version check) shows the diff, and checks the same files for a final newline; for `.java` files it runs `$ANDROID_STUDIO_ROOT/bin/format.sh` with `Source/Android/code-style-java.xml`. It does not check `.kt` files, and the Android app is all Kotlin ([07](07-android-app.md)), so nothing in the tree checks Kotlin style [inferred].
- **Other checks** the tree carries: `Tools/find-includes-cycles.py` (run from `Source/Core/`, reports `#include` cycles); `Tools/update-license-headers.sh` (sets the first year in a licence header).

Style rules beyond the formatter: [01](01-tree-build-contributing.md#8-coding-style).

## 8. Recording and replay as software

**FIFO recorder and player (host-side programs; the data is emulated state).** `FifoRecorder` (`Source/Core/Core/FifoPlayer/FifoRecorder.h`) captures the graphics command stream and the memory it reads: `StartRecording(numFrames, finishedCb)`, `StopRecording()`, `WriteGPCommand()`, `SetVideoMemory()`, `IsRecording()`, `IsRecordingDone()`. `FifoDataFile` writes the .dff file: `FILE_ID` 0x0d01f1f0, `VERSION_NUMBER` 6, `MIN_LOADER_VERSION` 1 (`FifoDataFile.cpp`). `FifoPlayer::Open()` loads one; the player loops by default (`m_Loop` true), plays all objects up to `m_ObjectRangeEnd` (10000 by default), and has frame-range setters (`SetFrameRangeStart`). `Boot.cpp` boots any path ending in ".dff" through `BootParameters::DFF`, logging "Booting DFF" under `BOOT`. The Qt front end has `FIFOPlayerWindow` and `FIFOAnalyzer` (`Source/Core/DolphinQt/FIFO/`).

Why it matters for a phone: a .dff replays the video work of a scene without the game's CPU code, so it separates "the GPU or driver is slow or wrong" from "the emulated CPU is slow" [inferred from what the recorder captures]. On Android, Open File in the game grid accepts .dff (`FileBrowserHelper.kt`, `GAME_LIKE_EXTENSIONS`); Android has no recording UI [src: no `FifoRecorder` caller under `Source/Android/`]. Record on desktop, play on the phone. A .dff holds game data: never commit one to this repository.

Fix to know: `a95137ad` bounds FIFO memory updates against `MemoryManager` before copying, because an update reaching the end of a region could write past host-mapped memory [log]. `IsPlayingBackFifologWithBrokenEFBCopies` is set from the file and read by `TextureCacheBase.cpp`.

Use in regression testing: comparing renderer output from .dff files across builds is the obvious use; the service that does this for Dolphin is not described in the tree [lead: FifoCI, verify on the project's site].

**Movies (input recordings).** `MovieManager` (`Source/Core/Core/Movie.h`) records and plays input as .dtm: `BeginRecordingInput`, `PlayInput`, `SaveRecording`, `IsRecordingInput`, `IsPlayingInput`. `DTMHeader` is 256 bytes and starts with "DTM" 0x1A; the header comment says programs other than Dolphin parse DTM files, so the format is expected to stay stable. Recording or playing calls `Core::UpdateWantDeterminism` ([02](02-core-threads-timing-state.md#7-determinism-as-a-host-switch)). The command line plays one with `-m`/`--movie` (`Source/Core/UICommon/CommandLineParse.cpp`). `MAIN_MOVIE_DUMP_FRAMES` (`[Movie]` `DumpFrames`, false) drives frame dumping (section 11). The Android app has no movie code [src: no match under `Source/Android/app/src/main/java`]. Config interplay: [08](08-config-and-game-inis.md#11-command-line-movies-netplay-and-android).

## 9. Logging (host-side machinery)

**Types and levels.** `LogType` in `Source/Core/Common/Logging/Log.h` lists about sixty types. `LogLevel`: `LNOTICE` 1, `LERROR` 2, `LWARNING` 3, `LINFO` 4, `LDEBUG` 5. A message is written when its type is enabled and its level is at or below the effective level (`LogManager::IsEnabled`). `MAX_EFFECTIVE_LOGLEVEL` is `LDEBUG` only when `_DEBUG` or `DEBUGFAST` is defined, otherwise `LINFO`; `DEBUGFAST` comes from the CMake option `FASTLOG` (OFF). So release and RelWithDebInfo builds, including every Android build from `build.gradle.kts` (`-DCMAKE_BUILD_TYPE=RelWithDebInfo`), compile out `DEBUG_LOG_FMT` entirely: the macro tests the level against the constant.

**Configuration** (`LogManager.cpp`, file Logger.ini, section `[Options]`): `WriteToFile` false, `WriteToConsole` true, `WriteToWindow` true, `Verbosity` `LNOTICE`. Each type is enabled by `[Logs]` `<short name>`, default **false** for every type. The verbosity is clamped between `LNOTICE` and `MAX_EFFECTIVE_LOGLEVEL`. The file listener writes `F_MAINLOG_IDX`, which is User/Logs/dolphin.log (`MAIN_LOG` in `CommonPaths.h`).

**Desktop.** View › Show Log and Show Log Configuration in DolphinQt; `-l`/`--logger` opens the logger from the command line (`CommandLineParse.cpp`). The menu items are created in `Source/Core/DolphinQt/MenuBar.cpp`.

**Android.** Settings › Config › Log (`SettingsFragmentPresenter.addLogConfigurationSettings`): Write Logs to File, Verbosity (the list offers Debug only when `NativeLibrary.GetMaxLogLevel()` returns 5), Enable all Log Types, Disable all Log Types, Clear Log file, then one switch per type from `NativeLibrary.GetLogTypeNames()`. The console listener on Android is `ConsoleListenerDroid.cpp`: it writes to logcat with tag "Dolphinemu", mapping debug → `ANDROID_LOG_DEBUG`, info and notice → `ANDROID_LOG_INFO`, warning → `ANDROID_LOG_WARN`, error → `ANDROID_LOG_ERROR`. Read it with `adb logcat -s Dolphinemu DolphinEmuNative Dolphin` (the other two tags: [07](07-android-app.md#15-build-install-side-by-side-capture-logs)). Logcat needs no file permission and survives a crash; the file needs Write Logs to File on.

**Which type for which host-side problem** (the switch shows the full name; the short name, the key in Logger.ini `[Logs]`, is in brackets; where the type is used, from `grep` at the pin):

| Problem | Types | Used in |
|---|---|---|
| Vulkan loader, instance, device, driver | Host GPU ("Host GPU") | `VulkanLoader.cpp`, `VulkanContext.cpp`, `OGLGfx.cpp` |
| Shader and pipeline caches, back-end errors | Video Backend ("Video") | `ShaderCache.cpp` ("Loaded {} cached shaders"), `Source/Core/VideoBackends/Vulkan/` |
| Controllers, Android input devices | Controller Interface ("CI") | `Source/Core/InputCommon/ControllerInterface/Android/` |
| Boot path, what file was opened | Boot ("BOOT"), Core ("CORE") | `Source/Core/Core/Boot/` |
| Disc image reading | Disc IO ("DIO") | `Source/Core/DiscIO/` |
| JIT faults and fallbacks | JIT Dynamic Recompiler ("JIT") | `Source/Core/Core/PowerPC/JitArm64/`, `Source/Core/Core/PowerPC/JitCommon/` |
| Audio back end | Audio Emulator ("Audio") | `Source/Core/AudioCommon/` |
| Files, threads, memory mapping | Common ("COMMON") | `Source/Core/Common/` |
| Frame dumps | FrameDump ("FRAMEDUMP") | `FrameDumpFFMpeg.cpp`, `Image.cpp` |
| GDB stub | GDB Stub ("GDB_STUB") | `GDBStub.cpp` |

The other types (the hardware interfaces, IOS, OSREPORT and so on) log emulated behaviour; they help diagnosis but describe the console.

Cost: since `d02fc5f4`, a message is not formatted when its type is enabled but every listener is off (`LogManager::IsAnyListenerEnabled`, called from `GenericLogFmtImpl`) [log]. With listeners on, enabled types format every message on the emitting thread; the Android string says Write Logs to File "will decrease performance" (`log_to_file_description`).

## 10. The debugger and the GDB stub (interfaces)

The back end in `Source/Core/Core/Debugger/` has `PPCDebugInterface`, `BranchWatch`, `CodeTrace`, `RSO`, `OSThread`, `Dump` and `Debugger_SymbolMap`. The Qt widgets in `Source/Core/DolphinQt/Debugger/` are the code view (`CodeWidget`, `CodeViewWidget`), breakpoints (`BreakpointWidget`), memory (`MemoryWidget`), registers (`RegisterWidget`), watches (`WatchWidget`), guest threads (`ThreadWidget`), the JIT block view (`JITWidget`, `JitBlockTableModel`), network (`NetworkWidget`), branch watch (`BranchWatchDialog`) and an assembler (`AssemblerWidget`). They appear when `MAIN_ENABLE_DEBUGGING` (`[Interface]` `DebugModeEnabled`, false) is on, or with `-d`/`--debugger`. The Android app has none of them. What they display is emulated state: an AI names the feature, a human reads it.

`JITWidget` is the one with host value: it shows the host code a block compiled to, which is how a JIT code-size or code-quality question is examined on desktop ([03](03-jit-infrastructure.md), [04](04-jitarm64.md)).

The GDB stub (`Source/Core/Core/PowerPC/GDBStub.cpp`, built on every platform by `Source/Core/Core/CMakeLists.txt`) starts at boot in `Core.cpp` when `MAIN_GDB_SOCKET` (`[General]` `GDBSocket`, empty) names a Unix socket (`GDBStub::InitLocal`) or `MAIN_GDB_PORT` (`GDBPort`, -1) is above 0 (`GDBStub::Init`). Neither starts while RetroAchievements hardcore mode is active (`IsHardcoreModeActive`). The Android UI exposes neither key [src: not in the Kotlin settings]; setting `GDBPort` in Dolphin.ini on the phone would open a TCP port inside the app [inferred, untested].

## 11. Performance investigation on the host

**Statistics overlay and the counters behind it:** [05](05-videocommon.md#15-performance-metrics-and-statistics). On Android: Settings › Graphics Settings › Statistics.

**Frame times to a file.** `PerformanceMetrics` holds `m_fps_counter{"render_times.txt"}` and `m_vps_counter{"vblank_times.txt"}` (`Source/Core/VideoCommon/PerformanceMetrics.h`). With `GFX_LOG_RENDER_TIME_TO_FILE` (`[Settings]` `LogRenderTimeToFile`) on, `PerformanceTracker::LogRenderTimeToFile` writes each interval in milliseconds, eight decimals, one per line, to User/Logs/<name>. The stream is opened with `std::ios_base::out` the first time it logs, so an earlier file is overwritten (copy it off between runs), and each line ends with `std::endl`, which flushes. Android switch: Settings › Graphics Settings › Statistics › Log Render Time to File. The UI string on both Android (`log_render_time_to_file_description`) and Qt (`AdvancedWidget.cpp`) says "render_time.txt"; the code writes **render_times.txt**. This is the most direct frame-time source on the phone: pull it with `adb` from the user directory ([07](07-android-app.md#10-storage)).

**JIT block profiling.** `MAIN_DEBUG_JIT_ENABLE_PROFILING` (`[Debug]` `JitEnableProfiling`, false) makes each block count runs, cycles and time. `JitInterface::JitBlockLogDump` writes a tab-separated table with the columns ppcFeatureFlags, ppcAddress, ppcSize, hostNearSize, hostFarSize, runCount, cyclesSpent, cyclesAverage, cyclesPercent, timeSpent(ns), timeAverage(ns), timePercent, symbol. On Android, Settings › Config › Debug › Jit Profiling has Enable Jit Block Profiling, Wipe Jit Block Profiling Data and Write Jit Block Log Dump; the last calls `NativeLibrary.WriteJitBlockLogDump()`, which writes User/Dump/Debug/JitBlocks/<game id>.txt (`D_DUMPDEBUG_JITBLOCKS_IDX`) and toasts the path, or "JIT is not active". Profiling adds work to every block, so absolute times are inflated; use the percentages and hostNearSize/hostFarSize [inferred]. The same Debug screen holds the per-instruction-group JIT switches (`MAIN_DEBUG_JIT_OFF`, `MAIN_DEBUG_JIT_REGISTER_CACHE_OFF` and the other `[Debug]` `Jit...Off` keys) and the fastmem switches; the screen warns "Debug settings will slow emulation" (`debug_warning`).

**perf maps.** With `MAIN_PERF_MAP_DIR` (`[Core]` `PerfMapDir`, empty) set, or `PERF_BUILDID_DIR` in the environment, `Common::JitRegister::Init` (called from `JitCache.cpp`) opens `<dir>/perf-<pid>.map` unbuffered (`_IONBF`); with only the environment variable the directory is /tmp. Blocks are named JIT_PPC_<symbol>_<address> or JIT_PPC_<address>. `USE_VTUNE` builds register with VTune instead. `Tools/perf-disassemble.sh` stands in for objdump so `perf` can annotate JIT code; its example is `dolphin-emu -C Dolphin.Core.PerfMapDir=/tmp -b -e $game`, then `perf top -p $(pidof dolphin-emu) --objdump ./Tools/perf-disassemble.sh -M intel`. `Tools/symbolicate-ppc.py` rewrites JIT_PPC_<address> to symbol names from a .map file. On an unrooted phone, the Android UI has no PerfMapDir switch, and whether simpleperf can read the map from the app's directory is a [lead].

**Graphics debugging.** `GFX_ENABLE_VALIDATION_LAYER` (`[Settings]` `EnableValidationLayer`) is Graphics Settings › Advanced › Debugging › Enable API Validation Layers on Android; what the Vulkan back end does with it is in [06](06-vulkan-backend.md#3-start-up-library-instance-device-capabilities). The tree packages no validation layer into the APK (no jniLibs/ folder, no layer dependency in `Source/Android/app/build.gradle.kts`, nothing in `Source/Android/jni/CMakeLists.txt`); when `VulkanContext::CheckValidationLayerAvailablility()` finds none, `VKMain.cpp` logs "Validation layer requested but not available, disabling." (type Video, warning) and carries on. How to supply a layer to the app on the phone is a [lead]. With it on, `Spirv.cpp` also attaches the GLSL source to SPIR-V, which is what makes shaders readable in RenderDoc [src: the only RenderDoc-related code at the pin]. Dolphin has no built-in RenderDoc capture trigger [src: no match].

**Frame dumps.** `FrameDumper.cpp` dumps through FFmpeg (`FrameDumpFFMpeg.cpp`) when `ENCODE_FRAMEDUMPS` (ON) finds FFmpeg and defines `HAVE_FFMPEG`, or as images with `GFX_DUMP_FRAMES_AS_IMAGES`. `GFX_DUMP_FORMAT` defaults to "avi", `GFX_DUMP_CODEC` to empty. The trigger is `MAIN_MOVIE_DUMP_FRAMES`. The Android app shows Graphics Settings › Advanced › Frame Dumping (`GFX_INTERNAL_RESOLUTION_FRAME_DUMPS`, `GFX_PNG_COMPRESSION_LEVEL`) but has no switch that starts a dump: `MAIN_MOVIE_DUMP_FRAMES` is not in the Kotlin settings [src].

## 12. DolphinTool, DSPTool and the scripts

| Tool | What it is for | Side |
|---|---|---|
| `Source/Core/DolphinTool/` (`dolphin-tool`) | `convert` (RVZ, ISO, GCZ, WIA; scrub, block size, compression), `verify` (digests), `header`, `extract` (`Readme.md`, "DolphinTool Usage") | host-side; useful for shrinking images before copying to the phone |
| `Source/DSPTool/DSPTool.cpp` | DSP assembler and disassembler; prints DSPSpy register dumps | emulated behaviour (its subject is the console's DSP) |
| `Tools/lint.sh` | Pre-commit formatting check (section 7) | host-side |
| `Tools/run-unit-tests-android.sh` | Runs test binaries over adb (section 5) | host-side |
| `Tools/perf-disassemble.sh`, `Tools/symbolicate-ppc.py` | perf annotation of JIT code; symbol names in perf output | host-side |
| `Tools/find-includes-cycles.py` | `#include` cycles | host-side |
| `Tools/update-license-headers.sh` | Licence header years | host-side |
| `Tools/mac-codesign.sh`, `BuildMacOSUniversalBinary.py` | macOS signing and universal builds | host-side |
| `Tools/test-updater.py` | Local test server for the desktop updater, using `DOLPHIN_UPDATE_SERVER_URL` (read by `AutoUpdate.cpp`) | host-side |
| `Tools/update-wiitdb.sh` | Refreshes the bundled WiiTDB title lists | host-side |
| `Tools/print-fs-fst.py` | Prints a file system table "in a tree-like format" | emulated data format |
| `Tools/IDA/`, `Tools/ghidra/` | Exchange Dolphin symbol maps with disassemblers (`LoadDolphinMap.py`, `SaveDolphinMap.py`) | emulated (guest code) |

## 13. Locating a host-side problem on the phone, layer by layer

Work top-down; change one thing per run; on this phone start cool each run (the repository's `research/STATE.md`). Each row gives what isolates the layer.

| Layer | Symptom | What isolates it |
|---|---|---|
| App and lifecycle | Crash or black screen after fold, unfold, rotation, return from background | logcat `DolphinEmuNative` ("Error: Surface is null.") and `Dolphin`; the activity is recreated on a fold ([07](07-android-app.md#7-the-emulation-screen-and-its-lifecycle)). Repeat with the phone folded throughout |
| Storage | Game list empty, boot fails, slow loads | Type `BOOT` and `DIO`; compare a game on internal storage against a content URI ([07](07-android-app.md#10-storage)); convert with `dolphin-tool convert` to RVZ to test the image |
| Input | Missed presses, wrong mapping | Type `CI`; the overlay against a physical controller |
| Video back end and driver | Wrong graphics, device loss, start-up failure | Type `Host GPU` and `Video`; switch Vulkan ↔ OpenGL; system driver ↔ custom driver ([07](07-android-app.md#12-custom-gpu-drivers)); the driver workarounds in [06](06-vulkan-backend.md#4-driver-workarounds-driverdetails); play the same scene from a .dff (section 8) |
| Shader compilation stutter | Hitches the first time an effect appears, not the second | Type `Video` lines "Loaded {} cached shaders" (info level: set Verbosity to Info); spikes in render_times.txt that vanish on a second pass; shader compilation mode and the caches: [05](05-videocommon.md#9-on-disk-shader-caches) |
| CPU-bound against GPU-bound | Low speed | Statistics overlay speed and frame times; lower the internal resolution: if speed does not move, the CPU side limits [inferred]; JIT block dump for where emulated CPU time goes |
| Thermal throttling (outside Dolphin) | Speed falls after minutes, recovers after rest | Dolphin has no thermal code ([07](07-android-app.md#13-performance-related-platform-integration-what-is-there-and-what-is-not)); compare render_times.txt from a cool start with a warm one; read `adb shell dumpsys thermalservice` alongside |

## 14. Bisecting between development builds

**How builds are named.** `CMake/ScmRevGen.cmake` runs `git describe --always --long --dirty` and strips the hash, so a build after tag 2609 is "2609-336" at this pin; `DOLPHIN_VERSION_MAJOR` is "2609". Recent tags, newest first: 2609, 2606, 2603, 2512, 2509, 2506a, 2506, 2503a. On Android, `getGitVersion()` in `build.gradle.kts` does the same for `versionName` (without `--dirty`), and `getBuildVersionCode()` sets `versionCode` to twice the `git rev-list --first-parent --count HEAD`, plus 1 when HEAD is not exactly a tag (`git describe --exact-match HEAD` fails, which without `--tags` means no annotated tag on HEAD). So a development build always has a higher code than the release it follows, and Android refuses to install an older build over a newer one without uninstalling [inferred from the formula and Android's downgrade rule]. A shallow clone counts only the commits it holds: the pinned clone gives 1,491 first-parent commits, so an APK built from it would get versionCode 2,983, which is very likely far below an official build of the same commit [inferred: the count comes from `git rev-list` on the clone]; deepen the clone before building an APK to install over an official one. To bisect on the phone without losing data, keep the user directory backed up, or build a debug APK, which installs beside the release as `org.dolphinemu.dolphinemu.debug` ([07](07-android-app.md#15-build-install-side-by-side-capture-logs)).

**Where builds are found.** Desktop `AboutDialog.cpp` links dolphin-emu.org/download; the desktop updater asks `/update/check/v1/<track>/<hash>/<platform>` on `https://dolphin-emu.org` (`AutoUpdateChecker::CheckForUpdate`). That the download page lists every development build by its describe string is a [lead].

**From source.** The history is linear through merge commits; bisect with `git bisect` on first-parent merges and build each (shallow clones, as at this pin, cannot reach early history: deepen first) [inferred].

## 15. Bug reports

The tracker is https://bugs.dolphin-emu.org/projects/emulator (DolphinQt `MenuBar.cpp`; `Readme.md` links the issues list) [doc]. The tree has no report template. A useful report, built from what this file shows can be read [inferred]: the exact version string (section 14) and whether it is a release or development build; the device, Android version and GPU driver (system or custom, with its version); the back end and the settings changed from default; whether the fault is new, with the last good and first bad build if bisected; the logcat lines from `Dolphinemu` and `DolphinEmuNative` with the relevant log types on; render_times.txt for performance problems; a .dff for a graphics problem where the recording is small enough. Never attach game files or keys. Filing upstream is the owner's decision, by hand.

## Invariants

- **I1.** Every `add_dolphin_test` target links into the one `tests` executable (`Source/UnitTests/CMakeLists.txt`). Broken by a test that defines `main` or a second `Host_*` stub: duplicate symbols at link time.
- **I2.** A panic alert inside a test is a failure, never a prompt (`TestMsgHandler`). A test that expects an alert must expect the failure too.
- **I3.** Tests that touch the user directory use their own temporary directory (`ScopeInit`, `File::CreateTempDir`). Broken: tests pass alone and fail together, or write into a real profile.
- **I4.** `MAX_EFFECTIVE_LOGLEVEL` is a compile-time constant (`Log.h`); the verbosity setting is clamped to it (`LogManager.cpp`). Broken expectation: asking a release APK for debug lines yields nothing.
- **I5.** Every log type defaults to off (`[Logs]`, false). An empty log means "no type enabled" before it means "nothing happened".
- **I6.** `DTMHeader` stays 256 bytes (`static_assert` in `Movie.h`) and the format stays stable for outside readers.
- **I7.** A .dff carries `FILE_ID`, a file version and a minimum loader version; the loader rejects a file whose `FILE_ID` differs or whose minimum loader version is above its own `VERSION_NUMBER` (6), with a critical alert (`FifoDataFile.cpp`). The writer stores `MIN_LOADER_VERSION` (1), or 5 when the RAM sizes are overridden.
- **I8.** The GDB stub never starts in RetroAchievements hardcore mode (`Core.cpp`).
- **I9.** Android `versionCode` grows with first-parent history and is odd for non-tag builds (`getBuildVersionCode()`).

## Pitfalls

- **P1.** Building `all` and seeing no test failures: `tests` is `EXCLUDE_FROM_ALL`. Build `unittests`.
- **P2.** Reading `Total failed tests: N` from the Android script as a count of failing cases: it is a sum of exit statuses, the single `tests` binary adds at most 1 for any number of failing cases, and the pushed Sys/ directory probably adds its own failure (section 5). Read the gtest output above it.
- **P3.** Order-dependent tests: `3c72f4d5` [log]. Run a new test alone with `--gtest_filter` before sending it.
- **P4.** Timing assertions on `high_resolution_clock`: not guaranteed monotonic; `52d5313e` [log].
- **P5.** Looking for render_time.txt because the UI says so: the file is render_times.txt (`PerformanceMetrics.h`).
- **P6.** Enabling all log types with Write Logs to File on, then measuring speed: logging costs time on the emitting threads. Measure with logs off.
- **P7.** Running `Tools/lint.sh` and assuming Kotlin was checked: it checks only C++, Objective-C++ and Java.
- **P8.** Profiling a JIT build on x86-64 to explain the phone: the Arm64 back end and the Arm64 tests are compiled only under `_M_ARM_64`.
- **P9.** Trusting absolute times from a profiled JIT block dump: profiling adds work per block [inferred].
- **P10.** Installing an older development APK over a newer one: Android refuses (I9). Uninstalling deletes the app-private data; back up first [inferred].
- **P11.** Committing a .dff, .dtm, log with a user path, or a frame dump to this repository: game material or personal data (CLAUDE.md rules).

## How to change it

- **Add a unit test:** section 6; exemplar `d57e2686` [log].
- **Make a test run on its own:** exemplar `3c72f4d5` [log].
- **Change logging cost or listeners:** `LogManager.cpp`, `LogManager.h`; exemplars `d02fc5f4`, `05576739` [log]. Check that Android's `ConsoleListenerDroid.cpp` still compiles: it implements the same `ConsoleListener` interface.
- **Add a log type:** `LogType` in `Log.h` (before `NUMBER_OF_LOGS`), then a short and long name in the `LogManager` constructor. The Android switch list follows automatically through `GetLogTypeNames` [inferred from the loop in `addLogConfigurationSettings`].
- **Harden the FIFO player:** exemplar `a95137ad` [log] (host memory safety; does not change what is emulated).
- **Expose a debug setting on Android:** follow [07](07-android-app.md#how-to-change-it); the Debug screen is `SettingsFragmentPresenter.addDebugSettings`.

## How to check

```sh
# illustrative: desktop tests from a configured build directory
cmake --build build --target unittests
build/Binaries/Tests/tests --gtest_filter='CoreTiming.*'

# illustrative: Android tests (device on adb)
cd Source/Android/app/.cxx/cmake/debug/arm64-v8a/Binaries/Tests && ../../../../../../../../../Tools/run-unit-tests-android.sh

# illustrative: Android logs and frame times
adb logcat -s Dolphinemu DolphinEmuNative Dolphin
```

A pass: gtest prints `[  PASSED  ]` with no `[  FAILED  ]` line [the gtest banner is gtest's, not Dolphin's]; on Android judge by that output, not by the script's "Total failed tests" line (P2). For style: `Tools/lint.sh` exits 0 with clang-format 19.1 installed.

## In flux at the pin

- Logging was optimised in November 2026: `d02fc5f4`, `05576739`, `43c95acd`, `5c3b7f75` [log].
- `SPSCQueue` changed shape in `17d24c62` (2026-11-12) with its test [log].
- `a95137ad` (2026-11-01) changed FIFO playback bounds [log].
- `TextureDecoderTest.cpp` (`d57e2686`, written September 2026) was merged on 31 Oct 2026 with the NEON decoder and runs against per-ISA decoders, including the NEON one merged in `97b33a25` [log].

## Terms

- **dff**: a FIFO log, the file `FifoRecorder` writes and `FifoPlayer` plays.
- **DTM**: a movie, Dolphin's input recording.
- **Log type / short name**: a `LogType` value and its key in Logger.ini `[Logs]`.
- **Effective log level**: the verbosity after clamping to `MAX_EFFECTIVE_LOGLEVEL`.
- **perf map**: perf-<pid>.map, the text file that names JIT code for `perf`.
- **Development build**: a build whose describe string has a commit count after the tag.

## Not covered

- What the CI bots run and what a pull request must pass (no configuration in the tree).
- The internals of the debugger widgets and of the GDB protocol commands, deliberately: they describe emulated state.
- `NetworkWidget` and the network capture settings (`[General]` network dump keys) were not read.
- DolphinNoGUI's platforms (`Source/Core/DolphinNoGUI/`) as a headless test runner were not read.
- The Android baseline-profile benchmark module beyond its file names.
- Nothing here was run: no test, no script, no profiler, on the Fold 7 or elsewhere.

<!-- anchors-ignore: ADD_FAILURE GENERIC_LOG_FMT DEBUG_LOG_FMT ANDROID_LOG_DEBUG ANDROID_LOG_INFO ANDROID_LOG_WARN ANDROID_LOG_ERROR | macro names from gtest and the NDK, or defined by token pasting -->

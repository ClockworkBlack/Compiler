# Dolphin's tree, its build, and its contribution rules

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** you open the Dolphin tree for the first time; before you decide whether a change is one an AI may help with; before you build Dolphin for desktop or Android; before you format, commit or name a release.
> **Read first:** [00-ai-rules](../00-ai-rules.md#dolphin). Then [02](02-core-threads-timing-state.md) for the core and [08](08-config-and-game-inis.md) for settings.
> **Covers:** the top level of the tree, `Source/`, `Externals/` and `.gitmodules`, `Data/Sys/`, `CMakeLists.txt`, `Source/CMakeLists.txt`, `CMakePresets.json`, `CMake/ScmRevGen.cmake`, `Source/Android/` (the Gradle files and `Source/Android/jni/CMakeLists.txt`), `Contributing.md`, `AGENTS.md`, `AndroidSetup.md`, `Readme.md`, `Source/.clang-format`, `Tools/lint.sh`, `LICENSES/`, and `git log` and the tags of the pinned clone (history from January 2024; the clone is shallow).

## 1. The model in one screen

Zone: this file describes host-side material only (the tree's layout, the build, the rules). §3 says, for every library, which side it is on.

- **One CMake build for everything.** The root `CMakeLists.txt` configures every platform. On Android, Gradle (`Source/Android/app/build.gradle.kts`) calls that same root CMake file and packages the result, a shared library `libmain.so` built from `Source/Android/jni/`, which `DolphinApplication.kt` loads with `System.loadLibrary("main")`.
- **Libraries, then front ends.** `Source/Core/` holds static libraries (`common`, `core`, `videocommon`, `inputcommon`, `audiocommon`, `discio`, `uicommon`, the video back ends) and the front ends that link them: `DolphinQt` (desktop), `DolphinNoGUI`, `DolphinTool`, and on Android the `main` library.
- **Emulated behaviour and host code share libraries.** `Source/Core/Core/` holds both the emulated console (`Source/Core/Core/HW/`, `Source/Core/Core/IOS/`, `Source/Core/Core/PowerPC/`, `Source/Core/Core/DSP/`, `Source/Core/Core/HLE/`, `Source/Core/Core/Boot/`) and host machinery (configuration, start and stop, NetPlay, save-state plumbing). The zone table (§3) is the first thing to read before helping with a change.
- **C++23**, GCC 12+, Clang 18+, MSVC 19.32+, AppleClang 21+ (`CMakeLists.txt`, "Minimum required versions"). CMake 3.25 or newer.
- **Style is enforced by clang-format 19.1** (`Source/.clang-format`, `Tools/lint.sh`).
- **The contribution rules start with law, not style.** `Contributing.md` opens with trade secrets, generative AI and licensing; `AGENTS.md` adds that AI agents may not submit pull requests and must put 🤖 in every commit message and pull-request title.
- **Releases are named YYMM** (`2609`), with a letter for a hotfix (`2506a`). The version string comes from `CMake/ScmRevGen.cmake` (`DOLPHIN_VERSION_MAJOR`).

## 2. Map

| Path | What lives there | Zone | Start reading at |
|---|---|---|---|
| `Source/Core/` | Every library and desktop front end (§3) | Mixed | `Source/Core/CMakeLists.txt` |
| `Source/Android/` | The Android app: Gradle project, Kotlin and Java UI, JNI glue in `Source/Android/jni/` | Host-side | `Source/Android/app/build.gradle.kts`, `Source/Android/jni/MainAndroid.cpp` |
| `Source/UnitTests/` | gtest unit tests: `Source/UnitTests/Common/`, `Source/UnitTests/Core/`, `Source/UnitTests/VideoCommon/` | Mixed (§3) | `Source/UnitTests/CMakeLists.txt` |
| `Source/DSPSpy/`, `Source/DSPTool/` | A program that runs on the console's DSP, and a DSP assembler and disassembler | Emulated behaviour | — |
| `Source/PCH/` | Precompiled-header setup | Host-side | — |
| `Externals/` | Third-party code: submodules and vendored copies (§4) | Host-side (not Dolphin's code) | `Externals/licenses.md` |
| `Data/Sys/` | Data shipped with every build: game settings, shaders, themes, resources, title databases | Mixed (§5) | — |
| `Data/` (other files) | Desktop packaging: icons, `.desktop` file, man pages, udev rules | Host-side | — |
| `CMake/` | CMake helper modules, `Find*.cmake`, `ScmRevGen.cmake`, `DolphinToolchain.cmake` | Host-side | `CMake/DolphinLibraryTools.cmake` |
| `CMakePresets.json` | Configure and build presets | Host-side | — |
| `Tools/` | `lint.sh`, `run-unit-tests-android.sh`, `perf-disassemble.sh`, `symbolicate-ppc.py`, IDA and Ghidra scripts, updater test | Host-side (the IDA and Ghidra scripts read console binaries: emulated behaviour) | `Tools/lint.sh` |
| `docs/` | Format notes (`docs/WiaAndRvz.md`, `docs/ResourcePacks.md`, `docs/CustomPipelineGraphicsMod.md`, `docs/DynamicInputTextures.md`), the Gecko code handler source, DSP and Wii Remote notes | Mixed: the format notes for Dolphin's own files are host-side; `docs/DSP/`, `docs/WiiMote/`, `docs/ActionReplay/`, `docs/DolphinDeviceIOCTLs.md` and `docs/codehandler.s` concern the console | — |
| `Flatpak/` | The Flatpak manifest (`org.DolphinEmu.dolphin-emu.yml`, KDE runtime 6.11) | Host-side | — |
| `Languages/`, `.tx/` | Translations (Transifex) | Host-side | — |
| `LICENSES/` | The licence texts that SPDX headers name (§10) | — | — |
| `Contributing.md`, `AGENTS.md`, `AndroidSetup.md`, `Readme.md` | The rules and the build notes (§7–§9) | — | `AGENTS.md` |

## 3. The zone table: which library is on which side

Zone: this section is the zone map. **Host-side** means an AI may help a human with a change, which the human discloses. **Emulated behaviour** means an AI reads the code to diagnose and writes no change ([00-ai-rules](../00-ai-rules.md#dolphin)). When a row is mixed, the narrower row wins; when unsure, treat the code as emulated behaviour.

| Library or directory | CMake target | Zone | Notes |
|---|---|---|---|
| `Source/Core/Common/` | `common` | Host-side, with exceptions | Logging, assertions, the config layer's base, threads, files, strings, memory arenas. Exceptions: `Source/Core/Common/Crypto/` (`ec.cpp`, `bn.cpp`, `AES.cpp` are used for console data: emulated behaviour) and the emitters `Arm64Emitter.cpp`, `x64Emitter.cpp` (host-side code generators, but every use of them is in a JIT: see [03](03-jit-infrastructure.md), [04](04-jitarm64.md)) |
| `Source/Core/Core/` top level | `core` | Mixed | Host-side: `Core.cpp` (start, stop, pause), `BootManager.cpp` (settings at boot), `System.cpp` (object ownership), `ConfigManager.cpp`, `Source/Core/Core/Config/`, `Source/Core/Core/ConfigLoaders/`, `NetPlayClient.cpp`, `NetPlayServer.cpp`, `HotkeyManager.cpp`, `FreeLookManager.cpp`, `AchievementManager.cpp`, `DolphinAnalytics.cpp`, `TimePlayed.cpp`, `Host.h`. Mixed: `State.cpp` (the save-state file is host-side; what each `DoState()` stores is emulated behaviour), `Movie.cpp`, `CoreTiming.cpp` (the scheduler's data structures and the throttle are host-side; which events exist and when they fire are emulated behaviour). Emulated behaviour: `PatchEngine.cpp`, `ActionReplay.cpp`, `GeckoCode.cpp`, `ARDecrypt.cpp`, `SysConf.cpp`, `WiiRoot.cpp`, `WiiUtils.cpp`, `MemTools.cpp` (fault handling for emulated memory), `CheatSearch.cpp` |
| `Source/Core/Core/HW/` | `core` | Emulated behaviour | Every emulated device, memory map, timers, video and audio interfaces, controllers as the console sees them, Triforce |
| `Source/Core/Core/IOS/` | `core` | Emulated behaviour | The Wii's system software as emulated |
| `Source/Core/Core/PowerPC/` | `core` | Emulated behaviour | Interpreter, cached interpreter, JITs, MMU, caches. The JIT *infrastructure* (block cache, code space, register caches) is host-side code that encodes emulated behaviour: read [03](03-jit-infrastructure.md) before touching it, and treat any change as emulated behaviour |
| `Source/Core/Core/DSP/`, `Source/Core/Core/HW/DSPHLE/`, `Source/Core/Core/HW/DSPLLE/` | `core` | Emulated behaviour | The audio DSP |
| `Source/Core/Core/HLE/`, `Source/Core/Core/Boot/` | `core` | Emulated behaviour | High-level replacements of game functions; booting discs, DOLs, ELFs and WADs |
| `Source/Core/Core/Debugger/`, `Source/Core/Core/FifoPlayer/` | `core` | Mixed: the tools' UI and file handling are host-side, what they read and replay is emulated behaviour | [09](09-testing-debugging-tools.md) |
| `Source/Core/VideoCommon/` | `videocommon` | Mixed | [05](05-videocommon.md#2-map) has the per-file split |
| `Source/Core/VideoBackends/` | `videoogl`, `videovulkan`, … | Host-side, except `Source/Core/VideoBackends/Software/` | [06](06-vulkan-backend.md) for Vulkan |
| `Source/Core/AudioCommon/` | `audiocommon` | Host-side | Mixer (`Mixer.cpp`), output streams (cubeb, OpenSL ES on Android, WASAPI, OpenAL), surround decoding |
| `Source/Core/InputCommon/` | `inputcommon` | Host-side | Host controller back ends (`Source/Core/InputCommon/ControllerInterface/`), the mapping and expression system. How an emulated controller behaves lives in `Source/Core/Core/HW/` (emulated) |
| `Source/Core/DiscIO/` | `discio` | Mixed | Host-side: container formats and their readers (`Blob.cpp`, `WIABlob.cpp`, `CompressedBlob.cpp`, `CISOBlob.cpp`, `WbfsBlob.cpp`, `MultithreadedCompressor.h`). Emulated behaviour (console disc and file-system structure): `VolumeGC.cpp`, `VolumeWii.cpp`, `VolumeWad.cpp`, `FileSystemGCWii.cpp`, `DiscScrubber.cpp`, `VolumeVerifier.cpp`, `WiiEncryptionCache.cpp`, `LaggedFibonacciGenerator.cpp` |
| `Source/Core/UICommon/` | `uicommon` | Host-side | Game list cache, resource packs, user directory set-up |
| `Source/Core/DolphinQt/`, `Source/Core/DolphinNoGUI/`, `Source/Core/DolphinTool/`, `Source/Core/MacUpdater/`, `Source/Core/WinUpdater/`, `Source/Core/UpdaterCommon/` | front ends | Host-side | — |
| `Source/Android/` | `main` and the APK | Host-side | [07](07-android-app.md) |
| `Source/UnitTests/Common/` | `tests` | Host-side, except `Arm64EmitterTest.cpp` and `x64EmitterTest.cpp` (emitter tests: host-side, but read [04](04-jitarm64.md) first) | — |
| `Source/UnitTests/Core/`, `Source/UnitTests/VideoCommon/` | `tests` | Emulated behaviour (`CoreTimingTest.cpp`, `MMIOTest.cpp`, `Source/UnitTests/Core/PowerPC/`, `Source/UnitTests/Core/DSP/`, `Source/UnitTests/Core/IOS/`, `TextureDecoderTest.cpp`, `VertexLoaderTest.cpp` encode console behaviour); `PageFaultTest.cpp` and `PatchAllowlistTest.cpp` test host mechanisms | — |

Why this split matters more in Dolphin than in the other three projects: the generative-AI rule in `Contributing.md` (§7) forbids using a language model "to make changes related to the behavior of the emulated console". A host-side library can still hold a file that encodes console behaviour (for example `Source/Core/Common/Crypto/`), which is why the table names files.

## 4. Externals

Zone: host-side; none of it is Dolphin's own code.

- **Submodules.** `.gitmodules` lists 33 submodules, among them `Externals/Qt`, `Externals/FFmpeg-bin`, `Externals/Vulkan-Headers`, `Externals/VulkanMemoryAllocator`, `Externals/glslang/glslang`, `Externals/spirv_cross/SPIRV-Cross`, `Externals/libadrenotools`, `Externals/imgui/imgui`, `Externals/implot/implot`, `Externals/fmt/fmt`, `Externals/zstd/zstd`, `Externals/zlib-ng/zlib-ng`, `Externals/lz4/lz4`, `Externals/curl/curl`, `Externals/rcheevos/rcheevos`, `Externals/mGBA/mgba`, `Externals/SDL/SDL`, `Externals/gtest`, `Externals/cpp-ipc/cpp-ipc`, `Externals/watcher/watcher`. Most submodules sit inside a wrapper directory with Dolphin's own `CMakeLists.txt` (for example `Externals/fmt/`); a few are checked out directly at the first level (`Externals/Qt`, `Externals/FFmpeg-bin`, `Externals/Vulkan-Headers`, `Externals/VulkanMemoryAllocator`, `Externals/gtest`, `Externals/libadrenotools`). `Readme.md` says to run `git submodule update --init --recursive` before building; in the pinned clone the submodules are not checked out.
- **Vendored copies** (in the tree, not submodules): `Externals/Bochs_disasm` (x86-64 only), `Externals/FatFs`, `Externals/FreeSurround` ("There is no system FreeSurround library"), `Externals/LZO`, `Externals/liblzma`, `Externals/libiconv`, `Externals/mbedtls`, `Externals/ed25519` (Apple and Windows only), `Externals/discord-rpc`, `Externals/expr`, `Externals/picojson`, `Externals/OpenAL` (Windows headers), `Externals/gettext` (a Windows `msgfmt.exe`), and `Externals/MoltenVK` (a script and patches).
- **Fetched at configure time.** `Externals/cubeb/CMakeLists.txt` uses `dolphin_fetchcontent_declare()` to clone cubeb from GitHub at a fixed commit and apply `cubeb.patch`; it forces `USE_AAUDIO` off, with the comment "Requires Android >= 8.0 and we target 7.0". A configure without network access fails here unless a system cubeb is found or `ENABLE_CUBEB` is off [inferred from the fetch].
- **System or bundled.** `dolphin_find_optional_system_library()` and `dolphin_find_optional_system_library_pkgconfig()` (`CMake/DolphinLibraryTools.cmake`) use a system library or fall back to the bundled one; the cache variable `USE_SYSTEM_LIBS` (`AUTO` by default; `ON` fails when a system library is missing; `OFF` always bundles) controls it. `dolphin_add_bundled_library()` always uses the copy in `Externals/`. On Android `USE_SYSTEM_Iconv` is forced off.
- **What matters on Android** (from the root `CMakeLists.txt`): `Externals/libadrenotools` is added only when `ANDROID AND _M_ARM_64` and Vulkan is on (it loads custom GPU drivers; [06](06-vulkan-backend.md) and [07](07-android-app.md)); glslang (GLSL to SPIR-V for Vulkan), VulkanMemoryAllocator, imgui, implot, the compression libraries, curl, mbedtls, rcheevos, ENet, SFML, miniupnpc (`USE_UPNP` on Android since `6825a4a9`, 1 Jul 2026 [log]). Not on Android: libusb, hidapi, SDL (`ENABLE_SDL` defaults off on Android), Qt, Discord presence (`USE_DISCORD_PRESENCE` forced to 0), SPIRV-Cross (Windows and Apple only). Audio on Android uses OpenSL ES when `find_package(OpenSLES)` succeeds (`Source/Core/AudioCommon/CMakeLists.txt`), and cubeb.
- **Licences** of third-party code are listed in `Externals/licenses.md`.

## 5. Data/Sys

Zone: mixed, per directory.

| Directory or file | What it holds | Zone |
|---|---|---|
| `Data/Sys/GameSettings/` | Per-game INI files (1,887 files at the pin): settings, patches, codes | The settings sections are host-side configuration plumbing; patches and codes in them change emulated behaviour. [08](08-config-and-game-inis.md) |
| `Data/Sys/ApprovedInis.json` | Hashes of game INIs approved for RetroAchievements hardcore mode | Host-side |
| `Data/Sys/Shaders/` | Post-processing shaders (`FXAA.glsl`, `AutoHDR.glsl`, `Data/Sys/Shaders/Anaglyph/`, `Data/Sys/Shaders/Passive/`, …) | Host-side |
| `Data/Sys/Load/GraphicMods/` | Graphics mods shipped with Dolphin | Host-side ([05](05-videocommon.md#13-custom-textures-assets-and-graphics-mods)) |
| `Data/Sys/Profiles/` | Default controller profiles (`Data/Sys/Profiles/GCPad/`, `Data/Sys/Profiles/Wiimote/`) | Host-side |
| `Data/Sys/Resources/`, `Data/Sys/Themes/`, `Data/Sys/Sounds/` | UI images, desktop themes, sounds | Host-side. The Android build deletes `Data/Sys/Themes/` from its assets |
| `Data/Sys/GC/`, `Data/Sys/Wii/`, `Data/Sys/codehandler.bin`, `Data/Sys/totaldb.dsy` | Replacement DSP ROM and coefficients, fonts, Wii data, the Gecko code handler, the function signature database | Emulated behaviour |
| `wiitdb-*.txt`, `triforcetdb-en.txt` | Game titles by id, per language | Host-side (names for the game list) |

`Source/Android/jni/CMakeLists.txt` copies the whole of `Data/Sys` into the app's assets directory, Source/Android/app/src/main/assets/Sys/, at configure time (after deleting the old copy) and then removes Sys/Themes/ there. So an edit to `Data/Sys/` reaches the APK only after CMake configures again [inferred from `file(COPY ...)` running at configure time].

## 6. The build

Zone: host-side.

### 6.1 CMake: requirements and the options that matter

- `cmake_minimum_required(VERSION 3.25...4.2.1)` (raised to 3.25 by `808a82d5`, 20 Jan 2026 [log]).
- **Compilers** (`CMakeLists.txt`, "Minimum required versions"): GCC 12, Clang 18, AppleClang 21.0.0, MSVC 19.32, MSVC toolset 143, Xcode 26.0; standard libraries libstdc++ 12 and libc++ 180000. A compiler below its minimum is a `FATAL_ERROR`; an unknown compiler is a warning. These checks were rewritten on 14 Jul 2026 (`f98c974a`, `13238340`, `24361f49`) and `5bcd55ee` (9 Oct 2026) raised Clang from 15 to 18, AppleClang to 21.0.0, Xcode to 26.0 and libc++ to 180000 "to allow use of std::jthread" [log].
- **The C++ standard** is 23 with extensions off (`Source/CMakeLists.txt`, `CMAKE_CXX_STANDARD 23`, `CMAKE_CXX_EXTENSIONS OFF`; the root file sets it for MSVC). On libc++ older than 20, `-fexperimental-library` is added, because `std::jthread` is behind it there.
- **Architecture.** x86-64 defines `_M_X86_64`; arm64 defines `_M_ARM_64` and adds `-march=armv8-a+crc` ("CRC instruction set is used in the CRC32 hash function"); any other processor is a `FATAL_ERROR` unless `ENABLE_GENERIC` is on, which defines `_M_GENERIC` and gives "a JIT-less binary". Generic builds are refused on Windows (`8366609f` [log]).

| Option | Default | What it does |
|---|---|---|
| `ENABLE_QT` | ON | The Qt desktop front end. Forced to 0 on Android |
| `ENABLE_NOGUI` | OFF (since `14e3c61d`, 7 Sep 2026 [log]) | `DolphinNoGUI`. Forced off for the Android app |
| `ENABLE_CLI_TOOL` | ON, not offered on Android | `DolphinTool` (`dolphin-tool`) |
| `ENABLE_HEADLESS` | OFF | On Android, builds an executable instead of the app library ("Lie to cmake a bit") |
| `ENABLE_VULKAN` | ON | The Vulkan back end; defines `HAS_VULKAN` |
| (none) | — | OpenGL is built on every platform except Windows on arm64 (`HAS_OPENGL`) |
| `ENABLE_GENERIC` | OFF | No JIT |
| `ENABLE_TESTS` | ON | Adds `Source/UnitTests/`; the `tests` target is `EXCLUDE_FROM_ALL` |
| `ENABLE_LTO` | OFF | Link-time optimisation |
| `ENABLE_CUBEB` | ON | cubeb audio (`HAVE_CUBEB`) |
| `ENABLE_SDL` | ON, OFF on Android | SDL3 controllers (`HAVE_SDL3`) |
| `ENABLE_LLVM` | ON | LLVM disassembler for debugging |
| `ENABLE_ANALYTICS` | ON | Opt-in analytics; nothing is sent without approval at first launch (the comment above the option) |
| `ENABLE_AUTOUPDATE` | ON | Updater (Windows and macOS front ends only) |
| `ENCODE_FRAMEDUMPS` | ON | FFmpeg frame dumps |
| `USE_RETRO_ACHIEVEMENTS` | ON | rcheevos |
| `USE_MGBA` | ON | GBA controllers through libmgba |
| `USE_UPNP` | ON | UPnP port mapping |
| `USE_DISCORD_PRESENCE` | ON, forced off on Android | — |
| `ENABLE_CCACHE` | OFF | ccache |
| `FASTLOG` | OFF | "Enable all logs" |
| `DSPTOOL` | OFF | `Source/DSPTool/` |
| `USE_SYSTEM_LIBS` | `AUTO` | §4 |
| `DISTRIBUTOR` | `None` | Name a redistributor should set for unofficial builds |
| `DOLPHIN_DEFAULT_UPDATE_TRACK` | empty | Empty disables auto-update |

### 6.2 Presets

`CMakePresets.json` (version 6) combines a generator (`ninja-generator`, `visualstudio-generator` with "Visual Studio 18 2026" and toolset v145), a build type (`release`, `debug`) and an architecture (`generic`, `x64`, `arm64`, each using `CMake/DolphinToolchain.cmake` with `ARCH`) into visible presets such as `ninja-release-arm64` and `visualstudio-debug-x64`, plus matching build presets (`ninja-build-release-arm64`, …).

### 6.3 Android through Gradle

All in `Source/Android/app/build.gradle.kts` unless named:

| Item | Value at the pin |
|---|---|
| Gradle | 9.6.1 (`Source/Android/gradle/wrapper/gradle-wrapper.properties`) |
| Android Gradle plugin, Kotlin | `agp = "9.2.1"`, `kotlin = "2.4.0"` (`Source/Android/gradle/libs.versions.toml`, the version catalog since `e8781742`, 16 Mar 2026 [log]) |
| `compileSdk`, `targetSdk` | 37, 37 |
| `minSdk` | 24 (Android 7.0, since `57a8a78d`, 12 Mar 2026 [log]) |
| `ndkVersion` | `"30.0.15729638"` |
| CMake | `version = "3.25.0+"`, `path = file("../../../CMakeLists.txt")` (the root file) |
| Java | source and target 17, with core-library desugaring |
| ABIs | `abiFilters += listOf("arm64-v8a", "x86_64")` ("We only officially support arm64-v8a and x86_64"; other ABIs need `-DENABLE_GENERIC=ON`). Moved from the `cmake` block into an `ndk` block by `5f395ab7` (27 Sep 2026); the two-ABI filter is older [log] |
| CMake arguments | `-DANDROID_STL=c++_static`, `-DANDROID_SUPPORT_FLEXIBLE_PAGE_SIZES=ON` (16 KiB pages, `14a802b5` [log]), `-DCMAKE_BUILD_TYPE=RelWithDebInfo` for every Gradle build type |
| Application id | `org.dolphinemu.dolphinemu`; the `debug` build type adds `.debug` (and `-debug` to the version name), so both install side by side |
| Build types | `release`: minified and resource-shrunk with `proguard-rules.pro`, label "Dolphin Emulator"; `debug`: `isJniDebuggable = true`, label "Dolphin Debug" |
| Signing | `release` is signed only when the Gradle properties `keystore`, `storepass`, `keyalias` and `keypass` are given; otherwise the release APK is unsigned |
| Native packaging | `jniLibs.useLegacyPackaging = true` |
| Modules | `:app` and `:benchmark` (a baseline-profile producer, `Source/Android/settings.gradle.kts`) |
| `versionName` | `git describe --always --long` with the `-0-g<hash>` or `-g<hash>` tail removed (`getGitVersion()`) |
| `versionCode` | first-parent commit count × 2, plus 1 when HEAD is not exactly a tag (`getBuildVersionCode()`) |

Build commands (`AndroidSetup.md`): open `Source/Android` in Android Studio, or run `gradlew assemble` in `Source/Android`; the APKs land in Source/Android/app/build/outputs/apk (a build output, not in the tree). The C++ unit tests are built by the same CMake run (the `targets(...)` line to skip them is commented out) and run on a device with `Tools/run-unit-tests-android.sh`, which pushes each test binary to `/data/local/tmp/dolphin-emu-tests` over adb ([09](09-testing-debugging-tools.md)).

## 7. The legal rules, and what they mean in practice

Zone: rules; they decide which zone a piece of work may touch.

`Contributing.md`, section "Legal and policies", has three parts, in this order:

1. **Trade secrets.** Anyone who knows confidential console information, from a non-disclosure agreement or leaked material, is asked not to contribute code "**at all**", even code unrelated to it, because it "greatly increases our review burden and increases the legal risk we take". Piracy is forbidden in all Dolphin channels.
2. **Generative AI** (added by `4602199f`, 8 Mar 2026 [log]). Contributions come from humans; a non-trivial generated part must be disclosed; language models may not be used "to make changes related to the behavior of the emulated console" or "to obtain information related to the console", because they "contain leaked Nintendo information".
3. **Code licensing.** Contributions after 1 December 2014 are licensed GPL-2.0-or-later.

`AGENTS.md` (added by `46db2fde`, 9 Nov 2026 [log]) adds, for AI agents: pull requests from agents "are not accepted and will be closed"; agents "must not make changes related to the behaviors of the emulated consoles"; agents "must include 🤖 in every pull request title and commit message".

In practice, for a session reading this folder:

- Use §3 to place the change. Host-side: help, and put 🤖 in every commit message the session writes; the human discloses the generated parts. Emulated behaviour: read and diagnose only.
- Do not answer questions about console hardware or system software from memory, even when the change is host-side. Name the file and class that implements it instead.
- Never open a pull request; the human does, if at all.
- The rule binds the human too: they may not use a model to learn console facts (00-ai-rules, "If the owner ever contributes to Dolphin").

## 8. Coding style

Zone: host-side.

The authority is clang-format: "In case of conflicts between this guide and clang-format rules, the latter should be followed" (`Contributing.md`, "Aims"). The version is 19.1 (`d9d00820`, 17 Mar 2025 [log]), and `Tools/lint.sh` refuses any other major.minor unless run with `--force`.

What `Source/.clang-format` sets: `ColumnLimit: 100`, `IndentWidth: 2`, `ContinuationIndentWidth: 4`, `PointerAlignment: Left` with `DerivePointerAlignment: false`, `BreakBeforeBraces: Custom` (opening braces of namespaces, classes, functions, control statements on their own line, per `Contributing.md`), `SortIncludes: CaseSensitive`, `Standard: Latest`. It lives in `Source/`, so it does not apply to `Externals/`.

Rules in `Contributing.md` that differ from common C++ habit:

- **Out-parameters are pointers, not references**, so that the call site shows the change: `Clamp(&var, 1000, 5000)`, not `Clamp(var, 1000, 5000)`.
- **Naming:** types and functions UpperCamelCase with abbreviations in capitals (`IPCCommandType`); variables lower_snake_case; compile-time constants in capitals; prefixes only `g_`, `m_`, `s_`; no Hungarian notation. Older code does not always follow this (for example `bVSyncActive` in `VideoConfig`).
- **No `/* */` comments**; `//` only.
- **A single-statement body goes on its own line**, never on the line of its `if` or `while`. Empty loops use `{}`, not `;`. Infinite loops are `while (true)`, not `for (;;)`.
- **Class layout:** `public`, `protected`, `private`; within each, constructor, destructor, operators, functions, variables; static variables first. Classes not meant for inheritance are `final`; overrides use `override`, or `final` when they must not be overridden again.
- **`auto` only where the type is obvious** without opening another file.
- **Includes:** own header, standard library, system headers (in `#ifdef` unless the file is system-specific), then Dolphin headers, each group alphabetical, paths relative to `Source/Core`. `#pragma once`.
- **Prefix increment** in for-loops; `nullptr`, never `NULL`; no `using namespace` in headers.
- **Android:** Kotlin in the official Kotlin style; Java with `Source/Android/code-style-java.xml` (`AndroidSetup.md` tells you to reformat Java and Kotlin before a pull request).

How to run the checks:

```
git diff --cached --name-only | grep -E '[.](cpp|h|mm)$' | xargs -I {} clang-format -i {}
ln -s ../../Tools/lint.sh .git/hooks/pre-commit
```

`Tools/lint.sh` checks the staged files (or the commit given as its argument): clang-format on `.cpp`, `.h` and `.mm` files under `Source`, a newline at the end of each file, and Java files through Android Studio's bin/format.sh (it needs `ANDROID_STUDIO_ROOT`). It does not check Kotlin. It prefers `clang-format-19.1` or `clang-format-19` on the path over plain `clang-format`.

## 9. Pull requests, commit messages and releases

Zone: host-side.

- **The tree documents no pull-request procedure** beyond formatting and the legal rules; `Readme.md` links the GitHub project, the issue tracker and the buildbot (`dolphin.ci`). There is no `.github/` directory in the tree. Merges into master are GitHub merge commits, "Merge pull request #N from user/branch": 580 of them between 1 Jan 2026 and the pin, besides 4 merges of release-prep branches [log].
- **Commit subjects use a component prefix.** Of 934 non-merge commits in 2026, about 770 have the form "Prefix: text" (762 to 787, depending on how a prefix is matched) [log]. The most common prefixes: `Android` (61), `GameSettings` (45), `AMMediaboard` (45), `VideoCommon` (34), `Core` (31), `DolphinQt` (25), `CMake` (21), `GameINI` (19), `Triforce` (16). Name the class or directory touched (`JitArm64:`, `PerformanceMetrics:`, `State:`). Both `GameSettings:` and `GameINI:` are used for game INI changes.
- **The 🤖 rule** applies to every commit message an AI agent writes (`AGENTS.md`). No commit at the pin carries it [log].
- **Release numbering** (`CMake/ScmRevGen.cmake`): `DOLPHIN_VERSION_MAJOR` is "2609" at the pin, `DOLPHIN_VERSION_MINOR` "0", and the patch number is the commit count from git (0 on a tag). A release is a commit "ScmRevGen: Bump version to YYMM" on a branch `release-prep-YYMM`, tagged, then merged back ("Merge branch 'release-prep-2609'", `0d93fc03`, 23 Sep 2026 [log]). Hotfix releases add a letter: tags `2503a` and `2506a` exist in the pinned clone; `2606a` was bumped (`596d71fb`, 10 Aug 2026) and merged into `release-prep-2609` (`d085f970`) but has no tag in the pinned clone [log]. Hotfix tags are made on the release-prep branches, which the clone of master does not hold: the project's GitHub tags page (github.com/dolphin-emu/dolphin/tags, read 3 Dec 2026) lists `2603a` (17 Mar 2026), `2606a` (11 Aug 2026), **`2609a` (8 Oct 2026) and `2609b` (8 Nov 2026, "Second hotfix for 2609")**, none of whose tagged commits is in the pinned clone [web].
- **Releases in the pinned clone** (tags): 2407, 2409, 2412, 2503, 2503a, 2506, 2506a, 2509, 2512, 2603, 2606, 2609 (`f84df020`, 23 Sep 2026). The pin is `2609-336-g44f6a703`. The clone has no 2609a or 2609b tag or version bump, because those were made off master (above); master's `ScmRevGen.cmake` still says 2609. Some tag names are also valid abbreviated hashes, so `git log 2609` warns "refname is ambiguous": use refs/tags/2609.

## 10. Licences and file headers

Zone: host-side.

- Dolphin is GPL-2.0-or-later (`Readme.md`, `COPYING`). Dolphin's own source files start with two lines (28 `.cpp`, `.h`, `.kt` and `.java` files under `Source/` have no SPDX line at the pin, for example `Source/PCH/nopch/pch.h`):

```cpp src=Source/Core/Core/Core.cpp
// Copyright 2008 Dolphin Emulator Project
// SPDX-License-Identifier: GPL-2.0-or-later
```

- A new file uses the year it is created. At the pin 2,357 files under `Source/` carry `GPL-2.0-or-later` (2,365 SPDX lines: a few files hold two); a few carry `MIT` (49), `CC0-1.0` (13), `MPL-2.0` (5), `BSD-3-Clause` (3) or `Apache-2.0` (2), for code taken from elsewhere. `LICENSES/` holds texts for BSD-3-Clause, CC0-1.0, GPL-2.0-or-later and MIT only.
- `Tools/update-license-headers.sh` is stale: it writes the old three-line "Licensed under GPLv2+" header, not the SPDX form. Copy the header from a neighbouring file instead.
- New third-party code goes into `Externals/` with its licence, and a line in `Externals/licenses.md`.

## Invariants

- **I1. Every new source file under `Source/` gets the copyright and SPDX lines** (§10; 28 older files lack them). Broken: a review comment; the header is how the project records the licence.
- **I2. `Source/.clang-format` with clang-format 19.1 is the style.** `Tools/lint.sh` enforces the version. Broken: a diff full of reformatting, from a different clang-format version.
- **I3. The Android native build is the root CMake build.** `externalNativeBuild.cmake.path` points at `../../../CMakeLists.txt`; options set for desktop apply to Android unless the root file overrides them for `ANDROID` (§6.1). Broken: an option added only to a desktop path is silently missing or present on Android.
- **I4. `Data/Sys/` reaches the APK by a configure-time copy** (`Source/Android/jni/CMakeLists.txt`). Broken: an edited game INI does not appear in a rebuilt APK until CMake configures again [inferred].
- **I5. The Android version code comes from the first-parent commit count** (`getBuildVersionCode()`). Broken: a shallow clone gives a far smaller count (1,491 first-parent commits are visible in the pinned clone) and so an APK with a lower version code than an installed official build, which Android will not install over it [inferred].
- **I6. Emulated-behaviour code is not written by an AI**, whatever library it sits in (§3, §7).

## Pitfalls

- **P1. Building on a host without the submodules.** The submodule directories are empty until `git submodule update --init --recursive`; CMake then falls back to system libraries where it can (`USE_SYSTEM_LIBS` `AUTO`) and fails where it cannot.
- **P2. Building offline.** cubeb is fetched from GitHub during configure (§4).
- **P3. Trusting `Tools/update-license-headers.sh`** (§10).
- **P4. Using `git log 2512` or `git log 2609`.** Ambiguous with hashes (§9).
- **P5. Reformatting with the wrong clang-format.** `d9d00820` moved to 19.1 and `bf554edf` (23 Apr 2025) added three rules (InsertNewlineAtEOF, RemoveSemicolon, RequiresClausePosition) and applied them to eight files [log]; another version produces unrelated changes.
- **P6. A Windows checkout with CRLF line endings.** `Contributing.md` asks Windows users to check out Unix line endings "to keep clang-format simple".
- **P7. Forgetting that the debug APK is another app.** `org.dolphinemu.dolphinemu.debug` has its own external files directory, so its own user directory and settings unless both apps use the legacy shared folder [inferred] ([08](08-config-and-game-inis.md#3-where-the-files-live)).

## How to change it

Zone: host-side changes only.

- **Add a CMake option.** Add `option(NAME "text" DEFAULT)` in the root `CMakeLists.txt` near the others; if it must differ on Android, set it inside an `if(ANDROID)` block as `ENABLE_SDL` does; turn it into a definition with `add_definitions()` next to the library it gates. Imitate `14e3c61d` (a default change) or `fd8391a8` (the ccache toggle) [log].
- **Add an external library.** Follow the "NOTES about adding Externals" comment in the root `CMakeLists.txt`: prefer a target or `find_package`; link statically; put the wrapper `CMakeLists.txt` in the first-level directory ("Externals/zlib/CMakeLists.txt (that is: NOT in some Src/ subdirectory)"); call `dolphin_find_optional_system_library()` or `dolphin_add_bundled_library()`; add the licence to `Externals/licenses.md`.
- **Change an Android build setting.** Edit `Source/Android/app/build.gradle.kts` or the version catalog `Source/Android/gradle/libs.versions.toml`. Imitate `aeb3fec0` ("Android: Update dependencies and build tools", 12 Jul 2026) [log].

## How to check

- **Configure and build (desktop, arm64):** `cmake --preset ninja-release-arm64`, then `cmake --build --preset ninja-build-release-arm64`.
- **Unit tests:** build the `unittests` target, which builds `tests` and runs ctest with `--output-on-failure` (`Source/UnitTests/CMakeLists.txt`). On a phone: `Tools/run-unit-tests-android.sh` from the directory that holds the test binaries (its header names Source/Android/app/.cxx/cmake/debug/arm64-v8a/Binaries/Tests, a build output).
- **Style:** `Tools/lint.sh` exits 0 with no output when the staged files are clean.
- **Android APK:** `gradlew assemble` in `Source/Android`; the APKs are in Source/Android/app/build/outputs/apk.
- **The version a build reports:** `DOLPHIN_WC_DESCRIBE` and `DOLPHIN_VERSION_MAJOR` in `CMake/ScmRevGen.cmake`; on Android, `versionName` (`getGitVersion()`).

## In flux at the pin

- The build requirements moved in 2026: CMake 3.25 (`808a82d5`), compiler and standard-library checks (`f98c974a`, `13238340`, `24361f49`), `std::jthread` (`5bcd55ee`), `abiFilters` (`5f395ab7`) [log].
- Desktop audio back ends are being removed: ALSA (`2c2f3351`, 15 Nov 2026) and PulseAudio (`ea55bd0d`, 16 Nov 2026) [log].
- The AI rules are new: `4602199f` (Mar 2026), `46db2fde` (Nov 2026) [log]. Re-read `AGENTS.md` and `Contributing.md` before relying on §7.

## Terms

- **Host-side:** code about the computer or phone Dolphin runs on (UI, build, host graphics and audio, configuration plumbing, tools).
- **Emulated behaviour:** code that implements how the console behaves. An AI does not write it.
- **Submodule:** a git submodule under `Externals/`. **Vendored:** third-party source copied into the tree.
- **Release-prep branch:** `release-prep-YYMM`, on which a release is bumped and tagged before it is merged back into master.
- **Generic build:** `ENABLE_GENERIC`, no JIT.

## Not covered

- The desktop front ends (`Source/Core/DolphinQt/`, `Source/Core/DolphinNoGUI/`), the updaters, and the Windows and macOS packaging, beyond their names.
- The wiki's build pages (`Readme.md` links them; not read). The buildbot's configuration is not in the tree.
- `CMake/DolphinToolchain.cmake`, `CMake/FlagsOverride.cmake` and the `Find*.cmake` modules beyond their names. The Flatpak manifest beyond its runtime.
- The Android app's Kotlin and Java code, its manifest and the baseline-profile module: [07](07-android-app.md).
- The JIT and the emitters: [03](03-jit-infrastructure.md), [04](04-jitarm64.md). Testing tools: [09](09-testing-debugging-tools.md).
- History before January 2024 (the clone is shallow).

<!-- anchors-ignore: libmain.so | built by Gradle from the CMake target "main" -->

# Dolphin in 2026: what moved, what shipped, what is open

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** you need to know whether a behaviour you remember is still true; you are deciding which Dolphin release a phone should run; you are about to read or review a 2026 commit and want its context; you want to know whose commits to study for an area; you are refreshing the other Dolphin files.
> **Read first:** [01](01-tree-build-contributing.md) (tree, build, release scheme). The per-area files hold the mechanisms; this file holds the history that connects them and links to them.
> **Covers:** `git log` of the pinned clone from September 2025 to the pin (merges with `--first-parent`, non-merge commits per path), `git tag`, `git describe`; the full text of about thirty commits named below; GitHub's tags and open pull requests pages, and the project's progress reports for 2603, 2606 and 2609, read on 3 Dec 2026. Dates: a non-merge commit is dated by its author date, a merge by the day it was merged; the two can differ by months.

Zone: **mixed, and marked per line.** Every change in this file is labelled **host** (host-side: an AI may help a human, who discloses it) or **emu** (emulated behaviour: read to diagnose, never written by an AI) ([00-ai-rules](../00-ai-rules.md#dolphin)). Emulated-behaviour commits are named by their subject line and the area they touched, and nothing more.

## 1. The model in one screen

- **Cadence.** Four releases a year, named YYMM: 2512 (21 Dec 2025), 2603 (11 Mar 2026), 2606 (24 Jun), 2609 (23 Sep). Lettered hotfixes follow on release branches: 2603a, 2606a, 2609a, 2609b. The pin is development build `2609-336` (`git describe`). Between tags the project merges 130 to 230 pull requests per quarter (§3).
- **2026 in numbers** [log]: 934 non-merge commits and 583 first-parent merges since 1 January, by 86 authors. The busiest directories: `Source/Core/Core/HW/` (194 commits, mostly emu), `Source/Core/DolphinQt/` (142), `Source/Android/` (132), `Source/Core/Common/` (97), `Data/Sys/GameSettings/` (81), `Source/Core/VideoCommon/` (76). The Vulkan back end had 11 and `Source/Core/Core/PowerPC/JitArm64/` 25.
- **What changed for a reader of the code, by area:**
  - **Android:** the app is now all Kotlin, gained NetPlay (Compose), RetroAchievements, global hotkeys, and custom GPU drivers on any arm64 device; `minSdk` 24, `targetSdk` 37, NDK 30 (§4.1).
  - **Host graphics:** driver workarounds can finally use a Vulkan driver version (`003c61b7`), and the first Qualcomm entry with a version range arrived (`4ba37f1d`, shipped in 2609b). A draw can now be captured and executed later (`4fb368cf`) (§4.2).
  - **Core structure:** the emulation thread became the CPU thread in dual core (`6416b0a6`), `RunOnCPUThread()` became non-blocking (`201aa659`), any thread may drive start/stop (`458bb05a`), Android's `HostThreadLock` is gone (`c73dde21`) (§4.5).
  - **Build:** C++23, CMake 3.25, CMake replaced the Visual Studio projects, cubeb fetched with FetchContent and built with Rust when available, ALSA and PulseAudio removed (§4.6).
  - **Project:** an AI policy in `Contributing.md` (in 2606 and later) and `AGENTS.md` (development builds after 2609 only); a wave of security fixes for crafted files and NetPlay packets, many found with AI tools per the project's own report (§4.9, §4.10).
- **For a Snapdragon phone, the one change that matters most:** releases 2609 and 2609a show wrong colours on Qualcomm Android drivers from `0x802bc000` (Vulkan) or 700 (OpenGL); 2609b and later carry the workaround. The Fold 7's driver `0x80320027` [F7] is in that range [inferred] (§8).

## 2. Map

| Area | What moved, Sep 2025 to the pin | Where in the tree | The file with the mechanism |
|---|---|---|---|
| Android app | Kotlin conversion finished, NetPlay, hotkeys, drivers, SDK levels | `Source/Android/` | [07](07-android-app.md) |
| Vulkan and driver workarounds | `driverVersion`, Adreno TEV entry, Mali/any-vendor drivers, render-pass hazards | `Source/Core/VideoBackends/Vulkan/`, `Source/Core/VideoCommon/DriverDetails.cpp` | [06](06-vulkan-backend.md#4-driver-workarounds-driverdetails) |
| Video infrastructure | presentation settings, draw split, resources and materials, texture-cache refactors, ARM64 decoders | `Source/Core/VideoCommon/` | [05](05-videocommon.md#16-history-january-2025-to-the-pin) |
| ARM64 JIT and shared JIT code | block-cache data structures, `FixupBranch`, Branch Watch cost, FP accuracy (emu) | `Source/Core/Core/PowerPC/JitArm64/`, `Source/Core/Core/PowerPC/JitCommon/` | [04](04-jitarm64.md#14-20252026-history-of-this-directory-by-theme), [03](03-jit-infrastructure.md#in-flux-at-the-pin) |
| Core host structure | thread roles, `RunOnCPUThread()`, globals into `Core::System` | `Source/Core/Core/Core.cpp`, `Source/Core/Core/System.cpp` | [02](02-core-threads-timing-state.md#in-flux-at-the-pin) |
| Build and dependencies | C++23, CMake presets, FetchContent, audio back ends | `CMakeLists.txt`, `CMake/`, `Externals/`, `Source/Android/gradle/libs.versions.toml` | [01](01-tree-build-contributing.md#in-flux-at-the-pin) |
| Desktop UI | ConfigControls, OSD pane, debug mode simplified | `Source/Core/DolphinQt/` | [08](08-config-and-game-inis.md#how-to-change-it) |
| Tests and tools | logging cost, `SPSCQueue`, texture-decoder test, FIFO bounds | `Source/UnitTests/`, `Source/Core/Common/Logging/` | [09](09-testing-debugging-tools.md#in-flux-at-the-pin) |
| Policy | `Contributing.md` "Generative AI", `AGENTS.md` | `Contributing.md`, `AGENTS.md` | [00-ai-rules](../00-ai-rules.md#dolphin) |

## 3. How releases are cut, and what the clone holds

Zone: host-side (project process).

- **The release commit** is "ScmRevGen: Bump version to NNNN", made on a branch named `release-prep-NNNN`, tagged, then merged back into master: `0d93fc03` merges `release-prep-2609` (tag commit `f84df020`) on 23 Sep 2026 [log]. The version string comes from `CMake/ScmRevGen.cmake`; a development build is the tag plus the commit count, so the pin describes as `2609-336`.
- **Hotfixes are cherry-picks with new hashes.** `release-prep-2606a` holds 16 commits after `refs/tags/2606`, ending in `596d71fb` ("Bump version to 2606a", 10 Aug 2026). The same fix exists twice: `6376e0c1` on the hotfix branch and `8a90cbf6` on master, both "IOS/FS: Fix loading savestate when files are open" (emu) [log]. That branch reached master only through `d085f970`, which merged it into `release-prep-2609`.
- **Which tags the clone has.** 2503a and 2506a are present. 2603a, 2606a, 2609a and 2609b are not: GitHub's tags page lists 2603a (17 Mar 2026), 2606a (11 Aug 2026), 2609a (8 Oct 2026, "First hotfix release for 2609") and 2609b (8 Nov 2026, "Second hotfix for 2609") [web: github.com/dolphin-emu/dolphin/tags, read 3 Dec 2026]. Their commits (GitHub shows 5e7cc91, c77bbaa, 409881c and 3a5b374) are not in the clone, so `git log 2609..2609b` cannot be run here.
- **Tag names collide with hashes.** `git log 2609` warns "refname '2609' is ambiguous"; write `refs/tags/2609` ([01](01-tree-build-contributing.md#pitfalls), P4).
- **No CI configuration in the tree.** Builds come from the project's buildbot; the 2609 progress report says the macOS build machine was compromised from 8 to 15 Aug 2026 through a macOS Screen Sharing flaw, that builds made then (2606-294 to 2606-302 and 2606a for macOS) were analysed and found clean, and that Windows, Android and Linux builds were unaffected [doc: dolphin-emu.org/blog/2026/09/24/dolphin-progress-report-release-2609/, 24 Sep 2026, updated 17 Nov 2026].

Commit counts between tags [log: `git rev-list --count`, all / non-merge / first-parent]:

| Window | All | Non-merge | First-parent |
|---|---|---|---|
| 2509 → 2512 | 586 | 365 | 225 |
| 2512 → 2603 | 466 | 303 | 166 |
| 2603 → 2606 | 444 | 265 | 183 |
| 2606 → 2609 | 406 | 260 | 149 |
| 2609 → pin | 336 | 201 | 136 |

## 4. By area: what changed and what is still moving

### 4.1 The Android app

Zone: host. Mechanisms in [07](07-android-app.md).

What a reader of `Source/Android/` meets today that was not there a year earlier [log]:

| Change | Commits (merge) | What it means for the code |
|---|---|---|
| All Kotlin | 26 commits titled "Convert … to Kotlin" since Sep 2025, from `8ee767f2` (7 Nov 2025) to `c93af1d3` (30 Apr 2026), all by Simonx22 | No `.java` file remains under `Source/Android/` [src: `git ls-files`]; `Tools/lint.sh` checks no Kotlin ([09](09-testing-debugging-tools.md#pitfalls), P7) |
| Settings written at once | `82c86221` (merge `35c5b51b`, Nov 2025) | A crash no longer loses an edit made in the settings screen [inferred from the subject; the message has no body, and the diff drops the save-on-close condition and the "settings saved" toasts] |
| RetroAchievements | merge `f4f7424a` (Nov 2025) | Pausing can be refused by achievements code; `c3be0495` (Jul 2025) made `onPause` override that ([11](11-recipes-and-pitfalls.md#3-walk-throughs-of-host-side-changes)) |
| Input hotplug reworked | `bd92388d` (merge `1cc9e835`, Feb 2026) | |
| `minSdk` 24 | `57a8a78d` (merge `66db206e`, Mar 2026) | The 2606 report gives the reason and says 0.0003 % of Android users ran older versions [doc: progress report 2606, 25 Jun 2026] |
| `HostThreadLock` removed | `c73dde21` (merge `eb44b64c`, 1 May 2026) | §4.5 |
| NetPlay | merge `e2ab15aa` (Jun 2026, 44 files, 4,580 lines added) | Jetpack Compose UI under `Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/netplay/` |
| compileSdk/targetSdk 37, NDK 30 | `aeb3fec0` (merge `990b4212`, Jul 2026) | Also renamed a constant in an emu file to avoid a macro clash with the NDK 30 headers ([11](11-recipes-and-pitfalls.md#36-a-build-system-or-dependency-update)) |
| Game list from `TitleDatabase`, coroutines | `49ebb1cf` (merge `584366cb`, Nov 2026) | |
| `abiFilters` under `ndk {}` | `5f395ab7` (merge `bb3558a7`, Sep 2026) | Compose had pulled in a 32-bit native library, which made Google Play offer the app to 32-bit devices where it crashed; fixed in 2609a [doc: progress report 2609] |
| `ACCESS_LOCAL_NETWORK` for NetPlay | `36128b98` (merge `f87e849a`, Oct 2026) | Asked for on Android 17 and later only; in 2609a [doc] |
| Global hotkeys, battery-aware polling | `98c229ef`, `f0ef8001`, `9e6659a2` (merge `c4856ead`, Oct 2026) | `Source/Android/jni/HotkeyScheduler.cpp` |
| Menu hotkey | `5e03c37c` (merge `1c5badad`, 29 Nov 2026) | Its message says the author would like to refactor `HotkeyManager` later for Android-only hotkeys |
| Custom drivers on any vendor | `a8fc326a` (Mali, merge `613db73a`), `847ac88a` (merge `6b78bcf3`, 2 Dec 2026) | below |

**Exemplar, read in full: `847ac88a` ("Android: Allow custom drivers regardless of GPU vendor", 27 Nov 2026).** Before it, `SupportsCustomDriver()` in `Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp` returned true only on API 28 or later and when `/dev/kgsl-3d0` (Adreno) or, since `a8fc326a`, `/dev/mali0` existed. The message gives the reason for dropping the check: a user reported custom drivers for Xclipse. The commit also deleted two JNI functions in `Source/Android/jni/GpuDriver.cpp`, `supportsForceMaxGpuClocks` and `forceMaxGpuClocks` (the latter called `adrenotools_set_turbo()`), and their Kotlin `external fun` declarations; nothing in the Kotlin code called them [log: `git grep` at `847ac88a^` finds only the declarations]. So at the pin Dolphin has no GPU-clock control at all, and the custom-driver option is offered on every arm64 device with API 28 or later. On an Adreno phone nothing changes except that dead code is gone.

**Still moving:** the hotkey refactor proposed in `5e03c37c`; open pull requests on driver metadata, ChromeOS keyboards and directory initialisation (§6).

### 4.2 Vulkan, driver workarounds and other host graphics

Zone: host, except where a workaround lands in a shader generator (marked).

- **Driver versions reach `DriverDetails`.** `VulkanContext::PhysicalDeviceInfo` had a `u32 driverVersion;` member, with no initialiser, that `InitDriverDetails()` passed to `DriverDetails::Init()`, but the constructor never set it. `003c61b7` (16 Aug 2026, "For use with DriverDetails") added the one line `driverVersion = properties.driverVersion;` [log]. Before it, any Vulkan bug entry with a version range compared against a value nobody had filled in ([06](06-vulkan-backend.md#pitfalls), P5).
- **The first Android entry that uses it: `4ba37f1d`** ("Work around Adreno TEV zero input miscompilation", 1 Oct 2026; merged with `003c61b7` in `eb236466`, 4 Oct). It adds `BUG_BROKEN_TEV_COLOR_ZERO` to `Source/Core/VideoCommon/DriverDetails.h`, two rows in `m_known_bugs` (OpenGL from 700.0, Vulkan from `0x802bc000`, both Qualcomm on Android, no end), its `to_string()` name "broken-tev-color-zero", and a branch in `WriteStage()` of `Source/Core/VideoCommon/PixelShaderGen.cpp` that, when `HasBug()` is true, substitutes a uniform-backed expression for a constant operand so the driver's compiler cannot fold it. The generator branch is **emu** (shader generation); the bug entry and its gating are host. The 2609b change log lists "Fixed an issue where colors are corrupted on Adreno GPUs when using driver versions 0.7xx.xx+" [doc: progress report 2609, "Hotfix Release 2609b"].
- **What the matcher does with the number.** `DriverDetails::Init()` stores the version as a double; an entry applies when `m_versionstart <= m_version` (or is −1) and `m_versionend > m_version` (or is −1) (`DriverDetails.cpp`, the loop over `m_known_bugs`). For Vulkan the raw `driverVersion` is cast with `static_cast<double>` in `VulkanContext::InitDriverDetails()`, so the range is in the driver's own encoding. Exception: on macOS, `DriverDetails::Init()` replaces the version with the macOS version (major × 100 + minor) for Metal and for Vulkan through MoltenVK (`DRIVER_PORTABILITY`).
- **Retiring a workaround, done properly:** `98ca6537` gave `BUG_BROKEN_DISCARD_WITH_EARLY_Z` an end version (macOS 14) and `26e58ea3` then removed the code path and put a `PanicAlertFmtT()` in `PopulateBackendInfoFeatures()` for older macOS (both 9 Jan 2026, merged `5e95d5e7`, Apr 2026) [log]. An open pull request does the same for old Adreno entries (#14819, §6).
- **Render passes and present:** `e599ae37` (Oct 2025) added `PrepareForRenderPass()` against hazards when a pass restarts; `b80e1784` (Jul 2025) one present semaphore per swap-chain image ([06](06-vulkan-backend.md#pitfalls), P2, P3).
- **The draw interface:** `4fb368cf` ("split draw calls into separate commit and render steps", merge `d182533d`, 1 Nov 2026, 10 files) adds `SubmittedDrawCallData` (pipeline, framebuffer, index and vertex bases, bound textures) and `DrawSubmittedDrawData()` to `Source/Core/VideoCommon/VertexManagerBase.h`, with a few lines in each back end's vertex manager, so a draw can be recorded and replayed later ([05](05-videocommon.md#in-flux-at-the-pin)).
- **Back-end choice.** `f708ac2b` (merge `370585aa`, Oct 2026) made Vulkan the default on Linux and, in the same edit, wrote down that Android keeps OpenGL first in `VideoBackendBase::GetAvailableBackends()` "due to OpenGL supporting more features" (that order was already in effect on Android). GLX was removed in `fc470915` (Apr 2026); EGL remains.
- **Still moving:** #14819 (old Adreno entries get end versions), #13885 (`vkGetPhysicalDeviceFeatures2`), #13222 (Vulkan DRM/KMS), #14483 (an Android Vulkan crash moving between windowed and full screen) (§6).

### 4.3 The ARM64 JIT and the shared JIT code

Zone: host for data structures and the emitter; **emu** for instruction handlers. Detail in [04](04-jitarm64.md#14-20252026-history-of-this-directory-by-theme) and [03](03-jit-infrastructure.md#in-flux-at-the-pin).

- Host: `c1a26808` (Feb 2026, `RangeSet` for `physical_addresses`), `94070473` (Aug, lazy bit sets), `4c9019d6` (Sep, a vector per block in the fault maps), `819553ea` (Aug, smaller `FixupBranch`, merged 15 Nov), `c9457cf9` (Feb, Branch Watch code emitted only while it is on). The Jit64 register cache was rewritten "using a data oriented design" (`b23f8d91`, `1704baf5`, merge `44a1e006`, 25 Nov 2026): x86-64 only.
- Emu, named only: `ffc28790` "Jit: Invalidate instruction block cache only with dcbf" (Oct 2026); `1e9c7b40` "JitArm64: Convert NaN to 0x80000000 in fctiwx" (Nov 2026); the FMA series of 2025–2026.
- Non-merge commits touching `Source/Core/Core/PowerPC/JitArm64/` per window (2509→2512, →2603, →2606, →2609): 38, 14, 3, 4, then 7 after 2609 [log]. The directory is quiet; most 2026 work there was data structures.

### 4.4 Video infrastructure

Zone: host unless marked. Detail in [05](05-videocommon.md#16-history-january-2025-to-the-pin).

- **Presentation pacing settings:** "Rush Frame Presentation" (`16260040`) and "Smooth Early Presentation" (`c2a1dce2`), merge `3fd8d072` (Nov 2025). Neither, nor `PrecisionFrameTiming`, has an Android UI entry at the pin ([07](07-android-app.md#9-the-settings-screens-with-the-keys-behind-the-performance-relevant-items)). The same merge includes `d4f68cb1`, "HW/VideoInterface: Selectively throttle on VBlank…" (emu file).
- **Graphics mods, resources and materials:** merge `0a3aac6d` (Dec 2025, resource vs asset), merge `798f581c` (Apr 2026, blur and bloom graphics mods shipped as data files under `Data/Sys/`), merge `68c3fb53` (Oct 2026, the old custom-shader feature removed). iwubcode's texture-cache refactors (merges `1ab733dd`, `ad087f36`, `a1e636d7`, `0961ec1d`); one of them, `e051e572`, says it is "in preparation for a future enhancement" ([05](05-videocommon.md#in-flux-at-the-pin)).
- **ARM64 code paths:** `6103e4f5` adds `Source/Core/VideoCommon/TextureDecoder_ARM64.cpp` with a test first (`d57e2686`), merge `97b33a25` (31 Oct 2026); merge `47075151` optimises `VertexLoaderARM64.cpp`. Both decode console data formats: **emu**, though they run only on ARM64 hosts.
- **Metrics:** `f9c3f06f` moved `PerformanceMetrics` into `Core::System`; `63557b8a` fixed the FPS figure on Windows after a multi-second delay.

### 4.5 The core's host-side structure

Zone: host. Mechanisms in [02](02-core-threads-timing-state.md#5-threads-at-run-time).

The thread roles changed in three steps [log, messages read in full]:

1. `458bb05a` and `068947e2` (May 2025, merged `b6e062f2` on 16 Nov 2025): "By letting threads other than the host thread use things like CPUThreadGuard…"; `IsHostThread` removed. The message keeps one limit: some functions still cannot be called from the CPU thread or threads it may block on, such as the GPU thread. `Core.h` now says `Init()`, `Stop()` and `Shutdown()` "can be called from any thread that isn't launched by the emulator core".
2. `6416b0a6` (merge `3d764f7b`, Oct 2025): in dual core, `EmuThread()` spawns the video thread and becomes the CPU thread, instead of the reverse; `700abd68` sets AsyncRequests passthrough once at start-up.
3. `201aa659` (merge `64d40316`, Feb 2026): `RunOnCPUThread()` never blocks. It followed `2d9f317f` (Nov 2025), which had made a static completion flag local because two waiting callers would race.

**Exemplar: `c73dde21` ("Android: Remove HostThreadLock", 29 Apr 2026).** It deleted `Source/Android/jni/Host.h` and its `.cpp`, a 30-line header around one static mutex whose own comment read "The Core only supports using a single Host thread… TODO: The above isn't true anymore, so we should get rid of this class", and every `HostThreadLock guard;` in `MainAndroid.cpp` and `ActivityTracker.cpp`. `068947e2` had left it in place a year earlier, "in part because the HostThreadLock in NativeConfig.cpp still serves a purpose, and in part to make any issues easier to bisect". So since 2606, JNI entry points such as `PauseEmulation` call `Core::SetState()` straight from the Kotlin caller's thread with no app-level serialisation [inferred from the diff]. Code written from an older memory of the app (take the lock before calling the core) is wrong at the pin.

**Globals into `Core::System`** continue (`f9c3f06f`, Mar 2026; `1822e385`, Oct 2026, the EFB interface without a global framebuffer manager). The singleton accessor is still spreading, not shrinking: `System::GetInstance()` appears 372 times at 2509, 393 at 2603, 399 at 2609 and 405 at the pin [src: `git grep -c` over `Source/` at each tag].

### 4.6 Build system and dependencies

Zone: host. Detail in [01](01-tree-build-contributing.md#6-the-build).

| Change | Commit | Note |
|---|---|---|
| C++23 for non-MSVC compilers | `cc2db2ce` (merge `cc0ce62e`, Jan 2026) | `Contributing.md` says C++23 since merge `00beaa84` (Jul 2026) |
| CMake 3.25 minimum | `808a82d5` | inside the Visual Studio replacement |
| CMake replaces the Visual Studio solution | `d2833fb7` … (merge `707d3c7a`, 24 Jul 2026, 137 files, 12,161 lines removed) | presets in `CMakePresets.json` |
| FetchContent for externals; cubeb built with Rust if available | `126e725e`, `1e616ee2` (merge `19018c42`, Nov 2026) | then a shallow clone was added (merge `432b41f9`) and removed the next day "to prevent shallow clone failures" (merge `e5618dd2`): configure needs network access ([01](01-tree-build-contributing.md#pitfalls), P2) |
| ALSA and PulseAudio back ends removed | `2c2f3351`, `ea55bd0d` (merge `89799f7b`, 28 Nov 2026) | cubeb covers them |
| Qt 6.2 minimum enforced | merge `10d958e6` (Oct 2026) | |
| Android build tools | `aeb3fec0`, R8 pin `336f604b` then unpinned | [07](07-android-app.md#pitfalls), P3 |

**Still moving:** open pull requests move more externals to FetchContent (libusb, liblzma, zlib-ng, mGBA) and propose replacing mbedTLS with wolfSSL (§6).

### 4.7 The desktop user interface

Zone: host. `e9da2a48` (merge `0a6ed419`, Nov 2026) replaced `Settings::IsDebugModeEnabled` with `Config::IsDebuggingEnabled()`, which is false whenever hardcore mode is on; regressions followed in `f9fcde94`. `2d451da7` moved more panes to `ConfigControls`. Many crash fixes in Qt widgets came in 2026 ([11](11-recipes-and-pitfalls.md#4-a-taxonomy-of-host-side-bugs-20252026)).

### 4.8 Tooling and tests

Zone: host. Logging was made cheaper (`d02fc5f4`, `05576739`); `SPSCQueue` holds arrays per node (`17d24c62`, with its test); `3c72f4d5` made a CoreTiming test run alone; `96f81812` replaced `high_resolution_clock` with a monotonic clock. Details in [09](09-testing-debugging-tools.md#in-flux-at-the-pin).

### 4.9 The security wave

Zone: host where the parser is Dolphin's own (files, NetPlay, save-state containers); **emu** where the bounds check sits inside an emulated device. From June 2026 many fixes bound sizes and offsets read from untrusted input: GCZ (merge `ad7e7935`), DOL and ELF loaders (`a3a58341`, `00626b26`), NetPlay LZO and packets (`da1aad51`, `21f12fdc`, `8c16ea6c`), NAND import path traversal (`aabea5b1`), save-state LZO (`4a70679d`), restored FIFO pointers (`f5438ce0`), FIFO-log memory updates (`a95137ad`), dynamic input textures (`85e0ef84`) [log]. The 2609 report says the project received more than ten security reports in 2026 against one in 2024 and none in 2025, attributes the rise to AI-assisted scanning, and asks reporters to use GitHub's private vulnerability reporting [doc: progress report 2609, "Brace for Impact!"]. Thirteen 2026 commits are by one author, Acts1631 [log].

### 4.10 Project policy

Zone: host (project process). `4602199f` ("Contributing.md: Add policy on LLM contributions", written 8 Mar 2026, merged `12935d5b` on 20 Mar) is first in release 2606, not 2603 [log: `git tag --contains`]. `46db2fde` ("Add AGENTS.md.", merged `36982a2b` on 10 Nov 2026) is in no release tag in the clone. The texts and what they mean for a session are in [00-ai-rules](../00-ai-rules.md#dolphin). One merged commit already carries a disclosure: `cee23f7a` ("DolphinQt: Fix crash from stale timer event in ToolTipWidget", 19 Oct 2026) begins its body "LLM generated explaination for the LLM generated commit" (spelling as in the commit). It predates `AGENTS.md`, and no commit in the clone carries 🤖 [log: `git log --grep`].

## 5. Per release: notable changes between tags

Merge hashes are first-parent merges on master; dates are merge dates. **host** / **emu** as above.

**2512** (tag 21 Dec 2025; window from 15 Sep 2025)

| Change | Merge | Zone |
|---|---|---|
| EmuThread becomes the CPU thread in dual core | `3d764f7b` | host |
| Any thread may call former host-only core functions | `b6e062f2` | host |
| AsyncRequests without a mutex | `d065f1ae` | host |
| Rush/Smooth presentation settings | `3fd8d072` | host (pacing), one emu file |
| Vulkan render-pass hazards | `5f5cfda5` | host |
| RetroAchievements on Android; settings saved at once | `f4f7424a`, `35c5b51b` | host |
| OProfile support removed | `828e72d6` | host |
| JIT constant propagation; membase update on MSR change | `3ff49851`, `c44ea138` | emu |

**2603** (tag 11 Mar 2026)

| Change | Merge | Zone |
|---|---|---|
| C++23 | `cc0ce62e` | host |
| Setting to load the running game into memory (`CachedBlobReader`) | `cd99d488` | host |
| Legacy configuration support removed | `29a947ef` | host |
| Resources separated from assets; async compiler clears work at shut-down | `0a3aac6d`, `38a89c63` | host |
| `RunOnCPUThread()` non-blocking; save and load never block the caller | `64d40316`, `dd2b94cd` | host |
| Android input hotplug; Material 3 dynamic colours | `1cc9e835`, `01b4f8bc` | host |
| `RangeSet` in the JIT cache | `f898d75b` | host |
| Page-table fastmem | `c4b913d9` | host mechanism for an emu feature ([03](03-jit-infrastructure.md#9-fastmem-as-a-host-mechanism)) |
| Triforce support (with an Android part) | `23f5d096` | emu |

2603a (17 Mar 2026) [doc: progress report 2603]: RetroAchievements fixes, page-table fastmem disabled for one game, a macOS crash on an invalid back-end value, a hang on screenshots during FIFO playback, two build fixes (system libraries linked when disabled; an {fmt} header).

**2606** (tag 24 Jun 2026)

| Change | Merge | Zone |
|---|---|---|
| `minSdk` 24; version catalog; R8 pin | `66db206e`, `6608bca6`, `cfa6ec80` | host |
| AI policy in `Contributing.md` | `12935d5b` | project |
| `PerformanceMetrics` into `Core::System` | `210f70a5` | host |
| macOS discard workaround dropped | `5e95d5e7` | host |
| GLX removed | `d7b7c474` | host |
| Page-table fastmem switch in the UI (desktop and Android) | `914f5c56` | host |
| `HostThreadLock` removed | `eb44b64c` | host |
| Show internal (later "XFB") resolution; custom screen crop | `379a1a71`, `d3217f65` | host |
| NAND import path traversal; NetPlay chunked-data and save-banner overflows | `aabea5b1`, `21f12fdc` | host |
| "IOS/FS: Rewrite NAND savestating" | `79322e77` | emu |
| Game Boy Player; Triforce JVS rewrite | `51e83dd7`, `d9544572` | emu |

2606a (11 Aug 2026) [doc: progress report 2606]: security fixes for GCZ, DOL, ELF, NetPlay LZO, two HLE audio paths and an uninitialised-memory leak, a Wii save-state fix, a macOS build flag. In the clone these are the 16 commits of `release-prep-2606a` (§3).

**2609** (tag 23 Sep 2026)

| Change | Merge | Zone |
|---|---|---|
| CMake replaces the Visual Studio projects | `707d3c7a` | host |
| Android SDK 37, NDK 30 | `990b4212` | host |
| Android NetPlay | `e2ab15aa` | host |
| XFB resolution stat, also on Android | `774200dc` | host |
| UPnP in Android builds | `485f5cae` | host |
| Visual Studio 2026 required on Windows | `38e70fda` | host |
| ccache opt-in | `fd8391a8` | host |
| Security fixes (GCZ, DOL, ELF, NetPlay LZO) | `ad7e7935`, `a3a58341`, `00626b26`, `da1aad51` | host |
| Emulated memory size adjusted automatically | `fc9fd695` | emu |

2609a (released 7 Oct 2026 per the report; GitHub dates the tag 8 Oct) [doc: progress report 2609]: the Android local-network prompt (`36128b98`), the 32-bit Google Play listing (`5f395ab7`), the settings crash on Android 9 and older (`b5748b81`), a NetPlay adapter-port fix, a macOS boot crash. 2609b (released 7 Nov 2026 per the report; tag dated 8 Nov) [doc]: the Adreno colour fix (`4ba37f1d`), a Windows time-zone crash, a Qt slider crash, macOS translations, a crash on a corrupt graphics mod, and the save-state LZO and FIFO-log bounds (`4a70679d`, `322d8b8d`). The hotfix commits themselves are not in the clone; the master commits named are their counterparts [inferred from subjects].

**2609 → pin (development builds 2609-1 to 2609-336)**

| Change | Merge | Zone |
|---|---|---|
| Adreno TEV workaround with `driverVersion` | `eb236466` | host gate, emu generator branch |
| Mali, then any-vendor custom drivers | `613db73a`, `6b78bcf3` | host |
| Global hotkeys; menu hotkey | `c4856ead`, `1c5badad` | host |
| Game list from `TitleDatabase` | `584366cb` | host |
| Draw split into commit and render | `d182533d` | host |
| Vulkan default on Linux | `370585aa` | host |
| `AGENTS.md` | `36982a2b` | project |
| cubeb via FetchContent and Rust; ALSA and PulseAudio removed; cubeb back-end choice | `19018c42`, `89799f7b`, `2fe16286` | host |
| Debug mode simplified | `0a6ed419` | host |
| `SPSCQueue` of arrays; logging cost | `03180696`, `7dac5ec7` | host |
| Bounds: FIFO pointers, save-state LZO, FIFO updates, input textures, NetPlay buffers | `9b4d5a54`, `4a70679d`, `322d8b8d`, `85e0ef84`, `8c16ea6c` | host |
| NEON texture decoder; ARM64 vertex loader | `97b33a25`, `47075151` | emu (decoders), ARM64 only |
| Jit64 register cache rewrite; smaller `FixupBranch` | `44a1e006`, `19d0dfb0` | host |
| `dcbx` no longer clears the block cache; `fctiwx` NaN on ARM64 | `f7a0bf5b`, `fd8d4027` | emu |

Non-merge commits touching `Source/Android/` in this window: 20; `Source/Core/VideoBackends/`: 10; `Source/Core/DolphinQt/`: 32 [log].

## 6. Open at the pin: pull requests that show direction

Read on GitHub on 3 Dec 2026 [web: github.com/dolphin-emu/dolphin/pulls, filtered by "Android" and "Vulkan" and by last update]. All are **open** that day; 502 pull requests were open in total. Host-side and project topics only.

| # | Title | Opened | Last updated | Why it matters here |
|---|---|---|---|---|
| 14819 | DriverDetails: Set fixed versions for old Adreno bugs | 16 Aug 2026 | 3 Nov 2026 | Would turn some Qualcomm entries of [06 §4.2](06-vulkan-backend.md#42-every-vulkan-entry-that-can-match-on-the-fold-7) off for new drivers; adds a log message |
| 15076 | DriverPackageMetadata: Allow most fields to be missing in the meta.json file | 29 Nov 2026 | 30 Nov 2026 | Custom-driver packages with sparse metadata |
| 14483 | Android: Fix windowed to fullscreen crash using vulkan renderer | 19 Mar 2026 | 19 Mar 2026 | Surface changes, relevant to a foldable |
| 14904 | Android: stop using `InputDevice.hasKeys()` for keyboard devices on ChromeOS | 1 Oct 2026 | 2 Oct 2026 | |
| 14727 | Android: Wait for directory initialization in RiivolutionBootActivity | 12 Jul 2026 | 1 Nov 2026 | Start-up ordering |
| 14922 | Enable netplay over wifi direct on android | 7 Oct 2026 | 13 Oct 2026 | |
| 13495 | CoreTiming/VideoCommon: Add "Sync to Host Refresh Rate" setting | 8 Apr 2025 | 30 Oct 2026 | Pacing against the display; RFC label |
| 12035 | Add closed-loop latency control for Vulkan vsync | 6 Jul 2023 | 13 Nov 2026 | |
| 13885 | Vulkan: Use vkGetPhysicalDeviceFeatures2 | 18 Aug 2025 | 29 Apr 2026 | `CreateDevice()` chains no feature structs today ([06](06-vulkan-backend.md#how-to-change-it)) |
| 15032 | VideoCommon: Allow "Immediately Present XFB" to take the normal presentation path if an XFB copy didn't happen | 16 Nov 2026 | 29 Nov 2026 | |
| 15062 | Replace mbedTLS with wolfSSL | 24 Nov 2026 | 29 Nov 2026 | Touches Android per GitHub's filter |
| 15070, 15030, 15035, 15074 | libusb, liblzma, zlib-ng, mGBA to FetchContent | Nov 2026 | Nov 2026 | Configure needs network |
| 15069 | InputCommon/GCAdapter: Majorly overhauled to separate libUSB and Android code | 26 Nov 2026 | 27 Nov 2026 | |
| 14848 | Qt: Add support for static builds | 6 Sep 2026 | 3 Dec 2026 | |
| 15031 | Handle unset ANDROID_STUDIO_ROOT in lint script | 16 Nov 2026 | 16 Nov 2026 | `Tools/lint.sh` |

Not read: the diffs of these pull requests. Their titles and dates only.

## 7. Who works on what (2026, non-merge commits)

[log: `git log --no-merges --since=2026-01-01 --format=%an -- <path>`]. Names as git prints them; for whom to read, not whom to contact.

| Area | Commits | Most active authors (count) |
|---|---|---|
| All | 934 | Jordan Woyak (205), JosJuice (143), Joshua Vandaële (90), Tom Pratt (60), Dentomologist (43), Sepalani (42), Martino Fontana (38), Simonx22 (31) |
| `Source/Android/` | 132 | Tom Pratt (55), Simonx22 (30), JosJuice (25) |
| `Source/Core/VideoBackends/Vulkan/` | 11 | JosJuice (3), one each by eight others |
| `Source/Core/VideoCommon/` | 76 | iwubcode (14), JosJuice (13), Martino Fontana (8), Dentomologist (8) |
| `Source/Core/Core/PowerPC/JitArm64/` | 25 | JosJuice (13), Martino Fontana (6), Sintendo (3) |
| `CMakeLists.txt`, `Externals/` | 34, 30 | Joshua Vandaële (24, 17) |
| `Source/Core/DolphinQt/` | 142 | Joshua Vandaële (24), Jordan Woyak (24), Dentomologist (20) |
| `Source/UnitTests/` | 30 | Jordan Woyak (9), JosJuice (7), Martino Fontana (5) |
| `Data/Sys/GameSettings/` | 81 | Jordan Woyak (29), Windsurf7 (11), Martino Fontana (10) |

Translation syncs ("Translation resources sync with Transifex", 12 since Sep 2025) are committed straight to master by JosJuice; they touch only `Languages/po/` [log].

## 8. What to watch on a recent Snapdragon phone

Zone: host. For the Fold 7 (Adreno 830, Qualcomm driver `0x80320027`, Android 16 [F7: `research/STATE.md`]); Dolphin has not been run on it yet, and the NFL Street manifest sets `min_version` 2609b [F7 plan, not a measurement: `kit/manifests/nfl-street-reborn.json`].

1. **Release floor 2609b.** The TEV colour workaround (§4.2) is missing from 2609 and 2609a. Watch #14819: if old Adreno entries gain end versions, a Qualcomm driver this new may lose workarounds listed in [06 §4.2](06-vulkan-backend.md#42-every-vulkan-entry-that-can-match-on-the-fold-7).
2. **Switching between the system driver and Turnip keeps the SPIR-V caches.** Cache file names carry the API, the game ID and `ShaderHostConfig` bits (`GetDiskShaderCacheFileName()` in `Source/Core/VideoCommon/ShaderGenCommon.cpp`), not the driver or the set of driver bugs. `BUG_BROKEN_TEV_COLOR_ZERO` changes generated shader text but no host-config bit [src: no reference to it outside the generator and `DriverDetails`]. Two drivers that agree on every host-config bit would therefore share a specialised-shader file whose SPIR-V was generated for whichever ran first [inferred]. The Qualcomm driver and Turnip probably differ in at least one bit, so they keep separate files ([06](06-vulkan-backend.md#13-on-disk-caches), point 3). Two Qualcomm driver versions on either side of `0x802bc000` would not. After a driver A/B, delete the game's specialised caches before judging colours.
3. **Defaults that differ on Android.** Dual core on, precision frame timing off, OpenGL listed first (§4.2, §4.4, [08](08-config-and-game-inis.md#pitfalls), P7). The presentation settings of 2025 are INI-only on Android.
4. **Threading assumptions.** Since `c73dde21` the app serialises nothing before calling the core (§4.5). A fold that recreates the activity while emulation runs ([07](07-android-app.md#7-the-emulation-screen-and-its-lifecycle)) now reaches `Core::SetState()` from whatever thread the Kotlin code uses.
5. **Battery.** Hotkey polling stops when no hotkey is mapped (`f0ef8001`); nothing else adapts to heat or battery ([07](07-android-app.md#13-performance-related-platform-integration-what-is-there-and-what-is-not)).
6. **JitArm64 is calm.** Few 2026 commits; a regression on the phone is likelier in video, Android or driver code than in the ARM64 JIT [inferred from §4.3's counts].

## Invariants

- **I1.** A release tag's commit is a "ScmRevGen: Bump version to NNNN" commit, and `git describe` gives development builds as `<tag>-<count>`; the version code relies on it (`CMake/ScmRevGen.cmake`).
- **I2.** A hotfix commit has a different hash from its master counterpart (§3). Search by subject, never by hash, across a release branch.
- **I3.** A Vulkan `DriverDetails` entry with a version range compares the raw `driverVersion` as a double (`VulkanContext::InitDriverDetails()`), except on macOS, where `DriverDetails::Init()` substitutes the macOS version for MoltenVK; before `003c61b7` it compared an unset value.
- **I4.** A driver bug that changes generated shader text and no `ShaderHostConfig` bit is not part of any cache file name (`GetDiskShaderCacheFileName()`). Symptom when forgotten: a fix that "does nothing" until the cache is cleared [inferred].
- **I5.** Every Dolphin release since 2606 contains the AI rule in `Contributing.md`; `AGENTS.md` is master-only at the pin.

## Pitfalls

- **P1. Citing a 2026 commit by its author date as its release.** `4602199f` was written on 8 Mar 2026, before the 2603 tag, but merged after it and first released in 2606. Use `git tag --contains`.
- **P2. Assuming a hotfix tag is in the clone.** 2603a, 2606a, 2609a, 2609b are not; read the progress report's change log, or fetch the tags.
- **P3. Reading "Allow custom drivers on Mali devices" as Adreno-relevant.** For Adreno nothing changed in 2026 except dead clock-control code being deleted (`847ac88a`).
- **P4. Trusting an older memory of Android threading.** `HostThreadLock` no longer exists (`c73dde21`); `RunOnCPUThread()` cannot wait (`201aa659`).
- **P5. Treating an ARM64 decoder as host-side because it is ARM64-only.** `TextureDecoder_ARM64.cpp` and `VertexLoaderARM64.cpp` encode console formats: emu.
- **P6. Expecting `AGENTS.md`'s 🤖 rule to show in history.** It is three weeks old at the pin; no commit carries 🤖 yet, and the one disclosed AI-written commit (`cee23f7a`) used a sentence in its body.

## How to check

```sh
# illustrative: refresh this file's numbers from the clone
git describe --tags HEAD
git tag --contains <hash> | head -1                    # first release with a commit
git rev-list --count --no-merges refs/tags/2609..HEAD -- Source/Android
git log --merges --first-parent --since=<date> --format='%h %ad %s %b' --date=short
git log --no-merges --since=2026-01-01 --format=%an -- <path> | sort | uniq -c | sort -rn
```

For hotfix contents: the "Hotfix Release" sections of the progress reports on dolphin-emu.org. For open work: GitHub's pull-request list filtered by a word such as Android or Vulkan.

## In flux at the pin

- `847ac88a` merged the day before the pin; `5e03c37c` four days before (its merge `1c5badad`, 29 Nov); #14819 waits on review.
- `4fb368cf` (draw interface), `44a1e006` (Jit64 register cache) and `19018c42` (FetchContent) are under five weeks old.
- The security wave continues: three bounds fixes merged in November 2026 and #15083 ("Netplay: zero-initialize packet-relay structs", opened 3 Dec) [web].

## Terms

- **Release-prep branch:** the branch named `release-prep-NNNN` or `release-prep-NNNNa` that carries a version bump, is tagged and is merged back into master.
- **Hotfix release:** a lettered release (2609a, 2609b) made of cherry-picked fixes.
- **Development build:** a master build named `<tag>-<commits since tag>`.
- **host / emu:** host-side or emulated behaviour, as defined in [00-ai-rules](../00-ai-rules.md#dolphin).

## Not covered

- The diffs of the hotfix releases and of open pull requests (not in the clone, not read).
- Progress reports before 2603, and the 2512 report.
- Emulated-behaviour changes beyond their subject lines, by rule.
- Merges that touched only `Data/Sys/GameSettings/` or only `Languages/` (left out of the area survey).
- Behaviour on the phone: nothing in this file was measured there.

<!-- anchors-ignore: supportsForceMaxGpuClocks forceMaxGpuClocks adrenotools_set_turbo IsHostThread HostThreadLock IsDebugModeEnabled ANDROID_STUDIO_ROOT hasKeys vkGetPhysicalDeviceFeatures2 high_resolution_clock Source/Android/jni/Host.h refs/tags/2606 refs/tags/2609 | removed by the commits named, an Android API, an environment variable of an open pull request, a Vulkan entry point not called in the tree, or a git ref -->

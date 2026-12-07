# expert/dolphin, link 19: JitArm64's host checks and history; VideoCommon's start-up, threads and back-end contract

> **Slice:** `expert-dolphin-link19-04` · **Prefix:** `QT` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 9 of 25 data lines (as staged: 16 of 33)

The first half closes the JitArm64 note: the one host CPU feature that changes JIT code (FEAT_AFP), the log lines that show code-space churn and faults, and the 2025–2026 history. The second half opens VideoCommon: how Dolphin picks its back end, which threads draw, and where the CPU thread waits for the video thread, with the defaults of each setting that moves a wait. The most useful finding for the phone is that every CPU-side wait on the video thread is off by default (EFB access, bounding box, perf queries, SyncGPU), so a game that turns one on through its INI, as GN7.ini does with EFB access (D19.55), takes on a blocking readback.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 12. Host CPU features and the host floating-point environment | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 12 | QTD1, QTD2, QTD3 | — |
| 13. What the JIT tells you about host performance | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 13 | QTD4, QTD5 | — |
| 14. 2025–2026 history of this directory, by theme | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 14 | QTD6 | — |
| Invariants | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "Invariants" | QTD7 | — |
| Pitfalls | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "Pitfalls" | QTD8 | — |
| How to change it | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "How to change it" | QTD9 | — |
| How to check | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "How to check" | QTD10 | — |
| In flux at the pin | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "In flux at the pin" | nothing new: the two commits are staged with their release status in `expert-dolphin-link19-03` (QSD18), and the floating-point work is emulated behaviour | — |
| Terms | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "Not covered" | nothing new: emulated behaviour and other platforms, left out on purpose; nothing measured on the Fold 7 | — |
| 1. The model in one screen | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 1 | QTD11, QTD12 | — |
| 2. Map | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 2 | QTD13 | — |
| 3. Back-end selection and start-up | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 3 | QTD14, QTD15, QTD16 | D19.16 |
| 4.1 Threading modes | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 4.1 | QTD17, QTD18, QTD19, QTD20 | — |
| 4.2 AsyncRequests: the CPU thread's way in | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 4.2 | QTD21, QTD22 | — |
| 4.3 Where the CPU or the video thread waits | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 4.3 | QTD23, QTD24, QTD25, QTD26, QTD27 | D19.9 (EFB access off by default) |
| 5.1 AbstractGfx | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.1 | QTD28, QTD29, QTD30 | — |
| 5.2 The resource objects | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.2 | QTD31, QTD32 | — |
| 5.3 The vertex manager contract | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.3 | QTD33 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QTD1 | Dolphin's ARM64 CPU detection (`CPUInfo::Detect()`, `Source/Core/Common/ArmCPUDetect.cpp`) reads AES, CRC32, SHA1 and SHA2 from `AT_HWCAP` and `bAFP` from `AT_HWCAP2` (`HWCAP2_AFP`, when the headers define it) on Linux and Android; at master `44f6a703` only `bAFP` changes JitArm64's code, at one site in `JitArm64_FloatingPoint.cpp` and one in `JitAsm.cpp`. | [doc] | src | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 12 | link 19; new: the only CPU feature on the 8 Elite that changes Dolphin's generated code |
| QTD2 | Without FEAT_AFP, the first request for non-IEEE floating-point mode makes Dolphin log 'Non-IEEE mode was requested, but host CPU is not known to support FEAT_AFP' once (`Source/Core/Common/ArmFPURoundMode.cpp`). Whether the Snapdragon 8 Elite reports `HWCAP2_AFP` under Android 16 was not read. | [doc] | src | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 12 | link 19; new, see QTO1 |
| QTD3 | Dolphin's host FPCR is per thread: `PowerPC::RoundingModeUpdated()` asserts it runs on the CPU thread, and in single-core mode `FifoManager::RunGpuOnCpu()` saves the CPU thread's SIMD state, loads the default for video work and restores it afterwards (`Source/Core/VideoCommon/Fifo.cpp`). | [doc] | report | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 12 | link 19; new |
| QTD4 | JitArm64's code-space warnings, all under `DYNA_REC` in `JitArm64/Jit.cpp`: 'flushing code caches, please report if this happens a lot', 'Failed to find free memory region in near code regions.' / 'far code regions.', 'JIT ran out of space in near code region during code generation.' / 'far code region'. | [doc] | src | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 13 | link 19; new: strings to search a phone logcat for |
| QTD5 | Dolphin's fault handler on Linux and Android catches `SIGSEGV` only (plus `SIGBUS` on Apple) (`EMM::InstallExceptionHandler()`, `Source/Core/Core/MemTools.cpp`), so a crash on a JIT `BRK` (0xD4200000 poison or padding, `BRK #0x123` a destroyed block, `BRK #101` stub padding) gives no 'Unhandled fault' dump and goes to the system's crash handling. | [doc] | src | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 13 | link 19; new: a Dolphin crash with no 'Unhandled fault' line may still be in JIT code |
| QTD6 | About 100 commits touched Dolphin's `Source/Core/Core/PowerPC/JitArm64/` from 1 Jan 2025 to the pin, mostly by JosJuice, then Sintendo and Martino Fontana; the host-side themes are the register cache and constants, the code-cache data structures, the emitter and the cost of debug features, and the rest (integer and floating-point handlers) is emulated behaviour. | [doc] | report | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 14 | link 19; new: who to ask upstream about a JIT crash |
| QTD7 | JitArm64 invariants that a crash can break: a link stub is exactly `BLOCK_LINK_SIZE` bytes with a call stub's `BL` last; nothing between `DoDownCount()` and the stub may change flags; every block entry is in near code; X30 holds no guest value across an `Auto` fastmem access; `HasWriteFailed()` is checked for both emitters before a block is finalised. | [doc] | report | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "Invariants" | link 19; new |
| QTD8 | Dolphin settings that move JIT work to the interpreter or the slow memory path, and so must be at their defaults before a speed measurement: each JIT-off debug switch, Float Exceptions, Divide-by-Zero Exceptions, Accurate CPU Cache and any memory watchpoint. | [doc] | report | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "Pitfalls" | link 19; adds to O19.3: check these are off before the 60 fps run |
| QTD9 | `Arm64EmitterTest` is built only on ARM64 hosts (`Source/UnitTests/Common/CMakeLists.txt`), and `PowerPCTest`'s ARM64 sources are `ConvertSingleDouble.cpp`, `FPRF.cpp`, `Fres.cpp`, `Frsqrte.cpp` and `MovI2R.cpp`. | [doc] | report | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "How to change it" | link 19; new |
| QTD10 | Dolphin for Android's CPU core is chosen at Config › Advanced › CPU Options › CPU Core, where the cached interpreter is listed as 'Cached Interpreter (slower)'. | [doc] | report | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), "How to check" | link 19; adds a menu path to D19.8 |
| QTD11 | Dolphin's graphics code reads `g_ActiveConfig`, a copy of the UI's `g_Config` taken once per frame by `CheckForConfigChanges()`, so a settings change takes effect at the next frame boundary, and the frame boundary is the XFB copy, not the present. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 1 | link 19; new |
| QTD12 | Dolphin keys pipelines by plain structs compared with `memcmp` (UIDs); a missing pipeline is compiled on the video thread, or by worker threads whose results are taken only at frame end. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 1 | link 19; new: background to S19.4 (shader compilation mode) |
| QTD13 | Dolphin's arm64 code in VideoCommon beyond the CPU JIT: a vertex-loader JIT (`VertexLoaderARM64.cpp`) and an ARM64 texture decoder (`TextureDecoder_ARM64.cpp`). | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 2 | link 19; new |
| QTD14 | Dolphin's back-end list (`VideoBackendBase::GetAvailableBackends()`) is Vulkan, OpenGL, Software, Null after the Windows ones, and on Android OpenGL is moved to the front with the comment 'we prefer OpenGL over Vulkan due to OpenGL supporting more features'; the first entry is the default. Commit `f708ac2b` (31 Aug 2026), which makes Linux prefer Vulkan, is not in tag 2609. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 3 | link 19; agrees with D19.16 (OpenGL first on Android; the comment is master-only) |
| QTD15 | Dolphin for Android's default for Dolphin.ini `Core/GFXBackend` is the first back end in that list (`NativeLibrary.GetDefaultGraphicsBackendConfigName()`, `Source/Android/jni/MainAndroid.cpp`), so a fresh install runs `OGL` until Vulkan is chosen. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 3 | link 19; agrees with D19.16, L19.3 |
| QTD16 | Dolphin's capability probe (`PopulateBackendInfo()`) runs only while no game runs, resets `g_backend_info` before the back end fills it, and `VerifyValidity()` then resets MSAA to 1 when the mode is not offered and stereo to off without geometry shaders. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 3 | link 19; new: an unsupported MSAA value falls back silently |
| QTD17 | Dolphin's dual core (Dolphin.ini `Core/CPUThread`) defaults to true only on Android ('Currently enabled by default on Android because the performance boost is really needed', `DEFAULT_CPU_THREAD` in `MainSettings.cpp`) and false elsewhere; in dual core a thread named 'Video thread' runs `FifoManager::RunGpuLoop()`. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 4.1 | link 19; new: NFL Street on the phone runs CPU and video on two threads by default |
| QTD18 | In Dolphin's single-core mode the CPU thread, renamed 'CPU-GPU thread', runs video in slots of `GPU_TIME_SLOT_SIZE` = 1000 ticks from the CoreTiming event `SyncGPUCallback` (`Source/Core/VideoCommon/Fifo.cpp`). | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 4.1 | link 19; new |
| QTD20 | Dolphin's video loop (`RunGpuLoop()`) wakes at least every 100 ms (`WaitYield(std::chrono::milliseconds(100), …)` in `Fifo.cpp`), runs queued requests, and once the FIFO is empty flushes the current batch and refreshes the EFB peek cache. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 4.1 | link 19; new |
| QTD21 | Dolphin's CPU thread reaches the video thread through `AsyncRequests`: a single-producer queue in dual core, run at once on the caller in single core (`SetPassthrough(!system.IsDualCoreMode())`); `PullEvents()` first flushes the current batch, so every request also ends a draw batch. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 4.2 | link 19; new |
| QTD28 | Dolphin calls `CreateShaderFromSource()` and `CreatePipeline()` also on 'AsyncShaderCompiler Worker' threads, so every back-end factory must be thread-safe; only the OpenGL back end overrides `CreateAsyncShaderCompiler()` (`OGLGfx.cpp`) and reports background compiling only without `BUG_SHARED_CONTEXT_SHADER_COMPILATION`. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.1 | link 19; new: on OpenGL, background shader compiling depends on a driver-bug flag |
| QTD29 | When `BindBackbuffer()` returns false (no back buffer), Dolphin draws nothing but must still call `PresentBackbuffer()` 'to reset any per-frame resources' (`AbstractGfx.h`). | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.1 | link 19; new |
| QTD30 | Dolphin's `AbstractGfx::OnConfigChanged()` waits for the GPU and unbinds the pipeline on `CONFIG_CHANGE_BIT_HOST_CONFIG` or `CONFIG_CHANGE_BIT_MULTISAMPLES`, because pipelines are about to be destroyed. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.1 | link 19; new: an MSAA change mid-game costs a GPU idle and a shader reload |
| QTD31 | Dolphin's staging textures are `Readback`, `Upload` or `Mutable`; `Map()` does not synchronise, so a copy must be followed by `Flush()`, which 'may cause a command buffer flush' (`AbstractStagingTexture`, `TextureConfig.h`). | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.2 | link 19; new: why each readback can submit work early on a tiled GPU |
| QTD32 | Dolphin's `PortableVertexDeclaration` is zero-filled in its constructor because `==` and `<` are `memcmp`, and it is hashed with Fletcher-32; `AbstractPipelineConfig` usages are `GX`, `GXUber` and `Utility`. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.2 | link 19; new |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QTO1 | Whether the Snapdragon 8 Elite reports FEAT_AFP to apps under Android 16 | `adb shell cat /proc/cpuinfo` and look for `afp` in the Features line, or search a Dolphin logcat for the FEAT_AFP warning of QTD2 | adb | Which of JitArm64's two floating-point code paths runs on the phone |

## Corrections found

None.

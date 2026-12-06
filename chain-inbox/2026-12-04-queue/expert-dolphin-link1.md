# expert/dolphin, link 19 (queued under link 1): Dolphin's asynchronous shader compiler

> **Slice:** `expert-dolphin-link1` · **Prefix:** `QG` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 7 of 8 data lines (src)

> **Folded into the chain on 6 Dec 2026:** QGD1 and QGD2 are chain D23.37, QGD3 is D23.38, QGD4 and QGD5 are D23.39 (QGD5's main part is held by D19.18), QGD7 is D23.40; QGL1 is L23.12. QGD6 and QGD8 were not folded: section 8.3 does not say them (M23.6).

How Dolphin's background shader compiler orders and delivers its work, re-read at the pinned Dolphin tree (`44f6a703cbf2`). It belongs to link 19, not link 1: it bears on NFL Street's stutter in Dolphin, not on the choice of route. The fact that matters on the phone: the background compiler runs one worker by default (`ShaderCompilerThreads` 1, not automatic), and a finished compile is picked up only at the next frame end, so with Hybrid Ubershaders a new effect is drawn by the ubershader for at least one more frame; and Compile Shaders Before Starting uses one thread on every Android device (D19.18).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8.3 The asynchronous compiler | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | QGD1–QGD8 | D19.18 (precompile on one thread on Android) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QGD1 | Dolphin's async shader compiler (`Source/Core/VideoCommon/AsyncShaderCompiler.cpp`) runs `Compile()` on a worker and `Retrieve()` on the video thread; `ShaderCache` registers `RetrieveAsyncShaders()` on `after_frame_event` (`ShaderCache.cpp`), so a finished compile is usable only after the next frame end | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: a shader finished mid-frame waits up to one frame; relevant to S19.4's Hybrid Ubershaders |
| QGD2 | The queue `m_pending_work` is a `std::multimap<u32, WorkItemPtr>`; a worker takes `begin()`, the lowest key, so `COMPILE_PRIORITY_ONDEMAND_PIPELINE` (100) runs before `COMPILE_PRIORITY_UBERSHADER_PIPELINE` (200) before `COMPILE_PRIORITY_SHADERCACHE_PIPELINE` (300) (`ShaderCache.h`) | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: shaders the game needs now go before precompiles from the cache |
| QGD3 | A pipeline work item whose vertex or pixel shader is missing queues those shaders and requeues itself, so a new specialised pipeline with new shaders needs at least two frame ends | [inferred] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 (from `PipelineWorkItem::SetStagesReady()` and `Retrieve()`) | link 19: under Hybrid Ubershaders the ubershader covers at least two frames per new effect |
| QGD4 | GFX `Settings/ShaderCompilerThreads` defaults to 1 (`GFX_SHADER_COMPILER_THREADS`, `Source/Core/Core/Config/GraphicsSettings.cpp`); −1 means automatic, `clamp(cores − 3, 1, 4)` (`GetNumAutoShaderCompilerThreads()`, `VideoConfig.cpp`); with no background-compiling support it is 0 and compiles run on the caller | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: on the Fold 7's 8 cores, automatic would give 4 workers against the default 1 [inferred]; an untested setting for NFL Street's stutter |
| QGD5 | `Settings/ShaderPrecompilerThreads` defaults to −1 and applies only while `WaitForShadersBeforeStarting` is on (otherwise the compiler thread count is used): automatic is `max(cores − 2, 1)`, but 1 when `BUG_BROKEN_MULTITHREADED_SHADER_PRECOMPILATION` matches (`GetShaderPrecompilerThreads()`, `VideoConfig.cpp`), which `DriverDetails.cpp` sets for every Android driver on OpenGL and Vulkan | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: held as D19.18; adds that a set count overrides the bug row |
| QGD6 | Vulkan in Dolphin declares background compiling supported (`bSupportsBackgroundCompiling = true`, "Assumed support", `Source/Core/VideoBackends/Vulkan/VulkanContext.cpp`) | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: S19.2's Vulkan backend gets the async path |
| QGD7 | `CustomResourceManager` runs a second async compiler with one worker (`StartWorkerThreads(1); // TODO expose to config`, `Source/Core/VideoCommon/Resources/CustomResourceManager.cpp`) | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: S19.8's custom textures do not share the main compiler's workers |
| QGD8 | Dolphin's Android app at the pin has no menu item for either thread count: `ShaderCompilerThreads` and `ShaderPrecompilerThreads` do not occur under `Source/Android/`, so on the phone they are set only in `GFX.ini` `[Settings]` or a game INI `[Video_Settings]` | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: the kit's `f7 nfl prepare` INI (D19.37) is the way to set it |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QGL1 | On the Fold 7 Dolphin compiles new shaders on one background worker by default; raising GFX `ShaderCompilerThreads` (−1 gives 4 on 8 cores) is a one-setting A/B for NFL Street's first-play stutter, separate from Compile Shaders Before Starting, which stays single-threaded on Android unless a count is set | QGD4, QGD5, QGD8, D19.18 | link 19: a candidate setting beside S19.4 and S19.5 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

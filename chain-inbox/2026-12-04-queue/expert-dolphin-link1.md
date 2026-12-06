# expert/dolphin, link 19 (queued under link 1): Dolphin's asynchronous shader compiler

> **Slice:** `expert-dolphin-link1` · **Prefix:** `QG` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 4 data lines (as staged: 7 of 8) (src)

> **Folded into the chain on 6 Dec 2026:** QGD1 and QGD2 are chain D19.73, QGD3 is D19.74, QGD4 and QGD5 are D19.75 (QGD5's main part is held by D19.18), QGD7 is D19.76; QGL1 is L19.26. QGD6 and QGD8 were not folded: section 8.3 does not say them (M23.6).

How Dolphin's background shader compiler orders and delivers its work, re-read at the pinned Dolphin tree (`44f6a703cbf2`). It belongs to link 19, not link 1: it bears on NFL Street's stutter in Dolphin, not on the choice of route. The fact that matters on the phone: the background compiler runs one worker by default (`ShaderCompilerThreads` 1, not automatic), and a finished compile is picked up only at the next frame end, so with Hybrid Ubershaders a new effect is drawn by the ubershader for at least one more frame; and Compile Shaders Before Starting uses one thread on every Android device (D19.18).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8.3 The asynchronous compiler | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | QGD1–QGD8 | D19.18 (precompile on one thread on Android) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QGD2 | The queue `m_pending_work` is a `std::multimap<u32, WorkItemPtr>`; a worker takes `begin()`, the lowest key, so `COMPILE_PRIORITY_ONDEMAND_PIPELINE` (100) runs before `COMPILE_PRIORITY_UBERSHADER_PIPELINE` (200) before `COMPILE_PRIORITY_SHADERCACHE_PIPELINE` (300) (`ShaderCache.h`) | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: shaders the game needs now go before precompiles from the cache |
| QGD5 | `Settings/ShaderPrecompilerThreads` defaults to −1 and applies only while `WaitForShadersBeforeStarting` is on (otherwise the compiler thread count is used): automatic is `max(cores − 2, 1)`, but 1 when `BUG_BROKEN_MULTITHREADED_SHADER_PRECOMPILATION` matches (`GetShaderPrecompilerThreads()`, `VideoConfig.cpp`), which `DriverDetails.cpp` sets for every Android driver on OpenGL and Vulkan | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: held as D19.18; adds that a set count overrides the bug row |
| QGD6 | Vulkan in Dolphin declares background compiling supported (`bSupportsBackgroundCompiling = true`, "Assumed support", `Source/Core/VideoBackends/Vulkan/VulkanContext.cpp`) | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: S19.2's Vulkan backend gets the async path |
| QGD8 | Dolphin's Android app at the pin has no menu item for either thread count: `ShaderCompilerThreads` and `ShaderPrecompilerThreads` do not occur under `Source/Android/`, so on the phone they are set only in `GFX.ini` `[Settings]` or a game INI `[Video_Settings]` | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.3 | link 19: the kit's `f7 nfl prepare` INI (D19.37) is the way to set it |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

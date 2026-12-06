# research/upstream-dxvk, link 4 (belongs to link 14): DXVK's pipeline-library path, its lifetime options, the state cache and async

> **Slice:** `research-upstream-dxvk-link4` · **Prefix:** `YX` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 8 of 10 data lines

> **Folded into the chain on 6 Dec 2026:** YXD1 is chain D23.24, YXD2 is D23.25, YXD3 is D23.26, YXD4 is D23.27, YXD5 is D23.28, YXD6 and YXD7 are D23.29, YXD8 is D23.30, YXD9 is D23.31; YXD10 is held by D17.3 and D14.22; YXL1 is L23.9; YXO1 is O23.1. YXD6's second sentence (the interpolation property) is held by D22.37. The line numbers cited in the staged lines were not folded.

These four sections of DXVK 07 belong to link 14 (DXVK), not link 4: they hold the step-by-step pipeline-library path, the options that change it, the state cache's history and why only forks do async. The finding that matters most for the phone, read in DXVK master (736e80b): of the 8 compiler workers Wine's 8 processors give, only 2 ever build the optimised pipelines and 3 are reserved for urgent shader work, and a missing optimised pipeline is compiled on the command-stream thread whenever the fast link is refused, as on Qualcomm's driver every time.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. The GPL path step by step | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 2 | YXD1, YXD2, YXD3, YXD4 | D14.11, D14.18 |
| 5. Memory and lifetime | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 5 | YXD5, YXD6, YXD7 | S14.6 |
| 6. The state cache, 2018–2025 | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 6 | YXD8 | D14.19, D14.21 |
| 7. Why upstream has no async, and what the forks do | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 7 | YXD9, YXD10 | D14.11, D14.12, D14.22, D17.3 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YXD1 | DXVK master (736e80b): a created shader is registered with `DxvkPipelineManager::registerShader()` and its single-shader library queued at Normal priority (`dxvk_pipemanager.cpp` line 308); binding a shader whose library is unfinished calls `requestCompileShader()`, which re-queues it at High (line 326). With tessellation or a geometry shader, the combined pre-rasterization library is made on demand at the first draw. | [doc] | src | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 2 | link 14; refines D14.11 (when each library is compiled and how a late one is hurried) |
| YXD2 | DXVK master (736e80b) `DxvkGraphicsPipeline::getPipelineHandle()`: for a new state vector it calls `canCreateBasePipeline()`, creates the instance with a fast-linked base pipeline only if allowed, and queues an optimised pipeline at Low priority only when no optimised handle exists. When the base pipeline is refused, `createInstance()` builds the optimised pipeline at once, on the calling (CS) thread: the stutter case. | [doc] | src | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 2 | link 14; refines D14.11 and L14.5: on a driver without libraries every new state is this case |
| YXD3 | On the library path DXVK cannot bake specialization constants into fast-linked pipelines, so libraries read them from a small spec-data uniform buffer, uploaded when `GpDirtySpecDataBlock` is set (`dxvk_context_state.h`); optimised pipelines bake the real constants. This keeps Direct3D 9's state-dependent variants and fixed-function ubershaders on the fast path. | [doc] | src | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 2 | link 14; a base pipeline costs an extra uniform read per shader until its optimised pipeline replaces it |
| YXD4 | DXVK master (736e80b) `DxvkPipelineWorkers::startWorkers()`: of N workers (N = cores, or `dxvk.numCompilerThreads`), ((N−1)×5)/7 may take Normal work and ((N−1)×2)/7 of those also Low work; the rest take only High work. With Wine's 8 processors: 2 workers (`dxvk-shader-l`) build optimised pipelines, 3 more (`dxvk-shader-n`) shader libraries, 3 (`dxvk-shader-h`) only hurried libraries; all at the lowest thread priority. | [doc]; the 8 [F7] (D14.18) | src | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 2 | link 14; refines D14.18 and L14.8: the background optimised compiles on the phone run two at a time; raising numCompilerThreads raises all three groups |
| YXD5 | `dxvk.trackPipelineLifetime` (default Auto; `DxvkDevice::mustTrackPipelineLifetime()` in master 736e80b): on Auto only for a 32-bit process with pipeline libraries, never on RADV; True needs pipeline libraries. Tracked base pipelines are destroyed when unused and rebuilt on demand; optimised pipelines are kept. The 2.0 notes warn this can stutter on 32-bit when the driver's disk cache does not work. | [doc] | src | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 5 | link 14; off for 64-bit GTA V on every driver |
| YXD6 | `dxvk.enableGraphicsPipelineLibrary` (default Auto, `dxvk_options.cpp` line 9): True is "libraries only": `compilePipeline()` returns at once (no optimised background pipelines) and base pipelines are never destroyed; False turns libraries off. Libraries are used only if the driver has the feature and the property `graphicsPipelineLibraryIndependentInterpolationDecoration` (`DxvkDevice::canUseGraphicsPipelineLibrary()`). | [doc] | src | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 5 | link 14; adds to S14.6 and confirms D14.9's interpolation property in today's code |
| YXD7 | `VK_EXT_shader_module_identifier` lets DXVK's optimised compile name shaders by identifier so their SPIR-V need not stay in memory (most use to 32-bit games); with libraries NVIDIA may need a larger driver shader cache (2.0 notes). | [doc] | report | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 5 | link 14; D11.51 lists which A830 builds lack related extensions |
| YXD8 | DXVK's state cache: added in 0.80 (Sep 2018), `<game>.dxvk-cache`, replayed at the next start, which also helped after a driver update emptied the driver's own cache; from 2.0 it held only pipelines that could not use libraries and refused files older than 1.4.3; removed by commit 57d5a1e4 ("[dxvk] Remove state cache", 5 Jun 2025), first in 2.7. On a driver without libraries, 2.7 and later keep no pipeline across runs inside DXVK; only the driver's own cache does. | [doc]; the no-library reading [inferred] | src | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 6 | link 14; adds to D14.19: on Qualcomm's driver (no libraries, D14.8) 2.4.1-gplasync's state cache is the only DXVK-side carry-over, gone from gplasync 2.7.1-1 on |
| YXD9 | Async (Sporif's dxvk-async for 1.x, Ph42oN's dxvk-gplasync for 2.x and 3.x) skips a draw whose pipeline is not ready and compiles it in the background: no hitch, but objects missing for a moment, and the Direct3D DLLs differ from upstream's, which anti-cheat software inspects. Upstream relies on libraries plus priority boosting; the forks add async for what libraries cannot cover (shaders created at draw time, refused fast links). | [doc]; the trade-off [inferred] | report | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 7 | link 14; adds to D14.11, D14.12; the anti-cheat point touches link 13 (GameNative's anti-cheat mode, D13.49) |
| YXD10 | GameNative's default DXVK on an 8 Elite is 2.4.1-gplasync, read in GameNative's source (FPS notes, translation-stack-18). | [doc] | repo | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 7 | link 14; already D17.3, D14.22; restated, not new (checked against `research/fps/notes/gtav-translation-stack.md`) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YXL1 | On Qualcomm's driver every new state vector compiles an optimised pipeline on the CS thread (no libraries, so no base pipeline), and from DXVK 2.7 nothing DXVK-side carries those pipelines to the next run; there a gplasync build is the only DXVK that hides the hitch, at the price of missing objects. On V30 with the interpolation property, only two low-priority workers build the optimised pipelines, so base pipelines (with the spec-data buffer) may stay in use for a while after a new area loads. | YXD2, YXD3, YXD4, YXD6, YXD8, D14.8, D14.9, L14.5 | link 14; refines L14.5 and C14.3 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YXO1 | Whether the worker split of YXD4 holds in 2.4.1-gplasync, GameNative's default (the split was read only in master). | Read `src/dxvk/dxvk_pipemanager.cpp` at DXVK v2.4.1 and in the gplasync patch set. | nothing but reading | Whether L14.8's "eight workers cover every core" describes the default build |

## Corrections found

None.

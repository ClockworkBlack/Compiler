# DXVK 07: pipelines, graphics pipeline libraries and shader stutter

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `src/dxvk/dxvk_graphics.*`, `dxvk_graphics_state.h`, `dxvk_compute.*`, `dxvk_pipemanager.*`, `dxvk_shader.*`, `dxvk_device.cpp`, `src/d3d11/d3d11_context.cpp`, release notes 0.80, 2.0, 2.1, 2.7, 3.0, the README and the async-fork pages listed in [sources.md](sources.md). **[doc]** unless labelled.

## The short version

- **D3D11 has no pipeline objects; Vulkan does.** DXVK must turn the shaders and states bound at each draw into a `VkPipeline`, and compiling one at draw time is the classic stutter **[doc]**.
- **Since 2.0, with `VK_EXT_graphics_pipeline_library` (GPL)**, DXVK compiles each vertex shader and pixel shader into a **pipeline library** on a background thread as soon as the game *creates* the shader, then **fast-links** a usable pipeline at the first draw in microseconds, and builds a fully **optimised** pipeline later on a low-priority thread **[doc]**.
- **Draw-time compiles still happen** for: wireframe, conservative raster, non-default line modes, disabled depth clip without dynamic support, vertex inputs the layout does not provide, GS/topology or tessellation patch-size mismatches, pixel-shader inputs the previous stage does not write, **dual-source blending**, flat shading with flat inputs, some sample-shading cases, sample locations, and render-target **swizzles**; and for multi-stage (tessellation/GS) libraries, which are built on first use **[doc]**.
- **Games that create shaders just before drawing** (most Unreal Engine titles) still stutter, only less; a game that loads its shaders on a loading screen shows high CPU use there instead, because DXVK waits for compilation to finish before the game starts **[doc]**.
- **Upstream will not do "async"** (drawing without the shader and filling it in later). That lives in forks such as dxvk-gplasync, with visual glitches and anti-cheat risk as the price (chapter 19) **[doc]**.
- **The state cache is gone (2.7).** It was the 0.80–2.6 answer to stutter; GPL made it nearly useless **[doc]**.

## 1. Objects

| Object | Keyed by | Holds |
|---|---|---|
| `DxvkShader` (`DxvkIrShader`) | shader hash (chapter 06) | IR, metadata, pipeline layout requirements |
| `DxvkShaderPipelineLibrary` | a set of shaders | Either a **complete compute pipeline**, a **pre-rasterization library** (VS, or VS+HS+DS+GS) or a **fragment-shader library**; optionally a shader-module identifier |
| `DxvkGraphicsPipelineVertexInputLibrary` | vertex input + input assembly state | A small library for the vertex-input part |
| `DxvkGraphicsPipelineFragmentOutputLibrary` | render-target formats, blend, multisample state | A small library for the output part |
| `DxvkGraphicsPipeline` | the bound shader set | All **instances** (one per distinct state vector), each with a fast-linked *base* handle and/or an *optimised* handle |
| `DxvkComputePipeline` | compute shader | The compute pipeline (built from its library) |

The **state vector** (`DxvkGraphicsPipelineStateInfo`, `dxvk_graphics_state.h`) packs input assembly, input layout, rasterizer, multisample, depth-stencil, blend/output-merger, render-target formats, specialization constants and output swizzles into a compact, hashable structure. Dynamic state (viewports, scissors, depth bias values, stencil reference, blend constants, depth bounds and, with extended dynamic state 3, several rasterizer and multisample fields) is excluded so it does not multiply pipelines **[doc]**.

## 2. The GPL path step by step

1. **Shader creation** (`Create*Shader`): `DxvkPipelineManager::registerShader()` creates a single-shader library and queues it at **Normal** priority. A `dxvk-shader-n` (or `-l`) worker converts the IR to SPIR-V (chapter 06) and compiles the library with default state **[doc]**.
2. **Binding a shader** that has not finished: the D3D11 context calls `requestCompileShader()`, which re-queues it at **High** priority so it jumps ahead of background work **[doc]**.
3. **First draw** with a new shader set: `createGraphicsPipeline()` finds the VS and FS libraries. With tessellation or a GS, a combined pre-rasterization library is created **on demand** rather than ahead of time **[doc]**.
4. **First draw** with a new state vector: `getPipelineHandle()` validates the state, checks `canCreateBasePipeline()` (section 3), and if allowed **fast-links** vertex-input + pre-raster + fragment + fragment-output libraries into a *base* pipeline without link-time optimisation. It then queues an **optimised** monolithic compile at **Low** priority. If the base pipeline is not possible, the optimised pipeline is compiled **right there, on the CS thread** (stutter) **[doc]**.
5. **Later draws** use the optimised handle once it exists (`fastHandle`), else the base handle **[doc]**.

**Specialization constants on the GPL path.** Fast-linked pipelines cannot bake specialization constants, so libraries read them from a small **spec-data uniform buffer** (the IR's spec constants are lowered to a CBV in `getCode`); the context uploads that buffer when `GpDirtySpecDataBlock` is set. Optimised pipelines bake real specialization constants. This is how D3D9's state-dependent shader variants and the fixed-function ubershaders can stay on the fast path **[doc]**.

## 3. When the fast path is refused

`DxvkGraphicsPipeline::canCreateBasePipeline()` returns false, forcing a draw-time compile, when **[doc]**:

- GPL is unusable: missing extension, missing `graphicsPipelineLibraryIndependentInterpolationDecoration`, or `dxvk.enableGraphicsPipelineLibrary = False`.
- `polygonMode` is not fill (**wireframe**; the guidelines say to avoid `D3D11_FILL_WIREFRAME`), conservative rasterization is on, or a non-default line rasterization mode is used for line rendering.
- Depth clip is disabled and the driver lacks dynamic depth-clip (`extendedDynamicState3DepthClipEnable`).
- The vertex shader reads input locations the input layout does not provide (the shader must be patched).
- A GS's input primitive type does not match the input topology; a hull shader's patch size differs from the bound patch-list size.
- The pixel shader reads inputs the last pre-rasterization stage does not write (unless both sides use semantic I/O and match).
- **Dual-source blending** is active (the FS must be patched).
- Flat shading is on and the FS has flat-able inputs.
- Sample-rate shading cases the driver cannot express dynamically (no dynamic rasterization samples/sample mask, alpha-to-coverage without dynamic support and without a shader-exported sample mask) or sample locations in use.
- A render target needs an output **swizzle** (format remapping) that would require patching the FS.

Most modern D3D11 games hit none of these on a full-featured driver; D3D9 games and old engines hit them more often **[inferred]**.

## 4. Worker threads and priorities

`DxvkPipelineWorkers::startWorkers()` **[doc]**:

- Core count = `hardware_concurrency()` clamped to 1–64, or `dxvk.numCompilerThreads` if set. **32-bit processes use at most 8 workers** to save address space.
- With *c* cores: ⌊(c − 1) × 5 / 7⌋ workers (at least 1) may take **Normal** work; ⌊(c − 1) × 2 / 7⌋ (at least 1) may also take **Low** work; any remaining workers only take **High** work. Every worker picks the highest-priority non-empty queue it is allowed to, and runs at the lowest OS thread priority.
- Thread names show the class: `dxvk-shader-h`, `-n`, `-l`.

Example: an 8-thread CPU gets 8 workers: 5 Normal-capable (of which 2 also Low), 3 High-only **[inferred]** (arithmetic on the formula).

The HUD's `compiler` item shows when any worker is busy; `pipelines` counts graphics pipelines, graphics libraries and compute pipelines **[doc]**.

## 5. Memory and lifetime

- `dxvk.trackPipelineLifetime` (`Auto` = 32-bit only, and not on RADV): base pipelines are destroyed when a pipeline's use count drops to zero and rebuilt on demand, to save address space. Optimised pipelines are kept. Note from 2.0: on 32-bit this can cause stutter when the driver's on-disk shader cache does not work **[doc]**.
- `VK_EXT_shader_module_identifier` lets the optimised compile reference shaders by identifier, so SPIR-V need not stay in memory; it particularly helps 32-bit games **[doc]**.
- `dxvk.enableGraphicsPipelineLibrary = True` means "GPL only": no optimised background pipelines, and base pipelines are never destroyed. `Auto` is the normal mode; `False` disables GPL entirely (debug) **[doc]**.
- NVIDIA users may need a larger driver shader cache (2.0 notes: `__GL_SHADER_DISK_CACHE_SKIP_CLEANUP=1` or `__GL_SHADER_DISK_CACHE_SIZE`) because GPL produces many more cached objects **[doc]**.

## 6. The state cache, 2018–2025

- **0.80 (Sep 2018)** introduced the state cache: DXVK recorded every pipeline state vector it compiled to `<game>.dxvk-cache` and precompiled them on the next run, which also helped after a driver update had invalidated the driver's own cache **[doc]**.
- **2.0 (Nov 2022)**: with GPL, only pipelines that could not use libraries were cached, typically dozens to hundreds instead of thousands or tens of thousands; files from before 1.4.3 were no longer accepted **[doc]**.
- **2.7 (Jul 2025)** removed it (commit `57d5a1e`, 5 Jun 2025) "to reduce maintenance burden", since it "has been largely unused" since GPL **[doc]**.
- On drivers without GPL (for example Qualcomm's proprietary driver per the Vulkan track) this means **no cross-run pipeline cache inside DXVK at all** in 2.7+; only the driver's own pipeline cache remains **[inferred]**.

## 7. Why upstream has no async, and what the forks do

The async idea (Sporif's dxvk-async for 1.x, now Ph42oN's **dxvk-gplasync** for 2.x/3.x) is to skip a draw whose pipeline is not ready and compile it in the background. That removes the hitch but draws frames with objects missing for a moment, and it changes the D3D DLLs that anti-cheat software inspects. Upstream's answer is GPL (compile at shader-creation time) plus priority boosting; the forks layer async on top of GPL for the cases GPL cannot cover (draw-time shader creation, the refusals in section 3) **[doc]** (fork READMEs and the WCP hub) and **[inferred]** (the trade-off summary).

GameNative's default DXVK on an 8 Elite is still **2.4.1-gplasync** (read in GameNative's source, [FPS notes](../fps/notes/gtav-translation-stack.md) claim translation-stack-18) **[doc]**; chapter 20 discusses whether 3.x's worker-thread translation changes that choice.

## 8. Practical rules

- Watch `DXVK_HUD=compiler,pipelines`: a busy compiler indicator during gameplay means shaders are being created or late-compiled right now **[doc]**.
- If a game stutters only the first time through an area and the compiler indicator lights up, it is creating shaders late; GPL cannot pre-empt that, an async fork or a warmed driver cache can **[inferred]**.
- Do not raise `dxvk.numCompilerThreads` on a phone without measuring: more workers compete with the game and `dxvk-cs` threads for big cores and add heat **[inferred]**.
- Keep driver caches persistent (Mesa's `MESA_SHADER_CACHE_DIR`, NVIDIA's cache) so optimised pipelines survive restarts **[inferred]**.

# Vulkan 09: performance playbook for the Adreno 830 and for translated games

> Compiled on 2 December 2026. Rules come from Qualcomm's Adreno documentation, the Vulkan Guide, Khronos and LunarG posts, DXVK and vkd3d-proton code and notes, and the Adreno 830 driver lists in FauxVkDB; reasoning that goes beyond a source is marked **[inferred]**. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

1. **On a tiler, bandwidth is the budget.** Every attachment loaded into or stored out of tile memory costs power and time; most wins come from not moving data **[doc]**.
2. **Keep work inside the render pass.** Barriers, queries, copies and readbacks in the middle of a frame can split a pass and force extra stores and loads **[doc]**.
3. **Stock Qualcomm drivers on the Adreno 830 lack graphics pipeline libraries, shader objects, extended dynamic state 3 and pipeline binaries** **[doc]**. DXVK and vkd3d-proton then cannot split pipeline compilation, so expect more first-time shader stutter than on Turnip, which has graphics pipeline libraries **[inferred]**.
4. **They also lack `VK_EXT_memory_budget`** **[doc]**, so a translation layer cannot see how close Android is to killing the app for memory **[inferred]**. Leave memory headroom ([FPS report 06](../fps/06-memory-and-platform-stability.md)).
5. **Waves are 64 or 128 lanes.** Code that assumes 32 breaks or slows down; vkd3d-proton carries Qualcomm workarounds for exactly that **[doc]**.
6. **Timestamps inside a render pass lie on tilers**: they time one tile, or almost nothing. Measure whole passes or frames **[doc]**.
7. **Capture once, replay on each driver.** GFXReconstruct replays the same frames on Qualcomm's driver and on Turnip, which turns "feels faster" into a measured A/B (but captures contain game data and must never be committed) **[inferred]**.

## 1. Render passes and bandwidth

| Rule | Why | Label |
|---|---|---|
| Use `LOAD_OP_CLEAR` or `DONT_CARE` unless the previous contents are really needed; use `STORE_OP_DONT_CARE` (or `NONE`) for depth and anything not read later | A load reads the attachment from memory into GMEM for every tile ("GMEM load"); a store writes it back ("GMEM store") | **[doc]** |
| Remove render targets nobody reads | Each extra target adds GMEM stores and can shrink the tile size, adding tiles | **[doc]** |
| Use fewer, larger render passes | Each pass boundary is a store and, often, a load | **[doc]** |
| Create transient attachments (`TRANSIENT_ATTACHMENT` usage) in the lazily allocated memory type | They can live only in GMEM; the Adreno 830 driver offers a lazily allocated type | **[doc]** |
| Resolve MSAA inside the pass: resolve attachments, `QCOM_render_pass_shader_resolve`, multisampled-render-to-single-sampled | The multisampled image never leaves the chip; `EXT_custom_resolve` and `EXT_multisampled_render_to_swapchain` (2025–2026) extend this | **[doc]** |
| For deferred shading, read the G-buffer in the same pass: subpass input attachments or `dynamic_rendering_local_read` | Data stays in GMEM between the geometry and lighting steps; `QCOM_tile_memory_heap` (Adreno 840 era) goes further, across passes | **[doc]** |
| Avoid mid-pass barriers, queries, clears of whole attachments, and readbacks | They can force the driver to end binning, flush and restart; the Vulkan spec added a section on render-pass data races in 2026 | **[doc]** |
| Don't break LRZ | LRZ (the coarse depth test during binning) is the Adreno's cheapest hidden-surface removal. Writing depth from the shader, changing the depth-compare direction mid-pass, and heavy alpha discard are the usual reasons drivers disable it | **[doc]** for LRZ; the list of breakers **[inferred]** |
| Keep images in optimal tiling with compression on | Adreno compresses optimally tiled images (UBWC); linear images are uncompressed. Turnip reports and can disable compression since Mesa 26.3 | **[doc]** |
| Honour `preTransform` (pre-rotation) | Otherwise the compositor rotates every frame; `QCOM_render_pass_transform` and `rotated_copy_commands` exist for this | **[doc]** |

The Vulkan Guide's own summary of tilers: the main question is whether data really needs to go out to external memory **[doc]**.

## 2. Synchronization

- **Synchronization2 and timeline semaphores** are present on the Adreno 830 drivers **[doc]**. Repository evidence: Turnip's *emulated* timeline semaphores cost up to a frame per submit on an older Turnip build, but about 0.1 ms on Mesa 27-based builds **[8E]** ([notes](../fps/notes/ocarina-adreno830-driver-mesh.md)).
- **Unified image layouts are not in the Qualcomm driver list** **[doc]**, so apps there still need exact layouts. vkd3d-proton fixed a synchronization regression for drivers without the extension in 3.0b **[doc]**.
- **Turnip's KGSL back end** once turned a "is the GPU done?" check into a blocking wait, so CPU and GPU took turns; a 2026 fix took a DirectX 12 demo on an Adreno 750 from 378 to 1,422 fps **[other]** ([notes](../fps/notes/gtav-translation-stack.md)). Use Turnip builds that include it.
- **Turn on Synchronization Validation** when developing; unified layouts remove some of the errors standard validation used to catch **[doc]**.

## 3. Pipelines and shader compilation

What the Adreno 830's One UI 9 driver offers for pipelines **[doc]**:

| Feature | Qualcomm 512.800.64 | Why it matters |
|---|---|---|
| `EXT_graphics_pipeline_library` | Not listed | DXVK uses it to compile vertex and fragment stages separately and avoid stutter |
| `EXT_shader_object` | Not listed | Pipeline-free shader binding |
| `EXT_extended_dynamic_state3` | Not listed | Fewer pipeline variants; DXVK uses it with GPL |
| `KHR_pipeline_binary` | Not listed | App-managed pipeline binaries (Roadmap 2026) |
| `EXT_shader_module_identifier` | Listed | Pipeline-cache keys without the SPIR-V |
| `EXT_vertex_input_dynamic_state`, EDS 1 and 2 | Listed | Some state dynamic |
| `EXT_pipeline_creation_cache_control`, `_feedback` | Listed | Control over and feedback from cache use |

Turnip has graphics pipeline libraries (Mesa 26.1 even enables Zink's optimised GPL path on Turnip) **[doc]**. So with DXVK, first-time shader stalls should be shorter on Turnip than on Qualcomm's driver, other things equal **[inferred]**. Nobody has measured this on an Adreno 830 in the sources read **[lead]**.

Other rules **[doc]** unless marked:

- **Pipeline caches die with driver updates** on Android (the repository records that a new driver empties Banana Native's cache). Plan a warm-up run after any update.
- **DXVK 3.x caches its own intermediate shaders on disk** in the Wine prefix and compiles on worker threads; the first run of a game is the slow one.
- **Fewer, broader pipelines beat many specialised ones** when compiles are slow; dynamic state is the tool **[inferred]**.

## 4. Descriptors

- **No descriptor heaps on the Adreno 830** ([file 03](03-descriptor-heaps.md)) **[doc]**.
- **Push descriptors are fast on Qualcomm:** vkd3d-proton 3.0 prefers them over buffer-device-address tables there **[doc]**.
- **Descriptor buffers exist on the Qualcomm driver** but are deprecated in DXVK and superseded in the spec; do not build new code on them **[doc]**.
- **Inline uniform blocks and push constants** are the cheapest small-constant paths; the push-constant limit passes DXVK's 256-byte requirement **[doc]**.

## 5. Memory

- **Unified memory:** CPU and GPU share the same LPDDR5X. In the One UI 9 driver all nine memory types are device-local and four are also host-visible (cached, coherent, or both) **[doc]**.
- **Read on the CPU only from cached types;** uncached reads are slow **[inferred]**. DXVK's tiler mode prefers cached host memory **[doc]**.
- **No `VK_EXT_memory_budget`, `VK_EXT_memory_priority` or `VK_EXT_map_memory_placed`** in the Qualcomm list **[doc]**. Without a budget query, DXVK and vkd3d-proton fall back to heap sizes, which on a phone say nothing about Android's low-memory killer **[inferred]**. The repository has already seen Android close the runner for memory on a 16 GB phone **[F7]**.
- **The reported VRAM is not a promise:** through GameNative, DXGI showed 11,327 MB of video memory but a 4,805 MB local budget **[F7]**.
- **VMA 3.4.0** is the allocator shipped in the Vulkan SDK **[doc]**.

## 6. Shaders on Adreno

- **Wave size 64 or 128,** single size on gen8 **[doc]**; avoid code that hard-codes 32 lanes **[inferred]**.
- **Half precision where safe;** register pressure is the main enemy on ir3, which spills heavily on big shaders **[other]**.
- **Prefer ASTC for native code.** ASTC (LDR and HDR) is native; BC formats are the Windows formats DXVK requires. FauxVkDB reports BC compression as passing on the One UI 9 driver **[doc]**, yet GameNative's wrapper runs with BC emulation on (`WRAPPER_EMULATE_BCN=3`) **[F7]**. Whether the owner's Android 16 driver has BC, and whether the emulation costs time, are open **[lead]**.
- **Subgroup operations are fast and wide;** quad control and maximal reconvergence are present on the Qualcomm driver **[doc]**.

## 7. Pacing, clocks and heat

- **Pace with the display, not the CPU clock** ([file 04](04-presentation-and-frame-pacing.md)).
- **There is no per-queue clock hint on the Adreno 830** (`QCOM_queue_perf_hint` appears only on Adreno 840 drivers) **[report]**. Clock and heat control on this phone goes through Android's performance hints and Samsung's settings, as covered in [report 12](../12-fold7-heat-fix/README.md).
- **A frame that finishes early should sleep** rather than spin: GPU and CPU time not spent is heat not made **[inferred]**. This is why the project caps frames rather than chasing peaks.

## 8. Measuring on an Adreno

| Tool | What it gives | Notes |
|---|---|---|
| Snapdragon Profiler | Qualcomm's counters, traces and frame captures | Built partly on GFXReconstruct **[doc]** |
| Samsung Sokatoa | Multi-frame GPU profiling and debugging for Android Vulkan; Xclipse, Qualcomm and Arm GPUs | Launched March 2026, free, open source promised for later in 2026; built on GFXReconstruct and Eclipse Theia **[vendor]** |
| RenderDoc | Frame capture and shader debugging, Android included | 1.4x series in 2026 (1.40 added descriptor buffers and Vulkan 1.4; 1.41 a threaded shader debugger; 1.43 an annotations API) **[doc]** |
| GFXReconstruct | Capture and deterministic replay of Vulkan calls | Foundation of Sokatoa, Arm Frame Advisor, Google's Android Performance Analyzer and Snapdragon Profiler **[doc]** |
| Android GPU Inspector | System and frame profiles | Still documented by Google **[doc]** |
| Validation layers | Correctness, synchronization, best practices, GPU-assisted checks | GPU-assisted validation is still too slow for everyday heavy use, per LunarG **[doc]** |
| `VK_QCOM_elapsed_timer_query` | Correct pass timing on tilers | Newer drivers only; not on the Adreno 830 **[doc]** |

**Method for this project** **[inferred]**:

1. Capture a short GFXReconstruct trace of a fixed scene on the phone.
2. Replay it with the Qualcomm driver and with a Turnip build, cool start each time.
3. Compare GPU time per frame.

This removes the CPU, FEX and game randomness from a driver comparison. Captures contain game assets and must stay on the phone or a private disk, never in this repository (CLAUDE.md, "No game material").

## 9. A short list for translated games on this phone

From the above, in order of expected value; none has been measured on the Fold 7 **[inferred]**:

1. **Use a Turnip build that has the KGSL wait fix** (after Mesa MR 44838, October 2026) for D3D12 games. *Corrected 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6):* for GTA V the driver order is settled. Before Enhanced's first start, probe V30, V38 and a Banners-AIO of 24 Nov 2026 or later (R3 optional); a driver that fails a must line (12_0, tiled buffer and texture ok) is out. V30 starts the game, since a pass makes a driver eligible, not better. Then one A/B, V30 against that Banners-AIO with `nolrz` the same on both; V38's own game A/B follows.
2. **Try the same scene with and without `nolrz`** on a post-26.1 Turnip ([file 07](07-translation-layers.md), section 7). *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.4 and 9.3, test 14):* GameNative adds `nolrz` itself, after the container's own variables, to every driver whose name contains "gen8" (V30 and V38); run the pair on Turnip T30 or Rutabaga-26.10.10, whose names lack it.
3. **Expect first-run stutter** and judge pacing from the second run onward, because pipeline and DXVK caches fill on the first.
4. **Keep VRAM settings in games low** and memory headroom high: the Vulkan side cannot see Android's memory pressure.
5. **Leave DXVK's tiler mode on** (the default for both Adreno drivers).

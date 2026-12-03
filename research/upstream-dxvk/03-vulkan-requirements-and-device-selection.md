# DXVK 03: what DXVK needs from a Vulkan driver, and how it picks and tunes a GPU

> Compiled on 2 December 2026 from upstream DXVK `master` at `736e80b` (3.2 plus 16 commits), mainly `src/dxvk/dxvk_device_info.cpp`, `dxvk_device.cpp`, `dxvk_instance.cpp`, `dxvk_adapter.cpp`, `dxvk_device_filter.cpp`, `VP_DXVK_requirements.json` and the wiki's Driver-support page. Everything here is **[doc]** (read in the source or official docs) unless labelled otherwise. The full machine-readable list is [data/vulkan-features.tsv](data/vulkan-features.tsv).

## The short version

- **The hard gate in the code is Vulkan 1.3, not 1.4.** `DxvkVulkanApiVersion` is `VK_API_VERSION_1_3`. A GPU is refused only if it reports less than 1.3, has no graphics queue, lacks one of **53 required features/extensions**, or (without descriptor heaps) has under **256 bytes of push constants**. The wiki's "Vulkan 1.4 driver" is advice about which drivers have those features, not a version check **[doc]**.
- **Required extensions:** `VK_EXT_depth_clip_enable`, `VK_EXT_robustness2` (`robustBufferAccess2` + `nullDescriptor`), `VK_KHR_load_store_op_none`, `VK_KHR_maintenance5`, `VK_KHR_maintenance6`, `VK_KHR_swapchain`. Everything else (including transform feedback and graphics pipeline libraries) is optional in code **[doc]**.
- **Required core features include BC texture compression.** A driver that does not expose `textureCompressionBC` is refused outright. Phone drivers that lack BCn need a wrapper that fakes it (chapter 20) **[doc]**.
- **DXVK actively switches features off per driver.** Descriptor heaps run only on RADV, NVK, llvmpipe, ANV and NVIDIA 595.84+; **Turnip is excluded on purpose**; `VK_EXT_multi_draw` is disabled on Qualcomm's own driver; Reflex is off on 32-bit; hang-debug extensions only exist in `DXVK_DEBUG=hang` mode **[doc]**.
- **"Tiler mode" is automatic** for Turnip, Qualcomm, Arm, PowerVR, Broadcom, Apple-silicon Mesa drivers and MoltenVK. It changes render-pass handling, submission timing and memory types (chapter 04, 05, 20) **[doc]**.
- **Adapters that fail the checks are hidden** from DXGI and D3D9 since 2.7, and each refusal is logged as `Skipping: <reason>`, which is the first thing to read when a game says "no compatible GPU" **[doc]**.

## 1. The version and feature gate

`DxvkDeviceCapabilities::checkDeviceCompatibility()` runs for every physical device and returns a reason string on failure **[doc]**:

1. `apiVersion < VK_API_VERSION_1_3` → "Device does not support Vulkan 1.3".
2. No queue family with both graphics and compute → "Device does not have a graphics queue".
3. Any feature marked *required* in the feature table missing → "Device does not support required feature 'X' (extension: Y)".
4. No descriptor heap and `maxPushConstantsSize < 256` → "Device does not support 256 of push data".

The reasons appear in the log as `Found device: <name> (<driver> <version>)` followed by `Skipping: <reason>`. Software (CPU) devices such as llvmpipe/lavapipe are skipped too, unless the user sets a name or UUID filter (section 6) **[doc]**.

Why the wiki says 1.4 anyway: DXVK 3.0's notes say many Vulkan 1.4 features and extensions became required, so in practice a driver new enough to expose them is a 1.4 driver. The code checks the features, not the version number **[doc]**. Two consequences:

- A driver that reports 1.3 but has every feature passes. This matters for phone wrappers that report "1.3.284" (chapter 20) **[inferred]**.
- A driver that reports 1.4 but lacks, say, `nullDescriptor` fails, whatever its version.

Wine side: the wiki asks for **Wine 10.1+** for winevulkan support; the README's build requirements list **Wine 10.0+** (the README's minimum was raised on 9 Jan 2026, commit `525d54b`) **[doc]**.

## 2. The 53 required features, grouped, and what DXVK uses them for

*Corrected 3 Dec 2026 ([data/vulkan-features.tsv](data/vulkan-features.tsv); chain D14.2):* the headings below said 15 Vulkan 1.2 rows, 9 Vulkan 1.3 rows and 6 extension entries, which makes 54. The lists under them, and the data table, hold 22 + 2 + 14 + 8 + 7 = 53; the headings now say so.

The table is the `ENABLE_FEATURE(..., true)` and `ENABLE_EXT(..., true)` entries in `dxvk_device_info.cpp`. The "used for" column is my reading of how the D3D frontends and the backend use each one **[doc]** for the list, **[inferred]** where the use is not spelled out in a comment.

### Vulkan 1.0 core (22)

| Feature | Used for |
|---|---|
| `depthBiasClamp` | D3D `SlopeScaledDepthBias`/`DepthBiasClamp` |
| `depthClamp` | D3D `DepthClipEnable = FALSE` together with depth-clip control |
| `dualSrcBlend` | D3D dual-source blending (`SRC1_*` blend factors) |
| `fillModeNonSolid` | Wireframe fill mode |
| `fragmentStoresAndAtomics` | Pixel-shader UAVs (D3D11 FL 11_0+) |
| `fullDrawIndexUint32` | 32-bit index buffers without range limits |
| `geometryShader` | D3D10+ geometry shaders and DXVK's pass-through GS (for stream output and topology fixes) |
| `imageCubeArray` | `TextureCubeArray` |
| `independentBlend` | Per-render-target blend state |
| `multiDrawIndirect` | Merging consecutive indirect draws into one call |
| `multiViewport` | Up to 16 viewports (`MaxNumViewports = 16`) |
| `occlusionQueryPrecise` | `D3D11_QUERY_OCCLUSION` sample counts |
| `robustBufferAccess` | D3D's defined out-of-bounds behaviour |
| `sampleRateShading` | `SV_SampleIndex`, sample-rate shading, `forceSampleRateShading` |
| `samplerAnisotropy` | Anisotropic filtering |
| `shaderClipDistance`, `shaderCullDistance` | `SV_ClipDistance`, `SV_CullDistance`, D3D9 user clip planes |
| `shaderImageGatherExtended` | `Gather*` with offsets |
| `shaderInt16`, `shaderInt64` | Min-precision integers; 64-bit math in the IR (addresses, `umul`-style ops) |
| `shaderSampledImageArrayDynamicIndexing` | Dynamically indexed texture arrays (SM 5.1 style) |
| `textureCompressionBC` | BC1–BC7 (DXT) textures, which almost every PC game ships |

### Vulkan 1.1 (2)

`shaderDrawParameters` (`SV_VertexID`/`SV_InstanceID` with base offsets) and `storageBuffer16BitAccess` (16-bit loads/stores in raw/structured buffers).

### Vulkan 1.2 (14)

`bufferDeviceAddress`; `descriptorIndexing` plus `descriptorBindingSampledImageUpdateAfterBind`, `descriptorBindingUpdateUnusedWhilePending`, `descriptorBindingPartiallyBound` and `runtimeDescriptorArray` (the binding model of chapter 08); `hostQueryReset`; `samplerMirrorClampToEdge` (D3D `MIRROR_ONCE`); `scalarBlockLayout`; `shaderInt8`; `storageBuffer8BitAccess`; `timelineSemaphore` (all CPU↔GPU tracking in DXVK is timeline-based); `uniformBufferStandardLayout`; `vulkanMemoryModel` (UAV coherency, `globallycoherent`).

### Vulkan 1.3 (8)

`inlineUniformBlock`, `computeFullSubgroups`, `dynamicRendering` (DXVK has no `VkRenderPass` objects at all), `maintenance4`, `shaderDemoteToHelperInvocation` (D3D `discard` semantics: the pixel keeps contributing to derivatives), `shaderZeroInitializeWorkgroupMemory` (zero-initialised groupshared memory, on for every D3D11 shader since 2.7), `subgroupSizeControl`, `synchronization2` (every barrier DXVK records is a `VkDependencyInfo`).

### Extensions (7 entries: 5 extensions, `VK_EXT_robustness2` with two features, plus the swapchain)

| Extension (feature) | Used for |
|---|---|
| `VK_EXT_depth_clip_enable` (`depthClipEnable`) | D3D's depth-clip toggle independent of clamping |
| `VK_EXT_robustness2` (`robustBufferAccess2`, `nullDescriptor`) | D3D's exact out-of-bounds rules and **null bindings**: unbound SRVs/UAVs/CBVs read zero |
| `VK_KHR_load_store_op_none` | Render-pass ops that neither load nor store, used by the tiler optimisations; core in Vulkan 1.4 |
| `VK_KHR_maintenance5` (`maintenance5`) | Pipelines without `VkShaderModule` objects (SPIR-V passed inline), `VK_FORMAT_A8_UNORM`, 64-bit pipeline/buffer usage flags. Required since 2.7, relied on since 2.5 |
| `VK_KHR_maintenance6` (`maintenance6`) | The `*2` binding commands DXVK records everywhere: `vkCmdBindDescriptorSets2`, `vkCmdPushConstants2`, `vkCmdSetDescriptorBufferOffsets2EXT` |
| `VK_KHR_swapchain` | Presentation |

**Push data:** with the legacy and descriptor-buffer models DXVK needs `maxPushConstantsSize ≥ 256`. Its own layout budget is 256 bytes in total: 32 shared, 40 per stage, 16 reserved (`dxvk_limits.h`) **[doc]**.

## 3. Optional features and what you lose without them

DXVK enables every optional feature it knows about if the driver has it (`enableFeaturesAndExtensions()`), after the policy pass in section 4. The most consequential ones **[doc]** (README, wiki, release notes, code comments):

| Optional feature | What it gives | Without it |
|---|---|---|
| `VK_EXT_graphics_pipeline_library` **and** `graphicsPipelineLibraryIndependentInterpolationDecoration` | Pipelines compiled when the game creates shaders, then fast-linked at draw time (chapter 07) | Full pipeline compiles at first draw: stutter |
| `VK_KHR_pipeline_library` | Required companion of GPL (no longer required on its own since 4 May 2026, `3a57d41` on `master`, released in 3.0; `5d62622` is the same change on the `proton-11` branch) | GPL path off |
| `VK_EXT_extended_dynamic_state3` (alpha-to-coverage, depth clip, rasterization samples, sample mask, line mode, sample locations) | Fewer pipeline variants; more draws stay on the fast-linked path | More late compiles with MSAA and some rasterizer states |
| `VK_EXT_shader_module_identifier` | Optimized pipelines can be compiled from identifiers without keeping SPIR-V in memory; helps 32-bit games | More memory per pipeline |
| `VK_EXT_descriptor_heap` | The 3.x binding model, lowest CPU overhead (chapter 08) | Descriptor buffers or legacy sets |
| `VK_EXT_descriptor_buffer` | The 2.7 binding model, deprecated by heaps | Legacy descriptor sets |
| `VK_KHR_unified_image_layouts` | Images stay in `GENERAL`; fewer layout transitions and barriers; lets independent render passes overlap (3.0) | More barriers |
| `VK_EXT_transform_feedback` (+`geometryStreams`) | D3D10/11 stream output | `CreateGeometryShaderWithStreamOutput` returns `DXGI_ERROR_INVALID_CALL` |
| `VK_EXT_memory_budget`, `VK_EXT_memory_priority`, `VK_EXT_pageable_device_local_memory` | Budget-aware allocation, eviction, defragmentation (chapter 05) | Allocator flies blind about other processes' VRAM use |
| `VK_KHR_present_id`/`present_wait` or `present_id2`/`present_wait2` | Frame-latency control tied to real presentation; DXGI frame statistics | Latency measured at GPU completion instead |
| `VK_EXT_present_timing` + `VK_KHR_calibrated_timestamps` | 3.2 frame pacing for non-native refresh rates and the limiter | Sleep-based pacing only |
| `VK_KHR_swapchain_maintenance1`/`VK_EXT_swapchain_maintenance1` | VSync toggles without swapchain recreation; present fences | Swapchain recreation on every sync-interval change |
| `VK_KHR_incremental_present` | DXGI dirty rectangles forwarded (3.1) | Full-frame presents |
| `VK_EXT_attachment_feedback_loop_layout` | D3D9 games that sample the render target they draw to (GTA IV and others) | Artifacts in those games |
| `VK_KHR_dynamic_rendering_local_read` (+ maintenance10) | Concurrent input-attachment access for feedback loops on tilers | Slower path |
| `VK_EXT_depth_bias_control` | Correct depth-bias scaling, especially without 24-bit depth formats | D3D9 shadow acne in some games |
| `VK_EXT_custom_border_color`, `VK_EXT_border_color_swizzle` | Arbitrary and format-correct border colours | Wrong border colours in some D3D9 games |
| `VK_EXT_non_seamless_cube_map` | Exact D3D9 cube sampling | Seamless filtering everywhere |
| `VK_EXT_sample_locations` | `D3DRS_MULTISAMPLEANTIALIAS` off on MSAA targets (3.0), D3D11 `ForceSampleCount=1` | Ignored |
| `VK_NV_framebuffer_mixed_samples` / `VK_AMD_mixed_attachment_samples` | D3D11 target-independent rasterization with single-sampled RTs (3.2) | Ignored |
| `VK_EXT_conservative_rasterization`, `VK_EXT_fragment_shader_interlock` | D3D11 FL 12_1 (conservative raster tiers, ROVs) | FL capped at 12_0 |
| Sparse binding/residency features | D3D11 tiled resources (FL 12_0 needs tier 2) | FL capped at 11_1 |
| `VK_EXT_line_rasterization` (+`wideLines`) | Smooth/rectangular lines when asked | Default lines |
| `VK_EXT_vertex_attribute_divisor` (spec ≥ 3) | Instance-rate divisors incl. zero | Emulation |
| `VK_KHR_maintenance7`…`11` | Small optimisations | Nothing visible |
| `VK_NV_raw_access_chains` | Better buffer code on NVIDIA (2.3.1) | Slightly slower shaders on NVIDIA |
| `VK_NV_low_latency2` | Reflex (2.6, rewritten in 3.2) | No Reflex |
| `VK_NVX_binary_import`, `VK_NVX_image_view_handle` | CUDA interop for DLSS through dxvk-nvapi | No DLSS |
| `VK_KHR_device_fault`, `VK_AMD_buffer_marker`, `VK_NV_device_diagnostic_checkpoints` | Hang location in `DXVK_DEBUG=hang` mode | Only enabled in that mode |
| `VK_KHR_external_memory_win32`, `VK_KHR_external_semaphore_win32`, `VK_KHR_win32_keyed_mutex` | Shared resources and keyed mutexes on Wine | Sharing limited |
| `VK_INTEL_*` device info | Knowing the Intel GPU generation (sin/cos precision workaround) | Conservative default |

## 4. Features DXVK switches off on purpose

`disableUnusedFeatures()` runs before device creation and overrides what the driver offers **[doc]**:

- **Descriptor heaps:** kept only on RADV, NVK, llvmpipe and ANV, and on NVIDIA from **595.84**, because heaps slowed down NVIDIA's first driver releases that had them. Every other driver, including AMD's Windows driver and AMDVLK (since 3.2) and **Turnip**, gets it switched off. The comment on Turnip explains the choice: the driver should see as much about the resources in use as possible, and CPU overhead is assumed not to matter there. `dxvk.enableDescriptorHeap = True` forces it on.
- **Descriptor buffers** (only when heaps are off): RADV, NVK, llvmpipe; NVIDIA only on GPUs with mesh shaders (Turing and newer; Pascal GPUs reportedly slow down badly with them); AMD Windows/AMDVLK only without FMASK (RDNA3+), because on RDNA2 and older it would disable FMASK and ruin MSAA; ANV only when `minSubgroupSize < 16` (Alchemist and older), as the 3.0.1 workaround for a Mesa hang. `dxvk.enableDescriptorBuffer` overrides.
- **Unified image layouts** off if `dxvk.enableUnifiedImageLayouts = False`.
- **CUDA interop** (`VK_NVX_*`) off on 32-bit, outside winevulkan, in safe mode, or with `dxvk.enableNvCudaInterop = False`.
- **Reflex** (`VK_NV_low_latency2`) off on 32-bit by default (`dxvk.enableNvLowLatency2`), and off whenever neither present-id extension is present.
- **`VK_EXT_multi_draw` off on Qualcomm's proprietary driver**, "broken on some devices".
- **All sparse features** off unless the device has a sparse-binding queue and binding, buffer residency, 2D image residency and aliasing together.
- `robustImageAccess` (1.3) off when `robustImageAccess2` exists; vertex-attribute divisor off below spec version 3; wide/rectangular/smooth lines only as a coherent set; raw access chains per option; NVIDIA mixed samples preferred over AMD's.
- **Presentation:** `present_id2` off on NVIDIA below 595; present timing only with calibrated timestamps **and** `present_id2`; only one of `present_id`/`present_id2` is enabled (the older one unless present timing is available); `present_wait`/`present_wait2` follow their id extension.
- **Hang debugging:** `VK_KHR_device_fault`, AMD buffer markers and NVIDIA checkpoints are disabled unless `DXVK_DEBUG=hang`.

## 5. Queues

`enableQueues()` asks for one queue in up to three families **[doc]**:

- **Graphics:** the first family with graphics + compute.
- **Transfer:** a family with transfer but neither graphics nor compute (a DMA/"SDMA" engine). Failing that, a compute-only family; failing that, the graphics family. Used for asynchronous uploads (`uploadBuffer`, `uploadImage`), more aggressively since 3.0.
- **Sparse binding:** the graphics family if it supports sparse binding, otherwise any family that does.

DXVK never uses more than one queue per family and does not use async compute for rendering work **[doc]**.

## 6. Choosing the GPU

- `DXVK_FILTER_DEVICE_NAME` (substring of the Vulkan device name), falling back to `dxvk.deviceFilter`; `DXVK_FILTER_DEVICE_UUID` (32 hex digits, since 2.6.2). Setting either also lets CPU devices through. A filter that matches nothing leaves the game with **no adapter at all** **[doc]**.
- `dxvk.hideIntegratedGraphics = True` hides iGPUs when a dGPU exists (used by profiles such as Diablo IV, World of Warcraft, Bright Memory).
- Integrated GPUs linked to a dedicated GPU report only 512 MiB as dedicated memory through DXGI, so games that pick "the GPU with most VRAM" pick the dGPU (chapter 11).
- Adapter order follows Vulkan enumeration; D3D9 can enumerate per display (`d3d9.enumerateByDisplays`, chapter 12).

## 7. Per-driver tuning, in one table

DXVK decides several behaviours from `VkDriverId` and version (`getPerfHints()`, `determineShaderOptions()`, `disableUnusedFeatures()`, the allocator and D3D9 options) **[doc]**:

| Driver | What DXVK does differently |
|---|---|
| **RADV** (Mesa, AMD) | Heaps and buffers on; compute mip generation on GFX10+ (32-wide subgroups); fused depth-stencil copies up to Mesa 25.3; descriptor byte offsets passed through; no `LowerFtoI`/`LowerF32toF16`; no constant-array lowering; no pipeline lifetime tracking on 32-bit; D3D9 strict float emulation by default ("mulz") |
| **AMD proprietary / AMDVLK** | Heaps off; buffers only without FMASK; depth-stencil copy fusion; in-bounds CBVs via buffer device address; mulz from AMDVLK 2.0.316; constant-array lowering on |
| **NVIDIA proprietary** | Heaps from 595.84, buffers on Turing+; render-pass clear-format workaround below 560.28.3; resolve-format workaround always; `LowerItoF` below 580; mulz strict float emulation from 565.57.1; `present_id2` from 595; CUDA interop for DLSS (64-bit); raw access chains; Reflex. (Compute mip generation is RADV-only on master anyway; the separate `proton-11` branch got an explicit "disable on Nvidia" commit on 24 Nov 2026) |
| **NVK** (Mesa) | Heaps and buffers on; mulz; no constant-array lowering |
| **ANV** (Mesa, Intel) | Heaps on; buffers only on pre-Battlemage parts (workaround); defragmentation only on Battlemage-class (subgroup ≥ 16); sin/cos lowering before Xe3; explicit point size up to Mesa 25.0.2 |
| **Intel Windows** | sin/cos lowering before Xe3; descriptor buffers off (Feb 2026). A commit that disabled pipeline libraries on Intel's Windows driver (28 Jun 2026, `e0be8e8`) was reverted two days later on `master` (`cdbccfe`; `f9867cc` is the same revert on a topic branch), its message saying the problem should be gone; 3.0.1 then shipped the Intel GPL-hang workaround of PR #5757, most likely the switch of spec-constant data from an inline uniform block to a real buffer on the legacy binding model (`4584e2b`, same day) **[inferred]** |
| **Turnip** (Mesa, Adreno) | **Tiler mode**; heaps **off by design**; no constant-array lowering (Mesa optimises them) |
| **Qualcomm proprietary** | **Tiler mode**; `VK_EXT_multi_draw` off; constant-array lowering **on**; heaps and buffers off (not on the allow-lists) |
| Honeykrisp, KosmicKrisp, MoltenVK | Tiler mode |
| panvk, Arm proprietary (Mali) | Tiler mode |
| v3dv, Broadcom; Imagination (Mesa and proprietary) | Tiler mode |
| llvmpipe | Heaps and buffers allowed (testing); skipped as an adapter unless filtered |

The comment above the tiler list doubts that most of these drivers can run DXVK at all, and adds them anyway **[doc]**. `dxvk.tilerMode = True/False` forces the decision either way.

## 8. The Vulkan profile file

`VP_DXVK_requirements.json` (Khronos Vulkan Profiles schema 0.8.1) describes the same requirements as installable profiles, one per API level: `VP_DXVK_d3d9_baseline`/`_optimal`, `VP_DXVK_d3d10_level_10_1_baseline`, `VP_DXVK_d3d11_level_11_0_baseline`, `..._11_1_baseline`/`_optimal`, `..._12_0_optimal`, `..._12_1_optimal` **[doc]**. Notable differences from the core gate:

- The **D3D11 baseline profile requires `VK_EXT_transform_feedback`**, which explains the wiki listing it as required; the core code treats it as optional and only fails stream-output shader creation.
- The FL 12_1 profile adds `VK_EXT_conservative_rasterization` and `VK_EXT_fragment_shader_interlock`.
- The profile was last touched for calibrated timestamps (May 2026), incremental present (Aug 2026) and unused-attachment dynamic rendering (Jun 2026), so it tracks master.

Driver developers can check a device against these profiles with the Khronos profiles tooling instead of running a game **[inferred]**.

## 9. Instance setup worth knowing

- DXVK loads the Vulkan loader itself; on Wine it can load `winevulkan.dll` directly (a 2.1 change that fixed stuck Uplay overlays) **[doc]**.
- Extension providers add instance/device extensions: the platform provider always; on Windows builds also OpenVR and OpenXR providers, so VR runtimes get the extensions they need (`DXVK_NO_VR` disables OpenVR) **[doc]**.
- `VK_EXT_debug_utils` is only enabled in a debug mode (`DXVK_DEBUG=…`, `dxvk.enableDebugUtils`, or automatically under RenderDoc via `ENABLE_VULKAN_RENDERDOC_CAPTURE=1` or Mesa's `MESA_VK_TRACE`); the log then warns "Debug Utils are enabled. May affect performance." (chapter 17) **[doc]**.
- The client API is passed to the driver through `VkApplicationInfo` (for example D3D9 sets its own flag so drivers can apply D3D9 texture-coordinate snapping) **[doc]**.

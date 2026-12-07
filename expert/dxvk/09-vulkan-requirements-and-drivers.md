# Vulkan requirements and drivers: what DXVK asks of a device, and what it does with the answer

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** the log says "Device does not support …" or "No adapters found"; you need to predict from a driver's feature list what DXVK will switch on; a behaviour differs between Turnip, Qualcomm's own driver and a desktop GPU; you are about to add a feature, a driver workaround or a requirement in `src/dxvk/dxvk_device_info.cpp`; you want to check the phone's Vulkan driver against DXVK.
> **Read first:** [01, section 7](../01-stack-on-the-fold7.md#7-what-dxvk-at-the-pin-needs-from-the-driver) (the short form of this file), [06](06-d3d11-and-dxgi.md) (feature levels from the front end's side). Present extensions are used in [08](08-presentation-and-frame-pacing.md); descriptor and pipeline paths in [04](04-pipelines-and-shaders.md); memory in [03](03-memory-and-resources.md).
> **Covers:** `src/dxvk/dxvk_device_info.h`, `src/dxvk/dxvk_device_info.cpp`, `src/dxvk/dxvk_adapter.cpp`, `src/dxvk/dxvk_instance.cpp`, `src/dxvk/dxvk_device_filter.cpp`, `src/dxvk/dxvk_device.cpp`, `src/dxvk/dxvk_options.cpp`, `src/dxvk/dxvk_limits.h`, `src/d3d11/d3d11_features.cpp`, `VP_DXVK_requirements.json`, the driver checks in the front ends, and the git history of these files from DXVK 2.4.1 to the pin. Turnip facts are from Mesa at d6cc2dc2e495.

## 1. The model in one screen

```text
DxvkInstance::createInstance      Vulkan 1.3 instance, "DXVK" engine, optional surface extensions
  └─ initAdapters                 one DxvkAdapter per physical device
       └─ DxvkDeviceCapabilities  query everything ─► policy (disableUnusedFeatures) ─► enable
            └─ checkDeviceCompatibility   1.3? graphics queue? every required feature still enabled? 256 bytes of push data?
       └─ DxvkDeviceFilter        name / UUID / software-driver filter, logs "Found device" and "Skipping: …"
       └─ sort: discrete, integrated, virtual, other
DxvkAdapter::createDevice         fresh capabilities ─► vkCreateDevice; on failure retry in safe mode
DxvkDevice                        perf hints (tiler mode), shader options, binding model
```

- **One table drives everything.** `DxvkDeviceCapabilities::getFeatureList()` lists every feature and extension DXVK knows, each with a `require` flag. Support is queried for all of them; a policy function then switches some off; whatever is left on is enabled on the device, and the extension of any enabled feature is enabled with it.
- **Requirements are global.** Since DXVK 2.7 every device must pass the same list, whatever API the game uses. D3D9, D3D10 and D3D11 then derive their own capabilities (feature level, caps) from what was enabled.
- **Required is checked after the policy.** `checkDeviceCompatibility()` reads the *enabled* set, so a policy that switched off a required feature would reject the device. No policy at the pin touches a required feature.
- **Driver identity is `VkPhysicalDeviceVulkan12Properties::driverID`**, not the PCI vendor. Almost every workaround is a `DxvkAdapter::matchesDriver()` call on a driver ID with an optional version range.
- **Tile-based GPUs** (Turnip, Qualcomm's driver, Mali, PowerVR and others) get one switch, the tiler mode hint, which changes how render passes are recorded, how memory is chosen and how often the front ends flush (section 8).

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/dxvk/dxvk_device_info.h` | `FeatureEntry`, the macros `ENABLE_FEATURE`, `ENABLE_EXT`, `ENABLE_EXT_FEATURE`; the structs `DxvkDeviceInfo`, `DxvkDeviceFeatures`, `DxvkDeviceExtensionInfo`, `DxvkDeviceQueueMapping`; the X-macro lists `CORE_VERSIONS`, `EXTENSIONS_WITH_FEATURES`, `EXTENSIONS_WITH_PROPERTIES` | `DxvkDeviceCapabilities` |
| `src/dxvk/dxvk_device_info.cpp` | the query, the policy, the required list, the compatibility check, the device log | the constructor, then `getFeatureList()`, `disableUnusedFeatures()`, `checkDeviceCompatibility()` |
| `src/dxvk/dxvk_adapter.cpp` | `DxvkAdapter`, `matchesDriver()`, `createDevice()`, memory heap info | `DxvkAdapter::createDevice` |
| `src/dxvk/dxvk_instance.cpp` | instance extensions, debug flags, adapter enumeration and sort | `DxvkInstance::initAdapters` |
| `src/dxvk/dxvk_device_filter.cpp` | `DXVK_FILTER_DEVICE_NAME`, `DXVK_FILTER_DEVICE_UUID`, `dxvk.deviceFilter` | `DxvkDeviceFilter::testAdapter` |
| `src/dxvk/dxvk_device.cpp` | `getPerfHints()`, `determineShaderOptions()`, `canUseGraphicsPipelineLibrary()`, `logBindingModel()` | `DxvkDevice::getPerfHints` |
| `src/dxvk/dxvk_options.cpp` | the `dxvk.*` options that steer the policy | `DxvkOptions::DxvkOptions` |
| `src/dxvk/dxvk_limits.h` | `MaxTotalPushDataSize` and the other limits | |
| `src/d3d11/d3d11_features.cpp` | feature level and D3D11 option bits from Vulkan features | `D3D11DeviceFeatures::GetMaxFeatureLevel` |
| `src/d3d9/d3d9_adapter.cpp` | vendor masking and vendor-keyed D3D9 caps | `D3D9Adapter::D3D9Adapter` |
| `VP_DXVK_requirements.json` | a Vulkan Profiles file that describes the requirements; **not read by the code** | `capabilities` |

## 3. Negotiation: how a device's answer becomes DXVK's choice

`DxvkDeviceCapabilities::DxvkDeviceCapabilities(instance, adapter, deviceInfo, safeMode)` runs, in order [src]:

1. `vkGetPhysicalDeviceProperties`. If `apiVersion` is below `DxvkVulkanApiVersion` (`VK_API_VERSION_1_3`, `src/dxvk/dxvk_instance.h`) it returns at once; the compatibility check then reports the version.
2. `initSupportedExtensions()`: enumerates and sorts the device extensions. For a device imported from another API (D3D11On12, `DxvkAdapter::importDevice`), only the extensions that device was created with count. Aliases are folded: with both KHR and EXT swapchain maintenance1 present, the EXT entry is erased. Two hardware hints are taken here: `m_hasMeshShader` (VK_EXT_mesh_shader, used to tell Turing-and-later Nvidia from older) and `m_hasFmask` (VK_AMD_shader_fragment_mask, pre-RDNA3).
3. `initSupportedFeatures()`: builds a pNext chain of every core block (`vk11`, `vk12`, `vk13`; there is no `vk14` block) and every extension feature struct, then calls `vkGetPhysicalDeviceFeatures2`. An extension with no feature struct gets a pseudo-feature that is true when the extension is present.
4. `initDeviceProperties()`, `initQueueProperties()`, `initMemoryProperties()`: the same for properties; the memory budget struct is chained only when VK_EXT_memory_budget is supported.
5. `disableUnusedFeatures(instance, safeMode)`: **the policy** (section 6).
6. `enableFeaturesAndExtensions()`: for every `FeatureEntry`, enabled = supported. An extension is enabled if at least one of its features is enabled, except those in `s_passiveExtensions` (only VK_EXT_memory_budget, which needs no enabling).
7. `enableQueues()`: graphics is the first family with both graphics and compute; compute prefers a family without graphics; transfer prefers a transfer-only family, else the compute one; sparse is the graphics family if it can bind sparse, else any family that can. All priorities are 1.0.

```cpp src=src/dxvk/dxvk_device_info.cpp
    if (m_queueMapping.graphics.family == VK_QUEUE_FAMILY_IGNORED)
      return std::string("Device does not have a graphics queue");

    for (const auto& f : getFeatureList()) {
      if (f.featureRequired && !(*f.featureEnabled)) {
        std::string message = str::format("Device does not support required feature '", f.readableName, "'");

        if (f.extensionEnabled)
          message += str::format(" (extension: ", f.extensionEnabled->extensionName, ")");

        return message;
      }
    }
```

- **Why one table.** Each entry carries pointers to the supported flag, the enabled flag, the extension it belongs to and a readable name. The query, the enabling, the check and the log ("Enabled features:", all features as 0 or 1 under their extension) all walk the same list, so a feature cannot be checked but not enabled, or enabled but not logged.
- **The readable name** is the feature member's name (`descriptorIndexing`), or for a pseudo-feature the extension field's name (`khrSwapchain`). The message names the extension when there is one.
- **The fourth check** is push data: without a descriptor heap, `maxPushConstantsSize` must be at least `MaxTotalPushDataSize` (256 bytes, `src/dxvk/dxvk_limits.h`): "Device does not support 256 of push data".
- **Device creation re-queries.** `DxvkAdapter::createDevice(bool safeMode)` builds a new `DxvkDeviceCapabilities` rather than reusing the enumeration copy (`b77fcfaa` "Re-query device properties on device creation"; enumeration uses limited info since `c237c058` and `9d627640`). It logs "Creating device:", then `logDeviceInfo()`. If `vkCreateDevice` fails it logs "Failed to create Vulkan device: <result>, retrying 'safe mode'." and tries once more with `safeMode`; a second failure throws "Failed to initialize DXVK device.".
- **Safe mode drops only the NVX extensions** (CUDA interop). It is not a general fallback; every other choice is the same on the second try [src].
- **What breaks:** a driver that advertises a feature it cannot create a device with fails both tries unless the feature is NVX. That is why the Qualcomm multi-draw workaround (section 6) exists as a policy line and not as a retry.

## 4. Hard requirements at the pin

All from `getFeatureList()` entries with `require` set to true [src]. Grouped by what needs them; the reasons are the code comments or the commit messages.

| Group | Features | Why |
|---|---|---|
| Version | Vulkan 1.3 device and instance (`DxvkVulkanApiVersion`) | dynamic rendering, synchronization2, maintenance4 and more are core there |
| Core 1.0 | `depthBiasClamp`, `depthClamp`, `dualSrcBlend`, `fillModeNonSolid`, `fragmentStoresAndAtomics`, `fullDrawIndexUint32`, `geometryShader`, `imageCubeArray`, `independentBlend`, `multiDrawIndirect`, `multiViewport`, `occlusionQueryPrecise`, `robustBufferAccess`, `sampleRateShading`, `samplerAnisotropy`, `shaderClipDistance`, `shaderCullDistance`, `shaderImageGatherExtended`, `shaderInt16`, `shaderInt64`, `shaderSampledImageArrayDynamicIndexing`, `textureCompressionBC` | D3D10-class rendering for every API; BC formats are not emulated |
| Core 1.1 | `shaderDrawParameters`, `storageBuffer16BitAccess` | shader compiler; D3D9 code (`701579e6`) |
| Core 1.2 | `bufferDeviceAddress`, `descriptorIndexing`, `descriptorBindingSampledImageUpdateAfterBind`, `descriptorBindingUpdateUnusedWhilePending`, `descriptorBindingPartiallyBound`, `runtimeDescriptorArray`, `hostQueryReset`, `samplerMirrorClampToEdge`, `scalarBlockLayout`, `shaderInt8`, `storageBuffer8BitAccess`, `timelineSemaphore`, `uniformBufferStandardLayout`, `vulkanMemoryModel` | binding model, queries, submission sync |
| Core 1.3 | `computeFullSubgroups`, `dynamicRendering`, `inlineUniformBlock`, `maintenance4`, `shaderDemoteToHelperInvocation`, `shaderZeroInitializeWorkgroupMemory`, `subgroupSizeControl`, `synchronization2` | render passes, compute shaders, barriers |
| Extensions | VK_EXT_depth_clip_enable (`depthClipEnable`) | "Depth clip matches D3D semantics where depth clamp does not" |
| | VK_EXT_robustness2 (`robustBufferAccess2`, `nullDescriptor`) | "all features effectively required for correctness"; `robustImageAccess2` stays optional |
| | VK_KHR_load_store_op_none (`khrLoadStoreOpNone`) | "LOAD_OP_NONE for certain tiler optimizations. Core feature in Vulkan 1.4, so probably supported by everything we need." |
| | VK_KHR_maintenance5, VK_KHR_maintenance6 | "relied on in various parts of the code" |
| | VK_KHR_swapchain (`khrSwapchain`) | presentation |
| Limit | `maxPushConstantsSize` ≥ 256, unless a descriptor heap is used | push data layout (`MaxTotalPushDataSize`) |
| Queue | a family with graphics and compute | the main queue |

**When each became required** (commit, first release, reason from the message) [src]:

| Commit | Release | Requirement | Reason given |
|---|---|---|---|
| `5a4d8921`, `3e924608` | 2.7 | the capability class: one global list | |
| `5fa2adc9` | 2.7 | maintenance5 | RenderDoc gained support |
| `e54ae1d4` | 2.7 | `shaderInt64` | |
| `2013193a` | 2.7 | `shaderZeroInitializeWorkgroupMemory` | |
| `0bf468ba` | 3.0 | `scalarBlockLayout` | |
| `36563ac5` | 3.0 | `depthClipEnable` | "fallback code has essentially been untested for years, and with dxbc-spirv the shader-side workaround is going away" |
| `9ca8f647` | 3.0 | maintenance6 | saves a fallback for null index buffers |
| `d16a0c89` | 3.0 | descriptor indexing features | |
| `a26f90e2` | 3.0 | load_store_op_none | "Should be supported by everything we care about." |
| `aadca41c`, `e19d221f`, `ea4f8777` | 3.0 | `fragmentStoresAndAtomics`, `shaderInt16`/`shaderInt8`, `samplerAnisotropy` | "Required in Vulkan 1.4" |
| `8c14cb8a` | 3.0 | `inlineUniformBlock` | |
| `701579e6` | 3.0 | 16- and 8-bit storage buffer access | already used in D3D9 code |
| `3a57d414` | 3.0 | VK_KHR_pipeline_library made *not* required | |

**DXVK 2.4.1, for comparison** (the GameNative default for the owner's GTA V Legacy container, see section 10): before the capability class, required features were chosen per API and feature level (`D3D11Device::GetMaxFeatureLevel(Instance, Adapter)` called `GetDeviceFeatures`, which `DxvkAdapter::checkFeatureSupport` tested). Its required extensions were robustness2 and swapchain, and depth clip and maintenance5 were optional [src: git history]. A driver that runs 2.4.1 can fail the pin.

### The profile file disagrees with the code

`VP_DXVK_requirements.json` (schema 0.8.1, profiles `VP_DXVK_d3d9_baseline`, `VP_DXVK_d3d11_level_11_0_baseline`, `VP_DXVK_d3d11_level_12_1_optimal` and others, API 1.3.204; `VP_DXVK_d3d9_optimal` says 1.3.224) is a description for tools; no source file reads it. Its `history` block stops at revision 6 (2025-03-24) although commits up to 2026 (`a26f90e2`, `701579e6`, `2008eaa5`) edited it. At the pin [src]:

| # | Profile says | Code does |
|---|---|---|
| 1 | no `scalarBlockLayout` | required (`0bf468ba`) |
| 2 | `shaderInt64` only in the 11_0 optional block | required for every API (`e54ae1d4`) |
| 3 | `multiDrawIndirect` only at 11_0; `dualSrcBlend`, `multiViewport` only in the D3D11 baseline | required for D3D9 too |
| 4 | no VK_KHR_swapchain | required |
| 5 | D3D11 baseline requires VK_EXT_transform_feedback with `geometryStreams` | optional; without it stream output fails at creation (section 5) |
| 6 | 12_1 requires tier-3 conservative rasterization properties | any conservative rasterization plus pixel interlock |
| 7 | 12_0 lists the sparse features | also needs `filterMinmaxSingleComponentFormats` and typed UAV loads for 18 formats |
| 8 | `maxPushConstantsSize` 256 always | waived with a descriptor heap |
| 9 | VK_EXT_swapchain_colorspace as a device extension | an instance extension since `3c40ca1b` |
| 10 | nothing on GPL, descriptor buffer, memory budget, present timing (VK_EXT_descriptor_heap is in `dxvk_common_optional`) | all optional and used |

Check a driver against `getFeatureList()`, not against the profile.

## 5. Optional features: what each one switches

The heart of this file. "Policy" means `disableUnusedFeatures()` may switch it off even when the driver has it (section 6). Readers are given as file and symbol [src].

### Extensions

| Extension (feature) | Switches on | Without it |
|---|---|---|
| VK_EXT_graphics_pipeline_library | pipeline libraries, fast-linked pipelines (`canUseGraphicsPipelineLibrary()` also needs `graphicsPipelineLibraryIndependentInterpolationDecoration` and `dxvk.enableGraphicsPipelineLibrary` not False) | every pipeline compiled whole at first use, on the CS thread (the state cache that once pre-built them was removed in 2.7, `57d5a1e4`); more stutter. See [04](04-pipelines-and-shaders.md) |
| VK_KHR_pipeline_library | dependency of the above ("Dependency for graphics pipeline library") | no GPL |
| VK_EXT_extended_dynamic_state3 | dynamic depth clip, rasterization samples, sample mask, alpha to coverage, line mode, sample locations (`dxvk_graphics.cpp`, `canCreateBasePipeline()`) | more pipeline variants; with no dynamic `DepthClipEnable`, pipelines with depth clip off are compiled late |
| VK_EXT_descriptor_heap | binding model "Descriptor heap"; waives the 256-byte push limit | policy: on only for RADV, NVK, llvmpipe, ANV and Nvidia ≥ 595.84 |
| VK_EXT_descriptor_buffer | binding model "Descriptor buffer" (`canUseDescriptorBuffer()`: buffer and not heap) | binding model "Legacy" (descriptor sets). Policy: off on Turnip and Qualcomm |
| VK_EXT_multi_draw | context feature `DirectMultiDraw`, if `maxMultiDrawCount` ≥ `DirectMultiDrawBatchSize` (256) | one draw call per draw. Policy: off on Qualcomm's driver |
| VK_EXT_memory_budget | real budgets in `getMemoryHeapInfo()` and `updateMemoryHeapBudgets()`; a "Budget:" line in the device log | budget = heap size; `dxvk.maxMemoryBudget` does nothing, as its only reader, `updateMemoryHeapBudgets()`, returns at once without the extension |
| VK_EXT_memory_priority, VK_EXT_pageable_device_local_memory | allocation priority; `vkSetDeviceMemoryPriorityEXT` | driver default placement |
| VK_EXT_transform_feedback | D3D11 stream output, D3D10 geometry shaders with output | `CreateGeometryShaderWithStreamOutput` returns `DXGI_ERROR_INVALID_CALL` |
| VK_EXT_conservative_rasterization | D3D11 conservative raster tier 1–3 (tier from `degenerateTrianglesRasterized` and `fullyCoveredFragmentShaderInputVariable`); needed for 12_1 | tier 0, feature level at most 12_0 |
| VK_EXT_fragment_shader_interlock (`fragmentShaderPixelInterlock` only) | D3D11 `ROVsSupported`; needed for 12_1 | no ROVs |
| VK_EXT_shader_stencil_export | D3D11 `PSSpecifiedStencilRefSupported`; faster depth-stencil copies | bitwise stencil fallbacks in meta copies (`useBitwiseStencil`) |
| VK_EXT_depth_bias_control | `cmdSetDepthBias2` with an exact representation (D3D11 UNORM, D3D9 `m_depthBiasRepresentation`) | depth bias scaled by the driver's own rule |
| VK_EXT_line_rasterization | D3D11 rectangular lines (`MultisampleEnable`) and smooth lines (`AntialiasedLineEnable`) | policy: unless both `rectangularLines` and `wideLines` exist, all line modes go off |
| VK_EXT_custom_border_color, VK_EXT_border_color_swizzle | arbitrary sampler border colours; swizzle "Fix some border color jank" | the nearest fixed border colour (`determineBorderColorType`, sum of absolute differences) and the warning "Custom border colors not supported" |
| VK_EXT_non_seamless_cube_map | D3D9 legacy cube sampling | seamless sampling everywhere |
| VK_EXT_attachment_feedback_loop_layout | D3D9 hazard layout (`m_hazardLayout`) for render targets sampled in the same pass | `VK_IMAGE_LAYOUT_GENERAL` for that case |
| VK_EXT_vertex_attribute_divisor (spec 3 or later) | instanced vertex attributes with a divisor | policy: spec below 3 turns it off |
| VK_EXT_sample_locations | D3D9 and D3D11 sample positions (`canUseSampleLocations()`, needs EDS3 too) | driver's default positions |
| VK_AMD_mixed_attachment_samples, VK_NV_framebuffer_mixed_samples | target-independent rasterization (`canUseMixedSamples()`, `0cbcd0fd`) | that D3D11 feature is unsupported. NV disables AMD when both exist |
| VK_KHR_dynamic_rendering_local_read | input-attachment reads in a pass; with maintenance10 and unified layouts, `copyImageInline` (`ec9111c0`: "Needs maintenance10 to not regress performance") | copies end the render pass |
| VK_KHR_unified_image_layouts | `DxvkImage::canUseUnifiedLayout()`: fewer layout transitions. Option `dxvk.enableUnifiedImageLayouts` | per-use layouts. Also on RADV RDNA1/2 for some images without the extension (`6bd44439`) |
| VK_KHR_maintenance7 | separate depth and stencil attachment access | depth and stencil treated as one |
| VK_KHR_maintenance8 | depth-colour copy compatibility | copies through a meta pass |
| VK_KHR_maintenance9 | enabled; per-family `VkQueueFamilyOwnershipTransferPropertiesKHR` is queried but nothing at the pin reads it; a `dxvk_context.cpp` barrier comment cites its 3D-image semantics | no reader to change |
| VK_KHR_maintenance10 | sRGB resolve control (`resolveSrgbFormatSupportsTransferFunctionControl`); `copyImageInline` | no inline copies |
| VK_KHR_maintenance11 | transfer-queue copies with discard (`prepareOutOfOrderTransfer`) | |
| VK_EXT_shader_module_identifier with `pipelineCreationCacheControl` | `canUsePipelineCacheControl` | |
| VK_KHR_shader_float_controls2, VK_KHR_shader_subgroup_uniform_control_flow | shader compiler flags; compute mip generation (with `shaderFloat16`) | graphics-path mip generation |
| VK_EXT_external_memory_win32, VK_KHR_win32_keyed_mutex | D3D11 shared resources and keyed mutexes ("Keyed mutex support in wine") | warning "External memory features not supported", tier 1 still claimed |
| present_id, present_wait, present_id2, present_wait2, VK_EXT_present_timing, VK_KHR_calibrated_timestamps, swapchain_maintenance1, incremental_present, swapchain_mutable_format, hdr_metadata | presentation and pacing: see [08](08-presentation-and-frame-pacing.md) | policy: only one ID pair is kept; present timing needs calibrated timestamps and present_id2 |
| VK_NV_low_latency2 | Reflex (`m_reflexEnabled`) | policy: 64-bit only, option `dxvk.enableNvLowLatency2` |
| NVX binary import and image view handle | CUDA interop | policy: Wine only, 64-bit only, not in safe mode |
| VK_KHR_device_fault, VK_AMD_buffer_marker, VK_NV_device_diagnostic_checkpoints | hang reports (`dxvk_hang.cpp`) | policy: off unless `DXVK_DEBUG=hang` |
| VK_NV_raw_access_chains | `SupportsNvRawAccessChains` ("improves performance on NV") | option `dxvk.enableNvRawAccessChains` |
| VK_INTEL_device_info (`intelDeviceInfo`) | `deviceIpVersionArch`, the Intel sin/cos decision | `LowerSinCos` on every Intel GPU |

### Core features that are optional

| Feature | Switches on | Without it |
|---|---|---|
| `drawIndirectFirstInstance`, `tessellationShader` | D3D11 feature level 11_0 | feature level 10_1 |
| `logicOp` | `OutputMergerLogicOp`, feature level 11_1 | blend-state logic ops ignored, 11_0 |
| `vertexPipelineStoresAndAtomics` | 11_1; D3D9 vertex-stage stores | 11_0 |
| `shaderFloat64` with `shaderInt64` | D3D11 doubles | no double-precision shaders |
| `shaderFloat16` with `shaderInt16` | D3D11 minimum precision; `Supports16BitArithmetic` | full precision |
| sparse binding and residency | D3D11 tiled resources tiers; sparse memory types in `dxvk_memory.cpp` | tier 0; feature level at most 11_1. Policy: needs a sparse queue and all four of binding, buffer, image 2D, aliased |
| `samplerFilterMinmax` | min/max filtering, tiled resources tier 2 | |
| `variableMultisampleRate` | context feature `VariableMultisampleRate` | the render pass is interrupted when the sample count changes |
| `depthBounds` | depth bounds test; D3D9 NVDB, only if the reported vendor is Nvidia | |
| `drawIndirectCount` | D3D11 extension for indirect count draws | |
| `shaderOutputViewportIndex`, `shaderOutputLayer` | D3D11 `VPAndRTArrayIndexFromAnyShaderFeedingRasterizer` | geometry shader needed |
| `storagePushConstant16`, `storagePushConstant8` | `SupportsSubDwordPushData` | 32-bit push data |
| `robustImageAccess2` | policy turns 1.3 `robustImageAccess` off in its favour | |

## 6. Driver workarounds

Every `matchesDriver()` condition and driver check at the pin, with the commit that introduced the current form. `matchesDriver(driver, minVer, maxVer)`: the minimum is inclusive, the maximum exclusive, a zero `Version()` is unbounded (`src/dxvk/dxvk_adapter.cpp`) [src].

### In the policy (`disableUnusedFeatures`)

| Condition | Effect | Commit, reason |
|---|---|---|
| Qualcomm proprietary | `multiDraw` off, so VK_EXT_multi_draw is not enabled | `9c395fd6`: the driver "will fail device creation if we enable EXT_multi_draw, despite advertizing it as supported"; comment now says "on some devices" |
| not RADV, NVK, llvmpipe, ANV, or Nvidia ≥ 595.84 | descriptor heap off | `ba5ae90e`, `950b6113`, `50c26a49`, `b5fadf8e`, `dcc0438c`; AMD proprietary removed by `076922bd` ("Fixes #5837"). Comment: "Keep this disabled on Turnip for now to give the driver as much information about resources used as possible; CPU overhead should not matter there" |
| descriptor heap on; or none of: RADV, NVK, llvmpipe, Nvidia with mesh shaders, AMD (open or proprietary) without fmask, ANV with `minSubgroupSize` < 16 (option `dxvk.enableDescriptorBuffer` overrides the second test) | descriptor buffer off | `9a13726f` (Pascal "massive perf drops"), `859533b6` (AMDVLK on RDNA2 and older), `fc099e49` (Intel Alchemist or older), `00b59900` (Intel Windows) |
| Nvidia < 595.0.0 | present_id2 off | |
| 32-bit | Reflex and NVX off | |
| not Wine, or safe mode, or `dxvk.enableNvCudaInterop` false | NVX off | `49a16191`, `60978eb9` (device creation failures) |

### In the device (`getPerfHints`, `determineShaderOptions`)

| Condition | Effect | Commit |
|---|---|---|
| stencil export and (RADV < 25.3.99, AMD open source, AMD proprietary) | `preferFbDepthStencilCopy` | `0ec59ecc` |
| Nvidia < 560.28.3 | `renderPassClearFormatBug` | `c968ba62` |
| Nvidia, all | `renderPassResolveFormatBug` | `c2f9932a` |
| Turnip, Qualcomm proprietary, HoneyKrisp, MoltenVK, PanVK, ARM proprietary, V3DV, Broadcom, both Imagination drivers, KosmicKrisp | **tiler mode** (section 8) | `4a92b92f`, `60bf1f9e`, `1aecb5d9` |
| RADV with `minSubgroupSize` 32 | `preferComputeMipGen` | Nvidia removed by `654a2410` |
| AMD drivers | `preferDescriptorByteOffsets` | |
| Intel before Xe3 (`deviceIpVersionArch` < 30) | `LowerSinCos` | `56bac6b1` |
| everything except RADV | `LowerFtoI`, `LowerF32toF16` | `59bd6fb3` |
| AMD | `LowerInBoundsCbvToBda` | `8484a5cc` |
| Nvidia < 580 | `LowerItoF` | `6c81100c` |
| ANV < 25.0.3 | `ExportPointSize` | `732b1664` |
| everything except RADV, NVK, Turnip, HoneyKrisp, llvmpipe, ANV | `LowerConstantArrays` | `5264dcaa` |
| 32-bit, GPL, not RADV (Auto) | `mustTrackPipelineLifetime` | |

### Elsewhere

- **Presenter:** Nvidia's fence bug (`1c27dd44`); the trusted calibration list for present timing under Wine names ANV, RADV, llvmpipe, Turnip, NVK and Nvidia, not Qualcomm's driver (`ca53d543`). See [08](08-presentation-and-frame-pacing.md).
- **D3D9:** an Adreno 7xx MSAA comment: "Adreno 7XX GPUs cannot report general support for 8x MSAA", so per-format limits are queried (`8c877df0`). `hasMulz` float emulation for RADV, NVK, AMD open source ≥ 2.0.316 (`6308266a`) and Nvidia ≥ 565.57.1 (`62970d24`). Vendor masking: a vendor that is not AMD, Nvidia or Intel is reported as an AMD RX 6700 XT, "Detected nonclassical vendor ID" (`d121ec5d`, first in v2.7; 2.4.1, GameNative's default, passes the real vendor ID); D3D9 caps keyed on vendor then follow the *reported* vendor.
- **DXGI** hides only AMD, Nvidia or Intel per option; Qualcomm's 0x5143 passes through.
- **Descriptor worker:** a Steam Deck hack (`4ffa5810`); ANV defragmentation needs `minSubgroupSize` ≥ 16 (`389702c0`).

### Qualcomm and Turnip, in one list

- Qualcomm proprietary: no multi-draw; tiler mode; `LowerConstantArrays` on; not trusted for present-timing calibration; no descriptor heap or buffer.
- Turnip: tiler mode; `LowerConstantArrays` off; trusted for calibration; no descriptor heap (explicit comment) or buffer.
- **There is no Qualcomm vendor constant**: `DxvkGpuVendor` has only Amd, Nvidia, Intel. Qualcomm is recognised only by driver ID.
- **Version cut-offs do not work on Qualcomm's numbering.** `DxvkDeviceCapabilities::decodeDriverVersion` decodes Nvidia and Intel Windows specially and everything else with `VK_API_VERSION_MAJOR`, which keeps 7 bits. The phone's 0x80320027 (512.800.39 by Qualcomm's own reading) decodes to **0.800.39** [inferred: computed from the macro]. A future `matchesDriver(VK_DRIVER_ID_QUALCOMM_PROPRIETARY, Version(512, …))` would never match. No cut-off at the pin uses a Qualcomm version.

## 7. Device filtering and selection

- `DxvkInstance::initAdapters` enumerates physical devices. If any is not a CPU device, software drivers are skipped (`SkipCpuDevices`), unless a name or UUID filter is set.
- `DxvkDeviceFilter::testAdapter` logs "Found device: <name> (<driver> <version>)", then the first reason that applies: "  Skipping: <compatibility message>", "  Skipping: Device filter", "  Skipping: UUID filter", "  Skipping: Software driver".
- Filters: `DXVK_FILTER_DEVICE_NAME` (else `dxvk.deviceFilter`), a substring of the device name; `DXVK_FILTER_DEVICE_UUID`, a substring of the UUID in hex.
- Sort: discrete, integrated, virtual, other, stable within a class. `dxvk.hideIntegratedGraphics`, when both a discrete and an integrated GPU exist, keeps only the discrete ones (virtual and other devices are dropped too: `m_adapters.resize(numDGPU)`). With one of each, `linkToDGPU` pairs them.
- No adapter left: "DXVK: No adapters found. Please check your device filter settings and Vulkan drivers. A Vulkan 1.3 capable setup is required." D3D11 device creation then fails.
- D3D11 uses a DXVK adapter's own Vulkan adapter; only for a foreign DXGI adapter does it look up by LUID, then vendor and device ID, then adapter 0 (`d3d11_main.cpp`).

## 8. Tile-based GPUs: every place the core adapts

`DxvkDevicePerfHints::preferRenderPassOps` is the tiler mode. It is set from the driver list in section 6, then `applyTristate` with `dxvk.tilerMode` (Auto, True, False). `preferCachedMemory` follows it. The comment on the driver list: "Most of these drivers probably can't run DXVK anyway" [src].

| Place | What tiler mode changes | Commits |
|---|---|---|
| Render pass recording (`renderPassBindFramebuffer`) | every pass is recorded into a secondary command buffer (`GpRenderPassSecondaryCmd`, `VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT`), so load, store, resolve and render area can be decided when the pass ends: "Some hardware will not work properly if we don't trim the render area" | `00299b26` (2.6), `d92226b6` (3.1) |
| End of pass (`renderPassUnbindFramebuffer`) | `flushRenderPassResolves()`, `flushRenderPassDiscards()` (discard becomes store op DONT_CARE, `fcabffc1`), `finalizeLoadStoreOps()`, then `cmdBeginRendering` and `cmdExecuteCommands` | |
| Load and store ops (`adjustAttachmentLoadStoreOps`) | untouched attachments get NONE/NONE; read-only ones do not store; this is why load_store_op_none is required | `a26f90e2` |
| Render area (`adjustRenderArea`) | trimmed to the drawn region when the pass has no clear or resolve; one layer when nothing is layered | `8b7b609c`, `f06578bc` |
| Clears (`hoistInlineClear`) | folded into the load op | `24d9118a`, `2b6fa149` |
| Resolves (`resolveImageInline`) | inside the pass, at store time; desktop resolves late | `fa2d791d`, `1cabbee2`, `3321d331` |
| Barriers (`DxvkBarrierBatch`, `m_keepImageBarriers`) | image barriers are kept, not merged into one memory barrier | `fd704f42` |
| Memory (`determineMemoryTypesWithPropertyFlags`) | host-visible device memory requests go to cached memory: "On tilers, we are likely running on an ARM system where uncached stores are expected to be very slow" | `e3d3f69f` |
| Flushing (`GetMaxFlushType` in D3D11 and D3D9) | implicit flushes become strong hints, so `GpuFlushTracker::considerFlush` flushes far less often (weak hints only above `MaxCostPerSubmission`); D3D11 flushes at render pass boundaries (`NotifyRenderPassBoundary`); explicit `Flush()` calls without an event are ignored while an MSAA pass is unresolved (`m_hasPendingUnresolvedPass`, "a very dirty heuristic to work around some Unity Engine performance issues") | `80fb7e22` ("Probably needs work, just disable most of the heuristic"), `a1456344`, `813ae020` |
| Local read | in-pass reads instead of splitting | `cb28ab12`; flag fix `94c9033e` (30 Nov 2026, after 3.2: the secondary-buffer flag was assigned over the local-read flag) |

**What remains expensive on a tiler** [src, with inference marked]:

- Anything that ends a pass early: a copy into a bound render target without `copyImageInline` (needs maintenance10, which upstream Turnip does not advertise, section 10), a clear of a subresource that is not a whole attachment, a query or barrier the pass cannot hold. Each split stores and reloads the tile memory [inferred].
- Secondary command buffers cost CPU on every pass; DXVK pays this unconditionally on tilers.
- Front ends still say otherwise: D3D11 reports `TileBasedDeferredRenderer` FALSE with the comment "Assume no TBDR. DXVK does not optimize for TBDR architectures anyway", and `UnifiedMemoryArchitecture` FALSE, even on a phone whose heaps are all device-local (`DxvkAdapter::isUnifiedMemoryArchitecture()` would say true). Games that branch on these see a desktop GPU.

## 9. Feature levels

The front-end side is in [06](06-d3d11-and-dxgi.md). The Vulkan inputs, from `D3D11DeviceFeatures::GetMaxFeatureLevel` [src]:

| Level | Needs, beyond the global requirements |
|---|---|
| 10_1 | nothing more |
| 11_0 | `drawIndirectFirstInstance`, `tessellationShader` (it also re-checks `fragmentStoresAndAtomics` and `multiDrawIndirect`, which are already required) |
| 11_1 | `logicOp`, `vertexPipelineStoresAndAtomics` |
| 12_0 | tiled resources tier 2 (sparse binding, buffer, image 2D, aliased, standard 2D block shape, `shaderResourceResidency`, `shaderResourceMinLod`, `samplerFilterMinmax`, `filterMinmaxSingleComponentFormats`, strict non-resident, no aligned mip size) and typed UAV loads (18 formats with `VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT`) |
| 12_1 | a conservative rasterization tier above 0 and ROVs (pixel interlock) |

`d3d11.maxFeatureLevel`, when it names a known level, replaces this result at device creation (`D3D11Device::GetMaxFeatureLevel`, which does not compare it with the device's own maximum), so it can raise the level as well as lower it. The device log prints "Maximum supported feature level"; a game asking for more gets E_INVALIDARG with "Minimum required feature level … not supported".

## 10. The owner's phone

**What is known** [F7 unless marked]:

- Galaxy Z Fold 7, Adreno 830, Android 16, Qualcomm driver 512.800.39 (`0x80320027`) (`research/STATE.md`).
- Windows games run under GameNative with its Graphics Driver Wrapper and the Turnip build "Turnip Gen8 V30", a fork build, not upstream Mesa (`kit/wine/ENHANCED.md`, [01](../01-stack-on-the-fold7.md)).
- The container sets `WRAPPER_VK_VERSION=1.3.284`, `WRAPPER_EMULATE_BCN=3`, `TU_DEBUG=noconform,nolrz` (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`).
- That probe's Direct3D 12 ran on vkd3d-proton; its DXGI was DXVK's, which writes `f7d3d12probe_dxgi.log` (`kit/wine/tools/d3d12probe/README.md`; the container's DXVK, not the pin). DXGI there showed "Adreno (TM) 830", vendor 0x5143, 11327 MB, a local budget of 4805 MB, feature level 12_0, tiled resources tier 2, conservative rasterization tier 2, no ROVs. Without VK_EXT_memory_budget, `DxgiAdapter::QueryVideoMemoryInfo()` reports the device-local heap sizes as the budget, so a budget below them means the extension reaches DXVK through Wine and the wrapper [inferred: same code at the pin and in 2.4.1].
- The GTA V Legacy container uses DXVK 2.4.1 (gplasync), not the pin (`research/fps/04-gta-v-in-gamenative.md`). Its requirements are those of section 4's 2.4.1 paragraph.

**Upstream Turnip at the Mesa pin** [other: Mesa source, `tu_device.cc` and `tu_common.h`; not the phone's build]:

| Item | Upstream Turnip | DXVK at the pin would then [inferred] |
|---|---|---|
| `maxPushConstantsSize` | 256 (`MAX_PUSH_CONSTANTS_SIZE`) | pass the push-data check exactly at the limit |
| GPL, independent interpolation | yes | use GPL |
| `geometryShader`, `tessellationShader`, `textureCompressionBC` | yes, except A702 | pass; 11_0 |
| `logicOp`, `vertexPipelineStoresAndAtomics` | yes | 11_1 |
| `shaderFloat64` | no | no D3D11 doubles |
| sparse | if the chip has it | tiled resources tiers follow |
| descriptor heap / buffer | no heap; buffer yes | binding model Legacy (DXVK's own policy excludes the buffer) |
| multi_draw, EDS3, depth_clip_enable, robustness2, load_store_op_none, maintenance5–9 | yes | all used |
| maintenance10, maintenance11 | no | no `copyImageInline`, no sRGB resolve control |
| conservative rasterization | chip generation 7 and later | tier 1 or more |
| fragment_shader_interlock | no | no ROVs, so 12_0 at most, matching the probe |
| memory_priority, pageable, depth_bias_control, device_fault | no | driver defaults |
| present_id/wait 1 and 2, present_timing, calibrated timestamps | yes (timing if the chip has calibrated timestamps) | full pacing path, see [08](08-presentation-and-frame-pacing.md) |

Whether the fork build, the wrapper and winevulkan pass all of this through to a Windows app is not known [lead: a DXVK info log from the phone answers it].

**How to check the phone against this file:**

1. Run a DXVK title with `DXVK_LOG_LEVEL=info` as a container variable. The F7 Wine patch 0011 sets `warn` only when the variable is unset or none, so `info` survives the patch. The patch sets `DXVK_LOG_PATH` to `Download/F7/` only for executables in `WINE_F7_GFXLOG` (default: GTA V Legacy, Enhanced and the probe; setting it replaces the list), so add the title's executable there. Whether GameNative overrides a container's `DXVK_LOG_LEVEL` is not known [lead].
2. Read, in order: "Found device:" and any "Skipping:" line (the reason is the compatibility message); "Creating device:"; "  Driver   :"; the queue lines (is there a sparse queue?); "  Budget:" lines (memory budget visible?); "Enabled extensions:"; "Enabled features:" (every feature as 0 or 1); "Binding model:"; then the D3D11 "Maximum supported feature level".
3. From a vulkaninfo-style dump made *inside the container* (the system's `cmd gpu vkjson` shows Qualcomm's driver, not Turnip [lead]), check: `apiVersion` ≥ 1.3; a queue family with graphics and compute; every feature in section 4's table; the six required extensions; `maxPushConstantsSize`; `driverID`; `graphicsPipelineLibraryIndependentInterpolationDecoration`; the EDS3 features; VK_EXT_memory_budget; a family with sparse binding; the present extensions; `maxMultiDrawCount`.
4. Compare `WRAPPER_VK_VERSION` with what DXVK logs; if the wrapper hides extensions above its version, maintenance5/6 decide the outcome ([01, section 7](../01-stack-on-the-fold7.md#7-what-dxvk-at-the-pin-needs-from-the-driver)) [lead].

## Invariants

- **I1.** Every feature DXVK enables appears once in `getFeatureList()`; query, enabling, check and log all walk that list.
- **I2.** An extension is enabled only if one of its features is enabled (or it is passive). Switching off an extension's only feature removes the extension.
- **I3.** Required features are checked on the enabled set, after the policy. A policy must never switch off a required feature.
- **I4.** The device is created from a fresh query, not from the enumeration copy.
- **I5.** Driver identity is the driver ID; vendor IDs serve the D3D front ends (masking, DXGI's reported user-mode driver version, D3D9 caps and quirks such as the depth-bias value and alpha-to-coverage), adapter lookup and two hacks (the Steam Deck descriptor hack, D3D11's Intel driver on Windows), none for Qualcomm.
- **I6.** Safe mode changes only the NVX extensions.

## Pitfalls

- **P1.** Reading the profile JSON as the requirement list. It lags the code (section 4).
- **P2.** Writing a Qualcomm version cut-off in Qualcomm's own numbering. It decodes with a 7-bit major (section 6).
- **P3.** Assuming the policy is the only gate: features also need properties (GPL needs independent interpolation; multi-draw needs `maxMultiDrawCount` ≥ 256; sparse needs a sparse queue).
- **P4.** Queue mapping when a queue type is absent: index by a family that may be `VK_QUEUE_FAMILY_IGNORED`. Fixed twice: `ca1aa206` ("Sigh, this again.") and `c42bd323`, which fixed an out-of-bounds read from `9157dcc0` on a device without a sparse queue.
- **P5.** Imported devices: the extension list must be the imported one (`0d0217c9`, a crash, #5031).
- **P6.** Present ID pairs: DXVK enables one pair. Preferring the new pair (id2/wait2) caused issues with external layers and some Wayland setups on Mesa, so `2e9ef72b` made the old pair preferred; present timing needs id2 and is the exception.
- **P7.** Option names: `dxvk.disableNvLowLatency2` worked from `c700d764` (v2.6) until `3e924608` (v2.7) stopped using it; it was then read but ignored until `a7e278a6` renamed it `dxvk.enableNvLowLatency2`. The header comment still says "Disable". `dxvk.useRawSsbo` is read but has done nothing since `fcc91dc8`; `dxvk.conf` still documents it.
- **P8.** `dxvk.maxMemoryBudget` without VK_EXT_memory_budget caps nothing: `DxvkMemoryAllocator::updateMemoryHeapBudgets()` returns before it reads the option, and the budget stays the heap size.

## How to change it

- **Add an optional feature:** follow `2008eaa5` (maintenance11): one line each in `EXTENSIONS_WITH_FEATURES`, `DxvkDeviceFeatures`, `DxvkDeviceExtensionInfo` and `getFeatureList()` with `require` false, a reader in the code, and the profile. Also `f49aff09`, `e54e5979`.
- **Add a driver workaround:** a `matchesDriver()` line in `disableUnusedFeatures()` with a comment naming the bug: `9c395fd6` (Qualcomm multi-draw), `9a13726f` (older Nvidia), `076922bd` (AMD heap). Use a version range so a fixed driver gets the feature back.
- **Raise a requirement:** flip `require`, remove the fallback, update the profile: `a26f90e2` (load_store_op_none: profile, `dxvk_context.cpp` fallback, `dxvk_device_info.cpp`), `701579e6`. A raised requirement drops every device without it at enumeration, with "Skipping:".
- **Change tiler behaviour:** gate it on `perfHints().preferRenderPassOps`, never on a driver ID, so `dxvk.tilerMode` can test it on a desktop GPU.

## How to check

- The device log (section 10, step 2) is the ground truth for one machine.
- `dxvk.tilerMode = True` on a desktop GPU exercises the tiler paths.
- `DXVK_FILTER_DEVICE_NAME` with a wrong name shows the "Skipping: Device filter" path and the "No adapters found" message.
- `DXVK_DEBUG=hang` enables the hang extensions and shows whether the driver has them.

## In flux at the pin

- The descriptor heap allow-list, revised seven times in 2026 (section 6).
- Present timing (`54ebf7f2`, `1e299d06`) and mixed samples (`0cbcd0fd`) are new.
- `654a2410` (Nvidia compute mip generation removed, 24 Nov) is in DXVK 3.2 (tagged 26 Nov); `94c9033e` (tiler local-read flag, 30 Nov) is after 3.2 and in no release.
- The profile file trails the code.

## Terms

- **Capabilities:** `DxvkDeviceCapabilities`, the query-policy-enable object.
- **Policy:** `disableUnusedFeatures()`.
- **Pseudo-feature:** the true/false flag DXVK keeps for an extension with no feature struct.
- **Tiler mode:** `preferRenderPassOps`, from the driver list or `dxvk.tilerMode`.
- **Binding model:** Legacy, Descriptor buffer or Descriptor heap.
- **Safe mode:** the second device-creation attempt, without NVX.

## Not covered

- How each binding model records descriptors: [04](04-pipelines-and-shaders.md).
- The memory allocator beyond budgets: [03](03-memory-and-resources.md).
- Config files and logging: [10](10-config-debugging-testing.md).
- Turnip's internals on Android: [Mesa 15](../mesa/15-turnip-on-android.md).
- D3D9 caps in full: [07](07-d3d9-and-d3d8.md).

<!-- anchors-ignore: src/freedreno/vulkan/tu_device.cc tu_device.cc tu_common.h Download/F7/ MAX_PUSH_CONSTANTS_SIZE GetDeviceFeatures checkFeatureSupport disableNvLowLatency2 WRAPPER_VK_VERSION WRAPPER_EMULATE_BCN TU_DEBUG f7d3d12probe_dxgi WINE_F7_GFXLOG | Mesa source at its own pin, names removed from DXVK before the pin (from git history), GameNative container variables printed in this repository's probe file, or names from this repository's F7 Wine patch 0011 and probe README -->

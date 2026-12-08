# Vulkan 02: every new extension of 2025 and 2026, and what each is for

> *Corrected 3 Dec 2026:* 3 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 from the Vulkan-Docs change log, registry (`vk.xml`) and proposal documents at spec 1.4.369, plus driver release notes. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

- **97 new extensions arrived in 2025–2026** (spec 1.4.305 to 1.4.369): 29 KHR, 21 EXT and 47 from single vendors (Arm 12, NVIDIA 11, Qualcomm 8, Valve 4, Samsung 3, Huawei's OpenHarmony 3, AMD 3, and one each from Google, Intel and Imagination) **[doc]**.
- **The ones that change how Vulkan is written:** descriptor heaps, unified image layouts, present timing, device-address commands, untyped pointers, internally synchronized queues, shader abort with device-fault reports, and maintenance7–12 **[doc]**.
- **The ones that matter most on a phone:** Qualcomm's tile shading, tile memory heap, queue clock hints and in-render-pass timers; multisampled rendering to the swapchain; custom resolves; ASTC 3D; image tiling control **[doc]**.
- **Machine learning took a big share:** bfloat16, two FP8 formats, OCP microscaling types, cooperative-matrix maintenance, cooperative vectors, long vectors, 64-bit buffer indexing, Arm tensors and data graphs, Qualcomm data-graph models **[doc]**.
- **Ray tracing moved to cross-vendor shader execution reordering, KHR opacity micromaps, and cluster or multi-level acceleration structures** for huge, animated scenes **[doc]**.
- A dated list of every new extension is at the end ([section 10](#10-the-full-timeline)).

Each entry below says what problem the extension solves, in plain words, and where it is known to ship. "Where it ships" is only what release notes say; absence means "not found", not "not supported".

## 1. Binding resources and addressing memory

| Extension | Date | What it does | Where it ships |
|---|---|---|---|
| `VK_EXT_descriptor_heap` | Jan 2026 | Replaces the whole descriptor-set system with two heaps (samplers, everything else) that are plain GPU memory; old shaders keep working through a mapping. Deep dive: [file 03](03-descriptor-heaps.md) | NVIDIA R595+; RADV (Mesa 26.1 opt-in, 26.2 default); ANV (26.2 default, commit `247afa047e`); used by DXVK 3.0+ and vkd3d-proton 3.1 **[doc]**. Not in any Qualcomm driver seen on the Adreno 830, and not listed for Turnip in any Mesa release up to 26.3 **[doc]** |
| `VK_KHR_device_address_commands` | Mar 2026 | New versions of old buffer commands (copies, binds, draws) that take a GPU address instead of a `VkBuffer`, so apps stop carrying both | RADV (26.1), NVK (26.3) **[doc]** |
| `VK_KHR_shader_untyped_pointers` | Aug 2025 | Lets SPIR-V use "opaque" pointers like LLVM does, so compilers from C-like languages (HLSL in Clang, Slang) no longer have to invent types; descriptor heaps use it | Required by Roadmap 2026; Honeykrisp (26.3) **[doc]** |
| `VK_KHR_robustness2` | May 2025 | KHR version of `VK_EXT_robustness2`: defined results for out-of-bounds access and null descriptors | Required by Roadmap 2026 **[doc]** |
| `VK_EXT_shader_64bit_indexing` | Oct 2025 | Storage buffers larger than 4 GB, opted into per pipeline (for big ML models) | **[doc]** |
| `VK_EXT_shader_uniform_buffer_unsized_array` | Oct 2025 | An unsized array at the end of a uniform buffer | Turnip (26.1), panvk (26.2) **[doc]** |
| `VK_EXT_vertex_address_binding_unrestricted` | Nov 2026 | Vertex buffers bound by address may use negative offsets (an optimisation for split vertex data) | **[doc]** |
| `VK_NV_push_constant_bank` | Jan 2026 | Uses NVIDIA hardware's several push-data banks | NVIDIA **[doc]** |
| `VK_VALVE_buffer_device_address_allocation_alignment` | Sep 2026 | A Valve extension about the alignment of allocations used through device addresses | **[doc]** |

## 2. Synchronization, queues and memory

| Extension | Date | What it does | Where it ships |
|---|---|---|---|
| `VK_KHR_unified_image_layouts` | Jun 2025 | The driver promises that `VK_IMAGE_LAYOUT_GENERAL` is efficient for nearly all uses; apps can skip most layout transitions except initialisation and presenting | "Nearly all GPU vendors" on current hardware **[vendor]**; v3dv (26.3) **[doc]**; used by DXVK 3.0 and vkd3d-proton 3.0 **[doc]** |
| `VK_KHR_internally_synchronized_queues` | Jan 2026 | A queue can be created so the driver serialises access itself, instead of every library sharing one mutex | RADV (26.1), NVK and panvk (26.3) **[doc]** |
| `VK_EXT_zero_initialize_device_memory` | May 2025 | Ask for memory that is zeroed on allocation (D3D12 and WebGPU behave this way) | panvk (26.1); used by vkd3d-proton 3.0 **[doc]** |
| `VK_KHR_copy_memory_indirect` | Sep 2025 | Copies whose sizes and addresses the GPU reads from memory, so the CPU does not wait for them | Required by Roadmap 2026; NVK and RADV (26.1), panvk (26.3) **[doc]** |
| `VK_EXT_memory_decompression` | Oct 2025 | GPU decompression of GDeflate data (the DirectStorage format), cross-vendor | vkd3d-proton has a shader fallback when it is missing **[doc]** |
| `VK_EXT_image_tiling_control` | Jul 2026 | Choose among several "optimal" tilings per image: smaller memory or faster access | **[doc]** |
| `VK_KHR_extended_flags` | Jun 2026 | New 64-bit flag types (format features, image create flags) because the 32-bit ones are full | RADV and the Mesa runtime (26.2) **[doc]** |
| `VK_EXT_shader_split_barrier` | May 2026 | Splits a workgroup barrier into "arrive" and "wait", so fast subgroups keep working | RADV on RDNA4 (26.2) **[doc]** |
| `VK_NV_compute_occupancy_priority` | Dec 2025 | Occupancy hints for compute work | NVIDIA **[doc]** |
| `VK_ARM_scheduling_controls` | Apr 2026 | Arm controls over how work is scheduled across shader cores | panvk (26.1, 26.3) **[doc]** |
| `VK_SEC_throttle_hint` | May 2026 | A Samsung extension; no proposal document is published | **[doc]** |

## 3. Shaders, pipelines and debugging

| Extension | Date | What it does | Where it ships |
|---|---|---|---|
| `VK_KHR_shader_abort`, `VK_KHR_device_fault`, `VK_KHR_shader_constant_data` | Mar 2026 | GPU assertions: a shader can stop itself with a message; the device-fault report returns the message; constant data makes the strings compact. Device-fault reports also separate recoverable faults from a lost device | RADV (26.2); panvk has constant data (26.3) **[doc]** |
| `VK_KHR_shader_fma` | Oct 2025 | Guaranteed fused multiply-add (one rounding step) when a shader asks for it | RADV, NVK, panvk (26.2); pvr, Honeykrisp (26.3) **[doc]** |
| `VK_EXT_shader_long_vector` | Dec 2025 | Vectors longer than four components, usable almost anywhere (matches HLSL Shader Model 6.9 long vectors) | **[doc]** |
| `VK_EXT_shader_subgroup_partitioned` | Jan 2026 | Cross-vendor partitioned subgroup operations (group lanes by a key) | **[doc]** |
| `VK_VALVE_shader_mixed_float_dot_product` | Feb 2026 | Mixed-precision dot products | RADV (26.1) **[doc]** |
| `VK_KHR_pipeline_library_group_handles` | Sep 2026 | KHR version of shader-group handles for ray-tracing pipeline libraries | **[doc]** |
| `VK_EXT_primitive_restart_index` | Apr 2026 | Any value can be the primitive-restart index, as in OpenGL (helps Zink and other layers) | RADV (26.1), NVK and Honeykrisp (26.3) **[doc]** |
| `VK_EXT_custom_resolve` | Nov 2025 | Resolve MSAA with a shader inside the render pass, so a tiler never writes the multisampled image to memory | **[doc]** |
| `VK_KHR_depth_clamp_zero_one` | Jan 2025 | KHR version of depth clamping to [0,1] | Required by Roadmap 2026; Turnip (26.1) **[doc]** |
| `VK_KHR_maintenance7` … `VK_KHR_maintenance12` | Jun 2024 – Oct 2026 | Bundles of small fixes; see below | 7–9 required by Roadmap 2026 **[doc]** |

**What the maintenance extensions contain** (from their proposals) **[doc]**:

- **maintenance7:** robust access for fragment-shading-rate attachments; separate depth/stencil attachment access; totals for dynamic buffers across sets; properties of the device under a layered driver.
- **maintenance8:** a non-constant `Offset` operand in texture sampling; copies between depth/stencil and matching colour formats; explicit synchronization for merging pipeline caches; meaningful stages for queue-family ownership transfers.
- **maintenance9:** the value read from an unbound vertex attribute is defined (0,0,0,0 or 0,0,0,1); `vkCmdSetEvent2` without dependencies; 2D views of 3D images.
- **maintenance10:** depth/stencil copies on compute and transfer queues; `vkCmdEndRendering2KHR`; input-attachment information for dynamic rendering; resolve modes in `vkCmdResolveImage2`; control of the sRGB transfer function during resolves.
- **maintenance11:** D3D compatibility when a shader's "arrayed" flag disagrees with the descriptor; depth-clip clarifications; shader objects can mimic independent descriptor sets; relaxed rules for transfer-only queues.
- **maintenance12:** single-aspect depth/stencil blits and resolves; non-uniform indexing of push constants; a new input-attachment index limit; optional queue priorities.

Driver coverage seen: maintenance9 in Turnip (26.2); maintenance10 in Honeykrisp and panvk (26.3); maintenance11 in RADV (26.2), NVK and panvk (26.3) **[doc]**. DXVK 3.x uses maintenance8–11 for small optimisations when present **[doc]**.

## 4. Presentation and frame pacing

| Extension | Date | What it does | Where it ships |
|---|---|---|---|
| `VK_EXT_present_timing` | Nov 2025 | Ask for a frame to be shown at a target time; read back when past frames reached each stage of the display path | NVIDIA developer drivers; Mesa 26.1 (RADV, NVK, Turnip, ANV, Honeykrisp, panvk on Wayland and direct display), X11 in 26.2; Android 17; listed by the One UI 9 Qualcomm driver build for the Adreno 830 (512.800.64, the build Fold 7 and S25 reports show) **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* the entry comes from Android 17's own Vulkan loader, for any driver, not from that build. 512.800.64 is what other Fold 7s show on One UI 8.5 and 9; the owner's phone runs 512.800.39 on One UI 8.0 (Android 16) ([STATE.md](../STATE.md)) |
| `VK_KHR_present_id2`, `VK_KHR_present_wait2` | Jun 2025 | Present IDs and "wait until shown", now reported per surface instead of per device (some platforms cannot know at device level) | Required by Roadmap 2026; in the One UI 9 Adreno 830 driver build **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* added by Android 17's own loader, for any driver, not by the driver build |
| `VK_KHR_present_mode_fifo_latest_ready` | Jul 2025 | A vsync'd mode that shows the newest finished frame at each refresh and drops older ones (mailbox-like where the platform can't do mailbox) | Required by Roadmap 2026 **[doc]** |
| `VK_KHR_surface_maintenance1`, `VK_KHR_swapchain_maintenance1` | Jul 2025 | KHR versions of the surface and swapchain fixes (present fences, changing present mode without a new swapchain, releasing images, scaling) | Both required by Roadmap 2026; the One UI 9 Adreno 830 driver lists both the EXT and KHR swapchain versions (the surface one is an instance extension, not in a device list) **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* the KHR swapchain version is one of six entries Android 17's loader adds for any driver; the Android 16 lists have only the EXT version **[8E]** |
| `VK_EXT_multisampled_render_to_swapchain` | Jun 2026 | MSAA rendered straight into a single-sample swapchain image, resolved on chip: a tiler win | **[doc]** |
| `VK_GOOGLE_hdr_SMPTE_ST_2094_50_metadata` | Oct 2026 | Dynamic HDR metadata of the SMPTE ST 2094-50 kind | **[doc]** |
| `VK_NV_present_metering` | Feb 2025 | NVIDIA frame metering (used with frame generation) | NVIDIA **[doc]** |

The full story, including `VK_GOOGLE_display_timing`, Swappy and DXVK's use of present timing, is in [file 04](04-presentation-and-frame-pacing.md).

## 5. Mobile and tile-based GPUs

These target tilers: GPUs, like the Adreno 830, that render the screen in small tiles in on-chip memory (GMEM).

| Extension | Date | What it does |
|---|---|---|
| `VK_QCOM_tile_shading` | Apr 2025 | Compute (and per-tile fragment work) inside a render pass, tile by tile, reading the tile's attachments directly: tiled lighting, SSAO, denoising without leaving GMEM. Brings Vulkan level with other APIs' tile shaders **[doc]** |
| `VK_QCOM_tile_memory_heap` | Apr 2025 | Bind images and buffers to tile memory *across* render passes (deferred shading's G-buffer can stay on chip) instead of being written out and read back **[doc]**. Qualcomm lists "Tile Memory Heap" for the Snapdragon 8 Elite Gen 5 **[vendor]** |
| `VK_QCOM_queue_perf_hint` | Apr 2026 | Per-queue hints in a normalised range that the platform's clock governor can use, instead of absolute clocks **[doc]**. Seen only on Adreno 840 drivers so far (repository evidence) **[report]** |
| `VK_QCOM_elapsed_timer_query` | May 2026 | A timer the driver accumulates over all tiles: timestamps inside a render pass on a tiler measure one tile or nearly nothing **[doc]** |
| `VK_QCOM_shader_multiple_wait_queues` | May 2026 | A loop hint that deepens memory prefetching, to hide memory latency (cooperative matrix loops especially) **[doc]** |
| `VK_QCOM_image_processing3`, `VK_QCOM_cooperative_matrix_conversion`, `VK_QCOM_data_graph_model` | 2025–2026 | More Qualcomm image-processing ops; matrix-type conversions; running ONNX/QNN-style models as data-graph pipelines on the NPU or GPU **[doc]** |
| `VK_ARM_performance_counters_by_region`, `VK_ARM_shader_instrumentation` | Oct 2025, Mar 2026 | Per-region counters; per-shader cost measured in real runs (complements the Mali Offline Compiler) **[doc]** |
| `VK_ARM_format_pack` | May 2025 | More packed formats **[doc]** |
| `VK_IMG_filter_linear_2d` | Jun 2026 | Imagination 2D linear filtering **[doc]**; pvr driver (26.3) |
| `VK_EXT_fragment_density_map_offset`, `VK_VALVE_fragment_density_map_layered` | Mar and Jun 2025 | Moving and layered fragment-density maps: foveated rendering for VR (Valve uses them in Turnip for the Steam Frame) **[doc]** |
| `VK_EXT_texture_compression_astc_3d` | Dec 2025 | ASTC's 3D block formats, previously only in OpenGL ES **[doc]** |
| `VK_SEC_pipeline_cache_incremental_mode` | Jul 2025 | A Samsung pipeline-cache mode for incremental saving **[doc]** |

How to use these well on an Adreno is in [file 08](08-android-and-adreno.md) and [file 09](09-performance-playbook.md).

## 6. Ray tracing and very large geometry

| Extension | Date | What it does |
|---|---|---|
| `VK_EXT_ray_tracing_invocation_reorder` | Nov 2025 | Cross-vendor shader execution reordering: hit objects let the GPU regroup rays by what they hit (DXR 1.2's SER) **[doc]** |
| `VK_KHR_opacity_micromap` | May 2026 | KHR version of opacity micromaps (sub-triangle alpha masks traversed in hardware; DXR 1.2's OMM) **[doc]** |
| `VK_NV_cluster_acceleration_structure`, `VK_NV_partitioned_acceleration_structure` | Jan 2025 | NVIDIA's "mega geometry": build bottom levels from pre-built clusters of triangles; update only changed parts of the top level **[doc]** |
| `VK_NV_ray_tracing_linear_swept_spheres` | Jan 2025 | Hair and curve primitives **[doc]** |
| `VK_AMDX_dense_geometry_format` | Aug 2025 | AMD's compressed geometry format for ray tracing (smaller structures, faster builds) **[doc]** |
| `VK_AMDX_multi_level_acceleration_structure` | Nov 2026 | More than two levels of instancing, so huge worlds rebuild and store less **[doc]** |
| `VK_ARM_pipeline_opacity_micromap` | Jan 2025 | Arm's per-pipeline opacity-micromap control **[doc]** |

Context and the DirectX side (DXR 1.2 and 2.0) are in [file 10](10-ray-tracing-mesh-ml-video.md).

## 7. Machine learning and new number types

| Extension | Date | What it does |
|---|---|---|
| `VK_KHR_shader_bfloat16` | Mar 2025 | bfloat16 (FP32's range, less precision) in shaders and cooperative matrices **[doc]** |
| `VK_EXT_shader_float8` | Jun 2025 | Two 8-bit floats, E4M3 and E5M2; vkd3d-proton uses it (with cooperative matrices) for AMD's FSR 4 on RDNA4 **[doc]** |
| `VK_EXT_shader_ocp_microscaling_types` | Jul 2026 | The OCP "MX" block-scaled formats: type definitions and conversions only, for now **[doc]** |
| `VK_EXT_cooperative_matrix_maintenance1` | Aug 2026 | Cross-vendor additions to cooperative matrices: matrix-use conversions, reductions, per-subgroup-size capabilities **[doc]**; RADV and lavapipe (26.3) |
| `VK_NV_cooperative_vector` | Jan 2025 | Per-invocation matrix-vector products on matrix hardware, for small neural networks inside shaders (neural shading) **[doc]** |
| `VK_NV_cooperative_matrix_decode_vector`, `VK_ARM_cooperative_matrix_layouts` | May and Oct 2026 | Vendor additions to cooperative matrices **[doc]** |
| `VK_ARM_tensors`, `VK_ARM_tensor_controls` | Jun 2025, Jun 2026 | Tensors (4D/5D arrays) as first-class resources **[doc]** |
| `VK_ARM_data_graph` (+ `_instruction_set_tosa`, `_optical_flow`, `_neural_accelerator_statistics`) | Jun 2025 – May 2026 | Whole-model "data graph" pipelines, for example TOSA networks, on GPU or neural accelerators **[doc]** |

## 8. Video

| Extension | Date | What it does |
|---|---|---|
| `VK_KHR_video_decode_vp9` | Jun 2025 | VP9 decode **[doc]** |
| `VK_KHR_video_encode_intra_refresh` | Jul 2025 | Intra-refresh encoding (no big keyframes, for streaming) **[doc]** |
| `VK_KHR_video_maintenance2` | Jan 2025 | Video fixes **[doc]** |
| `VK_KHR_video_encode_feedback2` | Jun 2026 | More encode feedback **[doc]**; RADV (26.3) |
| `VK_VALVE_video_encode_rgb_conversion` | Sep 2025 | Encode straight from RGB images **[doc]** |

With AV1 encode and quantization maps (November 2024), Vulkan Video covers decode and encode of H.264, H.265 and AV1, plus VP9 decode **[doc]**.

## 9. Platforms and tools

| Extension | Date | What it does |
|---|---|---|
| `VK_OHOS_surface`, `VK_OHOS_native_buffer`, `VK_OHOS_external_memory` | Jun–Oct 2025 | Huawei's OpenHarmony support **[doc]** |
| `VK_EXT_external_memory_metal` | Jan 2025 | Share memory with Metal (layered drivers on Apple) **[doc]** |
| `VK_SEC_ubm_surface` | Feb 2026 | A Samsung surface type **[doc]** |
| `VK_NV_external_compute_queue` | Apr 2025 | Compute queues shared with external APIs **[doc]** |
| `VK_AMD_gpa_interface` | May 2026 | AMD's GPU Performance API interface, used by tools; shipped in drivers before it was written up **[doc]** |
| `VK_INTEL_device_info`, `VK_NV_internal_handle`, `VK_NV_private_data_base_handle` | 2026 | Vendor device-information and handle utilities **[doc]** |

## 10. The full timeline

Every extension the change log lists as new, by spec update **[doc]**:

| Spec update | Date | New extensions |
|---|---|---|
| 1.4.305 | 17 Jan 2025 | ARM_pipeline_opacity_micromap, KHR_depth_clamp_zero_one, KHR_maintenance8 |
| 1.4.306 | 24 Jan 2025 | EXT_external_memory_metal, KHR_video_maintenance2 |
| 1.4.307 | 30 Jan 2025 | NV_cooperative_vector, NV_cluster_acceleration_structure, NV_partitioned_acceleration_structure, NV_ray_tracing_linear_swept_spheres |
| 1.4.308 | 7 Feb 2025 | NV_present_metering |
| 1.4.311 | 21 Mar 2025 | EXT_fragment_density_map_offset, KHR_shader_bfloat16 |
| 1.4.312 | 4 Apr 2025 | NV_external_compute_queue, QCOM_tile_shading |
| 1.4.313 | 18 Apr 2025 | QCOM_tile_memory_heap |
| 1.4.314 | 2 May 2025 | KHR_robustness2 |
| 1.4.315 | 9 May 2025 | EXT_zero_initialize_device_memory |
| 1.4.316 | 30 May 2025 | ARM_format_pack |
| 1.4.317 | 6 Jun 2025 | KHR_maintenance9, KHR_present_id2, KHR_present_wait2, KHR_unified_image_layouts, KHR_video_decode_vp9, ARM_tensors, EXT_shader_float8 |
| 1.4.318 | 13 Jun 2025 | OHOS_surface, VALVE_fragment_density_map_layered |
| 1.4.319 | 20 Jun 2025 | ARM_data_graph |
| 1.4.321 | 4 Jul 2025 | KHR_present_mode_fifo_latest_ready, KHR_surface_maintenance1, KHR_swapchain_maintenance1, KHR_video_encode_intra_refresh, SEC_pipeline_cache_incremental_mode |
| 1.4.324 | 1 Aug 2025 | AMDX_dense_geometry_format |
| 1.4.325 | 8 Aug 2025 | KHR_shader_untyped_pointers |
| 1.4.327 | 19 Sep 2025 | VALVE_video_encode_rgb_conversion |
| 1.4.328 | 25 Sep 2025 | KHR_copy_memory_indirect |
| 1.4.329 | 10 Oct 2025 | KHR_shader_fma |
| 1.4.330 | 24 Oct 2025 | KHR_maintenance10, EXT_memory_decompression, EXT_shader_64bit_indexing, EXT_shader_uniform_buffer_unsized_array, OHOS_native_buffer |
| 1.4.331 | 31 Oct 2025 | ARM_performance_counters_by_region, OHOS_external_memory |
| 1.4.332 | 7 Nov 2025 | QCOM_data_graph_model |
| 1.4.333 | 14 Nov 2025 | EXT_custom_resolve, EXT_ray_tracing_invocation_reorder |
| 1.4.335 | 28 Nov 2025 | EXT_present_timing |
| 1.4.336 | 12 Dec 2025 | NV_compute_occupancy_priority |
| 1.4.337 | 19 Dec 2025 | EXT_texture_compression_astc_3d, EXT_shader_long_vector |
| 1.4.340 | 23 Jan 2026 | KHR_internally_synchronized_queues, EXT_descriptor_heap, EXT_shader_subgroup_partitioned, NV_push_constant_bank |
| 1.4.342 | 30 Jan 2026 | QCOM_cooperative_matrix_conversion |
| 1.4.343 | 6 Feb 2026 | SEC_ubm_surface |
| 1.4.344 | 20 Feb 2026 | VALVE_shader_mixed_float_dot_product |
| 1.4.345 | 6 Mar 2026 | ARM_shader_instrumentation |
| 1.4.346 | 13 Mar 2026 | KHR_device_address_commands |
| 1.4.347 | 20 Mar 2026 | KHR_device_fault, KHR_shader_abort, KHR_shader_constant_data |
| 1.4.348 | 3 Apr 2026 | ARM_graph_instruction_set_tosa, ARM_scheduling_controls, EXT_primitive_restart_index, QCOM_queue_perf_hint |
| 1.4.349 | 10 Apr 2026 | ARM_data_graph_optical_flow |
| 1.4.350 | 1 May 2026 | KHR_maintenance11, ARM_data_graph_neural_accelerator_statistics, SEC_throttle_hint |
| 1.4.351 | 8 May 2026 | KHR_opacity_micromap, EXT_shader_split_barrier, AMD_gpa_interface, QCOM_elapsed_timer_query, QCOM_image_processing3, QCOM_shader_multiple_wait_queues |
| 1.4.352 | 15 May 2026 | NV_cooperative_matrix_decode_vector |
| 1.4.353 | 5 Jun 2026 | KHR_extended_flags, KHR_video_encode_feedback2, EXT_multisampled_render_to_swapchain |
| 1.4.354 | 12 Jun 2026 | IMG_filter_linear_2d |
| 1.4.355 | 26 Jun 2026 | ARM_tensor_controls |
| 1.4.356 | 3 Jul 2026 | EXT_shader_ocp_microscaling_types |
| 1.4.358 | 31 Jul 2026 | EXT_image_tiling_control |
| 1.4.359 | 7 Aug 2026 | EXT_cooperative_matrix_maintenance1 |
| 1.4.361 | 28 Aug 2026 | NV_private_data_base_handle |
| 1.4.362 | 4 Sep 2026 | KHR_pipeline_library_group_handles, VALVE_buffer_device_address_allocation_alignment |
| 1.4.363 | 18 Sep 2026 | INTEL_device_info |
| 1.4.365 | 2 Oct 2026 | ARM_cooperative_matrix_layouts |
| 1.4.366 | 23 Oct 2026 | GOOGLE_hdr_SMPTE_ST_2094_50_metadata |
| 1.4.367 | 30 Oct 2026 | KHR_maintenance12 |
| 1.4.368 | 6 Nov 2026 | EXT_vertex_address_binding_unrestricted, NV_internal_handle |
| 1.4.369 | 20 Nov 2026 | AMDX_multi_level_acceleration_structure |

Updates not listed added no extensions. `VK_KHR_maintenance7` dates from June 2024 and is in the table only through Roadmap 2026.

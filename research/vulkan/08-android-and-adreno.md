# Vulkan 08: Vulkan on Android and on the Adreno 830

> *Corrected 3 Dec 2026:* 5 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 from Android's developer documentation, a Google talk at Vulkanised 2025, Qualcomm's documentation and product briefs, FauxVkDB driver reports, Mesa release notes and the repository's own device evidence. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

- **Android supports Vulkan 1.4 from Android 16**, and Google plans to require it of new chips through the Android 17 profile **[doc]**. The Fold 7's chip is not new, and Qualcomm's drivers for it still report 1.3 **[report]**.
- **Android has its own profiles.** The Android Vulkan Profiles (AVP 2021, 2022 and 2025) describe what most phones *have*; the yearly Vulkan Profiles for Android (VPA15, VPA16, VPA17) describe what new chips *must* have **[doc]**.
- **OpenGL ES is moving onto Vulkan through ANGLE:** required for some apps on newer devices with Android 16, for most with Android 17 **[doc]**.
- **The Adreno 830 is a tiler with three "slices"** and 12 MB of on-chip graphics memory. Good Vulkan on it is mostly about keeping work inside a render pass and inside that memory **[doc]**.
- **What Qualcomm's One UI 9 driver lacks:** mesh shaders, ray-tracing pipelines (it has ray queries), fragment-shader interlock, descriptor heaps and sparse 3D images. What it has is broad: present timing, robustness2, maintenance5–6, transform feedback, fragment shading rate, descriptor buffers and twelve Qualcomm-specific extensions **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* present timing is added by Android 17's own Vulkan loader, for any driver, not by this driver build.
- **The next chips add exactly what this one lacks:** the Snapdragon 8 Elite Gen 5's Adreno 840 lists mesh shading and Tile Memory Heap with 18 MB of dedicated memory; the Gen 6 generation is a reworked GPU whose Extreme version adds dedicated matrix cores for AI **[vendor]**.

## 1. Android's Vulkan platform in 2026

**Versions.** Android's documentation still lists 1.0.3, 1.1 (Android 10) and 1.3 (Android 13) as the platform versions **[doc]**. Google's Vulkanised 2025 talk adds that Android 16 supports Vulkan 1.4: its loader can load 1.4 drivers and the 1.4 conformance tests are part of certification **[doc]**. The app should ask for the lowest of three numbers: what the Android version allows, what `vkEnumerateInstanceVersion` reports, and the device's `apiVersion` **[doc]**.

**Android uses its own Vulkan loader**, not LunarG's. Linking `libvulkan.so` adds a dispatch level and resolves only core functions, so Google recommends a meta-loader such as volk for engines **[doc]**.

**Profiles** **[doc]**:

| Profile | Kind | Contents and reach |
|---|---|---|
| AVP 2021 (was "Android Baseline Profile 2021") | What most devices have | ASTC and ETC textures, swapchain colour spaces, sample-rate shading; 95.5% of active Vulkan devices (October 2025) |
| AVP 2022 | Same | Full Vulkan 1.1, 16-bit shader integers, Android hardware-buffer interop, driver properties, render pass 2; 86.5% |
| **AVP 2025** | Same | External memory fds, the Vulkan memory model, float controls, host query reset, more packed formats; **80.1%** |
| VPA15_minimums | What new chips must have | The first forward-looking profile, for Android 15; Google says a new one comes every year |
| VPA16 | Same | Requires VPA15 and ABP 2022 plus more extensions, features, formats and limits; required for new or renewing chipsets on Android 16 |
| VPA17 | Same | Will include Vulkan 1.4, so new chips must support 1.4 |

Google also said Vulkan 1.4 is "largely a subset" of VPA16, because Android helped define 1.4 **[doc]**. There will be no new backward-looking Android Baseline Profile **[doc]**.

**OpenGL ES through ANGLE.** ANGLE, Google's conformant OpenGL ES 3.2 on Vulkan, is already the GL driver on some phones. Android 16 requires newer devices to use it for some apps and Android 17 for most, so the ecosystem converges on one GPU driver interface, Vulkan **[doc]**. From Android 17 an app can ask to prefer ANGLE in its manifest **[doc]**.

**Frame pacing.** Swappy (the Android Frame Pacing library), `VK_GOOGLE_display_timing`, and from Android 17 `VK_EXT_present_timing` ([file 04](04-presentation-and-frame-pacing.md)) **[doc]**.

**Testing.** Developers can submit "CTS-D" tests so that a driver bug their app hits is caught on future devices **[doc]**.

**Custom drivers.** Emulators and GameNative load Turnip or other Qualcomm builds through `libadrenotools`. A linker change in upcoming Android 17 builds broke that method on some devices; the state of the fix is tracked in the repository ([driver notes](../fps/notes/ocarina-adreno830-driver-mesh.md)) **[doc]**.

## 2. The Adreno 830 as a Vulkan target

**Hardware.** The Snapdragon 8 Elite's GPU is split into three slices, each with its own clock (1.1 GHz on the standard chip, 1.2 GHz on the "for Galaxy" version), and the command processor decides how many slices a workload needs **[vendor]**. All slices share 12 MB of on-chip graphics memory **[doc]**. The owner's phone tops out at 1,200 MHz **[F7]**. Qualcomm claimed 40% more speed and 35% faster ray tracing than the Adreno 750 **[vendor]**.

**How it renders** (Qualcomm's Adreno documentation) **[doc]**:

- **Binning and GMEM.** The screen is split into bins (tiles); each is rendered in fast on-chip memory (GMEM) and written out once. Loading an attachment into GMEM at the start of a pass (a "GMEM load") and storing it at the end (a "GMEM store") are the costs to avoid.
- **FlexRender.** In the middle of a frame the driver keeps choosing between binned rendering and direct rendering to memory, depending on the workload.
- **LRZ.** During binning the GPU builds a low-resolution depth buffer that rejects hidden geometry tile-wide before full-resolution rasterization, then early-Z and fast-Z do the fine work.
- **Concurrent binning** is a further binning feature that Qualcomm's documentation describes for newer Adreno GPUs **[doc]**; some A8xx Turnip builds switch it off (repository notes) **[doc]**.

**What the driver exposes.** From FauxVkDB's copy of the One UI 9 driver (512.800.64, Vulkan 1.3.284, 171 extensions) **[doc]**: *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 7):* that list is from other Fold 7 and S25 phones on One UI 9 (Android 17), not from the owner's phone, which runs 512.800.39 on Android 16. The phone's own list is unread (most likely 164 extensions **[inferred]**); its log of 1 Dec shows display timing, but no sparse aliasing, graphics pipeline library or mesh shaders **[F7]**.

| Area | Present | Missing |
|---|---|---|
| Vulkan 1.4-era features | maintenance1–6, `map_memory2`, `push_descriptor`, `dynamic_rendering` and its local read, `load_store_op_none`, `index_type_uint8`, `line_rasterization`, `vertex_attribute_divisor`, `shader_subgroup_rotate`, `shader_float_controls2`, `shader_expect_assume`, `global_priority`, `pipeline_protected_access` | Core 1.4 itself. `EXT_host_image_copy` and `EXT_pipeline_robustness`, both promoted into 1.4, are not in the list **[doc]**, which fits a driver that still reports 1.3 **[inferred]** |
| Binding | descriptor indexing, `descriptor_buffer`, `mutable_descriptor_type`, `inline_uniform_block`, buffer device addresses | `descriptor_heap` |
| Robustness | `EXT_robustness2`, image robustness | — |
| Presentation | `EXT_present_timing`, `KHR_present_id2`, `KHR_present_wait2`, `KHR_present_id`, `GOOGLE_display_timing`, `EXT_present_mode_fifo_latest_ready`, EXT and KHR `swapchain_maintenance1`, `incremental_present`, HDR metadata, image compression control for swapchains. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* six of these (present timing, present ID, present ID 2, present wait 2, FIFO latest ready and the KHR swapchain maintenance1) come from Android 17's own Vulkan loader, for any driver, not from the driver | `KHR_present_wait` (FauxVkDB's present-wait test reads unsupported) |
| Geometry and shading | transform feedback, geometry and tessellation shaders, fragment shading rate, fragment density maps, multiview, conservative rasterization, `shader_clock` | mesh shaders, fragment-shader interlock |
| Ray tracing | `acceleration_structure`, `ray_query`, `ray_tracing_position_fetch`, `ray_tracing_maintenance1` | ray-tracing pipelines |
| Compute and ML | 8- and 16-bit types, FP16, integer dot product, subgroup size control, quad control, maximal reconvergence, workgroup explicit layout, `NV_optical_flow` | cooperative matrices |
| Qualcomm | `filter_cubic_weights`, `fragment_density_map_offset`, `image_processing`, `image_processing2`, `multiview_per_view_render_areas`, `multiview_per_view_viewports`, `render_pass_shader_resolve`, `render_pass_store_ops`, `render_pass_transform`, `rotated_copy_commands`, `tile_properties`, `ycbcr_degamma` | `tile_shading`, `tile_memory_heap`, `queue_perf_hint`, `elapsed_timer_query` |
| Sparse | sparse binding queue | `sparseResidencyImage3D` |

FauxVkDB found one confirmed fault in this driver (a copy with a wide row length) **[doc]**.

**Memory** **[doc]**: two heaps, 10.85 GiB device-local and 4.00 GiB device-local protected; nine memory types including host-visible cached and coherent combinations and a **lazily allocated** type (for transient attachments that live only in GMEM). On the owner's phone, through GameNative, DXGI reported 11,327 MB of video memory and a local budget of 4,805 MB **[F7]**.

**Queues** **[doc]**: one family with three queues (graphics, compute, transfer, sparse binding, protected and an optical-flow bit), one compute-only family with one queue, and one sparse-binding family. A separate compute queue exists, so async compute is possible; whether it overlaps usefully with graphics on this GPU was not measured **[lead]**.

**Waves.** 64 or 128 lanes (the probe on the owner's phone reports "lanes 64-128" **[F7]**); Mesa 26.0 notes that gen8 cannot double its thread size and runs a single wave size **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 2, 3.1 and 4.1):* the probe ran on Turnip Gen8 V30, whose source turns 128-wide waves on for the A8xx on purpose; upstream Mesa uses 64, and the phone's own Qualcomm driver reports subgroup size 64 (its 1 Dec log **[F7]**).

## 3. Qualcomm's extensions, explained

Present in the Adreno 830 driver **[doc]**:

- **`render_pass_transform`**: render straight into a rotated surface, so the compositor does not have to rotate the image. On Android this is how apps honour `preTransform` cheaply. Relevant on a foldable, where the inner and cover screens differ and the orientation changes **[inferred]**.
- **`rotated_copy_commands`**: copies and blits with rotation, the companion of the above (Turnip gained it in Mesa 26.3).
- **`render_pass_store_ops`, `render_pass_shader_resolve`**: control over what a pass stores, and shader-based resolves inside a pass; both save GMEM stores.
- **`tile_properties`**: query the tile (bin) size the driver will use, so effects can align to tiles.
- **`image_processing`, `image_processing2`, `filter_cubic_weights`, `ycbcr_degamma`**: hardware texture-processing ops (weighted filters, block matching, box filters), cubic filter weights, and YCbCr de-gamma for camera and video content.
- **`multiview_per_view_render_areas` / `_viewports`, `fragment_density_map_offset`**: VR and foveation helpers.

Newer ones, not in the 830 driver **[doc]**:

- **`tile_shading`** (April 2025): compute inside a render pass, per tile. **`tile_memory_heap`** (April 2025): keep resources in tile memory across passes; Qualcomm lists Tile Memory Heap for the 8 Elite Gen 5 **[vendor]**, and a Qualcomm talk at Vulkanised 2026 ("Power Friendly Vulkan") paired it with Adreno High Performance Memory and published a `tile_memory` sample **[doc]**.
- **`queue_perf_hint`** (April 2026): per-queue clock hints; seen only on Adreno 840 drivers **[report]**. It is the extension Banana Native's GPU clock floor uses where available ([W12 evidence](../12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md)).
- **`elapsed_timer_query`**, **`shader_multiple_wait_queues`**, **`cooperative_matrix_conversion`**, **`image_processing3`**, **`data_graph_model`** (2025–2026).

## 4. Turnip on the Adreno 830

Summarised from [file 06](06-drivers-2026.md) and the repository's driver notes **[doc]**:

- Upstream gen8 support started in Mesa 26.0 (February 2026), with A830 set-up in 26.1 and A8xx fixes since; Mesa 27.0 (about February 2027) will be the next release.
- Community builds from Mesa main add A8xx patches (and, in some, compute-emulated mesh shaders). They report Vulkan 1.4.
- Turnip is slower than Qualcomm's driver in Ocarina's heavy shaders on Adreno 830 handhelds (register pressure and spilling in ir3) **[8E]**, but it brings features Qualcomm's driver lacks for translation layers, and GameNative ships it by default **[doc]**.
- Valve's Steam Frame work (Adreno 750) and Collabora's Android CI make Turnip on Android steadily more robust **[doc]**.

## 5. What comes next on Snapdragon

| Chip | GPU | Vulkan-relevant changes |
|---|---|---|
| Snapdragon 8 Elite Gen 5 (announced 24–25 September 2025) | Adreno 840, three slices at 1.2 GHz | **Adreno High Performance Memory: 18 MB dedicated** for developers; **Tile Memory Heap and Mesh Shading** listed; full Unreal Engine 5 support; +23% graphics and −20% power claimed **[vendor]**. Drivers report Vulkan 1.4 **[report]**. The "V-Series" variant has two of three slices and 12 of the 18 MB **[report]** |
| Snapdragon 8 Elite Gen 6 and Extreme Gen 6 (announced 22–23 September 2026) | Adreno 845 (Gen 6) and a stronger Extreme version; still three slices and 18 MB | A "rearchitected" Adreno described with real-time hardware ray tracing (Gen 6); **dedicated Adreno Matrix Cores** for AI and AI upscaling (Extreme); up to +35% (Gen 6) and +44% (Extreme) graphics claimed; 2 nm; the Extreme may go into the Galaxy S27 Pro and Ultra **[vendor]** **[report]** |

In Vulkan terms **[inferred]**: the Adreno 840 should be the first Qualcomm phone GPU with `VK_EXT_mesh_shader` and `VK_QCOM_tile_memory_heap` in shipping drivers; the Extreme Gen 6's matrix cores are the obvious target for `VK_KHR_cooperative_matrix`, which Roadmap 2026 requires and which the Adreno 830 driver lacks. A 2026 llama.cpp build (b11158) lists a change that tunes its Vulkan back end's KHR cooperative-matrix support for Adreno GPUs **[doc]**, which suggests at least one Adreno driver now exposes the extension **[lead]**.

## 6. What it means for the Fold 7

1. **The phone's Vulkan is "1.3 plus most of 1.4".** For DXVK and vkd3d-proton that is enough ([file 07](07-translation-layers.md)); for DX12 features above 12_0 and for mesh shading it is not, on either driver **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 4.1):* 12_0 itself is measured only on Turnip Gen8 V30; on the phone's own Qualcomm driver DirectX 12 would most likely stop at 11_1, for want of sparse aliasing **[inferred]**.
2. **Mesh shaders stay emulated** on this GPU (in the runner or in community Turnip), which is why Ocarina's heavy scenes cost what they do ([repository notes](../fps/notes/ocarina-adreno830-driver-mesh.md)).
3. **Present timing and pre-rotation are the two platform features worth using** in any native code on this phone: the first for even 30 fps pacing (Android 17), the second to avoid the compositor rotating every frame **[inferred]**.
4. **Read the owner's own driver list once.** The repository has the One UI 9 list from other devices, not the Android 16 list from this phone. A `vulkaninfo`-style dump of extensions and features from the phone (driver 512.800.39) would settle several "unchecked" items in these files **[inferred]**; see [file 11](11-what-it-means-for-the-fold-7.md), item 1.

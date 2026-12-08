# Vulkan 01: where the API stands in December 2026

> Compiled on 2 December 2026. Part of the [Vulkan research folder](README.md). Labels: **[doc]** read in a specification, registry, release notes or official documentation · **[vendor]** a company's statement about its own product · **[report]** a user report without a stated method · **[other]** measured on hardware other than a Fold 7 · **[F7]** measured on the owner's Fold 7 · **[F7-other]** measured on another Fold 7, named in the text · **[inferred]** reasoning from sourced facts, with the working shown · **[lead]** unverified. Sources: [sources.md](sources.md).

## The short version

- **The newest specification is Vulkan 1.4.369, published 20 November 2026.** There is no Vulkan 1.5: the registry and the specification sources have no trace of one **[doc]**. Khronos publishes a spec update about every one to two weeks; 2026 has had 32 so far **[doc]**.
- **Khronos changed how it fixes Vulkan.** Instead of piling on small extensions, it now replaces whole subsystems with one new extension that ignores the old way. The first is `VK_EXT_descriptor_heap` (23 January 2026), which replaces descriptor sets, layouts, push descriptors and descriptor buffers in one go **[doc]**.
- **The Roadmap 2026 milestone** (23 January 2026) is the new "high-end baseline": Vulkan 1.4, variable rate shading, shader clocks, host image copies, compute derivatives, cooperative matrices, guaranteed swapchain and present-wait support, and much higher descriptor limits **[doc]**.
- **Three things were retired in 2026:** descriptor buffers (deprecated in favour of descriptor heaps), CPU-side ray-tracing acceleration-structure builds (deprecated in July), and the Apple "portability subset" (MoltenVK deprecated in November, the provisional extension removed from the headers in the mid-December SDK) **[doc]**.
- **Synchronization and presentation got their biggest clean-ups since 1.0:** unified image layouts (2025) make `VK_IMAGE_LAYOUT_GENERAL` fast almost everywhere, and `VK_EXT_present_timing` (November 2025) finally lets an app say *when* a frame should appear and learn when it did **[doc]**.
- **For the owner's phone none of the 2026 subsystem replacements exist yet.** Every stock Qualcomm driver seen on Adreno 830 phones reports Vulkan 1.3.284, a header version from May 2024 **[report]**, and none of them has descriptor heaps, nor does any Mesa release up to 26.3 list them for Turnip **[doc]**; detail and consequences are in [file 11](11-what-it-means-for-the-fold-7.md).

## 1. Versions and how to read them

| Core version | Released | What it was about |
|---|---|---|
| 1.1 | 7 March 2018 | Subgroups, multiview, protected memory, device groups |
| 1.2 | 15 January 2020 | Timeline semaphores, buffer device addresses, descriptor indexing, memory model |
| 1.3 | 25 January 2022 | Dynamic rendering, synchronization2, maintenance4, inline uniform blocks |
| 1.4 | 3 December 2024 | Push descriptors, dynamic-rendering local read, scalar layouts, maintenance5–6, 8 render targets at 8K, streaming transfers |

Dates are the spec updates that introduced each version (1.1.70, 1.2.131, 1.3.204, 1.4.303) in the Vulkan-Docs change log **[doc]**.

**How version numbers work.** A driver reports `apiVersion` as major.minor.patch. The major and minor numbers are the core version it implements; the patch number is the header revision it was built against **[doc]**. That is why odd numbers appear in the wild:

- The Fold 7's stock driver reports **1.3.284**: a Vulkan 1.3 driver built against the 5 May 2024 headers **[doc]** (version from FauxVkDB and the repository's own driver notes).
- Qualcomm's newer 891.14 driver, loaded as a custom driver on Adreno 830 phones, reports **1.3.351** **[report]**. There never was a "1.3.351" specification (1.3 ended at 1.3.302 in November 2024; 1.4.351 is from May 2026), so this is still a Vulkan 1.3 driver, built with 2026 headers **[inferred]**.
- Community Turnip builds report **1.4.368** or similar: Vulkan 1.4 plus the November 2026 headers **[doc]**.

**Cadence.** The change log lists 30–38 spec updates every year since 2016: 33 in 2025 and 32 in 2026 up to 20 November **[doc]**. Each update can add extensions; the full list for 2025–2026 is in [file 02](02-new-extensions-2025-2026.md).

**The headers changed licence** on 26 June 2026 (1.4.355): the generated headers are now dual Apache-2.0 or MIT **[doc]**.

## 2. What Vulkan 1.4 guarantees

Vulkan 1.4 made 16 extensions core **[doc]**:

`VK_EXT_pipeline_robustness`, `VK_KHR_push_descriptor`, `VK_KHR_global_priority`, `VK_KHR_dynamic_rendering_local_read`, `VK_EXT_host_image_copy`, `VK_KHR_map_memory2`, `VK_KHR_shader_subgroup_rotate`, `VK_EXT_pipeline_protected_access`, `VK_KHR_maintenance5`, `VK_KHR_vertex_attribute_divisor`, `VK_KHR_load_store_op_none`, `VK_KHR_shader_float_controls2`, `VK_KHR_index_type_uint8`, `VK_KHR_line_rasterization`, `VK_KHR_shader_expect_assume`, `VK_KHR_maintenance6`.

On top of that it **requires** things that used to be optional: push descriptors, dynamic-rendering local reads, scalar block layout, up to eight render targets at 8K, and a "streaming transfers" rule so an app can upload large amounts of data while rendering at full speed **[doc]**. Some of the promoted extensions keep an optional feature bit in 1.4 (host image copy is one; Roadmap 2026 makes it mandatory) **[doc]**.

A correction worth knowing: until 6 November 2026 the 1.4 appendix said the `maxPushDescriptors` limit had been raised to 32. It never was, and spec update 1.4.368 removed the claim **[doc]**.

At launch, AMD, Arm, Imagination, Intel, NVIDIA, Qualcomm and Samsung had 1.4-conformant development drivers, and Mesa had passed 1.4 conformance on AMD, Apple, Intel, NVIDIA and Qualcomm hardware **[vendor]**. Samsung said it would bring 1.4 to Galaxy devices **[vendor]**. On the Adreno 830, Qualcomm's shipping drivers still report 1.3 two years later (section 6).

## 3. Roadmap milestones: the "you can rely on this" lists

Core versions only add what every implementer can do, including small embedded GPUs. Roadmap milestones are a second, higher bar for mid-to-high-end devices of a given year **[doc]**.

| Milestone | Requires | Highlights |
|---|---|---|
| Roadmap 2022 | Vulkan 1.3 | `VK_KHR_global_priority`; descriptor indexing with update-after-bind; scalar block layout; sample-rate shading; cube arrays; independent blend; anisotropy; and other "desktop basics" **[doc]** |
| Roadmap 2024 | Roadmap 2022 | `dynamic_rendering_local_read`, `load_store_op_none`, `shader_quad_control`, `shader_maximal_reconvergence`, `shader_subgroup_uniform_control_flow`, `shader_subgroup_rotate`, `shader_float_controls2`, `shader_expect_assume`, `line_rasterization`, `vertex_attribute_divisor`, `index_type_uint8`, `map_memory2`, `maintenance5`, `push_descriptor`; 8- and 16-bit integers and 16-bit floats in shaders **[doc]** |
| **Roadmap 2026** | Roadmap 2024 **and** Vulkan 1.4 | See below **[doc]** |

**Roadmap 2026 in full** (from the specification source, `appendices/roadmap/Roadmap-2026.adoc`) **[doc]**:

- **Required extensions:** `VK_KHR_robustness2`, `VK_KHR_pipeline_binary`, `VK_KHR_fragment_shading_rate`, `VK_KHR_shader_clock`, `VK_KHR_workgroup_memory_explicit_layout`, `VK_KHR_compute_shader_derivatives`, `VK_KHR_maintenance7`, `VK_KHR_maintenance8`, `VK_KHR_maintenance9`, `VK_KHR_depth_clamp_zero_one`, `VK_KHR_copy_memory_indirect`, `VK_KHR_shader_untyped_pointers`, `VK_KHR_surface`, `VK_KHR_swapchain`, `VK_KHR_present_mode_fifo_latest_ready`, `VK_KHR_present_id2`, `VK_KHR_present_wait2`, `VK_KHR_surface_maintenance1`, `VK_KHR_swapchain_maintenance1`, `VK_KHR_cooperative_matrix`.
- **Required features:** `hostImageCopy`; robustness2's `robustBufferAccess2`, `robustImageAccess2` and `nullDescriptor`.
- **Raised limits (core minimum → 2026 minimum):**

| Limit | Core | 2026 |
|---|---|---|
| Uniform buffers per stage | 15 | 200 |
| Storage buffers per stage | 4 | 200 |
| Uniform / storage buffers per set | 96 | 1,800 |
| Input attachments per stage / per set | 4 | 8 |
| Vertex output components | 64 | 124 |
| Fragment input components | 64 | 112 |
| Colour attachments (fragment outputs) | 4 | 8 |
| Compute shared memory | 16 KiB | 32 KiB |
| Sub-pixel precision bits | 4 | 8 |
| Viewport and framebuffer size | 7,680 | 8,192 |

Two things stand out. First, the milestone is the first to **guarantee presentation**: a Roadmap 2026 device must have a swapchain, FIFO-latest-ready and the new present-id/present-wait pair **[doc]**. Second, it makes `VK_KHR_cooperative_matrix` (matrix-multiply hardware for ML) a baseline feature for high-end devices **[doc]**.

Khronos expected "most" adopters to have Roadmap 2026 devices by the end of 2026 **[vendor]**. The Vulkan SDK has carried the Roadmap 2026 profile since 1.4.341 (2 February 2026) **[doc]**. Which phones pass it is not yet known **[lead]**; Android also has its own, separate profiles ([file 08](08-android-and-adreno.md)).

## 4. Direction: replacing subsystems instead of patching them

On 5 February 2026 Tobias Hector (AMD, Vulkan Strategy Officer) laid out the new policy **[vendor]**:

- Ten years of extensions created an "extension explosion": too many ways to do the same thing, interacting in combinations nobody can test.
- The fix is **whole-subsystem replacements** with industry-wide backing and tooling, so apps can ignore what came before.
- `VK_EXT_descriptor_heap` is the first. It shares nothing with descriptor sets, layouts, push descriptors or descriptor buffers. It took about three years and contributions from nearly the whole working group. It ships as EXT, will not change, and a KHR version is planned; feedback within about nine months (that is, by roughly November 2026) had the best chance of shaping it.

The descriptor heap is covered in depth in [file 03](03-descriptor-heaps.md). Other 2025–2026 work follows the same "make it simpler" line **[doc]**:

| Area | Change |
|---|---|
| Synchronization | `VK_KHR_unified_image_layouts` (June 2025): `GENERAL` is efficient for nearly everything except initial and present transitions |
| Queues | `VK_KHR_internally_synchronized_queues` (January 2026): the driver can lock a queue itself, so libraries no longer have to agree on a mutex |
| Addresses | `VK_KHR_device_address_commands` (March 2026): address-taking versions of older buffer commands, so apps pass one kind of handle |
| Flags | `VK_KHR_extended_flags` (June 2026): new 64-bit flag types, because the 32-bit ones ran out |
| Debugging | `VK_KHR_device_fault`, `VK_KHR_shader_abort` and `VK_KHR_shader_constant_data` (March 2026): GPU-side assertions with a message the app can read back |
| Presentation | `VK_KHR_present_id2`, `VK_KHR_present_wait2`, `VK_KHR_present_mode_fifo_latest_ready` (2025) and `VK_EXT_present_timing` (November 2025) |

**"Vulkan Base".** The registry is being re-partitioned internally into "base", "compute" and "graphics" blocks. The proposal says this is not a public API and exists only to let Khronos prototype future APIs; current apps and drivers are unaffected **[doc]**. What those future APIs are is not stated **[lead]**.

## 5. Deprecations and removals

| What | Replaced by | When |
|---|---|---|
| `VK_EXT_descriptor_buffer` | `VK_EXT_descriptor_heap` | January 2026 (deprecated in the registry) **[doc]** |
| `VK_NV_per_stage_descriptor_set` | `VK_EXT_descriptor_heap` | January 2026 **[doc]** |
| Host-side acceleration-structure and micromap builds | Device-address GPU builds only, as in DXR | Spec 1.4.356, 3 July 2026; blog 8 July **[doc]** |
| `VK_KHR_portability_subset` (provisional) and the Portability Initiative | Conformant layered drivers (KosmicKrisp) | Announced 25 November 2026; removed from the spec and headers in the SDK planned for mid-December 2026 **[doc]** |
| MoltenVK as the recommended Apple path | KosmicKrisp on Apple silicon with macOS 26+ | 25 November 2026; MoltenVK stays for Intel Macs, older macOS and iOS, maintained by the community **[doc]** |
| `VK_NV_low_latency` | `VK_NV_low_latency2` | Registry **[doc]** |
| `VK_EXT_validation_features`, `VK_EXT_validation_flags` | `VK_EXT_layer_settings` | Registry **[doc]** |
| `VK_NV_displacement_micromap` | `VK_NV_cluster_acceleration_structure` | Registry **[doc]** |

The registry now lists **483** extensions supported for Vulkan (153 EXT, 151 KHR, 67 NV, 24 AMD, 21 QCOM, 16 ARM, the rest from smaller vendors), deprecated ones included **[doc]**.

## 6. Conformance, SDK and people

**Conformance.** Every conformant driver passes the Conformance Test Suite (close to three million tests in 2024) **[vendor]**. Notable 2025–2026 milestones:

- **KosmicKrisp** (LunarG's Vulkan-on-Metal driver, built on Mesa) passed the 1.3 CTS in October 2025 and the 1.4 CTS in September 2026 **[doc]**.
- **Turnip** is Vulkan 1.4 conformant on Adreno 700-series hardware and runs full 1.3 on the 600 series, per Collabora, which works on the driver (September 2026) **[doc]**. The Adreno 800 series is newer upstream work ([file 06](06-drivers-2026.md)).
- **Qualcomm's own drivers** for the Adreno 830 still report 1.3 (1.3.284 stock; 1.3.351 for the 891.14 build) **[report]**, although Qualcomm had a 1.4-conformant development driver in December 2024 **[vendor]**. Adreno 840 drivers report 1.4 **[report]**.

**Vulkan SDK (LunarG) in 2026** **[doc]**:

| SDK | Date | Highlights |
|---|---|---|
| 1.4.341.0 / .1 | 2 and 4 February | Roadmap 2026 profile; descriptor heap headers with CPU validation; KosmicKrisp beta |
| 1.4.350.0 | about May | glslang 16.3 with `GL_EXT_descriptor_heap` (seen in a developer's report) **[report]** |
| 1.4.357 | 2 August | KosmicKrisp up to about 2.35× faster; 13 new extensions; scoped GPU-assisted validation; a GPU Dump tool |
| 1.4.363.0 | 29 September | SPIR-V 1.6 revision 7; VMA 3.4.0; a new `vkprofiles` command-line tool; six new extensions |
| 1.4.363.1 | 2 November | A synchronization-validation fix |
| Next | mid-December | Removes `VK_KHR_portability_subset` |

SDKs older than two years are removed from the download site **[doc]**.

**People and meetings** **[doc]**:

- Ralph Potter chairs the Vulkan Working Group (since December 2024).
- Vulkanised 2026 ran in San Diego on 9–11 February, in a Qualcomm building, followed by the first Khronos Shading Languages Symposium on 12–13 February.
- At SIGGRAPH 2026 (July, Los Angeles) Khronos held a Developer Day; Slang had three courses.
- Vulkanised 2027 is in Kortrijk, Belgium, on 8–10 February 2027, opening with a roadmap session, followed by the Real-Time Shading Symposium on 11–12 February.

**What developers say.** LunarG's 2026 ecosystem survey had 360 responses: Slang is now the preferred shading language of 42% (about 27% a year earlier), and GPU-assisted validation is still too slow for everyday heavy use **[doc]**. In Khronos's 2026 shading survey (400+ developers), shader debugging and profiling was the top pain point, named by 53% **[doc]**.

## 7. What to watch in 2027

These are expectations from the sources, not announcements **[inferred]**:

1. **A KHR descriptor heap.** Khronos says it is coming and targets a future roadmap milestone; the feedback window it named ended around November 2026.
2. **A cross-vendor cooperative vector.** `SPV_EXT_cooperative_vector` exists in the SPIR-V registry (first revision 27 July 2026, updated 2 October 2026), but no matching Vulkan extension is in the registry yet **[doc]**. A `VK_EXT_cooperative_vector` is the obvious next step **[lead]**.
3. **More of 2025–2026 in core.** Unified image layouts are "on the roadmap" for core **[vendor]**; a future core version would most likely collect descriptor heaps, unified layouts, maintenance7–12 and the new present extensions **[inferred]**. No date or version number has been announced.
4. **Mesa 27.0** around February 2027 on the quarterly rhythm, the first release with this year's Adreno 8xx work after 26.3 **[inferred]**.
5. **Phones that pass Roadmap 2026.** Snapdragon 8 Elite Gen 5 and Gen 6 class GPUs are the candidates; nothing has been published **[lead]**.

# Link 11, page 5: The GPU and Qualcomm's own driver, continued

Page 5 of [link 11](11-gpu-and-qualcomm-driver.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 11's numbering (`python3 kit/f7.py chain next 11` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D11.269 | DXVK master (`736e80b`, `DxvkImage::canUseUnifiedLayout()` in `dxvk_image.cpp`): without `VK_KHR_unified_image_layouts` an image takes the `GENERAL`-layout path only on RADV with a minimum subgroup size of 32 (RDNA1 and 2), single-sampled and with no feedback loop, so on either Adreno driver without the extension images keep per-usage layouts and their barriers; `dxvk.enableUnifiedImageLayouts = False` turns off the extension's use and that path. Refines D14.138: without the extension only RADV's RDNA1 and 2 get the GENERAL path, so Adreno keeps per-usage layouts. | [doc]; [inferred] (the Adreno reading) | [upstream-dxvk/05](../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 5 |
| D11.270 | DXVK master (`736e80b`, `dxvk_shader_ir.cpp`) picks buffer code by the device's `minStorageBufferOffsetAlignment`: typed buffer views stand in for raw buffers above 16 bytes and for structured buffers above 4 bytes, and raw storage buffers replace typed atomics at 4 bytes or less; `dxvk.useRawSsbo` is still read (`dxvk_options.cpp`) but nothing uses it. Direct3D 11 shaders compile with `boundCheckShaderIo` and `limitTessFactor` on, and `d3d11.maxTessFactor` lowers the cap. | [doc] | [upstream-dxvk/06](../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.4 |
| D11.271 | Mesa main's Vulkan header imports (commits 'vulkan: update spec to …') match the Vulkan-Docs change log's spec updates where both exist: 1.4.340 on 23 Jan 2026 (b30f780c4f), 1.4.348 on 3 Apr 2026 (eff4c00112), 1.4.350 on 1 May 2026 (7a56d8112f) and 1.4.368 on 6 Nov 2026 (10981f211f); 1.4.369 is not in Mesa main at `d6cc2dc` (3 Dec 2026). Refines D12.351: the commits of Mesa's header imports, by spec update. | [doc] | [vulkan/02-new-extensions-2025-2026](../research/vulkan/02-new-extensions-2025-2026.md), section 10 |
| D11.272 | Turnip at Mesa main (`d6cc2dc`, `tu_device.cc`) also lists no `VK_KHR_video_queue` (no Vulkan Video), and offers `VK_KHR_acceleration_structure`, `VK_KHR_ray_query` and `VK_KHR_ray_tracing_maintenance1` only when the GPU has ray intersection and either has no software fuse or KGSL reports the fuse set (`has_raytracing`, lines 214–221). Refines D12.109: no Vulkan Video, and the ray-tracing fuse rule's terms. | [doc] | [vulkan/10-ray-tracing-mesh-ml-video](../research/vulkan/10-ray-tracing-mesh-ml-video.md), "The short version" and sections 2, 4 and 5 |
| D11.273 | Mesa main's Vulkan registry (`src/vulkan/registry/vk.xml`, header 368, at `d6cc2dc`): 16 extensions carry `promotedto="VK_VERSION_1_4"`; `VK_EXT_descriptor_buffer` and `VK_NV_per_stage_descriptor_set` carry `deprecatedby="VK_EXT_descriptor_heap"`; there is no `VK_VERSION_1_5` and no `VK_EXT_cooperative_vector`, only `VK_NV_cooperative_vector`. Refines D11.97: the registry's 1.4 promotions and the deprecations by descriptor heaps. | [doc] | [vulkan/claims-ledger](../research/vulkan/claims-ledger.md), "Specification and registry"; [vulkan/README](../research/vulkan/README.md), "The findings that matter most" |
| D11.274 | Vulkan-Docs' `ChangeLog.adoc` on main dates the spec updates 1.4.360 at 14 Aug 2026, 1.4.361 28 Aug, 1.4.362 4 Sep, 1.4.363 18 Sep, 1.4.364 25 Sep, 1.4.365 2 Oct, 1.4.366 23 Oct, 1.4.367 30 Oct, 1.4.368 6 Nov, 1.4.369 20 Nov (its heading appears twice) and 1.4.370 4 Dec 2026: eleven updates in 16 weeks. Refines D11.110: every spec update's date from 1.4.360 to 1.4.370. | [doc] | [vulkan/sources](../research/vulkan/sources.md), "Primary sources read locally (cloned from GitHub on 2 December 2026)" |
| D11.275 | In the Galaxy S25+ kernel source's KGSL (`kgsl_pwrscale.c` lines 491–507), the GPU's AB (average-bandwidth) vote drops to 0 when either the heat cap (`thermal_pwrlevel`) or the PM QoS cap (`pmqos_max_pwrlevel`) sits at the lowest GPU step, unless only one step is in use; at any other cap the vote stands. Refines D11.113: the PM QoS cap at the lowest step drops the AB vote too. | [doc] (Galaxy S25+ kernel source) | [adreno-830/notes/performance-power-observability](../research/adreno-830/notes/performance-power-observability.md), "DCVS and the power machinery that sets the clock"; Galaxy S25+ kernel source (mirror GoRhanHee/android_kernel_samsung_sm8750_pa2q, commit 72b1dfeb), `vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c` lines 491–507, read 7 Dec 2026 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L11.63 | D11.272, D12.109, D11.24, D12.44, L3.15, L12.15 | The 2026 Vulkan work on mesh shading, ray-tracing pipelines, machine learning and video gives this phone nothing on either driver; the driver choice stays a trade of pipeline libraries and a memory budget (Turnip) against Qualcomm's faster compiler in Ocarina [inferred] |
| L11.64 | D12.446, D11.58, D11.35, D11.38 | Mesa's model gives the A830 about 192 KiB of registers per shader processor (96 vec4 × 16 B × 64 lanes × 2 waves a pair = 196,608 B), 1,152 KiB for its 6, and the 840 (128 vec4) 256 KiB per SP; a model, not a die figure [inferred] |
| L11.65 | D11.240, D11.241, D12.451, D11.219, D11.39, D11.25 | ASTC HDR is in the Adreno 830's hardware (Qualcomm's overview, and Turnip offers it on the 830), but the stock driver's 2026 format table lists only ASTC LDR, and .39's very likely the same. So ASTC HDR textures are offered on Turnip and absent from the system driver as far as it is read: a runner on the phone's own driver should not rely on them until .39's format list is read [inferred] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

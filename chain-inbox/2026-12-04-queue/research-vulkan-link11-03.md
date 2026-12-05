# research/vulkan, link 11: what the Adreno 830's drivers lack, and the report's verdicts for the Fold 7

> **Slice:** `research-vulkan-link11-03` · **Prefix:** `ZK` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines

Turnip at Mesa main (d6cc2dc) has no mesh shaders, ray-tracing pipelines, cooperative matrices, Vulkan Video, shader objects or pipeline binaries on the Adreno 830, so the 2026 work on mesh shading, ML, video and ray tracing changes nothing for this phone with either driver. The rest of these sections repeat verdicts the chain already holds (L11.9, L12.15, D12.9, D15.13, C12.3, C11.1), most of them already corrected in place on 3 Dec. The registry claims in the ledger that can be read in Mesa's copy of `vk.xml` hold.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. What comes next on Snapdragon | [vulkan/08-android-and-adreno](../../research/vulkan/08-android-and-adreno.md), section 5 | nothing new: claims about the Adreno 840 and 845, not this chip; the 840's extras are D11.35 | D11.35 |
| 6. What it means for the Fold 7 | [vulkan/08-android-and-adreno](../../research/vulkan/08-android-and-adreno.md), section 6 | nothing new: "1.3 plus most of 1.4" is L11.9; 11_1 on the stock driver is D12.73 and L12.15; reading the owner's driver list is C11.1 and B11.3 | L11.9, L12.15, C11.1, B11.3, D11.24 |
| The short version | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), "The short version" | nothing new: the stock driver's gaps are D11.19 and D11.24; Turnip's pipeline libraries and memory budget are D12.44 and D15.13 | D11.19, D11.24, D12.44, D15.13 |
| 2. Synchronization | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 2 | nothing new: the KGSL wait fix is D15.20; Turnip's unified image layouts are in the link 11-01 file of this queue | D15.20 |
| 4. Descriptors | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 4 | nothing new: no heaps (D12.54), legacy sets on both drivers (D14.7), push descriptors on .39 (D11.18); vkd3d-proton's Qualcomm choice is in the link 11-02 file of this queue | D12.54, D14.7, D11.18 |
| 6. Shaders on Adreno | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 6 | nothing new: upstream gen8 at 64 lanes is D12.9 (read again: `a8xx_base` line 1424, eb43e95d61, committed 20 Jan 2026); V30's 128 lanes are D15.16 and C12.5; BC emulation is D17.1 and S17.5 | D12.9, D15.16, C12.5, D17.1, S17.5 |
| The short version | [vulkan/10-ray-tracing-mesh-ml-video](../../research/vulkan/10-ray-tracing-mesh-ml-video.md), "The short version" | ZKD1, ZKL1 | D11.24, D12.73, L12.15 |
| 2. Mesh shading | [vulkan/10-ray-tracing-mesh-ml-video](../../research/vulkan/10-ray-tracing-mesh-ml-video.md), section 2 | ZKD1 | L12.15, D3.20 |
| 4. Machine learning | [vulkan/10-ray-tracing-mesh-ml-video](../../research/vulkan/10-ray-tracing-mesh-ml-video.md), section 4 | ZKD1 | D11.24 |
| 5. Video | [vulkan/10-ray-tracing-mesh-ml-video](../../research/vulkan/10-ray-tracing-mesh-ml-video.md), section 5 | ZKD1 | — |
| 6. Vulkan SC (safety-critical) | [vulkan/10-ray-tracing-mesh-ml-video](../../research/vulkan/10-ray-tracing-mesh-ml-video.md), section 6 | nothing new: the section itself says none of it applies to the phone | — |
| The short version | [vulkan/11-what-it-means-for-the-fold-7](../../research/vulkan/11-what-it-means-for-the-fold-7.md), "The short version" | nothing new: DXVK's 1.3 gate is D14.1; the `nolrz` A/B is held in link 12 and was corrected in place | D14.1, L11.9 |
| 3. Per game, through the Vulkan lens | [vulkan/11-what-it-means-for-the-fold-7](../../research/vulkan/11-what-it-means-for-the-fold-7.md), section 3 | nothing new: every Fold 7 point is already corrected in place from the chain (C12.3, O12.1, D12.21, D3.21, D18.44) | C12.3, O12.1, D12.21, D3.21, D18.44, C14.2 |
| 5. What not to do | [vulkan/11-what-it-means-for-the-fold-7](../../research/vulkan/11-what-it-means-for-the-fold-7.md), section 5 | nothing new: the update rule and the "do not build" list are project decisions in STATE.md; no heaps, mesh or DXR is L12.15 | L12.15, C14.6 |
| The findings that matter most | [vulkan/README](../../research/vulkan/README.md), "The findings that matter most" | ZKD2 | D14.1, L11.9, D12.73 |
| Specification and registry | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Specification and registry" | ZKD2 | D11.26 |
| Translation layers | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Translation layers" | nothing new: X-01 is D14.1 (read again: `DxvkVulkanApiVersion = VK_API_VERSION_1_3`, `dxvk_instance.h` line 12, DXVK 736e80b); X-05 is C14.2; X-13 is D17.1 | D14.1, C14.2, D17.1, D15.1 |
| Android, Adreno and Snapdragon | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Android, Adreno and Snapdragon" | nothing new: A-03 and A-06 are D11.35 and D11.19 | D11.35, D11.19 |
| Not confirmed (used only as leads) | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Not confirmed (used only as leads)" | nothing new: L-01's "confirmed only for RADV" is too narrow, since Mesa 26.2.0's notes turn heaps on by default on ANV too (the correction is staged in this queue's link 12 file); L-04 is corrected in place from the 1 Dec log | D11.18, D11.19 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZKD1 | Turnip at Mesa main (d6cc2dc), `tu_device.cc`, lists none of `VK_EXT_mesh_shader`, `VK_KHR_ray_tracing_pipeline`, `VK_KHR_cooperative_matrix`, `VK_KHR_video_queue`, `VK_EXT_fragment_shader_interlock`, `VK_EXT_shader_object` or `VK_KHR_pipeline_binary`; it offers `VK_KHR_acceleration_structure` and `VK_KHR_ray_query` only when the GPU has ray intersection and either has no software fuse or KGSL reports the fuse on (lines 214–221, 227, 284). | [doc] | src | [vulkan/10-ray-tracing-mesh-ml-video](../../research/vulkan/10-ray-tracing-mesh-ml-video.md), "The short version" and sections 2, 4 and 5 | link 12 and link 11; extends D11.24 (the stock driver's gaps) and L12.15 ("upstream Turnip has neither") to Mesa main of 4 Dec: no driver choice gives this phone mesh shaders, DXR pipelines, matrix hardware or Vulkan Video |
| ZKD2 | Mesa main's `src/vulkan/registry/vk.xml` (header 368): 16 extensions carry `promotedto="VK_VERSION_1_4"`; `VK_EXT_descriptor_buffer` and `VK_NV_per_stage_descriptor_set` carry `deprecatedby="VK_EXT_descriptor_heap"`; there is no `VK_VERSION_1_5` and no `VK_EXT_cooperative_vector` (only `VK_NV_cooperative_vector`). | [doc] | src | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Specification and registry"; [vulkan/README](../../research/vulkan/README.md), "The findings that matter most" | link 11; confirms the ledger's V-01 (at 1.4.368; 1.4.369 is not in Mesa yet), V-04, V-06 and V-11; no effect on the phone |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| ZKL1 | The 2026 Vulkan work on mesh shading, ray tracing, machine learning and video gives this phone nothing on either driver; the driver choice stays a trade of pipeline libraries and memory budget (Turnip) against Qualcomm's faster compiler in Ocarina, as the chain has it. | ZKD1, D11.24, D12.44, L3.15 | link 11 and link 12; holds L12.15 and L3.15; no new test |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

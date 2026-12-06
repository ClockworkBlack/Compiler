# research/vulkan, link 15: the heap model, HLSL and the shader translators

> **Slice:** `research-vulkan-link15` · **Prefix:** `ZO` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 3 data lines

> **Folded into the chain on 6 Dec 2026:** ZOD1 is chain D25.69, ZOD2 and ZOD3 D25.68; the work-graphs section and the claims ledger's "Shaders, ML and tools" staged nothing new and are cited from M25.4.

For GTA V Enhanced the relevant translator is vkd3d-proton's `dxil-spirv` (Shader Model 6), which no chain line names yet; its 3.1 Shader Model 6.9 work so far "only lights up on NVIDIA", so it changes nothing on the phone. The descriptor-heap API the report describes is in the Vulkan header exactly as named, but no driver on the phone offers it (D12.54). DXVK 3.0 itself warned that its new compiler is not expected to raise performance, which belongs with the DXVK A/B order.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. The model in one page | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), section 2 | ZOD1 | D12.54, L12.23 |
| 2. HLSL | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 2 | ZOD2 | D8.27 (shader model 6.6 measured on V30) |
| 5. The translators that matter for this project | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 5 | ZOD2, ZOD3 | D14.20 (dxbc-spirv in DXVK 3.0) |
| 3. Work graphs | [vulkan/10-ray-tracing-mesh-ml-video](../../research/vulkan/10-ray-tracing-mesh-ml-video.md), section 3 | nothing new: GTA V does not use D3D12 work graphs [inferred], and `VK_AMDX_shader_enqueue` is AMD-only | — |
| Shaders, ML and tools | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Shaders, ML and tools" | nothing new: H-06 is D14.20; the rest (SDK, survey, Slang, Sokatoa, an Adreno 840 measurement) does not touch the phone's games | D14.20 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZOD1 | Mesa main's `vulkan_core.h` (header 368) defines `VK_EXT_descriptor_heap` at spec version 1 with `vkWriteSamplerDescriptorsEXT`, `vkWriteResourceDescriptorsEXT`, `vkCmdBindSamplerHeapEXT`, `vkCmdBindResourceHeapEXT`, `vkCmdPushDataEXT` and `vkGetPhysicalDeviceDescriptorSizeEXT` (lines 17148–17184), and the properties `minSamplerHeapReservedRange` (and its "WithEmbedded" twin), `minResourceHeapReservedRange`, the three descriptor sizes, `maxPushDataSize`, `maxDescriptorHeapEmbeddedSamplers` and `samplerYcbcrConversionCount` (lines 17075–17087). | [doc] | src | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), section 2 | link 15 and link 11; confirms the section's names; no effect now, since no Adreno 830 driver has heaps (D12.54) |
| ZOD2 | vkd3d-proton translates DXIL (Shader Model 6.x) through `dxil-spirv`, which gained Shader Model 6.9 and NVAPI intrinsics in 3.1; vkd3d-proton 3.1 implements Shader Model 6.9, which so far "only lights up on NVIDIA". | [doc] | report | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), sections 2 and 5 | link 15; the path GTA V Enhanced's shaders take on the phone; adds the translator's name to D8.27's shader model 6.6 result; 6.9 is not in reach on the Adreno 830 |
| ZOD3 | DXVK 3.0's release notes warn that outside special cases `dxbc-spirv` is not expected to raise performance; its gains are correctness, memory and fewer stalls on the game's thread. | [doc] | report | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 5 | link 14; adds to D14.20 and D14.25: in the DXVK A/B, 3.x is judged by stutter and the late-frame verdict, not by average fps |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

# research/vulkan, link 15: the heap model, HLSL and the shader translators

> **Slice:** `research-vulkan-link15` · **Prefix:** `ZO` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 3)

> **Folded into the chain on 6 Dec 2026:** ZOD1 is chain D15.59, ZOD2 and ZOD3 D15.58; the work-graphs section and the claims ledger's "Shaders, ML and tools" staged nothing new and are cited from M25.4.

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

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

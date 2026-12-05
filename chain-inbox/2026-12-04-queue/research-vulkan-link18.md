# research/vulkan, link 18: upscaling, frame generation and shader-compile cost

> **Slice:** `research-vulkan-link18` · **Prefix:** `ZP` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines
>
> **Folded into the chain on 5 Dec 2026:** ZPD1 is chain D22.37 (re-read in DXVK at the pin and in Mesa at `d6cc2dc`) and ZPD2 is D22.38. Nothing left out.

DXVK uses pipeline libraries only when the driver also reports independent interpolation decorations, and Turnip at Mesa main does, so the "less stutter on Turnip" verdict holds at the code level; the stock driver has no pipeline libraries at all (D11.24). For Banana Native nothing is new: frame generation does not raise the rendered floor, and its pipeline cache is kept per driver (D3.21, C3.7). Desktop upscaling (FSR 4 through cooperative matrices) needs hardware the Adreno 830 drivers do not expose.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Upscaling and frame generation on Vulkan | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 8 | ZPD2 | D3.3, D3.13 (frame generation in the runners), D11.24 |
| 6. Shader compilation cost and caching | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 6 | ZPD1 | D14.11, D11.24, D12.44, D3.21, D3.12, C3.7 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZPD1 | DXVK master (736e80b) `DxvkDevice::canUseGraphicsPipelineLibrary()` (`dxvk_device.cpp` lines 113–120) needs the pipeline-library feature, the `graphicsPipelineLibraryIndependentInterpolationDecoration` property, and `dxvk.enableGraphicsPipelineLibrary` not set to False; Turnip at Mesa main (d6cc2dc) sets that property true (`tu_device.cc` line 1472). | [doc] | src | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 6 | link 14 and link 12; holds D14.11's stutter rule on Turnip at the code level (whether GameNative's V30 sets the property too is not read); on the stock driver, without pipeline libraries (D11.24), every new state compiles in full at its first draw |
| ZPD2 | vkd3d-proton 3.0 runs FSR 4 in D3D12 games by mapping AMD's matrix intrinsics to `VK_KHR_cooperative_matrix` with FP8, exposed by default only where FP8 is native (RDNA4); AMD's FSR SDK 2.4 (29 Oct 2026) brought Vulkan frame generation to parity with DirectX 12 on desktop. | [doc] | report | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 8 | link 18 and link 15; out of reach on the Fold 7: neither Adreno 830 driver offers cooperative matrices (D11.24); the floor rule for frame generation stands |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

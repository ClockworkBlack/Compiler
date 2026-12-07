# research/vulkan, link 18: upscaling, frame generation and shader-compile cost

> **Slice:** `research-vulkan-link18` · **Prefix:** `ZP` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 2)
>
> **Folded into the chain on 5 Dec 2026:** ZPD1 is chain D14.66 (re-read in DXVK at the pin and in Mesa at `d6cc2dc`) and ZPD2 is D15.56. Nothing left out.

DXVK uses pipeline libraries only when the driver also reports independent interpolation decorations, and Turnip at Mesa main does, so the "less stutter on Turnip" verdict holds at the code level; the stock driver has no pipeline libraries at all (D11.24). For Banana Native nothing is new: frame generation does not raise the rendered floor, and its pipeline cache is kept per driver (D3.21, C3.7). Desktop upscaling (FSR 4 through cooperative matrices) needs hardware the Adreno 830 drivers do not expose.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Upscaling and frame generation on Vulkan | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 8 | ZPD2 | D3.3, D3.13 (frame generation in the runners), D11.24 |
| 6. Shader compilation cost and caching | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 6 | ZPD1 | D14.11, D11.24, D12.44, D3.21, D3.12, C3.7 |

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

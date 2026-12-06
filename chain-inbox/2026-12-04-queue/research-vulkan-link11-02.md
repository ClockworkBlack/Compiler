# research/vulkan, link 11: descriptor heaps, present IDs, shaders and drivers, against the phone's drivers

> **Slice:** `research-vulkan-link11-02` · **Prefix:** `ZJ` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 5 of 6)

> **Folded into the chain on 6 Dec 2026:** ZJD1 is held by D15.1; ZJD2 is chain D14.91, ZJD3 D11.100, ZJD5 D14.92, ZJD6 D12.356; ZJD4 is held by D12.7 and D12.8 (its two commit hashes were not re-read); ZJL1 is L14.33. Sections that staged nothing new are cited from M28.4 and M28.5. Chain link 28 (`chain/28-q-gpu-a.md`).

DXVK's log will show the stock driver as "0.800.39", not 512.800.39: DXVK decodes Qualcomm's version with the standard Vulkan macros, which keep only 7 bits of the major number. Turnip at Mesa main lacks six of the twelve Qualcomm extensions the .39 driver lists, among them render-pass transform (pre-rotation) and tile properties. The rest of these sections are binding-model, shader-language and desktop-driver history that the chain already holds or that does not touch the phone.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3. Shaders: two ways in | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), section 3 | nothing new: how shaders reach heaps; no driver on the phone has heaps | D12.54, L12.23 |
| 4. Interactions | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), section 4 | nothing new: the proposal's interaction rules; no driver on the phone has heaps | D12.54 |
| 7. How to use it well (developer notes) | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), section 7 | nothing new: developer advice for heaps, which no driver here offers | D12.54 |
| 8. What it means for the Fold 7 | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), section 8 | ZJD1 | D12.54, D14.7 (legacy sets on both Adreno drivers, descriptor buffers only on RADV, NVK, llvmpipe and some desktop GPUs), C14.2 |
| 1. Three clocks | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 1 | nothing new: the reason for display pacing, held by the pacing lines | L11.13, C11.9 |
| 3. Present IDs, waits and swapchain fixes | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 3 | ZJD2 | D11.28, D11.29 |
| 4. `VK_EXT_present_timing` in detail | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 4 | ZJD3 | D14.28, D11.29 |
| The short version | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), "The short version" | nothing new: dxbc-spirv and its memory saving are D14.20; the second compiler on the phone is link 15's | D14.20, D14.21 |
| 1. SPIR-V: still 1.6, growing by extension | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 1 | nothing new: the SPIR-V registry's history; no app on the phone depends on these extensions | — |
| Untyped pointers and poison | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), "Untyped pointers and poison" | nothing new: compiler semantics; Turnip at main does not list `VK_KHR_shader_untyped_pointers` (the link 11-01 file of this queue) | — |
| 3. Slang | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 3 | nothing new: a shading language no app on the phone is shown to use | — |
| 4. GLSL and others | [vulkan/05-shaders-spirv-slang-hlsl](../../research/vulkan/05-shaders-spirv-slang-hlsl.md), section 4 | nothing new: the section itself says none changes what the phone runs | — |
| The short version | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), "The short version" | ZJD4 | D12.7, D12.8, D11.26, D11.27 |
| 3. The other Mesa drivers | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 3 | nothing new: desktop and other-vendor drivers; Zink is in the link 10 file of this queue | — |
| 4. Vendor drivers | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 4 | nothing new: the Qualcomm builds are D5.1, D11.26, D11.27 and D12.47; NVIDIA and AMD do not run on the phone | D5.1, D11.26, D11.27, D12.47 |
| 5. How to tell which driver an app is really using | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 5 | ZJD5, ZJL1 | D14.4 (driver IDs 18 and 8), D5.1 |
| 6. Apple and Windows layers (for completeness) | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 6 | nothing new: no Apple or Windows layer runs on the phone | — |
| The short version | [vulkan/08-android-and-adreno](../../research/vulkan/08-android-and-adreno.md), "The short version" | nothing new: the One UI 9 driver's gaps and Android 17's loader are D11.24 and D11.29; the Adreno 840 is D11.35 | D11.24, D11.29, D11.35 |
| 3. Qualcomm's extensions, explained | [vulkan/08-android-and-adreno](../../research/vulkan/08-android-and-adreno.md), section 3 | ZJD6 | D11.20 (the twelve `VK_QCOM` extensions on .39), L19.7, D11.19 |
| 4. Turnip on the Adreno 830 | [vulkan/08-android-and-adreno](../../research/vulkan/08-android-and-adreno.md), section 4 | nothing new: gen8 in 26.0 and the A830 set-up in 26.1 are D12.7 and D12.8; Turnip slower in Ocarina is L3.15 | D12.7, D12.8, L3.15 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZJD1 | vkd3d-proton 3.0 prefers push descriptors over buffer device addresses on Qualcomm GPUs "for speed". | [doc] | report | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), section 8 | link 15; adds a Qualcomm-specific choice to D15.1 (push descriptors, which .39 lists with 32, D11.18); matters for GTA V Enhanced on the stock driver |
| ZJD4 | The A830's entry in Mesa's device table came with 9da2ebf09c, "freedreno/common: set up a830 properties" (14 Feb 2026), and was renamed by cd1770a077 (7 Mar 2026); both are first in the 26.1 branch point. | [doc] | src | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), "The short version" | link 12; consistent with D12.7 (merged 17 Feb, first released in 26.1.0); the pinned tree has no release tags, so the release dates themselves stay [report] |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

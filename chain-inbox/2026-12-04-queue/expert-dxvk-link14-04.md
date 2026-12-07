# expert/dxvk, link 14: DXVK's descriptors, shader cache and pipeline paths, and where a draw still stalls

> **Slice:** `expert-dxvk-link14-04` · **Prefix:** `VH` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 4 data lines (as staged: 19 of 26)

These sections give the chain the rest of DXVK's resource side (formats, the legacy descriptor pools both Adreno drivers use) and the pipeline side at the pin `736e80bedeb4` (v3.2 + 16): what the 3.x shader cache holds, how it behaves when Android kills the game, exactly when GPL is usable, and the cases where a draw compiles on `dxvk-cs` even with GPL. The most important finding for the phone is that DXVK 3.x's shader cache writes to disk only every 32 converted shaders or at a clean exit, so a session that Android ends loses up to the last 31; and that Turnip at the Mesa pin reports both GPL properties DXVK needs, which turns L14.5's 'if its interpolation property is there' into a question about V30 alone. No correction: D14.19 and D14.38 already hold the cache path and its file-name slip.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 10. Formats | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 10 | VHD1 | — |
| 11.1 Which binding model | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 11.1 | VHD2 | D14.7 |
| 11.2 Legacy pools | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 11.2 | VHD3 | — |
| 11.3 How a draw writes descriptors | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 11.3 | VHD4 | — |
| Invariants | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "Invariants" | nothing new: I1 to I7 are rules for DXVK developers restating sections 3 to 11 (staged in `expert-dxvk-link14-03` and here) | — |
| How to change it | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "How to change it" | nothing new: where a DXVK developer adds an allocation path or memory policy; nothing a run on the phone uses | — |
| How to check | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "How to check" | VHD5 | D14.36 |
| In flux at the pin | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "In flux at the pin" | nothing new: its commits (eviction, unified layouts, tiler mapped memory) are staged with their release tags in `expert-dxvk-link14-03` (VGD3, VGD12, VGD15); the descriptor-heap path does not run on either Adreno driver | D14.7 |
| Terms | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "Terms" | nothing new: a glossary (storage, cookie, chunk, global buffer, HVV, rename, unified layout) | — |
| Not covered | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "Not covered" | VHD6 | D8.27, L14.18 |
| 1. The model in one screen | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 1 | VHD7 | D14.11, D14.19 |
| 2. Map | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 2 | nothing new: a file index | — |
| 3. What a shader is at the pin | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 3 | VHD8, VHD9, VHD10 | D14.4, D14.20 |
| 4. The shader cache (dxvk_shader_cache.cpp) | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 4 | VHD11, VHD12, VHD13, VHD14 | D14.19, D14.38 |
| 5. Pipeline layouts and the binding model (dxvk_pipelayout.) | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 5 | VHD15, VHD16 | D14.1, D14.7 |
| 6. Graphics pipelines: state, instances, libraries | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 6 | VHD17, VHD18, VHD19 | D14.11 |
| 7. When a draw stalls | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 7 | VHD20, VHD21, VHD22, VHD23 | D14.11, D14.8, D14.36 |
| 8. Specialisation constants | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 8 | VHD24 | — |
| 9. Stage interface matching and the fix-ups | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 9 | VHD25 | — |
| 10. Compute pipelines (dxvk_compute.cpp) | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 10 | VHD26 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VHD1 | DXVK's format table has 157 entries (`DxvkFormatCount`, `dxvk_format.h`, pin 736e80bedeb4). DXVK does not cache format support: `DxvkAdapter::getFormatFeatures()` calls `vkGetPhysicalDeviceFormatProperties2` each time a front end creates a resource or view or answers a format query. | [doc] | report | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 10 | link 14; under Wine each such query crosses winevulkan into the Android driver; a resource-creation-heavy load pays it per call |
| VHD7 | DXVK (pin 736e80bedeb4) passes `VK_NULL_HANDLE` as the pipeline cache to every `vkCreateGraphicsPipelines` and `vkCreateComputePipelines` call (`dxvk_graphics.cpp`, `dxvk_compute.cpp`); compiled pipelines persist only in the driver's own disk cache. | [doc] | src | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 1 | link 14; confirms D14.19's 'pipelines rely on the driver's own disk cache': Turnip's or Qualcomm's cache, never a DXVK file |
| VHD10 | Since February 2026 (first in 3.0) DXVK builds its copy, clear, blit and resolve meta shaders at run time in dxbc-spirv IR (`DxvkBuiltInShader`), with no float-control options; the present, cursor, mip-generation, HUD and dummy fragment shaders are still GLSL built at compile time. | [doc] | report | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 3 | link 14; a 3.x change in DXVK's own shaders that 2.4.1-gplasync lacks |
| VHD15 | DXVK's push-data limits (`src/dxvk/dxvk_limits.h`, pin 736e80bedeb4): 256 bytes in total (`MaxTotalPushDataSize`), 32 shared by all graphics stages, 40 per stage, 16 reserved; in an Independent (GPL library) layout each stage's block is reserved at its maximum, in a Merged (optimised) layout the blocks are packed; samplers become 16-bit indices in push data when 8- and 16-bit push constants are supported. | [doc] | src | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 5 | link 14; why D14.1's 256-byte push-constant floor exists; both A830 drivers report 256 (D14.3) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VHL1 | On the phone DXVK 3.x's IR cache fills more slowly than one run suggests: a session Android ends by killing GameNative loses up to the last 31 converted shaders, and a switch of driver or DXVK version starts the cache over. L14.6's 'judge each change on its second run' holds for the driver's pipeline cache; for 3.x's IR cache the second run after a clean exit is the safe one. | VHD13, VHD14, VHD7, L14.6, D14.19 | link 14; refines L14.6, C14.4 |
| VHL2 | Upstream Turnip gives DXVK usable GPL (both properties), so with it a new state costs a fast link on dxvk-cs and the optimised pipeline follows on a worker; Qualcomm's stock driver has no GPL, so every new state and every compute shader's first dispatch compiles on dxvk-cs. Even on Turnip, GTA V's tessellated or geometry-shader draws and the fast-link exceptions still compile on dxvk-cs at first use. | VHD20, VHD21, VHD22, VHD23, VHD26, D14.8, D14.9 | link 14; refines L14.5, C14.3 |
| VHL3 | `dxvk.enableGraphicsPipelineLibrary = True` on Turnip would stop all background optimised compiles (less worker heat, VHD18) at the price of slower fast-linked pipelines; it is the one DXVK switch that trades compile heat for GPU time, and nothing measures either side on the Adreno 830. | VHD18, D14.33, C14.8 | link 14; a candidate arm after a baseline, not a default (C14.8 stands) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VHO1 | How much of DXVK 3.x's IR cache survives a GTA V session on the phone: the size of the prefix's `dxvk\<hash>.dxvk.bin` after a session that ended by a clean exit against one Android ended. | List the file in the container's `drive_c/users/…/AppData/Local/dxvk` after each kind of exit, on a 3.x arm of O14.6. | phone, a 3.x DXVK arm | Whether a 3.x arm's 'second run' (L14.6, VHL1) must follow a clean exit |
| VHO2 | Whether GameNative's Turnip V30 reports `graphicsPipelineLibraryIndependentInterpolationDecoration`, and how many first-draw compiles GTA V still makes on dxvk-cs with GPL. | The info-level log's 'Graphics pipeline libraries supported' line (O14.2), then DXVK_HUD's `compiler` item over a first pass of one area (O14.5). | phone, game running | VHL2 on the phone's real driver; whether gplasync's draw-skipping still matters with GPL |

## Corrections found

None.

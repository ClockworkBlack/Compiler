# research/upstream-dxvk, link 14 (part 3): pipeline objects and refused fast links, the binding models, push data and samplers, and the present blit, Reflex and HDR

> **Slice:** `research-upstream-dxvk-link14-03` · **Prefix:** `ZC` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 10 data lines (as staged: 9 of 22)

> **Folded into the chain on 6 Dec 2026:** ZCD1 is chain D14.145; ZCD2 is chain D14.146; ZCD3 is chain D14.147; ZCD4 is chain D14.148; ZCD5 is held by D14.7 and D14.32; ZCD6 is chain D14.149; ZCD7 is left out (two-set layout, M38.3); ZCD8 is chain D14.150; ZCD9 is chain D14.151; ZCD10 is held by D14.7 and S14.6; ZCD11 is left out (the heap model's allocators; no Adreno driver lists heaps, M38.3); ZCD12 is held by S14.6 and C14.2; ZCD13 is chain D14.152; ZCD14 is chain D14.153; ZCD15 is held by D14.2 and L14.2; ZCD16 is held by D14.7, D12.54 and C14.2; ZCD17 is chain D14.154; ZCD18 is chain D14.155; ZCD19 is chain D14.156; ZCD20 is left out (NVIDIA-only, M38.3); ZCD21 is left out (HDR, M38.3); ZCD22 is left out (HDR, M38.3); ZCL1 is chain L14.42; ZCO1 is chain O14.20; sections 8 (upstream-dxvk/06) and 7 (upstream-dxvk/08) staged nothing new and are cited from M38.3 with the held and left-out sections. Chain link 38 (`chain/38-q-dxvk-a.md`).

These sections detail DXVK's pipeline objects, its three binding models and its present path. The finding the chain lacks is the list of draw states that refuse the fast-linked pipeline even on a driver with pipeline libraries (wireframe, dual-source blending, flat shading, sample-rate cases, format swizzles and mismatched stage I/O): on Turnip those still compile on the command-stream thread. Read again in DXVK master (736e80b), the descriptor-heap allow-list is exactly RADV, NVK, llvmpipe, ANV and NVIDIA 595.84+, with the comment that keeps Turnip off; that and the legacy model on both Adreno drivers are D14.7 already. Nothing contradicts the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Performance notes | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 8 | nothing new: translation off the game thread, the IR cache and the constant-array split are chain lines or slice link14-02's | D14.4, D14.19, D14.20 |
| 1. Objects | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 1 | ZCD1, ZCD2 | D14.11 |
| 3. When the fast path is refused | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 3 | ZCD3 | D14.9, D14.10 |
| 8. Practical rules | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 8 | ZCD4 | D14.33, D14.36, S14.5 |
| The short version | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), "The short version" | ZCD5 | D14.7, D14.32 |
| 1. What D3D asks for | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 1 | ZCD6 | — |
| 2. Set layout | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 2 | ZCD7 | — |
| 3.1 Legacy descriptor sets | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 3.1 | ZCD8 | D14.7 |
| 3.2 Descriptor buffers (2.7, deprecated by 3.0) | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 3.2 | ZCD9 | D14.7, B14.9 |
| 3.3 Descriptor heaps (3.0) | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 3.3 | ZCD10, ZCD11 | D14.7, D12.54 |
| 3.4 Choosing, and overriding | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 3.4 | ZCD12 | S14.6 |
| 4. Push data | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 4 | ZCD13 | D14.1 |
| 5. Samplers | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 5 | ZCD14 | — |
| 6. Null descriptors and robustness | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 6 | ZCD15 | D14.2, L14.2 |
| 7. Descriptor work off the CS thread | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 7 | nothing new: the `dxvk-descriptor` copy worker is staged in slice link14-01 (ZAD6) | — |
| 8. What the models mean for a phone | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 8 | ZCD16 | D14.7, D12.54, C14.2, B14.9 |
| The short version | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), "The short version" | ZCD17, ZCD18 | D14.26, D14.27, D14.28, D14.21 |
| 2. The blit at present | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 2 | ZCD19 | — |
| 6. Reflex and latency markers | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 6 | ZCD20 | — |
| 7. HDR | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 7 | ZCD21, ZCD22 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZCD5 | DXVK chooses one of three binding models per device and logs it as "Binding model: Descriptor heap", "Descriptor buffer" or "Legacy"; samplers have been bindless in every model since 2.7, from one global table, with 16-bit sampler indices passed in push data. | [doc] | report | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), "The short version" | link 14; already D14.7 and D14.32 for the model and its log line |
| ZCD7 | DXVK's set layout: fast-linked graphics pipelines use 2 independent sets (set 0 fragment resources, set 1 vertex and pre-raster resources) so libraries compile separately; optimised pipelines use 2 sets (views, then uniform buffers, which change more often); compute uses 1; the heap path a virtual set 15. Samplers are in none of them. | [doc] | report | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 2 | link 14; the legacy-set layout both Adreno drivers bind with (D14.7) |
| ZCD10 | DXVK master (736e80b) `dxvk_device_info.cpp`: descriptor heaps are kept only on RADV, NVK, llvmpipe and Intel's Mesa ANV, and on NVIDIA from 595.84; the comment: "Keep this disabled on Turnip for now to give the driver as much information about resources used as possible; CPU overhead should not matter there." `dxvk.enableDescriptorHeap` overrides. | [doc] | src | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 3.3 | link 14; confirms D14.7 and C14.2 in today's code |
| ZCD11 | DXVK's heap model hands out descriptor ranges as linear allocators, recycled when neither CPU nor GPU references them; the resource heap is bound at index 1 in a dedicated, never-relocated allocation. 3.1 worked around an out-of-memory crash with heaps on NVIDIA (`dxvk.enableNvCudaInterop` for troubleshooting); 3.2 turned heaps off on AMD's Windows driver at a "considerable" CPU-bound cost on RDNA3/4. CUDA interop (DLSS) still needs legacy view and sampler handles. | [doc] | report | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 3.3 | link 14 |
| ZCD12 | Forcing a binding model outside DXVK's allow-lists (`dxvk.enableDescriptorHeap`, `dxvk.enableDescriptorBuffer`, both default Auto, `dxvk_options.cpp` lines 10–11) is a debugging tool: the lists exist because of measured regressions and hangs; the buffer option is ignored when heaps are active. | [doc] | src | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 3.4 | link 14; agrees with S14.6 and B14.9 |
| ZCD15 | DXVK needs `VK_EXT_robustness2` with `nullDescriptor` and `robustBufferAccess2` so an unbound slot is a null descriptor; it keeps only two dummies, a zero buffer for unbound transform-feedback slots and a default sampler (`dxvk_unbound.*`). | [doc] | report | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 6 | link 14; already D14.2 and L14.2 (the phone's log shows null descriptors) |
| ZCD16 | DXVK 08 on phones: Turnip and Qualcomm's driver run the legacy model by DXVK's choice; DXVK's comment argues tile-based drivers gain more from knowing exactly what is bound than from saved CPU time; the track adds that under FEX CPU time is dearer than on a PC, and that whether any 2026 Turnip exposes `VK_EXT_descriptor_heap` was not checked. | [doc] (the comment); [inferred] (FEX); [lead] (a Turnip with heaps) | report | [upstream-dxvk/08](../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 8 | link 14; the lead is answered by D12.54 (no A830 driver lists heaps; Turnip's !45146 was open on 3 Dec) |
| ZCD20 | DXVK 2.6 added NVIDIA Reflex for Direct3D 11 through `VK_NV_low_latency2` (not in most Unreal Engine 4 Direct3D 11 games); 3.2 moved it into the presenter and fixed games locked at 10 fps (NVIDIA 620.70.06+ recommended); `dxvk.enableNvLowLatency2` (default Auto, off on 32-bit); the built-in non-Reflex latency tracker was removed by 3902edbe (17 Nov 2025). | [doc] | src | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 6 | link 14; NVIDIA-only, no lever on an Adreno |
| ZCD21 | DXVK's HDR (`DXVK_HDR=1` or `dxgi.enableHDR = True`) exposes the HDR10 colour space as the output's current one; it is forced off for an executable whose name contains `-Win64-Shipping` (or with `dxgi.enableUe4Workarounds`) when no d3d12 module is loaded and NVAPI is off, because Unreal Engine 4's linked AMD AGS crashes. | [doc] | report | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 7 | link 14; GTA V Legacy needs none of it (off by default) |
| ZCD22 | DXVK reads HDR capabilities from the display's EDID with its bundled `libdisplay-info` fork (updated in 3.2) and maps `SetHDRMetaData` to `VK_EXT_hdr_metadata`; on Linux HDR depends on the compositor's support. | [doc] | report | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 7 | link 14; no Android path is described |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

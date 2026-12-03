# DXVK 08: descriptors and the three binding models (legacy sets, descriptor buffers, descriptor heaps)

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `src/dxvk/dxvk_pipelayout.*`, `dxvk_descriptor_heap.*`, `dxvk_descriptor_pool.*`, `dxvk_descriptor_worker.*`, `dxvk_descriptor_info.*`, `dxvk_sampler.*`, `dxvk_context.cpp`, `dxvk_device_info.cpp`, `dxvk_limits.h`, `src/d3d11/d3d11_shader.h`, git history, and release notes 2.0, 2.4, 2.7, 3.0, 3.1, 3.2. **[doc]** unless labelled.

## The short version

- **Three ways to give shaders their resources**, chosen once per device: **descriptor heaps** (`VK_EXT_descriptor_heap`, default since 3.0 where allowed), **descriptor buffers** (`VK_EXT_descriptor_buffer`, default since 2.7 where allowed, now deprecated) and **legacy descriptor sets** (everything else, including **Turnip and Qualcomm's driver**) **[doc]**.
- The log tells you which one runs: `info: Binding model: Descriptor heap` / `Descriptor buffer` / `Legacy` **[doc]**.
- **Samplers have been bindless since 2.7 in every model:** one global table of up to **2,048** samplers with LRU recycling; shaders receive 16-bit sampler indices in push data **[doc]**.
- **Push data is the fast lane:** 256 bytes carry sampler indices, some buffer addresses and small constants, so many rebinding operations only rewrite push data **[doc]**.
- On the heap and buffer models, descriptor bytes are written by a dedicated **`dxvk-descriptor`** thread, taking that CPU cost off the CS thread **[doc]**.

## 1. What D3D asks for

D3D11 binds per stage: 14 constant buffers, 128 SRVs, 16 samplers, and up to 64 UAVs shared by graphics stages plus 64 for compute. DXVK flattens these into 1,024 resource indices, 96 constant-buffer indices and 96 sampler indices (chapter 06, section 3.5); `dxvk_limits.h` caps them at `MaxNumResourceSlots = 1024`, `MaxNumUniformBufferSlots = 128`, `MaxNumSamplerSlots = 128` **[doc]**. D3D9 binds 16 pixel and 4 vertex samplers (plus displacement-map sampler) and a large constant register file that DXVK uploads as uniform buffers (chapter 12).

A **pipeline layout** is built from what the shaders of a pipeline actually use (`DxvkPipelineLayoutBuilder` from each shader's metadata) **[doc]**.

## 2. Set layout

`DxvkDescriptorSets` in `dxvk_pipelayout.h` **[doc]**:

| Pipeline kind | Sets | Contents |
|---|---|---|
| Graphics, **fast-linked (GPL)** | 2 | Set 0: fragment-shader resources; set 1: vertex/pre-raster resources. Independent sets are required so libraries can be compiled separately |
| Graphics, **monolithic/optimised** | 2 | Set 0: views; set 1: uniform buffers, which the code expects to change more often than views and samplers |
| Compute | 1 | Everything, since all resource types tend to change together |
| Heap path | virtual set 15 | Used only to map bindings, not backed by descriptors |

Samplers are not in these sets; they come from the global sampler table (section 5).

## 3. The three models

### 3.1 Legacy descriptor sets

- Per-context `DxvkDescriptorPool` with **submission-based lifetime**: sets are allocated per command list and the whole pool slice is recycled when the GPU has finished that submission (`notifyCompletion`) **[doc]**.
- Writes use `vkUpdateDescriptorSets`, or descriptor update templates if `dxvk.enableDescriptorUpdateTemplates = True` (an option missing from `dxvk.conf`). The header initialises it to "32-bit only", but the config read in `DxvkOptions` defaults it to **false**, so templates are off unless set **[doc]**.
- `VK_NV_descriptor_pool_overallocation` was used from 2.4 to save pool memory on NVIDIA; 2.4.1 fixed pools growing too large **[doc]**.
- This is the path on **Turnip, Qualcomm's driver**, AMD's Windows driver for RDNA1/2, Pascal-era NVIDIA and other drivers not on the allow-lists. 3.0's notes warn that AMD's Windows driver on RDNA1/2 is limited to this slow path **[doc]**.

### 3.2 Descriptor buffers (2.7, deprecated by 3.0)

- Descriptors are written as raw bytes into GPU-visible buffers obtained with `vkGetDescriptorEXT` and bound with `vkCmdSetDescriptorBufferOffsets2EXT` **[doc]**.
- Enabled by default (2.7) on newer AMD and NVIDIA cards, where it cuts CPU overhead a lot (Final Fantasy XIV, God of War, Metaphor: ReFantazio and Watch Dogs 2 are named), at a small cost when the GPU is the limit, and with a strong recommendation for resizable BAR **[doc]**.
- Disabled on Pascal and older NVIDIA and on AMD RDNA2 and older with AMDVLK/Windows drivers, where it regressed badly; on Intel Alchemist-class GPUs it is now **forced on** as the 3.0.1 workaround for an ANV hang ("this will negatively [affect] performance") **[doc]**.

### 3.3 Descriptor heaps (3.0)

- `VK_EXT_descriptor_heap` (Vulkan 1.4.340, 23 Jan 2026, per the Vulkan track) replaces sets with two heaps, resources and samplers, addressed by index and written in batches; it needs no image-view or sampler objects for binding and replaces push constants with **push data** (`vkCmdPushDataEXT`) **[doc]**.
- DXVK's `DxvkResourceDescriptorHeap` hands out **ranges** that act as linear allocators for descriptor writes; a range is recycled only when neither the CPU nor the GPU references it. The resource heap is always bound at index 1; heap memory is a dedicated, never-relocated allocation **[doc]**.
- Upstream's rationale (3.0): about the CPU-bound speed of descriptor buffers, without the GPU-bound penalty those showed on NVIDIA GPUs **[doc]**.
- Allow-list: RADV, NVK, llvmpipe, ANV, and NVIDIA 595.84+. 3.1 worked around an out-of-memory crash with heaps on NVIDIA (and added `dxvk.enableNvCudaInterop` for troubleshooting); 3.2 disabled heaps on AMD's Windows driver, at a "considerable" CPU-bound cost on RDNA3/4 that users can undo with `dxvk.enableDescriptorHeap = True` **[doc]**.
- CUDA interop (DLSS) still needs legacy image-view and sampler handles even on the heap path (`hasCudaInterop()`) **[doc]**.
- **Turnip is deliberately excluded:** the comment wants the driver to see as much about the resources in use as possible and assumes CPU overhead matters little there **[doc]**.

### 3.4 Choosing, and overriding

| Option | Values | Effect |
|---|---|---|
| `dxvk.enableDescriptorHeap` | `Auto` (allow-list), `True`, `False` | Heap model |
| `dxvk.enableDescriptorBuffer` | `Auto` (allow-list), `True`, `False` | Buffer model; ignored when heaps are active |
| `dxvk.enableDescriptorUpdateTemplates` | `False` (default), `True` (not in `dxvk.conf`) | Legacy model write path |

Forcing a model onto a driver outside its allow-list is a debugging tool; the allow-lists exist because of measured regressions and hangs **[doc]**.

## 4. Push data

`MaxTotalPushDataSize = 256` bytes, divided into 32 shared bytes, 40 per stage and 16 reserved **[doc]**:

- **Sampler indices** (16-bit each) for every sampler slot a shader uses.
- **Buffer device addresses** for buffers the binding-model pass decided to access by address (in-bounds CBVs on AMD, some raw buffers).
- **Constants** that DXVK needs per draw: D3D9 fixed-function data, built-in helper parameters, spec-data selection.

Rebinding a sampler or such a buffer therefore only marks push data dirty (`DirtyPushData`), with no descriptor work. `SupportsSubDwordPushData` (8/16-bit push-constant storage) lets DXVK pack it tighter **[doc]**.

## 5. Samplers

- `DxvkSamplerPool` deduplicates samplers by a packed `DxvkSamplerKey`; `DxvkSamplerDescriptorHeap` is a global descriptor pool/heap holding **up to 2,048** samplers, recycled least-recently-used. Built in May 2025 (commits that add the global sampler pool and remove the old sampler and combined image/sampler code), shipped in **2.7** **[doc]**.
- This replaced D3D9's own sampler pool (removed Sep 2024) and the 2.5-era fix where Unreal Engine 3 games' garbage LOD bias values exhausted driver sampler limits: DXVK now destroys unused samplers on the fly and keeps exact LOD bias **[doc]**.
- `d3d9.samplerAnisotropy`, `d3d11.samplerAnisotropy`, `*.samplerLodBias` and `*.clampNegativeLodBias` rewrite sampler keys before lookup (chapter 13) **[doc]**.
- Border colours: `VK_EXT_custom_border_color` (registered per sampler) and `VK_EXT_border_color_swizzle` for emulated D3D9 formats (3.0) **[doc]**.

## 6. Null descriptors and robustness

D3D defines unbound SRVs/UAVs/CBVs to read zeros and ignore writes. DXVK requires `VK_EXT_robustness2` with `nullDescriptor` and `robustBufferAccess2`, so an unbound slot is a null descriptor rather than a dummy resource. `dxvk_unbound.*` keeps only two dummies: a zero-filled buffer for unbound transform-feedback slots and a default sampler for unbound sampler slots **[doc]**.

## 7. Descriptor work off the CS thread

With heaps or descriptor buffers, `updateDescriptorHeapBindings()` on the CS thread only allocates descriptor memory and pushes a compact **copy entry** (destination pointer, source descriptor pointers, uniform-buffer address ranges) into the `DxvkDescriptorCopyWorker` ring buffer. The `dxvk-descriptor` thread performs the actual writes; before submission the command list waits on the worker's sync point **[doc]**. This was part of 2.7's rewrite and modernisation of descriptor management **[doc]**.

## 8. What the models mean for a phone

- Turnip and Qualcomm's driver run the **legacy model** by DXVK's own choice; the Vulkan track adds that Qualcomm's driver also lacks descriptor heaps and GPL **[doc]**.
- So on Adreno the CPU cost of binding is the legacy one; DXVK's comment argues that tile-based drivers benefit more from knowing exactly what is bound than from saving CPU time **[doc]** for the comment, **[inferred]** for its relevance to the Fold 7, whose CPU translation (FEX) makes CPU time more precious than on a PC.
- Forcing `dxvk.enableDescriptorHeap = True` on Turnip is possible only if a Turnip build exposes the extension; whether any 2026 Turnip build does was not checked here **[lead]**.

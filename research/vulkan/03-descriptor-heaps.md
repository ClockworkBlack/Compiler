# Vulkan 03: descriptor heaps, the biggest API change since 1.0

> Compiled on 2 December 2026 from the `VK_EXT_descriptor_heap` proposal and specification (Vulkan-Docs at 1.4.369), Khronos and NVIDIA posts, and driver and translation-layer release notes. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

- **What it is:** `VK_EXT_descriptor_heap` (spec 1.4.340, 23 January 2026) throws out descriptor sets, set layouts, pools, pipeline layouts, push descriptors and descriptor buffers, and replaces them with two blocks of ordinary GPU memory: a **sampler heap** and a **resource heap** **[doc]**.
- **Why it matters:** it matches how GPUs actually read descriptors, it maps almost one-to-one onto Direct3D 12's resource binding (so vkd3d-proton stops emulating), and it removes most of the CPU work of binding **[doc]**.
- **Old shaders keep working:** a mapping table at pipeline creation points each old `set`/`binding` at heap slots, push data or device addresses; no recompiling is needed to start **[doc]**.
- **Where it runs today:** NVIDIA's R595 drivers and later, RADV and Intel's ANV (both on by default from Mesa 26.2). DXVK 3.0 and later use it by default where available; vkd3d-proton 3.1 has it as an opt-in **[doc]**.
- **Where it does not:** no Adreno 830 driver, stock or Turnip release, offers it **[doc]**. On the Fold 7 the translation layers use the older binding paths ([section 8](#8-what-it-means-for-the-fold-7)).
- **It is an EXT on purpose.** Khronos says the EXT will not change, so it can ship, and a KHR version will follow after developer feedback **[vendor]**.

## 1. The problem it solves

Vulkan 1.0 bound resources through **descriptor sets**: opaque objects allocated from pools, written with update calls, described by set layouts, gathered into pipeline layouts and bound per draw **[doc]**. Over ten years extensions piled on top: descriptor indexing ("bindless"), update templates, push descriptors, inline uniform blocks, mutable descriptor types and finally **descriptor buffers** (2022), which let apps write descriptors into buffers themselves **[doc]**.

The heap proposal lists what was still wrong after descriptor buffers **[doc]**:

- Buffer views were gone, but **image views** still had to be created and kept alive just to make a descriptor.
- There were **several ways to give shaders constant data** (push constants, uniform buffers, inline uniform blocks, buffer addresses) with no portable answer to which is fastest.
- Descriptor buffers were built as an incremental change to the set model, needed several other descriptor extensions alongside, and **did not win wide industry backing**, which left portability problems **[vendor]**.

Khronos's own summary is that descriptor buffers had "the core of something important" but needed a rethink **[vendor]**.

## 2. The model in one page

**Two heaps.** One heap holds samplers; the other holds everything else (images, buffers, texel buffers, acceleration structures, tensors). Having exactly two, instead of "generic" descriptor buffers, means code needs no query to know where a descriptor lives **[doc]**.

**Heaps are just memory.** The app allocates buffers for heap use and binds an address range to a command buffer with `vkCmdBindSamplerHeapEXT` and `vkCmdBindResourceHeapEXT`. Any draw or dispatch then sees those heaps **[doc]**.

**Descriptors are just bytes.** `vkWriteSamplerDescriptorsEXT` and `vkWriteResourceDescriptorsEXT` write many descriptors in one call into memory the app owns. Their sizes and alignments come from `vkGetPhysicalDeviceDescriptorSizeEXT` and the new device properties (`samplerDescriptorSize`, `imageDescriptorSize`, `bufferDescriptorSize` and their alignments) **[doc]**.

- **No `VkImageView` or `VkSampler` objects are needed:** the write call takes their create information directly **[doc]**.
- Writes are **batched** on purpose: virtualised drivers (a guest talking to a host GPU) found one-at-a-time descriptor queries very slow **[doc]**.

**Reserved ranges.** Each heap has a range the driver keeps for itself (for example the descriptors its own blit shaders need, or ray-tracing scratch pointers). Its minimum size is a device property **[doc]**.

**Push data.** `vkCmdPushDataEXT` replaces push constants without a pipeline layout: one blob of bytes up to `maxPushDataSize`, readable in shaders through the usual `PushConstant` storage class. It invalidates, and is invalidated by, the old push-constant and push-descriptor commands **[doc]**.

**Device properties** worth knowing **[doc]**: heap alignments and maximum sizes, the three descriptor sizes, `maxPushDataSize`, `maxDescriptorHeapEmbeddedSamplers`, `samplerYcbcrConversionCount`, and whether heaps can be sparse or protected.

**How it compares with D3D12.** The name is deliberate and the model was designed so D3D12-style code can drive it directly, but Vulkan's heaps are more flexible: a D3D12 heap is an object whose insides the runtime hides, while a Vulkan heap is memory the app can copy, stream or build on the GPU with ordinary commands **[doc]**.

## 3. Shaders: two ways in

**Way 1: keep your shaders.** Existing SPIR-V with `DescriptorSet` and `Binding` decorations works unchanged. At pipeline (or shader-object) creation, `VkDescriptorSetAndBindingMappingEXT` entries say where each binding's descriptor is: a constant offset in a heap, an index read from push data, or a device address **[doc]**. Combined image-samplers, immutable samplers ("embedded samplers"), push constants and push descriptors all have mapping rules. Pipelines can then be created with a null pipeline layout **[doc]**.

**Way 2: index the heaps directly.** A new SPIR-V extension, `SPV_EXT_descriptor_heap`, adds built-in variables that point at each heap and give each descriptor's size; with `SPV_KHR_untyped_pointers` a shader indexes the heap like an array **[doc]**. This is how HLSL Shader Model 6.6's `ResourceDescriptorHeap` and `SamplerDescriptorHeap` map to Vulkan, with the implementation picking the right heap from the type being accessed **[doc]**. Every resource type now has a defined size in SPIR-V (for example, an `OpTypeImage` is `imageDescriptorSize` bytes, aligned to `imageDescriptorAlignment`) **[doc]**.

**Languages and tools** **[doc]**:

- **GLSL:** `GL_EXT_descriptor_heap` in glslang 16.3 (Vulkan SDK 1.4.350) **[report]**.
- **Slang:** produces the u64-load pattern for acceleration structures in heaps; open issues in June 2026 asked for a "unified stride" option and for `ResourceDescriptorHeap`/`SamplerDescriptorHeap` support.
- **Validation:** CPU-side checks from SDK 1.4.341 (February 2026); GPU-assisted checks were promised for a later SDK.
- **RenderDoc** and other tools follow the SDK; no heap-specific statement was found **[lead]**.

## 4. Interactions

The proposal covers, among others **[doc]**:

- **Secondary command buffers:** heaps can be inherited (RADV implements this).
- **Device-generated commands:** a push-data token replaces push-constant tokens; RADV supports DGC with heaps.
- **Graphics pipeline libraries:** mapping information is carried into libraries.
- **Shader objects:** a lot of state gets baked in when shader objects use bindings; the proposal explains why.
- **YCbCr samplers and fragment-density-map subsampled images:** special rules, and a limit on how many YCbCr samplers can be embedded.
- **Capture and replay** of samplers, images, device addresses and tensors, for tools like RenderDoc and GFXReconstruct.
- **Custom border colours** must be registered explicitly.

## 5. Who ships it, and how well

| Implementation | Status | Source |
|---|---|---|
| NVIDIA (Linux and Windows) | First to ship, in the R595 drivers (595.45.04 beta on Linux). DXVK needs **595.84 or newer**, because older drivers regressed | **[doc]** |
| RADV (AMD, Mesa) | Merged for Mesa 26.1 behind `RADV_EXPERIMENTAL=heap`; **on by default in Mesa 26.2** (August 2026) | **[doc]** |
| ANV (Intel, Mesa) | Heap support landed in 2026, on by default from Mesa 26.2 (commit `247afa047e`); Mesa 26.3 fixed a Genshin Impact regression on the heap path | **[doc]** |
| AMD Windows driver | Has it, but DXVK 3.2 turns it off there because of reported problems | **[doc]** |
| Qualcomm (Adreno 830) | Not in the One UI 9 driver's 171-extension list, which does list `VK_EXT_descriptor_buffer` | **[doc]** |
| Turnip (Adreno, Mesa) | Not listed in Mesa 26.0–26.3 release notes | **[doc]** |
| Others (Arm, Samsung, Imagination, Apple layers) | Nothing found | **[lead]** |

**Known driver problems** **[report]**:

- NVIDIA 610.74: any shader access to an acceleration structure stored in the resource heap lost the device, from both GLSL and Slang shaders (July–August 2026); mapping it through the binding table worked.
- vkd3d-proton kept heaps opt-in in 3.1 because of "several NVIDIA bugs"; a black screen with NVIDIA 595.44.02 was tracked in March 2026 **[doc]**.

## 6. Translation layers: why Valve cares

Direct3D 12 binds resources through descriptor heaps and root signatures. Without this extension vkd3d-proton builds D3D12's heaps out of descriptor indexing: its README makes "at least 1000000 UpdateAfterBind descriptors" for every type except uniform buffers a hard requirement, and highly recommends mutable descriptor types and descriptor buffers **[doc]**. Valve's Samuel Pitoiset wrote RADV's support, and the work was tested against both DXVK and vkd3d-proton **[doc]**.

- **DXVK 3.0** (25 June 2026) uses descriptor heaps by default where supported and logs `Binding model: Descriptor heap`. Compared with its descriptor-buffer path (added in 2.7, now deprecated and to be removed), heaps give roughly the same CPU-bound speed and a smaller GPU-bound penalty on NVIDIA **[doc]**.
- **DXVK 3.2** (November 2026) disabled heaps on AMD's Windows driver and warns this "considerably" costs CPU-bound performance on RDNA3/4, which shows how much the heap path saves over the fallback there **[doc]** **[inferred]**.
- **vkd3d-proton 3.1** (October 2026) supports heaps (`VKD3D_CONFIG=descriptor_heap`), battle-tested on NVIDIA for months; its author said it would become the default on the main branch shortly after, and that old paths stay until heaps are solid everywhere **[doc]**.

## 7. How to use it well (developer notes)

From the proposal and driver notes **[doc]**, with the reasoning marked **[inferred]**:

1. **Write descriptors in batches** into a CPU-visible staging area, then copy or bind. Single writes are slow on virtualised drivers.
2. **Keep the reserved range free.** Bind heaps with at least the driver's minimum reserved range; it is where the driver puts its own descriptors.
3. **Use push data for per-draw indices** into the heaps, not per-draw heap rebinds. Rebinding heaps is a heavier operation on some hardware **[inferred]** (D3D12 has the same advice for `SetDescriptorHeaps`).
4. **Mapping old shaders is the fast way in.** Start with `VkDescriptorSetAndBindingMappingEXT` and the existing SPIR-V; move hot shaders to direct heap indexing later.
5. **A unified stride is a convenience, not a requirement.** Many engines size every resource slot as the maximum of the image and buffer descriptor sizes so one index works for any type (the Slang feature request does exactly that). It wastes some heap space where the sizes differ **[inferred]**.
6. **Turn on validation:** heaps remove the driver's knowledge of what a descriptor should be, so an out-of-range index is easier to write and harder to see. The proposal discusses this trade-off in its issues section **[doc]**.

## 8. What it means for the Fold 7

1. **No heaps on the phone.** The Fold 7's stock Qualcomm drivers do not offer the extension **[doc]**, and Turnip releases do not list it **[doc]**.
2. **DXVK falls back.** DXVK 3.x picks heaps only when present. Without them it uses its older paths; descriptor buffers (which Qualcomm does expose) are deprecated in DXVK and will be removed in a future release **[doc]**. So on the phone DXVK 3.x most likely runs its classic set-based binding **[inferred]**.
3. **vkd3d-proton already picks a Qualcomm-friendly path:** version 3.0 prefers push descriptors over buffer device addresses on Qualcomm GPUs "for speed" **[doc]**.
4. **The CPU is the scarce resource** in GTA V under FEX on this phone ([FPS report 04](../fps/04-gta-v-in-gamenative.md)). Binding work that heaps would remove runs on that CPU. If Turnip ever gains heaps, DX12 games (GTA V Enhanced) are the most likely to benefit **[inferred]**. Nothing has been measured, and no Turnip heap work was found **[lead]**.
5. **Nothing to do now.** There is no setting to change; watch Mesa release notes for `VK_EXT_descriptor_heap on Turnip` ([file 11](11-what-it-means-for-the-fold-7.md), watch list).

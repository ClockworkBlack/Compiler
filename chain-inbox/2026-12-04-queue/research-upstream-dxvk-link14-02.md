# research/upstream-dxvk, link 14 (part 2): DXVK's allocator, memory types, images, sparse pages, staging, and the dxbc-spirv shader compiler

> **Slice:** `research-upstream-dxvk-link14-02` · **Prefix:** `ZB` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 7 data lines (as staged: 10 of 24)

These sections give the detail under D14.14 (memory), D14.4 (driver-specific code) and D14.20 (dxbc-spirv). Read again in DXVK master (736e80b), the per-driver shader options split the phone's two drivers cleanly: Qualcomm's driver gets large immediate constant buffers (over 64 bytes) moved into uniform buffers read from slot 14, Turnip keeps them as constant arrays; both get exact float-to-int lowering (everything but RADV); and on both, Direct3D 9's `0 × ∞` rule is emulated the fast way, since neither is on DXVK's "mulz" list. Nothing in these sections contradicts the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. The allocator's building blocks | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 1 | ZBD1, ZBD2 | D14.14 |
| 2. Picking memory types | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 2 | ZBD3 | D14.6, D14.30 |
| 3. Renaming, relocation and stable addresses | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 3 | ZBD4 | — |
| 5. Images: layouts, views and usage | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 5 | ZBD5, ZBD6 | — |
| 6. Sparse (tiled) resources | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 6 | ZBD7 | D14.10 |
| 7. Staging and uploads | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 7 | ZBD8 | D14.41 |
| 8. Shared resources and interop | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 8 | ZBD9 | — |
| 9. Reading the HUD's memory items | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 9 | ZBD10 | D14.36 |
| The short version | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), "The short version" | ZBD11 | D14.4, D14.19, D14.20 |
| 1. A short history of DXVK's shader compilers | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 1 | ZBD11 | D14.20, D14.21 |
| 2. dxbc-spirv in one page | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 2 | ZBD12 | D14.20 |
| 2.1 The legalisation pipeline, in order | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 2.1 | ZBD13 | — |
| 3.1 Creating a shader (D3D11 example) | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.1 | ZBD14, ZBD15 | D14.4 |
| 3.2 Converting on a worker: DxvkIrShader::convertIr() | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.2 | ZBD16 | D14.20 |
| 3.3 Per-pipeline code: getCode(bindings, linkage) | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.3 | ZBD17 | — |
| 3.4 Device-level compile options | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.4 | ZBD18, ZBD19 | D14.4 |
| 3.5 D3D11 slot mapping | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.5 | ZBD20 | — |
| 5. Dumping and inspecting shaders | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 5 | ZBD21 | — |
| 6. Correctness rules worth knowing | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 6 | ZBD22, ZBD23 | — |
| 7. Built-in shaders | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 7 | ZBD24 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZBD4 | DXVK implements Direct3D 11 `MAP_WRITE_DISCARD` and Direct3D 9 `D3DLOCK_DISCARD` by renaming: `DxvkBuffer::allocateStorage()` makes new backing storage and `invalidateBuffer()` swaps it in, the old one living until the GPU passes it. Defragmentation relocates resources by GPU copies recorded on the CS thread; persistently mapped, interop-addressed or descriptor-heap resources are pinned (`enableStableAddress()`, `lockResourceGpuAddress()`). | [doc] | report | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), section 3 | link 14; on the phone relocation is the only memory compaction DXVK does (no eviction, D14.14) |
| ZBD13 | dxbc-spirv's `legalizeIr()` runs, in order: structured control flow and SSA construction; min-precision lowering (to 16-bit if the device has 16-bit arithmetic, else 32-bit); scalarisation; scratch (indexable-temp) cleanup, "because drivers often have trouble with them"; type and resource-type propagation; arithmetic lowering; an optimisation loop (constant folding, CSE, CFG cleanup) with derivative hoisting; late lowering; and a final sync pass (ROV locks, optional extra barriers). | [doc] | report | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 2.1 | link 14; the scratch cleanup matters on Adreno, where indexable temps spill (D12.46's Turnip spilling is the same class of cost) |
| ZBD15 | In DXVK 3.x shader creation on the game's thread only hashes, deduplicates and checks the disk cache; on a miss a converter holding a copy of the bytecode is wrapped in a `DxvkIrShader` and handed to the pipeline manager; Direct3D 9 does the same through the `sm3` front end, with `fastFloatEmulation`, `isSWVP` and `forceDynamicTextureType` options. | [doc] | report | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.1 | link 14; refines D14.20 ("translation off the game's thread") |
| ZBD16 | `DxvkIrShader::convertIr()` runs on the first consumer (normally a `dxvk-shader-*` worker): optional dump, front-end conversion (or a pass-through geometry shader for stream output without one), DXVK's built-in lowering, optional stream-output and `d3d11.disableMsaa` passes, `legalizeIr()`, DXVK's own `DxvkIrLowerBindingModelPass` (bindings, metadata, pipeline layout, a spec-data buffer binding), then serialisation; the bytecode copy is then freed. | [doc] | report | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.2 | link 14 |
| ZBD17 | DXVK 3.x emits final SPIR-V per pipeline in `getCode(bindings, linkage)`: it deserialises the IR and runs a `LowerIoPass` that fixes inter-stage I/O, swizzles render-target outputs, matches the geometry-shader input to the topology and, on the library path, lowers specialization constants to a uniform buffer. | [doc] | report | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 3.3 | link 14; ties to YXD3 (slice link4): the spec-data buffer is made here |
| ZBD22 | DXVK master (736e80b) `d3d9_options.cpp`: `d3d9.floatEmulation` Auto picks Strict only on drivers with native "mulz" (RADV, NVK, AMDVLK 2.0.316+, NVIDIA 565.57.1+), otherwise the fast emulation; `d3d9.useFP16` defaults to False, and on Auto is used only without mulz. Turnip and Qualcomm's driver are not on the list. | [doc] | src | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 6 | link 14; Direct3D 9 games on either Adreno driver get the approximate `0 × ∞ = 0` path |
| ZBD24 | DXVK 3.x builds its helper shaders (copies, blits, clears, resolves, format conversions) at run time with dxbc-spirv's IR builder (`dxvk_shader_builtin.cpp`); GLSL remains for compute mip generation (RADV), the presentation blitter and cursor, the HUD, and Direct3D 9's fixed-function ubershaders and video converters. | [doc] | report | [upstream-dxvk/06](../../research/upstream-dxvk/06-shader-compilation-dxbc-spirv.md), section 7 | link 14 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| ZBO1 | Whether the phone's two drivers list `VK_KHR_unified_image_layouts`, and their `minStorageBufferOffsetAlignment`. | Read both in a Vulkan capability report of each driver (O14.1's report), or in FauxVkDB's A830 lists. | phone, adb; or reading | How many layout barriers DXVK 3.x issues on each driver (ZBD5) and which buffer path its shaders take (ZBD19) |

## Corrections found

None.

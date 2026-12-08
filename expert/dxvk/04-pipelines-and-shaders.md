# Pipelines and shaders: how a D3D shader becomes a Vulkan pipeline, and when that stalls

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** a game stutters the first time it draws something; the HUD says "Compiling shaders..."; the log says "Failed to compile pipeline", "Early compile" or "Shader cache miss"; you need to know what the shader cache in `%LOCALAPPDATA%\dxvk` holds; you are changing a pipeline state field, a shader fix-up, the binding layout or a compile option; you want to predict the pipeline path on a driver without graphics pipeline libraries.
> **Read first:** [02](02-device-context-and-cs-thread.md) (the CS thread, `DxvkContext`, the threads table), [09](09-vulkan-requirements-and-drivers.md) (which features decide the paths below). The shader compiler itself is [05](05-dxbc-spirv-compiler.md).
> **Covers:** `src/dxvk/dxvk_shader.h`, `src/dxvk/dxvk_shader.cpp`, `src/dxvk/dxvk_shader_ir.h`, `src/dxvk/dxvk_shader_ir.cpp`, `src/dxvk/dxvk_shader_spirv.cpp`, `src/dxvk/dxvk_shader_io.cpp`, `src/dxvk/dxvk_shader_key.cpp`, `src/dxvk/dxvk_shader_cache.h`, `src/dxvk/dxvk_shader_cache.cpp`, `src/dxvk/dxvk_shader_builtin.cpp`, `src/dxvk/dxvk_graphics.h`, `src/dxvk/dxvk_graphics.cpp`, `src/dxvk/dxvk_graphics_state.h`, `src/dxvk/dxvk_compute.cpp`, `src/dxvk/dxvk_pipemanager.cpp`, `src/dxvk/dxvk_pipelayout.h`, `src/dxvk/dxvk_pipelayout.cpp`, `src/dxvk/dxvk_device.cpp` (`determineShaderOptions()`), the callers in `src/d3d11/d3d11_shader.cpp` and `src/d3d9/d3d9_shader.cpp`, and the git history of these files from 2.6 to the pin. Turnip facts are from Mesa at d6cc2dc2e495 and are marked [other].

## 1. The model in one screen

```text
app thread   CreateVertexShader ─► D3D11CommonShader ─► DxvkDevice::createCachedShader(name, createInfo)
                                     │ hit: DxvkIrShader from the disk cache (IR already converted)
                                     │ miss: DxvkIrShader wrapping a D3D11ShaderConverter (DXBC kept, not yet converted)
                                     └─► DxvkDevice::registerShader ─► worker job, priority Normal:
                                            DxvkShaderPipelineLibrary::compilePipeline
                                              = DXBC→IR→passes (once) + SPIR-V + a one-stage VkPipeline library
app thread   VSSetShader ─► needsCompile()? ─► requestCompileShader: same job again, priority High
CS thread    draw ─► updateGraphicsPipelineState ─► DxvkGraphicsPipeline::getPipelineHandle(state)
               found in the variant table ─► bind (lock-free read)
               new state, GPL usable ─► fast-link: VI library + VS library + FS library + FO library  (cheap)
                                       └─► worker job, priority Low: full optimised pipeline, swapped in later
               new state, GPL not usable ─► full optimised pipeline compiled HERE, on the CS thread  (stutter)
```

- A **shader** (`DxvkShader`) is the API object: metadata, a binding layout, and code that can be turned into SPIR-V for a given *linkage* (`DxvkShaderLinkage`). Its usual kind, `DxvkIrShader`, keeps dxbc-spirv IR in serialised form and generates SPIR-V each time a pipeline needs it.
- A **pipeline library** (`DxvkShaderPipelineLibrary`) is one VS (with any TCS/TES/GS), one FS, or one CS compiled to a Vulkan library with as much state dynamic as the driver allows. The object is created for every registered shader (`DxvkPipelineManager::registerShader()`), but its Vulkan library is built only when `DxvkDevice::canUseGraphicsPipelineLibrary()` is true (`DxvkShaderPipelineLibrary::canCreatePipelineLibrary()`); without GPL its worker job only converts the shader.
- A **graphics pipeline** (`DxvkGraphicsPipeline`) is one set of shaders. Its *instances* are keyed by the full state vector `DxvkGraphicsPipelineStateInfo`. Each instance has a base handle (fast-linked) and a fast handle (optimised), and the draw uses the optimised one as soon as it exists.
- The **shader cache** stores converted IR, metadata and layout, never SPIR-V and never Vulkan pipelines. Vulkan pipeline caching is left to the driver: DXVK passes `VK_NULL_HANDLE` as the pipeline cache everywhere.
- Without GPL there is no background pipeline work at all. The state cache that used to provide it was removed in 2.7 (`57d5a1e4`).

## 2. Map

| File | What lives there | Start at |
|---|---|---|
| `src/dxvk/dxvk_shader.h` | `DxvkShader` (abstract), `DxvkShaderMetadata`, `DxvkShaderLinkage`, `DxvkShaderOptions` with `DxvkShaderCompileFlag` and `DxvkShaderSpirvFlag`, `DxvkShaderPipelineLibrary` | `class DxvkShader` |
| `src/dxvk/dxvk_shader.cpp` | Library compilation: `compileVertexShaderPipeline()`, `compileFragmentShaderPipeline()`, `compileComputeShaderPipeline()`, module identifiers, `canCreatePipelineLibrary()` | `DxvkShaderPipelineLibrary::compileShaderPipelineLocked` |
| `src/dxvk/dxvk_shader_ir.cpp` | `DxvkIrShader`: lazy conversion, the pass options, the DXVK-specific binding lowering pass, SPIR-V generation per linkage | `DxvkIrShader::convertShader`, `DxvkIrShader::getCode` |
| `src/dxvk/dxvk_shader_spirv.cpp` | `DxvkSpirvShader`: precompiled SPIR-V (D3D9 fixed function, video, swap chain blits) patched in place | `DxvkSpirvShader::getCode` |
| `src/dxvk/dxvk_shader_io.cpp` | Stage interface records and `checkStageCompatibility()` | `DxvkShaderIo::checkStageCompatibility` |
| `src/dxvk/dxvk_shader_key.cpp` | `DxvkShaderHash`: the shader's name, such as `vs.<32 hex digits>` | `DxvkShaderHash::toString` |
| `src/dxvk/dxvk_shader_cache.cpp` | The on-disk IR cache: `.dxvk.lut` and `.dxvk.bin` | `DxvkShaderCache::lookupShader` |
| `src/dxvk/dxvk_shader_builtin.cpp` | Builder for DXVK's own meta shaders in dxbc-spirv IR | `DxvkBuiltInShader::buildShader` |
| `src/dxvk/dxvk_graphics.cpp` | Graphics pipeline instances, fast-link checks, optimised compile, VI and FO libraries | `DxvkGraphicsPipeline::getPipelineHandle` |
| `src/dxvk/dxvk_graphics_state.h` | The packed state vector, `DxvkScInfo`, `DxvkPipelineVariantTable` | `struct DxvkGraphicsPipelineStateInfo` |
| `src/dxvk/dxvk_compute.cpp` | Compute pipelines | `DxvkComputePipeline::getPipelineHandle` |
| `src/dxvk/dxvk_pipemanager.cpp` | Object maps, worker threads and their priorities | `DxvkPipelineWorkers::startWorkers` |
| `src/dxvk/dxvk_pipelayout.cpp` | Set and push-data layout for Independent, Merged and BuiltIn layouts | `DxvkPipelineBindings::DxvkPipelineBindings` |
| `src/dxvk/shaders/` | The GLSL shaders still built at compile time (present, cursor, mip generation, the dummy fragment shader; the HUD's are in `src/dxvk/hud/shaders/`) | `src/dxvk/meson.build` |
| `src/spirv/` | `SpirvCodeBuffer`, the word buffer used for SPIR-V patching | `src/spirv/spirv_code_buffer.h` |

## 3. What a shader is at the pin

`DxvkShader` (`src/dxvk/dxvk_shader.h`) is reference-counted and has a global cookie (`getCookie()`) used as its hash in pipeline keys. Its interface:

- `getShaderMetadata()`: stage, `DxvkShaderFlags` (for example `ExportsPosition`, `HasSampleRateShading`, `ExportsSampleMask`, `SemanticIo`), `specConstantMask`, input and output records (`DxvkShaderIo`), topologies, `flatShadingInputs`, `rasterizedStream`, `patchVertexCount`, transform feedback strides. `metadata()` caches it in `m_metadata` on first call.
- `getLayout()`: a `DxvkPipelineLayoutBuilder` with the shader's bindings, push-data blocks, sampler heap use and spec-data binding.
- `compile()`: do the expensive part now.
- `getCode(bindings, linkage)`: SPIR-V for a binding map and a linkage. `nullptr` linkage means "stand-alone library".

There are two implementations:

| Class | Holds | Used by |
|---|---|---|
| `DxvkIrShader` (`dxvk_shader_ir.cpp`) | a `DxvkIrShaderConverter` until conversion, then the serialised IR in `m_ir` | every D3D11 and D3D9 shader (`D3D11ShaderConverter`, `D3D9ShaderConverter`, `D3D9SWVPShaderGenerator`) |
| `DxvkSpirvShader` (`dxvk_shader_spirv.cpp`) | a SPIR-V blob compiled from GLSL at build time | D3D9 fixed-function shaders (`d3d9_fixed_function.cpp`), D3D11 video blits (`d3d11_video.cpp`), the D3D11 swap chain (`d3d11_swapchain.cpp`) |

**Lazy conversion.** `DxvkIrShader::convertIr()` runs once, under `m_mutex`, with a double-checked `m_convertedIr`. It calls the front end's `convertShader()`, applies transform feedback and MSAA demotion through `LowerIoPass`, runs `dxbc_spv::ir::legalizeIr()` with options built from `DxvkShaderOptions`, then `DxvkIrLowerBindingModelPass`, which produces the final metadata and layout. The IR is then serialised (`serializeIr()`) and the converter, which holds a copy of the DXBC, is released. Why: an IR shader is cheap to keep and cheap to relink, and the DXBC is no longer needed. When anything asks for metadata, layout or code before the worker got to it, the calling thread converts it itself, and with `DXVK_LOG_LEVEL=debug` the log says `<name>: Early compile: getShaderMetadata()` (or `getLayout()`, `getCode()`).

**SPIR-V is generated per use, not stored.** `DxvkIrShader::getCode()` deserialises the IR into a fresh `dxbc_spv::ir::Builder` every time, applies the linkage fix-ups (section 9), sets the SPIR-V options and runs `dxbc_spv::spirv::SpirvBuilder`. A shader used in three pipelines is lowered to SPIR-V three times. Why: the fix-ups depend on the other stages and the state, so there is no single SPIR-V to store.

**Shader options.** `DxvkDevice::determineShaderOptions()` (`dxvk_device.cpp`) fills one `DxvkShaderOptions` per device. The front ends copy it and add their own flags: `D3D11Device::GetShaderOptions()` adds `DisableMsaa` (`d3d11.disableMsaa`), `InsertSharedMemoryBarriers` (`d3d11.forceComputeLdsBarriers`), `InsertResourceBarriers` (`d3d11.forceComputeUavBarriers`) and `EnableSampleRateShading` (`d3d11.forceSampleRateShading`); `D3D9DeviceEx::InitShaderOptions()` always sets `SemanticIo`, sets `EnableSampleRateShading` from `d3d9.forceSampleRateShading` and clears `Supports16BitArithmetic` unless `d3d9.useFP16`. The device-level decisions:

| Flag | Set when | On upstream Turnip [other] |
|---|---|---|
| `Supports16BitArithmetic` | `shaderFloat16` | set |
| `SupportsSubDwordPushData` | `storagePushConstant16` and `storagePushConstant8` | set |
| `TypedR32LoadRequiresFormat` | R32 formats lack `VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT` | not set (`tu_formats.cc` reports it) [inferred] |
| `LowerSinCos` | Intel drivers before Xe3, or `dxvk.lowerSinCos` | not set |
| `LowerFtoI`, `LowerF32toF16` | every driver except RADV | set |
| `LowerInBoundsCbvToBda` | RADV and AMD drivers | not set |
| `LowerItoF` | Nvidia proprietary before 580 | not set |
| `LowerConstantArrays` | every driver except RADV, NVK, Turnip, Honeykrisp, llvmpipe and ANV | not set |
| `ZeroScratchMemory` (SPIR-V flag) | `dxvk.zeroShaderScratchMemory` | per game |
| float-control flags | the `VkPhysicalDeviceVulkan12Properties` float-control bits | RTE32, flush32, independence ALL, so the float-control path is on |

`minStorageBufferAlignment` comes from `minStorageBufferOffsetAlignment`; with Turnip's 4 bytes [other] raw and structured buffers stay storage buffers, and typed UAV atomics use raw buffers (section 5 of [05](05-dxbc-spirv-compiler.md)).

**Built-in shaders.** Since February 2026 DXVK's copy, clear, blit and resolve meta shaders are built at run time in dxbc-spirv IR through `DxvkBuiltInShader` (`dxvk_shader_builtin.cpp`, helpers added in `756c3246`, clears ported in `0053d70d`, blits `ce6520f6`, resolves `a2e49fb7`, copies `aa451e69`, `b385bfec`, `e1c0abbd`, `487f16a7`). `buildShader()` runs only scalarisation, CSE and dead-code removal, and gives the SPIR-V builder no float-control options ("these should generally not be necessary"). What is still GLSL: the present and cursor shaders, the mip-generation compute shader (`dxvk_meta_mipgen.cpp` loads `dxvk_mipgen`), the HUD's shaders and `dxvk_dummy_frag` (`src/dxvk/meson.build`). Built-in pipelines use `DxvkPipelineLayoutType::BuiltIn`, a hard-coded push-data layout.

## 4. The shader cache (`dxvk_shader_cache.cpp`)

**What it stores.** For each `DxvkIrShader`: the serialised IR, the metadata (`writeShaderMetadata()`) and the binding layout including spec-data bindings (`writeShaderLayout()`, spec data added in `bb6ccbeb`). On a hit, `loadCachedShaderLocked()` builds a `DxvkIrShader` that is already converted, so the DXBC parser and all IR passes are skipped. SPIR-V generation and the driver's compile still happen, and the driver's own cache decides how long those take.

**Files and path.** `DxvkShaderCache::getDefaultFilePaths()`: the directory is `DXVK_SHADER_CACHE_PATH`, else `%LOCALAPPDATA%` (Windows builds only), else `$XDG_CACHE_HOME`, else `$HOME/.cache`, each with `dxvk` appended unless the variable was given. The file base name is a 16-digit hexadecimal FNV-1a hash of the executable path from its last path separator on, and the files are `<hash>.dxvk.lut` (look-up table) and `<hash>.dxvk.bin` (data). The README says `$HOME/.cache` or `$XDG_CACHE_HOME`; the code appends `dxvk` to both.

The comment above the hash says "including the containing directory", but `exePath.find_last_of(env::PlatformDirSlash, pathStart)` searches at or before `pathStart`, which is the separator itself, so it returns the same position. The hash therefore covers only `\name.exe` [inferred: the same two calls on `C:\Games\GTAV\GTA5.exe` return the same index in a standalone test]. Every game whose executable has the same name shares one pair of files. Entries do not collide, because the key includes the shader hash, but the files grow together and two such processes cannot hold them at once (next paragraph).

**Opening.** `tryInitializeLocked()` opens both files read-write with `util::FileFlag::Exclusive` (on Windows a share mode of 0 in `CreateFileW`, `util_file.cpp`). If that fails, or the header does not parse, or the header's version string differs from `DXVK_VERSION`, `openWriteOnlyLocked()` truncates both files and writes a new header (magic `DXVK`, then the version string). If even that fails the cache is disabled. So: a second process using the same files gets no cache at all [inferred], and any DXVK version change empties the cache, with the log line "Cache was created with DXVK version …, but current version is …. Discarding old cache."

**Key.** `LutKey` is the shader name plus `DxvkIrShaderCreateInfo`: `DxvkShaderOptions` compared with `memcmp`, `flatShadingInputs`, `rasterizedStream` and the transform feedback entries. The name is `DxvkShaderHash::toString()`: stage prefix (`vs`, `tcs`, `tes`, `gs`, `fs`, `cs`) and 32 hexadecimal digits folded from the bytecode hash. Because the options include the device-derived flags of section 3, a driver update that changes a feature bit makes every old entry a miss; the old entries are never removed, since the files only grow by appending [inferred: there is no pruning code].

**Corruption.** Each entry carries an FNV-1a checksum of the IR. On a failed read or checksum mismatch, `lookupShader()` logs "Failed to load cached shader", clears the table and truncates both files (`a5250d4a` added the clear of the table; before it, only the files were reset).

**Writing.** `addShader()` queues the shader to a writer thread named `dxvk-cache`, started on first use. `runWriter()` collects shaders in a local queue of 32 and only writes and flushes when that queue is full or at shutdown. A timeout that would have flushed earlier (`9fbbc689`) was reverted in `788b37e1` because "We unfortunately have to expect DLLs to get unloaded while our internal threads are still running". So a process that is killed loses up to 31 converted shaders plus whatever was still queued [inferred]. On Android, where the system kills background apps, that is the normal way a session ends [inferred].

**Lifetime.** One instance per process (`getInstance()`, global singleton since `4614431d`, creation reworked in `1197650e`), shared by all devices, freed with the last reference. The device takes it in its constructor only if `DXVK_SHADER_CACHE` is not `0` **and** `DXVK_SHADER_DUMP_PATH` is empty.

**What it replaced.** The state cache (`dxvk_state_cache.cpp`, a `.dxvk-cache` file of pipeline state vectors replayed at start-up by worker threads) was removed in `57d5a1e4` (2.7): "nowadays just isn't really needed anymore since everyone (bar some unsupported Android drivers) supports GPL". The IR cache arrived with dxbc-spirv in 3.0 (`0bdba365`, D3D11 use `bd20ebe9`). The two cache different things: the old one remembered which pipelines to build, the new one skips shader translation.

## 5. Pipeline layouts and the binding model (`dxvk_pipelayout.*`)

**Three layout types** (`DxvkPipelineLayoutType`):

| Type | Used for | Sets (`DxvkDescriptorSets`) |
|---|---|---|
| `Independent` | GPL libraries and fast-linked base pipelines | `GpIndependentFsResources` = 0, `GpIndependentVsResources` = 1, then the spec-data set; created with `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` |
| `Merged` | optimised graphics pipelines and all compute pipelines | graphics: `GpViews` = 0, `GpBuffers` = 1 (uniform buffers apart because "We can reasonably expect uniform buffers to be rebound more often"); compute: `CpResources` = 0 only; empty sets are dropped |
| `BuiltIn` | DXVK's meta pipelines | fixed push-data layout |

If the layout uses the global sampler heap (`DxvkPipelineLayoutFlag::UsesSamplerHeap`), the sampler set is put in front at index 0 and all resource sets move up by one (`baseSetIndex` in `buildDescriptorSetLayouts()`). Samplers are not per-draw descriptors: `DxvkIrLowerBindingModelPass::rewriteSamplers()` turns each sampler into an index into that heap, read from push data (packed as 16-bit values when `SupportsSubDwordPushData` is set).

**Which layouts a pipeline gets.** `DxvkPipelineBindings` builds an Independent layout when the stages include graphics and GPL is usable, and a Merged layout when the layout is complete (both VS and FS, or compute). `DxvkShaderPipelineLibrary::compileShaders()` merges the layouts of its shaders with `DxvkPipelineLayoutBuilder::addLayout()`; `DxvkGraphicsPipeline::buildPipelineLayout()` merges all five stages. A context switch between base and optimised pipelines changes the layout type, so `updateGraphicsPipelineState()` (`dxvk_context.cpp`) re-dirties every graphics descriptor and the spec-data block when `getActivePipelineLayoutType()` changes.

**Push data.** Limits in `src/dxvk/dxvk_limits.h`: `MaxTotalPushDataSize` 256 bytes, `MaxSharedPushDataSize` 32, `MaxPerStagePushDataSize` 40, `MaxReservedPushDataSize` 16. The first 32 bytes are shared by all graphics stages; per-stage blocks follow. In an Independent layout every stage's block is reserved at its maximum size, "we don't know in advance how the other stages are going to use their push constants"; in a Merged layout the blocks are packed. `DxvkShaderResourceMapping::mapPushData()` (`dxvk_shader_ir.cpp`) must place blocks exactly as the lowering pass assumed ("Must be consistent with the lowering pass"). `398c9509` removes push-data members a shader never reads.

**Spec-data buffer.** Independent layouts add one more set after the resource sets (`m_device->getSpecDataSetLayout()`): a uniform buffer on the legacy path, an inline uniform block with descriptor buffers, a heap range with descriptor heaps (`DxvkPipelineManager::createSpecDataSetLayout()`, `DxvkPipelineLayout::computeSpecDataSetLayout()`). `DxvkIrShader::SpecDataSet` is 7, "Arbitrarily chosen number", and is remapped to the real index by the binding map. Section 8 says why it exists.

**Where descriptors come from.** `DxvkDescriptorSetLayout` builds the Vulkan object for the active model: `initSetLayout()` (legacy sets from pools), `initDescriptorBufferUpdate()` (`VK_EXT_descriptor_buffer`), `initDescriptorHeapLayout()` (`VK_EXT_descriptor_heap`). The model is chosen once per device (`DxvkDevice::logBindingModel()` logs "Binding model: Legacy", "Descriptor buffer" or "Descriptor heap"); [09](09-vulkan-requirements-and-drivers.md#10-the-owners-phone) gives Legacy for upstream Turnip. With the heap, pipelines get `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT` and shader modules carry a `VkShaderDescriptorSetAndBindingMappingInfoEXT` (`DxvkShaderStageInfo`). Recording and allocating descriptors is in [03](03-memory-and-resources.md).

## 6. Graphics pipelines: state, instances, libraries

**The state vector.** `DxvkGraphicsPipelineStateInfo` (`dxvk_graphics_state.h`) is a packed, 32-byte-aligned struct compared with `bit::bcmpeq` and hashed with FNV-1a over all its bytes: input assembly, input layout, rasteriser, multisample, output merger, render-target formats, spec constants (`DxvkScInfo`, 20 words), per-target swizzles and blend, 32 vertex attributes and 32 bindings. Every byte counts, so a field left uninitialised or a padding byte that differs creates a new pipeline variant [inferred from the byte comparison].

**Instances.** `DxvkGraphicsPipeline::m_pipelines` is a `DxvkPipelineVariantTable` (`e40ba5f8`, `7f0c71c2`): lock-free look-up, with a linear scan while fewer than 4 top-level slots are used and there are no sub-tables, and a 32-way hash trie otherwise; insertion uses compare-and-swap. Writers still serialise on `m_mutex` in `getPipelineHandle()`, so look-ups from the CS thread never block on a compiling worker.

**What `getPipelineHandle()` does for a new state** (`dxvk_graphics.cpp`):

1. `validatePipelineState(state, true)`: tessellation and patch topology agree, topology defined, attribute and binding counts in range. An invalid state returns a null handle and the draw is skipped.
2. Under `m_mutex`, `canCreateBasePipeline(state)` (section 7), then `createInstance()`. If a base pipeline is possible, `getBasePipeline()` fast-links it. If not, or if the link fails, `getOptimizedPipeline()` compiles the full pipeline **on this thread**.
3. If no optimised handle exists yet, the pipeline and state are queued with `DxvkPipelinePriority::Low` (`compileGraphicsPipeline()`).

The draw then uses `DxvkGraphicsPipelineInstance::getHandle()`: the optimised handle if it is set, else the base handle. A worker that finishes stores the optimised handle atomically, and the next draw picks it up.

**Fast linking** (`createBasePipeline()`): four libraries are linked with `VkPipelineLibraryCreateInfoKHR` and no link-time optimisation:

| Library | Made by | Cached in | Holds |
|---|---|---|---|
| vertex input | `DxvkGraphicsPipelineVertexInputLibrary` | `DxvkPipelineManager::m_vertexInputLibraries` | input assembly, vertex input, dynamic strides when every binding has stride 0 |
| pre-rasterisation | `DxvkShaderPipelineLibrary::compileVertexShaderPipeline()` | `m_shaderLibraries` | VS (+TCS/TES/GS); dynamic viewport and scissor with count, depth bias and enable, cull mode, front face, and depth clip if EDS3 has it; `depthClampEnable` on; polygon mode FILL |
| fragment shader | `compileFragmentShaderPipeline()` | `m_shaderLibraries` | FS; dynamic depth test, write, compare, all stencil state, depth bounds if supported; dynamic sample count, mask and alpha-to-coverage only if the FS uses sample-rate shading and EDS3 has them; dynamic sample locations if usable |
| fragment output | `DxvkGraphicsPipelineFragmentOutputLibrary` | `m_fragmentOutputLibraries` | formats, blend, multisample, feedback-loop flags |

A missing fragment shader still needs a fragment library, so `getShaderCode()` substitutes `dxvk_dummy_frag`. Pipelines with rasteriser discard (the last pre-raster stage does not export position, or a GS rasterises no stream) link no fragment libraries at all (`createBasePipeline()`); `1b2d99b1` made monolithic pipelines behave the same way.

**Optimised pipelines** (`createOptimizedPipeline()`): one monolithic `vkCreateGraphicsPipelines` call with the Merged layout, real spec constants, and SPIR-V generated for this exact linkage. Dynamic state is narrower and depends on the state (`DxvkGraphicsPipelineDynamicState`): viewport, scissor, depth bias, cull mode and front face always; depth test and depth bounds only with a depth format, stencil only with a stencil aspect, blend constants only if a blend factor uses them, vertex strides only when all are 0, sample locations when used. `DxvkContext::updateGraphicsPipelineState()` must mirror this list exactly ("Must match DxvkGraphicsPipelineDynamicState behaviour exactly") and sets a much larger dynamic set for base pipelines. Optimised pipelines are keyed by `DxvkGraphicsPipelineFastInstanceKey` (shader linkage, dynamic, vertex input, pre-raster, depth-stencil, output and spec-constant state) in `m_fastPipelines`. Two threads asking for the same key compile once: the second spins on the entry's `status` until it leaves `VK_NOT_READY` (`cc418519`, "problematic on some drivers"). Before `cc418519` only one optimised variant per `DxvkGraphicsPipeline` could compile at a time, which hurt D3D9 fixed function with "hundreds of variants at once".

**Option `dxvk.enableGraphicsPipelineLibrary`** (`dxvk_options.cpp`, Tristate, default Auto). False: GPL off. True: GPL on but `compilePipeline()` returns at once, so no optimised pipelines are built in the background and draws run on fast-linked pipelines; a state that `canCreateBasePipeline()` refuses still gets an optimised pipeline, compiled on the CS thread by `createInstance()`. `dxvk.conf` warns either change "will likely result in increased stutter or degraded performance".

**Lifetime tracking** (`DxvkDevice::mustTrackPipelineLifetime()`, `dxvk.trackPipelineLifetime`, default Auto = 32-bit processes only, not on RADV): libraries are destroyed after their background compile and rebuilt from the driver's disk cache when needed, and base pipelines are destroyed once nothing uses them. It saves address space; it does not apply to 64-bit games such as GTA V [inferred].

## 7. When a draw stalls

A draw waits on a compile in exactly these places:

1. **No GPL** (`canUseGraphicsPipelineLibrary()` false: no `graphicsPipelineLibrary`, no `graphicsPipelineLibraryIndependentInterpolationDecoration`, or the option False). Every new shader-and-state combination is compiled monolithically on the CS thread, and compute pipelines are built at first dispatch because `canCreatePipelineLibrary()` also gates compute. The worker still converts the shader to IR in the background (`compileShaderPipelineLocked()` runs `compileShaders()` before it checks), so only SPIR-V generation and the driver compile land on the CS thread [inferred from that order].
2. **`canCreateBasePipeline()` is false** for this state, even with GPL. The cases, as the code checks them: polygon mode not FILL (wireframe); conservative rasterisation; a non-default line mode while drawing lines; depth clip disabled without `extendedDynamicState3DepthClipEnable`; the VS reads an input location the input layout does not provide (`9573c389`); the GS input topology needs patching; the TCS patch count differs from the draw's; the FS reads something the last pre-raster stage does not write (checked with `DxvkShaderIo::checkStageCompatibility()`); dual-source blending; flat shading with flat FS inputs; a sample-rate-shading FS with MSAA or a zero sample mask when EDS3 sample count and mask are not dynamic, or alpha-to-coverage without dynamic A2C, or with sample locations (`ba86e182`); a written render target with a non-identity swizzle (set from the view's `unpackSwizzle()` in `dxvk_context.cpp`, that is format emulation).
3. **A library is not compiled yet.** `createBasePipeline()` calls `acquirePipelineHandle()` on the VS and FS libraries, which compiles them on the calling thread if no worker has, or blocks on the library's `m_mutex` while a worker is compiling it. A shader bound right after it was created, before the worker queue reached it, costs its full compile here; `requestCompileShader()` at bind time (`D3D11CommonContext::BindShader`, `D3D9DeviceEx::BindShader`) moves it to High priority to shorten that window.
4. **Multi-stage pre-raster libraries** (VS with GS or tessellation) are created by `createGraphicsPipeline()` but deliberately not queued ("it should be compiled on demand anyway"), so they compile on the CS thread at the first draw.
5. **Early conversion**: section 3; the CS thread converts a shader whose metadata it needs first.

Fast-linking itself, and the VI and FO libraries, also run on the CS thread; they are much cheaper than a compile but are driver work per new state [inferred].

**What the workers do in the background**: standalone libraries for every created shader (Normal), the same with High priority once bound, and optimised pipelines for each new state (Low). The HUD's "Compiling shaders..." counts all three kinds (`HudCompilerActivityItem`, `PipeTasksDone` against `PipeTasksTotal`), so it appears while optimised pipelines build even when no draw is waiting.

## 8. Specialisation constants

`DxvkScInfo` holds 20 32-bit values (`MaxNumSpecConstants`), part of the state vector, set by the front ends with `DxvkContext::setSpecConstants()`. D3D11 uses spec constant 0 for the rasteriser sample count (`vRasterizer`, declared in `D3D11ShaderConverter::lowerBuiltIns()` and written by `D3D11CommonContext`, falling back to the rasteriser state's `ForcedSampleCount` and then to 1). D3D9 uploads its whole `m_specData` block in `D3D9DeviceEx::BindSpecConstants()`.

A library cannot know the values, so libraries read them from memory instead:

- IR shaders: `getCode()` with no linkage runs `LowerIoPass::lowerSpecConstantsToCbv(SpecDataSet, 0u)` (except compute), turning spec-constant reads into loads from the spec-data buffer. With a linkage they stay real `OpSpecConstant`s.
- SPIR-V shaders: the reverse. The blob reads a buffer, and with a linkage `lowerSpecDataBufferToConstants()` rewrites those reads to spec constants (`3ebea0c7` fixed iterator invalidation there).
- The context writes the values into the spec-data set through `DxvkPipelineLayout::writeSpecData()` when `GpDirtySpecDataBlock` is set.
- Compute shaders with spec constants never get a library (`canCreatePipelineLibraryForShader()`); `DxvkComputePipeline` compiles one pipeline per spec-constant state on first dispatch.

`validatePipelineState()` with `trusted = false` rejects a state that sets a spec constant no stage declares. A spec constant a shader declares but the state leaves at 0 reads 0 [inferred: `DxvkPipelineSpecConstantState` passes the state's value].

## 9. Stage interface matching and the fix-ups

`DxvkShaderIo` records each stage's inputs and outputs (built-in, location, component, count, patch flag, semantic name and index), sorted by built-in then location. `DxvkShaderIo::checkStageCompatibility()` accepts only one mismatch for user variables: the producer writes more components than the consumer reads. Built-ins must match exactly, except those the hardware generates (`isBuiltInInputGenerated()`: `PrimitiveId` after VS or TCS, `Position` into the FS, and any built-in not in its deny list). With `SemanticIo` on both sides (every D3D9 shader: `D3D9DeviceEx::InitShaderOptions()` sets it since `061202cf`; the matching itself came in `1a70f104`), semantic names must also match, compared without case.

When stages do not match, or the state needs it, `DxvkIrShader::getCode()` rewrites the IR with `dxbc_spv::ir::LowerIoPass` before SPIR-V generation:

| Fix-up | `LowerIoPass` call | Why |
|---|---|---|
| unwritten FS outputs | `resolveUnwrittenPsOutputs()` (always, FS) | defined results for declared but unwritten targets |
| flat shading | `enableFlatInterpolation()` | D3D9 flat shade mode is state, not shader |
| GS input topology | `changeGsInputPrimitiveType()` | D3D allows a GS to be used with a compatible topology |
| dual-source blending | `resolveUnusedOutputs()` for outputs 0 and 1 | only outputs 0 and 1 may remain; the SPIR-V builder's `dualSourceBlending` option then places them at location 0, index 0 and 1 |
| render-target swizzle | `swizzleOutputs()` | emulated formats |
| mismatched stage IO | `resolveSemanticIo()` then `resolveMismatchedIo()` | undefined inputs read 0 instead of garbage |
| patch constants | `resolvePatchConstantLocations()` (TCS and TES) | moves patch constants to locations the hull shader's outputs leave unused (`ir_pass_lower_io.h`); why D3D needs it was not read [inferred] |
| sample-rate shading | `enableSampleInterpolation()` unless sample locations | the `forceSampleRateShading` options |

Each of these except the first (always run for a fragment shader) and the last (driven by the `EnableSampleRateShading` compile flag, skipped when the linkage uses sample locations) is driven by a field of `DxvkShaderLinkage`, which is part of the optimised pipeline key, so a state difference that changes the linkage gets its own SPIR-V. `DxvkSpirvShader` does a reduced set by patching words: undefined inputs replaced by zero (`eliminateInput()`, not for TES), GS topology, output swizzles, flat decorations. Two fixes in that patching code at 3.2: `d213771c` (derived types in input elimination) and `0a6363e5` (skipping the name in entry-point patching).

## 10. Compute pipelines (`dxvk_compute.cpp`)

`DxvkPipelineManager::createComputePipeline()` makes one `DxvkComputePipeline` per compute shader and attaches the shader's library. `getPipelineHandle()` takes the library's handle on first use (compiling on the calling thread if no worker has), and from then on returns it without locking: "Compute pipelines without spec constants are always pre-compiled, so we'll almost always hit this path". Without GPL, or with spec constants, it falls back to `createInstance()` per `DxvkComputePipelineStateInfo`, keyed by spec constants only, under `m_mutex`, on the CS thread.

## 11. Compiler workers (`dxvk_pipemanager.cpp`)

`DxvkPipelineWorkers::startWorkers()` runs at the first queued job:

- core count: `dxvk::thread::hardware_concurrency()` clamped to 1–64, replaced by `dxvk.numCompilerThreads` if that is above 0 (default 0);
- worker count: the core count, but at most 8 in a 32-bit process (`660d3822`, "to save adderss space");
- `npWorkerCount = clamp((cores − 1) × 5 / 7, 1, workers)` workers take Normal jobs, `lpWorkerCount = clamp((cores − 1) × 2 / 7, 1, workers)` of those also take Low jobs; the rest take High jobs only. Each worker takes from the highest-priority non-empty queue it is allowed to serve;
- thread names `dxvk-shader-h`, `dxvk-shader-n`, `dxvk-shader-l`; OS priority `ThreadPriority::Lowest`; the log says "DXVK: Using N compiler threads".

On an 8-core CPU that gives 8 workers: 2 that serve all three queues, 3 more for Normal and High, and 3 for High only [inferred: arithmetic]. On the Fold 7, GameNative's Wine reported "Processors: 8" to a Windows program [F7: `kit/wine/results/2026-12-02-d3d12-probe-1.txt`, read there with the Windows call GetActiveProcessorCount]; DXVK reads `GetSystemInfo()` (`dxvk::thread::hardware_concurrency()`), assumed to give the same count [inferred]. No DXVK log with "Using N compiler threads" exists from the phone. So optimised pipelines are built by at most 2 threads while the game streams new shaders, and a bound shader can always jump the queue.

`stopWorkers()` runs from the `DxvkDevice` destructor ("to prevent access to structures that are being destroyed"); pending jobs are dropped, "exiting early is more important".

## 12. On a tile-based mobile driver

DXVK's pipeline code has no tiler branch: the paths are chosen by features alone. What matters on the phone [inferred unless marked]:

- **GPL present and usable** (upstream Turnip [other]: `graphicsPipelineLibrary` and the independent-interpolation property in `tu_device.cc`): the background path of section 7 applies. Whether the GameNative Turnip build and the wrapper expose it to Windows apps is not known [lead: the DXVK log line "Graphics pipeline libraries supported" from `DxvkPipelineManager`].
- **GPL missing** (some Android drivers, per `57d5a1e4`): every new state compiles on the CS thread, there is no state cache to warm it, and only the driver's own disk cache helps on a second run. On a phone where the CS thread competes with FEX's JIT, these compiles are the stutter.
- **EDS3**: upstream Turnip has depth clip, sample mask, rasterisation samples and alpha-to-coverage dynamic [other], so the EDS3 cases of section 7 do not force optimised compiles there.
- **Module identifiers**: when `pipelineCreationCacheControl` and `shaderModuleIdentifier` are both present (both on upstream Turnip [other]), recompiling a library first tries `VK_PIPELINE_CREATE_2_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT` with only the identifier, skipping SPIR-V generation. Without them every rebuild regenerates SPIR-V.
- **The driver's cache is the only pipeline cache.** A GPU driver update, or anything that clears the app's cache directory, makes every pipeline a cold compile. DXVK's IR cache survives that; it is emptied by a DXVK version change.
- **CPU cost**: the worker split above is tuned on core counts; Android's scheduler may still put `Lowest`-priority workers on the big cores [lead].

## Invariants

- **I1.** A shader is converted at most once and its IR never changes afterwards. Enforced by `DxvkIrShader::convertIr()` (double-checked `m_convertedIr` under `m_mutex`). Broken: two threads produce different metadata or layouts for one shader; pipelines built from both disagree on bindings.
- **I2.** The binding and push-data mapping used when generating SPIR-V equals the layout the pipeline is created with. `DxvkShaderResourceMapping::mapDescriptor()` and `mapPushData()` take the `DxvkShaderBindingMap` of the same `DxvkPipelineBindings` layout type as the `VkPipelineLayout`. Broken: wrong resources or garbage push data, often only on one layout type (base or optimised).
- **I3.** Dynamic state declared at pipeline creation equals the dynamic state the context sets. `DxvkGraphicsPipelineDynamicState` and `DxvkContext::updateGraphicsPipelineState()` (the comment "Must match … exactly"). Broken: validation errors, state from the previous pipeline leaking into draws.
- **I4.** A base pipeline is created only when no linkage fix-up is needed. `canCreateBasePipeline()` must list every condition under which `DxvkIrShader::getCode()` would change the code for a non-null linkage, because libraries are compiled with a null linkage. Broken: the fast-linked and optimised pipelines render differently, and the picture changes when the optimised one arrives.
- **I5.** Libraries never depend on spec-constant values. Enforced by `lowerSpecConstantsToCbv()` on the null-linkage path and the spec-data set of Independent layouts. Broken: libraries compiled with the default value 0.
- **I6.** The shader cache key covers everything that changes the IR. `LutKey` is name plus `DxvkIrShaderCreateInfo` (options by `memcmp`). An input to conversion that is not in `DxvkShaderOptions` or `DxvkIrShaderCreateInfo` would be served stale from the cache. Broken: a fix or option that "does nothing" until the cache is deleted.
- **I7.** The state vector is compared bytewise. `DxvkGraphicsPipelineStateInfo` is `memset` to 0 in its constructor and copied with `memcpy`. Broken: endless pipeline variants (HUD "Graphics pipelines" climbing every frame).
- **I8.** Rasteriser discard is decided by the shaders alone (`DxvkGraphicsPipelineShaders::hasRasterizerDiscard()`, `DxvkShaderPipelineLibraryKey::hasRasterizerDiscard()`), the same way for libraries and monolithic pipelines (`1b2d99b1`). Broken: a fragment shader passed to a pipeline with rasterisation off.

## Pitfalls

- **P1.** Hash and equality functions on pipeline keys that are wrong only for some inputs. `0cfe0898`: `DxvkGraphicsPipelineVertexInputState::eq` let the divisor loop overwrite an earlier "not equal", found "only when running d3d8 traces on Android with DXVK natively compiled via clang". `2097f566`: `DxvkShaderPipelineLibraryKey::eq` returned true against an empty key, so the null-FS library was returned for a real key. Both compile and pass most tests [log].
- **P2.** Spec constants in compute shaders. They disable the library path for that shader (`canCreatePipelineLibraryForShader()`), so its pipelines compile at dispatch time on the CS thread.
- **P3.** Dumped SPIR-V is not what the driver got. `DxvkIrShader::dumpSpv()` writes `getCode(nullptr, nullptr)`: no linkage fix-ups, spec constants lowered to a buffer, unmapped bindings. Reproduce a pipeline-specific bug with the linkage in mind (section 9).
- **P4.** `DXVK_SHADER_DUMP_PATH` silently turns the shader cache off (`DxvkDevice` constructor). A timing measurement with dumping on measures a cold start.
- **P5.** Testing a compiler change against a warm cache. The cache is keyed on `DXVK_VERSION`, from `git describe --dirty=+` (`meson.build`); two builds with different uncommitted edits share the same "+" version string, so the second build loads IR produced by the first [inferred]. Use `DXVK_SHADER_CACHE=0` while iterating.
- **P6.** Error text that names the wrong object: `DxvkGraphicsPipelineFragmentOutputLibrary`'s constructor throws "Failed to create vertex input pipeline library" (copied from the vertex-input constructor). Read the stack, not only the message.
- **P7.** Lost cache entries on a killed process (section 4): up to 31 shaders held in the writer's batch, plus any still queued. A user who "already played that area" can still see first-time stutter on the next run [inferred].
- **P8.** A new state field that only the optimised path reads. Adding it to `DxvkGraphicsPipelineStateInfo` without adding the matching condition to `canCreateBasePipeline()` or the matching dynamic state to `compileVertexShaderPipeline()`/`compileFragmentShaderPipeline()` gives fast-linked pipelines the wrong value. `ba86e182` (sample locations with sample-rate shading) shows the full set of places [log].
- **P9.** Doing slow work while holding `DxvkGraphicsPipeline::m_mutex`: `getPipelineHandle()` holds it while creating an instance, including a full optimised compile when fast-linking is impossible ("at worst we're going to stall a state cache worker", a comment older than the state cache's removal).
- **P10.** Expecting `dxvk.numCompilerThreads` to speed up a game without GPL. It only sizes the worker pool; without GPL the pipelines that matter are compiled on the CS thread (section 7).

## How to change it

**Add a pipeline-state-dependent shader fix-up** (imitate `ba86e182`, "Disable sample rate shading if sample locations are used"):

1. Add the field to `DxvkShaderLinkage` (`dxvk_shader.h`) and to its `eq()` and `hash()` (`dxvk_shader.cpp`).
2. Fill it in `DxvkGraphicsPipelineShaderState::getLinkage()` (`dxvk_graphics.cpp`).
3. Apply it in `DxvkIrShader::getCode()` (`dxvk_shader_ir.cpp`), usually as a `LowerIoPass` call; add it to `DxvkSpirvShader::getCode()` if fixed-function shaders need it.
4. Add the condition to `DxvkGraphicsPipeline::canCreateBasePipeline()` so fast-linking is refused when the fix-up is needed.
5. Check: the game case renders the same before and after the optimised pipeline arrives (`dxvk.enableGraphicsPipelineLibrary = True` shows the base pipeline alone; `False` shows the optimised path alone).

**Add a device- or game-dependent compile option** (imitate `eae53c4a`, "Add option to zero-initialize shader scratch variables"): the option in `dxvk_options.h` and `dxvk_options.cpp`, a flag in `DxvkShaderCompileFlag` or `DxvkShaderSpirvFlag` (`dxvk_shader.h`), set in `DxvkDevice::determineShaderOptions()`, read in `DxvkIrShader::convertShader()` or `getCode()`. Because the flag is inside `DxvkShaderOptions`, the cache key changes automatically (I6).

**Make a state dynamic in libraries**: add it to the library's dynamic list (`compileVertexShaderPipeline()` or `compileFragmentShaderPipeline()`), to the base-pipeline branch of `DxvkContext::updateGraphicsPipelineState()`, and remove the matching refusal from `canCreateBasePipeline()`. Check with the Vulkan validation layers; a mismatch is I3.

## How to check

| What | How | A pass looks like |
|---|---|---|
| GPL in use | `DXVK_LOG_LEVEL=info`, look for "Graphics pipeline libraries supported" | the line says supported |
| Worker count | same log, "DXVK: Using N compiler threads" | N equals the core count (64-bit) |
| Cache working | log lines "Found cache file:" or "Created cache file:", then "Cache: N shaders (… MB)" on the second run | N grows between runs; no "Discarding old cache" |
| Cache hits per shader | `DXVK_LOG_LEVEL=debug`: "Shader cache hit:" and "Shader cache miss:" | hits on the second run |
| Early conversion | debug log "Early compile:" | rare after loading screens |
| Background compiles | `DXVK_HUD=compiler` ("Compiling shaders..."; a percentage once work has run for 300 ms, `MinShowDuration / 5`, with under half of the queued jobs done), `DXVK_HUD=pipelines` ("Graphics pipelines", "Graphics shaders", "Compute shaders") | "Graphics pipelines" stops growing in a static scene |
| A failing pipeline | log "DxvkGraphicsPipeline: Failed to compile pipeline:" followed by `logPipelineState()` output | none |
| Shader source and SPIR-V | `DXVK_SHADER_DUMP_PATH=<dir>`: `<name>.dxbc` (D3D11 input) and `<name>.spv` (unlinked SPIR-V, P3) | files appear as shaders are converted |
| Base against optimised | `dxvk.enableGraphicsPipelineLibrary = True` (base only) and `False` (optimised only) in `dxvk.conf` | identical images |
| Pipeline type in captures | `DXVK_DEBUG=capture` or `dxvk.enableDebugUtils`: debug labels per pipeline, base pipelines a darker colour (`getGraphicsPipelineDebugColor()`) | |

On the phone, a DXVK log needs `DXVK_LOG_LEVEL` and the log path set as in [09, section 10](09-vulkan-requirements-and-drivers.md#10-the-owners-phone).

## In flux at the pin

- dxbc-spirv is bumped every few days (`3ae9055e`, `39c40ec7`, `5621b786` in the last week of November 2026); every bump is a new DXVK version string, so a build from a newer commit starts with an empty shader cache.
- `1b2d99b1` (25 Nov 2026) changed rasteriser-discard handling for monolithic pipelines one day before 3.2; it is in 3.2.
- The descriptor-heap binding model and its pipeline flag landed in February 2026 (`623e3c87`, `5e65aee6`, `287fbbfa`, authored May 2025); its shader flags and constant-buffer lowering (`8484a5cc`, `196e1f90`) and the spec-data paths (`351b40fe`, `b5c3c22f`) came in June 2026. `dxvk_pipelayout.cpp` has had no commit since 30 June 2026, so "in flux" here means recent, not active [log].
- Built-in shaders moved to IR during 2026 (section 3) and mip generation is still being fixed (`6e25a5e7`, `69c64089`, `654a2410`, November 2026).

## Terms

- **Base pipeline**: a pipeline fast-linked from four GPL libraries, `DxvkGraphicsPipelineType::BasePipeline`.
- **Optimised (fast) pipeline**: a monolithic pipeline compiled for one exact state, `DxvkGraphicsPipelineType::FastPipeline`. "Fast" refers to run-time speed, not compile time.
- **Linkage**: the facts about other stages and state that change a shader's SPIR-V (`DxvkShaderLinkage`).
- **Library**: here, `DxvkShaderPipelineLibrary`, one shader stage group compiled as a Vulkan pipeline library.
- **Spec-data buffer**: the uniform data that stands in for specialisation constants in libraries.
- **Early compile**: conversion of a shader on the thread that needed it, before a worker did it.
- **Independent / Merged layout**: the two graphics layout types of section 5.

## Not covered

- How descriptors are allocated, written and bound per draw ([03](03-memory-and-resources.md)); the CS thread's dirty-flag machinery beyond pipeline binding ([02](02-device-context-and-cs-thread.md)).
- The D3D9 fixed-function shader generator and the D3D9 spec-constant layout ([07](07-d3d9-and-d3d8.md)); the D3D11 class-linkage interface path (`GatherInterefaceInfo`) ([06](06-d3d11-and-dxgi.md)).
- `dxvk_shader_spirv.cpp`'s metadata gathering was read only where it patches code; `DxvkIrLowerBindingModelPass` was read at the level of its method list and `run()`, not every rewrite (UAV counters, constant-buffer-to-address lowering).
- The Vulkan pipeline cache behaviour of Turnip and of Qualcomm's driver, and whether either honours module identifiers across runs, were not read [lead: `tu_pipeline.cc` and the Mesa disk cache].
- Measurements on the phone: none exist for DXVK pipeline compile times.

<!-- anchors-ignore: dxvk_dummy_frag | generated from src/dxvk/shaders/dxvk_dummy_frag.frag at build time -->
<!-- anchors-ignore: tu_formats.cc tu_device.cc tu_pipeline.cc | Mesa (Turnip) files, read in the Mesa pin, not in the DXVK tree -->
<!-- anchors-ignore: dxvk_state_cache.cpp | removed in 57d5a1e4; exists only in history -->

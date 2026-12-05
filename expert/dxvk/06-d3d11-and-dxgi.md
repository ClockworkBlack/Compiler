# The Direct3D 11 and DXGI front end (and Direct3D 10 on top of it)

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** a D3D11 game stalls on `Map`, uploads or queries; you need to know what one D3D11 call turns into on the CS thread; a game sees the wrong GPU, vendor or memory size; a shader or resource creation fails with `E_INVALIDARG`; deferred contexts or command lists misbehave; full-screen, mode lists or HDR reporting look wrong; you are about to add a `d3d11.*` or `dxgi.*` option or a missing interface method.
> **Read first:** [02](02-device-context-and-cs-thread.md) (the CS thread, `DxvkContext`, when work is submitted, the flush tracker). Memory and resource objects are [03](03-memory-and-resources.md); the shader compiler [05](05-dxbc-spirv-compiler.md); the present path itself [08](08-presentation-and-frame-pacing.md); what the Vulkan driver must offer [09](09-vulkan-requirements-and-drivers.md).
> **Covers:** `src/d3d11/` (read by mechanism; `d3d11_context.cpp` has 6,094 lines and was read by function), `src/dxgi/`, `src/d3d10/` (structure only), the `d3d11.*` and `dxgi.*` entries of `src/util/config/config.cpp`, and the history of these directories from June 2025 to the pin.

## 1. The model in one screen

```text
D3D11CreateDevice ─► D3D11InternalCreateDevice ─► DxvkAdapter::createDevice ─► D3D11DXGIDevice
                                                            (one COM identity, many interfaces)
  D3D11DXGIDevice ── IDXGIDevice4 ── D3D11Device (ID3D11Device5) ── D3D10Device ── D3D11DeviceExt, D3D11VkInterop,
                                     │                                            D3D11VideoDevice, D3D11ReflexDevice,
                                     │                                            D3D11on12Device, DXGIVkSwapChainFactory
                                     ├─ D3D11ImmediateContext ─ one DxvkCsThread ─ one DxvkContext
                                     ├─ D3D11Initializer (initial data, high-priority CS queue)
                                     └─ state-object sets (blend, depth-stencil, rasteriser, sampler), shader module set
app thread: XXSetFoo ─► m_state (D3D11ContextState) ─► EmitCs(lambda)   [or "dirty" bit, applied at the next draw]
            Draw     ─► ApplyDirtyGraphicsBindings ─► BatchDraw (consecutive draws share one CS command)
            Map      ─► discard: new buffer slice now, invalidateBuffer on the CS thread; else wait or rename
            Flush/Present/stall ─► ExecuteFlush ─► flushCommandList on the CS thread
```

- **One COM object, many faces.** `D3D11DXGIDevice` (`src/d3d11/d3d11_device.h`) embeds `D3D11Device`, its D3D10 wrapper and the extension objects as members, and its `QueryInterface()` hands out each one. They all share one reference count.
- **The front end keeps the D3D11 state and forwards changes.** Every context call updates `D3D11ContextState` (`src/d3d11/d3d11_context_state.h`) and records a lambda with `EmitCs()`. It never calls Vulkan for rendering. Redundant calls are filtered by pointer comparison, which is exact because identical state objects are the same object (section 6).
- **Binding is lazy where it pays.** Null binds, binds to slots the current shader does not use, and graphics UAVs are only marked dirty and applied at the next draw or dispatch (section 4).
- **Immediate and deferred contexts share one template.** `D3D11CommonContext<ContextType>` (`src/d3d11/d3d11_context.h`) holds all the API code; the two subclasses differ in where chunks go (the CS thread, or a `D3D11CommandList`) and in `Map` (section 5).
- **Mapping decides most of the performance.** `D3D11_MAP_WRITE_DISCARD` and `D3D11_MAP_WRITE_NO_OVERWRITE` do not wait for the GPU on buffers (on a `BUFFER`-mode texture, `NO_OVERWRITE` takes the full wait-or-rename path in `MapImage()`); everything else may stall the app thread on the GPU, and DXVK tries hard to avoid that by renaming (section 7).
- **DXGI wraps the D3D11 swap chain.** `DxgiFactory::CreateSwapChainBase()` asks the device for an `IDXGIVkSwapChain` (the D3D11 one is `D3D11SwapChain`), wraps it in `DxgiSwapChain`, and wraps that in `DxgiSwapChainDispatcher` (section 11).
- **Direct3D 10 is compiled into `d3d11.dll`.** `src/d3d10/` wraps the D3D11 objects; `d3d10core.dll` only forwards to `D3D11CoreCreateDevice` (section 13).

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/d3d11/d3d11_main.cpp` | DLL exports, adapter and feature-level choice | `D3D11InternalCreateDevice()`, `D3D11InternalCreateDeviceAndSwapChain()`, `D3D11On12CreateDevice()` |
| `src/d3d11/d3d11_device.cpp` | The device, resource and view creation, shader validation, the DXGI device | `D3D11Device::CreateShaderModule()`, `D3D11Device::GetMaxFeatureLevel()`, `D3D11DXGIDevice::QueryInterface()` |
| `src/d3d11/d3d11_features.cpp` | `CheckFeatureSupport` answers, maximum feature level | `D3D11DeviceFeatures::D3D11DeviceFeatures()`, `D3D11DeviceFeatures::GetMaxFeatureLevel()` |
| `src/d3d11/d3d11_context.cpp`, `d3d11_context.h` | All context API code, shared by both contexts | `BatchDraw()`, `DirtyBindingGeneric()`, `BindShader()`, `UpdateResource()`, `SetRenderTargetsAndUnorderedAccessViews()` |
| `src/d3d11/d3d11_context_state.h` | The state the front end keeps | `struct D3D11ContextState`, `struct D3D11LazyBindings` |
| `src/d3d11/d3d11_context_imm.cpp` | Immediate context: map, queries, flushes, CS thread | `MapBuffer()`, `MapImage()`, `WaitForResource()`, `ExecuteFlush()`, `RequestFlush()` |
| `src/d3d11/d3d11_context_def.cpp`, `d3d11_cmdlist.cpp` | Deferred context and command lists | `D3D11DeferredContext::Map()`, `D3D11CommandList::EmitToCsThread()` |
| `src/d3d11/d3d11_buffer.cpp`, `d3d11_texture.cpp` | Resources, memory flags, map modes | `D3D11Buffer::GetMemoryFlags()`, `D3D11CommonTexture::DetermineMapMode()` |
| `src/d3d11/d3d11_initializer.cpp` | Initial data uploads and their throttle | `D3D11Initializer::AllocStagingBuffer()`, `D3D11Initializer::EmitCs()` |
| `src/d3d11/d3d11_state.h`, `d3d11_device_child.h` | State-object deduplication and lifetime | `D3D11StateObjectSet`, `D3D11StateObject::ReleasePrivate()` |
| `src/d3d11/d3d11_blend.cpp`, `d3d11_depth_stencil.cpp`, `d3d11_rasterizer.cpp`, `d3d11_sampler.cpp` | State objects decoded to `DxvkBlendMode`, `DxvkDepthStencilState`, `DxvkRasterizerState`, `DxvkSamplerKey` | each constructor |
| `src/d3d11/d3d11_shader.cpp`, `d3d11_class_linkage.cpp` | Shader module cache, class linkage | `D3D11ShaderModuleSet::GetShaderModule()`, `D3D11ClassLinkage` |
| `src/d3d11/d3d11_query.cpp` | Queries and their stall tracking | `D3D11Query::GetData()`, `D3D11Query::NotifyStall()` |
| `src/d3d11/d3d11_resource.cpp` | DXGI resource, keyed mutex, shared handles | `D3D11DXGIKeyedMutex::AcquireSync()`, `ReleaseSync()` |
| `src/d3d11/d3d11_video.cpp` | Video processor (colour conversion blits) | `D3D11VideoContext::VideoProcessorBlt()` |
| `src/d3d11/d3d11_swapchain.cpp` | The `IDXGIVkSwapChain` for D3D11; covered in [08](08-presentation-and-frame-pacing.md) | `D3D11SwapChain` |
| `src/d3d11/d3d11_options.cpp`, `src/dxgi/dxgi_options.cpp` | Front-end options | `D3D11Options::D3D11Options()`, `DxgiOptions::DxgiOptions()` |
| `src/dxgi/dxgi_factory.cpp` | Factory, adapter enumeration, swap-chain creation | `DxgiFactory::CreateSwapChainBase()` |
| `src/dxgi/dxgi_adapter.cpp` | Adapter description, vendor hiding, memory | `DxgiAdapter::GetAdapterDesc()`, `DxgiAdapter::QueryVideoMemoryInfo()` |
| `src/dxgi/dxgi_output.cpp`, `dxgi_monitor.cpp` | Outputs, mode lists, per-monitor data | `DxgiOutput::GetDisplayModeList1()`, `DxgiOutput::FindClosestMatchingMode1()`, `DxgiMonitorInfo` |
| `src/dxgi/dxgi_swapchain.cpp`, `dxgi_swapchain_dispatcher.h` | DXGI swap chain: full screen, colour space, HDR metadata | `DxgiSwapChain::EnterFullscreenMode()`, `DxgiSwapChain::ValidateColorSpaceSupport()` |
| `src/d3d10/` | D3D10 wrappers over the D3D11 objects, `ID3D10Multithread` | `D3D10Device`, `D3D10Multithread` |

## 3. Device creation, identity and feature reporting

**Creation.** `D3D11InternalCreateDevice()` (`src/d3d11/d3d11_main.cpp`) gets the `DxvkAdapter` from the DXGI adapter through `IDXGIDXVKAdapter`. A foreign adapter is accepted with a warning: a new `DxvkInstance` is made and the adapter found by LUID, then by vendor and device ID, then the first one. It then calls `createDevice()` *before* choosing the feature level, so a game that asks for too much still pays for a Vulkan device. The level is the first entry of the app's list that is at most `D3D11Device::GetMaxFeatureLevel()`; with no list, the default is 11_0, 10_1, 10_0, 9_3, 9_2, 9_1, so a game that passes no list never gets 11_1 or 12_x.

**Maximum feature level.** `D3D11Device::GetMaxFeatureLevel()` (`src/d3d11/d3d11_device.cpp`) returns the `d3d11.maxFeatureLevel` string ("12_1" … "9_1") when it matches a known level, else `D3D11DeviceFeatures::GetMaxFeatureLevel()`. That option is read straight from the config there, not through `D3D11Options`. What each level needs from Vulkan is the table in [09](09-vulkan-requirements-and-drivers.md#9-feature-levels).

**Identity.** `D3D11DXGIDevice::QueryInterface()` answers `IDXGIDevice` to `IDXGIDevice4` with itself; `ID3D11Device` to `ID3D11Device5` with `m_d3d11Device`; `ID3D10Device` and `ID3D10Device1` with the D3D10 wrapper; `IDXGIVkInteropDevice1` (`D3D11VkInterop`, used by VR runtimes: `984bc316` [log] fixes "VR interop interfaces"); `ID3D11VkExtDevice1` (`D3D11DeviceExt`, the DXVK extension; that DXVK-NVAPI uses it is [lead: not stated in the tree]); `IDXGIDXVKDevice`; `IDXGIVkSwapChainFactory`; `ID3D11VideoDevice`; `ID3DLowLatencyDevice` (`D3D11ReflexDevice`, re-implemented in `bf621af8`); `ID3D11On12Device` only when the device was made by `D3D11On12CreateDevice()`; and `ID3D10Multithread` from the immediate context. It refuses `ID3D11Debug` and one undocumented GUID that games query. `D3D11DXGIDevice::initVendorHacks()` loads Intel's `igd10iumd64.dll` from the driver store on Intel adapters (`83f167d2`) [log].

**Feature data.** `D3D11DeviceFeatures` (`src/d3d11/d3d11_features.cpp`) fills every feature-data struct once, from the Vulkan features, at the device's feature level. Points that matter when reading a game's behaviour:

| Reported | Value at the pin | Why it matters |
|---|---|---|
| `TileBasedDeferredRenderer` | always FALSE | A game cannot learn that the GPU is a tiler, even on Turnip |
| `UnifiedMemoryArchitecture` | always FALSE | Same for unified memory; DXGI handles UMA separately (section 12) |
| `DriverCommandLists` | `d3d11.exposeDriverCommandLists`, default true | Some games assume AMD has no driver command lists |
| `DriverConcurrentCreates` | TRUE | Resources may be created from any thread |
| `MapOnDefaultBuffers`, `MapOnDefaultTextures` | TRUE at 11_0 and above | `CPUAccessFlags` on `D3D11_USAGE_DEFAULT` resources are legal (section 7) |
| `ExtendedDoublesShaderInstructions`, `DoublePrecisionFloatShaderOps` | `shaderFloat64` and `shaderInt64` | Double ops in a shader fail creation without them |
| Min precision | 16-bit if `shaderInt16` and `shaderFloat16` | |
| `ROVsSupported`, `PSSpecifiedStencilRefSupported` | at 11_1+: pixel interlock; `VK_EXT_shader_stencil_export` | but see P6 |
| `MaxGPUVirtualAddressBitsPerResource` / `MaxGPUVirtualAddressBitsPerProcess` | 32 / 40 | |

**Shader creation is validated in the front end.** `D3D11Device::CreateShaderModule()` checks the DXBC container hash, rejects shader models other than 4.0, 4.1 and 5.0, checks that the stage matches (a VS or DS with stream-output entries may make a pass-through GS), and walks every instruction with the `dxbc_spv::dxbc::Parser` (`2e2340d2` [log]) to build the `D3D11BindingMask` that lazy binding needs and to refuse features the device lacks: inner coverage, stencil-reference export, viewport or layer output from VS/DS without `VPAndRTArrayIndexFromAnyShaderFeedingRasterizer`, double-precision opcodes without doubles, and sparse-residency opcodes (the `…S` sample, load and gather forms, `CheckAccessFullyMapped`) below `D3D11_TILED_RESOURCES_TIER_2`. A refusal is `E_INVALIDARG` with a warning naming the shader. Since `8be1ef91` a bad shader model errors out normally instead of throwing.

## 4. The context: state, redundancy filtering, lazy binding, draw batching

**State kept.** `D3D11ContextState` holds the six shaders, input assembly, output merger (`cbState`, `dsState`, RTVs, DSV, graphics UAVs, blend factor, sample mask, stencil ref), rasteriser state with viewports and scissors, stream-output targets, the predicate, per-stage constant buffers, SRVs, samplers and compute UAVs, class instances, and `lazy` (`D3D11LazyBindings`). All references are `Com<T, false>`: private references, so a bound object does not hold the app's public reference count up (`c767530b`) [log].

**Redundancy filtering.** Setters compare with the stored value and emit nothing if equal. Examples: `OMSetBlendState()` emits `ApplyBlendState()` only when the blend-state pointer or sample mask changed, but always re-emits the blend factor when one is passed; `OMSetDepthStencilState()` masks the stencil reference to its low 8 bits ("the D3D11 runtime only appears to store the low 8 bits, and some games rely on this") before comparing; `RSSetState()` also re-applies the viewport state when `ScissorEnable` flips, because Vulkan has no scissor-enable switch and D3D11 keeps it in the rasteriser state (`ApplyViewportState()` sets the scissor to `D3D11_VIEWPORT_BOUNDS_MAX` when disabled, and flips the viewport height to match D3D's origin).

**Lazy binding** (`DirtyBindingGeneric()` in `src/d3d11/d3d11_context.cpp`, `f2ab76c8` [log]). For a constant buffer, SRV, sampler or compute UAV bind:

1. Non-null resource to a slot the current shader uses, and the slot not yet dirty: bind at once. "This is by far the most common case."
2. Null to a used slot: mark the slot dirty and the stage dirty; the app will probably bind something else or change shaders, so the CS traffic is saved.
3. A slot the shader does not use, or one already dirty: mark the slot dirty only. Binding a shader that uses it makes the stage dirty (`BindShader()` intersects `bindingsDirty` with the shader's `GetBindingMask()`).

Graphics UAVs are always lazy (`DirtyGraphicsUnorderedAccessView()`), tracked on the pixel-shader mask and spread to every graphics stage that uses UAVs (`graphicsUavShaders`). `BatchDraw()` calls `ApplyDirtyGraphicsBindings()` when any used stage is dirty; dispatches call `ApplyDirtyComputeBindings()`. At each submission, `ApplyDirtyNullBindings()` (`src/d3d11/d3d11_context_imm.cpp`) binds null on the `DxvkContext` for every still-dirty slot, so resources the app unbound are not kept alive by the backend. The compile-time switch `DebugLazyBinding` (`d3d11_context.h`, default `Tristate::Auto`) forces lazy binding off (`False`) or always on (`True`, where every `D3D11ImmediateContext::ConsiderFlush()` also runs `ApplyDirtyNullBindings()` as if it flushed) for stress tests.

**Why it is built this way.** D3D11 games bind and unbind far more than they draw; each forwarded bind is a CS command and work on the CS thread. The binding mask from section 3 is what makes "slot unused" knowable on the app thread.

**Hazards are resolved in the front end, as D3D11 does.** Binding an RTV, DSV or UAV unbinds SRVs that alias it (`ResolveOmSrvHazards()`), and binding an SRV that aliases a bound output binds null instead (`TestSrvHazards()`, cached per slot in `hazardous`). A bind set that makes an RTV and a UAV alias is dropped (`TestRtvUavHazards()`).

**Draw batching.** `BatchDraw()` and `BatchDrawIndexed()` append the draw's `VkDrawIndirectCommand` to the previous CS command's data block when the last command was a draw of the same kind (`m_csDataType`), so a run of draws with no state change between them becomes one `ctx->draw(count, draws)`. Any other `EmitCs()` ends the run. `Draw()` and `DrawIndexed()` with a zero count return before batching.

**Render targets.** `SetRenderTargetsAndUnorderedAccessViews()` builds a `DxvkRenderTargets` in `BindFramebuffer()`, adds `GpuCostEstimate::RenderPass` to the cost estimate, and on the immediate context calls `NotifyRenderPassBoundary()`, the tiler hook described in [02](02-device-context-and-cs-thread.md#5-when-work-is-submitted). It also selects the depth-bias representation from the DSV format when `VK_EXT_depth_bias_control` offers it.

## 5. Immediate and deferred contexts, command lists

| | `D3D11ImmediateContext` | `D3D11DeferredContext` |
|---|---|---|
| Chunks go to | `DxvkCsThread::dispatchChunk()`; flag `DxvkCsChunkFlag::SingleUse` | `D3D11CommandList::AddChunk()`; flags 0, so a list can be replayed |
| `LockContext()` | `D3D10Multithread::AcquireLock()` (section 8) | no lock |
| `Map` | all map types (section 7) | only `D3D11_MAP_WRITE_DISCARD`, and `D3D11_MAP_WRITE_NO_OVERWRITE` on a buffer already discarded in this list (else `D3D11_ERROR_DEFERRED_CONTEXT_MAP_WITHOUT_INITIAL_DISCARD`); `Unmap` does nothing |
| `GetData`, `Flush`, `Signal`, `Wait`, `SwapDeviceContextState` | implemented | warn once, return `DXGI_ERROR_INVALID_CALL` or do nothing |
| Resource tracking | `TrackBufferSequenceNumber()` stores the CS sequence number | `TrackResourceUsage()` stores the chunk index; real numbers are filled in at execution |

**Recording.** A deferred `Map(D3D11_MAP_WRITE_DISCARD)` on a buffer allocates a new slice at once (`AllocSlice()`), records `invalidateBuffer` and remembers the pointer by buffer cookie (`AddMapEntry()`); a later `NO_OVERWRITE` map in the same list returns the newest entry (`FindMapEntry()`, searched from the end). A dynamic texture in `D3D11_COMMON_TEXTURE_MAP_MODE_DIRECT` gets new storage; any other gets a staging slice and an `UpdateImage()`, so the upload is recorded at map time and the app writes into memory the GPU reads later. Queries begun in a deferred context are ended by `FinalizeQueries()` in `FinishCommandList()`.

**Replay.** `D3D11ImmediateContext::ExecuteCommandList()` resets dirty tracking, clears the immediate state so the list cannot observe it, flushes the current chunk, considers a weak-hint flush, then `D3D11CommandList::EmitToCsThread()` dispatches every chunk with its recorded cost. A chunk that touched a tracked resource is dispatched with `ImplicitStrongHint` instead of `ImplicitWeakHint`, and the resource gets the chunk's real sequence number. Afterwards the context state is restored (`RestoreCommandListState()`) or reset, as `RestoreContextState` says. A list executed inside another deferred context is appended chunk by chunk (`AddCommandList()`).

**Why chunks are shared, not copied.** The same `DxvkCsChunkRef` is pushed for every execution, which is why deferred chunks must not be `SingleUse`: the commands must survive their first run.

**`UpdateSubresource` in a deferred context.** When `d3d11.exposeDriverCommandLists` is false, `UpdateSubresource()` applies the destination box to the source pointer, the documented behaviour of the runtime's emulated command lists.

## 6. State objects and their caches

`D3D11StateObjectSet<T>` (`src/d3d11/d3d11_state.h`) keeps one object per distinct description for blend, depth-stencil, rasteriser and sampler states (`m_bsStateObjects`, `m_dsStateObjects`, `m_rsStateObjects`, `m_samplerObjects` in `D3D11Device`). `Create()` returns the existing object for an equal description. Two consequences: pointer comparison in the setters is exact, and creating the "same" state twice is cheap.

**Lifetime.** Since `5c68150f` objects are destroyed when no reference is left, because "the maximum number of samplers we can create is limited". `D3D11StateObject` (`src/d3d11/d3d11_device_child.h`) counts public references in `m_refCount` and private add-refs and releases in two halves of `m_refPrivate` (`ReleaseShift` 16); `ReleasePrivate()` calls `Destroy()` with the counter value, and `Destroy()` erases the entry only if `IsCurrent()` still sees that value. This handles a `Create()` on one thread racing the final `Release()` on another. `011706c6` ("I hate ID3DDestructionNotifier") moved the actual destruction outside the set's lock, because destruction callbacks can re-enter the set [log].

**Mapping to DXVK state.** `ApplyBlendState()` emits eight `setBlendMode()` calls plus `setMultisampleState()` (with the sample mask) and `setLogicOpState()`; `ApplyRasterizerState()` emits `setRasterizerState()` and `setDepthBias()`; `ApplyDepthStencilState()` emits `setDepthStencilState()`. A null object emits the D3D11 defaults (`InitDefaultBlendState()` and its siblings). These become pipeline state in the backend ([04](04-pipelines-and-shaders.md)).

**Sampler overrides** (`D3D11SamplerState::D3D11SamplerState()`, `src/d3d11/d3d11_sampler.cpp`): `d3d11.samplerLodBias` is added, and `d3d11.clampNegativeLodBias` clamps at 0, only when both min and mag filters are linear; `d3d11.samplerAnisotropy` replaces the anisotropy only when the min filter is linear. The bias option is clamped to −2…1 in `D3D11Options`.

**Rasteriser.** `ForcedSampleCount` is honoured (it was lost when promoting a `D3D11_RASTERIZER_DESC1` to `D3D11_RASTERIZER_DESC2` until `ef3ef871` [log]) and clamped to device limits since `1c284449` [log]; a change pushes a new sample count (`ApplyRasterizerSampleCount()`).

## 7. Resources and mapping

**Buffer memory** (`D3D11Buffer::GetMemoryFlags()`, `src/d3d11/d3d11_buffer.cpp`):

| Usage | Memory | Map mode |
|---|---|---|
| `IMMUTABLE` | device-local | `NONE` |
| `DEFAULT` | device-local; also host-visible if it is a constant buffer or has CPU access; CPU read makes it cached and not device-local | `DIRECT` if host-visible |
| `DYNAMIC` | host-visible coherent; also device-local if it has any bind flag | `DIRECT` |
| `STAGING` | host-visible, coherent, cached | `DIRECT` |
| any, matched by `d3d11.cachedDynamicResources` | host-visible memory made cached and not device-local | |

Tiled buffers and tile pools are device-local and unmappable. `Map` on a `NONE` buffer logs "Cannot map a device-local buffer" and fails.

**`D3D11ImmediateContext::MapBuffer()`:**

- `D3D11_MAP_WRITE_DISCARD`: `DiscardSlice()` takes a new allocation from the buffer on the app thread, updates the buffer's map pointer, returns it, and records `invalidateBuffer` for the CS thread. Discards larger than `DxvkPageAllocator::PageSize` feed `ThrottleDiscard()`.
- `D3D11_MAP_WRITE_NO_OVERWRITE`: returns the current map pointer with no checks: "a somewhat desired method to partially update large buffers". Because `DiscardSlice()` moved the pointer, `NO_OVERWRITE` writes land in the newest slice.
- `READ`, `READ_WRITE`, `WRITE`: for writes with no flags on buffers up to `D3D11Initializer::MaxMemoryPerSubmission`, the CS thread is synchronised and, if the GPU only reads the buffer and the memory is host-cached, the map becomes a discard plus a CPU copy of the old contents (written for Quantum Break; "uncached reads can be so slow that a GPU sync may actually be faster"). Otherwise `WaitForResource()`.

`WaitForResource()` waits for GPU writes on a read map and for any GPU access on a write map. It first synchronises the CS thread only if the resource looks idle, to be sure. With `D3D11_MAP_FLAG_DO_NOT_WAIT` it considers an `ImplicitSynchronization` flush and returns `DXGI_ERROR_WAS_STILL_DRAWING` ("misbehaving games may still try to spin on `Map`"); without it, it flushes, synchronises and blocks in `DxvkDevice::waitForResource()`.

**Texture map modes** (`D3D11CommonTexture::DetermineMapMode()`, `src/d3d11/d3d11_texture.cpp`), in the order the code decides:

1. No CPU access: `NONE`.
2. `DEFAULT` with CPU access: `BUFFER` (a persistent staging buffer per subresource; "nobody seems to be using this feature anyway").
3. `STAGING`: `STAGING`, a buffer and no image at all; copies become buffer-image copies.
4. Dynamic textures fall to `DYNAMIC` (a temporary buffer while mapped) when the packed format differs from the image format, when `d3d11.disableDirectImageMapping` is set, for depth-stencil and multi-plane formats, when linear tiling is not supported, and when the texture has more than one mip or layer.
5. `DIRECT` (linear image in host memory) for one-row images, for video-like images (height at least 160, at most 4 bytes per element, a 4:3, 16:9 or 21:9 shape within 8 rows; kept out of device-local memory "to not waste precious HVV space"), and for images over 1 MiB (written for a 48 MB texture Warhammer III discards every frame).
6. Otherwise `DYNAMIC`, because SMAA look-up tables and similar written-once images benefit from faster GPU access (the comment's example).

`MapImage()` then validates the map type against usage (for example `D3D11_MAP_WRITE_DISCARD` needs `DYNAMIC`; `NO_OVERWRITE` is "explicitly banned for dynamic images"), and for `BUFFER` and `STAGING` modes picks wait, rename (`DoInvalidate`) or rename-and-copy (`DoInvalidate | DoPreserve`) by a reads-only test like the buffers' one but without the host-cached condition, never renaming buffers larger than `MaxMemoryPerSubmission`. `DO_NOT_WAIT` is ignored for `BUFFER` mode, because the internal copies must stay invisible to the app. `UnmapImage()` uploads either the dirty regions (`NeedsDirtyRegionTracking()`: `BUFFER` mode, `DEFAULT` usage, undefined layout) or the whole subresource.

**`UpdateSubresource`** (`UpdateResource()` in `src/d3d11/d3d11_context.cpp`):

- A whole host-visible buffer, or a partial one with `D3D11_COPY_DISCARD` or `NO_OVERWRITE`: `UpdateMappedBuffer()`, a discard plus `memcpy` on the app thread (with `D3D11_COPY_NO_OVERWRITE`, a `memcpy` into the current slice); no GPU copy. Default constant buffers are host-visible, so the common full-constant-buffer update is a rename.
- Otherwise `UpdateBuffer()`: up to 64 bytes, dword-aligned, is copied into the CS command itself (`ctx->updateBuffer`); larger goes through the context's staging buffer (`AllocStagingBuffer()`, 256 KiB local `StagingBufferSize`) and `copyBuffer`.
- Textures: data is packed into staging memory (`util::packImageData()`) and copied with `copyBufferToImage`, or with `copyPackedBufferImage` into the buffer of a `STAGING` texture. Empty or misaligned boxes are silently ignored.

**Throttling.** `MaxMemoryPerSubmission` is 48 MiB (12 MiB in 32-bit processes) and `MaxMemoryInFlight` four times that (`src/d3d11/d3d11_initializer.h`, raised in `97a20610`). `ThrottleAllocation()` flushes once a submission has allocated that much staging or discard memory and stalls the app thread when more than the in-flight limit is outstanding. `ExecuteFlush()` also waits once `MaxNumQueuedCommandBuffers` (32, `src/dxvk/dxvk_limits.h`) submissions are queued, "in case the app never presents" (`f8637768` [log]).

**Initial data** (`D3D11Initializer`): uploads go to a private chunk injected into the CS thread's high-priority queue (`InjectCsChunk(DxvkCsQueue::HighPriority, …)`), flushed after 512 commands (`MaxCommandsPerSubmission`) or `MaxMemoryPerSubmission` of staging. `AllocStagingBuffer()` serialises callers by ticket so a large request is not starved (`d6e0e947`) and blocks when the in-flight limit is exceeded; a size not aligned to `StagingBufferAlignment` used to loop for ever (`3200bb10`) [log]. Immediate-context chunks call `FlushInitCommands()` before dispatch, so a resource is initialised before its first use.

**Mip generation.** `GenerateMips()` ignores buffers and resources without `D3D11_RESOURCE_MISC_GENERATE_MIPS`, then records `generateMipmaps(view, VK_FILTER_LINEAR)` ([02](02-device-context-and-cs-thread.md) has the meta pass).

**Shared resources and keyed mutexes.** Shared textures are opened and created through the D3DKMT API since late 2025 (`75cc60e4`, `f319191b`, `b541ca8e`) [log]. `D3D11Initializer::SyncSharedTexture()` waits for the GPU to finish initialising a shared texture and cycles its keyed mutex once. `D3D11DXGIKeyedMutex::ReleaseSync()` waits for all GPU access to the texture on the app thread (`WaitForResource()` with `SynchronizeAll`) and warns once if the context is not multithread-protected; `AcquireSync()` without any keyed-mutex support logs "Not supported" once and returns `S_OK`.

## 8. Flushes and multithread protection, from the front end's side

The rules of `GpuFlushTracker` and the tiler behaviour are in [02](02-device-context-and-cs-thread.md#5-when-work-is-submitted). What the D3D11 front end feeds it (`src/d3d11/d3d11_context_imm.cpp`):

| Event | Flush request |
|---|---|
| `Flush()`, `Flush1()` | `RequestFlush()`: ignored while a multisampled pass is unresolved on a tiler (`m_hasPendingUnresolvedPass`, `c276b56b`) or with `d3d11.ignoreExplicitFlush` (`6fd968e9`), unless an event is passed or the device is 11-on-12 |
| `Signal()`, `Wait()` on a fence | explicit flush; synchronous on 11-on-12 |
| `GetData()` returning `S_FALSE` | `ImplicitSynchronization`, even with `D3D11_ASYNC_GETDATA_DONOTFLUSH` "as some games will spin on queries without ever flushing" |
| `End()` of an event, timestamp or disjoint query | immediate flush once the query is "stalling" (`NotifyStall()`: 16 of the last 32 ends were spun on; the flag then stays set), else a strong hint for events |
| A resource gets a sequence number (staging writes, readbacks) | `ImplicitStrongHint` |
| Map that must wait | explicit `ExecuteFlush(ImplicitSynchronization)` before waiting |
| Render-target change | weak hint; on tilers, a pending rejected request is executed here |
| `ExecuteCommandList()` | weak hint, then one per chunk |

`ExecuteFlush()` resets the cost estimate, frees the context's local staging buffer, records the staging-memory fence value and calls `NotifyContextFlush()` on the device, which forwards it to the initializer. Three constants at the top of the file (`MinFlushIntervalUs`, `IncFlushIntervalUs`, `MaxPendingSubmits`) are not used at the pin.

**Multithread protection.** The immediate context's lock is `D3D10Multithread` (`src/d3d10/d3d10_multithread.h`), a `sync::RecursiveSpinlock`. It is off unless the app calls `ID3D10Multithread::SetMultithreadProtected(TRUE)` or `d3d11.enableContextLock` forces it (`m_multithread(this, false, …)` in the constructor). When off, `LockContext()` returns an empty `D3D10DeviceLock`, so two threads calling the immediate context at once race, as on Windows. Deferred contexts never lock.

## 9. Queries, predication, stream output, tessellation, UAVs, tiled resources

- **Queries** (`src/d3d11/d3d11_query.cpp`): event queries use `DxvkEvent`; occlusion, timestamp, pipeline statistics and the per-stream SO statistics use `DxvkQuery` objects; a disjoint query holds two timestamps (`Begin()` writes `m_query[1]`, `End()` writes `m_query[0]`), reports `GetTimestampQueryFrequency()` (10⁹ / `timestampPeriod`), and sets `Disjoint` only when the end timestamp is lower than the begin one. `GetData()` returns `S_FALSE` while any ended query's `End()` has not yet run on the CS thread (`m_resetCtr`: raised by `DoEnd()`, or `DoDeferredEnd()` when a command list is executed, and lowered by `D3D11Query::End()`).
- **Predication is a stub.** `SetPredication()` stores the predicate and logs "Stub" once; draws are never skipped. `GetPredication()` returns what was stored.
- **Stream output.** Buffers with `D3D11_BIND_STREAM_OUTPUT` get transform-feedback usage and a separate counter buffer (`D3D11Buffer::CreateSoCounterBuffer()`); `BindXfbBuffer()` binds them. A stream-output GS created from a VS or DS is the pass-through case of section 3.
- **Tessellation.** The tess-factor limit goes to shaders as built-in push data (`fa6b0864` [log]): the device's `maxTessellationGenerationLevel` capped at 64, further capped by `d3d11.maxTessFactor` when set (`src/d3d11/d3d11_context.cpp`).
- **UAVs.** Initial counts from `OMSetRenderTargetsAndUnorderedAccessViews()` or `CSSetUnorderedAccessViews()` are written with `UpdateUnorderedAccessViewCounter()`. `d3d11.relaxedBarriers` sets `DxvkBarrierControl::ComputeAllowWriteOnlyOverlap` and `GraphicsAllowReadWriteOverlap`; `d3d11.relaxedGraphicsBarriers` only the latter (`D3D11Device::GetOptionsBarrierControlFlags()`).
- **Tiled resources** (`UpdateTileMappings()`, `CopyTiles()`, `UpdateTiles()`, `TiledResourceBarrier()`): tiled resources use sparse Vulkan resources; tile pools use `createSparsePageAllocator()`. The tier is what section 3 reports.
- **`SetResourceMinLOD()`** is not implemented, and its warning never prints: it uses a non-static `s_errorShown` and tests the old value of `std::exchange()`, which is false.

## 10. Shaders, class linkage, video, 11-on-12, annotations

- **Module cache.** `D3D11ShaderModuleSet::GetShaderModule()` (`src/d3d11/d3d11_shader.cpp`) keys modules by `DxvkShaderHash`, under a mutex, so the same bytecode created twice shares one `D3D11CommonShader`. `BindShader()` calls `requestCompileShader()` for a shader that still needs compiling, binds it, and binds its immediate-constant buffer at constant-buffer slot `D3D11_COMMONSHADER_CONSTANT_BUFFER_API_SLOT_COUNT`, one past the API's 14 slots. The ICB contents are uploaded by `D3D11Initializer::InitShaderIcb()`. The compiler is [05](05-dxbc-spirv-compiler.md); pipelines [04](04-pipelines-and-shaders.md).
- **Class linkage is implemented, not a stub.** `D3D11ClassLinkage` and `D3D11ClassInstance` (`src/d3d11/d3d11_class_linkage.cpp`) track interface types and instances (up to 256 per shader stage, `D3D11ClassInstanceState::MaxInstances`); `SetClassInstances()` writes instance data into a buffer from `AllocInstanceDataBuffer()`. A null-pointer bug in that path was fixed in `42a827ba` [log].
- **Video** (`src/d3d11/d3d11_video.cpp`): `D3D11VideoProcessorEnumerator`, `D3D11VideoProcessor`, input and output views and `D3D11VideoContext::VideoProcessorBlt()` do colour conversion with built-in shaders. `D3D11VideoDevice::CreateVideoDecoder()` (in `d3d11_device.cpp`) is a stub that returns `E_NOTIMPL`, so hardware video decoding is not offered.
- **11-on-12** (`src/d3d11/d3d11_on_12.cpp`): `D3D11On12CreateDevice()` (`src/d3d11/d3d11_main.cpp`) takes an `ID3D12Device` and at least one command queue, warns that "Only one queue supported" when given more, and uses the first; resources are imported (`D3D11_ON_12_RESOURCE_INFO`) and acquired or released with `acquireExternalResource()` / `releaseExternalResource()` on the CS thread. With 11-on-12, explicit flushes are never dropped and fence operations are synchronous.
- **Annotations.** `D3D11UserDefinedAnnotation` becomes Vulkan debug labels only when `DXVK_DEBUG=markers` sets `DxvkDebugFlag::Markers` (`src/d3d11/d3d11_annotation.cpp`); otherwise every call returns early. `DXVK_DEBUG=capture` labels each submission with its flush reason (`m_flushReason`).
- **GDI interop.** `D3D11GDISurface` (`src/d3d11/d3d11_gdi.cpp`) gives `IDXGISurface1::GetDC` a GDI DC made with `D3DKMT_CREATEDCFROMMEMORY` over a system-memory copy (`m_data`, filled through a readback texture); `ae66aacb` releases the device DC it used [log].

## 11. DXGI: factory, swap-chain wrapping, full screen, HDR

**Factory.** `DxgiFactory::DxgiFactory()` (`src/dxgi/dxgi_factory.cpp`) acquires the process-wide `DxvkInstance` (`g_dxvkInstance`) and options (`g_dxgiOptions`, a singleton since `deed3379` [log]). `EnumAdapters1()` wraps `DxvkInstance::enumAdapters()` in a new `DxgiAdapter` per call. `CreateSwapChainForCoreWindow()` is `E_NOTIMPL`. `CreateSwapChainForComposition()` is `E_NOTIMPL` unless `dxgi.enableDummyCompositionSwapchain` creates a window-less dummy, because "some games may rely on them failing on creation".

**Swap-chain layers** (`DxgiFactory::CreateSwapChainBase()`): fill a zero width or height from the window; query the device for `IDXGIVkSwapChainFactory` (D3D11's is `DXGIVkSwapChainFactory`, which creates `D3D11SwapChain`; a D3D12 device implementing the same interface works the same way; anything else is `DXGI_ERROR_UNSUPPORTED`); wrap the result in `DxgiSwapChain`; return a `DxgiSwapChainDispatcher`. The dispatcher's methods are marked `DXVK_HOTPATCHABLE_ARM64EC` (`src/util/util_hotpatch.h`): on ARM64EC and CHPE builds they get a patchable prologue so games and overlays that hook them work under ARM64EC Wine (`c6f453f7`; the first attempt `1f1dfc65` was reverted because MinGW GCC misplaces `ms_hook_prologue` on vtable entries). The x86 counterpart reserves hookable entry bytes on the DXGI entry points that overlays hook (`9370ef15`) [log]. Both matter on the owner's ARM64EC stack [inferred].

**Full screen** (`src/dxgi/dxgi_swapchain.cpp`): `EnterFullscreenMode()` validates scanline order and scaling, finds the output from the window's monitor, changes the display mode (`ChangeDisplayMode()`), saves the window state and calls `wsi::enterFullscreenMode()`, then registers itself in the monitor data and re-applies its gamma ramp. If the constructor's full-screen entry fails, the swap chain is created windowed with a warning instead of failing (`67dba691` [log]). Nested mode changes return `DXGI_STATUS_MODE_CHANGE_IN_PROGRESS`.

**Per-monitor data** (`DXGI_VK_MONITOR_DATA` in `src/dxgi/dxgi_interfaces.h`, kept by `DxgiMonitorInfo`): the full-screen swap chain on that monitor, its frame statistics, gamma curve, last mode, and display metadata. `DxgiOutput::GetFrameStatistics()` forwards to that swap chain; `DxgiOutput::WaitForVBlank()` estimates the next vblank from the last mode's refresh rate and sleeps ("Inaccurate").

**Colour space and HDR.** `ValidateColorSpaceSupport()`: an FP16 swap chain accepts only scRGB (`DXGI_COLOR_SPACE_RGB_FULL_G10_NONE_P709`); every other format accepts sRGB, and HDR10 (`DXGI_COLOR_SPACE_RGB_FULL_G2084_NONE_P2020`) only when `dxgi.enableHDR` is on and the presenter supports it. `SetHDRMetaData()` accepts `NONE` and `HDR10` and passes them to the presenter; other types are `E_INVALIDARG`. `DxgiOptions` forces HDR off for Unreal Engine 4 D3D11 games (an executable ending in `-Win64-Shipping`, or `dxgi.enableUe4Workarounds`, without `d3d12.dll` loaded and without NVAPI), because UE4's AGS path crashes when it sees an HDR10 output (`isHDRDisallowed()`).

**Outputs and modes.** `DxgiOutput::GetDisplayModeList1()` returns nothing for `DXGI_FORMAT_UNKNOWN`, filters host modes by bits per pixel and interlacing, and sorts by width, height, then integer refresh rate. `FindClosestMatchingMode1()` replaces the requested refresh rate with `dxgi.forceRefreshRate` when set. `GetDesc1()` always reports 10 bits per colour and the monitor's current colour space.

## 12. DXGI adapter: what a game sees

`DxgiAdapter::GetAdapterDesc()` (`src/dxgi/dxgi_adapter.cpp`):

- **Vendor and device ID.** `dxgi.customVendorId` and `dxgi.customDeviceId` (four hex digits) replace them. Otherwise an Nvidia GPU is reported as AMD (vendor `0x1002`, device `0x73df`) unless `DXVK_ENABLE_NVAPI=1` or `dxgi.hideNvidiaGpu = False`; NVK follows the same choice unless `dxgi.hideNvkGpu` says otherwise. AMD and Intel are shown unless `dxgi.hideAmdGpu` / `dxgi.hideIntelGpu` are True; Intel is also hidden once an old XeSS DLL (before 2.0.2.68, not a Wine builtin) is loaded, decided once per process (`DxgiOptions::shouldHideIntelGpu()`, `ad73cfe0`). A Qualcomm GPU is never hidden: `hideGpu` tests only the NVIDIA, AMD and Intel IDs (unlike D3D9, which from v2.7 hides every other vendor, [07](07-d3d9-and-d3d8.md#3-the-adapter-what-a-game-sees-and-what-that-switches-on)). The phone's DXGI log shows vendor 0x5143 [F7: `kit/wine/results/2026-12-02-d3d12-probe-1.txt`, the container's DXVK, not the pin].
- **Description** is the Vulkan device name, or `dxgi.customDeviceDesc`.
- **Memory.** `DedicatedVideoMemory` is the largest device-local heap; `SharedSystemMemory` the sum of the other heaps, or the device memory when there are none. A size that is an exact multiple of 4 GiB loses 32 MiB. `dxgi.maxDeviceMemory` and `dxgi.maxSharedMemory` (MiB) cap them, and 32-bit processes are capped at 3 GiB. An integrated GPU linked to a discrete one reports 512 MiB dedicated.
- **Budgets.** `QueryVideoMemoryInfo()` sums budget and usage from `getMemoryHeapInfo()` over device-local heaps for `DXGI_MEMORY_SEGMENT_GROUP_LOCAL`, and, on a unified-memory adapter (`isUnifiedMemoryArchitecture()`), for `DXGI_MEMORY_SEGMENT_GROUP_NON_LOCAL` too, because Unreal Engine treats a missing non-local heap as "a 15-year old Intel IGP" (`02e2028c` [log]). `AvailableForReservation` is half of each heap.
- **`CheckInterfaceSupport()`** succeeds for `IDXGIDevice`, `ID3D10Device` and `ID3D10Device1`, and reports a UMD version of 35.0 with low part `0x0013270f` on Nvidia (so the public version decodes to 999.99) and `0xffffffff` otherwise.

On the owner's phone a game sees one figure twice: the probe's DXGI log reports "video memory 11327 MB, shared 11327 MB" [F7: `kit/wine/results/2026-12-02-d3d12-probe-1.txt`, the container's DXVK], which is the one-heap case above (`SharedSystemMemory` falls back to the device memory). That both segment groups then get the same budget is [inferred] from `isUnifiedMemoryArchitecture()`; the heap layout is in [09](09-vulkan-requirements-and-drivers.md#10-the-owners-phone).

## 13. Direct3D 10 on top of D3D11

`src/d3d10/` is compiled into `d3d11.dll` (`d3d10_src` in `src/d3d11/meson.build`); the `enable_d3d10` build option (default true) only adds `d3d10core.dll`. Each D3D11 object embeds a D3D10 wrapper (`m_d3d10` in `D3D11Buffer`, `D3D11SamplerState` and the others) whose methods forward to it; `D3D10Device` forwards to the immediate context (`D3D10Device::DrawIndexed()` calls `m_context->DrawIndexed()`). `d3d10core.dll` (`src/d3d10/d3d10_core.cpp`) exports `D3D10CoreCreateDevice()`, which calls `D3D11CoreCreateDevice()`. No `d3d10.dll` or `d3d10_1.dll` is built (`src/meson.build`, `src/d3d10/meson.build`); a game's D3D10 runtime DLLs must come from elsewhere and reach DXVK through `d3d10core` [inferred from the build files].

## 14. Front-end options

Read in `D3D11Options::D3D11Options()` and `DxgiOptions::DxgiOptions()`. Per-game values live in `src/util/config/config.cpp`; the most used there are `d3d11.cachedDynamicResources` (23 games), `dxgi.hideNvidiaGpu` and `dxgi.customVendorId` (13 each). GTA V (`\\GTA5\.exe$`) gets `d3d11.cachedDynamicResources = vi` for "performance issues".

| Option | Default | Effect |
|---|---|---|
| `d3d11.forceComputeLdsBarriers` | false | compiler flag `InsertSharedMemoryBarriers` |
| `d3d11.forceComputeUavBarriers` | false | compiler flag `InsertResourceBarriers` |
| `d3d11.relaxedBarriers`, `d3d11.relaxedGraphicsBarriers` | false | barrier-control flags, section 9 |
| `d3d11.maxTessFactor` | 0 (off) | caps tess factors; the header says 8 to 64 |
| `d3d11.samplerAnisotropy` | -1 (off) | forced anisotropy for linear-min samplers |
| `d3d11.samplerLodBias` | 0.0, clamped −2…1 | added bias for linear samplers |
| `d3d11.clampNegativeLodBias` | false | bias at least 0 |
| `d3d11.forceSampleRateShading` | false | compiler flag `EnableSampleRateShading` |
| `d3d11.disableMsaa` | false | sample count 1 for textures, compiler flag `DisableMsaa`, resolves become copies |
| `d3d11.cachedDynamicResources` | "" | letters `c v i r a` (constant, vertex, index, shader resource, all); unknown letters warn; forced to all when `dxgitrace.dll` (apitrace) is loaded |
| `d3d11.enableContextLock` | false | always lock the immediate context |
| `d3d11.exposeDriverCommandLists` | true | `DriverCommandLists`, section 5 |
| `d3d11.reproducibleCommandStream` | false | flush only on explicit flushes; infinite submission timeout (`879fdc82`) |
| `d3d11.disableDirectImageMapping` | false | never `D3D11_COMMON_TEXTURE_MAP_MODE_DIRECT` for textures |
| `d3d11.ignoreExplicitFlush` | false | drop `Flush()` without an event |
| `d3d11.maxFeatureLevel` | none | replaces the feature level computed from the device when device creation checks the requested levels: it can lower it, and can also raise it past what the device supports, because `D3D11Device::GetMaxFeatureLevel()` returns a matching value without checking (section 3) |
| `dxgi.maxFrameLatency`, `dxgi.deferSurfaceCreation` | 0, false | read by `D3D11Options`; see [08](08-presentation-and-frame-pacing.md) |
| `dxgi.customVendorId`, `dxgi.customDeviceId`, `dxgi.customDeviceDesc` | none | section 12 |
| `dxgi.maxDeviceMemory`, `dxgi.maxSharedMemory` | 0 (off), MiB | section 12 |
| `dxgi.hideNvidiaGpu`, `dxgi.hideNvkGpu`, `dxgi.hideAmdGpu`, `dxgi.hideIntelGpu` | Auto | section 12 |
| `dxgi.enableHDR` | `DXVK_HDR=1` | section 11 |
| `dxgi.enableUe4Workarounds` | false | treat the game as UE4 for the HDR rule |
| `dxgi.enableDummyCompositionSwapchain` | false | section 11 |
| `dxvk.maxFrameRate` (else `dxgi.maxFrameRate`), `dxgi.syncInterval`, `dxgi.forceRefreshRate` | 0, -1, 0 | see [08](08-presentation-and-frame-pacing.md); `forceRefreshRate` also changes mode matching |
| `DXVK_SHADER_DUMP_PATH` (environment only) | empty | `shaderDumpPath` |

## Invariants

- **I1.** Methods that may change dirty bindings must clear the dirty bit *before* binding, because an implicit flush inside the bind runs `ApplyDirtyNullBindings()` and would null the slot again (comment in `D3D11ImmediateContext::ApplyDirtyNullBindings()`). Symptom: a resource unbound after a flush, missing textures.
- **I2.** `GetCurrentSequenceNumber()` returns the last dispatched sequence number when the current chunk is empty, "to prevent deadlocks"; tracking a resource with `m_csSeqNum + 1` after a flush would wait for a chunk that never comes.
- **I3.** A buffer's map pointer is the newest slice on the app thread (`DiscardSlice()`), ahead of the CS thread. Anything that reads `GetMapPtr()` for the CS thread's view of the buffer is wrong.
- **I4.** Deferred-context chunks are not `SingleUse` and contain only copyable lambdas (`D3D11ContextObjectForwarder<true>` copies instead of moving). Symptom of a move: the second execution of a command list sees moved-from objects.
- **I5.** Every state object of a kind is unique per description (`D3D11StateObjectSet::Create()`). The setters' pointer comparisons rely on it.
- **I6.** `D3D11Device::CreateShaderModule()` must see every resource declaration to build the binding mask; a shader whose bindings are missing from the mask is never re-bound lazily (missing resources only after a null bind).
- **I7.** The initializer's chunks go to the high-priority queue and are flushed before every immediate-context chunk (`EmitCsChunk()` calls `FlushInitCommands()`). Symptom when bypassed: first use of a resource reads uninitialised memory.

## Pitfalls

- **P1. Assuming `Flush()` submits.** On Turnip (`preferRenderPassOps`) it is dropped while a multisampled pass is unresolved, and with `d3d11.ignoreExplicitFlush` always; `c276b56b` says the heuristic "may or may not cause deadlocks in some cases" [log].
- **P2. `MAP_WRITE` on a buffer the GPU is writing.** It stalls the app thread until the GPU is done; the rename shortcut only applies when the GPU only reads and the memory is host-cached. On a phone, whether the memory type is cached decides which path is taken [inferred].
- **P3. Reading `DO_NOT_WAIT` as honoured.** It is dropped for `BUFFER`-mode textures (`MapImage()`).
- **P4. Wrong map type from flags.** `IDXGISurface::Map` decoded `DXGI_MAP_READ | DXGI_MAP_WRITE` with `|` tests, turning every write into read-write (`5c3437c3`) [log].
- **P5. Converting descriptors field by field.** `ForcedSampleCount` was dropped when a `D3D11_RASTERIZER_DESC1` became a `DESC2` (`ef3ef871`); `DepthPitch` ignored the extra planes of multi-plane formats (`80c80bf1`) [log].
- **P6. Stencil-reference export is tied to the conservative-rasterisation tier.** `CreateShaderModule()` refuses a shader that writes `oStencilRef` unless `GetConservativeRasterizationTier()` is at least tier 2, although the feature reported to the game is `PSSpecifiedStencilRefSupported`. The tier is 0 below feature level 11_1 or without `VK_EXT_conservative_rasterization`. Looks unintended [inferred]; verify with a stencil-export shader on a device without conservative rasterisation.
- **P7. Slot 64 and up in `DirtyShaderResource()`.** It shifts `uint64_t(1u) << Slot` with `Slot` up to 127 while indexing the 64-bit word `Slot / 64`. Shifting by 64 or more is undefined in C++; x86-64 and AArch64 shift instructions use the count modulo 64, which gives the intended bit, but a compiler may assume it cannot happen [inferred]. `DirtyComputeUnorderedAccessView()` has no such issue (64 UAV slots).
- **P8. Expecting predication to skip draws.** It never does (section 9).
- **P9. Throttle loops.** Allocation limits that are not aligned to the allocator's granularity can make a wait condition unreachable (`3200bb10`) [log].

## How to change it

- **A game workaround option.** Add the field and default to `src/d3d11/d3d11_options.h`, read it in `d3d11_options.cpp` with `config.getOption<…>("d3d11.name", default)`, use it at one place, add the game to `src/util/config/config.cpp`, and document it in `dxvk.conf`. Exemplar: `4b4bbc5f` (option), `e5d0d10b` (game entry), `99f36bf5` (documentation), three separate commits. Keep the commit message short and about why ([00-ai-rules.md](../00-ai-rules.md#dxvk)).
- **A mapping fix.** Change `MapBuffer()`/`MapImage()` or `DetermineMapMode()` and say which game shows the stall or corruption. Exemplars: `5c3437c3` (flag decoding), `80c80bf1` (layout). Check with the `Map` flush reasons under `DXVK_DEBUG=capture` and a frame capture.
- **A missing interface method.** Find the stub (they log `Stub` or `Not implemented` once with a `static bool s_errorShown`), return the documented value, and keep the once-only log. Exemplars: `a26a504c` (`RegisterDeviceRemovedEvent()` stub for React Native apps), `224969e2` (`SetExceptionMode()` reports success). A new interface needs the GUID in `QueryInterface()` of the owning object (`D3D11DXGIDevice::QueryInterface()` for device interfaces), as `b9301120` did for `IDXGIVkInteropBuffer`.
- **A new feature report.** Set it in `D3D11DeviceFeatures::D3D11DeviceFeatures()` at the right feature level, and if shaders depend on it, add the matching refusal to `CreateShaderModule()`.

## How to check

- `d3d11.log` and `dxgi.log` (`DXVK_LOG_PATH`, `DXVK_LOG_LEVEL=info` or `debug`): "D3D11InternalCreateDevice: Maximum supported feature level", "Using feature level", "DXGI: Hiding actual GPU, reporting", "Detected XeSS usage", shader refusals naming the shader hash.
- `DXVK_DEBUG=capture` plus a Vulkan capture: each submission carries its reason ("Explicit Flush", "Query read-back", "Map <name> (MAP_READ_WRITE)", "Fence signal").
- Stalls on the app thread: a `Map` reason in the capture, or the app thread blocked in `DxvkDevice::waitForResource()`.
- Behaviour against Windows: DXVK has no D3D11 conformance suite in tree; compare with the D3D11 tests in Wine's dlls/d3d11/tests directory [lead: not in the pinned tree].

## In flux at the pin

- Submission synchronisation was reworked in October 2026 (`1cad6cd1`, `984bc316`) and the in-flight cap added on 31 October (`f8637768`).
- Presentation-side D3D11 code moved a lot in August to November 2026: incremental present and composition (`67768fb4`, `ba62c427`), scaling modes (`9c4ee211`), Reflex re-implemented (`bf621af8`), `endFrame` at present (`979c648e`). See [08](08-presentation-and-frame-pacing.md).
- Buffer render-target views are new (`29425878`, `8f351eb9`, `cf824cc3`, August 2026).
- The XeSS vendor workaround was rewritten on 18 November (`ad73cfe0`) after two earlier versions (`dbfb8677`, `4ccfdabd`).
- Hot-patchable dispatcher entries landed, were reverted and re-landed within three days in November (`1f1dfc65`, `7046b43a`, `c6f453f7`).

## Terms

- **CS thread / chunk**: the worker that runs recorded lambdas against `DxvkContext`, and the 16 KiB block they are recorded in ([02](02-device-context-and-cs-thread.md)).
- **Lazy binding**: recording a bind as a dirty bit and applying it at the next draw or dispatch.
- **Binding mask**: per shader, which constant buffers, samplers, SRVs and UAVs it declares (`D3D11BindingMask`).
- **Discard / rename**: giving a buffer new backing memory so the CPU can write without waiting for the GPU (`invalidateBuffer`).
- **Map mode**: how a resource is exposed to `Map`: `NONE`, `DIRECT`, `BUFFER`, `DYNAMIC`, `STAGING`.
- **Sequence number**: the CS chunk number at which a resource was last used, for waiting on it.
- **Tiler**: a GPU that renders in tiles (Adreno); DXVK detects it through `preferRenderPassOps`.

## Not covered

- View creation (`src/d3d11/d3d11_view_srv.cpp`, `d3d11_view_rtv.cpp`, `d3d11_view_uav.cpp`, `d3d11_view_dsv.cpp`) and format tables (`src/dxgi/dxgi_format.cpp`) were not read in depth.
- `d3d11_swapchain.cpp` is only summarised; [08](08-presentation-and-frame-pacing.md) owns it.
- `d3d11_video.cpp` shaders and colour handling, `d3d11_gdi.cpp` internals, D3DKMT shared-handle code, and the D3D10 wrappers method by method were not read.
- Tiled-resource mapping (`UpdateTileMappings()`) was read only for its entry points.
- Nothing here was measured on the phone except the vendor ID and memory figures quoted from the probe's DXGI log (section 12); Turnip memory types and heaps were not read for this file.

<!-- anchors-ignore: D3D11On12Device ID3D11On12Device1_DXVK IDXGIVkInteropBuffer | GUID names declared in the project's own headers are fine; listed in case the checker's tokeniser splits them -->

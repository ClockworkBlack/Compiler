# The Direct3D 9 and Direct3D 8 front ends

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** a D3D9 or D3D8 game renders wrongly in fixed function, fog, alpha test or point sprites; it stalls in `Lock`; it runs out of address space; `Reset` fails or the device never comes back; it needs a special depth format or a vendor hack; you are about to add a `d3d9.*` or `d3d8.*` option, change a locking rule or touch the fixed-function shaders.
> **Read first:** [02](02-device-context-and-cs-thread.md) (the CS thread, chunks, the flush tracker). Buffers and memory in the core are [03](03-memory-and-resources.md); pipelines and spec constants [04](04-pipelines-and-shaders.md); the SM1–3 compiler is in dxbc-spirv, [05](05-dxbc-spirv-compiler.md); the present path, frame latency and frame-rate limits are [08](08-presentation-and-frame-pacing.md); Vulkan features and Turnip are [09](09-vulkan-requirements-and-drivers.md). The D3D11 counterpart is [06](06-d3d11-and-dxgi.md).
> **Covers:** `src/d3d9/` (the device by mechanism; `d3d9_device.cpp` has more than 9,000 lines and was read by function), `src/d3d8/`, the `d3d9.*` and `d3d8.*` entries of `src/util/config/config.cpp`, and their history from June 2025 to the pin.

## 1. The model in one screen

```text
Direct3DCreate9 ─► D3D9InterfaceEx ─► D3D9Adapter (identity, caps, D3D9VkFormatTable) ─► D3D9DeviceEx
Direct3DCreate8 ─► D3D8Interface ─► d3d9::Direct3DCreate9 + IDxvkLegacyD3DInterfaceBridge (D3D8 mode)
app thread:  SetRenderState/SetTexture/... ─► m_state + D3D9DeviceDirtyFlag bits (nothing sent yet)
             Draw*  ─► UploadPerDrawData ─► PrepareDraw (flush dirty state: CS lambdas, constants, spec data)
                     ─► EmitCsCmd(D3D9CmdType::Draw) or append to the previous draw command (batching)
             Lock   ─► flag rules ─► discard (rename) | no wait | WaitForResource ─► pointer into a mapping buffer
             Unlock ─► FlushBuffer/FlushImage (DEFAULT pool) or mark "needs upload at draw" (MANAGED, SYSTEMMEM)
CS thread:   DxvkContext; one D3D9ConstantBuffer ring per kind of constants; FF = two GLSL ubershaders
```

- **D3D9 state is kept on the app thread and flushed lazily.** Setters write `m_state` and set bits in `m_dirty` (`D3D9DeviceDirtyFlag`, `src/d3d9/d3d9_device.h`); `D3D9DeviceEx::PrepareDraw()` turns the dirty bits into CS commands at the next draw. D3D9 games change state between almost every draw, so sending each change at once would cost more [inferred].
- **One device lock, not a context.** Every API entry takes `LockDevice()`, a `sync::ScopedDeviceGuard` that is a no-op unless the game created the device with `D3DCREATE_MULTITHREADED` (`m_multithread`, `D3D9Multithread` in `src/d3d9/d3d9_interop.h`).
- **Fixed function is two ubershaders, specialised by spec constants.** `D3D9FFShaderModuleSet` (`src/d3d9/d3d9_fixed_function.cpp`) builds one vertex and one fragment shader from `src/d3d9/shaders/`; the FF state goes into `D3D9SpecData` and push data, not into a shader key (section 5).
- **Programmable SM1–3 shaders go through dxbc-spirv.** `dxbc_spv::sm3::Converter` in `src/d3d9/d3d9_shader.cpp`; the old DXSO compiler is gone (`aeb0f217`).
- **Locking decides performance.** `D3D9DeviceEx::LockBuffer()` and `LockImage()` rewrite the game's flags before acting on them (sections 7 and 8).
- **D3D8 is a thin translator.** `src/d3d8/` wraps every object around its D3D9 twin, rewrites D3D8 shaders into D3D9 tokens, and uses a private bridge interface for the few things D3D9 cannot express (section 12).

## 2. Map

| Area | Files | Key symbols |
|---|---|---|
| Entry, interface, adapter | `d3d9_main.cpp`, `d3d9_interface.cpp`, `d3d9_adapter.cpp`, `d3d9_monitor.cpp` | `D3D9InterfaceEx`, `D3D9Adapter::CacheIdentifierInfo()`, `CheckDeviceFormat()` |
| Device and state | `d3d9_device.{h,cpp}`, `d3d9_state.{h,cpp}` | `D3D9DeviceEx`, `D3D9DeviceDirtyFlag`, `D3D9SpecData`, `D3D9PushData`, `D3D9TextureSlotTracking` |
| Constants | `d3d9_constant_buffer.*`, `d3d9_constant_copy.*`, `d3d9_constant_layout.h`, `d3d9_constant_set.h` | `D3D9ConstantBuffer`, `D3D9ConstantBufferCopyArgs`, `UpdateShaderConstants()` |
| Shaders | `d3d9_shader.*`, `d3d9_shader_analysis.*`, `d3d9_shader_validator.*`, `d3d9_vertex_declaration.*` | `D3D9CommonShader`, `D3D9ShaderModuleSet`, `D3D9ShaderResourceMapping`, `D3D9ShaderValidator` |
| Fixed function | `d3d9_fixed_function.*`, the `d3d9_fixed_function_frag.glsl` family in `src/d3d9/shaders/` | `D3D9FFShaderModuleSet`, `UpdateFixedFunctionVS()`, `UpdateFixedFunctionPS()` |
| Software vertex processing | `d3d9_swvp_emu.*` | `D3D9SWVPEmulator`, `D3D9SWVPShaderGenerator` |
| Buffers | `d3d9_common_buffer.*`, `d3d9_buffer.*` | `D3D9CommonBuffer`, `D3D9_COMMON_BUFFER_MAP_MODE_BUFFER`, `D3D9_COMMON_BUFFER_MAP_MODE_DIRECT` |
| Textures and surfaces | `d3d9_common_texture.*`, `d3d9_texture.*`, `d3d9_surface.*`, `d3d9_volume.*`, `d3d9_subresource.h` | `D3D9CommonTexture`, `D3D9_COMMON_TEXTURE_MAP_MODE`, `DetermineMapMode()` |
| Formats | `d3d9_format.*`, `d3d9_format_helpers.*`, `src/d3d9/shaders/d3d9_convert_yv12.comp` and its siblings | `D3D9VkFormatTable`, `D3D9FormatHelper`, `D3D9ConversionFormat_YUY2` |
| Initial data | `d3d9_initializer.*` | `D3D9Initializer` |
| State blocks, queries | `d3d9_stateblock.*`, `d3d9_query.*` | `D3D9StateBlock`, `D3D9CapturedStateFlag`, `D3D9Query` |
| Presentation objects | `d3d9_swapchain.*`, `d3d9_window.*`, `d3d9_cursor.*` | `D3D9SwapChainEx`, `ResetSwapChain()`, `NotifyWindowActivated()` |
| Interop and extras | `d3d9_interop.*`, `d3d9_on_12.*`, `d3d9_bridge.*`, `d3d9_annotation.*`, `d3d9_hud.*` | `IDxvkLegacyD3DDeviceBridge`, `IDxvkLegacyD3DInterfaceBridge` |
| Address-space saving (32-bit) | `src/util/util_unmap.{h,cpp}` | `MemoryFilePool`, `MemoryFile`, `DXVK_USE_UNMAPPABLE_MEMORY` |
| Options | `d3d9_options.*`, `src/d3d8/d3d8_options.*` | `D3D9Options`, `D3D8Options` |
| D3D8 | `src/d3d8/` | `D3D8Interface`, `D3D8Device`, `TranslateVertexShader8()` |

## 3. The adapter: what a game sees, and what that switches on

`D3D9Adapter::CacheIdentifierInfo()` (`src/d3d9/d3d9_adapter.cpp`) starts from the Vulkan vendor and device ID, applies `d3d9.customVendorId` and friends, and then hides every GPU that is not NVIDIA, AMD or Intel:

```cpp src=src/d3d9/d3d9_adapter.cpp
      bool hideGpu = (m_vendorId == uint32_t(DxvkGpuVendor::Nvidia) && hideNvidiaGpu)
                  || (m_vendorId == uint32_t(DxvkGpuVendor::Amd) && options.hideAmdGpu)
                  || (m_vendorId == uint32_t(DxvkGpuVendor::Intel) && options.hideIntelGpu)
                  // Hide the GPU by default for other vendors (default to reporting AMD)
                  || isNonclassicalVendorId;
```

With the defaults (`hideAmdGpu` false) the fallback is "AMD Radeon RX 6700 XT", vendor `0x1002`, device `0x73df`; with `hideAmdGpu` it is "NVIDIA GeForce RTX 3060" (`0x10de`, `0x2487`) unless `hideNvidiaGpu` is also set, then "Generic Graphics Card" (`0xdead`, `0xbeef`). The three kept IDs are `DxvkGpuVendor` (`src/dxvk/dxvk_adapter.h`): `0x1002`, `0x10de`, `0x8086`; a `d3d9.customVendorId` skips the hiding altogether. **On an Adreno the D3D9 front end therefore reports itself as an AMD card**, from DXVK 2.7 on (`d121ec5d` [log], first in v2.7; on GameNative's default 2.4.1-gplasync, `D3D9Adapter::GetAdapterIdentifier()` passes the real vendor ID unless `d3d9.customVendorId` is set [src: `src/d3d9/d3d9_adapter.cpp` at v2.4.1], so neither the masking nor the vendor-keyed branches below see AMD there): Qualcomm's vendor ID, 0x5143 on the phone [F7: `kit/wine/results/2026-12-02-d3d12-probe-1.txt`], is not one of the three, and the log says "Detected nonclassical vendor ID". That one value then drives behaviour, because the front end branches on `m_adapter->GetVendorId()`, the reported ID, not the real one:

- `D3D9VkFormatTable::D3D9VkFormatTable()` is built after the identity "to be used" is known: `D16_LOCKABLE` is offered only when the reported vendor is AMD, `D32F_LOCKABLE` unless it is Intel, `D24FS8` only on Intel, and DF16/DF24 unless it is NVIDIA (and `d3d9.supportDFFormats` is on).
- `SetRenderState(D3DRS_POINTSIZE, …)` accepts AMD's driver hacks (alpha to coverage via `A2M1`/`A2M0`, `RESZ` depth resolve, `INST`) only when the vendor is AMD (`A2M1`/`A2M0` and `INST` not in D3D8 mode); on `D3DRS_ADAPTIVETESS_Y`, the `ATOC` alpha-to-coverage hack only when it is not AMD, and `COPM` and `SSAA` (both only logged as unsupported) only on NVIDIA; the NVIDIA depth-bounds hack (`NVDB`, `IsNVDepthBoundsTestEnabled()`) only on NVIDIA.
- `SupportsVCacheQuery()` is NVIDIA only. `hideIntelGpu` defaults to **true**, so Intel is reported as AMD too.

Why: D3D9 games pick render paths, and even refuse to start, by vendor ID (profile comments in `config.cpp` such as "Avoids card not recognized error"); that AMD is chosen because DXVK implements its D3D9 hacks most fully is [inferred]: the code only says "default to reporting AMD". What breaks: setting `d3d9.customVendorId` changes which hacks and formats exist, not just a string.

`GetAvailableTextureMem()` reports `m_availableMemory` clamped to `0xfff00000` and rounded down to 1 MiB; it starts (`DetermineInitialTextureMemory()`) at the adapter's device plus system memory, capped at `d3d9.maxAvailableMemory` (4096 MiB) minus one byte, then minus 8 MiB "reserved". `EvictManagedResources()` does nothing.

## 4. The device: state, dirty flags, CS commands and draw batching

**State.** `m_state` holds the D3D9 state (render states, sampler states, transforms, lights, textures, streams, constants); `m_dirty` holds `D3D9DeviceDirtyFlag` bits such as `Framebuffer`, `InputLayout`, `Fog`, `FFVertexData`, `FFPixelShader`, `PushDataShared`, `SpecializationEntries`. Setters filter redundant calls, record into a state block when `ShouldRecord()` (section 11), and set a dirty bit. Textures have their own bit masks in `D3D9TextureSlotTracking` over 21 slots (16 pixel, 1 displacement map, 4 vertex): `bound`, `needsUpload`, `needsMipGen`, `textureDirty`, `samplerStateDirty`, `unresolvableHazardRT`, `unresolvableHazardDS` and the per-slot type bits.

**PrepareDraw.** `D3D9DeviceEx::PrepareDraw()` runs, in order: the FF pixel shader if dirty; `EmitFeedbackLoopBarriers()` for unresolvable render-target or depth hazards; `FlushBuffer()` for vertex buffers that need an upload; `UploadManagedTextures()` and `GenerateTextureMips()` for used slots; the index buffer; fog, framebuffer, viewport and scissor; samplers and textures; blend, depth-stencil, rasteriser, depth-bias, multisample and alpha-test state; `UpdateClipPlanes()`; `UpdatePointMode()`; vertex-shader constants or `UpdateFixedFunctionVS()`; `BindInputLayout()`; pixel-shader constants; sampler spec data; shared pixel data (texture-stage constants and bump-environment matrices); the depth-bounds hack; `BindSpecConstants()`; vertex and index buffers; `UpdatePushData()`. Order matters: uploads are recorded before the bindings that read them.

**CS commands.** `EmitCs()` records a lambda into `m_csChunk`; when the chunk is full it calls `EmitCsChunk()` and `ConsiderFlush(GpuFlushType::ImplicitWeakHint)` ([02](02-device-context-and-cs-thread.md)). Since `d4b5dff4` (June 2026) the front end has typed commands like D3D11: `EmitCsCmd<T>(D3D9CmdType, count, lambda)` records a lambda plus an array of `T`, and `m_csDataType`/`m_csData` remember the last one. `DrawPrimitive()` and `DrawIndexedPrimitive()` append a `VkDrawIndirectCommand` (or the indexed form) to the previous command with `pushData()` when `m_csDataType` is still `D3D9CmdType::Draw`; any other `EmitCs()` in between resets it (`4322877d`, "Batch draw calls with no state changes in between"). The comment in `DrawPrimitive()` notes that "D3D9 does not do non-indexed instanced draws".

```cpp src=src/d3d9/d3d9_device.cpp
  void D3D9DeviceEx::EmitCsChunk(DxvkCsChunkRef&& chunk) {
    // Flush init commands so that the CS thread
    // can processe them before the first use.
    m_initializer->FlushCsChunk();

    // Reset last CS command since it is no longer safe to access
    m_csDataType = D3D9CmdType::None;
    m_csData = nullptr;

    // Constant buffers may hold a pointer into the current chunk,
    // reset that here so the data won't get overwritten.
    for (auto& cbv : m_constantBuffers)
      cbv.ResetStreamCommand();

    m_csSeqNum = m_csThread.dispatchChunk(std::move(chunk));
  }
```

`InjectCsChunk()` sends initialiser and other out-of-band chunks to `DxvkCsQueue::HighPriority`. `GetMaxFlushType()` returns `ExplicitFlush` with `d3d9.reproducibleCommandStream`, `ImplicitStrongHint` on tilers (`preferRenderPassOps`, true on Turnip, see [09](09-vulkan-requirements-and-drivers.md)), else `ImplicitWeakHint`.

**FPU.** `SetupFPU()` sets the x87/SSE control word the way Windows D3D9 does unless the game passed `D3DCREATE_FPU_PRESERVE`.

## 5. Fixed function at the pin

Since May–June 2026 there is no generated FF shader per state: the legacy builder (`cf983c1a`), the VS key and the FF PS key (`56b54d8f`) were removed. What is there:

- **Two ubershaders.** `src/d3d9/shaders/d3d9_fixed_function_vert.vert` (728 lines) and `d3d9_fixed_function_frag.glsl` (626 lines, included by `d3d9_fixed_function_frag.frag` and by `d3d9_fixed_function_frag_sample.frag`), with `d3d9_fixed_function_common.glsl`. They are compiled to SPIR-V at build time and wrapped by `D3D9FFShaderModuleSet::buildVs()`/`buildFs()` as `DxvkSpirvShader`s. `buildFs()` picks the per-sample variant when `d3d9.forceSampleRateShading` is set.
- **State as spec data.** `D3D9SpecData` (`src/d3d9/d3d9_state.h`) packs alpha test, point sprite, clip-plane count, Dref scale, fog modes, the projected-texture mask, sampler types and modes, and the eight texture stages' ops and arguments into dwords. The GLSL sees the same layout as the uniform block `SpecConsts` in set 3. `BindSpecConstants()` sends it with `DxvkContext::setSpecConstants()`; how the backend turns it into real specialisation constants or a fallback buffer is [04](04-pipelines-and-shaders.md). Why: one shader, many pipeline variants keyed by a few dwords, instead of thousands of generated shaders (`058fd7fe` moved the logic to the backend).
- **Per-draw values as push data and constant buffers.** `D3D9SharedPushData` (fog colour, density, end, scale), `D3D9FfvsPushData` (point-scale factors), the `VSFixedFunction` constant buffer (matrices, lights, material, viewport inverse for pre-transformed vertices), `VSVertexBlendData` (a storage buffer, for indexed vertex blending), `VSClipPlanes`, `PSShared` (`D3D9SharedPS`: per-stage `D3DTSS_CONSTANT` and bump-environment data), and `D3D9FfpsPushData` (the texture factor).
- **The vertex side.** `UpdateFixedFunctionVS()` decides vertex-blend mode from `D3DRS_VERTEXBLEND`, the declaration (`D3D9VertexDeclFlag::HasBlendWeight`, `HasBlendIndices`, `HasPositionT`), and fills the viewport inverse for `POSITIONT` vertices including whether Z test is on. Normals use `tryInverse(WorldView).value_or(Matrix4(1.0f))`: a non-invertible world-view leaves normals untransformed, "what happens on native" (`82bf8b1e`).
- **Fog.** `UpdateFog()`: Z fog only when the projection matrix is not perspective (`ComputeWNearFar()` returns 1,1), otherwise W fog; pre-transformed vertices always use W (`299af25c`, `9adfbcad`, `ec040172`). `fogDistanceScale` is `1/(end − start)` or `FLT_MAX` when end equals start (`ef81c30f`).
- **Alpha test** is a compare op in spec data (`BindAlphaTestState()`, `setAlphaCompareOp()`), applied by `discard` in the shaders; the precision nibble comes from `GetAlphaTestPrecision()` for the bound render target.
- **Point size and sprites.** `UpdatePointMode()` turns point scale on only for point lists drawn by the FF vertex path without `POSITIONT`, and scales `D3DRS_POINTSCALE_A`, `D3DRS_POINTSCALE_B` and `D3DRS_POINTSCALE_C` by `1/height²`.
- **Clip planes.** `UpdateClipPlanes()` writes the enabled non-zero planes compactly and zeroes the rest; the count is spec data. Pre-transformed vertices are not clipped (`3a4c6fa3`).
- **Texture stages.** The ops are interpreted in the fragment ubershader, including quirks such as `D3DTOP_PREMODULATE` (`39e1d414`) and colour output discarded for depth-only rendering (`a4653815`). A null texture sampled in FF returns what the hardware returns: returning a null vector was an AMD quirk and was reverted (`7d248817` reverting `0b49a398`).

What breaks: any FF input added to the GLSL must also be packed in `D3D9SpecData` or the push data and marked dirty in the matching setter, or the shader reads stale state with no error.

## 6. Programmable shaders, constants and samplers

**Compilation.** `D3D9CommonShader` (`src/d3d9/d3d9_shader.h`) hands the token stream to `dxbc_spv::sm3::Converter` with `fastFloatEmulation` (when `d3d9.floatEmulation` resolves to `Enabled`), `isSWVP`, and `forceDynamicTextureType` (from `d3d9.forceSamplerTypeSpecConstants`) ([05](05-dxbc-spirv-compiler.md)). `D3D8` mode enforces Shader Model 1 (`ed071005`).

**Float emulation on the phone.** `D3D9Options::D3D9Options()` resolves `auto` to `Strict` only on RADV, NVK, AMDVLK ≥ 2.0.316 and NVIDIA ≥ 565.57.1 (`hasMulz`); everything else, Turnip included, gets `Enabled`: the faster emulation of D3D9's `0 × anything = 0` rule. With `Enabled`, constant copies also flush NaNs (`copyArgs.flushNan`). `d3d9.useFP16` defaults to off; `Auto` would mean "on where there is no `hasMulz`" (`94c313b5`).

**Constant buffers.** `D3D9ShaderResourceMapping::CbvIndex` has seven kinds: `VSClipPlanes`, `VSFixedFunction`, `VSVertexBlendData`, `VSStaticConstants`, `VSDynamicConstants`, `PSShared`, `PSStaticConstants`. Each is a `D3D9ConstantBuffer` ring:

- `Alloc()` hands out the next aligned range and records `bindUniformBufferRange` for it; when the ring (1 MiB for shader constants, 64 KiB for the rest) is full it renames the buffer with `invalidateBuffer` and starts at 0.
- Alignment is at least a cache line and at least the device's uniform and storage offset and robustness alignments (`DetermineAlignment()`), so copies write whole lines.
- `DetermineDmaUsage()`: with `d3d9.deviceLocalConstantBuffers` at `Auto`, only discrete GPUs write to a host buffer and copy to a device-local one with a `StreamCommand` that grows while consecutive allocations stay in the same chunk. Otherwise one host-visible buffer is written by the CPU and read by the GPU. Upstream Turnip always reports `VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU` (Mesa, src/freedreno/vulkan/tu_device.cc, at the Mesa pin), so on Turnip shaders read constants from host-visible memory; for the phone this is [inferred], since its Turnip fork build was not read.
- `UpdateShaderConstants()` (templated on the stage) splits data into a static part (bools, ints, and floats that are never dynamically indexed) and, for vertex shaders that index floats dynamically, a dynamic part sized to the constants the game actually changed plus one zero entry, so an out-of-range relative address reads zeros. Layouts are per shader and deduplicated globally (`5a78c391`, `68799dbf`).

Why the split [inferred]: SM2/3 vertex shaders address `c[a0.x + n]`; only those need a buffer large enough for every constant, the rest can be packed tight.

**Samplers.** Sampler type (2D, cube, volume), "null or unused", Fetch4, depth compare and the Dref clamp go into spec data per slot; `EnsureSamplerLimit()` keeps the live sampler count under `DxvkSamplerPool::MaxSamplerCount`. `d3d8.scaleDref` sets the Dref scale bits (a D3D8 quirk, read in `d3d9_options.cpp` as `drefScaling`).

## 7. Buffers and the draw paths

`D3D9CommonBuffer` (`src/d3d9/d3d9_common_buffer.cpp`) has two map modes:

| Mode | When | Memory | Lock returns |
|---|---|---|---|
| `D3D9_COMMON_BUFFER_MAP_MODE_DIRECT` | `D3DPOOL_DEFAULT` + `D3DUSAGE_DYNAMIC` and `d3d9.allowDirectBufferMapping` | host-visible, coherent; cached when not write-only, or when the buffer is uploaded per draw, or the device is SWVP-only, or `d3d9.cachedWriteOnlyBuffers` | the buffer's own memory |
| `D3D9_COMMON_BUFFER_MAP_MODE_BUFFER` | everything else | a cached staging copy plus a device-local real buffer | the staging copy |

`ValidateBufferProperties()` rejects size 0, `D3DPOOL_SCRATCH`, managed with Ex or dynamic usage, and render-target, depth-stencil or autogen-mip usage. Non-default pools start with a full dirty range.

**LockBuffer flag rules** (`D3D9DeviceEx::LockBuffer()`), in order:

1. `d3d9.allowDiscard` false clears `D3DLOCK_DISCARD`.
2. `DISCARD` survives only when it is the only one of `DISCARD`, `NOOVERWRITE`, `READONLY` (`e553bcce`).
3. Non-default pools and SWVP-only devices clear `DISCARD` and `NOOVERWRITE`; dynamic buffers clear `DONOTWAIT`; a lost device clears `DISCARD`; SWVP-only devices then set `NOOVERWRITE` unless the buffer needs a readback; `READONLY` is ignored for non-managed pools (`39479c0f`).
4. The lock range is ignored (the whole buffer is dirty) for `DISCARD`, size 0, or `d3d9.ignoreDefaultBufferLockRange` (`00023717`). Doing that for every static default buffer (`3972f883`) was reverted because it made Kane and Lynch "horrible" (`cc13f9de`).
5. The dirty range grows unless `READONLY` or (non-default and `D3DLOCK_NO_DIRTY_UPDATE`), and bound vertex-buffer slots are marked as needing an upload.
6. `DISCARD` on a direct or read-back buffer: count it, `ThrottleAllocation()`, take a new slice (`DiscardMapSlice()`), record `invalidateBuffer`.
7. Otherwise skip the wait when nothing must be read back and the lock is read-only or not direct, or when `NOOVERWRITE`; else `WaitForResource()`, which returns `D3DERR_WASSTILLDRAWING` under `DONOTWAIT`.

A `BUFFER`-mode lock does not wait for the GPU unless the buffer needs a readback (it was a `ProcessVertices()` destination, `SetNeedsReadback(true)`), because the GPU never reads the mapping copy: `UnlockBuffer()` copies the dirty range into a fresh staging slice (`FlushBuffer()`, `AllocStagingBuffer()`) and records `copyBuffer`. That happens at unlock only for the default pool and only when the lock count reaches 0; managed and system-memory buffers, and every buffer under `d3d9.forceDrawTimeBufferUpload` (`817081a9`, for Source games that write after unlocking), upload in `PrepareDraw()`.

**ThrottleAllocation.** Staging allocations above 30 MiB per submission (10 MiB in a 32-bit process, `env::is32BitHostPlatform()`) ask for a flush; above three times that, `ExecuteFlush()` is forced, because `ConsiderFlush()` may decline and the wait on `m_stagingBufferFence` would then never end (`d7ac2580`, SpellForce 2).

**Draw paths.** `UploadPerDrawData()` handles system-memory dynamic vertex buffers (`DoPerDrawUpload()`: `D3DPOOL_SYSTEMMEM` plus `D3DUSAGE_DYNAMIC`) by copying only the vertex range the draw uses into an up-buffer. `DrawPrimitiveUP()` and `DrawIndexedPrimitiveUP()` copy the game's pointer data into the same up-buffer path. Why [inferred]: D3D9 games stream geometry through system memory every frame, and uploading whole buffers would multiply bandwidth.

## 8. Textures, surfaces and locking

**Map modes** (`D3D9CommonTexture::DetermineMapMode()`): `NONE` for the `NULL` format; `UNMAPPABLE` for non-default pools in 32-bit builds when `d3d9.textureMemory` is not 0; `SYSTEMMEM` for `SYSTEMMEM` and `SCRATCH` (a buffer, no image); otherwise `BACKED` (image plus mapping buffer). Since `3a71f3cc` map data lives in buffers from the start.

**Lockability.** `CreateTexture()` sets `IsLockable` only for non-default pools, dynamic usage or vendor formats; `LockImage()` returns `D3DERR_INVALIDCALL` otherwise. Managed surfaces cannot be created (`7bcd0231`), and `LockImage()` no longer resolves multisampled images (`44d1e38d`), because lockable multisampled textures cannot be created. A D3D9Ex `SYSTEMMEM` texture with one level can wrap the game's own memory through `pSharedHandle`.

**LockImage rules.** `DISCARD` with `READONLY` on the default pool is invalid; `DONOTWAIT` is always cleared; `DISCARD` with `NOOVERWRITE` drops `DISCARD`; partial locks and non-default pools drop `DISCARD`; write-only usage drops `READONLY`; block-compressed boxes on level 0 must be block aligned. Render targets and depth-stencil textures always read back: `copyImageToBuffer` on the CS thread, then `WaitForResource()`. Readback of converted formats is not supported and logs an error. The dirty box is scaled to level 0 for mip locks.

**Unlock and upload.** `UnlockImage()` adds the texture to the mapped list (`MapTexture()`) and calls `FlushImage()` for `BACKED`, non-managed textures with a non-empty dirty box. Managed textures set `NeedsUpload` per subresource and are uploaded by `UploadManagedTextures()` at the next draw that uses them. Why [inferred]: games lock managed textures many times per frame; uploading once at use avoids repeated copies.

**Address space (32-bit only).** `DXVK_USE_UNMAPPABLE_MEMORY` is defined when `_WIN32 && !_WIN64` (`src/util/util_unmap.h`). Texture data then lives in Windows file mappings (`MemoryFilePool`, `MemoryFile`, `CreateFileMappingA`/`MapViewOfFile`) that are mapped only while needed. `UnmapTextures()` runs after locks: when mapped memory reaches `d3d9.textureMemory` (100 MiB; the option is read in MiB and shifted by 20) it unmaps least-recently-used unlocked textures (`m_mappedTextures`, an `lru_list`) until it is under three quarters of the limit. The shared helper came in `0819d1dd` (3 July 2026), textures and shaders moved to it in `d31ba3e1` and `76801f2f`, and `d117019f` ("Remove old unmapping code", 4 July 2026) deleted the D3D9-only files d3d9_mem.cpp and d3d9_mem.h [log]. `d3d9.textureMemory = 0` turns it off, used for Saints Row 2 ("Prevents unmap crash") and Final Fantasy XIV; Guitar Hero World Tour lowers it to 16. Whether this path is live on the phone is [lead]: it runs only in a 32-bit `d3d9.dll` built from DXVK, and which `d3d9.dll` GameNative puts in the container's 32-bit system folder was not checked; a `d3d9.log` from a 32-bit game on the phone would settle it.

**Mip generation.** `D3DUSAGE_AUTOGENMIPMAP` textures are marked by `MarkTextureMipsDirty()` and regenerated by `GenerateTextureMips()` when next bound, unless the texture is still bound as an attachment.

## 9. Formats, conversion and the special depth formats

`D3D9VkFormatTable::ConvertFormatUnfixed()` maps each `D3D9Format`; the constructor adjusts for the device:

- **Unsupported:** `R3G3B2`, `A8R3G3B2`, `A8P8`, `P8` (D3D8 can put P8 in scratch with `d3d8.placeP8InScratch`), `D32`, `D15S1`, `D24X4S4`, `CxV8U8`, `A1`, `MULTI2_ARGB8`, and the lockable 32-bit depth and stencil formats.
- **Converted on upload** by compute shaders (`D3D9FormatHelper::ConvertFormat()`, shaders in `src/d3d9/shaders/` such as `d3d9_convert_nv12.comp`; `YUY2` and `UYVY` share `d3d9_convert_yuy2_uyvy.comp`): `YUY2`, `UYVY`, `L6V5U5`, `X8L8V8U8`, `A2W10V10U10`, `W11V11U10` (D3D8 only), `NV12`, `YV12`, each to a four-channel image (`VK_FORMAT_B8G8R8A8_UNORM` for the YUV formats, 16-bit float or snorm for the bump-map formats). The YUV integer maths was fixed in `9c5551cb`.
- **Depth:** `D24S8`, `D24X8`, `INTZ`, `DF24` and `D24FS8` use `VK_FORMAT_D24_UNORM_S8_UINT` when the device supports it as attachment and sampled image and `d3d9.useD32forD24` is off, otherwise `VK_FORMAT_D32_SFLOAT_S8_UINT`; `D16` with stencil falls back the same way. `INTZ`, `DF16` and `DF24` are the formats games sample as depth textures; `d3d9.supportDFFormats` turns DF off (Borderlands 2, Gothic 3), and cube depth textures need `d3d9.supportCubeDepthFormats`.
- **Driver-hack formats** (`NULL`, `NVDB`, `A2M0`, `A2M1`, `ATOC`, `SSAA`) map to nothing; they are values of render states, handled in `SetRenderState()` (section 3). `NULL` render targets get map mode `NONE`.
- **RESZ.** `ResolveZ()` copies (or resolves, if multisampled) the current depth-stencil surface into the texture bound at stage 0 when the game writes `RESZ` to `D3DRS_POINTSIZE`. It is offered only when the reported vendor is AMD, which on the phone it is (section 3).

## 10. Software vertex processing and ProcessVertices

- `CanSWVP()` is true for devices created with mixed or software vertex processing, `CanOnlySWVP()` for software only. `SetSoftwareVertexProcessing()` refuses impossible switches.
- In SWVP mode caps report 8,192 float constants (`MaxFloatConstantsSoftware`, not in D3D8 mode) and 255 blend-matrix indices; vertex constant buffers then also get storage-buffer usage because they can exceed the uniform-buffer size limit (`DetermineUsage()`; full constant set since `66f252f0`).
- `ProcessVertices()` needs `vertexPipelineStoresAndAtomics` (`SupportsSWVP()`); without it the call logs once and returns `D3D_OK` with nothing written. With it, it draws the source vertices as a point list through a geometry shader built by `D3D9SWVPShaderGenerator` (dxbc-spirv IR, `src/d3d9/d3d9_swvp_emu.cpp`), which writes the transformed vertices into the destination buffer bound as a storage buffer at `getSwvpBufferIndex()`. Instancing is not supported (warning). Upstream Turnip sets `vertexPipelineStoresAndAtomics` to true unconditionally and `geometryShader` on every chip but A702 (Mesa, src/freedreno/vulkan/tu_device.cc, at the Mesa pin), so on Turnip `ProcessVertices()` takes the geometry-shader path. For the phone's Turnip fork through GameNative's wrapper this is [lead: check `vertexPipelineStoresAndAtomics` in the phone's `vulkaninfo`, or the absence of "SWVP emu unsupported" in a `d3d9.log`].

## 11. State blocks, queries and presentation objects

**State blocks.** `D3D9StateBlock` (`src/d3d9/d3d9_stateblock.h`) records which state it owns with `D3D9CapturedStateFlag` bits plus per-index masks. `Apply()` replays through the device's public setters (`ApplyOrCapture<D3D9StateFunction::Apply, false>()`), so redundancy filtering and dirty flags work the same as for the game's own calls; `Capture()` reads the device state and ignores stream offsets. Types are validated at creation (`55ca713b`).

**Queries.** `D3D9Query` supports event, occlusion, timestamp, timestamp-disjoint and frequency, and vertex-cache on NVIDIA. `Issue()` itself does not flush, but `D3D9DeviceEx::End()` does: an event query flushes at once when it is stalling and gives a strong hint otherwise, and any other stalling query gives a weak hint; `GetData()` with `D3DGETDATA_FLUSH` that finds no data calls `NotifyStall()` and `ConsiderFlush(GpuFlushType::ImplicitSynchronization)`. Results are cached after the first success (`D3D9_VK_QUERY_CACHED`). A lost device returns `D3DERR_DEVICELOST` with the flush flag, `S_FALSE` without.

**Swap chains.** The implicit swap chain plus `m_groupHeads` for adapter-group devices (`D3DCREATE_ADAPTERGROUP_DEVICE`, `d3d9.adapterGroups`, `be844abf`, November 2026): one `D3D9SwapChainEx` per head, `GetHeadSwapChain()` maps `iSwapChain`, subordinate heads are reset after head 0. Additional swap chains are ordinary `D3D9SwapChainEx` objects. The present path is [08](08-presentation-and-frame-pacing.md).

**Reset and device loss.** `D3D9DeviceLostState` is `Ok`, `Lost` or `NotReset`; `TestCooperativeLevel()` maps it to `D3D_OK`, `D3DERR_DEVICELOST`, `D3DERR_DEVICENOTRESET`.

- Loss is emulated only with `d3d9.deviceLossOnFocusLoss` and not for D3D9Ex: `NotifyWindowActivated()` marks the device lost when the full-screen window deactivates and "not reset" when it comes back. Ten profiles use it (GTA IV, Battlefield 2, Assassin's Creed 2 and others).
- `Reset()` (non-Ex) clears state, destroys back buffers and unbinds buffers, validates the parameters (a failure leaves the device `NotReset`, `a57923a9`), and then refuses while default-pool resources are alive: `m_losableResourceCounter` counts them, and the refusal returns `D3DERR_INVALIDCALL` (`D3DERR_DEVICELOST` in D3D8 mode). `d3d9.countLosableResources` false turns the check off (nine profiles).
- After `ResetSwapChain()` it executes a flush and synchronises the CS thread, so nothing in flight refers to the old back buffers.

## 12. Direct3D 8 on top of D3D9

- **Creation.** `D3D8Interface::D3D8Interface()` calls `d3d9::Direct3DCreate9()`, queries `IDxvkLegacyD3DInterfaceBridge` (failing loudly if `d3d9.dll` is not DXVK), and calls `SetD3DCompatibility(D3DCompatibility::D3D8)`. That flag changes validation and caps throughout D3D9: SM1 only, no ATOC hacks, `D3DERR_DEVICELOST` from a refused reset, no software constant count. `src/d3d8/meson.build` links `d3d9_dep` directly.
- **Objects** wrap their D3D9 twins (`D3D8Texture2D`, `D3D8Surface`, `D3D8VertexBuffer` and so on) and forward calls. The device bridge `IDxvkLegacyD3DDeviceBridge` adds `CopyRects()` (reimplemented in the bridge, `227b83b3`) and `IsSupportedSurfaceFormat()`.
- **Render states.** `D3D8Device::SetRenderState()` maps D3D8 states to D3D9 ones: `D3DRS_ZBIAS` (0–16) becomes `D3DRS_DEPTHBIAS` times `ZBIAS_SCALE` (−1/65535, "consider D16 precision", `src/d3d8/d3d8_caps.h`, adjusted in `2cb1816f` and `c10c75ef`); `D3DRS_PATCHSEGMENTS` uses `SetNPatchMode()`.
- **Shaders.** `TranslateVertexShader8()` (`src/d3d8/d3d8_shader.cpp`) turns the D3D8 declaration tokens into `D3DVERTEXELEMENT9`s, inserts `dcl` instructions for the used input registers and `def`s for `D3DVSD_TOKEN_CONSTMEM`, and forces a `.w` replicate swizzle on `rsq`, `rcp`, `exp`, `log`, `expp`, `logp` sources that have none. Tessellator tokens are warned about and ignored. `d3d8.forceVsDecl` replaces the declaration for games that pass a wrong one.
- **Batching is gone.** The D3D8 draw batcher (its own header, d3d8_batch.h, and the `d3d8.batching` option, used by Motor City Online, Need for Speed III and Need for Speed: High Stakes) was removed on 30 November 2026 (`2fd91e36`, no message body); that D3D9's own draw batching (section 4) covers the case is [inferred].
- **Legacy buffers.** `d3d8.forceLegacyBuffers` makes write-only default-pool vertex and index buffers dynamic so they map directly, and ignores `DISCARD` except on dynamic write-only buffers (`c833ea7e`).

## 13. Options

Defaults as read in `D3D9Options::D3D9Options()` and `D3D8Options`; "profiles" counts entries in `src/util/config/config.cpp` at the pin. Frame-rate and latency options are [08](08-presentation-and-frame-pacing.md)'s.

| Option | Default | Effect | Profiles |
|---|---|---|---|
| `d3d9.customVendorId`, `customDeviceId`, `customDeviceDesc` | none | override the identity; also changes vendor-dependent formats and hacks (section 3) | 9, 7, 4 |
| `d3d9.hideNvidiaGpu`, `hideNvkGpu`, `hideAmdGpu` | Auto (false) | report another vendor | 6, –, 4 |
| `d3d9.hideIntelGpu` | true | report Intel as AMD | – |
| `d3d9.shaderModel` | 3 (0–3) | caps ceiling | 1 |
| `d3d9.floatEmulation` | auto | `Strict` with `hasMulz`, else `Enabled` (Turnip) | 17 |
| `d3d9.useFP16` | false | FP16 for partial precision | – |
| `d3d9.forceSamplerTypeSpecConstants` | false | dynamic sampler type in all PS (Halo CE) | 3 |
| `d3d9.forceSampleRateShading` | false | per-sample FF and shaders | – |
| `d3d9.samplerAnisotropy`, `samplerLodBias`, `clampNegativeLodBias` | −1, 0 (−2..1), false | sampler overrides | 1, –, – |
| `d3d9.seamlessCubes` | false | seamless cube filtering | – |
| `d3d9.allowDiscard` | true | false drops `DISCARD` (Scarface) | 1 |
| `d3d9.allowDirectBufferMapping` | true | false forces `BUFFER` mode | 6 |
| `d3d9.cachedWriteOnlyBuffers` | false | direct buffers in cached memory (games that read write-only buffers) | 22 |
| `d3d9.forceDrawTimeBufferUpload` | false | default-pool upload at draw, not unlock | 2 |
| `d3d9.ignoreDefaultBufferLockRange` | false | whole buffer dirty on lock | 2 |
| `d3d9.deviceLocalConstantBuffers` | Auto | DMA constant uploads; Auto = discrete GPUs only | – |
| `d3d9.textureMemory` | 100 (MiB) | mapped-texture budget, 32-bit only; 0 = off | 5 |
| `d3d9.maxAvailableMemory` | 4096 (MiB) | cap on the `GetAvailableTextureMem()` starting value (section 3) | 8 |
| `d3d9.memoryTrackTest` | false | fail allocations past the budget | 17 |
| `d3d9.supportDFFormats`, `supportX4R4G4B4`, `supportCubeDepthFormats` | true, true, false | format exposure | 5, 1, 1 |
| `d3d9.useD32forD24` | false | always D32 for D24 | – |
| `d3d9.disableA8RT` | false | no A8 render targets (The Sims 2) | 1 |
| `d3d9.lenientClear` | false | fast clear when "close enough" to the whole target | 4 |
| `d3d9.deferSurfaceCreation` | false | see [08](08-presentation-and-frame-pacing.md) | 19 |
| `d3d9.deviceLossOnFocusLoss` | false | emulate device loss | 10 |
| `d3d9.countLosableResources` | true | refuse `Reset()` with live default-pool resources | 9 |
| `d3d9.enumerateByDisplays`, `adapterGroups` | true, true | adapters per display; adapter groups | – |
| `d3d9.forceAspectRatio`, `forceRefreshRate`, `modeCountCompatibility` | "", 0, false | mode-list filters (24 modes max) | 2, –, 2 |
| `d3d9.dpiAware` | true | set DPI awareness | – |
| `d3d9.extraFrontbuffer` | false | extra buffer for `GetFrontBufferData()` | 1 |
| `d3d9.reproducibleCommandStream` | false | explicit flushes only | – |
| `d3d8.scaleDref` | 0 | Dref scaling bits | 2 |
| `d3d8.forceVsDecl` | "" | replace VS declarations | 2 |
| `d3d8.placeP8InScratch` | false | P8 textures in scratch | 1 |
| `d3d8.forceLegacyBuffers` | false | section 12 | 2 |
| `d3d8.shadowPerspectiveDivide` | false | projected flag for depth textures on stage 0 (Splinter Cell) | 1 |
| `d3d8.textureUAFGuard` | false | ignore `SetTexture()` with freed textures (`f1fa1a53`) | 2 |

How to add one: field and comment in `d3d9_options.h`, read in `d3d9_options.cpp`, one use site, a game entry in `config.cpp`, documentation in `dxvk.conf`. Exemplar: `817081a9` (five files, 12 lines added).

## Invariants

- **I1.** Data written into a `D3D9ConstantBuffer` allocation must be complete before the current chunk is dispatched: the DMA `StreamCommand` lives inside the chunk, and `EmitCsChunk()` calls `ResetStreamCommand()` on every buffer. Writing after a flush updates nothing the GPU will copy.
- **I2.** `m_csDataType` must be reset by any command between two draws (`EmitCs()` does it). A new command path that writes into the chunk without going through `EmitCs()`/`EmitCsCmd()` would let the next draw append itself to a stale command.
- **I3.** Vendor-dependent behaviour must use the reported vendor (`D3D9Adapter::GetVendorId()`), so formats, caps and hacks agree with what the game was told; the format table is built after `CacheIdentifierInfo()` for that reason.
- **I4.** A `BUFFER`-mode buffer's mapping copy is never read by the GPU. Any change that lets the GPU read it directly must add a wait to `LockBuffer()`.
- **I5.** Every default-pool resource increments `m_losableResourceCounter` at creation and decrements it at destruction; a missing decrement makes `Reset()` fail forever in non-Ex games.
- **I6.** FF state reaches the shaders only through `D3D9SpecData`, push data or the FF constant buffers, and each needs its dirty bit (`SpecializationEntries`, `PushDataFfvs`, `FFVertexData`, …) set by the setter that changes it.
- **I7.** Managed resources are uploaded at draw time, not at unlock; code that reads a managed texture's image must first call `UploadManagedTexture()`.

## Pitfalls

- **P1. Testing vendor hacks on the phone and expecting NVIDIA paths.** The Adreno is reported as AMD; NVIDIA-only hacks (`NVDB`, `COPM`, `SSAA`, the vertex-cache query) are absent and AMD's are present.
- **P2. Treating `DONOTWAIT` as honoured on textures.** `LockImage()` always clears it, and dynamic buffers clear it too.
- **P3. Ignoring the lock range globally.** `3972f883` did it for all static default buffers and was reverted for a large slowdown (`cc13f9de`); use the per-game option.
- **P4. A throttle that only asks.** `ThrottleAllocation()` must force a submission past the in-flight limit, or it waits forever (`d7ac2580`).
- **P5. Vendor quirks as defaults.** Returning a null vector for a null texture in FF matched AMD but broke other games (`0b49a398`, reverted in `7d248817`).
- **P6. Reading back converted formats.** When a texture in a converted format (`YUY2`, `NV12`, the bump-map formats) needs a readback, `LockImage()` logs an error and carries on: if an image exists it still copies the image, which holds the converted format, into the mapping buffer, so the game does not get data in the format it created [inferred from `LockImage()`]. `UnlockImage()` never drops the mapping buffer of such textures, because "the texture converter cannot handle converting back".
- **P7. `ProcessVertices()` returning success with no output** when `vertexPipelineStoresAndAtomics` is missing.
- **P8. `textureMemory` on 64-bit.** It does nothing there (`DetermineMapMode()` only uses `UNMAPPABLE` in 32-bit builds); setting it cannot fix a 64-bit game.

## How to change it

- **A game workaround.** Add an option as in section 13 and an entry in `config.cpp` with a comment naming the bug. Exemplars: `817081a9` (`forceDrawTimeBufferUpload`, CSGO and Insurgency), `00023717` (`ignoreDefaultBufferLockRange`), `f1fa1a53` (`d3d8.textureUAFGuard`).
- **A locking fix.** Change the flag rules in `LockBuffer()` or `LockImage()`, one rule per commit, with the game that shows it. Exemplars: `e553bcce` (`DISCARD` with `READONLY`), `39479c0f` (`READONLY` for non-managed), `c833ea7e` (D3D8 legacy mapping).
- **A fixed-function fix.** Change the GLSL in `src/d3d9/shaders/` and, if it needs new state, pack it in `D3D9SpecData` or push data and set the dirty bit in the setter. Exemplars: `39e1d414` (`D3DTOP_PREMODULATE`), `3a4c6fa3` (clip planes and `POSITIONT`), `ef81c30f` (linear fog), `82bf8b1e` (normals).
- Keep commit subjects in the `[d3d9] Verb …` form seen in the log ([01](01-tree-build-contributing.md)).

## How to check

- `d3d9.log` (`DXVK_LOG_LEVEL=info`): "D3D9: Hiding actual GPU, reporting", "Detected nonclassical vendor ID", the `VK_FORMAT_D24_UNORM_S8_UINT -> …` fallback lines, "Device lost", "Device not reset", "Device reset failed due to pending losable resources", "SWVP emu unsupported", "Reading back format … is not supported".
- Stalls: `DXVK_DEBUG=capture` shows each submission's reason ([02](02-device-context-and-cs-thread.md)); a lock that waits shows the app thread in `WaitForResource()`; `UpdateTextureFromBuffer` now warns on stalls (`6cd3cbc9`).
- Fixed function: dump shaders with `DXVK_SHADER_DUMP_PATH` (read into `shaderDumpPath`); the FF shaders are fixed, so compare the spec-constant values instead.
- Behaviour against Windows: the D3D9 tests in Wine's dlls/d3d9/tests directory [lead: not in the pinned tree].

## In flux at the pin

- The whole shader side changed in May–June 2026: DXSO removed (`aeb0f217`), FF builder and keys removed (`cf983c1a`, `56b54d8f`), spec constants to the backend (`058fd7fe`), constant buffers rebuilt (`5a78c391`, `68799dbf`), typed commands and draw batching (`d4b5dff4`, `4322877d`).
- Adapter groups and multi-head devices are new (`be844abf`, November 2026); the D3D8 batcher was removed two days before the pin (`2fd91e36`).
- The device lock became `sync::ScopedDeviceLock` in September 2026 (`e5bf902d`, `624635c6`).

## Terms

- **FF**: fixed function, the D3D7-style transform, lighting and texture-stage pipeline.
- **Managed pool**: `D3DPOOL_MANAGED`; DXVK keeps a CPU copy and uploads at draw.
- **SWVP**: software vertex processing; more constants, and `ProcessVertices()`.
- **Spec data**: `D3D9SpecData`, the dwords that specialise pipelines.
- **Up-buffer**: the per-draw upload buffer for pointer and system-memory vertex data.
- **Losable resource**: a default-pool resource that blocks a non-Ex `Reset()`.
- **INTZ / DF16 / DF24 / RESZ**: vendor depth formats and the AMD depth-resolve hack.

## Not covered

- The GLSL of the FF shaders was read only for its interface (`SpecConsts`, sets and bindings), not stage by stage.
- `d3d9_swapchain.cpp`, `d3d9_window.cpp`, `d3d9_cursor.cpp` and the HUD were read only where the device calls them; [08](08-presentation-and-frame-pacing.md) owns presentation.
- `StretchRect()`, `UpdateSurface()`, `UpdateTexture()`, `ColorFill()`, `Clear()` (`d3d9.lenientClear`) and `GetFrontBufferData()` were not read in depth.
- `BindInputLayout()`'s attribute matching, `d3d9_shader_analysis.cpp`, `d3d9_on_12.cpp`, `d3d9_interop.cpp` and the D3D8 state-block wrapper were not read.
- Nothing here was measured on the phone except the vendor ID quoted from the probe's DXGI log (section 3); whether GameNative ships the 32-bit DXVK build for D3D9 games is not checked.

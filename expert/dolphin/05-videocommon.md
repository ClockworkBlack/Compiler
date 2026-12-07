# VideoCommon: the video code as software

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** a game stutters when new effects appear, crawls when it reads the frame back, renders differently after a settings change, or shows frames late or unevenly; before you change `Source/Core/VideoCommon/` or add a back-end capability; to find the setting that trades stutter, accuracy and speed.
> **Read first:** [the stack on the Fold 7](../01-stack-on-the-fold7.md#6-the-gpu-as-each-project-sees-it); [02](02-core-threads-timing-state.md) for the CPU thread. [06](06-vulkan-backend.md) is the back end this layer drives on the phone.
> **Covers:** `Source/Core/VideoCommon/` (the files named in §2; generators, decoders and the emulated-hardware files by name only), `Source/Core/Core/Config/GraphicsSettings.cpp`, the video parts of `Source/Core/Core/Core.cpp` and `Source/Core/Core/Config/MainSettings.cpp`, `Source/Core/Common/Hash.cpp`, the Android labels in `Source/Android/app/src/main/res/values/strings.xml`, and `git log` of `Source/Core/VideoCommon/` from January 2025 to the pin.

## 1. The model in one screen

Zone: mixed. Each section says which part is **host-side** (an AI may help a human, who discloses it) and which is **emulated behaviour** (an AI reads it to diagnose and writes no change). When a section is unsure, it says emulated behaviour.

```
CPU thread ── FIFO data ──► dual core: "Video thread", FifoManager::RunGpuLoop()   single core: RunGpuOnCpu() on the CPU thread
CPU thread ── AsyncRequests (swap, EFB peek, bbox, perf query, save state) ──► PullEvents() on the video thread
video thread: OpcodeDecoder::RunFifo() → BP/CP/XF handlers [emulated] → VertexLoaderManager::RunVertices() → VertexManagerBase batch
   VertexManagerBase::Flush(): TextureCacheBase::BindTextures() → UpdatePipelineObject() (ShaderCache) → back-end draw
   XFB copy (BPStructs.cpp) → after_frame_event: config latch, async shaders retrieved, cache cleanup, submit schedule
   ViSwap()/ImmediateSwap() → Presenter::Present(): post-processing, on-screen UI, sleep until due, PresentBackbuffer()
```

- **One object per subsystem, as globals** (`g_gfx`, `g_vertex_manager`, `g_shader_cache`, `g_texture_cache`, `g_framebuffer_manager`, `g_presenter`), made by `VideoBackendBase::InitializeShared()` on the thread that runs video and destroyed by `ShutdownShared()`.
- **Two copies of the settings.** The UI writes `g_Config`; graphics code reads `g_ActiveConfig`, copied once per frame by `CheckForConfigChanges()`.
- **One capability struct**, `g_backend_info` (`BackendInfo`), filled by the back end's `InitBackendInfo()`. VideoCommon gates features on its flags.
- **Pipelines are keyed by plain structs compared with `memcmp`** (UIDs). Missing ones are compiled on the video thread, or by worker threads that hand results back only at frame end.
- **The frame boundary is the XFB copy**, not the present: most per-frame host work hangs off `after_frame_event`.
- **On Android:** dual core is the default and OpenGL, not Vulkan, is the default back end (§3, §4).

## 2. Map

Paths are under `Source/Core/VideoCommon/`.

| File | What lives there | Zone | Start reading at |
|---|---|---|---|
| `VideoBackendBase.cpp`, `VideoBackendBase.h` | Back-end list and default, capability probe, shared start-up and shut-down, CPU-thread entry points | Host-side | `GetAvailableBackends()`, `InitializeShared()` |
| `AbstractGfx.h`, `AbstractTexture.h`, `AbstractStagingTexture.h`, `AbstractFramebuffer.h`, `AbstractShader.h`, `AbstractPipeline.h`, `NativeVertexFormat.h` | The contract each back end implements | Host-side | `class AbstractGfx` |
| `VideoConfig.cpp`, `VideoConfig.h` | `VideoConfig`, `BackendInfo`, latching and change bits | Host-side | `CheckForConfigChanges()` |
| `VideoEvents.h` | The per-frame and per-present events | Host-side | `struct VideoEvents` |
| `Fifo.cpp`, `AsyncRequests.cpp` | GPU thread loop, CPU–GPU synchronisation, the request queue | Threads host-side; FIFO and timing emulated | `FifoManager::RunGpuLoop()`, `AsyncRequests::PullEvents()` |
| `OpcodeDecoding.cpp`, `CommandProcessor.cpp`, `BPStructs.cpp`, `XFStructs.cpp`, `PixelEngine.cpp` | Command decoding and register handling | Emulated behaviour | `OpcodeDecoder::RunFifo()` |
| `VertexLoaderManager.cpp`, `VertexLoaderBase.cpp`, `VertexLoaderARM64.cpp`, `VertexLoaderX64.cpp`, `VertexLoader.cpp` | Vertex loaders and their cache; the arm64 and x64 loader JITs | Emulated behaviour; the code-space handling is host-side | `GetOrCreateLoader()`, `CreateVertexLoader()` |
| `VertexManagerBase.cpp` | Batching, draw submission, submit scheduling | Host-side plumbing around emulated state | `Flush()`, `OnEndFrame()` |
| `ShaderCache.cpp`, `AsyncShaderCompiler.cpp`, `ShaderGenCommon.h`, `GXPipelineTypes.h` | UIDs, shader and pipeline caches, compilation modes, worker threads, disk caches | Host-side | `UpdatePipelineObject()` in `VertexManagerBase.cpp`, `ShaderCache::InitializeShaderCache()` |
| `PixelShaderGen.cpp`, `VertexShaderGen.cpp`, `GeometryShaderGen.cpp`, `UberShaderPixel.cpp`, `UberShaderVertex.cpp`, `PipelineUtils.cpp`, `FramebufferShaderGen.cpp`, `TextureConversionShader.cpp` | Shader generators and UID edits | Emulated behaviour | — |
| `TextureCacheBase.cpp`, `TMEM.cpp`, `TextureDecoder_ARM64.cpp`, `TextureDecoder_Generic.cpp` | Texture cache, framebuffer copies, decoding | Storage host-side; matching, copies and decoding emulated | `TextureCacheBase::Load()`, `CopyRenderTargetToTexture()` |
| `FramebufferManager.cpp`, `EFBInterface.cpp` | EFB textures, CPU peek and poke, the tile cache | Emulated behaviour; readback plumbing host-side | `PeekEFBColor()`, `PopulateEFBCache()` |
| `HiresTextures.cpp`, `Source/Core/VideoCommon/Assets/`, `Source/Core/VideoCommon/Resources/`, `Source/Core/VideoCommon/GraphicsModSystem/` | Custom textures, the asset loader and resource manager, graphics mods | Host-side | `HiresTexture::Search()`, `CustomResourceManager::Initialize()` |
| `Present.cpp`, `PostProcessing.cpp`, `OnScreenUI.cpp`, `FrameDumper.cpp` | Presentation, pacing, post-processing, ImGui, frame dumps | Host-side (the XFB lookup is emulated) | `Presenter::Present()` |
| `PerformanceMetrics.cpp`, `PerformanceTracker.cpp`, `Statistics.cpp` | FPS, VPS, speed, frame times, the statistics overlay | Host-side | `PerformanceMetrics::DrawImGuiStats()` |

## 3. Back-end selection and start-up

Zone: host-side.

- **The list.** `VideoBackendBase::GetAvailableBackends()` builds a static list in this order: D3D11 and D3D12 (Windows), Vulkan, OpenGL, Software, Null. On Android OpenGL is moved to the front, "due to OpenGL supporting more features"; on Apple, Metal is. The first entry is the default (`GetDefaultBackendConfigName()`). Since `f708ac2b` (31 Aug 2026) Linux puts Vulkan first; Android still prefers OpenGL [log].
- **On the phone.** The app's default for Dolphin.ini `Core/GFXBackend` is `NativeLibrary.GetDefaultGraphicsBackendConfigName()`, which returns that first entry (`Source/Android/jni/MainAndroid.cpp`). So a fresh install runs `"OGL"` until the user picks `"Vulkan"` [inferred from the two]. The labels and menus are in [07](07-android-app.md).
- **The probe.** `PopulateBackendInfo()` returns at once unless the core is uninitialised (`!Core::IsUninitialized()`: "could cause the UI thread to race with the GPU thread"). Otherwise it refreshes `g_Config`, resets `g_backend_info = {}` so a back end that forgets a flag gets the default and not the last back end's value, activates the configured back end, calls its `InitBackendInfo()`, then `VerifyValidity()`.
- **`VerifyValidity()`** resets the adapter to 0 when out of range, MSAA to 1 when not in `AAModes`, and stereo to off without `bSupportsGeometryShaders`.
- **Start-up order** (`InitializeShared()`): clear CP state and texture memory; install the globals; make `Presenter`, `FrameDumper`, `FramebufferManager`, `ShaderCache`, `GraphicsModManager`, `WidescreenManager`; then `Initialize()` the vertex manager, shader cache, perf query, presenter, framebuffer manager (at `iEFBScale`), texture cache, bounding box (only with `bSupportsBBox`) and mod manager. Any failure raises "Failed to initialize renderer classes". Then the emulated-hardware managers are initialised, `UpdateActiveConfig()` latches the settings, `InitializeShaderCache()` loads and queues shaders (§8.4), and `CustomResourceManager::Initialize()` starts the asset machinery.
- **Hardware against software.** Hardware back ends get `HardwareEFBInterface` and the base `TextureCacheBase`; Software and Null pass their own.
- **Shut-down** (`ShutdownShared()`) runs mostly in reverse; `g_gfx` goes last, after every object that may hold back-end resources.

## 4. Threads, queues and where the CPU waits

Zone: the thread layout and the request queue are host-side. The FIFO, the command processor and every timing choice are emulated behaviour.

### 4.1 Threading modes

| Mode | Set by | Who runs video | How it is fed |
|---|---|---|---|
| Dual core | Dolphin.ini `Core/CPUThread`; default true only on Android ("the performance boost is really needed", `DEFAULT_CPU_THREAD` in `MainSettings.cpp`), false elsewhere | A thread named "Video thread" (`GetInitializedVideoGuard()` in `Source/Core/Core/Core.cpp`): it initialises the back end, then runs `FifoManager::RunGpuLoop()` | `RunGpu()` wakes the loop; the loop reads the FIFO while the CP read distance is non-zero |
| Single core | `Core/CPUThread` false | The CPU thread, renamed "CPU-GPU thread" | The CoreTiming event `SyncGPUCallback` calls `RunGpuOnCpu()` in slots of `GPU_TIME_SLOT_SIZE` (1000) ticks |
| Deterministic GPU thread | `Core/GPUDeterminismMode`: "auto" (default) uses it only when a movie or NetPlay wants determinism (`UpdateWantDeterminism()` in `Core.cpp`); "fake-completion" always; "none" never. Only in dual core | The video thread decodes a copy | The CPU thread copies FIFO data and preprocesses it (`ReadDataFromFifoOnCPU()`, `OpcodeDecoder::RunFifo<true>()`); the video thread decodes up to the CPU's write pointer |

- `RunGpuLoop()` is a `Common::BlockingLoop` whose payload also runs at least every 100 ms. Each pass calls `AsyncRequests::PullEvents()`, does nothing while paused, and, once the FIFO is empty, calls `g_vertex_manager->Flush()` and `g_framebuffer_manager->RefreshPeekCache()` so a batch is not left waiting. The deterministic branch skips those two calls.
- In single core, `RunGpuOnCpu()` saves the CPU thread's SIMD state and loads the default (`Common::FPU::SaveSIMDState()`, `LoadDefaultSIMDState()`) before decoding, and restores the CPU thread's state afterwards [inferred: the code gives no reason].
- A comment in `RunGpuLoop()` still names `s_swapRequested`, `s_efbAccessRequested` and `Video_AccessEFB`, which no longer exist; `AsyncRequests` replaced them (`63b848ca`, `6c158ed5`, `09a125fe`) [log].

### 4.2 AsyncRequests: the CPU thread's way in

`Source/Core/VideoCommon/AsyncRequests.h`:

```cpp src=Source/Core/VideoCommon/AsyncRequests.h
  template <std::invocable<> F>
  auto PushBlockingEvent(F&& callback) -> std::invoke_result_t<F>
  {
    if (m_passthrough)
      return std::invoke(std::forward<F>(callback));
    std::packaged_task task{std::forward<F>(callback)};
    QueueEvent(Event{[&] { task(); }});
    return task.get_future().get();
  }
```

- **Passthrough.** `Core.cpp` calls `SetPassthrough(!system.IsDualCoreMode())` before the back end starts: in single core every request runs at once on the caller.
- **Queue.** Otherwise requests go into a `Common::WaitableSPSCQueue` (one producer, the CPU thread) and `QueueEvent()` calls `RunGpu()` to wake the loop.
- **Pull.** `PullEvents()` returns if the queue is empty; otherwise it first calls `g_vertex_manager->Flush()` "to get accurate results", then runs every queued event in order. So every request also ends the current batch.
- **Users.** `Video_OutputXFB()` pushes the swap and the next estimated swap time (non-blocking). Blocking: EFB colour and depth peeks (`HardwareEFBInterface` in `EFBInterface.cpp`), `Video_GetBoundingBox()`, `Video_GetQueryResult()` when results are not flushed, and `VideoBackendBase::DoState()`. EFB pokes are non-blocking. Frame stepping waits with `WaitForEmptyQueue()`.

### 4.3 Where the CPU or the video thread waits

| Stall | Where | When it happens | Setting that moves it |
|---|---|---|---|
| CPU waits for a peek | `PushBlockingEvent()` then `FramebufferManager::PopulateEFBCache()` | A CPU read of the frame misses the tile cache: a readback, then `Flush()` of the staging texture, which waits for the GPU (§12) | GFX `Hacks/EFBAccessEnable` (default false: peeks return 0), `Hacks/EFBAccessTileSize` (64) |
| CPU waits for bbox or query | `Video_GetBoundingBox()`, `Video_GetQueryResult()` | The game reads them; each read is a blocking request plus a back-end readback | `Hacks/BBoxEnable` (false), `GameSpecific/PerfQueriesEnable` (false) |
| Video thread compiles | `ShaderCache::GetPipelineForUid()`, `GetUberPipelineForUid()` | A pipeline not compiled yet (§8.5) | `Settings/ShaderCompilationMode` |
| Video thread waits for a copy | `TextureCacheBase::WriteEFBCopyToRAM()` | A copy to emulated RAM written at once, or a deferred one flushed (§11) | `Hacks/EFBToTextureEnable` (true), `Hacks/DeferEFBCopies` (true) |
| Video thread sleeps | `Presenter::Present()` | Until the intended present time (§14) | Core `RushFramePresentation`, `SmoothEarlyPresentation` |
| CPU waits for the GPU thread | `FifoManager::WaitForGpuThread()` | Dual core with Core `SyncGPU` on, once the CPU leads by `SyncGpuMaxDistance` | `SyncGPU` (false), `SyncGpuMaxDistance` (200000), `SyncGpuMinDistance` (−200000), `SyncGpuOverclock` (1.0) |
| CPU waits at every sync point | `FifoManager::SyncGPU()` | Only with the deterministic GPU thread: it waits for the loop at each reason in `SyncGPUReason` | `Core/GPUDeterminismMode` |
| Video thread waits for the GPU | `CheckForConfigChanges()` | A change of host config or MSAA: `WaitForGPUIdle()`, then a shader reload (§6) | — |

## 5. The abstract graphics interface

Zone: host-side. This is the contract a back end meets; [06](06-vulkan-backend.md) is the Vulkan answer to each item.

### 5.1 `AbstractGfx`

`Source/Core/VideoCommon/AbstractGfx.h`, one instance in `g_gfx`:

- **Factories** (pure virtual): `CreateTexture()`, `CreateStagingTexture()`, `CreateFramebuffer()`, `CreateShaderFromSource()`, `CreateShaderFromBinary()`, `CreateNativeVertexFormat()`, `CreatePipeline()` (with optional driver cache data), and `GetSurfaceInfo()`.
- **Thread rule.** `CreateShaderFromSource()` and `CreatePipeline()` are also called on "AsyncShaderCompiler Worker" threads (the work items in `ShaderCache.cpp`), and the generators run there too (`CompileVertexShader()` inside `Compile()`). Every factory must be thread-safe against the video thread [inferred from the call sites]. A back end that needs per-thread state overrides `CreateAsyncShaderCompiler()`; only OpenGL does (`OGLGfx.cpp`), and it reports `bSupportsBackgroundCompiling` only without `BUG_SHARED_CONTEXT_SHADER_COMPILATION`.
- **State** (default no-ops): `SetPipeline()`, `SetTexture()`, `SetSamplerState()`, `SetScissorRect()`, `SetViewport()`, `SetComputeImageTexture()`, `UnbindTexture()`.
- **Framebuffers.** `SetFramebuffer()`, `SetAndDiscardFramebuffer()`, `SetAndClearFramebuffer()`; the base only records `m_current_framebuffer`. `ClearRegion()` has a generic fallback that draws one triangle with the clear pipeline.
- **Drawing.** `Draw()`, `DrawIndexed()`, `DispatchComputeShader()`.
- **Utility drawing.** `BeginUtilityDrawing()` flushes the vertex manager; `EndUtilityDrawing()` rebinds the EFB and restores the viewport and scissor saved by `StoreViewportAndScissor()`. `ScaleTexture()` and the clear fallback are built on them.
- **Back buffer.** `BindBackbuffer()` may change the back-buffer size; if it returns false, nothing is drawn but `PresentBackbuffer()` must still be called "to reset any per-frame resources".
- **Synchronisation.** `Flush()` (submit without waiting) and `WaitForGPUIdle()`.
- **Config.** The constructor registers `OnConfigChanged()` on `config_changed_event`; the base waits for the GPU and unbinds the pipeline on `CONFIG_CHANGE_BIT_HOST_CONFIG` or `CONFIG_CHANGE_BIT_MULTISAMPLES`, because pipelines are about to be destroyed.
- `ConvertFramebufferRectangle()` flips rectangles when `bUsesLowerLeftOrigin`.

### 5.2 The resource objects

| Class | What a back end implements | What VideoCommon assumes |
|---|---|---|
| `AbstractTexture` (`AbstractTexture.h`) | `CopyRectangleFromTexture()`, `ResolveFromTexture()`, `Load()` per level and layer, `FinishedRendering()` | `FinishedRendering()` is the hint that rendering ended and sampling follows; "For Vulkan, this transitions the image layout". Formats and sizes come from the immutable `TextureConfig` |
| `AbstractStagingTexture` | `CopyFromTexture()`, `CopyToTexture()`, `Map()`, `Unmap()`, `Flush()` | Types `Readback`, `Upload`, `Mutable` (`TextureConfig.h`). `Map()` need not synchronise: after a copy, `Flush()` first. `ReadTexels()` goes through `PrepareForAccess()`, which calls `Flush()` when needed. `Flush()` "may cause a command buffer flush" |
| `AbstractFramebuffer` | The back-end object | `ValidateConfig()`: a colour or depth attachment; extra colour attachments only with a colour one; one mip level and the render-target flag on each; colour and depth match in size, layers and samples (extra attachments are checked for size and samples only) |
| `AbstractShader` | `GetBinary()`, optional | A stage; the binary (SPIR-V on Vulkan) is what the shader caches store |
| `AbstractPipeline` | `GetCacheData()`, optional | `AbstractPipelineConfig` (formats, shaders, raster, depth, blend and framebuffer state, usage `GX`, `GXUber` or `Utility`), compared with `std::tie`. The header comment lists the binding layout of each usage |
| `NativeVertexFormat` | The back-end vertex input object | Built from a `PortableVertexDeclaration`, which is zero-filled in its constructor because `==` and `<` are `memcmp`, and hashed with Fletcher-32 |

### 5.3 The vertex manager contract

A back end derives from `VertexManagerBase` (`VertexManagerBase.h`) and overrides `ResetBuffer()`, `CommitBuffer()`, `BindCommittedBuffer()`, `UploadUniforms()`, `DrawCurrentBatch()`, `UploadUtilityUniforms()` and `UploadTexelBuffer()`. `4fb368cf` (Oct 2026) split committing a batch from binding and drawing it, "so that draws can rebind the buffers if the draws are triggered independently" [log]. After `CommitBuffer()`, nothing may upload utility vertices, "as the binding will be lost otherwise" (`VertexManagerBase::Flush()`).

### 5.4 Capability flags and how features are gated

`BackendInfo` in `Source/Core/VideoCommon/VideoConfig.h` holds 42 flags named bSupports…, `MaxTextureSize` (default 16384), `AAModes`, `Adapters` and `api_type`. `c18c0390` moved it out of `VideoConfig` into `g_backend_info` [log]. Examples of gating:

| Gate | Where | Effect |
|---|---|---|
| `bSupportsBackgroundCompiling` | `VideoConfig::GetShaderCompilerThreads()` | No worker threads at all when false |
| `bSupportsShaderBinaries`, `bSupportsPipelineCacheData` | `ShaderCache::LoadCaches()` | Which disk caches exist (§9) |
| `bSupportsGPUTextureDecoding` | `VideoConfig::UseGPUTextureDecoding()` | With the setting on and arbitrary mipmap detection off |
| `bSupportsVSLinePointExpand`, `bSupportsGeometryShaders` | `UseVSForLinePointExpand()` | Without geometry shaders the vertex shader expands lines and points |
| `bSupportsCopyToVram` | `ResolveFramebufferCopyData()` | Copies to textures at all (§11) |
| `bSupportsBBox` | `InitializeShared()`, `Video_GetBoundingBox()` | No bounding-box object; a one-time panic if a game needs it |
| `bSupportsDynamicVertexLoader` | `ApplyDriverBugs()` in `ShaderCache.cpp` | Uber pipelines ignore the vertex format |
| `bSupportsExclusiveFullscreen` | `ExclusiveFullscreenEnabled()` | Vulkan may change it at run time |

Flags that change shader text also appear as `backend_*` bits of `ShaderHostConfig` (`ShaderGenCommon.h`), so a different flag set means different shader-cache files (§9).

## 6. Configuration: latching and change bits

Zone: host-side.

1. A settings change runs a CPU-thread callback (`VideoConfig::Refresh()`): if the core is running it pauses the GPU loop (`FifoManager::PauseAndLock()`), refreshes `g_Config`, corrects it with `VerifyValidity()`, and resumes. Pausing first closed a race in which the video thread could see invalid values.
2. At the next `after_frame_event` on the video thread, `CheckForConfigChanges()` saves the old values, runs `UpdateActiveConfig()` (`g_ActiveConfig = g_Config`, and `bVSyncActive` true only when VSync is on, the throttler is not held off and the speed limit is 100%), and tells the vertex manager, free-look camera, graphics mods and texture cache.
3. It sets the change bits it finds and acts:

| Bit | Set when | What follows |
|---|---|---|
| `CONFIG_CHANGE_BIT_HOST_CONFIG` | `ShaderHostConfig::bits` differ | OSD "Video config changed, reloading shaders.", `WaitForGPUIdle()`, `InvalidatePipelineObject()`, `SetHostConfig()`, `ShaderCache::Reload()`, `RecompileShaders()` |
| `CONFIG_CHANGE_BIT_MULTISAMPLES` | MSAA | The same reload, and a new EFB |
| `CONFIG_CHANGE_BIT_STEREO_MODE`, `CONFIG_CHANGE_BIT_TARGET_SIZE`, `CONFIG_CHANGE_BIT_HDR` | Stereo, internal resolution, HDR | `RecreateEFBFramebuffer()`; a new scale also dirties pixel constants and resets viewport and scissor |
| `CONFIG_CHANGE_BIT_ANISOTROPY`, `CONFIG_CHANGE_BIT_FORCE_TEXTURE_FILTERING`, `CONFIG_CHANGE_BIT_VSYNC`, `CONFIG_CHANGE_BIT_BBOX`, `CONFIG_CHANGE_BIT_ASPECT_RATIO`, `CONFIG_CHANGE_BIT_POST_PROCESSING_SHADER` | The matching setting | Only listeners of `config_changed_event` react |

4. `config_changed_event.Trigger(changed_bits)` notifies listeners: `AbstractGfx`, `Presenter`, `WidescreenManager`, and the back end's own override.

- The EFB peek tile size changes without a bit (`SetEFBCacheTileSize()`).
- The texture cache throws everything away on its own list of changes (`TextureCacheBase::OnConfigChanged()`): texture cache accuracy, the format overlay, custom textures, GPU texture decoding, `DisableCopyToVRAM`, arbitrary mipmap detection, mods on or off, and any change of the mod configuration ("Invalidating texcache is really stupid in some of these cases").
- The header comment says `g_ActiveConfig` is copied "at the start of every frame"; the code copies it at the XFB copy that ends one (`VideoConfig::Init()`).
- Settings read from `g_Config` once at back-end start (for example `BackendMultithreading` in [06](06-vulkan-backend.md#14-multithreading-options-and-their-defaults)) apply at the next start.

## 7. Batching and draw submission

Zone: the buffer and submission plumbing is host-side; the emulated state that each draw uses is emulated behaviour.

- **Buffers.** `VertexManagerBase` fills CPU-side or back-end buffers. Stream sizes: vertex 48 MiB, index 8 MiB, uniform 64 MiB, texel 16 MiB (`VERTEX_STREAM_BUFFER_SIZE` and siblings).
- **When a batch ends** (`PrepareForAdditionalData()`): pending EFB pokes are flushed first; a new primitive type flushes; a batch that would overflow the index generator, the index space or the vertex space flushes. Requests (§4.2), utility drawing, the empty FIFO and presentation flush too.
- **`Flush()`**, in order:
  1. Trigger `before_frame_event` when the draw counter is 0.
  2. Load textures (`TextureCacheBase::Load()`).
  3. Run graphics-mod draw actions, which may skip the draw.
  4. Return if there are no indices.
  5. `BindTextures()`.
  6. `UpdatePipelineConfig()`, `UpdatePipelineObject()`.
  7. `ProcessEmulatedMesh()`: `CommitBuffer()`, then `DrawSubmittedDrawData()`, which binds, uploads uniforms, sets the pipeline and textures, and calls `DrawCurrentBatch()` between `EnableQuery()` and `DisableQuery()`.
  8. `OnDraw()`, and the EFB peek cache marked out of date.

  With no pipeline object, the draw is skipped but `OnDraw()` still runs ("emulated state should still be impacted").
- **Early submits** ("kicks"), so CPU readbacks wait less:
  - `OnEndFrame()` (on `after_frame_event`) turns the draw counters of last frame's CPU accesses into a schedule: the midpoint between accesses, or every `Settings/CommandBufferExecuteInterval` draws (default 100) when the gap is longer, ignoring gaps under `MINIMUM_DRAW_CALLS_PER_COMMAND_BUFFER_FOR_READBACK` (10). Its comment says "every 250 draws"; the default is 100.
  - `OnDraw()` calls `g_gfx->Flush()` at scheduled draws, and once more than 10 draws follow an EFB copy that was not submitted.
  - With no CPU access in a frame, the whole frame stays in one command buffer.
  - `OnEndFrame()` also calls `InvalidatePipelineObject()`, so a specialised pipeline that finished in the background replaces the uber one even when no state changes.

  What a kick costs on Vulkan is in [06](06-vulkan-backend.md#6-when-the-back-end-submits-and-why).

## 8. Shaders and pipelines

Zone: host-side, except where marked. What the generators write, and how `PipelineUtils.cpp` edits UIDs for blending, logic ops and early depth, are emulated behaviour.

### 8.1 Unique IDs

- **`ShaderUid<uid_data>`** (`ShaderGenCommon.h`) wraps a trivially copyable struct, zero-filled in its constructor, compared and ordered with `memcmp`. The generators fill it; "ShaderUid must be trivially copyable" because `LinearDiskCache` stores it raw.
- **`GXPipelineUid`** and `GXUberPipelineUid` (`GXPipelineTypes.h`) add the vertex format pointer and the raster, depth and blend state. They are `memset` to zero and compared with `memcmp` because "this map lookup can happen every draw call".
- **`SerializedGXPipelineUid`** replaces the pointer with the `PortableVertexDeclaration` for disk. `UnserializePipelineUid()` turns it back with `VertexLoaderManager::GetOrCreateMatchingFormat()`.
- **`GX_PIPELINE_UID_VERSION`** is 9 ("Last changed in PR 14789"). It "must be incremented whenever any of the shader UID structures change", and invalidates every UID cache. `e5eabd08` (7 Aug 2026), which shrank `vertex_shader_uid_data` to 28 bytes, is the last bump [log].
- **`ShaderHostConfig`** (30 bits: MSAA, SSAA, stereo, wireframe, per-pixel lighting, the `backend_*` capability bits, the validation layer, manual texture sampling…) is not part of the UID. It selects the generator variant and the cache file names, and a change reloads everything (§6).

### 8.2 Compilation modes

GFX `Settings/ShaderCompilationMode`, default `Synchronous` (`GraphicsSettings.cpp`). `VertexManagerBase::UpdatePipelineObject()` decides per state change:

| `ShaderCompilationMode` | Android label | On a missing specialised pipeline |
|---|---|---|
| `Synchronous` | Specialized (Default) | `GetPipelineForUid()` compiles it now, on the video thread |
| `SynchronousUberShaders` | Exclusive Ubershaders | Always the uber pipeline (`GetUberPipelineForUid()`) |
| `AsynchronousUberShaders` | Hybrid Ubershaders | Queues the specialised one and draws with the uber one meanwhile |
| `AsynchronousSkipRendering` | Skip Drawing | Queues it and skips the draw, retrying at the next draw |

```cpp src=Source/Core/VideoCommon/VertexManagerBase.cpp
  case ShaderCompilationMode::AsynchronousUberShaders:
  case ShaderCompilationMode::AsynchronousSkipRendering:
  {
    // Can we background compile shaders? If so, get the pipeline asynchronously.
    auto res = g_shader_cache->GetPipelineForUidAsync(m_current_pipeline_config);
    if (res)
    {
      // Specialized shaders are ready, prefer these.
      m_current_pipeline_object = *res;
      return;
    }
```

The Android labels are in `strings.xml` (`shader_compilation_specialized` and the next three), under Graphics Settings, heading General, "Shader Compilation Mode". `UsingUberShaders()` is true for the two uber modes; only those precompile uber pipelines at start.

### 8.3 The asynchronous compiler

`Source/Core/VideoCommon/AsyncShaderCompiler.cpp`:

- **Work items.** A work item has `Compile()`, run on a worker, and `Retrieve()`, run on the video thread by `RetrieveWorkItems()`. `ShaderCache::Initialize()` hooks `RetrieveAsyncShaders()` to `after_frame_event`, so a finished compile becomes usable only at the next XFB copy.
- **Queue.** `m_pending_work` is a `std::multimap` keyed by priority; a worker takes `begin()`, the lowest value. `COMPILE_PRIORITY_ONDEMAND_PIPELINE` (100) goes before `COMPILE_PRIORITY_UBERSHADER_PIPELINE` (200) before `COMPILE_PRIORITY_SHADERCACHE_PIPELINE` (300), so that "we use the ubershader for as few frames as possible".
- **No workers.** With no workers, `QueueWorkItem()` compiles at once on the caller.
- **Failures.** A `Compile()` returning false is dropped without `Retrieve()`; the work items in `ShaderCache.cpp` always return true.
- **Missing stages.** A pipeline work item whose vertex or pixel shader is missing queues those shaders and becomes a no-op that queues itself again at retrieval. A new specialised pipeline therefore needs at least two frame ends when its shaders are new too [inferred from `PipelineWorkItem::SetStagesReady()` and `Retrieve()`].
- **Duplicates.** `InsertGXPipeline()` keeps the first pipeline stored for a UID; a later duplicate is destroyed.
- **Thread counts:**
  - `GetShaderCompilerThreads()`: GFX `Settings/ShaderCompilerThreads` (default 1); −1 means clamp(cores − 3, 1, 4).
  - `GetShaderPrecompilerThreads()`: `Settings/ShaderPrecompilerThreads` (default −1, automatic), used only when waiting for shaders before start. Automatic is max(cores − 2, 1), but 1 when `BUG_BROKEN_MULTITHREADED_SHADER_PRECOMPILATION` matches, which it does for every Android device on OpenGL and Vulkan ([06](06-vulkan-backend.md#42-every-vulkan-entry-that-can-match-on-the-fold-7)).
- **Other compilers.** `CustomResourceManager` runs a second compiler with one worker ("TODO expose to config").

### 8.4 Start-up, reload and waiting

`ShaderCache::InitializeShaderCache()`:

1. Size the workers for precompiling.
2. With GFX `Settings/ShaderCache` on (default true), `LoadCaches()` and `LoadPipelineUIDCache()` (§9).
3. In the uber modes, `QueueUberShaderPipelines()` enumerates every uber vertex, pixel and geometry UID with dummy states. With a dynamic vertex loader it adds blend variants, because GPUs "tend to key compiled shaders based on some subset of the pipeline state" (the comment lists the GPUs tried).
4. `CompileMissingPipelines()` queues every known UID without a pipeline.
5. With GFX `Settings/WaitForShadersBeforeStarting` (default false; Android: "Compile Shaders Before Starting"), `WaitForAsyncCompiler()` blocks. After a second it draws an ImGui "Compiling shaders: n/m" bar and presents.
6. Resize to the run-time worker count.

`Reload()` (host-config change) waits for the compiler, closes the UID cache file, clears every cache but keeps the UIDs, recompiles the shared pipelines, and queues every known UID again.

### 8.5 What causes a compile stall, and what trades it

| Cause | Mode it hurts | What trades it |
|---|---|---|
| A new specialised pipeline | `Synchronous` | Hybrid or Skip Drawing move it to a worker; the uber modes cost GPU time per pixel instead [inferred from the uber generators existing as a separate path] |
| A new uber pipeline state | Both uber modes | `GetUberPipelineForUid()` is synchronous. Only the dummy states are precompiled, so a new raster, depth or blend combination still creates a pipeline on the video thread [inferred from `QueueUberShaderPipelines()`] |
| A new shader for a specialised pipeline | `Synchronous` | The SPIR-V cache of a previous run (§9) skips the GLSL step; the driver still compiles [inferred] |
| A host-config change | All | Every known pipeline again; a wait with "Compile Shaders Before Starting" |
| Every boot on Vulkan, worse after a Dolphin update | All | Vulkan has no pipeline-binary cache (`bSupportsPipelineCacheData` false), so `CompileMissingPipelines()` queues every UID of the `.uidcache` at every boot, at priority 300, for `GetShaderCompilerThreads()` workers (default 1) unless "Compile Shaders Before Starting" is on; the game compiles what it needs first, possibly twice [inferred from `GetPipelineForUid()` treating a pending entry as missing]. After an update the shader-binary caches (§9) are empty too, so each queued pipeline also compiles its shaders |

## 9. On-disk shader caches

Zone: host-side. Vulkan's file names and checks are in [06](06-vulkan-backend.md#13-on-disk-caches).

| File (in the user folder) | Written by | Key | Invalidated by |
|---|---|---|---|
| Cache/Shaders: `<api>-uber-vs-<bits>`, `-uber-ps-`, `-gs-` (shared), `-specialized-vs-<game ID>-<bits>`, `-specialized-ps-` (per game), `.cache` | `InsertVertexShader()` and siblings, with `bSupportsShaderBinaries` | The raw UID | A Dolphin build with another revision string (`LinearDiskCache` header), another key or value size, another host config (another name) |
| Cache/Shaders: `-specialized-pipeline-` and `-uber-pipeline-` | `InsertGXPipeline()`, with `bSupportsPipelineCacheData` (not on Vulkan) | `SerializedGXPipelineUid` | As above; `LoadPipelineCache()` also discards the file if any pipeline fails to create |
| Cache: `<game ID>.uidcache`, magic "PUID" (`0x44495550`) | `AppendGXPipelineUID()` on each new specialised pipeline | — | `GX_PIPELINE_UID_VERSION`, or a size that is not header plus whole entries; then rewritten from the UIDs in memory |

- The UID cache has no back-end or build in its name or header, so it is shared by all back ends and survives Dolphin updates [inferred from `LoadPipelineUIDCache()`]. It lists pipelines; it holds no compiled code.
- A file that fails its header is truncated and rewritten; reading stops at the first bad entry (`Source/Core/Common/LinearDiskCache.h`).
- The game ID comes from `SConfig::GetInstance().GetGameID()`.

## 10. The texture cache as a cache

Zone: the storage (pool, upload, cleanup, dumping, custom textures) is host-side. Which entry matches a texture, TMEM, palettes, copies and decoding are emulated behaviour. File: `Source/Core/VideoCommon/TextureCacheBase.cpp`.

- **Entries.** A `TCacheEntry` holds the host texture (and a framebuffer if it is a render target), guest address and size, `base_hash` and `hash` (`base_hash ^ palette_hash` for paletted textures), format, flags such as `is_efb_copy`, and `frameCount`. Entries are `std::shared_ptr` (`RcTcacheEntry`); `Load()` has returned one since `93c28ee3` (Oct 2026) [log]. The destructor returns the texture to the pool.
- **Two indexes.** `m_textures_by_address` is "the authoritive version of what's actually in the texture cache"; `m_textures_by_hash` holds only entries that were hashed in full, so identical textures at different addresses can share one entry. `m_bound_textures` holds the eight in use.
- **The hash.** `Common::GetHash64()` (`Source/Core/Common/Hash.cpp`) samples about `SafeTextureCacheColorSamples` 8-byte words spread over the data; 0 hashes everything.
  - On arm64 it uses the CRC32 instructions (`GetHash64_ARMv8_CRC32()`), on x86-64 SSE4.2 CRC32C, otherwise MurmurHash3. The function is chosen on first use.
  - So the hash is a fast change detector, not a stable name. Save states store it (`TCacheEntry::DoState()`), and a state made on another kind of CPU would compare hashes of different functions [inferred].
  - Dump and custom-texture names use XXH64 instead (`TextureInfo.cpp`).
- **The accuracy setting.** GFX `Settings/SafeTextureCacheColorSamples`, default 128. Android: Graphics Settings › Hacks, heading Texture Cache, "Texture Cache Accuracy": Fast 128, Medium 512, Safe 0. More samples cost CPU time on every hash and miss fewer changes. The hash index is used when hashing is full: accuracy 0, or a texture no larger than samples × 8 bytes.
- **Reuse.** A bound texture is reused without hashing when TMEM says it is still cached; otherwise when its hash is unchanged (`LoadImpl()`). Those rules are emulated behaviour.
- **The pool.** `m_texture_pool` is an `unordered_multimap` keyed by `TextureConfig`. `FindMatchingTextureFromPool()` will not hand out a non-render-target texture already used this frame, so a driver need not keep two copies.
- **Cleanup.** At each `after_frame_event`, `OnFrameEnd()` flushes deferred copies and runs `Cleanup()`. Entries unused for `TEXTURE_KILL_THRESHOLD` (64) frames are dropped, copies only once their memory changed; pool textures unused for `TEXTURE_POOL_KILL_THRESHOLD` (3) frames are destroyed.
- **Decoding.** On the CPU, `TexDecoder_Decode()` writes into one growing buffer `m_temp` (starts at 2048 × 2048 × 4 bytes), then `AbstractTexture::Load()`. `6103e4f5` (Oct 2026) added `TextureDecoder_ARM64.cpp` [log]. GPU decoding (`DecodeTextureOnGPU()`) uploads a texel buffer and runs a compute shader from `ShaderCache::GetTextureDecodingShader()`. GFX `Settings/EnableGPUTextureDecoding` (default false) applies only with `bSupportsGPUTextureDecoding` and without arbitrary mipmap detection; `fdbc2883` made that setting win [log].
- **Other costs.**
  - `Settings/DumpTextures` (false): an OSD warning that it "will reduce performance".
  - `Settings/SaveTextureCacheToState` (true): textures go into save states.
  - `Enhancements/ArbitraryMipmapDetection` (false, threshold 14.0): an extra pass over each decoded texture.
  - `Enhancements/ForceTextureFiltering` and `Enhancements/MaxAnisotropy` (both `Default`): sampler state.

## 11. Framebuffer copies as data paths

Zone: emulated behaviour. Names, defaults and data flow only; the copy rules are in `TextureCacheBase.cpp` (`CopyRenderTargetToTexture()`, whose comment describes the methods) and `BPStructs.cpp`.

`ResolveFramebufferCopyData()` picks the destinations:

```
illustrative: the two lines in ResolveFramebufferCopyData(), as words
to texture (VRAM) = back end has bSupportsCopyToVram and DisableCopyToVRAM is off
to emulated RAM   = the skip setting for this copy kind is off, or there is no VRAM copy
```

| GFX setting | Default | Android label (Graphics Settings › Hacks) | Data path |
|---|---|---|---|
| `Hacks/EFBToTextureEnable` | true | Store EFB Copies to Texture Only | EFB copies stay on the host GPU; the RAM range is filled with `Hacks/EFBToTextureClearByte` (0, added by `8c1f30bb`) |
| `Hacks/XFBToTextureEnable` | true | Store XFB Copies to Texture Only | The same for frame copies |
| `Hacks/DisableCopyToVRAM` | false | — | No texture copy, so every copy goes to RAM |
| `Hacks/DeferEFBCopies` | true | Defer EFB Copies to RAM | A RAM copy is held in a staging texture and written later |
| `Hacks/EFBScaledCopy` | true | — | Copies at the internal resolution |
| `Hacks/ImmediateXFBEnable` | false | Immediately Present XFB | Present at the copy, not at the emulated scan-out (§14) |
| `Hacks/SkipDuplicateXFBs` | true | Skip Presenting Duplicate Frames | A repeated frame is not presented |

- **A RAM copy** is encoded on the GPU into a staging texture from a pool (`GetEFBCopyStagingTexture()`), then read with `ReadTexels()`, which flushes and waits for the GPU [inferred from `PrepareForAccess()`].
- **Deferred copies** wait in `m_pending_efb_copies`, in issue order "so that overlapping textures are written to guest RAM in the order they are issued". They are written at frame end, on save states, on cache invalidation, and at the synchronisation commands handled in `BPStructs.cpp`. A copy without a VRAM entry cannot be deferred, "since we need to update the hash".
- **Submits.** Each RAM copy calls `OnEFBCopyToRAM()`, which feeds the kick schedule of §7.

## 12. CPU access to the frame (EFB peeks and pokes)

Zone: emulated behaviour; the tile cache and readback plumbing are host-side. Files: `Source/Core/VideoCommon/FramebufferManager.cpp`, `EFBInterface.cpp`.

- **Off by default.** GFX `Hacks/EFBAccessEnable` defaults to false, so `EFBInterfaceBase::ShouldSkipAccess()` makes peeks return 0 (Android: "Skip EFB Access from CPU", shown inverted). Game settings files turn it on per game ([08](08-config-and-game-inis.md)).
- **A peek.** A blocking request (§4.2) runs `PeekEFBColor()` or `PeekEFBDepth()` on the video thread. A tile miss runs `PopulateEFBCache()`: flush pokes, record a CPU access for the kick schedule, downsample to 1× with a utility draw when the internal resolution is not 1× (or for some depth cases), copy to a readback staging texture, and `Flush()` it, which waits for the GPU.
- **Tiles.** `Hacks/EFBAccessTileSize` (default 64; 0 makes one tile of the whole EFB). Each tile keeps a `frame_access_mask` shifted at every frame end. When the FIFO goes idle, and at a draw done or PE token command (`BPStructs.cpp`), `RefreshPeekCache()` reads again, without waiting, the tiles touched in recent frames, then submits.
- **Invalidation.** Every flushed draw marks the cache out of date (`FlagPeekCacheAsOutOfDate()`). Unless `Hacks/EFBAccessDeferInvalidation` (false) is on, the cache is invalidated at once, so the next peek after a draw misses unless a refresh has re-read its tile since [inferred from `InvalidatePeekCache()`].
- **Pokes** are batched as point vertices and drawn before the next batch (`FlushEFBPokes()`).
- **EFB textures** (host-side): colour RGBA8 (`GetEFBColorFormat()`); depth D32F, or D24_S8 when `BUG_BROKEN_D32F_CLEAR` matches (Qualcomm's Vulkan driver, [06](06-vulkan-backend.md#42-every-vulkan-entry-that-can-match-on-the-fold-7)). The size is the native size times the scale, which, if the width would exceed `MaxTextureSize`, is set in one step to `MaxTextureSize / EFB_WIDTH` (`CalculateTargetSize()`). GFX `Settings/InternalResolution` defaults to 1 and `MaxInternalResolution` to 12.

## 13. Custom textures, assets and graphics mods

Zone: host-side (they replace content by design).

- **Custom textures** (`HiresTextures.cpp`). With GFX `Settings/HiresTextures` (false), `HiresTexture::Update()` scans the user folder's Load/Textures directory for the game's IDs and watches it for changes through `Common::FilesystemWatcher` (`Source/Core/Common/FilesystemWatcher.cpp`, the wtr watcher). `Settings/CacheHiresTextures` (false) preloads every texture. `HiresTexture::Search()` runs when a new entry is created (§10); `VideoCommon::ValidateTextureData()` rejects a file whose size does not fit.
- **Resources and assets.** `CustomResourceManager` (`Source/Core/VideoCommon/Resources/`) loads through `CustomAssetCache`, which `70abcb20` (Mar 2025) built on a least-recently-used policy with purging under memory pressure [log].
  - Its memory budget is physical memory minus max(half of it, min(it, 2 GiB)) (`CustomAssetCache::Initialize()`): about half of the Fold 7's memory [inferred: STATE.md gives MemTotal 15,103 MiB].
  - `CustomAssetLoader` uses two worker threads; the manager adds a "resource-worker" thread and its own shader compiler.
  - `2d21a992` separated resources (several chained assets, such as a material) from assets [log].
- **Graphics mods** (`Source/Core/VideoCommon/GraphicsModSystem/`), GFX `Settings/EnableMods` (false).
  - `GraphicsModGroupConfig` reads JSON mods from the user folder's GraphicMods directory and from the system folder; subfolders since `6b7a9e6a` [log].
  - `GraphicsModManager` maps texture names and frame-buffer sizes to actions (move, print, scale, skip, custom pipeline), called from `Flush()`, texture creation and load, and copies.
  - A changed mod configuration (`GetChangeCount()`) reloads the mods and empties the texture cache.

## 14. Presentation

Zone: host-side, except finding the frame's texture (`TextureCacheBase::GetXFBTexture()`), which is emulated behaviour. File: `Source/Core/VideoCommon/Present.cpp`.

- **Two triggers.**
  - Normally `Video_OutputXFB()` (CPU thread, at emulated scan-out) pushes `Presenter::ViSwap()` with a target host time from `GetTargetHostTime()`, plus the next estimated swap time.
  - With `ImmediateXFBEnable`, `BPStructs.cpp` calls `ImmediateSwap()` at the copy itself; GFX `Hacks/CapImmediateXFB` (false) limits that to one per field.
  - `cc331feb` (Oct 2025) made the presenter take the swap time from the CPU thread, removing an unsafe `GetTicks()` call on the video thread [log].
- **Duplicates.** `FetchXFB()` reports a duplicate when the same copy is shown again; with `SkipDuplicateXFBs` (or `Hacks/VISkip`) a duplicate fires `before_present_event` but is not presented.
- **`Present()`**, in order:
  1. Flush the vertex manager (the utility draws share its buffer).
  2. `UpdateDrawRectangle()`, `BeginUtilityDrawing()`, `BindBackbuffer()` with black.
  3. `RenderXFBToScreen()` through `PostProcessing::BlitFromTexture()`.
  4. Finish and draw the ImGui frame.
  5. Under `m_swap_mutex`, sleep until the presentation time (`CoreTiming::SleepUntil()`), then `PresentBackbuffer()`.
  6. Begin the next ImGui frame and `EndUtilityDrawing()`.
- **Pacing** (`GetUpdatedPresentationTime()`): with Core `SmoothEarlyPresentation` off (default), present at the intended time, or at once when `ImmediateXFBEnable` or Core `RushFramePresentation` (default off) is on. With it on, an offset drifts slowly back and quickly forward, "tuned to handle the terrible pacing in Brawl". Added by `c2a1dce2` and `16260040` (Oct 2025) [log].
- **Post-processing** (`PostProcessing.cpp`): user shaders are .glsl files from the user folder's Shaders directory, then the system one, with subfolders for anaglyph and passive stereo. An intermediate buffer exists only when a user shader is set; colour correction has its own settings in the GFX section ColorCorrection (colour-space and gamma correction off by default).
- **On-screen UI** (`OnScreenUI.cpp`): ImGui with its own pipeline (`RecompileImGuiPipeline()`), OSD messages, the statistics windows and the metrics of §15.
- **Frame dumps** (`FrameDumper.cpp`): render to a dump texture, read back through staging textures, encode on a dump thread. Video needs `HAVE_FFMPEG`, defined when CMake finds FFmpeg (`ENCODE_FRAMEDUMPS` is on by default, then `find_package(FFmpeg)` decides; the Android `build.gradle.kts` passes no FFmpeg option, and `Externals/FFmpeg-bin` holds Windows binaries) [lead: whether the Android build finds it; look for "libav/ffmpeg found" in its CMake output].
- **Surfaces.** `ChangeSurface()` and `ResizeSurface()` only record the request; the back end acts at `BindBackbuffer()` ([06](06-vulkan-backend.md#12-swap-chain-and-presentation-on-android)).

## 15. Performance metrics and statistics

Zone: host-side.

- **What is counted.**
  - FPS counts presents: `Core::Callback_FramePresented()` on `after_present_event` calls `CountFrame()`, so skipped duplicates are not counted.
  - VPS counts emulated fields (`CountVBlank()` in `Source/Core/Core/HW/VideoInterface.cpp`).
  - Speed comes from performance markers (`CountPerformanceMarker()`).
  - The window is GFX `Settings/PerfSampWindowMS` (1000).
- **Overlays.** `Settings/ShowFPS`, `ShowFTimes`, `ShowVPS`, `ShowVTimes`, `ShowSpeed`, `ShowGraphs` are all false by default; `ShowSpeedColors` is true.
  - "Show Frame Times" prints the average frame time (dt), its standard deviation (±) and "ofs": the latest actual present time minus the intended one (`bf61c890`) [log].
  - `ShowInternalResolution` (false) shows the EFB and XFB sizes (`fb4ff3e5`, `6f72de35`, `c958dbc4`) [log].
  - Android: Graphics Settings › Statistics.
- **Logging to file.** `Settings/LogRenderTimeToFile` (false; Android "Log Render Time to File") appends each frame time to render_times.txt and each field time to vblank_times.txt in the user folder's Logs directory (`PerformanceTracker::LogRenderTimeToFile()`). The setting's own description says render_time.txt; look for render_times.txt, the name in `PerformanceMetrics.h` ([09](09-testing-debugging-tools.md), P5). This is the frame-time log to collect on the phone.
- **Statistics** (`Statistics.cpp`, `g_stats`): shader, texture and vertex-loader counts, and per-frame counters (draw calls, primitives, streamed bytes, EFB peeks and pokes). They are reset at `before_frame_event` and shown with `Settings/OverlayStats`, `OverlayProjStats` and `OverlayScissorStats` (all false). They are plain integers, safe because only the video thread touches them [inferred].

## 16. History, January 2025 to the pin

From `git log -- Source/Core/VideoCommon/` [log]:

- **Threads and requests:** `37aa65af` (`MoveOnlyFunction`), `63b848ca`, `6c158ed5`, `09a125fe` (the queue without a mutex), `700abd68` (passthrough set at start-up).
- **Presentation:** `cc331feb`, `c2a1dce2`, `16260040`, `bf61c890` (Oct 2025); `ba15ddd6` and `afd343ec` (May 2026: Presenter changes reverted, custom cropping redone); `5f372d6b`.
- **Shaders:** `96fe6a15` (include files), `75c66e35` (`ClearAllWork()` on shut-down), `506e3782`, `e5eabd08` (UID version 9).
- **Texture cache:** `93c28ee3`, `e051e572`, `e6fc6aa1` and `9263f6b7` (refactors "in preparation for a future enhancement", Aug–Oct 2026), `d74e757b`, `8c1f30bb`, `fdbc2883`, `60156f4f`, `56845b2b`.
- **Assets and mods:** `70abcb20`, `12d178a8`, `7afa9e6c` (Mar 2025), `774a84a9`, `2d21a992`, `6b7a9e6a`, `a0a4e02e` (the old custom-shader feature removed in favour of materials), `b0c77784`.
- **arm64:** `6103e4f5`, and `9c60ba93` and `f22dd867` (`VertexLoaderARM64` optimisations, Oct 2026).
- **Interfaces and robustness:** `c18c0390`, `4fb368cf`, `bad78cfe`, `45b9def4`, `f9c3f06f` (`PerformanceMetrics` moved into `System`), `f5438ce0`, `66c392f7`, `63557b8a`.

## Invariants

- **I1. Graphics code reads `g_ActiveConfig`, never `g_Config`.** It changes in `CheckForConfigChanges()`, on the video thread, at a frame end (`VideoConfig.h` header comment), and otherwise only through `UpdateActiveConfig()` calls while the back end starts (`VideoBackendBase::InitializeShared()`, the Vulkan `Initialize()` and the `VKGfx` constructor). Broken: settings that change in the middle of a frame, and races with the UI thread.
- **I2. Caches and pipeline maps change only on the video thread.** Workers only create shaders and pipelines; `Retrieve()` inserts them on the video thread (`RetrieveWorkItems()`). The back-end factories must be thread-safe. Broken: map corruption or a back end entered from two threads.
- **I3. UID structs are trivially copyable, zero-filled, and compared byte for byte.** A layout change bumps `GX_PIPELINE_UID_VERSION` (`GXPipelineTypes.h`). Broken: duplicate pipelines from uninitialised padding, or an old UID cache read into a new layout.
- **I4. Flush the batch before any utility draw.** `BeginUtilityDrawing()` and `Present()` call `g_vertex_manager->Flush()`; after `CommitBuffer()` no utility vertices may be uploaded. Broken: garbage vertices, or a lost binding.
- **I5. `FinishedRendering()` comes after `BeginUtilityDrawing()`.** The flush inside it can render into the texture again (`CopyEFBToCacheEntry()`, `CopyEFB()`; `21ac489d`). Broken: sampling a texture in the wrong layout on Vulkan.
- **I6. The CPU thread reaches video state only through `AsyncRequests`.** There is one producer, and the passthrough flag is set once, in `init_video` at the start of the video thread (in dual core) before the back end initialises, and not changed afterwards (`SetPassthrough()`, `GetInitializedVideoGuard()`). Broken: lost requests or races.
- **I7. Pipelines are destroyed only after the GPU is idle.** `CheckForConfigChanges()` and `AbstractGfx::OnConfigChanged()` call `WaitForGPUIdle()` before reloading. Broken: device loss on back ends that destroy pipelines at once (Vulkan, [06](06-vulkan-backend.md#invariants)).
- **I8. Native vertex formats are made only on the video thread.** `GetOrCreateLoader<true>()` (the preprocessing pass on the CPU thread) skips `GetOrCreateMatchingFormat()`; `s_vertex_loader_map_lock` guards the loader map shared by both. Broken: back-end calls from the CPU thread in deterministic mode.
- **I9. Video code on the CPU thread runs with the default SIMD state** (`RunGpuOnCpu()`). Broken: different results between single and dual core.

## Pitfalls

- **P1. Reading CPU-thread timing on the video thread.** `ImmediateSwap()` once called `GetTicks()` from the GPU thread ("TODO: GetTicks is not sane from the GPU thread"); `cc331feb` passes the time from the CPU thread instead [log].
- **P2. Choosing passthrough lazily.** AsyncRequests had a `SetEnable()` and set passthrough later; `700abd68` sets it once at start-up "to not be racy" [log].
- **P3. Marking a texture finished too early.** Calling `FinishedRendering()` before `BeginUtilityDrawing()` left render targets in the wrong layout; `21ac489d` swapped them in four places [log].
- **P4. Callbacks that outlive their owner.** The config callback was never removed; `45b9def4` keeps its ID and removes it in `VideoConfig::Shutdown()` [log]. A tracker in libvideocommon unregistering a callback held in libcore raced at shut-down; `bad78cfe` calls it directly [log].
- **P5. Locking half a function.** Asset load and unload raced; `774a84a9` locks the whole function and makes the getters atomic [log].
- **P6. Moving queries away from their draw.** Splitting the query begin and end from the draw broke a Mali driver; `ec36fce7` put them back around `DrawCurrentBatch()` [log].
- **P7. Trusting a save state.** Restored FIFO pointers were unchecked; `f5438ce0` rejects offsets outside the buffer [log].
- **P8. Latent quirks found at the pin, none known to be hit** [inferred]:
  - `ShaderCache::Reload()` closes the UID cache file and never reopens it, so pipelines first seen after a host-config change are not recorded for that session;
  - in `Synchronous` mode, a UID still queued from the UID cache is compiled again on the video thread, and the later copy is discarded;
  - `m_present_count` is incremented in `ViSwap()` and again in `Present()`;
  - the `AbstractPipeline.h` comment says "three pipeline usages" and lists four.

## How to change it

Zone: §3, §5–§9 and §13–§15 are host-side work an AI may help with, disclosed. Changes to generators, `PipelineUtils.cpp`, the texture cache's matching rules, copies, EFB access, the FIFO or timing are emulated behaviour and out of bounds ([00-ai-rules](../00-ai-rules.md#dolphin)).

- **Add a back-end capability.**
  1. A flag in `BackendInfo` (`Source/Core/VideoCommon/VideoConfig.h`).
  2. Set it in every back end's `InitBackendInfo()` path (§3 resets it to the default first).
  3. Gate the feature on it.
  4. If it changes shader text, add a `backend_*` bit to `ShaderHostConfig` and `GetCurrent()`; that starts new cache files.

  Imitate `0ace5f5d` ([06](06-vulkan-backend.md#how-to-change-it)).
- **Add a setting.** Imitate `fb4ff3e5`: an `Info` in `Source/Core/Core/Config/GraphicsSettings.cpp` and its header, a member read in `VideoConfig::Refresh()`, the use, and the UI. If a change must rebuild something, compare it in `CheckForConfigChanges()` and add a bit. A presentation setting: imitate `c2a1dce2`.
- **Change the asynchronous compiler.** Keep `Retrieve()` on the video thread and clear work on shut-down (`75c66e35`). Test with `Settings/ShaderCompilerThreads` at 0 (synchronous fallback), 1 and −1.
- **Change a UID struct** (the generator part is emulated behaviour): bump `GX_PIPELINE_UID_VERSION`, as `e5eabd08` did.

## How to check

- **Log lines** (log type VIDEO): "Loaded … cached shaders from …", "Read … pipeline UIDs from …", "Approximating logic op with blending…", "Failed to allocate a …x…x… texture". On screen: "Video config changed, reloading shaders.", "Compiling shaders: n/m".
- **Stutter.** Turn on Show Frame Times, then compare `Synchronous` with Hybrid Ubershaders on the same scene from a cool start (`research/STATE.md`). Log Render Time to File gives the per-frame record.
- **Cache problems.** Turn off GFX `Settings/ShaderCache` to rule out a bad file; delete the game's .uidcache to stop the start-up recompiles.
- **Vertex loader JIT.** Set GFX `Settings/VertexLoaderType` to `Compare` (`VertexLoaderTester` runs the software and native loaders and compares; `bffaec9c`), or to `Software`.
- **Statistics.** `Settings/OverlayStats` for draw calls, streamed bytes and EFB peeks per frame.
- **Recording a frame.** The FIFO player and other tools are in [09](09-testing-debugging-tools.md); Vulkan validation is in [06](06-vulkan-backend.md#how-to-check).

## In flux at the pin

- iwubcode's texture-cache and resource series (`93c28ee3`, `e051e572`, `e6fc6aa1`, `9263f6b7`, `a0a4e02e`, `b0c77784`), Aug–Nov 2026, says more is coming ("a future enhancement", "Materials in the future").
- `4fb368cf` (Oct 2026) changed the vertex-manager contract.
- `9c60ba93`, `f22dd867` and `6103e4f5` (Oct 2026) are new arm64 code paths.
- `63557b8a` (13 Nov 2026) changed the FPS arithmetic in `PerformanceTracker.cpp`.

## Terms

- **UID:** a plain struct that identifies one generated shader or pipeline, compared byte for byte.
- **Specialised shader:** generated for one UID. **Uber shader:** one shader that covers many UIDs at run time.
- **Host config:** `ShaderHostConfig`, the settings and capability bits that select generator variants and cache file names.
- **Kick:** an early submit with no wait.
- **XFB copy:** the copy that ends a frame; it fires `after_frame_event`.
- **Peek, poke:** a CPU read or write of the frame through `EFBInterface`.
- **Passthrough:** AsyncRequests calling the request directly, in single core.

## Not covered

- The generators, uber shaders, TEV, lighting, texture formats and decoders, TMEM, BP, CP and XF register handling, the EFB formats and copy rules: emulated behaviour, named only.
- `CPUCull.cpp`, `FreeLookCamera.cpp`, `Widescreen.cpp`, `NetPlayChatUI.cpp`, `NetPlayGolfUI.cpp`, `OnScreenDisplay.cpp` and `VideoState.cpp`, beyond their names.
- Not read: `TextureCacheBase.cpp` beyond the functions named; `MaterialResource.cpp`, `ShaderResource.cpp`, `MeshAsset.cpp`; the graphics-mod JSON format; `FrameDumpFFMpeg.cpp`.
- The software, Null, D3D and Metal back ends. Android menus beyond the labels quoted ([07](07-android-app.md)).
- Nothing here was measured on the Fold 7.

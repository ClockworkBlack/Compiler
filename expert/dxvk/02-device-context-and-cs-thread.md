# DXVK's core runtime: instance, device, the CS thread, the context and submission

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** you need to know which thread runs what in DXVK; a game stalls in a `synchronize` call or the HUD shows CS or GPU sync time; render passes split more often than expected on Turnip; a clear, resolve or copy breaks a render pass; you are reading a hang report or `DxvkSubmissionQueue` errors; you are about to change `src/dxvk/dxvk_context.cpp`, `dxvk_cs.*`, `dxvk_cmdlist.*`, `dxvk_queue.*` or `dxvk_device.*`.
> **Read first:** [01](01-tree-build-contributing.md) (tree, `Rc`, locks). Memory and resources are [03](03-memory-and-resources.md); pipelines [04](04-pipelines-and-shaders.md); the front ends that feed the CS thread [06](06-d3d11-and-dxgi.md) and [07](07-d3d9-and-d3d8.md); which Vulkan features are required [09](09-vulkan-requirements-and-drivers.md).
> **Covers:** `src/dxvk/dxvk_instance.*`, `dxvk_adapter.*`, `dxvk_device.*`, `dxvk_device_info.*`, `dxvk_device_filter.*`, `dxvk_extension_provider.h`, `dxvk_platform_exts.*`, `dxvk_cs.*`, `dxvk_context.*` (read by function, not end to end: it has 247 methods), `dxvk_context_state.h`, `dxvk_barrier.*`, `dxvk_access.h`, `dxvk_cmdlist.*`, `dxvk_queue.*`, `dxvk_fence.*`, `dxvk_signal.h`, `dxvk_hang.*`, `dxvk_gpu_query.*`, `dxvk_gpu_event.*`, the `dxvk_meta_` headers (`dxvk_meta_blit.h`, `dxvk_meta_clear.h`, `dxvk_meta_copy.h`, `dxvk_meta_mipgen.h`, `dxvk_meta_resolve.h`), `dxvk_pipemanager.cpp` (threads only), `dxvk_descriptor_worker.cpp`, `dxvk_limits.h`, `src/util/util_flush.*`, and the D3D11 immediate context where it drives the CS thread (`src/d3d11/d3d11_context_imm.cpp`, `d3d11_context.h`). History 2025 to the pin.

## 1. The model in one screen

```text
app thread(s)                       dxvk-cs                     dxvk-submit            dxvk-queue
D3D11/D3D9 call ─► EmitCs(lambda)  ─► chunk (16 KiB) full
                   or flush         ─► dispatchChunk ─► DxvkContext::*()  records into DxvkCommandList
ConsiderFlush (GpuFlushTracker)     ─► ... flushCommandList ─► DxvkDevice::submitCommandList
                                                               ─► vkQueueSubmit2 (timeline sems)
                                                                                     ─► vkWaitSemaphores
                                                                                        notifyObjects (resources
                                                                                        released, signals fired)
                                                                                        reset + recycle list
side threads: dxvk-shader-{h,n,l} (pipeline compiles), dxvk-descriptor (heap/buffer models only),
              dxvk-frame (presentation, see 08), dxvk-cache (shader cache), one per DxvkFence with waits
```

- **Front ends never call Vulkan for rendering.** They capture each operation as a lambda (`EmitCs`) into a `DxvkCsChunk`. The CS ("command stream") thread runs the lambdas against a single `DxvkContext`, which owns all render state and records Vulkan commands. One CS thread exists per D3D11 immediate context and per D3D9 device.
- **`DxvkContext` is lazy.** Setters only store state and set dirty flags (`DxvkContextFlag`). The draw calls `commitGraphicsState()`, which starts or keeps the render pass, emits barriers, binds pipelines and descriptors.
- **Render passes are kept open as long as possible**, and clears, discards and resolves are deferred so that they become load/store/resolve operations. On tile-based GPUs (Turnip is on the list) every render pass is recorded into a secondary command buffer, so the final `vkCmdBeginRendering` with the final load/store ops and render area is written when the pass ends (`renderPassUnbindFramebuffer()`).
- **A command list has five command buffers** (`DxvkCmdBuffer`): `ExecBuffer` (the main stream), `InitBuffer` and `InitBarriers` (run before it in the same submission), `SdmaBuffer` and `SdmaBarriers` (run on a transfer queue if there is a dedicated one). Copies and uploads that do not depend on the current command list are moved to the init or SDMA buffers, so they do not end the render pass.
- **Completion is observed by one thread** (`dxvk-queue`) waiting on timeline semaphores. When a command list completes, its tracked objects are released and resources become "not in use".

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/dxvk/dxvk_instance.cpp` | Config load, Vulkan loader, extension providers, instance creation, `DXVK_DEBUG`, adapter enumeration and sorting | `DxvkInstance::DxvkInstance()`, `initAdapters()` |
| `src/dxvk/dxvk_device_filter.cpp` | Which physical devices are offered | `DxvkDeviceFilter::testAdapter()` |
| `src/dxvk/dxvk_adapter.cpp` | One physical device; device creation with a safe-mode retry | `DxvkAdapter::createDevice()` |
| `src/dxvk/dxvk_device_info.cpp` | Feature and extension query, per-driver disabling, queue choice | `DxvkDeviceCapabilities::DxvkDeviceCapabilities()`, `disableUnusedFeatures()`, `enableQueues()` |
| `src/dxvk/dxvk_device.cpp` | The device: factories, waits, per-driver performance hints | `DxvkDevice::getPerfHints()`, `waitForResource()` |
| `src/dxvk/dxvk_cs.h`, `dxvk_cs.cpp` | Chunks, the chunk pool, the CS thread | `DxvkCsChunk::push()`, `DxvkCsThread::threadFunc()` |
| `src/util/util_flush.cpp` | When a front end submits | `GpuFlushTracker::considerFlush()` |
| `src/dxvk/dxvk_context.h`, `dxvk_context.cpp` | All recording logic | Section 6 |
| `src/dxvk/dxvk_context_state.h` | `DxvkContextFlag`, `DxvkContextState`, deferred clear and resolve records | `DxvkContextFlag` |
| `src/dxvk/dxvk_barrier.h`, `dxvk_barrier.cpp` | Hazard tracking by address range, barrier batching | `DxvkBarrierTracker`, `DxvkBarrierBatch::addImageBarrier()` |
| `src/dxvk/dxvk_access.h` | `DxvkAccess`, tracking references, `DxvkObjectTracker` | `DxvkObjectTracker::track()` |
| `src/dxvk/dxvk_cmdlist.h`, `dxvk_cmdlist.cpp` | Command buffers, tracking, submission order | `DxvkCommandList::submit()`, `track()` |
| `src/dxvk/dxvk_queue.cpp` | The submit and finish threads | `submitCmdLists()`, `finishCmdLists()` |
| `src/dxvk/dxvk_hang.cpp` | Checkpoints and fault reports (only with `DXVK_DEBUG=hang`) | `DxvkCheckpointBuffer::printHangInfo()` |
| `src/dxvk/dxvk_gpu_query.*`, `dxvk_gpu_event.*` | Virtual queries over Vulkan query pools; `VkEvent` wrappers | `DxvkQuery::getData()`, `DxvkContext::signalGpuEvent()` |
| `src/dxvk/dxvk_meta_copy.h` and the other `dxvk_meta_` headers | Shared pipelines for blit, clear, copy, mip generation, resolve | `DxvkMetaCopyObjects`, `DxvkMetaMipGenObjects` |
| `src/dxvk/dxvk_limits.h` | Hard limits | `MaxNumQueuedCommandBuffers` |

## 3. Start-up: instance, adapters, device

`DxvkInstance::DxvkInstance()` (`src/dxvk/dxvk_instance.cpp`) runs, in this order:

1. Logs `Game:`, `DXVK:` and `Build:` lines, calls `wsi::init()`.
2. Loads config: `Config::getUserConfig()` first, then merges `Config::getAppConfig()`. `Config::merge()` uses `insert`, so **user settings win over built-in app profiles**. Builds `DxvkOptions`.
3. Loads the Vulkan library (`initVulkanLoader()`; on Windows `winevulkan.dll` before `vulkan-1.dll`, see [01](01-tree-build-contributing.md#3-the-build)).
4. Collects extension providers: `DxvkPlatformExts` (the WSI's instance extensions) always, plus `VrInstance` (OpenVR) and `DxvkXrProvider` (OpenXR) on Windows. Each implements `DxvkExtensionProvider` (`src/dxvk/dxvk_extension_provider.h`: `getInstanceExtensions()`, `getDeviceExtensions()`, `initInstanceExtensions()`, `initDeviceExtensions()`).
5. Creates the instance (`initVulkanInstance()`), including the debug mode from `DXVK_DEBUG`: `validation`, `markers`, `capture` (also set by `dxvk.enableDebugUtils = True`, or by `ENABLE_VULKAN_RENDERDOC_CAPTURE=1` or a non-empty `MESA_VK_TRACE` when `DXVK_DEBUG` is unset), or `hang` (checked after `capture`, so `dxvk.enableDebugUtils` turns `hang` into plain capture). With none set, `VK_EXT_debug_utils` is not enabled at all.
6. Enumerates adapters (`initAdapters()`): skips CPU devices when any non-CPU device exists, applies `DxvkDeviceFilter::testAdapter()`, which first checks `DxvkAdapter::isCompatible()` and then the filters (`DXVK_FILTER_DEVICE_NAME` or `dxvk.deviceFilter`, `DXVK_FILTER_DEVICE_UUID`, both substring matches; either one also lets CPU devices through). Sorts discrete before integrated before virtual (stable). `dxvk.hideIntegratedGraphics` drops integrated GPUs when a discrete one exists. With exactly one discrete and one integrated GPU, the integrated one is linked to the discrete one (`linkToDGPU()`).

`DxvkVulkanApiVersion` is `VK_API_VERSION_1_3` (`src/dxvk/dxvk_instance.h`); `DxvkDeviceCapabilities` returns with nothing queried for a device below it.

**Device creation** (`DxvkAdapter::createDevice()` in `src/dxvk/dxvk_adapter.cpp`) tries once normally and once in "safe mode" if that fails, then throws `DxvkError("Failed to initialize DXVK device.")`. At the pin, safe mode changes one thing in `DxvkDeviceCapabilities::disableUnusedFeatures()`: it turns off `VK_NVX_binary_import` and `VK_NVX_image_view_handle`, which the comment says "can also cause device creation errors for unknown reasons".

**How features and extensions are requested** (`src/dxvk/dxvk_device_info.cpp`):

1. `initSupportedExtensions()`, `initSupportedFeatures()`, `initDeviceProperties()`, `initQueueProperties()`, `initMemoryProperties()` fill `m_extensionsSupported`, `m_featuresSupported`, `m_properties`.
2. `disableUnusedFeatures()` clears supported bits DXVK must not use on this driver. This is where per-driver policy lives. Examples that matter on the Fold 7:
   - `VK_EXT_descriptor_heap` is used only on RADV, NVK, llvmpipe and Intel's Mesa driver (and NVIDIA from 595.84). The comment says it stays off on Turnip "to give the driver as much information about resources used as possible". `VK_EXT_descriptor_buffer` is used only on RADV, NVK, llvmpipe and some NVIDIA, AMD and Intel (Mesa) cases. Both are overridable with `dxvk.enableDescriptorHeap` and `dxvk.enableDescriptorBuffer` (`Tristate`). So **Turnip runs the legacy descriptor-set path** (log line `Binding model: Legacy` from `DxvkDevice::logBindingModel()`); see [03](03-memory-and-resources.md).
   - `VK_EXT_multi_draw` is turned off for `VK_DRIVER_ID_QUALCOMM_PROPRIETARY` ("broken on proprietary qcom on some devices"), not for Turnip.
   - Sparse binding is turned off unless a sparse queue exists and `sparseBinding`, `sparseResidencyBuffer`, `sparseResidencyImage2D` and `sparseResidencyAliased` are all supported.
   - Hang-debug extensions (`VK_KHR_device_fault`, AMD buffer markers, NV checkpoints) are disabled unless `DXVK_DEBUG=hang`.
3. `enableFeaturesAndExtensions()` walks `getFeatureList()` and **enables every supported feature DXVK knows**, plus the extension that provides it. `VK_EXT_memory_budget` is a "passive" extension: queried, never put in the enabled list.
4. `enableQueues()` picks a graphics+compute family, a transfer-only family if any (else a compute family, else graphics), and a sparse family (graphics if it has `VK_QUEUE_SPARSE_BINDING_BIT`).
5. Required features and the suitability check (`isSuitable()`, `FeatureEntry::featureRequired`) are [09](09-vulkan-requirements-and-drivers.md).

**Performance hints** (`DxvkDevice::getPerfHints()` in `src/dxvk/dxvk_device.cpp`) are per-driver switches read all over the code. The one that matters most here:

```cpp src=src/dxvk/dxvk_device.cpp
    // On tilers we need to respect render passes some more. Most of
    // these drivers probably can't run DXVK anyway, but might as well
    bool tilerMode = m_adapter->matchesDriver(VK_DRIVER_ID_MESA_TURNIP)
                  || m_adapter->matchesDriver(VK_DRIVER_ID_QUALCOMM_PROPRIETARY)
...
    applyTristate(tilerMode, m_options.tilerMode);
    hints.preferRenderPassOps = tilerMode;
    hints.preferCachedMemory = tilerMode;
```

`dxvk.tilerMode` (`Tristate`, default `Auto`, `src/dxvk/dxvk_options.cpp`) overrides it `[log]` `821386ae`. Where `preferRenderPassOps` changes behaviour: secondary command buffers for every pass (section 6.3), keeping image barriers as image barriers (`DxvkBarrierBatch`, section 6.4), allocating new storage for inline resolves (`flushRenderPassResolves()`), and in the front ends the flush heuristic and explicit-flush skipping (section 5). `preferCachedMemory` is in [03](03-memory-and-resources.md). Other hints: `preferComputeMipGen` only on RADV with a minimum subgroup size of 32; `preferFbDepthStencilCopy` on AMD drivers; `renderPassClearFormatBug` and `renderPassResolveFormatBug` on NVIDIA.

`DxvkDevice::DxvkDevice()` creates the `DxvkSubmissionQueue` last in its initializer list (only `m_shaderCache` is declared after it), and since `736e80bedeb4` (the pin) the queue starts its two threads at the end of its own constructor, after the timeline semaphores exist ("Start threads only when everything else is initialized").

## 4. The CS command stream

### Recording

- `DxvkCsChunk` (`src/dxvk/dxvk_cs.h`) is a 16 KiB block (`DxvkCsChunkSize = 16384`, 64-byte aligned) holding a singly linked list of `DxvkCsCmd` objects placed in it with placement new. `push(T&)` wraps a lambda in `DxvkCsTypedCmd<T>`; `pushCmd<M, T>()` adds a `DxvkCsDataCmd` followed by a packed array of `M`, which `pushData()` can extend while it is the last command (used by front ends to batch draws or bindings into one command).
- A push that does not fit returns `false`/`nullptr`; the front end then hands the chunk over and allocates a new one (`EmitCs()` and `EmitCsCmd()` in `src/d3d11/d3d11_context.h`). The second push into the fresh chunk is not checked, so a single command must fit in 16 KiB. On the D3D11 immediate context every chunk that fills up also triggers `ConsiderFlush(GpuFlushType::ImplicitWeakHint)`.
- Chunks are pooled (`DxvkCsChunkPool`, a mutex-protected free list). `DxvkCsChunkRef` is a counted handle that returns the chunk to its pool at zero.
- `DxvkCsChunkFlag::SingleUse`: `executeAll()` destroys each command right after running it. The D3D11 immediate context, the D3D11 initializer and D3D9 use it. D3D11 deferred contexts allocate chunks without it (`d3d11_context_def.cpp` passes `0u`), so a command list can be executed many times; the commands are destroyed only when the chunk is reset.

**Capture rules.** A lambda runs later, on the CS thread, while the application thread has moved on. So:

- capture by value, with names starting `c` (`cImage = std::move(image)`), and move `Rc`/`Com` objects in, so the lambda owns what it uses;
- avoid capturing `this` of a front-end object or references to front-end state; read the state on the application thread and copy it in. A few commands do capture them (`[this, ...]` in `src/d3d9/d3d9_device.cpp` and `src/d3d11/d3d11_video.cpp`, `[&cIaState = m_iaState]` in `d3d9_device.cpp`), so check what such a command touches before copying the pattern;
- the lambda receives only `DxvkContext* ctx` and must touch nothing but `ctx` and its captures.

### Dispatch and execution

`DxvkCsThread` (`src/dxvk/dxvk_cs.cpp`) has two queues, `Ordered` and `HighPriority` (`DxvkCsQueue`):

- `dispatchChunk()` appends to the ordered queue with a sequence number and returns it. After appending, if the sequence number has reached `MaxQueuedCsChunks` (256), it waits until chunk `seq - 256` has run before returning: the application thread cannot run more than 256 chunks ahead `[log]` `508ad04f` ("Main thread can run away otherwise").
- `injectChunk(queue, chunk, synchronize)` appends to either queue; with `synchronize` it waits until that chunk has run. The high-priority queue is used for resource initialisation from other threads (`D3D11Initializer`), some D3D11 texture and buffer operations, and by D3D9 (`D3D9DeviceEx` passes `DxvkCsQueue::HighPriority` to `injectChunk`).
- `threadFunc()` (thread name `dxvk-cs`) swaps both queues out under the lock, then runs chunks, draining high-priority chunks first and re-checking `m_hasHighPrio` after each chunk. High-priority chunks run **between** ordered chunks, never inside one. After each chunk with a sequence number it stores the counter and calls `notify_all()` on `m_condOnSync`; it was `notify_one()` until `7e03c549`, which could hang a second waiting thread `[log]`.
- `synchronize(seq)` waits until the ordered counter reaches `seq` (`SynchronizeAll` means the last dispatched). Time spent there is counted in `DxvkStatCounter::CsSyncCount` and `CsSyncTicks`; idle time of the CS thread in `CsIdleTicks`.
- Each chunk's reference is dropped right after it runs, so resources captured in it are released early.
- An exception (`DxvkError`) on the CS thread is logged as `Exception on CS thread!` and ends the thread loop.

**Ordering guarantees.** Ordered chunks run in dispatch order, and commands in a chunk run in recording order. Nothing orders a high-priority chunk relative to ordered chunks other than "after whatever ordered chunk is running when it is picked up". Code that injects a high-priority chunk must not depend on ordered work that has been recorded but not dispatched.

**Synchronising with the front end.** A front end that needs a result of the CS thread (a mapped resource the GPU may still use, a query result, `Map` with `D3D11_MAP_READ`) first calls `SynchronizeCsThread(seq)` with the sequence number at which the resource was last used (tracked per resource by the front end, for example `TrackTextureSequenceNumber()`), then waits on the GPU through `DxvkDevice::waitForResource()`.

**Cost model.** A command costs one virtual call and its captured data; chunks amortise the lock and the wake-up. The application thread pays for capturing and for hand-over when a chunk fills; it blocks only on the 256-chunk limit, on `synchronize`, and on the submission limit (section 5).

## 5. When work is submitted

The front end decides; the context only records. In D3D11 (`src/d3d11/d3d11_context_imm.cpp`):

- `ConsiderFlush(type)` asks `GpuFlushTracker::considerFlush()` (`src/util/util_flush.cpp`) with the current chunk sequence number, the last completed submission and an estimated GPU cost.
- Flush types, strongest first: `ExplicitFlush` (Flush or Present), `ImplicitSynchronization` (the app waits for something), `ImplicitStrongHint`, `ImplicitWeakHint`. Numbers in `considerFlush()`: a strong hint flushes after 3 chunks since the last flush; a weak hint needs 6; synchronisation and weak hints flush at once if fewer than 2 submissions are in flight, otherwise after `min(20, pending * 3)` chunks. A request weaker than the tracker's maximum type flushes only when the estimated cost reaches `GpuCostEstimate::MaxCostPerSubmission` (1,500; a render pass counts 10, a dispatch 4, a transfer 2).
- On tilers (`preferRenderPassOps`) the maximum type is `ImplicitStrongHint` (`D3D11ImmediateContext::GetMaxFlushType()`), so weak hints are ignored `[log]` `80fb7e22`, and at each render-pass boundary a request rejected earlier is executed (`NotifyRenderPassBoundary()`) `[log]` `a1456344`. An explicit `Flush()` without an event is ignored while a multisampled pass is still unresolved (or always, with `ignoreExplicitFlush`), "a very dirty heuristic to work around some Unity Engine performance issues" (`RequestFlush()`); it was re-introduced in `c276b56b` (Apr 2026), whose message warns it "May or may not cause deadlocks in some cases" `[log]`.
- `ExecuteFlush()` waits if `MaxNumQueuedCommandBuffers` (32, `src/dxvk/dxvk_limits.h`) submissions are outstanding, then emits a CS command that signals the submission fence and calls `DxvkContext::flushCommandList()`, dispatches the partly filled chunk (`FlushCsChunk()`) and tells the tracker (`notifyFlush()`). A flush therefore also hands the current chunk to the CS thread.

`DxvkContext::flushCommandList()` signals the context's tracking fence with the current tracking id, hands the list to `DxvkDevice::submitCommandList()` and starts recording a new one. `endFrame()` ends the render pass and counts frames.

## 6. `DxvkContext`: state, draws and render passes

### 6.1 State and dirty flags

`DxvkContextState` (`src/dxvk/dxvk_context_state.h`) groups state by stage: `id` (indirect buffers), `vi` (vertex and index buffers), `vp` (viewports), `om` (render targets, `DxvkRenderPassOps`, the `DxvkRenderingInfo` of the current pass, the attachment access mask, the render area seen so far), `pc` (push data), `xfb`, `dyn` (dynamic state values), `gp` and `cp` (pipeline shaders, state keys, spec constants). Shader resource bindings live in `m_descriptorState` and the binding arrays.

`DxvkContextFlag` (64 bits at most, checked by a `static_assert`) has three kinds of bits: render pass status (`GpRenderPassActive`, `GpRenderPassSuspended`, `GpRenderPassSecondaryCmd`, `GpRenderPassSideEffects`, `GpRenderPassNeedsFlush`, `GpRenderPassUnsynchronized`), dirty bits (`GpDirtyPipeline`, `GpDirtyViewport` and the other `GpDirty` and `CpDirty` names, `DirtyDrawBuffer`, `DirtyPushData`), and per-pipeline facts (`GpDynamicViewport` and the other `GpDynamic` names, `GpHasPushData`, `GpIndependentSets`). Setters such as `setRasterizerState()` write `m_state` and set a dirty bit; nothing is recorded.

`beginCurrentCommands()` sets nearly every dirty bit at the start of each command list, because Vulkan state does not survive command buffers. `beginRenderPass()` sets the dynamic-state dirty bits again on every pass start, on all GPUs (its comment: "Make sure all graphics state gets reapplied on the next draw"); that a secondary command buffer starts with no state is the likely reason `[inferred]`.

### 6.2 How a draw is prepared

`drawGeneric()` calls `commitGraphicsState<Indexed, Indirect>()`, which in order:

1. `updateGraphicsPipeline()` if `GpDirtyPipeline` (shader set changed).
2. `updateRenderTargets()` if `GpDirtyRenderTargets` or `GpRenderPassNeedsFlush`. A pass is ended only if the attachment set really changed; with rasterizer discard no attachments are bound at all (`815ca35f`).
3. Pauses transform feedback if the pipeline may change.
4. Before a pass starts: decides whether it can be *unsynchronized* (`renderPassStartUnsynchronized()`: no depth attachment and single-sampled), and dirties descriptors and buffers so every bound resource is checked for hazards.
5. Hazard check (`checkGraphicsHazards()`) when the pipeline writes storage resources or uses transform feedback, or the pass is unsynchronized. A hazard ends the pass and flushes barriers. An unsynchronized pass reverts to normal after `MaxUnsynchronizedDraws` (64) draws when no write is pending.
6. `beginRenderPass()` if no pass is active. Then `flushClearsInline()` for clears deferred while the pass was open.
7. Index and vertex buffers, spec constants, `updateGraphicsPipelineState()` (pipeline lookup or compile, [04](04-pipelines-and-shaders.md)), shader resources (`updateGraphicsShaderResources()`), transform feedback state, `updateDynamicState()`, push data, indirect buffer tracking.

If descriptor writing fails inside a secondary command buffer (heap models only), the function ends the pass, allocates a new descriptor range and starts again. If a binding needs an implicit resolve of a multisampled image, it ends the pass, resolves (`flushImplicitResolves()`) and starts again.

Multiple draws in one call are merged into `vkCmdDrawMultiEXT` batches of up to `DirectMultiDrawBatchSize` (256) when `DxvkContextFeature::DirectMultiDraw` is set (needs `VK_EXT_multi_draw` with `maxMultiDrawCount >= 256`); otherwise they are emitted one by one. Draws are unrolled with barriers between them when the pipeline has storage hazards (`needsDrawBarriers()`).

### 6.3 Render passes, clears, discards and resolves

**Start** (`beginRenderPass()` → `renderPassBindFramebuffer()`): transitions attachments, usually in `InitBuffer` so no barrier lands in the main stream (`acquireRenderTargets()`); demotes `LOAD` to `DONT_CARE` when the image is still `UNDEFINED`; begins occlusion and statistics queries. Then:

```cpp src=src/dxvk/dxvk_context.cpp
    // Some hardware will not work properly if we don't trim the render area,
    // so unconditionally use secondary command buffers on all tiler setups.
    bool useSecondaryCmdBuffer = m_device->perfHints().preferRenderPassOps;

    if (useSecondaryCmdBuffer) {
      // Begin secondary command buffer on tiling GPUs so that subsequent
      // resolve, discard and clear commands can modify render pass ops.
      m_flags.set(DxvkContextFlag::GpRenderPassSecondaryCmd);

      renderingInfo.flags |= VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT;

      m_cmd->beginSecondaryCommandBuffer(inheritance);
    } else {
      // Begin rendering right away on regular GPUs
      m_cmd->cmdBeginRendering(DxvkCmdBuffer::ExecBuffer, &renderingInfo);
    }
```

Desktop drivers lost secondary command buffers in `8b751b0b` ("Tired of getting undebuggable GPU hangs"); tilers got them for every pass in `d92226b6` (to trim the render area of trivial passes) `[log]`.

**Deferred clears and discards.** `clearRenderTarget()` never clears an image on the spot (a buffer attachment with a shadow view is cleared directly with `clearBufferView()`). It records a `DxvkDeferredClear` with `deferClear()` or `deferDiscard()`; a clear and a discard of the same view merge, and an overlapping but different view ends the pass. What happens next:

- the next pass on that image starts with `VK_ATTACHMENT_LOAD_OP_CLEAR` or `DONT_CARE` (`flushClears()`, `batchClear()`);
- during an open pass, `flushClearsInline()` on the next draw folds the clear into the pass's load op if the attachment has not been touched yet and the pass is in a secondary command buffer (`hoistInlineClear()`); otherwise it records `vkCmdClearAttachments`;
- at the end of a pass on a tiler, a clear or discard of an attachment recorded after its last draw sets that attachment's store op to `DONT_CARE` (`flushRenderPassDiscards()`). This is the main bandwidth saving on a tiler: content the game throws away is never written to memory.

**Resolves.** `resolveImage()` prefers, in order: folding the resolve into the open pass (`resolveImageInline()`), a render pass with a resolve attachment (`resolveImageRp()`), the shader path (`resolveImageFb()`, for unsupported modes, partial regions or mismatched depth formats), and `vkCmdResolveImage` (`resolveImageHw()`) as the last fallback. Inline resolves become resolve attachments of the pass at its end (`flushRenderPassResolves()`). On a tiler, when the destination is still in use, a full-subresource resolve gets new backing storage instead of waiting; on desktop it is resolved late instead (`3321d331`).

**End** (`endRenderPass()` → `renderPassUnbindFramebuffer()`): with a secondary command buffer, ends it, applies deferred resolves and discards, computes final ops (`finalizeLoadStoreOps()`), then records `vkCmdBeginRendering` and `vkCmdExecuteCommands` into `ExecBuffer`. `finalizeLoadStoreOps()` uses the attachment access mask: an untouched attachment gets `VK_ATTACHMENT_LOAD_OP_NONE`/`VK_ATTACHMENT_STORE_OP_NONE`; a read-only one keeps its contents with `VK_ATTACHMENT_STORE_OP_NONE` (or `DONT_CARE` if it was loaded with `DONT_CARE`); with no clear or resolve the render area shrinks to the region drawn and the layer count to 1 if nothing was layered. Without `separateDepthStencilAttachmentAccess` (maintenance7), depth and stencil access are unified. After the pass: a global barrier for untracked accesses (skipped for unsynchronized passes, which track everything), resolves outside the pass, and shader-readable images back to their default layout unless the pass is only suspended.

`endCurrentPass(suspend)` is what almost every non-draw operation calls first. `suspend = true` means "this is not the end of the logical pass": the next draw may begin a pass with `LOAD` ops on the same targets.

**Copies, blits, mips** come in variants: `...Hw` (a Vulkan transfer command), `...Fb` (a draw with a meta pipeline from `DxvkMetaCopyObjects`, `DxvkMetaBlitObjects`, `DxvkMetaResolveObjects`), `...Cs` (a compute shader), plus shortcuts that avoid ending the pass: `copyImageClear()` (the source has a pending clear, so clear the destination instead) and `copyImageInline()` (a 2D colour copy from a bound colour attachment through an input-attachment draw, `ec9111c0`). `generateMipmaps()` uses the single-pass compute shader only when `preferComputeMipGen` allows it (`DxvkMetaMipGenObjects::checkFormatSupport()`, RADV only at the pin), else `vkCmdBlitImage` when the format supports blits, else draws. Every mip generation ends the render pass.

### 6.4 Barriers

- Every access goes through `accessBuffer()`, `accessImage()` or `accessMemory()`, which add to a `DxvkBarrierBatch` for the target command buffer (`getBarrierBatch()`: `m_execBarriers`, `m_initBarriers`, `m_sdmaBarriers`, and the acquire batches) and record the written or read range in `m_barrierTracker`.
- `DxvkBarrierTracker` (`src/dxvk/dxvk_barrier.h`) is a 32-entry hash table of red-black trees of `DxvkAddressRange`s (resource cookie, start, end), one set for reads and one for writes. `checkResourceHazards()` asks it whether a binding overlaps a pending write (or a write overlaps a pending read). `flushBarriers()` emits the batch and clears the tracker.
- `DxvkBarrierBatch::addImageBarrier()` turns an image barrier without a layout or queue change into part of the single global memory barrier, **except on tilers**, where it keeps the image barrier (`m_keepImageBarriers = preferRenderPassOps`). The batch is emitted as one `vkCmdPipelineBarrier2`.
- `DxvkBarrierControl` flags from the front ends (`setBarrierControl()`) relax write-after-write and read-write hazards for UAVs, as D3D11 allows. `ForceWriteAfterWriteSync` is set after an unsynchronized pass ends, so no hazard crosses a pass boundary.

### 6.5 Side command buffers ("init" and "SDMA")

`prepareOutOfOrderTransfer()` decides where a transfer goes. `copyBuffer()` starts from `InitBuffer` if the source is device-local, else `SdmaBuffer`. A transfer may move out of order when the resource has not been used in the current command list (`isTracked(m_trackingId, ...)`), or is only read and never GPU-written, or can be discarded (a full write of a relocatable buffer, up to `MaxDiscardSize` 16 KiB, or `MaxDiscardSizeInRp` 256 KiB while a pass is open; no limit on SDMA). SDMA use of a buffer last used in an earlier submission makes the next submission wait on the tracking fence (`m_submitWaitId`). Otherwise the transfer goes to `ExecBuffer` and the pass ends.

`DxvkCommandList::submit()` (`src/dxvk/dxvk_cmdlist.cpp`) orders each submission as: sparse binds (serialised against both queues with timeline semaphores), `SdmaBarriers` and `SdmaBuffer` on the transfer queue **only if** `hasDedicatedTransferQueue()`, the WSI acquire wait, `InitBarriers`, `InitBuffer`, `ExecBuffer` (only if used), signal. Without a dedicated transfer queue the SDMA buffers are executed first on the graphics queue in the same submission: they stay in `m_commandSubmission` and are submitted with the graphics work. Turnip has no transfer-only family at the Mesa pin `d6cc2dc2e495`: it exposes one graphics+compute+transfer family (`tu_gfx_queue_family_properties`, or `tu_gfx_sparse_queue_family_properties` with sparse) and, with sparse, a sparse-only family (`src/freedreno/vulkan/tu_device.cc`). So on Turnip `enableQueues()` maps the transfer queue to the graphics family and SDMA work runs on the graphics queue.

`splitCommands()` ends and restarts command buffers inside one command list (new tracking id, `DxvkCommandList::next()`), giving several `vkQueueSubmit2` batches from one list.

### 6.6 Queries and events

`DxvkQuery` is a virtual query: one D3D query may span many render passes and command lists, so it owns a list of Vulkan queries (`DxvkGpuQuery`) that `DxvkGpuQueryManager` begins at every `beginRenderPass()` and ends at every `endRenderPass()`; `getData()` sums them. A non-precise occlusion query reports `Available` as soon as any partial result is non-zero. `signalGpuEvent()` ends the render pass and records `vkCmdSetEvent` with an all-commands barrier; the front end polls `vkGetEventStatus` (`DxvkGpuEvent`).

## 7. Command lists, submission and completion

**What a command list owns** (`DxvkCommandList`, `src/dxvk/dxvk_cmdlist.h`): a graphics and a transfer `DxvkCommandPool`; one `DxvkCommandSubmissionInfo` per batch with up to five `VkCommandBuffer`s (allocated on first use, except `ExecBuffer`); the secondary command buffer while a tiler pass is open (`m_execBuffer`); wait and signal semaphores; WSI semaphores; descriptor pools or heap ranges; tracked pipelines (`trackGraphicsPipeline()`); `DxvkObjectTracker` and `DxvkSignalTracker`; statistics.

**Lifetime tracking.** `track(object)` stores a `DxvkObjectRef` (keeps an `Rc` alive). `track(resource, access)` stores a `DxvkResourceRef` that also marks the resource as in use for reading or writing; it is skipped when the resource already carries this list's tracking id for that access (`trackId()`), which keeps atomics down. Samplers are tracked once per submission the same way. `DxvkObjectTracker` stores references in chained arrays of 1,024 (`ListCapacity`), so nothing is moved. What each reference keeps alive is in [03](03-memory-and-resources.md).

**The submission queue** (`DxvkSubmissionQueue`, `src/dxvk/dxvk_queue.cpp`):

- `submit()` blocks while submitted plus unfinished entries exceed `MaxNumQueuedCommandBuffers` (32). `present()` queues a present entry in the same stream, so presents are ordered with submissions.
- `dxvk-submit` (`submitCmdLists()`) takes entries in order, holds `m_mutexQueue` (also used by `lockDeviceQueue()` for external queue users), calls `DxvkCommandList::submit()` or `Presenter::presentImage()`, signals the submission timeline (`synchronizeSubmission()` waits on it), forwards to the finish queue, and runs the memory allocator's timed tasks (`performTimedTasks()`).
- `dxvk-queue` (`finishCmdLists()`) waits on the list's graphics and transfer timeline values with `vkWaitSemaphores` and a timeout, by default 5 s (`m_submissionTimeout = 5'000'000'000ull` ns). A timeout is treated as `VK_ERROR_DEVICE_LOST` and logged "Timeout occured, GPU likely hung." (`852d454f`); D3D11 and D3D9 set the timeout to infinite when `reproducibleCommandStream` is on. Then `notifyObjects()` releases the tracked objects and fires signals, waiters are woken, and the list is reset and recycled (`recycleCommandList()`).
- Its GPU-idle time (`m_gpuIdle`) feeds the HUD's GPU load ([08](08-presentation-and-frame-pacing.md)).

**Device loss.** After `VK_ERROR_DEVICE_LOST` (`m_lastError`) nothing more is submitted ("so that drivers get a chance to recover") and nothing more is forwarded to the finish thread. A present that fails with any other error is still forwarded so its frame is signalled; a failed command-list submission is not forwarded, and an error other than device loss calls `waitForIdle()`. With `DXVK_DEBUG=hang`, `DxvkCheckpointBuffer::printHangInfo()` logs `DXVK: Hang detected:` with the commands between the last top-of-pipe and bottom-of-pipe markers (NV checkpoints or AMD buffer markers) and device-fault info if `VK_KHR_device_fault` exists; otherwise "Cannot determine hang location." At the Mesa pin Turnip offers `VK_AMD_buffer_marker` unconditionally (`get_device_extensions()` in `src/freedreno/vulkan/tu_device.cc`, commented "For Graphics Flight Recorder") and neither `VK_NV_device_diagnostic_checkpoints` nor `VK_KHR_device_fault`. So on Turnip `DXVK_DEBUG=hang` uses the AMD marker path for the hang location, and there is no device-fault report.

**Fences.** `DxvkFence` (`src/dxvk/dxvk_fence.cpp`) wraps a timeline semaphore for D3D11 fences and shared sync; the first `enqueueWait()` on a fence starts a thread for it.

## 8. Threads, and what each may touch

| Thread | Name | Created by | Runs | May touch |
|---|---|---|---|---|
| Application | (game) | | D3D calls, `EmitCs`, `ConsiderFlush`, resource creation, `Map` waits | Front-end objects under the front-end lock; `DxvkDevice` factories; never `DxvkContext` |
| CS | `dxvk-cs` | `DxvkCsThread` | `DxvkContext` methods | The context and everything it records; thread-safe device objects |
| Submit | `dxvk-submit` | `DxvkSubmissionQueue` | `vkQueueSubmit2`, `vkQueuePresentKHR`, allocator timed tasks | Command lists after `endRecording()`; the presenter |
| Finish | `dxvk-queue` | same | Completion waits, release, recycling | Command lists after submission |
| Pipeline workers | `dxvk-shader-h`, `-n`, `-l` | `DxvkPipelineWorkers::startWorkers()` | Pipeline and shader compiles, lowest OS priority | Pipeline objects ([04](04-pipelines-and-shaders.md)) |
| Descriptor worker | `dxvk-descriptor` | `DxvkDescriptorCopyWorker`, only if descriptor heap or buffer is used | Descriptor writes into heap memory | Not started on Turnip (legacy model) |
| Frame | `dxvk-frame` | presenter | Present pacing ([08](08-presentation-and-frame-pacing.md)) | |
| Cache | `dxvk-cache` | `DxvkShaderCache` | Shader cache I/O | |
| Fence waiter | (unnamed) | `DxvkFence::enqueueWait()` | Fence callbacks | |

Worker count (`startWorkers()`): the core count clamped to 1–64, or `dxvk.numCompilerThreads`; at most 8 on 32-bit. Of these, `((cores − 1) × 5) / 7` (at least 1) may take normal-priority work and `((cores − 1) × 2) / 7` low-priority work; the rest take only high-priority work. On an 8-core phone that is 8 workers: 2 take everything, 3 more take high and normal, 3 take only high `[inferred]` from the formula; the log line is `DXVK: Using 8 compiler threads`.

Atomics are sequentially consistent almost everywhere since `3d0ac2e7` (June 2026: "Keep explicit ordering for locking primitives and lock-free structures") `[log]`; do not add relaxed orderings outside those.

## Invariants

- **I1.** Only the CS thread calls `DxvkContext`. Front ends reach it only through CS chunks (`DxvkCsThread::threadFunc()`). Broken: data races on `m_state` and command buffers, crashes that look random.
- **I2.** A CS lambda owns all it uses (captures by value; the few exceptions are listed in section 4). Broken: use-after-free when the application releases a resource before the chunk runs.
- **I3.** Any operation that cannot be folded into the open pass calls `endCurrentPass()` before recording (`copyBuffer()`, `generateMipmaps()`, `signalGpuEvent()`, `resolveImage()`). Broken: Vulkan validation errors for transfer commands inside rendering, or GPU hangs.
- **I4.** Dirty bits are set whenever Vulkan state may have been lost: at every new command buffer (`beginCurrentCommands()`) and every pass start (`beginRenderPass()`); secondary command buffers inherit no dynamic state. Broken: draws with stale state, most likely only on tilers `[inferred]`.
- **I5.** A transfer recorded into `InitBuffer` or `SdmaBuffer` touches only resources whose earlier use in the same command list cannot conflict with it (unused, read-only so far for a read, or a buffer the GPU never writes), or discarded ones (`prepareOutOfOrderTransfer()`). Broken: the copy runs before earlier draws that read the old content.
- **I6.** Completion is the only point where tracked references are dropped (`DxvkCommandList::notifyObjects()` from `finishCmdLists()`). Broken: GPU reads freed memory.
- **I7.** No submission after device loss (`submitCmdLists()` checks `m_lastError`).

## Pitfalls

- **P1.** Assigning `renderingInfo.flags = ...` instead of `|=` when adding the secondary-command-buffer bit dropped the local-read flag on tilers only `[log]` `94c9033e` (30 Nov 2026). Any change to `renderPassBindFramebuffer()` must be tested with `preferRenderPassOps` on.
- **P2.** The inverted condition for reverting unsynchronized passes (`hasPendingAccess` without `!`) compiled and ran `[log]` `b42d23cf`. Unsynchronized passes were disabled and re-enabled within one evening (`42f4963a`, `ef62cd9f`, `59eb3086`, all authored 24 Feb 2026): changes here need a game with UAV writes in post-processing to test.
- **P3.** Fusing a clear into the next pass when the cleared image is also read (feedback loop) skips the needed barrier `[log]` `843b2004`; `flushClears()` now checks `feedbackLoop()`.
- **P4.** `notify_one()` on a condition variable with several waiters (`m_condOnSync`) hangs the second waiter `[log]` `7e03c549`.
- **P5.** Starting worker threads before the object they use is complete: the queue threads now start last (`736e80bedeb4`, "Fixes #6092").
- **P6.** A GPU event or a D3D event query in the middle of a frame ends the render pass (`signalGpuEvent()`). On a tiler each split costs a store of the attachments written and a load of those used (section 6.3).
- **P7.** Assuming SDMA work runs on another queue: only with a dedicated transfer family (`hasDedicatedTransferQueue()`).
- **P8.** Reading `GpuFlushTracker` as desktop behaviour on Turnip: weak hints are ignored there, and `Flush()` can be skipped (section 5).

## How to change it

- **A new context operation:** add the method to `DxvkContext`, call `endCurrentPass(true)` or justify why not, declare accesses with `accessBuffer()`/`accessImage()` (or build a `DxvkResourceAccess` batch and use `prepareOutOfOrderTransfer()` plus `syncResources()` if it may go out of order), `m_cmd->track()` every resource used, and emit it from the front end with `EmitCs`. Exemplar: `cf824cc3` (clearing buffer attachments, across `[dxvk,d3d11,d3d9]`).
- **A render-pass optimisation for tilers:** gate it on `m_device->perfHints().preferRenderPassOps`, keep the desktop path unchanged, and keep `finalizeLoadStoreOps()` as the single place that sets final ops. Exemplars: `d92226b6`, `2b6fa149` (fuse partial clears), `9fff8aee` (minimal render area without rasterization).
- **A per-driver workaround:** a hint in `DxvkDevice::getPerfHints()` or a feature clear in `DxvkDeviceCapabilities::disableUnusedFeatures()`, with a comment naming the driver and the reason, and a `Tristate` option if users may need to flip it. Exemplar: `1aecb5d9` (add KosmicKrisp to the tiler list).

## How to check

```bash
# Threads and binding model in the log:
DXVK_LOG_LEVEL=info  ... | grep -E 'Binding model|compiler threads|Found device|Skipping'
# Force or disable the tiler paths to compare:
DXVK_CONFIG="dxvk.tilerMode = True"   # or False
# Render pass structure in a capture (debug labels per pass):
DXVK_DEBUG=capture   # then capture with RenderDoc or MESA_VK_TRACE
# Hang location (needs NV checkpoints or AMD buffer markers; device-fault info otherwise):
DXVK_DEBUG=hang
```

HUD items that show this file's mechanisms ([10](10-config-debugging-testing.md)): `submissions` (command lists per frame, plus GPU synchronisation from `GpuSyncTicks`, in `HudSubmissionStatsItem`), `cs` (`HudCsThreadItem`: chunks and CS synchronisation from `CsSyncTicks`), `drawcalls`, `pipelines`, `gpuload`. Set them with `DXVK_HUD=submissions,cs,drawcalls`.

## In flux at the pin

- Queue thread start order: `736e80bedeb4` (2 Dec 2026), the pin itself.
- Secondary-command-buffer and render-area work for tilers: `d92226b6` (Aug), `9fff8aee`, `57b2a7c1`, `815ca35f` (25–26 Nov), `94c9033e` (30 Nov).
- Submission synchronisation was reworked in `1cad6cd1` (Oct 2026), CS chunk throttling added in `508ad04f` (31 Oct), the latency trackers removed in `a248e216` (2 Nov).
- Hang debugging is new (July 2026: `c8117237`, `2994d58a`, `40198cdd`).

## Terms

- **CS thread**: the worker that runs front-end commands against `DxvkContext`.
- **Chunk**: a 16 KiB block of recorded CS commands.
- **Tiler mode**: `preferRenderPassOps` and `preferCachedMemory`, on for tile-based GPU drivers.
- **Deferred clear**: a clear or discard kept in `m_deferredClears` until it can become a load or store op.
- **Unsynchronized render pass**: a pass in which every draw's accesses are tracked, so no barrier is needed at its start.
- **Out-of-order transfer**: a copy recorded into `InitBuffer` or `SdmaBuffer`, run before the main command buffer.
- **Tracking id**: a per-command-list number stamped on resources to skip duplicate tracking and to test "used in this list".

## Not covered

- The front-end side of CS recording in depth (D3D11 deferred contexts, D3D9 batching): [06](06-d3d11-and-dxgi.md), [07](07-d3d9-and-d3d8.md).
- Descriptor binding in `updateDescriptorSetsBindings()`: the resource side is in [03](03-memory-and-resources.md), the layout side in [04](04-pipelines-and-shaders.md).
- `relocateResources()` (defragmentation from the context side): [03](03-memory-and-resources.md).
- Transform feedback, sparse page copies, CUDA interop and frame capture code in `dxvk_context.cpp` were not read.
- `DxvkContext` was read by function; about 60 of its 247 methods were read in full.
- Turnip's queue families and marker extensions were read in the Mesa source, not checked with `vulkaninfo` on the device.

<!-- anchors-ignore: dxvk_meta_ GpDirty CpDirty GpDynamic | name prefixes of a family of identifiers -->
<!-- anchors-ignore: dxvk-cs dxvk-submit dxvk-queue dxvk-shader-h dxvk-descriptor dxvk-frame dxvk-cache -n -l | thread names built with str::format or string literals -->
<!-- anchors-ignore: d6cc2dc2e495 src/freedreno/vulkan/tu_device.cc tu_gfx_queue_family_properties tu_gfx_sparse_queue_family_properties get_device_extensions | Mesa names and the Mesa pin, read in the Mesa tree at d6cc2dc2e495 -->

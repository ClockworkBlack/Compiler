# DXVK 04: from a D3D call to a GPU submission (CS thread, context, command buffers, flushing)

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `src/dxvk/dxvk_cs.*`, `dxvk_context.*`, `dxvk_cmdlist.*`, `dxvk_queue.*`, `dxvk_barrier.*`, `dxvk_image.cpp`, `src/util/util_flush.*`, `src/d3d11/d3d11_context*.cpp`, `src/d3d9/d3d9_device.cpp` and the wiki's Developer-guidelines page. **[doc]** unless labelled.

## The short version

- **Two-stage pipeline on the CPU.** The game's thread turns each D3D call into a tiny closure in a 16 KiB **CS chunk**; a single **`dxvk-cs`** thread replays the chunks into a `DxvkContext`, which records real Vulkan commands. The game thread almost never touches Vulkan **[doc]**.
- **Five command buffers per submission:** `SdmaBarriers` + `SdmaBuffer` run on the transfer queue, then `InitBarriers` + `InitBuffer` + `ExecBuffer` on the graphics queue. Uploads and clears that do not conflict with the current frame are **hoisted** out of the main stream into the init or transfer buffers, so they never break a render pass **[doc]**.
- **Render passes use dynamic rendering, recorded lazily.** Clears, discards and MSAA resolves issued around a render pass are folded into its load/store ops; on tiling GPUs each pass is recorded into a **secondary command buffer** so its ops and render area can still be changed after the draws **[doc]**.
- **Barriers are computed, not guessed:** every buffer byte range and image region accessed since the last barrier sits in a hash-plus-red-black-tree tracker; 2D image regions are linearised with **Morton codes**, which is why power-of-two aligned updates synchronise less (wiki) **[doc]**.
- **When to submit is a heuristic** (`GpuFlushTracker`): explicit `Flush`/`Present` always; otherwise counted in chunks (3, 6, up to 20) and pending submissions, with a GPU-cost estimate as a backstop. Tiler mode ignores weak hints and even ignores explicit `Flush` while an MSAA pass is unresolved **[doc]**.
- **Submission and completion run on two more threads**, `dxvk-submit` and `dxvk-queue`. A submission not finished within **5 seconds** is declared a GPU hang (`DEVICE_LOST`) **[doc]**.

## 1. The front end records closures, not Vulkan calls

D3D11 and D3D9 implement every state change and draw as `EmitCs([captured args] (DxvkContext* ctx) { ctx->...; })`. The lambda and its captured data are placement-constructed into a `DxvkCsChunk` **[doc]**:

- A chunk is a fixed **16,384-byte** array (`DxvkCsChunkSize`) holding a linked list of `DxvkCsCmd` objects. Commands carrying variable data (`DxvkCsDataCmd`) can grow an attached data block in the same chunk.
- Chunks come from a `DxvkCsChunkPool` and are reference counted (`DxvkCsChunkRef`); executed chunks are reset and recycled, which keeps the hot path free of heap allocations.
- A chunk marked `SingleUse` is freed after one execution; chunks belonging to a deferred-context command list are kept so the list can be executed many times (the old `d3d11.dcSingleUseMode` shortcut was removed in 2.6).

The developer guidelines turn this into advice: record at least **50–100 draws per D3D11 command list**, keep only a few dozen command lists per frame, and `ExecuteCommandList` is cheap because DXVK just forwards chunks to the worker **[doc]**.

**Lazy binding.** The D3D11 context tracks bindings itself and only emits a CS command for state that the next draw actually uses (`DebugLazyBinding` in `d3d11_context.h` is the compile-time switch). Games that rebind everything every draw (God of War is the release-notes example) therefore cost less than the call count suggests **[doc]**.

## 2. The CS thread

`DxvkCsThread` owns one `DxvkContext` and two queues **[doc]**:

| Queue | Used for |
|---|---|
| `Ordered` | The normal command stream from the immediate context |
| `HighPriority` | Chunks injected from other threads that must run soon but may jump ahead (for example resource initialisation done outside the render thread) |

The thread swaps whole queues under a lock, drains high-priority work first, refills it whenever new high-priority work arrives, and publishes a **sequence number** after each chunk. `synchronize(seq)` lets the front end wait until a given chunk has executed; time spent there shows up as `CsSyncCount`/`CsSyncTicks` and in the HUD's `cs` item, and idle time as `CsIdleTicks` **[doc]**.

When the game thread has to wait for the CS thread (a map of a resource still referenced by queued commands, a query read, a `Flush` with event) that is a **CS sync**. When it has to wait for the GPU it is a **GPU sync** (`GpuSyncCount`/`GpuSyncTicks`, also in the HUD). Both are the usual cause of CPU-side stalls in DXVK **[doc]**.

## 3. `DxvkContext`: the state machine that records Vulkan

`DxvkContext` (about 11,000 lines in `dxvk_context.cpp`) is the only place that records rendering commands. Its public API (bind*, draw*, dispatch*, copy*, clear*, resolve*, upload*, invalidate*, queries, events, fences, debug labels) mirrors what a D3D11-class API needs, not Vulkan **[doc]**.

### 3.1 State tracking and commit

State lives in `m_state` and dirty bits in `m_flags` (`DxvkContextFlag`, for example `GpDirtyPipelineState`, `GpDirtyVertexBuffers`, `GpDirtySpecDataBlock`). Nothing is applied when bound; at the next draw `commitGraphicsState()` walks the dirty bits in this order: the pipeline object for the bound shaders → render targets → transform-feedback pause → sample locations → hazard checks and barriers → begin the render pass if none is open → index and vertex buffers → spec constants → the pipeline state vector (lookup or compile, chapter 07) → shader resources (descriptors, chapter 08; implicit resolves are flushed here) → transform-feedback state → dynamic state → push data. Compute has `commitComputeState()` **[doc]**.

### 3.2 Render passes without render-pass objects

DXVK has used `VK_KHR_dynamic_rendering` (core 1.3) exclusively since 2.0, so a "render pass" is just a `vkCmdBeginRendering`/`vkCmdEndRendering` bracket that the context opens lazily on the first draw after a render-target change **[doc]**:

- **Deferred clears.** A `ClearRenderTargetView`/`ClearDepthStencilView` on a bound target is not recorded as a clear command; it is remembered and becomes the attachment's `LOAD_OP_CLEAR` when the pass starts, or an in-pass clear (`vkCmdClearAttachments`, "late clear") if the pass is already open. Clears of unbound targets are batched (`batchClear`, `flushClears`) **[doc]**.
- **Deferred discards and resolves.** `DiscardView` becomes `STORE_OP_DONT_CARE` (or `NONE`); `ResolveSubresource` right after rendering becomes a resolve attachment of the same pass (`resolveImageRp`) instead of a separate copy. This is why the guidelines say to resolve immediately after the pass and to discard targets you no longer need **[doc]**.
- **Render area.** The context tracks the union of viewports/scissors actually drawn (`renderAreaLo/Hi`) and shrinks the render area to it; 3.1 made this more aggressive on tilers **[doc]**.
- **Tilers: secondary command buffers.** With `preferRenderPassOps` (tiler mode) every pass is recorded into a secondary command buffer (`GpRenderPassSecondaryCmd`), and the primary `vkCmdBeginRendering` is only issued when the pass ends, with the final load/store ops, resolve attachments and trimmed render area. The comment says some hardware misbehaves unless the render area is trimmed. 3.0.1 turned secondaries **off on desktop GPUs**: they had caused rendering faults and GPU hangs that were hard to debug, and they mainly help tilers **[doc]**.
- **Unsynchronized render passes.** If nothing written inside a pass is read afterwards before the next barrier, consecutive passes can start without a full barrier (`renderPassStartUnsynchronized`); with `VK_KHR_unified_image_layouts` 3.0 lets independent passes and compute overlap on the GPU **[doc]**.
- **Feedback loops** (a shader reading the bound render target, common in D3D9) use `VK_EXT_attachment_feedback_loop_layout`, or `VK_KHR_dynamic_rendering_local_read` with concurrent access on newer drivers, and otherwise "shadow attachments" (`acquireShadowAttachment`) **[doc]**.

### 3.3 Barriers and hazard tracking

D3D11 has no barriers, so DXVK must find every read-after-write, write-after-read and write-after-write hazard itself **[doc]**:

- **`DxvkBarrierTracker`** keeps "read" and "written" address ranges since the last barrier in a two-part hash table backed by red-black trees, so overlapping and colliding ranges are handled exactly.
- **Buffers** are tracked by **byte range**. Binding only the exact sub-range a dispatch writes lets DXVK prove that two dispatches do not overlap (wiki advice).
- **Images** are tracked per subresource, and within a 2D subresource by **Morton-code** address (`DxvkImage::getSubresourceAddressAt` interleaves x and y bits). Aligned power-of-two blocks therefore map to contiguous ranges; arbitrary small rectangles can falsely overlap. The wiki's example: three 64×64 blocks at (64,128), (64,192), (192,320) run in parallel, but blocks at (8,1) and (80,5) get a barrier although they do not overlap in memory. 3D block-compressed images are linearised per layer; other 3D images interleave x, y and z.
- **`DxvkBarrierBatch`** accumulates `VkMemoryBarrier2`/`VkImageMemoryBarrier2` and records them in one `vkCmdPipelineBarrier2`; an image barrier without layout change or queue transfer is downgraded to a memory barrier.
- **UAV overlap.** If two draws/dispatches use the same UAVs, D3D11 semantics demand a barrier. DXVK skips it when it can prove the accesses are the same unused-result atomic (`InterlockedAdd/And/Max/Min/Or/Xor`) or the same constant written (zero only, for typed UAVs). Games can opt out of write-after-write barriers explicitly through NVAPI/AGS "UAV overlap" or DXVK's own `ID3D11VkExtContext::SetBarrierControl(D3D11_VK_BARRIER_CONTROL_IGNORE_WRITE_AFTER_WRITE)`; clears and copies are always synchronised. The `d3d11.relaxedBarriers` and `relaxedGraphicsBarriers` options do this blindly and are used by a handful of app profiles **[doc]**.

### 3.4 Hoisting: the init and transfer command buffers

Each `DxvkCommandList` owns five command buffers (`DxvkCmdBuffer`) **[doc]**:

| Buffer | Queue | Holds |
|---|---|---|
| `SdmaBarriers` | transfer | Acquire barriers for the transfer work |
| `SdmaBuffer` | transfer | Uploads on the DMA/transfer engine (`uploadBuffer`, `uploadImage`, initial resource data) |
| `InitBarriers` | graphics | Barriers for the init work, including queue-ownership acquires from the transfer queue |
| `InitBuffer` | graphics | Clears, copies and layout transitions **hoisted** ahead of the frame's commands |
| `ExecBuffer` | graphics | The normal ordered command stream |

`prepareOutOfOrderTransfer()` decides per access whether an operation may be hoisted: a resource whose tracking ID shows it was not used in the current command list, or that the GPU only reads, can go to `InitBuffer` or `SdmaBuffer`; anything else falls back to `ExecBuffer`. This is why the guidelines recommend initial data through `D3D11_SUBRESOURCE_DATA`: it can be uploaded on the transfer queue, avoids a redundant clear, and never interrupts rendering **[doc]**.

### 3.5 Other context duties

- **Resource renaming** (`invalidateBuffer`, `invalidateImage`): `MAP_WRITE_DISCARD` swaps in fresh backing memory instead of waiting for the GPU (chapter 05).
- **Relocation** (`relocateResources`): moves resources picked by the defragmenter or evictor, with the copy recorded on the GPU timeline (chapter 05).
- **Implicit resolves**: when a game samples an MSAA image as if it were single-sampled (undefined in Vulkan, striped on NVIDIA), the context resolves sample 0 into a hidden image and binds that (`dxvk.enableImplicitResolves`, since 2.6).
- **Queries, events, fences, timestamps, debug labels**, and a frame counter used by `DXVK_CAPTURE_FRAMES` (chapter 17).

## 4. Submitting a command list

`DxvkCommandList::submit()` builds up to four queue submissions, all synchronised with two **timeline semaphores** (one per queue) **[doc]**:

1. **Sparse binding** (only if needed): waits for previous graphics and transfer work, binds pages on the sparse queue, signals the graphics timeline. Sparse binds serialise execution, which is one reason tiled resources are expensive.
2. **Transfer queue:** `SdmaBarriers` + `SdmaBuffer` if non-empty, signalling the transfer timeline.
3. **Graphics queue:** waits for the transfer timeline and the swapchain-acquire semaphore if the frame renders to the back buffer; executes `InitBarriers`, `InitBuffer`, `ExecBuffer`; signals the per-list semaphores (D3D11 fences), the WSI present semaphore and the graphics timeline.
4. An extra signal-only submit when WSI semaphores were involved, so that binary semaphores are known to be free afterwards.

Command buffers are recycled through `DxvkDevice::recycleCommandList`. Descriptor writes produced by the `dxvk-descriptor` worker (heap and descriptor-buffer models) are waited for before submission (`setDescriptorSyncHandle`) **[doc]**.

## 5. When DXVK decides to submit

D3D11 never tells a driver when to submit, so DXVK guesses. `GpuFlushTracker::considerFlush()` (`util_flush.cpp`) is shared by D3D11 and D3D9 **[doc]**:

| Request type | Raised by | Rule |
|---|---|---|
| `ExplicitFlush` | `Flush`, `Present`, `Flush1` with event | Always submit |
| `ImplicitSynchronization` | An API call that may need the GPU (map of a busy resource, `GetData`) | Submit if fewer than 2 submissions are pending (GPU about to idle); otherwise if chunks since last flush ≥ min(20, pending × 3) |
| `ImplicitStrongHint` | Commands the app will likely read back soon (queries, copies to staging) | Submit once ≥ 3 chunks are recorded |
| `ImplicitWeakHint` | Ordinary work, render-pass boundaries | Need ≥ 6 chunks, then the same rule as synchronization |

Additional rules **[doc]**:

- A **missed** stronger request is remembered and applied at the next opportunity.
- Requests above the context's **maximum flush type** are ignored unless the **GPU cost estimate** of the recorded work reaches **1,500** units (dispatch 4, render pass 10, transfer 2): protection against single submissions so long they trip GPU timeouts.
- **Maximum flush type:** desktop `ImplicitWeakHint`; **tiler mode `ImplicitStrongHint`** (weak hints ignored, so submissions do not split render passes); `reproducibleCommandStream` → explicit flushes only (for benchmarking).
- **Tilers and render-pass boundaries:** D3D11 calls `NotifyRenderPassBoundary()`; on tilers a rejected request is executed there rather than mid-pass. **Explicit `Flush()` calls are ignored while a multisampled pass is unresolved**, a deliberately "very dirty heuristic" against Unity's flush pattern on tilers; `d3d11.ignoreExplicitFlush` forces ignoring always (unlisted option). D3D11-on-12 devices and flushes with an event are never ignored.
- **Staging throttling (D3D11, since 2.5):** if at least `MaxMemoryPerSubmission` of staging/discard memory was allocated since the last flush (**48 MiB**, 12 MiB on 32-bit), submit; if the staging/discard memory of earlier submissions that the GPU has not finished is more than `MaxMemoryInFlight`, also submit and stall the app until it is back down to that limit (the memory of the current batch is left out, so the wait is not for an idle GPU). *Corrected 5 Dec 2026 (chain D14.41; `src/d3d11/d3d11_initializer.h` and `d3d11_context_imm.cpp` `ThrottleAllocation()` at tags v2.5 to v3.2, read 5 Dec 2026):* `MaxMemoryInFlight` is **3×** (144 MiB) in 2.5 to 3.1.1 and **4×** (192 MiB) only from 3.2, raised by `97a20610` ("Bump limits for staging memory in flight", 30 Sep 2026); this page said 4× for every version. This bounds memory in 32-bit games (it fixed *Total War: Rome II*) at some CPU cost. D3D9 has analogous constants (`MaxTransferMemory` 32 MiB per batch, staging buffer 4 MiB) **[doc]**.

The guidelines add the app-side view: calling `Flush` after writing staging resources or issuing queries can make read-back latency more consistent, but more than 2–3 per frame is counterproductive **[doc]**.

## 6. The submission and completion threads

`DxvkSubmissionQueue` runs two threads **[doc]**:

- **`dxvk-submit`** takes command lists and presents from a queue and calls `vkQueueSubmit2`/`vkQueuePresentKHR` under the queue lock (`lockDeviceQueue` exists so interop users such as vkd3d-proton or OpenXR can share the `VkQueue`). After each submission it runs the memory allocator's **timed tasks** (budget refresh, freeing empty chunks, defragmentation and eviction, every 500 ms at most).
- **`dxvk-queue`** waits on the timeline semaphores for each submission, then releases resources, signals frame objects and recycles the command list. It accumulates **GPU idle time**, which the `gpuload` HUD item turns into a load estimate ("may be inaccurate").

**Hang detection:** the wait uses `m_submissionTimeout`, default **5,000,000,000 ns (5 s)**. On timeout DXVK logs "Timeout occured, GPU likely hung." and treats it as `VK_ERROR_DEVICE_LOST`; with `DXVK_DEBUG=hang` it then prints the checkpoint information of chapter 17. D3D9 with `reproducibleCommandStream` disables the timeout **[doc]**.

Submission errors are sticky: `getLastError()` lets the frontends report device removal (`DXGI_ERROR_DEVICE_REMOVED`, `D3DERR_DEVICELOST`) **[doc]**.

## 7. Every thread DXVK starts

| Thread name | Started by | Job |
|---|---|---|
| `dxvk-cs` | each D3D device (immediate context) | Replays CS chunks into `DxvkContext` |
| `dxvk-submit` | `DxvkDevice` | Queue submissions and presents; allocator timed tasks |
| `dxvk-queue` | `DxvkDevice` | Waits for GPU completion, recycles |
| `dxvk-descriptor` | each context | Writes descriptor memory (heap/buffer models) off the CS thread |
| `dxvk-frame` | each `Presenter` (swapchain) | Waits for presentation (present_wait/timing), paces frames, signals frame latency objects |
| `dxvk-shader-h` / `-n` / `-l` | pipeline manager | Shader/pipeline compile workers by priority (chapter 07) |
| `dxvk-cache` | shader cache | Appends compiled IR to the on-disk cache (chapter 06) |
| `dxvk-adapter-N` | DXGI adapter, once a game registers a budget-change event | Polls the heap budget every 1.5 s and signals events registered with `RegisterVideoMemoryBudgetChangeNotificationEvent` |

The CS thread plus the game's render thread are the two CPU-heavy threads in a CPU-bound DXVK game; on the Fold 7's GTA V profile the repository measured `dxvk-cs` at 39% of a core (see [fps notes](../fps/notes/gtav-translation-stack.md)) **[other]**. *Corrected 3 Dec 2026 ([FPS notes](../fps/notes/gtav-translation-stack.md), claims translation-stack-06 and translation-stack-07):* that profile is another project's, measured on an AYN Thor (Snapdragon 8 Gen 2, Adreno 740), not on the Fold 7 and not by this repository.

## 8. Synchronisation primitives used across the stack

- **Timeline semaphores** for queue completion (one per queue), and `DxvkFence` objects (timeline semaphores) that implement `ID3D11Fence` and shared fences **[doc]**.
- **`sync::Signal`** objects (a counter plus condition) for frame-latency waits: the presenter signals frame *n* when it has been presented; DXGI's waitable swap chain object and the implicit throttle wait on it (chapter 09) **[doc]**.
- **GPU events** (`DxvkEvent`) for `D3D11_QUERY_EVENT`, and pooled **GPU queries** (128 per pool) for occlusion, timestamps, pipeline statistics and stream-output statistics **[doc]**.

## 9. What this means in practice

- A CPU-bound DXVK game is bounded by the slower of (game thread + D3D front end) and (`dxvk-cs`). Deferred contexts help only when the game's own thread is the bottleneck **[doc]** (guidelines).
- Anything that makes the front end wait for `dxvk-cs` or for the GPU (reading back resources without `CPU_ACCESS_READ`, mapping busy staging resources, spinning on queries) shows up as CS/GPU syncs in the HUD; DXVK tries to hide them (discard renaming, local copies of busy staging resources) but cannot always **[doc]**.
- On tilers the submission policy deliberately trades a little latency for not splitting render passes, because every split costs a full tile load/store **[inferred]** from the tiler comments.

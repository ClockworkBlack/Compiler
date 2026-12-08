# DXVK memory and resources: the allocator, buffers, images, lifetime, formats, descriptors

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** a game runs out of memory or the log shows `DxvkMemoryAllocator: Memory allocation failed`; the HUD's `memory` or `allocations` graph grows without end; a buffer discard (`Map` with `D3D11_MAP_WRITE_DISCARD`, D3D9 `D3DLOCK_DISCARD`) is slow or shows stale data; a resource is used after it is freed; you are about to change `src/dxvk/dxvk_memory.*`, `dxvk_allocator.*`, `dxvk_buffer.*`, `dxvk_image.*`, `dxvk_sparse.*`, `dxvk_sampler.*`, `dxvk_descriptor_pool.*` or `dxvk_format.*`.
> **Read first:** [01](01-tree-build-contributing.md) (tree, `Rc`), [02](02-device-context-and-cs-thread.md) (the CS thread, `DxvkContext`, command lists and completion). Pipeline layouts and shaders are [04](04-pipelines-and-shaders.md); how D3D11 and D3D9 map their resources onto these objects is [06](06-d3d11-and-dxgi.md) and [07](07-d3d9-and-d3d8.md); the HUD and options in general are [10](10-config-debugging-testing.md).
> **Covers:** `src/dxvk/dxvk_allocator.*`, `dxvk_memory.*`, `dxvk_sparse.h` (the resource base class and residency; the sparse page table only in outline), `dxvk_buffer.*`, `dxvk_image.*`, `dxvk_access.h`, `dxvk_staging.*`, `dxvk_unbound.*`, `dxvk_sampler.*`, `dxvk_recycler.h`, `dxvk_format.*`, `dxvk_descriptor_pool.*`, the legacy binding path in `dxvk_context.cpp` (`updateDescriptorSetsBindings()`), `dxvk_options.cpp` (memory options), `src/dxvk/hud/dxvk_hud_item.cpp` (memory and descriptor items), and the D3D11 immediate context where it drives staging (`src/d3d11/d3d11_context_imm.cpp`). History 2026 to the pin. Turnip facts come from the Mesa pin `d6cc2dc2e495`.

## 1. The model in one screen

```text
DxvkBuffer / DxvkImage  (identity: what the app holds, views, cookie, usage info)
   └─ m_storage: Rc<DxvkResourceAllocation>   (storage: memory + offset, VkBuffer/VkImage, cached views)
         └─ carved from a DxvkMemoryChunk  (one VkDeviceMemory, persistently mapped if host-visible,
               │                            one global VkBuffer over the whole chunk)
               └─ DxvkMemoryPool (devicePool or mappedPool) of a DxvkMemoryType, in a DxvkMemoryHeap
                     page allocator (64 KiB pages, chunks up to 256 MiB) + pool allocator (256 B..32 KiB)

discard / rename:   front end gets a new allocation (cache) ─► CS: invalidateBuffer()
                    old storage tracked by the command list ─► freed (or cached) when the list completes
every 500 ms (dxvk-submit thread): budgets, free empty chunks, defrag pick ─► context relocates at endRecording()
```

- **Identity and storage are separate objects.** `DxvkBuffer` and `DxvkImage` are what front ends and the context refer to. Their memory is a `DxvkResourceAllocation` that can be swapped at any time on the CS thread (`assignStorage()`), which is how discards, usage upgrades and defragmentation work without the application noticing.
- **Everything is suballocated.** One `VkDeviceMemory` (a chunk) holds many resources. Dedicated allocations are the exception: very large resources, shared resources, resources the driver insists on.
- **The GPU's use is counted on the resource, not looked up.** `DxvkPagedResource` keeps one 64-bit counter split into reference, read, write and move fields. The command list holds a reference of the right kind until it completes; a CPU wait asks "is this in use for writing?" by comparing the counter.
- **On the Fold 7 (Turnip, one memory heap, UMA)** there is no budget enforcement and no eviction, every memory type is device-local, mapped allocations go to cached memory when the kernel offers a cached coherent type (section 3.2), images use one layout (`VK_IMAGE_LAYOUT_GENERAL`), and descriptors use the legacy pool path. Each of these is explained below.

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/dxvk/dxvk_allocator.h`, `dxvk_allocator.cpp` | The two suballocators: pages inside chunks, and small blocks inside pages | `DxvkPageAllocator::alloc()`, `DxvkPoolAllocator::alloc()` |
| `src/dxvk/dxvk_memory.h` | Heaps, types, pools, chunks, `DxvkResourceAllocation`, the allocation caches, `DxvkRelocationList`, the allocator class | `DxvkResourceAllocation`, `DxvkMemoryAllocator` |
| `src/dxvk/dxvk_memory.cpp` | Type selection, chunk sizing, resource creation, freeing, budgets, defrag and eviction, statistics | `createBufferResource()`, `createImageResource()`, `performTimedTasksLocked()` |
| `src/dxvk/dxvk_sparse.h` | `DxvkPagedResource` (use counter, tracking id, residency), `DxvkResourceRef`, sparse page tables | `DxvkPagedResource` |
| `src/dxvk/dxvk_access.h` | `DxvkAccess`, the per-command-list `DxvkObjectTracker` | `DxvkObjectTracker::track()` |
| `src/dxvk/dxvk_buffer.h`, `dxvk_buffer.cpp` | Buffers, buffer views, `DxvkBufferSlice` | `DxvkBuffer::assignStorage()` |
| `src/dxvk/dxvk_image.h`, `dxvk_image.cpp` | Images, image views, layouts, keyed mutex | `DxvkImage::DxvkImage()`, `assignStorageWithUsage()` |
| `src/dxvk/dxvk_context.cpp` | Renaming, usage upgrades, relocation, descriptor writes | `invalidateBuffer()`, `ensureImageCompatibility()`, `relocateQueuedResources()`, `updateDescriptorSetsBindings()` |
| `src/dxvk/dxvk_staging.cpp` | Linear upload buffer for a front end | `DxvkStagingBuffer::alloc()` |
| `src/dxvk/dxvk_unbound.cpp` | The zeroed dummy buffer | `DxvkUnboundResources::createBuffer()` |
| `src/dxvk/dxvk_sampler.cpp` | Sampler deduplication, the global sampler set | `DxvkSamplerPool::createSampler()` |
| `src/dxvk/dxvk_descriptor_pool.cpp` | Legacy descriptor pools, recycled per command list | `DxvkDescriptorPool::getNextPool()` |
| `src/dxvk/dxvk_format.cpp` | The static format table | `lookupFormatInfoSlow()` |
| `src/dxvk/dxvk_recycler.h` | Generic free list (used for command lists only) | `DxvkRecycler` |

## 3. The allocator

### 3.1 Heaps, types and pools

`DxvkMemoryAllocator` mirrors the Vulkan memory properties. Each `DxvkMemoryHeap` records its budget and `enforceBudget`; each `DxvkMemoryType` owns two pools, `devicePool` and `mappedPool`, and an optional `sharedCache`. Which pool serves an allocation depends on whether the request asked for `VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT`, not on the type's flags: a device-local request on a host-visible type (Turnip's main types are; its optional lazily allocated type, and a device-local-only type a driver option adds for some apps, are not: Mesa `tu_device.cc`) lands in `devicePool`, which is not mapped.

`enforceBudget` is set in the allocator's constructor only when the device is not UMA and is a discrete GPU (`DxvkMemoryAllocator::DxvkMemoryAllocator()`). UMA means "every heap is device-local" (`DxvkAdapter::isUnifiedMemoryArchitecture()`). Turnip exposes one heap flagged `VK_MEMORY_HEAP_DEVICE_LOCAL_BIT` (set in Mesa `tu_knl_kgsl.cc` on Android, reported by `tu_GetPhysicalDeviceMemoryProperties2()`), and every one of its memory types also carries `VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT`; it also reports an integrated GPU. So on the Fold 7 the budget is never enforced at allocation time and `evictResources()` returns at once ("Doing this on integrated graphics would be harmful").

### 3.2 Choosing a memory type

`determineMemoryTypesWithPropertyFlags()` fills `m_memTypesByPropertyFlags`, one type mask per combination of property flags:

1. For each combination, collect the types that have all those flags. If any of them is system memory (not device-local), use only those, so that an explicit system-memory request never gets host-visible VRAM.
2. If no type is host-visible, coherent and cached, the cached entry falls back to the coherent one ("API front-ends are relying on it").
3. `dxvk.zeroMappedMemory` reroutes host-visible VRAM requests to plain coherent memory (`d4359489`), because zeroing on free needs CPU bandwidth.
4. On tilers (`perfHints().preferCachedMemory`) both the coherent and the host-visible-VRAM entries are rerouted to the cached entry: "uncached stores are expected to be very slow" on ARM (`e3d3f69f`, Apr 2026).

`getMemoryTypeMask()` reads this table; since `a7841308` (Jul 2026) a flag combination outside the table is answered by scanning the types instead of a modulo that returned a wrong mask.

Why it matters on the phone: Turnip on Android adds its cached coherent type only when the kgsl kernel reports I/O-coherent write-back memory (`kgsl_is_memory_type_supported()` in Mesa `tu_knl_kgsl.cc`; its cached non-coherent type is withheld only on 32-bit ARM, so a 64-bit build offers it, but DXVK's cached entry wants a coherent type and does not use it: chain D12.366). If it is there, every `Map` the game does reads and writes cached memory: fast for the CPU, correct because the type is also coherent, and DXVK on Turnip then never writes to write-combined memory, so patches that assume HVV (host-visible VRAM) exists take the cached path. If it is not, rule 2 points the cached entry back at the uncached coherent type [lead: the memory types `vulkaninfo` lists on the phone would settle which case the Fold 7 is].

### 3.3 Chunks and suballocation

```src=src/dxvk/dxvk_memory.cpp
    VkDeviceSize size = DxvkMemoryPool::MaxChunkSize;

    // Prefer smaller chunks for host-visible allocations in order to
    // reduce the amount of address space required. We compensate for
    // the smaller size by allowing more unused memory on these heaps.
    if (mappable)
      size /= env::is32BitHostPlatform() ? 16u : 4u;

    // Ensure that we can at least do 7  allocations to fill
    // the heap. Might be useful on systems with small BAR.
    while (MinAllocationsPerHeap * size > type.heap->properties.size)
      size /= 2u;

    // Always use at least the minimum chunk size
    return std::max(size, DxvkMemoryPool::MinChunkSize);
```

- **Sizes.** `DxvkPageAllocator` has 64 KiB pages (`PageBits` 16) and chunks of up to 2^12 pages, so `MaxChunkSize` is 256 MiB; `MinChunkSize` is a sixty-fourth of that, 4 MiB. Turnip sizes its single heap at 75 % of physical RAM by default (`tu_get_system_heap_size()`), so about 11 GiB from the phone's MemTotal of 15,103 MiB [F7]; with that, `determineMaxChunkSize()` gives 256 MiB device chunks and 64 MiB mapped chunks on a 64-bit build [inferred: arithmetic on the function above]. Each pool starts at `MinChunkSize` and doubles `nextChunkSize`, up to its maximum, when it allocates a chunk while its type already holds at least twice that size (`allocateChunkInPool()`).
- **Two suballocators.** `DxvkMemoryPool::alloc()` sends requests of up to `DxvkPoolAllocator::MaxSize` (32 KiB, half a page) to the pool allocator, which carves 256 B to 32 KiB blocks from pages using bit masks; larger requests go to the page allocator, a best-fit allocator over an ordered free list.
- **Global buffers.** A chunk whose type supports buffer usage gets one `VkBuffer` over all of its memory (`DxvkDeviceMemory::buffer`). Buffers are then suballocated from it with no Vulkan object of their own: the allocation stores the global buffer, an offset and a GPU address. `GlobalBufferAlignment` is 256.
- **Dedicated allocations.** `allocateMemory()` always tries existing chunks first, then `reviveChunks()` (chunks marked dead by defrag); only if both fail does it make a dedicated allocation when `size * minResourcesPerChunk > maxChunkSize` (the factor is 4 by default, 1 to 3 for host-visible VRAM, 1 for other host-visible requests), and otherwise a new chunk. `allocateDedicatedMemory()` is used directly for shared images and for images the driver says prefer or require it (tried first), and is tried first for descriptor-heap and descriptor-buffer memory.
- **Fallback.** If a device-local allocation fails, `createBufferResource()` and `createImageResource()` retry without `VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT`. On the phone this changes nothing (no system-memory type exists), so a failure there is final, logged by `logMemoryError()` and `logMemoryStats()`; since `d9387510` (Nov 2026) the log also names the resource's properties.

### 3.4 Small mappable allocations: the caches

`DxvkLocalAllocationCache` (one per D3D11 context, `D3D11CommonContext` member `m_allocationCache`) keeps freed mappable allocations of up to `MaxSize`, 128 KiB, in `PoolCount` (10) power-of-two size classes. `createBufferResource()` serves a small, host-visible request from it before touching the allocator lock. Empty local pools refill from the type's `DxvkSharedAllocationCache` (`PoolSize` is `PoolCount * 12` lists, half that on 32-bit). Allocations that may be cached carry `DxvkAllocationFlag::CanCache`, and `freeAllocation()` returns them to the shared cache instead of the pool. This is what makes `D3D11_MAP_WRITE_DISCARD` on constant buffers cheap: `DiscardSlice()` takes a new allocation from the context's cache on the application thread, without the global mutex. D3D9 does not use these caches (no `createAllocationCache()` call in `src/d3d9`).

### 3.5 Freeing chunks

`freeEmptyChunksInPool()` frees an empty chunk when it is smaller than the pool's current chunk size and an allocation is pending (`534f0a12` limits this to real allocations), when the pending allocation would exceed the heap budget, when unused memory in the pool exceeds one maximum chunk (four for the mapped pool), or after 20 seconds unused, one chunk per pass. It runs before each new device allocation, when a free leaves a chunk empty, and from the timed tasks. On UMA the heap budget still matters here: Turnip reports as budget 90 % of the system's available memory plus what the heap already uses, capped at the heap size, through `VK_EXT_memory_budget` (Mesa `tu_get_budget_memory()`), and `updateMemoryHeapBudgets()` subtracts what the driver uses internally and keeps 1 % of the heap (between 4 and 256 MiB) in reserve. `dxvk.maxMemoryBudget` (MiB, default 0, meaning no limit) caps the budget of device-local heaps.

### 3.6 Timed tasks, defragmentation and eviction

`performTimedTasks()` runs at most every 500 ms, called from the `dxvk-submit` thread. `performTimedTasksLocked()` updates budgets and statistics, cleans the shared caches, frees empty chunks and, when `enableDefrag()` is true, runs `moveDefragChunk()`, `pickDefragChunk()` and (device-local types only) `evictResources()`.

- **`enableDefrag()`**: `dxvk.enableMemoryDefrag` is a `Tristate`; `Auto` is true everywhere except Intel ANV with a minimum subgroup size below 16 (GitHub issue 4395, named in the comment). So defragmentation is on for Turnip.
- **Picking.** `pickDefragChunk()` acts only when the heap is over budget or the used pages plus a tolerance (an eighth on device-local heaps) plus one chunk are fewer than the pages held by live chunks. It marks every empty chunk dead and picks the movable live chunk with the fewest used pages.
- **Moving.** `moveDefragChunk()` looks up each allocation's owner by its cookie in the resource map (under `m_resourceMutex`) and queues it in `DxvkRelocationList`. The CS thread drains that list in `DxvkContext::relocateQueuedResources()`, called from `endRecording()`, at most 128 resources and 16 MiB per submission: `relocateStorage()` allocates new storage, `relocateResources()` copies and swaps it, and `setSubmissionBarrier()` stops the next submission overlapping the copies.
- **What can move.** Only allocations with `DxvkAllocationFlag::CanMove`: not host-visible, with a resource cookie, not address-locked. `DxvkBuffer::canRelocate()` and `DxvkImage::canRelocate()` also refuse mapped, stable-address and sparse resources, and the image version also refuses shared images. `lockResourceGpuAddress()` clears `CanMove` and marks the whole chunk unmovable; it is called when a front end needs a fixed GPU address (`DxvkContext::ensureBufferAddress()`, stable-address image usage).
- **Eviction** (discrete GPUs only) demotes resources so that `DxvkResourceRef` can ask for residency later; the states are Resident, Demoted and Evicted (`d7251f9b`, Jun 2025, 2.7) and Promoted (`f4c74339`, Oct 2026, 3.2).

## 4. `DxvkResourceAllocation`: the storage

A cache-line-aligned object from a free-list pool (`m_allocationPool`), with its own atomic use count. It holds the `VkDeviceMemory`, offset, size, CPU pointer, buffer handle, offset and GPU address (for buffers), image handle (for images), maps of cached Vulkan views (`m_bufferViews`, `m_imageViews`), the sparse page table, KMT handles for shared resources, and the owning resource's cookie. Its flags (`DxvkAllocationFlag`) are `OwnsMemory`, `OwnsBuffer`, `OwnsImage`, `CanCache`, `CanMove`, `Imported` and `ClearOnFree`.

Two consequences:

- **Vulkan views belong to storage.** `DxvkImageView::createView()` ends in `m_image->m_storage->createImageView(key)`. When storage is swapped, the old views die with the old storage, and `DxvkImageView` and `DxvkBufferView` rebuild their descriptors when their version is behind the resource's `m_version` (`updateViews()`).
- **The free is deferred to the last reference.** `DxvkResourceAllocation::decRef()` frees on the last reference; `8dc04230` (Jun 2026, issue 5751) changed that decrement from acquire to release ordering, and `3d0ac2e7` made almost all other atomics sequentially consistent. Do not weaken orderings in this code without a reason you can write down.

## 5. Buffers

- **Creation.** `DxvkBuffer::DxvkBuffer()` adds `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` to every buffer and allocates storage from the allocator; a buffer is a view into a chunk's global buffer unless it got a dedicated allocation.
- **Renaming.** `DxvkContext::invalidateBuffer()` swaps in a new allocation, hands the old one to the command list, clears the tracking id and dirties only the bindings that can see the buffer:

```src=src/dxvk/dxvk_context.cpp
    Rc<DxvkResourceAllocation> prevAllocation = buffer->assignStorage(std::move(slice));
    m_cmd->track(std::move(prevAllocation));

    buffer->resetTracking();

    // We also need to update all bindings that the buffer
    // may be bound to either directly or through views.
    VkBufferUsageFlags usage = buffer->info().usage &
      ~(VK_BUFFER_USAGE_TRANSFER_DST_BIT |
        VK_BUFFER_USAGE_TRANSFER_SRC_BIT |
        VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT);

    // Fast early-out for plain uniform buffers, very common
    if (likely(usage == VK_BUFFER_USAGE_UNIFORM_BUFFER_BIT)) {
      m_descriptorState.dirtyBuffers(buffer->getShaderStages());
      return;
    }
```

  The front end has already given the application the new storage's CPU pointer; the CS command only makes GPU-side state agree. `assignStorage()` also moves the cookie and bumps `m_version` so views are rebuilt.
- **Slices.** `DxvkBufferSlice` is a buffer plus offset and length; `getSliceInfo()` resolves it against the current storage each time, so a slice stays valid across renames.
- **Views.** `DxvkBuffer::createView()` deduplicates views in `m_views` under `m_viewMutex`. `DxvkBufferView::incRef()` forwards to the buffer, so a view keeps its buffer alive; storage buffers also get a raw view.
- **Discards inside the context.** `prepareOutOfOrderTransfer()` treats a write to a busy buffer as a discard only below `MaxDiscardSize` (16 KiB), or `MaxDiscardSizeInRp` (256 KiB) while a render pass is open, so that small updates do not end the pass ([02](02-device-context-and-cs-thread.md#4-the-cs-command-stream)). The limit does not apply when the copy goes to the SDMA buffer.

## 6. Images

- **Construction** (`DxvkImage::DxvkImage()`): decide the unified layout, decide shareability (`canShareImage()`), set the global layout, then `assignStorage(allocateStorage())`.
- **Unified layout.** `canUseUnifiedLayout()` returns true whenever the device has `VK_KHR_unified_image_layouts` (`98937809`, Jan 2026), and then `pickLayout()` returns `VK_IMAGE_LAYOUT_GENERAL` for everything, so barriers carry no layout transitions. Turnip has implemented the extension since Mesa `5b50f229f08` (Jun 2025), so this path is on for the phone. `dxvk.enableUnifiedImageLayouts` (default true) turns it off. Without the extension, only RDNA1/2 on RADV uses it for single-sampled images (`6bd44439`). On the non-unified path out-of-order image copies are disabled (`02c54022`, Feb 2026).
- **Usage upgrades.** D3D lets a resource be used in ways its creator did not declare to Vulkan. `DxvkContext::ensureImageCompatibility()` first checks usage, flags and view formats. If they are compatible, it only updates the access and layout metadata (`assignStorageWithUsage()` with the same storage). If not, and `canRelocate()` allows it, it creates new storage with the wider usage (adding `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` when a view format differs, after checking format features) and moves the content with `relocateResources()`. A shared or mapped image cannot be upgraded; the function returns false.
- **Layout tracking** is per subresource (`queryLayout()`, `trackLayout()`); `isInitialized()` means the layout is neither `VK_IMAGE_LAYOUT_UNDEFINED` nor `VK_IMAGE_LAYOUT_PREINITIALIZED`. `invalidateImageWithUsage()` makes the same test on the layout it is given, and if it matches, transitions the new storage in `InitBuffer`, so the main command buffer never sees uninitialised storage.
- **Addresses for hazard tracking.** `getSubresourceAddressAt()` linearises 2D coordinates with a Morton code (`bit::interleave`) so that copies of aligned blocks rarely look like overlaps; `14d42a6a` (Jan 2026) fixed these address calculations. `getResourceId()` is the storage pointer divided by the allocation's alignment, so a renamed image has a new id.
- **Keyed mutex and sharing.** `DxvkKeyedMutex` wraps `D3DKMTAcquireKeyedMutex` for shared resources (`c8679a55` and `71ec7b5b`, Oct 2026, fixed infinite and negative timeouts). Imported allocations are created under the allocator lock since `0847af33`, and `3c6a6ff1` fixed imported resources all getting cookie 0, which broke the cookie lookup that defrag and eviction use.

## 7. Lifetime: who keeps what alive

### 7.1 One counter per resource

```src=src/dxvk/dxvk_sparse.h
    static constexpr uint64_t getIncrement(DxvkAccess access) {
      return uint64_t(1u) << (uint32_t(access) * 20u);
    }
```

`DxvkPagedResource::m_useCount` is a sum of 20-bit fields: `DxvkAccess` None (plain `Rc` references), Read, Write and Move. `incRef()` and `decRef()` work on the None field; the object deletes itself when the whole counter reaches zero. `isInUse(access)` is `m_useCount >= getIncrement(access)`, so "in use for reading" is also true while it is in use for writing or moving, and a plain reference never counts as GPU use. `tryAcquire()` takes a reference only if the count is not zero; the allocator's resource map uses it so that defragmentation never revives a dying resource.

### 7.2 What a command list holds

`DxvkCommandList::track()` has three forms, all appending to a `DxvkObjectTracker` (lists of 1024 fixed-size slots, so tracking is a placement-new; a list is allocated only when the previous one fills for the first time):

| Call | Holds | Used for |
|---|---|---|
| `track(resource, access)` | `DxvkResourceRef`: one count in the access field; access packed into the pointer's low bits | Every buffer and image a command touches |
| `track(sampler)` | `DxvkObjectRef` of the sampler | Samplers bound to a draw |
| `track(Rc<T>)` | `DxvkObjectRef`: a plain reference | Old storage after a rename, pipelines, views, query pools |

The resource forms are filtered by `trackId()`: the low bit of `m_trackId` records "written", the rest is the command list's tracking id, so each resource is added once per list for reads and once more if it is later written. `isTracked(id, access)` answers "would this access conflict with something already recorded in this list": a read conflicts only with a tracked write, a write with any tracked use. `resetTracking()` after a rename makes the new storage look unused. `1986a9c6` (Apr 2026) made `trackId()` record a Move as a write, after out-of-order execution caused a validation-layer crash.

When the list completes, `notifyObjects()` destroys the tracker's entries ([02](02-device-context-and-cs-thread.md#7-command-lists-submission-and-completion)). `DxvkResourceRef`'s destructor calls `requestResidency()` unless the access was Move, then `release()`s. Old storage then reaches `freeAllocation()`: cleared if `ClearOnFree`, returned to the shared cache if `CanCache`, otherwise returned to its chunk.

### 7.3 CPU waits

`DxvkDevice::waitForResource()` waits until `isInUse(access)` turns false. D3D11 `Map` without `DISCARD` or `NO_OVERWRITE` on a busy resource ends up here, after flushing ([06](06-d3d11-and-dxgi.md)). This is the main reason a frame stalls on the CPU in code that reads back or updates resources the GPU still uses. Each such wait is counted in `GpuSyncCount` and `GpuSyncTicks`, which the HUD item `submissions` shows.

### 7.4 The recycler

`DxvkRecycler` is a fixed-size, mutex-guarded stack. At the pin its only user is `DxvkDevice::m_recycledCommandLists`, which keeps up to `MaxNumQueuedCommandBuffers` (32) reset command lists. Resources are not recycled through it: their storage goes back to the allocator or the allocation caches, and samplers have their own LRU (section 9).

## 8. Uploads: staging and the unbound buffer

- **`DxvkStagingBuffer`** is a linear allocator over one host-visible, coherent buffer: 256 KiB per D3D11 context (`D3D11CommonContext::StagingBufferSize`), 4 MiB for D3D9 (`D3D9DeviceEx::StagingBufferSize`). `alloc()` aligns to 256 bytes; a request larger than half the buffer gets its own buffer; when the buffer is full a new one replaces it (the old one stays alive through the command lists that use it). `reset()` drops the buffer at each flush.
- **Throttling.** The D3D11 immediate context counts staging and discard bytes (`GetStagingMemoryStatistics()`) and signals `m_stagingBufferFence` with the running total at each flush. `ThrottleAllocation()` flushes once `MaxMemoryPerSubmission` (a `D3D11Initializer` constant: 48 MiB, 12 MiB on 32-bit) has been allocated since the last flush, and blocks the application thread when more than `MaxMemoryInFlight` (four times that) is unfinished on the GPU. On the phone, with shared memory, this is what stops a loading screen from filling RAM with upload buffers.
- **`DxvkUnboundResources`** holds a zeroed 64 KiB (`MaxUniformBufferSize`) host-visible buffer created on first use, and a sampler. At the pin the buffer is used only for unbound transform-feedback buffers, and nothing calls `samplerInfo()` [inferred: the only `dummyResources()` caller is in `DxvkContext`, for transform feedback]. Unbound descriptors are null descriptors instead: `updateDescriptorSetsBindings()` writes `VK_NULL_HANDLE`, which needs robustness2's `nullDescriptor` feature (enabled in `dxvk_device_info.cpp`).

## 9. Samplers

`DxvkSamplerPool` deduplicates samplers by `DxvkSamplerKey` in a table of `MaxSamplerCount` (2048, which the header's comment calls the lower limit for sampler counts in Vulkan) slots. A sampler whose count falls to zero is not destroyed: `releaseSampler()` puts its slot at the tail of an LRU list and keeps the lookup entry, so recreating the same sampler is a hash lookup. A new key takes the LRU head, destroying whatever sampler was there. When all 2048 are alive, `createSampler()` logs "Failed to allocate sampler, using default one." and returns the default (linear, clamp) sampler, so the symptom is wrong filtering, not a crash.

Every sampler also has a slot in one global descriptor set (`DxvkSamplerDescriptorHeap`): on the legacy path a pool with one set of 2048 `VK_DESCRIPTOR_TYPE_SAMPLER` descriptors with update-after-bind, written once at sampler creation with `vkUpdateDescriptorSets`. Shaders index samplers in that set (the pipeline-layout side is [04](04-pipelines-and-shaders.md)), so binding a sampler is pushing a 16-bit index, not writing a descriptor. On the heap and descriptor-buffer paths the same slots live in a buffer.

## 10. Formats

`g_formatInfos` is a static table of `DxvkFormatCount` (157) `DxvkFormatInfo` entries: element size, component and aspect masks, flags (`BlockCompressed`, `SampledUInt`, `SampledSInt`, `ColorSpaceSrgb`, `MultiPlane`), block size and plane info. `lookupFormatInfo()` indexes it directly for core formats up to `VK_FORMAT_BC7_SRGB_BLOCK`; `lookupFormatInfoSlow()` walks `g_formatGroups` (seven ranges, including the extension formats such as `VK_FORMAT_A4R4G4B4_UNORM_PACK16` and `VK_FORMAT_A8_UNORM_KHR`). A new extension format needs both a table entry and a group, and the count updated; the table is positional, so an entry in the wrong place silently describes another format.

Format support is not cached in the core: `DxvkAdapter::getFormatFeatures()` calls `vkGetPhysicalDeviceFormatProperties2` with `VkFormatProperties3` every time, and `getFormatLimits()` calls `vkGetPhysicalDeviceImageFormatProperties2`. The front ends call these when resources and views are created and in `CheckFormatSupport`-style queries (`src/d3d11/d3d11_device.cpp`, `d3d11_features.cpp`); the format mapping tables are theirs ([06](06-d3d11-and-dxgi.md), [07](07-d3d9-and-d3d8.md)). `getDefaultResolveMode()` (sample zero for depth, stencil and integer formats, average otherwise) also lives here.

## 11. Descriptors, the resource side

### 11.1 Which binding model

`DxvkContext::DxvkContext()` picks one of three: descriptor heap (`canUseDescriptorHeap()`), descriptor buffer (`canUseDescriptorBuffer()`), or legacy descriptor pools. As described in [02](02-device-context-and-cs-thread.md#3-start-up-instance-adapters-device), Turnip gets the legacy model, so the `dxvk-descriptor` worker and `DxvkResourceDescriptorHeap` are not used on the phone. `dxvk.enableDescriptorUpdateTemplates` (`a137f784`, Jul 2026) switches the legacy writes to update templates; `DxvkOptions(const Config&)` reads it with a default of false, and the instance always builds its options that way, so the header's `env::is32BitHostPlatform()` initialiser in `dxvk_options.h` never takes effect.

### 11.2 Legacy pools

`DxvkDescriptorPool` (one per context) allocates sets from the current `VkDescriptorPool`; on failure `getNextPool()` marks the current pool in flight with the current tracking id and takes a reset pool or creates a new one. Each pool holds 1024 sets with fixed per-type counts (`createDescriptorPool()`: twice as many uniform buffers as sets, half as many sampled images, uniform texel buffers and storage buffers, a quarter as many storage images and storage texel buffers; `84c34155`, Jun 2026, raised the storage-image and storage-texel-buffer counts from a sixty-fourth to a quarter). When a completed command list is reset (`DxvkCommandList::reset()`), it calls `notifyCompletion()`, which resets every in-flight pool whose tracking id is not newer with `vkResetDescriptorPool`. Sets are never freed one by one. The HUD item `descriptors` shows pools and sets per frame.

### 11.3 How a draw writes descriptors

`updateResourceBindings()` dispatches to `updateDescriptorSetsBindings()` on the legacy path. It asks the layout for the sets dirtied since the last draw (`getDirtySetMask()`), allocates new sets for all of them in one call, and fills one write per binding from the bound resources: uniform buffers from `m_uniformBuffers` (slice resolved at this moment, so a rename shows up here), images and texel buffers from the view's cached descriptor (`getDescriptor()`), null for unbound slots. Multisampled views bound to single-sample bindings get an implicit resolve when `dxvk.enableImplicitResolves` is on (default true). Each binding is also tracked on the command list (`trackUniformBufferBinding()`, `trackImageViewBinding()`). The writes go out in one `updateDescriptorSets()` (or one template update per set) and the sets are bound with `cmdBindDescriptorSets()`.

The cost model: every dirty set is a fresh set, written in full. A front end that dirties one texture slot pays for the whole set of that stage. This is why `invalidateBuffer()` dirties only the stages that can see the buffer, and why the uniform-buffer fast path exists.

## Invariants

- **I1.** Storage is swapped only on the CS thread (`assignStorage()`, `assignStorageWithUsage()`, `relocateResources()`), and the old storage is tracked on the current command list before the swap returns. Broken: the GPU reads memory the allocator has already handed out again.
- **I2.** An allocation is movable only without a CPU pointer, with a cookie, and without a locked GPU address (`CanMove`, `canRelocate()`). Broken: the application or a shader keeps using the old address after defragmentation.
- **I3.** Anything that needs a fixed GPU address calls `lockResourceGpuAddress()` before the address is published. Broken: relocation moves a buffer whose address sits in a shader constant.
- **I4.** `trackId()` filtering assumes `resetTracking()` after every rename. Broken: a write to the new storage is ordered as if it hit the old one, or a needed barrier is skipped.
- **I5.** Views read through `getDescriptor()`, which checks the resource version. Broken: a descriptor pointing at freed storage.
- **I6.** Format table order follows `g_formatGroups`. Broken: wrong element sizes for every format after the insertion point.
- **I7.** Legacy descriptor pools are reset only after the command lists that used them complete (`notifyCompletion()` with the list's tracking id). Broken: descriptors rewritten while the GPU reads them.

## Pitfalls

- **P1.** Imported resources all had cookie 0, which broke the cookie lookup used by defrag and eviction `[log]` `3c6a6ff1` (Jun 2026). Any new creation path must set `m_resourceCookie` from the allocation info.
- **P2.** Acquire ordering on the last decrement of `DxvkResourceAllocation` allowed the free to race earlier writes `[log]` `8dc04230` (issue 5751).
- **P3.** Defragmentation lost resource tracking: the moved resource looked idle to later commands `[log]` `ca8538f2` (Apr 2026). Related: the relocation loop over image layers was broken until `3e65fd34` (Nov 2026), and the maintenance9 barrier check for relocation was wrong until `8fd571d3` (Feb 2026). Changes to `relocateResources()` need an image-array test case.
- **P4.** Duplicate relocation requests for one resource and an unlocked resource map in `evictResources()` `[log]` `d148404a`, `71bf4bad`, `d4905331` (Nov 2026). The resource map is guarded by `m_resourceMutex`, not `m_mutex`.
- **P5.** A memory priority of 0.0 for host-visible VRAM could be misread by drivers as an eviction `[log]` `29dd21b3`; it is now 0.1. Turnip does not offer `VK_EXT_memory_priority` (no `memory_priority` anywhere in Mesa `src/freedreno/vulkan/` at the Mesa pin), so this does not reach the phone.
- **P6.** Freeing small chunks under memory pressure, then allocating them again, every pass `[log]` `534f0a12`; the eviction strategy was also changed to keep one chunk free (`9c51dd8b`). Tune `freeEmptyChunksInPool()` with a memory-pressure test, not only with a normal frame.
- **P7.** Treating a Move as a read let operations after a relocation run out of order `[log]` `1986a9c6`.
- **P8.** Expecting `dxvk.maxMemoryBudget` to stop allocations on the phone: on UMA it changes only when empty chunks are freed and when defragmentation starts, because `enforceBudget` is false.
- **P9.** Running out of samplers degrades silently to the default sampler; look for the "Failed to allocate sampler" line before blaming the shader.

## How to change it

- **A new allocation path** (a new import type, a new kind of dedicated allocation): take `m_mutex` (`0847af33` shows the bug of not doing so), set the cookie and flags in one place, update `stats.memoryUsed` and `memoryAllocated`, and decide `CanMove` explicitly. Exemplar: `a7841308` (fallback for unusual memory types: one function, a comment saying why).
- **A memory-type policy for one class of GPU:** gate it on a perf hint, not a driver ID, so that the tiler list in [02](02-device-context-and-cs-thread.md) stays the single switch. Exemplar: `e3d3f69f` (four lines in `determineMemoryTypesWithPropertyFlags()`).
- **Defragmentation or eviction heuristics:** keep the CS-side budget per submission (`MaxRelocationsPerSubmission`, `MaxRelocatedMemoryPerSubmission`) and test with `DXVK_HUD=allocations` under pressure. Exemplars: `31c54336` (throttle eviction), `9c51dd8b`.
- **A new image usage requirement from a front end:** go through `ensureImageCompatibility()` rather than recreating the image in the front end, so views and cookies stay valid. Exemplar: `68aed0f5` (feedback-loop usage added to views as needed).

## How to check

```bash
# Memory and descriptor statistics on screen:
DXVK_HUD=memory,allocations,descriptors
# Turn defragmentation off to see whether it causes a bug:
DXVK_CONFIG="dxvk.enableMemoryDefrag = False"
# Stale data in mapped memory (zero on free; also stops HVV use):
DXVK_CONFIG="dxvk.zeroMappedMemory = True"
# Rule out unified layouts:
DXVK_CONFIG="dxvk.enableUnifiedImageLayouts = False"
# Allocation failures and the per-heap statistics that follow them:
grep -A30 'Memory allocation failed' <app>_d3d11.log
```

- `memory` (`HudMemoryStatsItem`) shows each heap as "Vidmem" or "Sysmem" with allocated MB and a percentage of the budget; on the phone there is one Vidmem heap.
- `allocations` (`HudMemoryDetailsItem`) draws every chunk of every memory type with its used pages, which shows fragmentation and dead chunks directly.
- `descriptors` (`HudDescriptorStatsItem`) shows descriptor pools and sets on the legacy path.
- A capture with `DXVK_DEBUG=capture` labels defragmentation copies "Memory defrag".

## In flux at the pin

- Eviction and residency were reworked from Oct to Nov 2026 (`f4c74339`, `bd395bf0`, `e197a8a5`, `9c51dd8b`, `d148404a`, `71bf4bad`, `d4905331`); none of it runs on UMA, but the relocation list it shares with defragmentation does.
- The descriptor-heap path (`VK_EXT_descriptor_heap`) is new (`a919244f`, `4bbd9d0d`, `16a0d4a9`, `f56c4040`, `7bade7ed`); `b06d89aa` (Aug 2026) made legacy sampler and view creation failures non-fatal on that path.
- Unified image layouts became the default on capable drivers in Jan 2026 (`98937809`, `94bbe9ae`, `6bd44439`).
- Mapped memory on tilers: `e3d3f69f` (Apr 2026).

## Terms

- **Storage**: the `DxvkResourceAllocation` behind a buffer or image; replaceable.
- **Cookie**: a per-resource number from `s_cookie`, stored in its allocations, used to find the owner of an allocation during defragmentation.
- **Chunk**: one `VkDeviceMemory` block from which a pool suballocates.
- **Dead chunk**: a chunk marked by `pickDefragChunk()` to receive no new allocations; `reviveChunks()` can take it back.
- **Global buffer**: the `VkBuffer` that spans a whole chunk; suballocated buffers are offsets into it.
- **HVV**: host-visible VRAM, memory both device-local and mappable.
- **Rename / discard**: replacing a buffer's storage so the CPU can write without waiting for the GPU.
- **Tracking id**: the command list's number stamped on a resource by `trackId()`.
- **Unified layout**: every image kept in `VK_IMAGE_LAYOUT_GENERAL`.

## Not covered

- The sparse page table, `DxvkSparsePageAllocator` and sparse binding on the sparse queue were read only in outline. Turnip reports sparse features when its kernel backend sets `has_sparse` and `has_sparse_prr` (Mesa `tu_device.cc`) [lead: which value the Android kernel backend sets]; the repository's own D3D12 probe created tiled resources on the Fold 7 and mapped no tile [F7] (*corrected 5 Dec 2026, chain-inbox GRD7, GRL5: it said it found them working*) (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`, through VKD3D, not DXVK).
- The descriptor-heap and descriptor-buffer paths (`dxvk_descriptor_heap.h`, `dxvk_descriptor_worker.*`) beyond their existence: they are not used on Turnip.
- The D3D11 and D3D9 mapping logic (`Map`, `Lock`, `NO_OVERWRITE`, D3D9 managed resources): [06](06-d3d11-and-dxgi.md), [07](07-d3d9-and-d3d8.md).
- The 32-bit memory-file path for unmappable memory (only on 32-bit Windows) and CUDA interop.
- `relocateResources()` itself (the copy and barrier code) was not read line by line.

<!-- anchors-ignore: d6cc2dc2e495 tu_device.cc tu_knl_kgsl.cc tu_get_budget_memory tu_get_system_heap_size tu_GetPhysicalDeviceMemoryProperties2 kgsl_is_memory_type_supported memory_priority src/freedreno/vulkan/ 5b50f229f08 has_sparse has_sparse_prr kit/wine/results/2026-12-02-d3d12-probe-1.txt | Mesa source and this repository, outside the DXVK tree -->
<!-- anchors-ignore: dxvk-submit dxvk-descriptor | thread names built from string literals -->

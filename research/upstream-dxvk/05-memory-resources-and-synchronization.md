# DXVK 05: memory, resources, renaming, defragmentation and eviction

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `src/dxvk/dxvk_memory.*`, `dxvk_allocator.*`, `dxvk_buffer.*`, `dxvk_image.*`, `dxvk_sparse.*`, `dxvk_staging.*`, `dxvk_implicit_resolve.*`, plus release notes 2.5, 2.6, 2.7, 3.0, 3.2 and the wiki's Developer-guidelines. **[doc]** unless labelled.

## The short version

- **One allocator for everything, rewritten in 2.5.** Vulkan memory is taken in **chunks of 4–256 MiB**, carved into **64 KiB pages**; smaller requests come from per-page **pool allocators** (256 B–32 KiB slots) and per-context **allocation caches**. Buffers are suballocated from **one big `VkBuffer` per chunk** ("global buffers") wherever usage flags allow, so binding a buffer is mostly an address and offset **[doc]**.
- **Discard is renaming.** `MAP_WRITE_DISCARD` and friends swap in fresh backing storage for the same DXVK buffer object; the old storage is freed when the GPU is done. That is why discards are cheap and why DXVK must throttle them in 32-bit games **[doc]**.
- **Defragmentation and eviction run every 500 ms** on the submission thread: empty chunks are freed, a sparsely used chunk is emptied by relocating its resources (GPU copies), and on discrete GPUs over budget, unused resources are **evicted to system memory** and brought back on use **[doc]**.
- **The VRAM budget is enforced only on discrete, non-UMA GPUs.** On phones, APUs and the Steam Deck there is no eviction; DXVK just allocates **[doc]**.
- **On tilers all mapped memory is host-cached**, because uncached stores on ARM systems are "expected to be very slow" (chapter 20) **[doc]**.
- **Image hazards are tracked per pixel block using Morton codes**; buffer hazards per byte range (chapter 04) **[doc]**.

## 1. The allocator's building blocks

| Level | Size | Structure | Notes |
|---|---|---|---|
| `VkDeviceMemory` chunk | 4 MiB to 256 MiB (`DxvkMemoryPool::MinChunkSize`/`MaxChunkSize`) | `DxvkMemoryChunk` | Host-visible chunks are smaller (max ÷4 on 64-bit, ÷16 on 32-bit) to save address space; the max halves until at least **7 chunks** fit in the heap, for small-BAR systems |
| Page | 64 KiB (`PageBits = 16`), up to 4,096 pages per chunk | `DxvkPageAllocator`: best-fit over an ordered free list | Chunks can be **killed** (no new allocations, so they empty out) and **revived** |
| Sub-page slot | 256 B to 32 KiB | `DxvkPoolAllocator`: bit masks inside one page | For small buffers and descriptor memory |
| Cached allocation | 256 B to 128 KiB, 10 power-of-two classes | `DxvkLocalAllocationCache` (per context, lock-free) fed by `DxvkSharedAllocationCache` | Makes `DISCARD` and constant-buffer churn avoid the global lock; a shared cache keeps 12 lists per class (6 on 32-bit) |
| Dedicated | any | own `VkDeviceMemory` | Required by some images/drivers, imports/exports, descriptor heaps |

Chunk sizing has been dynamic since 2.4.1: the next chunk grows with how much the application has already allocated, which replaced the `dxvk.maxChunkSize` option **[doc]**.

**Global buffers.** If a memory type supports the buffer usage needed (at least device address + transfer source/destination), DXVK creates one `VkBuffer` spanning the chunk and hands out sub-ranges, aligned to 256 bytes. Only when that is impossible (special usage, sparse, imports) does it create a dedicated `VkBuffer`. Descriptor-heap memory always gets a dedicated, never-relocated allocation **[doc]**.

**Resource allocations** (`DxvkResourceAllocation`) are cache-line-aligned, reference-counted objects that own the memory range and, for buffers, the `VkBuffer` handle and address; they also cache buffer and image **views** (`DxvkResourceBufferViewMap`, `DxvkResourceImageViewMap`) so a renamed resource gets fresh views automatically **[doc]**.

## 2. Picking memory types

`determineMemoryTypesWithPropertyFlags()` sorts memory types into a few roles, with these adjustments **[doc]**:

- **Device-local** for render targets and default-usage resources.
- **Host-visible VRAM** ("HVV", device-local + host-visible + coherent; that is resizable BAR or the 256 MiB BAR window) for `DYNAMIC` resources that the CPU writes and the GPU reads.
- **Host-coherent system memory** (uncached, write-combined) as the fallback for dynamic data.
- **Host-cached system memory** for staging/readback and anything with `CPU_ACCESS_READ`.
- If no cached type exists, coherent is used instead; with `dxvk.zeroMappedMemory` HVV is avoided (zeroing needs fast CPU writes).
- **Tiler mode:** coherent and HVV roles are both redirected to **host-cached** memory, because a tiler is probably an ARM system where writes to uncached memory are very slow (the code's comment).

The D3D11 and D3D9 front ends choose among these per resource (chapters 10 and 12); `d3d11.cachedDynamicResources` and `d3d9.cachedWriteOnlyBuffers` force cached memory for games that read back "write-only" data **[doc]**.

## 3. Renaming, relocation and stable addresses

- **Renaming.** `DxvkBuffer::allocateStorage()` creates a new backing allocation (from the local cache if small); `DxvkContext::invalidateBuffer()` swaps it in (`assignStorage`) and marks the buffer's views stale. Every command recorded earlier still references the old allocation, which stays alive until the GPU passes it. This is the whole implementation of D3D11 `MAP_WRITE_DISCARD`, D3D9 `D3DLOCK_DISCARD` and many internal updates **[doc]**.
- **Relocation.** `relocateStorage()` creates a replacement for defragmentation or eviction; the CS thread polls the allocator's `DxvkRelocationList` and records GPU copies (`relocateResources`). Resources that need a **stable GPU or CPU address** (mapped persistently, used through `ensureBufferAddress`/BDA by an interop client, descriptor heaps) are marked immovable with `enableStableAddress()` or `lockResourceGpuAddress()` **[doc]**.
- **Tracking IDs.** Every resource remembers the last submission that used it (`getTrackId`), which drives both lifetime and the out-of-order hoisting of chapter 04 **[doc]**.

## 4. Budget, defragmentation and eviction

Timed tasks run at most every 500 ms from `dxvk-submit` (`performTimedTasks()`) **[doc]**:

1. **Refresh budgets** with `VK_EXT_memory_budget`: the driver's budget minus memory used by others (`heapUsage − DXVK's own allocations`), capped at the heap size. For device-local heaps a reserve of 1% of the heap (clamped to 4–256 MiB) is held back so drivers have headroom and DXVK has time to evict. `dxvk.maxMemoryBudget` (MiB) caps the budget further and is explicitly a debug option.
2. **Free empty chunks** and trim the shared allocation caches of entries unused for a while.
3. **Defragment** (if `enableDefrag()`): for each memory type, finish moving the current defrag chunk (`moveDefragChunk`), then maybe pick a new one (`pickDefragChunk`). Defrag only starts when the heap is **over budget** or the waste is large: more than about 1/8 of used pages (device-local) or 1/3 (system memory) plus one chunk. It picks the live chunk with the fewest used pages, kills it, and relocates its resources. Mapped allocations are never moved (pointer stability).
4. **Evict** (device-local types on heaps that enforce a budget): skip if within budget by at least one chunk or if an empty max-size chunk exists; otherwise walk chunks round-robin and move unused resources to system memory. `requestMakeResident()` brings them back when used.

Policies **[doc]**:

- `heap.enforceBudget` is **true only for discrete, non-UMA GPUs**. Integrated GPUs, APUs and phones never evict; the code comment says eviction would do harm there.
- Defragmentation defaults to on, except on ANV for GPUs with minimum subgroup size below 16 (pre-Battlemage), where it broke Genshin Impact (issue #4395). `dxvk.enableMemoryDefrag` overrides.
- 2.7 made DXVK enforce the driver-reported budget on discrete GPUs, expecting gains in many Unity games on cards short of video memory, and noted that kernel-driver problems kept it from working as intended on AMD GPUs. 3.2 improved the eviction logic again (PR #6006).
- `VK_EXT_pageable_device_local_memory` and `VK_EXT_memory_priority` are used when present so the kernel driver can page and prioritise too.
- `dxgi.maxDeviceMemory`/`dxgi.maxSharedMemory` only change what DXGI *reports* to games ("not a hard cap"); `dxvk.maxMemoryBudget` changes what DXVK *uses* **[doc]**.

The guidelines' warning stands: Vulkan cannot guarantee residency, so asking for more video memory than a discrete GPU has can still cost a lot of performance, all of this notwithstanding **[doc]**.

## 5. Images: layouts, views and usage

- **Layouts.** Without `VK_KHR_unified_image_layouts`, each image has a default layout for its usage and the context transitions around copies, render passes and storage use, tracking non-default layouts per subresource (`trackNonDefaultImageLayout`, `restoreImageLayouts`). With unified layouts most images simply live in `GENERAL` (`hasUnifiedLayout()`), removing many barriers; 3.0 also uses "opportunistic paths" for that on drivers without the extension. `dxvk.enableUnifiedImageLayouts = False` disables both for debugging **[doc]**.
- **Views** are created lazily per `DxvkImageViewKey` and cached in the allocation, so a single D3D view can map to several Vulkan views (one per view type it is used as) **[doc]**.
- **Usage upgrades.** If an image created without, say, storage usage is later needed as a UAV or in a different format, `ensureImageCompatibility()` reallocates it with the extra usage and copies the contents (D3D11 typeless formats and late `UNORDERED_ACCESS` use are the usual triggers). The guidelines advise strongly-typed formats for high-bandwidth targets, since typeless (mutable-format) images can be slower on some GPUs **[doc]**.
- **Implicit resolves** (2.6): sampling an MSAA image through a non-MS view is undefined in Vulkan and produced striped patterns on NVIDIA. DXVK now resolves sample 0 into a hidden image on demand and binds that; `dxvk.enableImplicitResolves = False` turns it off for games that guard such reads in shaders **[doc]**.

## 6. Sparse (tiled) resources

D3D11.2 tiled resources and D3D12-style reserved resources (through DXVK's DXGI/D3D11 path) map onto Vulkan sparse residency with **64 KiB pages** (`SparseMemoryPageSize`), each page a separate allocation (`createSparsePage`). `DxvkSparsePageTable` tracks page mappings; `updatePageTable` records binds that execute on the sparse queue and serialise the queues (chapter 04). Tier rules (chapter 10): tier 1 needs sparse binding, buffer and 2D image residency, aliasing and the standard 2D block shape; tier 2 adds residency-strict behaviour, min-LOD and min/max filtering; tier 3 adds 3D. 2.6 briefly used sparse buffers to save memory for resource initialisation and 2.6.1 removed that again because of driver hangs on Vega and others **[doc]**.

## 7. Staging and uploads

- `DxvkStagingBuffer` is a ring of host-visible memory used for small updates (`UpdateSubresource`, D3D9 locks); the D3D11 context keeps a **256 KiB** local staging buffer for tiny uploads and goes to the allocator for larger ones **[doc]**.
- Initial data and big uploads go through `uploadBuffer`/`uploadImage` on the **transfer queue** when the resource is not in use (chapter 04), and since 2.6 resource initialisation runs on the asynchronous transfer queue whenever it can **[doc]**.
- 2.5 added **throttling**: once staging and discard memory allocated since the last submission exceeds the per-submission limit (48 MiB on 64-bit, 12 MiB on 32-bit), DXVK submits, and beyond 3× in flight it waits (4× from 3.2; *corrected 5 Dec 2026*, chain D14.41). It fixed out-of-memory crashes in 32-bit games and removed `d3d11.maxDynamicImageBufferSize` and `d3d11.maxImplicitDiscardSize`, at a CPU cost in a few games (Shadow Warrior 2 is named) **[doc]**.
- D3D9 since 3.0 uploads several buffer types on demand instead of placing them in VRAM, and limits memory in flight, which fixed address-space crashes in 32-bit D3D9 games and may help GTA IV on systems without resizable BAR (chapter 12) **[doc]**.

## 8. Shared resources and interop

- **Shared resources** (`D3D11_RESOURCE_MISC_SHARED*`, DXGI shared handles, keyed mutexes) use Win32 external memory/semaphore extensions plus D3DKMT handles (`kmtLocal`, `kmtGlobal` on allocations). Since 3.0 they work on **upstream Wine** without Proton patches (PR #5257); the old Proton-specific path remains for now. The wiki adds that with DXVK they cannot work on Windows at all, and that not every format guaranteed shareable by D3D11 is shareable on every driver **[doc]**.
- **Interop:** `ID3D11VkInteropDevice`/`IDXGIVkInteropDevice` give external code (dxvk-nvapi, OpenVR/OpenXR runtimes, vkd3d-proton for D3D11On12) the underlying `VkImage`/`VkBuffer`, layouts and queue lock. Imported Vulkan objects (`importBuffer`, `importImage`) are never renamed or relocated **[doc]**.

## 9. Reading the HUD's memory items

- `DXVK_HUD=memory` shows per-heap **allocated** vs **used** (allocated = chunks taken from the driver; used = bytes given to resources). A large gap means fragmentation or cache that defrag will eventually return **[doc]**.
- `DXVK_HUD=allocations` draws each chunk's page occupancy, which makes fragmentation and eviction visible **[doc]**.
- On D3D9, `memory` also shows the texture memory counter tracked for `GetAvailableTextureMem` **[doc]**.

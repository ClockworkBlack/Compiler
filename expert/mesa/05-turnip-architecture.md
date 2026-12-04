# Turnip's architecture: objects, kernel back ends, memory, submission, options and tracing

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you change how Turnip creates devices, allocates memory or submits work; you chase a device-lost, an out-of-memory or a per-application workaround; you add a drirc option, a `TU_DEBUG` flag or a tracepoint; you write code that must build for A6xx, A7xx and A8xx at once.
> **Read first:** [04, the Vulkan runtime](04-vulkan-runtime.md). Command streams and draw state are in [06](06-turnip-command-stream-and-state.md); tiling in [07](07-turnip-tiled-rendering.md); Android packaging in [15](15-turnip-on-android.md).
> **Covers:** `src/freedreno/vulkan/` (`tu_device.cc`, `tu_device.h`, `tu_knl.h`, `tu_knl.cc`, `tu_knl_kgsl.cc`, `tu_knl_drm_msm.cc`, `tu_knl_drm_virtio.cc`, `tu_queue.cc`, `tu_suballoc.cc`, `tu_util.cc`, `tu_drirc_gen.py`, `00-turnip-defaults.conf`, `tu_tracepoints.py`, `tu_perfetto.cc`, `tu_rmv.cc`, `meson.build`), `src/freedreno/common/freedreno_common.h`, `src/freedreno/common/freedreno_devices.py`, and the runtime and util files named in each section.

## 1. The model in one screen

Turnip is Mesa's Vulkan driver for Adreno A6xx, A7xx and A8xx. Every Turnip object embeds the shared runtime's base struct as its member `vk`, so the runtime (`src/vulkan/runtime/`) owns dispatch, queues, sync objects, the pipeline cache and command-buffer life, and Turnip fills in hooks.

```text
vkCreateInstance        tu_CreateInstance()        TU_DEBUG, drirc, perfetto
vkEnumeratePhysical...  tu_enumerate_devices()     KGSL first: /dev/kgsl-3d0
                        tu_physical_device_try_create()   then DRM: "msm", "virtio_gpu"
                        tu_physical_device_init()  fd_dev_info -> features, limits, memory types
vkCreateDevice          tu_CreateDevice()          per-generation dispatch table, knl->device_init,
                                                   queues, ir3 compiler, global BO, u_trace
vkAllocateMemory        tu_AllocateMemory()        -> tu_bo_init_new_explicit_iova() -> knl->bo_init
vkQueueSubmit2          vk_queue (runtime)         -> queue_submit() -> knl->submit_* -> ioctl
```

- One kernel back end per instance (`instance->knl`, a `struct tu_knl` from `tu_knl.h`). Android phones use KGSL (`tu_knl_kgsl.cc`): no DRM node, no VM_BIND, sync objects and timelines emulated in user space.
- Hardware facts come from `fd_dev_info` (`freedreno_devices.py`); the kernel adds its own (`has_set_iova`, `has_sparse`, `has_preemption`, UBWC, VA size).
- Most rendering code is compiled once per generation as `template <chip CHIP>`; `TU_GENX()` instantiates it and the device's dispatch table picks the generation once, at `vkCreateDevice`.
- Per-application behaviour is drirc (`00-turnip-defaults.conf`, options declared in `tu_drirc_gen.py`); developer behaviour is `TU_DEBUG` (`tu_util.cc`).
- The Fold 7's Adreno 830 (chip id 0x44050001, marked "# KGSL") is `CHIP.A8XX` in `freedreno_devices.py`, so every `CHIP >= A8XX` path applies to it.

## 2. Map

| File (in `src/freedreno/vulkan/` unless shown) | What lives there | Start at |
|---|---|---|
| `tu_device.cc` (182 KB) | Instance, physical device, device, memory allocation, extensions, features, properties, drirc loading | `tu_CreateDevice()`, `tu_physical_device_init()`, `get_device_extensions()`, `tu_get_properties()` |
| `tu_device.h` | `struct tu_physical_device`, `struct tu_device`, `struct tu6_global`, `struct tu_device_memory`, `TU_TESS`, `tu_bo_ib1_flags()` | the structs |
| `tu_knl.h`, `tu_knl.cc` | The back-end interface and the wrappers every caller uses | `struct tu_knl`, `tu_bo_init_new_explicit_iova()`, `tu_enumerate_devices()` |
| `tu_knl_kgsl.cc` (72 KB), `msm_kgsl.h` | KGSL back end; a copy of the KGSL user-space API | `tu_knl_kgsl_load()`, `kgsl_bo_init()`, `kgsl_queue_submit()` |
| `tu_knl_drm_msm.cc`, `tu_knl_drm.cc`, `tu_knl_drm.h` | msm DRM back end and the helpers it shares with virtio | `tu_knl_drm_msm_load()`, `msm_queue_submit()` |
| `tu_knl_drm_virtio.cc` | virtio-gpu native context (guest side, through libvdrm) | `tu_knl_drm_virtio_load()` |
| `tu_queue.cc`, `tu_queue.h` | Queues, `queue_submit()`, visibility-stream and concurrent-binning patchpoints | `tu_queue_init()`, `queue_submit()` |
| `tu_suballoc.cc` | Bump suballocator for small driver-internal allocations | `tu_suballoc_bo_alloc()` |
| `tu_util.h`, `tu_util.cc` | `TU_DEBUG` bits and strings, `TU_DEBUG_FILE`, `perf_debug()` | `tu_env_init()` |
| `tu_drirc_gen.py`, `00-turnip-defaults.conf` | drirc option declarations; per-engine and per-application settings | `declare_options()` |
| `tu_tracepoints.py`, `tu_perfetto.h`, `tu_perfetto.cc` | u_trace tracepoints, perfetto stages and queues | `begin_end_tp()`, `enum tu_stage_id` |
| `tu_rmv.cc`, `src/freedreno/vulkan/layers/tu_rmv_layer.cc` | Radeon Memory Visualizer traces | `tu_memory_trace_init()` |
| `tu_common.h` | `TU_GENX`, `TU_CALLX` | |
| `src/freedreno/common/freedreno_common.h` | `FD_GENX`, `FD_CALLX`, `chip_range` | |
| `src/freedreno/common/freedreno_devices.py` | Every GPU's `fd_dev_info` and prop groups | `add_gpus` calls |
| `meson.build` | Generated sources, back-end selection | `freedreno_kmds` |

Sizes for scale: about 69,000 lines of `.cc` and `.h`; the largest files are `tu_cmd_buffer.cc` (434 KB), `tu_clear_blit.cc` (252 KB), `tu_pipeline.cc` (206 KB), `tu_device.cc` (182 KB) and `tu_shader.cc` (159 KB). There were 1,142 commits to the directory from 2025-01-01 to the pin, 607 of them in 2026 [log].

## 3. Objects, and creating them

Each Turnip object starts with the runtime's base, and the handle casts go through it (`VK_DEFINE_HANDLE_CASTS(tu_device, vk.base, ...)` in `src/freedreno/vulkan/tu_device.h`).

| Turnip | Runtime base | Created by |
|---|---|---|
| `struct tu_instance` | `struct vk_instance` | `tu_CreateInstance()` |
| `struct tu_physical_device` | `struct vk_physical_device` | `tu_enumerate_devices()` or `tu_physical_device_try_create()`, then `tu_physical_device_init()` |
| `struct tu_device` | `struct vk_device` | `tu_CreateDevice()` |
| `struct tu_queue` | `struct vk_queue` | `tu_queue_init()` |
| `struct tu_cmd_buffer` | `struct vk_command_buffer` | `tu_create_cmd_buffer()`, through `tu_cmd_buffer_ops` (pools are the runtime's `vk_command_pool`) |
| `struct tu_device_memory` | `struct vk_device_memory` | `tu_AllocateMemory()` |

**Instance.** `tu_CreateInstance()` (`tu_device.cc`) calls `tu_env_init()` first, so `TU_DEBUG` is parsed before anything else. After `vk_instance_init` it installs three runtime hooks: `try_create_for_drm = tu_physical_device_try_create`, `enumerate = tu_enumerate_devices` and `destroy = tu_destroy_physical_device`. It then reads drirc (`tu_init_dri_options()`), which needs the application and engine names, and starts perfetto (`tu_perfetto_init()`).

**Enumeration order.** The runtime calls `enumerate` first and tries DRM only when it returns `VK_ERROR_INCOMPATIBLE_DRIVER` (`src/vulkan/runtime/vk_instance.c`, `enumerate_physical_devices_locked()`). `tu_enumerate_devices()` (`src/freedreno/vulkan/tu_knl.cc`) opens /dev/kgsl-3d0: ENOENT means "not KGSL" and falls through to DRM; any other error is `VK_ERROR_INITIALIZATION_FAILED`. A build without `TU_HAS_KGSL` always falls through. `tu_physical_device_try_create()` needs a render node and dispatches on the DRM driver name: "msm" to `tu_knl_drm_msm_load()`, "virtio_gpu" to `tu_knl_drm_virtio_load()`. `FD_FORCE_VTEST` forces the virtio path with no device node.

**Physical device** (`tu_physical_device_init()`, `tu_device.cc`), in order:
1. `fd_dev_name()` must know the GPU, or the result is `VK_ERROR_INCOMPATIBLE_DRIVER`. Only generations 6, 7 and 8 are accepted. The device name is "Turnip " plus the table's name ("Turnip Adreno (TM) 830"; a table name starting "FD" becomes "Turnip Adreno (TM) " plus the rest), with " (raytracing disabled)" appended when the GPU has a software fuse and the kernel says ray tracing is off.
2. Descriptor sets: one hardware set is reserved for dynamic offsets (`reserved_set_idx = usable_sets = max_sets - 1`) unless drirc `tu_dont_reserve_descriptor_set` is on. `max_sets` is 5 on A6xx and 8 from A7xx (`a6xx_base`, `a7xx_base` in `freedreno_devices.py`).
3. `tu_physical_device_compiler_options_init()`, then `tu_device_get_cache_uuid()`: a BLAKE3 of the build id (`TU_BUILD_ID_OVERRIDE` if the `tu-build-id` meson option set it, else `disk_cache_get_function_identifier()`), the low 32 bits of `chip_id` (the high bits are fuses "that don't affect compilation"), `uche_trap_base` and the `compiler_options` bitfield. Change any of these and every cached pipeline misses.
4. `expose_double_threadsize = supports_double_threadsize && !restrict_subgroup_size_64`; `has_cached_non_coherent_memory` needs a level-1 data cache and not 32-bit ARM (`DETECT_ARCH_ARM`; `7231eef6304` [log]).
5. Memory types, in this order: device-local + host-visible + coherent (uncached); cached-coherent if the kernel supports it; cached non-coherent; device-local only if drirc `tu_expose_device_local_only_memory_type` (hidden by default so vkd3d-proton sees a unified-memory device); then, after `non_lazy_type_count` is recorded, device-local + lazily-allocated if `has_lazy_bos`.
6. `vk_physical_device_init()`, `get_device_extensions()`, `tu_get_features()`, `tu_get_properties()`; sync types; queue families (one graphics family, plus a sparse family when `has_sparse`); `tu_wsi_init()`; the disk cache, named after the device and keyed by the cache UUID.

**Device** (`tu_CreateDevice()`, `tu_device.cc`), in order:
1. The dispatch table (section 11), `vk_device_init()`, then `tu_drm_device_init()`, which calls `knl->device_init`.
2. Runtime hooks: `tu_cmd_buffer_ops`, `check_status = tu_device_check_status`, timestamps; later `cmd_dispatch_unaligned`, `write_buffer_cp`, `flush_buffer_write_cp`, `cmd_fill_buffer_addr`.
3. Locks: `bo_mutex`, `pipeline_mutex`, `event_mutex`, `trace_mutex`, `submit_mutex` and others, plus the rwlocks `dma_bo_lock` and `vm_bind_fence_lock`.
4. With `has_set_iova`, a user-space VMA heap over `va_start`/`va_size` (`util_vma_heap_init()`). `vk_device_set_drm_fd()` is called on DRM only.
5. Queues (section 6). A HIGH-priority queue also turns off the autotuner's preemption optimisation.
6. `vk_meta_device_init()`, then the ir3 compiler (`ir3_compiler_create()` with `push_ubo_with_preamble`, `shared_push_consts = !TU_DEBUG(PUSH_CONSTS_PER_STAGE)`, `lower_draw_id = chip >= A8XX`, and others).
7. VSC pitches: draw 0x1000 and primitive 0x4000, each plus `VSC_PAD` (0x40); `TU_DEBUG=gmem_warmup` starts them at 0x4000 and 0x80000.
8. Suballocators: `pipeline_suballoc` (128 KiB, GPU read-only), `kgsl_profiling_suballoc` (128 KiB, KGSL only), `event_suballoc` (one page), `vis_stream_suballocator` (one page, with `tu_bo_ib1_flags()`).
9. `global_bo`, one mapped `struct tu6_global` that the command streams address through `global_iova()`: built-in border colours, the predicate words, flush addresses, the indirect-dispatch scratch, fences for the autotuner and dynamic rendering, breadcrumbs, the virtio user-space fence, preemption-latency words.
10. Clear and blit shaders, empty shaders, border colours, `tu_init_dynamic_rendering()`, the in-memory pipeline cache, `sub_cs` (a sub-stream "device sub cs"), one sub-stream `perfcntrs_pass_cs` holding 32 three-dword pass entries (only when `performanceCounterQueryPools` is enabled), the autotuner, `tu_init_bin_preamble()`.
11. `use_lrz = !TU_DEBUG_START(NOLRZ)`; u_trace (`u_trace_context_init()` with `TU_CALLX(device, tu_trace_record_ts)`); breadcrumbs; the RD dump output if `FD_RD_DUMP` asks.

**Why the order matters.** The dispatch table must exist before `vk_device_init()`; `knl->device_init` must run before any BO; the global BO and the suballocators must exist before the first internal command stream. When you add a device-wide object, put it after everything it allocates from and add its teardown to `tu_DestroyDevice()` in the reverse order.

## 4. The kernel back ends

`struct tu_knl` (`src/freedreno/vulkan/tu_knl.h`) is a table of function pointers: device (`device_init`, `device_finish`, `device_get_gpu_timestamp`, `device_get_calibrated_timestamps`, `device_get_suspend_count`, `device_check_status`, `device_trace_submission_complete`), queues (`submitqueue_new`, `submitqueue_close`), BOs (`bo_init`, `bo_init_dmabuf`, `bo_export_dmabuf`, `bo_map`, `bo_allow_dump`, `bo_finish`, `bo_set_metadata`, `bo_get_metadata`), submission (`submit_create`, `submit_finish`, `submit_add_entries`, `submit_add_bind`, `queue_submit`, `queue_wait_fence`), sparse (`sparse_vma_init`, `sparse_vma_finish`), and `device_entrypoints`. `bo_alloc_lazy` is declared and set by no back end; `device_entrypoints` is set by none either. Call the wrappers in `tu_knl.cc`, not the table: they hold the policy (section 5).

| | KGSL (`tu_knl_kgsl.cc`) | msm (`tu_knl_drm_msm.cc`) | virtio (`tu_knl_drm_virtio.cc`) |
|---|---|---|---|
| Found by | /dev/kgsl-3d0 | DRM render node, driver "msm", 1.x with minor ≥ 6 | DRM driver "virtio_gpu", wire format 2, host minor ≥ 9 |
| GPU address chosen by | the kernel, except capture-replay BOs (CPU address = GPU address) | user space when VM_BIND or set-iova is available | user space |
| BOs passed on submit | none (no residency list) | every BO on the device, without VM_BIND | every BO on the device (`submit_bo_list`) |
| Sync object | `vk_kgsl_sync_type` (timestamps and sync files) + emulated timeline | DRM syncobj; timelines native only with kernel support | DRM syncobj + user-space fence in `tu6_global` |
| Sparse, lazy memory | virtual BOs (`KGSL_MEMFLAGS_VBO`, `IOCTL_KGSL_GPUMEM_BIND_RANGES`) | sparse with VM_BIND; lazy with a user-space address space | lazy yes, sparse no |
| Fault detection | `KGSL_PROP_GPU_RESET_STAT` per queue | `MSM_PARAM_FAULTS` count | fault count (`query_faults()`) |
| Priorities | one level (`submitqueue_priority_count = 1`) | `MSM_PARAM_PRIORITIES` | ring index = priority + 1 |
| `EXT_physical_device_drm` | no | yes | yes |

### KGSL in depth

Loading (`tu_knl_kgsl_load()`):
- `KHR_display` on KGSL fails at once ("I can't KHR_display").
- External memory needs a dma-buf source: "/dev/dma_heap/system", else ION (legacy or new, told apart by probing `ION_IOC_FREE`), else a warning that `VK_KHR_external_memory_fd` will not work.
- Required properties: `KGSL_PROP_DEVICE_INFO`, `KGSL_PROP_UCHE_GMEM_VADDR`, `KGSL_PROP_HIGHEST_BANK_BIT`, `KGSL_PROP_UBWC_MODE`. `KGSL_PROP_UCHE_TRAP_BASE` falls back to 0x1fffffffff000. `TU_GMEM` overrides the GMEM size.
- `has_raytracing` from `KGSL_PROP_IS_RAYTRACING_ENABLED`; `has_gpu_timestamp` if `IOCTL_KGSL_READ_CALIBRATED_TIMESTAMPS` works.
- `has_set_iova` if `KGSL_MEMFLAGS_USE_CPU_MAP` allocations work; `has_sparse`, `has_sparse_prr` and `has_lazy_bos` if virtual BOs work; cached-coherent memory if `KGSL_MEMFLAGS_IOCOHERENT` with write-back caching works (`7395ae7494d` fixed the probe wrongly passing on a610 and a619-holi [log]).
- `va_size` from `KGSL_PROP_GPU_VA64_SIZE`; when that property is missing but virtual BOs work (the comment names 5.10 on A725), 0x4000000000 (256 GiB), else 0. `va_start` is a fake 0x100000000, because Turnip does not manage KGSL addresses. `has_preemption` is true; `is_perf_cntr_selectable` is false, so `VK_KHR_performance_query` is never exposed on KGSL.
- UBWC mode to swizzle: 1.0 gives 0x7 with 4 channels; 2.0 and 3.0 give 0x6 with 4; 4.0 to 6.0 give 0x6 with 8. GPU ids 635, 663 and 680 force 8 channels, and 663 uses swizzle 0x4.

Contexts. `kgsl_submitqueue_new()` creates one KGSL draw context per Vulkan queue and passes no priority:

```c src=src/freedreno/vulkan/tu_knl_kgsl.cc
   struct kgsl_drawctxt_create req = {
      .flags = KGSL_CONTEXT_SAVE_GMEM |
              KGSL_CONTEXT_NO_GMEM_ALLOC |
              KGSL_CONTEXT_PREAMBLE,
   };
```

BOs (`kgsl_bo_init()`):
- SHAREABLE (exportable) BOs come from the dma-buf heap or ION and are imported; they cannot take a fixed address (`VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS`).
- Cached memory is `KGSL_CACHEMODE_WRITEBACK`, plus `KGSL_MEMFLAGS_IOCOHERENT` when coherent; anything else is write-combined.
- GPU_READ_ONLY maps to `KGSL_MEMFLAGS_GPUREADONLY`; REPLAYABLE to `KGSL_MEMFLAGS_USE_CPU_MAP`; NO_32B_ROLLOVER to `KGSL_MEMFLAGS_FORCE_32BIT`, which puts the whole BO in the first 4 GiB because KGSL has no "do not straddle" flag.
- Flags wider than 32 bits must use `IOCTL_KGSL_GPUOBJ_ALLOC` plus `IOCTL_KGSL_GPUOBJ_INFO`, because `IOCTL_KGSL_GPUMEM_ALLOC_ID` has a 32-bit flags field and silently drops the rest.
- REPLAYABLE BOs are mapped by `kgsl_bo_user_map()` at the address the client asked for, with `MAP_FIXED_NOREPLACE`, and the GPU address is the CPU address. They are `never_unmap`. `MAP_FIXED_NOREPLACE` makes KGSL flush its deferred frees on overlap; without it a replayed address was silently moved (`a1e9f888421` [log]).
- Lazy memory reserves a virtual BO and binds pages with `IOCTL_KGSL_GPUMEM_BIND_RANGES` on first use (`kgsl_sparse_vma_map()`).

Sync objects (`struct kgsl_syncobj`, `vk_kgsl_sync_type`):
- States: `KGSL_SYNCOBJ_STATE_UNSIGNALED`, `KGSL_SYNCOBJ_STATE_SIGNALED`, `KGSL_SYNCOBJ_STATE_TS` (a context and timestamp) and `KGSL_SYNCOBJ_STATE_FD` (a sync file).
- `timestamp_cmp()` compares with a signed 32-bit difference, so it assumes two live timestamps are less than 2^31 apart.
- `kgsl_syncobj_merge()` keeps the larger timestamp when both are on one context; anything else becomes sync-file fds joined with `sync_merge()` (`1da50a1b940` fixed both cases [log]).
- A wait on an unsignalled object first waits on the device's `timeline_cond` until a submit gives it a value. This is how Turnip gets wait-before-signal without kernel support.
- `wait_timestamp_safe()` recomputes the timeout on every retry and, for a zero timeout, polls with `IOCTL_KGSL_CMDSTREAM_READTIMESTAMP_CTXTID` instead of waiting: KGSL treats a zero wait timeout as "forever", which once caused GPU under-use (`e984ef294ea` [log]).
- `kgsl_timestamp_error()`: `ETIMEDOUT` is `VK_TIMEOUT`; `EDEADLK`, `EPROTO` (faulted since the last check) and `ENOENT` (context detached) mark the device lost.

Submission (`kgsl_queue_submit()`):
- An empty submit makes no ioctl. Its signal objects get the merged waits plus the queue's last timestamp, because KGSL does not advance a context's timeline for an empty submit.
- Otherwise all waits are merged with `kgsl_syncobj_merge()` into one object, which becomes at most one syncpoint (`KGSL_CMD_SYNCPOINT_TYPE_TIMESTAMP` or `KGSL_CMD_SYNCPOINT_TYPE_FENCE`; none if it is already signalled), and `IOCTL_KGSL_GPU_COMMAND` is called with `KGSL_CMDBATCH_SUBMIT_IB_LIST` and one `KGSL_CMDLIST_IB` object per command-stream entry. The kernel returns the timestamp that signal objects take.
- When u_trace is on, a profiling buffer from `kgsl_profiling_suballoc` is attached with `KGSL_CMDBATCH_PROFILING`; `kgsl_device_trace_submission_complete()` turns it into CPU-clock corrections (a 100 µs drift guard, an offset when GPU time goes backwards, clock re-syncs at most every 30 ms).
- Sparse binds are one `IOCTL_KGSL_GPU_AUX_COMMAND` per bind; only the first carries the waits.
- An ioctl failure marks the device lost ("submit failed: %s").

Device status. `kgsl_device_check_status()` reads `KGSL_PROP_GPU_RESET_STAT` for each queue that has its own context. Anything but `KGSL_CTX_STAT_NO_ERROR` or `KGSL_CTX_STAT_INNOCENT_CONTEXT_RESET_EXT` is "GPU faulted or hung"; an innocent reset (another context hung the GPU) does not lose the device. The suspend count is always 0.

What KGSL cannot do that msm can: choose GPU addresses for ordinary BOs (only capture-replay BOs, through SVM); avoid a 4 GiB straddle without forcing the BO into the low 4 GiB; queue priorities; perf-counter selection from user space; `VK_EXT_physical_device_drm`; `VK_KHR_display`.

### msm and virtio, briefly

msm (`tu_knl_drm_msm.cc`): `msm_device_init()` opens a new fd per `VkDevice`, so each device has its own address space; with VM_BIND (`MSM_PARAM_EN_VM_BIND`) it also creates a VM_BIND queue, and `has_sparse` follows VM_BIND. Graphics queues on A7xx and later get `MSM_SUBMITQUEUE_ALLOW_PREEMPT` when preemption works. Without VM_BIND, every BO is on a device-wide list (`submit_bo_list`, grown by 64 under `bo_mutex`) and `msm_queue_submit()` passes the whole list on each `DRM_IOCTL_MSM_GEM_SUBMIT`, adding `MSM_SUBMIT_NO_IMPLICIT` when no BO needs implicit sync. VM_BIND operations are sorted (`compare_binds()`) so the kernel's page-table estimate stays small; on `ENOMEM` they are retried one at a time after a CPU wait. Faults: `msm_device_check_status()` compares `MSM_PARAM_FAULTS` with the count read at device creation. `TU_DEBUG=comm` sets kernel debug info.

virtio (`tu_knl_drm_virtio.cc`, name "virtgpu"): `TU_NO_VIRTIO` turns it off so venus can take the device; a failed connection is silent unless `TU_DEBUG=startup`. Each submit adds a 5-dword command stream that writes `userspace_fence` in the global BO, and `tu_wait_fence()` reads that memory before it asks the host.

## 5. Buffer objects and memory

`struct tu_bo` (`src/freedreno/vulkan/tu_knl.h`) holds the GEM handle (or KGSL id), size, `iova`, CPU `map`, a refcount, its indexes in the submit and dump lists, `shared_fd` (KGSL), and the bits `implicit_sync`, `never_unmap`, `cached_non_coherent` and `lazy`. On KGSL a handle is per import, so `unique_id` may come from the dma-buf's inode.

Allocation flags (`enum tu_bo_alloc_flags`):

| Flag | Meaning |
|---|---|
| `TU_BO_ALLOC_ALLOW_DUMP` | Include in RD dumps; on msm and virtio also tag it `MSM_SUBMIT_BO_DUMP` for the kernel |
| `TU_BO_ALLOC_GPU_READ_ONLY` | The GPU only reads it (command streams, shaders) |
| `TU_BO_ALLOC_REPLAYABLE` | Capture-replay: the address must be reproducible; allocated from the top of the VMA heap on msm |
| `TU_BO_ALLOC_INTERNAL_RESOURCE` | Driver-internal: reported to RMV as an internal resource with its name |
| `TU_BO_ALLOC_DMABUF`, `TU_BO_ALLOC_SHAREABLE` | Imported or exportable |
| `TU_BO_ALLOC_IMPLICIT_SYNC` | WSI buffer that needs implicit sync |
| `TU_BO_ALLOC_NO_32B_ROLLOVER` | Must not straddle a 4 GiB boundary (msm: `nospan_shift = 32`; KGSL: low 4 GiB) |

**The wrappers** (`tu_knl.cc`). `tu_bo_init_new_explicit_iova()` rounds the size to a page; swaps an uncached request for the cached-coherent type when drirc `tu_override_uncached_as_cache_coherent` set `preferred_uncached_as_cached_index`; marks `cached_non_coherent` for cached memory without the coherent bit; sets `dump` from ALLOW_DUMP; and defaults `unique_id` to the handle. `tu_bo_init_new()` (`tu_knl.h`), used for internal BOs, asks for device-local, host-visible, coherent (uncached) memory; `tu_bo_init_new_cached()` (`tu_device.h`) adds `VK_MEMORY_PROPERTY_HOST_CACHED_BIT` when `has_cached_coherent_memory`. `tu_bo_map()` refuses to remap a BO at a different address. `tu_bo_unmap()` skips `never_unmap` BOs, and with `reserve` replaces the mapping with a `PROT_NONE` `MAP_FIXED` one so the address range stays reserved. `tu_bo_sync_cache()` cleans or invalidates the CPU cache for cached non-coherent memory.

**IB1 BOs and the 4 GiB rollover.** All known CP firmware fails to carry into the high 32 bits when it restores IB1 prefetch state after preemption, so an IB1 that straddles a 4 GiB boundary can be fetched from the wrong address (`118ec7f45b1` [log]). Only BOs that may be IB1s get the flag:

```c src=src/freedreno/vulkan/tu_device.h
   /* All known firmwares have a bug where preemption can cause the wrong IB
    * contents to be fetched if there is 32B rollover (i.e. the IB crosses a
    * 4GB boundary). Avoid rollover here to workaround it.
    *
    * Only relevant for IB1, setting for other buffers may cause issues on
    * A8XX / KGSL for some unknown reason.
    */
   return TU_BO_ALLOC_NO_32B_ROLLOVER;
```

The IB1 users are the command buffer's `cs`, the autotuner's fence stream (`tu_autotune.cc`), the u_trace timestamp-copy stream (`tu_device.cc`), `perfcntrs_pass_cs` and the visibility-stream suballocator. From `118ec7f45b1` (landed 25 Aug 2026) until `cc656a6ce1e` (landed 12 Nov 2026), the flag was set on all `tu_cs` BOs, including shader-read data. On KGSL it had no effect in that window: `KGSL_MEMFLAGS_FORCE_32BIT` is bit 32 and was dropped by the 32-bit flags field until `df911094d36`, which landed in the same merge request as `cc656a6ce1e`. `cc656a6ce1e` narrows the flag to IB1 BOs because, once it works on KGSL, shader-read data in the low 4 GiB "breaks rendering and compute" on A8xx [log]. So builds from that window ran on KGSL without the rollover workaround, rather than with a broken one ([15](15-turnip-on-android.md)).

**Suballocator** (`src/freedreno/vulkan/tu_suballoc.cc`). A bump allocator over a current BO, with one recycled BO kept for reuse; each suballocation holds a reference on its BO. It exists because BOs are page-granular, and because on DRM without VM_BIND every BO is validated on every submit, so fewer BOs is cheaper. It has no lock: each user holds its own (`pipeline_mutex` for `pipeline_suballoc`, and so on).

**Heap and budget** (`tu_device.cc`). There is one heap. `tu_get_system_heap_size()` takes `os_get_gpu_heap_size()` with drirc `heap_memory_percent`: 0 means the heuristic in `os_gpu_heap_size_calculate()` (`src/util/os_misc.h`), which is 25% of RAM up to 1 GiB, 50% up to 4 GiB, else 75%, rounded down to a MiB, then capped at `va_size` when that is known. On KGSL `tu_knl_kgsl_load()` computes the heap before it reads `va_size`, so there the cap does not apply; msm and virtio compute it afterwards. The reported budget is `min(heap, 0.9 × MemAvailable + used)`, rounded down to a MiB (`tu_get_budget_memory()`, `vk_physical_device_heap_budget()`). [inferred] With the Fold 7's MemTotal of 15,103 MiB ([F7], `research/STATE.md`) the heap is about 11,327 MiB, if the total the util code reads equals MemTotal.

Usage is a process-wide counter in the runtime (`vk_memory_budget_acquire()` keyed by the render node's device number; on KGSL the key is 0). `tu_AllocateMemory()` fails with `VK_ERROR_OUT_OF_DEVICE_MEMORY` when usage already exceeds the heap, and `tu_add_to_heap()` frees the new BO and fails ("Out of heap memory") when adding it would. This moved to the runtime on 23 Nov 2026 (`a5b7ecdf797`, with `515a6b045b3`) [log].

**`tu_AllocateMemory()`**: size 0 returns `VK_NULL_HANDLE`; an fd import closes the fd on success; an export sets SHAREABLE; WSI memory sets IMPLICIT_SYNC; opaque capture addresses set REPLAYABLE; the BO is named "vkAlloc(%ldkb)". A lazily-allocated type only reserves address space (`tu_sparse_vma_init()`); `tu_allocate_lazy_memory()` backs it once, under `lazy_mutex`, when a render pass needs the attachment in system memory (`tu_allocate_transient_attachments()`).

**Dumping and statistics.** `tu_dump_bo_init()` and `tu_dump_bo_del()` keep the dump list when `FD_RD_DUMP` is on; `TU_DEBUG=bos` prints per-name BO statistics after each submit (`tu_debug_bos_print_stats()`).

## 6. Queue submission, end to end

1. `vkQueueSubmit2` lands in the runtime (`src/vulkan/runtime/vk_queue.c`), which resolves waits and calls `queue->driver_submit`: `queue_submit()` for graphics queues, `queue_submit_sparse()` for the sparse family (`tu_queue_init()`, `src/freedreno/vulkan/tu_queue.cc`).
2. The runtime picks a submit mode from the sync types (`get_timeline_mode()` in `src/vulkan/runtime/vk_device.c`). An emulated timeline (`vk_sync_timeline`, as on KGSL) gives `VK_QUEUE_SUBMIT_MODE_DEFERRED`: a submit whose waits are not yet satisfied stays on the queue until a later `vk_queue_flush()`. Native timelines with wait-before-signal give immediate mode. A DRM syncobj timeline (msm from kernel 6.15) lacks `VK_SYNC_FEATURE_WAIT_BEFORE_SIGNAL`, so it gets the assisted mode: `VK_QUEUE_SUBMIT_MODE_THREADED_ON_DEMAND`, or what `MESA_VK_ENABLE_SUBMIT_THREAD` asks for. Turnip never calls `vk_device_enable_threaded_submit()`.
3. `queue_submit()`: reads the performance-query pass; locks `submit_mutex`; `tu_insert_dynamic_cmdbufs()` adds internal command buffers that stitch suspended and resumed dynamic render passes together; creates the back-end submit; `resolve_vis_stream_patchpoints()` and `resolve_cb_control_patchpoints()`; adds, per command buffer, the perf-pass stream, its `cs` entries and its timestamp-copy stream; tells the autotuner; writes RD dump sections; calls the back end; prints BO statistics; flushes u_trace; unlocks and broadcasts `timeline_cond`.
4. The back end turns the entries into one kernel submit (section 4).

**Patchpoints.** Visibility streams (the binning output) live in one device-wide BO that only grows; the CPU writes their addresses into command-stream memory at submit time. A command buffer recorded with `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT` may be in flight twice, so its patchpoints are written by the GPU instead (`CP_MEM_WRITE` from a pooled stream). More than one stream is used only with concurrent binning on A7xx and later, up to `TU_MAX_VIS_STREAMS`; the code notes that a `BV_BR_OFFSET` of 0 can hang. The tiling side is in [07](07-turnip-tiled-rendering.md).

**Priorities.** `tu_get_submitqueue_priority()` maps Vulkan's global priority onto the kernel's range, where 0 is the highest:

```c src=src/freedreno/vulkan/tu_queue.cc
   /* drm/msm requires a priority of 0 */
   if (type == TU_QUEUE_SPARSE)
      return 0;
```

LOW, MEDIUM, HIGH and REALTIME become 3, 2, 1 and 0, scaled by `DIV_ROUND_UP((count - 1) * priority, 3)`. The default is MEDIUM, or HIGH with `TU_DEBUG=hiprio`. [inferred] On KGSL the count is 1, so every queue gets 0, and the draw context ignores it anyway.

**Emulated second queue.** drirc `tu_emulate_second_queue` (set for the "android framework" engine) exposes two queues in the first graphics family; the second calls `vk_queue_set_emulated()` and shares the first's kernel context (`57c69c99123` [log]).

**Device lost.** Each back end calls `vk_device_set_lost()` when a submit ioctl fails or a fault is seen. The runtime calls `check_status` (`tu_device_check_status()`, then `knl->device_check_status`) after fence waits, semaphore waits and queue-idle waits (`vk_device_check_status()` in `src/vulkan/runtime/vk_device.h`), so a hang is reported at the next wait, not at the submit. The log lines to search for are "GPU faulted or hung", "submit failed" and "KGSL timestamp wait failed".

## 7. Features and properties

Filled in `get_device_extensions()`, `tu_get_features()` and `tu_get_properties()` (`src/freedreno/vulkan/tu_device.cc`), from `fd_dev_info` props and from the back end's probes.

- `apiVersion` is 1.4 (`TU_API_VERSION`) on A7xx and later, 1.3 on A6xx. `vendorID` is 0x5143 unless drirc `force_vk_vendor`; `deviceID` is the chip id; `force_vk_devicename` replaces the name (`e0e8e7013b7` [log]).
- `timestampPeriod` is 1e9 / 19,200,000, about 52.08 ns per tick (`ALWAYS_ON_FREQUENCY`, 19.2 MHz).
- Limits worth knowing: `maxUniformBufferRange` 0x10000; `minUniformBufferOffsetAlignment` 64; `minStorageBufferOffsetAlignment` 4; `maxPushConstantsSize` 256; `maxPushDescriptors` 32; `maxBoundDescriptorSets` = `usable_sets`; `nonCoherentAtomSize` 64; `sparseAddressSpaceSize` = `va_size`.

Conditional extensions and the reason:

| Extension | Condition |
|---|---|
| `KHR_acceleration_structure`, `KHR_ray_query`, `KHR_ray_tracing_maintenance1` (no ray-tracing pipelines) | `has_ray_intersection` and (no software fuse, or the kernel says ray tracing is on) |
| `KHR_calibrated_timestamps` | `has_persistent_counter` and the back end can read GPU timestamps |
| `KHR_performance_query` | `TU_DEBUG=perfc` or `perfcraw`, and selectable counters (never on KGSL) |
| `EXT_physical_device_drm` | not KGSL |
| `EXT_shader_subgroup_ballot` | `has_getfiberid` and a subgroup size of 64 or less (`6f033320547` [log]) |
| `EXT_conservative_rasterization` | A7xx and later |
| `ANDROID_native_buffer`, `ANDROID_external_memory_android_hardware_buffer` | a gralloc is loaded (`vk_android_get_ugralloc()`) |
| `VALVE_buffer_device_address_allocation_alignment` | `has_iova_align` |
| `KHR_line_rasterization` | not A702 |

Sparse binding and residency follow `has_sparse` and `has_sparse_prr`; `bufferDeviceAddressCaptureReplay` needs `has_set_iova`. `shaderDenormPreserveFloat32` follows drirc `tu_enable_softfloat32`. Not exposed at the pin: `EXT_shader_object`, `EXT_mesh_shader`, device-generated commands.

**On the Adreno 830.** Its props are `a7xx_base`, `a7xx_gen3`, `a8xx_base`, `a8xx_gen1` and `a8xx_vpc_cache_lg`: 12 MiB of GMEM, 6 CCUs, 3 slices, tile alignment 96 × 32. `a8xx_base` sets `supports_double_threadsize = False`, a texel-buffer limit of 2^29 − 1 elements and a storage-buffer limit of 2^31 − 1 bytes. [inferred] So the subgroup size is 64, `EXT_shader_subgroup_ballot` is exposed, and the drirc options `tu_enable_texel_buffer_emulation` and `tu_enable_ssbo_emulation` change nothing there, because emulation is only set up when the hardware limit is below the D3D12 value. Ray tracing depends on the kernel's fuse report, and calibrated timestamps on the KGSL probe. `FD_DEV_FEATURES` can override props for experiments.

## 8. drirc: per-application options

Declared in `src/freedreno/vulkan/tu_drirc_gen.py` (`declare_options()`), which `meson.build` runs with `--validate` pointing at `00-turnip-defaults.conf`: the build fails if the conf names an undeclared option (`drirc_validate()` in `src/util/drirc_gen.py`). The generated header gives `struct turnip_drirc` with sections `debug`, `misc` and `perf`, read once per instance in `tu_init_dri_options()` (driver "turnip", application and engine names and versions from `VkApplicationInfo`; `TU_DEBUG=startup` logs every non-default value). The conf lived in `src/util/` until May 2026 (`97391328a38`, `83ea9274328`) [log].

Matching (`src/util/xmlconfig.c`): `engine_name_match` and `application_name_match` are POSIX extended regular expressions, unanchored unless they use `^` and `$`, tested against `pEngineName` and `pApplicationName`; `executable` tests the process name; `engine_versions` and `application_versions` take ranges like `0:8400896`.

Every option at the pin (defaults false or 0 unless shown):

| Option (section) | What it changes | Used in |
|---|---|---|
| `tu_dont_care_as_load` (debug) | Treat `LOAD_OP_DONT_CARE` as `LOAD_OP_LOAD` | `tu_pass.cc` |
| `force_vk_vendor`, `force_vk_devicename` (debug) | Fake `vendorID` (−1 to 2^31 − 1) or `deviceName` | `tu_device.cc` |
| `vk_wsi_force_bgra8_unorm_first`, `vk_wsi_force_swapchain_to_current_extent`, `vk_wsi_disable_unordered_submits`, `vk_x11_ignore_suboptimal`, `vk_x11_dedicated_event_connection` (debug) | Common WSI workarounds | WSI |
| `disable_conservative_lrz` (misc; no `tu_` prefix) | Stop invalidating LRZ on blend + depth-write draws | `tu_lrz.cc` |
| `tu_dont_reserve_descriptor_set` | Give the reserved hardware set back to the application; dynamic offsets stop working | `tu_device.cc` |
| `tu_allow_oob_indirect_ubo_loads` | Do not lower indirectly indexed UBOs to constants, so out-of-bounds reads return real data | `tu_device.cc` (compiler options) |
| `tu_enable_d24s8_border_color_workaround` | Disable UBWC on sampled D24S8 when `customBorderColorWithoutFormat` is on | `tu_device.cc` |
| `tu_enable_fast_border_color_for_undefined_formats` | Use the fast border-colour hardware for `VK_FORMAT_UNDEFINED` samplers | `tu_sampler.cc` |
| `tu_use_tex_coord_round_nearest_even_mode` | D3D rounding of texture coordinates | `tu_cmd_buffer.cc` |
| `tu_ignore_frag_depth_direction` | Ignore the declared `gl_FragDepth` direction for LRZ | `tu_lrz.cc` |
| `tu_enable_softfloat32` | Software fp32 denormals (D3D12 SM 6.2); slow | `tu_device.cc` |
| `tu_emulate_alpha_to_coverage` | Alpha-to-coverage in the shader | `tu_pipeline.cc` |
| `tu_override_uncached_as_cache_coherent` | Serve uncached requests from cached-coherent memory ("only useful under x86 emulation") | `tu_device.cc` (the swap itself is in `tu_knl.cc`) |
| `tu_expose_device_local_only_memory_type` | Add a non-host-visible type | `tu_device.cc` |
| `tu_restrict_subgroup_size_64` | No subgroup size 128 | `tu_device.cc` |
| `tu_emulate_second_queue` | Second graphics queue sharing the first | `tu_device.cc` |
| `tu_override_graphics_shader_version`, `tu_override_compute_shader_version` (0–255) | Force recompiles when `TU_BUILD_ID_OVERRIDE` pins the cache | `tu_pipeline.cc` |
| `tu_enable_texel_buffer_emulation`, `tu_enable_ssbo_emulation` | Raise those limits to D3D12 sizes where the hardware is smaller | `tu_device.cc` |
| `tu_disable_conservative_fdm_binning` | No conservative rasterisation while binning with a fragment density map | `tu_pipeline.cc`, `tu_cmd_buffer.cc` |
| `heap_memory_percent` (misc, float) | Heap size as a fraction **0.0–1.0** of RAM, despite the name; 0 = heuristic | `tu_device.cc` |
| `tu_allow_concurrent_binning` (perf) | Concurrent binning on A7xx and later; off because it "regresses performance on desktop games". `TU_DEBUG=nocb` and `forcecb` override it | `tu_cmd_buffer.cc`, `tu_device.cc`, `tu_queue.cc` |
| `tu_independent_icache_miss` (perf) | A750: waves take instruction-cache misses independently | `tu_cmd_buffer.cc` |
| `tu_autotune_algorithm` (perf, string) | Autotuner preference, such as `prefer_sysmem` or `prefer_gmem` | `tu_autotune.cc` |
| `adaptive_sync` (true), `vk_x11_override_min_image_count`, `vk_x11_strict_image_count`, `vk_x11_ensure_min_image_count`, `vk_google_display_timing` (perf) | Common WSI options | WSI |

What `00-turnip-defaults.conf` sets, by engine: DXVK up to 2.3.0 (`engine_versions` `0:8400896`) gets `tu_allow_oob_indirect_ubo_loads`. "DXVK|vkd3d" gets fast border colours, round-to-nearest-even coordinates, alpha-to-coverage emulation and `tu_autotune_algorithm` `prefer_sysmem` ("DX games almost always tend to prefer SYSMEM over GMEM"). vkd3d alone adds softfloat32 and `tu_dont_reserve_descriptor_set`, and SSBO emulation for the Unreal Engine 5 application-version range (100000001 to 100000002). ANGLE gets the D24S8 workaround; "android framework" the second queue; Kex Engine DONT_CARE-as-LOAD; Clausewitz the out-of-bounds UBO loads. About fifteen named applications follow, for example Red Dead Redemption 2's native Vulkan renderer with the device-local-only type. [inferred] So a D3D11 game through DXVK and a D3D12 game through vkd3d-proton on the Fold 7 both run with `prefer_sysmem` unless an application entry overrides it.

## 9. `TU_DEBUG` and the other variables

`TU_DEBUG` is a comma list parsed by `tu_env_init()` (`src/freedreno/vulkan/tu_util.cc`). `TU_DEBUG(name)` reads the current flags, which `TU_DEBUG_FILE` can change while the program runs (the file is watched with `os_file_notifier_create()`); `TU_DEBUG_START(name)` reads only the flags at start. Only the flags in `tu_runtime_debug_flags` change at run time; a runtime flag also set in `TU_DEBUG` is pinned and a warning says so. On Android, `os_get_option()` falls back from the environment to the properties `debug.mesa.tu.debug` and `vendor.mesa.tu.debug` (`os_get_android_option()` in `src/util/os_misc.c`; an unprefixed name is also tried below API 33).

| String | Effect | Release-safe? |
|---|---|---|
| `startup` | Log probing, chosen back end, non-default drirc options | yes |
| `nir` | Print NIR as shaders compile | yes, slow |
| `nobin`, `forcebin` | No hardware binning / binning even with two tiles or fewer, splitting the frame to get two tiles each way | yes (A/B tests) |
| `sysmem`, `gmem` | Force system-memory or tiled rendering; the reason is recorded in `force_render_mode_reason` | yes (A/B tests) |
| `noubwc` | No UBWC compression | yes, costs bandwidth |
| `nomultipos` | Compiler option `no_multi_pos` | yes |
| `nolrz`, `nolrzfc` | No LRZ / no LRZ fast clear. `nolrz` at start also sets `use_lrz` false | yes |
| `perf` | `perf_debug()` messages | yes |
| `perfc`, `perfcraw` | Expose `VK_KHR_performance_query` (not on KGSL); `perfcraw` reports raw counters | yes |
| `flushall`, `syncdraw` | Before every draw (`tu6_draw_common()`) and dispatch (`tu_dispatch()`), `tu6_emit_flushes()` adds a clean and invalidate of all caches / a wait for memory writes, idle and the ME | yes, very slow; the first test for a missing barrier |
| `push_consts_per_stage` | Per-stage push constants instead of shared | yes |
| `rast_order` | Force rasterisation-order attachment access | yes |
| `unaligned_store` | Always take the unaligned GMEM store path ("incredibly rare in CTS, we have to force it to test") | yes |
| `layout` | Print image layouts | yes |
| `log_skip_gmem_ops` | Count and log GMEM loads and stores that were skipped | yes |
| `dynamic` | Legacy render passes and framebuffers go through the runtime's dynamic-rendering emulation (`vk_common_CreateRenderPass2()`) | testing |
| `bos` | BO statistics after each submit | yes |
| `3d_load` | Load attachments into GMEM with draws (the 3D path) instead of the blitter | yes |
| `fdm`, `nofdm`, `fdmoffset` | Fragment density map testing: `fdm` marks render passes as FDM passes when nothing forbids it, `nofdm` disables FDM, `fdmoffset` with `fdm` adds offsets | testing |
| `rd` | Same as `FD_RD_DUMP=enable` | dumps every BO; large |
| `hiprio` | Default queue priority HIGH; on KGSL only the autotuner notices (section 6) | yes |
| `noconcurrentresolves`, `noconcurrentunresolves` | A7xx concurrent resolve and unresolve off | yes |
| `dumpas` | Dump acceleration structures | testing |
| `nobinmerging` | Do not merge bins | yes |
| `check_cmd_buffer_status` | A per-command-buffer status BO; resetting or freeing one still in flight logs "Trying to reset or destroy cmd_buffer %p while in use" | yes, finds use-after-submit |
| `comm` | msm: send the process name to the kernel | msm only |
| `nocb`, `forcecb` | Concurrent binning off / on, over drirc | yes |
| `computeroundrobin` | Compiler option `compute_round_robin` | testing |
| `gmem_warmup` | Start with large VSC buffers | yes |

The runtime-changeable flags are `nir`, `nobin`, `sysmem`, `gmem`, `forcebin`, `layout`, `nolrz`, `nolrzfc`, `perf`, `flushall`, `syncdraw`, `rast_order`, `unaligned_store`, `log_skip_gmem_ops`, `3d_load`, `fdm`, `noconcurrentresolves`, `noconcurrentunresolves` and `nobinmerging`. "Release-safe" here means [inferred]: the flag is not compiled out of a release build and changes speed or logging, not the output, except where the column says testing.

Sibling variables: `TU_DEBUG_FILE`; `TU_GMEM` (GMEM size); `TU_GPU_TRACEPOINT` and `MESA_GPU_TRACES` (section 10); `TU_NO_VIRTIO`; `FD_FORCE_VTEST`; `FD_DEV_FEATURES`; `FD_RD_DUMP` (`enable`, `combine`, `full`, `trigger`) with `FD_RD_DUMP_PATH`, `FD_RD_DUMP_FRAMES`, `FD_RD_DUMP_SUBMITS` and `FD_RD_DUMP_TESTNAME` (`src/freedreno/common/freedreno_rd_output.c`); `MESA_VK_TRACE` (`rmv`); `MESA_VK_ENABLE_SUBMIT_THREAD` (no effect on Turnip's emulated-timeline back ends, section 6).

## 10. Tracing: u_trace, perfetto and RMV

**Tracepoints** are declared in `src/freedreno/vulkan/tu_tracepoints.py`. `begin_end_tp(name, ...)` makes `trace_start_<name>()` and `trace_end_<name>()`, perfetto callbacks `tu_perfetto_start_<name>` and `tu_perfetto_end_<name>`, and debug markers; `singular_tp()` makes one event. The command buffer is always the first argument. Each tracepoint has a toggle (its name, or `toggle_name`); `tp_default_enabled=False` leaves it off by default (`secondary_cmd_buffer` and `draw` are). The copy, clear, blit and LRZ operations share the toggle `clear_blit`, and the warnings share `perf_warnings`.

The toggles are read once from `TU_GPU_TRACEPOINT` (generated `tu_gpu_tracepoint_config_variable()`, parsed by `parse_enable_string()` in `src/util/u_debug.c`: names with `+` or `-`, and `all`). `MESA_GPU_TRACES` picks the outputs (`print`, `print_csv`, `print_json`, `perfetto`, `markers`, `indirects`, `ranges`) and `MESA_GPU_TRACEFILE` the file (`src/util/perf/u_trace.c`).

**Perfetto.** `src/freedreno/vulkan/tu_perfetto.h` holds `enum tu_queue_id` (annotations, BR, BV, performance warnings) and `enum tu_stage_id`; `tu_perfetto.cc` holds the `stages[]` names and one `CREATE_EVENT_CALLBACK` line per tracepoint. Debug-utils labels go on their own track because a label may open in one command buffer and close in another, which would break the stage stack.

**Inside render passes** tracepoints are recorded into `cmd->rp_trace` and copied per tile by `tu_clone_trace_range()`, which waits for the RB on A7xx and later (`tu7_wait_for_rb_done()`), then WFI and `CP_WAIT_FOR_ME`. [inferred] So enabling render-pass tracepoints adds a stall per tile, which changes the timing being measured. Fixes in this area are frequent (`82c3c804868`, `6e8ec44287e`, `50cc9c723c5`, `6ac25aac23e`) [log].

**Adding a tracepoint** (imitate `40b21f115d7`, "tu: Add custom resolve tracepoints" [log]):
1. `begin_end_tp('my_stage', ...)` in `tu_tracepoints.py`, with a `toggle_name` if it belongs to a group.
2. A `MY_STAGE_STAGE_ID` in `enum tu_stage_id` (`tu_perfetto.h` since `5b5bc956dfd`; it was in `tu_perfetto.cc` when the exemplar was written) and its entry in `stages[]`.
3. `CREATE_EVENT_CALLBACK(my_stage, MY_STAGE_STAGE_ID)` in `tu_perfetto.cc`.
4. `trace_start_my_stage(&cmd->trace, cs, cmd)` and the matching end in the command code; inside a render pass, `&cmd->rp_trace`.

<!-- anchors-ignore: my_stage MY_STAGE_STAGE_ID trace_start_my_stage | illustrative names in the tracepoint recipe -->

**RMV.** `MESA_VK_TRACE=rmv` puts `tu_rmv_device_entrypoints` first in the dispatch table and calls `tu_memory_trace_init()`; `src/freedreno/vulkan/layers/tu_rmv_layer.cc` wraps present, flush, invalidate and object naming; `TU_RMV()` marks each memory event in the driver.

## 11. One source, three generations

`enum chip` comes from `src/freedreno/registers/adreno/adreno_common.xml` (A2XX = 2 to A8XX = 8). Code that differs between generations is written as `template <chip CHIP>` and uses register macros that take the generation.

- `TU_GENX(f)` (`src/freedreno/vulkan/tu_common.h`) is `FD_GENX(f)` (`src/freedreno/common/freedreno_common.h`): a used `constexpr` tuple of `&f<A6XX>`, `&f<A7XX>` and `&f<A8XX>` that forces the three instantiations. Put it after every templated function that is called from outside its file or listed as an entrypoint.
- `TU_CALLX(device, f)` is `FD_CALLX(info, f)`: a switch on `info->chip` that yields `&f<A6XX>`, `&f<A7XX>` or `&f<A8XX>`, and hits `UNREACHABLE("Unknown hardware generation")` otherwise. Use it where non-templated code calls templated code.
- `chip_range(...)` (`std::enable_if`) selects a definition by generation; its only user is `TU_TESS` in `src/freedreno/vulkan/tu_device.h` (8K factor and 128K parameter buffers up to A7xx; 0x4040 and 0x40000 from A8xx, "sized for two draws").
- Inside templates, plain `if (CHIP >= A7XX)` is the norm (about 200 uses); the dead branch still has to compile. `if constexpr` appears five times in `src/freedreno/vulkan/` (three in `tu_clear_blit.cc`, one each in `tu_cmd_buffer.cc` and `tu_shader.cc`), some where the other branch would not compile, such as a static assertion in the A6XX variant (`tu_clear_blit.cc`).

Entrypoints. `meson.build` runs `vk_entrypoints_gen.py` with `--tmpl-prefix tu --tmpl-param 'chip CHIP' --tmpl-variants '<A6XX>' '<A7XX>' '<A8XX>'`. That generates the per-generation tables `tu_device_entrypoints_a6xx`, `tu_device_entrypoints_a7xx` and `tu_device_entrypoints_a8xx`, with weak symbols. `tu_CreateDevice()` fills the dispatch table in this order, and an earlier table wins because later calls pass `false` and only fill empty slots (`vk_device_dispatch_table_from_entrypoints()` in `src/vulkan/util/vk_dispatch_table_gen.py`):

```c src=src/freedreno/vulkan/tu_device.cc
   switch (fd_dev_gen(&physical_device->dev_id)) {
   case 6:
      vk_device_dispatch_table_from_entrypoints(
         &dispatch_table, &tu_device_entrypoints_a6xx, false);
      break;
   case 7:
      vk_device_dispatch_table_from_entrypoints(
         &dispatch_table, &tu_device_entrypoints_a7xx, false);
      break;
```

The full order is RMV (if tracing), `tu_device_entrypoints`, the generation's table, `wsi_device_entrypoints`, then `tu_install_sw_multiview_draw_entrypoints()` on GPUs without hardware multiview (`f5bf54ac837`, written April, landed 23 Sep 2026 [log]), then the back end's `device_entrypoints` (set by no back end at the pin). The template `tu_CmdDraw<CHIP>` (`tu_cmd_buffer.cc`) is followed by `TU_GENX(tu_CmdDraw);`. [inferred] A templated entrypoint without its `TU_GENX` line leaves a weak NULL in the table, so the call crashes at run time, not at link time.

## Invariants

- **I1.** One back end per instance: `instance->knl` is set by whichever `*_load()` succeeded (`tu_knl_kgsl_load()` and the others). Code that asks "am I on KGSL?" uses `is_kgsl()` (`tu_device.cc`), which compares `knl->name`. Breaking it: wrong ioctls on the fd.
- **I2.** Every BO goes through the `tu_knl.cc` wrappers (`tu_bo_init_new_explicit_iova()`, `tu_bo_finish()`, `tu_bo_map()`), which apply the memory-type swap, the cached-non-coherent bookkeeping and the dump flag. Calling `knl->bo_init` directly skips them; symptom: stale CPU reads on cached non-coherent memory, BOs missing from dumps.
- **I3.** `TU_BO_ALLOC_NO_32B_ROLLOVER` goes only on BOs that may be IB1s (`tu_bo_ib1_flags()`, `tu_cs_init_ib1()` in `tu_cs.cc`). Symptom on KGSL A8xx: broken rendering and compute (`cc656a6ce1e`).
- **I4.** KGSL waits never pass a timeout of 0 to `IOCTL_KGSL_DEVICE_WAITTIMESTAMP_CTXTID`; `wait_timestamp_safe()` polls instead. Symptom: a "non-blocking" check that blocks, and an idle GPU (`e984ef294ea`).
- **I5.** Live KGSL timestamps on one context stay within 2^31 of each other (`timestamp_cmp()`). Symptom: waits that return early or never.
- **I6.** Unsignalled KGSL sync objects are resolved in user space: `queue_submit()` broadcasts `timeline_cond` after every submit, and waiters depend on it. Removing the broadcast hangs wait-before-signal.
- **I7.** The disk-cache UUID (`tu_device_get_cache_uuid()`) hashes the build id, the low 32 bits of the chip id, `uche_trap_base` and the physical device's `compiler_options` bitfield (`tu_device.h`: texel-buffer and SSBO emulation, out-of-bounds UBO loads, `no_multi_pos`, `compute_round_robin`). A new device-wide setting that changes compiled code goes in that bitfield; `IR3_SHADER_DEBUG` is handled separately, in the shader hash (`ir3_shader_debug_hash_key()` in `tu_pipeline.cc`), because the compiler does not exist yet when the UUID is made. Symptom of a missing input: wrong rendering only after a setting changes, gone after clearing the cache.
- **I8.** Templated functions used outside their translation unit are followed by `TU_GENX()`; non-templated callers reach them through `TU_CALLX()` (`tu_common.h`). Symptom: undefined symbols, or NULL entrypoints (section 11).
- **I9.** A drirc option must be declared in `tu_drirc_gen.py` before the conf uses it; `drirc_validate()` fails the build otherwise.
- **I10.** `submit_mutex` serialises `queue_submit()` across all queues of a device, and the visibility-stream and patchpoint writes rely on it (`tu_queue.cc`).

## Pitfalls

- **P1.** [log] `cc656a6ce1e`: the 4 GiB rollover workaround (`118ec7f45b1`) was applied to every `tu_cs` BO; forcing shader-read data into the low 4 GiB breaks A8xx on KGSL. That only bit once `df911094d36` made the flag reach the kernel; both landed on 12 Nov 2026, so the lesson is to restrict a placement workaround to the buffers that need it before making it effective. Builds from `main` between 25 Aug and 12 Nov 2026 had no working rollover workaround on KGSL.
- **P2.** [log] `e984ef294ea`: a zero-timeout KGSL wait meant "wait forever". It compiled, passed the conformance tests and starved the GPU.
- **P3.** [log] `1da50a1b940`: merging KGSL sync objects from two contexts, or a timestamp with a sync file, lost one of them. Any new merge path needs both cases tested (`dEQP-VK.synchronization.*`).
- **P4.** [log] `baa85bd0782` (after `9dea49d1334`): `kgsl_syncobj_wait_any()` read an uninitialised `u_vector`; the undefined behaviour took the `poll()` path with no fds under Clang. The commit carries "Assisted-by: LLM", as do several KGSL fixes of autumn 2026.
- **P5.** [log] `a1e9f888421`: KGSL frees GPU addresses later than the BO, so a replayed capture address was still busy and KGSL moved the BO silently. Fixed with `MAP_FIXED_NOREPLACE`.
- **P6.** [log] `7395ae7494d`: the cached-coherent probe on KGSL passed on hardware without it (a610, a619-holi), because some KGSL versions silently strip unsupported flags instead of failing the ioctl. A KGSL probe must compare the flags the kernel echoes back with the ones it asked for.
- **P7.** [log] `ea735758c4d`: one of two reads of the heap usage was not atomic (undefined behaviour while other threads allocate), and the two reads could disagree. Usage is now one atomic counter in the runtime (`a5b7ecdf797`).
- **P8.** `heap_memory_percent` is a fraction from 0.0 to 1.0 (`add_common_vk_options()` in `src/util/drirc_gen.py`), not a percentage; 50 is out of range.
- **P9.** [src] Early error paths in `queue_submit()` (`tu_queue.cc`) return with `submit_mutex` still held: a failed `tu_insert_dynamic_cmdbufs()`, a failed `tu_submit_create()` (which then returns `VK_SUCCESS`), and a failed patchpoint resolve (`goto out` skips the unlock). `queue_submit_sparse()` does the same when `tu_submit_create()` fails. [inferred] They are out-of-memory paths, but the next submit on that device deadlocks. Do not copy the pattern; unlock on every exit.
- **P10.** [log] `82c3c804868`: render-pass tracepoints were lost when suspend/resume chains were stitched, because the trace start was set at the end of the chain. Tracepoints in `tu_insert_dynamic_cmdbufs()` paths need a test with dynamic rendering suspend and resume.

## How to change it

- **Add a drirc option.** Declare it in `tu_drirc_gen.py` (section `misc` unless it is debug or perf), read it from `instance->drirc.<section>.<c_name>`, and add the engine or application entry to `00-turnip-defaults.conf` with a comment that says why. Exemplars: `30e8e9d6810` (option and its use, two files) and `57c69c99123` (option, use, and conf entry). Check: the build validates the conf; `TU_DEBUG=startup` prints the non-default value at instance creation.
- **Add a `TU_DEBUG` flag.** Add the bit to `enum tu_debug_flags` in `tu_util.h`, the string to `tu_debug_options` in `tu_util.cc`, add it to `tu_runtime_debug_flags` only if every read is `TU_DEBUG()` at a point where a change mid-run is safe, then use it. Exemplar: `f5f841333e6` (`gmem_warmup`, three files).
- **Expose an extension.** Set it in `get_device_extensions()`, fill its features in `tu_get_features()` and properties in `tu_get_properties()`, and update `docs/features.txt`. Exemplars: `6f033320547` (conditional on a prop) and `64adb6a1bf7` (with CI expectation changes in `src/freedreno/ci/`).
- **Add a back-end operation.** Add the pointer to `struct tu_knl`, a wrapper in `tu_knl.cc` that handles a NULL pointer (as `tu_bo_set_metadata()` does), and implementations in all three back ends or a documented fallback.
- **Add a tracepoint.** Section 10.

## How to check

- Which back end and why: `TU_DEBUG=startup` (logs "Found compatible device", the drirc values and probe failures).
- Device creation and features on the phone: `vulkaninfo`, or the application's own Vulkan log, shows the name, `apiVersion`, extensions and heap; on the Adreno 830 the name is "Turnip Adreno (TM) 830" unless drirc renames it.
- A suspected missing barrier: `TU_DEBUG=flushall`, then `syncdraw`. If the bug disappears, it is synchronisation.
- A suspected GMEM or binning bug: `TU_DEBUG=sysmem` against `gmem`, `nobin`, `nolrz`.
- A use-after-submit: `TU_DEBUG=check_cmd_buffer_status`.
- Hangs: the log lines in section 6; then `FD_RD_DUMP=enable` with `FD_RD_DUMP_SUBMITS` to capture the failing submit (see [11](11-debugging-and-testing.md)).
- Conformance: `dEQP-VK.synchronization.*`, `dEQP-VK.memory.*`, `dEQP-VK.binding_model.buffer_device_address.*` cover sections 4 to 6; the expected results per GPU are in `src/freedreno/ci/`.

## In flux at the pin

- Heap usage tracking moved into the runtime on 23 Nov 2026 (`515a6b045b3`, `a5b7ecdf797`): ten days before the pin.
- KGSL synchronisation was reworked from late September to mid-November 2026 (`9dea49d1334`, `1da50a1b940`, `e984ef294ea`, `baa85bd0782` and others). Re-read `tu_knl_kgsl.cc` before relying on the wait paths.
- The IB1 rollover workaround carries "TODO don't do this workaround when newer FW comes out" (`tu_bo_ib1_flags()`).
- msm preemption: `has_preemption` is probed with `submitqueue_priority_count / 2` on a line from `6494d8cfbe6` (27 Aug 2026) that runs before the count is read (`4f9ab1774fd6`, 28 Aug 2026), so the probe uses priority 0 [inferred]. Check the order in `tu_knl_drm_msm_load()` before changing either.
- Software multiview for GPUs without it (`f5bf54ac837`, written April, landed 23 Sep 2026) replaces draw entrypoints after the generation tables.
- drirc moved to a generator in 2026: `src/util/drirc_gen.py` (`a9aeae71f55`, 18 May), Turnip on it from 28 May (`aa26be6ea94`), refined in June (`e984014d56f`, `47298397dca`, `482e9f3002b`). Before that, options were `DRI_CONF_SECTION_PERFORMANCE`-style macros in `tu_device.cc` and `src/util/driconf.h`; a backport to an older branch must use that form.

## Terms

- **Back end, knl**: the kernel interface implementation (`struct tu_knl`): KGSL, msm or virtio.
- **KGSL**: Qualcomm's downstream kernel GPU driver used by Android, reached through /dev/kgsl-3d0.
- **Draw context**: KGSL's per-queue submission context; its id is stored in `msm_queue_id`.
- **Timestamp (KGSL)**: the per-context sequence number a submit retires; Turnip's fences are context + timestamp.
- **BO**: buffer object, one kernel allocation (`struct tu_bo`).
- **iova**: the GPU virtual address of a BO.
- **SVM**: shared virtual memory; on KGSL, a BO whose GPU address equals its CPU address (`KGSL_MEMFLAGS_USE_CPU_MAP`).
- **IB1, IB2**: first- and second-level indirect buffers (command streams); IB1s are what the kernel submits.
- **4 GiB rollover**: an IB crossing a 4 GiB boundary in GPU address space.
- **Lazy memory**: `VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT` memory that only reserves address space until a render pass needs pages.
- **Patchpoint**: a command-stream word written at submit time with an address only known then.
- **drirc**: Mesa's XML configuration of per-application options.
- **u_trace**: Mesa's GPU timestamp tracepoint framework; perfetto is one of its outputs.
- **RMV**: Radeon Memory Visualizer trace format, also produced by Turnip.

## Not covered

- Command streams, draw state, pipelines, shaders and descriptors: [06](06-turnip-command-stream-and-state.md). Render passes, tiling, the autotuner's algorithms, LRZ and FDM: [07](07-turnip-tiled-rendering.md). Images, formats and blits: [08](08-turnip-images-formats-blits.md). The ir3 compiler: [09](09-ir3-compiler.md). Android loading, gralloc and AHB: [15](15-turnip-on-android.md).
- Not read in depth: the sparse and VM_BIND paths beyond what section 4 says; `tu_acceleration_structure.cc`; WSI (`tu_wsi.cc`); performance counters (`fd_perfcntr_state_alloc()`); the virtio wire protocol; breadcrumbs (`tu_cs_breadcrumbs.cc`, compiled out by `TU_BREADCRUMBS_ENABLED`).
- The full list of named applications in `00-turnip-defaults.conf` is summarised, not tabulated.
- What the Fold 7's KGSL kernel reports for each probe (UBWC mode, `KGSL_PROP_GPU_VA64_SIZE`, ray-tracing fuse, cached-coherent support) has not been read on the phone: [lead], verify with `TU_DEBUG=startup` in a logged session.

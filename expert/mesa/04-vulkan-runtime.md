# The common Vulkan runtime under Turnip: objects, dispatch, state, queues, caches and WSI

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you add an entry point, an extension, a feature or a property to Turnip; you add or consume a dynamic state; a pipeline-library or pipeline-cache bug; a submit or semaphore deadlock or a device loss that surfaces at a wait; a swapchain question; you are unsure whether Turnip or the runtime implements a `vk*` call.
> **Read first:** nothing for the runtime itself. Turnip's use of it: object creation in [05, section 3](05-turnip-architecture.md#3-objects-and-creating-them), submission in [05, section 6](05-turnip-architecture.md#6-queue-submission-end-to-end), per-generation entry points in [05, section 11](05-turnip-architecture.md#11-one-source-three-generations), dirty bits and pipelines in [06](06-turnip-command-stream-and-state.md), the Android side in [15](15-turnip-on-android.md). NIR from SPIR-V is in [03](03-nir.md#11-spir-v-to-nir-and-what-runs-right-after).
> **Covers:** `src/vulkan/runtime/` (`vk_object.h`, `vk_device.c`, `vk_device.h`, `vk_physical_device.h`, `vk_command_buffer.c`, `vk_command_buffer.h`, `vk_graphics_state.c`, `vk_graphics_state.h`, `vk_queue.c`, `vk_queue.h`, `vk_sync.h`, `vk_semaphore.c`, `vk_pipeline.c`, `vk_pipeline_cache.c`, `vk_pipeline_cache.h`, `vk_render_pass.c`, `vk_descriptor_set_layout.h`, `vk_log.c`, `vk_log.h`, `vk_nir.c`, `vk_android.c`, `vk_frame_pacer.h`, `vk_app_workarounds.h`), `src/vulkan/util/` (`vk_util.h`, `vk_alloc.h`, `vk_format.h`, the `*_gen.py` generators, `meson.build`), `src/vulkan/wsi/wsi_common.c`, `docs/vulkan/dispatch.rst`, and the Turnip callers in `src/freedreno/vulkan/` (`tu_device.cc`, `tu_cmd_buffer.cc`, `tu_pipeline.cc`, `tu_pass.cc`, `tu_wsi.cc`, `tu_descriptor_set.cc`, `tu_knl_drm_msm.cc`, `tu_knl_kgsl.cc`, `meson.build`).

## 1. The model in one screen

```
app ─► loader ─► vk_icdGetInstanceProcAddr ─► dispatch table (per instance / physical device / device)
                                                 slot filled by, first wins:
                                                   [tu_rmv_*] → tu_* → tu_*<A6XX|A7XX|A8XX> → wsi_* → kernel back end → vk_common_*
vk_common_* code calls back through device->dispatch_table (never a tu_* symbol directly)

struct tu_device { struct vk_device vk; ... }   every object embeds its runtime base FIRST
vk_device ── queues (vk_queue, driver_submit hook) ── submit mode from the sync types
          ── mem_cache (vk_pipeline_cache) ── physical->disk_cache
vk_command_buffer ── dynamic_graphics_state (set + dirty bitsets) ── record_result
```

- **Objects.** Each driver object starts with a runtime base (`struct vk_object_base` inside `vk_device`, `vk_image` and so on). Handles are pointers to it; `VK_DEFINE_HANDLE_CASTS` and `VK_DEFINE_NONDISP_HANDLE_CASTS` generate `tu_device_from_handle()`-style casts that assert the `VkObjectType` in debug builds.
- **Dispatch.** Generated entry-point tables are merged into one dispatch table; the first table to fill a slot wins; `vk_common_*` fills what is left. A common implementation calls the driver back through the dispatch table, so a driver override of a lower-level call changes the behaviour of every common call built on it.
- **What the runtime implements for Turnip:** fences, semaphores and `vkQueueSubmit2` (`vk_queue`), command pools, all `vkCmdSet*` dynamic-state setters, pipeline-cache objects and the disk-cache hook, set-layout reference counting, feature and property queries, error logging, the Android native-buffer and hardware-buffer glue, and WSI.
- **What Turnip keeps for itself:** render passes (`tu_CreateRenderPass2()`; the runtime's version only under `TU_DEBUG=dynamic`), pipelines and shaders (it does not use `vk_device_shader_ops`), descriptor sets, and all command emission. It uses `vk_meta` only for acceleration-structure builds.

## 2. Map

| File | What lives there | Start at |
|---|---|---|
| `src/vulkan/runtime/vk_object.h` | Base object, handle casts, object alloc and free | `struct vk_object_base`, `VK_DEFINE_HANDLE_CASTS` |
| `src/vulkan/runtime/vk_instance.c`, `vk_physical_device.c`, `vk_device.c` | Base init and teardown, enumeration hooks, submit-mode choice | `vk_device_init()`, `get_timeline_mode()` |
| `src/vulkan/util/vk_entrypoints_gen.py`, `vk_dispatch_table_gen.py` | Entry-point and dispatch-table generators | `vk_device_dispatch_table_from_entrypoints()` |
| `src/vulkan/util/vk_extensions_gen.py`, `vk_physical_device_features_gen.py`, `vk_physical_device_properties_gen.py`, `vk_physical_device_spirv_caps_gen.py` | Extension tables, `struct vk_features`, `struct vk_properties`, SPIR-V capabilities | `vk_common_GetPhysicalDeviceFeatures2()`, `vk_common_GetPhysicalDeviceProperties2()` |
| `src/vulkan/runtime/vk_command_buffer.c`, `vk_command_pool.c` | Command-buffer base, state machine, recorded error | `vk_command_buffer_end()` |
| `src/vulkan/runtime/vk_graphics_state.c`, `vk_graphics_state.h` | Dynamic and pipeline graphics state, `vkCmdSet*` | `SET_DYN_VALUE`, `vk_graphics_pipeline_state_fill()` |
| `src/vulkan/runtime/vk_queue.c`, `vk_sync*.c`, `vk_semaphore.c`, `vk_fence.c` | Submission, sync objects, timelines | `vk_queue_submit()`, `vk_queue_submit_final()` |
| `src/vulkan/runtime/vk_pipeline.c`, `vk_pipeline_cache.c`, `vk_nir.c` | Stage hashing, SPIR-V → NIR entry, cache objects | `vk_pipeline_hash_shader_stage()`, `vk_pipeline_cache_lookup_object()` |
| `src/vulkan/runtime/vk_render_pass.c` | Render passes on top of dynamic rendering | `vk_common_CmdBeginRenderPass2()` |
| `src/vulkan/runtime/vk_log.c`, `src/vulkan/util/vk_util.h`, `vk_alloc.h`, `vk_format.h` | Errors and logs, pNext and out-array helpers, allocation, formats | `__vk_errorv()`, `vk_foreach_struct`, `VK_OUTARRAY_MAKE_TYPED` |
| `src/vulkan/runtime/vk_android.c` | gralloc, native buffers, hardware buffers | `vk_android_get_ugralloc()` |
| `src/vulkan/wsi/wsi_common.c` and one file per platform | Swapchains | `wsi_device_init()`, `wsi_create_image()` |
| `docs/vulkan/` | `base-objs.rst`, `dispatch.rst`, `graphics-state.rst`, `renderpass.rst`, `command-pools.rst` | `dispatch.rst` |

## 3. Objects: bases, casts, lifetimes

**The base.** `struct vk_object_base` (`vk_object.h`) holds the loader data, the `VkObjectType`, `client_visible`, the owning `vk_device` and `vk_instance`, the private-data array and the debug-utils name. `vk_object_base_init()` sets it up; `vk_object_alloc()`, `vk_object_zalloc()` and `vk_object_free()` allocate a whole driver struct and init/finish the base.

**The casts.** `VK_DEFINE_HANDLE_CASTS(tu_device, vk.base, VkDevice, VK_OBJECT_TYPE_DEVICE)` (`src/freedreno/vulkan/tu_device.h`) expands to `tu_device_from_handle()` and `tu_device_to_handle()`. The dispatchable form `STATIC_ASSERT`s that the base is at offset 0, because the loader writes its dispatch pointer at the start of the object. `_to_handle()` sets `client_visible = true`. `VK_FROM_HANDLE(type, name, handle)` declares a local from a handle.

**`client_visible` matters for errors.** `__vk_errorv()` (`vk_log.c`) attaches the message to the object only if it is client-visible; otherwise it reports against the instance. So an error raised while an object is half built does not hand the application a handle it never received.

**Init order** (Turnip's full sequences are in [05, section 3](05-turnip-architecture.md#3-objects-and-creating-them)):

1. `vk_instance_init()` with the driver's instance dispatch table; then the driver sets the enumeration hooks (`enumerate`, `try_create_for_drm`, `destroy`).
2. `vk_physical_device_init()` with the supported extension table, `struct vk_features`, `struct vk_properties` and the physical-device dispatch table; the driver then sets `supported_sync_types`, `pipeline_cache_import_ops`, `disk_cache` and `wsi_device`.
3. `vk_device_init()` starts with `memset(device, 0, ...)`, so **every hook on `vk_device` must be set after it returns** (Turnip does this, `tu_CreateDevice()`). It then adds `vk_common_device_entrypoints` to the table without overwriting, checks the enabled extensions against `supported_extensions` (and, in `ANDROID_STRICT` builds, against `vk_android_allowed_device_extensions`), checks features with `vk_physical_device_check_device_features()` (fails with `VK_ERROR_FEATURE_NOT_PRESENT`), records `enabled_features`, picks the timeline and submit modes (section 7), initialises its locks, reads `VkDevicePipelineBinaryInternalCacheControlKHR` from the pNext chain, and finally sets default robustness from the enabled features.
4. Queues: `vk_queue_init()` per queue, then `driver_submit`.

**Teardown.** The driver finishes its queues first: `vk_device_finish()` asserts `list_is_empty(&device->queues)`. Then it frees the memory report, the swapchain private-data tables and their mutex (initialised for every platform since `db5503a26f7`, landed 11 Nov 2026, after an uninitialised mutex worked by luck on Linux and failed on Windows) [log].

**Reference-counted runtime objects.** `struct vk_descriptor_set_layout` carries an atomic `ref_cnt` (`vk_descriptor_set_layout_ref()`, `vk_descriptor_set_layout_unref()`), because an application may destroy a set layout while pipeline layouts and sets made from it live on. Turnip takes a reference for each pipeline layout slot and each descriptor set (`tu_descriptor_set.cc`). Pipeline-cache objects are reference-counted too (section 8).

## 4. Dispatch: generated tables, per-generation entry points, common fallbacks

**Generation.** `src/freedreno/vulkan/meson.build` runs `vk_entrypoints_gen.py` with `--prefix tu`, `--weak`, `--tmpl-prefix tu`, `--tmpl-param 'chip CHIP'`, `--tmpl-variants '<A6XX>' '<A7XX>' '<A8XX>'` and `--device-prefix tu_rmv`. Every `vk*` command gets a weak prototype `tu_*`; a symbol the driver does not define is NULL in the generated `tu_device_entrypoints` table, which is how a missing function becomes "use the next table" instead of a link error (`docs/vulkan/dispatch.rst`).

**Merging.** `vk_device_dispatch_table_from_entrypoints(table, entrypoints, overwrite)` copies non-NULL entries; with `overwrite = false` it fills only empty slots. Turnip's order and the per-generation step are in [05, section 11](05-turnip-architecture.md#11-one-source-three-generations); the runtime then adds `vk_common_device_entrypoints` last inside `vk_device_init()`. Instance and physical-device tables are built the same way from `tu_instance_entrypoints`/`wsi_instance_entrypoints` and `tu_physical_device_entrypoints`/`wsi_physical_device_entrypoints`.

**Lookup.** `vkGet*ProcAddr` goes through a generated name hash, a per-entry check of the enabled core version and extensions, and a compaction table into the dispatch table (`dispatch.rst`, "Entrypoint lookup"); the runtime provides `vk_common_GetDeviceProcAddr()`.

**Common code calls back through the table.** For example `vk_common_BindBufferMemory()` calls `device->dispatch_table.BindBufferMemory2`; `vk_common_CmdBeginRenderPass2()` ends in `disp->CmdBeginRendering` (`vk_render_pass.c`). Consequences:

- Overriding `vkFoo2` changes `vkFoo` too; overriding only `vkFoo` leaves `vkFoo2` on the common path.
- A wrapper in the table (RMV's table, placed first under `MESA_VK_TRACE=rmv`, or Turnip's software-multiview draw wrappers, which `tu_install_sw_multiview_draws()` writes over the draw slots on GPUs without hardware multiview) also sees the calls the runtime makes on the driver's behalf.
- A common function that calls through the table must not hold a lock that the driver function it reaches also takes [inferred: no `vk_common_*` function at the pin holds a lock across a dispatch-table call; the one runtime lock held across a driver call is the queue lock around `driver_submit`, section 7].

**Fallbacks Turnip relies on.** Turnip calls some common functions directly from its own entry points: `vk_common_CmdPushConstants()`, `vk_common_CmdDispatch()` and `vk_common_CmdPipelineBarrier()` in `tu_acceleration_structure.cc`, `vk_common_CmdBindDescriptorSets()`, `vk_common_CmdSetRenderingAttachmentLocationsKHR()`, `vk_common_CmdSetRenderingInputAttachmentIndicesKHR()`, and under `TU_DEBUG=dynamic` `vk_common_CreateRenderPass2()`, `vk_common_CmdBeginRenderPass2()`, `vk_common_CmdNextSubpass2()` and `vk_common_CmdEndRenderPass2()` (`tu_cmd_buffer.cc`, `tu_pass.cc`).

**Application workarounds layer** (`vk_device_init_app_workarounds()`, `358c9e045a6`, landed 4 Nov 2026): a dispatch layer for per-application fixes selected by the drirc option `vk_app_layer`, to be installed once after the dispatch table is final. Turnip does not call it at the pin.

## 5. Extensions, features and properties

- **Extensions.** `vk_extensions_gen.py` generates `struct vk_instance_extension_table` and `struct vk_device_extension_table` (one bool per extension) from the registry XML. Turnip fills the device table in `get_device_extensions()` ([05, section 7](05-turnip-architecture.md#7-features-and-properties)). Beta extensions were dropped from the device table (`3895a783982`, Nov 2026) [log].
- **Features.** `struct vk_features` is a flat union of every feature bit of every feature struct. Names that collide get renamed (`RENAMED_FEATURES` in `vk_physical_device_features_gen.py`, e.g. `bufferDeviceAddressCaptureReplayEXT`). `vk_common_GetPhysicalDeviceFeatures2()` walks the application's pNext chain and copies the bits; `vk_physical_device_check_device_features()` rejects any requested bit that is not supported.
- **Properties.** `struct vk_properties` is the same idea (`RENAMED_PROPERTIES`, e.g. `drmHasPrimary` for `VkPhysicalDeviceDrmPropertiesEXT::hasPrimary`). `vk_common_GetPhysicalDeviceProperties2()` copies every known struct; a struct the generator does not know stays untouched. Turnip has no `tu_GetPhysicalDeviceProperties2` or `tu_GetPhysicalDeviceFeatures2` at the pin: it fills the flat structs in `tu_get_features()` and `tu_get_properties()`.
- **SPIR-V capabilities.** `vk_physical_device_get_spirv_capabilities()` (generated by `vk_physical_device_spirv_caps_gen.py`) derives the capability set from the physical device's *supported* features and extensions (`supported_features`, `supported_extensions`), not from what the application enabled, and `vk_spirv_to_nir()` hands it to `spirv_to_nir()` ([03](03-nir.md#11-spir-v-to-nir-and-what-runs-right-after)). A feature bit that is exposed but not implemented in the compiler therefore reaches NIR as an allowed capability. The set does not gate translation: for an `OpCapability` outside it, `spirv_to_nir()` (`spirv_to_nir.c`) only warns "Unsupported SPIR-V capability" and fails only for a capability it does not implement; a few paths read the set (for example `VulkanMemoryModel` and `PhysicalStorageBufferAddresses` checks).

## 6. Graphics state: dynamic state, pipeline state, libraries

**The enum.** Every piece of dynamic state has an `enum mesa_vk_dynamic_graphics_state` value (`MESA_VK_DYNAMIC_RS_LINE_WIDTH` and so on, up to `MESA_VK_DYNAMIC_GRAPHICS_STATE_ENUM_MAX`, `vk_graphics_state.h`). Some states are one bit for many API calls; some API calls set several bits.

**`struct vk_dynamic_graphics_state`** has every value plus two bitsets: `set` ("this value is known", used for pipelines and for comparison) and `dirty` ("changed since the driver last looked", command buffers only). The driver must point `vi` at its own `struct vk_vertex_input_state` and `ms.sample_locations` at its own `struct vk_sample_locations_state` before the setters run (header comment); Turnip does so right after `vk_dynamic_graphics_state_init()` in `tu_cmd_buffer.cc`.

**The setters.** The common `vkCmdSet*` implementations (for example `vk_common_CmdSetLineWidth()`) write through `SET_DYN_VALUE` and friends (`vk_graphics_state.c`):

```c src=src/vulkan/runtime/vk_graphics_state.c
#define SET_DYN_VALUE(dst, STATE, state, value) do {        \
   if (!BITSET_TEST((dst)->set, MESA_VK_DYNAMIC_##STATE) || \
       (dst)->state != (value)) {                           \
      (dst)->state = (value);                               \
      assert((dst)->state == (value));                      \
      BITSET_SET(dst->set, MESA_VK_DYNAMIC_##STATE);        \
      BITSET_SET(dst->dirty, MESA_VK_DYNAMIC_##STATE);      \
   }                                                        \
} while(0)
```

So setting a value equal to the last *dynamic* value does nothing. A driver that bakes some state into a pipeline and emits it at bind time has to clear those `set` bits at bind, or a later `vkCmdSet*` with the old dynamic value would not be re-emitted. Turnip does exactly that in `tu_CmdBindPipeline()` (`BITSET_ANDNOT` of `static_state_mask`, with a source comment explaining it) before `vk_cmd_set_dynamic_graphics_state()`, which is a `vk_dynamic_graphics_state_copy()` of the pipeline's state through the same compare-and-dirty macros.

**Consuming.** The driver reads `dirty` at draw time and clears it; Turnip zeroes it at the end of `tu6_draw_common()` (`BITSET_ZERO`). Where each bit lands in Turnip's draw-state groups is [06, section 6](06-turnip-command-stream-and-state.md#6-dirty-tracking-and-tu6_draw_common). Helpers that set state not tied to one `vkCmdSet*`: `vk_cmd_set_vertex_binding_strides()`, `vk_cmd_set_index_buffer_type()`, `vk_cmd_set_cb_attachment_count()`, `vk_cmd_set_rp_attachments()`, `vk_cmd_set_rendering_attachment_locations()`.

**Pipeline state.** `struct vk_graphics_pipeline_state` holds a `dynamic` bitset, the stages, merged pipeline flags, feedback-loop info and pointers to per-group states (`vi`, `ia`, `ts`, `vp`, `dr`, `rs`, `fsr`, `ms`, `ds`, `cb`, `ial`, `cal`, `mv`, `rp`), backed by a `struct vk_graphics_pipeline_all_state` or by allocation.

- `vk_graphics_pipeline_state_fill()` parses a `VkGraphicsPipelineCreateInfo`: only the groups the included library parts need, skipping dynamic ones. Drivers with their own render passes pass `driver_rp` and `driver_mv` (Turnip does, `tu_pipeline.cc`).
- `vk_graphics_pipeline_state_merge(dst, src)` unions two library states; states present in both must be identical and `dst` wins, except a partially defined render-pass state, which yields to a fully defined one. Turnip merges library states this way when it links libraries.
- `vk_graphics_pipeline_state_copy()` copies only the groups that were set, for a library that keeps its state; `vk_graphics_pipeline_get_state()` returns which states a bind will set; `vk_dynamic_graphics_state_fill()` turns the static part into a `vk_dynamic_graphics_state` that a bind can copy.

## 7. Queues, submission and sync

**Submit mode** (`get_timeline_mode()` and `vk_device_init()`, `vk_device.c`), from the physical device's `supported_sync_types`:

| Timeline support | Mode | Submit mode |
|---|---|---|
| none | `VK_DEVICE_TIMELINE_MODE_NONE` | `VK_QUEUE_SUBMIT_MODE_IMMEDIATE` |
| `vk_sync_timeline` emulation (KGSL; msm before kernel 6.15) | `EMULATED` | `VK_QUEUE_SUBMIT_MODE_DEFERRED` |
| native, with `VK_SYNC_FEATURE_WAIT_BEFORE_SIGNAL` | `NATIVE` | `IMMEDIATE` |
| native, without wait-before-signal (DRM syncobj) | `ASSISTED` | `VK_QUEUE_SUBMIT_MODE_THREADED_ON_DEMAND`, or what `MESA_VK_ENABLE_SUBMIT_THREAD` asks (`true`: `THREADED`, `false`: `IMMEDIATE`) |

Only one sync type may have `VK_SYNC_FEATURE_TIMELINE` (asserted). Turnip's sync types per back end are in [05, section 4](05-turnip-architecture.md#4-the-kernel-back-ends): KGSL registers `vk_kgsl_sync_type` and a `vk_sync_timeline_get_type()` built on it (`tu_knl_kgsl.cc`); msm registers `vk_drm_syncobj_get_type()` and adds the emulated timeline only when the kernel lacks syncobj timelines (`tu_knl_drm_msm.cc`, comment "msm didn't expose DRM_CAP_SYNCOBJ_TIMELINE until kernel 6.15").

**The path** (`vk_queue.c`): `vkQueueSubmit2` → `vk_queue_submit()` builds a `struct vk_queue_submit` (waits, command buffers, signals, sparse binds, perf pass) → by mode: immediate calls `vk_queue_submit_final()` now; deferred pushes the submit and calls `vk_device_flush()`; threaded hands it to the queue's thread. `vk_queue_submit_final()` unwraps timeline waits and signals into binary points, drops trivial waits, then calls `driver_submit` **with the queue lock held** (`vk_queue_lock()`, or the real queue's lock for an emulated alias, `vk_queue_set_emulated()`), and installs the signal points after it returns.

**Deferred mode, which is what the Fold 7's KGSL Turnip runs.** KGSL registers `vk_sync_timeline_get_type()` on every device (`tu_knl_kgsl.cc`), so `get_timeline_mode()` returns `EMULATED` and the submit mode is `DEFERRED`; `MESA_VK_ENABLE_SUBMIT_THREAD` is read only in the assisted case, and the one call that changes the mode later, `vk_device_enable_threaded_submit()`, is never made by Turnip. Every queue then copies the device mode in `vk_queue_init()`. `vk_device_flush()` loops over all queues calling `vk_queue_flush()` until none submits anything; it runs after each `vkQueueSubmit2`, after a host `vkSignalSemaphore` (`vk_semaphore.c`), and after `vk_queue_signal_sync()`. A submit whose timeline wait has no signal yet stays queued, and its `driver_submit` later runs inside some other thread's API call. So `driver_submit` must not depend on the calling thread, and Turnip's submit path takes its own `submit_mutex` inside the queue lock ([05, section 6](05-turnip-architecture.md#6-queue-submission-end-to-end)).

**Threaded mode.** `vk_queue_enable_submit_thread()` starts a thread per queue; the thread no longer inherits a CPU affinity that `mesa_pin_threads` gave the application thread (`afe1e0d5026`, Oct 2026; its commit carries `Generated-by: LLM`) [log]. `vk_device_enable_threaded_submit()` must be called before any queue exists; Turnip never calls it. Requirements on sync types for threaded modes are spelled out on `enum vk_queue_submit_mode` (`vk_device.h`): `WAIT_PENDING` on every GPU-waitable type, `CPU_RESET` on binary ones, `move` on permanent payloads.

**Allocation scope.** Since `a22d259f797` (written 24 Nov, landed 30 Nov 2026) a single-batch submit with no waits in immediate mode is allocated with `VK_SYSTEM_ALLOCATION_SCOPE_COMMAND`, because it is freed before the call returns (`vk_queue_submit_scope()`) [log].

**Device loss.** `vk_device_set_lost()` and `vk_queue_set_lost()` mark the device; `check_status` is polled after waits ([05, section 6](05-turnip-architecture.md#6-queue-submission-end-to-end)); `MESA_VK_ABORT_ON_DEVICE_LOSS` aborts at the first loss ([11, section 5](11-debugging-and-testing.md#5-mesa-wide-and-runtime-switches-that-matter-for-a-vulkan-driver)).

## 8. Shader stages, pipeline caches and the disk cache

**SPIR-V to NIR.** `vk_pipeline_shader_stage_to_nir()` (`vk_pipeline.c`) accepts a module, an inline `VkShaderModuleCreateInfo`, or a runtime-internal NIR shader; it calls `vk_spirv_to_nir()` and then sets the subgroup size from the properties and the stage's required size (`vk_set_subgroup_size()`). What the clean-up after `spirv_to_nir()` does is in [03, section 11](03-nir.md#11-spir-v-to-nir-and-what-runs-right-after).

**Stage hash.** `vk_pipeline_hash_shader_stage()` BLAKE3-hashes: the pipeline flags that affect compilation (only `VK_PIPELINE_CREATE_2_VIEW_INDEX_FROM_DEVICE_INDEX_BIT_KHR` and `VK_PIPELINE_CREATE_2_UNALIGNED_DISPATCH_BIT_MESA`), the stage create flags, the stage, the module's hash (or the inline code's hash, computed so both paths give the same result, or the module identifier), the robustness state if given, the entry-point name, the specialisation map and data, descriptor-heap mappings, and the required subgroup size. Capture-replay flags are not hashed (`5758f3f5eab`, Jan 2026) [log]. *Since the pin:* `00b0242200` (landed on main 4 Dec 2026, after 26.3 branched) moved the unaligned-dispatch flag out of the pipeline flags into Mesa's internal shader flags (`VK_SHADER_CREATE_UNALIGNED_DISPATCH_BIT_MESA`, passed in `VkShaderCreateInfoMESA`), which the stage hash now takes whole; of the pipeline flags it keeps only the view-index one. Everything else a driver's compile depends on must go into the driver's own key; Turnip's `tu_shader_key` and pipeline hash are in [06, section 8](06-turnip-command-stream-and-state.md#8-pipelines-libraries-and-the-cache).

**Cache objects.** A `struct vk_pipeline_cache` is a set of `struct vk_pipeline_cache_object`s, each with a key, a reference count and `struct vk_pipeline_cache_object_ops` (`serialize`, `deserialize`, `destroy`). Turnip registers two types, `tu_shader_ops` and `tu_nir_shaders_ops`, as `pipeline_cache_import_ops` (`cache_import_ops[]`, `tu_device.cc`); their order defines the type index written into serialised caches.

**`vk_pipeline_cache_lookup_object()`**: the in-memory set first (under the cache lock); on a miss, the device's disk cache, keyed by `disk_cache_compute_key()` of the same key, unless `skip_disk_cache`; a disk entry that fails to deserialise is removed. Data loaded from an application blob stays a raw-data object until first looked up with real ops, then is deserialised and replaced. `vk_pipeline_cache_add_object()` inserts (returning an existing equal object if there is one) and writes the serialised object to the disk cache.

**When there is no cache.** The object set exists only if `force_enable` is passed or `VK_ENABLE_PIPELINE_CACHE` is not false (`vk_pipeline_cache_create()`). Without it there is no in-memory lookup, no disk-cache lookup (that path also tests `object_cache`), and no loading of an application blob, but `vk_pipeline_cache_add_object()` still writes new objects to the disk cache. The disk cache is skipped for a cache created with `skip_disk_cache` (`vk_common_CreatePipelineCache()` sets it from `disable_internal_cache`, which an application turns on through `VkDevicePipelineBinaryInternalCacheControlKHR`; Turnip's own `mem_cache` is created with a zeroed `pcc_info` in `tu_device.cc` and does not get it) and in builds without `ENABLE_SHADER_CACHE`. A blob from the application is accepted only if its header matches vendor id, device id and `pipelineCacheUUID` (`vk_pipeline_cache_load()`); Turnip's UUID inputs are in [05, section 3](05-turnip-architecture.md#3-objects-and-creating-them).

**The common pipeline and shader-object framework** (`vk_device::shader_ops`, `struct vk_device_shader_ops`, `vk_shader.c`) is used at the pin by Intel, Nouveau, Panfrost, Asahi and KosmicKrisp drivers; Turnip does not use it, and does not expose `VK_EXT_shader_object` [inferred link: the common `vk_common_CreateShadersEXT()` in `vk_shader.c` works through `shader_ops`].

## 9. Render passes: the runtime's versus Turnip's

`vk_render_pass.c` implements `VkRenderPass` and subpasses on top of dynamic rendering: `vk_common_CreateRenderPass2()` stores the pass, `vk_common_CmdBeginRenderPass2()` and `vk_common_CmdNextSubpass2()` emit barriers and `CmdBeginRendering` through the dispatch table. Turnip uses its own `tu_render_pass` (`tu_pass.cc`) because tiling needs the whole pass up front ([07](07-turnip-tiled-rendering.md)); the runtime path is reached only with `TU_DEBUG=dynamic`. Fixes in `vk_render_pass.c` (for example `3a8ab87f927`, landed 1 Dec 2026: the begin info's sample locations were used after the application could free them) therefore reach Turnip only under that switch [log].

Helpers Turnip calls directly: `vk_get_command_buffer_inheritance_rendering_info()` (`tu_cmd_buffer.cc`) and `vk_subpass_dependency_is_fb_local()` (`vk_render_pass.h`, called from `tu_pass.cc`). `vk_get_pipeline_rendering_create_info()` reaches Turnip only inside `vk_graphics_pipeline_state_fill()` (`vk_graphics_state.c`).

## 10. Command buffers

`struct vk_command_buffer` holds the pool, the level, the state (`MESA_VK_COMMAND_BUFFER_STATE_INITIAL`, `RECORDING`, `EXECUTABLE`, `PENDING`, `INVALID`), `dynamic_graphics_state`, debug labels and `record_result`. The driver supplies `struct vk_command_buffer_ops` (`create`, `reset`, `destroy`; Turnip's is `tu_cmd_buffer_ops`). Command pools are the runtime's (`vk_command_pool.c`).

**Errors during recording.** `vkCmd*` returns nothing, so an out-of-memory during recording is stored with `vk_command_buffer_set_error()` (first error wins) and returned by `vk_command_buffer_end()`, which also moves the buffer to `INVALID` instead of `EXECUTABLE`. Check `vk_command_buffer_has_error()` before work that assumes earlier allocations succeeded. Turnip's `tu_BeginCommandBuffer()` and `tu_EndCommandBuffer()` call `vk_command_buffer_begin()` and `vk_command_buffer_end()`.

## 11. Helpers: errors, logging, pNext chains, out-arrays, allocation, formats

- **Errors.** `vk_error(obj, result)` and `vk_errorf(obj, result, fmt, ...)` (`vk_log.h`) log with file and line and return the result, so `return vk_error(device, VK_ERROR_OUT_OF_HOST_MEMORY);` is the idiom. They log at warning severity on purpose (comment in `__vk_errorv()`). Turnip's `vk_startup_errorf()` (`src/freedreno/vulkan/tu_util.h`) is for errors before a device exists.
- **Logging.** `vk_loge()`, `vk_logw()`, `vk_logi()`, `vk_logd()` and `vk_perf()` take `VK_LOG_OBJS(obj)` or `VK_LOG_NO_OBJS(instance)` and go to debug-utils and debug-report callbacks. In builds without `MESA_DEBUG` a message is dropped early unless the instance has `enable_debug_logging` or a callback (`__vk_log_impl()`).
- **pNext chains.** `vk_foreach_struct(stype, ext, chain)` and `vk_foreach_struct_const(...)` declare the struct type and a `void *` element; `vk_find_struct(chain, TYPE)` and `vk_find_struct_const(...)` return a typed pointer. The three-argument form is new: `5ecf1f76324` (Aug 2026) rewrote the iterator to read `sType` and `pNext` by `memcpy`, because casting to `VkBaseOutStructure` broke strict aliasing and LTO dropped writes in RADV, and changed every caller in Turnip [log]. Debug builds detect a looped chain.
- **Out-arrays.** `VK_OUTARRAY_MAKE_TYPED(type, name, data, len)`, `vk_outarray_append_typed(type, &name, elem) { ... }`, `return vk_outarray_status(&name);` give the count-then-fill behaviour and `VK_INCOMPLETE` (`vk_util.h`).
- **Allocation.** `vk_alloc()`, `vk_zalloc()`, `vk_alloc2()`/`vk_zalloc2()`/`vk_free2()` (object allocator if given, else the parent's), `VK_MULTIALLOC` with `VK_MULTIALLOC_DECL` and `vk_multialloc_zalloc()` for one allocation holding several arrays (`vk_alloc.h`).
- **Formats.** `vk_format_to_pipe_format()`, `vk_format_from_pipe_format()`, `vk_format_aspects()`, plane helpers such as `vk_format_get_plane_count()` (`vk_format.h`).

## 12. Android glue and WSI

**Android** (`vk_android.c`): the gralloc wrapper (`vk_android_get_ugralloc()`), native-buffer images (`vk_android_get_anb_layout()`, `vk_android_import_anb()`, `vk_android_init_deferred_image()`), the swapchain hooks `vk_common_GetSwapchainGrallocUsage2ANDROID()`, `vk_common_AcquireImageANDROID()`, `vk_common_QueueSignalReleaseImageANDROID()`, hardware buffers (`vk_common_GetAndroidHardwareBufferPropertiesANDROID()`, `vk_android_get_ahb_layout()`), and external-format resolve (`vk_android_create_efr_rp()` and its siblings, used from `vk_render_pass.c` and `vk_graphics_state.c`; Turnip does not expose that extension at the pin). How each one behaves on the phone is in [15, section 6](15-turnip-on-android.md#6-window-system-integration-and-buffers-on-android).

**WSI** (`src/vulkan/wsi/`). `tu_wsi_init()` (`tu_wsi.cc`) calls `wsi_device_init()` with a proc-address callback, the instance drirc options and `sw_device = false`, then sets `supports_modifiers` and `can_present_on_device`. `wsi_device_init()` fetches every Vulkan function it needs (`CreateImage`, `AllocateMemory`, `QueueSubmit2`, `CmdCopyImage`, ...) through that callback, so swapchain work enters the driver through its public entry points and the full dispatch table. `wsi_create_image()` creates each swapchain image with `wsi->CreateImage` and a `struct wsi_image_create_info` in the pNext chain (Turnip reads its `scanout` flag in `tu_image.cc`), then allocates and binds memory the same way. Back ends: `wsi_common_x11.c`, `wsi_common_wayland.c`, `wsi_common_display.c`, `wsi_common_headless.c`, `wsi_common_win32.cpp`, `wsi_common_metal.c`.

| Read by WSI | Source | Effect |
|---|---|---|
| `MESA_VK_WSI_PRESENT_MODE` | `wsi_device_init()` | `fifo`, `relaxed`, `mailbox` or `immediate` replace the application's mode if the surface supports it (`wsi_swapchain_get_present_mode()`); since `b1cdebb7a41` it also turns present timing off |
| `MESA_VK_WSI_DEBUG` | `wsi_device_init()` | `buffer`, `sw`, `noshm`, `linear`, `dxgi`, `nowlts` |
| `MESA_VK_WSI_HEADLESS_SWAPCHAIN` | `wsi_device_init()` | Force a headless swapchain |
| drirc `adaptive_sync`, `vk_wsi_force_bgra8_unorm_first`, `vk_wsi_force_swapchain_to_current_extent`, `vk_wsi_disable_unordered_submits` | `wsi_device_init()` | |
| drirc `vk_x11_override_min_image_count`, `vk_x11_strict_image_count`, `vk_x11_ensure_min_image_count`, `vk_x11_ignore_suboptimal`, `vk_x11_dedicated_event_connection` | `wsi_x11_init_wsi()` | X11 swapchain image counts and events |
| drirc `vk_google_display_timing` | `wsi_instance_supports_google_display_timing()`, `wsi_common.c` | Expose `VK_GOOGLE_display_timing` when the enabled surface extensions are a mix of supported and possibly unsupported ones |

An Android-only Turnip build exposes no `VK_KHR_swapchain` ([15, section 6](15-turnip-on-android.md#6-window-system-integration-and-buffers-on-android)). The option `vk_xwayland_wait_ready` that the repository's container sets occurs in the pinned tree only in release notes: `41c9070e3a` ('vulkan/wsi/util: purge vk_xwayland_wait_ready', landed 4 Jul 2026) removed it, and Mesa main of 25 Apr 2026 (`642bed9eba`, V30's base) still declares it (`src/util/driconf.h`) and reads it in its X11 window-system code (`wsi_common_x11.c`) [log]. So V30's own Mesa may read it on the phone, if Turnip presents through that X11 code there [inferred] (chain D12.193, D12.506, O12.20).

**Frame pacing.** `vk_frame_pacer` (`6854f77017c`, written Jun 2026, merged Oct 2026) measures frame and queueing times for low-latency extensions; at the pin only RADV's anti-lag uses it [log].

## Invariants

- **I1.** The runtime base is the first member of every dispatchable driver object (`STATIC_ASSERT` in `VK_DEFINE_HANDLE_CASTS`, `vk_object.h`). Broken: the loader overwrites driver data; crash at the first call.
- **I2.** Hooks and fields on `vk_device` are set after `vk_device_init()`, which zeroes the struct (`vk_device.c`). Broken: a hook set earlier is silently NULL.
- **I3.** Queues are finished before `vk_device_finish()` (assert in it). Broken: assertion in debug, use-after-free in release.
- **I4.** `driver_submit` runs with the queue lock held and, in deferred and threaded modes, on whatever thread flushes (`vk_queue_submit_final()`). Broken: deadlock if the driver submits recursively; thread-local assumptions fail on KGSL.
- **I5.** At most one supported sync type is a timeline (assert in `get_timeline_mode()`).
- **I6.** A driver that bakes dynamic state into pipelines clears the matching `set` bits at bind (`tu_CmdBindPipeline()`); otherwise `SET_DYN_VALUE` drops a later identical `vkCmdSet*`. Broken: stale state after binding a pipeline with static state, then setting the old dynamic value again.
- **I7.** Everything that changes compiled code is in the cache key: the runtime hashes only what section 8 lists; the rest is the driver's job (`vk_pipeline_hash_shader_stage()`). Broken: a wrong shader from the cache after a key-relevant state change.
- **I8.** `dirty` is cleared by the driver after it emits state (`tu6_draw_common()`); during recording the runtime never clears it (only `vk_command_buffer_reset()` resets the whole state to defaults, through `vk_dynamic_graphics_state_clear()`).

## Pitfalls

- **P1.** Old pNext loops `vk_foreach_struct(ext, chain) { switch (ext->sType) ...` do not compile at the pin; port them to the three-argument form and read members through a typed pointer (`5ecf1f76324`) [log].
- **P2.** Overriding only the `vkFoo` (version 1) entry point leaves `vkFoo2` on `vk_common_*`, and the runtime's own internal callers use `vkFoo2` through the table; override the newest form.
- **P3.** Assuming `vkQueueSubmit2` submitted the work. In deferred mode (KGSL) a submit waiting on an unsignalled timeline is held until a later flush, so a hang can be a missing host signal, not a GPU problem.
- **P4.** Fixing a bug in `vk_render_pass.c` and testing on Turnip without `TU_DEBUG=dynamic`: the code is not on Turnip's normal path (`tu_CreateRenderPass2()`).
- **P5.** Reading application-owned pointers after the call returns. `3a8ab87f927` fixed this for sample locations in `vk_common_CmdBeginRenderPass2()`; any state the runtime or driver keeps past the call must be copied [log].
- **P6.** Using `VK_ENABLE_PIPELINE_CACHE=false` to "clear the cache": it clears nothing. It removes the in-memory object set of every `vk_pipeline_cache`, Turnip's internal `mem_cache` included, and with it the disk-cache lookup and the loading of application blobs (`vkGetPipelineCacheData` then returns no objects), so every pipeline compiles again; the disk cache is still written (`vk_pipeline_cache_add_object()`), and it changes timing.
- **P7.** Adding a feature bit before the compiler supports it: applications read the feature and send shaders that use it, the SPIR-V capability derived from it reaches `spirv_to_nir()` as allowed (section 5), and nothing in the runtime refuses the shader, so the backend may miscompile it.
- **P8.** An uninitialised runtime mutex can look fine on Linux and fail elsewhere (`db5503a26f7`) [log]; when adding a lock to a runtime struct, init and destroy it in the same commit.

## How to change it

**Add a device entry point to Turnip.** Define `tu_` plus the command name (or a `template <chip CHIP>` version followed by a `TU_GENX()` line) with the prototype the generator emits; no table edit is needed, the weak symbol becomes non-NULL. If a `vk_common_` version exists, check what it did that yours must also do (for example recording errors or updating dynamic state).

**Add an extension or feature.** Set it in `get_device_extensions()` and the feature bits in `tu_get_features()` (`tu_device.cc`), properties in `tu_get_properties()`; `vk_common_GetPhysicalDeviceFeatures2()` and `vk_common_GetPhysicalDeviceProperties2()` do the rest. If the extension adds dynamic state, the setter usually already exists in `vk_graphics_state.c`; add the consumer in Turnip's dirty tracking ([06, section 6](06-turnip-command-stream-and-state.md#6-dirty-tracking-and-tu6_draw_common)).

**Add a runtime dynamic state** (rare): the enum in `vk_graphics_state.h`, the field in `struct vk_dynamic_graphics_state`, the pipeline-state parsing in `vk_graphics_state.c`, the copy in `vk_dynamic_graphics_state_copy()`, the common `vkCmdSet*` setter (a `vk_common_` function), `vk_dynamic_graphic_state_to_str()`, then every driver that consumes it.

## How to check

- dEQP groups `dEQP-VK.pipeline.*` (dynamic state and libraries), `dEQP-VK.synchronization.*` and `dEQP-VK.synchronization2.*` (timelines and deferred submits), `dEQP-VK.pipeline.*.cache*` or `dEQP-VK.pipeline.creation_cache_control.*` (caches); how to run them is in [11, section 12](11-debugging-and-testing.md#12-tests).
- `MESA_VK_ENABLE_SUBMIT_THREAD=true` forces threaded submit on an assisted-timeline device (msm whose kernel has syncobj timelines, 6.15 or later), to separate ordering bugs from driver bugs; it has no effect on KGSL, whose mode is deferred.
- `TU_DEBUG=dynamic` routes render passes through the runtime, which isolates a bug to Turnip's pass code or to its dynamic-rendering code.
- A debug build turns on the handle-type asserts and the pNext loop check.

## In flux at the pin

- Extension tables and generators were reorganised in Nov 2026 (`20781acc45e` data classes, `3895a783982` beta extensions dropped, `1d75a60fd4e` feature bits sorted and grouped) [log]; generated names may shift.
- Descriptor-heap support (`vk_nir_lower_descriptor_heaps.c`) and its NIR intrinsics are being renamed and fixed (`a5c1b0fec71`, `d1aef667275`, Nov 2026) [log]; Turnip does not use it yet.
- New helpers: `vk_memory_budget` (`515a6b045b3`), `vk_device_memory::alignment` (`d0d6612b58e`), landed 25 and 29 Nov 2026 [log].
- Vulkan headers move almost monthly (1.4.368 on 6 Nov 2026, `10981f211f6`) [log].

## Terms

- **runtime base**: the `vk_*` struct embedded first in each driver object.
- **entry-point table**: generated list of a driver's functions, NULL where not defined (weak symbols).
- **dispatch table**: the merged table the loader calls through, per instance, physical device and device.
- **common entry point**: a `vk_common_*` implementation that fills a slot the driver left empty.
- **set / dirty**: the two bitsets of `vk_dynamic_graphics_state`: value known, value changed.
- **submit mode**: immediate, deferred, threaded or threaded on demand; how `vkQueueSubmit2` reaches `driver_submit`.
- **emulated timeline**: `vk_sync_timeline`, timeline semaphores built from binary syncs in user space.
- **cache object**: a keyed, reference-counted, serialisable entry of a `vk_pipeline_cache`.

## Not covered

- `vk_meta` beyond the fact that Turnip uses it for acceleration structures; `vk_cmd_queue` and command recording for emulated secondaries; video, acceleration-structure and BVH code; ray-tracing pipelines in `vk_pipeline.c`.
- `vk_sync_timeline.c`, `vk_drm_syncobj.c`, `vk_semaphore.c` and `vk_fence.c` internals beyond section 7; import and export of sync fds.
- `vk_image.c`, `vk_buffer.c`, `vk_sampler.c`, `vk_ycbcr_conversion.c` base objects.
- The WSI back ends' internals (X11 and Wayland presentation, display timing, present-wait).
- Not read in full: `vk_instance.c`, `vk_physical_device.c`, the generators' templates; `docs/vulkan/graphics-state.rst`, `base-objs.rst`, `renderpass.rst`, `command-pools.rst`.

<!-- anchors-ignore: tu_device_from_handle tu_device_to_handle tu_device_entrypoints tu_instance_entrypoints tu_physical_device_entrypoints tu_GetPhysicalDeviceProperties2 tu_GetPhysicalDeviceFeatures2 vk_common_device_entrypoints wsi_instance_entrypoints wsi_physical_device_entrypoints | generated by vk_entrypoints_gen.py and VK_DEFINE_HANDLE_CASTS at build time, or named to say they do not exist -->

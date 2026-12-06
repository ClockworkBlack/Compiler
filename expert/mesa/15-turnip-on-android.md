# Turnip on Android: the build, the two ways in, KGSL, buffers, options and packages

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you build Turnip for a phone; a launcher or emulator loads a "Turnip" driver package and something fails before the first frame; you need to know what the KGSL back end can and cannot do; you set options, read logs or look for caches on a phone without root; you are judging a pre-built package.
> **Read first:** [05](05-turnip-architecture.md) (the back-end interface `tu_knl`, the `TU_DEBUG` table), [11](11-debugging-and-testing.md) (how options and logs work, what a release build hides).
> **Covers:** `docs/android.rst`, `meson.options`, `meson.build`, `src/android_stub/`, `src/vulkan/meson.build`, `src/vulkan/runtime/vk_android.c`, `src/vulkan/runtime/vk_instance.c`, `src/vulkan/runtime/vk_device.c`, `src/vulkan/util/vk_extensions.py`, `src/util/u_gralloc/`, `src/util/os_misc.c`, `src/util/log.c`, `src/util/disk_cache_os.c`, `src/util/xmlconfig.c`, `src/util/u_process.c`, `src/freedreno/vulkan/` (`meson.build`, `tu_knl.cc`, `tu_knl_kgsl.cc`, `tu_device.cc`, `tu_image.cc`, `00-turnip-defaults.conf`), `src/freedreno/common/freedreno_devices.py`; third-party: libadrenotools and liblinkernsbypass (GitHub, read 3 Dec 2026), the whitebelyash package builder; this repository's `kit/` and `research/` files for the phone.

<!-- anchors-ignore: adrenotools_open_libvulkan hook_android_dlopen_ext hook_android_load_sphal_library linkernsbypass_namespace_dlopen_unique linkernsbypass_link_namespace_to_default_all_libs resolve_linker_symbols ADRENOTOOLS_DRIVER_CUSTOM ADRENOTOOLS_DRIVER_FILE_REDIRECT ADRENOTOOLS_DRIVER_GPU_MAPPING_IMPORT adrenotools_set_turbo libhook_impl libmain_hook useLegacyPackaging nativeLibraryDir customDriverDir customDriverName fileRedirectDir schemaVersion packageVersion driverVersion libraryName minApi TUGEN8_DRV_VERSION deck_emu tu_version.h meta.json ADPKG.md turnip_builder.sh libvulkan_wrapper WRAPPER_VK_VERSION WRAPPER_EMULATE_BCN __loader_dlopen android_dlopen_ext android_load_sphal_library hook_impl freedreno_turnip driconf_static.h dxvk_device_info.cpp dxvk_instance.cpp | third-party names (libadrenotools, liblinkernsbypass, the whitebelyash builder, GameNative's wrapper), not in the Mesa tree -->

## 1. The model in one screen

Turnip reaches an Android phone in one of two ways, and they are built the same way: an NDK cross-build with `-Dplatforms=android`, `-Dfreedreno-kmds=kgsl` and `-Dandroid-stub=true`, which yields `libvulkan_freedreno.so` in the build directory's `src/freedreno/vulkan/`.

```
 app ─► Android loader (/system/lib64/libvulkan.so)
          │  looks up the HAL module "HMI" in a vulkan.*.so
          ├─(1) system HAL: /vendor/lib64/hw/vulkan.<board>.so   needs root (remount /vendor)
          └─(2) libadrenotools: the app loads a PRIVATE copy of the loader in its own
                linker namespace, and hooks its dlopen of "vulkan." names to open the
                package's .so from the app's private files                       [web]
                       ▼
           HAL_MODULE_INFO_SYM ("Mesa 3D Vulkan HAL", vk_android.c)
                       ▼
           Turnip: tu_enumerate_devices() opens /dev/kgsl-3d0 → tu_knl_kgsl_load()
                       ▼
           Qualcomm's KGSL kernel driver (ioctls, timestamps, sync files)
```

What to remember:

- **An Android-platform build exports one symbol, `HMI`** (`src/vulkan/vulkan-android.sym`), not the desktop ICD entry points. It is a HAL module for Android's loader, not an ICD for the Khronos loader.
- **The KGSL back end is a different kernel interface from drm/msm**: its own allocation, timestamp-based sync with emulated timelines, one priority, no BO metadata. See section 5.
- **Without its own window-system code**: an Android-only build has no `tu_wsi.cc` and no `VK_KHR_swapchain` of its own. Android's loader implements the swapchain on top of `VK_ANDROID_native_buffer`, which the runtime's `vk_android.c` implements. See section 6.
- **`android-strict` is on by default** and hides every `VK_KHR_*` extension that the Android allow list does not admit at the build's `-Dplatform-sdk-version`. The level a package was built for decides which KHR extensions a game sees. See section 4.
- **Options come from the environment first, then from `debug.mesa.*` properties.** A launcher can set the environment. Over adb without root, only `debug.` properties can be set. Logs go to logcat with tags `TU` and `MESA`, but only on Android-platform builds.
- **A pre-built package is an unverifiable binary.** Its name says little about its source. Section 10 says what can be learnt about one.

## 2. Map

| File | What lives there | Start at |
|---|---|---|
| `docs/android.rst` | NDK cross file, the Pixel build example, replacing `/vendor` drivers, properties | "Building using the Android NDK" |
| `meson.options` | `platforms`, `platform-sdk-version` (default 35), `android-stub`, `android-strict`, `android-libbacktrace`, `freedreno-kmds` | the option names |
| `meson.build` | `ANDROID_API_LEVEL`, `ANDROID_STRICT`, the stub, `-fno-emulated-tls`, `HAVE_ANDROID_PLATFORM`, `use_xmlconfig` | `with_platform_android` |
| `src/android_stub/` | stub `hardware`, `log`, `nativewindow`, `sync` (and `backtrace`) libraries to link against | `README.md` |
| `src/vulkan/meson.build` | which symbols file and version script an Android build uses | `vulkan_api_def` |
| `src/vulkan/runtime/vk_android.c` | the HAL module, gralloc, native buffers, hardware buffers | `HAL_MODULE_INFO_SYM`, `vk_android_get_ugralloc()` |
| `src/vulkan/util/vk_extensions.py` | the Android allow list | `ALLOWED_ANDROID_VERSION`, `c_android_condition()` |
| `src/util/u_gralloc/` | gralloc back ends: CrOS, IMapper 4/5, libdrm, QCOM, fallback | `u_gralloc_create()` |
| `src/freedreno/vulkan/tu_knl.cc` | the KGSL enumeration entry | `tu_enumerate_devices()` |
| `src/freedreno/vulkan/tu_knl_kgsl.cc` | the whole KGSL back end | `tu_knl_kgsl_load()`, `kgsl_bo_init()`, `kgsl_queue_submit()` |
| `src/freedreno/vulkan/tu_image.cc` | native-buffer and hardware-buffer images | `tu_CreateImage()`, `tu_android_get_wsi_memory()` |
| `src/freedreno/vulkan/00-turnip-defaults.conf` | Turnip's per-engine and per-application workarounds | `engine_name_match` |
| `src/freedreno/common/freedreno_devices.py` | the A830 entry | `"Adreno (TM) 830"` |

## 3. Building for Android with the NDK

The documented procedure (`docs/android.rst`) is a Meson cross file pointing at the NDK's clang (`aarch64-linux-android34-clang` in the example), `lld`, and `[host_machine] system = 'android'`, then:

```sh src=docs/android.rst
    meson setup build-android-aarch64 \
        --cross-file android-aarch64 \
        -Dplatforms=android \
        -Dplatform-sdk-version=34 \
        -Dandroid-stub=true \
        -Dandroid-libbacktrace=disabled \
        -Degl=disabled \
        -Dgallium-drivers= \
        -Dvulkan-drivers=freedreno \
        -Dfreedreno-kmds=kgsl
    meson compile -C build-android-aarch64
```

Each option, and why:

| Option | Default | What it does in the code |
|---|---|---|
| `-Dplatforms=android` | `auto` (on an `android` host that means `x11` and `wayland`, because `system_has_kms_drm` lists `android`; but a build with `-Dfreedreno-kmds=kgsl`, Turnip as the only Vulkan driver and no Gallium DRM driver clears `system_has_kms_drm` first, and `auto` then stops with "Unknown OS android", `meson.build`) | Sets `with_platform_android` and `HAVE_ANDROID_PLATFORM`. It also makes the runtime build `vk_android.c` and export only `HMI`, makes logcat the default log sink (`mesa_log_init_once()`), and rules out xmlconfig, so drirc is compiled in. |
| `-Dplatform-sdk-version=N` | 35 ("Android15 version") | Becomes `ANDROID_API_LEVEL`. It gates the bare-name property lookup (`< 33`), the strict extension list (section 4), the `nativewindow`, IMapper and libbacktrace (`< 34`) dependencies (all three in non-stub builds only) and `-fno-emulated-tls` (`>= 29`). |
| `-Dandroid-stub=true` | false | Links against `src/android_stub/` stubs of `libhardware`, `liblog`, `libnativewindow` and `libsync`. The NDK lacks them, and the real ones are expected on the device (`src/android_stub/README.md`). With the stub, `dep_android_mapper4` and `dep_android_ui` stay `null_dep`, so **u_gralloc has no IMapper 4/5 back end** (section 6). |
| `-Dandroid-libbacktrace=disabled` | auto | Libbacktrace is only used below SDK 34 anyway, and as a real dependency only in non-stub builds (`meson.build`); with the stub it would only add `backtrace` to the stub libraries (`src/android_stub/meson.build`). |
| `-Dandroid-strict` | **true** | Defines `ANDROID_STRICT`: the allow-list filter of section 4. |
| `-Dfreedreno-kmds=kgsl` | `['msm']` | Compiles `tu_knl_kgsl.cc` and `-DTU_HAS_KGSL`. Choices: `msm`, `kgsl`, `virtio`, `wsl`. The comment above it in `meson.options` says the freedreno Gallium driver does not support KGSL ("zink with Turnip should be used instead"). |
| `-Degl=disabled`, `-Dgallium-drivers=` | | Leave out the GL stack. Turnip alone needs neither. |

**Output.** `libvulkan_freedreno.so` in the build directory's `src/freedreno/vulkan/` (the target is `shared_library('vulkan_freedreno', ...)` in `src/freedreno/vulkan/meson.build`, and Meson adds the `lib` prefix; `libname_prefix` there only names the ICD JSON file). For the `/vendor` route, the loader wants the SONAME to match the file name, so the docs use `patchelf --set-soname vulkan.sdm710.so` before pushing to `/vendor/lib64/hw/`. That route needs `adb disable-verity` and `adb remount`, which a locked retail phone does not allow [inferred].

**Different from a Linux build:**

- there is no `tu_wsi.cc`: `tu_wsi` is set only for X11, Wayland, or KMS without Android;
- there is no `VK_KHR_display` path on KGSL: `tu_knl_kgsl_load()` fails with "I can't KHR_display";
- `allow-kcmp` is disabled automatically ("seccomp kills the process", `meson.build`);
- `thrd_create` comes from Android's C11 threads;
- the disk cache is off by default (section 8).

CI builds with NDK r29 at SDK 35 with `freedreno-kmds=msm,virtio`: KGSL is not built in the Android CI job (see [11](11-debugging-and-testing.md#12-tests)).

## 4. The Android allow list: why a package can hide KHR extensions

With `ANDROID_STRICT`, three runtime functions filter through `vk_android_allowed_device_extensions` / `vk_android_allowed_instance_extensions`: `vk_common_EnumerateDeviceExtensionProperties()` (`vk_physical_device.c`), `vk_device_init()` (`vk_device.c`, which returns `VK_ERROR_EXTENSION_NOT_PRESENT` "%s not supported") and the instance equivalents (`vk_instance.c`). The table is generated from `c_android_condition()`:

```python src=src/vulkan/util/vk_extensions.py
    def c_android_condition(self):
        # if it's an EXT or vendor extension, it's allowed
        if not self.name.startswith(ANDROID_EXTENSION_WHITELIST_PREFIXES):
            return 'true'

        allowed_version = ALLOWED_ANDROID_VERSION.get(self.name, None)
        if allowed_version is None:
            return 'false'

        return 'ANDROID_API_LEVEL >= %d' % (allowed_version)
```

The prefixes are `VK_KHX`, `VK_KHR`, `VK_GOOGLE` and `VK_ANDROID`. So:

- Every `VK_EXT_*` and vendor extension passes.
- A `VK_KHR_*` extension that is **missing from the list never shows**, whatever the level. At the pin that includes `VK_KHR_present_id2`, `VK_KHR_present_wait2`, `VK_KHR_swapchain_maintenance1` and `VK_KHR_maintenance11`. `VK_KHR_performance_query` and the video ones are commented out ("blocked by testVulkanBlockedExtensions").
- The levels at the pin: `VK_KHR_maintenance5`, `VK_KHR_maintenance6` and `VK_KHR_load_store_op_none` are 35. `VK_KHR_maintenance7`, `VK_KHR_pipeline_binary` and `VK_KHR_compute_shader_derivatives` are 36. `VK_KHR_robustness2`, `VK_KHR_maintenance8`, `VK_KHR_maintenance9`, `VK_KHR_maintenance10`, `VK_KHR_unified_image_layouts` and `VK_KHR_depth_clamp_zero_one` are 37 ("on Vulkan Profile Android 17 allow list", added in `078f58e7252`, 16 Mar 2026). Turnip itself exposes all of these except `VK_KHR_pipeline_binary` and `VK_KHR_maintenance10`, which `get_device_extensions()` (`tu_device.cc`) does not list at the pin.

Why it matters for this repository: DXVK at its pin requires `khrMaintenance5`, `khrMaintenance6`, `khrLoadStoreOpNone` and `khrSwapchain`, and fails device creation with "Device does not support required feature" otherwise (DXVK's `dxvk_device_info.cpp`, `ENABLE_EXT(..., true)`). **A strict build at the documented `-Dplatform-sdk-version=34` hides the first three**, so it cannot run current DXVK [inferred from both sources]. The optional `khrMaintenance7`–`9` stay hidden below 36 or 37 (Turnip does not expose `VK_KHR_maintenance10` at any level). Under a Wine launcher, `VK_KHR_swapchain` comes from whatever sits between the game and Turnip, not from Turnip (section 6).

The reason for the filter: Android CTS fails a driver that exposes KHR extensions the platform release does not know (`testNoUnknownExtensions` in the list comments). A driver package loaded by one app does not have to pass CTS. `-Dandroid-strict=false` turns the filter off, at the cost the option text names: "may cause CTS failures or other problems" (`meson.options`).

## 5. The KGSL back end, from the Android side

**Detection.** `tu_CreateInstance()` sets `physical_devices.enumerate = tu_enumerate_devices`, and `enumerate_physical_devices_locked()` (`vk_instance.c`) calls it before any DRM scan. `tu_enumerate_devices()` (`tu_knl.cc`) opens `/dev/kgsl-3d0` with `O_RDWR | O_CLOEXEC`:

- if the node is missing (`ENOENT`), it returns `VK_ERROR_INCOMPATIBLE_DRIVER` and the DRM scan runs;
- for any other open error it returns "failed to open device %s";
- if `tu_knl_kgsl_load()` fails, that error ends enumeration, with no DRM fallback.

`tu_knl_kgsl_load()` then works through these steps:

1. Opens `/dev/dma_heap/system`, else `/dev/ion` (probing legacy ION with `ION_IOC_FREE`). If neither opens it only warns: "Unable to open neither %s nor %s, VK_KHR_external_memory_fd would be unavailable".
2. Reads the properties `KGSL_PROP_DEVICE_INFO`, `KGSL_PROP_UCHE_GMEM_VADDR`, `KGSL_PROP_HIGHEST_BANK_BIT` and `KGSL_PROP_UBWC_MODE`. Any failure means `VK_ERROR_INITIALIZATION_FAILED`, with no message. `KGSL_PROP_UCHE_TRAP_BASE` falls back to `0x1fffffffff000`.
3. Takes `dev_id.chip_id` from `info.chip_id`. The A830 is matched by its KGSL chip id `0x44050001` (`freedreno_devices.py`). It derives a decimal `gpu_id` from the top three bytes, which on a7xx/a8xx is not a model number. It checks GMEM with `fd_dev_check_gmem_size()` and lets `TU_GMEM` override the size.
4. Probes features by trial ioctls:
   - `has_set_iova` (`KGSL_MEMFLAGS_USE_CPU_MAP`);
   - `has_cached_coherent_memory` (`KGSL_MEMFLAGS_IOCOHERENT` with write-back), with the comment "the GPU itself may not support it";
   - `has_sparse` = `kgsl_is_virtual_bo_supported()` (a VBO plus a `GPUMEM_BIND_RANGES`), with a 256 GiB VA fallback when `KGSL_PROP_GPU_VA64_SIZE` is missing (`b10b47de3d9`);
   - `has_raytracing` (`KGSL_PROP_IS_RAYTRACING_ENABLED`);
   - `has_gpu_timestamp` (`IOCTL_KGSL_READ_CALIBRATED_TIMESTAMPS`).
5. Maps the UBWC version to the swizzle and macrotile settings. An unknown version fails: "unknown UBWC version 0x%x". GPUs 635, 663 and 680 get hard-coded overrides ("kgsl unfortunately hardcodes some settings").

These failures go through `vk_errorf()`, so a release build prints them only to an application's debug messenger (see [11](11-debugging-and-testing.md#4-where-messages-go-and-what-a-release-build-hides)).

**Buffers.**

- `kgsl_bo_init()` maps Vulkan memory properties to KGSL cache modes: cached means write-back, with `KGSL_MEMFLAGS_IOCOHERENT` if it is also coherent; anything else is write-combine.
- It uses `IOCTL_KGSL_GPUMEM_ALLOC_ID`, or `IOCTL_KGSL_GPUOBJ_ALLOC` when a flag needs the upper 32 bits. `KGSL_MEMFLAGS_FORCE_32BIT` was silently dropped before `df911094d36` (written 5 Nov, landed 12 Nov 2026).
- Exportable memory (`TU_BO_ALLOC_SHAREABLE`) is allocated from the dma-heap or ION and then imported (`IOCTL_KGSL_GPUOBJ_IMPORT`, `KGSL_USER_MEM_TYPE_DMABUF`). It rejects a fixed capture address ("cannot allocate an exportable BO with a fixed address").
- A KGSL-native BO is mapped by `mmap` of `/dev/kgsl-3d0` at offset `id << 12` (`kgsl_bo_map()`); an imported one through its dma-buf fd.
- `9f955af118d` (22 Jul 2026) fixed a leak of every exportable allocation's dma-buf fd.

**Submission and sync.**

- Each queue is a KGSL draw context (`IOCTL_KGSL_DRAWCTXT_CREATE` with `KGSL_CONTEXT_PREAMBLE` and `KGSL_CONTEXT_NO_GMEM_ALLOC`).
- A submit is one `IOCTL_KGSL_GPU_COMMAND` with `KGSL_CMDBATCH_SUBMIT_IB_LIST` and **at most one syncpoint**. `kgsl_syncobj_merge()` folds all waits into one: the highest timestamp if they are all on one queue, otherwise sync files merged with `sync_merge("tu_sync", ...)`.
- Sparse binds go through `IOCTL_KGSL_GPU_AUX_COMMAND`.
- A submit with no commands but with waits is handled separately, because "the kernel will not advance the GPU timeline if a submit with no commands is made".
- The binary sync type `vk_kgsl_sync_type` is a queue plus a timestamp, or a sync-file fd. Timelines are `vk_sync_timeline_get_type(&vk_kgsl_sync_type)`, which is **emulated**: `get_timeline_mode()` returns `VK_DEVICE_TIMELINE_MODE_EMULATED` and the device runs `VK_QUEUE_SUBMIT_MODE_DEFERRED` (`vk_device.c`). There is no submit thread, and `MESA_VK_ENABLE_SUBMIT_THREAD` has no effect, because it is read only in assisted mode.

**What KGSL lacks compared with drm/msm** (compare `kgsl_knl_funcs` with `msm_knl_funcs`, and the load code):

- no `bo_set_metadata` / `bo_get_metadata`, so an exported image's modifier is not attached to the dma-buf;
- `submitqueue_priority_count = 1`, so there is one priority level;
- no `VK_KHR_display`;
- no perf-counter selection (`is_perf_cntr_selectable = false`);
- no suspend count (`kgsl_device_get_suspend_count()` returns 0);
- devcoredump is not used, see [11](11-debugging-and-testing.md#10-faults-hangs-and-device-loss).

In return it has calibrated timestamps (`e4415d24616`, landed 11 Nov 2026) and Perfetto clock sync. Preemption is "always supported on kgsl".

**Failure modes and their messages** (all in `tu_knl_kgsl.cc`):

| Situation | Code | Message | Result |
|---|---|---|---|
| Wait times out | `kgsl_timestamp_error()` | none | `VK_TIMEOUT` |
| Fault, detached context, deadlock (`EPROTO`, `ENOENT`, `EDEADLK`) | `kgsl_timestamp_error()` | "KGSL timestamp %s failed: context %u, timestamp %u, errno %d (%s)" | device lost |
| Submit ioctl fails | `kgsl_queue_submit()` | "submit failed: %s" / "bind submit failed: %s" | device lost |
| Reset status says guilty | `kgsl_device_check_status()` | "GPU faulted or hung" (emulated queues skipped) | device lost |
| Reset status unreadable | `kgsl_device_check_status()` | "Failed to get GPU reset status" | device lost |
| Allocation | `kgsl_bo_init()` | "GPUMEM_ALLOC_ID failed (%s)", "GPUOBJ_ALLOC failed (%s)", "DMA_HEAP_IOCTL_ALLOC failed (%s)", "Failed to import dma-buf (%s)" | `VK_ERROR_OUT_OF_DEVICE_MEMORY` |
| Sync file | `kgsl_sync_error()` and the wait functions | "KGSL %s failed: %s", "KGSL sync FD wait failed: fd %d, errno %d (%s)" | per errno |

The September–November 2026 series of `tu/kgsl` fixes (`6cb65e61325` "Always round up the wait timeout", `e984ef294ea`, `1da50a1b940` "Correctly merge timestamps and sync files", `baa85bd0782` "Fix single-queue timestamp waits in wait_any") shows that the wait paths were still being fixed in the 2026 release cycle. **A package built before them has those bugs** [inferred].

## 6. Window-system integration and buffers on Android

**What Turnip exposes.** `get_device_extensions()` sets `ANDROID_native_buffer` and `ANDROID_external_memory_android_hardware_buffer` to `has_gralloc = vk_android_get_ugralloc() != NULL`. `KHR_swapchain`, `KHR_swapchain_maintenance1`, `KHR_swapchain_mutable_format`, `KHR_present_id`/`KHR_present_id2` and `KHR_present_wait`/`KHR_present_wait2` exist only under `TU_USE_WSI_PLATFORM`, which an Android-only build does not define (`tu_wsi.h`).

**The native-buffer protocol** (`vk_android.c`). The loader allocates the gralloc buffers and asks the driver about usage through `vk_common_GetSwapchainGrallocUsage2ANDROID()`, which maps colour-attachment and sampled usage to gralloc1 producer and consumer bits and adds front-buffer usage for shared images. Then:

- **Acquire:** `vk_common_AcquireImageANDROID()` imports the native fence fd into the semaphore and/or fence (dup'ing it when both are given). It "takes ownership of the fence file descriptor" even on failure, unlike `vkImportSemaphoreFdKHR`.
- **Release:** `vk_common_QueueSignalReleaseImageANDROID()` submits the waits and signals a per-queue exportable semaphore (`vk_anb_semaphore_init_once()`), then exports it as a sync file for the compositor.
- **Images:** `tu_CreateImage()` defers native-buffer aliases and hardware-buffer images (`vk_android_init_deferred_image()`). For a native buffer it asks gralloc for the layout (`vk_android_get_anb_layout()`, an explicit DRM modifier and plane offsets and strides), then imports the dma-buf (`vk_android_import_anb()`). Disjoint planes are refused: "disjoint planes (info.offsets[%zu] == 0) unsupported". `tu_image_init()` honours `DRM_FORMAT_MOD_LINEAR` (linear) and `DRM_FORMAT_MOD_QCOM_COMPRESSED` (UBWC forced on).

**Which gralloc.** `u_gralloc_create(U_GRALLOC_TYPE_AUTO)` tries back ends in this order: CrOS, IMapper 4/5 (only when built with the mapper or `ui` libraries), libdrm, QCOM, fallback. **The fallback always succeeds**, so `has_gralloc` is true on any phone, even "No gralloc hwmodule detected". For non-YUV formats the fallback reports one plane ("the rest of the code isn't ready yet to deal with modifiers") and a stride of the handle's pixel stride times the HAL format's bytes per pixel (`fallback_gralloc_get_buffer_info()`, `u_gralloc_fallback.c`). Its modifier is `DRM_FORMAT_MOD_INVALID`, except in a build with Turnip or freedreno (`HAS_FREEDRENO`): there, a handle that carries Qualcomm's `gmsm` magic gets `DRM_FORMAT_MOD_QCOM_COMPRESSED` or `DRM_FORMAT_MOD_LINEAR` from its UBWC flag. With `MOD_INVALID`, `tu_image_init()` uses Turnip's own tiling and UBWC rules.

A stub (NDK) build cannot have the IMapper back end. On a phone whose gralloc is only reachable through IMapper, the CrOS, libdrm and QCOM back ends each need a legacy `hw_get_module(GRALLOC_HARDWARE_MODULE_ID)` module with a matching name or author, which may not exist, and then layout agreement with the allocator rests on the fallback: its `gmsm` handle check if the handle has one, otherwise its guess [inferred]. The `MESA` log lines say which one was chosen: "Using IMapper v4 API" or "Using IMapper %d API", "Using gralloc0 CrOS API", "Using QCOM gralloc ...", or "Using fallback gralloc implementation". The QCOM and libdrm back ends create a fallback for themselves, so "Using fallback gralloc implementation" also follows their line; only on its own does it mean the fallback was chosen.

**Inside a Wine-based launcher** the game does not use Android's swapchain directly. The repository's container sets `vk_xwayland_wait_ready=false` and `WRAPPER_VK_VERSION` and other wrapper variables (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`) [F7]. That suggests an X11/Wayland-style swapchain provided by the launcher's wrapper layer on top of the driver [inferred]. The Mesa side shows only that an Android-platform Turnip provides no `VK_KHR_swapchain` itself. Which layer implements present, and with what present modes, is not visible in this tree [lead: read the launcher's wrapper source].

## 7. libadrenotools: how a package is loaded without root [web]

Source: https://github.com/bylaws/libadrenotools (master, newest commit `8fae8ce`, 10 Sep 2024, read 3 Dec 2026) and https://github.com/bylaws/liblinkernsbypass (newest `aa39758`, 7 Sep 2024). Its README says it supports Android 9+ on Arm64, is "not for end users", and must be used by each app explicitly.

- **Entry:** `adrenotools_open_libvulkan()` takes a dlopen mode, feature flags (`ADRENOTOOLS_DRIVER_CUSTOM`, `ADRENOTOOLS_DRIVER_FILE_REDIRECT`, `ADRENOTOOLS_DRIVER_GPU_MAPPING_IMPORT`), and directories for temporary libraries, hook libraries (must be the app's `nativeLibraryDir`, with `useLegacyPackaging = true`) and the custom driver (`customDriverDir`, which must not be on shared storage: dlopen refuses libraries other apps can write).
- **Mechanism:**
  1. liblinkernsbypass finds the linker's private `__loader_dlopen` and calls it as if from libdl. That lets it create a namespace ("adrenotools-libvulkan") linked to all default-namespace libraries.
  2. It loads `libmain_hook.so` (linked `-z global`), which exports `android_dlopen_ext` and `android_load_sphal_library`.
  3. It loads a uniquely-renamed private copy of `/system/lib64/libvulkan.so` (soname digits patched, through memfd on API 29+).
  4. When that copy opens a file whose name contains "vulkan.", `hook_android_dlopen_ext()` loads `customDriverName` from `customDriverDir` instead. If that fails it falls back to the system driver, logging under tag `hook_impl`: "hook failed: failed to load custom driver: %s!".
- **The package:** a zip with `meta.json` and the driver `.so` (ADPKG.md; that file could not be re-found on 3 Dec 2026, so the field list is a [lead], though the whitebelyash builder's `meta.json` in section 10 has the same fields). Required fields are `schemaVersion`, `name`, `author`, `packageVersion`, `vendor` ("Qualcomm" or "Mesa"), `driverVersion` and `minApi`, plus an optional `libraryName`. The library itself never reads `meta.json`: the app does.
- **Limits:** liblinkernsbypass's constructor does nothing below API 28. It makes libdl's `dlopen` page writable and executable, and its `mprotect` targets the address of a local variable, not the function (`resolve_linker_symbols()`, read in the source). On an Android 17 beta Pixel the constructor dies with SIGILL in `libdl.so` because of BTI. The reports are libadrenotools issue #26 and liblinkernsbypass issue #5 "Android 17 might be the end of the line", both opened 9 Nov 2026, still open on 3 Dec 2026. Fixes: liblinkernsbypass PR #6 (open), libadrenotools PR #27 (draft), and ppsspp's merged "no custom drivers on 17+". GameNative merged its own lazy-resolution fix in PR #2520 (26 Nov 2026), "Android 17 is not tested" (https://github.com/utkarshdalal/GameNative/pull/2520, read 3 Dec 2026). The owner's phone runs Android 16 (`research/STATE.md`) [F7].

**Why Turnip works through this path:** the driver sees an ordinary Android loader calling `HMI` (section 1), and the KGSL node is open to apps [inferred: the repository's probe ran on it unrooted, `kit/wine/results/2026-12-02-d3d12-probe-1.txt`].

## 8. Options, logs and caches on a phone

**Options.**

- `os_get_option()` calls `getenv()` first. On `DETECT_OS_ANDROID` builds, if the variable is unset (`getenv()` returns NULL; a variable set to an empty string counts as set) it calls `os_get_android_option()`, which adds `mesa.` unless the name starts with `MESA_`, lowercases, turns `_` into `.`, and tries `debug.`, then `vendor.`, then the bare name, the last only `#if ANDROID_API_LEVEL < 33`. So `TU_DEBUG` is `debug.mesa.tu.debug`, and `MESA_SHADER_CACHE_DIR` is `debug.mesa.shader.cache.dir`.
- `docs/android.rst`: "The `debug.` prefix can be used without `root`, while `vendor.` and `mesa.` prefixes require `root`". Properties apply to processes started after they are set, and do not survive a reboot.
- A launcher passes the environment directly, and it wins over properties. Full detail is in [11](11-debugging-and-testing.md#3-how-options-are-read-and-when).

**Logs.**

- `mesa_log_init_once()` picks the Android logger only `#ifdef HAVE_ANDROID_PLATFORM`, otherwise stderr (`MESA_LOG=android` cannot select it in a non-Android build: `logger_android` is compiled only there). Turnip's tag is `TU` and everything else is `MESA`.
- The default level is info in release builds (`MESA_DEFAULT_LOG_LEVEL`).
- `adb logcat` shows these lines without root. The launcher's own log may hold stderr instead, if the driver was built for a non-Android platform [inferred].

**Caches.**

- `disk_cache_enabled()` is off by default on `DETECT_OS_ANDROID` ("the EGL layer uses EGL_ANDROID_blob_cache"). Turning it on needs `MESA_SHADER_CACHE_DISABLE=false`, which the repository's GameNative container sets [F7] (`kit/f7kit/manifest.py`, and the probe environment).
- The directory is `MESA_SHADER_CACHE_DIR`, then `XDG_CACHE_HOME`, then `$HOME/.cache`, then the passwd home, each plus `mesa_shader_cache` (multi-file is the default) (`disk_cache_generate_cache_dir()`). Under a launcher it therefore follows the `HOME` the launcher gives the game process. Its location on the phone is not recorded in this repository [lead: `adb shell run-as` does not work on a release app, so look in the launcher's own file browser].
- The keys include the driver's build id and chip id (`tu_device_get_cache_uuid()`). **A new package invalidates the cache.** A fork that sets `-Dtu-build-id` can break that, see [11](11-debugging-and-testing.md#13-bisecting-a-driver-package-on-a-phone).
- Banana Native's pipeline cache is emptied by a new Qualcomm driver (`research/STATE.md`) [F7]. That is the same idea one layer up.

**drirc.**

- `use_xmlconfig` is refused with the Android platform, so `driParseConfigFiles()` runs `parseStaticConfig()` over the confs compiled in (`driconf_static.h`). No file on the phone is read and `~/.drirc` does not apply.
- Matching uses `VkApplicationInfo`. DXVK passes the exe name as `pApplicationName` and "DXVK" as the engine (DXVK's `dxvk_instance.cpp`), and Turnip's entries match `engine_name_match="DXVK|vkd3d"` and `application_name_match` (`00-turnip-defaults.conf`). **So per-game Turnip workarounds work under Wine without the process name.** For DXVK and vkd3d they set `tu_autotune_algorithm` to `prefer_sysmem`, `tu_emulate_alpha_to_coverage` and the round-to-nearest-even texture coordinates.
- `executable=` rules use `util_get_process_name()`. In a Wine process with a `\`-separated `program_invocation_name` that contains no `/`, that is the part after the last backslash, for example the game's `.exe` (`__getProgramName()`) [inferred for a launcher]. In a zygote-forked Android app on bionic, what `getprogname()` or `program_invocation_name` returns was not checked [lead: set `MESA_DRICONF_EXECUTABLE_OVERRIDE` or `MESA_PROCESS_NAME` to force it].
- `engine_name_match="android framework"` turns on `tu_emulate_second_queue`. That matters only when Turnip is the system HAL.

## 9. The Adreno 830 at the pin, and this phone

**Table entry** (`freedreno_devices.py`):

- Chip ids: `0xffff44050000` and `0xffff44050001` ("Adreno (TM) 830", drm/msm), `0x44050001` "Adreno (TM) 830" (KGSL), `0x44050100` "Adreno (TM) 831" (KGSL).
- Generation and property sets: `CHIP.A8XX` with `a7xx_base`, `a7xx_gen3`, `a8xx_base`, `a8xx_gen1`, `a8xx_vpc_cache_lg`.
- Sizes: `gmem_size` 12 MiB, `num_ccu` 6, `num_slices` 3, tiles aligned 96 × 32.

History:

- `2061a5ee618` (landed 19 Aug 2026) added the A830v1 chip id;
- `712e23c1b30` (landed 25 Nov 2026) gave it the same name under both kernels;
- `f6e1717e242` "Fix gen8 fibers_per_sp" and `791d6d0fafe` (both landed 24 Nov 2026) show the gen8 entries still changing.

**Turnip names itself "Turnip Adreno (TM) 830"** (the `Turnip` prefix in `tu_physical_device_init()`), reports `deviceID` = chip id and `driverID` `VK_DRIVER_ID_MESA_TURNIP`. The unfinished A8xx work (GMEM, LRZ, the split indirect draws) is in [10](10-adreno-hardware-generations.md) and [12](12-bleeding-edge-2026.md).

**What this repository says** [F7 unless marked]:

- **The phone:** SM-F966U1, Adreno 830, Android 16 (SDK 36), Qualcomm driver 512.800.39 (`0x80320027`), no root (`research/STATE.md`).
- **Ocarina** runs on Qualcomm's driver, not Turnip (`banana/README.md`).
- **The DirectX 12 probe** of 2 Dec 2026 ran with Graphics Driver "Wrapper" and version "Turnip Gen8 V30", "GameNative's default for Adreno 8xx" (`kit/wine/ENHANCED.md`, `kit/manifests/gtav-legacy.json`). That is the container setting: `kit/wine/ENHANCED.md` notes that the probe file does not record the driver version. The environment was `TU_DEBUG=noconform,nolrz`, `MESA_SHADER_CACHE_DISABLE=false` and `WRAPPER_VK_VERSION=1.3.284` (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`). At the pin `noconform` matches nothing (see [11](11-debugging-and-testing.md#5-mesa-wide-and-runtime-switches-that-matter-for-a-vulkan-driver)).
- **The adapter the probe saw** was "Adreno (TM) 830 ()", vendor 0x5143, device 0x0001, not "Turnip Adreno (TM) 830" and `0x44050001`. Something between Turnip and DXGI changed the name and id, or the build is not upstream-named [inferred]. 0x0001 is the low 16 bits of 0x44050001, which fits a layer that narrows the id to 16 bits [inferred]. The probe does not print the Vulkan `driverID`, so **it does not prove which driver ran** [lead: print `VkPhysicalDeviceDriverProperties` in the probe].
- **"Turnip Gen8 V38"** is named as an optional comparison (`kit/wine/ENHANCED.md`). Report notes also mention "Turnip v27.0.0-R1" and Banana Native's "Turnip v27.0.0-R3" (`research/fps/notes/gtav-translation-stack.md`, `research/objects/04-test-and-diagnosis.md`; report labels, not phone logs).

## 10. Who builds packages, and what cannot be verified [web]

- **whitebelyash.**
  - https://github.com/whitebelyash/mesa-tu8 (read 3 Dec 2026) now only points elsewhere: "Moved here now: https://github.com/whitebelyash/mesa-unified/tree/turnip/gen8".
  - The package builder is https://github.com/whitebelyash/AdrenoToolsDrivers. The `freedreno_turnip-CI` address resolves there. Its README says the builds are based on `mesa-unified` `turnip/gen8` "to properly or improperly support some Adreno 8XX GPUs till the support reaches upstream", and that "A8XX support is fine except gralloc".
  - Its release list (read 3 Dec 2026; the dates have no year) has "Mainline Turnip v30" (29 Jul, "Rebase onto upstream which is now 26.3-devel"), v31 (7 Aug) and v32 (19 Sep), plus "Stable Turnip v1/v2" from a "turnip/26.2" branch.
  - Each release says "Please don't report issues to Mesa".
  - The notes list fork-only changes: `TU_DEBUG=deck_emu` (spoof a Steam Deck; no such flag at the pin), "unmerged/draft timeline sync MR applied" (from v27), "Disable concurrent binning" (v26), and "GMEM rendering produces glitchy picture on A830 (write page faults), disable it with `TU_DEBUG=sysmem`".
  - The builder script on `main` (read 3 Dec 2026):
    - NDK r29, `-Dplatforms=android`, `-Dandroid-stub=true`, `-Dfreedreno-kmds=kgsl`, `-Dvulkan-beta=true`, `-Dbuildtype=release`;
    - `-Dplatform-sdk-version` passed twice (34, then 36; the later value should win [inferred]), with `android-strict` left at its default, so **the 37-level KHR extensions of section 4 are hidden** [inferred];
    - a `meta.json` with `"vendor": "Mesa"`, `"minApi": 28`, `"libraryName": "libvulkan_freedreno.so"`;
    - a fork-only `TUGEN8_DRV_VERSION` written to `tu_version.h`, absent at the pin;
    - a second "turnip-sync" package with extra patches.
- **K11MCH1.** https://github.com/K11MCH1/AdrenoToolsDrivers (read 3 Dec 2026) serves Skyline, Strato, Vita3K, Dolphin, PPSSPP and "Winlator Bionic". It says its Turnip drivers "are compiled from Mesa" and its Qualcomm ones "extracted from" devices. That second category is proprietary: never copy one into this repository.
- **What is not shown:**
  - Which build GameNative's "Turnip Gen8 V30" is. It is probably **not** whitebelyash's "Mainline Turnip v30" (29 Jul): a release with the exact name "Turnip Gen8 V30" is in StevenMXZ/Adreno-Tools-Drivers (https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/gen_8_v30, read 3 Dec 2026), "build from" whitebelyash's older `mesa-tu8`, "Experimental support for A8xx GPUs", dated 1 May 2026 in this repository's notes (`research/fps/notes/gtav-translation-stack.md`, row translation-stack-26) [inferred from the identical name; lead: compare GameNative's hosted copy, through its driver list or download URL].
  - The commit-level difference between `mesa-unified` `turnip/gen8` and upstream at the pin was not diffed [lead: `git clone --filter=blob:none` of that branch into scratch, then `git log --oneline` against the pin].
  - Whether a given zip was built from the source it names: no package carries a reproducible-build record. The `.so`'s `driverInfo` ("Mesa " `PACKAGE_VERSION` `MESA_GIT_SHA1`) and the build-id note are the only internal clues, and a fork can set both.

## Invariants

- **I1.** An Android-platform build exports only `HMI` (`src/vulkan/vulkan-android.sym`). An ICD-style loader (glibc Khronos loader) cannot use it. If you load it anyway, `dlsym(vk_icdGetInstanceProcAddr)` fails.
- **I2.** KGSL sync has at most one syncpoint per `IOCTL_KGSL_GPU_COMMAND`. `kgsl_syncobj_merge()` must reduce all waits to one. If it gets this wrong, waits are lost silently: the fix was `1da50a1b940`.
- **I3.** `vk_common_AcquireImageANDROID()` owns `nativeFenceFd` in every outcome. If the fd is closed twice or leaks, fds run out or the compositor stalls.
- **I4.** With `ANDROID_STRICT`, `vk_device_init()` refuses what enumeration hid. An app that enables a hidden KHR extension blindly fails with `VK_ERROR_EXTENSION_NOT_PRESENT`.
- **I5.** On KGSL, timelines are emulated and submits are deferred (`VK_QUEUE_SUBMIT_MODE_DEFERRED`). Wait-before-signal is held in the runtime, not in the kernel.

## Pitfalls

- **P1.** Following `docs/android.rst` literally (`-Dplatform-sdk-version=34`, strict) hides `VK_KHR_maintenance5`/`6` and `VK_KHR_load_store_op_none`, and current DXVK then refuses the device (section 4).
- **P2.** Treating a Linux/X11 Turnip build and an Android-platform build as interchangeable. They differ in exported symbols, log sink, drirc source and WSI (sections 3, 6 and 8).
- **P3.** Setting `mesa.tu.debug` or `vendor.mesa.tu.debug` without root, or a bare property on an SDK ≥ 33 build: neither is read. Use `debug.mesa.tu.debug`.
- **P4.** Trusting the adapter name as proof of the driver (section 9). Check the `driverID` or the `TU` lines in logcat.
- **P5.** Reporting a fork package's bug to Mesa. The fork asks for this not to happen, and the bug may be in a fork-only patch (section 10).
- **P6.** `kgsl_bo_init()` silently lost `KGSL_MEMFLAGS_FORCE_32BIT` until `df911094d36` (written 5 Nov, landed 12 Nov 2026). The lesson: flags above bit 31 need `IOCTL_KGSL_GPUOBJ_ALLOC`.

## How to change it

- **A KGSL feature or fix.** Edit `tu_knl_kgsl.cc` only, behind a probe in `tu_knl_kgsl_load()` modelled on `kgsl_is_memory_type_supported()`, and keep msm untouched. Exemplars: `b10b47de3d9` (VA fallback) and `e4415d24616` (calibrated timestamps). No CI job runs KGSL, so test on a device and say so in the merge request (see [11](11-debugging-and-testing.md#12-tests) and the AI rules).
- **An Android buffer path.** Edit `vk_android.c` (shared by all drivers), then the Turnip hook in `tu_image.cc`. Exemplar: `c035bdfaa1f` "vulkan/android: Force linear for depth AHBs when compression disabled".
- **A new allow-list level.** Edit `ALLOWED_ANDROID_VERSION` with its CTS source in a comment, as `078f58e7252` did.

## How to check

```sh
# without root, over adb: options for apps started after this
adb shell setprop debug.mesa.tu.debug startup
adb shell setprop debug.mesa.log.level debug
adb logcat -s TU MESA hook_impl
# "Found compatible device '/dev/kgsl-3d0'." = Turnip on KGSL started (TU_DEBUG=startup)
# "Using QCOM gralloc ..." / "Using fallback gralloc implementation" alone = which gralloc (section 6)
# "hook failed: failed to load custom driver" = libadrenotools fell back to the system driver
adb shell getprop ro.build.version.sdk      # the API level the package must allow
```

What adb cannot show on a locked phone: files inside another app's private storage (the package `.so`, its cache), `/sys/kernel/debug`, KGSL snapshots, and `vendor.`/`mesa.` properties you would need to set. `/sys/class/kgsl/kgsl-3d0` reads may be denied: `kit/f7kit/bench.py` warns "GPU clock is not readable on this firmware (kgsl sysfs denied)". Whether that happened on this phone is not recorded [lead].

## In flux at the pin

- **Android 17 and libadrenotools** (section 7): BTI crash, fixes open or in draft as of 3 Dec 2026.
- **The `vk_extensions.py` rework** of 18–19 Nov 2026 (`20781acc45e`, `3895a783982` "Drop beta extensions from vk_device_extension_table"). Re-check the allow-list mechanics before relying on section 4 at a newer pin.
- **KGSL sync and Perfetto changes** in November 2026 (`baa85bd0782`, `458b5869369`, `1eda96238b6`).

## Terms

- **HAL module / `HMI`:** the `hwvulkan_module_t` symbol Android's loader looks up in a `vulkan.*.so`.
- **KGSL:** Qualcomm's downstream GPU kernel driver, `/dev/kgsl-3d0`.
- **ANB / AHB:** `VK_ANDROID_native_buffer` (loader–driver swapchain protocol) and `AHardwareBuffer` (app-visible shared buffers).
- **gralloc:** Android's buffer allocator; Mesa reads buffer layouts through `u_gralloc`.
- **android-strict:** the build switch that filters KHR, GOOGLE and ANDROID extensions by API level.
- **driver package:** a zip with `meta.json` and a Vulkan `.so` that an app loads through libadrenotools.

## Not covered

- `android/Android.mk` and the in-tree Android OS build were not read.
- The AHB allocation path in detail (`vk_android_get_ahb_layout()` and the format tables), YUV and external-format resolve.
- The Android platform loader's own extension filtering, and what GameNative's wrapper layer does: neither is in the tree.
- The KGSL kernel's side (thresholds, fault policy, snapshots): not in the tree, and no root to read it.
- The `mesa-unified` fork's commits: not diffed (section 10).

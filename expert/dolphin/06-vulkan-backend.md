# The Vulkan back end

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** a game renders wrongly, stutters, hangs or crashes only on Vulkan; Qualcomm's driver and a Turnip build behave differently; a custom driver does not load; the picture is lost after rotating, folding or leaving the app; or before you change `Source/Core/VideoBackends/Vulkan/` or `Source/Core/VideoCommon/DriverDetails.cpp`.
> **Read first:** [05](05-videocommon.md) for the abstract layer this back end implements; [the stack on the Fold 7](../01-stack-on-the-fold7.md#6-the-gpu-as-each-project-sees-it) for where the driver sits.
> **Covers:** `Source/Core/VideoBackends/Vulkan/` (every file), `Source/Core/VideoCommon/DriverDetails.cpp`, `Source/Core/VideoCommon/DriverDetails.h`, `Source/Core/VideoCommon/Spirv.cpp`, the driver loading in `Source/Android/jni/GpuDriver.cpp` and `Source/Core/Common/FileUtil.cpp`, `Source/Core/Common/LinearDiskCache.h`, and `git log` of these paths from January 2025 to the pin.

## 1. The model in one screen

Zone: **host-side** throughout. The only emulated-behaviour code named here is where some driver workarounds land (§4.3); this file names those places and does not describe them.

```
video thread: VideoCommon calls the AbstractGfx contract
   VKGfx · VertexManager · VKTexture · VKPipeline · VKShader · PerfQuery · VKBoundingBox
        │ state                                   │ commands
   StateTracker: dirty flags → descriptor sets, the one open render pass, binds, draws
        │ records into
   CommandBufferManager: 8 slots × {init buffer, draw buffer, fence, semaphore, cleanup list}
        │ submit inline, or push to "VK submission thread" (submits and presents only)
   vkQueueSubmit ─► vkQueuePresentKHR (one present semaphore per swap-chain image)
```

- One `VulkanContext`: one instance (API at most 1.2), one physical device picked by `Hardware/Adapter`, one `VkDevice`, one graphics queue and one present queue, one VMA allocator.
- Only the video thread records commands. The worker thread, when enabled, only submits and presents, in order.
- Nothing the GPU may still use is freed at once: destruction is attached to the command buffer being recorded and runs after its fence signals. `~VKPipeline` is the exception (§10).
- Presenting frame N waits until the GPU has finished frame N−1 (`NUM_FRAMES_IN_FLIGHT` is 2), so the CPU records at most one frame ahead [inferred from `SubmitCommandBuffer()`].
- Driver bugs are a static table matched once per device (`DriverDetails::Init()`) and read with `DriverDetails::HasBug()`. On Android, Qualcomm's driver matches up to seven Vulkan entries; Turnip, classed as Mesa, matches one.
- Every pipeline is created through one `VkPipelineCache`, saved to one file per shader host configuration and thrown away when the device's vendor, device or cache UUID differs.

## 2. Map

Paths are under `Source/Core/VideoBackends/Vulkan/` unless a full path is given.

| File | What lives there | Start reading at |
|---|---|---|
| `VulkanLoader.cpp`, `VulkanLoader.h`, `VulkanEntryPoints.inl` | Opening `libvulkan` or a custom driver; function pointers; the VMA implementation | `LoadVulkanLibrary()`, `SupportsCustomDriver()` |
| `VKMain.cpp`, `VideoBackend.h` | Capability probe for the settings UI; start-up and shut-down order | `VideoBackend::InitBackendInfo()`, `VideoBackend::Initialize()` |
| `VulkanContext.cpp` | Instance, device, extensions, features, the capability struct, driver identification | `VulkanContext::Create()`, `PopulateBackendInfoFeatures()`, `InitDriverDetails()` |
| `CommandBufferManager.cpp`, `Constants.h` | Command-buffer ring, fences, submission thread, deferred destruction, descriptor pools | `SubmitCommandBuffer()`, `BeginCommandBuffer()` |
| `StateTracker.cpp` | Dirty flags, descriptor-set updates, render-pass begin and end, draw-time binding | `StateTracker::Bind()` |
| `ObjectCache.cpp` | Descriptor-set and pipeline layouts, samplers, the render-pass cache, the pipeline cache | `ObjectCache::Initialize()`, `ObjectCache::GetRenderPass()` |
| `VKGfx.cpp` | The `AbstractGfx` implementation: clears, back buffer, present, config changes | `VKGfx::BindBackbuffer()`, `VKGfx::ClearRegion()` |
| `VKTexture.cpp` | `VKTexture`, `VKStagingTexture`, `VKFramebuffer`, layout transitions | `VKTexture::Load()`, `VKStagingTexture::Flush()` |
| `VKPipeline.cpp`, `VKShader.cpp`, `ShaderCompiler.cpp` | Graphics pipelines, shader modules and compute pipelines, GLSL headers, SPIR-V version | `VKPipeline::Create()`, `CompileFragmentShader()` |
| `VKSwapChain.cpp` | Surface, format, present mode, swap-chain creation and re-creation | `SwapChain::CreateSwapChain()`, `SwapChain::RecreateSurface()` |
| `VKStreamBuffer.cpp`, `StagingBuffer.cpp` | Fence-tracked ring buffers; host-visible staging memory | `StreamBuffer::ReserveMemory()`, `StagingBuffer::AllocateBuffer()` |
| `VKVertexManager.cpp` | Vertex, index, uniform and texel stream buffers | `VertexManager::UploadTexelBuffer()` |
| `VKPerfQuery.cpp`, `VKBoundingBox.cpp` | Occlusion-query pool; bounding-box storage buffer and its readback | `PerfQuery::PartialFlush()`, `VKBoundingBox::Read()` |
| `Source/Core/VideoCommon/DriverDetails.cpp` | The driver-bug table and its matcher | `m_known_bugs`, `DriverDetails::Init()` |
| `Source/Core/VideoCommon/Spirv.cpp` | glslang front end and SPIR-V options, shared with other back ends | `CompileShaderToSPV()` |
| `Source/Android/jni/GpuDriver.cpp` | JNI: the system driver's ID (a number) and version (split with `VK_API_VERSION_MAJOR`, `VK_API_VERSION_MINOR` and `VK_API_VERSION_PATCH`), whether custom drivers can load | `supportsCustomDriverLoading` |

## 3. Start-up: library, instance, device, capabilities

Zone: host-side.

### 3.1 Loading the library, and a user-supplied driver on Android

`VideoBackend::Initialize()` in `Source/Core/VideoBackends/Vulkan/VKMain.cpp` starts with `LoadVulkanLibrary()`. `OpenVulkanLibrary()` in `VulkanLoader.cpp` chooses what to open:

1. Android arm64 only: if `force_system_library` is false, `VideoConfig::customDriverLibraryName` is not empty, and `SupportsCustomDriver()` is true, open the custom driver through libadrenotools (excerpt below). `SupportsCustomDriver()` is `android_get_device_api_level() >= 28` on arm64 and false elsewhere.
2. If that fails, log "Loading driver {} failed." at warning level and fall through. The user is not told.
3. Log "Loading system driver", then open `GetVersionedFilename("vulkan", 1)`, then `GetVersionedFilename("vulkan")`, because "Android devices may not have libvulkan.so.1".
4. Resolve the module, instance and device entry points listed in `VulkanEntryPoints.inl`. A missing entry marked required fails start-up; others stay null.

```cpp src=Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp
#if defined(ANDROID) && _M_ARM_64
  const std::string& driver_lib_name = g_Config.customDriverLibraryName;

  if (!force_system_library && !driver_lib_name.empty() && SupportsCustomDriver())
  {
    std::string tmp_dir = File::GetGpuDriverDirectory(D_GPU_DRIVERS_TMP);
    std::string hook_dir = File::GetGpuDriverDirectory(D_GPU_DRIVERS_HOOKS);
    std::string file_redirect_dir = File::GetGpuDriverDirectory(D_GPU_DRIVERS_FILE_REDIRECT);
    std::string driver_dir = File::GetGpuDriverDirectory(D_GPU_DRIVERS_EXTRACTED);
    INFO_LOG_FMT(HOST_GPU, "Loading driver: {}", driver_lib_name);

    s_vulkan_module = adrenotools_open_libvulkan(
        RTLD_NOW, ADRENOTOOLS_DRIVER_FILE_REDIRECT | ADRENOTOOLS_DRIVER_CUSTOM, tmp_dir.c_str(),
        hook_dir.c_str(), driver_dir.c_str(), driver_lib_name.c_str(), file_redirect_dir.c_str(),
        nullptr);
    if (s_vulkan_module.IsOpen())
    {
      INFO_LOG_FMT(HOST_GPU, "Successfully loaded driver: {}", driver_lib_name);
      return true;
    }
...
```

Where each piece comes from:

- **The name.** GFX `[Settings]` `DriverLibName` (`GFX_DRIVER_LIB_NAME` in `Source/Core/Core/Config/GraphicsSettings.cpp`, default empty), copied in `VideoConfig::Refresh()`. The Android settings screen writes the installed driver's `libraryName` into it, or an empty string for the system driver (`SettingsFragmentPresenter.kt`).
- **The folders.** `DirectoryInitialization.kt` creates GPUDrivers with Extracted, Tmp and FileRedirect inside the app's files directory and passes it to `SetGpuDriverDirectories()` with the APK's native library directory. `GetGpuDriverDirectory()` in `Source/Core/Common/FileUtil.cpp` maps `D_GPU_DRIVERS_EXTRACTED`, `D_GPU_DRIVERS_TMP` and `D_GPU_DRIVERS_FILE_REDIRECT` to those subfolders and `D_GPU_DRIVERS_HOOKS` to the native library directory. The unused `GPU_DRIVERS` macro in `CommonPaths.h` spells "GpuDrivers"; the folder Android creates is "GPUDrivers".
- **Installing.** `GpuDriverHelper.kt` (`installDriver`) unzips a package into Extracted and refuses it without `meta.json` or when `minApi` is above the device's SDK level. The app side is in [07](07-android-app.md).
- **When the menu exists.** Graphics Settings › GPU Driver is offered only when no game is running (`NativeLibrary.IsUninitialized()`), outside per-game settings, and when `supportsCustomDriverLoading` is true (`SettingsFragmentPresenter.kt`, `addGraphicsSettings`). The JNI `getSystemDriverInfo` in `Source/Android/jni/GpuDriver.cpp` calls `LoadVulkanLibrary(true)` and ends with `UnloadVulkanLibrary()`. `LoadVulkanLibrary()` reuses a module that is already open, so calling it during emulation would query and then unload the running driver [inferred]; the menu's gating avoids that.
- **Build.** `Source/Core/VideoBackends/Vulkan/CMakeLists.txt` links `adrenotools` only `if (ANDROID AND _M_ARM_64)`. `Externals/libadrenotools/` is a submodule; its code is not in this checkout, so its search and hook behaviour is not described here [lead: read the submodule at the commit the tree pins].
- **Any GPU vendor.** `847ac88a` (27 Nov 2026, merged in `6b78bcf3` on 2 Dec) removed the device-node checks for KGSL and Mali, so every arm64 device on API 28 or later gets the option [log].

### 3.2 Instance and device

`VideoBackend::Initialize()` runs these steps in order:

1. `CheckValidationLayerAvailablility()`, when GFX `EnableValidationLayer` is on. It needs both `VK_LAYER_KHRONOS_validation` and `VK_EXT_debug_utils`; otherwise it logs "Validation layer requested but not available, disabling." (see How to check).
2. `VulkanContext::CreateVulkanInstance()`. `getAPIVersion()` asks for 1.2 when the loader has it, else 1.1, else 1.0, and logs "Using Vulkan 1.{}, supported: {}.{}" on `HOST_GPU`. Required extensions are `VK_KHR_SURFACE_EXTENSION_NAME` and the platform surface (`VK_KHR_ANDROID_SURFACE_EXTENSION_NAME` on Android). Optional: `VK_KHR_GET_PHYSICAL_DEVICE_PROPERTIES_2_EXTENSION_NAME`, `VK_KHR_GET_SURFACE_CAPABILITIES_2_EXTENSION_NAME` and `VK_EXT_DEBUG_UTILS_EXTENSION_NAME`.
3. `EnumerateGPUs()`, then `PopulateBackendInfo()` and `PopulateBackendInfoAdapters()`.
4. `SwapChain::CreateVulkanSurface()`, before the device, because present support decides the present queue.
5. `VulkanContext::Create()` on `gpu_list[iAdapter]`, or on the first GPU when the index is out of range. Inside: `InitDriverDetails()`, `EnableDebugUtils()`, `CreateDevice()`, `CreateAllocator()`.
6. `PopulateBackendInfoFeatures()` and `PopulateBackendInfoMultisampleModes()` from the created device, then `UpdateActiveConfig()`.
7. `g_object_cache->Initialize()`; `SwapChain::Create()`, "done early so that the target size is correct for auto-scale"; `CommandBufferManager` (with `g_Config.bBackendMultithreading`) and its `Initialize()` with the swap chain's image count; `StateTracker::CreateInstance()`; `VKGfx`, `VertexManager`, `PerfQuery`, `VKBoundingBox`; then `InitializeShared()`.

`CreateDevice()` asks for one queue from a graphics family and one from a present family, priority 1.0, and prefers a single family that does both. `SelectDeviceExtensions()` enables:

| Extension | Condition | Why |
|---|---|---|
| `VK_KHR_SWAPCHAIN_EXTENSION_NAME` | Required when there is a surface | Presentation |
| `VK_EXT_FULL_SCREEN_EXCLUSIVE_EXTENSION_NAME` | Win32 only (`SUPPORTS_VULKAN_EXCLUSIVE_FULLSCREEN`) | Exclusive full-screen; passed as "required", but a missing one only logs an error |
| `VK_KHR_GET_PHYSICAL_DEVICE_PROPERTIES_2_EXTENSION_NAME` | If present | Device queries |
| `VK_EXT_MEMORY_BUDGET_EXTENSION_NAME` | If present | `CreateAllocator()` then sets VMA's memory-budget flag |
| `VK_EXT_DEPTH_CLAMP_CONTROL_EXTENSION_NAME`, then `VK_EXT_DEPTH_RANGE_UNRESTRICTED_EXTENSION_NAME` | Unless `BUG_BROKEN_DEPTH_CLAMP_CONTROL`; the second only if the first was found | The `&&` short-circuits on purpose: unrestricted depth range "changes the behavior of Vulkan just by being enabled". The result is `bSupportsUnrestrictedDepthRange` |

Core features are enabled through `pEnabledFeatures` only: `PhysicalDeviceInfo::features()` turns on the supported subset of dual-source blend, geometry shaders, anisotropy, logic ops, fragment stores and atomics, sample-rate shading, large points, multisampled storage images, geometry point size, precise occlusion queries, clip distance, depth clamp and BC compression. `device_info.pNext` is `nullptr`, so no extension feature structure is chained [lead: whether the depth-clamp-control path needs its feature bit enabled; the validation layer would say].

The allocator is VMA with `VMA_ALLOCATOR_CREATE_EXTERNALLY_SYNCHRONIZED_BIT` and 64 MiB large-heap blocks (`CreateAllocator()`); `VulkanLoader.h` builds VMA for Vulkan 1.2 with static functions.

### 3.3 The capability struct

`g_backend_info` (`BackendInfo` in `Source/Core/VideoCommon/VideoConfig.h`) tells VideoCommon what this back end can do. It is filled twice:

- **`PopulateBackendInfo()`** sets assumptions. True: early Z, primitive restart, palette conversion, clip control, multithreading, compute shaders, GPU texture decoding, bitfield, partial depth copies, shader binaries, dynamic sampler indexing, post-processing, background compiling, copy to VRAM, reversed depth range, coarse derivatives, texture query levels, partial multisample resolve, dynamic vertex loader, line and point expansion in the vertex shader, HDR output. False until a device says otherwise: dual-source blend, geometry shaders, bounding box, SSAA, depth clamp, BC formats, logic op, large points, LOD bias in the sampler, object names, unrestricted depth range. `bSupportsPipelineCacheData` is false with the comment "Handled via pipeline caches".
- **`PopulateBackendInfoFeatures()`** reads the device. `MaxTextureSize` is `maxImageDimension2D`. Bounding box needs `fragmentStoresAndAtomics`. Geometry shaders are dropped without geometry point size. Depth clamp needs `depthClamp` and `shaderClipDistance`. Large points need a point-size range from 1 to at least 16 ("e.g. Adreno ... use triangles instead for EFB pokes"). Then three bugs remove features: `BUG_PRIMITIVE_RESTART`, `BUG_BROKEN_REVERSED_DEPTH_RANGE`, `BUG_BROKEN_DYNAMIC_SAMPLER_INDEXING`.

Why it matters: many of these flags are also bits of `ShaderHostConfig` (`Source/Core/VideoCommon/ShaderGenCommon.h`), so a different driver selects different shader-cache files (§13). When not: `VideoBackend::InitBackendInfo()`, which fills the struct for the settings UI from a temporary headless instance, never calls `InitDriverDetails()`, so its bug-gated flags reflect whatever table the process last matched [inferred].

### 3.4 Identifying the driver

`VulkanContext::InitDriverDetails()` turns the device into a vendor and a driver:

1. If `DriverIsMesa()` knows `driverID` (RADV, Intel, llvmpipe, Turnip, V3DV, PanVK, Venus, Dozen, NVK, Imagination's Mesa driver, Honeykrisp), the vendor is `VENDOR_MESA` and `GetMesaDriver()` maps `VK_DRIVER_ID_MESA_TURNIP` to `DRIVER_FREEDRENO`.
2. Otherwise by `vendorID` or device name: 0x10DE NVIDIA; 0x1002, 0x1022 or "AMD" (RADV in the name means Mesa); 0x8086, 0x8087 or "Intel"; 0x5143 or "Adreno" is `VENDOR_QUALCOMM` and `DRIVER_QUALCOMM` ("Currently only the Qualcomm binary driver exists for Adreno."); 0x13B6 or "Mali"; 0x1010 or "PowerVR"; "Apple"; anything else is unknown, with a warning.
3. `DriverDetails::Init(DriverDetails::API_VULKAN, vendor, driver, driverVersion, ...)`.

`driverID` is read only when the device reports API 1.2 or later (`PhysicalDeviceInfo` constructor; "driver_id may be 0 on vulkan < 1.2"). A Turnip build that reported 1.1 would therefore be classed as Qualcomm's driver and get its workarounds [inferred]. Turnip at the Mesa pin reports 1.4 on these chips ([01-stack §6](../01-stack-on-the-fold7.md#6-the-gpu-as-each-project-sees-it)). `driverVersion` has been copied from the device only since `003c61b7` (authored 16 Aug 2026, merged with `4ba37f1d` in `eb236466` on 4 Oct 2026); before it, a Vulkan entry with a version range could not match as written [inferred from the one-line diff].

## 4. Driver workarounds (`DriverDetails`)

Zone: the table and the matcher are host-side. Where an entry lands in a shader generator or in EFB code, that code is emulated behaviour: an AI reads it to diagnose and does not change it.

### 4.1 How matching works

`Source/Core/VideoCommon/DriverDetails.cpp` holds `m_known_bugs`, an array of `BugInfo` (API mask, OS mask, vendor, driver, family, bug, version start, version end, has-bug). `DriverDetails::Init()` clears `m_bugs` and copies in every entry that matches:

```cpp src=Source/Core/VideoCommon/DriverDetails.cpp
  for (const auto& bug : m_known_bugs)
  {
    if ((bug.m_api & api) && (bug.m_os & m_os) &&
        (bug.m_vendor == m_vendor || bug.m_vendor == VENDOR_ALL) &&
        (bug.m_driver == m_driver || bug.m_driver == DRIVER_ALL) &&
        (bug.m_family == m_family || bug.m_family == Family::UNKNOWN) &&
        (bug.m_versionstart <= m_version || bug.m_versionstart == -1) &&
        (bug.m_versionend > m_version || bug.m_versionend == -1))
    {
      m_bugs.emplace(bug.m_bug, bug);
    }
  }
```

- The start version is inclusive and the end exclusive; -1 means open.
- The OS mask is fixed at compile time: `m_os` is `OS_ALL | OS_ANDROID` on Android (tested before `__linux__`), so `OS_ALL` entries and `OS_ANDROID` entries both apply there.
- The Vulkan version is the raw `driverVersion` as a double. On Apple, Metal and MoltenVK use the macOS version as major × 100 + minor (`750c6ed7`).
- `HasBug()` is a map lookup. `OverrideBug()` exists and sends an analytics report, but nothing in `Source/` calls it.

### 4.2 Every Vulkan entry that can match on the Fold 7

| Bug | Condition | What it changes (file, symbol) |
|---|---|---|
| `BUG_BROKEN_D32F_CLEAR` | Qualcomm driver, any OS | `FramebufferManager::GetEFBDepthFormat()` returns D24_S8 instead of D32F (emulated-behaviour file). Comment: 32-bit depth clears "have no effect" on Adreno |
| `BUG_BROKEN_REVERSED_DEPTH_RANGE` | Qualcomm driver, any OS (also Mesa i965, MoltenVK) | Clears `bSupportsReversedDepthRange`; read by `VKPipeline.cpp`, `VKGfx::ClearRegion()` and depth code in VideoCommon (emulated behaviour); also a host-config bit |
| `BUG_SLOW_CACHED_READBACK_MEMORY` | Qualcomm driver, any OS (also Mali) | `StagingBuffer::AllocateBuffer()`: every staging buffer, upload as well as readback, requires host-visible coherent memory and prefers cached |
| `BUG_PRIMITIVE_RESTART` | Qualcomm driver, any OS (also Mali, AMD on Windows) | Clears `bSupportsPrimitiveRestart`; `VKPipeline.cpp` and VideoCommon's index generator and pipeline set-up read it (the VideoCommon side is emulated behaviour) |
| `BUG_SLOW_OPTIMAL_IMAGE_TO_BUFFER_COPY` | Qualcomm driver, Android | `VKStagingTexture::Create()` adds a linear image for single-sample readbacks; `CopyFromTextureToLinearImage()` blits into it with `vkCmdBlitImage` before the buffer copy, because the driver "allocates a staging image" otherwise |
| `BUG_BROKEN_TEV_COLOR_ZERO` | Qualcomm driver, Android, `driverVersion` from `0x802bc000` (OpenGL: from 700) | A generator change in `PixelShaderGen.cpp` (emulated behaviour), added by `4ba37f1d` (1 Oct 2026, merged in `eb236466`) |
| `BUG_BROKEN_MULTITHREADED_SHADER_PRECOMPILATION` | Every driver on Android | `VideoConfig::GetShaderPrecompilerThreads()` returns 1 instead of the automatic count (§14) |

Entries for other GPUs: Mali (`BUG_PRIMITIVE_RESTART`, `BUG_SLOW_CACHED_READBACK_MEMORY`, and `BUG_BROKEN_VECTOR_BITWISE_AND`, which lands in the generators), NVIDIA (`BUG_BROKEN_MSAA_CLEAR`), ImgTec (`BUG_BROKEN_CLEAR_LOADOP_RENDERPASS`), Mesa i965 (reversed depth range), AMD's own driver (`BUG_BROKEN_DEPTH_CLAMP_CONTROL`, added by `59e9267e` and widened from Windows to every OS by `0d87f835`; primitive restart on Windows), and macOS only (dual-source blending, inverted helper invocation, subgroup ops with discard, discard with early Z from 1100 to 1400 since `98ca6537`, dynamic sampler indexing, reversed depth range on MoltenVK). Every entry not given a commit here is older than this clone's history, whose boundary commit `b191c0f7` shows all older lines.

### 4.3 Qualcomm's driver against Turnip, on the Fold 7

The phone's driver is Qualcomm 512.800.39, `0x80320027` [F7] ([STATE.md](../../research/STATE.md)). If that is the raw `driverVersion`, it is above `0x802bc000`, so on the system driver all seven rows of §4.2 apply [inferred]. A Turnip build, classed as `VENDOR_MESA` and `DRIVER_FREEDRENO`, gets only the last row: the EFB depth buffer is D32F, reversed depth range and primitive restart are used, staging memory follows VMA's defaults, readback copies go straight from the optimal image, and the TEV generator change is off [inferred from the table: there is no `DRIVER_FREEDRENO` entry]. So a picture difference between the two drivers can come from Dolphin's own workarounds as well as from the drivers. Nothing in this file has been measured on the phone: Dolphin has not run there yet ([STATE.md](../../research/STATE.md)).

### 4.4 Adding an entry

1. Add the enum value in `Source/Core/VideoCommon/DriverDetails.h` with the comment block the header asks for ("make sure to put a detailed comment above the enum"): the bug, affected devices, start and end version.
2. Add its name to `to_string(Bug)` in `DriverDetails.cpp`. Clang builds fail otherwise: the file raises `-Wswitch` and `-Wcovered-switch-default` to errors.
3. Add the `m_known_bugs` row with the narrowest API, OS, vendor, driver and version range that is known.
4. Gate the code path with `DriverDetails::HasBug()`. If it changes a capability, do it in `PopulateBackendInfoFeatures()`, after `InitDriverDetails()` has run. If it changes which extensions are enabled, gate `SelectDeviceExtensions()`, which also runs after it.

Exemplar: `59e9267e` (an AMD entry and an extension gate, three files) with its follow-up `0d87f835`.

## 5. Command buffers and submission

Zone: host-side. Files: `Source/Core/VideoBackends/Vulkan/CommandBufferManager.cpp`, `Constants.h`.

- **The ring.** `NUM_COMMAND_BUFFERS` is 8. Each `CmdBufferResources` has a command pool, two command buffers (`[0]` for uploads and layout changes, `[1]` for drawing), a fence created signalled, a semaphore for the swap-chain acquire, a `fence_counter`, flags for whether the init buffer and the semaphore were used, the atomic `waiting_for_submit`, the frame index and `cleanup_resources`.
- **Why two buffers.** Uploads recorded in the init buffer (`GetCurrentInitCommandBuffer()`) are submitted ahead of the draws of the same slot, so `VKTexture::Load()` can upload between two draws without ending the render pass in the draw buffer [inferred: `Load()` records only into the init buffer]. An unused init buffer is not submitted.
- **Fence counters.** `BeginCommandBuffer()` waits for the next slot's fence if that slot's counter is not complete, resets the fence and pool, begins both buffers with ONE_TIME_SUBMIT, and gives the slot `m_next_fence_counter++`. Stream buffers and staging textures remember counters, not fences. `WaitForFenceCounter()` asserts that it never waits for the slot being recorded.
- **Deferred destruction.** `DeferBufferDestruction()`, `DeferImageDestruction()` and their siblings push a lambda onto the current slot; `WaitForCommandBufferCompletion()` runs the lambdas of every slot its fence wait has completed.
- **Descriptor pools.** Each of the `NUM_FRAMES_IN_FLIGHT` (2) frames owns its pools. `AllocateDescriptorSet()` moves to the next pool or creates one of `DESCRIPTOR_SETS_PER_POOL` (1024) sets. On frame advance, one pool is reset with `vkResetDescriptorPool()`; several are destroyed and replaced by one pool sized to the high-water mark `m_descriptor_set_count`.

The public `SubmitCommandBuffer()` ends both buffers, then chooses the path:

```cpp src=Source/Core/VideoBackends/Vulkan/CommandBufferManager.cpp
  // Submitting off-thread?
  if (m_use_threaded_submission && submit_on_worker_thread && !wait_for_completion)
  {
    resources.waiting_for_submit.store(true, std::memory_order_relaxed);
    // Push to the pending submit queue.
    m_submit_thread.Push({present_swap_chain, present_image_index, m_current_cmd_buffer});
  }
  else
  {
    WaitForWorkerThreadIdle();

    // Pass through to normal submission path.
    SubmitCommandBuffer(m_current_cmd_buffer, present_swap_chain, present_image_index);
    if (wait_for_completion)
      WaitForCommandBufferCompletion(m_current_cmd_buffer);
  }
```

- `m_submit_thread` is a `Common::WorkQueueThreadSP` named "VK submission thread" (`ec940e6a`). "SP" is single producer: `Source/Core/Common/WorkQueueThread.h` takes no lock on push, so only the video thread may push. `WaitForWorkerThreadIdle()` blocks until its queue is empty.
- The private `SubmitCommandBuffer()` may run on the worker, so it must not change manager state (its comment says so). It skips an unused init buffer, waits on the acquire semaphore at COLOR_ATTACHMENT_OUTPUT when one was used, signals `m_present_semaphores[present_image_index]` when it presents (one semaphore per swap-chain image since `b80e1784`), panics if `vkQueueSubmit()` fails, and then presents.
- With `advance_to_next_frame`, the manager moves to the other frame, waits for every slot of that frame still running (they belong to the previous frame), and resets its descriptor pools. That wait keeps the CPU at most one frame ahead [inferred].

## 6. When the back end submits, and why

Zone: host-side; the callers in VideoCommon decide when results are needed, see [05](05-videocommon.md).

| Trigger | Call | Waits for the GPU? |
|---|---|---|
| Present | `VKGfx::PresentBackbuffer()`: `SubmitCommandBuffer(true, false, true, ...)` | No; the frame advance waits as in §5 |
| A kick from VideoCommon | `VKGfx::Flush()` = `ExecuteCommandBuffer(true, false)`, called by `VertexManagerBase::OnDraw()`, `VertexManagerBase::OnEFBCopyToRAM()` and `FramebufferManager` | No |
| A readback whose copy is still in the current buffer | `VKStagingTexture::Flush()`: `ExecuteCommandBuffer(false, true)`; otherwise `WaitForFenceCounter()` | Yes |
| Bounding-box read | `VKBoundingBox::Read()`: `ExecuteCommandBuffer(false, true)` on every read | Yes |
| Perf-query results | `PerfQuery::PartialFlush()`: blocking when the query buffer is full or results are forced | Sometimes |
| A ring is full | `VertexManager::ResetBuffer()`, `ReserveConstantStorage()`, `UploadTexelBuffer()`, `UploadUtilityUniforms()`, `VKTexture::Load()`: `ExecuteCommandBuffer(false)` and a "waiting for space" warning | No, then a fence wait inside the ring |
| Surface, swap chain, VSync, stereo, HDR, sampler changes | `VKGfx` methods: `ExecuteCommandBuffer(false, true)` | Yes |

VideoCommon's kick schedule (`Source/Core/VideoCommon/VertexManagerBase.cpp`): if the last frame had CPU reads of the EFB, `OnEndFrame()` schedules kicks halfway between the draws that caused them, or every `CommandBufferExecuteInterval` draws (GFX `Settings`, default 100), skipping gaps under `MINIMUM_DRAW_CALLS_PER_COMMAND_BUFFER_FOR_READBACK` (10). With no CPU access, the whole frame stays in one command buffer "for maximum parallelism". The comment there still says "every 250 draws". Why: work submitted earlier is finished earlier, so the later readback waits less.

`ExecuteCommandBuffer()` always ends the render pass first and calls `StateTracker::InvalidateCachedState()` after, so the first draw of the next buffer rebinds everything.

## 7. State tracking and binding

Zone: host-side. File: `Source/Core/VideoBackends/Vulkan/StateTracker.cpp`.

- **Dirty flags** (`StateTracker.h`): GX UBOs and their offsets, the utility UBO and its offset, GX samplers, GX SSBO, utility bindings, compute bindings, vertex buffer, index buffer, viewport, scissor, pipeline, compute shader, descriptor sets, compute descriptor set. Setters compare before marking: `SetTexture()` returns early when the view is unchanged.
- **`Bind()`, before every draw:** end a clear pass whose area does not contain the viewport (`EndClearRenderPass()`); write descriptor sets (`UpdateDescriptorSet()`), before any pass begins; begin the load pass over the whole framebuffer if none is open; then bind vertex buffer (skipped for uber pipelines with the dynamic vertex loader), index buffer, pipeline, viewport and scissor.
- **GX sets:** set 0 holds the dynamic UBOs (pixel at binding 0, vertex 1, custom 2, geometry 3); set 1 the 16 samplers in one write (binding 0 is an array of 8, then 8 to 15); set 2 the SSBOs (bounding box at 0, vertex data at 1), only when needed. A change of offsets alone rebinds set 0 with new dynamic offsets and writes nothing.
- **Utility and compute sets:** a UBO; 8 samplers plus a texel buffer at binding 8; compute adds texel buffers and storage images.
- **Layouts** (`ObjectCache::CreatePipelineLayouts()`): STANDARD, UBER, UTILITY and COMPUTE. No push constants. Bindings the device cannot use are removed from the layouts.
- **Dynamic state:** viewport and scissor only (`VKPipeline::Create()`); everything else is baked into the pipeline.
- **Vertex data:** `VertexManager::BindCommittedBuffer()` binds the whole vertex and index rings at offset 0, and draws pass base vertex and base index, so the buffer bindings rarely change [inferred].

Why so little dynamic state: a pipeline is looked up by VideoCommon's pipeline UID, which already includes the blend, depth and rasterisation state ([05](05-videocommon.md)).

## 8. Render passes, and what a tiled GPU pays

Zone: host-side.

`ObjectCache::GetRenderPass()` builds and caches passes keyed by (colour format, depth format, samples, load op, extra attachments). Every pass has one subpass, no dependencies, colour and depth store op STORE, stencil DONT_CARE, and initial and final layouts equal to the attachment-optimal layout. Each `VKFramebuffer` holds three: load (LOAD_OP_LOAD), discard (DONT_CARE) and clear (CLEAR).

When a pass ends: `ExecuteCommandBuffer()` (every submit), `BindFramebuffer()`, `BindBackbuffer()`, `PresentBackbuffer()`, `VKGfx::SetTexture()` on a texture not yet in SHADER_READ_ONLY (with the warning "Transitioning image in render pass"), `VKTexture::FinishedRendering()`, `CopyRectangleFromTexture()`, `ResolveFromTexture()`, `BindCompute()`, a clear outside the clear pass's area, `VKBoundingBox::Read()` and `VKBoundingBox::Write()`, and perf-query readback.

`VKGfx::ClearRegion()` has three paths: a clear render pass when no pass is open and colour, alpha and depth are all cleared; `vkCmdClearAttachments()` inside a pass; otherwise `AbstractGfx::ClearRegion()`, which draws. `BUG_BROKEN_MSAA_CLEAR` (with MSAA) and `BUG_BROKEN_CLEAR_LOADOP_RENDERPASS` turn off the fast paths.

Since `e599ae37` (18 Oct 2025), `VKTexture::PrepareForRenderPass()` adds a barrier when an attachment already written since its last layout change starts another pass; `BeginRenderPass()` and `BeginClearRenderPass()` call it, `BeginDiscardRenderPass()` does not.

What this costs on a tiler such as the Adreno 830 [inferred: STORE writes the tile contents to memory at every pass end, LOAD reads them back at every pass start]:
- each pass end and restart on the EFB costs a full store and a full load;
- an EFB copy ends the EFB pass, samples the EFB, draws into a discard pass (VideoCommon binds copy destinations with `SetAndDiscardFramebuffer()`), and restarts the EFB with a load pass;
- a CPU read of the EFB or a bounding-box read also waits for the GPU (§6).

The clear pass and the discard pass are the two places the back end avoids a load. Which of these a given game triggers per frame is not measured here [lead: a GPU capture on the phone].

## 9. Memory: rings, staging, uploads, readbacks

Zone: host-side. Files: `Source/Core/VideoBackends/Vulkan/VKStreamBuffer.cpp`, `StagingBuffer.cpp`, `VKTexture.cpp`.

- **Stream buffers** are rings allocated with `VMA_MEMORY_USAGE_AUTO_PREFER_HOST` ("Host visible VRAM is slower in practice"). `ReserveMemory()` places data after the GPU's position, wraps to the start, or waits for an older fence (`WaitForClearSpace()`); it returns false when the space is held by the command buffer being recorded, and the caller must submit. `CommitMemory()` flushes non-coherent memory.
- **Sizes** (`Source/Core/VideoCommon/VertexManagerBase.h`): vertex 48 MiB, index 8 MiB, uniform 64 MiB, texel 16 MiB, capped by `maxTexelBufferElements` (the comment in `VKVertexManager.cpp` still says 8 MB). The texture upload ring is 32 MiB (`TEXTURE_UPLOAD_BUFFER_SIZE`).
- **Uniforms.** Every reserve asks for `m_uniform_buffer_reserve_size`, the pixel, vertex and geometry blocks together, because "The validation layer complains if max(offsets) + max(ubo_ranges) >= ubo_size" (`VertexManager::Initialize()`, `ReserveConstantStorage()`). After a forced submit, `ReserveConstantStorage()` uploads all constants again.
- **Texture uploads.** `VKTexture::Load()` records into the init buffer. Up to `STAGING_TEXTURE_UPLOAD_THRESHOLD` (4 MiB) goes through the upload ring; larger data gets a temporary `StagingBuffer`, released after the command buffer completes. The comment says the limit exists for HD texture packs.
- **Readbacks.** `VKStagingTexture` is persistently mapped. `Flush()` submits and waits if the copy is in the current buffer, else waits for its fence counter. On Qualcomm's Android driver the linear-image detour of §4.2 adds a blit.
- **Textures.** `VKTexture::Create()` uses `VMA_MEMORY_USAGE_AUTO_PREFER_DEVICE` with `VMA_ALLOCATION_CREATE_WITHIN_BUDGET_BIT`, priority 1.0 for render targets and compute images.

## 10. Textures, framebuffers, pipelines

Zone: host-side.

- **Layouts.** A sampled texture must be in SHADER_READ_ONLY_OPTIMAL. `VKTexture::Load()` leaves the last level there and `FinishedRendering()` returns render targets there; `TransitionToLayout()` derives the stage and access masks.
- **Formats.** `VKTexture::GetVkFormatForHostTextureFormat()` maps DXT1/3/5 to BC1/2/3 and BPTC to BC7; RGB10_A2 is A2B10G10R10. The swap chain uses `GetLinearFormat()`, which maps sRGB formats to UNORM.
- **Pipelines.** `VKPipeline::Create()` uses a LOAD render pass of the target formats, one of three layouts by `AbstractPipelineUsage`, primitive restart only for strips, front face clockwise, depth clamp from `bSupportsDepthClamp`, and a compare op swapped when depth is inverted. Logic ops are dropped when the device lacks them. The viewport state is a function-local `static const`, so its `pNext` (the depth-clamp-control structure when `bSupportsUnrestrictedDepthRange`) is fixed by the first device in the process [inferred].
- **Pipeline life.** `~VKPipeline` calls `vkDestroyPipeline()` at once, not deferred. VideoCommon makes that safe by calling `WaitForGPUIdle()` before it reloads shaders (`CheckForConfigChanges()` in `VideoConfig.cpp`, `AbstractGfx::OnConfigChanged()`).
- **Callers on other threads.** VideoCommon's "AsyncShaderCompiler Worker" threads call `CreatePipeline()` and `CreateShaderFromSource()` (`ShaderCache.cpp`, `PipelineWorkItem`), so `VKPipeline::Create()` and the SPIR-V compiler must stay thread-safe.

## 11. Shaders: GLSL to SPIR-V

Zone: plumbing is host-side; the GLSL the generators emit is emulated behaviour.

- `Source/Core/VideoBackends/Vulkan/ShaderCompiler.cpp` prepends `SHADER_HEADER` (GLSL 450, binding macros for the set layout of §7) or `COMPUTE_SHADER_HEADER`, adds `SUBGROUP_HELPER_HEADER` when subgroups are usable, and adds bug defines (`BROKEN_SUBGROUP_WITH_DISCARD`, an inverted `gl_HelperInvocation`).
- `GetLanguageVersion()` targets SPIR-V 1.3 when the device has subgroup operations (basic, arithmetic, ballot and shuffle in the fragment stage), else 1.0.
- `Source/Core/VideoCommon/Spirv.cpp` initialises glslang once. A failed compile is written to the Dump folder through `VideoBackendBase::BadShaderFilename()` and raises a panic.
- With `EnableValidationLayer` on, SPIR-V keeps the source text and debug info and the optimiser is off, "for tools like RenderDoc"; otherwise it is optimised and stripped.
- `VKShader::GetBinary()` returns the SPIR-V that VideoCommon stores in its shader caches; `CreateFromBinary()` loads it back. Compute shaders become compute pipelines immediately.

## 12. Swap chain and presentation on Android

Zone: host-side. Files: `Source/Core/VideoBackends/Vulkan/VKSwapChain.cpp`, `VKGfx.cpp`, `Source/Android/jni/MainAndroid.cpp`, `Source/Core/VideoCommon/Present.cpp`.

- **Surface.** `CreateVulkanSurface()` calls `vkCreateAndroidSurfaceKHR()` on the `ANativeWindow`. Boot waits for a surface from Java.
- **Lifecycle.** `SurfaceChanged` (JNI) calls `Presenter::ChangeSurface()` with the new window; `SurfaceDestroyed` pauses emulation first ("If emulation continues running without a valid surface, we will probably crash") and then passes `nullptr`. `Presenter::ResizeSurface()` has no Android caller, so on Android every change, a size change included, arrives as a new surface.
- **Re-creation.** At the next `VKGfx::BindBackbuffer()`, `CheckForSurfaceChange()` submits and waits, clears the present-failure flag, and calls `SwapChain::RecreateSurface()`, which destroys swap chain and surface, creates both again, and panics "Recreated surface does not support presenting." if the queue cannot present.
- **Format** (`SelectSurfaceFormat()`): RGBA16F with extended linear sRGB when HDR is on, else RGB10_A2 before RGBA8 before BGRA8. RGB10_A2 is preferred even with HDR off.
- **Present mode** (`SelectPresentMode()`): FIFO when VSync is on; otherwise IMMEDIATE ("lowest latency"), then MAILBOX, then the first listed. VSync (GFX `Hardware/VSync`) is off by default.
- **Size and count.** Images: `minImageCount + 1`, capped by `maxImageCount`. Extent: `currentExtent`, or the presenter's size when the surface leaves it open, clamped to the surface's limits.
- **Transform.** IDENTITY whenever the surface supports it, else `currentTransform`. The back end never pre-rotates. On present, `VK_SUBOPTIMAL_KHR` is not treated as a failure on Android ("Android 10+ requires prerotation"); on other platforms it is.
- **Recovery.** If the acquire returns anything but `VK_SUCCESS` (`VK_SUBOPTIMAL_KHR` included), or the last present failed, `BindBackbuffer()` submits and waits, then: exclusive full-screen lost → `RecreateSwapChain()`; SUBOPTIMAL or OUT_OF_DATE → `ResizeSwapChain()` with the old swap chain passed on; anything else → "Unknown present error ... please report." and `RecreateSwapChain()`. Then it acquires once more.
- **Elsewhere.** Exclusive full-screen exists only on Win32, application-controlled, with a retry without it. On macOS `PrepareWindow()` creates the CAMetalLayer (`2633b84b`).

Whether the phone's driver returns `VK_SUBOPTIMAL_KHR` from the acquire when the phone is rotated decides whether the swap chain is rebuilt every frame there (the code rebuilds it on every acquire that returns anything but `VK_SUCCESS`, `VKGfx::BindBackbuffer()`) [lead: look for "Resizing swap chain due to suboptimal/out-of-date" in the Video log at Info level on the phone].

## 13. On-disk caches

Zone: host-side. Files: `Source/Core/VideoBackends/Vulkan/ObjectCache.cpp`, `Source/Core/VideoCommon/ShaderGenCommon.cpp`, `Source/Core/VideoCommon/ShaderCache.cpp`, `Source/Core/Common/LinearDiskCache.h`.

What the Vulkan back end leaves in the user's Cache/Shaders folder (`GetDiskShaderCacheFileName()`):

```
illustrative: names as GetDiskShaderCacheFileName() builds them; <bits> is ShaderHostConfig::bits as {:06X}
Vulkan-Pipeline-<bits>.cache                    VkPipelineCache data, one entry with key 1, shared by all games
Vulkan-uber-vs-<bits>.cache, Vulkan-uber-ps-<bits>.cache   SPIR-V, shared by all games
Vulkan-gs-<bits>.cache                          SPIR-V, only with geometry shaders
Vulkan-specialized-vs-<game ID>-<bits>.cache    SPIR-V, per game (and -ps)
```

The comment there says "We're using 21 bits, so 6 hex characters", but `ShaderHostConfig` now uses bits 0 to 29, so the field can be wider than six digits.

How each cache is invalidated:

1. **Another Dolphin build.** `LinearDiskCache`'s header holds the build's revision string (`Common::GetScmRevGitStr()`). A file from any other build fails `ValidateHeader()` and is truncated and rewritten. So every Dolphin update starts every one of these caches empty [inferred from the header code].
2. **Another driver or device.** `ObjectCache::ValidatePipelineCache()` checks the header length, `VK_PIPELINE_CACHE_HEADER_VERSION_ONE`, vendor ID, device ID and `pipelineCacheUUID`; on a mismatch `LoadPipelineCache()` deletes the file and starts an empty cache. The SPIR-V caches are not checked against the driver [inferred: they hold SPIR-V]. So a driver update costs the driver's own compiles again, not the GLSL step [inferred].
3. **Another host configuration.** The bits are part of every name, so different settings or capability flags use different files and nothing is deleted. Qualcomm's driver and Turnip differ at least in `backend_reversed_depth_range` (§4.2), so they keep separate files [inferred]. `VKGfx::OnConfigChanged()` with `CONFIG_CHANGE_BIT_HOST_CONFIG` calls `ReloadPipelineCache()`, which saves under the old name and loads the new one.
4. **A damaged tail.** `OpenAndRead()` stops at the first bad entry and appends after the last good one.

Saving: `ObjectCache::Shutdown()` saves only with GFX `ShaderCache` on (default true). `SavePipelineCache()` deletes the file and writes the whole blob again. `ReloadPipelineCache()` saves even with the cache off and does not destroy the old `VkPipelineCache` handle before making a new one [inferred: a leak on each host-config change].

## 14. Multithreading options and their defaults

Zone: host-side. Defaults from `Source/Core/Core/Config/GraphicsSettings.cpp`.

| GFX setting | Default | Effect here |
|---|---|---|
| `Settings/BackendMultithreading` | true | The submission thread of §5. Read from `g_Config` when the back end starts, so a change applies at the next start [inferred]. The Qt option is enabled only when `bSupportsMultithreading`, which only Vulkan sets. On Android: Graphics Settings › Advanced › Misc › Backend Multithreading |
| `Settings/CommandBufferExecuteInterval` | 100 | Draws between scheduled kicks (§6) |
| `Settings/ShaderCompilerThreads` | 1 | Async compile workers; -1 means clamp(cores − 3, 1, 4) (`GetNumAutoShaderCompilerThreads()`) |
| `Settings/ShaderPrecompilerThreads` | -1 | Used only with `WaitForShadersBeforeStarting`; automatic is max(cores − 2, 1), but 1 on Android because of `BUG_BROKEN_MULTITHREADED_SHADER_PRECOMPILATION` |
| `Settings/WaitForShadersBeforeStarting` | false | Precompile before the game starts |
| `Settings/ShaderCompilationMode` | Synchronous | Specialised, uber or hybrid shaders: [05](05-videocommon.md) |

## 15. Bounding box and perf queries

Zone: the Vulkan helpers are host-side; what they emulate, and when VideoCommon calls them, is emulated behaviour.

- `VKBoundingBox` keeps a storage buffer at set 2 binding 0. `Write()` uses `vkCmdUpdateBuffer()`. `Read()` ends the pass, copies to a readback buffer and waits for the GPU on every call. GFX `Hacks/BBoxEnable` defaults to false.
- `PerfQuery` uses an occlusion-query pool, precise when `occlusionQueryPrecise` exists (otherwise "Perf queries will be inaccurate."). `EnableQuery()` binds state and begins the pass first; readback ends the pass to reset queries. GFX `GameSpecific/PerfQueriesEnable` defaults to false.

## 16. History, January 2025 to the pin

From `git log` of `Source/Core/VideoBackends/Vulkan/` and `DriverDetails.*` [log]:

- **Android custom drivers:** `a8fc326a` (Mali, 28 Oct 2026), `847ac88a` (any vendor, merged in `6b78bcf3` on 2 Dec 2026).
- **Driver identification:** `003c61b7` (copy `driverVersion`), `4ba37f1d` (the Adreno TEV entry, the only Vulkan entry with a version range that can match on Android), `750c6ed7` (macOS version as driver version).
- **Depth:** `0ace5f5d` (unrestricted depth range, 21 Jul 2025), `59e9267e` and `0d87f835` (the AMD gate; struct not chained when unsupported), merged in `812c6c2e` (31 Jul 2025; `69f331e9` merged only `0ace5f5d`).
- **Submission and presentation:** `ec940e6a` (single-producer queue), `1554e4ab` (the `m_last_present_done` race, merged in `1526c061`), `b80e1784` (present semaphores per image).
- **Barriers:** `e599ae37` (hazards when restarting render passes).
- **Shaders:** `0e73a012` (custom uniforms for the vertex shader), `96fe6a15` (include files, merged in `1d9c743e`), `cdfb3895` (glslang 16.0.0, system glslang), `d404805b` (bundled glslang build fix).
- **Interfaces:** `c18c0390` (`g_backend_info` out of `VideoConfig`), `5b4df5ae` (`GetConfigName()`), `14459bcc` (`RenderState` names), `4fb368cf` (draw calls split into commit and render steps, merged in `d182533d`).
- **macOS:** `2633b84b`, `98ca6537`, `26e58ea3` (the discard-with-early-Z workaround dropped).
- **Cleanups:** `55f0715a`, `a14c88ba`, `1e0473e4`, `9ae9c129`, `ca8f9b67`, `f240e20e`.

## Invariants

- **I1. The bug table is matched before anything reads it.** `VulkanContext::Create()` runs `InitDriverDetails()` before `CreateDevice()` (whose `SelectDeviceExtensions()` reads a bug), and `Initialize()` fills features after `Create()`. Broken: a gate reads the previous device's table or an empty one, as in `InitBackendInfo()` (§3.3).
- **I2. One producer.** Only the video thread pushes to `m_submit_thread` (`WorkQueueThreadSP` has no producer lock), and the worker's `SubmitCommandBuffer()` changes no manager state. Broken: lost or reordered submissions.
- **I3. Never wait for the buffer being recorded.** `WaitForFenceCounter()` asserts it; readers submit first (`VKStagingTexture::Flush()`). Broken: a hang.
- **I4. Sampled images are in SHADER_READ_ONLY_OPTIMAL, and layout changes happen outside a pass.** `VKGfx::SetTexture()` ends the pass to keep it. Broken: validation errors, or extra passes (§8).
- **I5. Objects in flight are freed through `Defer*Destruction`.** `~VKPipeline` relies instead on VideoCommon waiting for the GPU before shader reloads (§10). Broken: device loss or corruption after a settings change.
- **I6. Present semaphores are indexed by swap-chain image.** `m_present_semaphores` is sized once, in `CommandBufferManager::Initialize()`, from the first swap chain; re-creation never resizes it. A later swap chain with more images would index past its end [inferred].
- **I7. A cache file is never trusted across builds, devices or drivers.** `LinearDiskCache` checks the build; `ValidatePipelineCache()` checks the device. Broken: a driver fed another driver's blob.

## Pitfalls

- **P1. Skipping the worker wait with a flag the worker sets.** `BindBackbuffer()` once skipped `WaitForWorkerThreadIdle()` when `m_last_present_done` said the last present was done; `1554e4ab` removed the flag and always waits [log].
- **P2. One present semaphore for every frame.** Reusing one semaphore across swap-chain images raised validation errors; `b80e1784` made one per image [log]. Its sizing is I6.
- **P3. An attachment rendered in two passes with no barrier.** `e599ae37` added `PrepareForRenderPass()`; a new way to begin a pass must call it [log].
- **P4. Enabling an extension that changes behaviour by being enabled.** `0ace5f5d` gated unrestricted depth range behind depth clamp control; `59e9267e` and `0d87f835` then had to exclude AMD's driver on every OS and stop chaining the structure when unsupported [log].
- **P5. A version range with no version.** Vulkan entries had a version field before `003c61b7` gave it a value [log, inferred].
- **P6. Latent quirks found at the pin, none known to be hit** [inferred]: `VKGfx::SetTexture()` with a null texture clears slot 0, not the slot asked for (no VideoCommon caller passes null); `ClearRegion()` gives extra colour attachments `colorAttachment = 0` (no VideoCommon caller creates extra attachments); `BindBackbuffer()` ignores its `clear_color` and clears to opaque black; `UploadUtilityUniforms()` does not retry the reserve after submitting; `StateTracker::UnbindTexture()` sets no dirty flag; `IsAdopted()` returns the opposite of its name and is unused; `bSupportsSettingObjectNames` is set while the instance is created and reset by the later `PopulateBackendInfo()` in `Initialize()`, so object names are probably never set.

## How to change it

Zone: everything in this file is host-side, so an AI may help a human who discloses it. A change that also edits the generators or the EFB code is emulated behaviour and is out of bounds for an AI ([00-ai-rules](../00-ai-rules.md#dolphin)).

- **Use a new Vulkan extension.** Imitate `0ace5f5d`: enable it in `SelectDeviceExtensions()` (behind a bug check if a driver is known bad), add a `BackendInfo` flag in `Source/Core/VideoCommon/VideoConfig.h`, set it in `VulkanContext.cpp`, and use it in the back end (`VKPipeline.cpp` there). That commit also changed `BPFunctions.cpp` and `VertexShaderManager.cpp`, which are emulated behaviour. If the feature needs a feature bit, chain it in `CreateDevice()`, which chains none today.
- **Add a driver workaround.** §4.4; imitate `59e9267e`. Keep the condition narrow, and test on the driver it names and on one it does not.
- **Fix the swap chain.** Imitate `b80e1784`: four files, with the validation layer on before and after. Test rotation, folding, leaving and returning to the app, and toggling VSync.
- **A new trigger to submit.** Prefer `VKGfx::Flush()` (no wait) over `WaitForGPUIdle()`; every wait stalls the video thread for the whole queue.

## How to check

- **Logs.** Turn on the Host GPU log type. It also enables debug utils without the validation layer (`ShouldEnableDebugUtils()`), but only when the back end starts. Useful lines on Host GPU: "Using Vulkan 1.x, supported: …", "Loading driver: …", "Successfully loaded driver: …", "Loading driver … failed." and "Loading system driver". On the Video log type instead: "Enabling extension: …" and "Resizing swap chain due to suboptimal/out-of-date" (both Info level), "Pipeline cache failed validation: …", and the "waiting for space" warnings of §6.
- **Validation.** GFX `Settings/EnableValidationLayer` (default false; on Android, Graphics Settings › Advanced › Debugging › Enable API Validation Layers). Messages reach the Host GPU log through `DebugUtilsCallback()`, errors as errors and warnings as warnings. Nothing under `Source/Android/` packages a layer (only the setting's strings mention one), so on the phone the layer must come from outside Dolphin [lead: how to provide one there]. The setting also changes the SPIR-V and the host-config bits, so it compiles everything again into separate cache files.
- **RenderDoc.** With validation on, shaders carry source and debug info. No command-buffer labels are emitted: the label entry points are loaded and never called; object names are probably never applied (P6).
- **Failed shaders.** Look in the Dump folder for files named bad, then the stage, Vulkan and a counter.
- **Driver identity.** The vendor and driver Dolphin chose are not logged by `InitDriverDetails()` itself [lead: confirm in a log whether the phone's driver is classed Qualcomm or Mesa].

## In flux at the pin

- `847ac88a`, the any-vendor custom driver option, was merged one day before the pin (`6b78bcf3`).
- `4ba37f1d`, two months old, is the only Vulkan entry with a version range that can match on Android; it depends on `003c61b7`.
- `4fb368cf` changed the draw interface (`CommitBuffer()`, `BindCommittedBuffer()`) in Oct 2026; back-end draw code may move again.

## Terms

- **Init buffer:** the first command buffer of a slot, for uploads and layout changes, submitted before the draw buffer.
- **Fence counter:** a 64-bit number per submitted slot, used to ask "is this done" without holding fences.
- **Kick:** an early submit without waiting, so a later readback waits less.
- **Load, discard and clear passes:** the three cached render passes of a framebuffer, differing only in load op.
- **Host config:** `ShaderHostConfig`, the settings and capability bits that select shader variants and cache file names.
- **Custom driver:** a Vulkan driver library installed by the user and opened through libadrenotools.

## Not covered

- libadrenotools itself (a submodule not in this checkout), and the Android app around driver installation ([07](07-android-app.md)).
- VideoCommon's shader cache, compilation modes, texture cache and framebuffer manager: [05](05-videocommon.md).
- The other back ends (OpenGL, D3D, D3D12, Metal, Software, Null), and the Qt UI beyond one flag.
- `VKTexture` compute decoding and `VKGfx` compute dispatch in detail; HDR output beyond format choice; quad-buffered stereo.
- Not read: `VKPerfQuery.cpp` beyond its flush and readback; `ObjectCache` static samplers; `VulkanEntryPoints.inl` line by line.
- Nothing here was measured on the Fold 7.

<!-- anchors-ignore: meta.json | a file inside a driver package, not in the tree -->
<!-- anchors-ignore: m_last_present_done | removed before the pin by 1554e4ab -->


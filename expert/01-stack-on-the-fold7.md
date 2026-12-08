# How the four projects meet on the owner's phone

> **Projects:** Mesa `d6cc2dc2e495` · FEX `efe2bb7c6373` · DXVK `736e80bedeb4` · Dolphin `44f6a703cbf2` (the pins of 2 and 3 Dec 2026, in [pins.json](pins.json)) · **AI rules:** [00-ai-rules.md](00-ai-rules.md)
> **Read this when:** a problem on the Galaxy Z Fold 7 could sit in more than one project; you need to know which layer reads a setting; you are about to compare two drivers, two DXVK builds or two FEX builds; you do not know which file in this folder to open.
> **Read first:** nothing. [CONVENTIONS.md](CONVENTIONS.md) explains the labels.
> **Covers:** the seams between the projects: `Source/Windows/` (FEX); `src/dxvk/dxvk_device.cpp`, `src/dxvk/dxvk_device_info.cpp` and `src/util/config/config.cpp` (DXVK); `src/freedreno/vulkan/`, `src/freedreno/common/freedreno_devices.py`, `src/util/os_misc.c` and `src/util/xmlconfig.c` (Mesa); `Source/Core/VideoBackends/Vulkan/` and `Source/Core/VideoCommon/DriverDetails.cpp` (Dolphin); and this repository's phone logs.

## 1. The model in one screen

```text
 Windows game (x86-64 .exe)                         GameCube or Wii game
   GameNative: bionic container,                       Dolphin: an Android app, arm64
   Wine "proton-11.0-2-arm64ec"
   ├─ x86-64 code ─► FEX ARM64EC module               ├─ PowerPC code ─► JitArm64
   │                 (libarm64ecfex.dll)               │
   ├─ 32-bit code ─► FEX WOW64 module                  │
   │                 (libwow64fex.dll)                 │
   ├─ Direct3D 8-11 ─► DXVK (an x86-64 build is        │
   │                   translated by FEX as well)      │
   └─ Direct3D 12 ─► vkd3d-proton (not in this folder) │
   ▼                                                   ▼
 Vulkan through GameNative's "Wrapper":              Vulkan back end: the system driver, or
 Turnip (a fork build) or Qualcomm's driver          a custom driver loaded through libadrenotools
   ▼                                                   ▼
 KGSL, Qualcomm's kernel GPU driver (Turnip: tu_knl_kgsl.cc) ─► Adreno 830 (KGSL chip id 0x44050001)
```

- Every x86 instruction of the game, and of an x86-64 build of DXVK, runs through FEX. The driver runs natively.
- Each layer reads its own settings, at its own time, from its own process: FEX once per process at start (`ProcessInit()`), DXVK from `dxvk.conf` and two environment variables, Turnip from `TU_DEBUG` and its drirc options. On Android, Mesa also reads `debug.mesa.*` system properties when the variable is unset.
- FEX sets one Turnip option by itself under Wine: `tu_override_uncached_as_cache_coherent`.
- Both DXVK and Dolphin change behaviour by driver. DXVK's tiler mode is on for Turnip and for Qualcomm's driver. Dolphin's driver-bug workarounds for Qualcomm apply only to Qualcomm's driver: Turnip counts as Mesa.
- The Turnip on the phone is a fork build, not Mesa at the pin. Every Mesa statement in this folder holds at the pin; check the fork's base before applying one to the phone.

## 2. Map

| Layer | Project | Start reading at the pin | Read in this folder |
|---|---|---|---|
| Translation of x86-64 code under Wine | FEX | `Source/Windows/ARM64EC/` (`Module.cpp`, `libarm64ecfex.def`) | [fex/09](fex/09-wine-arm64ec-and-wow64.md), [fex/06](fex/06-memory-model-tso-smc-signals.md) |
| Translation of 32-bit code | FEX | `Source/Windows/WOW64/` (`libwow64fex.def`) | [fex/09](fex/09-wine-arm64ec-and-wow64.md) |
| Settings shared by both modules | FEX | `Source/Windows/Common/`, `Source/Common/Config.cpp` | [fex/01](fex/01-tree-build-config.md) |
| The JIT itself | FEX | `FEXCore/Source/Interface/Core/` | [fex/02](fex/02-frontend-and-opcode-dispatcher.md) to [fex/05](fex/05-flags-x87-and-vectors.md) |
| Direct3D 8 to 11 and DXGI | DXVK | `src/d3d11/`, `src/d3d9/`, `src/d3d8/`, `src/dxgi/` | [dxvk/06](dxvk/06-d3d11-and-dxgi.md), [dxvk/07](dxvk/07-d3d9-and-d3d8.md) |
| The Vulkan layer under them | DXVK | `src/dxvk/` | [dxvk/02](dxvk/02-device-context-and-cs-thread.md) to [dxvk/04](dxvk/04-pipelines-and-shaders.md) |
| Shader translation | DXVK, dxbc-spirv | `subprojects/dxbc-spirv/` | [dxvk/05](dxvk/05-dxbc-spirv-compiler.md) |
| Presentation and pacing | DXVK | `src/dxvk/dxvk_presenter.cpp` | [dxvk/08](dxvk/08-presentation-and-frame-pacing.md) |
| What DXVK needs from a driver | DXVK | `src/dxvk/dxvk_device_info.cpp` | [dxvk/09](dxvk/09-vulkan-requirements-and-drivers.md) |
| The Vulkan driver | Mesa (Turnip) | `src/freedreno/vulkan/` | [mesa/05](mesa/05-turnip-architecture.md) to [mesa/08](mesa/08-turnip-images-formats-blits.md) |
| Its shader compiler | Mesa (ir3) | `src/freedreno/ir3/` | [mesa/09](mesa/09-ir3-compiler.md) |
| Its kernel interface | Mesa (Turnip) | `src/freedreno/vulkan/tu_knl_kgsl.cc` | [mesa/05](mesa/05-turnip-architecture.md), [mesa/15](mesa/15-turnip-on-android.md) |
| The GPU's description | Mesa | `src/freedreno/common/freedreno_devices.py` | [mesa/10](mesa/10-adreno-hardware-generations.md) |
| Dolphin's CPU translation | Dolphin | `Source/Core/Core/PowerPC/JitArm64/` | [dolphin/03](dolphin/03-jit-infrastructure.md), [dolphin/04](dolphin/04-jitarm64.md) |
| Dolphin's graphics | Dolphin | `Source/Core/VideoCommon/`, `Source/Core/VideoBackends/Vulkan/` | [dolphin/05](dolphin/05-videocommon.md), [dolphin/06](dolphin/06-vulkan-backend.md) |
| Dolphin's Android app | Dolphin | `Source/Android/` | [dolphin/07](dolphin/07-android-app.md) |

## 3. Who translates what on the Windows path

**FEX is two DLLs under Wine.** `Source/Windows/ARM64EC/libarm64ecfex.def` names the 64-bit module `libarm64ecfex.dll`, and `Source/Windows/WOW64/libwow64fex.def` names the 32-bit one `libwow64fex.dll`. Wine's loader drives them through their exports:

| Module | Exports at the pin |
|---|---|
| `libarm64ecfex.dll` | `ProcessInit`, `ProcessTerm`, `ThreadInit`, `ThreadTerm`, `BeginSimulation`, `DispatchJump`, `RetToEntryThunk`, `ExitToX64`, `ResetToConsistentState`, `UpdateProcessorInformation`, `FlushInstructionCacheHeavy`, `BTCpu64FlushInstructionCache`, `BTCpu64IsProcessorFeaturePresent`, `BTCpu64NotifyMemoryDirty`, `BTCpu64NotifyReadFile`, and the memory hooks `NotifyMapViewOfSection`, `NotifyUnmapViewOfSection`, `NotifyMemoryAlloc`, `NotifyMemoryFree`, `NotifyMemoryProtect` |
| `libwow64fex.dll` | The `BTCpu` set: `BTCpuProcessInit`, `BTCpuGetContext`, `BTCpuSetContext`, `BTCpuGetBopCode`, `BTCpuResetToConsistentState`, `BTCpuIsProcessorFeaturePresent`, `BTCpuFlushInstructionCache2`, `BTCpuFlushInstructionCacheHeavy`, and the memory hooks (`BTCpuNotifyMemoryAlloc`, `BTCpuNotifyMemoryProtect`, `BTCpuNotifyMemoryDirty`, `BTCpuNotifyMemoryFree`, `BTCpuNotifyMapViewOfSection`, `BTCpuNotifyUnmapViewOfSection`, `BTCpuNotifyProcessExecuteFlagsChange`, `BTCpuNotifyReadFile`) |

What each export does, and how native and translated code share one process, is in [fex/09](fex/09-wine-arm64ec-and-wow64.md).

**The phone confirms the shape** [F7]. The DirectX 12 probe of 2 December ([kit/wine/results/2026-12-02-d3d12-probe-1.txt](../kit/wine/results/2026-12-02-d3d12-probe-1.txt)) reports machine `0xaa64` and "this process 0x0000: x86-64 code, run by the emulator on ARM64". It sees the CPU as GenuineIntel "Oryon-1" with AVX2 and without AVX-512. Under Wine, FEX always runs AVX with 128-bit Neon, whatever the phone's cores offer: `Source/Windows/Common/CPUFeatures.cpp` turns `SupportsSVE128` and `SupportsSVE256` off "until wine/windows gain support for SVE context save/restore" ([fex/05](fex/05-flags-x87-and-vectors.md)).

**DXVK's architecture is a variable.** In the measured setup of this repository's GTA V notes, GameNative's DXVK 2.4.1 package was an x86-64 build, so FEX translated DXVK's own code as well. A native ARM64EC build of DXVK 2.4.1 was about 4 % slower in GTA V's benchmark pass 4 (41.0 and 40.5 fps against 42.1), although the `dxvk-cs` thread fell from 39 % to 33.5 % of a core [other: AYN Thor, Snapdragon 8 Gen 2; `research/fps/notes/gtav-translation-stack.md`, row translation-stack-09]. Whether GameNative's newer DXVK packages are ARM64EC is open (open question 5 of that note). So a DXVK A/B in GameNative can change two things at once: the DXVK version and whether its code is translated [inferred].

**Where the settings that matter for translation live.** FEX's defaults at the pin are in `FEXCore/Source/Interface/Config/Config.json.in`. The ones GameNative's container editor exposes ("TSO Mode", "Multiblock") default to on: `TSOEnabled` true, `Multiblock` true, with `VectorTSOEnabled` false, `MemcpySetTSOEnabled` false, `HalfBarrierTSOEnabled` true and `VolatileMetadata` true. The environment form is `FEX_` and the upper-case name: `Source/Common/Config.cpp` builds it as `"FEX_" #enum`, so `TSOEnabled` is read as `FEX_TSOENABLED`. The meaning of each is in [fex/06](fex/06-memory-model-tso-smc-signals.md).

## 4. How a setting reaches each layer

| Layer | Where it reads settings | When | Anchor |
|---|---|---|---|
| FEX under Wine | That process's environment (`_environ`), then FEX's config files for that program name | Once, in `ProcessInit()`: `FEX::Config::LoadConfig(AppConfigName, _environ, ...)` with `AppConfigName` the executable's base name | `Source/Windows/ARM64EC/Module.cpp` (WOW64: `Source/Windows/WOW64/Module.cpp`) |
| DXVK | `$DXVK_CONFIG_FILE`, or `dxvk.conf` in the working directory, then `DXVK_CONFIG` (lines split on `;`), then DXVK's built-in profile for the executable | When the `DxvkInstance` is created | `src/util/config/config.cpp` (`Config::getUserConfig()`), `src/dxvk/dxvk_instance.cpp` |
| Turnip debug flags | `TU_DEBUG`; optionally `TU_DEBUG_FILE`, a file Turnip watches | At first use; the file's runtime subset at any time | `src/freedreno/vulkan/tu_util.cc` (`tu_env_init_once()`, `tu_runtime_debug_flags`) |
| Turnip drirc options | The environment variable named like the option, else drirc files | When the instance is created | `src/util/xmlconfig.c` (`os_get_option(name)` in the option parser) |
| Any Mesa option on Android | `getenv()` first; if unset, the system properties `debug.mesa.…` then `vendor.mesa.…` | As the option is read | `src/util/os_misc.c` (`os_get_android_option()`) |
| Dolphin | Its INI layers; the custom driver is GFX `[Settings]` `DriverLibName` | When the video back end starts | `Source/Core/Core/Config/GraphicsSettings.cpp` (`GFX_DRIVER_LIB_NAME`), `Source/Core/VideoCommon/VideoConfig.cpp` |

Four consequences:

1. **A FEX setting must be in each process's own environment when that process starts.** FEX reads it once, in `ProcessInit()`. In the owner's runs, Wine started services with a fresh environment that held only three FEX variables, so the Rockstar launcher's service ran on FEX's defaults until the owner's Wine patch 0006 made `services.exe` pass every `FEX_*` variable on (`kit/wine/README.md`, patch table; `research/STATE.md`, "F7 Wine") [F7].
2. **In DXVK, the user's file and `DXVK_CONFIG` beat the built-in per-game profile.** `Config::merge()` inserts only keys that are not already set, and `DxvkInstance` merges the profile into the user's config, not the other way round (`src/dxvk/dxvk_instance.cpp`). DXVK prints each option it ends up with (`m_config.logOptions()`) and logs "Found config file:" or "Found config env:".
3. **A drirc option set in the environment beats every drirc file.** The parser takes `os_get_option(name)` over the built-in default, and ignores a file's value when the variable is set ("ATTENTION: option value of option %s ignored", `src/util/xmlconfig.c`).
4. **On Android, Mesa options can be set without touching the app's environment.** `os_get_android_option()` turns the name to lower case, replaces `_` by `.`, prefixes `mesa.` unless the name starts with `MESA_`, and tries `debug.` and then `vendor.` in front of it. A build made for API level 33 (Android 13) or later does not try the bare `mesa.` form: the test is on `ANDROID_API_LEVEL`, the level Mesa was built for, not the phone's. So `TU_DEBUG` is read from `debug.mesa.tu.debug`. The key is built in a buffer of `PROP_NAME_MAX` bytes, which `os_misc.c` sets to 128 when `ANDROID_API_LEVEL` is 26 or more (Mesa's default is 35), so a long option name is cut short only in a build for level 25 ([mesa/11](mesa/11-debugging-and-testing.md)). Setting a `debug.` property from `adb shell setprop` without root is [lead]: check with `adb shell getprop`.

## 5. FEX sets a Turnip option for you

Under Wine, FEX turns on a Turnip memory option before the game creates a Vulkan device:

```cpp src=fex:Source/Windows/Common/EnvironmentVariablesHandling.cpp
  if (Sym && getenv("tu_override_uncached_as_cache_coherent") == nullptr) {
    auto WineSetEnv = reinterpret_cast<decltype(__wine_set_unix_env)>(Sym);
    WineSetEnv("tu_override_uncached_as_cache_coherent", "true");
  }
```

- **What it does in Mesa.** `tu_override_uncached_as_cache_coherent` is a drirc option, default false, declared in `src/freedreno/vulkan/tu_drirc_gen.py` ("Only useful under x86 emulation where memory accesses tend to be atomic"). When it is on and the device has cached-coherent memory, `tu_device.cc` records `preferred_uncached_as_cached_index`. `tu_knl.cc` then allocates every request for DEVICE_LOCAL, HOST_VISIBLE and HOST_COHERENT memory without HOST_CACHED as the cached-coherent type.
- **When it does nothing.** On KGSL, `has_cached_coherent_memory` is probed by allocating one page with `KGSL_MEMFLAGS_IOCOHERENT` and write-back caching (`kgsl_is_memory_type_supported()` in `src/freedreno/vulkan/tu_knl_kgsl.cc`). If the kernel or the GPU refuses, the option has no effect. It also has no effect on Qualcomm's driver, and in a Turnip build older than the option.
- **Why.** FEX's comment says uncached memory has "marked overhead due to atomic memory usage" on ARM, because translated x86 code uses load-acquire and store-release accesses. The cost is that the GPU may have to snoop CPU cache lines (`EnvironmentVariablesHandling.cpp`).
- **History** [log]. The Mesa option came in `103887766cb` (written 1 May, landed 8 May 2026) and moved to the generated drirc in `aa26be6ea94` (landed 2 Jun 2026). FEX began setting it in `b7bfbc3fc` (8 May 2026).
- **On the phone.** The default Turnip on an Adreno 830 in GameNative is "Turnip Gen8 V30", a fork build dated 1 May 2026 in this repository's notes (`kit/wine/ENHANCED.md`). Its Mesa base is main of 25 Apr 2026 (`642bed9eba`, `research/adreno-830/notes/verification/custom-drivers.verify.md`), and `103887766cb` is not in that base [log], so V30 most likely lacks the option [inferred], unless one of the fork's 15 commits carries it [lead: read the fork's commits]. The variable is not in the probe's printed environment, because Wine sets it on the Unix side, outside the Windows environment the probe reads [inferred].

## 6. The GPU, as each project sees it

| Project | How it identifies the Adreno 830 | Anchor |
|---|---|---|
| Mesa | `GPUId(chip_id=0x44050001, name="Adreno (TM) 830")`, marked `# KGSL`; family `CHIP.A8XX`; properties `a7xx_base`, `a7xx_gen3`, `a8xx_base`, `a8xx_gen1`, `a8xx_vpc_cache_lg`; `gmem_size` 12 MiB, `num_ccu` 6, `num_slices` 3, `tile_align_w` 96, `tile_align_h` 32, `num_vsc_pipes` 32 | `src/freedreno/common/freedreno_devices.py` |
| Turnip | Vulkan 1.4 on chips of generation 7 and later (`TU_API_VERSION`), vendor ID 0x5143 unless drirc's `force_vk_vendor` is set | `src/freedreno/vulkan/tu_device.cc` |
| DXGI (through DXVK or vkd3d-proton) | "Adreno (TM) 830", vendor 0x5143, device 0x0001, 11,327 MB of video memory [F7] | [the probe](../kit/wine/results/2026-12-02-d3d12-probe-1.txt) |
| DXVK | A tiler: `VK_DRIVER_ID_MESA_TURNIP` and `VK_DRIVER_ID_QUALCOMM_PROPRIETARY` both set tiler mode | `src/dxvk/dxvk_device.cpp` |
| Dolphin | Turnip is vendor `VENDOR_MESA` and driver `DRIVER_FREEDRENO`; Qualcomm's driver is `VENDOR_QUALCOMM` and `DRIVER_QUALCOMM` | `Source/Core/VideoBackends/Vulkan/VulkanContext.cpp` (`DriverIsMesa()`) |

**DXVK's tiler mode.** `DxvkDevice` sets `tilerMode` when the driver is Turnip, Qualcomm's, HoneyKrisp, MoltenVK, PanVK, Arm's, V3DV, Broadcom's, either Imagination driver or KosmicKrisp. `applyTristate()` then lets the option `dxvk.tilerMode` (default `Auto`, `src/dxvk/dxvk_options.cpp`) force it on or off. Tiler mode sets `hints.preferRenderPassOps` and `hints.preferCachedMemory`. What those change is in [dxvk/09](dxvk/09-vulkan-requirements-and-drivers.md).

**Dolphin's workaround table differs by driver.** `Source/Core/VideoCommon/DriverDetails.cpp` applies these Vulkan bugs to `DRIVER_QUALCOMM` only: `BUG_BROKEN_D32F_CLEAR`, `BUG_BROKEN_REVERSED_DEPTH_RANGE`, `BUG_SLOW_CACHED_READBACK_MEMORY` and `BUG_PRIMITIVE_RESTART` on every OS; and on Android, `BUG_SLOW_OPTIMAL_IMAGE_TO_BUFFER_COPY` and `BUG_BROKEN_TEV_COLOR_ZERO` (the latter from driver version `0x802bc000`). On Turnip none of these is set, so a difference between the two drivers in Dolphin can come from Dolphin's own workarounds as well as from the drivers. What each bug changes is in [dolphin/06](dolphin/06-vulkan-backend.md).

**Dolphin's custom driver.** On Android arm64, when GFX `DriverLibName` is set and the device runs API level 28 or later (`SupportsCustomDriver()`), `Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp` opens the driver with `adrenotools_open_libvulkan()` and the flags `ADRENOTOOLS_DRIVER_FILE_REDIRECT` and `ADRENOTOOLS_DRIVER_CUSTOM`. If that fails it logs "Loading driver … failed." and falls back to the system `libvulkan`.

## 7. What DXVK at the pin needs from the driver

- **A Vulkan 1.3 device.** `DxvkVulkanApiVersion` is `VK_API_VERSION_1_3` (`src/dxvk/dxvk_instance.h`). A device below it fails `DxvkDeviceCapabilities::checkDeviceCompatibility()` with "Device does not support Vulkan 1.3".
- **And every feature marked required in `DxvkDeviceCapabilities::getFeatureList()`** (`src/dxvk/dxvk_device_info.cpp`; the macros' last argument is `require`). Among them: `geometryShader`, `textureCompressionBC`, `shaderInt64`, `bufferDeviceAddress`, `descriptorIndexing`, `dynamicRendering`, `synchronization2`, `maintenance4`, `depthClipEnable`, `robustBufferAccess2` and `nullDescriptor` from robustness2, `khrLoadStoreOpNone`, and `maintenance5` and `maintenance6`.
- **What this means on the phone** [inferred]. `maintenance5` and `maintenance6` are core in Vulkan 1.4 (both are members of `VkPhysicalDeviceVulkan14Features` in `include/vulkan/vulkan_core.h`), and Turnip reports 1.4 on this GPU. This is the precise form of "DXVK 3 needs Vulkan 1.4 features" in this repository's notes: the version check asks for 1.3, and the feature check asks for two extensions that 1.4 made core. The container's environment sets `WRAPPER_VK_VERSION=1.3.284` [F7]. If GameNative's wrapper hides extensions above the version it reports, DXVK at the pin would refuse the device [lead: read the wrapper's source]. A Turnip built for Android can also hide them: `android-strict`, on by default, drops each KHR extension that Android's allow list admits only above the build's `-Dplatform-sdk-version`, and `VK_KHR_maintenance5`, `VK_KHR_maintenance6` and `VK_KHR_load_store_op_none` are admitted at level 35, so a strict build for level 34 cannot run DXVK at the pin ([mesa/15](mesa/15-turnip-on-android.md)). `textureCompressionBC` is on in Turnip except on the A702 (`tu_device.cc`). The container also sets `WRAPPER_EMULATE_BCN=3` [F7]; what that does is not read [lead].

## 8. Turnip's debug flags in the container

The probe printed `TU_DEBUG=noconform,nolrz` in the container's environment [F7].

- **`noconform` does nothing in Mesa at the pin.** It was removed in `82b868960e0` (written 10 Apr, landed on main 23 Sep 2026, first in 26.3; "tu: Enable VK_KHR_multiview and Vulkan 1.3 on all a6xx devices") [log]. `parse_debug_string()` in `src/util/u_debug.c` matches each comma-separated name against the table and skips unknown names without a warning. V30's Mesa base is main of 25 Apr 2026 (`642bed9eba`, `research/adreno-830/notes/verification/custom-drivers.verify.md`), before the removal, so V30 still accepts the name [log]; on the A830 it changes nothing there either, as its only use, the multiview check in that base's `tu_device.cc`, is already true through `has_hw_multiview` [inferred].
- **`nolrz` turns off LRZ, the low-resolution depth buffer.** It is checked in `src/freedreno/vulkan/tu_lrz.cc`. LRZ rejects hidden fragments early, so turning it off costs fragment work in scenes with overdraw [inferred]; what LRZ does and when Turnip disables it by itself is in [mesa/07](mesa/07-turnip-tiled-rendering.md). Why the container sets it is not documented in this repository [lead]. It is a candidate for a measured A/B, one change at a time, cool start, as `research/STATE.md` requires.
- **A flag set in `TU_DEBUG` cannot be changed while the game runs.** `TU_DEBUG_FILE` names a file that Turnip watches. The flags in `tu_runtime_debug_flags`, among them `sysmem`, `gmem`, `nolrz`, `nobin` and `flushall`, can be changed by editing it. But any runtime flag that is also in `TU_DEBUG` stays fixed, and Turnip warns "TU_DEBUG_FILE is set (%s), but TU_DEBUG is also set" (`tu_util.cc`).

## 9. Which file to read for a symptom

| Symptom on the phone | Likely layers, in order | Read |
|---|---|---|
| The game does not start; the log says the device lacks Vulkan 1.3 or a feature | DXVK's device check, then the wrapper and the driver | [dxvk/09](dxvk/09-vulkan-requirements-and-drivers.md), section 7 above |
| A crash or a hang in the game's own code, or wrong results that change with TSO or Multiblock | FEX | [fex/06](fex/06-memory-model-tso-smc-signals.md), [fex/09](fex/09-wine-arm64ec-and-wow64.md), [fex/10](fex/10-testing-and-debugging.md) |
| A launcher or helper process behaves differently from the game | FEX settings not reaching that process | Section 4 above, [fex/09](fex/09-wine-arm64ec-and-wow64.md), `kit/wine/README.md` |
| Stutter the first time an effect appears | Shader compilation in DXVK or Dolphin, then ir3 | [dxvk/04](dxvk/04-pipelines-and-shaders.md), [dolphin/05](dolphin/05-videocommon.md), [mesa/09](mesa/09-ir3-compiler.md) |
| Uneven frame times at a steady frame rate | DXVK's presenter, then the compositor | [dxvk/08](dxvk/08-presentation-and-frame-pacing.md) |
| Corruption or flicker on Turnip only | Turnip's tiled rendering, LRZ and image layouts | [mesa/07](mesa/07-turnip-tiled-rendering.md), [mesa/08](mesa/08-turnip-images-formats-blits.md), [mesa/15](mesa/15-turnip-on-android.md) |
| A problem on Qualcomm's driver only | DXVK's and Dolphin's driver-specific paths; the driver itself has no source | [dxvk/09](dxvk/09-vulkan-requirements-and-drivers.md), [dolphin/06](dolphin/06-vulkan-backend.md) |
| A GPU fault or a lost device | Turnip's submission and KGSL | [mesa/05](mesa/05-turnip-architecture.md), [mesa/11](mesa/11-debugging-and-testing.md) |
| Dolphin is slow on the CPU side | JitArm64, then the CPU and GPU threads | [dolphin/04](dolphin/04-jitarm64.md), [dolphin/02](dolphin/02-core-threads-timing-state.md) |
| A setting seems to be ignored | The layer reads it elsewhere or at another time | Section 4 above |

## Invariants

- **I1.** FEX takes its settings from the environment of each process when that process starts (`ProcessInit()` in `Source/Windows/ARM64EC/Module.cpp`). Broken when a process is started without the variables: it then runs with FEX's defaults, as the Rockstar service did before the owner's patch 0006 (`kit/wine/README.md`) [F7].
- **I2.** In DXVK, the user's configuration wins over the built-in per-game profile (`Config::merge()` in `src/util/config/config.cpp` only inserts missing keys). Broken by nothing in DXVK; a reader who assumes the opposite misreads a log.
- **I3.** In Mesa, an environment variable beats the drirc files for the option of the same name (`src/util/xmlconfig.c`). On Android, a system property is used only when the variable is unset (`os_get_option_internal()` in `src/util/os_misc.c`).
- **I4.** DXVK's tiler mode follows the driver ID, not the GPU (`src/dxvk/dxvk_device.cpp`). The same Adreno 830 gives tiler mode on both drivers.
- **I5.** Dolphin's Qualcomm workarounds follow the driver ID, not the GPU (`Source/Core/VideoBackends/Vulkan/VulkanContext.cpp`, `Source/Core/VideoCommon/DriverDetails.cpp`). Switching Dolphin to Turnip removes them.

## Pitfalls

- **P1. Taking a Turnip flag from an older guide.** `noconform` was removed in `82b868960e0` and is ignored without a warning (section 8). Check every `TU_DEBUG` name against `tu_debug_options` in `src/freedreno/vulkan/tu_util.cc` for the build in use.
- **P2. Comparing DXVK builds without checking what they are compiled for.** An ARM64EC build and an x86-64 build differ in what FEX translates (section 3).
- **P3. Reading Mesa at the pin as the phone's driver.** The phone runs fork builds of Turnip. A fix or option at the pin may be missing from them, and they may carry patches the pin lacks; [mesa/15](mesa/15-turnip-on-android.md) covers what is known about them.
- **P4. Setting a FEX variable in a launcher and expecting the game to inherit it.** Only processes started with that environment get it (I1).
- **P5. Blaming the driver for a Dolphin difference between Turnip and Qualcomm's driver.** Dolphin's own workaround table changes with the driver (I5).

## How to check

- **Which driver and DXVK version are running:** DXVK's log prints "DXVK:" with the version, the executable ("Game:"), every effective option, and for each adapter its "Driver" line with name and version (`DxvkDeviceCapabilities::logDeviceInfo()`). `DXVK_LOG_LEVEL` sets the level (`info` is enough for these lines). `DXVK_LOG_PATH` names the folder for the log files, which are called after the executable; `none` turns them off, and under Wine with no path set DXVK writes to Wine's console output instead of a file (`Logger::getFileName()` in `src/util/log/log.cpp`).
- **What GPU and features Direct3D sees:** the owner's probe, `kit/wine/README.md` and `kit/wine/ENHANCED.md` (its output is [the probe file](../kit/wine/results/2026-12-02-d3d12-probe-1.txt)).
- **Whether Dolphin loaded the custom driver:** its log has "Loading driver: …" and "Successfully loaded driver: …", or "Loading system driver" (`VulkanLoader.cpp`, category `HOST_GPU`).
- **Turnip flags without restarting:** start with `TU_DEBUG_FILE` set, keep runtime flags out of `TU_DEBUG`, and edit the file (section 8). With `TU_DEBUG=startup`, Turnip logs the flags it parsed and that it is watching the file.
- **Re-check this file against newer sources:** [REFRESH.md](REFRESH.md).

## In flux at the pin

- Turnip's KGSL back end moved in November 2026 [log]: `a5b7ecdf797` (heap budget tracked across instances, 23 Nov), `1eda96238b6` and `03cb1ebc72d` (locking, 18 Nov). A fork build from before then has none of them.
- DXVK's minimum is Vulkan 1.3 at the pin (`DxvkVulkanApiVersion`). Check `src/dxvk/dxvk_instance.h` after a DXVK update.
- GameNative's FEX build number moves weekly: this repository's notes give 2611-gn-7 for v1.4.1 and 2611-gn-13 for master from 2 Dec 2026 (`research/fps/04-gta-v-in-gamenative.md`). How those builds differ from FEX at the pin is in [fex/11](fex/11-bleeding-edge-2026.md).

## Terms

- **ARM64EC:** the Windows ABI in which native ARM64 code and emulated x86-64 code share one process; Wine's arm64ec builds use it, and FEX's `libarm64ecfex.dll` translates the x86-64 side.
- **WOW64:** the Windows layer that runs 32-bit programs; under Wine on ARM64, FEX's `libwow64fex.dll` translates their code.
- **KGSL:** Qualcomm's kernel GPU driver on Android; Turnip talks to it through `tu_knl_kgsl.cc` instead of the upstream DRM `msm` driver.
- **drirc option:** a Mesa driver option with a default, settable from drirc files or an environment variable of the same name.
- **Tiler mode:** DXVK's set of hints for tile-based GPUs, chosen by driver ID.
- **Fork build:** a Turnip built from a Mesa fork rather than from Mesa itself, as the ones GameNative ships.

## Not covered

- Wine itself, GameNative's code, its "Wrapper" Vulkan layer and vkd3d-proton: none of their trees was read for this file. What its WRAPPER variables do is unknown here.
- Qualcomm's proprietary driver: there is no source. Its behaviour enters this folder only through the projects that work around it.
- The fork builds of Turnip that GameNative and others ship: [mesa/15](mesa/15-turnip-on-android.md) says what is known.
- How Wine decides which code in an ARM64EC process is native and which is translated: [fex/09](fex/09-wine-arm64ec-and-wow64.md).
- Android's own Vulkan loader and its layers.

<!-- anchors-ignore: FEX_TSOENABLED | built as "FEX_" #enum in Source/Common/Config.cpp -->
<!-- anchors-ignore: WRAPPER_VK_VERSION WRAPPER_EMULATE_BCN | set in GameNative's container, read in the phone's probe output; no pinned tree has them -->

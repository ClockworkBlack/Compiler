> The working record of one checker, 5 Dec 2026. The staged lines in [../README.md](../README.md) are the final form: times there are in UTC, pins read "repo at X", and later findings are added (for Banana Native, VBD10 answers the open item on `dm_thermal_now`).

# DXVK claims DX1–DX13: checked at the source

Checked 5 Dec 2026 against a `git clone --filter=blob:none https://github.com/doitsujin/dxvk` (master head `06ecdaa28da8ba07f7853d397040f7cc00207caa`, 4 Dec 2026), reading files with `git show <tag>:<path>`; line numbers counted with `cat -n` at the tag. Ph42oN/dxvk-gplasync read through gitlab.com's API and raw files.

**Pins used**

| Tag | Full commit | Commit date |
|---|---|---|
| v2.4.1 | 0cf05780abd7250c2cd713b7749cf32180157cf5 | 2024-09-26 |
| v2.5 | 56b7c8cd41ea17c0656f9485730fea5d55b3db62 | 2024-11-11 |
| v2.6 | ad253b8a7e20b7cf16fce7d1c505928a434eac29 | 2025-03-13 |
| v2.7 | 54e9c1baa2b57d848ec35089b93844550c6a6277 | 2025-07-05 |
| v2.7.1 | c3dd74be6baec53786d4e064a572185b70347a17 | 2025-08-30 |
| v3.0 | 97fe0c66f89d3c8977578e1b500907306d4af536 | 2026-06-23 (tagged 25 Jun, 19:32 UTC) |
| v3.1.1 | b1a1c99ab52b687cf950d62c88bc2fa316b41663 | 2026-09-15 |
| v3.2 | 1011dd97474a1c8c2608f3466429e4df45b36b7c | 2026-11-26 11:00:13 UTC (tag object fe14e89, tagged 11:02:04 UTC) |

**Coverage and blocks.** github.com web pages (releases, Actions run pages) answered 403 through the proxy, and `gh api` refused this repository ("GitHub access to this repository is not enabled for this session"). So the release-note quotes (DX4, DX11) and the Actions run page (DX13) could not be read at the origin. Everything else was read in code at the pins above. Gemini's note that master is "4 commits after v3.2" is wrong: on 4 Dec master is 23 commits ahead. Of the files cited, only `dxvk.conf` changed after v3.2 (2fd91e36, 30 Nov 2026, removed 14 lines at about line 943, the d3d8 batching option). So Gemini's "zero commits touched dxvk.conf after 1011dd9" is wrong, though its line numbers 1–350 still hold. `src/dxgi/dxgi_adapter.cpp`, `build-arm64x.txt` and `VP_DXVK_requirements.json` are the same at v3.2 and master.

---

## DX1: the adapter gate (priority)

- **Gemini:** in v3.2, `VP_DXVK_requirements.json` sets `"api-version": "1.3.204"` and requires five `dxvk_common_required` extensions, among them the Vulkan 1.4-promoted maintenance5, maintenance6 and load_store_op_none. Its expert notes add that VK_EXT_transform_feedback is required for D3D11, and that the stock 1.3.284 driver "will be refused by DXVK 3.0–3.2 unless" all of these are backported.
- **VERDICT: corrected.** The JSON facts are right, but the JSON is not the gate. It is a Vulkan Profiles document that no code in the tree reads: `git grep VP_DXVK` outside the file finds nothing. The real gate is `DxvkDeviceCapabilities::checkDeviceCompatibility()` in `src/dxvk/dxvk_device_info.cpp`, and it does not need Vulkan 1.4:
  - It refuses a device that reports an apiVersion below `VK_API_VERSION_1_3`, which is 1.3.0, not 1.3.204.
  - It refuses a device with no graphics queue.
  - It refuses a device that lacks any row of the feature table marked `true`: **53 rows at v3.0, v3.1.1 and v3.2**, against 41 at v2.7 and v2.7.1.
  - When descriptor heaps are not in use, it also refuses a device whose `maxPushConstantsSize` is under 256 bytes.
  - The three extensions Gemini names are core in Vulkan 1.4, but DXVK requires them as extensions, which a 1.3 driver can list.
  - VK_EXT_transform_feedback is **optional** at v3.2. Without it, only `CreateGeometryShaderWithStreamOutput` fails, with `DXGI_ERROR_INVALID_CALL`.
- **History of the required rows** (each a commit, with its first tag):
  - maintenance5 required from v2.7, in the new capability class 5a4d89217249780e17451dbf6c7f678a4a0d472d (2025-06-02).
  - maintenance6 required from v3.0: 9ca8f647753a3f559bc82ebad408d39fc19c9bf6 (2025-09-09).
  - KHR_load_store_op_none required from v3.0: a26f90e2083e48f1d6e5f92bf3e3bb2a8b029667 (2026-02-16).
  - **VK_KHR_pipeline_library was hard-required in v2.7 and v2.7.1** and dropped in v3.0: 3a57d414db3a14f2d43fe69285bba78a06bd035b (2026-05-04), "Don't hard-require KHR_pipeline_library".
- **The gate at v2.4.1 is different code:**
  - `DxvkDeviceFilter::testAdapter` skips devices below Vulkan 1.3.0.
  - `D3D11Device::GetMaxFeatureLevel` calls `checkFeatureSupport()` with the D3D11 feature set and returns level 0 (no device) on failure.
  - Required extensions at v2.4.1: robustness2 and swapchain (`DxvkExtMode::Required`). maintenance5 is Optional; load_store_op_none and maintenance6 are not listed.
  - D3D11 at v2.4.1 hard-requires `transformFeedback` and `geometryStreams`, along with geometry shaders, BC textures and the rest of its 10_1 list.
- **v2.7.1 → v3.2:** 12 rows were added (fragmentStoresAndAtomics, samplerAnisotropy, shaderInt16, storageBuffer16BitAccess, storageBuffer8BitAccess, scalarBlockLayout, shaderInt8, inlineUniformBlock, computeFullSubgroups, subgroupSizeControl, depthClipEnable, khrLoadStoreOpNone and maintenance6) and 1 was removed (khrPipelineLibrary). 41 + 13 − 1 = 53.
- **Wording the source supports:**
  - DXVK 3.2's code gate is Vulkan ≥ 1.3.0 plus a graphics queue, 53 required feature or extension rows, and ≥ 256 bytes of push constants (waived with descriptor heaps).
  - VK_KHR_maintenance5, VK_KHR_maintenance6 and VK_KHR_load_store_op_none are required as extensions, which a Vulkan 1.3 driver can list.
  - The JSON profile, with its api-version 1.3.204, is documentation, not a check.
- **Pins:**
  - doitsujin/dxvk v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c:
    - `src/dxvk/dxvk_instance.h` L12;
    - `src/dxvk/dxvk_device_info.cpp` L779–804 (the gate) and L835–1100+ (the feature table: required rows in L859–948, L965, L1026, L1028, L1070, L1073, L1074, L1100; transform feedback optional at L1044–1045);
    - `src/dxvk/dxvk_limits.h` L22;
    - `VP_DXVK_requirements.json` L76–125 (`dxvk_common_required`) and L421–554 (profiles, api-version at L424 and others).
  - v2.7.1 @c3dd74be6baec53786d4e064a572185b70347a17: `src/dxvk/dxvk_device_info.cpp` L629–654 (the gate; the push-constant check is unconditional, L650–651) and L877–878 (khrPipelineLibrary, required).
  - v2.4.1 @0cf05780abd7250c2cd713b7749cf32180157cf5:
    - `src/dxvk/dxvk_device_filter.cpp` L24–31;
    - `src/dxvk/dxvk_adapter.cpp` L172–266;
    - `src/dxvk/dxvk_extensions.h` L312, L322, L326;
    - `src/d3d11/d3d11_device.cpp` L1847–1854 and L1884–1918 (transform feedback L1917–1918).
- **Quote** (v3.2 `dxvk_device_info.cpp` L780, L786, L800):
  ```
      if (m_properties.core.properties.apiVersion < DxvkVulkanApiVersion) {
      if (m_queueMapping.graphics.family == VK_QUEUE_FAMILY_IGNORED)
      if (!m_featuresEnabled.extDescriptorHeap.descriptorHeap && m_properties.core.properties.limits.maxPushConstantsSize < MaxTotalPushDataSize)
  ```
  L1068–1070:
  ```
        /* LOAD_OP_NONE for certain tiler optimizations. Core feature
         * in Vulkan 1.4, so probably supported by everything we need. */
        ENABLE_EXT(khrLoadStoreOpNone, true),
  ```
  v2.7.1 L877–878:
  ```
        /* Dependency for graphics pipeline library */
        ENABLE_EXT(khrPipelineLibrary, true),
  ```
- **Gemini's quotes:**
  - `"VK_KHR_maintenance5": 1` is at JSON L79, inside its 77–83: **yes**.
  - `appInfo.apiVersion = DxvkVulkanApiVersion;` is at `dxvk_instance.cpp` L249: **yes**.
  - The "18 explicit feature booleans" of `dxvk_common_required` (L84–117): yes, 18. VK_EXT_transform_feedback is under `d3d11_baseline` (L286–288): yes.
- **Label:** [doc].
- **Chain:**
  - **Agrees with D14.1 and D14.2:** the 53 rows and their split of 22 core, 2 Vulkan 1.1, 14 Vulkan 1.2, 8 Vulkan 1.3 and 7 extension rows were recounted and match; maintenance5 has been required since 2.7.
  - **Agrees with D14.3:** the stock driver lists the extensions.
  - **Adds** the v2.7 and v2.7.1 KHR_pipeline_library requirement, which no chain line holds. Samsung's stock builds on FauxVkDB list no VK_KHR_pipeline_library (`research/turnip-adreno830/data/a830-vulkan-extensions-by-driver.tsv`, row VK_KHR_pipeline_library: "-" for both stock builds) [8E]/[F7 other owner]. So DXVK 2.7 and 2.7.1 would most likely skip the System driver (see VXL1).
  - **Adds** that 2.4.1 hard-requires transform feedback with geometry streams for D3D11.
  - **Contradicts** Gemini's UL11 and expert note: 3.x is not the version at risk on the System driver; 2.7.x is.

## DX2: tiler mode and driver-specific behaviour (priority)

- **Gemini:** `dxvk.conf` defines `dxvk.tilerMode = Auto` (Auto, True or False) to control submission heuristics and non-default behaviour on tiling GPUs, lines 207–214.
- **VERDICT: confirmed** (the conf text). The C++ that Gemini did not open:
  - **Auto detection.** Auto turns tiler mode on for these driver IDs: MESA_TURNIP, QUALCOMM_PROPRIETARY, MESA_HONEYKRISP, MOLTENVK, MESA_PANVK, ARM_PROPRIETARY, MESA_V3DV, BROADCOM_PROPRIETARY, IMAGINATION_OPEN_SOURCE_MESA, IMAGINATION_PROPRIETARY and MESA_KOSMICKRISP. It sets `preferRenderPassOps` and `preferCachedMemory` (v3.2 `src/dxvk/dxvk_device.cpp` L696–712). It first appears in v2.6 (`dxvk_device.cpp` L438–454: the same check with Turnip and Qualcomm, plus `preferPrimaryCmdBufs = …HONEYKRISP || !tilerMode`). It is absent in v2.5.
  - **Multi-draw.** Qualcomm's proprietary driver gets EXT_multi_draw disabled. At v2.6, `dxvk_adapter.cpp` L309–312 reads: "Proprietary qcom is broken and will fail device creation if we enable EXT_multi_draw". From v2.7 the comment reads "broken on proprietary qcom on some devices" (v3.2 `dxvk_device_info.cpp` L566–568).
  - **Constant arrays.** Large constant arrays are lowered by DXVK on any driver that is not RADV, NVK, Turnip, Honeykrisp, llvmpipe or ANV, so on Qualcomm's but not on Turnip. This is first in v3.0 (`dxvk_device.cpp` L842; absent in v2.6 and v2.7.1); at v3.2 it is L801–810.
  - **Descriptor heaps** are kept only on RADV, NVK, llvmpipe, ANV and NVIDIA ≥ 595.84, with the comment "Keep this disabled on Turnip for now" (v3.2 `dxvk_device_info.cpp` L497–515). Descriptor buffers are kept only on RADV, NVK and llvmpipe, plus some NVIDIA, AMD and Intel GPUs (L521–546).
- **Wording:**
  - `dxvk.tilerMode` (Auto by default; True or False forces it) exists from 2.6.
  - In Auto mode it switches on by itself for Turnip (driver ID 18) and Qualcomm's driver (ID 8), and for 9 other tiler drivers.
- **Pins:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c: `dxvk.conf` L207–214; `src/dxvk/dxvk_options.cpp` L29; `src/dxvk/dxvk_device.cpp` L696–712 and L801–810; `src/dxvk/dxvk_device_info.cpp` L497–515 and L566–568. v2.6 @ad253b8a7e20b7cf16fce7d1c505928a434eac29: `src/dxvk/dxvk_device.cpp` L438–454 and `src/dxvk/dxvk_adapter.cpp` L309–312.
- **Quote** (v3.2 `dxvk_device.cpp` L696–699, L710):
  ```
      // On tilers we need to respect render passes some more. Most of
      // these drivers probably can't run DXVK anyway, but might as well
      bool tilerMode = m_adapter->matchesDriver(VK_DRIVER_ID_MESA_TURNIP)
                    || m_adapter->matchesDriver(VK_DRIVER_ID_QUALCOMM_PROPRIETARY)
      applyTristate(tilerMode, m_options.tilerMode);
  ```
- **Gemini's quote** ("# Controls tiler optimizations. … # dxvk.tilerMode = Auto"): at L207–214, **yes**.
- **Label:** [doc].
- **Chain:** **agrees with D14.4** (multi-draw since 2.6, lowering on Qualcomm only; the lowering's first tag is 3.0, which D14.4 does not state), **D14.5**, **D14.7** and **C14.2** (tiler path from 2.6). It **adds** the first tags: lowering from 3.0, and multi-draw's 2.6 comment "will fail device creation".

## DX3: frame limiting (priority)

- **Gemini:** `dxvk.conf` defines `dxgi.maxFrameRate`, `d3d9.maxFrameRate` and `dxvk.maxFrameRate`, all 0, with the sign rules 0, n, −n and −1 (L86–96).
- **VERDICT: confirmed.**
- **What the code adds:**
  - `dxvk.maxFrameRate` is read first, falling back to `dxgi.maxFrameRate`: from v3.0 (`src/dxgi/dxgi_options.cpp` L144–145), and at v3.2 L215–216. v2.4.1 and v2.7.1 read only `dxgi.maxFrameRate` (L93).
  - **DXVK_FRAME_RATE** was read at v2.4.1 in `src/util/util_fps_limiter.cpp` L15–25 (constructor, `m_envOverride = true`) and at v2.7.1 in the same file at L128–129 (`getEnvironmentOverride()`).
  - It was removed by dae35be7ebef2f0ab3e16583d9c491cbd180da37 (2025-11-17, "[dxvk] Remove DXVK_FRAME_RATE env var"), first in v3.0.
  - `git grep DXVK_FRAME_RATE` finds no hit in src/ at v3.0 or v3.2.
- **Wording:**
  - n caps at n fps. −n caps only while the game runs clearly faster than n, and does not engage under VSync or an external limiter. −1 never limits. 0 limits to the display rate only when VSync is on and the display mode does not match.
  - In 2.4.1 DXVK_FRAME_RATE was read by the FPS limiter and overrode the config; from 3.0 it is not read.
- **Pins:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `dxvk.conf` L75–96 and `src/dxgi/dxgi_options.cpp` L215–216; v2.4.1 @0cf05780abd7250c2cd713b7749cf32180157cf5 `src/util/util_fps_limiter.cpp` L15–25.
- **Quote** (v2.4.1 `util_fps_limiter.cpp` L15–21):
  ```
    FpsLimiter::FpsLimiter() {
      std::string env = env::getEnvVar("DXVK_FRAME_RATE");

      if (!env.empty()) {
        try {
          setTargetFrameRate(std::stod(env), 0);
          m_envOverride = true;
  ```
- **Gemini's quotes:** at L86–96, **yes**; the warning at L79–80, **yes**. The claim that DXVK 3.2 uses VK_EXT_present_timing for `dxvk.maxFrameRate` comes from the release notes, so it is **unchecked**. The 3.2 code does enable presentTiming, presentAtAbsoluteTime and presentAtRelativeTime as optional features (`dxvk_device_info.cpp` L1020–1023); whether the limiter uses them was not traced.
- **Label:** [doc].
- **Chain:** agrees with **D14.21** (DXVK_FRAME_RATE removed in 3.0), **D16.15** and **C14.5**. It adds the reading site at 2.4.1 and the removal commit. The sleep thread without present timing was **not read** (open).

## DX4: shader cache and gplasync

- **Gemini:** v3.0 added an on-disk shader IR cache in the prefix's AppData/Local, which DXVK_SHADER_CACHE_PATH overrides; dxvk-gplasync lives at gitlab.com/Ph42oN/dxvk-gplasync.
- **VERDICT: confirmed in code.** The release-note quote is unchecked (github.com blocked).
- **The cache path:** `DxvkShaderCache::getDefaultFilePaths()` takes, in order:
  1. DXVK_SHADER_CACHE_PATH;
  2. on Windows builds, `%LOCALAPPDATA%`;
  3. XDG_CACHE_HOME;
  4. `$HOME/.cache`;

  then it appends `dxvk`. `src/dxvk/dxvk_shader_cache.cpp` exists from v3.0 and is absent at v2.7.1.
- **The state cache:** `src/dxvk/dxvk_state_cache.cpp` exists at v2.6 and is absent at v2.7 and v2.7.1, which matches "state cache removed in 2.7".
- **gplasync:** the GitLab project Ph42oN/dxvk-gplasync (id 43488626) has tags:

  | Tag | Commit | Date |
  |---|---|---|
  | v2.4.1-1 | 36ae9447b4fc4a4f8535e8c1d54d09ebba834d18 | 2024-09-27 |
  | v2.7-1 | aad948e38206fd9d7f080ba9f102f2e8c1ba0aaa | 2025-07-13 |
  | v2.7.1-1 | 209a3069a19d13efb019e111f27114c185e86092 | 2025-09-17 |
  | v3.0-1 | 886817064e64544e103ce017ab5a49398d517c8a | — |
  | v3.1.1-1 | 9a835c18d53e35ddee477709f5b9b31089bf44cd | 2026-09-19 |

- **DXVK_GPLASYNCCACHE:** at tag v2.7-1, `patches/dxvk-gplasync-2.6.2-1.patch` has 8 `gplAsyncCache` hits and `patches/dxvk-gplasync-2.7-1.patch` has **0**. So the option is gone from the 2.7-1 code, although the README at v2.7-1 (L12, L16) still documents `DXVK_GPLASYNCCACHE=1`: the README is stale.
- **Wording:**
  - From 3.0 DXVK caches compiled shaders in `%LOCALAPPDATA%\dxvk` inside the prefix, or in `$DXVK_SHADER_CACHE_PATH`.
  - The state cache file is gone from 2.7.
  - gplasync's cache option is in its 2.6.2-1 patch but not in its 2.7-1 patch.
- **Pins:**
  - v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `src/dxvk/dxvk_shader_cache.cpp` L612–636;
  - v3.0 @97fe0c66f89d3c8977578e1b500907306d4af536, the same function at L623–634;
  - gitlab Ph42oN/dxvk-gplasync @aad948e38206fd9d7f080ba9f102f2e8c1ba0aaa (v2.7-1): `README.md` L12, L16; the `patches/` files above.
- **Quote** (v3.2 L613–617):
  ```
      std::string cachePath = env::getEnvVar("DXVK_SHADER_CACHE_PATH");

      if (cachePath.empty()) {
        #ifdef _WIN32
        cachePath = env::getEnvVar("LOCALAPPDATA");
  ```
- **Gemini's quote** (v3.0 notes): **not checked** (github.com 403).
- **Not done:** the draw-time compile path without GPL (open).
- **Label:** [doc].
- **Chain:** agrees with **D14.21** (2.7 no state cache, 3.0 shader cache) and **D14.22**. It **adds** that gplasync 2.7-1 dropped the cache option in code while its README still lists it.

## DX5: DXGI vendor hiding and memory clamps

- **Gemini:** `hideGpu` applies only to NVIDIA, AMD and Intel vendor IDs; maxDeviceMemory and maxSharedMemory clamp only when positive and smaller (master L437–446, L487–494, L508–510).
- **VERDICT: confirmed.** The file is identical at v3.2 and master, so the lines hold at v3.2.
- **Also confirmed in code:**
  - With no shared (non-device-local) memory, `sharedMemory = deviceMemory` (L465–466).
  - 32 MiB is subtracted from either figure only if it is an exact multiple of 4 GiB (L479–485).
  - At v2.4.1 the same rules sit at `dxgi_adapter.cpp` L308–310 (hide), L349 (shared = device) and L372–378 (clamps).
- **Wording:**
  - DXVK replaces the vendor ID only for NVIDIA, AMD or Intel IDs (each behind its own option), so Qualcomm's 0x5143 is always reported.
  - With no non-local heap, shared memory reports the same figure as video memory.
  - The two options only lower these figures.
- **Pin:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `src/dxgi/dxgi_adapter.cpp` L434–451, L460–466, L487–494, L504–510.
- **Quote** (L438–440):
  ```
        bool hideGpu = (adapterInfo.vendorId == uint16_t(DxvkGpuVendor::Nvidia) && hideNvidiaGpu)
                    || (adapterInfo.vendorId == uint16_t(DxvkGpuVendor::Amd) && options->hideAmdGpu)
                    || (adapterInfo.vendorId == uint16_t(DxvkGpuVendor::Intel) && hideIntelGpu);
  ```
- **Gemini's quote:** at **L438–446**, not 437–446 (L437 is blank). The clamps at L488–494 (comment at L487) and L508–510: yes.
- **Not read:** the largest-device-local-heap sizing in `dxvk_adapter.cpp`.
- **Label:** [doc].
- **Chain:** agrees with **D14.15** (0x5143, and 11,327 MB as both video and shared memory).

## DX6: DXVK 2.5 timeline semaphores and staging throttle

- **Gemini:** not found.
- **VERDICT: corrected** (found).
- **Timeline semaphores:** commit 27539fc83847c74e619307c606309234d8a3b2e0, "[dxvk] Use timeline semaphores for GPU synchronization", 2024-10-18, first in v2.5 (`git describe --contains`: v2.5~165).
- **The staging throttle at v2.5:**
  - `MaxMemoryPerSubmission` is 48 MiB on 64-bit (12 MiB on 32-bit), and `MaxMemoryInFlight` is 3 × that, 144 MiB (`src/d3d11/d3d11_initializer.h` L29, L33).
  - `D3D11ImmediateContext::ThrottleAllocation()` forces a flush once ≥ 48 MiB of staging memory has been allocated since the last reset.
  - It stalls the calling thread when the staging memory in flight exceeds the amount allocated since the last reset plus 144 MiB.
  - `ThrottleDiscard` applies the same 48 MiB rule to discard memory (`src/d3d11/d3d11_context_imm.cpp` L1034–1060).
- **The new allocator:** not checked.
- **Wording:**
  - The flush comes at 48 MiB of staging or discard memory since the last flush.
  - The stall comes at more than 144 MiB (3 × 48) in flight beyond what was allocated since the last flush. That is at most about 4 × 48 MiB in all, so "four times" is an upper bound, not the code's constant.
- **Pin:** v2.5 @56b7c8cd41ea17c0656f9485730fea5d55b3db62 `src/d3d11/d3d11_initializer.h` L28–33; `src/d3d11/d3d11_context_imm.cpp` L1034–1060.
- **Quote** (`d3d11_initializer.h` L29, L33):
  ```
      constexpr static size_t MaxMemoryPerSubmission = (env::is32BitHostPlatform() ? 12u : 48u) << 20;
      constexpr static size_t MaxMemoryInFlight = 3u * MaxMemoryPerSubmission;
  ```
- **Gemini's quote:** none.
- **Label:** [doc].
- **Chain:** agrees with **D14.23** (27539fc); **D14.41** needs a precision fix ("over four times that in flight" is really 3 × 48 MiB plus what was allocated since the last flush).

## DX7: GTA V app profile and cachedDynamicResources

- **Gemini:** in `dxvk.conf`, `d3d11.cachedDynamicResources` maps v to vertex buffers and i to index buffers (L343–350).
- **VERDICT: confirmed.**
- **The profile:**
  - It is "GTA V performance issues", regex `\\GTA5\.exe$` → `d3d11.cachedDynamicResources = "vi"`: at v2.4.1, `src/util/config/config.cpp` L377–380; at v3.2, L386–389.
  - A case-insensitive search for gta, rockstar and launcher in config.cpp at both tags finds no other GTA V profile (others: GTA IV, the GTA Definitive Edition trilogy at v3.2 L453, and unrelated launchers).
  - The regex needs `\GTA5.exe` at the end of the path, so GTA5_Enhanced.exe, PlayGTAV.exe and GTAVLauncher.exe do not match.
- **Wording:** one built-in profile for GTA V, for paths ending `\GTA5.exe`, sets cachedDynamicResources to vi (dynamic vertex and index buffers in cached system memory). There is none for Enhanced, PlayGTAV or the Rockstar launcher.
- **Pins:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `dxvk.conf` L338–350 and `src/util/config/config.cpp` L386–389; v2.4.1 @0cf05780abd7250c2cd713b7749cf32180157cf5 `src/util/config/config.cpp` L377–380.
- **Quote** (v3.2 config.cpp L386–388):
  ```
      /* GTA V performance issues                   */
      { R"(\\GTA5\.exe$)", {{
        { "d3d11.cachedDynamicResources",       "vi" },
  ```
- **Gemini's quote:** at L343–350, **yes**.
- **Label:** [doc].
- **Chain:** agrees with **D14.30**, and adds line pins at both tags.

## DX8: sparse resources and the feature level

- **Gemini:** the sparse gating was not found; `d3d11_device.cpp` L54 delegates to `GetMaxFeatureLevel`, and L526–527 pass the SPARSE_RESIDENCY and SPARSE_ALIASED flags.
- **VERDICT: corrected** (found).
- **The sparse switch-off.** In `DxvkDeviceCapabilities` (v3.2 `src/dxvk/dxvk_device_info.cpp` L570–588), DXVK turns off all nine sparse features if any of these holds:
  - no queue family has VK_QUEUE_SPARSE_BINDING_BIT;
  - any of sparseBinding, sparseResidencyBuffer, sparseResidencyImage2D or sparseResidencyAliased is missing.
- **Tiled resources.** `D3D11DeviceFeatures::DetermineTiledResourcesTier` (`src/d3d11/d3d11_features.cpp` L319–347) returns NOT_SUPPORTED if any of those four, or residencyStandard2DBlockShape, is missing.
- **The feature level.** `GetMaxFeatureLevel` (L186–215) returns 11_1 when the tiled resources tier is below 2 or typed UAV loads of more formats are missing. At v2.4.1 the same 11_1 rule is at `d3d11_features.cpp` L389–391.
- **Gemini's lines:** L54 holds (v3.2 and master). L526–527 are **wrong**: the SPARSE_ALIASED uses at v3.2 are at L1719–1721 and L2395–2397.
- **Wording:** without sparse aliasing, as on the phone's own driver per D15.8, DXVK has no D3D11 tiled resources, so its highest Direct3D 11 feature level is 11_1.
- **Pin:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `src/dxvk/dxvk_device_info.cpp` L570–588; `src/d3d11/d3d11_features.cpp` L186–215, L319–331.
- **Quote** (`dxvk_device_info.cpp` L574–579):
  ```
      if (sparseQueue == VK_QUEUE_FAMILY_IGNORED
       || !m_featuresSupported.core.features.sparseBinding
       || !m_featuresSupported.core.features.sparseResidencyBuffer
       || !m_featuresSupported.core.features.sparseResidencyImage2D
       || !m_featuresSupported.core.features.sparseResidencyAliased) {
        m_featuresSupported.core.features.sparseBinding = VK_FALSE;
  ```
- **Label:** [doc].
- **Chain:** agrees with **D14.10** and **L14.18**, and pins them at v3.2.

## DX9: ARM64EC and ARM64X

- **Gemini:** v3.2 ships `build-arm64x.txt` with arm64ec-w64-mingw32-gcc and g++ and `-march=armv8.2-a -mtune=cortex-x3 -marm64x` (L11–15).
- **VERDICT: confirmed.**
- **The file:** 21 lines, absent at v3.1.1. It was added by 7dd5edc14eebded44d0c80f464266a5cd883f16f ("[meta] Add arm64x cross file.", 2026-09-17 14:45:42 +0300), the only commit touching it between v3.1.1 and v3.2.
- **ARM64EC:** support came with 0776d764a411217bc42a4a442717ee64508638a4 ("build: Support building for ARM64EC", 2024-03-09), first in v2.3.1 (037d0fa1ad093065b18dad968d5898cbcd143e0e, 2024-03-20).
- **CI:** at v3.2, `.github/workflows/artifacts.yml` L34 runs `package-release.sh … --build-arm64x`, and `package-release.sh` L109–110 builds `arm64x` only with `--build-arm64x` or `--arm64x-only`.
- **Pins:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `build-arm64x.txt` L1–21; `.github/workflows/artifacts.yml` L33–34; `package-release.sh` L30–31, L53–57, L109–110.
- **Quote** (`build-arm64x.txt` L11–13):
  ```
  [built-in options]
  c_args = ['-march=armv8.2-a','-mtune=cortex-x3','-marm64x']
  cpp_args = ['-march=armv8.2-a','-mtune=cortex-x3','-marm64x']
  ```
- **Gemini's quote:** at L11–15, **yes**.
- **Label:** [doc].
- **Chain:** agrees with **D14.29** (as replaced), **D2.34** and **D14.42**. It adds the cross file's commit and the ARM64EC commit.

## DX10: 256 bytes of push constants

- **Gemini:** the JSON requires `maxPushConstantsSize` 256.
- **VERDICT: confirmed.**
- **Where it is:** JSON L121 at v3.2. The enforcing check is C++: `MaxTotalPushDataSize = 256` (`src/dxvk/dxvk_limits.h` L22), compared at `dxvk_device_info.cpp` L800–801.
- **The descriptor-heap waiver** came between v2.7.1 and v3.2. At v2.7.1 the check is unconditional (L650–651).
- **Wording:** DXVK refuses a device with under 256 bytes of push constants. From 3.x the check is skipped when descriptor heaps are in use, and no A830 driver lists them (D14.9).
- **Pin:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `VP_DXVK_requirements.json` L119–121; `src/dxvk/dxvk_limits.h` L22; `src/dxvk/dxvk_device_info.cpp` L800–801.
- **Quote** (JSON L121):
  ```
                              "maxPushConstantsSize" : 256
  ```
- **Gemini's quote:** at L121, **yes** (its spacing differs: the file has `"maxPushConstantsSize" : 256`).
- **Label:** [doc].
- **Chain:** agrees with **D14.1** and **D14.3**.

## DX11: "a Vulkan 1.4 driver is needed in practice"

- **Gemini:** the v3.0+ notes say many Vulkan 1.4 features and extensions are now required, so in practice a Vulkan 1.4 driver is needed. It marks this as contradicting the 1.3-plus-53-rows framing.
- **VERDICT: corrected.**
- **The quote:** not readable at the origin (github.com 403). The project read the same sentence from the 3.0 page on 3 Dec (`research/adreno-830/notes/verification/translation-layers.verify.md` row translation-layers-19) [report].
- **The code:** the release note is advice; the gate is 1.3.0 (DX1). The code's own comment on load_store_op_none says "Core feature in Vulkan 1.4, so probably supported by everything we need" (v3.2 `dxvk_device_info.cpp` L1068–1069). That is, DXVK requires 1.4-era extensions, not a 1.4 driver.
- **Gemini's own "AGAINST"** (a 1.3 driver with the extensions passes) is the correct reading. The claim does **not** contradict D14.1.
- **Wording:**
  - DXVK 3.x requires several extensions that became core in Vulkan 1.4 (maintenance5, maintenance6, load_store_op_none).
  - A Vulkan 1.3.x driver that lists them and the other 50 rows passes. The 1.4 driver is advice, not a check.
- **Pin:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `src/dxvk/dxvk_device_info.cpp` L779–784, L1068–1074.
- **Quote:** as in DX1 (L1068–1070).
- **Label:** [doc] for the code; [report] for the release-note sentence.
- **Chain:** agrees with **D14.1** ("the wiki's 'Vulkan 1.4 driver' is advice, not a check") and **D14.3**.

## DX12: QueryVideoMemoryInfo on unified memory

- **Gemini:** on unified memory the non-local query sets VK_MEMORY_HEAP_DEVICE_LOCAL_BIT and reports VRAM budgets (master L299–303).
- **VERDICT: confirmed.** The lines are the same at v3.2.
- **New and important:**
  - The workaround is **new in 3.2**: 02e2028c3fe954c8913b1f39bce2f581739f0c41, "[dxgi] Advertize fake nonlocal heap on integrated graphics", 2026-10-21. It is absent at v2.4.1 through v3.1.1.
  - At v2.4.1 (`dxgi_adapter.cpp` L422–426) only the LOCAL group sets the device-local flag. So on a phone whose heaps are all device-local, a NON_LOCAL query matches no heap and reports a 0 budget [inferred from the loop].
  - `isUnifiedMemoryArchitecture()` is true when every memory heap has DEVICE_LOCAL (v3.2 `src/dxvk/dxvk_adapter.cpp` L375–383).
  - The loop also reports AvailableForReservation as heapSize / 2 (L315).
- **Wording:**
  - From DXVK 3.2, when every Vulkan heap is device-local, DXGI's NON_LOCAL budget query returns the device-local budget and usage.
  - In 2.4.1 to 3.1.1 it returns only non-device-local heaps, none on such a device.
- **Pins:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `src/dxgi/dxgi_adapter.cpp` L294–316 and `src/dxvk/dxvk_adapter.cpp` L375–383; v2.4.1 @0cf05780abd7250c2cd713b7749cf32180157cf5 `src/dxgi/dxgi_adapter.cpp` L422–426.
- **Quote** (v3.2 L299–303):
  ```
      // Apparently, Unreal Engine decided that not having a non-local heap equates
      // running on a 15-year old Intel IGP and disables a bunch of effects as a
      // result. Simply report the VRAM budgets as a workaround.
      if (MemorySegmentGroup == DXGI_MEMORY_SEGMENT_GROUP_LOCAL || m_adapter->isUnifiedMemoryArchitecture())
        heapFlags |= VK_MEMORY_HEAP_DEVICE_LOCAL_BIT;
  ```
- **Gemini's quote:** at L299–303, **yes**.
- **Label:** [doc]; the 0-budget reading [inferred].
- **Chain:** **adds to D14.15**, whose 4,805 MB budget beside D8.23 is a LOCAL reading, and to **D8.23**. Whether the phone's heaps are all device-local was not checked (open).

## DX13: the CI artifact of the 3.2 commit

- **Gemini:** run 45854681840 for 1011dd9 kept one artifact, `dxvk-master-1011dd9…` (49.1 MB).
- **VERDICT: unchecked.** github.com (403 through the proxy) and api.github.com (`gh api` refused for this repository) were both blocked.
- **What the code supports:**
  - The workflow at v3.2 (`.github/workflows/artifacts.yml`) runs on push, pull_request and workflow_dispatch (L3), with jobs artifacts-mingw-w64 and artifacts-steamrt-sniper (L6 and others).
  - Its merge-artifacts job (L78–93) merges every `dxvk*` artifact into one named `dxvk-${GITHUB_REF##*/}-${GITHUB_SHA}` with `delete-merged: true`. So a push to master leaves exactly one artifact, `dxvk-master-<sha>`, by design.
- **Timing:**
  - The commit is "[meta] Release 3.2", 2026-11-26 12:00:13 +0100, which is **11:00:13 UTC**; the tag was made at 11:02:04 UTC.
  - Gemini's "16:00 UTC" is not the commit or tag time. It may be the run's time; unchecked.
- **Pin:** v3.2 @1011dd97474a1c8c2608f3466429e4df45b36b7c `.github/workflows/artifacts.yml` L1–3, L33–41, L78–93.
- **Quote** (L88–93):
  ```
        - name: Merge Artifacts
          uses: actions/upload-artifact/merge@v7
          with:
            name: dxvk-${{ env.VERSION_NAME }}
            pattern: dxvk*
            delete-merged: true
  ```
- **Gemini's quote:** not checkable.
- **Label:** [doc] for the workflow; the run facts [report].
- **Chain:** agrees with **D14.42** (#9562, 49.1 MB, read 3 Dec by the project), which this check could not re-read.

---

## Staged lines

Moved to [../README.md](../README.md), the only copy, so each ID is defined once.

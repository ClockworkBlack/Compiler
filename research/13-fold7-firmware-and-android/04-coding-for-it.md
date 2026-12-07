# 04 Coding for it

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

How to write, build, install and profile code for the Fold 7 without root: the Chromebook setup, the CPU and GPU, the Android rules that apply to game runners, and Samsung's tools. Checked text; each claim's check is in [07-verification-ledger.md](07-verification-ledger.md).

**The short version:** build with NDK r29 or newer if you use `-mcpu=oryon-1`; design Vulkan for Vulkan 1.3.284 and the Adreno's tile memory; handle fold and unfold by recreating the surface and swapchain; Play now wants target API 36; and `adb install -d` only downgrades debuggable apps. *Corrected 3 Dec 2026 (chain D10.53):* for `-mcpu=oryon-1` build with NDK r30 (`30.0.16248370`, the 2026 LTS): r29 has the CPU but has been unsupported since 8 Sep 2026.

## 4.1 The Chromebook

- **Android Studio** is officially supported on ChromeOS through its Linux container; Google recommends an Intel Core i5-class Chromebook or better, and support on ARM Chromebooks is not clear [doc: developer.android.com]. The ChromeOS download is a `.deb` package.
- **SDK pieces:** Platform-Tools (adb), CMake, and an NDK. Use **NDK r29 or newer** for `-mcpu=oryon-1` (chapter 03); r30 is current. Read the exact version string from the SDK Manager and pin that; the first draft's `30.0.16248370` is unconfirmed. *Corrected 3 Dec 2026 (the NDK wiki's `Home.md` and `Unsupported-Downloads.md`; chain D10.53):* the first draft was right. Pin `ndkVersion "30.0.16248370"` (r30, the 2026 LTS); r29, r28c and r27d are on the NDK's unsupported list.
- **Gradle:** Android Gradle plugin 9.1.1 needs JDK 17 and Gradle 9.3.1 and defaults to NDK 28.2.13676358, so set `ndkVersion` explicitly when you need r29+ (*corrected 3 Dec 2026*, chain D10.53: set it to `30.0.16248370`, r30; the default 28.2.13676358 is r28c, itself on the unsupported list); AGP 9.4 needs Gradle 9.6.0 and supports API 37 [doc: AGP release notes].
- **Wireless debugging, step by step:**
  1. Settings › About phone › Software information › tap **Build number** seven times (this shows Developer options).
  2. Settings › Developer options › **Wireless debugging** › on.
  3. Tap **Pair device with pairing code**. On the Chromebook: `adb pair IP:PORT` with the address and code shown.
  4. Then `adb connect IP:PORT`, using the address on the Wireless debugging screen itself (it differs from the pairing port).
  5. Measure unplugged, as the project's rules say.
- **Heavy builds** stay in GitHub Actions, as the project already does.

## 4.2 The CPU (Oryon)

- **What the core supports.** LLVM's `oryon-1` model is Armv8.6-A plus NEON, the crypto set (AES, SHA2, SHA3, SM4), CRC, LSE atomics, RCPC, RDM, DotProd, I8MM, BF16, JS conversion, pointer authentication, SSBS, SPE, RAS and CCIDX. **No SVE, SME or MTE** [doc: LLVM, commit 6b9753a0].
- **Seen on a Fold 7:** Geekbench lists neon, aes, sha1, sha2, fp16, dotprod and i8mm for an SM-F966U1 (its own short list) [F7-other: Geekbench, Jul 2025].
- **The 8 Elite's flags**, from hrw's `arm-socs-table` entry for SM8750, which is built from submitted `/proc/cpuinfo` (report 03, B5) [8E]: fp asimd aes pmull sha1 sha2 sha3 sha512 sm3 sm4 crc32 atomics fphp asimdhp asimdrdm jscvt fcma lrcpc dcpop ilrcpc asimddp asimdfhm dit uscat flagm ssbs sb paca pacg dcpodp flagm2 frint i8mm bf16 rng bti ecv afp rpres. **Absent:** sve, sve2, sme, lrcpc3, wfxt, dgh, mte. So LRCPC, LRCPC2 (`ilrcpc`) and LSE2 (`uscat`) are there, LRCPC3 is not. First-generation Oryon (Snapdragon X Elite) reports the same set [other]. The Fold 7's own line (open question 4) confirms it. *Corrected 3 Dec 2026 ([06](06-open-questions-answered.md), answer 4; [STATE.md](../STATE.md), "The phone"; chain L10.11):* not read yet: open question 4 is answered for the chip only, and `adb shell grep -m1 Features /proc/cpuinfo` on the phone settles it.
- **Read it:** `adb shell cat /proc/cpuinfo | grep -m1 Features`; in code, `getauxval(AT_HWCAP)` and `getauxval(AT_HWCAP2)`.
- **Compiler flags:**
  - `-mcpu=oryon-1` with NDK r29 or newer (*corrected 3 Dec 2026*, chain D10.53: with NDK r30, `30.0.16248370`, since r29 has been unsupported since 8 Sep 2026);
  - code that must also run on other phones: keep the NDK's default target and pick fast paths at run time with `getauxval`;
  - building on the phone itself (Termux): `-mcpu=native` should pick `oryon-1`, since LLVM maps Qualcomm part 0x001 to it and the Fold 7 reports part 0x001 [inferred].
- **The F7 Wine SHA-256 patch** fits: SHA2 is in the base crypto set and in Geekbench's list [F7-other: Geekbench].
- **x86 memory order in FEX:**
  - FEX's finding that aligned LRCPC loads cost the same as plain loads was measured on **Oryon 3** (Snapdragon X2 Elite) [other], not on this chip; the first draft applied it here.
  - FEX 2404's advice with LRCPC and LRCPC2: keep TSO emulation on, but turn vector TSO and memcpy TSO off for speed [doc: FEX release notes].
  - On Oryon, touching one cache line both with and without LRCPC instructions stalls [report: FEX issue #4484, Apr 2025].
  - The project's decision stands: leave TSO on (STATE.md).

## 4.3 The GPU (Adreno 830)

- **Vulkan version: 1.3.284.** The owner's driver says so [F7: the 1 December log], and every stock Adreno 830 driver in FauxVkDB through June 2026 says the same, including the Fold 7's One UI 9 driver (ten builds, 163–171 extensions) [8E: FauxVkDB, other Adreno 830 phones]; [F7-other: FauxVkDB, another owner's SM-F966U]. Vulkan 1.4 on this phone means a non-stock driver: Turnip builds report 1.4.335 to 1.4.368, and Qualcomm's own driver packages report 1.3.351 (891.x) or 1.4.295 (an 849 package) [8E: FauxVkDB]. The first draft's "later firmware drivers reach 1.4" was wrong.
- **What the owner's driver offers** (from Banana Native's log, 1 December) [F7]: push descriptors (32), dynamic vertex input, null descriptors, 8-bit indices, geometry and tessellation shaders, subgroups of 64, buffer device address, update-after-bind, display timing; no placed memory maps.
- **Extensions not on stock drivers:** `VK_QCOM_tile_memory_heap` and `VK_QCOM_tile_shading` appear only in Qualcomm's own 891.14 package [8E: FauxVkDB comparison, W12]; [F7-other: its stock side, another owner's SM-F966U]; `VK_QCOM_queue_perf_hint` is on no Adreno 830 driver (W12). The first draft suggested the tile extensions; they are not available with the system driver.
- **Qualcomm's best practices** (checked against Qualcomm's own source text) [doc]:
  - prefer Vulkan;
  - keep each render pass in GMEM: clear or don't-care loads, don't store depth you don't need, and back transient attachments with lazily allocated memory;
  - keep UBWC compression on: optimal tiling, and avoid the usage flags that turn it off;
  - LRZ (early depth rejection) switches off when a fragment shader writes depth or writes to a storage resource, uses `discard`, or with alpha-to-coverage;
  - the depth formats it lists are D16, D24_S8 and D32;
  - prefer uniform buffers to push constants;
  - pre-rotate for the display;
  - in shipping builds, pass `VK_PIPELINE_CREATE_LINK_TIME_OPTIMIZATION_BIT_EXT`.
- **Stutter:** ship and warm a pipeline cache, and use `VK_EXT_graphics_pipeline_library` where present. DXVK's state cache does this for GameNative. A driver change empties caches (chapter 03).
- **Turnip, per app:** libadrenotools loads a Turnip `.so` from app storage into the app's own linker namespace, no root needed. In December 2026 the community calls its A8xx builds experimental and suggests `TU_DEBUG=sysmem` only if an A830 looks glitchy [report: Banners-Turnip release v27.0.0-20261202, Mesa main 3d0986d, Vulkan 1.4.368]. Its A8xx patch set adds a GMEM-disable property, forces `nocb`, carries a UBWC gralloc workaround and keeps compute shared memory at 32 KiB, because conformance tests fail above that on the A830 [report: same release notes]. *Corrected 3 Dec 2026 (chain D12.26; [Turnip 03](../turnip-adreno830/03-community-builds.md), sections 1 and 4):* the other way round. Banners' notes say the A8xx zip raises compute shared memory from 32 to 64 KiB, though "Vulkan conformance tests above 32 KiB fail on an Adreno 830"; it is the Banners-AIO zip that keeps 32 KiB [doc]. So for a Turnip on this phone take the Banners-AIO, not the A8xx zip. Mesa merge request 46551 (merged 20 Nov 2026) fixes A8xx VPC cache register typos; it is not a GMEM fix [doc]. Use Qualcomm's system driver where it works.

## 4.4 Android and NDK rules for game runners

- **16 KB pages.** Play requires 16 KB support from apps that target API 35 or newer, and from 1 February 2027 Play will not accept updates without it [doc: Android Developers]. NDK r28 and newer align for 16 KB by default; AGP 8.5.1 and newer pack native libraries aligned; check an APK with `zipalign -c -P 16 -v 4 app.apk`. The Fold 7's kernel uses 4 KB pages (`adb shell getconf PAGE_SIZE` → 4096), so sideloaded APKs are unaffected today.
- **Target SDK.**
  - Play has required **API 36** for new apps and updates since 31 Aug 2026 (extensions to 1 Nov 2026) [doc: Play Console Help]; the first draft said 35.
  - On the phone, Android warns about apps that target below `ro.build.version.min_supported_target_sdk`, which is 28 on the Fold 7 [F7-other: property dump], and refuses to install apps that target below 24 [doc].
  - GameNative's GitHub build targets 28: no warning, and it keeps the older SELinux domain that may run files from app data (chapter 02, 2.8).
  - API 37 brings Android 17's rules.
- **Frame pacing:** Choreographer or AChoreographer, Swappy (AGDK), and `ANativeWindow_setFrameRate` or `Surface.setFrameRate` to ask for 60 or 120 Hz on the LTPO panels.
- **Audio:** AAudio or Oboe low-latency streams. **Input:** `InputDevice`, GameActivity, Paddleboat for controllers.
- **Power and heat:** GameManager game mode, ADPF hint sessions and thermal headroom. On the owner's phone Banana Native's log shows hint sessions and power-efficiency hints available and GPU-time reporting working, but no graphics-pipeline or automatic CPU and GPU sessions [F7: the 1 December log]. Measurements are in research/fps/.
- **Storage:** scoped storage and the Storage Access Framework; `MANAGE_EXTERNAL_STORAGE` for emulators that need whole folders (fine for sideloading; Play needs a declaration).
- **Fold and unfold:**
  - declare `android:configChanges="screenSize|smallestScreenSize|screenLayout|orientation|density"` to keep the activity instead of a restart;
  - when the surface is destroyed and created again (`surfaceDestroyed` / `surfaceCreated`), recreate the `VkSurfaceKHR` and the swapchain;
  - on `VK_ERROR_OUT_OF_DATE_KHR` or `VK_SUBOPTIMAL_KHR`, recreate the swapchain;
  - keep the `VkDevice` alive throughout;
  - on Android 16, if a game restarts on unfold anyway, Samsung's Screen zoom workaround in chapter 02 (2.6) applies.

## 4.5 Samsung's developer resources

- **Galaxy Performance SDK** (the "Samsung Performance SDK" of the repository's patch 0002): version 1.0.0 from May 2020, package `com.samsung.sdk.sperf`. `PerformanceManager` starts and stops requests built with `CustomParams` (levels 1 to 4), and `SPerfListener` reports thermal status; the native library is `libperfsdk.performance.samsung.so` [doc: Samsung Developers]. GameNative's `SamsungPerformanceDriver` calls it, and the kit's `doctor` checks that the library is present. The FPS research found no measured frame-rate gain and that the declaration matters at most for the Play build (README.md corrections log).
- **Remote Test Lab:** free with a Samsung account. Its front page on 2 Dec 2026 featured the Galaxy Z Fold8, Z Flip8 and S26 Ultra, not the Fold7, and the full device list needs signing in [doc]. Whether a Fold7 on One UI 9 can be booked there is open question 14.
- **Foldables:** Samsung's foldable and Flex Mode guides on developer.samsung.com, and Jetpack WindowManager.
- **Knox SDK:** not relevant. **Galaxy Store:** optional distribution.

## 4.6 Build, sign, install

- **Signatures:** APK Signature Scheme v2 or v3 (v3 allows key rotation); v4 for incremental `adb install --incremental`.
- **Side by side:** a separate application ID (`applicationIdSuffix`), as the project's builds do (`app.gamenative.f7`, `dev.nxnative.android.f7`).
- **Installing:** `adb install -r app.apk` replaces an installed app. **`-d` (allow a lower version) works only for debuggable apps or on debuggable builds** [doc]; to go back to an older release build on a retail phone, uninstall first, after backing up saves. The first draft offered `-r -d` without this limit.
- **Keys:** keep the keystore as a base64 GitHub Actions secret, decode it at build time, read passwords from environment variables, and never commit it.

## 4.7 Debugging and profiling without root

| Tool | On a retail Fold 7 | Shows |
|---|---|---|
| `logcat`; tombstones in `adb bugreport` | Yes | Crashes and ANRs. Bugreports hold personal data: never commit them |
| `dumpsys SurfaceFlinger`, `gfxinfo`, `thermalservice`, `performance_hint`, `device_state` | Yes | Refresh rates, frame stats, thermal status, ADPF sessions, fold state |
| `dumpsys gpu --gpudriverinfo` / `--gpustats` / `--gpumem` / `--gpuwork`; `cmd gpu vkjson`; `cmd gpu vkprofiles` | Yes [doc: AOSP] | The driver, which driver each app loaded, GPU memory and work; the full Vulkan description as JSON |
| Perfetto (`adb shell perfetto …`) | Yes, within user-build limits | Scheduling, frequencies, atrace. GPU counters need Qualcomm's producer: a same-chip vendor image ships `libgpudataproducer.so` [8E]. `adb shell perfetto --query` lists the data sources; look for `gpu.counters` and `gpu.renderstages` (open question 17) |
| simpleperf | For profileable or debuggable apps [doc] | CPU hot spots in native code |
| Android GPU Inspector | Supports Adreno counters in general; the Fold 7 is unverified [lead] | GPU counters, frame profiling |
| Snapdragon Profiler | Its Vulkan layer ships in a same-chip vendor image [8E]. Power profiling needs root and SELinux off, per Qualcomm's documentation for the newer 8 Elite Gen 5 [doc], so not here | Adreno counters |
| RenderDoc | For debuggable Vulkan apps [doc] | Frame capture |

## 4.8 Trying Qualcomm's pre-release driver package (a lead; nothing tried yet)

The firmware carries a pre-release driver slot (chapter 02, 2.4). If its package holds a real driver, our own F7 builds can try it without root. Check first; stop at step 1 if it is a placeholder.

1. **Look inside the package** (on the Chromebook; the APK must never go into the repository):

   ```
   adb shell pm list packages -f | grep -i -e gamedriver -e gpudrivers
   adb shell dumpsys package com.qualcomm.qti.gpudrivers.sun.api35 | grep -i -e versionName -e codePath
   adb pull <codePath>/base.apk /tmp/gpudrivers.apk
   unzip -l /tmp/gpudrivers.apk | grep '\.so$'
   ```

   No `.so` files means a placeholder: stop.
2. **Let the app use it.** Android gives the pre-release driver only to debuggable apps or to apps whose manifest has

   ```xml
   <meta-data android:name="com.android.graphics.developerdriver.enable" android:value="true" />
   ```

   inside `<application>` [doc: AOSP `GraphicsEnvironment`]. Then opt the app in, from adb or from Developer options › Graphics driver preferences:

   ```
   adb shell settings put global updatable_driver_prerelease_opt_in_apps app.gamenative.f7
   ```

3. **Check and undo.** `adb shell dumpsys gpu --gpustats` shows the driver package each app loaded. Undo with `adb shell settings delete global updatable_driver_prerelease_opt_in_apps`.

Run it as a separate, cool-start A/B against the system driver, never mixed into another test.

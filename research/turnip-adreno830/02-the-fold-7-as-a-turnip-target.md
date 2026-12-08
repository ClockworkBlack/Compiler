# 02 The Fold 7 as a Turnip target

What Turnip finds when an app loads it on the owner's Fold 7: Samsung's kernel GPU driver (KGSL), Samsung's buffer allocator, and the app that loads it. Kernel facts come from a public copy of Samsung's **Galaxy S25+ (SM8750) kernel source**, the same chip and the same KGSL generation as the Fold 7. The Fold 7's own kernel source was not read, so applying these facts to the Fold 7 is **[inferred]**.

## In short

- Samsung's kernel lists the A830 with the features Turnip uses: 12 MiB GMEM, sparse "virtual buffers", preemption, and a ray-tracing fuse. It also lists the AQE queue engine that a future native mesh-shader path would need **[doc]**.
- **Without root, Turnip only runs inside apps that load it (adrenotools).** The Fold 7 has no bootloader unlock, so system-wide replacement is out **[doc]**.
- Four Samsung and Android problems exist, each with its status below:
  - the SnapAlloc buffer allocator (picture corruption);
  - a KGSL alpha bug on every A8xx phone;
  - a "One UI" switch that only applies to the Adreno 740;
  - two default GameNative switches that behave differently from what their names suggest.
- Your own DirectX 12 probe shows what GameNative's default Turnip (V30) gives this phone today **[F7]**. *Corrected 3 Dec 2026 (chain D8.27, D12.56):* the run is [F7]; that it ran on V30 is the set-up as recorded. The probe's file names no driver: its `TU_DEBUG=noconform,nolrz`, which GameNative sets for a driver whose name has "gen8", is the only mark of one (the file holds no "gen8" string). Its numbers, the 11,327 MB heap among them, point to Turnip **[inferred]**.

## 1. What Turnip finds in Samsung's kernel

From `adreno-gpulist.h`, `adreno.c` and `adreno_gen8.c` of Samsung's SM8750 KGSL:

- **The A830 is KGSL target `gen8_0_0` (and `gen8_0_1`)**, `qcom,adreno-gpu-gen8-0-0`. Turnip matches it by chip ID `0x44050001` ([01](01-upstream-mesa.md)).
- **Features listed:**
  - `ADRENO_LPAC`, a low-priority compute queue;
  - `ADRENO_AQE`, the asynchronous queue engine;
  - hardware fences and preemption;
  - IFPC, ACD and CLX power features;
  - GMU thermal mitigation.
- **GMEM** 12 MiB, `highest_bank_bit` 16, AQE firmware `gen80000_aqe.fw`.
- **Sparse memory:** "Support VBOs on hardware where HLOS has access to PRR registers": every Adreno but the A650. Turnip turns on sparse binding and residency when it sees this. That is why the DirectX 12 probe could create tiled resources on the Fold 7 **[F7]**; it maps no tile, so binding is untested. *Corrected 5 Dec 2026 (chain-inbox GRD7, GRL5): it said tiled resources work.*
- **Ray tracing:** `raytracing_enabled = feature_fuse & BIT(GEN8_RAYTRACING_SW_FUSE)`. Turnip asks the kernel for it and adds " (raytracing disabled)" to the GPU name when the fuse is off **[doc]**. Samsung's own driver on the June 2026 Fold 7 / S25 build offers ray queries **[8E: FauxVkDB, S25-family phones]**; **[F7-other: FauxVkDB, another owner's SM-F966U]**, and Turnip ran ray queries on a Galaxy Z TriFold **[report]**. So the fuse is most likely on in the Fold 7's chip too **[inferred]**.
- **UBWC** (Qualcomm's framebuffer compression) version comes from the device tree. Mesa `main` handles versions 1 to 6. Old builds, such as the Mesa 24.1 KGSL builds named in [report 03](../03-running-recompiled-ports-and-open-questions.md), stopped on these phones with "unknown UBWC version 0x5".

## 2. How Turnip gets onto the phone without root

- **Per app, through adrenotools.** GameNative, Banana Native, Dolphin, Eden, Winlator and others load a Turnip `libvulkan_freedreno.so` from a zip with a `meta.json`, inside their own process. Nothing on the phone changes **[doc]**.
- **System-wide needs root.** A Magisk module that replaces `/vendor/lib64/hw/vulkan.adreno.so` with Turnip exists for the Galaxy S25 Ultra (Banners-Turnip A8xx, August 2026). Its author warns that a different global Turnip build "caused major graphical corruption" on the same phone **[report]**. It needs Magisk or KernelSU.
- **The Fold 7 cannot be rooted this way.** US Samsung models have not offered bootloader unlocking for years. With One UI 8 the "OEM Unlocking" toggle disappeared outside the US too: Android Authority confirmed it missing on its non-US Fold 7, and 9to5Google and SamMobile reported the same in July 2025 **[doc]**.

## 3. Samsung and Android problems, one by one

### 3.1 SnapAlloc: the buffer allocator Mesa cannot read yet

- **Cause:** "Snapdragon 8 Elite generation devices (a830/a840) replaced the QTI display gralloc with **SnapAlloc**." Its buffer handles carry no marker that Mesa's fallback reader recognises. Turnip then "picks its own layout for the imported image… and window system output is corrupted" (Mesa !44464, Artem Peshkov) **[doc]**.
- **Why apps hit it:** a driver loaded through adrenotools can only use Mesa's fallback buffer reader, because of Android's library-namespace limits (Valentine Burley, Collabora, on the same MR) **[doc]**.
- **Upstream status:** !44464 is open. It was tested on SM8750 (A830) and SM8850 (A840), and reviewers call it low-risk **[doc]**.
- **Community fixes**, already in some builds ([03](03-community-builds.md)):
  - "HACK: u_gralloc: always use ubwc detection path" (whitebelyash's A8xx stack);
  - an **IMapper 5 (AIMapper) backend** that asks Qualcomm's mapper directly, plus a flag that requests compressed swapchain buffers (Leb-Sun, carried by DroidDeck, WinNative, StevenMXZ and Swap2-Turnip).
- **Android 16 detail:** per WinNative's notes, Android 16's Vulkan loader sizes swapchain buffers from a structure that upstream Mesa fills with no vendor bits. Turnip therefore gets uncompressed (linear) buffers, and Qualcomm display features that expect compressed ones can show green or black frames. That was seen on a RedMagic 11 Pro (Adreno 840) **[other]**.

**On the Fold 7:** if a Turnip build shows torn, blocky or wrongly coloured frames that are not in the game itself, suspect this first. Use a build that names a gralloc or UBWC detection fix **[inferred]**.

### 3.2 The KGSL alpha bug on every A8xx phone

- **The bug:** KGSL does not set two texture-unit bits on A8xx. Without them, the 2-bit alpha of `A2B10G10R10_UNORM` images reads back 1/3 and 2/3 slightly low **[doc]**.
- **Effect:** games that decode a material ID from that alpha render wrongly. Turnip's developers name War Thunder terrain and RE3 specular **[doc]**.
- **Who it affects:** Danylo Piliaiev (Igalia): "All A8XX phones have this issue and likely will in the foreseeable future" **[doc]**.
- **Upstream:** a 500-line shader-pattern workaround (!45973) is an RFC. Emma Anholt is "not inclined to merge" it **[doc]**.
- **The real fix** is in the kernel. Rob Clark (Qualcomm): "fix for kgsl is on internal gerrit now.. not sure what that says about the odds of the fix landing back on a830 devices" **[doc]**.

**On the Fold 7:** no Turnip build fixes this today. A future Samsung firmware might, through a KGSL update **[inferred]**. Whether Samsung's own Qualcomm driver shows the same fault on the same kernel was not stated anywhere read **[lead]**.

### 3.3 The "One UI" UBWC flag hint is an Adreno 740 switch

- **What the switch is:** `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1`, which builders ship for One UI phones.
- **What it acts on:** a bit in register `TPL1_DBG_ECO_CNTL1` that the driver writes from its "magic register" list **[doc]**.
- **Why it is for the 740:** the hint exists because on the A740 that bit "must be the same between all drivers in the system". Newer Samsung firmware for the A740 sets it **[doc]**.
- **Why it does nothing on the A830:** Mesa's A830 list has no `TPL1_DBG_ECO_CNTL1` entry, because on A8xx "the chicken bit and most other non-ctx reg programming moves into the kernel" **[doc]**.
- **What the builders say:** Banners-Turnip's "8 Gen 2 One UI" driver and WinNative's `apply_a7xx_gen2_ubwc_hint.py` turn it on for the Adreno 740 only **[doc]**.
- **GameNative:** since v1.4.1 it keeps a "Samsung-only UBWC flag hint" out of shared best configs on non-Samsung phones (#2379) **[doc]**.

**On the Fold 7:** if a GameNative best config adds this switch, it is harmless and has no effect with any build that uses Mesa's A830 profile **[inferred]**.

### 3.4 Two GameNative switches that do less, or more, than they say

- **`TU_DEBUG=noconform`** is in GameNative's default container variables. Turnip removed the flag in Mesa 26.3. Before that, it only let GPUs without hardware multiview, such as the low-end A702, offer multiview anyway **[doc]**. On an A830, which has hardware multiview, it never did anything **[doc]**.
- **`TU_DEBUG=nolrz` is added automatically, but only for some drivers.** GameNative adds it when the chosen driver's name contains "gen8" (`XServerScreen.kt`) **[doc]**.
  - With **Turnip Gen8 V30** (the default) and **Gen8 V39**, LRZ is off. LRZ is the early depth test that skips hidden pixels.
  - With **"Turnip v27.0.0-R3"**, a **Banners** zip or a **DroidDeck** zip, LRZ is on unless you add `nolrz` yourself.
  - So swapping drivers also swaps this setting. Account for it in any A/B ([06](06-test-plan.md)) **[inferred]**.

## 4. Mesh shaders, ray tracing and the AQE

- **Mesh shaders:** neither Samsung's driver (512.800.x) nor upstream Turnip offers `VK_EXT_mesh_shader` on the A830. Some community Turnip builds emulate it with compute ([03](03-community-builds.md)) **[doc]**.
- **The native path:** airidosas252's patches add a native A8xx mesh path that runs "only when the kernel enabled the AQE". They were developed on an X2-90 laptop and partly an Adreno 840 phone **[doc]**. Samsung's kernel lists `ADRENO_AQE` for the A830 **[doc]**. Whether KGSL lets an app's driver feed the AQE on a Fold 7 is untested **[lead]**.
- **Upstream:** Connor Abbott's !46687 (24 November) is "the first step towards upstreaming mesh shader and RT pipeline support" **[doc]**.
- **Ray-tracing pipelines:** only in airidosas252's patches (`TU_EXPERIMENTAL=rt_pipeline`), measured on an X2-90 laptop: Cyberpunk 2077 with ray-traced shadows went from 3.5 fps to about 19 fps across the series **[other]**. Qualcomm's extracted 891.14 driver offers them on an A830 **[8E]**. Upstream Turnip does not.
- **Ray queries with Turnip on a Samsung A830:** a Galaxy Z TriFold (`F968U1UES3AZC8`, Android 16, kernel 6.6.77) ran SuperTuxKart with ray queries on Turnip 26.2.7, and the GPU context was invalidated within a minute. The reporter closed the issue on 19 November: "Actually latest main branch fixed my issue" (Mesa #16935) **[report]**.

**On the Fold 7:** none of this changes Ocarina's plan. The earlier research showed mesh work is at most about a tenth of Hyrule Field's GPU time ([fps notes](../fps/notes/ocarina-adreno830-driver-mesh.md)) **[inferred]**. *Corrected 3 Dec 2026 ([the FPS notes' fact-check](../fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md), claim 24):* the "tenth" came from replays made before the grass was drawn. With the grass, the mesh fallback took 8.0 of 35.6 ms (22 %) on Qualcomm 891.14 and about 10.9 of 37.2 ms on Turnip V39 **[8E: POCO F7 Ultra]**. The plan still stands on narrower grounds: no native mesh path exists upstream or in any build tested on an A830, and the emulated one gained nothing ([03](03-community-builds.md), section 4).

## 5. Android 16 now, Android 17 later

- **The risk:** upcoming Android 17 builds crash apps whose libadrenotools runs its linker-namespace bypass at load time ([fps notes](../fps/notes/cross-android17-platform.md)).
- **GameNative's fix:** **v1.4.2-prerelease**, tagged 2 December 2026 at `645da3f` and moved on 3 December to `f674209`, from which the published APK was built (the 2 Dec release run on `645da3f` was cancelled; corrected 5 Dec 2026; chain D12.68, D13.50), contains PR #2520 (merge `7a79381`, "Android 17: no crash at app start or game launch from the linker namespace bypass"). It also carries the patched adrenotools sources (`adrenotools-patches/0001`, `0002`) **[doc]**. It is a prerelease; v1.4.1 (25 Nov) is still the latest stable release.
- **Banana Native** opens libadrenotools only when a custom driver is chosen. Its system-driver path, the one this repository uses for Ocarina, never loads it **[doc]**.
- **The phone** is on Android 16 with Qualcomm driver 512.800.39 **[F7]**. The decision in [STATE](../STATE.md) stands: do not update until a cool-start baseline exists.

## 6. What your own probe says about Turnip on this phone

The DirectX 12 probe of 2 December ran in GameNative with the **Wrapper** driver and **Turnip Gen8 V30** **[F7]** (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`). *Corrected 3 Dec 2026 (chain D8.27, D12.56):* [F7] holds for the run; the driver is the set-up as recorded. The file itself names no driver: its `TU_DEBUG=noconform,nolrz`, which GameNative sets for a driver whose name has "gen8", is the only mark of one, and its 11,327 MB heap points to Turnip **[inferred]**:

| Probe line | Reading | What it tells about the driver |
|---|---|---|
| `adapter 0: Adreno (TM) 830 ()` | No "Turnip" prefix | V30 predates the 30 November naming change |
| `TU_DEBUG=noconform,nolrz` | Both set | `noconform` from the container default; `nolrz` added because the name has "gen8" (section 3.4) |
| `WRAPPER_VK_VERSION=1.3.284` | Wrapper setting | By its name, the Vulkan version GameNative's wrapper reports: 1.3.284, the stock driver's version, below what Turnip supports **[inferred]** |
| Highest feature level 12_0; shader model 6.6 without overrides | Real, not claimed | Turnip's feature set is enough for GTA V Enhanced's 12_0 |
| Tiled resources tier 2; tiled buffer and texture "ok" | Sparse works (*corrected 5 Dec 2026, chain-inbox GRD7, GRL5:* tier 2 is reported and a reserved buffer and texture are created, but the probe maps no tile (it never calls `UpdateTileMappings`), so binding them is untested) | KGSL virtual buffers (section 1) |
| `wave ops yes (lanes 64-128)` | Up to 128 lanes | Upstream allows only 64 on an A830 since January 2026. A builder found that turning 128 on gives "wrong results" in subgroup math on an A830 ([03](03-community-builds.md)). So V30 most likely carries that setting **[inferred]** |
| Ray tracing tier 0.0, mesh shader tier 0 | None | As expected for this driver (section 4) |
| `180 frames presented in 3.00 s` | 60 per second | Presentation works on this path |
| Video memory 11,327 MB, budget 4,805 MB | | What the driver reports on a 16 GB phone |

The 128-lane reading is the one finding here that could matter to GTA V Enhanced. It would only show if the game's shaders use wave operations. Nobody has tested that on any phone **[lead]**.

## 7. How to tell which driver really ran

- **Banana Native** prints `[RED] custom GPU driver <name> did not take` when a picked driver silently falls back to the system one, and logs the driver ID and version. Driver ID 8 with a version starting `0x8032` is Qualcomm's; Turnip is driver ID 18 ([fps notes](../fps/notes/ocarina-adreno830-driver-mesh.md), [objects 03](../objects/03-settings-profile.md)) **[doc]**.
- **Turnip builds from 30 November on** call the GPU "Turnip Adreno (TM) 830". A suffix " (raytracing disabled)" means the kernel fuse said no **[doc]**. *Corrected 3 Dec 2026 (chain D12.72, D12.73):* only builds that carry Mesa's !46694 have the prefix: Banners-Turnip from v27.0.0-20261130-r4 on. Banners' -r3 (also of 30 Nov), R3 (tag `v40`) and V38 print "Adreno (TM) 830", and V30 "Adreno (TM) 830 ()", so for them the name does not prove the driver: read the wave lanes, the heap and GameNative's "Falling back to System driver" log line too ([06](06-test-plan.md), section 1). In V30 the suffix also appears if the kernel query fails; the probe's name lacks it, so the fuse most likely reads on **[inferred]**.
- **GameNative:** the DirectX 12 probe or a DXVK HUD shows the adapter name. The `vkd3d` log in `Download/F7` also names it.
- **`adb shell dumpsys SurfaceFlinger | grep -i GLES`** shows the **system** driver only. It never shows an app's Turnip.

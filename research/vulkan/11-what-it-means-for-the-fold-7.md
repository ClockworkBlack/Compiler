# Vulkan 11: what all this means for the Fold 7 project

> *Corrected 3 Dec 2026:* 10 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026. This page turns files 01–10 into actions for the owner's Galaxy Z Fold 7 (SM-F966U1, Android 16, Qualcomm driver 512.800.39). It follows the decisions in [STATE.md](../STATE.md) and changes none of them. Labels as in [README](README.md#labels).

## The short version

1. **Your phone runs "Vulkan 1.3 plus most of 1.4".** That is enough for DXVK and vkd3d-proton, and not enough for DirectX 12 features above level 12_0, hardware mesh shaders, DXR ray tracing or descriptor heaps, on Qualcomm's driver or on the Turnip build GameNative ships **[doc]** **[F7]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 4.1):* level 12_0 itself is measured only on that Turnip build (Gen8 V30); Qualcomm's own driver has no sparse aliasing, so with it DirectX 12 would most likely stop at 11_1 **[inferred]**.
2. **DXVK 3.x is not blocked by "Vulkan Version 1.3".** Its code accepts any device of Vulkan 1.3 or newer that has its required feature list, so DXVK 3.2 can join the planned DXVK A/B test as it is **[doc]** **[inferred]**.
3. **Turnip vs Qualcomm's driver is a feature trade, not just speed.** Turnip has graphics pipeline libraries (less shader stutter in DXVK) and newer fixes; Qualcomm's compiler runs some heavy shaders much faster (Ocarina) **[doc]** **[8E]**. Keep the per-game driver choices already in the repository.
4. **One new A/B test is worth adding:** GameNative's containers run Turnip with `TU_DEBUG=nolrz`, which turns off the GPU's cheap hidden-surface rejection. On a Turnip build from after Mesa 26.1 it may not be needed **[F7]** **[inferred]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.4 and 9.3):* GameNative adds `nolrz` itself, after the container's own variables, to every driver whose name contains "gen8" (V30 and V38), so the A/B runs on Turnip T30 or Rutabaga-26.10.10 (section 4 below).
5. **The biggest Vulkan improvements of 2026 come later to this phone:** present timing arrives with Android 17 (One UI 9), descriptor heaps and mesh shaders need driver work nobody has shipped for the Adreno 830 **[doc]**. Do not update the phone yet (the project's rule stands).

## 1. Read your phone's own Vulkan list, once

Several lines in these files say "the owner's Android 16 driver was not checked". One export settles them **[inferred]**:

1. Install **Vulkan Hardware Capability Viewer** (Sascha Willems's app; version 4.13 ships in the Vulkan SDK's tool list **[doc]**) on the phone.
2. Open it and save the report as a file (do not upload it unless you want to; an upload shares the device model and driver build).
3. Copy the file to the Chromebook. A session can then compare it with the One UI 9 list in [file 08](08-android-and-adreno.md) and close these questions:
   - Does driver 512.800.39 list `VK_EXT_present_timing`, `VK_GOOGLE_display_timing`, `VK_KHR_present_id2/wait2`? *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 7):* partly answered. The phone's own log of 1 Dec shows display timing **[F7]**. Present timing, present ID 2 and present wait 2 come from Android 17's Vulkan loader, not from a driver, so on Android 16 they are not expected **[inferred]**.
   - Does it pass DXVK's required features (BC textures, null descriptors, maintenance5 and 6, robustness2)?
   - Which Qualcomm extensions does it have?

This reads the raw driver. What DXVK sees through GameNative's wrapper can differ; the D3D12 probe output already shows that view for DX12 **[F7]**.

## 2. Answers to open questions in the repository

| Question (where it was asked) | Answer now | Label |
|---|---|---|
| Does DXVK 3.x start under GameNative's wrapper with "Vulkan Version" 1.3, or must it be 1.4? ([translation-stack notes](../fps/notes/gtav-translation-stack.md), question 6) | DXVK's code (v3.0 and the 2 December main branch) only requires `apiVersion` ≥ 1.3, plus a list of features. With 1.3 it passes the version check; if a feature is missing, DXVK's log names it in an info line of the form `Skipping: Device does not support required feature '…'` | **[doc]** |
| Can DXVK 3.2's present-timing limiter help GTA V? ([pacing notes](../fps/notes/cross-pacing-measurement.md), question 7) | Not in the chosen set-up: it needs VSync on and Gamescope's WSI layer or Wayland; the project caps at 30 with VSync off. Whether GameNative's Gamescope passes present timing through is still unknown | **[doc]** **[lead]** |
| Is feature level 12_0 real on the phone? ([ENHANCED.md](../../kit/wine/ENHANCED.md)) | Yes (probe, 2 December, on GameNative's default Turnip build through the wrapper). 12_1 would need fragment-shader interlock (rasterizer-ordered views): Qualcomm's driver does not list it and the probe reported "rasterizer-ordered views no". *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 4.1):* real on that Turnip build only (Gen8 V30, the recorded set-up); the phone's own Qualcomm driver has no sparse aliasing and would most likely stop at 11_1 **[inferred]** | **[F7]** **[doc]** |
| Why no DXR in the probe? | vkd3d-proton needs ray-tracing pipelines for DXR. Qualcomm's driver lists only ray queries; whether the Turnip build used by the probe has pipelines was not checked, and the probe reported tier 0.0 | **[doc]** **[F7]** **[lead]** |

## 3. Per game, through the Vulkan lens

**GTA V Legacy (DirectX 11 through DXVK)** **[inferred]** unless marked:

- DXVK's tiler mode is on for both Adreno drivers **[doc]**.
- Qualcomm's stock driver has no graphics pipeline libraries, shader objects or extended dynamic state 3 **[doc]**, so first-time shader stalls should be worse there than on Turnip.
- GameNative's default Turnip (Gen8 V30, May 2026) predates the KGSL wait fix and Mesa 26.1's gen8 work (repository notes) **[doc]**; the newer Turnip builds already listed in the repository's A/B plan are the right next step. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.2):* V30 is Mesa 26.2.0-devel and already has the Adreno 830 entry, UBWC 5 and 6 and LRZ on. Against V38 it lacks the KGSL zero-timeout wait fix, which matters for DirectX 12 (DXVK "was not throttled"), and the concurrent-binning default; it also turns 128-wide waves on. *Corrected again 3 Dec 2026 (chain L12.4, D12.21, D12.62, L14.14; [the GTA V translation-stack check](../fps/notes/verification/gtav-translation-stack.verify.md), row translation-stack-28 and note 4):* V38 keeps the 128-wide waves, so they are no difference between the two. GameNative installs what is most likely the release's plain `Turnip_Gen8_V38.zip` (by size), and a switch from V30 to V38 changes at least five things at once: the KGSL zero-timeout fix, concurrent binning forced off (`nocb`), compute shared memory raised from 32 to 64 KiB, per-sample interpolation off, and a Mesa base six months newer. A win belongs to the driver, not to one fix. And "not throttled" was measured with DXVK 2.4.1-gplasync, which does not signal a timeline semaphore per submit the same way; from DXVK 2.5 on every submission signals and waits on one, so whether the KGSL fix helps DXVK 2.5 and later is untested **[lead]**.
- Keep the 30 cap and VSync off (decision).

**GTA V Enhanced (DirectX 12 through vkd3d-proton 3.1)** **[inferred]** unless marked:

- 12_0, tiled resources and shader model 6.6 work on the phone **[F7]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 4.1):* on Turnip Gen8 V30 behind GameNative's Wrapper (the recorded set-up). The phone's own Qualcomm driver lacks sparse aliasing, so with it vkd3d-proton would most likely give 11_1 and shader model 6.0 **[inferred]**. Tiled resources: *corrected 5 Dec 2026, chain-inbox GRD7, GRL5:* tier 2 is reported and a reserved buffer and texture are created, but the probe maps no tile (it never calls `UpdateTileMappings`), so binding them is untested.
- vkd3d-proton 3.1 carries Qualcomm fixes and Wave32 workarounds from Valve's Steam Frame work **[doc]**.
- Use a Turnip build with the KGSL wait fix (after October 2026); the D3D12 demo figure behind that fix is from an Adreno 750 **[other]**. *Corrected 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6):* GTA V's driver order is settled. Before Enhanced's first start, probe V30, V38 and a Banners-AIO of 24 Nov 2026 or later (R3 optional; the probe list also has System and V30 with `FD_DEV_FEATURES=supports_double_threadsize=0`); a driver that fails a must line (12_0, tiled buffer and texture ok) is out. V30 starts the game, since a pass makes a driver eligible, not better. Then one A/B, V30 against that Banners-AIO with `nolrz` the same on both; V38's own game A/B follows. System is only Legacy's DirectX 11 fallback.
- Expect no ray tracing and no mesh-shader paths; the game must run its non-ray-traced renderer.

**Ocarina (Switch 2 recompile in Banana Native)** **[inferred]** unless marked:

- Mesh shaders are emulated on this chip, so open areas stay heavy (repository's [driver notes](../fps/notes/ocarina-adreno830-driver-mesh.md)) **[8E]**.
- Qualcomm's driver stays the recommended one there **[doc]**.
- Pacing: Android 16 offers `VK_GOOGLE_display_timing`; present timing waits for Android 17.
- Any driver change empties the pipeline cache **[doc]**. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 141–238, read 3 Dec 2026; chain D3.21, D18.44):* Banana Native keeps one pipeline cache and one prewarm list per driver. Only a driver's first start, or a new build of it (as after a firmware update), starts empty; switching back to a driver already warmed keeps its cache. The prewarm list names shaders, not driver code, so it outlives a new build of the driver.

**NFL Street Reborn (Dolphin, Vulkan back end) and Ship of Harkinian:** nothing in 2026's Vulkan changes alters their plans **[inferred]**.

## 4. New A/B tests worth adding

Each follows the repository's method: cool start, unplugged, wireless debugging, `f7 bench` late-frame verdict, one change at a time ([FPS report 07](../fps/07-proving-a-30-fps-floor.md)).

| Test | Arm A | Arm B | Why | Label |
|---|---|---|---|---|
| LRZ | Turnip (post-26.1 build), `TU_DEBUG=noconform,nolrz` | Same build, `TU_DEBUG=noconform`. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.4 and 9.3, test 14):* on a "gen8" build (V30, V38) GameNative appends `nolrz` again, so this arm would not change anything; run the pair on Turnip T30 or Rutabaga-26.10.10: as they come, and with `nolrz` typed in | LRZ rejects hidden geometry cheaply; `nolrz` was a workaround for older A8xx builds. Stop at the first picture fault | **[inferred]** |
| DXVK major version | DXVK 2.4.1-gplasync (default) | DXVK 3.2 | Shader compiles on worker threads and less memory in 3.x; 3.x's own notes say not to expect higher average fps. Add 3.2 to the existing 2.7.1 and 3.1.1 arms | **[doc]** **[inferred]** |
| Driver replay (method, not a setting) | A GFXReconstruct capture of one scene replayed on Qualcomm's driver | The same capture on Turnip | Driver-only GPU-time comparison without FEX or game randomness; keep captures out of the repository | **[inferred]** |

Not recommended as a test yet: switching off the wrapper's BC-texture emulation. FauxVkDB says the One UI 9 driver passes BC compression, but the owner's Android 16 driver is unchecked and the wrapper's code was not read **[lead]**.

## 5. What not to do

- **Do not update to One UI 9 for present timing** until the cool-start baseline exists ([STATE.md](../STATE.md)).
- **Do not plan on descriptor heaps, mesh shaders or DXR** on this phone; no driver for the Adreno 830 offers them in shipping form **[doc]**.
- **Do not build a Vulkan layer of our own** (a new translator is on the "do not build" list). The right lever is choosing driver builds and settings, and taking upstream fixes **[inferred]**.
- **Do not commit GPU captures** (GFXReconstruct or RenderDoc files hold game assets).

## 6. Watch list

| Event | Expected | What it would change |
|---|---|---|
| Mesa 27.0 | About February 2027 | First release with the late-2026 A8xx Turnip work; GameNative and Banana Native builds follow it |
| `VK_EXT_descriptor_heap` in Turnip or a Qualcomm driver | Unknown | Less CPU spent on binding in DXVK and vkd3d-proton; worth a GTA V Enhanced retest |
| vkd3d-proton 3.2, DXVK 3.3 | Announced or expected | vkd3d-proton 3.2 promises large changes; read its Qualcomm notes |
| Proton 11 Arm64 and FEX releases | Monthly | Valve's Arm work flows into GameNative's Wine and FEX |
| Steam Frame launch | "Later this year" (2026), per Valve | More Turnip and Proton fixes for Adreno |
| A KHR descriptor heap and a cross-vendor cooperative vector | 2027 or later | Long-term API direction |
| Qualcomm driver updates for the Adreno 830 | Only through Samsung firmware so far | A 1.4 driver or new Qualcomm extensions would reopen several items here |
| Samsung's Sokatoa going open source | Promised for later in 2026 | A free Android GPU profiler that understands Qualcomm GPUs |

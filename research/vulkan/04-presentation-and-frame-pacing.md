# Vulkan 04: presentation, frame pacing and latency

> *Corrected 3 Dec 2026:* 9 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 from the Vulkan specification and proposals (1.4.369), the Khronos present-timing post, Android's developer documentation, Mesa and DXVK release notes, and the Fold 7 driver lists in FauxVkDB. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

- **Smoothness is about *when* frames appear, not how many.** A game can average 30 fps and still stutter if one frame stays up for 50 ms and the next for 17 ms. Until 2025 Vulkan had no standard way to ask "show this at time T" **[doc]**.
- **`VK_EXT_present_timing` (spec 1.4.335, 28 November 2025) fixes that.** It gives two things, which a driver may offer separately: feedback on when past frames reached each stage of the display path, and a target time for each new frame **[doc]**.
- **Where it works:** NVIDIA developer drivers; Mesa 26.1 (May 2026) on Wayland and direct display, X11 from 26.2; Android 17 and later **[doc]**. The One UI 9 Qualcomm driver for the Adreno 830 lists it **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* the entry comes from Android 17's own Vulkan loader, for any driver: one Qualcomm build lists it on an Android 17 phone and not on two Android 16 phones **[8E]**. The owner's phone is on Android 16. Windows and XWayland do not support the timing well enough for DXVK **[doc]**.
- **Supporting extensions, all 2025:** present IDs and "wait for present" per surface (`present_id2`, `present_wait2`), and a FIFO mode that always shows the newest finished frame (`fifo_latest_ready`). All three are required by Roadmap 2026 **[doc]**.
- **DXVK 3.2 (26 November 2026)** uses present timing for its frame limiter and for refresh rates below the display's, but only with VSync on and only through Gamescope's own Vulkan layer or a Wayland compositor **[doc]**.
- **On the Fold 7 today:** GTA V runs with the game's VSync off and GameNative's limiter at 30 (a project decision), so DXVK's present-timing path does not apply **[inferred]**. For native Android apps, `VK_GOOGLE_display_timing` and Google's Swappy library are the pacing tools on Android 16 **[doc]**.

## 1. Three clocks

The present-timing post from Khronos puts it simply: programmers think of a CPU timeline and a GPU timeline and forget the third, the display's **[doc]**. Three things go wrong when the app ignores it **[doc]**:

1. **Uneven time steps.** Games usually advance animation by the time since the last frame, measured on the CPU. That time jitters, so motion jitters, even when a new image is ready for every refresh.
2. **Latency.** Queueing many frames hides hitches but delays input; turning VSync off cuts latency but tears.
3. **The OS is in the way.** Compositors and overlays change timing in ways the app cannot see.

The fix is to know when the next image will actually be shown and to simulate the world for *that* moment **[doc]**.

## 2. Present modes in 2026

| Mode | What happens | Notes |
|---|---|---|
| `FIFO` | Every queued frame is shown, one per refresh; the app blocks when the queue is full | The only mode every implementation must have **[doc]** |
| `FIFO_RELAXED` | Like FIFO, but a late frame is shown at once (may tear) | Optional **[doc]** |
| `MAILBOX` | The newest frame replaces the waiting one; no tearing, low latency | Optional and not available everywhere **[doc]** |
| `IMMEDIATE` | Shown at once; tears | Optional **[doc]** |
| `FIFO_LATEST_READY` | Like FIFO, but at each refresh only the most recent finished frame is shown and older ones are released | `VK_EXT_` version October 2024; `VK_KHR_` version July 2025; required by Roadmap 2026 **[doc]** |

`FIFO_LATEST_READY` exists because some platforms can offer this behaviour but not a true mailbox **[doc]**. The Fold 7's One UI 9 driver lists the EXT version **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* that entry is one of six that Android 17's loader adds for any driver; the Android 16 lists do not have it **[8E]**.

## 3. Present IDs, waits and swapchain fixes

- **`VK_KHR_present_id` and `VK_KHR_present_wait` (2021)** let an app tag each present with an ID and wait until that ID has been shown. That is enough to cap the queue depth and measure frame durations, but not precisely enough for exact pacing **[doc]**.
- **`present_id2` and `present_wait2` (June 2025)** do the same, but report support per surface. The originals were device features, which broke on platforms where a device cannot know in advance whether a given surface supports them; such platforms had to switch them off entirely **[doc]**.
- **`swapchain_maintenance1`** (KHR version 2025) adds present fences, changing present mode without recreating the swapchain, releasing acquired images, and scaling behaviour **[doc]**. DXVK lists it as needed for correctness and to avoid slowdowns in games that toggle VSync **[doc]**.

## 4. `VK_EXT_present_timing` in detail

From the proposal and specification **[doc]**:

**Present stages.** "Presentation" means different things on different systems, so the extension defines four stages an app can ask timestamps for:

| Stage | Meaning |
|---|---|
| `QUEUE_OPERATIONS_END` | The queue work of `vkQueuePresentKHR` finished (often a copy into the system's surface) |
| `REQUEST_DEQUEUED` | The presentation engine took the request off its queue |
| `IMAGE_FIRST_PIXEL_OUT` | The first pixel left for the display |
| `IMAGE_FIRST_PIXEL_VISIBLE` | The first pixel became visible |

**Setting up.** The app enables the feature, sizes the swapchain's internal timing queue with `vkSetSwapchainPresentTimingQueueSizeEXT` (if it never does, timing requests fail with `VK_ERROR_PRESENT_TIMING_QUEUE_FULL_EXT`), and reads the refresh duration and time domains with `vkGetSwapchainTimingPropertiesEXT` and `vkGetSwapchainTimeDomainPropertiesEXT` **[doc]**.

**Feedback.** `vkGetPastPresentationTimingEXT` returns, per present ID, the time each requested stage was reached **[doc]**.

**Scheduling.** Each present can carry a target time: absolute, relative to the previous present (`PRESENT_AT_RELATIVE_TIME`), and optionally "at the nearest refresh" (`PRESENT_AT_NEAREST_REFRESH_CYCLE`) **[doc]**.

**Time domains.** Timestamps come in a swapchain-local or present-stage-local domain and are correlated with the CPU and GPU clocks through `VK_KHR_calibrated_timestamps` **[doc]**.

**Dependencies.** It needs `VK_KHR_swapchain`, `VK_KHR_present_id2`, `VK_KHR_get_surface_capabilities2` and `VK_KHR_calibrated_timestamps` **[doc]**.

**The loop it enables** **[doc]**, in plain words:

1. Read when the last few frames were really shown.
2. Pick a steady frame interval the game can sustain (for example two refreshes at 60 Hz, which is 33.3 ms).
3. Choose the target time of the next frame on that grid.
4. Simulate and animate for that target time, render, and present with the target attached.

When it works, each frame stays on screen exactly as long as the time step that produced it, which is what "smooth" means **[doc]**.

**Open edges.** The extension is EXT because not every platform supports it yet, and complex display set-ups are out of scope for now; the proposal also discusses variable refresh rate and dropped requests **[doc]**.

## 5. Who supports present timing

| Platform | Status |
|---|---|
| NVIDIA | Developer drivers at launch (December 2025) **[doc]** |
| Mesa 26.1 (6 May 2026) | Common WSI support; enabled in RADV, NVK, Turnip, ANV, Honeykrisp and panvk; Wayland and `VK_KHR_display` back-ends **[doc]** |
| Mesa 26.2 (5 August 2026) | Also X11; also hasvk. `VK_GOOGLE_display_timing` added for direct display across Mesa drivers, opt-in for X11 and Wayland **[doc]** |
| Android | "Introduced in Android 17 (API level 37) and higher"; apps should fall back to `VK_GOOGLE_display_timing` or Swappy **[doc]** |
| Adreno 830, One UI 9 driver (512.800.64) | Lists `VK_EXT_present_timing`, `VK_KHR_present_id2`, `VK_KHR_present_wait2` and `VK_GOOGLE_display_timing` **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* the first three come from Android 17's own Vulkan loader, for any driver, not from this driver build; `VK_GOOGLE_display_timing` is there on Android 16 too |
| Adreno 830, Android 16 driver (512.800.39, the owner's) | Not checked; the extension list of this build is not in the sources read **[lead]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 7):* partly read from the phone's own Banana Native log of 1 Dec: display timing yes **[F7]**. Present timing, present ID 2 and present wait 2 come only with Android 17's loader, so this phone does not have them **[inferred]**; the full list is still unread |
| Windows | Not sufficient for DXVK's use, per DXVK **[doc]** |

## 6. Translation layers

**DXVK 3.2** (26 November 2026) **[doc]**:

- Uses present timing for consistent pacing when a game runs full screen at a refresh rate the display is not set to (on Wayland the mode cannot be switched, so DXVK emulates it), and when its own limiter `dxvk.maxFrameRate` is used.
- **VSync must be on.** It needs a recent Gamescope with `ENABLE_GAMESCOPE_WSI=1`, or a Wayland-enabled Proton on a compositor with the `commit-timing-v1` protocol. Upstream winewayland does not yet work everywhere; XWayland and Windows do not report timing well enough.
- Uses the timing feedback to implement DXGI frame statistics.
- For games with their own 60 fps limiter on a faster display, DXVK suggests also setting `dxvk.maxFrameRate=60`.
- Rewrote its NVIDIA Reflex support (fixing games stuck at 10 fps; driver 620.70.06 or newer recommended).

**vkd3d-proton 3.0.1** (6 May 2026) already used present timing for smooth pacing when a D3D12 game presents with a sync interval above 1 (for example 30 fps on a 60 Hz display) **[doc]**.

**DXVK 3.0** removed the `DXVK_FRAME_RATE` variable; only the `dxvk.maxFrameRate` option remains **[doc]**. The repository already notes that GameNative's DXVK frame-rate field sets that removed variable ([FPS notes](../fps/notes/gtav-translation-stack.md)). *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 4.2):* GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` before launch, the container's own included, so the field reaches no DXVK version, 2.x included. *Corrected again 3 Dec 2026 (GameNative v1.4.1, `14c5905`: `DXVKHelper.java` lines 11 and 40–42, `XServerScreen.kt` lines 4713–4717; the same removal at `f674209`, lines 4759–4764; chain D17.42, D17.8, C14.5):* there is no DXVK frame-rate field in GameNative 1.4.1 or the 1.4.2 prerelease (`f674209`). `DXVK_FRAME_RATE` comes only from a `framerate` key that defaults to 0 and no screen sets, and GameNative removes it and `VKD3D_FRAME_RATE` after merging the container's variables, whatever set them. DXVK's limiter is reached only through `DXVK_CONFIG` (`dxgi.maxFrameRate`), as a fallback; the cap stays GameNative's FPS limiter.

**Latency extensions:**

- `VK_NV_low_latency2` (Reflex): revision 3 in August 2026 adds frame attribution for submits and presents; NVIDIA's 615.71.09 Linux driver let Proton enable Reflex for Vulkan-native games out of the box **[doc]**.
- `VK_AMD_anti_lag`: in RADV since Mesa 26.3; vkd3d-proton supports it and simplified its implementation in 3.1 **[doc]**.
- `present_wait`: DXVK lists it as required for proper frame-latency control **[doc]**.

## 7. Android specifics

- **Swappy** (the Android Frame Pacing library) is Google's recommended high-level tool; `VK_GOOGLE_display_timing` and, from Android 17, `VK_EXT_present_timing` are the low-level ones **[doc]**.
- `VK_GOOGLE_display_timing` gives the refresh duration, lets the app set a desired present time per frame, and returns past present times for a feedback loop **[doc]**.
- How to measure pacing on the phone (SurfaceFlinger time stats, frame-time percentiles) is already covered in the repository's [pacing notes](../fps/notes/cross-pacing-measurement.md) and [FPS report 05](../fps/05-frame-pacing-frame-generation-upscaling.md).

## 8. Upscaling and frame generation on Vulkan

- **AMD FSR SDK 2.4** (29 October 2026) brought FSR upscaling and frame generation on Vulkan to feature parity with DirectX 12 (apart from Intel PresentMon), and extended ML-based FSR 4.1.2 upscaling to RX 6000 GPUs **[vendor]**.
- **vkd3d-proton 3.0** runs FSR 4 in D3D12 games by mapping AMD's matrix intrinsics to `VK_KHR_cooperative_matrix` plus FP8; the default build exposes it only where FP8 is native (RDNA4) **[doc]**.
- Mobile upscaling and frame generation (Snapdragon Game Super Resolution, Adreno Frame Motion Engine, frame generation in the runners) are covered in [FPS report 05](../fps/05-frame-pacing-frame-generation-upscaling.md). The rule there stands: frame generation adds shown frames but does not raise the rendered floor **[inferred]**.

## 9. What it means for the Fold 7

1. **GTA V (GameNative):** the project caps at 30 with GameNative's FPS limiter and keeps the game's VSync off (decision in [STATE.md](../STATE.md)). DXVK 3.2's present-timing pacing needs VSync on plus Gamescope's WSI layer or Wayland, so it does not apply to that set-up **[inferred]**. Whether GameNative's Gamescope build passes present timing through is unknown **[lead]**.
2. **Native Vulkan apps (Banana Native, ports):** on Android 16 the available tools are `VK_GOOGLE_display_timing` (which the Adreno 830 One UI 9 driver lists; the owner's Android 16 build is unchecked) and Swappy **[doc]** **[lead]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.1):* the owner's phone has it: "display timing yes" in its Banana Native log of 1 Dec **[F7]**. A runner that targets a 33.3 ms present grid with these, rather than sleeping on the CPU, would pace 30 fps more evenly **[inferred]**. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_present.c` lines 1–9 and 1004–1017, read 3 Dec 2026, the same code at lines 1021–1024 of the F7 export `503e1228`; chain C11.9, D7.33, B18.9):* Banana Native already does this. Its present thread, in v0.3.54 and the F7 builds, uses FIFO with `VK_GOOGLE_display_timing`, holding each image for at least its present period when the panel refreshes faster than the game; on a 30 Hz panel it is plain FIFO **[doc]**. Left to try: Swappy, or present timing on Android 17.
3. **Android 17 adds `VK_EXT_present_timing` platform-wide** **[doc]**. That is a real reason to want One UI 9 later, but the project's rule stands: do not update until a cool-start baseline exists ([STATE.md](../STATE.md)). *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7; chain C11.9, C14.6, D14.28, L11.14):* by itself it is no reason to update. None of the owner's apps is shown to use it. DXVK 3.2's pacing would also need VSync on, which the project keeps off, and a window system that implements present timing, which GameNative is not shown to provide. Native runners can already pace on Android 16 with display timing or Swappy, and Banana Native does with display timing. The update is one-way; the rule stands.
4. **Measure, don't assume:** any pacing change is judged by the late-frame verdict of `f7 bench` (FPS report 07), not by average fps.

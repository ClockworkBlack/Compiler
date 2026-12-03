# DXVK 09: presentation, frame pacing, frame limiting, latency, Reflex and HDR

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `src/dxvk/dxvk_presenter.*`, `dxvk_swapchain_blitter.*`, `shaders/dxvk_color_space.glsl`, `src/dxgi/dxgi_swapchain.cpp`, `dxgi_options.cpp`, `src/d3d11/d3d11_swapchain.*`, `src/d3d9/d3d9_swapchain.cpp`, `src/wsi/*`, `dxvk.conf`, and release notes 2.1, 2.3, 2.4, 2.5.2, 2.5.3, 2.6, 3.0, 3.1, 3.2. **[doc]** unless labelled.

## The short version

- **Every present is a blit.** The game renders into DXVK's own back-buffer images; at `Present` the **swapchain blitter** draws that image into the Vulkan swapchain image, handling scaling, format and colour-space conversion (sRGB, scRGB, HDR10 PQ), gamma ramps and a software cursor **[doc]**.
- **A `dxvk-frame` thread paces frames.** It waits for each present to reach the screen (present wait or present timing), optionally sleeps until a target time (the frame limiter), then signals the frame-latency object that throttles the game **[doc]**.
- **The only built-in limiter since 3.0 is `dxvk.maxFrameRate`** (or the `dxgi.`/`d3d9.` variants). The `DXVK_FRAME_RATE` environment variable was removed (commit `dae35be`, 17 Nov 2025), and the old limiter class was deleted on 2 Nov 2026. The limiter still works without present timing, by sleeping; `DXVK_CONFIG="dxvk.maxFrameRate=30"` is the environment-variable way to set it **[doc]** + **[inferred]** (see section 4).
- **3.2 adds `VK_EXT_present_timing`** for exact pacing at non-native refresh rates and with the limiter, but only with VSync on and only on Gamescope's WSI layer or a Wayland compositor with `commit-timing-v1`; not XWayland, not Windows **[doc]**.
- **Present modes:** VSync on → FIFO (or FIFO-relaxed with `dxvk.tearFree = False`); VSync off → IMMEDIATE, or MAILBOX if `dxvk.tearFree = True` or immediate is unavailable **[doc]**.
- **HDR is opt-in** (`DXVK_HDR=1` or `dxgi.enableHDR`), and refused for UE4 D3D11 games unless NVAPI is enabled, because their statically linked AGS crashes **[doc]**.

## 1. The presenter

`dxvk::Presenter` wraps `VkSurfaceKHR` + `VkSwapchainKHR` for one window **[doc]**:

- **Image count:** `minImageCount + 1`, clamped to the maximum.
- **Format and colour space:** the front end asks for a format/colour space; `pickSurfaceFormat`/`pickColorSpace` choose the closest supported pair, and the blitter converts if they differ.
- **Recreation:** on `VK_ERROR_OUT_OF_DATE_KHR`, size changes, present-mode changes (unless `swapchain_maintenance1` lets the mode switch per present), HDR metadata changes.
- **Present fences** (`swapchain_maintenance1`) tell DXVK when a swapchain image may be reused; workarounds exist for Gamescope (`ENABLE_GAMESCOPE_WSI=1` builds do not always signal the fence when a queued present fails) and NVIDIA (no signal when the present-timing report queue is full).
- **Surface creation** can be deferred to the first `Present` (`dxgi.deferSurfaceCreation`, `d3d9.deferSurfaceCreation`) for games that start with another API on the same window and would otherwise stay black.
- 2.6 reworked the Vulkan swap-chain code to make it more robust (PR #4609) **[doc]**.

### Present-mode policy (`pickPresentMode`)

| Sync interval | `dxvk.tearFree` | Mode tried first | Fallback |
|---|---|---|---|
| 0 (VSync off) | `Auto`/`False` | IMMEDIATE, then MAILBOX | FIFO |
| 0 | `True` | MAILBOX | FIFO |
| ≥ 1 (VSync on) | `Auto`/`True` | FIFO | FIFO |
| ≥ 1 | `False` | FIFO_RELAXED | FIFO |

`dxgi.syncInterval` and `d3d9.presentInterval` override what the game asks for (0 = off; *n* = VSync with each image shown *n* times); 2.3.1 made the DXGI one apply to D3D12 games running vkd3d-proton too **[doc]**.

## 2. The blit at present

`DxvkSwapchainBlitter::present()` records, after the game's work **[doc]**:

- A draw from the game's back buffer (possibly multisampled, resolved on the fly) into the swapchain image, with **scaling** if the sizes differ (linear filter) and **`DXGI_SCALING_NONE`** support since 3.1.1.
- **Colour-space conversion** between sRGB non-linear, scRGB linear (`EXTENDED_SRGB_LINEAR`), HDR10 (`ST2084` PQ) and pass-through; SDR content placed in an HDR output uses **203 nits** as SDR white (`SDR_NITS`).
- An optional **gamma ramp** (DXGI `SetGammaControl`, D3D9 `SetGammaRamp`) as a lookup texture.
- An optional **software cursor** (D3D9 cursor API, 2.5) drawn on top.
- The **HUD**, if enabled.

This blit is a full-screen pass every frame; on a tiler it is cheap if the swapchain image's previous contents are discarded, which DXVK does **[inferred]**.

**Incremental present (3.1):** DXGI `Present1` dirty rectangles are forwarded with `VK_KHR_incremental_present`, which can save the compositor work. 3.2 fixed stale data in back buffers with incremental presentation (DirectComposition apps) **[doc]**.

**SEQUENTIAL swap effects (2.5):** DXGI swap chains keep previously presented back buffers readable, which fixed black save-game thumbnails in some visual novels **[doc]**.

## 3. Frame latency and the frame thread

`Presenter::runFrameThread()` (`dxvk-frame`) handles each presented frame in order **[doc]**:

1. If present timing gave the frame a target time, sleep until then.
2. Otherwise, for FIFO modes with present wait available, `vkWaitForPresent2KHR` or `vkWaitForPresentKHR` until the frame is on screen.
3. Update timing feedback (for DXGI frame statistics and the limiter's reference point).
4. If no present-timing wait happened, sleep until the frame's target time if a limit is set.
5. Signal the frame's ID on the presenter's `sync::Signal`.

The D3D front ends wait on that signal to keep at most *N* frames in flight **[doc]**:

- **DXGI/D3D11:** for ordinary swap chains *N* is the DXGI device's maximum frame latency (`SetMaximumFrameLatency`, default **3**), capped by `dxgi.maxFrameLatency` and by the buffer count. For **waitable** swap chains (`DXGI_SWAP_CHAIN_FLAG_FRAME_LATENCY_WAITABLE_OBJECT`) DXVK does not throttle implicitly; the game waits on the object, as on Windows.
- **D3D9:** default 3, maximum 20 (`d3d9.maxFrameLatency`).

Since 2.3, with `VK_KHR_present_wait` and VSync on, the latency objects are signalled **when the image is actually presented** instead of when GPU work finishes, lowering input latency and making DXGI frame statistics count real presents. The notes warn that some compositors report present events that do not match the screen **[doc]**.

The guidelines recommend waitable swap chains for pacing and expect them to work best where the driver offers present timing or present wait **[doc]**.

## 4. Frame-rate limiting

**Settings** (`dxvk.conf`) **[doc]**:

| Value of `dxvk.maxFrameRate` (or `dxgi.`/`d3d9.`) | Meaning |
|---|---|
| `0` | Default: no limit, except the automatic limiter for **non-native refresh** (below) |
| `n` | Limit to *n* FPS |
| `-n` | Limit to *n* FPS only if the game runs significantly faster for a short time (meant for app profiles: does not engage when VSync or an external limiter already holds the rate) |
| `-1` | Never limit, including the automatic one |

`dxvk.maxFrameRate` takes precedence over `dxgi.maxFrameRate`/`d3d9.maxFrameRate` (it is read first, with the API-specific option as its default) **[doc]**.

**Automatic limiter (2.4):** where the display mode cannot really change (Proton, Wayland), a game in fullscreen with VSync on is limited to the refresh rate of the mode it *asked for* if it runs faster, so 60 Hz-locked games do not run at 144 FPS on a 144 Hz desktop. In code: `frameRate = -refresh / SyncInterval`. Windowed games with `SyncInterval > 1` get the same treatment from the current desktop refresh rate, "to avoid double-presenting" **[doc]**.

**How it limits:** the presenter computes target times `reference + k × interval`, where the reference is re-taken whenever a frame misses its deadline. With present timing (3.2) the target is handed to the driver (absolute timing preferred; relative timing on VRR or when the interval is close to a multiple of the refresh period). Without it, the `dxvk-frame` thread sleeps until the target and only then signals the frame, so the game's next `Present` blocks through the frame-latency wait. Present timing is not used when the target is within 0.5 FPS of the refresh rate **[doc]** (`updateTimingMode`, `runFrameThread`, `commitTimingFeedback`).

**Consequences** **[inferred]** from the above:

- With DXVK 3.x, front ends that set `DXVK_FRAME_RATE` (GameNative's DXVK "framerate" field does, per the [FPS notes](../fps/notes/gtav-translation-stack.md)) silently stop limiting. The replacement is `DXVK_CONFIG="dxvk.maxFrameRate=30"` (or a `dxvk.conf` next to the game), which goes through this presenter path. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 4.2):* GameNative's field never reaches DXVK, 2.x included: GameNative sets `DXVK_FRAME_RATE` from it, then removes that variable and `VKD3D_FRAME_RATE` before launch, the container's own included. `DXVK_CONFIG` does reach DXVK. That DXVK 3.0 removed the variable still stands. *Corrected again 3 Dec 2026 (GameNative v1.4.1, `14c5905`, `app/src/main/java/com/winlator/core/DXVKHelper.java` lines 11 and 40–42 and `XServerScreen.kt` lines 4713–4717, read 3 Dec 2026; chain D17.42, D17.8, C14.5):* GameNative 1.4.1 (and `f674209`) has no DXVK frame-rate field at all: its DX Wrapper config's `framerate` key defaults to 0 and no screen sets it, and whatever sets `DXVK_FRAME_RATE` or `VKD3D_FRAME_RATE`, both are removed after the container's variables are merged. In GameNative, DXVK's limiter is reached only through `DXVK_CONFIG`, typed without quotes (`dxgi.maxFrameRate=30`), as a fallback to its FPS limiter.
- `dxvk.conf` itself says the built-in limiter is for games whose physics break at high FPS and to prefer Gamescope/MangoHud limiters "if available"; on a phone without those, it is the only limiter inside the game process **[doc]** + **[inferred]**.
- About 40 app profiles set `d3d9.maxFrameRate` and 8 set `dxgi.maxFrameRate` (mostly `-60`) to keep old games' simulations sane (chapter 14) **[doc]**.

## 5. Present timing (3.2)

From the 3.2 notes and code **[doc]**:

- Purpose: consistent pacing when running fullscreen at a refresh rate the display is not set to (Wayland cannot switch modes, so DXVK has to emulate the lower rate) and for `dxvk.maxFrameRate`.
- Requirements: VSync on; `VK_EXT_present_timing` + `VK_KHR_present_id2` + `VK_KHR_calibrated_timestamps`; a WSI that implements it: recent Gamescope with `ENABLE_GAMESCOPE_WSI=1`, or a Wayland-enabled Proton (e.g. Proton-GE) on a compositor with `commit-timing-v1`. The 3.2 notes add that upstream winewayland does not yet work on every setup, and that XWayland and Windows lack enough timing support.
- Timing feedback also implements DXGI frame statistics when available.
- `dxvk.enablePresentTiming`: the code default is **`true`**, while `dxvk.conf` shows `False` and recommends it only for variable-refresh setups. The example file documents a recommendation; the code turns it on when everything else is supported **[doc]** (discrepancy noted in the [claims ledger](claims-ledger.md)).
- Tip from 3.2: for games with their own 60 FPS limiter, also set `DXVK_CONFIG="dxvk.maxFrameRate=60"` on high-refresh displays for consistent pacing.

## 6. Reflex and latency markers

- **2.6** added NVIDIA Reflex for D3D11 games through `VK_NV_low_latency2` (needs Proton with dxvk-nvapi); "does **not** work in most Unreal Engine 4 games in D3D11 mode since `LatencySleep` … never get called" **[doc]**.
- **3.2** "rewrote and simplified" it: latency sleep mode, markers and `latencySleep()` now live directly in the presenter (the `dxvk_latency_*` tracker classes were deleted on 2 Nov 2026). It fixed games locked to 10 FPS with Reflex; NVIDIA driver **620.70.06+** is recommended **[doc]**.
- External code reaches it through DXVK's `ID3DLowLatencyDevice` interface (`SupportsLowLatency`, `LatencySleep`, `SetLatencySleepMode`, `SetLatencyMarker`, `GetLatencyInfo`) **[doc]**.
- `dxvk.enableNvLowLatency2` (`Auto` = off on 32-bit, where it caused severe frame-pacing problems) **[doc]**.
- `DXVK_HUD=latency` shows approximate input latency where measurable **[doc]**.
- A separate built-in (non-Reflex) latency tracker existed in the 2.6–2.7 era and was removed on 17 Nov 2025 (`3902edb`) **[doc]**.

## 7. HDR

- **Enable:** `DXVK_HDR=1` or `dxgi.enableHDR = True` exposes the HDR10 colour space (`DXGI_COLOR_SPACE_RGB_FULL_G2084_NONE_P2020`) as the output's current colour space, which many games check instead of `CheckColorSpaceSupport` **[doc]**.
- **UE4 guard:** if the executable name contains `-Win64-Shipping` (or `dxgi.enableUe4Workarounds`), no `d3d12` module is loaded and NVAPI is not enabled, HDR is forced off ("a UE4 DX11 game was detected"), because statically linked AMDAGS crashes **[doc]**.
- **Display info:** DXVK parses EDID with a bundled `libdisplay-info` (forked submodule, updated in 3.2 to fix HDR detection on devices such as the ROG Ally) to report HDR capabilities and metadata through `IDXGIOutput6::GetDesc1` **[doc]**.
- **Metadata:** `SetHDRMetaData` maps to `VK_EXT_hdr_metadata` (`setHdrMetadata`) **[doc]**.
- **Linux in 2023:** HDR needed a Gamescope session with `--hdr-enabled` (2.1 notes); today it depends on the compositor's HDR support. D3D11 HDR often also needs NVAPI/AGS paths (dxvk-nvapi's HDR hook since 2.3) **[doc]**.

## 8. Fullscreen behaviour

- **Linux/Wine:** there is no exclusive fullscreen; "fullscreen" is a borderless window and mode changes are emulated, which is why the automatic limiter and present timing exist **[doc]**.
- **Windows:** since 2.5.2 DXVK asks the driver to **disable** exclusive fullscreen (`VK_EXT_full_screen_exclusive`) to avoid alt-tab and GDI-mixing problems; 2.5.3 added `dxvk.allowFse = True` for users who need VRR or HDR in exclusive mode. The wiki recommends borderless fullscreen on Windows **[doc]**.
- Since 2.4.1, games leave fullscreen when the window loses focus, matching Windows and fixing hangs **[doc]**.
- `DXVK_FORCE_WINDOWED=1` forces D3D9 swap chains windowed **[doc]**.
- `d3d9.deviceLossOnFocusLoss`, `d3d9.forceAspectRatio`, `d3d9.forceRefreshRate`/`dxgi.forceRefreshRate`, `d3d9.modeCountCompatibility` shape mode lists and focus behaviour for old games (chapter 13) **[doc]**.

## 9. VR

On Windows-target builds DXVK includes OpenVR and OpenXR extension providers so SteamVR/OpenXR runtimes can request the Vulkan extensions they need and submit DXVK's images; `DXVK_NO_VR=1` disables the OpenVR part. 3.2 "fixed various long-standing VR issues" with stale images; 2.6.2 fixed one eye not updating **[doc]**.

## 10. Practical checklist for pacing problems

1. `DXVK_HUD=fps,frametimes` (add `latency` with Reflex) to see the pattern **[doc]**.
2. Check the log for `Presenter: … timing enabled (…) FPS` or `Present timing disabled` and for `Enabling frame rate limiter` lines **[doc]**.
3. If a game runs too fast in fullscreen, try `dxgi.maxFrameRate`/`d3d9.maxFrameRate` with a negative value (only-if-exceeded) before a hard cap **[doc]**.
4. If VSync toggling stutters, the driver probably lacks `swapchain_maintenance1` **[doc]**.
5. On a phone, see chapter 20 for which of these paths exist under Wine's X11/Android WSI **[inferred]**.

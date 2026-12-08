# Presentation and frame pacing: from Present to the display

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** frame times are uneven at a steady average; a frame-rate cap does not hold, or holds at the wrong value; an in-game VSync setting behaves oddly; the log shows the swap chain being recreated; the window is minimised, occluded or the app is backgrounded; you need to read the HUD's numbers; colours or HDR look wrong after presentation; you are about to change `src/dxvk/dxvk_presenter.cpp`.
> **Read first:** [02](02-device-context-and-cs-thread.md) (the CS thread and the submission queue), [06](06-d3d11-and-dxgi.md) and [07](07-d3d9-and-d3d8.md) (the front-end swap chains). What a driver must offer for the present extensions to be enabled is in [09](09-vulkan-requirements-and-drivers.md).
> **Covers:** `src/dxvk/dxvk_presenter.h`, `src/dxvk/dxvk_presenter.cpp`, `src/dxvk/dxvk_queue.cpp`, `src/dxvk/dxvk_swapchain_blitter.cpp`, the present shaders in `src/dxvk/shaders/`, `src/dxvk/hud/`, `src/d3d11/d3d11_swapchain.cpp`, `src/dxgi/dxgi_swapchain.cpp`, `src/d3d9/d3d9_swapchain.cpp`, `src/util/util_sleep.cpp`, `src/util/util_time.h`, `src/wsi/`, and the git history of these files from 2024 to the pin.

## 1. The model in one screen

```text
app thread                 CS thread            dxvk-submit                dxvk-frame               dxvk-queue
Present ─► acquireNextImage (waits until the previous present has been handed to Vulkan)
        ─► EmitCs: HUD update, blit into the swap image, flush, DxvkDevice::presentImage
        ─► SyncFrameLatency: wait until frame (N - latency) is signalled
                           ─► submit command list ─► vkQueuePresentKHR, then acquire the next image
                                                                          ─► target-time sleep or present_wait,
                                                                             timing feedback, frame "completed"
                                                                                                   GPU done ─► signalFrame
```

- A frame is signalled to the app only when the frame thread has completed it *and* the queue thread has seen its GPU work finish (`Presenter::signalFrame()`, `Presenter::runFrameThread()`). The app thread blocks in `SyncFrameLatency()` until frame N minus the frame latency (3 by default) is signalled. That wait is what holds the app to a frame-rate limit; the app thread can also block in the acquire wait and behind the queue cap of section 3.
- The present mode depends on two inputs only: whether the sync interval is 0, and `dxvk.tearFree`. A sync interval above 1 becomes a frame-rate limit, unless a `maxFrameRate` option sets one.
- Every frame-rate limit ends in `Presenter::setFrameRateLimit()`. The limit becomes a target-time grid. On it the frame thread sleeps after the present, so the app is held back through the frame latency wait. When `VK_EXT_present_timing` is usable (absolute, or in some cases relative, target times) and the limit is below the refresh rate, the driver also holds each present until its target time.
- Without present timing, nothing in DXVK lines frames up with vblank. Even with it, the host-side sleep does not: the code says the wait "intentionally does not line up with vblank in fixed refresh rate scenarios".
- Window-system errors are softened: a lost or out-of-date surface, or one with no size, makes D3D11 return `DXGI_STATUS_OCCLUDED`, and the swap chain is recreated at the next Present.

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/dxvk/dxvk_presenter.h`, `src/dxvk/dxvk_presenter.cpp` | Surface and swap chain, format and mode choice, present timing, the frame-rate limit, the `dxvk-frame` thread, Reflex calls | `Presenter::acquireNextImage()`, `Presenter::presentImage()`, `Presenter::runFrameThread()`, `Presenter::updateTimingMode()` |
| `src/dxvk/dxvk_queue.cpp` | `dxvk-submit` calls the presenter under the device queue lock; `dxvk-queue` signals frames | `DxvkSubmissionQueue::submitCmdLists()`, `DxvkSubmissionQueue::finishCmdLists()` |
| `src/dxvk/dxvk_swapchain_blitter.cpp` | The draw from the back buffer into the swap image: scaling, colour space, gamma, cursor, HUD composition | `DxvkSwapchainBlitter::present()`, `DxvkSwapchainBlitter::performDraw()` |
| `src/dxvk/shaders/dxvk_present_common.glsl`, `src/dxvk/shaders/dxvk_color_space.glsl` | Colour-space conversion through scRGB | `input_to_sc_rgb()`, `sc_rgb_to_output()`, `SDR_NITS` |
| `src/d3d11/d3d11_swapchain.cpp` | The D3D11 side: present, frame latency, frame statistics, Reflex markers | `D3D11SwapChain::PresentImage()`, `D3D11SwapChain::SyncFrameLatency()`, `D3D11SwapChain::GetActualFrameLatency()` |
| `src/dxgi/dxgi_swapchain.cpp` | DXGI: interval checks and override, occlusion, the limit derived from the interval | `DxgiSwapChain::PresentBase()`, `DxgiSwapChain::UpdateTargetFrameRate()` |
| `src/d3d9/d3d9_swapchain.cpp` | D3D9, and D3D8 through it (`D3D8SwapChain` wraps an `IDirect3DSwapChain9`) | `D3D9SwapChainEx::Present()`, `D3D9SwapChainEx::UpdateTargetFrameRate()` |
| `src/util/util_sleep.cpp`, `src/util/util_time.h` | Sleep with a busy-wait tail; the host clock and its Vulkan time domain | `Sleep::sleep()`, `high_resolution_clock::get_vk_time_domain()` |
| `src/dxvk/hud/` | HUD items and their data sources | `Hud::Hud()`, `HudItemSet::HudItemSet()` |
| `src/wsi/` | Window-system back ends | `wsi_platform.cpp` (`init()`) |
| `src/vulkan/vulkan_loader.h` | The function tables the presenter calls through (`m_vki`, `m_vkd`) | `vkGetPastPresentationTimingEXT`, `vkWaitForPresent2KHR` |

## 3. The path of one D3D11 frame

1. **App thread, DXGI.** `DxgiSwapChain::PresentBase()` rejects a sync interval above 4 with `DXGI_ERROR_INVALID_CALL`. A minimised window with `DXGI_SWAP_EFFECT_DISCARD` or `DXGI_SWAP_EFFECT_SEQUENTIAL` returns `DXGI_STATUS_OCCLUDED` at once. `dxgi.syncInterval` (default -1, off) replaces the interval. `UpdateTargetFrameRate()` runs unless `DXGI_PRESENT_TEST` is set (`c8d5d8ea` [log]).
2. **App thread, D3D11.** `D3D11SwapChain::Present()`: a lost device gives `DXGI_ERROR_DEVICE_RESET`; `DXGI_PRESENT_TEST` only calls `Presenter::checkSwapChainStatus()` and returns. On every other path, failures included, `SyncFrameLatency()` runs, "or otherwise applications using the semaphore may deadlock".
3. **App thread, acquire.** `D3D11SwapChain::PresentImage()` takes the immediate context lock, calls `EndFrame()` and `ExecuteFlush()`, passes the interval to `Presenter::setSyncInterval()` and calls `Presenter::acquireNextImage()`. That call waits on `m_surfaceCond` until `m_presentPending` is false, that is, until the previous frame's present has run on `dxvk-submit`. It calls `vkAcquireNextImageKHR` only when the submit thread did not already acquire after the last present. `VK_NOT_READY` becomes `DXGI_STATUS_OCCLUDED`; a negative result becomes `E_FAIL`.
4. **App thread, recording.** `m_frameId` is incremented and the Reflex frame ID is latched. One `EmitCs` lambda carries the work to the CS thread: `Hud::update()`, the back buffer's colour space, `beginExternalRendering()`, `DxvkSwapchainBlitter::present()`, `endFrame()`, `synchronizeWsi()` (wait on the acquire semaphore, signal the present semaphore), `flushCommandList()`, and `DxvkDevice::presentImage()`. The last one queues a present entry behind the command list in `DxvkSubmissionQueue::present()`, which never waits.
5. **dxvk-submit.** `DxvkSubmissionQueue::submitCmdLists()` holds `m_mutexQueue` while it calls `Presenter::presentImage()`. That function chains the present ID, timing, the swapchain_maintenance1 fence and mode, and the dirty rectangles; calls `vkQueuePresentKHR`; pushes a `PresenterFrame` to the frame thread; and on `VK_SUCCESS` immediately waits for the next image's fence and acquires it, with an infinite timeout, "in order to hide potential delays from the application thread".
6. **dxvk-frame.** `Presenter::runFrameThread()` waits for the target time (timed frames) or uses present_wait (FIFO, if supported), updates the timing feedback, sleeps until the target when it did not wait for it first, then records `m_lastCompleted` (section 7).
7. **dxvk-queue.** `DxvkSubmissionQueue::finishCmdLists()` reaches the present entry once the GPU has finished the command lists before it, and calls `Presenter::signalFrame()`. Whichever of the two threads comes second signals the `sync::CallbackFence` that `SyncFrameLatency()` waits on.

**Why it is split this way.** The acquire runs on the app thread so that `DXGI_STATUS_OCCLUDED` can be returned synchronously [inferred]. The present runs on the submit thread so that neither the app thread nor the CS thread waits for the window system [inferred]; the CS lambda's own comment is "Present from CS thread so that we don't have to synchronize with it first". The early acquire moves the wait for a free image off the app thread.

**What it costs.** While `vkAcquireNextImageKHR` blocks inside `presentImage()`, `dxvk-submit` still holds `m_mutexQueue` and submits nothing. The next frame's command lists queue up until `submit()` blocks the CS thread at `MaxNumQueuedCommandBuffers` (32, `src/dxvk/dxvk_limits.h`). A slow acquire therefore looks like a GPU stall in the HUD [inferred from `submitCmdLists()` and `finishCmdLists()`]. Causes include FIFO with few images, or an external limiter that gates acquire.

**D3D9 and D3D8.** `D3D9SwapChainEx::Present()` follows the same steps, with no Reflex frame ID and no dirty rectangles. D3D8 has no presenter of its own: `D3D8SwapChain::Present()` forwards to the wrapped D3D9 swap chain. The D3D9 front end is covered in [07](07-d3d9-and-d3d8.md).

## 4. The blit: scaling, colour space, HDR, gamma, cursor and HUD

The application's back buffer is never the Vulkan swap image. `D3D11SwapChain::CreateBackBuffers()` creates one back buffer for discard swap effects and `BufferCount` back buffers for sequential ones. Every frame is then drawn into the acquired swap image by one full-screen triangle (`DxvkSwapchainBlitter::performDraw()`, `cmdDraw(3, 1, 0, 0)`). The present costs one full-screen pass even when nothing is scaled. (In `PresentImage()` the local `backBuffer` is the Vulkan image and `GetBackBufferView()` is the D3D back buffer: the names are the reverse of what one expects.)

- **Scaling.** `D3D11SwapChain::ComputeDstPresentRect()` implements `DXGI_SCALING_STRETCH`, `DXGI_SCALING_NONE` and `DXGI_SCALING_ASPECT_RATIO_STRETCH` (`9c4ee211` [log], v3.1.1). The pipeline key sets `needsBlit` only when the source and destination extents differ. The blit shader `dxvk_present_frag_blit.frag` filters by area: "For even scaling factors, this is essentially integer scaling". Outside the destination rectangle the swap image is cleared to the clear colour (`VK_ATTACHMENT_LOAD_OP_CLEAR`); otherwise the load op is `DONT_CARE`.
- **Format.** `D3D11SwapChain::GetSurfaceFormat()` maps the BGRA and RGBA 8-bit formats to `VK_FORMAT_R8G8B8A8_UNORM` (or `_SRGB`), R10G10B10A2 to `VK_FORMAT_A2B10G10R10_UNORM_PACK32`, and FP16 to `VK_FORMAT_R16G16B16A16_SFLOAT`. Anything else logs "Unexpected format". `Presenter::pickFormat()` then turns sRGB formats into UNORM ("Some third-party overlays don't handle sRGB image formats correctly"). It takes the desired format if the surface offers it for the colour space. Otherwise it walks a compatibility list (13 formats for sRGB, 5 for HDR10, only FP16 for scRGB). It takes the first supported entry at or after the desired one, else the last supported entry before it. A desired format missing from the list gets the list's last supported entry and the warning "Desired format … not in compatibility list".
- **Colour space.** `Presenter::pickColorSpace()` takes an exact match, then the pairs in `s_colorSpaceFallbacks`. Failing both, it takes sRGB if the surface offers it, else the first colour space offered, and warns "No fallback color space found for". The shaders convert everything through linear scRGB: `input_to_sc_rgb()`, then `sc_rgb_to_output()`. SDR white is `SDR_NITS`, 203 nits (`dxvk_color_space.glsl`). HDR10 output applies the Rec.709-to-Rec.2020 matrix and the PQ curve.
- **sRGB view and HUD composition.** With `VK_KHR_swapchain_mutable_format`, the swap images are imported with their sRGB format, "so that it will be used as the default format for composition", and the HUD and cursor are drawn straight into the swap image. Without that extension, `DxvkSwapchainBlitter::needsComposition()` is true for an sRGB colour space with a UNORM view, and for every colour space other than scRGB. The HUD is then rendered into a separate `VK_FORMAT_R8G8B8A8_SRGB` image (`renderHudImage()`) and blended inside the blit shader: one more swap-sized image and one more pass whenever the HUD is on.
- **HDR metadata.** `Presenter::setHdrMetadata()` only stores the values. `acquireNextImage()` applies them with `vkSetHdrMetadataEXT` after a successful acquire ("We know that there won't be a present in flight at this point"), and only if `VK_EXT_hdr_metadata` was enabled.
- **Gamma.** `setGammaRamp()` uploads a 1D texture (`VK_FORMAT_R16G16B16A16_UNORM`) that the shader samples when `c_gamma` is set.
- **Cursor.** A software cursor that the D3D9 front end sets with `setCursorTexture()` and `setCursorPos()`. It is drawn after the image, with a linear sampler when it is scaled and a nearest sampler otherwise.

## 5. Surface and swap chain: creation, re-creation, loss

- **Surface.** The `Presenter` constructor creates the surface at once unless `PresenterDesc::deferSurfaceCreation` is set (`dxgi.deferSurfaceCreation` and `d3d9.deferSurfaceCreation`, both default false, and set to true for several games in `src/util/config/config.cpp`). It tolerates `VK_ERROR_NATIVE_WINDOW_IN_USE_KHR`, "since the app window may still be in use in some way at this point".
- **Dirty flags.** `m_dirtySwapchain` is set by `setSurfaceFormat()`, `setSurfaceExtent()`, by `setSyncInterval()` when there are no dynamic modes, by the first Reflex call, and by any present result other than `VK_SUCCESS`, `VK_SUBOPTIMAL_KHR` included ("There is no guarantee that suboptimal state is returned by both functions"). `invalidateSurface()` sets `m_dirtySurface`. `updateSwapChain()` applies both at the next acquire.
- **Acquire failures.** Any acquire result other than `VK_SUCCESS` logs "Presenter: Got <result>, recreating swapchain" and calls `recreateSwapChain()`. `VK_ERROR_SURFACE_LOST_KHR` destroys the surface and creates a new one. `createSwapChain()` returns `VK_NOT_READY` for a zero `currentExtent` ("Surface does not allow swapchain creation."). `Presenter::softError()` maps a lost or out-of-date surface to `VK_NOT_READY`, so D3D11 returns `DXGI_STATUS_OCCLUDED` and D3D9 skips the frame. Why: "The app can't do much anyway, so just pretend that we don't have a valid swap chain and move on"; a retry loop "could stall the app indefinitely".
- **Fullscreen and occlusion.** `VK_EXT_full_screen_exclusive` is disallowed unless `dxvk.allowFse` is true (default false), because exclusive fullscreen "blocks alt-tabbing or overlapping windows, which breaks a number of games". A fullscreen DXGI swap chain counts as occluded when its window has not been in the foreground for more than 100 ms and is not minimised (`Win32WsiDriver::isOccluded()`). After a successful present, `PresentBase()` then calls `SetFullscreenState(FALSE)` and returns `DXGI_STATUS_OCCLUDED`.
- **Teardown.** `destroySwapchain()` waits for the device to go idle when swapchain_maintenance1 is missing, because without present fences "waiting for the queue or device to go idle is the only way". With it, the per-image fences suffice. It skips `vkDestroySwapchainKHR` for a null handle, since layers crashed on that (`21e1d92c` [log]).
- **When the window disappears under DXVK.** No code waits with a timeout: all three acquire calls (two in `acquireNextImage()`, one in `presentImage()`) and the frame thread's present_wait use `UINT64_MAX`. If a window system blocks instead of returning an error, the thread blocks with it [inferred from `acquireNextImage()`, `presentImage()` and `runFrameThread()`].

## 6. Present modes, image count and the sync interval

`Presenter::setSyncInterval()` clamps the interval to 0 or 1, "We currently cannot support anything other than 1 natively anyway". The mode is chosen by `Presenter::pickPresentMode()`:

```cpp src=src/dxvk/dxvk_presenter.cpp
    Tristate tearFree = m_device->config().tearFree;

    if (!syncInterval) {
      if (tearFree != Tristate::True)
        desired[numDesired++] = VK_PRESENT_MODE_IMMEDIATE_KHR;
      desired[numDesired++] = VK_PRESENT_MODE_MAILBOX_KHR;
    } else {
      if (tearFree == Tristate::False)
        desired[numDesired++] = VK_PRESENT_MODE_FIFO_RELAXED_KHR;
    }
```

The first desired mode the surface supports wins, and otherwise the result is `VK_PRESENT_MODE_FIFO_KHR` ("Guaranteed to be available"):

| Interval | `dxvk.tearFree` = Auto (default) | True | False |
|---|---|---|---|
| 0 | IMMEDIATE, else MAILBOX, else FIFO | MAILBOX, else FIFO | IMMEDIATE, else MAILBOX, else FIFO |
| 1 or more | FIFO | FIFO | FIFO_RELAXED, else FIFO |

- **Tearing flags are ignored.** `DxgiFactory::CheckFeatureSupport()` always answers TRUE for `DXGI_FEATURE_PRESENT_ALLOW_TEARING`, and nothing under `src/` reads `DXGI_SWAP_CHAIN_FLAG_ALLOW_TEARING` or `DXGI_PRESENT_ALLOW_TEARING`. Only the interval and `dxvk.tearFree` decide whether frames can tear. dxvk.conf adds "Please do not report issues with this option."
- **Dynamic present modes.** `createSwapChain()` computes `m_dynamicModes` as the modes for interval 0 and interval 1. With swapchain_maintenance1, it creates the swap chain with both modes and switches per present ("Presenter: Changing present mode:"), with no re-creation (`85d52ccb` [log]). It clears the set when the surface does not report the two modes as compatible. Without the extension, the set is kept only when both picks are the same mode, so a change of interval recreates the swap chain.
- **Image count.** `Presenter::pickImageCount()` returns `minImageCount + 1`, capped at `maxImageCount` when that is non-zero. With swapchain_maintenance1, `minImageCount` is the maximum over the compatible modes. The application's `BufferCount` does not change the Vulkan image count. It caps the frame latency (section 7) and, for sequential swap effects, sets the number of D3D back buffers.
- **Fixed swap chain fields.** Usage is colour attachment and transfer destination, `preTransform` is identity, alpha is opaque, and `clipped` is true. Incremental present (dirty rectangles, `VK_KHR_incremental_present`, `2e65d208` [log]) is used only when `currentTransform` is `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`. It is skipped for the first present after a re-creation (`m_presentRepaint`) and when the acquire was not a clean `VK_SUCCESS`. On a rotated display, DXVK leaves the rotation to the compositor [inferred: no code sets another transform].
- **The log line to read.** Each creation prints "Presenter: Actual swapchain properties:" with Format, Color space, Present mode (and whether it is dynamic), Buffer size, Image count and Timing.

## 7. Frame latency, the brake on the app thread

- **D3D11.** `D3D11SwapChain::GetActualFrameLatency()` starts from the DXGI device's maximum latency: `D3D11DXGIDevice::SetMaximumFrameLatency()`, default `DefaultFrameLatency` 3 (`src/d3d11/d3d11_device.h`). For a swap chain with `DXGI_SWAP_CHAIN_FLAG_FRAME_LATENCY_WAITABLE_OBJECT` it starts from `DXGI_MAX_SWAP_CHAIN_BUFFERS` (16) instead, because "DXGI does not seem to implicitly synchronize waitable swap chains". It then caps the value by `dxgi.maxFrameLatency` (default 0, no cap) and by `BufferCount`.
- **D3D9.** `D3D9SwapChainEx::GetActualFrameLatency()` uses `GetFrameLatency()` (default 3, at most `MaxFrameLatency` 20), capped by `d3d9.maxFrameLatency` and by `BackBufferCount + 1`.
- **Mechanism.** `SyncFrameLatency()` waits on `m_frameLatencySignal` for `m_frameId - GetActualFrameLatency()`, then registers a callback that releases the waitable object's semaphore. Frame IDs start at 16 in D3D11 (`DXGI_MAX_SWAP_CHAIN_BUFFERS`) and at 20 in D3D9 (`MaxFrameLatency`), the largest latency each allows, so the subtraction never wraps [inferred].
- **`SetFrameLatency()` only ever raises the semaphore count.** "Some games relying on this behaviour will hang if we attempt to decrement the semaphore."
- **What it means for pacing.** The app may run up to the latency in frames ahead of the frame thread. The limiter sleeps in the frame thread, so this wait is what holds the game to the cap. `dxgi.maxFrameLatency = 1` (set for some games in `config.cpp`) shortens the queue and the input lag, at the cost of overlap between CPU and GPU [inferred].

## 8. Frame-rate limits at the pin

**Where a limit comes from.** Every source ends in `Presenter::setFrameRateLimit(frameRate, maxLatency)`. The second argument is unused at the pin.

| Source | Value | Where |
|---|---|---|
| `dxgi.maxFrameRate`, or `d3d9.maxFrameRate`; `dxvk.maxFrameRate` overrides both. Integer options, default 0 | n | `src/dxgi/dxgi_options.cpp`, `src/d3d9/d3d9_options.cpp` |
| Option 0 and a windowed interval above 1 | -refresh / interval; the refresh comes from `wsi::getCurrentDisplayMode()`, read only when the interval changes | `DxgiSwapChain::UpdateTargetFrameRate()` (`89ebabd8` [log], v2.5): "we want to avoid double-presenting" |
| Option 0, fullscreen, any interval of 1 or more | -refresh / interval, with the refresh of the mode `ChangeDisplayMode` set | same; `m_frameRateRefresh` |
| D3D9: option 0 and an interval above 1, or fullscreen (`m_monitor` set) | -`m_displayRefreshRate` / interval; a subordinate head of an adapter group gets 0 | `D3D9SwapChainEx::UpdateTargetFrameRate()` |
| The option set to -1 | the limit is never set from the interval | the `frameRate != -1.0` tests in both functions |
| Built-in game profiles | for example "-60" and "59" | `src/util/config/config.cpp` |

**The sign is ignored.** `setFrameRateLimit()` and `updateTimingMode()` use `std::abs`, so -30 and 30 give the same cap. The comment in `DxgiSwapChain::UpdateTargetFrameRate()` still says a negative number means "the limiter should only be engaged if the target frame rate is actually exceeded", and dxvk.conf still documents -n the same way. That behaviour lived in a refresh-rate heuristic that `e58459d8` [log] stopped calling and `e7162359` [log] deleted with `util_fps_limiter.cpp` (both 2 Nov 2026, in v3.2). The source wins: a negative value is a plain cap.

**How the wait works.** `updateTimingMode()` sets `frameIntervalNs = 1e9 / |limit|` and resets the reference frame. At present time, `computeFrameTargetTime()` gives frame N the target `reference + (N - reference ID) x interval` in both clocks, and `presentImage()` records the deadline `target + interval`. When a frame's feedback arrives after its deadline, `commitTimingFeedback()` makes that feedback (with present timing, the newest report) the new reference. A late frame therefore shifts the grid instead of triggering a burst of catch-up frames. The frame thread waits as follows:

```cpp src=src/dxvk/dxvk_presenter.cpp
      // If the frame is timed, wait for the calculated target time. This
      // intentionally does not line up with vblank in fixed refresh rate
      // scenarios and is done so that the application's render thread can
      // see consistent frame pacing.
      bool waited = frame.targetStage && waitUntilFrameTargetTime(frame);
```

- A timed frame (present timing active, section 9) sleeps until its target and skips present_wait (`f94ab2e6`, `76ecc487` [log]).
- Any other frame in FIFO or FIFO_RELAXED with `m_hasPresentWait` waits in `vkWaitForPresent2KHR` or `vkWaitForPresentKHR`, then commits the feedback, then sleeps until its target ("to deal with lower than native frame rate limits"). Every untimed frame takes that last sleep, in any present mode and with or without present_wait (`if (!waited)` in `runFrameThread()`). Without present_wait the feedback is simply the time the frame thread got to it.
- `waitUntilFrameTargetTime()` refuses waits over 500 ms ("Presenter: Target frame time is, N into the future, skipping wait.", `78cdf8f1` [log]).
- **Precision.** `Sleep::sleep()` sleeps through `NtDelayExecution` and busy-waits for the last `4 x granularity + duration / 6`. The granularity comes from `NtQueryTimerResolution` and `NtSetTimerResolution(max)`; DXVK logs "Setting timer interval to". It is 1 ms when ntdll is missing and 500 µs in native builds. If the query fails, the granularity stays zero: no busy-wait, and only the OS sleep's precision. The code says Wine's timer functions were stubs "as of 6.10" [lead: check the Wine in use]. The host clock is QPC on Windows builds and `CLOCK_MONOTONIC` on Linux (`src/util/util_time.h`).
- **Against the refresh rate.** Present timing is switched off when the limit is within half a frame per second of the refresh rate or above it ("catches small deltas between the refresh rates reported by win32 and the Vulkan driver"). The host-side grid stays in force, so a fullscreen game at interval 1 runs FIFO plus a sleep at its own refresh rate.
- **Against a compositor or an external limiter.** DXVK's grid is not tied to anyone's vblank, and dxvk.conf says "DO NOT USE THIS IF EXTERNAL LIMITERS ARE AVAILABLE". With two limiters the lower rate wins, and pacing is the worse of the two [inferred].
- **D3D9 intervals THREE and FOUR.** The D3D9 path passes the raw `PresentationInterval` to `UpdateTargetFrameRate()`. `D3DPRESENT_INTERVAL_THREE` and `D3DPRESENT_INTERVAL_FOUR` are the bit values 4 and 8 (`include/native/directx/d3d9caps.h`), and nothing converts them. So the limit comes out as a quarter and an eighth of the refresh rate, not a third and a quarter [inferred from `D3D9SwapChainEx::Present()`; not tested].

## 9. Present timing (`VK_EXT_present_timing`) and frame statistics

Present timing is new in v3.2: the work of May 2026 (`5913670e`, `4bc70a81`, `36febd43`, `04837ecf`, `eee6e5cb` [log]) first appears in tag v3.2.

- **When it is used.** It needs every one of the following. If any is missing, the limit falls back to the host grid of section 8.
  1. The device features (`DxvkDeviceCapabilities::disableUnusedFeatures()`, [09](09-vulkan-requirements-and-drivers.md)): `presentTiming`, present_id2 and `VK_KHR_calibrated_timestamps`, with `dxvk.enablePresentTiming` true (the default in `src/dxvk/dxvk_options.cpp`; dxvk.conf shows `# dxvk.enablePresentTiming = False` and says "Only works on VRR setups, not recommended otherwise": the source wins on the default).
  2. The surface capabilities `presentTimingSupported` and `presentId2Supported`, and a supported present stage. `createSwapChain()` tries FIRST_PIXEL_VISIBLE then FIRST_PIXEL_OUT when absolute times are supported, the reverse otherwise, then REQUEST_DEQUEUED. It logs "Presenter: Using present stage".
  3. Time domains and display timing: `updateTimingDomains()` and `updateDisplayTiming()`, which logs "Presenter: Reported refresh rate: …" or warns "Unable to determine display refresh rate".
  4. A successful calibration, and a frame-rate limit below the refresh rate.
- **Modes.** Absolute timing is preferred (`290c8039` [log]): the target time is in the present-stage-local domain, with `VK_PRESENT_TIMING_INFO_PRESENT_AT_NEAREST_REFRESH_CYCLE_BIT_EXT` unless the display is variable-refresh. Relative timing is used only when absolute is unsupported and either the display is variable-refresh or the interval is within 1 % of a multiple of the refresh interval. In the second case the interval is snapped to that multiple. The log says "Presenter: Relative timing enabled (X FPS)", "Absolute timing enabled", "Present timing disabled" or "Absolute timing not supported, disabling timing.".
- **Reports.** `vkSetSwapchainPresentTimingQueueSizeEXT` is set to `FrameQueueSize` (64). Reports are requested only in FIFO modes (`87d5a685` [log]), and not when 64 are outstanding ("Presenter: Report queue overflow", `31cc010d` [log]). `updatePresentTimingFeedback()` reads them with `vkGetPastPresentationTimingEXT` and re-reads display timing and time domains when their counters change. `translateTimestamp()` recalibrates when the last calibration is over a second old, because "Clock drift is a real issue on certain hardware configurations".
- **Calibration under Wine.** In `getCalibratedTimestamps()`, `env::isWineVulkan()` (is `winevulkan.dll` loaded?) enables a check. If the driver's QPC timestamp is further from DXVK's own QPC reading than twice the larger of the reported deviation and `MaxDeviation` (so at least 3 ms), DXVK warns once "Presenter: Got QPC delta of …, can't trust calibration?". Then (`ca53d543` [log]):

```cpp src=src/dxvk/dxvk_presenter.cpp
            bool isTrustedDriver = driver == VK_DRIVER_ID_INTEL_OPEN_SOURCE_MESA
                                || driver == VK_DRIVER_ID_MESA_RADV
                                || driver == VK_DRIVER_ID_MESA_LLVMPIPE
                                || driver == VK_DRIVER_ID_MESA_TURNIP
                                || driver == VK_DRIVER_ID_MESA_NVK
                                || driver == VK_DRIVER_ID_NVIDIA_PROPRIETARY;
```

  A trusted driver's timestamp is replaced by DXVK's own CPU time. Any other driver, Qualcomm's included, logs "Timestamp calibration inaccurate, skipping." and sets `m_calibrationFailed`. While the flag is set, `getCalibratedTimestamps()` fails at once and `updateTimingMode()` leaves present timing off, until the swap chain is destroyed: `destroySwapchain()` clears the flag and the next swap chain tries again. (A failure at the first calibration in `createSwapChain()` keeps timing off from the start; after a later failure, the mode chosen before stays until `updateTimingMode()` runs again [inferred from `updatePresentTimingFeedback()`].) `MaxDeviation` is 1,500,000 (the spec's unit is nanoseconds, so 1.5 ms), while its comment says "(150us)": one of the two is wrong.
- **Driver quirks.** If the environment has `ENABLE_GAMESCOPE_WSI=1`, the present fence counts as signalled only for non-negative results (`b128f9f4` [log]). On Nvidia's driver it counts as unsignalled after `VK_ERROR_PRESENT_TIMING_QUEUE_FULL_EXT` (`1c27dd44` [log]).
- **Frame statistics.** `D3D11SwapChain::GetFrameStatistics()` returns `queryPresentTiming()`: `PresentCount` is the frame ID minus 16 and `PresentQPCTime` is the feedback's host time (`7df3596e` [log]). Without present timing, that host time is when the frame thread finished present_wait, or simply reached the frame. `DxgiSwapChain::GetFrameStatistics()` warns once, "Frame statistics may be inaccurate". `DxgiOutput::WaitForVBlank()` sleeps until a computed vblank and warns that this is inaccurate.

## 10. Latency: Reflex only

- **The built-in latency sleep is gone.** `a248e216` [log] (2 Nov 2026, v3.2) deleted `dxvk_latency_builtin.cpp`, `dxvk_latency_reflex.cpp` and the options `dxvk.latencySleep` and `dxvk.latencyTolerance` (default 1000 µs). An older guide that sets them now changes nothing. What remains is the frame latency of section 7 and Nvidia Reflex.
- **Reflex.** `D3D11ReflexDevice` (`src/d3d11/d3d11_device.cpp`), which implements `ID3DLowLatencyDevice`, is enabled only when the device enabled `VK_NV_low_latency2`. `disableUnusedFeatures()` disables it on 32-bit builds and applies `dxvk.enableNvLowLatency2` (default Auto). The rework is `bf621af8`, `db9f494b`, `f214814e`, `4f1781c2` and `a1aca15b` [log].
  - The first sleep-mode call recreates the swap chain with `VkSwapchainLatencyCreateInfoNV`; a default mode before then is ignored. At acquire, `vkSetLatencySleepModeNV` gets the app's mode. With low-latency mode on, `minimumIntervalUs` becomes `max(app value, frameIntervalNs / 1000)`, which passes DXVK's own limit to the driver (`a1aca15b`).
  - `D3D11SwapChain::SetLatencyMarker()` defers `VK_LATENCY_MARKER_PRESENT_START_NV` into `m_nextLatencyFrameId`, because the present happens later on `dxvk-submit`. `presentImage()` then sets the start and end markers around `vkQueuePresentKHR`.
  - `latencySleep()` calls `vkLatencySleepNV` and waits on a timeline semaphore. It counts the sleeps and their total time for the HUD's `latency` item.

## 11. Window-system back ends (`src/wsi/`)

- **Selection by name.** `src/wsi/wsi_platform.cpp` compiles the back ends Win32, SDL3, SDL2, GLFW, XCB and Wayland. It takes the one whose name equals `DXVK_WSI_DRIVER`. A Windows build falls back to "Win32"; a native build throws "DXVK_WSI_DRIVER environment variable unset". A name with no match throws "Failed to initialize WSI.". The meson options are `native_sdl3`, `native_sdl2`, `native_glfw`, `native_xcb` and `native_wayland`. `aabbf004` [log] (v3.2) split the old external back end into xcb and Wayland and removed xlib.
- **Under Wine.** DXVK is a Windows DLL, so it uses the Win32 back end. Display modes come from `EnumDisplaySettingsW` with `ENUM_CURRENT_SETTINGS` (`Win32WsiDriver::getCurrentDisplayMode()`). The refresh rate that DXVK divides by is therefore whatever Wine reports for the window's monitor. Turning the Win32 surface into a host surface, and choosing which present modes and present extensions it offers, is Wine's and the host driver's business [inferred].
- **Native Wayland and XCB.** Both back ends' `getCurrentDisplayMode()` return a fixed 1920x1080 at 60 Hz ("TODO dummy"; `getWaylandMode()`, `getXcbMode()`), so on either a limit derived from the interval always assumes 60 Hz [inferred from `src/wsi/wayland/wsi_platform_wayland.cpp` and `src/wsi/xcb/wsi_platform_xcb.cpp`].

## 12. The HUD

`HudItemSet::HudItemSet()` reads `DXVK_HUD`, or `dxvk.hud` when the variable is empty. The value is a comma-separated list of item names and `name=value` options. `full` enables every item and `1` means `devinfo,fps`. `scale` is clamped to 0.25–4 and `opacity` to 0.1–1 (`Hud::Hud()`). Most items refresh every 500 ms (`UpdateInterval` 500,000 µs). The HUD is drawn inside the blit (section 4).

| Item | Shows | Where the number comes from |
|---|---|---|
| `version`, `devinfo`, `api` | DXVK version; GPU name, driver name and driver version; client API (added at position 1 by the front end) | `HudVersionItem`, `HudDeviceInfoItem`, `HudClientApiItem` |
| `fps` | Frames per second | `HudFpsItem::update()`: frame IDs over host time from `queryPresentTiming()`, the presenter's feedback (`884298dc` [log]). With present timing these are display reports; otherwise they are the frame thread's completion times |
| `frametimes` | A 420-point graph with min and max | `HudFrameTimeItem`: a GPU timestamp (`VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`) written in the present command list's init buffer each frame; `hud_frame_time_eval.comp` turns the intervals into milliseconds with `timestampPeriod`. It computes an average but prints only min and max |
| `latency` | Reflex latency and sleep time | `HudLatencyItem`: `queryLatencyStats()`; shown only once a Reflex sleep has happened |
| `submissions` | The most queue submissions in one frame, the most queue syncs in one frame and the longest sync, over the last 500 ms | `QueueSubmitCount`, `GpuSyncCount`, `GpuSyncTicks` |
| `drawcalls` | Per frame: draw calls (with merged draws added, in brackets), dispatches, render passes, barriers | `CmdDrawCalls`, `CmdDrawsMerged`, and others |
| `pipelines`, `compiler` | Pipeline and shader-library counts; "Compiling shaders..." with a percentage | `PipeCountGraphics`, `PipeCountLibrary`, `PipeTasksDone` |
| `descriptors` | Pools and sets, or heaps and their use, and the copy worker's load | `HudDescriptorStatsItem` |
| `memory`, `allocations` | Per heap: allocated, used, share of budget; per memory type: chunks | `HudMemoryStatsItem`, `HudMemoryDetailsItem`; D3D9 adds its own `memory` item (`HudTextureMemory`) and `swvp` |
| `cs` | CS chunks per frame, the worst CS sync, CS thread load | `CsChunkCount`, `CsSyncCount`, `CsIdleTicks` |
| `gpuload` | GPU busy share | `HudGpuLoadItem`: 100 % minus the time `dxvk-queue` waited with nothing in flight (`GpuIdleTicks`) |

**How to read frame times.** `frametimes` is the GPU's view of the frame cadence, not the display's: a steady graph proves that DXVK submitted evenly, not that the compositor showed the frames evenly. `gpuload` counts a submit thread blocked in acquire as idle GPU (section 3).

## 13. A 120 Hz phone panel under the Android compositor, at 30 or 40 fps [inferred]

Facts this section reasons from:
- The owner's DXVK in GameNative is 2.4.1-gplasync, not the pin [doc: `research/fps/04-gta-v-in-gamenative.md`].
- `DXVK_FRAME_RATE` is read only by 2.x; `dae35be7` [log] removed it before v3.0. It does not reach the game in GameNative 1.4.1 either: no screen sets its frame-rate key, and GameNative removes `DXVK_FRAME_RATE` before launch, a typed value included [doc: `research/gamenative/04-features-and-settings.md`, "DXVK's log"; `research/adreno-830/README.md`, section 4.2]. The cap is GameNative's FPS limiter, with `dxgi.maxFrameRate=30` in `DXVK_CONFIG` the fallback ([chain link 14](../../chain/14-dxvk.md), C14.5).
- A vsync'd DirectX 12 present test (vkd3d-proton, not DXVK) ran at 60 per second, which suggests a 60 Hz path with GameNative in front [F7: `kit/wine/results/2026-12-02-d3d12-probe-1.txt`, read in `kit/wine/ENHANCED.md`].
- Android 15 and later hold game apps at 60 Hz by default [doc], and the panel moved between about 30 and 120 Hz within one Banana Native session [F7] (both in `research/fps/04-gta-v-in-gamenative.md`).
- GameNative's own limiter, under Gamescope, gates the swap chain's acquire on the vblank grid [doc: `research/fps/05-frame-pacing-frame-generation-upscaling.md`].

What DXVK at the pin would do there:
- **`dxgi.maxFrameRate=30` in `DXVK_CONFIG`.** This gives the host grid of section 8. The frame thread sleeps after the present, and the game is held back one frame latency behind it. The presents are then about 33.3 ms apart, but each one reaches the compositor whenever rendering finishes. At 60 Hz composition, jitter across a vblank boundary shows as 16.7 ms and 50 ms frames. At 120 Hz the error is one 8.3 ms refresh. A cap of 40 cannot be even at 60 Hz: holds alternate between 16.7 and 33.3 ms.
- **Present timing is the only DXVK path that aligns presents with the display.** It needs `VK_EXT_present_timing` to come through Wine and GameNative's wrapper; none of this repository's logs shows that. On Qualcomm's driver, if the Wine calibration check above finds a QPC delta, timing is switched off, because that driver is not on the trusted list; Turnip is on it.
- **The game's VSync Half** (interval 2, windowed) is, at the pin, FIFO plus a limit of half the refresh rate Wine reports: 30 if Wine reports 60. In 2.4.1 it was two presents of each frame. The loop that did that was removed in `c678e8c8` [log] ("Also only present once regardless of sync interval", v2.5), and `89ebabd8` [log] replaced it with the limit.
- **An external limiter that gates acquire** blocks `dxvk-submit` inside `presentImage()` with the queue lock held. The game is then held back through the frame latency wait, and the next frame's command lists wait behind the present. This is consistent with the advice in `research/fps/04-gta-v-in-gamenative.md`: one limiter (GameNative's), and DXVK's frame rate at 0.
- **present_wait** decides whether the host grid is anchored near a vblank (section 8). The container sets `WRAPPER_DISABLE_PRESENT_WAIT=0` [F7: the probe file]; what the wrapper does with it was not read [lead].

What would verify each point:
- `DXVK_LOG_LEVEL=info` (the default level), with `DXVK_LOG_PATH` set to a readable folder. Then read the "Presenter: Actual swapchain properties" block (Present mode, Image count, Timing), "Reported refresh rate", "Enabling frame rate limiter", "Present timing disabled" or "Absolute timing enabled", and any "Got QPC delta" line.
- `DXVK_HUD=fps,frametimes` for DXVK's side, against `adb shell dumpsys SurfaceFlinger --latency` for the compositor's side.
- Every run cool and unplugged, as `research/STATE.md` requires.

## Invariants

- **I1.** At most one swap image is acquired and not yet presented: `acquireNextImage()` waits for `m_presentPending` to clear, and `presentImage()` clears it. Break it and two frames race for one image's semaphores, which shows as validation errors or a hang in acquire.
- **I2.** A frame is signalled only after both the frame thread (`m_lastCompleted`) and the queue thread (`m_lastSignaled`) are done with it (`signalFrame()`, `runFrameThread()`). Signal earlier and the front end may release resources the GPU still reads.
- **I3.** `SyncFrameLatency()` runs on every Present path except `DXGI_PRESENT_TEST`, failures included (`D3D11SwapChain::Present()`). Skip it on one more path and games that wait on the latency object deadlock.
- **I4.** Feedback is committed only for increasing frame IDs (`commitTimingFeedback()`). Otherwise an app that polls frame statistics moves the reference backwards, and the pacing grid jumps.
- **I5.** Present-timing data is attached only to FIFO-mode presents (`presentImage()`, `87d5a685`). Mailbox far above the refresh rate overflows the driver's report queue.
- **I6.** A changed frame-rate limit resets the reference (`updateTimingMode()`). Targets from an old interval would otherwise be "bogus timestamps".
- **I7.** A non-`VK_SUCCESS` present marks the swap chain dirty even when the frame was shown (`presentImage()`). Re-creation then happens at the next acquire, never inside present.

## Pitfalls

- **P1. The non-timing limiter re-anchored on every frame.** Before `99f11793` [log] ("Fix FPS limiter on non-timing path", body "Derp."), `updatePresentTimingFeedback()` committed every frame as the new reference, so the grid followed the last frame instead of holding a cadence. The fix resets it only for frames past their deadline. Test any limiter change with present timing disabled (`dxvk.enablePresentTiming = False`) as well as enabled.
- **P2. A dropped check made timed frames wait twice.** `86a2a2ed` [log] restored `!waited` before present_wait: "Not sure where we dropped this, but it was accidental."
- **P3. Using the swap chain's mode instead of the frame's.** `2b804afc` [log] checks `frame.mode`, because dynamic modes change per present. `0ac7e284` [log] reset the reference after non-FIFO presents (`firstValidFrameId`), but `e58459d8` [log] removed that again: at the pin nothing resets the reference when the mode leaves FIFO.
- **P4. Trusting the driver's timestamps.** `65883aa8` [log] ("time can just randomly be 0") and `ca53d543` [log] guard against broken reports and broken QPC calibration. Keep the `!time.time` test and the Wine calibration check.
- **P5. Fence signalling on failed presents varies by window system.** The gamescope (`b128f9f4`) and Nvidia (`1c27dd44`) exceptions exist because a fence wait on a fence that never signals hangs `waitForSwapchainFence()`.
- **P6. Reading dxvk.conf for `maxFrameRate`'s sign.** Negative values no longer mean "only if exceeded" (section 8).
- **P7. Dirty rectangles with scaling.** In `D3D11SwapChain::PresentImage()` the comment says dirty rectangles are dropped when "there is any scaling going on". Yet since `9c4ee211` the test is `dstRect.extent != srcRect.extent`, which forwards them *only* when scaling is active; `d4df4131` [log] had `==`. So incremental present is used only in the case the comment excludes [inferred; not tested].
- **P8. Expecting `DXVK_FRAME_RATE`, `dxvk.latencySleep` or VSync Half's double present.** All three are gone at the pin (`dae35be7`, `a248e216`, `c678e8c8` [log]).

## How to change it

- **A pacing change.** Edit `Presenter::presentImage()` (target, deadline), `runFrameThread()` (the waits) and `updatePresentTimingFeedback()` (the reference), together. Exemplar: `e58459d8` [log], "Always wait for frame target time in host domain", which unified the waits and removed the old limiter's call. Check it on FIFO with and without present timing, and on MAILBOX, with `DXVK_HUD=fps,frametimes` and the log lines of section 13.
- **A new present extension.** Add the feature to `getFeatureList()` and its dependencies to `disableUnusedFeatures()` ([09](09-vulkan-requirements-and-drivers.md)). Query the surface capability in `createSwapChain()`, chain the structure in `presentImage()`, and log the outcome in "Actual swapchain properties". Exemplars: `39863aba` [log] (present_wait2 and present_id2) and `50e4f92a` [log] (the KHR swapchain_maintenance1).
- **A driver or window-system workaround.** Add a member set in the `Presenter` constructor with a comment naming the bug, as `m_hasNvidiaFenceSignalBug` does (`1c27dd44` [log]). Follow the project's rules first: a reproducer, then a bisect, then a short commit message about why ([00-ai-rules](../00-ai-rules.md#dxvk)).
- **A HUD item.** Subclass `HudItem` in `src/dxvk/hud/dxvk_hud_item.h`, register it in `Hud::Hud()`, read counters through `getStatCounters()`. Exemplar: `4b0df68b` [log] ("Reimplement latency HUD item").

## How to check

- Logs, at the default info level: "Presenter: Actual swapchain properties", "Presenter: Changing present mode", "Presenter: Got <result>, recreating swapchain", "Presenter: Enabling frame rate limiter (X FPS)", "Presenter: Present timing disabled", "Presenter: Absolute timing enabled (X FPS)", "Presenter: Reported refresh rate", "Setting timer interval to".
- Turn present timing off to isolate it: `DXVK_CONFIG="dxvk.enablePresentTiming = False"`.
- Change one thing at a time: the present mode with `dxvk.tearFree`, the cap with `dxgi.maxFrameRate`, the queue depth with `dxgi.maxFrameLatency`.
- HUD: `DXVK_HUD=fps,frametimes,gpuload,submissions`.
- Testing and debugging in general are in [10](10-config-debugging-testing.md). The tree has no test directory at the pin (`git ls-files` lists none), so a presenter change is checked by running games, not by unit tests.

## In flux at the pin

- Present timing landed in v3.2 and was fixed throughout October and November 2026: `053666307a02`, `65883aa8`, `31cc010d`, `87d5a685`, `0b8460fb` (non-QPC host domains), `0ac7e284`, `2b804afc`, `e58459d8`, `24ab05c2`, `99f11793`, `86a2a2ed` [log]. Expect more; re-read `runFrameThread()` before relying on it.
- Reflex was rebuilt on the presenter on 2–4 Nov 2026 (section 10). The old latency trackers were removed on 2 Nov.
- The HUD's buffers moved to device-local memory in `e9524e7b` [log] (24 Nov 2026).

## Terms

- **Frame latency:** how many frames the app may present before waiting for an earlier frame's signal.
- **Frame thread:** `dxvk-frame`, the thread in `Presenter::runFrameThread()` that waits, collects feedback and completes frames.
- **Present timing:** `VK_EXT_present_timing`: target present times and reports of when frames reached a present stage.
- **Reference frame:** the frame whose feedback anchors the target-time grid, replaced when a frame misses its deadline.
- **Target time, deadline:** frame N's planned present time on the grid, and that time plus one interval.
- **Host grid:** the target times in the host clock (QPC under Windows builds), used for the frame thread's sleep.
- **Dynamic present modes:** switching between the interval-0 and interval-1 modes per present, without re-creation (swapchain_maintenance1).
- **Composition:** blending the HUD and cursor inside the blit shader, used when they cannot be drawn straight into the swap image.

## Not covered

- The D3D11 incremental-present composition path (`CompositeIncrementalPresent()`), DXGI's display-mode and monitor code, and D3D9's GDI fallback: these belong to [06](06-d3d11-and-dxgi.md) and [07](07-d3d9-and-d3d8.md).
- Wine's surface code, GameNative's wrapper and Gamescope: not in this tree. What they offer the presenter has to be read from DXVK's log.
- The bodies of `translateTimestamp()` and `updateTimingDomains()` were read only for their contract, not line by line.
- dxvk-nvapi, which calls the Reflex interface from outside this tree.

<!-- anchors-ignore: DXVK_FRAME_RATE latencyTolerance util_fps_limiter.cpp dxvk_latency_builtin.cpp dxvk_latency_reflex.cpp WRAPPER_DISABLE_PRESENT_WAIT SurfaceFlinger firstValidFrameId | removed from DXVK before the pin (named from git history), a GameNative container variable printed in this repository's probe file, or an Android service -->


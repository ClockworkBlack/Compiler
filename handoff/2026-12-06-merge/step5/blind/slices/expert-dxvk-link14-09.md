# expert/dxvk, link 14: DXVK's frame-rate limiter, present timing, HUD and the device gate at the pin

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VMD12 | DXVK `a248e216` ("Remove latency trackers", 2 Nov 2026, v3.2) removed the built-in latency sleep and the options `dxvk.latencySleep` and `dxvk.latencyTolerance`; what remains is the frame latency and Nvidia Reflex, enabled only with VK_NV_low_latency2 on 64-bit builds (`dxvk.enableNvLowLatency2`, default Auto). No Adreno driver has VK_NV_low_latency2. (Labels: [doc]; the Adreno clause [inferred].) | [doc] | src | [expert/dxvk/08](../../../../../expert/dxvk/08-presentation-and-frame-pacing.md), section 10 | link 14; a latency-sleep tip from an older guide does nothing on 3.2+ and nothing on the phone |
| VMD18 | The game's VSync Half (interval 2, windowed) is, from DXVK 2.5, FIFO plus a limit of half the refresh rate Wine reports; in 2.5.1 DXVK presented each frame twice. `c678e8c8` ("Remove additional swap chain context", v2.5) removed the double present and `89ebabd8` (v2.5) added the limit. | [doc] | src | [expert/dxvk/08](../../../../../expert/dxvk/08-presentation-and-frame-pacing.md), section 13 | link 14; refines L7.21 (true for GameNative's 2.4.1-gplasync, not for the 2.7.1-1, 3.1.1 or 3.2 arms of C14.4) |
| VMD13 | DXVK picks its window-system back end by `DXVK_WSI_DRIVER` (`src/wsi/wsi_platform.cpp`); a Windows build, as under Wine, falls back to "Win32". The native Wayland and XCB back ends return a fixed 1920x1080 at 60 Hz for the current mode ("TODO dummy"), so a native build's interval-derived limit assumes 60 Hz. | [doc] | src | [expert/dxvk/08](../../../../../expert/dxvk/08-presentation-and-frame-pacing.md), section 11 | link 14; GameNative's DXVK (a Windows DLL) uses Win32: Wine's reported refresh is what counts (VMD4) |

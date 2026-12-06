# research/vulkan, link 10: present timing, present modes and GL on Vulkan

> **Slice:** `research-vulkan-link10` · **Prefix:** `ZH` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 9 of 11 data lines

> **Folded into the chain on 6 Dec 2026:** ZHD1 is chain D25.57, ZHD2 and ZHD4 D25.58, ZHD3 D25.60, ZHD5 D25.59, ZHD6 D25.61 and D25.62, ZHD7 D25.63, ZHD8 D25.65, ZHD9 D25.66, ZHD10 D25.67, ZHD11 D25.64, ZHL1 L25.4, ZHO1 O25.3. Every commit and line number was re-read in the pinned Mesa and DXVK trees.

The chain already holds the verdict (C14.6, C11.9): DXVK's present timing does not reach this phone on Android 16 with VSync off. Read again in the pinned trees, DXVK 3.2 attaches timing only in FIFO modes and prints a "Timing:" line in its swap-chain log, and Turnip offers `VK_EXT_present_timing` only when it has calibrated timestamps; both give a run-time check the chain lacks. Mesa's history confirms the report's dates: six drivers enabled present timing for 26.1, and X11 followed in 26.2.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The short version | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), "The short version" | ZHD1, ZHD4, ZHD6, ZHD7 | D14.28, D11.28, D11.29, C14.6, C11.9, D18.30 |
| 2. Present modes in 2026 | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 2 | ZHD5 | D14.27, D11.28, D11.29 |
| 9. What it means for the Fold 7 | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 9 | ZHD3, ZHL1, ZHO1 | C14.6, C11.9, D7.33, D18.30, B18.9, L11.13 |
| 5. OpenGL on Vulkan | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 5 | ZHD8, ZHD9, ZHD10 | D10.37 (the ANGLE developer option) |
| Presentation | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Presentation" | ZHD1, ZHD2, ZHD11 | P-03, P-04 and P-05: D12.55, D11.29, D14.28 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZHD1 | `VK_EXT_present_timing` entered Mesa's Vulkan headers with commit ac37885fc8, "vulkan: update spec to 1.4.335" (3 Dec 2025); at Mesa main (d6cc2dc, header version 368) its spec version is 3. | [doc] | src | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Presentation" | link 10 and link 11; confirms the ledger's P-01 date behind D14.28 |
| ZHD2 | Mesa commits that enable present timing, all first in the 26.1 branch point: RADV 42f021fc29 (1 Dec 2025); Turnip 846390f259, ANV 22bd72aa58, NVK 9ec097c837 and Honeykrisp aa2f474f3c (10 Dec 2025); panvk cb22d413ba (9 Jan 2026). hasvk followed in 26.2 (7c35de699d, 20 Jun 2026). | [doc] | src | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Presentation" | link 12; confirms P-02 and the "since Mesa 26.1" of D12.55 |
| ZHD3 | Turnip at Mesa main (d6cc2dc) sets `.EXT_present_timing = has_calibrated_timestamps` (`tu_device.cc` line 385), where `has_calibrated_timestamps` is `has_persistent_counter && has_gpu_timestamp` (line 222); the same flag gates `KHR_`/`EXT_calibrated_timestamps`. | [doc] | src | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 9 | link 12 and link 11; pairs with D11.29 (Android 17's loader adds present timing only if the driver has calibrated timestamps): on the Fold 7, Turnip would pass that test only if its Adreno 830 entry has the persistent counter; whether GameNative's Turnip does is ZHO1 |
| ZHD4 | Mesa's X11 window-system code got present timing with 1546dabd4a, "wsi/x11: Implement main body of present timing", and c3e3e758dc, "wsi/x11: Add Xwl support for present timing" (both 19 Feb 2026), first in the 26.2 branch point; the common no-op support for the other back ends is 9f32fc6d3c (1 Dec 2025, 26.1). | [doc] | src | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), "The short version" | link 10; confirms "X11 from 26.2"; none of these back ends runs on Android, where the loader owns the swap chain (D11.28, D11.29) |
| ZHD5 | Mesa header imports: `VK_EXT_present_mode_fifo_latest_ready` with fcaf0f2590 (29 Nov 2024, "update to 302 headers"); `VK_KHR_present_mode_fifo_latest_ready` with c74ad9f142 (8 Aug 2025, 1.4.325); `VK_KHR_present_id2` and `VK_KHR_present_wait2` with 9c0ff88e8d (1 Apr 2025, 1.4.317). | [doc] | src | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 2 | link 10 and link 11; consistent with the section's October 2024 and July 2025 spec dates (Mesa imports after the spec); adds nothing for Android 16, whose loader has none of them (D11.28) |
| ZHD6 | DXVK master (736e80b) and v3.2 (1011dd97, dated 26 Nov 2026): present-timing info is attached to a present only when `isFifoMode && m_timingMode.presentStage` (`dxvk_presenter.cpp` line 235); a present stage is chosen only if the surface reports both `presentTimingSupported` and `presentId2Supported` (line 832). The swap-chain log prints "Timing: yes (absolute, relative)", "yes (absolute)", "yes (relative)" or "no", then "Presenter: Using present stage …" when one is used. | [doc] | src | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), "The short version" | link 14; refines D14.28 ("needs VSync on") with the code line, and gives ZHO1 the log line to read on the phone |
| ZHD7 | DXVK option `dxvk.enablePresentTiming` (default true; `dxvk_options.cpp` line 18, commented in `dxvk.conf` line 511), added by 1e299d06 "[dxvk] Add config to disable present timing features" (2 Sep 2026) and contained in v3.2; when false, `dxvk_device_info.cpp` lines 622–624 clear the present-timing feature. The same file turns `present_id2` off on NVIDIA drivers before 595. | [doc] | src | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), "The short version" | link 14; adds to D14.28: a switch to rule present timing out in an A/B once a phone exposes it; no effect on Android 16 |
| ZHD8 | `VK_EXT_primitive_restart_index` (spec version 1) entered Mesa's headers with eff4c00112, "vulkan: update spec to 1.4.348" (3 Apr 2026). | [doc] | src | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 5 | link 10; confirms the section's "April 2026"; the .39 driver (Vulkan 1.3 base, D11.24) is not shown to have it |
| ZHD9 | The DirectX 12 probe's environment block on the Fold 7 lists `GALLIUM_DRIVER=zink`, `MESA_NO_ERROR=1` and `mesa_glthread=true` (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`, lines 14–16): the container's OpenGL is Zink on Vulkan. | [F7] | repo | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 5 | link 10 and link 16; no chain line names Zink; it matters only for OpenGL games or launchers in GameNative, not for GTA V's Direct3D |
| ZHD10 | ANGLE implements OpenGL ES 3.2 on Vulkan; Android 16 requires newer devices to use it for some apps and Android 17 for most; Android 17 lets an app ask for it with the manifest property `com.android.graphics.driver.prefer_angle`. | [doc] | report | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 5 | link 10; adds to D10.37 and S10.10 (leave the developer option alone): the app-side route needs Android 17, so nothing changes on this phone now |
| ZHD11 | vkd3d-proton 3.0.1 (6 May 2026) uses present timing for SyncInterval above 1. | [doc] | report | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Presentation" | link 15; for GTA V Enhanced it would need VSync at half rate and a loader that offers present timing, neither of which the Fold 7's set-up has (C14.6's reasons apply to vkd3d-proton too) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| ZHL1 | On the Fold 7 present timing is shut off at three points, any one of which is enough: Android 16's loader does not list it, DXVK attaches it only in FIFO (VSync on) while the project keeps VSync off, and Turnip offers it only with calibrated timestamps. DXVK's "Timing:" log line shows the outcome on a real run without any change to the settings. | ZHD3, ZHD6, D11.28, D11.29, D14.28 | link 14 and link 11; holds C14.6 and C11.9 with code-level grounds; turns the [lead] on GameNative's window system into a log check |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| ZHO1 | What DXVK reports for the swap chain on the Fold 7: the "Present mode" and "Timing:" lines | Read the `Presenter: Actual swapchain properties` block of a DXVK log (`DXVK_LOG_LEVEL=info`) from the next GTA V or D3D11 run in GameNative | Any GameNative run that reaches a DXVK swap chain; no setting change | Whether present timing is absent in practice (expected "no", holding C14.6), and which present mode GameNative's path gives DXVK (D14.27's open question about the Wrapper) |

## Corrections found

None.

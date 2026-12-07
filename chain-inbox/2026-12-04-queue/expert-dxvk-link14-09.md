# expert/dxvk, link 14: DXVK's frame-rate limiter, present timing, HUD and the device gate at the pin

> **Slice:** `expert-dxvk-link14-09` · **Prefix:** `VM` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines (as staged: 24 of 30)

These sections add how DXVK's limiter actually waits (a host-clock grid, not vblank), when present timing engages, the HUD's sources, the window-system back ends and the full per-version history of DXVK's required features and driver policy. The main correction: at DXVK 3.2 and later the sign of `dxgi.maxFrameRate` is ignored (a negative value is a plain cap), so D14.26's "-n only while the game runs clearly faster" holds only up to 3.1.1. Second: the game's VSync Half is two presents per frame in GameNative's 2.4.1-gplasync but, from DXVK 2.5, FIFO plus a limiter at half of Wine's reported refresh rate, so L7.21's "presents each frame twice" is version-bound.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Frame-rate limits at the pin | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 8 | VMD1, VMD2, VMD3, VMD4, VMD5, VMD6, VMD7 | D14.26, S14.3 |
| 9. Present timing (VK_EXT_present_timing) and frame statistics | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 9 | VMD8, VMD9, VMD10, VMD11 | D14.28, S14.9 |
| 10. Latency: Reflex only | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 10 | VMD12 | — |
| 11. Window-system back ends (src/wsi/) | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 11 | VMD13, VMD14 | — |
| 12. The HUD | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 12 | VMD15, VMD16 | D14.36, S14.2 |
| 13. A 120 Hz phone panel under the Android compositor, at 30 or 40 fps [inferred] | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 13 | VMD17, VMD18 | L7.21, L14.11, L14.13, D17.42 |
| Invariants | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "Invariants" | nothing new: presenter-internal rules (one acquired image, frame signalled after both threads, feedback only for rising frame IDs) that matter to someone editing `dxvk_presenter.cpp`, not to a run on the phone | — |
| Pitfalls | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "Pitfalls" | VMD19 | — |
| How to change it | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "How to change it" | nothing new: edit recipes for the presenter with exemplar commits; no fact about the phone | — |
| How to check | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "How to check" | VMD20 | D14.32 |
| In flux at the pin | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "In flux at the pin" | VMD21 | — |
| Terms | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "Not covered" | nothing new: Wine's surface code, GameNative's wrapper and Gamescope were not read (already the chain's lead in D14.27) | D14.27 |
| 1. The model in one screen | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 1 | VMD22 | D14.1, D14.4, D14.5 |
| 2. Map | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 2 | nothing new: file map of `src/dxvk/dxvk_device_info.cpp` and its neighbours | — |
| 4. Hard requirements at the pin | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 4 | VMD23, VMD24, VMD25 | D14.1, D14.2 |
| The profile file disagrees with the code | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "The profile file disagrees with the code" | VMD26 | — |
| Extensions | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Extensions" | VMD27, VMD28 | D14.4, D14.7, D14.9, D14.10, D14.11, D14.13, D14.37 |
| Core features that are optional | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Core features that are optional" | VMD29 | D14.10, L14.18 |
| In the policy (disableUnusedFeatures) | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "In the policy (disableUnusedFeatures)" | VMD30 | D14.4, D14.7 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VMD14 | `aabbf004` (DXVK v3.2) split the native external back end into XCB and Wayland and removed xlib; meson options `native_sdl3`, `native_sdl2`, `native_glfw`, `native_xcb`, `native_wayland`. | [doc] | report | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 11 | link 14; native builds only; no effect on GameNative |
| VMD22 | DXVK identifies a driver by `VkPhysicalDeviceVulkan12Properties::driverID`, not the PCI vendor; nearly every workaround is `DxvkAdapter::matchesDriver(driver, minVer, maxVer)` with the minimum inclusive and the maximum exclusive (`src/dxvk/dxvk_adapter.cpp`). Device creation re-queries capabilities and, if `vkCreateDevice` fails, retries once in "safe mode", which only drops the NVX (CUDA interop) extensions. | [doc] | report | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 1 | link 14; refines D14.4; a Qualcomm driver that fails device creation on an advertised feature gets no second chance unless that feature is NVX |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VML1 | The game's VSync setting does not mean the same thing across C14.4's arms: on 2.4.1-gplasync VSync Half presents each frame twice, on 2.7.1-1, 3.1.1 and 3.2 it is FIFO plus DXVK's own limiter at half of Wine's reported refresh. Keeping the game's VSync off (C7.3) keeps the arms comparable; a VSync Half run on 2.5+ will log "Enabling frame rate limiter" with no DXVK_CONFIG at all. | VMD3, VMD4, VMD18, L7.21, C7.3, C14.4 | link 14; refines L7.21 |
| VML2 | S14.3's `dxgi.maxFrameRate=30` behaves the same in every version (positive), but a negative value means "only if exceeded" up to 3.1.1 and a plain cap from 3.2; any snippet with a negative cap must name its DXVK version. | VMD1, VMD2, D14.26, S14.3 | link 14; corrects D14.26 for 3.2+ |
| VML3 | DXVK's own cap is a host-clock grid not tied to vblank, so on a 60 Hz composition path its 30 fps holds can show as 16.7/50 ms frames; GameNative's limiter, which gates acquire on the vblank grid, is the better primary cap, and running both lets the lower one win with the worse pacing. This supports C14.5 and B14.4's single-limiter arms. | VMD5, VMD17, C14.5, B14.4 | link 14 |
| VML4 | Present timing is out of reach on Qualcomm's driver twice over: Android 16 lacks the extension (D14.28) and, under Wine, DXVK distrusts any non-listed driver's calibration on a QPC mismatch. On Turnip it would still need VSync on and a limit below the refresh rate. C14.6 stands. | VMD8, VMD9, D14.28, C14.6 | link 14 |
| VML5 | DXVK_HUD's `frametimes` cannot judge pacing on the phone (GPU timestamps, not display), and `gpuload` reads low when GameNative's limiter blocks acquire; f7 bench's late-frame verdict or SurfaceFlinger latency stays the judge, the HUD only a DXVK-side view. | VMD16, D14.36, S14.2 | link 14; refines D14.36's CPU-bound reading |
| VML6 | A first DXVK 2.7+ or 3.x run on either Adreno driver can fail at the gate where 2.4.1-gplasync passed, on maintenance5/6, depthClipEnable or load_store_op_none; the info log's "Skipping:" line (2.7+) names it. Other phones' lists show all four for Qualcomm's driver (D14.3), so a refusal is unlikely but must be read, not assumed. | VMD23, VMD24, D14.3, L14.2 | link 14; refines L14.2 and O14.1 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VMO1 | The sleep granularity DXVK gets under F7 Wine (whether Wine's `NtQueryTimerResolution` still fails or returns a value), which sets how precise DXVK's limiter is | One info-level DXVK run with S14.1: look for "Setting timer interval to" (absent means the query failed and only the OS sleep's precision applies) | phone, a Direct3D 11 program on DXVK 2.5+ (O14.2's run) | Whether B14.4's DXVK arm can be even at all |
| VMO2 | The refresh rate Wine reports for GameNative's window (`EnumDisplaySettingsW`), which sets VSync Half's limit on DXVK 2.5+ | An info-level run on a 2.5+ DXVK with the game's VSync Half: read "Enabling frame rate limiter (X FPS)" | phone, a 2.5+ DXVK arm running a Direct3D 11 game | Whether VSync Half gives 30 on 2.5+ arms (VML1) |
| VMO3 | Turnip V30's `maxMultiDrawCount` (DXVK uses multi-draw only at 256 or more; upstream Turnip at the Mesa pin d6cc2dc reports 2048 in `src/freedreno/vulkan/tu_device.cc`, but V30 is a fork) | A Vulkan capability report of V30 (O14.1's report) | phone or FauxVkDB | Whether Turnip's multi-draw advantage in L14.3 is real on the phone's build |

## Corrections found

- **expert/dxvk/09, "Extensions"** says that without VK_EXT_memory_budget "`dxvk.maxMemoryBudget` still caps device-local heaps". At the source the option's only reader, `DxvkMemoryAllocator::updateMemoryHeapBudgets()`, returns at once when the device lacks the extension, so the option does nothing there (expert/dxvk/11, section 10, has it right). Staged as VMD28.
- **Chain D14.26** says a negative DXVK frame-rate value "caps only while the game runs clearly faster". At DXVK 3.2 and later the sign is ignored: `setFrameRateLimit()` and `updateTimingMode()` use `std::abs`, and `e7162359` deleted `util_fps_limiter.cpp`, the heuristic (`src/dxvk/dxvk_presenter.cpp` at 736e80b). D14.26 holds for 2.x through 3.1.1. Staged as VMD1; the chain line is older for 3.2.
- **Chain L7.21** says "VSync Half presents each frame twice". True for GameNative's 2.4.1-gplasync only; from DXVK 2.5 (`c678e8c8`, `89ebabd8`) it is one present per frame plus a limiter at half of Wine's reported refresh. Staged as VMD18.
- **expert/dxvk/08, section 13** says "The container's DXVK frame-rate field works through `DXVK_FRAME_RATE`". The chain's D17.42 and L14.13 (GameNative 1.4.1 read in code) say no screen sets the frame-rate key and GameNative removes `DXVK_FRAME_RATE` before launch. The section is older; the chain lines stand (not restaged).
- **expert/dxvk/08, section 11** says only native Wayland returns a dummy 1920x1080 at 60 Hz; the XCB back end does the same (`src/wsi/xcb/wsi_platform_xcb.cpp`, "TODO dummy"). Staged in VMD13.

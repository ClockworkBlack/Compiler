# expert/dxvk, link 14: DXVK's Direct3D 9 locking, formats and options, and the path of one presented frame

> **Slice:** `expert-dxvk-link14-08` · **Prefix:** `VL` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 8 data lines (as staged: 14 of 19)

These sections give the chain DXVK's Direct3D 9 buffer and texture locking, its format table and options, and the presentation path from `Present` to the display, which every Direct3D 10, 11 and 9 game on the phone goes through. The most important finding for pacing is that the app thread can wait in three places, not only the frame-latency wait of D14.26: the acquire wait for the previous present, the 32-command-buffer queue cap when `dxvk-submit` is held up in an acquire, and the latency wait itself; a slow acquire shows in the HUD as a GPU stall. For the phone, DXVK always asks for an identity transform, and Mesa's X11 window-system code reports identity too, so rotation is left to whatever composites the X server's picture [inferred].

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Buffers and the draw paths | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 7 | VLD1 | — |
| 8. Textures, surfaces and locking | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 8 | VLD2 | — |
| 9. Formats, conversion and the special depth formats | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 9 | VLD3 | — |
| 11. State blocks, queries and presentation objects | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 11 | VLD4 | — |
| 12. Direct3D 8 on top of D3D9 | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 12 | VLD5 | — |
| 13. Options | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 13 | VLD6 | — |
| Invariants | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "Invariants" | nothing new: rules for DXVK developers (constant-buffer streams, command types, reported vendor, losable-resource counter) | — |
| Pitfalls | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "Pitfalls" | VLD7 | — |
| How to change it | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "How to change it" | nothing new: steps and exemplar commits for DXVK developers | — |
| How to check | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "How to check" | VLD8 | D14.32 |
| In flux at the pin | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "In flux at the pin" | its 3.0 commits are in VKD20 and VKD21 of `expert-dxvk-link14-07`; the D3D8 batcher's removal is VLD5 | — |
| Terms | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "Terms" | nothing new: a glossary | — |
| Not covered | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "Not covered" | VLO1 (whether GameNative ships a 32-bit DXVK `d3d9.dll`) | — |
| 1. The model in one screen | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 1 | VLD9 | D14.26 |
| 2. Map | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 2 | nothing new: a file index of the presentation code | — |
| 3. The path of one D3D11 frame | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 3 | VLD10, VLD11 | — |
| 4. The blit: scaling, colour space, HDR, gamma, cursor and HUD | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "The blit: scaling, colour space, HDR, gamma, cursor and HUD" | VLD12, VLD13 | — |
| 5. Surface and swap chain: creation, re-creation, loss | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 5 | VLD14 | — |
| 6. Present modes, image count and the sync interval | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), section 6 | VLD15, VLD16, VLD17 | D14.27, S14.7 |
| 7. Frame latency, the brake on the app thread | [expert/dxvk/08](../../expert/dxvk/08-presentation-and-frame-pacing.md), "Frame latency, the brake on the app thread" | VLD18, VLD19 | D14.26, S14.7 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VLD1 | DXVK's Direct3D 9 staging throttle (`ThrottleAllocation()`): 30 MiB per submission (10 MiB in a 32-bit process) asks for a flush; above three times that (90 MiB) it forces `ExecuteFlush()`, since d7ac2580 (3 Sep 2026, first in 3.1.1; before it the throttle could wait forever when the flush was declined). | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 7 | link 14; Direct3D 9's counterpart of VKD3 of `expert-dxvk-link14-07`, with its own figures |
| VLD2 | DXVK's Direct3D 9 32-bit address-space saver: in a 32-bit `d3d9.dll` only (`DXVK_USE_UNMAPPABLE_MEMORY`, defined for `_WIN32 && !_WIN64`), texture data lives in file mappings unmapped least-recently-used past `d3d9.textureMemory` (default 100 MiB); the shared helper came in 0819d1dd and the old D3D9-only code went in d117019f (3 and 4 Jul 2026, first in 3.0.1); since 3a71f3cc (first in 3.2) map data lives in buffers from creation. `LockImage()` always clears `D3DLOCK_DONOTWAIT`. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 8 | link 14; matters only for a 32-bit Direct3D 9 game, and only if GameNative puts a 32-bit DXVK `d3d9.dll` in the container (VLO1) |
| VLD3 | DXVK's Direct3D 9 `RESZ` depth-resolve hack is offered only when the reported vendor is AMD (`CheckDeviceFormat`, `isAmd` from the reported vendor ID), so on an Adreno, reported as AMD (VKD18 of `expert-dxvk-link14-07`), it is offered; NVIDIA's `ATOC` hack is not. YUV and bump-map formats are converted by compute shaders on upload; `D24S8` and the sampled depth formats fall back to `D32_SFLOAT_S8_UINT` when the device lacks D24 as attachment and sampled image. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 9 | link 14; a Direct3D 9 game on the phone takes AMD's paths |
| VLD4 | DXVK's Direct3D 9 `End()` on an event query flushes at once when it is stalling and gives a strong flush hint otherwise; any other stalling query gives a weak hint. Device loss on focus loss is emulated only with `d3d9.deviceLossOnFocusLoss` (10 profiles, GTA IV among them) and never for D3D9Ex. Adapter-group devices are new in be844abf (3 Nov 2026, first in 3.2). | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 11 | link 14; context for a Direct3D 9 game that loses its device when the GameNative window loses focus |
| VLD5 | DXVK's Direct3D 8 runs on its Direct3D 9 (`D3D8Interface` calls `Direct3DCreate9()` and fails if `d3d9.dll` is not DXVK's); the D3D8 draw batcher and its `d3d8.batching` option were removed in 2fd91e36 (30 Nov 2026), after the pin's last tag, so 3.2 still has them. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 12 | link 14; a Direct3D 8 game needs DXVK's `d3d9.dll` in the container too |
| VLD6 | DXVK's Direct3D 9 options at the pin (`D3D9Options`): `d3d9.cachedWriteOnlyBuffers` is the most used per-game option (22 profiles); `d3d9.floatEmulation` auto gives Turnip `Enabled`, not `Strict`; `d3d9.deviceLocalConstantBuffers` Auto means discrete GPUs only, so not the phone; `d3d9.maxFrameLatency` and `d3d9.maxFrameRate` default 0. | [doc] | report | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 13 | link 14; the profile count checked at src (22); the floatEmulation slip is VID14 of `expert-dxvk-link14-05` |
| VLD7 | `ProcessVertices()` returns success with nothing written when `vertexPipelineStoresAndAtomics` is missing, logging once 'D3D9DeviceEx::ProcessVertices: SWVP emu unsupported (vertexPipelineStoresAndAtomics)'. Turnip at the Mesa pin sets `vertexPipelineStoresAndAtomics` true and `geometryShader` on every chip but A702 (`tu_device.cc`), so on upstream Turnip the geometry-shader path runs. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "Pitfalls" | link 14; for the phone's Turnip fork through the Wrapper unread (a `d3d9.log` without that line settles it) |
| VLD8 | DXVK's Direct3D 9 log lines to read: 'D3D9: Hiding actual GPU, reporting', 'Detected nonclassical vendor ID', the depth-format fallback lines, 'Device lost', 'Device not reset', 'Device reset failed due to pending losable resources', 'SWVP emu unsupported', 'Reading back format … is not supported'. | [doc] | report | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), "How to check" | link 14; the Direct3D 9 counterpart of D14.32's list |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VLL1 | GTA V's game thread on the phone can be held in three DXVK places per frame: the acquire wait for the previous present (VLD10), the CS thread's 32-buffer cap when submission is held up by an acquire (VLD11), and the frame-latency wait that enforces the cap (VLD18). Only the last is the limiter; uneven frames at a steady average with the HUD showing GPU stalls point first at presentation, not the Adreno. | VLD10, VLD11, VLD18, D14.26 | link 14; adds to O14.2 and L14.11 |
| VLL2 | With GTA V's two-buffer swap chain, if it has one, DXVK's queue is at most 2 frames, not 3; `dxgi.maxFrameLatency = 1` (S14.7) would cut one more. Which applies is read from the HUD's `latency` item or the game's `BufferCount`, not from DXVK's default. | VLD18, VLD19, D14.26, S14.7 | link 14; [inferred]: GTA V's BufferCount is unread |
| VLL3 | A Direct3D 9 or 8 game on the phone is handed AMD's identity and AMD's hacks (VLD3), runs `ProcessVertices()` through a geometry shader on upstream Turnip (VLD7) and, in a 32-bit process, uses the address-space saver only if GameNative's 32-bit `d3d9.dll` is DXVK's (VLD2). None of this touches GTA V or NFL Street (Dolphin); it is groundwork for an older PC game. | VLD2, VLD3, VLD7, VKD18 | link 14 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VLO1 | Which `d3d9.dll` GameNative puts in the container's 32-bit system folder, and whether it is a 32-bit DXVK build. | Read GameNative's dxwrapper archives for an x86 (32-bit) `d3d9.dll`, as D15.41 read the x86-64 ones; or a `d3d9.log` from a 32-bit game. | repo, or phone | VLD2 and VLL3: whether the 32-bit address-space saver is live |
| VLO2 | The swap chain DXVK actually gets on the phone: present mode, image count, colour space and format, and whether it is dynamic. | The info log's 'Presenter: Actual swapchain properties:' block from the first run (S14.1). | phone, game running | VLD16, VLD17 and VLL1: whether a VSync toggle recreates the swap chain and what the acquire waits on |

## Corrections found

None.

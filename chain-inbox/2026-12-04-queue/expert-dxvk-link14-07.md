# expert/dxvk, link 14: DXVK's Direct3D 11 mapping, flushes, stubs, DXGI and options, and the Direct3D 9 front end's identity on an Adreno

> **Slice:** `expert-dxvk-link14-07` · **Prefix:** `VK` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 5 data lines (as staged: 16 of 21)

These sections give the chain how DXVK's Direct3D 11 front end maps and uploads resources, what it flushes for, which calls are stubs, what DXGI tells a game on a one-heap phone, the full option table with GTA V's built-in profile, and how the Direct3D 9 front end presents an Adreno to a game. The most important finding is a contradiction with D14.41: the Direct3D 11 staging throttle allowed three times 48 MiB in flight from 2.5 through 3.1.1, and four times only since commit 97a20610, first in 3.2; the report has it right, the chain line is older and attributes 3.2's limit to 2.5. Also new for GTA V: Direct3D 11 predication is a stub (draws are never skipped), and the 32-submission cap on the immediate context came only in 3.2.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Resources and mapping | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 7 | VKD1, VKD2, VKD3, VKD4 | D14.30, D14.41 |
| 8. Flushes and multithread protection, from the front end's side | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 8 | VKD5, VKD6 | D14.6 |
| 9. Queries, predication, stream output, tessellation, UAVs, tiled resources | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 9 | VKD7, VKD8 | — |
| 10. Shaders, class linkage, video, 11-on-12, annotations | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 10 | VKD9 | — |
| 11. DXGI: factory, swap-chain wrapping, full screen, HDR | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 11 | VKD10, VKD11 | D15.41 |
| 12. DXGI adapter: what a game sees | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 12 | VKD12 | D14.13, D14.15, L14.9 |
| 13. Direct3D 10 on top of D3D11 | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 13 | nothing new: DXVK builds no d3d10.dll or d3d10_1.dll and its Direct3D 10 wraps Direct3D 11 inside d3d11.dll | D14.39 |
| 14. Front-end options | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 14 | VKD13, VKD14 | D14.30, S14.3, S14.4, S14.7, S14.8 |
| Invariants | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), "Invariants" | nothing new: rules for DXVK developers on binding, sequence numbers and deferred chunks | — |
| Pitfalls | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), "Pitfalls" | VKD15 | — |
| How to change it | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), "How to change it" | nothing new: steps for DXVK developers adding an option, a mapping fix or an interface method | — |
| How to check | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), "How to check" | VKD16 | D14.32 |
| In flux at the pin | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), "In flux at the pin" | nothing new: its commits are staged with their release tags in VKD3, VKD5, VKD10, VKD12 and in `expert-dxvk-link14-02` | — |
| Terms | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), "Terms" | nothing new: a glossary | — |
| Not covered | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), "Not covered" | nothing new: views, formats, video and GDI internals were not read; no phone measurement beyond D14.15's | D14.15 |
| 1. The model in one screen | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 1 | VKD17 | — |
| 2. Map | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 2 | nothing new: a file index of the Direct3D 9 and 8 front ends | — |
| 3. The adapter: what a game sees, and what that switches on | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 3 | VKD18, VKD19 | D14.15 |
| 4. The device: state, dirty flags, CS commands and draw batching | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 4 | VKD20 | — |
| 5. Fixed function at the pin | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 5 | VKD21 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VKD17 | DXVK's Direct3D 9 device keeps state on the game thread and turns dirty bits into CS commands at the next draw (`PrepareDraw()`); its device lock is a no-op unless the game created the device with `D3DCREATE_MULTITHREADED`. | [doc] | report | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 1 | link 14; Direct3D 9 is on none of the phone's current game paths (GTA V: 10, 11, 12; NFL Street: Dolphin) |
| VKD18 | DXVK's Direct3D 9 front end hides every GPU that is not NVIDIA, AMD or Intel: on an Adreno (vendor 0x5143) it logs 'D3D9: Detected nonclassical vendor ID: 0x5143' and reports 'AMD Radeon RX 6700 XT', vendor 0x1002, device 0x73df (`D3D9Adapter::CacheIdentifierInfo()`); `d3d9.hideIntelGpu` defaults to True; `d3d9.customVendorId` skips the hiding. Formats and vendor hacks then follow the reported AMD identity. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 3 | link 14; the opposite of DXGI, which shows Qualcomm as is (D14.15): a Direct3D 9 game on the phone believes it runs on an AMD desktop card |
| VKD19 | DXVK's Direct3D 9 `GetAvailableTextureMem()` starts from device plus system memory capped at `d3d9.maxAvailableMemory` (default 4096 MiB) less 8 MiB, rounded to 1 MiB; `EvictManagedResources()` does nothing. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 3 | link 14; a Direct3D 9 game on the phone is told about 4 GB whatever the heap |
| VKD20 | DXVK's Direct3D 9 front end has typed CS commands (d4b5dff4) and batches consecutive draws with no state change into one command (4322877d, both 16 Jun 2026, first in 3.0); like Direct3D 11 it caps flushes at a strong hint on tilers and at explicit flushes with `d3d9.reproducibleCommandStream`. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 4 | link 14; a 3.0 dxvk-cs saving for Direct3D 9 that 2.4.1-gplasync lacks |
| VKD21 | Since DXVK 3.0 (cf983c1a, 28 May 2026; 56b54d8f, 10 Jun 2026) Direct3D 9 fixed function is two prebuilt GLSL ubershaders whose state is packed into spec data and push data, so a fixed-function state change costs a pipeline variant, not a new shader. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 5 | link 14; with GPL (Turnip) such variants fast-link; without (Qualcomm's stock driver) each compiles on dxvk-cs (VHD23 of `expert-dxvk-link14-04`) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VKL1 | D14.41 and L14.14 should read: 2.5 brought the 48 MiB per-submission throttle with three times that in flight; 3.2 raised the in-flight limit to four times. GameNative's 2.4.1-gplasync predates both, so a GTA V arm on 2.5–3.1.1 stalls the game at 144 MiB of uploads in flight, on 3.2 at 192 MiB. The reasoning of L14.14 (the throttle is a 2.5 change to watch) stands. | VKD3, D14.41, L14.14, D14.22 | link 14; corrects D14.41's figure |
| VKL2 | Three Direct3D 11 behaviours GTA V Legacy may meet on the phone with any DXVK: predication never skips draws (VKD7), mapping of a GPU-read buffer renames only in cached memory (VKD2), and query polling forces flushes even on a tiler (VKD5). Each costs GPU or CPU time, none is a fault; the info log's 'SetPredication: Stub' line and the HUD's submissions count show whether the first and third apply. | VKD2, VKD5, VKD7, VKD16 | link 14; adds to O14.2 and O14.4 |
| VKL3 | DXVK versions before 3.2 lack two caps a long GTA V session may need on the phone: the 32-submission limit on the immediate context (f8637768) and the in-flight staging raise (VKD3); a 2.4.1-gplasync session therefore has no bound on queued submissions when the game never presents, as in a loading screen. | VKD3, VFD16, D14.22 | link 14; adds to L14.14 (the 2.4.1 baseline has its own risks, unmeasured) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VKO1 | Whether GTA V Legacy uses Direct3D 11 predication, event-query polling or `Map` without discard on GPU-read buffers. | The first info-level run (S14.1): look for 'SetPredication: Stub'; DXVK_HUD `submissions` during play; a `DXVK_DEBUG=capture` run's flush reasons if a capture is possible. | phone, game running | VKL2: which of the three costs GTA V pays |

## Corrections found

- **D14.41** (chain link 14, from DXVK 20) says DXVK 2.5's Direct3D 11 throttle stalls the game when 'over four times' 48 MiB is in flight. DXVK's source says three times in 2.5, 2.6, 2.7, 3.0 and 3.1 (`MaxMemoryInFlight = 3u * MaxMemoryPerSubmission` in `src/d3d11/d3d11_initializer.h` at each tag), and four times only since 97a20610 (30 Sep 2026, first in 3.2). The expert report (06, section 7: 'four times that … raised in `97a20610`') is correct for the pin. Staged correct fact: VKD3; consequence: VKL1.

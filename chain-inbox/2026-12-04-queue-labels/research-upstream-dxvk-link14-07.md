# research/upstream-dxvk, link 14: what DXVK is, its architecture, removals, Direct3D 9 and the Direct3D 12 and 9 profiles

> **Slice:** `research-upstream-dxvk-link14-07` · **Prefix:** `JG` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 8 of 9 data lines (marked `src` or `repo`)

Most of these eleven sections are already staged by the earlier DXVK slices (ZA to ZF, the VE to VO expert slices) or held by link 14, so seven of them stage nothing. What is new: `DXVK_PERF_EVENTS` became `DXVK_DEBUG` in 2.0 (commit read), the size and pieces of DXVK's Direct3D 9 front end (its fixed-function ubershaders are still GLSL), the seven Direct3D 12 profiles and GTA IV's profile, all re-read in DXVK at the pin 736e80b. One item could not be traced: chapter 01 dates the deprecation of descriptor buffers to 3.2, chapter 08 to 3.0, and the code has no deprecation mark; it is staged as a lead.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. What DXVK is, and is not | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), section 1 | nothing new: staged as ZAD1, ZAD4 (layers, vkd3d-proton on DXVK's DXGI), ZFD1 (Windows), YZD5 (wined3d) | D14.34, D14.20 |
| 4. What was removed, and when | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), section 4 | JGD1, JGD2; the rest staged as ZBD21 (`DXVK_SHADER_READ_PATH`), ZED14 (`dxgi.tearFree`), YXD8 (state cache), ZBD11 (DXBC and DXSO compilers), ZCD17 (`DXVK_FRAME_RATE`), ZCD20 (latency tracker), VMD12 (`a248e216`) | D14.19, D14.39 |
| 5. Where to go next | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), section 5 | nothing new: links to other chapters only | — |
| 2. The object model | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), section 2 | nothing new: class roles; the parts with figures staged as ZAD12 (16 KiB chunks), ZAD19 (five command buffers), VND11 (one configuration per instance) | D14.16 |
| 3. One draw call, end to end | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), section 3 | nothing new: staged as ZAD12, ZAD15, ZAD20, ZAD21, ZCD19 | D14.16 |
| 5. Configuration flow | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), section 5 | nothing new: staged as VND12, VED15, ZED10 | D14.32 |
| 6. Outside dependencies | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), section 6 | nothing new: staged as ZED16 (submodules, glslang), ZBD24 (what GLSL remains) | — |
| 3.5 Other context duties | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 3.5 | nothing new: staged as ZBD4 (renaming), ZBD6 (implicit resolves), VGD11 (defragmentation) | D14.14 |
| 1. D3D9 architecture | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 1 | JGD3, JGD4, JGD5, JGD6, JGD7 | — |
| D3D12 games (vkd3d-proton on DXVK's DXGI) (7) | [upstream-dxvk/14a](../../research/upstream-dxvk/14a-app-profile-list.md), "D3D12 games (vkd3d-proton on DXVK's DXGI) (7)" | JGD8 | D14.30 (no profile for Enhanced) |
| D3D9 games (121) | [upstream-dxvk/14a](../../research/upstream-dxvk/14a-app-profile-list.md), "D3D9 games (121)" | JGD9; the counts staged as ZED10, ZED13 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JGD1 | DXVK commit 2f39ae79 ("Change DXVK_PERF_EVENTS environment variable to DXVK_DEBUG", 31 Aug 2022, first in tag v2.0) replaced `DXVK_PERF_EVENTS=1` with `DXVK_DEBUG=markers\|validation` (markers for the game's performance events, or Vulkan validation); read in the commit in DXVK's history. | [doc] | src | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), section 4 | link 14; adds to D14.37 and S14.6 (when `DXVK_DEBUG` began; 2.4.1-gplasync already reads it) |
| JGD2 | DXVK's descriptor buffers are deprecated in favour of descriptor heaps but still in the code at 736e80b (`dxvk.enableDescriptorBuffer` still read); DXVK 01 dates the deprecation to 3.2, DXVK 08 to 3.0, and no commit or code comment marks it, so the version is untraced: it needs the 3.0 and 3.2 release notes. | [lead] | report | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), section 4 | link 14; adds to B14.9 (no lever on Adreno either way, both drivers take the legacy model, D14.7) |
| JGD3 | DXVK's Direct3D 9 front end at 736e80b is 33,188 lines in `src/d3d9` with its shaders; `d3d9_device.cpp` alone is 9,341 lines (11,058 with its header), counted in the pinned tree. | [doc] | src | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 1 | link 14 (no chain line covers Direct3D 9) |
| JGD4 | DXVK 3.x's Direct3D 9 fixed-function ubershaders are still GLSL compiled at build time: `d3d9_fixed_function_vert.vert` 728 lines, `d3d9_fixed_function_frag.glsl` 626 lines plus a 111-line common file (736e80b, `src/d3d9/shaders`). | [doc] | src | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 1 | link 14; adds to ZBD24 (staged: what GLSL remains) |
| JGD5 | DXVK converts Direct3D 9 video and bump-map formats on the GPU with compute shaders: YUY2/UYVY, NV12, YV12, L6V5U5, X8L8V8U8, A2W10V10U10 and W11V11U10 (`src/d3d9/shaders/d3d9_convert_*.comp`, 736e80b). | [doc] | src | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 1 | link 14 |
| JGD6 | DXVK stubs out Direct3D 9-on-12 (`d3d9_on_12.cpp`, commit e0654977 "Stub out D3D9On12 interfaces", 24 May 2023, first in v2.3); the report gives Train Simulator Classic as the game that needed it. | [doc] | src | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 1 | link 14 |
| JGD7 | DXVK's `d3d9.enumerateByDisplays` defaults to true (`d3d9_options.cpp` line 66, 736e80b): Direct3D 9 lists one adapter per display, as Windows does, not one per GPU. | [doc] | src | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 1 | link 14 |
| JGD8 | DXVK's seven built-in Direct3D 12 profiles (`config.cpp`, 736e80b; for games run by vkd3d-proton over DXVK's DXGI) only change what DXGI shows: `dxgi.hideNvidiaGpu=False` (Diablo IV, Ratchet & Clank: Rift Apart), `dxvk.hideIntegratedGraphics=True` (Diablo IV, World of Warcraft, Bright Memory), `dxgi.syncInterval=1` (Persona 3 Reload) and `dxgi.enableDummyCompositionSwapchain=True` (AC Shadows, Anno 117; AC Shadows uses a composition swap chain to check for HDR); none matches GTA V Enhanced. | [doc] | src | [upstream-dxvk/14a](../../research/upstream-dxvk/14a-app-profile-list.md), "D3D12 games (vkd3d-proton on DXVK's DXGI) (7)" | link 15; adds to D14.30 (no profile for Enhanced) and ZDD17 (staged: DXGI hosts Direct3D 12 swap chains) |
| JGD9 | DXVK's GTA IV profile (`\\(GTAIV\|EFLC)\.exe$`, `config.cpp` line 646, 736e80b) sets `d3d9.hideNvidiaGpu=True`, `dxgi.maxDeviceMemory=128`, `d3d9.supportDFFormats=False` and `d3d9.deviceLossOnFocusLoss=True`; the source comment says the game misuses VRAM if told more than 128 MB, renders mirrors better without DF formats and breaks after alt-tab. | [doc] | src | [upstream-dxvk/14a](../../research/upstream-dxvk/14a-app-profile-list.md), "D3D9 games (121)" | link 14; adds to ZED13 (staged: GTA IV among the reported-memory profiles); a later GTA IV run would get it by itself, like D14.30's GTA V profile |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- DXVK 01 (sections 3 and 4) says descriptor buffers were deprecated in 3.2; DXVK 08's section 3.2 heading says "deprecated by 3.0" (its short version and the glossary say only "deprecated"). The code at 736e80b settles neither (JGD2); one of the two chapters is wrong.

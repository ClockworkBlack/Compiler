# DXVK 01: what DXVK is, who makes it, and how it got here

> Compiled on 2 December 2026 from DXVK's git history (`master` at `736e80b`, tags `v0.20` to `v3.2`), its README, licence and wiki, and the release pages. Version milestones were checked against the commit that introduced each feature (`git log`, `git tag --contains`). **[doc]** unless labelled. Release notes are summarised, not quoted.

## The short version

- **DXVK translates Direct3D 8, 9, 10 and 11 to Vulkan.** It is a set of Windows DLLs (`d3d8`, `d3d9`, `d3d10core`, `d3d11`, `dxgi`) that a Wine prefix loads instead of Wine's own; it can also be built as Linux libraries ("DXVK Native") **[doc]**.
- **One maintainer carries it:** Philip Rebohle started it on 10 October 2017 and wrote 6,121 of its 8,480 non-merge commits; 232 people have contributed **[doc]**.
- **Licence: zlib/libpng**, which allows redistribution and modification with attribution, so Proton, Steam Deck, Android front ends and forks can all ship it **[doc]**.
- **Four eras:** 0.x (2018, D3D11 grows up), 1.x (2019–2022, D3D9 merged in), 2.x (2022–2025, Vulkan 1.3, pipeline libraries, D3D8, new memory allocator), 3.x (2026, a new shader compiler shared with vkd3d-proton, descriptor heaps, present timing) **[doc]**.
- **Current release: 3.2 (26 November 2026).** `master` was 16 commits past it on 2 December 2026 **[doc]**.

## 1. What DXVK is, and is not

| It is | It is not |
|---|---|
| An implementation of the D3D8, D3D9, D3D10, D3D11 and DXGI APIs on top of Vulkan (chapter 02) | A D3D12 layer: that is vkd3d-proton, which uses DXVK's DXGI (chapter 11) |
| A set of native Windows DLLs for Wine and Proton, and a Linux library for ports ("DXVK Native", chapter 15) | An emulator: game code runs unchanged; only graphics calls are translated |
| Used on Windows too, for testing and for some old games, with no support promise (chapter 16) | A Wine component: Wine has its own Direct3D (wined3d); DXVK replaces it per DLL |
| Supported on desktop drivers that meet its Vulkan list (chapter 03) | Supported on Android or mobile drivers: the wiki rules out first-party support (chapter 20) |

**How a game reaches the GPU** (details in chapter 02): the game calls D3D11 → DXVK's front end records the call → DXVK's core turns state and resources into Vulkan objects and command buffers on its own threads → the Vulkan driver runs them. Shaders take a second path: DXBC (D3D bytecode) → dxbc-spirv → SPIR-V → the driver's compiler (chapter 06).

## 2. People and pace

**Contributors** (`git shortlog -sn --no-merges`) **[doc]**:

| Person | Commits | Main areas (subject tags of their commits) | Active |
|---|---|---|---|
| Philip Rebohle (doitsujin) | 6,121 | Everything: the core, D3D11, DXGI, dxbc-spirv | 2017– |
| Joshua Ashton | 706 | D3D9 (333 commits) and its DXSO compiler: D9VK's author | 2018–2024, mostly 2020–2022 |
| Robin Kertels | 479 | D3D9 (357), including the Adreno MSAA checks | 2019– |
| WinterSnowfall | 288 | D3D9 (130) and D3D8 (97); D7VK outside DXVK | 2022– |
| Blisto91 | 168 | Game profiles (`[util]`, 134) | 2022– |
| Georg Lehmann | 88 | D3D9 and DXSO | 2020–2023, mostly 2021–2022 |

Others with 20 or more commits: Paul Gofman, Rémi Bernon, pchome, Jacek Caban, Mikhail Paulyshka. Since 2.7 (July 2025) Rebohle wrote 947 commits, Kertels 143, WinterSnowfall 93 ([data](data/top-authors.tsv)) **[doc]**.

**Commits per year** **[doc]** ([data](data/commits-per-year.tsv)):

| 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (to 2 Dec) |
|---|---|---|---|---|---|---|---|---|---|
| 329 | 1,554 | 1,040 | 547 | 521 | 1,217 | 392 | 818 | 1,223 | 881 |

The peaks match the big rewrites: the 0.x build-out (2018), 2.0 (2022) and the 2.5–3.0 work (2025) **[inferred]**.

**Subsystem tags** in commit subjects ([data](data/commit-subject-tags.tsv)) **[doc]**: `[dxvk]` 2,997, `[d3d11]` 1,339, `[d3d9]` 1,205, `[util]` 691 (mostly game profiles), `[dxbc]` 458, `[dxgi]` 386, `[meta]` 327, `[d3d8]` 105, `[build]` 101, `[hud]` 99.

**Who funds it:** Valve has funded DXVK work since 2018, when Proton launched with it **[report]** (widely reported). Valve's own fork has Proton branches from 3.7 on; its `master` stops at 0.65 plus 58 commits (August 2018), and its `proton_7.0` branch sits on 1.9.4 **[doc]** (`git ls-remote`, 2 Dec 2026).

## 3. Release history

Tag dates from git; "commits" counts commits since the previous tag ([data](data/releases.tsv)). Highlights were checked against the commit that introduced them **[doc]**.

### 0.x: making D3D11 work (2018)

| Release | Date | Commits | Highlights |
|---|---|---|---|
| 0.20 | 14 Jan 2018 | 413 | First tag. D3D11 and DXGI front ends, the DXBC compiler and the HUD (`DXVK_HUD`) |
| 0.40–0.54 | Mar–Jun 2018 | — | Fast fixes; OpenVR support (0.54) |
| 0.65 | 12 Aug 2018 | 44 | `dxvk.conf` configuration file |
| 0.70 | 17 Aug 2018 | 67 | **D3D10** through `d3d10.dll`, `d3d10_1.dll` and `d3d10core.dll` |
| 0.80 | 23 Sep 2018 | 42 | **Pipeline state cache** (`.dxvk-cache`) to cut repeat stutter |
| 0.93 | 24 Nov 2018 | 52 | `dxvk.numCompilerThreads` |

### 1.x: stability and D3D9 (2019–2022)

| Release | Date | Highlights |
|---|---|---|
| 1.0 | 25 Feb 2019 | The 1.0 tag |
| 1.4 | 21 Sep 2019 | The D3D11.1–11.4 device and context interfaces (`ID3D11Device3/4`, `ID3D11DeviceContext2/3/4`), mapping of default-usage buffers and textures, D3D11.4 feature queries |
| **1.5** | 16 Dec 2019 | **D9VK merged** (D3D9 and its DXSO shader compiler, by Joshua Ashton and others); `VK_EXT_full_screen_exclusive` used when available |
| 1.9 | 15 Jun 2021 | **Frame-rate limiter** (`dxgi.maxFrameRate`, `d3d9.maxFrameRate`, `DXVK_FRAME_RATE`) |
| 1.9.3 | 11 Jan 2022 | The pieces dxvk-nvapi needs for DLSS (CUDA interop) |
| 1.10 | 4 Mar 2022 | A `D3D11On12CreateDevice` stub |
| 1.10.1 | 26 Mar 2022 | `DXVK_ENABLE_NVAPI` |
| **1.10.3** | 2 Aug 2022 | The last 1.x release, and the last for Vulkan 1.1 drivers (DXVK-Sarek continues it, chapter 19) |

### 2.x: Vulkan 1.3 and the modern core (2022–2025)

| Release | Date | Commits | Highlights |
|---|---|---|---|
| **2.0** | 10 Nov 2022 | 922 | **Vulkan 1.3 required**; **graphics pipeline libraries** (shaders compiled when created, not at first draw); **DXVK Native** and the WSI module; `d3d10.dll`/`d3d10_1.dll` dropped (Wine's are used, over DXVK's `d3d10core`); D3D11 tiled resources; `DXVK_DEBUG` replaces `DXVK_PERF_EVENTS` |
| 2.1 | 24 Jan 2023 | 123 | **HDR** (`DXVK_HDR`, `dxgi.enableHDR`) |
| 2.2 | 12 May 2023 | 87 | **D3D11On12** implemented, over vkd3d-proton |
| 2.3 | 4 Sep 2023 | 193 | Presenter moved into DXVK's core; `swapchain_maintenance1`, present wait; `dxgi.hideNvidiaGpu` |
| 2.3.1 | 20 Mar 2024 | 105 | Builds for **ARM64EC** (Billy Laws) |
| **2.4** | 10 Jul 2024 | 128 | **D8VK merged** (D3D8, by AlpyneDreams and WinterSnowfall) |
| 2.4.1 | 26 Sep 2024 | 102 | GameNative's default to this day (with the gplasync patch) |
| **2.5** | 11 Nov 2024 | 460 | **New memory allocator** with defragmentation (`dxvk.enableMemoryDefrag`); **timeline semaphores** for all GPU synchronisation |
| 2.6 | 13 Mar 2025 | 306 | **Reflex** (latency tracking, `VK_NV_low_latency2`); **tiler mode** for mobile GPUs |
| **2.7** | 5 Jul 2025 | 373 | **Descriptor-buffer** binding model; a global sampler pool ("bindless" samplers); **state cache removed** |
| 2.7.1 | 30 Aug 2025 | 57 | The last 2.x release |

### 3.x: one shader compiler for DXVK and vkd3d-proton (2026)

| Release | Date | Commits | Highlights |
|---|---|---|---|
| **3.0** | 25 Jun 2026 | 841 | **dxbc-spirv** for every shader model (the legacy DXBC compiler went in Sep 2025, DXSO in May 2026); **`VK_EXT_descriptor_heap`**; an **on-disk shader cache** (`DXVK_SHADER_CACHE`); unified image layouts; **D3D9 fixed-function ubershaders**; `DXVK_FRAME_RATE` removed |
| 3.0.1 | 5 Jul 2026 | 41 | Fixes (binaries re-uploaded 23 Jul 2026) |
| 3.0.2 | 18 Jul 2026 | 25 | **`DXVK_DEBUG=hang`** for locating GPU hangs |
| 3.1 | 27 Aug 2026 | 61 | Intel's vendor DLL (`igd10iumd64.dll`) for Intel D3D11 extensions; **`DXVK_CAPTURE_FRAMES`**; every render pass in a secondary command buffer on tilers; ARM64EC hot-patch fixes |
| 3.1.1 | 15 Sep 2026 | 20 | Fixes; the newest DXVK GameNative offers |
| **3.2** | 26 Nov 2026 | 254 | **`VK_EXT_present_timing`** pacing; **Reflex reimplemented**; descriptor buffers deprecated; ARM64X builds in CI; ARM64EC swap-chain hot-patching |

The binaries of 3.0, 3.0.1 and 3.0.2 on the release page carry 23 July 2026 dates because they were re-uploaded then; the tags are the dates above **[doc]**. Some notes in this repository quote the upload date ([FPS notes](../fps/notes/gtav-translation-stack.md)).

## 4. What was removed, and when

| Removed | When | What replaced it |
|---|---|---|
| `DXVK_SHADER_READ_PATH` (load replacement shaders) | 0.64 (`bf06654`, 30 Jul 2018; the commit calls it broken) | Nothing |
| `d3d10.dll`, `d3d10_1.dll` | 2.0 | Wine's own, over DXVK's `d3d10core.dll` |
| `DXVK_PERF_EVENTS` | 2.0 | `DXVK_DEBUG=markers` |
| `dxgi.tearFree` | 2.3 (`ab00591`) | `dxvk.tearFree` |
| Pipeline state cache (`.dxvk-cache`, `dxvk.enableStateCache`, `DXVK_STATE_CACHE*`) | 2.7 (`57d5a1e`, 5 Jun 2025) | Pipeline libraries, then 3.0's shader cache |
| Legacy DXBC compiler (`src/dxbc`) | 3.0 (`fcc91dc`, 19 Sep 2025) | dxbc-spirv's `dxbc/` front end |
| DXSO, the D3D9 shader compiler (`src/dxso`) | 3.0 (`aeb0f21`, 29 May 2026) | dxbc-spirv's `sm3/` front end |
| `DXVK_FRAME_RATE` | 3.0 (`dae35be`, 17 Nov 2025) | `dxvk.maxFrameRate`, or `DXVK_CONFIG="dxvk.maxFrameRate=N"` |
| The built-in, non-Reflex latency tracker | 3.0 (`3902edb`, 17 Nov 2025) | Reflex only |
| The latency-tracker classes behind 2.6's Reflex (about 2,100 lines) | 3.2 (`a248e21`, 2 Nov 2026) | The reimplemented Reflex path |
| Descriptor buffers | Deprecated in 3.2; still in the code | Descriptor heaps |

Details for each are in chapters 06–13.

## 5. Where to go next

- How the pieces fit: [02](02-architecture-overview.md).
- What a driver must offer: [03](03-vulkan-requirements-and-device-selection.md).
- What DXVK means on the owner's phone: [20](20-dxvk-on-the-fold-7.md).
- Every option: [13](13-configuration-reference.md).

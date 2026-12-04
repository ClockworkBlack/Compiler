# The fold-in plan

Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).

**3,320 staged lines** wait, 0 of them failing the audit; 550 name no link. The phone's own runs (`2026-12-04-fold7-runs`, `2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.

## Room on each page

| Page | Bytes | Budget | Free | |
|---|---|---|---|---|
| `README.md` | 13,098 | 14,336 | 1,238 |  |
| `01-routes.md` | 54,132 | 57,344 | 3,212 |  |
| `01-routes.2.md` | 571 | 57,344 | 56,773 |  |
| `02-recompiled-ports.md` | 40,181 | 57,344 | 17,163 |  |
| `03-ocarina-runner.md` | 50,205 | 57,344 | 7,139 |  |
| `03-ocarina-runner.2.md` | 594 | 57,344 | 56,750 |  |
| `04-what-to-build.md` | 57,291 | 57,344 | 53 | **full** |
| `04-what-to-build.2.md` | 831 | 57,344 | 56,513 |  |
| `05-heat.md` | 57,331 | 57,344 | 13 | **full** |
| `05-heat.2.md` | 840 | 57,344 | 56,504 |  |
| `06-ocarina-picture-and-build.md` | 45,693 | 57,344 | 11,651 |  |
| `07-thirty-fps-floor.md` | 57,334 | 57,344 | 10 | **full** |
| `07-thirty-fps-floor.2.md` | 968 | 57,344 | 56,376 |  |
| `08-gta-v-on-the-phone.md` | 56,926 | 57,344 | 418 | **full** |
| `08-gta-v-on-the-phone.2.md` | 1,005 | 57,344 | 56,339 |  |
| `09-next-data.md` | 20,644 | 57,344 | 36,700 |  |
| `10-phone-platform.md` | 57,342 | 57,344 | 2 | **full** |
| `10-phone-platform.2.md` | 1,015 | 57,344 | 56,329 |  |
| `11-gpu-and-qualcomm-driver.md` | 57,331 | 57,344 | 13 | **full** |
| `11-gpu-and-qualcomm-driver.2.md` | 998 | 57,344 | 56,346 |  |
| `12-turnip-and-driver-loading.md` | 57,318 | 57,344 | 26 | **full** |
| `12-turnip-and-driver-loading.2.md` | 1,015 | 57,344 | 56,329 |  |
| `13-wine-proton-fex.md` | 57,343 | 57,344 | 1 | **full** |
| `13-wine-proton-fex.2.md` | 1,012 | 57,344 | 56,332 |  |
| `14-dxvk.md` | 57,266 | 57,344 | 78 | **full** |
| `14-dxvk.2.md` | 1,005 | 57,344 | 56,339 |  |
| `15-vkd3d-proton.md` | 57,321 | 57,344 | 23 | **full** |
| `15-vkd3d-proton.2.md` | 1,004 | 57,344 | 56,340 |  |
| `16-gamenative-app.md` | 57,334 | 57,344 | 10 | **full** |
| `16-gamenative-app.2.md` | 1,021 | 57,344 | 56,323 |  |
| `17-gamenative-settings.md` | 57,327 | 57,344 | 17 | **full** |
| `17-gamenative-settings.2.md` | 1,028 | 57,344 | 56,316 |  |
| `18-banana-native.md` | 57,343 | 57,344 | 1 | **full** |
| `18-banana-native.2.md` | 1,021 | 57,344 | 56,323 |  |
| `19-dolphin-and-native-ports.md` | 57,338 | 57,344 | 6 | **full** |
| `19-dolphin-and-native-ports.2.md` | 994 | 57,344 | 56,350 |  |

A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain page N --write` opens: see the spine's "Growing The Chain". A first page's `## Pages` table is not counted. The spine and `research/STATE.md` have budgets too (`f7 chain check`).

## What waits for each link

| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |
|---|---|---|---|---|---|---|
| 1 | 15 | 9 · 4 · 2 | 2026-12-04-queue (14), 2026-12-04-gemini-measurement-gaps (1) | 59,985 B | - | D1.4, D1.9, D1.10, D1.11, D1.14, D1.28, L1.16, C1.5 |
| 2 | 24 | 18 · 6 · 0 | 2026-12-04-queue (24) | 17,163 B | - | D2.7, D2.9, D2.16, D2.22, D2.34, L2.1, L2.13 |
| 3 | 25 | 18 · 6 · 1 | 2026-12-04-queue (25) | 63,889 B | - | D3.7, D3.8, D3.10, D3.11, D3.13, D3.14, D3.19, D3.20 … |
| 4 | 36 | 26 · 10 · 0 | 2026-12-04-queue (33), 2026-12-04-gemini-measurement-gaps (3) | 56,566 B | - | D4.11, D4.13, D4.14, D4.23, D4.27, D4.29, D4.33, D4.40 … |
| 5 | 174 | 125 · 40 · 9 | 2026-12-04-queue (144), 2026-12-04-queue-12-fold7-heat-fix-link5 (10), 2026-12-04-gemini-measurement-gaps (6) | 56,517 B | 1 | D5.1, D5.3, D5.5, D5.6, D5.7, D5.8, D5.9, D5.10 … |
| 6 | 17 | 10 · 4 · 3 | 2026-12-04-queue (16), 2026-12-04-merged-branches (1) | 11,651 B | - | D6.1, D6.5, D6.8, D6.9, D6.17, D6.23, D6.33, C6.2 … |
| 7 | 141 | 98 · 41 · 2 | 2026-12-04-queue (129), 2026-12-04-gemini-measurement-gaps (9), 2026-12-04-merged-branches (2) | 56,386 B | 1 | D7.2, D7.3, D7.4, D7.5, D7.7, D7.8, D7.9, D7.10 … |
| 8 | 80 | 56 · 21 · 3 | 2026-12-04-queue (78), 2026-12-04-merged-branches (2) | 56,757 B | - | D8.1, D8.10, D8.12, D8.15, D8.16, D8.17, D8.18, D8.24 … |
| 9 | 39 | 26 · 9 · 4 | 2026-12-04-queue (30), 2026-12-04-gemini-research-2 (5), 2026-12-04-gemini-measurement-gaps (3) | 36,700 B | - | O9.1, O9.2, O9.3, O9.4, O9.5, O9.6, O9.8, O9.10 … |
| 10 | 102 | 90 · 9 · 3 | 2026-12-04-queue (93), 2026-12-04-gemini-measurement-gaps (5), 2026-12-04-merged-branches (2) | 56,331 B | - | D10.4, D10.12, D10.15, D10.19, D10.23, D10.28, D10.32, D10.33 … |
| 11 | 167 | 136 · 26 · 5 | 2026-12-04-queue (160), 2026-12-04-gemini-measurement-gaps (3), 2026-12-04-gemini-research-2 (2) | 56,359 B | 1 | D11.3, D11.6, D11.8, D11.9, D11.10, D11.12, D11.13, D11.14 … |
| 12 | 721 | 633 · 75 · 13 | 2026-12-04-queue (589), 2026-12-04-queue-mesa-link12 (130), 2026-12-04-merged-branches (1) | 56,355 B | 4 | D12.1, D12.2, D12.3, D12.7, D12.8, D12.9, D12.10, D12.11 … |
| 13 | 473 | 414 · 53 · 6 | 2026-12-04-queue (470), pool (3) | 56,333 B | 3 | D13.1, D13.2, D13.10, D13.12, D13.14, D13.15, D13.16, D13.17 … |
| 14 | 635 | 533 · 76 · 26 | 2026-12-04-queue (635) | 56,417 B | 4 | D14.1, D14.2, D14.3, D14.4, D14.5, D14.6, D14.7, D14.8 … |
| 15 | 92 | 65 · 23 · 4 | 2026-12-04-queue (92) | 56,363 B | - | D15.1, D15.2, D15.4, D15.6, D15.7, D15.8, D15.13, D15.15 … |
| 16 | 52 | 45 · 7 · 0 | 2026-12-04-queue (49), 2026-12-04-merged-branches (2), pool (1) | 56,333 B | - | D16.4, D16.5, D16.7, D16.8, D16.9, D16.13, D16.14, D16.16 … |
| 17 | 119 | 95 · 22 · 2 | 2026-12-04-queue (119) | 56,333 B | - | D17.1, D17.2, D17.3, D17.6, D17.7, D17.8, D17.9, D17.10 … |
| 18 | 123 | 98 · 22 · 3 | 2026-12-04-queue (110), 2026-12-04-queue-12-fold7-heat-fix-link5 (6), 2026-12-04-gemini-measurement-gaps (5) | 56,324 B | - | D18.3, D18.4, D18.7, D18.12, D18.15, D18.17, D18.20, D18.23 … |
| 19 | 504 | 454 · 48 · 2 | 2026-12-04-queue (503), 2026-12-04-gemini-measurement-gaps (1) | 56,356 B | 3 | D19.1, D19.2, D19.3, D19.4, D19.7, D19.8, D19.9, D19.10 … |

*Waiting* counts a line once per link it names, so a line bound for two links counts twice. *Pages to add*: continuation pages the waiting lines would need at about 120 bytes a row beside the text.

## Chain lines the staged evidence touches most

A line named by several staged lines is where the chain most likely moves. Compare each before folding in; the newest evidence wins and the phone's own logs win over everything.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| C14.4 | live | QED6, QEO2, QFL1, VCL1, VHL1, VMD1 … (28) | Keep DXVK 2.4.1-gplasync for GTA V's first runs; then test one version per session from cool starts: gplasync 2.7.1-1, then 3.1.1, then 3.2 only if 3.1.1 is at  |
| D13.18 | live | VTD2, VTD3, VUD15, VUD16, VWD19, VWD6 … (22) | FEX-2612 was not out on 2 Dec 2026: tags stop at `FEX-2611.1` (11 Nov), and main has 349 commits since, among them "WOW64: Enable AVX support" (the FEX side of  |
| D14.32 | live | QDD3, VBD2, VBD8, VBL1, VCD3, VED6 … (22) | The log lines that answer this link, in today's code: 'Found config env:' and 'Effective configuration:' (what DXVK_CONFIG delivered); the device block ('Driver |
| O12.2 | live | QDL2, QEL1, WML2, WNL2, WPO1, WTL1 … (21) | The GTA V driver A/B once a version runs: A, V30 as GameNative sets it; B, a Banners-AIO of 24 Nov or later with TU_DEBUG=noconform,nolrz; B2, B with LRZ on; C, |
| D13.23 | live | VRD1, VRL1, VRO1, VTD1, VTL1, VTO1 … (21) | The Snapdragon 8 Elite's (SM8750) CPU flags in hrw's `arm-socs-table`, built from submitted `/proc/cpuinfo`, include sha2, atomics, lrcpc, ilrcpc (LRCPC2), usca |
| D8.16 | live | QDD1, VUD11, VUD12, VUD6, VUD7, VUD8 … (20) | Wine's `services.exe` starts a service with a fresh environment and keeps exactly three FEX variables, `FEX_APP_DATA_LOCATION`, `FEX_APP_CONFIG_LOCATION` and `F |
| D12.60 | live | QDD15, QEL1, WID27, WIL3, WLD20, WLL4 … (19) | V30 is mesa-tu8 gen8 (still d185f62a24 on 3 Dec) with text edits only: Mesa main of 25 Apr 2026 plus 15 fork commits, none on LRZ or binning. It has the flushal |
| D14.6 | live | VFD13, VFD14, VFD20, VFD21, VFD24, VGD3 … (18) | In tiler mode DXVK records each render pass into a secondary command buffer, so a later clear, discard or resolve can still change its load and store operations |
| D14.19 | live | VHD11, VHD12, VHD7, VHL1, VID3, VID4 … (17) | DXVK's state cache was removed in 2.7; GameNative's 2.4.1-gplasync keeps it with DXVK_GPLASYNCCACHE=1, and gplasync dropped that option in v2.7-1. DXVK 3.0 adde |
| D12.42 | live | QDD5, QDD7, QDL1, WOD15, WOL4, WPD13 … (16) | Turnip has three run-time aids: TU_AUTOTUNE_ALGO (bias sysmem or GMEM), TU_DEBUG_FILE (some options re-read while running) and the Android property debug.mesa.t |
| D14.1 | live | QFD6, QFD8, QFL1, QKD1, VBD1, VBD2 … (16) | DXVK's gate is Vulkan 1.3, not 1.4 (DxvkVulkanApiVersion is VK_API_VERSION_1_3). A GPU is refused only if it reports less than 1.3, has no graphics queue, lacks |
| D14.4 | live | VBD7, VFD19, VHD9, VID12, VMD22, VMD27 … (16) | DXVK tells Turnip (Vulkan driver ID 18) from Qualcomm's own driver (ID 8). Of the two, only Qualcomm's driver gets VK_EXT_multi_draw switched off ('broken on so |
| D14.22 | live | VBD6, VCD12, VFD14, VFD23, VFL1, VGL4 … (16) | GameNative's default, 2.4.1-gplasync, predates DXVK's timeline semaphores and all of its tiler work (2.6 on); it keeps the state cache and async compilation, an |
| S14.6 | live | VFD6, VFL3, VHD18, VHD5, VID9, VIL3 … (16) | One-subsystem switches: dxvk.enableGraphicsPipelineLibrary, enableDescriptorHeap/Buffer, d3d11.relaxedBarriers, reproducibleCommandStream, DXVK_SHADER_CACHE=0,  |
| D14.21 | live | VFD10, VFD23, VFL1, VGD1, VJD12, VOD13 … (15) | Tags that changed what DXVK needs or does: 2.0, 10 Nov 2022 (Vulkan 1.3, pipeline libraries); 2.4.1, 26 Sep 2024 (GameNative's default); 2.5, 11 Nov 2024 (timel |
| D7.23 | live | XZD19, YAD3, YAD4, YAD5, YAD6, YAL3 … (14) | The memory-map crash. Linux allows a process 65,530 memory maps by default, and Qualcomm's driver fills them with host blocks, about 2.6 per pipeline. Without B |
| D13.51 | live | VSD1, VSL1, VXL1, VZD18, VZD19, WBD2 … (14) | In GameNative's code at `645da3f` and `f674209` the mode's x86-64 side is two downloads, each fetched once: `x64-guest-runtime-20261201.tzst` (FEX, an x86-64 ro |
| D14.14 | live | VCD2, VGD10, VGD12, VGD2, VGD6, VGD9 … (14) | DXVK enforces a memory budget and evicts only on discrete GPUs without unified memory. On a phone, with either driver, it allocates in chunks of 4 to 256 MiB, f |
| O19.2 | live | QHL1, QKL1, QNL3, QOL1, QRL2, QTL1 … (14) | NFL Street's three A/Bs, one change per cool session: 2x against 3x, Vulkan against OpenGL, then GPU Driver Default against a current Turnip (S19.3). |
| S12.9 | live | QDD16, QDL1, WOD15, WOL4, WTD14, WTD32 … (13) | TU_AUTOTUNE_ALGO, TU_DEBUG_FILE, debug.mesa.tu.debug |
| O12.1 | live | WIL3, WJL3, WJO1, WKL5, WOL2, WOO2 … (13) | The DirectX 12 probe on each driver: V30 (noting Use Adrenotools Turnip), V30 with FD_DEV_FEATURES=supports_double_threadsize=0, System, V38, a Banners-AIO of 2 |
| D14.7 | live | VFD32, VGD21, VHD2, VHD4, VMD30, VND10 … (13) | On both Adreno drivers DXVK binds resources with legacy descriptor sets ('Binding model: Legacy'). Descriptor heaps are kept only on RADV, NVK, llvmpipe, ANV an |
| D14.15 | live | QDD11, VBD6, VBO1, VED6, VEL1, VKD16 … (13) | The DirectX 12 probe loaded a native dxgi.dll, DXVK's: GameNative unpacks it from the container's DXVK archive (D15.40). So DXVK's DXGI has already run on the p |
| S14.2 | live | VFD34, VFL4, VFO2, VGD17, VHD5, VMD15 … (13) | DXVK_HUD=devinfo,fps,frametimes,cs,gpuload,compiler,memory |
| D2.9 | live | QED2, QED3, QEL2, VUD13, VUD14, VUL3 … (12) | The Snapdragon 8 Elite's CPU has no SVE (from a public feature table; the SVE flag has not been read from the phone), so FEX and Box64 split each 256-bit operat |
| C5.13 | live | GML2, GMO2, QAD8, QAL2, WYD1, WYL1 … (12) | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| S5.1 | live | GO13, HD10, HD13, HL1, QAD27, QAD30 … (12) | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec |
| C7.1 | live | GML3, QAD22, QAL4, QAL5, QAO1, QAO2 … (12) | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (airflow or a cooler for 30 minutes outdoors) |
| C7.3 | live | GML8, QED5, VJL3, VMD17, VML1, VVD4 … (11) | GTA V Legacy: cap 30 with GameNative's FPS limiter, the game's VSync off, Automatic FPS reduction off; ntsync, Multiblock and TSO on |
| D8.17 | live | VUD11, VVD6, VVL3, VZD14, VZL3, WCD6 … (11) | On 7011 (with 0006, which passed Denuvo's `FEX_SMCCHECKS=full` on to the service) the handshake arrived with the Stability preset and failed with Denuvo and wit |
| D12.67 | live | WID27, WJD1, WJD12, WJD13, WJL2, WLD12 … (11) | Of main's Oct–Nov A8xx fixes only a VPC typo fix has a stable trailer, a Fixes: naming the main-only rework; !44464 (SnapAlloc) is not in main, and no 2026 comm |
| D13.12 | live | VXL1, VYD13, VYD20, VYD22, VYD24, VYL1 … (11) | The DirectX 12 probe on the owner's phone (2 Dec 2026, F7 Wine 7014) reports Wine 11.0 and machine 0xaa64, the probe itself being x86-64 code run by the emulato |
| D14.9 | live | VHL2, VID2, VIL1, VMD28, VPD5, YXD6 … (11) | In FauxVkDB's A830 lists, neither Samsung stock build of Qualcomm's driver (Android 16, from S25 phones; One UI 9, also from another owner's Fold 7) lists pipel |
| D14.13 | live | VBD4, VCD9, VFD7, VKD12, VMD28, VND24 … (11) | DXGI reports the largest device-local heap as video memory and, when there is no non-local heap (a phone), the same figure again as shared memory. The budget a  |
| D14.28 | live | VBD5, VDL2, VMD8, VMD9, VML4, XLD3 … (11) | DXVK 3.2's present timing needs VSync on, VK_EXT_present_timing with present_id2 and calibrated timestamps, and a window system that implements it: Gamescope's  |
| D14.30 | live | QDD4, VED15, VED20, VEL2, VKD1, VND12 … (11) | DXVK has one built-in profile for GTA V, 'GTA V performance issues', for an executable path ending in GTA5.exe: it sets d3d11.cachedDynamicResources=vi. There i |
| D14.34 | live | QFD1, VED17, VJD4, VND30, VOD18, VOD3 … (11) | Upstream DXVK supports no Android or mobile driver but takes general fixes (tiler mode, Adreno MSAA rules, ARM64EC and ARM64X builds, a fix found on Android). I |
| L14.18 | live | VHD6, VJD3, VJD8, VJL1, VKD13, VMD29 … (11) | Direct3D 11 feature levels under DXVK: Qualcomm's stock driver, with no sparse aliasing, stays below 12_0 (at most 11_1); Turnip, whose tiled resources work, ca |
| S14.1 | live | VBO1, VCO1, VED21, VEL1, VGO1, VKO1 … (11) | DXVK_LOG_LEVEL=info, for one run |
| S14.3 | live | VED15, VJD17, VKD14, VMD6, VMD7, VML2 … (11) | DXVK_CONFIG=dxgi.maxFrameRate=30 |

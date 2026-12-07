# The fold-in plan

Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).

**2,462 staged lines** wait, 0 of them failing the audit; 226 name no link. Not counted here: 15 that are a second staging of a fact (their Belongs to cell says "staged again as") and 123 claims the checkers rejected (X lines: kept so the same claim is not staged again, never folded in). 2 logic and conclusion lines that name no link are counted under the link most of the staged lines they follow from belong to, and 76 open items that name none under the link of the staged lines they name, or else of the slice they stand in. The phone's own runs (`2026-12-04-fold7-runs`, `2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.

## Room on each page

| Page | Bytes | Budget | Free | |
|---|---|---|---|---|
| `README.md` | 14,427 | 14,784 | 357 | **full** |
| `01-routes.md` | 54,582 | 57,344 | 2,762 | **full** |
| `01-routes.2.md` | 10,241 | 57,344 | 47,103 |  |
| `02-recompiled-ports.md` | 56,315 | 57,344 | 1,029 | **full** |
| `02-recompiled-ports.2.md` | 3,769 | 57,344 | 53,575 |  |
| `03-ocarina-runner.md` | 50,796 | 57,344 | 6,548 |  |
| `03-ocarina-runner.2.md` | 30,125 | 57,344 | 27,219 |  |
| `04-what-to-build.md` | 57,701 | 57,344 | -357 | **full** |
| `04-what-to-build.2.md` | 15,636 | 57,344 | 41,708 |  |
| `05-heat.md` | 59,882 | 57,344 | -2,538 | **full** |
| `05-heat.2.md` | 56,943 | 57,344 | 401 | **full** |
| `05-heat.3.md` | 56,336 | 57,344 | 1,008 | **full** |
| `05-heat.4.md` | 56,674 | 57,344 | 670 | **full** |
| `05-heat.5.md` | 56,332 | 57,344 | 1,012 | **full** |
| `05-heat.6.md` | 56,412 | 57,344 | 932 | **full** |
| `05-heat.7.md` | 32,867 | 57,344 | 24,477 |  |
| `06-ocarina-picture-and-build.md` | 56,703 | 57,344 | 641 | **full** |
| `06-ocarina-picture-and-build.2.md` | 43,250 | 57,344 | 14,094 |  |
| `07-thirty-fps-floor.md` | 59,819 | 57,344 | -2,475 | **full** |
| `07-thirty-fps-floor.2.md` | 56,124 | 57,344 | 1,220 | **full** |
| `07-thirty-fps-floor.3.md` | 44,346 | 57,344 | 12,998 |  |
| `08-gta-v-on-the-phone.md` | 57,782 | 57,344 | -438 | **full** |
| `08-gta-v-on-the-phone.2.md` | 16,274 | 57,344 | 41,070 |  |
| `09-next-data.md` | 39,941 | 57,344 | 17,403 |  |
| `10-phone-platform.md` | 58,756 | 57,344 | -1,412 | **full** |
| `10-phone-platform.2.md` | 56,982 | 57,344 | 362 | **full** |
| `10-phone-platform.3.md` | 36,014 | 57,344 | 21,330 |  |
| `11-gpu-and-qualcomm-driver.md` | 59,068 | 57,344 | -1,724 | **full** |
| `11-gpu-and-qualcomm-driver.2.md` | 56,444 | 57,344 | 900 | **full** |
| `11-gpu-and-qualcomm-driver.3.md` | 8,259 | 57,344 | 49,085 |  |
| `12-turnip-and-driver-loading.md` | 58,284 | 57,344 | -940 | **full** |
| `12-turnip-and-driver-loading.2.md` | 59,275 | 57,344 | -1,931 | **full** |
| `12-turnip-and-driver-loading.3.md` | 57,853 | 57,344 | -509 | **full** |
| `12-turnip-and-driver-loading.4.md` | 55,902 | 57,344 | 1,442 | **full** |
| `12-turnip-and-driver-loading.5.md` | 4,900 | 57,344 | 52,444 |  |
| `13-wine-proton-fex.md` | 58,359 | 57,344 | -1,015 | **full** |
| `13-wine-proton-fex.2.md` | 57,548 | 57,344 | -204 | **full** |
| `13-wine-proton-fex.3.md` | 57,007 | 57,344 | 337 | **full** |
| `13-wine-proton-fex.4.md` | 28,742 | 57,344 | 28,602 |  |
| `14-dxvk.md` | 59,768 | 57,344 | -2,424 | **full** |
| `14-dxvk.2.md` | 56,213 | 57,344 | 1,131 | **full** |
| `14-dxvk.3.md` | 22,544 | 57,344 | 34,800 |  |
| `15-vkd3d-proton.md` | 58,209 | 57,344 | -865 | **full** |
| `15-vkd3d-proton.2.md` | 16,761 | 57,344 | 40,583 |  |
| `16-gamenative-app.md` | 57,762 | 57,344 | -418 | **full** |
| `16-gamenative-app.2.md` | 17,707 | 57,344 | 39,637 |  |
| `17-gamenative-settings.md` | 58,028 | 57,344 | -684 | **full** |
| `17-gamenative-settings.2.md` | 14,177 | 57,344 | 43,167 |  |
| `18-banana-native.md` | 58,654 | 57,344 | -1,310 | **full** |
| `18-banana-native.2.md` | 56,663 | 57,344 | 681 | **full** |
| `18-banana-native.3.md` | 56,096 | 57,344 | 1,248 | **full** |
| `18-banana-native.4.md` | 7,008 | 57,344 | 50,336 |  |
| `19-dolphin-and-native-ports.md` | 57,953 | 57,344 | -609 | **full** |
| `19-dolphin-and-native-ports.2.md` | 56,515 | 57,344 | 829 | **full** |
| `19-dolphin-and-native-ports.3.md` | 46,129 | 57,344 | 11,215 |  |
| `20-measurement.md` | 56,443 | 57,344 | 901 | **full** |
| `20-measurement.2.md` | 54,864 | 57,344 | 2,480 | **full** |
| `research/STATE.md` | 29,960 | 32,768 | 2,808 |  |
| `research/STATE.fixes.md` | 7,406 | 57,344 | 49,938 |  |
| `research/STATE.open-items.md` | 14,040 | 57,344 | 43,304 |  |

A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain page N --write` opens: see the spine's "Growing The Chain". A first page's `## Pages` table is not counted. The spine's budget grows with the links (6 KB plus 432 bytes a link; a row may take 640). `research/STATE.md` (loaded into every session, 32 KB) keeps a summary of each of its topic pages (`research/STATE.<topic>.md`, 56 KB each), where the detail goes; a full topic page splits into a new topic (`f7 chain check`).

## What waits for each link

| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |
|---|---|---|---|---|---|---|
| 1 | 35 | 28 · 7 · 0 | 2026-12-04-queue-labels (31), 2026-12-04-queue (4) | 49,865 B | - | D1.1, D1.5, D1.8, D1.9, D1.10, D1.11, D1.12, D1.14 … |
| 2 | 26 | 19 · 5 · 2 | 2026-12-04-queue (13), 2026-12-04-queue-labels (10), pool (3) | 54,604 B | - | D2.2, D2.9, D2.13, D2.17, D2.22, D2.34, L2.13, C2.7 |
| 3 | 63 | 45 · 13 · 5 | 2026-12-04-queue-labels (57), 2026-12-04-queue (6) | 33,767 B | - | D3.7, D3.8, D3.9, D3.10, D3.11, D3.12, D3.13, D3.20 … |
| 4 | 23 | 19 · 3 · 1 | 2026-12-04-queue-labels (19), 2026-12-04-queue (4) | 41,351 B | - | D4.1, D4.2, D4.4, D4.5, D4.13, D4.14, D4.23, D4.24 … |
| 5 | 98 | 41 · 26 · 29 | 2026-12-04-queue-labels (66), 2026-12-04-queue (13), 2026-12-04-gemini-research (7) | 25,962 B | 1 | D5.1, D5.3, D5.8, D5.9, D5.10, D5.11, D5.13, D5.16 … |
| 6 | 23 | 14 · 6 · 3 | 2026-12-04-queue-labels (22), 2026-12-04-queue (1) | 14,735 B | - | D6.2, D6.4, D6.5, D6.11, D6.16, D6.18, D6.20, D6.22 … |
| 7 | 132 | 87 · 26 · 19 | 2026-12-04-queue-labels (98), 2026-12-04-queue (31), 2026-12-05-expert-measurement-gaps (2) | 11,743 B | 1 | D7.1, D7.2, D7.3, D7.4, D7.5, D7.7, D7.8, D7.9 … |
| 8 | 54 | 39 · 13 · 2 | 2026-12-04-queue-labels (29), 2026-12-04-queue (24), pool (1) | 40,632 B | - | D8.1, D8.2, D8.9, D8.10, D8.14, D8.15, D8.16, D8.17 … |
| 9 | 18 | 10 · 7 · 1 | 2026-12-04-queue-labels (11), 2026-12-04-queue (5), 2026-12-05-expert-measurement-gaps (1) | 17,403 B | - | O9.1, O9.2, O9.5, O9.6, O9.8 |
| 10 | 225 | 186 · 20 · 19 | 2026-12-04-queue-labels (195), 2026-12-04-queue (18), 2026-12-04-gemini-research (5) | 20,280 B | 2 | D10.1, D10.4, D10.6, D10.8, D10.9, D10.11, D10.14, D10.15 … |
| 11 | 279 | 220 · 40 · 19 | 2026-12-04-queue-labels (202), 2026-12-04-queue (68), 2026-12-05-fold7-reads (5) | 48,261 B | 2 | D11.1, D11.2, D11.3, D11.4, D11.6, D11.7, D11.8, D11.9 … |
| 12 | 373 | 340 · 26 · 7 | 2026-12-04-queue (185), 2026-12-04-queue-mesa-link12 (97), 2026-12-04-queue-labels (82) | 50,506 B | 2 | D12.2, D12.3, D12.7, D12.8, D12.9, D12.10, D12.11, D12.12 … |
| 13 | 247 | 211 · 28 · 8 | 2026-12-04-queue (187), 2026-12-04-queue-labels (48), pool (12) | 27,720 B | 2 | D13.1, D13.2, D13.5, D13.9, D13.10, D13.12, D13.14, D13.15 … |
| 14 | 483 | 405 · 56 · 22 | 2026-12-04-queue (451), 2026-12-04-queue-labels (23), pool (8) | 33,507 B | 4 | D14.1, D14.2, D14.3, D14.4, D14.5, D14.6, D14.7, D14.8 … |
| 15 | 58 | 45 · 10 · 3 | 2026-12-04-queue (29), 2026-12-04-queue-labels (28), pool (1) | 39,718 B | - | D15.1, D15.3, D15.5, D15.8, D15.10, D15.18, D15.20, D15.22 … |
| 16 | 49 | 45 · 4 · 0 | 2026-12-04-queue-labels (35), 2026-12-04-queue (10), pool (4) | 39,219 B | - | D16.1, D16.2, D16.7, D16.10, D16.12, D16.13, D16.16, D16.17 … |
| 17 | 72 | 62 · 10 · 0 | 2026-12-04-queue-labels (39), 2026-12-04-queue (32), pool (1) | 42,483 B | - | D17.1, D17.2, D17.3, D17.5, D17.6, D17.8, D17.15, D17.16 … |
| 18 | 243 | 201 · 27 · 15 | 2026-12-04-queue-labels (194), 2026-12-04-queue (39), pool (10) | 50,955 B | 2 | D18.1, D18.2, D18.3, D18.4, D18.7, D18.10, D18.11, D18.12 … |
| 19 | 314 | 275 · 28 · 11 | 2026-12-04-queue (280), 2026-12-04-queue-labels (33), pool (1) | 11,435 B | 2 | D19.2, D19.3, D19.4, D19.6, D19.7, D19.8, D19.9, D19.10 … |
| 20 | 0 | 0 · 0 · 0 | - | 3,381 B (full) | - | - |

*Waiting* counts a line once per link it names, so a line bound for two links counts twice. *Pages to add*: continuation pages the waiting lines would need at about 120 bytes a row beside the text.

## Chain lines a staged line says it contradicts, corrects, updates or answers

24 chain lines, in link order. These are where the chain moves or must be defended: compare each with the staged lines before folding in; the newest evidence wins and the phone's own logs win over everything (a staged line can be the older one, and says so). Read from the words of each staged line's Belongs to cell, so a contradiction worded another way is not here: [2026-12-04-queue/README.md](2026-12-04-queue/README.md), "What changes", lists those found by reading.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| D3.10 | live | TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.12 | partly replaced | KDD25 | **Partly replaced by D3.21, D3.26.** Its "a driver change resets that cache" holds only for a driver with no cache of its own yet, or a new build of one: Banana |
| S5.1 | live | QAD38 | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec Refined by D5.141. Refined by L5.66. Refined by D5.347. Refined by D5.424. |
| D7.25 | live | TVD7 | Cold against sustained in GTA V. The one phone with both figures, the Xiaomi 17T Pro (cooling not stated), ran scripted city driving at about 0.7–0.8 of its ben |
| D8.10 | live | TUD23 | `steam-cdkey`, signed in to the owning account, got `Fail` from Steam for 271590 (Legacy) and 3240220 (Enhanced), twice on 1 Dec |
| D10.20 | live | UYD2 | LLVM's `oryon-1` CPU model is Armv8.6-A plus NEON, crypto (AES, SHA2, SHA3, SM4), CRC, LSE atomics, RCPC, RDM, DotProd, I8MM, BF16, JS conversion, pointer authe |
| D10.33 | live | JCD20 | What such a trace cannot show: AOSP lets Perfetto record vendor events such as Qualcomm's kgsl/* only on userdebug or eng builds, so on a retail phone they are  |
| D10.38 | live | KBD23 | 16 KB pages: Google Play requires 16 KB support from apps that target API 35 or newer and from 1 Feb 2027 will not accept updates without it. NDK r28+ aligns fo |
| D10.43 | live | TJD7 | Fold 7 updates install in the background into the other A/B slot, and a restart switches to it (Sammy Fans, Aug 2025; report 13) |
| C10.1 | live | UED23, URD1 | **Do not update the firmware yet.** It is one-way (binary 5 to 14 for good), gives the GPU almost nothing (no new clock control), likely keeps Samsung's CPU lim |
| C10.9 | live | ULD13 | adb can change little: Game Mode votes for game-category apps, the phantom-process limit and fold-state tests. Leave Developer options › Experimental: Enable AN |
| D11.21 | live | WID15 | Memory and limits on .39: an image heap of 15,103 MiB, equal to MemTotal (line 368); guest memory type 6 (0xf: device local, host visible, coherent and cached)  |
| D11.47 | live | WIL4 | The DirectX 12 probe on this phone (Turnip, D8.27) printed 'Adreno (TM) 830 (), vendor 0x5143, device 0x0001', unexplained in the Adreno report (that 0x44050001 |
| C12.2 | live | YWD1 | Driver per app. GameNative: Wrapper with Turnip Gen8 V30, the baseline the probe passed on. Banana Native: System. Dolphin: System, where it applies its Qualcom |
| D13.18 | live | VUD16 | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| L13.17 | replaced | VVD12, VVL1 | **Replaced by L13.41.** Was: "Android kernels do not fill `TPIDRRO_EL0` [inferred], so on this phone RDTSCP and RDPID keep FEX's slow path." |
| D14.26 | live | VML2 | **From 3.2 the sign is ignored (D14.62).** DXVK's limiter is dxvk.maxFrameRate or, for Direct3D 10 and 11, dxgi.maxFrameRate (for 12, O14.10); dxvk.maxFrameRate |
| D14.31 | live | VED13 | **Also `trace` (D14.63).** DXVK_LOG_LEVEL takes none, error, warn, info (the default) or debug. Under Wine DXVK writes to Wine's debug output (stderr only witho |
| D14.41 | live | VKL1 | DXVK 2.5 also rewrote memory: a new allocator and, in Direct3D 11, a staging throttle: 48 MiB of staging or discard memory since the last flush forces a submiss |
| O15.3 | live | ULD1 | The probe on the first VKD3D-Proton after 3.1 that GameNative offers (3.2, or a build with the flipped descriptor-heap default). |
| D18.12 | live | TYD1 | Recommended (a card on the game's page) sets for Ocarina the system driver only on Qualcomm's own driver (ID 8) from 0x80320000, the Performance preset and Full |
| D18.23 | live | TQD29 | Since v0.3.51 (22 Nov) the cap also sets the GPU's minimum clock and the power hint ('less heat'; report 13 credits PR #548); no floor-only heat or power figure |
| D19.10 | live | QOD5 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| S19.1 | live | QND8 | Dolphin 2609b or newer (2603a is installed) |

## Chain lines the staged evidence touches most

A line named by several staged lines is where the chain most likely moves. Compare each before folding in; the newest evidence wins and the phone's own logs win over everything.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| C14.4 | live | JHL1, JMD1, JML1, JMO1, QED6, QEO2 … (27) | Keep DXVK 2.4.1-gplasync for GTA V's first runs; then test one version per session from cool starts: gplasync 2.7.1-1, then 3.1.1, then 3.2 only if 3.1.1 is at  |
| D14.32 | live | JMD1, UUL2, VBD2, VBD8, VBL1, VED6 … (19) | The log lines that answer this link, in today's code: 'Found config env:' and 'Effective configuration:' (what DXVK_CONFIG delivered); the device block ('Driver |
| D11.35 | live | KCD12, UED18, UED19, UED20, UEL2, UHD11 … (18) | Only newer silicon has these: the Adreno 840's 18 MiB of GMEM (830: 12), reg_size_vec4 128 (830: 96), the GMU clock-control flag in Qualcomm's KGSL list, UBWC 6 |
| D7.29 | live | NQD1, TQD5, TQL1, TRD24, TSD1, TSD17 … (15) | What an update to Android 17 would bring to a session, none of it before the update: a per-app memory limit (per process on One UI 9's base `CP2A.260605.016`, a |
| D3.11 | partly replaced | KBD13, KBD18, KBD9, KBL2, KCD14, KDD8 … (14) | **Partly replaced by D18.107, D10.166.** Was: "Memory: the game reserves a 9 GiB pool (6.20 GiB startup heap) and holds about 9–10 GB on a 12 GB phone. Android' |
| D10.32 | live | JAD6, JAD7, JBD8, JBD9, JBL2, JCD11 … (13) | A 60-second Perfetto trace needs no root: GPU frequency, GPU work periods, GPU memory, thermal temperatures and cooling-device changes, plus SurfaceFlinger's fr |
| D14.4 | live | VBD7, VHD9, VID12, VMD22, VMD27, VMD30 … (13) | DXVK tells Turnip (Vulkan driver ID 18) from Qualcomm's own driver (ID 8). Of the two, only Qualcomm's driver gets VK_EXT_multi_draw switched off ('broken on so |
| D14.19 | live | UUD11, VHD11, VHD12, VHD7, VHL1, VID3 … (13) | DXVK's state cache was removed in 2.7; GameNative's 2.4.1-gplasync keeps it with DXVK_GPLASYNCCACHE=1, and gplasync dropped that option in v2.7-1. DXVK 3.0 adde |
| C10.1 | live | KCD15, NSD1, QBD10, TJL3, TKO1, TSD45 … (12) | **Do not update the firmware yet.** It is one-way (binary 5 to 14 for good), gives the GPU almost nothing (no new clock control), likely keeps Samsung's CPU lim |
| D14.7 | live | JGD2, VHD2, VHD4, VMD30, VND10, VND23 … (12) | On both Adreno drivers DXVK binds resources with legacy descriptor sets ('Binding model: Legacy'). Descriptor heaps are kept only on RADV, NVK, llvmpipe, ANV an |
| S14.6 | live | JGD1, VHD18, VHD5, VID9, VIL3, VJD1 … (12) | One-subsystem switches: dxvk.enableGraphicsPipelineLibrary, enableDescriptorHeap/Buffer, d3d11.relaxedBarriers, reproducibleCommandStream, DXVK_SHADER_CACHE=0,  |
| D7.23 | partly replaced | KCD14, KCD18, THO1, TKD7, TSD6, UBD5 … (11) | **Partly replaced by D10.166.** Was: "The memory-map crash. Linux allows a process 65,530 memory maps by default, and Qualcomm's driver fills them with host blo |
| D11.36 | live | UGD10, UHD27, UHD28, UHD29, UHD31, UHL5 … (11) | The AQE, two helper cores for binning and low-priority compute, is on for the 830 in Qualcomm's and Samsung's kernel sources (gen80000_aqe.fw), and both define  |
| D14.1 | live | QFD6, QFD8, QFL1, VBD1, VBD2, VBD9 … (11) | DXVK's gate is Vulkan 1.3, not 1.4 (DxvkVulkanApiVersion is VK_API_VERSION_1_3). A GPU is refused only if it reports less than 1.3, has no graphics queue, lacks |
| D14.22 | live | VBD6, VCD12, VJD12, VJL2, VKL1, VKL3 … (11) | GameNative's default, 2.4.1-gplasync, predates DXVK's timeline semaphores and all of its tiler work (2.6 on); it keeps the state cache and async compilation, an |
| L14.18 | partly replaced | VHD6, VJD3, VJD8, VJL1, VKD13, VMD29 … (11) | **Partly replaced by L15.23.** Was: "Direct3D 11 feature levels under DXVK: Qualcomm's stock driver, with no sparse aliasing, stays below 12_0 (at most 11_1); T |
| D1.9 | partly replaced | JFD4, JFL1, KMD5, KZD26, TPD9, TRD13 … (10) | **Partly replaced by D1.29.** Was: "The one controlled test (tarikbc/gtav-android: AYN Thor, 8 Gen 2, 16 GB, fan-cooled at 86–88 °C, GameNative 1.3.0, Legacy 1. |
| D7.11 | live | KBD18, KRD17, KSD4, TPD5, TRD23, TSD4 … (10) | On a 12 GB AYN Odin 2 (Adreno 740, Android 13, Turnip; Banana Native test builds, 27 Nov 2026) Ocarina was killed by Android's low-memory killer 15.5–20.5 minut |
| D10.28 | live | JAD12, JAD8, KZD1, KZD17, KZL4, TMD2 … (10) | Readable on a retail Fold 7 without root: logcat, the tombstones in `adb bugreport`, and `dumpsys` of SurfaceFlinger, gfxinfo, thermalservice, performance_hint  |
| B10.4 | live | JAD6, JAL5, JBD7, JCD13, JCD16, JCD17 … (10) | `f7 trace`: send the Perfetto config for one 60-second window and pull the trace into the session folder, never the repository |
| D11.6 | live | UFD5, UFD6, UFL1, UGD13, UGD7, UGD8 … (10) | Memory (DDR) request per step, same files (D11.46), default (range) in MHz: 1,050–1,200 MHz 4,761 (fixed); 967 4,224 (to 4,761); 832–900 4,224 (from 2,736); 734 |
| C11.5 | partly replaced | FRL4, FRL8, JCL1, JCL3, QBD12, QBL3 … (10) | On this firmware the shell's gpuclk is refused, so for now the GPU clock comes only from apps' own logs; for a GameNative run the kit has none. A clock at its c |
| D13.18 | live | UXD6, UXD8, UYL2, VTD2, VTD3, VUD16 … (10) | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| D14.6 | live | VFD24, VOD10, VOD11, XQD1, ZAD16, ZAD18 … (10) | In tiler mode DXVK records each render pass into a secondary command buffer, so a later clear, discard or resolve can still change its load and store operations |
| D14.15 | live | VBD6, VBO1, VED6, VEL1, VKD16, VKD18 … (10) | The DirectX 12 probe loaded a native dxgi.dll, DXVK's: GameNative unpacks it from the container's DXVK archive (D15.40). So DXVK's DXGI has already run on the p |
| D14.30 | live | JGD8, JGD9, VED15, VED20, VEL2, VKD1 … (10) | DXVK has one built-in profile for GTA V, 'GTA V performance issues', for an executable path ending in GTA5.exe: it sets d3d11.cachedDynamicResources=vi. There i |
| D14.34 | live | QFD1, VED17, VJD4, VND30, VOD18, VOD3 … (10) | Upstream DXVK supports no Android or mobile driver but takes general fixes (tiler mode, Adreno MSAA rules, ARM64EC and ARM64X builds, a fix found on Android). I |
| C14.3 | live | JHL1, VBL2, VHL2, VIL1, VIL2, VOD17 … (10) | Turnip, GameNative's default V30, stays the driver for DXVK, for pipeline libraries and a live memory budget; Qualcomm's driver is the Direct3D 11 fallback for  |
| D18.27 | live | KBD20, KDD12, TAD25, TDD10, TDD15, TQD17 … (10) | The panel's refresh rate on 1 Dec (the 23:30 session, thermal status 4) moved between about 30 and 120 Hz: the cover panel fell to about 30 Hz after each 30 fps |
| D18.28 | live | TAD25, TDD15, TQD24, TSD23, TSO3, UHD1 … (10) | Three untested routes to hold the panel at 30 Hz, one per cool session: DM_VK_FRAME_RATE_COMPAT=1 (a vote touch boost spares) or DM_VK_FRAME_RATE_TOUCH=0 (touch |
| D2.9 | partly replaced | QED3, QEL2, UXD12, UXD4, UXL1, VUL3 … (9) | **Partly replaced by D10.173.** Was: "The Snapdragon 8 Elite's CPU has no SVE (from a public feature table; the SVE flag has not been read from the phone), so F |
| D3.21 | live | KDD20, KJD2, KUD3, KUL1, TJL3, TKL1 … (9) | Banana Native v0.3.54 keeps one pipeline cache file per driver in the game's temporary folder (`vk_pipelines[-<driver>]-fp0.bin`): a custom driver, named by its |
| C7.3 | live | JEL1, JFD4, JFL1, QED5, TUD9, VJL3 … (9) | GTA V Legacy: cap 30 with GameNative's FPS limiter, the game's VSync off, Automatic FPS reduction off; ntsync, Multiblock and TSO on |
| D11.3 | live | TFD5, TFL3, UGD13, UJD16, UJD22, UJD25 … (9) | Samsung's SM8750 kernel tree (the Galaxy S25+ source; two S25 releases agree, D11.46) gives 15 GPU steps: 1,200, 1,100, 1,050, 967, 900, 832, 734, 660, 607, 525 |
| D11.7 | live | KLD3, UHD14, UHD37, UHL4, UJD4, UJD5 … (9) | In GB/s at the default request (× 4 bytes × 4 channels): about 76 at 1,050–1,200 MHz, 68 at 832–967, 51 at 734, 34 at 607–660, 25 at 389–525, 22 at 342 and 9 at |
| D11.12 | partly replaced | FRD19, FRL4, JCD4, JCL1, JCL3, JCO2 … (9) | **Partly replaced by D11.107: the adb shell reads the GPU's clock and cap as `clock_mhz` and `max_clock_mhz`; only `gpuclk` is refused.** Was: "Apps read the GP |
| D11.44 | live | KCD23, KCD24, TXD6, UGD25, UGD29, UGD30 … (9) | Qualcomm's 8 Elite brief lists AFME 2.1 frame generation, Game Super Resolution (SGSR), Adaptive Game Configuration, a post-processing accelerator and a shadow  |
| D11.46 | live | TFD5, UGD10, UHD25, WID20, WIL4, WJD2 … (9) | In D10.50's shared tree (three releases, GPU files byte-identical), chip revision 1 (version 0x10000) gets gen8_0_0, 'Adreno830', 0x44050000 and tables topping  |
| D13.23 | partly replaced | UYD2, VTD1, VTL1, VTO1, VUL3, VXD23 … (9) | **Partly replaced by D10.173.** Was: "The Snapdragon 8 Elite's (SM8750) CPU flags in hrw's `arm-socs-table`, built from submitted `/proc/cpuinfo`, include sha2, |
| D14.13 | live | VBD4, VKD12, VMD28, VND24, VNL1, VOD12 … (9) | **The two options lower only the adapter description, not the budget (D14.63).** DXGI reports the largest device-local heap as video memory and, when there is n |

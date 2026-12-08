# The fold-in plan

Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).

**1,009 staged lines** wait, 0 of them failing the audit; 228 name no link. Not counted here: 2 that are a second staging of a fact (their Belongs to cell says "staged again as") and 123 claims the checkers rejected (X lines: kept so the same claim is not staged again, never folded in). 2 logic and conclusion lines that name no link are counted under the link most of the staged lines they follow from belong to, and 6 open items that name none under the link of the staged lines they name, or else of the slice they stand in. The phone's own runs (`2026-12-04-fold7-runs`, `2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.

## Room on each page

| Page | Bytes | Budget | Free | |
|---|---|---|---|---|
| `README.md` | 14,779 | 14,784 | 5 | **full** |
| `01-routes.md` | 57,373 | 57,344 | -29 | **full** |
| `01-routes.2.md` | 11,916 | 57,344 | 45,428 |  |
| `02-recompiled-ports.md` | 59,400 | 57,344 | -2,056 | **full** |
| `02-recompiled-ports.2.md` | 4,329 | 57,344 | 53,015 |  |
| `03-ocarina-runner.md` | 53,522 | 57,344 | 3,822 |  |
| `03-ocarina-runner.2.md` | 32,435 | 57,344 | 24,909 |  |
| `04-what-to-build.md` | 61,102 | 57,344 | -3,758 | **full** |
| `04-what-to-build.2.md` | 30,958 | 57,344 | 26,386 |  |
| `05-heat.md` | 61,437 | 57,344 | -4,093 | **full** |
| `05-heat.2.md` | 59,980 | 57,344 | -2,636 | **full** |
| `05-heat.3.md` | 59,278 | 57,344 | -1,934 | **full** |
| `05-heat.4.md` | 60,866 | 57,344 | -3,522 | **full** |
| `05-heat.5.md` | 61,079 | 57,344 | -3,735 | **full** |
| `05-heat.6.md` | 57,864 | 57,344 | -520 | **full** |
| `05-heat.7.md` | 45,051 | 57,344 | 12,293 |  |
| `06-ocarina-picture-and-build.md` | 59,289 | 57,344 | -1,945 | **full** |
| `06-ocarina-picture-and-build.2.md` | 49,018 | 57,344 | 8,326 |  |
| `07-thirty-fps-floor.md` | 61,279 | 57,344 | -3,935 | **full** |
| `07-thirty-fps-floor.2.md` | 60,763 | 57,344 | -3,419 | **full** |
| `07-thirty-fps-floor.3.md` | 59,644 | 57,344 | -2,300 | **full** |
| `07-thirty-fps-floor.4.md` | 17,863 | 57,344 | 39,481 |  |
| `08-gta-v-on-the-phone.md` | 59,097 | 57,344 | -1,753 | **full** |
| `08-gta-v-on-the-phone.2.md` | 26,469 | 57,344 | 30,875 |  |
| `09-next-data.md` | 52,829 | 57,344 | 4,515 |  |
| `10-phone-platform.md` | 60,809 | 57,344 | -3,465 | **full** |
| `10-phone-platform.2.md` | 60,077 | 57,344 | -2,733 | **full** |
| `10-phone-platform.3.md` | 59,450 | 57,344 | -2,106 | **full** |
| `10-phone-platform.4.md` | 57,748 | 57,344 | -404 | **full** |
| `10-phone-platform.5.md` | 9,442 | 57,344 | 47,902 |  |
| `11-gpu-and-qualcomm-driver.md` | 61,401 | 57,344 | -4,057 | **full** |
| `11-gpu-and-qualcomm-driver.2.md` | 59,397 | 57,344 | -2,053 | **full** |
| `11-gpu-and-qualcomm-driver.3.md` | 57,860 | 57,344 | -516 | **full** |
| `11-gpu-and-qualcomm-driver.4.md` | 60,934 | 57,344 | -3,590 | **full** |
| `11-gpu-and-qualcomm-driver.5.md` | 40,063 | 57,344 | 17,281 |  |
| `12-turnip-and-driver-loading.md` | 61,058 | 57,344 | -3,714 | **full** |
| `12-turnip-and-driver-loading.2.md` | 61,430 | 57,344 | -4,086 | **full** |
| `12-turnip-and-driver-loading.3.md` | 61,434 | 57,344 | -4,090 | **full** |
| `12-turnip-and-driver-loading.4.md` | 61,415 | 57,344 | -4,071 | **full** |
| `12-turnip-and-driver-loading.5.md` | 59,560 | 57,344 | -2,216 | **full** |
| `12-turnip-and-driver-loading.6.md` | 37,503 | 57,344 | 19,841 |  |
| `13-wine-proton-fex.md` | 60,797 | 57,344 | -3,453 | **full** |
| `13-wine-proton-fex.2.md` | 60,464 | 57,344 | -3,120 | **full** |
| `13-wine-proton-fex.3.md` | 60,875 | 57,344 | -3,531 | **full** |
| `13-wine-proton-fex.4.md` | 58,954 | 57,344 | -1,610 | **full** |
| `13-wine-proton-fex.5.md` | 28,951 | 57,344 | 28,393 |  |
| `14-dxvk.md` | 61,385 | 57,344 | -4,041 | **full** |
| `14-dxvk.2.md` | 60,180 | 57,344 | -2,836 | **full** |
| `14-dxvk.3.md` | 60,407 | 57,344 | -3,063 | **full** |
| `14-dxvk.4.md` | 58,423 | 57,344 | -1,079 | **full** |
| `14-dxvk.5.md` | 58,701 | 57,344 | -1,357 | **full** |
| `14-dxvk.6.md` | 38,812 | 57,344 | 18,532 |  |
| `15-vkd3d-proton.md` | 59,870 | 57,344 | -2,526 | **full** |
| `15-vkd3d-proton.2.md` | 31,466 | 57,344 | 25,878 |  |
| `16-gamenative-app.md` | 60,039 | 57,344 | -2,695 | **full** |
| `16-gamenative-app.2.md` | 50,881 | 57,344 | 6,463 |  |
| `17-gamenative-settings.md` | 60,021 | 57,344 | -2,677 | **full** |
| `17-gamenative-settings.2.md` | 46,448 | 57,344 | 10,896 |  |
| `18-banana-native.md` | 61,386 | 57,344 | -4,042 | **full** |
| `18-banana-native.2.md` | 61,169 | 57,344 | -3,825 | **full** |
| `18-banana-native.3.md` | 61,380 | 57,344 | -4,036 | **full** |
| `18-banana-native.4.md` | 59,616 | 57,344 | -2,272 | **full** |
| `18-banana-native.5.md` | 60,520 | 57,344 | -3,176 | **full** |
| `18-banana-native.6.md` | 17,766 | 57,344 | 39,578 |  |
| `19-dolphin-and-native-ports.md` | 60,367 | 57,344 | -3,023 | **full** |
| `19-dolphin-and-native-ports.2.md` | 60,077 | 57,344 | -2,733 | **full** |
| `19-dolphin-and-native-ports.3.md` | 60,790 | 57,344 | -3,446 | **full** |
| `19-dolphin-and-native-ports.4.md` | 58,237 | 57,344 | -893 | **full** |
| `19-dolphin-and-native-ports.5.md` | 34,393 | 57,344 | 22,951 |  |
| `20-measurement.md` | 58,004 | 57,344 | -660 | **full** |
| `20-measurement.2.md` | 59,391 | 57,344 | -2,047 | **full** |
| `20-measurement.3.md` | 11,701 | 57,344 | 45,643 |  |
| `research/STATE.md` | 30,893 | 32,768 | 1,875 |  |
| `research/STATE.fixes.md` | 10,928 | 57,344 | 46,416 |  |
| `research/STATE.history.md` | 8,593 | 57,344 | 48,751 |  |
| `research/STATE.open-items.md` | 22,652 | 57,344 | 34,692 |  |
| `research/STATE.phone.md` | 7,659 | 57,344 | 49,685 |  |

A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain page N --write` opens: see the spine's "Growing The Chain". A first page's `## Pages` table is not counted. The spine's budget grows with the links (6 KB plus 432 bytes a link; a row may take 640). `research/STATE.md` (loaded into every session, 32 KB) keeps a summary of each of its topic pages (`research/STATE.<topic>.md`, 56 KB each), where the detail goes; a full topic page splits into a new topic (`f7 chain check`).

## What waits for each link

| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |
|---|---|---|---|---|---|---|
| 1 | 2 | 1 · 1 · 0 | 2026-12-04-queue-labels (2) | 45,399 B | - | D1.9, D1.14 |
| 2 | 14 | 11 · 2 · 1 | 2026-12-04-queue (7), 2026-12-04-queue-labels (4), pool (3) | 50,959 B | - | D2.9, D2.22, D2.34 |
| 3 | 13 | 11 · 2 · 0 | 2026-12-04-queue-labels (12), 2026-12-04-queue (1) | 28,731 B | - | D3.8, D3.9, D3.10, D3.11, D3.12, D3.20, L3.23, L3.25 … |
| 4 | 35 | 31 · 1 · 3 | 2026-12-08-code-reads (24), 2026-12-08-gemini-security (5), 2026-12-04-queue-labels (3) | 22,628 B | - | D4.2, D4.14, D4.21, D4.23, D4.24, D4.25, D4.29, D4.30 … |
| 5 | 40 | 17 · 16 · 5 | 2026-12-04-queue-labels (17), 2026-12-04-gemini-research (7), 2026-12-04-queue (5) | -4,147 B | 1 | D5.3, D5.9, D5.10, D5.13, D5.16, D5.24, D5.25, D5.27 … |
| 6 | 2 | 1 · 1 · 0 | 2026-12-04-queue-labels (2) | 6,381 B | - | D6.2, C6.2 |
| 7 | 26 | 15 · 9 · 2 | 2026-12-04-queue-labels (20), 2026-12-05-expert-measurement-gaps (2), 2026-12-08-code-reads (2) | 29,827 B | - | D7.5, D7.8, D7.11, D7.14, D7.15, D7.23, D7.25, D7.30 … |
| 8 | 13 | 11 · 2 · 0 | 2026-12-04-queue (6), 2026-12-04-queue-labels (5), 2026-12-08-gemini-profiling (1) | 29,122 B | - | D8.9, D8.10, D8.16, D8.17, D8.24, D8.27, L8.9 |
| 9 | 7 | 2 · 5 · 0 | 2026-12-04-queue-labels (4), 2026-12-04-queue (1), 2026-12-05-expert-measurement-gaps (1) | 4,515 B | - | O9.2, O9.5, O9.6, O9.21, O9.22 |
| 10 | 19 | 16 · 3 · 0 | 2026-12-04-queue-labels (7), 2026-12-04-gemini-research (5), 2026-12-08-gemini-profiling (4) | 39,194 B | - | D10.14, D10.20, D10.32, D10.38, D10.51, D10.191, C10.1, B10.4 |
| 11 | 31 | 23 · 6 · 2 | 2026-12-08-code-reads (11), 2026-12-04-queue-labels (7), 2026-12-04-queue (4) | 7,065 B | - | D11.7, D11.12, D11.14, D11.28, D11.34, D11.35, D11.36, D11.37 … |
| 12 | 210 | 206 · 2 · 2 | 2026-12-04-queue-mesa-link12 (97), 2026-12-04-queue (80), 2026-12-04-queue-labels (20) | 1,664 B | 1 | D12.2, D12.3, D12.5, D12.9, D12.10, D12.12, D12.14, D12.15 … |
| 13 | 105 | 98 · 6 · 1 | 2026-12-04-queue (84), pool (12), 2026-12-04-queue-labels (8) | 16,679 B | 1 | D13.17, D13.18, D13.23, D13.29, D13.35, D13.42, D13.49, D13.51 … |
| 14 | 144 | 132 · 11 · 1 | 2026-12-04-queue (111), 2026-12-08-code-reads (13), 2026-12-04-queue-labels (10) | 6,156 B | 1 | D14.1, D14.2, D14.3, D14.4, D14.6, D14.7, D14.9, D14.12 … |
| 15 | 17 | 11 · 3 · 3 | 2026-12-04-queue (7), 2026-12-04-queue-labels (6), 2026-12-08-gemini-profiling (3) | 23,352 B | - | D15.5, D15.8, D15.12, D15.22, D15.24, D15.40, D15.41, D15.43 … |
| 16 | 17 | 17 · 0 · 0 | 2026-12-08-code-reads (7), pool (5), 2026-12-04-queue-labels (4) | 3,768 B | 1 | D16.2, D16.9, D16.21, D16.23, D16.32, D16.47, D16.48 |
| 17 | 17 | 17 · 0 · 0 | 2026-12-08-code-reads (11), 2026-12-04-queue (4), 2026-12-04-queue-labels (1) | 8,219 B | - | D17.6, D17.12, D17.15, D17.26, D17.33, D17.40, D17.41, D17.44 … |
| 18 | 42 | 32 · 8 · 2 | 2026-12-04-queue-labels (27), pool (11), 2026-12-08-gemini-security (2) | 22,227 B | - | D18.2, D18.3, D18.23, D18.24, D18.25, D18.29, D18.37, D18.46 … |
| 19 | 119 | 119 · 0 · 0 | 2026-12-04-queue (115), 2026-12-04-queue-labels (3), pool (1) | 12,856 B | 1 | D19.4, D19.7, D19.9, D19.10, D19.13, D19.14, D19.16, D19.26 … |
| 20 | 0 | 0 · 0 · 0 | - | 42,936 B | - | - |

*Waiting* counts a line once per link it names, so a line bound for two links counts twice. *Pages to add*: continuation pages the waiting lines would need at about 120 bytes a row beside the text.

## Chain lines a staged line says it contradicts, corrects, updates or answers

36 chain lines, in link order. These are where the chain moves or must be defended: compare each with the staged lines before folding in; the newest evidence wins and the phone's own logs win over everything (a staged line can be the older one, and says so). Read from the words of each staged line's Belongs to cell, so a contradiction worded another way is not here: [2026-12-04-queue/README.md](2026-12-04-queue/README.md), "What changes", lists those found by reading.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| D3.10 | live | TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.12 | partly replaced | KDD25 | **Partly replaced by D3.21, D3.26.** Its "a driver change resets that cache" holds only for a driver with no cache of its own yet, or a new build of one: Banana |
| D4.21 | live | WD1, WD2, WD3, WD4, WD5 | What one Android app cannot do to another, by Android's documentation: inject a Vulkan layer into it, choose its GPU driver, create its ADPF performance-hint se |
| D4.23 | live | WD10, WD6, WD7, WD8, WD9 | Licences and keys, as corrected on 2 Dec 2026: GameNative GPL-3.0, Dolphin GPL-2.0-or-later, Wine LGPL-2.1+, FEX MIT. Banana Native's Android app is GPL-3.0-or- |
| D4.24 | partly replaced | WD11, WD12, WD4 | **Partly replaced by D18.50, D4.74** (Banana Native documents a launch; `<queries>` is needed only to look an app up or start or bind its service, not to start  |
| D4.25 | live | WD13, WD14 | ES-DE, a front-end, starts Android apps from rules with placeholders (an extra per key, the game file as a content URI) and takes extra rules in ES-DE/custom_sy |
| D4.29 | partly replaced | WD15 | **Partly replaced by D4.71, D18.3, D4.77, D4.78:** Android already refuses another key in the same package, so a pin adds only against look-alike mirrors and a  |
| D4.30 | live | WD16, WD17 | The study's shared services: the heat policy (caps on divisors of 120 Hz, a step down at headroom 0.80, Automatic 20 fps outdoors or when warm, start cool) is a |
| D4.31 | live | WD18, WD19, WD5 | Banana Native reads DM_ switches from text files as well as from its menus: `env.txt` (every game) and `env-<title ID>.txt` (one game) in the app's external fil |
| D4.32 | live | WD20 | Hokkaido 0.7.0 and 0.7.1 choose the engine per game: Game properties › Engine: Auto, Hokkaido or Banana Native. Auto runs the Hokkaido engine unless Banana Nati |
| D4.37 | live | WD21, WD22, WD24 | The Android 17 crash that GameNative PR #2520 fixes: on a Pixel 10 Pro XL with an Android 17 beta the app stops 1 s after start with "SIGILL / ILL_ILLOPC at lib |
| D4.39 | live | WD25 | Gemini's raw report 10 also plans a Turnip of its own, "Fold7-Turnip": Banners-Turnip's A8xx base plus nine patches, among them the One UI UBWC hint, 64 KiB com |
| S5.1 | live | QAD38 | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec Refined by D5.141. Refined by L5.66. Refined by D5.347. Refined by D5.424. |
| D7.25 | live | TVD7 | Cold against sustained in GTA V. The one phone with both figures, the Xiaomi 17T Pro (cooling not stated), ran scripted city driving at about 0.7–0.8 of its ben |
| D10.20 | live | UYD2 | LLVM's `oryon-1` CPU model is Armv8.6-A plus NEON, crypto (AES, SHA2, SHA3, SM4), CRC, LSE atomics, RCPC, RDM, DotProd, I8MM, BF16, JS conversion, pointer authe |
| D10.38 | live | KBD23 | 16 KB pages: Google Play requires 16 KB support from apps that target API 35 or newer and from 1 Feb 2027 will not accept updates without it. NDK r28+ aligns fo |
| D11.7 | live | GD1, GD2, GD3 | In GB/s at the default request (× 4 bytes × 4 channels): about 76 at 1,050–1,200 MHz, 68 at 832–967, 51 at 734, 34 at 607–660, 25 at 389–525, 22 at 342 and 9 at |
| D11.28 | live | GD7, GD8 | Android 16's loader puts 8 entries ahead of the driver's, among them GOOGLE_display_timing (only with service.sf.present_timestamp set) and swapchain_mutable_fo |
| D11.38 | live | GD4, GD5 | Waves per shader processor by vec4 registers (reg_size_vec4 96): 16 at up to 12, 12 at 16, 8 at 24, 6 at 32, 4 at 48, 2 at 64 or more, so heavy shaders kept to  |
| D11.47 | live | GD6 | The DirectX 12 probe on this phone (Turnip, D8.27) printed 'Adreno (TM) 830 (), vendor 0x5143, device 0x0001', unexplained in the Adreno report (that 0x44050001 |
| D11.50 | live | GD9 | The floor Banana Native asks for (D11.19) in KGSL (Qualcomm's code and three Samsung releases): a minimum or a maximum, re-armed by each submission of a flagged |
| D11.52 | live | GD10, GD11 | Tiles per frame on Turnip (10,032 KiB of the 12 MiB GMEM): inner screen 2184×1968 4 at 8 bytes per pixel (15 with 4x MSAA) and 6 at 12, cover screen 3 and 4; Tu |
| D12.5 | partly replaced | TD1 | **Partly replaced by D7.29.** The Android base decides, not Android 17 as such; the rest stands. Was: "Android 17 breaks adrenotools' linker-namespace bypass an |
| D13.18 | live | VUD16 | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| L13.17 | replaced | VVD12 | **Replaced by L13.41.** Was: "Android kernels do not fill `TPIDRRO_EL0` [inferred], so on this phone RDTSCP and RDPID keep FEX's slow path." |
| D14.9 | live | CD1 | In FauxVkDB's A830 lists, neither Samsung stock build of Qualcomm's driver (Android 16, from S25 phones; One UI 9, also from another owner's Fold 7) lists pipel |
| D14.12 | live | CD3 | With Qualcomm's driver first-time stutter should be worse than on Turnip, and an async fork helps most there, at the price of objects missing for a frame or two |
| D14.18 | live | CD6 | Wine reports 8 processors on the phone, so DXVK runs 8 compile workers at the lowest thread priority, by the same formula in 2.4.1 and 3.2. Under FEX, an x86-64 |
| D14.24 | live | CD2 | File 20 infers that 2.5 is the likely break point for Turnip on Android, through KGSL's timeline path. Mesa's October 2026 KGSL fixes, which lifted a DirectX 12 |
| D14.27 | live | CD7, CD8 | With the game's VSync off DXVK asks for IMMEDIATE, then MAILBOX, then FIFO (MAILBOX first with dxvk.tearFree=True); with VSync on, FIFO, each image shown n time |
| D14.28 | live | CD10 | DXVK 3.2's present timing needs VSync on, VK_EXT_present_timing with present_id2 and calibrated timestamps, and a window system that implements it: Gamescope's  |
| D14.30 | live | CD5 | DXVK has one built-in profile for GTA V, 'GTA V performance issues', for an executable path ending in GTA5.exe: it sets d3d11.cachedDynamicResources=vi. There i |
| D14.36 | live | CD11 | DXVK_HUD draws DXVK's own counters: high 'cs' busy time or many CS syncs with low 'gpuload' marks a CPU-bound game; 'compiler' lights up during a compile hitch; |
| D18.23 | live | TQD29 | Since v0.3.51 (22 Nov) the cap also sets the GPU's minimum clock and the power hint ('less heat'; report 13 credits PR #548); no floor-only heat or power figure |
| D19.10 | live | QOD5 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| S19.1 | live | QND8 | Dolphin 2609b or newer (2603a is installed) |

## Chain lines the staged evidence touches most

A line named by several staged lines is where the chain most likely moves. Compare each before folding in; the newest evidence wins and the phone's own logs win over everything.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| D4.21 | live | GFD11, GGD13, WD1, WD2, WD3, WD4 … (7) | What one Android app cannot do to another, by Android's documentation: inject a Vulkan layer into it, choose its GPU driver, create its ADPF performance-hint se |
| C5.13 | replaced | KWL1, TAD27, TAL1, TAO3, TAO4, THL1 … (7) | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| D12.46 | live | KBD16, KCD21, TXD12, WLD17, WMD12, WMD2 … (7) | On a POCO F7 Ultra (A830), one mesh program's compute took 19.2 ms on a Turnip build against 2.1 ms on Qualcomm's 891.14; Turnip's compiler spilled heavily in t |
| D13.23 | partly replaced | UYD2, VTD1, VTL1, VTO1, VXD23, VXD30 … (7) | **Partly replaced by D10.173.** Was: "The Snapdragon 8 Elite's (SM8750) CPU flags in hrw's `arm-socs-table`, built from submitted `/proc/cpuinfo`, include sha2, |
| D4.23 | live | WD10, WD6, WD7, WD8, WD9 | Licences and keys, as corrected on 2 Dec 2026: GameNative GPL-3.0, Dolphin GPL-2.0-or-later, Wine LGPL-2.1+, FEX MIT. Banana Native's Android app is GPL-3.0-or- |
| D8.27 | live | GFD6, UND1, UNL1, YVD2, ZAL1 | The DirectX 12 probe on the phone, 2 Dec, Wine 7014's only run there so far, on the set-up as recorded: GameNative's Wrapper with Turnip Gen8 V30 and VKD3D 3.1. |
| D14.6 | live | VFD24, VOD10, VOD11, ZDD16, ZDL1 | In tiler mode DXVK records each render pass into a secondary command buffer, so a later clear, discard or resolve can still change its load and store operations |
| D14.30 | live | CD5, JGD8, JGD9, VED20, VND12 | DXVK has one built-in profile for GTA V, 'GTA V performance issues', for an executable path ending in GTA5.exe: it sets d3d11.cachedDynamicResources=vi. There i |
| C14.4 | partly replaced | JML1, VND5, VOD1, VQD4, ZDL1 | Keep DXVK 2.4.1-gplasync for GTA V's first runs; then test one version per session from cool starts: gplasync 2.7.1-1, then 3.1.1, then 3.2 only if 3.1.1 is at  |
| B14.5 | live | VDL1, VED22, VED3, VOD19, ZED19 | Package an ARM64EC or ARM64X build of upstream DXVK (ARM64X: package-release.sh --build-arm64x) as a GameNative .wcp in CI, for an A/B against the x86-64 build  |
| D19.31 | live | QUD32, QVD29, QWD21, QYD3, QZD5 | Not found: a Dolphin run of any game on a Fold 7, a run of NFL Street 2 on any Android device, a sustained Dolphin, PSP or PS2 figure from a bare 8 Elite phone, |
| C7.1 | live | JED2, JEL1, TAL1, TAO4 | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (at Draw distance Auto 20 outdoors needs less work a frame, not more cooling |
| D11.7 | live | GD1, GD2, GD3, KLD3 | In GB/s at the default request (× 4 bytes × 4 channels): about 76 at 1,050–1,200 MHz, 68 at 832–967, 51 at 734, 34 at 607–660, 25 at 389–525, 22 at 342 and 9 at |
| D12.15 | live | UJD11, UND6, WMD6, WML1 | The only native mesh path and ray-tracing pipelines for Turnip are airidosas252's patches, built on an X2-90 and partly an Adreno 840, never tried on an A830; t |
| D14.9 | live | CD1, CD3, ZED6, ZEL1 | In FauxVkDB's A830 lists, neither Samsung stock build of Qualcomm's driver (Android 16, from S25 phones; One UI 9, also from another owner's Fold 7) lists pipel |
| D14.21 | live | VOD13, ZAD2, ZDL1, ZFD18 | Tags that changed what DXVK needs or does: 2.0, 10 Nov 2022 (Vulkan 1.3, pipeline libraries); 2.4.1, 26 Sep 2024 (GameNative's default); 2.5, 11 Nov 2024 (timel |
| D14.22 | live | VJL2, VKL3, ZEL1, ZFD7 | GameNative's default, 2.4.1-gplasync, predates DXVK's timeline semaphores and all of its tiler work (2.6 on); it keeps the state cache and async compilation, an |
| D19.14 | live | QUD22, QUD39, QVD13, QZD16 | Dolphin's Qualcomm entries for the system driver, for every version: on Vulkan broken 32-bit depth clears (so a 24-bit depth buffer, losing accuracy), a broken  |
| D2.9 | partly replaced | UXL1, VVD2, VXD23 | **Partly replaced by D10.173.** Was: "The Snapdragon 8 Elite's CPU has no SVE (from a public feature table; the SVE flag has not been read from the phone), so F |
| D4.24 | partly replaced | WD11, WD12, WD4 | **Partly replaced by D18.50, D4.74** (Banana Native documents a launch; `<queries>` is needed only to look an app up or start or bind its service, not to start  |
| D4.31 | live | WD18, WD19, WD5 | Banana Native reads DM_ switches from text files as well as from its menus: `env.txt` (every game) and `env-<title ID>.txt` (one game) in the app's external fil |
| D4.37 | live | WD21, WD22, WD24 | The Android 17 crash that GameNative PR #2520 fixes: on a Pixel 10 Pro XL with an Android 17 beta the app stops 1 s after start with "SIGILL / ILL_ILLOPC at lib |
| D5.9 | partly replaced | TJL1, TRL1, XOL3 | **Partly replaced by L5.36.** Was: "The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's  |
| D5.30 | partly replaced | TAL1, TAO4, TDL4 | **Partly replaced by D5.193: on 5 Dec report 12 made the GPU cap no pass mark in play and withdrew its CPU cap row, and `f7 heat log` judges heat by thermal sta |
| D7.33 | live | KDD26, TGL2, XL4 | Banana Native's frame step in the F7 builds, v0.3.54's own (no F7 patch touches it). The hold is 60 / cap vsyncs of 1/60 s, the menu's 45 and 40 counting as 30; |
| C7.3 | live | CD9, JEL1, JFL1 | GTA V Legacy: cap 30 with GameNative's FPS limiter, the game's VSync off, Automatic FPS reduction off; ntsync, Multiblock and TSO on |
| D12.63 | live | WMD6, WML1, WUD17 | StevenMXZ's builds of 30 Sep to 7 Nov took Mesa main's head; the plain A8xx recipe adds five common KGSL and A8XX fixes (a zero-timeout poll among them), whiteb |
| D12.64 | live | NED2, WMD6, WML1 | That gen8 stack turns 128-wide waves on, forces nocb and adds DECK_EMU; its pipeline hack turns per-sample interpolation off on every GPU (its A830 test is alwa |
| D13.18 | live | UYL2, VUD16, VXD5 | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| D14.19 | live | VHD7, VND20, XOL2 | DXVK's state cache was removed in 2.7; GameNative's 2.4.1-gplasync keeps it with DXVK_GPLASYNCCACHE=1, and gplasync dropped that option in v2.7-1. DXVK 3.0 adde |
| D14.27 | live | CD7, CD8, CD9 | With the game's VSync off DXVK asks for IMMEDIATE, then MAILBOX, then FIFO (MAILBOX first with dxvk.tearFree=True); with VSync on, FIFO, each image shown n time |
| D14.32 | live | CD12, CD9, VLD8 | The log lines that answer this link, in today's code: 'Found config env:' and 'Effective configuration:' (what DXVK_CONFIG delivered); the device block ('Driver |
| D14.42 | live | BXO4, ZED19, ZED21 | DXVK's CI run #9562 for the 'Release 3.2' commit (1011dd9) succeeded and kept one artifact, dxvk-master-1011dd9… (49.1 MB, the Windows and Linux builds merged); |
| B18.7 | rejected | TCD11, TGD12, TGL2 | The heat governor's host parts: a held prewarm and a 20 fps step on heat |
| D19.10 | live | QOD5, QUD36, QVD24 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| D3.8 | live | TWD10, TWL2 | Where the frame time goes, on an Adreno 840 with the system driver: Kokiri Forest GPU 42.7 ms at Quality against 39.0 ms at Performance; Hyrule Field 2,345 draw |
| D3.10 | live | KLD2, TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.11 | partly replaced | KBD9, KRD16 | **Partly replaced by D18.107, D10.166.** Was: "Memory: the game reserves a 9 GiB pool (6.20 GiB startup heap) and holds about 9–10 GB on a 12 GB phone. Android' |
| D4.25 | live | WD13, WD14 | ES-DE, a front-end, starts Android apps from rules with placeholders (an extra per key, the game file as a content URI) and takes extra rules in ES-DE/custom_sy |
| D4.30 | live | WD16, WD17 | The study's shared services: the heat policy (caps on divisors of 120 Hz, a step down at headroom 0.80, Automatic 20 fps outdoors or when warm, start cool) is a |

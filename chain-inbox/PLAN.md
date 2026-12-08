# The fold-in plan

Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).

**1,001 staged lines** wait, 0 of them failing the audit; 227 name no link. Not counted here: 2 that are a second staging of a fact (their Belongs to cell says "staged again as") and 123 claims the checkers rejected (X lines: kept so the same claim is not staged again, never folded in). 2 logic and conclusion lines that name no link are counted under the link most of the staged lines they follow from belong to, and 10 open items that name none under the link of the staged lines they name, or else of the slice they stand in. The phone's own runs (`2026-12-04-fold7-runs`, `2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.

## Room on each page

| Page | Bytes | Budget | Free | |
|---|---|---|---|---|
| `README.md` | 14,779 | 14,784 | 5 | **full** |
| `01-routes.md` | 55,087 | 57,344 | 2,257 | **full** |
| `01-routes.2.md` | 11,179 | 57,344 | 46,165 |  |
| `02-recompiled-ports.md` | 56,957 | 57,344 | 387 | **full** |
| `02-recompiled-ports.2.md` | 3,858 | 57,344 | 53,486 |  |
| `03-ocarina-runner.md` | 51,039 | 57,344 | 6,305 |  |
| `03-ocarina-runner.2.md` | 32,435 | 57,344 | 24,909 |  |
| `04-what-to-build.md` | 57,882 | 57,344 | -538 | **full** |
| `04-what-to-build.2.md` | 18,054 | 57,344 | 39,290 |  |
| `05-heat.md` | 61,438 | 57,344 | -4,094 | **full** |
| `05-heat.2.md` | 59,561 | 57,344 | -2,217 | **full** |
| `05-heat.3.md` | 59,145 | 57,344 | -1,801 | **full** |
| `05-heat.4.md` | 60,847 | 57,344 | -3,503 | **full** |
| `05-heat.5.md` | 61,079 | 57,344 | -3,735 | **full** |
| `05-heat.6.md` | 57,864 | 57,344 | -520 | **full** |
| `05-heat.7.md` | 37,451 | 57,344 | 19,893 |  |
| `06-ocarina-picture-and-build.md` | 58,321 | 57,344 | -977 | **full** |
| `06-ocarina-picture-and-build.2.md` | 47,013 | 57,344 | 10,331 |  |
| `07-thirty-fps-floor.md` | 61,078 | 57,344 | -3,734 | **full** |
| `07-thirty-fps-floor.2.md` | 59,602 | 57,344 | -2,258 | **full** |
| `07-thirty-fps-floor.3.md` | 59,644 | 57,344 | -2,300 | **full** |
| `07-thirty-fps-floor.4.md` | 1,759 | 57,344 | 55,585 |  |
| `08-gta-v-on-the-phone.md` | 58,546 | 57,344 | -1,202 | **full** |
| `08-gta-v-on-the-phone.2.md` | 25,202 | 57,344 | 32,142 |  |
| `09-next-data.md` | 50,829 | 57,344 | 6,515 |  |
| `10-phone-platform.md` | 60,234 | 57,344 | -2,890 | **full** |
| `10-phone-platform.2.md` | 59,353 | 57,344 | -2,009 | **full** |
| `10-phone-platform.3.md` | 59,372 | 57,344 | -2,028 | **full** |
| `10-phone-platform.4.md` | 57,748 | 57,344 | -404 | **full** |
| `10-phone-platform.5.md` | 2,401 | 57,344 | 54,943 |  |
| `11-gpu-and-qualcomm-driver.md` | 61,082 | 57,344 | -3,738 | **full** |
| `11-gpu-and-qualcomm-driver.2.md` | 59,318 | 57,344 | -1,974 | **full** |
| `11-gpu-and-qualcomm-driver.3.md` | 57,840 | 57,344 | -496 | **full** |
| `11-gpu-and-qualcomm-driver.4.md` | 60,934 | 57,344 | -3,590 | **full** |
| `11-gpu-and-qualcomm-driver.5.md` | 20,933 | 57,344 | 36,411 |  |
| `12-turnip-and-driver-loading.md` | 59,670 | 57,344 | -2,326 | **full** |
| `12-turnip-and-driver-loading.2.md` | 61,430 | 57,344 | -4,086 | **full** |
| `12-turnip-and-driver-loading.3.md` | 61,434 | 57,344 | -4,090 | **full** |
| `12-turnip-and-driver-loading.4.md` | 61,396 | 57,344 | -4,052 | **full** |
| `12-turnip-and-driver-loading.5.md` | 59,560 | 57,344 | -2,216 | **full** |
| `12-turnip-and-driver-loading.6.md` | 30,696 | 57,344 | 26,648 |  |
| `13-wine-proton-fex.md` | 59,879 | 57,344 | -2,535 | **full** |
| `13-wine-proton-fex.2.md` | 60,464 | 57,344 | -3,120 | **full** |
| `13-wine-proton-fex.3.md` | 60,875 | 57,344 | -3,531 | **full** |
| `13-wine-proton-fex.4.md` | 58,954 | 57,344 | -1,610 | **full** |
| `13-wine-proton-fex.5.md` | 24,794 | 57,344 | 32,550 |  |
| `14-dxvk.md` | 60,448 | 57,344 | -3,104 | **full** |
| `14-dxvk.2.md` | 60,142 | 57,344 | -2,798 | **full** |
| `14-dxvk.3.md` | 60,407 | 57,344 | -3,063 | **full** |
| `14-dxvk.4.md` | 58,423 | 57,344 | -1,079 | **full** |
| `14-dxvk.5.md` | 58,701 | 57,344 | -1,357 | **full** |
| `14-dxvk.6.md` | 29,843 | 57,344 | 27,501 |  |
| `15-vkd3d-proton.md` | 58,951 | 57,344 | -1,607 | **full** |
| `15-vkd3d-proton.2.md` | 26,915 | 57,344 | 30,429 |  |
| `16-gamenative-app.md` | 59,172 | 57,344 | -1,828 | **full** |
| `16-gamenative-app.2.md` | 40,199 | 57,344 | 17,145 |  |
| `17-gamenative-settings.md` | 58,808 | 57,344 | -1,464 | **full** |
| `17-gamenative-settings.2.md` | 42,568 | 57,344 | 14,776 |  |
| `18-banana-native.md` | 60,870 | 57,344 | -3,526 | **full** |
| `18-banana-native.2.md` | 59,686 | 57,344 | -2,342 | **full** |
| `18-banana-native.3.md` | 61,380 | 57,344 | -4,036 | **full** |
| `18-banana-native.4.md` | 59,616 | 57,344 | -2,272 | **full** |
| `18-banana-native.5.md` | 60,520 | 57,344 | -3,176 | **full** |
| `18-banana-native.6.md` | 5,410 | 57,344 | 51,934 |  |
| `19-dolphin-and-native-ports.md` | 59,143 | 57,344 | -1,799 | **full** |
| `19-dolphin-and-native-ports.2.md` | 60,037 | 57,344 | -2,693 | **full** |
| `19-dolphin-and-native-ports.3.md` | 60,790 | 57,344 | -3,446 | **full** |
| `19-dolphin-and-native-ports.4.md` | 58,237 | 57,344 | -893 | **full** |
| `19-dolphin-and-native-ports.5.md` | 25,279 | 57,344 | 32,065 |  |
| `20-measurement.md` | 57,966 | 57,344 | -622 | **full** |
| `20-measurement.2.md` | 58,677 | 57,344 | -1,333 | **full** |
| `20-measurement.3.md` | 5,717 | 57,344 | 51,627 |  |
| `research/STATE.md` | 29,634 | 32,768 | 3,134 |  |
| `research/STATE.fixes.md` | 8,158 | 57,344 | 49,186 |  |
| `research/STATE.history.md` | 3,699 | 57,344 | 53,645 |  |
| `research/STATE.open-items.md` | 14,674 | 57,344 | 42,670 |  |

A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain page N --write` opens: see the spine's "Growing The Chain". A first page's `## Pages` table is not counted. The spine's budget grows with the links (6 KB plus 432 bytes a link; a row may take 640). `research/STATE.md` (loaded into every session, 32 KB) keeps a summary of each of its topic pages (`research/STATE.<topic>.md`, 56 KB each), where the detail goes; a full topic page splits into a new topic (`f7 chain check`).

## What waits for each link

| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |
|---|---|---|---|---|---|---|
| 1 | 3 | 1 · 2 · 0 | 2026-12-04-queue-labels (2), 2026-12-08-exam (1) | 48,422 B | - | D1.5, D1.9, D1.14, L1.18 |
| 2 | 14 | 11 · 2 · 1 | 2026-12-04-queue (7), 2026-12-04-queue-labels (4), pool (3) | 53,873 B | - | D2.9, D2.22, D2.34 |
| 3 | 15 | 12 · 3 · 0 | 2026-12-04-queue-labels (13), 2026-12-04-queue (1), 2026-12-08-exam (1) | 31,214 B | - | D3.8, D3.9, D3.10, D3.11, D3.12, D3.20, L3.15, L3.22 … |
| 4 | 6 | 3 · 3 · 0 | 2026-12-04-queue-labels (3), 2026-12-08-exam (2), 2026-12-04-queue (1) | 38,752 B | - | D4.2, D4.11, D4.14, D4.21, D4.39, L4.6, C4.2, B4.1 … |
| 5 | 58 | 16 · 33 · 7 | 2026-12-04-queue-labels (18), 2026-12-08-exam (15), 2026-12-04-gemini-research (7) | 4,023 B | 1 | D5.3, D5.9, D5.10, D5.11, D5.13, D5.16, D5.24, D5.25 … |
| 6 | 4 | 1 · 3 · 0 | 2026-12-04-queue-labels (2), 2026-12-08-exam (2) | 9,354 B | - | D6.2, D6.33, D6.36, L6.9, L6.16, C6.2, C6.3, B6.1 |
| 7 | 35 | 16 · 17 · 2 | 2026-12-04-queue-labels (20), 2026-12-08-exam (11), 2026-12-05-expert-measurement-gaps (2) | 47,293 B | - | D7.5, D7.11, D7.14, D7.15, D7.23, D7.25, D7.27, D7.30 … |
| 8 | 16 | 10 · 6 · 0 | 2026-12-04-queue (6), 2026-12-04-queue-labels (5), 2026-12-08-exam (4) | 30,940 B | - | D8.9, D8.10, D8.16, D8.17, D8.24, D8.27, D8.37, D8.41 … |
| 9 | 11 | 2 · 8 · 1 | 2026-12-04-queue-labels (4), 2026-12-08-exam (3), 2026-12-04-queue (2) | 6,515 B | - | O9.1, O9.2, O9.3, O9.5, O9.6, O9.8, O9.13, O9.14 … |
| 10 | 29 | 16 · 13 · 0 | 2026-12-08-exam (9), 2026-12-04-queue-labels (7), 2026-12-04-gemini-research (5) | 47,612 B | - | D10.9, D10.14, D10.17, D10.19, D10.20, D10.38, D10.51, D10.55 … |
| 11 | 25 | 12 · 11 · 2 | 2026-12-04-queue-labels (7), 2026-12-05-fold7-reads (5), 2026-12-08-exam (5) | 26,613 B | - | D11.7, D11.12, D11.13, D11.14, D11.24, D11.34, D11.35, D11.36 … |
| 12 | 219 | 208 · 9 · 2 | 2026-12-04-queue-mesa-link12 (97), 2026-12-04-queue (86), 2026-12-04-queue-labels (21) | 9,878 B | 1 | D12.2, D12.3, D12.9, D12.10, D12.12, D12.15, D12.16, D12.22 … |
| 13 | 109 | 98 · 9 · 2 | 2026-12-04-queue (85), pool (12), 2026-12-04-queue-labels (8) | 21,754 B | 1 | D13.17, D13.18, D13.23, D13.29, D13.35, D13.42, D13.49, D13.51 … |
| 14 | 135 | 120 · 13 · 2 | 2026-12-04-queue (112), 2026-12-04-queue-labels (11), pool (8) | 16,100 B | 1 | D14.1, D14.2, D14.3, D14.4, D14.6, D14.7, D14.9, D14.14 … |
| 15 | 22 | 10 · 10 · 2 | 2026-12-04-queue (7), 2026-12-04-queue-labels (7), 2026-12-08-exam (7) | 28,822 B | - | D15.5, D15.8, D15.17, D15.20, D15.22, D15.26, D15.28, D15.40 … |
| 16 | 12 | 10 · 2 · 0 | 2026-12-04-queue-labels (4), pool (4), 2026-12-04-queue (2) | 15,317 B | - | D16.8, D16.23, D16.40, D16.54, L16.10, L16.13, L16.22, B16.4 |
| 17 | 11 | 6 · 5 · 0 | 2026-12-08-exam (5), 2026-12-04-queue (4), 2026-12-04-queue-labels (1) | 13,312 B | - | D17.32, D17.33, D17.44, D17.45, D17.99, L17.10, S17.29, O17.2 … |
| 18 | 45 | 29 · 13 · 3 | 2026-12-04-queue-labels (28), pool (10), 2026-12-08-exam (6) | 36,582 B | - | D18.2, D18.3, D18.13, D18.14, D18.19, D18.23, D18.24, D18.25 … |
| 19 | 124 | 121 · 3 · 0 | 2026-12-04-queue (115), 2026-12-08-exam (5), 2026-12-04-queue-labels (3) | 23,234 B | 1 | D19.2, D19.4, D19.7, D19.9, D19.10, D19.13, D19.14, D19.16 … |
| 20 | 9 | 2 · 7 · 0 | 2026-12-08-exam (9) | 49,672 B | - | D20.67, D20.68, D20.70, D20.72, D20.73, D20.78, L20.35, L20.38 … |

*Waiting* counts a line once per link it names, so a line bound for two links counts twice. *Pages to add*: continuation pages the waiting lines would need at about 120 bytes a row beside the text.

## Chain lines a staged line says it contradicts, corrects, updates or answers

16 chain lines, in link order. These are where the chain moves or must be defended: compare each with the staged lines before folding in; the newest evidence wins and the phone's own logs win over everything (a staged line can be the older one, and says so). Read from the words of each staged line's Belongs to cell, so a contradiction worded another way is not here: [2026-12-04-queue/README.md](2026-12-04-queue/README.md), "What changes", lists those found by reading.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| D3.10 | live | TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.12 | partly replaced | KDD25 | **Partly replaced by D3.21, D3.26.** Its "a driver change resets that cache" holds only for a driver with no cache of its own yet, or a new build of one: Banana |
| S5.1 | live | QAD38 | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec Refined by D5.141. Refined by L5.66. Refined by D5.347. Refined by D5.424. |
| D7.25 | live | TVD7 | Cold against sustained in GTA V. The one phone with both figures, the Xiaomi 17T Pro (cooling not stated), ran scripted city driving at about 0.7–0.8 of its ben |
| D10.20 | live | UYD2 | LLVM's `oryon-1` CPU model is Armv8.6-A plus NEON, crypto (AES, SHA2, SHA3, SM4), CRC, LSE atomics, RCPC, RDM, DotProd, I8MM, BF16, JS conversion, pointer authe |
| D10.38 | live | KBD23 | 16 KB pages: Google Play requires 16 KB support from apps that target API 35 or newer and from 1 Feb 2027 will not accept updates without it. NDK r28+ aligns fo |
| D13.18 | live | VUD16 | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| L13.17 | replaced | VVD12 | **Replaced by L13.41.** Was: "Android kernels do not fill `TPIDRRO_EL0` [inferred], so on this phone RDTSCP and RDPID keep FEX's slow path." |
| D14.54 | live | EXL16 | On an AYN Thor (Snapdragon 8 Gen 2, Adreno 740; GameNative 1.3.0 with the project's custom FEX build, GPU governor default) an ARM64EC DXVK 2.4.1-1 against Game |
| O15.3 | live | ULD1 | The probe on the first VKD3D-Proton after 3.1 that GameNative offers (3.2, or a build with the flipped descriptor-heap default). |
| D18.23 | live | TQD29 | Since v0.3.51 (22 Nov) the cap also sets the GPU's minimum clock and the power hint ('less heat'; report 13 credits PR #548); no floor-only heat or power figure |
| D18.67 | live | EXL6 | `dumpsys performance_hint` needs DUMP (the adb shell has it) and prints, per ADPF session, PID, UID, thread IDs and the target duration in ns, plus flags; actua |
| D18.77 | live | EXL6 | The runner's ADPF session on this phone (run E, 4 Dec): the platform reports 'sessions 1, power efficiency 1, surface binding 0, graphics pipeline 0, auto CPU 0 |
| D19.10 | live | QOD5 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| S19.1 | live | QND8 | Dolphin 2609b or newer (2603a is installed) |
| D20.72 | live | EXD5 | `floor_test` counts every minute that holds a frame as judged (`judged_min = len(buckets)`), a last bucket of a few seconds included, and a real capture ends on |

## Chain lines the staged evidence touches most

A line named by several staged lines is where the chain most likely moves. Compare each before folding in; the newest evidence wins and the phone's own logs win over everything.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| C5.13 | replaced | KWL1, TAD27, TAL1, TAO3, TAO4, THL1 … (7) | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| D12.46 | live | KBD16, KCD21, TXD12, WLD17, WMD12, WMD2 … (7) | On a POCO F7 Ultra (A830), one mesh program's compute took 19.2 ms on a Turnip build against 2.1 ms on Qualcomm's 891.14; Turnip's compiler spilled heavily in t |
| D13.23 | partly replaced | UYD2, VTD1, VTL1, VTO1, VXD23, VXD30 … (7) | **Partly replaced by D10.173.** Was: "The Snapdragon 8 Elite's (SM8750) CPU flags in hrw's `arm-socs-table`, built from submitted `/proc/cpuinfo`, include sha2, |
| C14.4 | live | JML1, JMO1, VND5, VOD1, VQD4, ZDL1 | Keep DXVK 2.4.1-gplasync for GTA V's first runs; then test one version per session from cool starts: gplasync 2.7.1-1, then 3.1.1, then 3.2 only if 3.1.1 is at  |
| D14.6 | live | VFD24, VOD10, VOD11, ZDD16, ZDL1 | In tiler mode DXVK records each render pass into a secondary command buffer, so a later clear, discard or resolve can still change its load and store operations |
| D14.22 | live | VCD12, VJL2, VKL3, ZEL1, ZFD7 | GameNative's default, 2.4.1-gplasync, predates DXVK's timeline semaphores and all of its tiler work (2.6 on); it keeps the state cache and async compilation, an |
| B14.5 | live | VDL1, VED22, VED3, VOD19, ZED19 | Package an ARM64EC or ARM64X build of upstream DXVK (ARM64X: package-release.sh --build-arm64x) as a GameNative .wcp in CI, for an A/B against the x86-64 build  |
| D19.31 | live | QUD32, QVD29, QWD21, QYD3, QZD5 | Not found: a Dolphin run of any game on a Fold 7, a run of NFL Street 2 on any Android device, a sustained Dolphin, PSP or PS2 figure from a bare 8 Elite phone, |
| D5.30 | partly replaced | EYL8, TAL1, TAO4, TDL4 | **Partly replaced by D5.193: on 5 Dec report 12 made the GPU cap no pass mark in play and withdrew its CPU cap row, and `f7 heat log` judges heat by thermal sta |
| C7.1 | live | JED2, JEL1, TAL1, TAO4 | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (at Draw distance Auto 20 outdoors needs less work a frame, not more cooling |
| D8.27 | live | UND1, UNL1, YVD2, ZAL1 | The DirectX 12 probe on the phone, 2 Dec, Wine 7014's only run there so far, on the set-up as recorded: GameNative's Wrapper with Turnip Gen8 V30 and VKD3D 3.1. |
| D12.15 | live | UJD11, UND6, WMD6, WML1 | The only native mesh path and ray-tracing pipelines for Turnip are airidosas252's patches, built on an X2-90 and partly an Adreno 840, never tried on an A830; t |
| D13.35 | live | EYD2, EYL26, UYD5, XLL2 | GameNative's Proton builds add, by their release notes: one SDK 28 build that supports 16 KB pages; userspace ntsync (ntsync-android) that prefers `/dev/ntsync` |
| D14.21 | live | VOD13, ZAD2, ZDL1, ZFD18 | Tags that changed what DXVK needs or does: 2.0, 10 Nov 2022 (Vulkan 1.3, pipeline libraries); 2.4.1, 26 Sep 2024 (GameNative's default); 2.5, 11 Nov 2024 (timel |
| D14.30 | live | JGD8, JGD9, VED20, VND12 | DXVK has one built-in profile for GTA V, 'GTA V performance issues', for an executable path ending in GTA5.exe: it sets d3d11.cachedDynamicResources=vi. There i |
| D19.14 | live | QUD22, QUD39, QVD13, QZD16 | Dolphin's Qualcomm entries for the system driver, for every version: on Vulkan broken 32-bit depth clears (so a 24-bit depth buffer, losing accuracy), a broken  |
| D2.9 | partly replaced | UXL1, VVD2, VXD23 | **Partly replaced by D10.173.** Was: "The Snapdragon 8 Elite's CPU has no SVE (from a public feature table; the SVE flag has not been read from the phone), so F |
| D5.9 | partly replaced | TJL1, TRL1, XOL3 | **Partly replaced by L5.36.** Was: "The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's  |
| L5.36 | live | EXL5, EYL6, EYL9 | From the overlay's whole percents on the Fold 7's rated 17.1 Wh: run A's title screen drew about 2–4 W (D5.10 estimates 1.6–2.1 W for menus); run A's play, at s |
| D7.15 | live | EYL22, EYL8, KZD54 | FPS 07's floor test, its own proposal on Google's method (no source sets the thresholds). Late: a frame over 37.5 ms at a 30 cap; minutes 2–30 judged. **Strict* |
| D7.27 | live | EYD1, EYL23, EYL7 | Android 16's game default frame rate (`ro.surface_flinger.game_default_frame_rate_override`, 60 when unset) is the lowest-priority vote: it holds a game-categor |
| D7.33 | live | KDD26, TGL2, XL4 | Banana Native's frame step in the F7 builds, v0.3.54's own (no F7 patch touches it). The hold is 60 / cap vsyncs of 1/60 s, the menu's 45 and 40 counting as 30; |
| O9.2 | answered | TDL4, TJL1, YRO1 | **Answered by D5.74.** Was: "One logged Ocarina session from a cool start (run A), on build 4 with Automatic settings off" |
| D11.12 | partly replaced | FRD19, FRL4, JCO2 | **Partly replaced by D11.107: the adb shell reads the GPU's clock and cap as `clock_mhz` and `max_clock_mhz`; only `gpuclk` is refused.** Was: "Apps read the GP |
| C11.5 | partly replaced | FRL4, FRL8, TPL1 | On this firmware the shell's gpuclk is refused, so for now the GPU clock comes only from apps' own logs; for a GameNative run the kit has none. A clock at its c |
| D12.63 | live | WMD6, WML1, WUD17 | StevenMXZ's builds of 30 Sep to 7 Nov took Mesa main's head; the plain A8xx recipe adds five common KGSL and A8XX fixes (a zero-timeout poll among them), whiteb |
| D12.64 | live | NED2, WMD6, WML1 | That gen8 stack turns 128-wide waves on, forces nocb and adds DECK_EMU; its pipeline hack turns per-sample interpolation off on every GPU (its A830 test is alwa |
| C12.7 | live | EYL18, WLL3, WND18 | Switches: keep GameNative's noconform and its forced nolrz on gen8 names; TU_DEBUG=sysmem only against glitches; flushall, then sysmem,flushall, only past a han |
| D13.18 | live | UYL2, VUD16, VXD5 | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| D14.19 | live | VHD7, VND20, XOL2 | DXVK's state cache was removed in 2.7; GameNative's 2.4.1-gplasync keeps it with DXVK_GPLASYNCCACHE=1, and gplasync dropped that option in v2.7-1. DXVK 3.0 adde |
| D14.42 | live | BXO4, ZED19, ZED21 | DXVK's CI run #9562 for the 'Release 3.2' commit (1011dd9) succeeded and kept one artifact, dxvk-master-1011dd9… (49.1 MB, the Windows and Linux builds merged); |
| B18.7 | rejected | TCD11, TGD12, TGL2 | The heat governor's host parts: a held prewarm and a 20 fps step on heat |
| D19.10 | live | QOD5, QUD36, QVD24 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| S19.4 | live | EXD2, EXL11, QTD12 | Shader Compilation Mode: Hybrid Ubershaders Refined by D19.110. Refined by D19.298. Refined by D19.336. |
| D3.8 | live | TWD10, TWL2 | Where the frame time goes, on an Adreno 840 with the system driver: Kokiri Forest GPU 42.7 ms at Quality against 39.0 ms at Performance; Hyrule Field 2,345 draw |
| D3.10 | live | KLD2, TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.11 | partly replaced | KBD9, KRD16 | **Partly replaced by D18.107, D10.166.** Was: "Memory: the game reserves a 9 GiB pool (6.20 GiB startup heap) and holds about 9–10 GB on a 12 GB phone. Android' |
| L3.15 | live | EYL13, KED8 | For this game Qualcomm's own driver beats Turnip. On the Fold 7's chip the best Turnip measured in this game is about 20% slower: on an AYN Odin 3 at Kokiri, Tu |
| D5.27 | partly replaced | TGD12, TLL1 | **Partly replaced by D5.40.** Was: the state of F7 builds 3 and 4 on 2 Dec before any log (floor, hold, Prepare pause, governor, log lines; full text in git his |
| D5.31 | live | EYL10, TMO1 | The proof plan's runs, each changing one thing from a cool start: A, a cool start alone, with the 1 December settings; B, the GPU clock floor; C, the cool profi |

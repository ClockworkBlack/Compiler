# The fold-in plan

Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).

**977 staged lines** wait, 0 of them failing the audit; 227 name no link. Not counted here: 2 that are a second staging of a fact (their Belongs to cell says "staged again as") and 123 claims the checkers rejected (X lines: kept so the same claim is not staged again, never folded in). 2 logic and conclusion lines that name no link are counted under the link most of the staged lines they follow from belong to, and 25 open items that name none under the link of the staged lines they name, or else of the slice they stand in. The phone's own runs (`2026-12-04-fold7-runs`, `2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.

## Room on each page

| Page | Bytes | Budget | Free | |
|---|---|---|---|---|
| `README.md` | 14,427 | 14,784 | 357 | **full** |
| `01-routes.md` | 54,708 | 57,344 | 2,636 | **full** |
| `01-routes.2.md` | 10,316 | 57,344 | 47,028 |  |
| `02-recompiled-ports.md` | 56,355 | 57,344 | 989 | **full** |
| `02-recompiled-ports.2.md` | 3,769 | 57,344 | 53,575 |  |
| `03-ocarina-runner.md` | 50,935 | 57,344 | 6,409 |  |
| `03-ocarina-runner.2.md` | 30,447 | 57,344 | 26,897 |  |
| `04-what-to-build.md` | 57,781 | 57,344 | -437 | **full** |
| `04-what-to-build.2.md` | 16,177 | 57,344 | 41,167 |  |
| `05-heat.md` | 59,951 | 57,344 | -2,607 | **full** |
| `05-heat.2.md` | 56,943 | 57,344 | 401 | **full** |
| `05-heat.3.md` | 56,384 | 57,344 | 960 | **full** |
| `05-heat.4.md` | 56,693 | 57,344 | 651 | **full** |
| `05-heat.5.md` | 56,372 | 57,344 | 972 | **full** |
| `05-heat.6.md` | 56,472 | 57,344 | 872 | **full** |
| `05-heat.7.md` | 33,540 | 57,344 | 23,804 |  |
| `06-ocarina-picture-and-build.md` | 56,792 | 57,344 | 552 | **full** |
| `06-ocarina-picture-and-build.2.md` | 44,184 | 57,344 | 13,160 |  |
| `07-thirty-fps-floor.md` | 60,070 | 57,344 | -2,726 | **full** |
| `07-thirty-fps-floor.2.md` | 56,231 | 57,344 | 1,113 | **full** |
| `07-thirty-fps-floor.3.md` | 56,201 | 57,344 | 1,143 | **full** |
| `07-thirty-fps-floor.4.md` | 1,759 | 57,344 | 55,585 |  |
| `08-gta-v-on-the-phone.md` | 57,820 | 57,344 | -476 | **full** |
| `08-gta-v-on-the-phone.2.md` | 24,122 | 57,344 | 33,222 |  |
| `09-next-data.md` | 47,663 | 57,344 | 9,681 |  |
| `10-phone-platform.md` | 59,172 | 57,344 | -1,828 | **full** |
| `10-phone-platform.2.md` | 57,130 | 57,344 | 214 | **full** |
| `10-phone-platform.3.md` | 56,433 | 57,344 | 911 | **full** |
| `10-phone-platform.4.md` | 55,657 | 57,344 | 1,687 | **full** |
| `10-phone-platform.5.md` | 2,401 | 57,344 | 54,943 |  |
| `11-gpu-and-qualcomm-driver.md` | 60,202 | 57,344 | -2,858 | **full** |
| `11-gpu-and-qualcomm-driver.2.md` | 56,659 | 57,344 | 685 | **full** |
| `11-gpu-and-qualcomm-driver.3.md` | 56,031 | 57,344 | 1,313 | **full** |
| `11-gpu-and-qualcomm-driver.4.md` | 55,932 | 57,344 | 1,412 | **full** |
| `11-gpu-and-qualcomm-driver.5.md` | 10,824 | 57,344 | 46,520 |  |
| `12-turnip-and-driver-loading.md` | 58,513 | 57,344 | -1,169 | **full** |
| `12-turnip-and-driver-loading.2.md` | 59,542 | 57,344 | -2,198 | **full** |
| `12-turnip-and-driver-loading.3.md` | 58,093 | 57,344 | -749 | **full** |
| `12-turnip-and-driver-loading.4.md` | 56,162 | 57,344 | 1,182 | **full** |
| `12-turnip-and-driver-loading.5.md` | 55,962 | 57,344 | 1,382 | **full** |
| `12-turnip-and-driver-loading.6.md` | 3,039 | 57,344 | 54,305 |  |
| `13-wine-proton-fex.md` | 58,618 | 57,344 | -1,274 | **full** |
| `13-wine-proton-fex.2.md` | 57,748 | 57,344 | -404 | **full** |
| `13-wine-proton-fex.3.md` | 57,206 | 57,344 | 138 | **full** |
| `13-wine-proton-fex.4.md` | 56,368 | 57,344 | 976 | **full** |
| `13-wine-proton-fex.5.md` | 22,320 | 57,344 | 35,024 |  |
| `14-dxvk.md` | 61,434 | 57,344 | -4,090 | **full** |
| `14-dxvk.2.md` | 57,566 | 57,344 | -222 | **full** |
| `14-dxvk.3.md` | 56,782 | 57,344 | 562 | **full** |
| `14-dxvk.4.md` | 56,568 | 57,344 | 776 | **full** |
| `14-dxvk.5.md` | 55,859 | 57,344 | 1,485 | **full** |
| `14-dxvk.6.md` | 18,447 | 57,344 | 38,897 |  |
| `15-vkd3d-proton.md` | 58,334 | 57,344 | -990 | **full** |
| `15-vkd3d-proton.2.md` | 25,446 | 57,344 | 31,898 |  |
| `16-gamenative-app.md` | 57,925 | 57,344 | -581 | **full** |
| `16-gamenative-app.2.md` | 32,611 | 57,344 | 24,733 |  |
| `17-gamenative-settings.md` | 58,506 | 57,344 | -1,162 | **full** |
| `17-gamenative-settings.2.md` | 36,718 | 57,344 | 20,626 |  |
| `18-banana-native.md` | 59,079 | 57,344 | -1,735 | **full** |
| `18-banana-native.2.md` | 57,257 | 57,344 | 87 | **full** |
| `18-banana-native.3.md` | 56,351 | 57,344 | 993 | **full** |
| `18-banana-native.4.md` | 56,272 | 57,344 | 1,072 | **full** |
| `18-banana-native.5.md` | 55,690 | 57,344 | 1,654 | **full** |
| `18-banana-native.6.md` | 2,758 | 57,344 | 54,586 |  |
| `19-dolphin-and-native-ports.md` | 58,600 | 57,344 | -1,256 | **full** |
| `19-dolphin-and-native-ports.2.md` | 57,393 | 57,344 | -49 | **full** |
| `19-dolphin-and-native-ports.3.md` | 56,305 | 57,344 | 1,039 | **full** |
| `19-dolphin-and-native-ports.4.md` | 56,218 | 57,344 | 1,126 | **full** |
| `19-dolphin-and-native-ports.5.md` | 21,141 | 57,344 | 36,203 |  |
| `20-measurement.md` | 56,443 | 57,344 | 901 | **full** |
| `20-measurement.2.md` | 56,354 | 57,344 | 990 | **full** |
| `20-measurement.3.md` | 3,814 | 57,344 | 53,530 |  |
| `research/STATE.md` | 30,168 | 32,768 | 2,600 |  |
| `research/STATE.fixes.md` | 7,406 | 57,344 | 49,938 |  |
| `research/STATE.open-items.md` | 14,040 | 57,344 | 43,304 |  |

A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain page N --write` opens: see the spine's "Growing The Chain". A first page's `## Pages` table is not counted. The spine's budget grows with the links (6 KB plus 432 bytes a link; a row may take 640). `research/STATE.md` (loaded into every session, 32 KB) keeps a summary of each of its topic pages (`research/STATE.<topic>.md`, 56 KB each), where the detail goes; a full topic page splits into a new topic (`f7 chain check`).

## What waits for each link

| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |
|---|---|---|---|---|---|---|
| 1 | 2 | 1 · 1 · 0 | 2026-12-04-queue-labels (2) | 49,664 B | - | D1.9, D1.14 |
| 2 | 14 | 11 · 2 · 1 | 2026-12-04-queue (7), 2026-12-04-queue-labels (4), pool (3) | 54,564 B | - | D2.9, D2.22, D2.34 |
| 3 | 15 | 12 · 2 · 1 | 2026-12-04-queue-labels (14), 2026-12-04-queue (1) | 33,306 B | - | D3.8, D3.9, D3.10, D3.11, D3.12, D3.20, L3.15, L3.23 … |
| 4 | 4 | 3 · 1 · 0 | 2026-12-04-queue-labels (3), 2026-12-04-queue (1) | 40,730 B | - | D4.2, D4.14, C4.2, B4.10 |
| 5 | 43 | 16 · 18 · 7 | 2026-12-04-queue-labels (18), 2026-12-04-gemini-research (7), 2026-12-04-queue (6) | 25,053 B | - | D5.3, D5.9, D5.10, D5.13, D5.16, D5.24, D5.25, D5.27 … |
| 6 | 3 | 1 · 1 · 1 | 2026-12-04-queue-labels (2), 2026-12-04-queue (1) | 13,712 B | - | D6.2, C6.2 |
| 7 | 24 | 13 · 9 · 2 | 2026-12-04-queue-labels (20), 2026-12-05-expert-measurement-gaps (2), 2026-12-04-gemini-research (1) | 55,115 B | - | D7.5, D7.11, D7.14, D7.15, D7.23, D7.25, D7.30, D7.33 … |
| 8 | 12 | 10 · 2 · 0 | 2026-12-04-queue (6), 2026-12-04-queue-labels (5), pool (1) | 32,746 B | - | D8.9, D8.10, D8.16, D8.17, D8.24, D8.27, L8.9 |
| 9 | 8 | 2 · 5 · 1 | 2026-12-04-queue-labels (4), 2026-12-04-queue (2), 2026-12-05-expert-measurement-gaps (1) | 9,681 B | - | O9.1, O9.2, O9.5, O9.6 |
| 10 | 23 | 13 · 7 · 3 | 2026-12-04-queue-labels (8), 2026-12-04-gemini-research (5), 2026-12-05-fold7-reads (5) | 55,927 B | - | D10.14, D10.17, D10.19, D10.20, D10.28, D10.38, D10.51, D10.55 … |
| 11 | 25 | 11 · 7 · 7 | 2026-12-04-queue-labels (9), 2026-12-04-queue (7), 2026-12-05-fold7-reads (5) | 47,072 B | - | D11.6, D11.7, D11.12, D11.34, D11.35, D11.36, D11.37, D11.43 … |
| 12 | 215 | 208 · 3 · 4 | 2026-12-04-queue-mesa-link12 (97), 2026-12-04-queue (87), 2026-12-04-queue-labels (22) | 52,753 B | 1 | D12.2, D12.3, D12.9, D12.10, D12.11, D12.12, D12.15, D12.16 … |
| 13 | 112 | 97 · 6 · 9 | 2026-12-04-queue (92), pool (12), 2026-12-04-queue-labels (8) | 34,460 B | 1 | D13.17, D13.18, D13.23, D13.29, D13.35, D13.42, D13.49, D13.51 … |
| 14 | 141 | 119 · 11 · 11 | 2026-12-04-queue (121), 2026-12-04-queue-labels (11), pool (8) | 37,408 B | 1 | D14.1, D14.2, D14.3, D14.4, D14.6, D14.7, D14.9, D14.14 … |
| 15 | 16 | 10 · 3 · 3 | 2026-12-04-queue (8), 2026-12-04-queue-labels (7), pool (1) | 30,908 B | - | D15.5, D15.8, D15.22, D15.26, D15.40, D15.41, D15.43, C15.3 … |
| 16 | 10 | 10 · 0 · 0 | 2026-12-04-queue-labels (4), pool (4), 2026-12-04-queue (2) | 24,152 B | - | D16.23 |
| 17 | 7 | 6 · 0 · 1 | 2026-12-04-queue (5), 2026-12-04-queue-labels (1), pool (1) | 19,464 B | - | D17.33, S17.29 |
| 18 | 42 | 29 · 7 · 6 | 2026-12-04-queue-labels (28), pool (10), 2026-12-04-queue (4) | 56,657 B | - | D18.2, D18.3, D18.23, D18.24, D18.25, D18.28, D18.29, D18.37 … |
| 19 | 119 | 119 · 0 · 0 | 2026-12-04-queue (115), 2026-12-04-queue-labels (3), pool (1) | 37,063 B | 1 | D19.4, D19.7, D19.9, D19.10, D19.13, D19.14, D19.16, D19.26 … |
| 20 | 0 | 0 · 0 · 0 | - | 55,421 B | - | - |

*Waiting* counts a line once per link it names, so a line bound for two links counts twice. *Pages to add*: continuation pages the waiting lines would need at about 120 bytes a row beside the text.

## Chain lines a staged line says it contradicts, corrects, updates or answers

12 chain lines, in link order. These are where the chain moves or must be defended: compare each with the staged lines before folding in; the newest evidence wins and the phone's own logs win over everything (a staged line can be the older one, and says so). Read from the words of each staged line's Belongs to cell, so a contradiction worded another way is not here: [2026-12-04-queue/README.md](2026-12-04-queue/README.md), "What changes", lists those found by reading.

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
| O15.3 | live | ULD1 | The probe on the first VKD3D-Proton after 3.1 that GameNative offers (3.2, or a build with the flipped descriptor-heap default). |
| D18.23 | live | TQD29 | Since v0.3.51 (22 Nov) the cap also sets the GPU's minimum clock and the power hint ('less heat'; report 13 credits PR #548); no floor-only heat or power figure |
| D19.10 | live | QOD5 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| S19.1 | live | QND8 | Dolphin 2609b or newer (2603a is installed) |

## Chain lines the staged evidence touches most

A line named by several staged lines is where the chain most likely moves. Compare each before folding in; the newest evidence wins and the phone's own logs win over everything.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| C5.13 | replaced | KWL1, TAD27, TAL1, TAO3, TAO4, THL1 … (7) | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| D12.46 | live | KBD16, KCD21, TXD12, WLD17, WMD12, WMD2 … (7) | On a POCO F7 Ultra (A830), one mesh program's compute took 19.2 ms on a Turnip build against 2.1 ms on Qualcomm's 891.14; Turnip's compiler spilled heavily in t |
| D13.23 | partly replaced | UYD2, VTD1, VTL1, VTO1, VXD23, VXD30 … (7) | **Partly replaced by D10.173.** Was: "The Snapdragon 8 Elite's (SM8750) CPU flags in hrw's `arm-socs-table`, built from submitted `/proc/cpuinfo`, include sha2, |
| C14.4 | live | JML1, JMO1, QEO2, VND5, VOD1, VQD4 … (7) | Keep DXVK 2.4.1-gplasync for GTA V's first runs; then test one version per session from cool starts: gplasync 2.7.1-1, then 3.1.1, then 3.2 only if 3.1.1 is at  |
| D14.6 | live | VFD24, VOD10, VOD11, ZDD16, ZDL1 | In tiler mode DXVK records each render pass into a secondary command buffer, so a later clear, discard or resolve can still change its load and store operations |
| D14.22 | live | VCD12, VJL2, VKL3, ZEL1, ZFD7 | GameNative's default, 2.4.1-gplasync, predates DXVK's timeline semaphores and all of its tiler work (2.6 on); it keeps the state cache and async compilation, an |
| B14.5 | live | VDL1, VED22, VED3, VOD19, ZED19 | Package an ARM64EC or ARM64X build of upstream DXVK (ARM64X: package-release.sh --build-arm64x) as a GameNative .wcp in CI, for an A/B against the x86-64 build  |
| D19.31 | live | QUD32, QVD29, QWD21, QYD3, QZD5 | Not found: a Dolphin run of any game on a Fold 7, a run of NFL Street 2 on any Android device, a sustained Dolphin, PSP or PS2 figure from a bare 8 Elite phone, |
| C7.1 | live | JED2, JEL1, TAL1, TAO4 | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (airflow or a cooler for 30 minutes outdoors) Refined by C20.6. |
| D8.27 | live | UND1, UNL1, YVD2, ZAL1 | The DirectX 12 probe on the phone, 2 Dec, Wine 7014's only run there so far, on the set-up as recorded: GameNative's Wrapper with Turnip Gen8 V30 and VKD3D 3.1. |
| D12.15 | live | UJD11, UND6, WMD6, WML1 | The only native mesh path and ray-tracing pipelines for Turnip are airidosas252's patches, built on an X2-90 and partly an Adreno 840, never tried on an A830; t |
| D14.21 | live | VOD13, ZAD2, ZDL1, ZFD18 | Tags that changed what DXVK needs or does: 2.0, 10 Nov 2022 (Vulkan 1.3, pipeline libraries); 2.4.1, 26 Sep 2024 (GameNative's default); 2.5, 11 Nov 2024 (timel |
| D14.30 | live | JGD8, JGD9, VED20, VND12 | DXVK has one built-in profile for GTA V, 'GTA V performance issues', for an executable path ending in GTA5.exe: it sets d3d11.cachedDynamicResources=vi. There i |
| D19.14 | live | QUD22, QUD39, QVD13, QZD16 | Dolphin's Qualcomm entries for the system driver, for every version: on Vulkan broken 32-bit depth clears (so a 24-bit depth buffer, losing accuracy), a broken  |
| D2.9 | partly replaced | UXL1, VVD2, VXD23 | **Partly replaced by D10.173.** Was: "The Snapdragon 8 Elite's CPU has no SVE (from a public feature table; the SVE flag has not been read from the phone), so F |
| D5.9 | partly replaced | TJL1, TRL1, XOL3 | **Partly replaced by L5.36.** Was: "The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's  |
| D5.30 | partly replaced | TAL1, TAO4, TDL4 | **Partly replaced by D5.193: on 5 Dec report 12 made the GPU cap no pass mark in play and withdrew its CPU cap row, and `f7 heat log` judges heat by thermal sta |
| D7.33 | live | KDD26, TGL2, XL4 | Banana Native's frame step in the F7 builds, v0.3.54's own (no F7 patch touches it). The hold is 60 / cap vsyncs of 1/60 s, the menu's 45 and 40 counting as 30; |
| O9.2 | answered | TDL4, TJL1, YRO1 | **Answered by D5.74.** Was: "One logged Ocarina session from a cool start (run A), on build 4 with Automatic settings off" |
| D11.12 | partly replaced | FRD19, FRL4, JCO2 | **Partly replaced by D11.107: the adb shell reads the GPU's clock and cap as `clock_mhz` and `max_clock_mhz`; only `gpuclk` is refused.** Was: "Apps read the GP |
| C11.5 | partly replaced | FRL4, FRL8, TPL1 | On this firmware the shell's gpuclk is refused, so for now the GPU clock comes only from apps' own logs; for a GameNative run the kit has none. A clock at its c |
| D12.63 | live | WMD6, WML1, WUD17 | StevenMXZ's builds of 30 Sep to 7 Nov took Mesa main's head; the plain A8xx recipe adds five common KGSL and A8XX fixes (a zero-timeout poll among them), whiteb |
| D12.64 | live | NED2, WMD6, WML1 | That gen8 stack turns 128-wide waves on, forces nocb and adds DECK_EMU; its pipeline hack turns per-sample interpolation off on every GPU (its A830 test is alwa |
| D13.18 | live | UYL2, VUD16, VXD5 | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| D14.19 | live | VHD7, VND20, XOL2 | DXVK's state cache was removed in 2.7; GameNative's 2.4.1-gplasync keeps it with DXVK_GPLASYNCCACHE=1, and gplasync dropped that option in v2.7-1. DXVK 3.0 adde |
| D14.42 | live | BXO4, ZED19, ZED21 | DXVK's CI run #9562 for the 'Release 3.2' commit (1011dd9) succeeded and kept one artifact, dxvk-master-1011dd9… (49.1 MB, the Windows and Linux builds merged); |
| L14.14 | live | VKL3, VOO2, ZAL1 | Keep 2.4.1-gplasync until a baseline exists: the hub's warning starts at 2.5, which brought both timeline semaphores (on KGSL's sync path) and a staging throttl |
| B18.7 | rejected | TCD11, TGD12, TGL2 | The heat governor's host parts: a held prewarm and a 20 fps step on heat |
| D19.10 | live | QOD5, QUD36, QVD24 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| D3.8 | live | TWD10, TWL2 | Where the frame time goes, on an Adreno 840 with the system driver: Kokiri Forest GPU 42.7 ms at Quality against 39.0 ms at Performance; Hyrule Field 2,345 draw |
| D3.10 | live | KLD2, TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.11 | partly replaced | KBD9, KRD16 | **Partly replaced by D18.107, D10.166.** Was: "Memory: the game reserves a 9 GiB pool (6.20 GiB startup heap) and holds about 9–10 GB on a 12 GB phone. Android' |
| C3.5 | live | KCO1, WLD3 | Drivers: the system driver is the default; Turnip is the fallback. Proposed: port Banana's exported-alias memory to Anka, and report the Turnip private-memory b |
| D5.27 | partly replaced | TGD12, TLL1 | **Partly replaced by D5.40.** Was: the state of F7 builds 3 and 4 on 2 Dec before any log (floor, hold, Prepare pause, governor, log lines; full text in git his |
| L5.20 | partly replaced | FRL1, FRL2 | **Partly replaced by L5.37.** Was: "Judge the start by the five-second line and the start check, not by the dot or the CPU pair. On this phone the 1,996 / 1,958 |
| C5.1 | live | TMO1, ZAL2 | **Start cool, every session.** A run that starts at thermal status 2 or more is void. Never test back to back. Measure unplugged, over wireless debugging |
| C5.7 | partly replaced | FRL1, FRL2 | The start check, before every session: thermal 0, headroom 0.70 or less and the GPU cap at 1200 on the five-second line; the battery at 35 °C or less and no CPU |
| C6.2 | live | TWL2, YFO2 | Two profiles: **picture** (distances Auto, Full vegetation on, cap 30) in light scenes on a cool phone and when hunting a flicker; **frame rate** (cap 20, Draw  |
| D7.14 | partly replaced | KZL2, XGD3 | **Partly replaced by D20.70, D20.72, D7.51, D7.52.** Was: "The kit's floor test today (`stats.floor_test()`, added 2 Dec 2026; read in the code 3 Dec). `f7 benc |
| L7.13 | live | TND16, TNO1 | Cap from the first minute, even where the game runs faster: the cap adds no frames but holds the heat down, and a capped load may stay inside the phone's budget |

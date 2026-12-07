# The fold-in plan

Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).

**2,934 staged lines** wait, 0 of them failing the audit; 226 name no link. Not counted here: 27 that are a second staging of a fact (their Belongs to cell says "staged again as") and 123 claims the checkers rejected (X lines: kept so the same claim is not staged again, never folded in). 2 logic and conclusion lines that name no link are counted under the link most of the staged lines they follow from belong to, and 76 open items that name none under the link of the staged lines they name, or else of the slice they stand in. The phone's own runs (`2026-12-04-fold7-runs`, `2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.

## Room on each page

| Page | Bytes | Budget | Free | |
|---|---|---|---|---|
| `README.md` | 14,427 | 14,784 | 357 | **full** |
| `01-routes.md` | 54,508 | 57,344 | 2,836 | **full** |
| `01-routes.2.md` | 3,551 | 57,344 | 53,793 |  |
| `02-recompiled-ports.md` | 40,812 | 57,344 | 16,532 |  |
| `03-ocarina-runner.md` | 50,550 | 57,344 | 6,794 |  |
| `03-ocarina-runner.2.md` | 5,843 | 57,344 | 51,501 |  |
| `04-what-to-build.md` | 57,418 | 57,344 | -74 | **full** |
| `04-what-to-build.2.md` | 7,345 | 57,344 | 49,999 |  |
| `05-heat.md` | 59,449 | 57,344 | -2,105 | **full** |
| `05-heat.2.md` | 56,943 | 57,344 | 401 | **full** |
| `05-heat.3.md` | 56,317 | 57,344 | 1,027 | **full** |
| `05-heat.4.md` | 56,332 | 57,344 | 1,012 | **full** |
| `05-heat.5.md` | 56,197 | 57,344 | 1,147 | **full** |
| `05-heat.6.md` | 15,030 | 57,344 | 42,314 |  |
| `06-ocarina-picture-and-build.md` | 56,373 | 57,344 | 971 | **full** |
| `06-ocarina-picture-and-build.2.md` | 8,008 | 57,344 | 49,336 |  |
| `07-thirty-fps-floor.md` | 59,229 | 57,344 | -1,885 | **full** |
| `07-thirty-fps-floor.2.md` | 43,132 | 57,344 | 14,212 |  |
| `08-gta-v-on-the-phone.md` | 57,782 | 57,344 | -438 | **full** |
| `08-gta-v-on-the-phone.2.md` | 16,274 | 57,344 | 41,070 |  |
| `09-next-data.md` | 39,941 | 57,344 | 17,403 |  |
| `10-phone-platform.md` | 58,756 | 57,344 | -1,412 | **full** |
| `10-phone-platform.2.md` | 56,982 | 57,344 | 362 | **full** |
| `10-phone-platform.3.md` | 36,014 | 57,344 | 21,330 |  |
| `11-gpu-and-qualcomm-driver.md` | 59,029 | 57,344 | -1,685 | **full** |
| `11-gpu-and-qualcomm-driver.2.md` | 56,444 | 57,344 | 900 | **full** |
| `11-gpu-and-qualcomm-driver.3.md` | 6,775 | 57,344 | 50,569 |  |
| `12-turnip-and-driver-loading.md` | 58,284 | 57,344 | -940 | **full** |
| `12-turnip-and-driver-loading.2.md` | 59,275 | 57,344 | -1,931 | **full** |
| `12-turnip-and-driver-loading.3.md` | 57,853 | 57,344 | -509 | **full** |
| `12-turnip-and-driver-loading.4.md` | 55,902 | 57,344 | 1,442 | **full** |
| `12-turnip-and-driver-loading.5.md` | 4,900 | 57,344 | 52,444 |  |
| `13-wine-proton-fex.md` | 58,359 | 57,344 | -1,015 | **full** |
| `13-wine-proton-fex.2.md` | 57,519 | 57,344 | -175 | **full** |
| `13-wine-proton-fex.3.md` | 57,007 | 57,344 | 337 | **full** |
| `13-wine-proton-fex.4.md` | 26,963 | 57,344 | 30,381 |  |
| `14-dxvk.md` | 59,768 | 57,344 | -2,424 | **full** |
| `14-dxvk.2.md` | 56,213 | 57,344 | 1,131 | **full** |
| `14-dxvk.3.md` | 21,540 | 57,344 | 35,804 |  |
| `15-vkd3d-proton.md` | 58,209 | 57,344 | -865 | **full** |
| `15-vkd3d-proton.2.md` | 16,761 | 57,344 | 40,583 |  |
| `16-gamenative-app.md` | 57,762 | 57,344 | -418 | **full** |
| `16-gamenative-app.2.md` | 17,688 | 57,344 | 39,656 |  |
| `17-gamenative-settings.md` | 58,028 | 57,344 | -684 | **full** |
| `17-gamenative-settings.2.md` | 14,177 | 57,344 | 43,167 |  |
| `18-banana-native.md` | 58,506 | 57,344 | -1,162 | **full** |
| `18-banana-native.2.md` | 56,636 | 57,344 | 708 | **full** |
| `18-banana-native.3.md` | 52,583 | 57,344 | 4,761 |  |
| `19-dolphin-and-native-ports.md` | 57,953 | 57,344 | -609 | **full** |
| `19-dolphin-and-native-ports.2.md` | 56,495 | 57,344 | 849 | **full** |
| `19-dolphin-and-native-ports.3.md` | 45,590 | 57,344 | 11,754 |  |
| `20-measurement.md` | 56,405 | 57,344 | 939 | **full** |
| `20-measurement.2.md` | 49,107 | 57,344 | 8,237 |  |
| `research/STATE.md` | 29,778 | 32,768 | 2,990 |  |
| `research/STATE.fixes.md` | 7,406 | 57,344 | 49,938 |  |
| `research/STATE.open-items.md` | 14,040 | 57,344 | 43,304 |  |

A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain page N --write` opens: see the spine's "Growing The Chain". A first page's `## Pages` table is not counted. The spine's budget grows with the links (6 KB plus 432 bytes a link; a row may take 640). `research/STATE.md` (loaded into every session, 32 KB) keeps a summary of each of its topic pages (`research/STATE.<topic>.md`, 56 KB each), where the detail goes; a full topic page splits into a new topic (`f7 chain check`).

## What waits for each link

| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |
|---|---|---|---|---|---|---|
| 1 | 59 | 51 · 8 · 0 | 2026-12-04-queue-labels (55), 2026-12-04-queue (4) | 56,629 B | - | D1.1, D1.2, D1.3, D1.5, D1.6, D1.8, D1.9, D1.10 … |
| 2 | 76 | 67 · 6 · 3 | 2026-12-04-queue-labels (59), 2026-12-04-queue (14), pool (3) | 16,532 B | 1 | D2.1, D2.2, D2.3, D2.4, D2.5, D2.8, D2.9, D2.11 … |
| 3 | 129 | 107 · 17 · 5 | 2026-12-04-queue-labels (123), 2026-12-04-queue (6) | 58,295 B | 1 | D3.1, D3.4, D3.5, D3.7, D3.8, D3.9, D3.10, D3.11 … |
| 4 | 54 | 48 · 5 · 1 | 2026-12-04-queue-labels (40), 2026-12-04-queue (14) | 49,925 B | - | D4.1, D4.2, D4.4, D4.5, D4.13, D4.14, D4.23, D4.24 … |
| 5 | 252 | 169 · 56 · 25 | 2026-12-04-queue-labels (199), 2026-12-04-queue (34), 2026-12-04-gemini-research (7) | 43,796 B | 2 | D5.1, D5.3, D5.5, D5.6, D5.8, D5.9, D5.10, D5.11 … |
| 6 | 92 | 72 · 17 · 3 | 2026-12-04-queue-labels (87), 2026-12-04-queue (5) | 50,307 B | - | D6.2, D6.4, D6.5, D6.6, D6.8, D6.9, D6.11, D6.13 … |
| 7 | 294 | 218 · 53 · 23 | 2026-12-04-queue-labels (243), 2026-12-04-queue (48), 2026-12-05-expert-measurement-gaps (2) | 12,327 B | 3 | D7.1, D7.2, D7.3, D7.4, D7.5, D7.7, D7.8, D7.9 … |
| 8 | 53 | 38 · 13 · 2 | 2026-12-04-queue-labels (28), 2026-12-04-queue (24), pool (1) | 40,632 B | - | D8.1, D8.2, D8.9, D8.10, D8.14, D8.15, D8.16, D8.17 … |
| 9 | 31 | 15 · 15 · 1 | 2026-12-04-queue-labels (18), 2026-12-04-queue (11), 2026-12-05-expert-measurement-gaps (1) | 17,403 B | - | O9.1, O9.2, O9.3, O9.5, O9.6, O9.8 |
| 10 | 231 | 190 · 22 · 19 | 2026-12-04-queue-labels (200), 2026-12-04-queue (19), 2026-12-04-gemini-research (5) | 20,280 B | 2 | D10.1, D10.4, D10.6, D10.8, D10.9, D10.11, D10.14, D10.15 … |
| 11 | 302 | 238 · 45 · 19 | 2026-12-04-queue-labels (223), 2026-12-04-queue (70), 2026-12-05-fold7-reads (5) | 49,784 B | 2 | D11.1, D11.2, D11.3, D11.4, D11.5, D11.6, D11.7, D11.8 … |
| 12 | 375 | 342 · 26 · 7 | 2026-12-04-queue (186), 2026-12-04-queue-mesa-link12 (97), 2026-12-04-queue-labels (83) | 50,506 B | 2 | D12.2, D12.3, D12.7, D12.8, D12.9, D12.10, D12.11, D12.12 … |
| 13 | 250 | 214 · 28 · 8 | 2026-12-04-queue (189), 2026-12-04-queue-labels (49), pool (12) | 29,528 B | 2 | D13.1, D13.2, D13.5, D13.9, D13.10, D13.12, D13.14, D13.15 … |
| 14 | 484 | 406 · 56 · 22 | 2026-12-04-queue (452), 2026-12-04-queue-labels (23), pool (8) | 34,511 B | 4 | D14.1, D14.2, D14.3, D14.4, D14.5, D14.6, D14.7, D14.8 … |
| 15 | 58 | 45 · 10 · 3 | 2026-12-04-queue (29), 2026-12-04-queue-labels (28), pool (1) | 39,718 B | - | D15.1, D15.3, D15.5, D15.8, D15.10, D15.18, D15.20, D15.22 … |
| 16 | 51 | 45 · 6 · 0 | 2026-12-04-queue-labels (35), 2026-12-04-queue (12), pool (4) | 39,238 B | - | D16.1, D16.2, D16.7, D16.10, D16.12, D16.13, D16.16, D16.17 … |
| 17 | 73 | 63 · 10 · 0 | 2026-12-04-queue-labels (40), 2026-12-04-queue (32), pool (1) | 42,483 B | - | D17.1, D17.2, D17.3, D17.5, D17.6, D17.8, D17.15, D17.16 … |
| 18 | 271 | 223 · 34 · 14 | 2026-12-04-queue-labels (221), 2026-12-04-queue (40), pool (10) | 4,307 B | 3 | D18.1, D18.2, D18.3, D18.4, D18.7, D18.10, D18.11, D18.12 … |
| 19 | 323 | 283 · 29 · 11 | 2026-12-04-queue (286), 2026-12-04-queue-labels (36), pool (1) | 11,994 B | 2 | D19.2, D19.3, D19.4, D19.6, D19.7, D19.8, D19.9, D19.10 … |
| 20 | 0 | 0 · 0 · 0 | - | 9,176 B | - | - |

*Waiting* counts a line once per link it names, so a line bound for two links counts twice. *Pages to add*: continuation pages the waiting lines would need at about 120 bytes a row beside the text.

## Chain lines a staged line says it contradicts, corrects, updates or answers

35 chain lines, in link order. These are where the chain moves or must be defended: compare each with the staged lines before folding in; the newest evidence wins and the phone's own logs win over everything (a staged line can be the older one, and says so). Read from the words of each staged line's Belongs to cell, so a contradiction worded another way is not here: [2026-12-04-queue/README.md](2026-12-04-queue/README.md), "What changes", lists those found by reading.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| D3.10 | live | TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.12 | partly replaced | KDD25 | **Partly replaced by D3.21, D3.26.** Its "a driver change resets that cache" holds only for a driver with no cache of its own yet, or a new build of one: Banana |
| D5.8 | live | TTD24, TTD25 | The Fold 7 has no vapour chamber: Samsung replaced it with a graphene sheet. In ten published Wild Life stress runs of about 20 minutes on reviewers' phones (ev |
| D5.9 | partly replaced | TMD19 | **Partly replaced by L5.36.** Was: "The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's  |
| D5.30 | partly replaced | XXL2 | **Partly replaced by D5.193: on 5 Dec report 12 made the GPU cap no pass mark in play and withdrew its CPU cap row, and `f7 heat log` judges heat by thermal sta |
| L5.25 | partly replaced | XUL2 | **Partly replaced by L11.28.** Was: "At status 0 the app's CPU was held at Samsung's ceiling while the GPU cap stayed at 1,200 MHz until the phone heated, so on |
| L5.26 | live | QAL2 | The CPU caps follow the temperature, with some load, not the status: they moved within status 4, and one headroom gave three pairs. Every pair is a row of Samsu |
| C5.4 | partly replaced | XVL3, XWL1 | Ocarina targets, each for 30 minutes: 30 in light scenes (likely, unproven); 20 outdoors (borderline on the bare phone; needs moving air or a cooler, or less GP |
| C5.12 | live | XUL1 | **Status 0 is not a cool start.** Before run A, and after a new install or a driver change: restart the phone (the swap refills within minutes: D5.60), unplug i |
| C5.13 | replaced | QAL2, WYL2, XUL2, XXL3 | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| S5.1 | live | QAD38 | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec Refined by D5.141. Refined by L5.66. Refined by D5.347. |
| D7.21 | live | TSD42 | A capped load need not throttle: a reviewer's Fold 7 (12 GB) held Genshin Impact at its 60 fps limit, 59.9 fps on average, for 30 minutes from cold in a 29 °C r |
| D7.25 | live | TVD7 | Cold against sustained in GTA V. The one phone with both figures, the Xiaomi 17T Pro (cooling not stated), ran scripted city driving at about 0.7–0.8 of its ben |
| L7.19 | partly replaced | JAD22, JBD5 | **Partly replaced by D7.51.** Was: "One run proves nothing: identical runs on the Thor differed by up to 10%, and some fell into a slow mode. A floor needs two  |
| D8.10 | live | TUD23 | `steam-cdkey`, signed in to the owning account, got `Fail` from Steam for 271590 (Legacy) and 3240220 (Enhanced), twice on 1 Dec |
| O9.2 | answered | XXL5 | **Answered by D5.74.** Was: "One logged Ocarina session from a cool start (run A), on build 4 with Automatic settings off" |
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
| D5.8 | live | TDD12, THD20, TND1, TND11, TND4, TNL1 … (29) | The Fold 7 has no vapour chamber: Samsung replaced it with a graphene sheet. In ten published Wild Life stress runs of about 20 minutes on reviewers' phones (ev |
| C14.4 | live | JHL1, JMD1, JML1, JMO1, QED6, QEO2 … (27) | Keep DXVK 2.4.1-gplasync for GTA V's first runs; then test one version per session from cool starts: gplasync 2.7.1-1, then 3.1.1, then 3.2 only if 3.1.1 is at  |
| D5.9 | partly replaced | TBL1, TBO3, TGL1, TJL1, TMD19, TND12 … (26) | **Partly replaced by L5.36.** Was: "The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's  |
| D7.29 | live | NQD1, TQD2, TQD3, TQD5, TQL1, TRD24 … (22) | What an update to Android 17 would bring to a session, none of it before the update: a per-app memory limit (per process on One UI 9's base `CP2A.260605.016`, a |
| C7.1 | live | JED2, JEL1, KDL1, KFD4, KGD9, KJD4 … (22) | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (airflow or a cooler for 30 minutes outdoors) Refined by C20.6. |
| D11.35 | live | KCD12, UED18, UED19, UED20, UEL2, UHD11 … (19) | Only newer silicon has these: the Adreno 840's 18 MiB of GMEM (830: 12), reg_size_vec4 128 (830: 96), the GMU clock-control flag in Qualcomm's KGSL list, UBWC 6 |
| D14.32 | live | JMD1, UUL2, VBD2, VBD8, VBL1, VED6 … (19) | The log lines that answer this link, in today's code: 'Found config env:' and 'Effective configuration:' (what DXVK_CONFIG delivered); the device block ('Driver |
| D3.11 | partly replaced | KBD13, KBD14, KBD18, KBD9, KBL2, KCD14 … (18) | **Partly replaced by D18.107, D10.166.** Was: "Memory: the game reserves a 9 GiB pool (6.20 GiB startup heap) and holds about 9–10 GB on a 12 GB phone. Android' |
| D6.16 | live | KPD12, KPD13, KPD14, KPL1, KQD1, KQD12 … (18) | Report 02 ranks twelve possible causes of a gold-looking flash by mechanism, since none is documented on Qualcomm's driver; "gold" is an inference in every case |
| D5.53 | live | KBD2, TED3, TEO1, TFD2, TMD12, TMD13 … (15) | Pause USB PD charging when gaming (bypass charging; Gaming Hub › More › Game Booster) needs a PPS charger of 25 W or more, the battery at 20% or more, an app Sa |
| D11.40 | live | TMD21, TPD16, TPL2, TPL3, TQD31, TSD33 … (15) | Notebookcheck's 12 GB Fold 7 kept 51.5 % (Wild Life) and 57.8 % (Steel Nomad Light) of its best loop, the lowest of the 'for Galaxy' phones in all ten GPU tests |
| C5.13 | replaced | JAO7, KWD2, KWL1, QAL2, TAD27, TAL1 … (14) | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| D7.23 | partly replaced | KCD14, KCD18, THO1, TKD7, TSD6, TXD1 … (14) | **Partly replaced by D10.166.** Was: "The memory-map crash. Linux allows a process 65,530 memory maps by default, and Qualcomm's driver fills them with host blo |
| C7.3 | live | JED4, JEL1, JFD1, JFD4, JFL1, KGD9 … (13) | GTA V Legacy: cap 30 with GameNative's FPS limiter, the game's VSync off, Automatic FPS reduction off; ntsync, Multiblock and TSO on |
| D10.32 | live | JAD6, JAD7, JBD8, JBD9, JBL2, JCD11 … (13) | A 60-second Perfetto trace needs no root: GPU frequency, GPU work periods, GPU memory, thermal temperatures and cooling-device changes, plus SurfaceFlinger's fr |
| D14.4 | live | VBD7, VHD9, VID12, VMD22, VMD27, VMD30 … (13) | DXVK tells Turnip (Vulkan driver ID 18) from Qualcomm's own driver (ID 8). Of the two, only Qualcomm's driver gets VK_EXT_multi_draw switched off ('broken on so |
| D14.19 | live | UUD11, VHD11, VHD12, VHD7, VHL1, VID3 … (13) | DXVK's state cache was removed in 2.7; GameNative's 2.4.1-gplasync keeps it with DXVK_GPLASYNCCACHE=1, and gplasync dropped that option in v2.7-1. DXVK 3.0 adde |
| S5.1 | live | QAD38, TBL3, TDD13, TMD11, TMD15, TMD16 … (12) | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec Refined by D5.141. Refined by L5.66. Refined by D5.347. |
| D7.33 | live | KDD26, TCD12, TCL6, TDD1, TDD5, TDL1 … (12) | Banana Native's frame step in the F7 builds, v0.3.54's own (no F7 patch touches it). The hold is 60 / cap vsyncs of 1/60 s, the menu's 45 and 40 counting as 30; |
| C10.1 | live | KCD15, NSD1, QBD10, TJL3, TKO1, TSD45 … (12) | **Do not update the firmware yet.** It is one-way (binary 5 to 14 for good), gives the GPU almost nothing (no new clock control), likely keeps Samsung's CPU lim |
| D14.7 | live | JGD2, VHD2, VHD4, VMD30, VND10, VND23 … (12) | On both Adreno drivers DXVK binds resources with legacy descriptor sets ('Binding model: Legacy'). Descriptor heaps are kept only on RADV, NVK, llvmpipe, ANV an |
| S14.6 | live | JGD1, VHD18, VHD5, VID9, VIL3, VJD1 … (12) | One-subsystem switches: dxvk.enableGraphicsPipelineLibrary, enableDescriptorHeap/Buffer, d3d11.relaxedBarriers, reproducibleCommandStream, DXVK_SHADER_CACHE=0,  |
| D3.5 | live | KDD1, KDD2, KDD5, KDD6, KFD1, KFD2 … (11) | The PC recompiles (Hookshot v3.0.1, Longshot v3.2.0) are Windows x64 and Linux x86-64 builds only. Under FEX they would need AVX2 (the Linux AppImage), mesh sha |
| D7.11 | live | KBD18, KRD17, KSD4, TPD5, TRD23, TSD4 … (11) | On a 12 GB AYN Odin 2 (Adreno 740, Android 13, Turnip; Banana Native test builds, 27 Nov 2026) Ocarina was killed by Android's low-memory killer 15.5–20.5 minut |
| D7.13 | live | TRD21, TTD4, TTD5, TTD6, TTL1, TUD15 … (11) | No controlled GTA V measurement exists on a Fold 7. The only Fold 7 figures are GameNative's crowd telemetry (180 days to 1 Dec 2026; Legacy: 147 of 219 session |
| D11.6 | live | UFD5, UFD6, UFL1, UGD13, UGD7, UGD8 … (11) | Memory (DDR) request per step, same files (D11.46), default (range) in MHz: 1,050–1,200 MHz 4,761 (fixed); 967 4,224 (to 4,761); 832–900 4,224 (from 2,736); 734 |
| D11.36 | live | UGD10, UHD27, UHD28, UHD29, UHD31, UHL5 … (11) | The AQE, two helper cores for binning and low-priority compute, is on for the 830 in Qualcomm's and Samsung's kernel sources (gen80000_aqe.fw), and both define  |
| D14.1 | live | QFD6, QFD8, QFL1, VBD1, VBD2, VBD9 … (11) | DXVK's gate is Vulkan 1.3, not 1.4 (DxvkVulkanApiVersion is VK_API_VERSION_1_3). A GPU is refused only if it reports less than 1.3, has no graphics queue, lacks |
| D14.22 | live | VBD6, VCD12, VJD12, VJL2, VKL1, VKL3 … (11) | GameNative's default, 2.4.1-gplasync, predates DXVK's timeline semaphores and all of its tiler work (2.6 on); it keeps the state cache and async compilation, an |
| L14.18 | partly replaced | VHD6, VJD3, VJD8, VJL1, VKD13, VMD29 … (11) | **Partly replaced by L15.23.** Was: "Direct3D 11 feature levels under DXVK: Qualcomm's stock driver, with no sparse aliasing, stays below 12_0 (at most 11_1); T |
| D18.27 | live | KBD20, KDD12, TAD25, TDD10, TDD15, TJD4 … (11) | The panel's refresh rate on 1 Dec (the 23:30 session, thermal status 4) moved between about 30 and 120 Hz: the cover panel fell to about 30 Hz after each 30 fps |
| D1.9 | partly replaced | JFD4, JFL1, KMD5, KZD26, TPD9, TRD13 … (10) | **Partly replaced by D1.29.** Was: "The one controlled test (tarikbc/gtav-android: AYN Thor, 8 Gen 2, 16 GB, fan-cooled at 86–88 °C, GameNative 1.3.0, Legacy 1. |
| D4.23 | live | JND1, KKD1, KKD2, KKL1, NXD3, UZD15 … (10) | Licences and keys, as corrected on 2 Dec 2026: GameNative GPL-3.0, Dolphin GPL-2.0-or-later, Wine LGPL-2.1+, FEX MIT. Banana Native's Android app is GPL-3.0-or- |
| D5.51 | live | TMD11, TMD18, TMD6, TML1, TND2, TNL1 … (10) | Cooler gains measured elsewhere, one run each, none on a foldable: a clip-on Peltier raised the lowest Wild Life Extreme loop ×1.43 on a Galaxy S24 FE (48.6 → 7 |
| C5.4 | partly replaced | QAL3, QAO2, TBL1, TBL2, TML1, TRL1 … (10) | Ocarina targets, each for 30 minutes: 30 in light scenes (likely, unproven); 20 outdoors (borderline on the bare phone; needs moving air or a cooler, or less GP |
| D7.37 | partly replaced | JCD15, KZD40, TBO3, TND18, TND22, TND23 … (10) | **Partly replaced by L20.40.** Was: "`thermal.power_watts()` takes `abs(current_now)` and guesses its unit by size (under 20,000 = mA), and `f7 bench` averages  |
| D10.28 | live | JAD12, JAD8, KZD1, KZD17, KZL4, TMD2 … (10) | Readable on a retail Fold 7 without root: logcat, the tombstones in `adb bugreport`, and `dumpsys` of SurfaceFlinger, gfxinfo, thermalservice, performance_hint  |
| B10.4 | live | JAD6, JAL5, JBD7, JCD13, JCD16, JCD17 … (10) | `f7 trace`: send the Perfetto config for one 60-second window and pull the trace into the session folder, never the repository |
| D11.3 | live | TBL2, TFD5, TFL3, UGD13, UJD16, UJD22 … (10) | Samsung's SM8750 kernel tree (the Galaxy S25+ source; two S25 releases agree, D11.46) gives 15 GPU steps: 1,200, 1,100, 1,050, 967, 900, 832, 734, 660, 607, 525 |
| C11.5 | partly replaced | FRL4, FRL8, JCL1, JCL3, QBD12, QBL3 … (10) | On this firmware the shell's gpuclk is refused, so for now the GPU clock comes only from apps' own logs; for a GameNative run the kit has none. A clock at its c |

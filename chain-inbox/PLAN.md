# The fold-in plan

Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).

**5,142 staged lines** wait, 0 of them failing the audit; 59 name no link. Not counted here: 79 that are a second staging of a fact (their Belongs to cell says "staged again as") and 123 claims the checkers rejected (X lines: kept so the same claim is not staged again, never folded in). 76 logic and conclusion lines that name no link are counted under the link most of the staged lines they follow from belong to, and 175 open items that name none under the link of the staged lines they name, or else of the slice they stand in. The phone's own runs (`2026-12-04-fold7-runs`, `2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.

## Room on each page

| Page | Bytes | Budget | Free | |
|---|---|---|---|---|
| `README.md` | 13,805 | 14,784 | 979 |  |
| `01-routes.md` | 54,207 | 57,344 | 3,137 |  |
| `01-routes.2.md` | 571 | 57,344 | 56,773 |  |
| `02-recompiled-ports.md` | 40,181 | 57,344 | 17,163 |  |
| `03-ocarina-runner.md` | 50,205 | 57,344 | 7,139 |  |
| `03-ocarina-runner.2.md` | 594 | 57,344 | 56,750 |  |
| `04-what-to-build.md` | 57,291 | 57,344 | 53 | **full** |
| `04-what-to-build.2.md` | 831 | 57,344 | 56,513 |  |
| `05-heat.md` | 57,328 | 57,344 | 16 | **full** |
| `05-heat.2.md` | 840 | 57,344 | 56,504 |  |
| `06-ocarina-picture-and-build.md` | 46,328 | 57,344 | 11,016 |  |
| `07-thirty-fps-floor.md` | 57,332 | 57,344 | 12 | **full** |
| `07-thirty-fps-floor.2.md` | 968 | 57,344 | 56,376 |  |
| `08-gta-v-on-the-phone.md` | 57,136 | 57,344 | 208 | **full** |
| `08-gta-v-on-the-phone.2.md` | 1,005 | 57,344 | 56,339 |  |
| `09-next-data.md` | 20,700 | 57,344 | 36,644 |  |
| `10-phone-platform.md` | 57,309 | 57,344 | 35 | **full** |
| `10-phone-platform.2.md` | 1,015 | 57,344 | 56,329 |  |
| `11-gpu-and-qualcomm-driver.md` | 57,330 | 57,344 | 14 | **full** |
| `11-gpu-and-qualcomm-driver.2.md` | 998 | 57,344 | 56,346 |  |
| `12-turnip-and-driver-loading.md` | 57,340 | 57,344 | 4 | **full** |
| `12-turnip-and-driver-loading.2.md` | 1,015 | 57,344 | 56,329 |  |
| `13-wine-proton-fex.md` | 57,314 | 57,344 | 30 | **full** |
| `13-wine-proton-fex.2.md` | 1,458 | 57,344 | 55,886 |  |
| `14-dxvk.md` | 57,336 | 57,344 | 8 | **full** |
| `14-dxvk.2.md` | 1,776 | 57,344 | 55,568 |  |
| `15-vkd3d-proton.md` | 57,334 | 57,344 | 10 | **full** |
| `15-vkd3d-proton.2.md` | 1,993 | 57,344 | 55,351 |  |
| `16-gamenative-app.md` | 57,227 | 57,344 | 117 | **full** |
| `16-gamenative-app.2.md` | 1,956 | 57,344 | 55,388 |  |
| `17-gamenative-settings.md` | 57,327 | 57,344 | 17 | **full** |
| `17-gamenative-settings.2.md` | 1,028 | 57,344 | 56,316 |  |
| `18-banana-native.md` | 57,329 | 57,344 | 15 | **full** |
| `18-banana-native.2.md` | 1,021 | 57,344 | 56,323 |  |
| `19-dolphin-and-native-ports.md` | 57,335 | 57,344 | 9 | **full** |
| `19-dolphin-and-native-ports.2.md` | 994 | 57,344 | 56,350 |  |
| `20-measurement.md` | 1,739 | 57,344 | 55,605 |  |
| `research/STATE.md` | 21,393 | 32,768 | 11,375 |  |
| `research/STATE.fixes.md` | 6,933 | 57,344 | 50,411 |  |
| `research/STATE.open-items.md` | 9,303 | 57,344 | 48,041 |  |

A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain page N --write` opens: see the spine's "Growing The Chain". A first page's `## Pages` table is not counted. The spine's budget grows with the links (6 KB plus 432 bytes a link; a row may take 640). `research/STATE.md` (loaded into every session, 32 KB) keeps a summary of each of its topic pages (`research/STATE.<topic>.md`, 56 KB each), where the detail goes; a full topic page splits into a new topic (`f7 chain check`).

## What waits for each link

| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |
|---|---|---|---|---|---|---|
| 1 | 77 | 58 · 14 · 4 | 2026-12-04-queue-labels (55), 2026-12-04-queue (14), 2026-12-05-exam (7) | 59,910 B | - | D1.1, D1.2, D1.3, D1.4, D1.5, D1.6, D1.8, D1.9 … |
| 2 | 87 | 74 · 9 · 3 | 2026-12-04-queue-labels (60), 2026-12-04-queue (24), 2026-12-05-exam (2) | 17,163 B | 1 | D2.1, D2.2, D2.3, D2.4, D2.5, D2.6, D2.7, D2.8 … |
| 3 | 163 | 132 · 24 · 6 | 2026-12-04-queue-labels (135), 2026-12-04-queue (25), 2026-12-05-exam (3) | 63,889 B | 1 | D3.1, D3.4, D3.5, D3.7, D3.8, D3.9, D3.10, D3.11 … |
| 4 | 81 | 65 · 12 · 2 | 2026-12-04-queue-labels (41), 2026-12-04-queue (34), 2026-12-04-gemini-measurement-gaps (3) | 56,566 B | - | D4.1, D4.2, D4.4, D4.5, D4.11, D4.13, D4.14, D4.23 … |
| 5 | 805 | 554 · 155 · 71 | 2026-12-04-queue-labels (366), 2026-12-04-queue (149), 2026-12-04-gemini-research (72) | 56,520 B | 6 | D5.1, D5.2, D5.3, D5.5, D5.6, D5.7, D5.8, D5.9 … |
| 6 | 138 | 108 · 23 · 6 | 2026-12-04-queue-labels (105), 2026-12-04-queue (17), 2026-12-05-exam (9) | 11,016 B | 2 | D6.1, D6.2, D6.4, D6.5, D6.6, D6.8, D6.9, D6.10 … |
| 7 | 537 | 379 · 109 · 38 | 2026-12-04-queue-labels (255), 2026-12-04-queue (135), 2026-12-04-gemini-research (32) | 56,388 B | 4 | D7.1, D7.2, D7.3, D7.4, D7.5, D7.6, D7.7, D7.8 … |
| 8 | 135 | 91 · 34 · 10 | 2026-12-04-queue (78), 2026-12-04-queue-labels (32), 2026-12-05-exam (13) | 56,547 B | 1 | D8.1, D8.2, D8.4, D8.5, D8.9, D8.10, D8.12, D8.14 … |
| 9 | 109 | 64 · 30 · 10 | 2026-12-04-queue-labels (32), 2026-12-04-queue (30), 2026-12-05-expert-measurement-gaps (11) | 36,644 B | 1 | O9.1, O9.2, O9.3, O9.4, O9.5, O9.6, O9.7, O9.8 … |
| 10 | 439 | 357 · 45 · 33 | 2026-12-04-queue-labels (225), 2026-12-04-queue (94), 2026-12-04-gemini-research (37) | 56,364 B | 3 | D10.1, D10.4, D10.6, D10.8, D10.9, D10.10, D10.11, D10.12 … |
| 11 | 479 | 361 · 79 · 37 | 2026-12-04-queue-labels (235), 2026-12-04-queue (163), 2026-12-04-gemini-research (17) | 56,360 B | 3 | D11.1, D11.2, D11.3, D11.4, D11.5, D11.6, D11.7, D11.8 … |
| 12 | 871 | 745 · 90 · 35 | 2026-12-04-queue (601), 2026-12-04-queue-mesa-link12 (130), 2026-12-04-queue-labels (94) | 56,333 B | 5 | D12.1, D12.2, D12.3, D12.7, D12.8, D12.9, D12.10, D12.11 … |
| 13 | 567 | 471 · 69 · 27 | 2026-12-04-queue (486), 2026-12-04-queue-labels (50), 2026-12-05-gemini-b-c-checked (12) | 55,916 B | 4 | D13.1, D13.2, D13.3, D13.5, D13.9, D13.10, D13.12, D13.14 … |
| 14 | 696 | 572 · 89 · 33 | 2026-12-04-queue (638), 2026-12-04-queue-labels (24), 2026-12-05-gemini-b-c-checked (19) | 55,576 B | 5 | D14.1, D14.2, D14.3, D14.4, D14.5, D14.6, D14.7, D14.8 … |
| 15 | 145 | 100 · 38 · 6 | 2026-12-04-queue (92), 2026-12-04-queue-labels (30), 2026-12-05-exam (12) | 55,361 B | 1 | D15.1, D15.2, D15.3, D15.4, D15.5, D15.6, D15.7, D15.8 … |
| 16 | 105 | 85 · 18 · 1 | 2026-12-04-queue (50), 2026-12-04-queue-labels (36), 2026-12-05-exam (7) | 55,505 B | - | D16.1, D16.2, D16.3, D16.4, D16.5, D16.7, D16.8, D16.9 … |
| 17 | 172 | 136 · 30 · 4 | 2026-12-04-queue (120), 2026-12-04-queue-labels (40), 2026-12-05-exam (8) | 56,333 B | 1 | D17.1, D17.2, D17.3, D17.5, D17.6, D17.7, D17.8, D17.9 … |
| 18 | 466 | 380 · 66 · 18 | 2026-12-04-queue-labels (287), 2026-12-04-queue (114), 2026-12-05-exam (18) | 56,338 B | 4 | D18.1, D18.2, D18.3, D18.4, D18.7, D18.9, D18.10, D18.11 … |
| 19 | 568 | 490 · 55 · 22 | 2026-12-04-queue (521), 2026-12-04-queue-labels (37), 2026-12-05-exam (8) | 56,359 B | 3 | D19.1, D19.2, D19.3, D19.4, D19.6, D19.7, D19.8, D19.9 … |
| 20 | 0 | 0 · 0 · 0 | - | 55,605 B | - | - |

*Waiting* counts a line once per link it names, so a line bound for two links counts twice. *Pages to add*: continuation pages the waiting lines would need at about 120 bytes a row beside the text.

## Chain lines a staged line says it contradicts, corrects, updates or answers

95 chain lines, in link order. These are where the chain moves or must be defended: compare each with the staged lines before folding in; the newest evidence wins and the phone's own logs win over everything (a staged line can be the older one, and says so). Read from the words of each staged line's Belongs to cell, so a contradiction worded another way is not here: [2026-12-04-queue/README.md](2026-12-04-queue/README.md), "What changes", lists those found by reading.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| D2.20 | partly replaced | TWD4 | **Partly replaced by D11.12.** Was: "The readings a benchmark needs come without root: `dumpsys SurfaceFlinger`, `gfxinfo`, `thermalservice`, the CPU clocks, lo |
| D3.10 | live | TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.12 | partly replaced | KDD25 | **Partly replaced by D3.21.** Its "a driver change resets that cache" holds only for a driver with no cache of its own yet, or a new build of one: Banana keeps  |
| D3.18 | live | THD8 | Neither runner has published a Fold 7 measurement: Banana's device pages list no Fold 7, and Anka's README says every number is from one POCO F8 Pro (read 3 Dec |
| D5.5 | live | JAD2, XGD1, XGD2 | At 23:30, on the five-second lines read at 160 MHz the GPU was busy 285–305 ms a frame and the game ran 3.0–3.5 fps; on those read at 222 MHz, 209–211 ms and 4. |
| D5.8 | live | TTD24, TTD25 | The Fold 7 has no vapour chamber: Samsung replaced it with a graphene sheet. In ten published Wild Life stress runs of about 20 minutes on reviewers' phones (ev |
| D5.9 | live | TMD19 | The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's 20-minute Solar Bay stress test held |
| D5.14 | partly replaced | XUD9 | **Partly replaced by D5.38.** Was: "Two third-party notes give a Galaxy S25 Ultra's skin thresholds as light 40, moderate 42, severe 45 and critical 47 °C: head |
| D5.21 | live | JAD1 | GPU work a frame (busy time times clock): the throttled 3D scene at 23:30 about 46 million cycles (209 ms at 222 MHz); outside Kokiri Forest on a fan-cooled AYN |
| D5.24 | live | TCD7 | The overlay's dot is yellow from status 1, headroom 0.85 or a CPU cap below 85% of the top clock, and red from status 2, headroom 1.0 or a cap below 65%. Samsun |
| D5.30 | live | XXL2 | The pass test, on the runner's own log after a cool start: thermal 0 or 1 on every five-second line; headroom levelling off below about 0.90 (where status 2 beg |
| D5.34 | live | KL9 | How fast the Fold 7 cools with the game closed is unmeasured. A simple model gives half the excess gone in 8 minutes and nine tenths in 26 folded, 4 and 15 open |
| D5.37 | live | XFD5 | No setting lifts Samsung's limits without root: the "disable thermal throttling" switch was a leaked screenshot of an internal build; on One UI 8 (a Galaxy Tab  |
| D5.42 | live | TCD4 | Its CPU caps were 1,996 / 1,958 MHz at thermal status 0 (headroom 0.82) for the first minutes, with brief 2,227 / 2,246, then 960–1,785 MHz once hot: the record |
| D5.43 | live | CPD1 | `f7 heat check`, as the kit's code reads: a pass needs a whole reading with thermal status 0, headroom 0.70 or less, the battery at 35 °C or less, each CPU clus |
| D5.51 | live | TMD10 | Cooler gains measured elsewhere, one run each, none on a foldable: a clip-on Peltier raised the lowest Wild Life Extreme loop ×1.43 on a Galaxy S24 FE (48.6 → 7 |
| D5.52 | live | XGD2 | Report 12's readings to replace its estimates: whole-phone watts from `f7 bench`, unplugged, once per scene, against 2.5 W or less in light scenes and 3.5 W or  |
| L5.25 | live | XUL2 | At status 0 the app's CPU was held at Samsung's ceiling while the GPU cap stayed at 1,200 MHz until the phone heated, so on this phone a cool start gives back G |
| L5.26 | live | QAL2 | The CPU caps follow the temperature, with some load, not the status: they moved within status 4, and one headroom gave three pairs. Every pair is a row of Samsu |
| C5.4 | live | XVL3, XWL1 | Ocarina targets, each for 30 minutes: 30 in light scenes (likely, unproven); 20 outdoors (borderline on the bare phone; needs moving air or a cooler, or less GP |
| C5.7 | live | CPC1 | The start check, before every session: thermal 0, headroom 0.70 or less and the GPU cap at 1200 on the five-second line; the battery at 35 °C or less and no CPU |
| C5.8 | live | QAD11, QAL7, TKD3 | Warm up once per install and after any driver change, with `DM_VK_PREWARM=0` until then, and cool again before a measured run |
| C5.12 | live | QAD7, XUL1 | **Status 0 is not a cool start.** Before run A, and after a new install or a driver change: restart the phone (it empties the swap), unplug it and open it; let  |
| C5.13 | live | GRL3, QAD8, QAL2, TCL2, WYL2, XUD5, XUL2, XXL3 | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| S5.1 | live | HD10, HD11, QAD30, QAD38 | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec |
| D7.15 | live | XYD5 | FPS 07's floor test, its own proposal on Google's method (no source sets the thresholds). Late: a frame over 37.5 ms at a 30 cap; minutes 2–30 judged. **Strict* |
| D7.21 | live | TSD42 | A capped load need not throttle: a reviewer's Fold 7 (12 GB) held Genshin Impact at its 60 fps limit, 59.9 fps on average, for 30 minutes from cold in a 29 °C r |
| D7.25 | live | TVD7 | Cold against sustained in GTA V. The one phone with both figures, the Xiaomi 17T Pro (cooling not stated), ran scripted city driving at about 0.7–0.8 of its ben |
| L7.19 | live | JAD22, JBD5 | One run proves nothing: identical runs on the Thor differed by up to 10%, and some fell into a slow mode. A floor needs two passing 30-minute runs from a cool s |
| C7.1 | live | QAD22, QAL5 | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (airflow or a cooler for 30 minutes outdoors) |
| C7.6 | live | XYD5 | The proof: `f7 bench` gives a late-frame verdict per minute (strict, practical, fail or void) |
| D8.10 | live | TUD23 | `steam-cdkey`, signed in to the owning account, got `Fail` from Steam for 271590 (Legacy) and 3240220 (Enhanced), twice on 1 Dec |
| D8.15 | live | GRD11 | In package 7006, with the service's system calls traced, the service took about 215 ms to check the launcher's signature, then about 450 ms per message, most of |
| D8.16 | live | GRD11, WCD15 | Wine's `services.exe` starts a service with a fresh environment and keeps exactly three FEX variables, `FEX_APP_DATA_LOCATION`, `FEX_APP_CONFIG_LOCATION` and `F |
| D8.40 | live | WCD28, WCL4 | F7 Wine's README and patch table (3 Dec): besides 0009, the working build (7013) held 0001, 0003, 0005, 0006 and 0008, none shown to be needed. Without 0006 the |
| L8.9 | live | WCD15 | The service did not run on FEX's defaults: Wine keeps the variables that point FEX at its files, and GameNative's file for the service holds Stability's values, |
| C8.2 | live | GRD3 | Patch 0001 fixes a real Wine bug and can go upstream |
| C8.5 | live | WCD15 | What the phone has shown for each F7 Wine patch. Seen doing what it was made for: 0001 (7001), 0003 (7001), 0005 (7006), 0009 (7013). Shown to be needed: only e |
| C8.6 | live | QBD3 | Valve's full Steam client, as GameNative ships it, cannot start GTA V Legacy on this phone, and waiting does not help. Next is route C (replace `steam.cfg` so t |
| B8.2 | live | QBD1 | GameNative F7 patch 0004, Show CD key: a Steam game's menu › Show CD key asks Steam for the key it holds and shows it with Copy |
| O9.1 | live | QAD1, XUD9 | The phone's own light, moderate and critical heat lines, at rest and right after a session. The doctor half is done: the skin's SEVERE line is 45.0 °C (D5.38) |
| O9.2 | live | QAD8, XXD6, XXL5 | One logged Ocarina session from a cool start (run A), on build 4 with Automatic settings off |
| O9.5 | live | QAD23 | What the GPU clock floor costs on a cool phone. Answered in part: Samsung holds the app's CPU at 1,996 / 1,958 MHz at thermal status 0 (C5.13, a warm phone on 2 |
| O9.8 | live | QAD26, QAD30 | Cool-down time, folded against open, a fan or the Black Shark cooler, whether classing Banana Native as a game lifts Samsung's CPU ceiling, and the GPU work per |
| O9.11 | live | QAD4 | The phone-only platform values, read in one sitting with every game closed: firmware and kernel lines, RAM Plus, the driver's Vulkan profile, what the shell can |
| D10.20 | live | UYD2 | LLVM's `oryon-1` CPU model is Armv8.6-A plus NEON, crypto (AES, SHA2, SHA3, SM4), CRC, LSE atomics, RCPC, RDM, DotProd, I8MM, BF16, JS conversion, pointer authe |
| D10.33 | live | JCD20 | What such a trace cannot show: AOSP lets Perfetto record vendor events such as Qualcomm's kgsl/* only on userdebug or eng builds, so on a retail phone they are  |
| D10.38 | live | KBD23 | 16 KB pages: Google Play requires 16 KB support from apps that target API 35 or newer and from 1 Feb 2027 will not accept updates without it. NDK r28+ aligns fo |
| D10.43 | live | TJD7 | Fold 7 updates install in the background into the other A/B slot, and a restart switches to it (Sammy Fans, Aug 2025; report 13) |
| D10.50 | live | FKD3 | Samsung's SM8750 tree is shared: the three releases read, two European Galaxy S25 ones (mirrored 10 Mar 2025, kernel 6.6.30; 29 Nov 2025, 6.6.77) and the S25+'s |
| C10.1 | live | TDD17, TJD14, UED23, URD1 | **Do not update the firmware yet.** It is one-way (binary 5 to 14 for good), gives the GPU almost nothing (no new clock control), likely keeps the app's CPU cei |
| C10.9 | live | ULD13 | adb can change little: Game Mode votes for game-category apps, the phantom-process limit and fold-state tests. Leave Developer options › Experimental: Enable AN |
| O10.9 | live | FKD3, FKD4 | **Partly answered by D10.50, D10.51 (3 Dec):** the GPU files and every cap pair logged here match the S25 trees. Still open: the Fold 7's own kernel source pack |
| D11.20 | live | ZJD6 | Twelve VK_QCOM extensions on .39 (line 142): render-pass store ops, shader resolve and transform, rotated copies, tile properties, cubic filter weights, YCbCr d |
| D11.21 | live | WID15 | Memory and limits on .39: an image heap of 15,103 MiB, equal to MemTotal (line 368); guest memory type 6 (0xf: device local, host visible, coherent and cached)  |
| D11.26 | live | UED39 | 1.3.284 names the header revision: a Vulkan 1.3 driver on May 2024 headers. Every stock 830 driver reports 1.3.284, 840 drivers 1.4; the newest specification is |
| D11.47 | live | WIL4, WZL1 | The DirectX 12 probe on this phone (Turnip, D8.27) printed 'Adreno (TM) 830 (), vendor 0x5143, device 0x0001', unexplained in the Adreno report (that 0x44050001 |
| C11.5 | live | QAD4 | On this firmware the shell's gpuclk is refused, so for now the GPU clock comes only from apps' own logs; for a GameNative run the kit has none. A clock at its c |
| O11.10 | live | FKD6 | **Partly answered by D11.46, D11.48 (3 Dec):** the four (clock table, busy burst, cache slice, AQE) match in three Samsung releases. Still open: does the Fold 7 |
| D12.22 | live | BTD5 | Banners-Turnip, on an AYANEO Pocket FIT Elite: with 128-wide waves all 660 subgroup tests failed (picked as failing), with 64 lanes 629 passed, on Qualcomm's dr |
| D12.55 | live | WUD10 | Turnip has had present timing since Mesa 26.1, but Android documents it only from Android 17, and present wait needs Mesa's own window system, so not in adrenot |
| D12.66 | live | BTD7 | Mesa 26.3.2 was still untagged at 18:04 UTC on 3 Dec, D12.13's calendar unchanged; of the Oct–Nov A8xx and KGSL fixes its staging branch holds only the 21 Nov w |
| L12.4 | live | WVL1 | V30 differs from current Mesa in three ways, none of them flushall: 128-wide waves, concurrent binning (even under nolrz, but with DXVK's and VKD3D-Proton's sys |
| L12.10 | live | XPD18 | GameNative adds nolrz only to driver names with 'gen8', so AIO and R3 run with LRZ on: a fair A/B sets nolrz by hand on that arm, and only such a driver can tes |
| C12.2 | live | YWD1 | Driver per app. GameNative: Wrapper with Turnip Gen8 V30, the baseline the probe passed on. Banana Native: System. Dolphin: System, where it applies its Qualcom |
| D13.18 | live | BFD7, VUD16, WDD21, WED2 | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| D13.23 | live | WBD23 | The Snapdragon 8 Elite's (SM8750) CPU flags in hrw's `arm-socs-table`, built from submitted `/proc/cpuinfo`, include sha2, atomics, lrcpc, ilrcpc (LRCPC2), usca |
| L13.10 | live | GRD3 | Patch 0001 can go to WineHQ as it is, a merge request with its test; as nobody upstream knows of the bug (L13.7), sending it is the likeliest way it gets fixed  |
| L13.17 | live | VVD12, VVL1, VXD15, VXL1 | Android kernels do not fill `TPIDRRO_EL0` [inferred], so on this phone RDTSCP and RDPID keep FEX's slow path. |
| C13.3 | live | GRD3 | Patch 0001 is the only fix for error 433 found: WineHQ, all 773 open merge requests, wine-staging and Valve's branches have none, and !11829 alone would not fix |
| B13.5 | live | GRD3 | Send patch 0001 to WineHQ as a merge request with its test, titled `kernelbase: Accept a lowercase drive letter in QueryFullProcessImageNameW(PROCESS_NAME_NATIV |
| D14.1 | live | ZFD11 | DXVK's gate is Vulkan 1.3, not 1.4 (DxvkVulkanApiVersion is VK_API_VERSION_1_3). A GPU is refused only if it reports less than 1.3, has no graphics queue, lacks |
| D14.3 | live | JHD3 | Qualcomm's side of the gate, from other phones: Vulkan 1.3.284 passes, every required extension is listed (maintenance5 and 6, load/store-op-none, robustness2,  |
| D14.15 | live | VPD7 | The DirectX 12 probe loaded a native dxgi.dll, DXVK's: GameNative unpacks it from the container's DXVK archive (D15.40). So DXVK's DXGI has already run on the p |
| D14.26 | live | VMD1, VML2 | DXVK's limiter is dxvk.maxFrameRate or, for Direct3D 10 and 11, dxgi.maxFrameRate (for 12, O14.10); dxvk.maxFrameRate wins. n caps at n, -n only while the game  |
| D14.31 | live | VED13 | DXVK_LOG_LEVEL takes none, error, warn, info (the default) or debug. Under Wine DXVK writes to Wine's debug output (stderr only without it) and writes <exe>_d3d |
| D14.41 | live | VGD18, VKD3, VKL1 | DXVK 2.5 also rewrote memory: a new allocator and, in Direct3D 11, a staging throttle: 48 MiB of staging or discard memory since the last flush forces a submiss |
| D15.17 | live | BTD5 | Banners-Turnip's notes (5 Nov 2026), from an AYANEO Pocket FIT Elite: with 128-wide waves on, all 660 subgroup and reconvergence compute tests of a sample faili |
| O15.3 | live | ULD1 | The probe on the first VKD3D-Proton after 3.1 that GameNative offers (3.2, or a build with the flipped descriptor-heap default). |
| D16.33 | live | XFD6 | Patch 0002 declares libperfsdk.performance.samsung.so, not required; Samsung's SDK 1.0.0 (2020) is a .jar whose papers name no native library, and that name is  |
| D16.34 | live | QBD1 | Patch 0003 starts Upload FEX code data off; 0004 adds Show CD key to a Steam game's menu, asking Steam what steam-cdkey asked (Fail, D8.10). At 645da3f and at f |
| D16.38 | live | GRD1 | GameNative-F7-51f07a6 (run 47017894477, 3 Dec): all five patches on c1dc119, as app.gamenative.f7. It passed the install check, signed only with CI's debug key; |
| B16.3 | live | GRD1 | GameNative-F7-51f07a6: all five patches on c1dc119 (3 Dec), the APK of B8.1. |
| O16.1 | live | GRD1 | The F7 APK's first game start: does its 20261127 archive load, and do the power patches start? |
| D17.21 | live | WAD18 | FEXCore Preset: Stability, every TSO setting on and Multiblock off; Compatibility, the same with Multiblock on; Intermediate (the default), TSO and half-barrier |
| D18.2 | live | LAD1 | Maintainer: the founder, moceure, handed the project to a team led by Wick3dPhant0m on 30 Nov 2026. Its home is git.eden-emu.dev/Wick3dPhant0m/BananaNative; its |
| D18.12 | live | TYD1 | Recommended (a card on the game's page) sets for Ocarina the system driver only on Qualcomm's own driver (ID 8) from 0x80320000, the Performance preset and Full |
| D18.23 | live | TQD29 | Since v0.3.51 (22 Nov) the cap also sets the GPU's minimum clock and the power hint ('less heat'; report 13 credits PR #548); no floor-only heat or power figure |
| D18.32 | live | TKD3 | The warm-up is unfinished: on 2 Dec the prewarm thread took 45 % of the CPU time, with 200+ slow compiles, and its list never finished (D5.41); the cable, swapp |
| D18.37 | live | BBD7 | Licence: 'The Android app is GPL-3.0-or-later as a whole' (its README; NOTICE.md gives the parts). Its GPL parts: a mesh-lowering translator file, the frame gen |
| D18.44 | live | QAD11 | The prewarm is off by default only on Qualcomm's 512 drivers below 512.800, so here it runs, on 4 threads (log line 365). Its end line, when the last thread fin |
| O18.2 | live | TKD3 | A finished warm-up: the end line `prewarm: N of M pipeline keys in X s` (N can stay below M, D18.44) |
| O18.4 | live | TAD1, YFD10 | Why the app stopped after a session |
| D19.10 | live | QOD5 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| S19.1 | live | QND8 | Dolphin 2609b or newer (2603a is installed) |

## Chain lines the staged evidence touches most

A line named by several staged lines is where the chain most likely moves. Compare each before folding in; the newest evidence wins and the phone's own logs win over everything.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| C5.13 | live | CPC1, EL20, FKD5, GD26, GD27, GD40 … (40) | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| D5.8 | live | TBD1, TBD2, TBD4, TBD5, TBD6, TDD12 … (39) | The Fold 7 has no vapour chamber: Samsung replaced it with a graphene sheet. In ten published Wild Life stress runs of about 20 minutes on reviewers' phones (ev |
| D5.9 | live | ED1, ED48, GRD6, GRL2, GRO2, KZD30 … (39) | The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's 20-minute Solar Bay stress test held |
| S5.1 | live | GD83, GD85, GD88, GO13, HD10, HD11 … (35) | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec |
| C7.1 | live | GML3, JED2, JEL1, KDL1, KFD4, KGD9 … (32) | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (airflow or a cooler for 30 minutes outdoors) |
| C14.4 | live | JHL1, JMD1, JML1, JMO1, QED6, QEO2 … (32) | Keep DXVK 2.4.1-gplasync for GTA V's first runs; then test one version per session from cool starts: gplasync 2.7.1-1, then 3.1.1, then 3.2 only if 3.1.1 is at  |
| D5.31 | live | EL25, EL4, EO1, EO11, JAL4, KZD19 … (31) | The proof plan's runs, each changing one thing from a cool start: A, a cool start alone, with the 1 December settings; B, the GPU clock floor; C, the cool profi |
| D7.33 | live | BBD10, BBD2, BBD4, BBL1, BBO1, EL34 … (28) | Banana Native's frame step in the F7 builds, v0.3.54's own (no F7 patch touches it). The hold is 60 / cap vsyncs of 1/60 s, the menu's 45 and 40 counting as 30; |
| D13.18 | live | BFD7, BFD8, BFO4, UXD6, UXD8, UYL2 … (28) | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| D5.53 | live | KBD2, TBD13, TED1, TED10, TED3, TED5 … (27) | Pause USB PD charging when gaming (bypass charging; Gaming Hub › More › Game Booster) needs a PPS charger of 25 W or more, the battery at 20% or more, an app Sa |
| D13.23 | live | BFD6, BFL1, ED20, EL12, UYD2, VRD1 … (26) | The Snapdragon 8 Elite's (SM8750) CPU flags in hrw's `arm-socs-table`, built from submitted `/proc/cpuinfo`, include sha2, atomics, lrcpc, ilrcpc (LRCPC2), usca |
| D7.23 | live | KCD14, KCD18, NFD1, THO1, TKD7, TSD6 … (24) | The memory-map crash. Linux allows a process 65,530 memory maps by default, and Qualcomm's driver fills them with host blocks, about 2.6 per pipeline. Without B |
| O12.2 | live | EC1, EO2, JKD1, QDL2, QEL1, WML2 … (24) | The GTA V driver A/B once a version runs: A, V30 as GameNative sets it; B, a Banners-AIO of 24 Nov or later with TU_DEBUG=noconform,nolrz; B2, B with LRZ on; C, |
| D14.32 | live | JMD1, QDD3, UUL2, VBD2, VBD8, VBL1 … (24) | The log lines that answer this link, in today's code: 'Found config env:' and 'Effective configuration:' (what DXVK_CONFIG delivered); the device block ('Driver |
| D7.29 | live | NQD1, TQD2, TQD3, TQD5, TQL1, TRD24 … (23) | What an update to Android 17 would bring to a session, none of it before the update: a per-app memory limit (per process on One UI 9's base `CP2A.260605.016`, a |
| D6.16 | live | KPD12, KPD13, KPD14, KPL1, KQD1, KQD12 … (22) | Report 02 ranks twelve possible causes of a gold-looking flash by mechanism, since none is documented on Qualcomm's driver; "gold" is an inference in every case |
| D12.60 | live | BTD9, JMD2, LDD2, QDD15, QEL1, WID27 … (22) | V30 is mesa-tu8 gen8 (still d185f62a24 on 3 Dec) with text edits only: Mesa main of 25 Apr 2026 plus 15 fork commits, none on LRZ or binning. It has the flushal |
| D7.14 | live | EB2, ED64, ED66, EL26, EL28, EL33 … (21) | The kit's floor test today (`stats.floor_test()`, added 2 Dec 2026; read in the code 3 Dec). `f7 bench` and `f7 report` lead with it. A frame is late past one t |
| D8.16 | live | GRD11, QDD1, VUD11, VUD12, VUD6, VUD7 … (21) | Wine's `services.exe` starts a service with a fresh environment and keeps exactly three FEX variables, `FEX_APP_DATA_LOCATION`, `FEX_APP_CONFIG_LOCATION` and `F |
| D11.35 | live | GMD14, KCD12, QDD9, UED18, UED19, UED20 … (21) | Only newer silicon has these: the Adreno 840's 18 MiB of GMEM (830: 12), reg_size_vec4 128 (830: 96), the GMU clock-control flag in Qualcomm's KGSL list, UBWC 6 |
| L5.26 | live | BWD2, BWL2, BWO2, FKD10, FKD5, FKD8 … (20) | The CPU caps follow the temperature, with some load, not the status: they moved within status 4, and one headroom gave three pairs. Every pair is a row of Samsu |
| C7.3 | live | EL13, GML8, JED4, JEL1, JFD1, JFD4 … (20) | GTA V Legacy: cap 30 with GameNative's FPS limiter, the game's VSync off, Automatic FPS reduction off; ntsync, Multiblock and TSO on |
| O9.1 | live | CPC1, GD1, GD39, GD42, GD9, GO7 … (20) | The phone's own light, moderate and critical heat lines, at rest and right after a session. The doctor half is done: the skin's SEVERE line is 45.0 °C (D5.38) |
| D3.11 | live | KBD13, KBD14, KBD18, KBD9, KBL2, KCD14 … (19) | Memory: the game reserves a 9 GiB pool (6.20 GiB startup heap) and holds about 9–10 GB on a 12 GB phone. Android's low-memory killer closed Ocarina on a 12 GB G |
| D5.11 | live | EL6, EL9, HAD1, HAD2, HAD5, QBD6 … (19) | At 23:30 one compile thread, `vk-prewarm`, had used 51.98 of the app's 178.09 CPU-seconds (29%) by the first pause, about 85 s in, more than any game thread, an |
| D11.40 | live | TMD21, TPD16, TPL2, TPL3, TQD31, TSD33 … (19) | Notebookcheck's 12 GB Fold 7 kept 51.5 % (Wild Life) and 57.8 % (Steel Nomad Light) of its best loop, the lowest of the 'for Galaxy' phones in all ten GPU tests |
| C11.5 | live | FKD11, GD34, GO9, HD54, HD55, JCL1 … (19) | On this firmware the shell's gpuclk is refused, so for now the GPU clock comes only from apps' own logs; for a GameNative run the kit has none. A clock at its c |
| D14.21 | live | BXD12, BXD2, BXD7, UUD12, VFD10, VFD23 … (19) | Tags that changed what DXVK needs or does: 2.0, 10 Nov 2022 (Vulkan 1.3, pipeline libraries); 2.4.1, 26 Sep 2024 (GameNative's default); 2.5, 11 Nov 2024 (timel |
| D17.21 | live | BFD3, BFD4, ED19, TUD12, TUD13, TUL1 … (19) | FEXCore Preset: Stability, every TSO setting on and Multiblock off; Compatibility, the same with Multiblock on; Intermediate (the default), TSO and half-barrier |
| D10.32 | live | ED68, FKD18, JAD6, JAD7, JBD8, JBD9 … (18) | A 60-second Perfetto trace needs no root: GPU frequency, GPU work periods, GPU memory, thermal temperatures and cooling-device changes, plus SurfaceFlinger's fr |
| L12.4 | live | BTD1, BTD2, BTL1, BTL3, EC1, EL7 … (18) | V30 differs from current Mesa in three ways, none of them flushall: 128-wide waves, concurrent binning (even under nolrz, but with DXVK's and VKD3D-Proton's sys |
| D14.1 | live | BXD1, BXL2, QFD6, QFD8, QFL1, QKD1 … (18) | DXVK's gate is Vulkan 1.3, not 1.4 (DxvkVulkanApiVersion is VK_API_VERSION_1_3). A GPU is refused only if it reports less than 1.3, has no graphics queue, lacks |
| D14.6 | live | VFD13, VFD14, VFD20, VFD21, VFD24, VGD3 … (18) | In tiler mode DXVK records each render pass into a secondary command buffer, so a later clear, discard or resolve can still change its load and store operations |
| D14.19 | live | UUD11, VHD11, VHD12, VHD7, VHL1, VID3 … (18) | DXVK's state cache was removed in 2.7; GameNative's 2.4.1-gplasync keeps it with DXVK_GPLASYNCCACHE=1, and gplasync dropped that option in v2.7-1. DXVK 3.0 adde |
| D7.37 | live | BWD3, ED47, JCD15, KZD40, TBO3, TND18 … (17) | `thermal.power_watts()` takes `abs(current_now)` and guesses its unit by size (under 20,000 = mA), and `f7 bench` averages every sample into its watts, plugged  |
| D12.42 | live | QDD5, QDD7, QDL1, UND7, WOD15, WOL4 … (17) | Turnip has three run-time aids: TU_AUTOTUNE_ALGO (bias sysmem or GMEM), TU_DEBUG_FILE (some options re-read while running) and the Android property debug.mesa.t |
| O12.1 | live | BTO2, BWD1, EC1, TD1, WIL3, WJL3 … (17) | The DirectX 12 probe on each driver: V30 (noting Use Adrenotools Turnip), V30 with FD_DEV_FEATURES=supports_double_threadsize=0, System, V38, a Banners-AIO of 2 |
| D14.4 | live | BXD6, VBD7, VFD19, VHD9, VID12, VMD22 … (17) | DXVK tells Turnip (Vulkan driver ID 18) from Qualcomm's own driver (ID 8). Of the two, only Qualcomm's driver gets VK_EXT_multi_draw switched off ('broken on so |
| D14.22 | live | BXD12, VBD6, VCD12, VFD14, VFD23, VFL1 … (17) | GameNative's default, 2.4.1-gplasync, predates DXVK's timeline semaphores and all of its tiler work (2.6 on); it keeps the state cache and async compilation, an |
| S14.6 | live | JGD1, VFD6, VFL3, VHD18, VHD5, VID9 … (17) | One-subsystem switches: dxvk.enableGraphicsPipelineLibrary, enableDescriptorHeap/Buffer, d3d11.relaxedBarriers, reproducibleCommandStream, DXVK_SHADER_CACHE=0,  |

# The fold-in plan

Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).

**3,806 staged lines** wait, 0 of them failing the audit; 137 name no link. Not counted here: 37 that are a second staging of a fact (their Belongs to cell says "staged again as") and 123 claims the checkers rejected (X lines: kept so the same claim is not staged again, never folded in). 2 logic and conclusion lines that name no link are counted under the link most of the staged lines they follow from belong to, and 98 open items that name none under the link of the staged lines they name, or else of the slice they stand in. The phone's own runs (`2026-12-04-fold7-runs`, `2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.

## Room on each page

| Page | Bytes | Budget | Free | |
|---|---|---|---|---|
| `README.md` | 15,504 | 25,584 | 10,080 |  |
| `01-routes.md` | 54,375 | 57,344 | 2,969 |  |
| `01-routes.2.md` | 2,501 | 57,344 | 54,843 |  |
| `02-recompiled-ports.md` | 40,728 | 57,344 | 16,616 |  |
| `03-ocarina-runner.md` | 50,301 | 57,344 | 7,043 |  |
| `03-ocarina-runner.2.md` | 2,270 | 57,344 | 55,074 |  |
| `04-what-to-build.md` | 57,380 | 57,344 | -36 | **full** |
| `04-what-to-build.2.md` | 2,237 | 57,344 | 55,107 |  |
| `05-heat.md` | 57,916 | 57,344 | -572 | **full** |
| `05-heat.2.md` | 56,222 | 57,344 | 1,122 | **full** |
| `05-heat.3.md` | 53,516 | 57,344 | 3,828 |  |
| `06-ocarina-picture-and-build.md` | 53,229 | 57,344 | 4,115 |  |
| `07-thirty-fps-floor.md` | 58,356 | 57,344 | -1,012 | **full** |
| `07-thirty-fps-floor.2.md` | 17,418 | 57,344 | 39,926 |  |
| `08-gta-v-on-the-phone.md` | 57,725 | 57,344 | -381 | **full** |
| `08-gta-v-on-the-phone.2.md` | 8,781 | 57,344 | 48,563 |  |
| `09-next-data.md` | 36,075 | 57,344 | 21,269 |  |
| `10-phone-platform.md` | 58,195 | 57,344 | -851 | **full** |
| `10-phone-platform.2.md` | 56,550 | 57,344 | 794 | **full** |
| `10-phone-platform.3.md` | 9,485 | 57,344 | 47,859 |  |
| `11-gpu-and-qualcomm-driver.md` | 58,418 | 57,344 | -1,074 | **full** |
| `11-gpu-and-qualcomm-driver.2.md` | 44,548 | 57,344 | 12,796 |  |
| `12-turnip-and-driver-loading.md` | 57,985 | 57,344 | -641 | **full** |
| `12-turnip-and-driver-loading.2.md` | 56,664 | 57,344 | 680 | **full** |
| `12-turnip-and-driver-loading.3.md` | 55,882 | 57,344 | 1,462 | **full** |
| `12-turnip-and-driver-loading.4.md` | 34,312 | 57,344 | 23,032 |  |
| `13-wine-proton-fex.md` | 57,848 | 57,344 | -504 | **full** |
| `13-wine-proton-fex.2.md` | 55,917 | 57,344 | 1,427 | **full** |
| `13-wine-proton-fex.3.md` | 55,510 | 57,344 | 1,834 | **full** |
| `13-wine-proton-fex.4.md` | 9,302 | 57,344 | 48,042 |  |
| `14-dxvk.md` | 57,877 | 57,344 | -533 | **full** |
| `14-dxvk.2.md` | 14,507 | 57,344 | 42,837 |  |
| `15-vkd3d-proton.md` | 58,020 | 57,344 | -676 | **full** |
| `15-vkd3d-proton.2.md` | 12,864 | 57,344 | 44,480 |  |
| `16-gamenative-app.md` | 57,618 | 57,344 | -274 | **full** |
| `16-gamenative-app.2.md` | 6,406 | 57,344 | 50,938 |  |
| `17-gamenative-settings.md` | 57,492 | 57,344 | -148 | **full** |
| `17-gamenative-settings.2.md` | 4,926 | 57,344 | 52,418 |  |
| `18-banana-native.md` | 57,957 | 57,344 | -613 | **full** |
| `18-banana-native.2.md` | 36,079 | 57,344 | 21,265 |  |
| `19-dolphin-and-native-ports.md` | 57,441 | 57,344 | -97 | **full** |
| `19-dolphin-and-native-ports.2.md` | 13,929 | 57,344 | 43,415 |  |
| `20-measurement.md` | 55,993 | 57,344 | 1,351 | **full** |
| `20-measurement.2.md` | 46,730 | 57,344 | 10,614 |  |
| `21-merged-branches-4-dec.md` | 11,024 | 57,344 | 46,320 |  |
| `22-queue-findings-4-dec.md` | 47,793 | 57,344 | 9,551 |  |
| `23-q-routes.md` | 41,272 | 57,344 | 16,072 |  |
| `24-q-heat.md` | 41,920 | 57,344 | 15,424 |  |
| `25-q-phone.md` | 46,564 | 57,344 | 10,780 |  |
| `26-q-banana-a.md` | 34,871 | 57,344 | 22,473 |  |
| `27-q-banana-b.md` | 12,684 | 57,344 | 44,660 |  |
| `28-q-gpu-a.md` | 55,109 | 57,344 | 2,235 | **full** |
| `29-q-gpu-b.md` | 936 | 57,344 | 56,408 |  |
| `30-q-turnip-a.md` | 53,802 | 57,344 | 3,542 |  |
| `31-q-turnip-b.md` | 928 | 57,344 | 56,416 |  |
| `32-q-turnip-c.md` | 928 | 57,344 | 56,416 |  |
| `33-q-turnip-d.md` | 928 | 57,344 | 56,416 |  |
| `34-q-wine-a.md` | 54,944 | 57,344 | 2,400 | **full** |
| `35-q-wine-b.md` | 918 | 57,344 | 56,426 |  |
| `36-q-wine-c.md` | 918 | 57,344 | 56,426 |  |
| `37-q-wine-d.md` | 918 | 57,344 | 56,426 |  |
| `38-q-dxvk-a.md` | 54,592 | 57,344 | 2,752 | **full** |
| `39-q-dxvk-b.md` | 886 | 57,344 | 56,458 |  |
| `40-q-dxvk-c.md` | 886 | 57,344 | 56,458 |  |
| `41-q-dxvk-d.md` | 886 | 57,344 | 56,458 |  |
| `42-q-dolphin-a.md` | 49,516 | 57,344 | 7,828 |  |
| `43-q-dolphin-b.md` | 934 | 57,344 | 56,410 |  |
| `44-q-dolphin-c.md` | 934 | 57,344 | 56,410 |  |
| `45-phone-runs-and-reads.md` | 17,669 | 57,344 | 39,675 |  |
| `research/STATE.md` | 29,533 | 32,768 | 3,235 |  |
| `research/STATE.fixes.md` | 7,393 | 57,344 | 49,951 |  |
| `research/STATE.open-items.md` | 13,995 | 57,344 | 43,349 |  |

A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain page N --write` opens: see the spine's "Growing The Chain". A first page's `## Pages` table is not counted. The spine's budget grows with the links (6 KB plus 432 bytes a link; a row may take 640). `research/STATE.md` (loaded into every session, 32 KB) keeps a summary of each of its topic pages (`research/STATE.<topic>.md`, 56 KB each), where the detail goes; a full topic page splits into a new topic (`f7 chain check`).

## What waits for each link

| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |
|---|---|---|---|---|---|---|
| 1 | 69 | 57 · 10 · 2 | 2026-12-04-queue-labels (55), 2026-12-04-queue (14) | 57,812 B | - | D1.1, D1.2, D1.3, D1.4, D1.5, D1.6, D1.8, D1.9 … |
| 2 | 81 | 72 · 6 · 3 | 2026-12-04-queue-labels (60), 2026-12-04-queue (18), pool (3) | 16,616 B | 1 | D2.1, D2.2, D2.3, D2.4, D2.5, D2.8, D2.9, D2.11 … |
| 3 | 147 | 123 · 19 · 5 | 2026-12-04-queue-labels (127), 2026-12-04-queue (20) | 62,117 B | 1 | D3.1, D3.4, D3.5, D3.7, D3.8, D3.9, D3.10, D3.11 … |
| 4 | 70 | 60 · 9 · 1 | 2026-12-04-queue-labels (41), 2026-12-04-queue (29) | 55,071 B | - | D4.1, D4.2, D4.4, D4.5, D4.11, D4.13, D4.14, D4.23 … |
| 5 | 533 | 405 · 94 · 32 | 2026-12-04-queue-labels (366), 2026-12-04-queue (148), 2026-12-04-gemini-research (7) | 4,378 B | 5 | D5.1, D5.2, D5.3, D5.5, D5.6, D5.7, D5.8, D5.9 … |
| 6 | 119 | 94 · 18 · 7 | 2026-12-04-queue-labels (102), 2026-12-04-queue (17) | 4,115 B | 1 | D6.1, D6.2, D6.4, D6.5, D6.6, D6.8, D6.9, D6.10 … |
| 7 | 382 | 290 · 66 · 26 | 2026-12-04-queue-labels (254), 2026-12-04-queue (125), 2026-12-05-expert-measurement-gaps (2) | 38,914 B | 3 | D7.1, D7.2, D7.3, D7.4, D7.5, D7.7, D7.8, D7.9 … |
| 8 | 86 | 66 · 17 · 3 | 2026-12-04-queue (53), 2026-12-04-queue-labels (32), pool (1) | 48,182 B | - | D8.1, D8.2, D8.5, D8.9, D8.10, D8.12, D8.14, D8.15 … |
| 9 | 62 | 40 · 20 · 2 | 2026-12-04-queue-labels (32), 2026-12-04-queue (28), 2026-12-05-expert-measurement-gaps (1) | 21,269 B | 1 | O9.1, O9.2, O9.3, O9.4, O9.5, O9.6, O9.8, O9.10 … |
| 10 | 322 | 272 · 31 · 19 | 2026-12-04-queue-labels (225), 2026-12-04-queue (85), 2026-12-04-gemini-research (5) | 47,802 B | 2 | D10.1, D10.4, D10.6, D10.8, D10.9, D10.11, D10.12, D10.14 … |
| 11 | 381 | 302 · 59 · 20 | 2026-12-04-queue-labels (229), 2026-12-04-queue (144), 2026-12-05-fold7-reads (5) | 11,722 B | 3 | D11.1, D11.2, D11.3, D11.4, D11.5, D11.6, D11.7, D11.8 … |
| 12 | 428 | 386 · 34 · 8 | 2026-12-04-queue (241), 2026-12-04-queue-mesa-link12 (97), 2026-12-04-queue-labels (83) | 24,533 B | 3 | D12.2, D12.3, D12.7, D12.8, D12.9, D12.10, D12.11, D12.12 … |
| 13 | 295 | 250 · 33 · 12 | 2026-12-04-queue (239), 2026-12-04-queue-labels (50), pool (6) | 50,799 B | 2 | D13.1, D13.2, D13.5, D13.9, D13.10, D13.12, D13.14, D13.15 … |
| 14 | 619 | 516 · 73 · 30 | 2026-12-04-queue (594), 2026-12-04-queue-labels (24), 2026-12-05-gemini-b-c-checked (1) | 42,304 B | 5 | D14.1, D14.2, D14.3, D14.4, D14.5, D14.6, D14.7, D14.8 … |
| 15 | 78 | 60 · 15 · 3 | 2026-12-04-queue (50), 2026-12-04-queue-labels (28) | 43,804 B | - | D15.1, D15.2, D15.3, D15.5, D15.7, D15.8, D15.10, D15.13 … |
| 16 | 79 | 68 · 10 · 1 | 2026-12-04-queue (41), 2026-12-04-queue-labels (35), pool (3) | 50,664 B | - | D16.1, D16.2, D16.4, D16.5, D16.7, D16.8, D16.9, D16.10 … |
| 17 | 106 | 89 · 14 · 3 | 2026-12-04-queue (65), 2026-12-04-queue-labels (40), pool (1) | 52,270 B | - | D17.1, D17.2, D17.3, D17.5, D17.6, D17.8, D17.10, D17.13 … |
| 18 | 396 | 330 · 50 · 16 | 2026-12-04-queue-labels (282), 2026-12-04-queue (109), pool (5) | 20,652 B | 4 | D18.1, D18.2, D18.3, D18.4, D18.7, D18.10, D18.11, D18.12 … |
| 19 | 547 | 477 · 49 · 21 | 2026-12-04-queue (510), 2026-12-04-queue-labels (36), pool (1) | 43,318 B | 3 | D19.1, D19.2, D19.3, D19.4, D19.6, D19.7, D19.8, D19.9 … |
| 20 | 0 | 0 · 0 · 0 | - | 11,965 B | - | - |
| 21 | 0 | 0 · 0 · 0 | - | 46,320 B | - | - |
| 22 | 0 | 0 · 0 · 0 | - | 9,551 B | - | - |
| 23 | 0 | 0 · 0 · 0 | - | 16,072 B | - | - |
| 24 | 0 | 0 · 0 · 0 | - | 15,424 B | - | - |
| 25 | 0 | 0 · 0 · 0 | - | 10,780 B | - | - |
| 26 | 0 | 0 · 0 · 0 | - | 22,473 B | - | - |
| 27 | 0 | 0 · 0 · 0 | - | 44,660 B | - | - |
| 28 | 0 | 0 · 0 · 0 | - | 2,235 B (full) | - | - |
| 29 | 0 | 0 · 0 · 0 | - | 56,408 B | - | - |
| 30 | 0 | 0 · 0 · 0 | - | 3,542 B | - | - |
| 31 | 0 | 0 · 0 · 0 | - | 56,416 B | - | - |
| 32 | 0 | 0 · 0 · 0 | - | 56,416 B | - | - |
| 33 | 0 | 0 · 0 · 0 | - | 56,416 B | - | - |
| 34 | 0 | 0 · 0 · 0 | - | 2,400 B (full) | - | - |
| 35 | 0 | 0 · 0 · 0 | - | 56,426 B | - | - |
| 36 | 0 | 0 · 0 · 0 | - | 56,426 B | - | - |
| 37 | 0 | 0 · 0 · 0 | - | 56,426 B | - | - |
| 38 | 0 | 0 · 0 · 0 | - | 2,752 B (full) | - | - |
| 39 | 0 | 0 · 0 · 0 | - | 56,458 B | - | - |
| 40 | 0 | 0 · 0 · 0 | - | 56,458 B | - | - |
| 41 | 0 | 0 · 0 · 0 | - | 56,458 B | - | - |
| 42 | 0 | 0 · 0 · 0 | - | 7,828 B | - | - |
| 43 | 0 | 0 · 0 · 0 | - | 56,410 B | - | - |
| 44 | 0 | 0 · 0 · 0 | - | 56,410 B | - | - |
| 45 | 0 | 0 · 0 · 0 | - | 39,675 B | - | - |

*Waiting* counts a line once per link it names, so a line bound for two links counts twice. *Pages to add*: continuation pages the waiting lines would need at about 120 bytes a row beside the text.

## Chain lines a staged line says it contradicts, corrects, updates or answers

71 chain lines, in link order. These are where the chain moves or must be defended: compare each with the staged lines before folding in; the newest evidence wins and the phone's own logs win over everything (a staged line can be the older one, and says so). Read from the words of each staged line's Belongs to cell, so a contradiction worded another way is not here: [2026-12-04-queue/README.md](2026-12-04-queue/README.md), "What changes", lists those found by reading.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| D2.20 | partly replaced | TWD4 | **Partly replaced by D11.12, D11.89.** Was: "The readings a benchmark needs come without root: `dumpsys SurfaceFlinger`, `gfxinfo`, `thermalservice`, the CPU cl |
| D3.10 | live | TXD14 | Anka Native on Turnip: about 14 fps in Kokiri Forest (59.1 ms of GPU time; 20 fps is not reached), with about 10 of the phone's 10.9 GiB in use |
| D3.12 | partly replaced | KDD25 | **Partly replaced by D3.21, D3.26.** Its "a driver change resets that cache" holds only for a driver with no cache of its own yet, or a new build of one: Banana |
| D3.18 | live | THD8 | Neither runner has published a Fold 7 measurement: Banana's device pages list no Fold 7, and Anka's README says every number is from one POCO F8 Pro (read 3 Dec |
| D5.5 | live | JAD2, XGD1, XGD2 | At 23:30, on the five-second lines read at 160 MHz the GPU was busy 285–305 ms a frame and the game ran 3.0–3.5 fps; on those read at 222 MHz, 209–211 ms and 4. |
| D5.8 | live | TTD24, TTD25 | The Fold 7 has no vapour chamber: Samsung replaced it with a graphene sheet. In ten published Wild Life stress runs of about 20 minutes on reviewers' phones (ev |
| D5.9 | partly replaced | TMD19 | **Partly replaced by L5.36.** Was: "The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's  |
| D5.14 | partly replaced | XUD9 | **Partly replaced by D5.38, D5.56, D5.57.** Was: "Two third-party notes give a Galaxy S25 Ultra's skin thresholds as light 40, moderate 42, severe 45 and critic |
| D5.21 | live | JAD1 | GPU work a frame (busy time times clock): the throttled 3D scene at 23:30 about 46 million cycles (209 ms at 222 MHz); outside Kokiri Forest on a fan-cooled AYN |
| D5.24 | live | TCD7 | The overlay's dot is yellow from status 1, headroom 0.85 or a CPU cap below 85% of the top clock, and red from status 2, headroom 1.0 or a cap below 65%. Samsun |
| D5.30 | live | XXL2 | The pass test, on the runner's own log after a cool start: thermal 0 or 1 on every five-second line; headroom levelling off below about 0.90 (where status 2 beg |
| D5.37 | live | XFD5 | No setting lifts Samsung's limits without root: the "disable thermal throttling" switch was a leaked screenshot of an internal build; on One UI 8 (a Galaxy Tab  |
| D5.42 | partly replaced | TCD4 | **Partly replaced by D5.61, D5.105: the logs give caps up to the top pair, 3,532 / 4,473 MHz, at the title screen on 3 Dec and in run E; the manifest's records  |
| D5.51 | live | TMD10 | Cooler gains measured elsewhere, one run each, none on a foldable: a clip-on Peltier raised the lowest Wild Life Extreme loop ×1.43 on a Galaxy S24 FE (48.6 → 7 |
| D5.52 | partly replaced | XGD2 | **Partly replaced by L5.36.** Was: "Report 12's readings to replace its estimates: whole-phone watts from `f7 bench`, unplugged, once per scene, against 2.5 W o |
| L5.25 | partly replaced | XUL2 | **Partly replaced by L11.28.** Was: "At status 0 the app's CPU was held at Samsung's ceiling while the GPU cap stayed at 1,200 MHz until the phone heated, so on |
| L5.26 | live | QAL2 | The CPU caps follow the temperature, with some load, not the status: they moved within status 4, and one headroom gave three pairs. Every pair is a row of Samsu |
| C5.4 | partly replaced | XVL3, XWL1 | Ocarina targets, each for 30 minutes: 30 in light scenes (likely, unproven); 20 outdoors (borderline on the bare phone; needs moving air or a cooler, or less GP |
| C5.8 | live | QAD11, QAL7, TKD3 | Warm up once per install and after any driver change, with `DM_VK_PREWARM=0` until then, and cool again before a measured run |
| C5.12 | live | QAD7, XUL1 | **Status 0 is not a cool start.** Before run A, and after a new install or a driver change: restart the phone (the swap refills within minutes: D5.60), unplug i |
| C5.13 | replaced | QAD8, QAL2, TCL2, WYL2, XUD5, XUL2, XXL3 | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| S5.1 | live | QAD30, QAD38 | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec Refined by D5.141. |
| D7.15 | live | XYD5 | FPS 07's floor test, its own proposal on Google's method (no source sets the thresholds). Late: a frame over 37.5 ms at a 30 cap; minutes 2–30 judged. **Strict* |
| D7.21 | live | TSD42 | A capped load need not throttle: a reviewer's Fold 7 (12 GB) held Genshin Impact at its 60 fps limit, 59.9 fps on average, for 30 minutes from cold in a 29 °C r |
| D7.25 | live | TVD7 | Cold against sustained in GTA V. The one phone with both figures, the Xiaomi 17T Pro (cooling not stated), ran scripted city driving at about 0.7–0.8 of its ben |
| L7.19 | partly replaced | JAD22, JBD5 | **Partly replaced by D7.51.** Was: "One run proves nothing: identical runs on the Thor differed by up to 10%, and some fell into a slow mode. A floor needs two  |
| C7.1 | live | QAD22, QAL5 | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (airflow or a cooler for 30 minutes outdoors) Refined by C20.6. |
| C7.6 | partly replaced | XYD5 | **Report 13 adds an interval and a late-event count (D21.12).** The proof: `f7 bench` gives a late-frame verdict per minute (strict, practical, fail or void) |
| D8.10 | live | TUD23 | `steam-cdkey`, signed in to the owning account, got `Fail` from Steam for 271590 (Legacy) and 3240220 (Enhanced), twice on 1 Dec |
| D8.16 | live | WCD15 | Wine's `services.exe` starts a service with a fresh environment and keeps exactly three FEX variables, `FEX_APP_DATA_LOCATION`, `FEX_APP_CONFIG_LOCATION` and `F |
| L8.9 | live | WCD15 | The service did not run on FEX's defaults: Wine keeps the variables that point FEX at its files, and GameNative's file for the service holds Stability's values, |
| C8.5 | live | WCD15 | What the phone has shown for each F7 Wine patch. Seen doing what it was made for: 0001 (7001), 0003 (7001), 0005 (7006), 0009 (7013). Shown to be needed: only e |
| C8.6 | live | QBD3 | Valve's full Steam client, as GameNative ships it, cannot start GTA V Legacy on this phone, and waiting does not help. Next is route C (replace `steam.cfg` so t |
| B8.2 | live | QBD1 | GameNative F7 patch 0004, Show CD key: a Steam game's menu › Show CD key asks Steam for the key it holds and shows it with Copy |
| O9.1 | answered | QAD1, XUD9 | **Answered by D5.56, D5.57.** Was: "The phone's own light, moderate and critical heat lines, at rest and right after a session. The doctor half is done: the ski |
| O9.2 | answered | QAD8, XXD6, XXL5 | **Answered by D5.74.** Was: "One logged Ocarina session from a cool start (run A), on build 4 with Automatic settings off" |
| O9.5 | live | QAD23 | What the GPU clock floor costs on a cool phone. Answered in part: Samsung holds the app's CPU at 1,996 / 1,958 MHz at thermal status 0 (C5.13, a warm phone on 2 |
| O9.8 | live | QAD26, QAD30 | Cool-down time, folded against open, a fan or the Black Shark cooler, whether classing Banana Native as a game lifts Samsung's CPU ceiling, and the GPU work per |
| O9.11 | live | QAD4 | The phone-only platform values, read in one sitting with every game closed: firmware and kernel lines, RAM Plus, the driver's Vulkan profile, what the shell can |
| D10.20 | live | UYD2 | LLVM's `oryon-1` CPU model is Armv8.6-A plus NEON, crypto (AES, SHA2, SHA3, SM4), CRC, LSE atomics, RCPC, RDM, DotProd, I8MM, BF16, JS conversion, pointer authe |
| D10.33 | live | JCD20 | What such a trace cannot show: AOSP lets Perfetto record vendor events such as Qualcomm's kgsl/* only on userdebug or eng builds, so on a retail phone they are  |
| D10.38 | live | KBD23 | 16 KB pages: Google Play requires 16 KB support from apps that target API 35 or newer and from 1 Feb 2027 will not accept updates without it. NDK r28+ aligns fo |
| D10.43 | live | TJD7 | Fold 7 updates install in the background into the other A/B slot, and a restart switches to it (Sammy Fans, Aug 2025; report 13) |
| C10.1 | live | TDD17, TJD14, UED23, URD1 | **Do not update the firmware yet.** It is one-way (binary 5 to 14 for good), gives the GPU almost nothing (no new clock control), likely keeps Samsung's CPU lim |
| C10.9 | live | ULD13 | adb can change little: Game Mode votes for game-category apps, the phantom-process limit and fold-state tests. Leave Developer options › Experimental: Enable AN |
| D11.20 | live | ZJD6 | Twelve VK_QCOM extensions on .39 (line 142): render-pass store ops, shader resolve and transform, rotated copies, tile properties, cubic filter weights, YCbCr d |
| D11.21 | live | WID15 | Memory and limits on .39: an image heap of 15,103 MiB, equal to MemTotal (line 368); guest memory type 6 (0xf: device local, host visible, coherent and cached)  |
| D11.26 | live | UED39 | 1.3.284 names the header revision: a Vulkan 1.3 driver on May 2024 headers. Every stock 830 driver reports 1.3.284, 840 drivers 1.4; the newest specification is |
| D11.47 | live | WIL4, WZL1 | The DirectX 12 probe on this phone (Turnip, D8.27) printed 'Adreno (TM) 830 (), vendor 0x5143, device 0x0001', unexplained in the Adreno report (that 0x44050001 |
| C11.5 | partly replaced | QAD4 | On this firmware the shell's gpuclk is refused, so for now the GPU clock comes only from apps' own logs; for a GameNative run the kit has none. A clock at its c |
| C12.2 | live | YWD1 | Driver per app. GameNative: Wrapper with Turnip Gen8 V30, the baseline the probe passed on. Banana Native: System. Dolphin: System, where it applies its Qualcom |
| D13.18 | live | VUD16, WED2 | FEX-2612 was not out on 2 Dec 2026 (tagged 4 Dec): tags stopped at `FEX-2611.1` (11 Nov), and main had 149 commits since, among them "WOW64: Enable AVX support" |
| L13.17 | replaced | VVD12, VVL1 | **Replaced by L13.41.** Was: "Android kernels do not fill `TPIDRRO_EL0` [inferred], so on this phone RDTSCP and RDPID keep FEX's slow path." |
| D14.1 | live | ZFD11 | DXVK's gate is Vulkan 1.3, not 1.4 (DxvkVulkanApiVersion is VK_API_VERSION_1_3). A GPU is refused only if it reports less than 1.3, has no graphics queue, lacks |
| D14.3 | live | JHD3 | Qualcomm's side of the gate, from other phones: Vulkan 1.3.284 passes, every required extension is listed (maintenance5 and 6, load/store-op-none, robustness2,  |
| D14.15 | live | VPD7 | The DirectX 12 probe loaded a native dxgi.dll, DXVK's: GameNative unpacks it from the container's DXVK archive (D15.40). So DXVK's DXGI has already run on the p |
| D14.26 | live | VMD1, VML2 | **From 3.2 the sign is ignored (D22.16).** DXVK's limiter is dxvk.maxFrameRate or, for Direct3D 10 and 11, dxgi.maxFrameRate (for 12, O14.10); dxvk.maxFrameRate |
| D14.31 | live | VED13 | **Also `trace` (D22.17).** DXVK_LOG_LEVEL takes none, error, warn, info (the default) or debug. Under Wine DXVK writes to Wine's debug output (stderr only witho |
| D14.41 | live | VGD18, VKD3, VKL1 | DXVK 2.5 also rewrote memory: a new allocator and, in Direct3D 11, a staging throttle: 48 MiB of staging or discard memory since the last flush forces a submiss |
| O15.3 | live | ULD1 | The probe on the first VKD3D-Proton after 3.1 that GameNative offers (3.2, or a build with the flipped descriptor-heap default). |
| D16.33 | live | XFD6 | **The phone has the library, and report 13 names it (D22.22).** Patch 0002 declares libperfsdk.performance.samsung.so, not required; Samsung's SDK 1.0.0 (2020)  |
| D16.34 | live | QBD1 | **0004 ran on 3 Dec and timed out (D21.1).** Patch 0003 starts Upload FEX code data off; 0004 adds Show CD key to a Steam game's menu, asking Steam what steam-c |
| D18.2 | live | LAD1 | Maintainer: the founder, moceure, handed the project to a team led by Wick3dPhant0m on 30 Nov 2026. Its home is git.eden-emu.dev/Wick3dPhant0m/BananaNative; its |
| D18.12 | live | TYD1 | Recommended (a card on the game's page) sets for Ocarina the system driver only on Qualcomm's own driver (ID 8) from 0x80320000, the Performance preset and Full |
| D18.23 | live | TQD29 | Since v0.3.51 (22 Nov) the cap also sets the GPU's minimum clock and the power hint ('less heat'; report 13 credits PR #548); no floor-only heat or power figure |
| D18.32 | partly replaced | TKD3 | **Partly replaced by D18.52, D18.53.** Was: "The warm-up is unfinished: on 2 Dec the prewarm thread took 45 % of the CPU time, with 200+ slow compiles, and its  |
| D18.44 | live | QAD11 | The prewarm is off by default only on Qualcomm's 512 drivers below 512.800, so here it runs, on 4 threads (log line 365). Its end line, when the last thread fin |
| O18.2 | live | TKD3 | A finished warm-up: the end line `prewarm: N of M pipeline keys in X s` (N can stay below M, D18.44) |
| O18.4 | live | TAD1, YFD10 | Why the app stopped after a session |
| D19.10 | live | QOD5 | The GPU Driver item (Settings › Graphics Settings › GPU Driver, the last item) is global and shown only while no game runs; in 2609b it also needs Android 9 or  |
| S19.1 | live | QND8 | Dolphin 2609b or newer (2603a is installed) |

## Chain lines the staged evidence touches most

A line named by several staged lines is where the chain most likely moves. Compare each before folding in; the newest evidence wins and the phone's own logs win over everything.

| Chain line | State | Staged lines | Says |
|---|---|---|---|
| D5.8 | live | TBD1, TBD2, TBD4, TBD5, TBD6, TDD12 … (36) | The Fold 7 has no vapour chamber: Samsung replaced it with a graphene sheet. In ten published Wild Life stress runs of about 20 minutes on reviewers' phones (ev |
| D5.9 | partly replaced | KZD30, TBD10, TBD9, TBL1, TBO3, TGL1 … (34) | **Partly replaced by L5.36.** Was: "The body sheds an estimated 3–4 W (best estimate 3.5 W) in a 22 °C room, inferred from one battery-drain test (a reviewer's  |
| C14.4 | live | JHL1, JMD1, JML1, JMO1, QED6, QEO2 … (31) | Keep DXVK 2.4.1-gplasync for GTA V's first runs; then test one version per session from cool starts: gplasync 2.7.1-1, then 3.1.1, then 3.2 only if 3.1.1 is at  |
| C7.1 | live | JED2, JEL1, KDL1, KFD4, KGD9, KJD4 … (30) | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (airflow or a cooler for 30 minutes outdoors) Refined by C20.6. |
| D5.31 | live | JAL4, KZD19, TBD13, TBD14, TBD31, TBL4 … (27) | The proof plan's runs, each changing one thing from a cool start: A, a cool start alone, with the 1 December settings; B, the GPU clock floor; C, the cool profi |
| D5.53 | live | KBD2, TBD13, TED1, TED10, TED3, TED5 … (27) | Pause USB PD charging when gaming (bypass charging; Gaming Hub › More › Game Booster) needs a PPS charger of 25 W or more, the battery at 20% or more, an app Sa |
| C5.13 | replaced | JAO7, KWD2, KWL1, QAD8, QAL2, TAD27 … (26) | Samsung holds Banana Native's CPU at about 2.0 GHz (1,996 / 1,958 MHz) even at thermal status 0 on this phone: policy, not heat. The start check's CPU rule stan |
| S5.1 | live | QAD27, QAD30, QAD32, QAD38, QAO1, TBD2 … (25) | The clip-on cooler: a Black Shark Magnetic Cooler 6 Pro, on hand since 2 Dec Refined by D5.141. |
| D7.23 | live | KCD14, KCD18, NFD1, THO1, TKD7, TSD6 … (24) | The memory-map crash. Linux allows a process 65,530 memory maps by default, and Qualcomm's driver fills them with host blocks, about 2.6 per pipeline. Without B |
| D7.29 | live | NQD1, TQD2, TQD3, TQD5, TQL1, TRD24 … (23) | What an update to Android 17 would bring to a session, none of it before the update: a per-app memory limit (per process on One UI 9's base `CP2A.260605.016`, a |
| D14.32 | live | JMD1, UUL2, VBD2, VBD8, VBL1, VED6 … (22) | The log lines that answer this link, in today's code: 'Found config env:' and 'Effective configuration:' (what DXVK_CONFIG delivered); the device block ('Driver |
| D6.16 | live | KPD12, KPD13, KPD14, KPL1, KQD1, KQD12 … (21) | Report 02 ranks twelve possible causes of a gold-looking flash by mechanism, since none is documented on Qualcomm's driver; "gold" is an inference in every case |
| D3.11 | live | KBD13, KBD14, KBD18, KBD9, KBL2, KCD14 … (19) | Memory: the game reserves a 9 GiB pool (6.20 GiB startup heap) and holds about 9–10 GB on a 12 GB phone. Android's low-memory killer closed Ocarina on a 12 GB G |
| D11.35 | live | KCD12, UED18, UED19, UED20, UEL2, UHD11 … (19) | Only newer silicon has these: the Adreno 840's 18 MiB of GMEM (830: 12), reg_size_vec4 128 (830: 96), the GMU clock-control flag in Qualcomm's KGSL list, UBWC 6 |
| D11.40 | live | TMD21, TPD16, TPL2, TPL3, TQD31, TSD33 … (19) | Notebookcheck's 12 GB Fold 7 kept 51.5 % (Wild Life) and 57.8 % (Steel Nomad Light) of its best loop, the lowest of the 'for Galaxy' phones in all ten GPU tests |
| D7.33 | live | KDD26, TCD10, TCD12, TCL6, TDD1, TDD5 … (18) | Banana Native's frame step in the F7 builds, v0.3.54's own (no F7 patch touches it). The hold is 60 / cap vsyncs of 1/60 s, the menu's 45 and 40 counting as 30; |
| D14.6 | live | VFD13, VFD14, VFD20, VFD21, VFD24, VGD3 … (18) | In tiler mode DXVK records each render pass into a secondary command buffer, so a later clear, discard or resolve can still change its load and store operations |
| D14.19 | live | UUD11, VHD11, VHD12, VHD7, VHL1, VID3 … (17) | DXVK's state cache was removed in 2.7; GameNative's 2.4.1-gplasync keeps it with DXVK_GPLASYNCCACHE=1, and gplasync dropped that option in v2.7-1. DXVK 3.0 adde |
| S14.6 | live | JGD1, VFD6, VFL3, VHD18, VHD5, VID9 … (17) | One-subsystem switches: dxvk.enableGraphicsPipelineLibrary, enableDescriptorHeap/Buffer, d3d11.relaxedBarriers, reproducibleCommandStream, DXVK_SHADER_CACHE=0,  |
| S5.2 | live | TBD10, TBD2, TBD20, TBD3, TBD9, TBL3 … (16) | Play and rest with the phone open |
| D7.11 | live | KBD18, KRD17, KSD4, TPD5, TRD23, TSD4 … (16) | On a 12 GB AYN Odin 2 (Adreno 740, Android 13, Turnip; Banana Native test builds, 27 Nov 2026) Ocarina was killed by Android's low-memory killer 15.5–20.5 minut |
| D10.32 | live | JAD6, JAD7, JBD8, JBD9, JBL2, JCD11 … (16) | A 60-second Perfetto trace needs no root: GPU frequency, GPU work periods, GPU memory, thermal temperatures and cooling-device changes, plus SurfaceFlinger's fr |
| D14.4 | live | VBD7, VFD19, VHD9, VID12, VMD22, VMD27 … (16) | DXVK tells Turnip (Vulkan driver ID 18) from Qualcomm's own driver (ID 8). Of the two, only Qualcomm's driver gets VK_EXT_multi_draw switched off ('broken on so |
| D14.22 | live | VBD6, VCD12, VFD14, VFD23, VFL1, VGL4 … (16) | GameNative's default, 2.4.1-gplasync, predates DXVK's timeline semaphores and all of its tiler work (2.6 on); it keeps the state cache and async compilation, an |
| D18.27 | live | KBD20, KDD12, TAD25, TDD10, TDD15, TDD22 … (16) | The panel's refresh rate on 1 Dec (the 23:30 session, thermal status 4) moved between about 30 and 120 Hz: the cover panel fell to about 30 Hz after each 30 fps |
| O9.8 | live | KZD3, KZD59, QAD26, QAD30, TBD23, TBD3 … (15) | Cool-down time, folded against open, a fan or the Black Shark cooler, whether classing Banana Native as a game lifts Samsung's CPU ceiling, and the GPU work per |
| C10.1 | live | KCD15, NSD1, QBD10, TDD17, TJD14, TJL3 … (15) | **Do not update the firmware yet.** It is one-way (binary 5 to 14 for good), gives the GPU almost nothing (no new clock control), likely keeps Samsung's CPU lim |
| D14.1 | live | QFD6, QFD8, QFL1, QKD1, VBD1, VBD2 … (15) | DXVK's gate is Vulkan 1.3, not 1.4 (DxvkVulkanApiVersion is VK_API_VERSION_1_3). A GPU is refused only if it reports less than 1.3, has no graphics queue, lacks |
| D14.21 | live | UUD12, VFD10, VFD23, VFL1, VGD1, VJD12 … (15) | Tags that changed what DXVK needs or does: 2.0, 10 Nov 2022 (Vulkan 1.3, pipeline libraries); 2.4.1, 26 Sep 2024 (GameNative's default); 2.5, 11 Nov 2024 (timel |
| D4.23 | live | JND1, KKD1, KKD2, KKL1, NXD3, QID1 … (14) | Licences and keys, as corrected on 2 Dec 2026: GameNative GPL-3.0, Dolphin GPL-2.0-or-later, Wine LGPL-2.1+, FEX MIT. Banana Native's Android app is GPL-3.0-or- |
| D5.11 | live | QBD6, QBO3, TAD3, TAD4, TAD5, TAL3 … (14) | At 23:30 one compile thread, `vk-prewarm`, had used 51.98 of the app's 178.09 CPU-seconds (29%) by the first pause, about 85 s in, more than any game thread, an |
| C7.3 | live | JED4, JEL1, JFD1, JFD4, JFL1, KGD9 … (14) | GTA V Legacy: cap 30 with GameNative's FPS limiter, the game's VSync off, Automatic FPS reduction off; ntsync, Multiblock and TSO on |
| O9.2 | answered | QAD18, QAD19, QAD8, QAL3, TBD25, TDL1 … (14) | **Answered by D5.74.** Was: "One logged Ocarina session from a cool start (run A), on build 4 with Automatic settings off" |
| D11.6 | live | UFD5, UFD6, UFL1, UGD13, UGD7, UGD8 … (14) | Memory (DDR) request per step, same files (D11.46), default (range) in MHz: 1,050–1,200 MHz 4,761 (fixed); 967 4,224 (to 4,761); 832–900 4,224 (from 2,736); 734 |
| D14.7 | live | JGD2, VFD32, VGD21, VHD2, VHD4, VMD30 … (14) | On both Adreno drivers DXVK binds resources with legacy descriptor sets ('Binding model: Legacy'). Descriptor heaps are kept only on RADV, NVK, llvmpipe, ANV an |
| D18.23 | live | TAD16, TAO1, TDD19, TGD11, TGD2, THD10 … (14) | Since v0.3.51 (22 Nov) the cap also sets the GPU's minimum clock and the power hint ('less heat'; report 13 credits PR #548); no floor-only heat or power figure |
| O19.2 | live | QHL1, QKL1, QNL3, QOL1, QRL2, QTL1 … (14) | NFL Street's three A/Bs, one change per cool session: 2x against 3x, Vulkan against OpenGL, then GPU Driver Default against a current Turnip (S19.3). |
| D1.9 | partly replaced | JFD4, JFL1, KMD5, KZD26, TPD9, TRD13 … (13) | **Partly replaced by D1.29.** Was: "The one controlled test (tarikbc/gtav-android: AYN Thor, 8 Gen 2, 16 GB, fan-cooled at 86–88 °C, GameNative 1.3.0, Legacy 1. |
| D5.35 | live | QAD12, TBD14, TBD15, TBD31, TBL4, TBL6 … (13) | The chip's half of the phone also holds a battery cell, the USB-C port and the wireless-charging coil, and charging of either kind adds heat there. A Galaxy S25 |
| D7.10 | live | TQD1, TQD16, TUD10, TUD9, TXD18, XYD8 … (13) | Frame generation (Lossless Scaling's LSFG, in both apps) adds displayed frames, never rendered ones. SurfaceFlinger, the kit's bench and GameNative's counter un |

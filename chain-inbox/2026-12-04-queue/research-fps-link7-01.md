# research/fps, link 7: what to expect, the experiments, and the adaptive caps

> **Slice:** `research-fps-link7-01` · **Prefix:** `XW` · **Sections:** 14 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 2 of 6)

> **Folded into the chain on 6 Dec 2026:** XWD1 is chain D7.57, XWD2 is D6.41, XWD3 is D7.58, XWD4 is D7.59, XWD5 is D7.60, XWD6 is D7.61; XWL3 is L7.37, XWL4 is L5.69, XWL6 is L5.70; XWO1 is O9.34. XWL1 and XWL2 are held by C5.4, C7.1, L11.43 and C5.30, and XWL5 by D6.40 and L6.14 (M23.5). Sections with nothing new are cited from M23.1, M23.3 and M23.4. The staged corrections stand: the Settings › Display path is already D6.23's.

Most of these sections are already in link 7 (the frame step, the late-frame test, the cap advice, frame generation); what is new is how the phone's runs of 3–4 December (staged in `chain-inbox/2026-12-04-fold7-runs`) land on their "what to expect" tables. The most important finding: F7 build 4's **Automatic settings** counts a GPU cap under 85 % of the highest seen as a warm phone, and on this phone Samsung cut the GPU to 832–967 MHz already at thermal status 0 (headroom 0.76–0.80), where Link's house still held 29–30 fps with the cooler; switched on, it would have held that room at 20. The tables' cool-start cells (interiors 30, the village 20 even with a cooler) do not hold at Draw distance Auto with Keep cave walls on.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Bottom line | [fps/01-action-plan](../../research/fps/01-action-plan.md), "Bottom line" | XWL1 | C7.2, C7.1, C7.3, C7.5, D5.2, D5.3, D5.4, D5.8, L7.2, D7.13, C5.4 |
| 2.3 What to expect | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 2.3 | XWL1, XWL2 | D7.33, D7.34, D7.2, D7.4, D6.8, L7.16, D5.6 |
| 2.5 Session survival | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 2.5 | nothing new: the 12 GB kills, the map limit, exit-info and the package are held; "8 GB available after a restart" is older than the staged RD5, RD7 and RD24 (and XUL1 in this queue) | D7.11, D7.23, D5.12, D5.55, L7.8, D18.5, O18.4 |
| 3.4 What to expect | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 3.4 | nothing new: the Lenovo Y700 Gen 4 and the Xiaomi's 0.7–0.8 are held | D7.25, L7.15 |
| 3.5 Experiments, in order | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 3.5 | XWD1, XWL3 | D7.14, D7.36, D7.7, C7.7, C7.8, L7.28, D16.32 (and XVD13 in this queue) |
| 4. When the floor breaks | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 4 | XWL4 | D18.23, L7.22, C5.13, D5.54, D7.12, L11.2 |
| Bottom line | [fps/03-ocarina-of-time-in-banana-native](../../research/fps/03-ocarina-of-time-in-banana-native.md), "Bottom line" | XWL1 | D7.2, D6.8, D5.2, D5.3, D5.5, D5.6, D5.12, D3.22, C3.1, L7.16 |
| 2. How the frame rate works in this game | [fps/03-ocarina-of-time-in-banana-native](../../research/fps/03-ocarina-of-time-in-banana-native.md), section 2 | XWD3 | D7.33, D7.34, D3.14, D3.23, D7.20, L3.26 |
| 8. Session survival in brief | [fps/03-ocarina-of-time-in-banana-native](../../research/fps/03-ocarina-of-time-in-banana-native.md), section 8 | XWD4 | D7.11, D5.12, D7.23, L7.8 |
| 10. What to expect on a Fold 7, scene by scene | [fps/03-ocarina-of-time-in-banana-native](../../research/fps/03-ocarina-of-time-in-banana-native.md), section 10 | XWD5, XWL2 | D6.8, D7.2, D7.20, L7.16, L5.2, C5.4, C7.1 |
| Bottom line | [fps/05-frame-pacing-frame-generation-upscaling](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), "Bottom line" | nothing new: the refresh votes, the caps, frame generation's cost, the presets and the counters are held | D7.33, D7.27, D7.28, D7.10, D3.8, C7.3, D6.23 |
| 1. What a capped 30 looks like on this phone | [fps/05-frame-pacing-frame-generation-upscaling](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 1 | nothing new: the grid, the hold and the averages table are held | D7.33, D7.16, D7.17, D7.1 |
| 4. Adaptive caps | [fps/05-frame-pacing-frame-generation-upscaling](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 4 | XWD2, XWL5, XWL6 | D16.32, D6.23, C6.4, C5.3, L5.6, D7.19, D17.27, D18.23 |
| 5. Frame generation | [fps/05-frame-pacing-frame-generation-upscaling](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 5 | XWD6 | D7.10, L7.7, C7.5, D18.25 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XWL1 | "Start cool" makes a run valid but does not keep the bare phone cool: from headroom 0.70 the game reached status 2 in 35 s and status 3 in under 3 minutes, and held it for the rest of a roughly 30-minute run (RD18–RD20, staged). So the reports' "30 in interiors and light scenes is likely from a cool start" (FPS 01 and 03, bottom lines) no longer holds on the bare phone (Link's house 21.9 fps, RD21); moving air or a cooler is what held 30 there (RD31). Same finding as XVL3 in this queue. | XWD5, D5.6, C5.4, C7.1 | link 5: contradicts C5.4's "30 in light scenes (likely)" (the chain line is older); link 7: C7.1 |
| XWL2 | FPS 03's table, cool-start columns, against the 3–4 Dec runs at Draw distance Auto with Keep cave walls on: "Interiors, bare, cool start: 30" fails (21.9 fps at status 3); "If a cooler holds the clock: 30" holds for Link's house (29–30); "Kokiri village, if a cooler holds the clock: 20" fails at these settings (the porch facing the village ran 11.8–12.3 fps with every cap at its top, RD32), and "how soon a cool phone reaches status 2 or 3 is not measured" is answered (RD19). Not like for like with the AYN Odin 3's village 20.0, which had Keep cave walls off and its own view. | XWD5, D6.8, D7.2, L5.2, L7.16 | link 7: refines C7.1 (20 before open areas needs less work a frame, not only cooling); link 5: C5.4 |
| XWL5 | Build 4's Automatic settings would hold 20 fps on this phone at thermal status 0: its warm rule fires on a GPU cap under 85 % of the highest seen (XWD2), and Samsung's cap sits at 900–967 MHz (75–81 %) from headroom about 0.76 (RD9). In run E that was Link's house at 29–30 fps (RD31). Its headroom line, 0.85, falls between this phone's light (0.83) and moderate (0.90) lines (RD1) and is not the problem; the cap-share rule is. Keep it off (C6.4) until that rule is changed or tested on this phone. | XWD2, D6.23, C6.4 | link 6: C6.4 (a reason beyond run A for keeping it off) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- FPS 03, section 10, and FPS 01, section 2.3: the cool-start and cooler cells for interiors and the village (30 and 20) do not hold at the settings the owner runs (Draw distance Auto, Keep cave walls on): 21.9 fps in Link's house on the bare phone, 11.8–12.3 fps facing the village with every cap at its top (staged RD21, RD32). Staged as XWL1 and XWL2.
- `research/STATE.md`, "Banana Native F7 build 4", names the switch **Settings › Automatic settings**; the patch and chain D6.23 and D18.21 put it under **Settings › Display › Automatic settings**. Patch 0015's variable table (`DM_VK_ADAPT` row, "the launcher's Settings › Automatic settings") has the same old path. Not staged as a line; for the session that updates STATE.md.
- Build 4's Automatic settings, warm rule: on this phone a GPU cap under 85 % arrives at thermal status 0, so the rule would hold rooms at 20 that held 30 (XWL5). A contradiction with the patch's design note, which reads a cut cap as a warm phone.

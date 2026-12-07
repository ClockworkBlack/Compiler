# Link 5, page 7: the phone's own logs: heat is the limit, continued

Page 7 of [link 5](05-heat.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 5's numbering (`python3 kit/f7.py chain next 5` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D5.453 | Tablet-size back-clip coolers are sold (store listings, not opened: a MEMO CX05 tablet back-clip radiator and a 27 W back-clip stand for iPads); their clip ranges are unknown, so whether one spans the open Galaxy Z Fold 7 (158.4 × 143.2 mm) is unchecked. Refines D5.424: tablet-size back-clip coolers exist, their clip range unknown. | [lead] | [fps/notes/verification/device-cooling-charging.verify](../research/fps/notes/verification/device-cooling-charging.verify.md), "Verdicts" and "New findings", item 10 |
| D5.454 | A cooler maker's blog (KryoZon, 11 May 2026) relays a user report that bypass charging 'drops the battery temp by 8 - 10 degrees from 45° to 36° sustained' (device unknown; the Reddit original not opened), against about 1 °C in the one readable bypass test, on a OnePlus 13 | [lead] | [fps/notes/verification/device-cooling-charging.verify](../research/fps/notes/verification/device-cooling-charging.verify.md), "New findings" |
| D5.455 | KryoZon, a cooler maker, says no verified temperature or frame-rate result exists for Samsung's Pause USB PD charging combined with a cooler (its Hebrew page, October 2026) | [vendor] (KryoZon) | [fps/notes/verification/device-cooling-charging.verify](../research/fps/notes/verification/device-cooling-charging.verify.md), "New findings" |
| D5.456 | Notebookcheck's Galaxy Z Fold 8 review (Snapdragon 8 Elite Gen 5 for Galaxy, Adreno 840; 9 Sep 2026, 22 °C room): 60.2 % stability in Wild Life (mean 100.6, 91.1–151.4 fps) and 60.8 % in Wild Life Extreme, hottest surface 51.1 °C, against 42.5 °C for its Fold 7 at the same room temperature: about 9 °C more allowed | [other] (Galaxy Z Fold 8); [F7-other] (Notebookcheck's Fold 7); [inferred] (the 9 °C) | [fps/notes/verification/device-fold7-thermal-envelope.verify](../research/fps/notes/verification/device-fold7-thermal-envelope.verify.md), "Claims"; the figures: "New findings the researcher missed", item 8 |
| D5.457 | Android's `PowerManager.getThermalHeadroom()` takes a forecast of 0 to 60 s and reads 1.0 at `THERMAL_STATUS_SEVERE`; called far more often than about once a second it returns NaN (developer.android.com, read 2 Dec 2026). Refines D5.422: the forecast's 0 to 60 s range and the NaN answer to calls far more often. | [doc] | [fps/notes/cross-pacing-measurement](../research/fps/notes/cross-pacing-measurement.md), "Claims" |
| D5.458 | With Samsung's charging bypass on, a Galaxy S23 series phone's wall draw for the same game fell from 17 W to 6 W (PCMag, 8 Feb 2023, relaying a video measurement by NL Tech); a 2023 guide reads the 6 W as a trickle charge | [report] (Galaxy S23 series) | [fps/notes/device-cooling-charging](../research/fps/notes/device-cooling-charging.md), "Charging against not charging" |
| D5.459 | In Notebookcheck's 20-loop Wild Life stress test the mean loop was 74.0 % of the best on an Honor Magic7 Pro, 67.1 % on an Oppo Find N5 and 65.8 % on a Galaxy S25 Ultra, against 59.7 % (77.4 of 129.7 fps) on a reviewer's Galaxy Z Fold 7. Refines D5.391: the mean as a share of the best loop. | [8E] (Honor Magic7 Pro, Oppo Find N5, Galaxy S25 Ultra); [F7-other] (a reviewer's Fold 7); [inferred] (the shares) | [fps/notes/device-fold7-thermal-envelope](../research/fps/notes/device-fold7-thermal-envelope.md), "Same test, same lab, other Snapdragon 8 Elite phones (Notebookcheck)"; [its verification](../research/fps/notes/verification/device-fold7-thermal-envelope.verify.md), row 23 |
| D5.460 | Notebookcheck's best Wild Life loop is 129.7 fps for the reviewer's Galaxy Z Fold 7 and the Honor Magic7 Pro and 129.9 for the Oppo Find N5, against 138.4 for the Galaxy S25 Ultra: three phones on one best loop may mean loop 1 was held by something other than GPU heat (UL: the on-screen test is subject to vertical sync), so the fitted decays would understate the fall. Refines D5.393: three phones share one best loop, so loop 1 may not be heat-limited. | [inferred] (from [F7-other] a reviewer's Fold 7 and [8E] the other phones) | [fps/notes/device-fold7-thermal-envelope](../research/fps/notes/device-fold7-thermal-envelope.md), "Same test, same lab, other Snapdragon 8 Elite phones (Notebookcheck)"; [its verification](../research/fps/notes/verification/device-fold7-thermal-envelope.verify.md), "New findings the researcher missed", item 5 |
| D5.461 | The gap note's lever table: spreading a Fold 7's heat from its 0.64 toward the Galaxy S25 family's 0.8 (a clip-on cooler or a metal plate on the camera half, no thick case) would add about 25 % to its sustained budget; no cooler has been measured on a Fold 7, and clamp pressure on its 4.2 mm half is a risk | [inferred] | [fps/notes/gap-power-budget](../research/fps/notes/gap-power-budget.md), "Levers" |
| D5.462 | Two reviewers saw an open Fold 7's heat stay in its camera half: 163.com (22 Jul 2025) says the cover-screen half 'basically takes no part in heat dissipation', and Tom's Guide's thermal camera (4 Aug 2026) 'minimal transference over to the left half'. No folded-against-open test exists, so a larger budget for the open phone has no support. Refines S5.2: two reviewers saw an open Fold 7's heat stay in the camera half. | [F7-other] (reviewers' Fold 7s, observations without figures) | [fps/notes/gap-power-budget](../research/fps/notes/gap-power-budget.md), "Levers"; [its verification](../research/fps/notes/verification/gap-power-budget.verify.md), power-budget-20 and new finding 5 |
| D5.463 | A OnePlus Pad 3 tablet (Snapdragon 8 Elite, 12 GB, Android 16) in GameHub 5.3.5 ran Tomb Raider (2013)'s benchmark at 4K Ultra at 65 fps average (54 minimum) warm, and 72 (58) in Performance mode after a 5-minute cool-down, 11 % more; one user's figures relayed by gamegpu (23 Dec 2025), mode and cooling changed together | [8E] (OnePlus Pad 3, a user's figures, relayed) | [fps/notes/gtav-measurements](../research/fps/notes/gtav-measurements.md), "D. Ratios" |
| D5.464 | Android's NDK reference says `AThermal_getThermalHeadroom` returns NaN only 'if this function is called significantly faster than once per second'; report 07's thermal-adaptive cap would poll `AThermal_getThermalHeadroom(10)` every 2 s off the render thread, within that | [doc] | [07-closing-open-challenges-banana-anka](../research/07-closing-open-challenges-banana-anka.md), section 3.5; [verify-T1](../chain-inbox/2026-12-04-gemini-research/verification/verify-T1.md), S1 T3 |
| D5.465 | Snapdragon 8 Elite game power at launch (secondary reports, most likely Qualcomm's reference phone with the standard 1.1 GHz GPU): Honkai Impact 3 at 'very high' held about 60 fps for 30 minutes at 6.2 W (Geekerwan via Notebookcheck, 23 Oct 2024); Wuthering Waves ran 58.4 fps at 5.3 W (Beebom, 22 Oct 2024); neither says whole-phone or chip power | [8E] (Qualcomm's reference phone, most likely); [inferred] (the device) | [research/adreno-830/notes/performance-power-observability](../research/adreno-830/notes/performance-power-observability.md), "Power and efficiency table"; [its verification](../research/adreno-830/notes/verification/performance-power-observability.verify.md), "Corrected statements for the final report", 10 |
| D5.466 | IT Home (Oct 2024), on Qualcomm's Snapdragon 8 Elite reference phone: Genshin Impact averaged 4.1 W, and 3.3 W when set to 30 fps with AFME frame interpolation back to 60, so the pair understates what a plain 30 cap saves | [8E] (Qualcomm's reference phone) | [research/adreno-830/notes/performance-power-observability](../research/adreno-830/notes/performance-power-observability.md), "Power and efficiency table"; [12/W5](../research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md), W5-10 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L5.100 | D5.435, D5.441, D5.456, D5.8, D5.209, D5.51, C5.11 | The temperature at which a phone of this chip family throttles is set by its maker, not by the silicon: the same ROG Phone 9 throttles hard at 34.9 °C in its default mode and runs steady at 55.8 °C in X-Mode, other 8 Elite phones run to 45.8–50.1 °C, and the Fold 7 is held near 39–40 °C inside and 42.5 °C on its shell, about 8.5 °C under its predecessor's shell (and about 9 °C under the Fold 8's). So nothing on the Fold 7 will let it run hotter for more speed without root; only removing heat (moving air, a cooler) raises its sustained power |
| L5.101 | D5.437, D5.438, D5.439, D5.9 | The 13.8–16.7 W 'flat out' figures D5.9 sets against the budget are Notebookcheck's plug-side readings at maximum brightness, near a Samsung-wide ceiling at the charger rather than the chip's own draw; the same phones' battery-side means over their maximum-load battery runs are 4.2–5.2 W. Sustained play still sits at a small fraction of peak, but the 3.9–4.8 times between those figures and D5.9's 3.5 W is an upper bound, not a measured ratio |
| L5.102 | D5.459, D5.207, D11.40, D5.8 | The Fold 7's best Wild Life loop (129.7 fps) equals the Honor Magic7 Pro's and is 0.2 fps from the Oppo Find N5's in the same lab, while the S25 Ultra reached 138.4: the first loop may be held by vsync or display scaling, not by GPU heat, in which case the Fold 7's cold-to-hot fall is larger than 51.5 % suggests [inferred] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

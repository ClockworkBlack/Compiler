# research/12-fold7-heat-fix, link 17: Samsung's settings worth using and worth testing

> **Slice:** `research-12-fold7-heat-fix-link17` · **Prefix:** `TJ` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 3 data lines (as staged: 13 of 14) (marked `src` or `repo`)

Both sections are about Samsung's own settings, so their facts belong to link 5 (heat) and link 10 (the phone), not to GameNative's settings, where the queue's word match put them. The chain holds the headline of most rows (D5.35, D5.47, D10.54, S5.4, S5.5, S10.8) and two more are staged (XZD6, XVD5); staged here is what stands behind the rows in evidence W2, W4, W6, W10 and W11: what Samsung itself says, the one measurement of the Light profile (on another chip), the basis of the brightness figure, and what the menus are called. One row has no origin: no note quotes a source for the Auto download over Wi-Fi switch, and it matters, because an update that downloads by itself is booted by the next restart (L10.7). Only the radio figures could be re-read at a public source; the rest was re-read in the evidence notes, which quote their sources.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. Settings worth using | [research/12-fold7-heat-fix/05-samsung-settings](../../research/12-fold7-heat-fix/05-samsung-settings.md), section 5 | TJD1, TJD2, TJD3, TJD4, TJD5, TJD6, TJD7, TJD8, TJD9, TJL1, TJL3, TJO1 | D5.9, D5.10, D5.35, D5.44, D5.53, D10.43, D10.54, L10.7, S10.1, S10.8, D18.27; staged elsewhere: XZD6 (Battery protection), XVD5 (the 0.9 and 1.5 W), XUD2 |
| 6. Settings to test, one at a time, after a cool-start baseline | [research/12-fold7-heat-fix/05-samsung-settings](../../research/12-fold7-heat-fix/05-samsung-settings.md), section 6 | TJD10, TJD11, TJD12, TJD13, TJD14, TJL2 | D4.4, D5.31, D5.37, D5.46, D5.47, S5.4, S5.5 (the Thermal Guardian row), D7.12, D19.24 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TJD4 | Settings › Display › Motion smoothness set to Standard caps the panel at 60 Hz, not at 30 (GSMArena's Fold 7 review, 18 Jul 2025: "The standard caps the refresh rate to 60Hz"). On a Galaxy Z Fold 8 Ultra with One UI 9 the setting is made per screen, by one guide of 12 Nov 2026 ("It only covers the main screen, so close the phone and repeat the change if you want the cover screen to match"); evidence W2's re-check could not open that guide again, and nothing says how One UI 8.0 on the Fold 7 behaves. Read in evidence W10, "Found by the re-check", and evidence W2's notes on row W2-9. | [report] (GSMArena, a Fold 7 review); [other] (Galaxy Z Fold 8 Ultra, One UI 9) | repo | [research/12-fold7-heat-fix/05-samsung-settings](../../research/12-fold7-heat-fix/05-samsung-settings.md), section 5 | link 5, also link 7; new: the setting is in no chain line; it would hold the panel at 60 Hz where D18.27 read about 120; staged XUD2 records FPS 01's other advice (Adaptive) |
| TJD7 | Report 12 names a switch, Settings › Software update › Auto download over Wi-Fi, and advises it off while testing, so that no system update arrives in the middle of a test series. None of report 12's evidence files quotes a source for the switch's name, its default or what it does on One UI 8.0, and whether it was on during the logged sessions is an open question there (evidence W2, "Open questions"). Missing: a Samsung page, or a reading of this phone's own Software update screen. | [lead] | report | [research/12-fold7-heat-fix/05-samsung-settings](../../research/12-fold7-heat-fix/05-samsung-settings.md), section 5 | link 10; bears on S10.1, S10.8 and L10.7: an update installs into the other slot and the next restart boots it (D10.43), so "leave Download and install alone" does not cover a download that starts by itself |
| TJD12 | More on Samsung's per-game clock limiter than D5.47 holds: Samsung's Good Lock team announced per-game CPU and GPU settings for One UI 8.5 on 21 Jan 2026; Game Booster+ 2.0.00.29, whose change list names "AP clock limitation", was reported rolling out "to eligible Galaxy devices" on 16 Apr 2026; a guide updated on 23 Oct 2026 says not every feature appears on every Galaxy and that "Changing these settings can cause the game to restart when you save them". No source shows the limiter on a Fold 7, Samsung does not say what the sliders mean in MHz, and "ceiling" is the press's word (Samsung's is a performance range). Read in evidence W2's notes on row W2-5. | [vendor] (the Good Lock team's post); [report] (the two guides) | repo | [research/12-fold7-heat-fix/05-samsung-settings](../../research/12-fold7-heat-fix/05-samsung-settings.md), section 6 | link 5; adds the dates, the eligibility caveat and the restart on saving to D5.47 and S5.4 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TJL1 | By TJD2's scale the inner screen costs about 0.003 W a nit for a 16:9 picture (0.151 mW × 19.87 square inches). Extra brightness, which took GSMArena's unit to 707 nits (TJD3), is then worth about 0.86 W at the top of the slider against the 419 cd/m² another reviewer measured as the manual maximum (XVD5) [inferred]. Against the 3–4 W the body sheds (D5.9), the 0.9–1.5 W between a middle and a full slider is 22–50 % of the budget (0.9 / 4 to 1.5 / 3). O9.2 asks for brightness to be written down, but no stored log holds it (HAD12 for 1 Dec) and the notes of runs A and E do not name it: an unrecorded variable of the size of the effects the runs are meant to show. | TJD2, TJD3, XVD5, HAD12, D5.9, O9.2 | link 5 (D5.44's checklist; the run notes) |
| TJL3 | S10.1's hold on updates is only as good as the phone's download switch. If a system update can download by itself (TJD7, unverified), it installs into the other slot (D10.43) and S10.8's restart before a session would boot it (L10.7), ending the baseline on driver 512.800.39 and emptying the pipeline cache (C10.1, D3.21), which the stored logs show took more than one session to fill (staged as TKD5). Until the switch is read on the phone, the look at Settings › Software update before each restart (S10.8) is the only guard. | TJD7, TKD5, D10.43, L10.7, S10.1, S10.8, C10.1, D3.21 | link 10 (S10.1, S10.8) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TJO1 | Whether this phone has an Auto download over Wi-Fi switch under Settings › Software update, how it is set, and whether an update is already downloaded and waiting | On the phone: Settings › Software update; read the switches and any notice of a waiting update, without tapping Download and install; if there is such a switch, turn it off | the owner, about a minute | Whether S10.1's hold is safe against S10.8's restart (L10.7); answers evidence W2's open question |

## Corrections found

- Section 5 gives the brightness cost as "about 0.9 W (cover screen) to 1.5 W (main screen) between 200 nits and the manual maximum". At the origin the two figures are 200 against 700 nits (evidence W10, row W10-5), and GSMArena's unit reached about 700 on the inner screen only with Extra brightness on (TJD3). The same row advises Extra brightness off, so with the advice followed the top of the range, and the cost, is lower than the row says (TJL1).

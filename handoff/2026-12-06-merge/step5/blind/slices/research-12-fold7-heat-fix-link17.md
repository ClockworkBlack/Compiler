# research/12-fold7-heat-fix, link 17: Samsung's settings worth using and worth testing

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TJD4 | Settings › Display › Motion smoothness set to Standard caps the panel at 60 Hz, not at 30 (GSMArena's Fold 7 review, 18 Jul 2025: "The standard caps the refresh rate to 60Hz"). On a Galaxy Z Fold 8 Ultra with One UI 9 the setting is made per screen, by one guide of 12 Nov 2026 ("It only covers the main screen, so close the phone and repeat the change if you want the cover screen to match"); evidence W2's re-check could not open that guide again, and nothing says how One UI 8.0 on the Fold 7 behaves. Read in evidence W10, "Found by the re-check", and evidence W2's notes on row W2-9. | [report] (GSMArena, a Fold 7 review); [other] (Galaxy Z Fold 8 Ultra, One UI 9) | repo | [research/12-fold7-heat-fix/05-samsung-settings](../../../../../research/12-fold7-heat-fix/05-samsung-settings.md), section 5 | link 5, also link 7; new: the setting is in no chain line; it would hold the panel at 60 Hz where D18.27 read about 120; staged XUD2 records FPS 01's other advice (Adaptive) |
| TJD12 | More on Samsung's per-game clock limiter than D5.47 holds: Samsung's Good Lock team announced per-game CPU and GPU settings for One UI 8.5 on 21 Jan 2026; Game Booster+ 2.0.00.29, whose change list names "AP clock limitation", was reported rolling out "to eligible Galaxy devices" on 16 Apr 2026; a guide updated on 23 Oct 2026 says not every feature appears on every Galaxy and that "Changing these settings can cause the game to restart when you save them". No source shows the limiter on a Fold 7, Samsung does not say what the sliders mean in MHz, and "ceiling" is the press's word (Samsung's is a performance range). Read in evidence W2's notes on row W2-5. | [vendor] (the Good Lock team's post); [report] (the two guides) | repo | [research/12-fold7-heat-fix/05-samsung-settings](../../../../../research/12-fold7-heat-fix/05-samsung-settings.md), section 6 | link 5; adds the dates, the eligibility caveat and the restart on saving to D5.47 and S5.4 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TJO1 | Whether this phone has an Auto download over Wi-Fi switch under Settings › Software update, how it is set, and whether an update is already downloaded and waiting | On the phone: Settings › Software update; read the switches and any notice of a waiting update, without tapping Download and install; if there is such a switch, turn it off | the owner, about a minute | Whether S10.1's hold is safe against S10.8's restart (L10.7); answers evidence W2's open question |

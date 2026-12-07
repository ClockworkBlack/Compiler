# Link 7, page 3: holding 30 fps, continued

Page 3 of [link 7](07-thirty-fps-floor.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 7's numbering (`python3 kit/f7.py chain next 7` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D7.115 | Requiring complete separation of the arms before a 'wins' helps only from four runs per arm: identical arms separate completely in 10 % of trials at 3 against 3 (worse than the old rule's 7.4 % at 3 % scatter), 2.9 % at 4 against 4, where a true 5 % gain at 3 % scatter is called in 36 % of trials (a 10 % gain in 90 %). Refines D7.65: complete separation as the alternative rule, and its power. | [inferred] | [research/13-measurement-gaps/notes/verification/gap-error-bars.verify](../research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md), section 3 |
| D7.116 | The kit's `repeatability()` (`f7 repeat`: pass when each figure's (max − min) / median is within 5 %) passes less often the more runs it gets: at a true run scatter of 2 %, in 92 % of trials with 2 runs, 82 % with 3 and 61 % with 5; at 3 %, 76 %, 53 % and 24 % (simulated with the kit's code, 60,000 trials a cell, 4 Dec 2026). Refines D7.51: the repeat rule's pass rate falls as runs are added. | [inferred] | [research/13-measurement-gaps/notes/gap-error-bars](../research/13-measurement-gaps/notes/gap-error-bars.md), "Claims" |
| D7.117 | Android 15's adaptive refresh rate (ARR) lowers high-refresh residency through View votes (`setRequestedFrameRate`, categories NORMAL and HIGH): a feature of Android's UI toolkit, not an API for a game's swapchain (Android developers' ARR guide, undated). | [doc] | [adreno-830/notes/platform-vendor-features](../research/adreno-830/notes/platform-vendor-features.md), "Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing", under Takeaway; [adreno-830/notes/platform-vendor-features](../research/adreno-830/notes/platform-vendor-features.md), "Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing", under Cited Findings |
| D7.118 | Android 16's Game Mode downscale (`cmd game set --downscale R`) is a window-manager compatibility scale, `return new CompatScale(1f / scalingFactor);` (GameManagerService.java line 963, android16-release at 99b01a6), read at the app's next start; an app can opt out with the meta-data `com.android.graphics.intervention.wm.allowDownscale` (line 512). | [doc] | [adreno-830/notes/platform-vendor-features](../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API and adb shell cmd game", under Cited Findings; [adreno-830/notes/verification/platform-vendor-features.verify](../research/adreno-830/notes/verification/platform-vendor-features.verify.md), "Verdicts" (pv-41) |
| D7.119 | Google's Game Mode interventions page claims 'Enabling resize can result in a reduction of up to 30% of GPU and 10% of overall system power usage' (page last updated 26 Feb 2026), naming no device or method; it also says downscale needs an app restart. | [vendor] (Google) | [adreno-830/notes/platform-vendor-features](../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API and adb shell cmd game", under Cited Findings; [adreno-830/notes/verification/platform-vendor-features.verify](../research/adreno-830/notes/verification/platform-vendor-features.verify.md), "Verdicts" (pv-44) |
| D7.120 | Since One UI 7, Samsung's Game Booster 'Gaming motion smoothness' offers only 60 Hz or 120 Hz (older One UI offered 48 Hz); Samsung says it 'won't affect games that have their own refresh rate setting' (GSMArena, 16 Dec 2024, One UI 7 beta; the One UI 9 state was not checked). | [report] (GSMArena) | [fps/notes/cross-pacing-measurement](../research/fps/notes/cross-pacing-measurement.md), "Pacing on the Fold 7 panels" |
| D7.121 | Android Frame Pacing (Swappy) documents unpaced 30 fps on a 60 Hz panel as frames of '49 milliseconds, 16 milliseconds, 33 milliseconds', paces with presentation timestamps (`VK_GOOGLE_display_timing`) and sync fences, and lists 120, 90, 60, 45, 40 and 30 fps for 60 + 90 + 120 Hz devices. | [doc] | [fps/notes/cross-pacing-measurement](../research/fps/notes/cross-pacing-measurement.md), "Pacing on the Fold 7 panels" |
| D7.122 | Google documents Game Mode FPS throttling (Android 13 or later) as `adb shell device_config put game_overlay <package> mode=2,fps=90:mode=3,fps=30`, `fps` 0, 30, 40, 45, 60, 90 or 120 (120, 60, 40 and 30 on 120 Hz displays); with app pacing too 'generally the final frame rate is the lower targeting frame rate'. AOSP's adb-writable list lacks `game_overlay`. | [doc] | [fps/notes/cross-pacing-measurement](../research/fps/notes/cross-pacing-measurement.md), "Pacing on the Fold 7 panels"; [fps/notes/verification/cross-pacing-measurement.verify](../research/fps/notes/verification/cross-pacing-measurement.verify.md), "New findings (not in the researcher's notes, or correcting them)", item 1 |
| D7.123 | Google claims its Game Mode FPS throttle gives 'up to a 50% GPU power reduction and a 20% system power reduction', naming no device. | [vendor] (Google) | [fps/notes/cross-pacing-measurement](../research/fps/notes/cross-pacing-measurement.md), "Adaptive caps" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L7.50 | D5.228, L7.2 | Keep FPS 02's 58–66 fps break-even as the cautious target for a 30 cap: for tuning, the high frame rate is the safe end (58 at the median retention, 66 at the worst run), so the 47–64 fps interval of the median (D5.228) is a statement of uncertainty, not a replacement target [inferred]. |
| L7.51 | D20.87, D7.113, D7.65, L7.19 | Before any A/B difference smaller than one cap step is claimed, five identical cool-start sessions should give the session-to-session scatter; the kit's false-winner rates (D7.65, D7.113) cannot be read until then [inferred]. |
| L7.52 | D7.117, D7.27, D7.28 | Adaptive refresh rate does not reach these games: none of Banana Native, GameNative or Dolphin draws its game through Android Views, so their panel rate comes from the window vote and the Game Mode votes [inferred]. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

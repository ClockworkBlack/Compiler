# Link 20, page 3: measuring on the phone, continued

Page 3 of [link 20](20-measurement.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 20's numbering (`python3 kit/f7.py chain next 20` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|

## Logic

| ID | From | Therefore |
|---|---|---|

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
| O20.25 | Which cores Banana Native F7's replay, encoder and compile threads (and GTA V's main and render threads) run on, and their CPU time, read over adb without a trace. Refines O20.7: a read of each thread's CPU time and last core over adb, with no trace. | Twice, 60 s apart, in play: `adb shell 'P=$(pidof dev.nxnative.android.f7); cd /proc/$P/task && for t in *; do echo "$t $(cat $t/comm) $(sed "s/.*) //" $t/stat \| cut -d" " -f12,13,37)"; done'` (user ticks, kernel ticks, last CPU; cpu0–5 performance, cpu6–7 prime) | The phone, cool, the game in front, adb | The frame threads busy most of the time outdoors, on either cluster [inferred]; Android 16 lets the shell read any process's thread stats (D10.141), untried on this firmware (D10.134) | L5.75, O20.7: whether run K (`DM_VK_AFF_ALL=63`, D5.31) is worth a session |
| O20.26 | The watts of one busy CPU core at each clock step on the Fold 7, the prime cores' 4.47 GHz step included. Only one tuner's whole-phone table for the standard Snapdragon 8 Elite (D5.230) and reviewers' single-core figures exist; Geekerwan's per-core curves could not be read | A one-thread load pinned from inside an app at two or three ceilings, read as battery power on a cool phone with `f7 bench --sample-s 1` (mean `power_w`, A B B A); no kit tool runs such a load yet, and `dumpsys battery`'s current is a sample cached about every 30 s (L20.3), so each arm needs minutes | A build change (an app-side load), the phone, cool starts | About 0.45 W for a performance core and 0.85 W for a prime core near 2 GHz, if the tuner's table holds (D5.230) [inferred] | D5.230, D5.365, D5.366, D5.467, D5.468, D5.469, D7.102: every CPU watt figure in the heat budget |
| O20.27 | Whether `cmd power set-fixed-performance-mode-enabled true` does anything on the Fold 7's One UI 8 | Run it over adb, read the CPU caps and the GPU clock with a game in front (`f7 bench`), then set it back to false | The phone, adb | No basis on Samsung's firmware [inferred]: Google gives the mode as its remedy for clock wander between A/B arms and says it does not put the device into a thermally sustainable state; it lowers the clocks, so it is for comparisons, not for a floor verdict | C20.4, L7.41: whether A/B arms can run at fixed clocks |
| O20.28 | A per-core power curve for the Snapdragon 8 Elite's performance core near 2 GHz, from a named device | Read Geekerwan's power-against-score chart for the performance core at the score it reaches near 2 GHz: first on geekerwanbenchmark.com/cpu-single-core-efficiency-curve/ (read for D5.132, whose 1 W table has the mid core), else the curves in Geekerwan's review videos, which report 13's check did not watch | A session that can open the page; else a person watching the video | No basis for the figure [inferred]; Geekerwan's single-core curves are whole-board power with a dummy battery and the screen off (D5.132) | D5.230: whether the tuner table's 0.45 W for a performance core near 2 GHz stands |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

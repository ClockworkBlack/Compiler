# research/12-fold7-heat-fix, link 5: the 1 December sessions and what not to do

> **Slice:** `research-12-fold7-heat-fix-link5` · **Prefix:** `XC` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines
>
> **Folded into the chain on 5 Dec 2026:** XCD1 is chain D22.39, XCD2 is D22.40 and XCL1 is L22.12 (its 0.70 start mark is now C45.1's 0.55). The figures sit in the folder's file 06 as well as in README section 6, and both are cited. Section 2 staged nothing new and is cited from M22.4.

The 1 December session table and the "do not" list are already in link 5, line by line; the two facts staged are the evidence behind two of the "do not" rows: why touch is no guide (Samsung throttles while the outside reads 40–43 °C, and an open Fold 8 lost half its score at 36 °C outside), and why a Peltier must not run at full power (a gap found dripping wet, an S25 Ultra pulled below a room's dew point). Section 2's "285 to 305 ms a frame at 160 MHz" is a subset of the log's heavy windows (210–305 ms, staged in `research-13-measurement-gaps-link5`, XGD1); that is a finding of the newer measurement-gaps section, not of this one.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. What happened on 1 December | [research/12-fold7-heat-fix/README](../../research/12-fold7-heat-fix/README.md), section 2 | nothing new: the four sessions, their status, clocks and frame rates are held | D5.2, D5.3, D5.4, D5.5, D5.6, D5.7, D5.12, D18.27 |
| 6. What not to do | [research/12-fold7-heat-fix/README](../../research/12-fold7-heat-fix/README.md), section 6 | XCD1, XCD2 | D5.37, D5.35, D5.15, L5.19, C5.5, D7.29, S5.1, C5.7 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XCD1 | Samsung phones throttle while their outside reads 40–43 °C, and an open Galaxy Z Fold 8 lying on a mat read 36 °C outside while its internal sensor rose from 35 to 45 °C and its stress-test score fell to 51 % (report 12's file 06 citing Notebookcheck, Android Headlines and SlashGear; not this phone). | [other] | report | [research/12-fold7-heat-fix/README](../../research/12-fold7-heat-fix/README.md), section 6 | link 5; backs C5.7 (judge by the log's status, headroom and caps, never by touch) |
| XCD2 | A reviewer found the gap between a Peltier cooler and a phone "dripping wet" after two stress tests, and a strong cooler pulled a Galaxy S25 Ultra's reported temperature to 10–13 °C, below the dew point of an ordinary room (report 12's file 06). | [other] | report | [research/12-fold7-heat-fix/README](../../research/12-fold7-heat-fix/README.md), section 6 | link 5; backs S5.1 (low mode first, never max in a humid room); the Fold 7's cooler is a Peltier |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XCL1 | A Fold 7 that feels only warm can already be at a throttling status, so a cool start is decided by the start check's log readings (status 0, headroom 0.70 or less, GPU cap at 1,200 MHz), and a cooler run is stopped at the first moisture, whatever the screen's temperature reads. | XCD1, XCD2, C5.7, S5.1 | link 5 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

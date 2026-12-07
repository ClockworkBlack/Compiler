# Link 18, page 4: Banana Native, the app: lineage, settings, licence, the key change, continued

Page 4 of [link 18](18-banana-native.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 18's numbering (`python3 kit/f7.py chain next 18` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D18.220 | Banana Native F7 patch 0014's warm-start notice (builds 3 and 4; `HeatStart.java` and a `GameActivity.java` hunk) is titled "The phone is hot" from thermal status 3 or headroom 1.0, else "The phone is warm". It reads the phone again every 2 s; after 5 readings in a row under both marks (status under 2, headroom under 0.85) it says the phone has cooled and its button Start anyway becomes Start. Back ends the start; it never starts the game by itself, so an unattended start waits there unless `DM_START_HOT=0` is set. Its eight texts have only English defaults: the patch adds no translations. Refines S18.12: the notice's hot mark, its re-check rhythm and its buttons. | [doc] | [research/12-fold7-heat-fix/banana-f7/thermal-governor-design](../research/12-fold7-heat-fix/banana-f7/thermal-governor-design.md), "(a) At start: a notice, never a block"; `banana/patches/0014-Banana-Native-F7-a-notice-at-a-start-on-a-warm-phone.patch` |

## Logic

| ID | From | Therefore |
|---|---|---|
| L18.38 | D6.23, D5.63, D5.91, L6.14, B18.6 | B18.6's proof run needs a light scene on a cooled phone as well as the outdoors. In run E's Link's house (thermal status 0, 29–30 fps) the Fold 7's GPU cap sat at 832–967 MHz from 03:14:34 to 03:24:59 (D5.63, D5.91), under 85 % of the highest seen (1,020 of 1,200 MHz), which is build 4's warm rule (D6.23); so with Automatic settings on the house would most likely have been held at 20 fps while it could run 29–30 (L6.14), and a 20 fps reading in a light scene with it on is the hold, not the scene [inferred]. Refines B18.6: its proof run needs a light scene, where a 20 fps reading is the hold. |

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

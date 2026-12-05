# The kit's clock caps after the grading of 4 December 2026, staged for the chain

The grading of 4 Dec ([03, P1](../../audit/2026-12-04-grading/03-platform-heat-measurement.md)) found that run E rejects a fixed CPU pass mark of 1,996 / 1,958 MHz, and its fix list (item 1) asked to drop it from the kit and from report 12's pass test. The session of 5 Dec did that in the kit's code and in the reports; these lines say what the code does now. Link 5 is at its byte limit, so they wait here: fold them in with GRD5, GRL3 and the 3–4 Dec runs, which they rest on. The session read each in the code it names and ran the tests (`kit/tests/test_heat.py`) and `chain verify` (V10).

IDs use a CP prefix (CPD data; CPC a conclusion, in the logic table; K until the merge of 5 Dec) so they cannot collide with the chain's.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| CPD1 | `f7 heat check`, as the kit's code reads from 5 Dec: a pass needs a whole reading with thermal status 0, headroom 0.70 or less, the battery at 35 °C or less, every readable CPU cluster at 85 % of its top clock or more and the GPU cap at its top step, read with the game closed; no CPU pair is excused (the 1,996 / 1,958 MHz "ceiling for the app" is gone), and a capped cluster says "If the game is open, close it". `f7 heat log` judges heat by the thermal status and the headroom only: the CPU caps (against 85 % of the overlay's top clocks) and the GPU cap (against 85 % of its top) are notes, with how the capped windows split between light and open scenes; a log with no thermal status is still judged by its caps | [doc] (the kit's code) | [heat.py](../../kit/f7kit/heat.py), `judge`; [heatlog.py](../../kit/f7kit/heatlog.py), `CAPS_NOT_HEAT`, `_cpu_limits`, `_by_load` and `analyze`; `chain verify` V10 | link 5: replaces D5.43 (the CPU clause; the rest stands) |

## Logic and conclusions

| ID | What follows | From | Belongs to |
|---|---|---|---|
| CPC1 | A conclusion: the start check, before every session, is thermal 0, headroom 0.70 or less and the battery at 35 °C or less, and, with the game closed, every CPU cluster at 85 % of its top clock or more and the GPU cap at its top. With the game open no CPU pair and no GPU cap says heat or no heat: in run E the caps sat low in Link's house at status 0 and at their top on the porch at status 2. Holds for the code; the 0.70 and 35 °C marks still wait on rested values (O9.1), and what drives the caps is open (the grading's P1a or P1b; a Perfetto trace of the frequency limits decides) | CPD1, GRD5, GRL3, C5.7, O9.1 | link 5: replaces C5.7's "no CPU first number under 2.0 on the overlay"; with GRD5, retires C5.13's "policy, not heat" |

# research/fps, link 5: the earlier ledgers, Banana Native's levers and the cooling and heat checks

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TPD8 | The kit's thermal fail: `bench.py` sets `gpu_fail` when the mean GPU clock over minutes 19–21 is under half the mean of the first 60 s, and `stats.verdict()` only adds the sentence "thermal fail: GPU clock at minute 20 under half of minute 1"; it never turns a pass into a fail, needs a run of 19 minutes or more and a readable GPU clock, and has no CPU or skin counterpart (read 4 Dec 2026) | [doc] (the kit's code) | repo | [fps/notes/prior-device](../../../../../research/fps/notes/prior-device.md), "I. Measurement method and pass rules (the kit)" | link 7; adds to O9.6 (gap 3) and D7.9 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TPL2 | Notebookcheck's three Wild Life figures (best 129.7, mean 77.4, lowest 66.8 fps) bound the Fold 7's fall without a model, if the run falls steadily from a best first loop: at most 96.6 fps by loop 6, 83.4 by loop 10 (within a quarter of the floor) and 77.5 by loop 15. They do not show the curve's shape: a sharp drop after loop 1 and a straight taper fit the same numbers, and the fitted time constant is no property of a phone (the same fit gives a Magic7 Pro 7.9 loops in Wild Life and 3.6 in Steel Nomad Light). So "most of the drop comes in the first minutes" is a bound, not a measured timeline | D11.40, XUD6 | link 5 (D5.8) |

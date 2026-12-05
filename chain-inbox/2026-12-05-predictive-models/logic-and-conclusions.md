# Logic and conclusions: the predictive models (5 Dec)

Staged, not in the chain. Every fitted number comes from [frame_model.py](frame_model.py) or [thermal_model.py](thermal_model.py) and is stored with its interval in [frame-model.json](frame-model.json) and [thermal-model.json](thermal-model.json). Every line here is [inferred]: a fit or a reading of the KD lines in [data.md](data.md). Intervals are 95 % from a moving-block bootstrap unless a line says otherwise. D is draws a frame, f the GPU clock in MHz.

## Logic: the frame-time model

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Logic: the thermal model

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Logic: the record of predictions

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## What this changes, when folded in

| Chain or staged line | Change | From |
|---|---|---|
| Staged XL5 | Run A's porch was co-limited: chain 79.5 ms, GPU + c_g 79.9 ms. Name the form: replay plus the encoder's drain | KL1, KL3, KD4 |
| Staged XL6, XL7, XC2 | Reword: across the two runs the threads ran on different clusters; inside each run the encoder follows the clock with an exponent of 0.5–0.7 (time confounds it). The cooled run left clock unused | KL6, KD7, KD8, KD10 |
| Staged XL8, RO1 | Replace the two-point fit with KL2's, and the target "25–30 ms of GPU" with "1,740 draws or fewer, threads on cpu0–5" | KL2, KL4 |
| Staged XL4, XC3 | "Sits on whole refreshes" is not shown; keep "report frame-time parts" | KL8 |
| Staged RL1 | Add: with the cooler on the clocks stood at their top at headroom 0.85–0.94, in the porch view only | KL14, KD14 |
| Staged RO2 | Its start state, a settled title screen near 0.50, cannot be reached on the bare phone; give the start as "load the save within a minute of the launch" and read headroom at the last quiet window | KL13 |
| Staged RC1, C5.7, L5.9 | Add: a 0.70 start is at status 1 within 15 s | KL12 |
| L11.3, C11.6 | α 0.83 (0.79–0.87) on 716 windows; valid 525–1,200 MHz | KL2 |
| C7.1 | Outdoors at Draw distance Auto fails 20 fps on the CPU chain with the threads on cpu0–5, cool or not; the line is about 1,740 draws | KL4 |
| D5.34 | The model's cool-down figure for the open phone is replaced by a fit: slow part 190–265 s | KL9 |
| Link 9, "The record of predictions" | Replace the lists with predictions.tsv and its scores; the sentence "no prediction has yet met a new measurement on the phone" goes | KL15 |

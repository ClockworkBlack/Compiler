# Link 10, page 5: the phone as a platform: locked for good, read without root, continued

Page 5 of [link 10](10-phone-platform.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 10's numbering (`python3 kit/f7.py chain next 10` gives the next free IDs) and are never moved to another page.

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
| O10.35 | Whether the Fold 7's own device tree keeps Qualcomm's reference CPU values: the power coefficients 238 and 588, the idle states and the CPU trip points. Refines O10.19: the CPU's power coefficients, idle states and trip points too. | In the Fold 7's SM-F966U kernel package from a mirror (D10.120), read for its CPU limiter table on 5 Dec (D10.123), or Samsung's own SM-F966U1 package (O10.9): `sun.dtsi` and `sun-thermal.dtsi`, if the package holds them | A computer and the kernel package | The same as the reference [inferred]: the Galaxy S25 releases matched on every GPU item (D11.48) | D10.104, D10.208, D5.362, L5.95: whether the reference's coefficients, idle states and trips hold for this phone |
| O10.36 | Whether One UI 8 on the Fold 7 offers Developer options › System Tracing, and whether its frequency category records `power/gpu_frequency` | Developer options › System Tracing: tick the CPU-frequency and thermal categories, turn Long traces on, record a minute in a game, open the file at ui.perfetto.dev and look for a `gpufreq` track | The phone only | Shown, as devices on Android 9 or later include the app (D10.235), with a `gpufreq` track if Samsung's build keeps Perfetto's `freq` category, which holds `power/gpu_frequency` (D10.220) [inferred: L10.49] | L10.49: whether the GPU clock can be logged for GameNative and Dolphin with no computer |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

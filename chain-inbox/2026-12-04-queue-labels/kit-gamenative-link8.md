# kit/gamenative, link 8: the "Activation Required" issue draft (issue B)

> **Slice:** `kit-gamenative-link8` · **Prefix:** `NU` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 2 of 4) (marked `src` or `repo`)

Issue B's account facts, the Steam key answers and the genuine launcher's code screen are all in link 8 already (D1.21, D8.1, D8.9, D8.10, D8.20, D8.46). What is new is the symptom's timing (the game closes after a minute or two), the full body of Rockstar's title-validation answer, and, from GameNative v1.4.1's own code, that the sign-in only logs that answer. Why the sign-in window reopens on every launch (a `needs-title-activation` marker, the draft says) could not be traced to code and stays a lead.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Issue B | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue B" | NUD1, NUD2, NUD3, NUD4 | D1.21, D8.1, D8.9, D8.10, D8.20, D8.39, D8.46 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NUD4 | The draft says the sign-in window reopens on every launch because GameNative's stand-in leaves a `needs-title-activation` marker each time. No source in the file: the marker was not found in `RockstarOAuthActivity.kt`, `RockstarRuntime.kt` or `RockstarHelperDeployment.kt` at v1.4.1; needs the stand-in's own code (the helper archive) read | [lead] | report | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue B" | link 16; adds to NUD1 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

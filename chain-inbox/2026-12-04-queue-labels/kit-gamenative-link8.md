# kit/gamenative, link 8: the "Activation Required" issue draft (issue B)

> **Slice:** `kit-gamenative-link8` · **Prefix:** `NU` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 4 data lines (marked `src` or `repo`)

Issue B's account facts, the Steam key answers and the genuine launcher's code screen are all in link 8 already (D1.21, D8.1, D8.9, D8.10, D8.20, D8.46). What is new is the symptom's timing (the game closes after a minute or two), the full body of Rockstar's title-validation answer, and, from GameNative v1.4.1's own code, that the sign-in only logs that answer. Why the sign-in window reopens on every launch (a `needs-title-activation` marker, the draft says) could not be traced to code and stays a lead.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Issue B | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue B" | NUD1, NUD2, NUD3, NUD4 | D1.21, D8.1, D8.9, D8.10, D8.20, D8.39, D8.46 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NUD1 | On the owner's phone (GameNative 1.4.1, Headless Steam, 30 Nov and 1 Dec 2026) GTA V Legacy starts, shows *Activation Required. Please activate Grand Theft Auto V for* the Rockstar name, and closes after a minute or two; GameNative's Rockstar sign-in opens again on every launch. Re-read in the kit's GameNative README, "Symptom" | [F7] | repo | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue B" | link 8; adds to D8.1 |
| NUD2 | Rockstar's answer to the stand-in's title validation for app 271590, the same on every launch on the owner's phone: HTTP 200 with `"authCode":null`, `"canLinkAccount":false` and `"validatingExternalAndLoggedInUser":true`, after the log line that the account is linked to Steam and matches the current Steam account. Only the issue draft quotes the body; the logcat is not stored in the repository | [F7] | report | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue B" | link 8; adds to D1.21, D8.1 |
| NUD3 | In GameNative v1.4.1 (`RockstarOAuthActivity.kt`, read at the tag on raw.githubusercontent.com, utkarshdalal/GameNative) a sign-in opened with the activate-title flag (`RockstarConstants.ACTIVATE_TITLE_EXTRA`) resumes the saved session and calls Rockstar's `validateExternalAndLoggedInUser`, "where Rockstar mirrors the title's ownership onto the account"; the activity only logs the answer (`title validation -> status`, first 600 characters) and acts on nothing in it | [doc] | src | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue B" | link 16; adds to D1.21 (why a 200 there changes nothing for the user) |
| NUD4 | The draft says the sign-in window reopens on every launch because GameNative's stand-in leaves a `needs-title-activation` marker each time. No source in the file: the marker was not found in `RockstarOAuthActivity.kt`, `RockstarRuntime.kt` or `RockstarHelperDeployment.kt` at v1.4.1; needs the stand-in's own code (the helper archive) read | [lead] | report | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue B" | link 16; adds to NUD1 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| NUL1 | GameNative 1.4.1 tells the user nothing when Rockstar refuses the title: the validation answer is only logged, and the game's own *Activation Required* screen is the only sign. Issue B's first request (say what the message means) is about that gap, not a fault in sign-in | NUD1, NUD2, NUD3, D8.1 | link 8 (C8.3) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

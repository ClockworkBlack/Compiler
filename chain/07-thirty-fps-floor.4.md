# Link 7, page 4: holding 30 fps, continued

Page 4 of [link 7](07-thirty-fps-floor.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 7's numbering (`python3 kit/f7.py chain next 7` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D7.199 | In AOSP's Android 16 the game default frame rate (`ro.surface_flinger.game_default_frame_rate_override`, 60 if unset) applies only while the flag `game_default_frame_rate` is on; AOSP's Android 15 and 16 release configs turn it on, read-only. Whether One UI 8.0 keeps it on, and the property's value on the Fold 7, are unread. Refines D7.27: the flag the game default depends on, on in AOSP's Android 16 configs. | [doc] | [platform vendor features](../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API", Cited Findings and Gaps; re-read 8 Dec 2026 in AOSP's android16-release GameManagerService.java (`gameDefaultFrameRate()` at lines 2256 and 2266, the property at 155 and 1595) and LineageOS lineage-23.0 FrameRateOverrideMappings.cpp (`if (!FlagManager::getInstance().game_default_frame_rate())` at lines 34, 66 and 100); [its check](../research/adreno-830/notes/verification/platform-vendor-features.verify.md), "Verdicts" (pv-42, pv-43) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L7.64 | D5.30, D5.193, D7.15, D7.51, C5.29, C7.8 | An Ocarina floor run passes only when both halves pass: the late-frame test of `f7 bench` (per minute, a 37.5 ms late line at a 30 cap) and report 12's heat test as corrected on 5 Dec, read by `f7 heat log` on the runner's own log: a start at thermal status 0 with headroom 0.70 or less (0.55 by C5.29), thermal 0 or 1 on every five-second line, headroom levelling off below about 0.90, prewarm finished early with no slow compiles in play, MemAvailable above about 2 GiB, and 29 fps or more in light scenes at a 30 cap (19.5 outdoors at 20). The GPU and CPU cap rows are notes recorded beside the load, not pass marks. For GTA V there is no counterpart: judge heat from the kit's clock and thermal samples [inferred]. Refines C7.8: the two halves of the test, with report 12's heat rows as corrected on 5 Dec. |
| L7.65 | L5.36, L20.40, L20.35, O20.1 | A light-scene floor run should not expect report 12's 2.5 W and 3.5 W targets: the bare open phone shed about 6 W at status 3 (run A's play 5.5–7 W) and run E with the cooler drew about 8.5 W (8.1–8.9) (L5.36). `f7 bench`'s watts (from `dumpsys battery` on this phone) are recorded but are not yet a pass mark or a void, as the current's sign and a live reading are open (L20.40, O20.1); compare arms on them only at equal frame rates (L20.35) [inferred] |
| L7.66 | D7.199, D7.27, O10.7, O17.2 | So the game default's part in GameNative's expected 60 Hz panel (O10.7, O17.2) rests on a flag nobody has read on this phone: AOSP's Android 16 turns `game_default_frame_rate` on, but if One UI 8.0 leaves it off, the 60 Hz game default does not apply at all [inferred] |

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
| O7.9 | The session-to-session scatter of a capped scene's frame rate and late share on the Fold 7, from identical cool starts of one unchanged set-up. The kit's A/B simulations assumed a scatter of 1 to 10 % (D7.65, D7.113); no phone figure exists (D20.30) | Five sessions (four at least) of one scene at one cap with the same settings, each from a cool start, logged with `f7 bench` or Banana Native's pace lines | The phone, cool starts, several days | Under 3 % where the scene holds its cap at status 0, more where heat sets the clock [inferred]: inside one run, 60 s medians spread 0.1–1.2 % at status 0 with every cap at its top and 5–8 % at status 3 (D20.24) | L7.51, L7.41, D7.113: whether any A/B difference under one cap step can be claimed, and how many runs an arm needs |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

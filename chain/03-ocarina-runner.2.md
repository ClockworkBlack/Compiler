# Link 3, page 2: Ocarina of Time (Switch 2): which runner?, continued

Page 2 of [link 3](03-ocarina-runner.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 3's numbering (`python3 kit/f7.py chain next 3` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D3.24 | Anka Native on Turnip, on its author's POCO F8 Pro (Adreno 830): its bilinear stand-in for the game's NDSR upscaling network (`DM_VK_NDSR_STANDIN`) took a frame's GPU time from 127.4 to 92.9 ms, and Ground plants at Lowest from 78.8 to 55–56 ms (report 07's status board, from Anka's notes). | [8E] (POCO F8 Pro) | [07-closing-open-challenges-banana-anka](../research/07-closing-open-challenges-banana-anka.md), section 2 |
| D3.25 | Anka Native 0.3.0 lists shimmer and pop-in as known issues, and its SMAA blend weights are all zero; report 07 names a translator bug as the likely cause (report 07's status board, 30 Nov 2026). | [report] | [07-closing-open-challenges-banana-anka](../research/07-closing-open-challenges-banana-anka.md), section 2 |
| D3.26 | Anka Native's on-phone Prepare of Ocarina takes about 3 hours on a POCO F8 Pro by its v0.2.0 notes (report 07). Report 06's step times from the same notes (code rewrite about 3 min, shader scan about 35 min, then about 5 shaders a second over 42,346 shaders, about 141 min) add up to about 3 hours, so report 06's '2–2.5 hours' is the translation step alone. A later README figure of about an hour was not re-checked. Partly replaces D3.12: Anka's Prepare on the phone is about 3 hours in all; 2–2.5 hours is its translation step alone (report 06's own step times add up to about 3 hours). | [8E] (POCO F8 Pro); [inferred] (the sum of report 06's steps) | [07-closing-open-challenges-banana-anka](../research/07-closing-open-challenges-banana-anka.md), section 2; [06-switch-2-games-natively-alongside-windows-stack](../research/06-switch-2-games-natively-alongside-windows-stack.md), section 2.2 |
| D3.27 | A since-fixed Banana Native pacing fault slowed games near 20 fps (Orbitals 19 to 15 fps); FPS 05 reads it, not frame generation's measured pass (1.75–2.5 ms), as the likely cause of one reporter's "21–26 fps fell to a 14.7 base" on Banana 0.2.8. Refines D3.13. | [doc]; [other] | [fps/05](../research/fps/05-frame-pacing-frame-generation-upscaling.md), "What changes against the earlier reports" |
| D3.28 | Draw distance on an Adreno 840 phone: at Medium (150) a Hyrule Field walk went from 2,600 to 1,445 draws and 21.6 to 26.5 fps; at 50 the Castle Town market went from 33.4 to 24.7 ms. 50 is no slider stop (Very short is 40), so FPS 01 sets it as `DM_OOT_DRAW_DISTANCE=50` under Extra environment; Short is 80 | [other] (Adreno 840 phone) | [fps/01](../research/fps/01-action-plan.md), section 2.2 |
| D3.29 | Other figures the project quotes: Ocarina in Link's house on Qualcomm's driver 38-39 fps warm, 30-33 at thermal status 2 (phone not named); a scene of about 25,000 draws on "an Adreno 830" (game not named), 50 ms frames, 20 fps; frame generation x2 on a 60 Hz panel, Honor PNM-N49 (Adreno 840), "24.7 game frames a second … 48.4 presented" | [other]; [8E] (the 25,000-draw scene) | [fps/notes/cross-pacing-measurement](../research/fps/notes/cross-pacing-measurement.md), "Banana Native (Ocarina)" |
| D3.30 | On a POCO F7 Ultra (Swap2-Native, custom Qualcomm 891.14) Hyrule Field with the grass drawn ran 25.1–25.3 fps and Castle Town about 14.5 fps. No source shows Kokiri village, Hyrule Field or Castle Town held at 30 on an Adreno 830 with the full picture. D3.20 has this phone's GPU profile, not these rates | [8E] (POCO F7 Ultra) | [fps/03](../research/fps/03-ocarina-of-time-in-banana-native.md), section 3.2 |
| D3.31 | Report 07's market draw count (3,018 to 1,885) was taken at Draw distance 50; the menu's Medium is 150 and barely changes the Castle Town market, though it cuts work in Hyrule Field | [other] | [fps/03](../research/fps/03-ocarina-of-time-in-banana-native.md), "What changes against the earlier reports" |
| D3.32 | The "21–26 fps fell to 14.7 with frame generation" is one reporter's log medians on Banana 0.2.8 (Xiaomi M154FF, Android 17, issues #97 and #98). 21–26 fps is 38–48 ms a frame, 14.7 is 68 ms: a 20–30 ms gap against a measured 2–4 ms generation cost, so it fits a stepped cause such as the ADPF throttle of D7.79, not generation's GPU time. The note's other candidate, a 15 fps frame step, does not exist (D7.81). Refines D3.13. | [other] (the Xiaomi); [inferred] (the reading) | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", rows 15–17 |
| D3.33 | Other Ocarina runners: OoT Native v0.2.0-beta.2 (21 Nov 2026) is rebased on Banana Native v0.3.43, documents no frame-generation or upscaler setting and gives 15 fps in Kokiri Forest on an AYN Thor (Turnip); DroidPlay Core's README captions "Samsung Galaxy Z Fold 8: Kokiri Forest, about 20 fps"; Anka Native 0.3.0 uses the same LSFG port and needs `Lossless.dll`. Refines D2.16. | [other] (AYN Thor; Fold 8, not the Fold 7); [doc] | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", rows 26–28 |
| D3.34 | Banana Native's device reports add a third Samsung Adreno 830 log, SM-S936U: 29.2 fps median before an abort (Banana 0.3.0); the wiki's summary is "25 to 40 fps … on Adreno 830 and 840 phones", frame generation not stated. Refines D3.19. | [8E] (Galaxy S25+) | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", row 47 |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|

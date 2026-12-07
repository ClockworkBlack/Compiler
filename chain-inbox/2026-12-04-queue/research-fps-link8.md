# research/fps, link 8: GTA V Enhanced's first test and the launcher's helper memory

> **Slice:** `research-fps-link8` · **Prefix:** `XY` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 4 of 9)

> **Folded into the chain on 6 Dec 2026:** XYD1 and XYD2 are chain D8.54, XYD3 is D8.55, XYD4 is D8.56, XYD5 is D8.57, XYD6 is D8.58, XYD7 is D17.54, XYD8 is D16.60, XYD9 is D8.59; XYL1 is L7.40, XYL2 is L8.22; XYO1 is O8.9. XYD9 is labelled [other], not [F7]: the Fold 7 row is other owners' phones. Section 3.6 staged nothing new and is cited from M23.4.

The Enhanced note's first-test protocol is older than the chain's plan for the first start (D8.24) and its floor test (D7.15, C7.6): its stage-3 pass ("no 5-minute block under 29 fps") is a 5-minute mean of rounded once-a-second readings, which hides late frames, and its fallback for a DirectX 12 error box (VKD3D 2.14.1 and 3.0.1-0) differs from ENHANCED.md's (delete `VKD3D_SHADER_MODEL=6_0`). New to the chain: the Rockstar launcher's helper processes cost about 5–6 GB on two AYN Thors, and whether they still start under GameNative's stand-in is unmeasured.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.6 Enhanced: the short test | [fps/01](../../research/fps/01-action-plan.md), section 3.6 | nothing new: the plan, its stop rules and the Steam Deck CPU figure are held | D8.24, D17.33, D8.14, D8.12, D8.20 |
| 4.2 The launcher's helper processes | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.2 | XYD1, XYD2, XYD3, XYO1 | D1.10, L1.16, D8.1 |
| First-test protocol for the owner | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "First-test protocol for the owner" | XYD4, XYD5, XYD6, XYD7, XYL1, XYL2 | D8.24, D17.25, L17.9, D17.33, D8.48, D7.15 |
| Contradictions with the earlier reports | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Contradictions with the earlier reports" | XYD8, XYD9 | D15.28, D15.37, D15.38, D15.39, D15.41, D8.48, D7.13, D7.10 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/fps/notes/gap-gtav-enhanced.md`, "First-test protocol for the owner": its DirectX 12 fallback (VKD3D 2.14.1 and 3.0.1-0) and its 5-minute-block floor pass are superseded by `kit/wine/ENHANCED.md` step 5 and FPS 07's per-minute verdict; staged as XYD4, XYD5 and XYL1.

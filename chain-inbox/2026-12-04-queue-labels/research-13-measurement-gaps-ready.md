# research/13-measurement-gaps, link 7: what report 13 changes in the earlier positions

> **Slice:** `research-13-measurement-gaps-ready` · **Prefix:** `LB` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (marked `src` or `repo`)

The section is a table of earlier positions and what report 13 puts in their place; every row rests on a fact already staged from report 13's own slices (XG, XH, XJ) or held by the chain, so no data line is new. One row draws a conclusion not yet staged: at 20 fps the runner's replay and encoder threads would each need about a full core, so they are not the light load report 12 read at 3–5 fps (LBL1).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. What this changes | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 5 | LBL1; the other rows are staged as XGD2, XGL1 (the 28–64 ms bound), XJD6, XJD8, XHL1 (Perfetto's clock sources), XHD1 (adb and `gpuclk`), XGL4 (`DM_VK_AFF_ALL=63`), XGD6 (the strict floor near 0.5 %), XGD5, XGL3 (four runs per arm) | D5.5, D11.11, D11.12, C11.5, D10.32, D7.15, C7.6 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| LBL1 | At 20 fps the replay thread's 43.0–48.1 ms of core time a frame is 0.86–0.96 of a core and the encoder's 48.2–62.9 ms is 0.96–1.26 (more than one core cannot be sustained, so the encoder bounds the scene), about two full cores together; report 12's reading that these threads use little CPU held only at the 3–5 fps of the hot session | XGD16, XGL2 | link 18 (how the runner works); link 5 (the CPU share of the heat) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

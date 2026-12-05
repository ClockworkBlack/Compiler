# Queue slice: research/12-fold7-heat-fix, link 5

Staged by the stager (`kit/f7kit/stager.py`, prompt s1) on 2026-12-04: 2 sections of the queue, read by a language model, one staged line a fact. **Every line is unchecked** until the judge has graded it ([AUDIT.md](../AUDIT.md), [judge/REPORT.md](../judge/REPORT.md)) and the owner has read it at its source. Nothing here is in the chain or `research/STATE.md`.

## Data

| ID | Data | Label | Source | Belongs to | Checked |
|---|---|---|---|---|---|
| SAD1 | At 160 MHz, 3D frame time and GPU busy time both ran from 285 to 305 ms per frame. | [F7] | [README.md](../../research/12-fold7-heat-fix/README.md), "2. What happened on 1 December" | link 5 | read in the report only |
| SAD2 | Scaled to 1,200 MHz, the log's 11 heavy windows give 28–64 ms a frame (16–36 fps), 38–47 ms if the clock reading lags one window: about 20 fps is a lead, not a result. Corrected 5 Dec: it said scaling from 160 MHz gave about 40 ms, about 20 fps, which the report withdrew | [inferred] (from the 1 Dec log's pace lines) | [README.md](../../research/12-fold7-heat-fix/README.md), "2. What happened on 1 December" | link 5 | read in the report only |
| SAD3 | — How fast the owner's Fold 7 cools after the game closes remains unmeasured. | — | [README.md](../../research/12-fold7-heat-fix/README.md), "2. What happened on 1 December" | link 5 | read in the report only |
| SAD4 | Samsung throttles while the outside temperature is 40 to 43 °C. | [report] | [README.md](../../research/12-fold7-heat-fix/README.md), "6. What not to do" | link 5 | read in the report only |
| SAD5 | On an open Galaxy Fold 8, outside temperature read 36 °C while its score halved. | [other] | [README.md](../../research/12-fold7-heat-fix/README.md), "6. What not to do" | link 5 | read in the report only |

## The sections of this slice

| Section | Lines staged |
|---|---|
| research/12-fold7-heat-fix/README.md, 2. What happened on 1 December | SAD1, SAD2, SAD3 |
| research/12-fold7-heat-fix/README.md, 6. What not to do | SAD4, SAD5 |

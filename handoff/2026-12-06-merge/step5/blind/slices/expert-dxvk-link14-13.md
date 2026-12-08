# expert/dxvk, link 14: DXVK's thread and presenter fixes, its bug taxonomy, hand-over rules, and the folder index

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dxvk-link14-13.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VQD5 | DXVK `866228a3` (24 Feb 2025, first in v2.6, "Fixes potential memory allocation issues on unified memory setups that have unique memory types for different resources") fixed memory-type selection in the allocator 2.5 introduced (`m_memTypesByPropertyFlags`, absent at v2.4.1). It is most likely the 2.5 UMA regression on Qualcomm's driver named in 2.6's notes. (Labels: [doc]; the match with the notes [inferred].) | [doc] | src | [expert/dxvk/12](../../../../../expert/dxvk/12-recipes-and-pitfalls.md), section 12 | link 14; 2.4.1-gplasync never had the bug; 2.5.x had it, which VOL3 (slice `expert-dxvk-link14-11`) avoids |

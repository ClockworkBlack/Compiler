# expert, link 12: the stack note's symptom map and pitfalls, and the conventions on anchors and writing

> **Slice:** `expert-link12-01` · **Prefix:** `JK` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (marked `src` or `repo`)

The one new fact comes from the worked example in the writing conventions: in Turnip at Mesa's pin, a draw that writes depth and flips the depth-compare direction turns LRZ off until the depth attachment is next cleared, while a draw that does not write depth only skips LRZ for itself. The example in the note leaves out that depth-write condition. The symptom map and the five pitfalls of the stack note restate sections already staged (QDD, QED lines) and add nothing; the anchor rules are method.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 9. Which file to read for a symptom | [expert/01](../../expert/01-stack-on-the-fold7.md), section 9 | nothing new: a map from symptom to note, no fact | — |
| Pitfalls | [expert/01](../../expert/01-stack-on-the-fold7.md), "Pitfalls" | nothing new: P1 staged as QDD15, P2 as QED4 and QED6, P4 as QDD1, P5 as QDD13; P3 (the phone runs fork builds of Turnip) | D12.60, L12.14 |
| 4. Anchors, and the checker | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 4 | nothing new: method only; the checker's tests are staged as QCD5 | — |
| 5. Writing for an AI reader | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 5 | JKD1 (the section's LRZ example, read at the pin); the rest is method | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JKD1 | Turnip at Mesa's pin (`d6cc2dc2e495`): when a draw's depth-compare direction differs from the last known one (greater against less), `tu6_calculate_lrz_state()` in `src/freedreno/vulkan/tu_lrz.cc` invalidates LRZ only if the draw writes depth ("Depth write + compare-op direction change"; the file's header says LRZ stays disabled until the depth attachment is cleared); a draw that does not write depth only skips LRZ for itself ("Skipping LRZ due to direction change"). Compare ops ALWAYS and NOT_EQUAL give no direction. | [doc] | src | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 5 | link 12; adds to L12.10 and O12.2 (the LRZ arm B2: Turnip can turn LRZ off by itself mid-pass, so LRZ on is not LRZ used in every pass) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- CONVENTIONS.md section 5 gives as its model sentence "LRZ is disabled for the rest of the render pass once the depth compare direction flips". At the pin that holds only for a draw that writes depth; without a depth write Turnip disables LRZ for that draw alone (`tu_lrz.cc`, `tu6_calculate_lrz_state()`), and the disable lasts until the depth attachment is cleared rather than to the pass's end.

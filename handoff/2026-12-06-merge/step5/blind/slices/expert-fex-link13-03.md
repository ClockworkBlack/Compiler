# expert/fex, link 13: FEX's decoder tail, its IR, the emitter and the pass pipeline

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VWD24 | FEX's flag pass (`DeadFlagCalculationEliminination::Run()`, `RedundantFlagCalculationElimination.cpp`) is FEX's only general dead-code pass since `cb00d9171` (19 May 2024): it walks each block backwards, removes ops with no uses and no side effects, rewrites flag writers whose flags are dead (for example `AddWithFlags` to `Add`), treats exits other than `Jump` and `CondJump` as reading every flag, and iterates over predecessors only when a block's live-in flags change. | [doc] | src | [expert/fex/03](../../../../../expert/fex/03-ir-and-passes.md), section 6.2 | link 13; where x86 flag cost goes away under FEX |

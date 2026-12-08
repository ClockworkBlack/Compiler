# expert/mesa, link 12 (queued under link 2): NIR's metadata contract and Turnip's IO lowering

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-mesa-link2.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WHD8 | `nir_opt_varyings_bulk()` requires scalar ALU and IO, 64-bit varyings already lowered and, when the consumer is a fragment shader, vertex divergence computed on the producer (the comment under "Usage" in `src/compiler/nir/nir_opt_varyings.c`). | [doc] | report | [expert/mesa/03](../../../../../expert/mesa/03-nir.md), section 10 | link 12 |

# expert/fex, link 13: how FEX decodes x86 code and chooses memory ordering, and the tail of its configuration file

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-fex-link13-02.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VVD15 | `Is64BitMode` is fixed for the process; code that switches CS between 32-bit and 64-bit segments at run time is not supported. | [doc] | report | [expert/fex/02](../../../../../expert/fex/02-frontend-and-opcode-dispatcher.md), "Invariants" | link 13 |

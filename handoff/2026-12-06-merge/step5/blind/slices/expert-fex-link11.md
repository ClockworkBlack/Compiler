# expert/fex, link 13 (indexed as link 11): FEX's 2026 vector work, SVE256 and new x86 extensions

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-fex-link11.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VTD2 | FEX added AVX-VNNI (`4b652eb91`, #5947, FEX-2610) and AVX-NE-CONVERT (`3b7daa5e8`, #6048, FEX-2611); after FEX-2611, only on main at the pin: AVX-VNNI-INT8/16 (`fa9dac95e`, #6058, with SVE dot-product paths) and AVX-IFMA (`f243eeece`, #6190, 1 Dec 2026). | [doc] | src | [expert/fex/11](../../../../../expert/fex/11-bleeding-edge-2026.md), section 3.6 | link 13; refines D13.18: these reach GameNative only with a gn rebase past FEX-2611 (L13.16) |

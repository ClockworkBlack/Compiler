# expert/fex, link 13: FEX's tree, build, configuration layers, host features and releases

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md`.

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VUL2 | Changing the FEX preset (TSO, Multiblock, x87) or updating the FEX pack between two runs starts FEX's code cache cold in the second run, so an A/B of FEX settings compares a cold cache with whatever the first run left. Run each arm twice and compare the second runs. | VUD4, VUD5, D13.53 | link 13; the method for any FEX preset A/B [inferred] |

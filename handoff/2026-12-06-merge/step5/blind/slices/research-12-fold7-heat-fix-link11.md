# research/12-fold7-heat-fix, link 11: upstream's GPU clock floor default (pull request 710)

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link11.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TLD8 | Report 12 says its stored patch was checked only this far: the four files rebuilt from v0.3.54 match upstream's byte for byte (by blob ID, per the patch header: ff12796a1, 3f1f56c6c, 44f829c49, eeab6b3d1), the patch passed `git apply --check` and `git am` on the F7 tree of 2 Dec, the build's patches 0001 to 0003 still applied after it, and pick and patch gave the same tree. The Android compile and upstream's Python checks were not run. Not re-run for this slice. | [doc] | report | [research/12-fold7-heat-fix/04-build-changes](../../../../../research/12-fold7-heat-fix/04-build-changes.md), section 1 | link 18; how far TLD7's pieces were tested |

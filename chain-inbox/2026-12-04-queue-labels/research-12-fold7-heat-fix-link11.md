# research/12-fold7-heat-fix, link 11: upstream's GPU clock floor default (pull request 710)

> **Slice:** `research-12-fold7-heat-fix-link11` · **Prefix:** `TL` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 7 of 8) (marked `src` or `repo`)

The chain already holds what the change does on this phone, its dates and its one measurement (D5.13, D18.24, D18.47); staged here are the commit itself, its exact rule and exceptions, the log lines that show it, and the reason upstream gave. The most useful find came from tracing the origin: upstream's reference says Qualcomm's system driver needs no KGSL filter, so the 1 Dec log's "added to 0" line is the expected reading, and on an Odin 3 the fixed floor did hold the system driver at 1,050 MHz. The section is the record of a proposal: the F7 build did not take the change (D5.27). The upstream measurement behind it (832 against 342 MHz) is already staged as YFD15. Not re-run here: the report's `git am` check of its stored patch.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Take upstream's GPU clock floor default (ready) | [research/12-fold7-heat-fix/04-build-changes](../../research/12-fold7-heat-fix/04-build-changes.md), section 1 | TLD1, TLD2, TLD3, TLD4, TLD5, TLD6, TLD7, TLD8, TLL1, TLL2 | D5.13, D5.26, D5.27, D11.19, D11.50, L11.11, D18.23, D18.24, D18.46, D18.47 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TLD8 | Report 12 says its stored patch was checked only this far: the four files rebuilt from v0.3.54 match upstream's byte for byte (by blob ID, per the patch header: ff12796a1, 3f1f56c6c, 44f829c49, eeab6b3d1), the patch passed `git apply --check` and `git am` on the F7 tree of 2 Dec, the build's patches 0001 to 0003 still applied after it, and pick and patch gave the same tree. The Android compile and upstream's Python checks were not run. Not re-run for this slice. | [doc] | report | [research/12-fold7-heat-fix/04-build-changes](../../research/12-fold7-heat-fix/04-build-changes.md), section 1 | link 18; how far TLD7's pieces were tested |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TLL1 | The stored patch was checked on a tree with the build's patches 0001 to 0003 only. The F7 build's own patch 0005 (builds 3 and 4) has since rewritten `floor_mode`, which is a context line of the stored patch's third hunk, and gives the floor a default of its own. Taking pull request 710 on top of today's F7 tree would therefore need a rebase and a decision on how `floor_def`'s 0 and the frame-following default combine, which is D18.47's reason for leaving it out [inferred]. | TLD2, TLD7, TLD8, D18.46, D18.47, D5.27 | link 18 (B18.8) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The section is headed "(ready)" and tells the build to take the pick line or the patch. The same file's "State on 2 December" table, `banana-f7/README.md` and the chain (D5.27, B18.8) say neither was used: F7 builds 3 and 4 make the floor follow the frame with the build's own patch 0005. The section stands as the record of a proposal, and its "The log then shows" lines describe a build with the commit, not the phone's logs of 3 and 4 Dec (those read `the floor follows the frame` on line 147 and `KGSL 0 % (0)` only at the title screen: staged as XUD1, QAD10, QAD23).

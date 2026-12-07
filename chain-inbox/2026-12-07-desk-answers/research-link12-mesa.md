# Mesa at the pin, link 12: the 24 Nov A830 private-memory fix and the size field, answered at the source

> **Slice:** `research-link12-mesa` · **Prefix:** `MV` · **Sections:** 1 · **Prepared:** 7 Dec 2026, by the lead from the V66 fold agent's read of Mesa at the pin `d6cc2dc` (7 Dec 2026), which answered the staged open item KCO1 · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 1) (marked `src` or `repo`)

Mesa's 24 Nov A830 private-memory fix doubles only the per-wave size; the per-fiber size still goes, rounded up to a power of two, into an 8-bit field in 512-byte units, which cannot hold 128 KiB. The read did not trace whether a size over 64 KiB is caught before the field.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Open items | [research-link11-01](../2026-12-04-queue-labels/research-link11-01.md), "Open items" (KCO1) | MVD1 | D12.11, D12.389, C3.5 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

None.

## Open items

None.

## Corrections found

None.

# research/gamenative, link 16: the folder's index, what it changed, next steps and two source lists

> **Slice:** `research-gamenative-link16-01` · **Prefix:** `NB` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (marked `src` or `repo`)

The one new fact: GameNative's download list gained Turnip Gen8 V38, Turnip v27.0.0-R1, DXVK 3.1.1 and VKD3D 3.1 in one manifest change dated 4 Nov 2026 (commit `7db6dde`, #2343), read in the manifest before and after that commit. Everything else in these five sections is held: V30 as the Adreno 83x default in 1.4.0 to the 1.4.2 prerelease (D17.1, D12.68), the 1280x960 screen rule (D17.25, L17.9), the tag's moves and the patch checks (D16.35, D16.46, D16.49), the Proton tags (D13.10), the FEX defaults (D16.7) and the Fold 7 statistics window (D7.13; staged as YMD8). The "Reports" table and "Next steps" are an index and a plan.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Reports | [gamenative/README](../../research/gamenative/README.md), "Reports" | nothing new: an index of the folder's eight reports | — |
| What this changes in the earlier reports | [gamenative/README](../../research/gamenative/README.md), "What this changes in the earlier reports" | NBD1; the V30 default, gn-13 and the 1280x960 rule are held | D17.1, D12.68, D16.7, D17.25, L17.9, D17.5 |
| Next steps | [gamenative/README](../../research/gamenative/README.md), "Next steps" | nothing new: a plan; the run-file reader rests on C16.6 and O16.4, the workflow commit on D16.49 | C16.6, O16.4, D16.49 |
| Checked by running something | [gamenative/sources](../../research/gamenative/sources.md), "Checked by running something" | nothing new: the patch checks, the tag's three commits and the 42 commits are held; the worklist line is method | D16.35, D16.46, D16.49, D16.2 |
| GameNative's other repositories and site | [gamenative/sources](../../research/gamenative/sources.md), "GameNative's other repositories and site" | nothing new: a source list; the 11.0-3 tags, the gn steps and the 180-day window are held or staged (YMD8) | D13.10, D16.7, D7.13 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NBD1 | GameNative's download list (`manifest.json`) gained Turnip Gen8 V38, Turnip v27.0.0-R1, DXVK `3.1.1-0` and VKD3D `3.1-gn1-0` in commit `7db6dde` (#2343), whose manifest is dated `2026-11-04` (its parent's `2026-10-13`, without them); the manifest at tag v1.4.0 lists V38, at v1.3.0 it does not (raw files of utkarshdalal/GameNative at `7db6dde`, its parent, v1.4.0 and v1.3.0, read 5 Dec 2026). | [doc] | src | [gamenative/README](../../research/gamenative/README.md), "What this changes in the earlier reports" | link 16; adds the date to D16.2 (V38 offered from v1.4.0) and D17.5 (V38 by #2343) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

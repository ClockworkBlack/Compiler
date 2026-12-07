# kit/wine, link 13: how the DirectX 12 probe is built and published

> **Slice:** `kit-wine-link13` · **Prefix:** `NX` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 3 of 3) (marked `src` or `repo`)

The chain holds the probe's results and its planned rebuild (D8.23, D8.27, B15.1) but not where the program comes from. All three lines were re-read in the build workflow and the probe's source: it is built by CI on every push under `kit/wine`, with the same LLVM MinGW as the Wine build, and is never stored in the repository.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Get it | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "Get it" | NXD1 | — |
| How it is built | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "How it is built" | NXD2, NXD3 | D4.23 (Wine's LGPL 2.1+) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

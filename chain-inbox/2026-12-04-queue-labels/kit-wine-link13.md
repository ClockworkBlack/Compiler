# kit/wine, link 13: how the DirectX 12 probe is built and published

> **Slice:** `kit-wine-link13` · **Prefix:** `NX` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines (marked `src` or `repo`)

The chain holds the probe's results and its planned rebuild (D8.23, D8.27, B15.1) but not where the program comes from. All three lines were re-read in the build workflow and the probe's source: it is built by CI on every push under `kit/wine`, with the same LLVM MinGW as the Wine build, and is never stored in the repository.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Get it | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "Get it" | NXD1 | — |
| How it is built | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "How it is built" | NXD2, NXD3 | D4.23 (Wine's LGPL 2.1+) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NXD1 | The workflow *F7 proton-wine build* (`.github/workflows/f7-proton-wine.yml`) builds the DirectX 12 probe on every push that changes `kit/wine/**` or the workflow itself, as the artifact `f7d3d12probe` (`f7d3d12probe.exe`, the README and `SHA256SUMS`); a manual Wine build that publishes a prerelease also attaches `f7d3d12probe.exe` to it. The program is not stored in the repository. Re-read in the workflow (its header, the `d3d12probe` and `release` jobs) | [doc] | repo | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "Get it" | link 13; adds to D8.25 (the F7 Wine packages) |
| NXD2 | `f7d3d12probe.c` is plain C against `windows.h` only, calling DXGI and Direct3D 12 through each interface's method order, so it needs no Windows SDK; CI compiles it with bylaws' LLVM MinGW 20250920 (UCRT), the Wine build's toolchain: `x86_64-w64-mingw32-clang -O2 -Wall -Wextra -Werror ... -municode -mwindows -static`, linked with `user32`, an x86-64 program. Re-read in the workflow's `d3d12probe` job and the source's header | [doc] | repo | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "How it is built" | link 13; adds to B15.1 (a rebuilt probe uses the same job) |
| NXD3 | The probe is the kit's own code, licensed LGPL 2.1 or later like Wine (the source file's header) | [doc] | repo | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "How it is built" | link 4; adds to D4.23 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

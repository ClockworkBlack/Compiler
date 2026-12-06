# expert, link 4: how the expert notes stay correct, and the four projects' licences

> **Slice:** `expert-link4` · **Prefix:** `JN` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (marked `src` or `repo`)

The one new fact is Mesa's licence, read in Mesa's own `docs/license.rst` at the pin: the core library and most code are MIT, with other licences on some files. FEX's MIT and Dolphin's GPL 2.0 or later are in the chain (D4.23), DXVK's zlib/libpng licence is staged (VAD1), and the pins and the changelog rule are staged as method (QCD1, QCD6).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How it stays correct | [expert/README](../../expert/README.md), "How it stays correct" | JND1; DXVK's licence staged as VAD1; the pins and the changelog as QCD1, QCD6 | D4.23 (FEX MIT, Dolphin GPL-2.0-or-later) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JND1 | Mesa at the pin (`d6cc2dc2e495`), `docs/license.rst`: the core Mesa library is under the MIT licence and most of Mesa's code is MIT, but "individual files may have their own licenses"; all the licences used are in the tree's `licenses/` folder (Apache-2.0, BSL-1.0, GPL-1.0-or-later, GPL-2.0-only, MIT, SGI-B-2.0 and exceptions). Turnip's files carry their own SPDX line (`tu_lrz.cc`: MIT). | [doc] | src | [expert/README](../../expert/README.md), "How it stays correct" | link 4; adds to D4.23, which lists the licences of GameNative, Dolphin, Wine and FEX but not Mesa's (a shipped Turnip build keeps Mesa's notices) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

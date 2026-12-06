# expert/dolphin, link 4: Dolphin's licences and file headers

> **Slice:** `expert-dolphin-link4` · **Prefix:** `QI` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 5 data lines (src)

> **Folded into the chain on 6 Dec 2026:** QID1 and QID2 are chain D23.41, QID3, QID4 and QID5 are D23.42; QIL1 is L23.13. QID5's remark that `Externals/libadrenotools` has no line in `Externals/licenses.md` is not in the section and was not folded (M23.6).

Dolphin's licence as its tree states it at the pin (`44f6a703cbf2`), for link 4's licence lines. D4.23 already holds "Dolphin GPL-2.0-or-later"; the new facts are which other licences sit under `Source/` and that `LICENSES/` lacks the MPL-2.0 and Apache-2.0 texts that some of those files name.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 10. Licences and file headers | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 10 | QID1–QID5 | D4.23 (Dolphin GPL-2.0-or-later) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QID1 | Dolphin is GPL-2.0-or-later ("version 2 or later (GPLv2+)", `Readme.md`); its own files open with `// Copyright <year> Dolphin Emulator Project` and `// SPDX-License-Identifier: GPL-2.0-or-later` | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 10 | link 4: held as D4.23; adds the header form a patch for an F7 Dolphin build must keep |
| QID2 | At the pin 2,357 files under `Source/` carry `SPDX-License-Identifier: GPL-2.0-or-later`; others carry `MIT` (49), `CC0-1.0` (13), `MPL-2.0` (5), `BSD-3-Clause` (3) and `Apache-2.0` (2) | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 10 | link 4: a redistributed Dolphin APK carries more than one licence |
| QID3 | Dolphin's `LICENSES/` holds only `BSD-3-Clause.txt`, `CC0-1.0.txt`, `GPL-2.0-or-later.txt` and `MIT.txt`: no MPL-2.0 or Apache-2.0 text, though files under `Source/` name both | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 10 | link 4: whoever publishes a Dolphin build adds those two texts themselves [inferred] |
| QID4 | `Tools/update-license-headers.sh` is stale: it writes the old three-line header ("Licensed under GPLv2+", "Refer to the license.txt file included."), not the SPDX form | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 10 | link 4: copy a neighbouring file's header instead |
| QID5 | New third-party code goes into `Externals/` with its licence and a line in `Externals/licenses.md` | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), section 10 | link 4: the list is incomplete: `Externals/libadrenotools` (a git submodule, D19.35) has no line in `Externals/licenses.md` at the pin |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QIL1 | A published F7 build of Dolphin, if one is ever made, must ship GPL-2.0-or-later with its source plus the texts of the MIT, CC0, BSD-3-Clause, MPL-2.0 and Apache-2.0 files it contains, two of which are missing from Dolphin's own `LICENSES/` | QID1, QID2, QID3, D4.23 | link 4: extends C4.1's GPL duties to Dolphin |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

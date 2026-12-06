# expert/dxvk, link 4: DXVK's licence and the third-party code in its tree

> **Slice:** `expert-dxvk-link4` · **Prefix:** `VA` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines

> **Folded into the chain on 6 Dec 2026:** VAD1, VAD2 and VAD3 are chain D23.43; VAL1 is L23.14. VAD1's quotation beyond "plainly marked as such" and VAD2's remark on the BSD notice are not in the note and were left out.

Link 4's licence line (D4.23) names GameNative, Dolphin, Wine, FEX and Banana Native but not DXVK, which any DXVK package this project builds (B14.5) would carry. DXVK is zlib/libpng: a changed DXVK may be shipped if it is plainly marked as changed, and the third-party code in its tree keeps its own licences, none of them copyleft.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Licence and third-party code | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 8 | VAD1, VAD2, VAD3 | D4.23 (the other projects' licences) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VAD1 | DXVK at the pin (`736e80be`) is under the zlib/libpng licence (`LICENSE`): anyone may alter and redistribute it, but 'Altered source versions must be plainly marked as such, and must not be misrepresented as being the original software', and the notice may not be removed. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 8 | link 4; adds DXVK to D4.23: a patched DXVK package built here must say it is changed |
| VAD2 | Third-party code in DXVK's own tree: `src/util/sha1/sha1.c` (OpenBSD's SHA-1, '100% Public Domain') and `include/openvr/openvr.hpp` (Valve, a 3-clause BSD `LICENSE` beside it, which asks binary redistributions to reproduce its notice in their documentation). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 8 | link 4; adds to D4.23 |
| VAD3 | DXVK's submodules (`.gitmodules`): the MinGW DirectX headers, Khronos Vulkan-Headers and SPIRV-Headers, libdisplay-info (DXVK's branch) and dxbc-spirv, whose `LICENSE` is MIT (Philip Rebohle, 2025); each keeps its own licence file. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 8 | link 4; adds to D4.23: none of DXVK's parts is GPL, so a DXVK package does not change the licence of GameNative F7 or of the shell |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VAL1 | A DXVK .wcp built here (B14.5) may ship from this public repository's CI if it carries DXVK's `LICENSE`, the licence files of its parts, and a note that it is altered whenever a patch is applied; as a separate package loaded by GameNative it adds no copyleft duty. | VAD1, VAD2, VAD3, D4.23, B14.5 | link 4; adds to B14.5 and D4.23 |

## Open items

None.

## Corrections found

None.

# expert/dxvk, link 4: DXVK's licence and the third-party code in its tree

> **Slice:** `expert-dxvk-link4` · **Prefix:** `VA` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines (as staged: 3 of 3)

> **Folded into the chain on 6 Dec 2026:** VAD1, VAD2 and VAD3 are chain D4.48; VAL1 is L4.19. VAD1's quotation beyond "plainly marked as such" and VAD2's remark on the BSD notice are not in the note and were left out.

Link 4's licence line (D4.23) names GameNative, Dolphin, Wine, FEX and Banana Native but not DXVK, which any DXVK package this project builds (B14.5) would carry. DXVK is zlib/libpng: a changed DXVK may be shipped if it is plainly marked as changed, and the third-party code in its tree keeps its own licences, none of them copyleft.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Licence and third-party code | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 8 | VAD1, VAD2, VAD3 | D4.23 (the other projects' licences) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VAD2 | Third-party code in DXVK's own tree: `src/util/sha1/sha1.c` (OpenBSD's SHA-1, '100% Public Domain') and `include/openvr/openvr.hpp` (Valve, a 3-clause BSD `LICENSE` beside it, which asks binary redistributions to reproduce its notice in their documentation). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 8 | link 4; adds to D4.23 |
| VAD3 | DXVK's submodules (`.gitmodules`): the MinGW DirectX headers, Khronos Vulkan-Headers and SPIRV-Headers, libdisplay-info (DXVK's branch) and dxbc-spirv, whose `LICENSE` is MIT (Philip Rebohle, 2025); each keeps its own licence file. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 8 | link 4; adds to D4.23: none of DXVK's parts is GPL, so a DXVK package does not change the licence of GameNative F7 or of the shell |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

None.

## Corrections found

None.

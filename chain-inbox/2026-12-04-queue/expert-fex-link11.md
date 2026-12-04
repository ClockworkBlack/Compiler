# expert/fex, link 13 (indexed as link 11): FEX's 2026 vector work, SVE256 and new x86 extensions

> **Slice:** `expert-fex-link11` · **Prefix:** `VT` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 4 data lines

This section belongs to link 13 (FEX), not link 11 (the GPU), as the index guessed. It lists FEX's 2026 vector work with the release that carries each piece. The main finding: the SVE256 series serves only hosts with 256-bit SVE, and the 8 Elite has no SVE at all (D13.23), so on the phone every AVX instruction stays on 128-bit ASIMD pairs; the expert file's open question "whether the phone's cores report SVE" is already answered for the chip, if not for this phone.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.6 Vectors, SVE and new x86 extensions | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.6 | VTD1, VTD2, VTD3, VTD4 | D13.18, D13.21, D13.23 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VTD1 | FEX's SVE256 series of June to July 2026 (SSE instructions keeping the upper half of 256-bit registers, from `9d5494d9f`, #5555, first in FEX-2607; 256-bit blends `5f2455c50` and AES `17e563766`, FEX-2608) runs only on hosts with 256-bit SVE vectors. | [doc] | src | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.6 | link 13; with D13.23 (the 8 Elite lacks sve and sve2), none of it runs on the phone |
| VTD2 | FEX added AVX-VNNI (`4b652eb91`, #5947, FEX-2610) and AVX-NE-CONVERT (`3b7daa5e8`, #6048, FEX-2611); after FEX-2611, only on main at the pin: AVX-VNNI-INT8/16 (`fa9dac95e`, #6058, with SVE dot-product paths) and AVX-IFMA (`f243eeece`, #6190, 1 Dec 2026). | [doc] | src | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.6 | link 13; refines D13.18: these reach GameNative only with a gn rebase past FEX-2611 (L13.16) |
| VTD3 | FEX's SHA-256 peephole (`524a37c7a`, #6077, 2 Nov 2026) is in FEX-2611; the SHA-1 one (`cfc74fe80`, #6140) and K1r0h's SHUFPS-as-PSHUFD lowering (`2498816b3`, #6169, 26 Nov 2026) are after FEX-2611, on main only. | [doc] | src | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.6 | link 13; anchors D13.21's "1.9x for heavy SHA code" in FEX-2611 to #6077, and D13.18's #6169 |
| VTD4 | FEX detects and uses the ARM FEAT_MOPS memory-copy instructions (`a17d7ce6b`, #5351; `68480f6e4`, #5356), and `c0724d904` (#5317) lets the JIT avoid spilling the flags. | [doc] | report | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.6 | link 13; whether the 8 Elite has FEAT_MOPS is unread (VTO1) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VTL1 | On the 8 Elite FEX translates every AVX instruction as 128-bit ASIMD pairs; FEX's SVE256 and SVE dot-product work cannot apply (no SVE, D13.23), so FEX releases that advertise SVE gains change nothing for GTA V on this phone. | VTD1, VTD2, D13.23 | link 13; strengthens C13.5 (no FEX change for play) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VTO1 | Whether the Fold 7's CPU reports SVE (expected not, D13.23) and FEAT_MOPS (`Features` flag `mops`) | `adb shell cat /proc/cpuinfo` | phone, adb | VTL1 for this phone, and whether FEX's MOPS path runs here |

## Corrections found

None. (The index's link 11 is corrected to link 13; the section's "whether the phone's cores report SVE at all was not read" is answered for the SM8750 by the chain's D13.23, though the Fold 7's own line stays unread.)

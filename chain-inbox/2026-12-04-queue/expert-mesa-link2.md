# expert/mesa, link 12 (queued under link 2): NIR's metadata contract and Turnip's IO lowering

> **Slice:** `expert-mesa-link2` · **Prefix:** `WH` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 3 data lines (as staged: 6 of 8)

> **Folded into the chain on 6 Dec 2026:** WHD1 is chain D12.336, WHD2 is D12.337, WHD3 and WHD4 are D12.338, WHD5 and WHD6 are D12.339, WHD7 and WHD8 are D12.340; WHL1 is L12.71. The queue's link guess 2 is wrong: the lines concern link 12.

The queue's guess of link 2 (recompiled ports) is wrong for both sections: they describe how Mesa's shader IR tracks analysis results and how Turnip lowers shader IO and links stages, so they belong to link 12 (Turnip), where the chain holds nothing on NIR yet. What matters for the phone is narrow: NIR's pass checkers (`NIR_DEBUG=progress_validation`, `invalidate_metadata` and the rest) exist only in debug builds, so a release Turnip such as GameNative's V30 cannot be asked to self-check a miscompile on the phone; and Turnip lowers UBO and SSBO access to a (descriptor index, 32-bit offset) pair and links all present stages through `nir_opt_varyings_bulk`. No contradiction with the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Metadata and progress | [expert/mesa/03](../../expert/mesa/03-nir.md), section 4 | WHD1, WHD2, WHD3, WHD4, WHL1 | — |
| 10. IO: from variables to intrinsics, and linking | [expert/mesa/03](../../expert/mesa/03-nir.md), section 10 | WHD5, WHD6, WHD7, WHD8 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WHD4 | `NIR_DEBUG` also offers `clone` and `serialize`, which re-clone or round-trip the shader after every successful pass to test those paths (`nir_debug_control` in `src/compiler/nir/nir.c`). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 4 | link 12; debug builds only, as WHD3 |
| WHD6 | Turnip's `ir3_nir_lower_io()` (`src/freedreno/ir3/ir3_nir.c`) lowers shader inputs and outputs with `nir_lower_io_lower_64bit_to_32 \| nir_lower_io_use_interpolated_input_intrinsics`, so 64-bit varyings become 32-bit pairs and fragment inputs become `load_interpolated_input` with a `nir_io_semantics` slot. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 10 | link 12 |
| WHD8 | `nir_opt_varyings_bulk()` requires scalar ALU and IO, 64-bit varyings already lowered and, when the consumer is a fragment shader, vertex divergence computed on the producer (the comment under "Usage" in `src/compiler/nir/nir_opt_varyings.c`). | [doc] | report | [expert/mesa/03](../../expert/mesa/03-nir.md), section 10 | link 12 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

None: nothing in these sections waits on the phone.

## Corrections found

None. (The queue's link guess, 2, is corrected to 12 above.)

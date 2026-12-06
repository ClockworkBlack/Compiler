# expert/mesa, link 12 (queued under link 2): NIR's metadata contract and Turnip's IO lowering

> **Slice:** `expert-mesa-link2` · **Prefix:** `WH` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 8 data lines

> **Folded into the chain on 6 Dec 2026:** WHD1 is chain D23.46, WHD2 is D23.47, WHD3 and WHD4 are D23.48, WHD5 and WHD6 are D23.49, WHD7 and WHD8 are D23.50; WHL1 is L23.16. The queue's link guess 2 is wrong: the lines concern link 12.

The queue's guess of link 2 (recompiled ports) is wrong for both sections: they describe how Mesa's shader IR tracks analysis results and how Turnip lowers shader IO and links stages, so they belong to link 12 (Turnip), where the chain holds nothing on NIR yet. What matters for the phone is narrow: NIR's pass checkers (`NIR_DEBUG=progress_validation`, `invalidate_metadata` and the rest) exist only in debug builds, so a release Turnip such as GameNative's V30 cannot be asked to self-check a miscompile on the phone; and Turnip lowers UBO and SSBO access to a (descriptor index, 32-bit offset) pair and links all present stages through `nir_opt_varyings_bulk`. No contradiction with the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Metadata and progress | [expert/mesa/03](../../expert/mesa/03-nir.md), section 4 | WHD1, WHD2, WHD3, WHD4, WHL1 | — |
| 10. IO: from variables to intrinsics, and linking | [expert/mesa/03](../../expert/mesa/03-nir.md), section 10 | WHD5, WHD6, WHD7, WHD8 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WHD1 | In Mesa's NIR (pin `d6cc2dc2e4`, 3 Dec 2026) each function impl carries `valid_metadata`, a mask of `nir_metadata` bits (`src/compiler/nir/nir.h`): block index 0x1, dominance 0x2, live defs 0x4, not-properly-reset 0x8 (a debug marker), loop analysis 0x10, instruction index 0x20, divergence 0x40, dominance LCA 0x80. A pass reports with `nir_progress(progress, impl, preserved)`, which keeps everything without progress and only `preserved` with it; `nir_metadata_preserve()` was removed in `593308a6856` (Feb 2025). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 4 | link 12; the contract a private Turnip shader-compiler patch must keep |
| WHD2 | NIR's `nir_divergence_analysis()` calls `nir_metadata_require(impl, nir_metadata_divergence)` and does nothing while the bit is still set, so a pass that wrongly preserves divergence makes every later user read stale `divergent` bits; `nir_custom_divergence_analysis()` always recomputes and then clears the bit. | [doc] | report | [expert/mesa/03](../../expert/mesa/03-nir.md), section 4 | link 12; a miscompile class (wave-uniformity wrong) that shows as wrong rendering, not a crash |
| WHD3 | NIR's checks for passes that misreport (`NIR_DEBUG=progress_validation`, which aborts with "NIR changed but no progress reported"; `NIR_DEBUG=invalidate_metadata`; metadata re-validation in `nir_validate_shader()`; the not-properly-reset marker set by `NIR_PASS`) exist only in debug builds: `nir_debug` and its option table are compiled under `#ifndef NDEBUG` and `NIR_DEBUG(flag)` is `false` otherwise (`src/compiler/nir/nir.c`, `nir.h`). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 4 | link 12; a release Turnip (GameNative's V30) ignores `NIR_DEBUG`; these checks need a debug build of the same commit |
| WHD4 | `NIR_DEBUG` also offers `clone` and `serialize`, which re-clone or round-trip the shader after every successful pass to test those paths (`nir_debug_control` in `src/compiler/nir/nir.c`). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 4 | link 12; debug builds only, as WHD3 |
| WHD5 | Turnip's `tu_lower_nir()` (`src/freedreno/vulkan/tu_shader.cc`) lowers memory access with `nir_lower_explicit_io`: push constants to `32bit_offset`, UBO and SSBO to `vec2_index_32bit_offset`, global memory to `64bit_global_32bit_offset` (after converting from `64bit_global`), compute shared memory to `32bit_offset`; its SPIR-V options set UBO and SSBO to `vec2_index_32bit_offset`, physical SSBO and global to `64bit_global`, push constants to `logical`. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 10 | link 12; how DXVK's and VKD3D-Proton's descriptor and buffer-address accesses reach Adreno code under Turnip |
| WHD6 | Turnip's `ir3_nir_lower_io()` (`src/freedreno/ir3/ir3_nir.c`) lowers shader inputs and outputs with `nir_lower_io_lower_64bit_to_32 \| nir_lower_io_use_interpolated_input_intrinsics`, so 64-bit varyings become 32-bit pairs and fragment inputs become `load_interpolated_input` with a `nir_io_semantics` slot. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 10 | link 12 |
| WHD7 | Turnip's `tu_link_shaders()` calls `nir_opt_varyings_bulk(shaders, n, true, UINT32_MAX, UINT32_MAX, …)` on all present stages: it scalarises varyings, optimises each producer–consumer pair forward then backward (constants forward, dead outputs removed backward), re-vectorises IO and recomputes IO bases; for a single shader it does not recompute bases, so Turnip calls `nir_recompute_io_bases` itself. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 10 | link 12; cross-stage optimisation happens only when stages are linked together, which separately compiled pipeline libraries limit [inferred] |
| WHD8 | `nir_opt_varyings_bulk()` requires scalar ALU and IO, 64-bit varyings already lowered and, when the consumer is a fragment shader, vertex divergence computed on the producer (the comment under "Usage" in `src/compiler/nir/nir_opt_varyings.c`). | [doc] | report | [expert/mesa/03](../../expert/mesa/03-nir.md), section 10 | link 12 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WHL1 | A suspected Turnip shader miscompile in a game on the phone cannot be cornered with `NIR_DEBUG` in GameNative's release driver; it needs the shader captured and replayed off the phone on a debug build of the same Mesa commit, where progress and metadata validation run [inferred]. | WHD3, WHD2 | link 12; a constraint on any driver A/B diagnosis after C12.3 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

None: nothing in these sections waits on the phone.

## Corrections found

None. (The queue's link guess, 2, is corrected to 12 above.)

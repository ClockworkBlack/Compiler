# expert/mesa, link 12: NIR, the shader IR Turnip compiles through, and what a release Turnip leaves out

> **Slice:** `expert-mesa-link12-03` · **Prefix:** `WM` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 11 of 12 data lines (as staged: 16 of 17)

These sections describe NIR, the shader IR between SPIR-V and ir3 in every Turnip build, at Mesa's pin `d6cc2dc2e495` (3 Dec 2026). The finding that matters most for GTA V Enhanced: Turnip advertises fp32 denormal preservation only to vkd3d (a drirc engine entry since 14 Nov 2025) and then compiles any shader that asks for it through software floating point, and every shader with 64-bit floats through soft fp64; whether VKD3D-Proton 3.1 asks for it in GTA V's shaders is unknown. Also: a release Turnip, as phone packages are, compiles out all of NIR's validation and its `NIR_DEBUG` and `NIR_SKIP` switches, while `TU_DEBUG=nir` still prints shaders.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How to check | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), "How to check" | nothing new: shell commands that refresh the prefix and trailer counts of WLD12 and WLD16 (slice `expert-mesa-link12-02`) | — |
| In flux at the pin | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), "In flux at the pin" | WMD1 | — |
| Terms | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), "Terms" | nothing new: definitions (MR, Marge, trailer, nomination, the blob, drirc, fossil-db) used by slice `expert-mesa-link12-02` | — |
| Not covered | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), "Not covered" | nothing new: GitLab roles, review seen only on GitLab, the fossil-db tool; no fact for the phone | — |
| 1. The model in one screen | [expert/mesa/03](../../expert/mesa/03-nir.md), section 1 | WMD2, WMD3 | — |
| 2. Map | [expert/mesa/03](../../expert/mesa/03-nir.md), section 2 | nothing new: a file map of `src/compiler/nir/` | — |
| 3. The data model at the pin | [expert/mesa/03](../../expert/mesa/03-nir.md), section 3 | WMD4, WMD5, WMD6 | — |
| 5. Writing a pass | [expert/mesa/03](../../expert/mesa/03-nir.md), section 5 | WMD7 | — |
| 6. Running passes: the macros and the debug switches | [expert/mesa/03](../../expert/mesa/03-nir.md), section 6 | WMD8 | — |
| 7. Algebraic rules | [expert/mesa/03](../../expert/mesa/03-nir.md), section 7 | WMD9, WMD10 | — |
| 8. The compiler options: what a backend asks for | [expert/mesa/03](../../expert/mesa/03-nir.md), section 8 | WMD11 | — |
| 9. The optimisation loop | [expert/mesa/03](../../expert/mesa/03-nir.md), section 9 | WMD12 | — |
| 11. SPIR-V to NIR, and what runs right after | [expert/mesa/03](../../expert/mesa/03-nir.md), section 11 | WMD13, WMD14 | — |
| 12. Serialisation and caches | [expert/mesa/03](../../expert/mesa/03-nir.md), section 12 | WMD15 | — |
| 13. Unit tests | [expert/mesa/03](../../expert/mesa/03-nir.md), section 13 | WMD16 | — |
| Invariants | [expert/mesa/03](../../expert/mesa/03-nir.md), "Invariants" | nothing new: rules for pass writers (I1–I7); their only consequence on a phone, that release builds check none of them, is WMD3 | — |
| Pitfalls | [expert/mesa/03](../../expert/mesa/03-nir.md), "Pitfalls" | nothing new: P10 is WMD3, P11 is WMD4–WMD6; P1–P9 are fix commits for pass writers | — |
| How to change it | [expert/mesa/03](../../expert/mesa/03-nir.md), "How to change it" | nothing new: recipes for adding a pass or an algebraic rule, with no figure that bears on the phone | — |
| How to check | [expert/mesa/03](../../expert/mesa/03-nir.md), "How to check" | WMD17 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WMD1 | Mesa's AI rules moved through 2026: `AGENTS.md` was added by `015ae9847e` (merged 16 Sep 2026) and changed in seven more commits authored up to 7 Nov; the `LLM` trailers without a model name were made required by `cd876c445d8` (merged 22 Oct). Re-read both files before preparing a Mesa commit. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), "In flux at the pin" | link 12: dates WLD5 |
| WMD2 | Turnip's shader path at Mesa's pin: `vk_pipeline_shader_stage_to_nir()` (SPIR-V to NIR plus the Vulkan runtime's clean-up), `tu_spirv_to_nir()`, `tu_lower_nir()`, `tu_link_shaders()` (`nir_opt_varyings_bulk()`), `tu_shader_create()`, then ir3's `ir3_finalize_nir()`, `ir3_nir_post_finalize()`, `ir3_nir_lower_variant()` and `ir3_context_init()`. | [doc] | report | [expert/mesa/03](../../expert/mesa/03-nir.md), section 1 | link 12: where D12.46's slow mesh-shader compile on Turnip happens |
| WMD4 | NIR's per-instruction float controls replaced the `exact` bit with `a706769a0b3` (merged 7 Jan 2026) and split it into `nir_fp_no_contract`, `nir_fp_no_reassoc` and `nir_fp_no_transform` with `a42ac8dec66` (merged 12 Apr 2026); `spirv_to_nir()` fills them from SPIR-V `FPFastMathMode` and float controls (`handle_fp_fast_math()`, `src/compiler/spirv/vtn_alu.c`). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 3 | link 12: V30's base (Mesa main of 25 Apr 2026, D12.60) has both changes [inferred, by date] |
| WMD5 | NIR's multiply-add opcodes changed in Apr–May 2026: the old `ffma` was renamed `ffma_old` and removed by `e9c1cce35ff` (merged 19 May 2026, after V30's base of 25 Apr); there are now `fmad` (unfused), `ffma` (strictly fused) and `ffma_weak` (either; GLSL `fma`). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 3 | link 12: patches written for older Mesa change meaning on a newer base (WML1) |
| WMD6 | `nir_def::parent_instr` was removed by `b241b26d119` (merged 12 Nov 2025), `nir_src_parent_instr` renamed `nir_src_use_instr` in May 2026, and `nir_metadata_preserve()` removed by `593308a6856` (merged 26 Feb 2025): NIR code written before these does not compile on Mesa main at the pin. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 3 | link 12: why community patch stacks (D12.63, D12.64, D12.15) need porting to each new Mesa base |
| WMD7 | A NIR builder starts with `fp_math_ctrl = nir_fp_fast_math` (`nir_builder_create()`, `src/compiler/nir/nir_builder.c`), so a lowering that replaces a float instruction drops its NaN, Inf and signed-zero guarantees unless it copies the original's flags first (fixed in `nir_lower_frexp.c` by `15eadc12533`). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 5 | link 12: a source of float differences between Mesa bases, not tied to the A830 |
| WMD8 | `NIR_DEBUG` (debug builds only) takes `clone`, `serialize`, `novalidate`, `extended_validation` ("can be very slow"), `progress_validation`, `invalidate_metadata`, `print` and per-stage `print_vs`, `print_fs` and others; `NIR_SKIP` names passes to skip (read once, `os_get_option("NIR_SKIP")` in `nir.h`). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 6 | link 12: tools for a debug Turnip only (WMD3) |
| WMD9 | ir3 has an unfused multiply-add only: `ir3_base_options` (`src/freedreno/ir3/ir3_compiler.c`) sets `float_mul_add16`, `float_mul_add32` and `float_mul_add64` to `has_fmad` plus `fuse`, never `has_ffma`, and `emit_alu()` in `ir3_compiler_nir.c` handles `nir_op_fmad` ("at least on a6xx+ mad is unfused") and not `nir_op_ffma`; `ir3_compiler_create()` changes none of them for gen 8. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 7 | link 12: on the A830 under Turnip a shader's `fma` runs as an unfused multiply then add |
| WMD10 | `nir_opt_fp_math_ctrl` (`7c217e540cb`, merged 7 Mar 2026) strips signed-zero, Inf and NaN preserve bits that range analysis proves useless; its comment names DXVK, which "spam[s] float control restriction flags on all ALU instructions". ir3 runs it right before `nir_opt_algebraic` in every iteration of `ir3_optimize_loop()`. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 7 | link 12 and link 14: a DXVK-specific shader optimisation; V30's base of 25 Apr 2026 has it [inferred, by date] |
| WMD12 | ir3's optimisation loop (`ir3_optimize_loop()`, `src/freedreno/ir3/ir3_nir.c`) runs to a fixed point and is called from `tu_spirv_to_nir()`, from the link step inside `nir_opt_varyings_bulk()`, after soft-float lowering, and from ir3's finalize, post-finalize and per-variant steps; `GCM=1` or `GCM=2` adds global code motion (`debug_get_num_option("GCM", 0)`). | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 9 | link 12: one shader passes through the loop several times, part of Turnip's compile cost (D12.46) [inferred] |
| WMD13 | Turnip's SPIR-V options (`tu_spirv_options`, `src/freedreno/vulkan/tu_shader.cc`): `mediump_16bit_alu = true`, `min_ubo_alignment = 64`, `min_ssbo_alignment = 4`. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 11 | link 12: 16-bit ALU for mediump values on the A830 |
| WMD16 | NIR's unit tests are one gtest binary, `nir_tests` (suites `compiler` and `nir`, timeout 120 s, `src/compiler/nir/meson.build`), plus the Python test `nir_algebraic_parser`; `meson test -C <build> --suite nir` runs both. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), section 13 | link 12: the `meson test` gate of WLD18 for a NIR change |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WML1 | A community Turnip's patch stack is tied to its Mesa base: NIR's renames of Nov 2025 to May 2026 (parent pointer, float controls, multiply-add opcodes) break or change older patches, so a builder who moves a stack such as the gen8 one or airidosas252's to a newer base must port it, and a build's base date matters as much as its patch list. | WMD4, WMD5, WMD6, D12.63, D12.64, D12.15 | link 12: supports L12.6's dating of builds by base |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.

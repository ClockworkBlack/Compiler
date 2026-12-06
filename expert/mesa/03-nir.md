# NIR: the shared shader IR, its passes and how Turnip drives it

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you write or review a NIR pass (in `src/compiler/nir/` or in ir3/Turnip); a shader miscompiles and you need to know which NIR step to suspect; a pass "makes no progress" or a later pass sees stale divergence or loop data; you add an algebraic rule; you touch Turnip's SPIR-V → NIR → ir3 path.
> **Read first:** nothing. Turnip's side of the shader path is in [06, section 9](06-turnip-command-stream-and-state.md#9-shaders-from-the-driver-side); ir3's passes in order are in [09, section 3](09-ir3-compiler.md#3-the-pipeline-in-the-order-it-runs); debug switches in [11](11-debugging-and-testing.md).
> **Covers:** `src/compiler/nir/` (`nir.h`, `nir.c`, `nir_builder.h`, `nir_builder.c`, `nir_metadata.c`, `nir_validate.c`, `nir_algebraic.py`, `nir_opt_algebraic.py`, `nir_search.c`, `nir_opcodes.py`, `nir_intrinsics.py`, `nir_shader_compiler_options.h`, `nir_divergence_analysis.c`, `nir_opt_varyings.c`, `nir_serialize.c`, `nir_opt_fp_math_ctrl.c`, `meson.build`, `src/compiler/nir/tests/`), `src/compiler/spirv/vtn_alu.c`, `src/vulkan/runtime/vk_nir.c`, `src/freedreno/ir3/ir3_compiler.c`, `src/freedreno/ir3/ir3_nir.c`, `src/freedreno/ir3/ir3_context.c`, `src/freedreno/vulkan/tu_shader.cc`, `docs/nir/`.

## 1. The model in one screen

```
nir_shader ── options (driver's nir_shader_compiler_options, static, not serialised)
  ├─ variables (globals: inputs, outputs, uniforms, ...)        nir_variable
  └─ functions ── nir_function ── impl ── nir_function_impl
                                          ├─ body: tree of nir_cf_node
                                          │     block │ if (then/else lists) │ loop (body, continue_list)
                                          ├─ end_block, locals, ssa_alloc
                                          └─ valid_metadata (what analyses are still true)
nir_block ── instr_list of nir_instr: alu, deref, call, tex, intrinsic, load_const, jump, undef, phi, cmat_call
nir_def   ── the value an instruction produces; uses = list of nir_src (in instructions or in an if's condition)
```

- **SSA everywhere.** Every value is a `nir_def` with 1 to 16 components of 1, 8, 16, 32 or 64 bits. Phis sit only at the top of a block. Local arrays that cannot become SSA turn into "registers": `decl_reg`/`load_reg`/`store_reg` intrinsics (`nir_intrinsics.py`), which ir3 creates late with `nir_lower_locals_to_regs`.
- **Structured control flow.** A shader from SPIR-V is a tree of blocks, ifs and loops; there is no goto. Each impl has `structured` set unless a pass made it unstructured.
- **A pass** is a C function `bool pass(nir_shader *, ...)` that returns progress and, per impl, says which metadata it kept through `nir_progress()`. It is run through `NIR_PASS`, which in a debug build validates the shader after every pass that made progress.
- **Algebraic rules** are Python tuples in `nir_opt_algebraic.py` compiled to a matching automaton in C at build time.
- **Turnip's order:** `vk_pipeline_shader_stage_to_nir()` (SPIR-V → NIR plus the runtime's clean-up) → `tu_spirv_to_nir()` → `tu_lower_nir()` → `tu_link_shaders()` (`nir_opt_varyings_bulk()`) → `tu_shader_create()` → ir3's `ir3_finalize_nir()`, `ir3_nir_post_finalize()`, `ir3_nir_lower_variant()` and `ir3_context_init()`, all in `src/freedreno/`.
- **Release builds** (`NDEBUG`) compile out validation, `NIR_DEBUG` and `NIR_SKIP`. A phone driver package is usually a release build [inferred], and a release build never validates its NIR.

## 2. Map

| File | What lives there | Start at |
|---|---|---|
| `src/compiler/nir/nir.h` | Every IR type, the metadata enum, `NIR_PASS`, all pass prototypes | `struct nir_shader`, `struct nir_function_impl`, `struct nir_def`, `struct nir_src`, `nir_metadata` |
| `src/compiler/nir/nir_shader_compiler_options.h` | `struct nir_shader_compiler_options`, `nir_divergence_options`, `nir_float_muladd_support`, `nir_io_options` | the struct itself |
| `src/compiler/nir/nir_builder.h`, `nir_builder.c` | `nir_builder`, cursors in use, the `nir_shader_*_pass` helpers | `nir_shader_intrinsics_pass()`, `nir_builder_instr_insert()` |
| `src/compiler/nir/nir.c` | Core create/insert/remove, `NIR_DEBUG` parsing, `nir_shader_lower_instructions()` | `nir_function_impl_lower_instructions()`, `nir_instr_free_and_dce()` |
| `src/compiler/nir/nir_metadata.c` | `nir_metadata_require()`, `nir_progress()`, `nir_metadata_invalidate()` | `nir_progress()` |
| `src/compiler/nir/nir_validate.c` | The validator, including metadata cross-checks | `nir_validate_shader()` |
| `src/compiler/nir/nir_opcodes.py`, `nir_intrinsics.py` | ALU opcode and intrinsic definitions (generate `nir_opcodes.h`, `nir_intrinsics.h`, builder helpers) | `triop("ffma"`, `intrinsic("load_reg"` |
| `src/compiler/nir/nir_algebraic.py`, `nir_opt_algebraic.py`, `nir_search.c`, `nir_search_helpers.h` | Pattern language, the rules, the matcher, the `(cond)` helpers | `class Expression`, `nir_algebraic_instr()` |
| `src/compiler/nir/nir_divergence_analysis.c`, `nir_loop_analyze.c` | Analyses behind `nir_metadata_divergence` and `nir_metadata_loop_analysis` | `nir_divergence_analysis_impl()` |
| `src/compiler/nir/nir_lower_io.c`, `nir_opt_varyings.c` | Variables → IO intrinsics; cross-stage varying optimisation | `nir_lower_io()`, `nir_opt_varyings_bulk()` |
| `src/compiler/nir/nir_serialize.c`, `nir_clone.c`, `nir_sweep.c`, `nir_print.c` | Blobs, deep copies, garbage collection of dead instructions, printing | `nir_serialize()`, `nir_shader_clone()` |
| `src/compiler/spirv/` | SPIR-V → NIR (`spirv_to_nir()`, declared in `nir_spirv.h`) | `struct spirv_to_nir_options` |
| `src/compiler/nir/tests/`, `docs/nir/unit-testing.rst` | gtest unit tests and how to write them | `nir_test.h` |

## 3. The data model at the pin

**Instructions.** `nir_instr_type` has ten kinds: `alu`, `deref`, `call`, `tex`, `intrinsic`, `load_const`, `jump`, `undef`, `phi`, `cmat_call` (`nir.h`). Each subtype embeds `struct nir_instr` first and, if it produces a value, a `nir_def def` right after it, at the same offset in every subtype.

**No `parent_instr` any more.** `nir_def` lost its back pointer in `b241b26d119` (Nov 2025, to save 8 bytes per def). `nir_def_instr()` now computes the instruction from the def's address (`nir_def_instr_nonconst()`, guarded by `static_assert`s on `offsetof(..., def)`). Consequences: a `nir_def` must live inside its instruction (never a free-standing copy), and code from before the change that reads `def->parent_instr` does not compile. Helpers built on it: `nir_def_block()`, `nir_def_instr_type()`, and per-kind `nir_def_as_alu()`, `nir_def_is_alu()`, `nir_def_as_alu_or_null()`, `nir_src_is_alu()` and their siblings (`NIR_DEFINE_DEF_AS_INSTR`).

**Uses.** `struct nir_src` holds the def and a tagged pointer `_parent`: bit 0 set means the user is an `nir_if` condition. Read it only through `nir_src_is_if()`, `nir_src_use_instr()` and `nir_src_use_if()`; `nir_src_parent_instr` was renamed to `nir_src_use_instr` in `ec59b59b97c` (May 2026) [log]. Walking uses: `nir_foreach_use()` skips if-uses, `nir_foreach_if_use()` visits only them, `nir_foreach_use_including_if()` visits both; each has a `_safe` form for loops that rewrite the use they are on.

**Divergence on the def.** `nir_def::divergent` and `nir_def::loop_invariant` are written by divergence analysis. Outside LCSSA form a use can be divergent while its def is not (a uniform value read after a divergent loop exit), so passes call `nir_src_is_divergent()`, which goes through `nir_def_is_divergent_at_use_block()`, rather than reading `src->ssa->divergent` (comment at the top of `nir_divergence_analysis.c`).

**Control flow.** `nir_block` keeps `successors[2]`, a `predecessors` array, dominance data (`imm_dom`, `dom_children`, `dom_frontier`, pre/post indices) and `live_in`/`live_out` sparse bitsets. `nir_loop` has a `body` and an optional `continue_list` (a SPIR-V continue construct, removed by `nir_lower_continue_constructs`), plus `divergent_continue`, `divergent_break` and `info` (loop analysis). Validation requires phis to be the first instructions of a block and a block to end in a jump where control flow demands it (`nir_validate.c`).

**Memory.** Instructions are allocated from the shader's `gc_ctx` (`nir_shader::gctx`). `nir_instr_remove()` unlinks an instruction but does not free it; `nir_instr_free()` frees it; `nir_sweep()` frees everything no longer reachable (ir3 calls it twice in `ir3_nir.c`). Reading a removed instruction's fields is therefore safe until the next sweep, which is what lets a `_safe` loop look at the instruction it just removed.

**Floating-point control per instruction.** `nir_alu_instr::fp_math_ctrl` replaced the single `exact` bit (`a706769a0b3`, 31 Dec 2025; split into three bits by `a42ac8dec66`, Apr 2026) [log]. Bits, from `nir_fp_math_control` in `nir.h`, each of which *restricts* when set: `nir_fp_preserve_signed_zero`, `nir_fp_preserve_inf`, `nir_fp_preserve_nan`, `nir_fp_no_contract`, `nir_fp_no_reassoc`, `nir_fp_no_transform`. `nir_fp_exact` is the three `no_*` bits together; `nir_fp_fast_math` is 0. `spirv_to_nir()` fills them from SPIR-V `FPFastMathMode` and float controls (`handle_fp_fast_math()`, `src/compiler/spirv/vtn_alu.c`). The integer flags `no_signed_wrap` and `no_unsigned_wrap` sit beside them.

**Multiply-add opcodes (Apr–May 2026).** The old `ffma` was renamed `ffma_old` (`a9b18f8607a`) and removed (`e9c1cce35ff`); there are now three (`nir_opcodes.py`): `fmad` (unfused multiply then add), `ffma` (fused, single rounding) and `ffma_weak` (may be either; GLSL's `fma`). A backend says which it has with `float_mul_add16`, `float_mul_add32` and `float_mul_add64` (`nir_float_muladd_support`: `has_ffma`, `has_fmad`, `prefers_split`, `keep_weak_ffma`, `fuse`). `nir_opt_algebraic` turns `ffma_weak` into `ffma` or into `fadd(fmul)` by those bits, and splits every `fmad` into `fadd(fmul)` so other rules can see through it; `nir_opt_algebraic_late` fuses again when `fuse` is set.

**Constants and undefs.** `nir_load_const_instr` carries the value inline; `nir_undef_instr` is an explicit undefined value (`nir_opt_undef` and `nir_lower_undef_to_zero` deal with them). Large constant arrays go to `nir_shader::constant_data` through `nir_opt_large_constants`.

## 4. Metadata and progress

`nir_function_impl::valid_metadata` is a bitmask of `nir_metadata` (`nir.h`): `block_index` (0x1), `dominance` (0x2), `live_defs` (0x4), `not_properly_reset` (0x8, a debug marker), `loop_analysis` (0x10), `instr_index` (0x20), `divergence` (0x40), dominance LCA (0x80, `nir_metadata_dominance_lca`). Aliases: `nir_metadata_control_flow` = block index + dominance + dominance LCA; `nir_metadata_all` = everything except the marker; `nir_metadata_none` = 0.

**Asking for it.** `nir_metadata_require(impl, mask, ...)` recomputes only what is not already valid. Loop analysis takes two extra variadic arguments (indirect mask and force-unroll flag) and is recomputed when they differ from last time. Divergence is computed with `shader->options->divergence_analysis_options`.

**Reporting it.** `nir_metadata_preserve()` no longer exists (`593308a6856`, Feb 2025) [log]. A pass ends each impl with `nir_progress()`:

```c src=src/compiler/nir/nir_metadata.c
bool
nir_progress(bool progress, nir_function_impl *impl, nir_metadata preserved)
{
   /* If we do not make progress, we preserve all metadata. */
   if (!progress)
      preserved = nir_metadata_all;
...
   impl->valid_metadata &= preserved;
   return progress;
}
```

Without progress it keeps everything; with progress it keeps only `preserved` (and frees liveness bitsets it drops). It asserts that dominance is not kept without block indices, and LCA not without dominance. `nir_no_progress(impl)` is the shorthand for an impl the pass did not change. A pass that changes nothing in the whole shader can call `nir_shader_preserve_all_metadata()`.

**What each kind allows** (comments on `nir_metadata`): block index and dominance survive any pass that does not touch the CFG; `instr_index` survives only removal; divergence survives only passes that add no instructions and move none across a break; loop analysis almost never survives, because trip counts depend on the arithmetic.

**`nir_divergence_analysis()` is metadata-driven** (`01f2d494d09`, 2024): it calls `nir_metadata_require(impl, nir_metadata_divergence)` and does nothing when the bit is still set. So a pass that wrongly preserves `nir_metadata_divergence` makes every later caller silently use stale `divergent` bits. `nir_custom_divergence_analysis()` (renamed from the vertex-divergence entry, `edb60c76e29`) always recomputes, ORs in the shader's options, and then *clears* `nir_metadata_divergence`, because its result is not the standard one.

**When a pass lies**, and what catches it (debug builds only):

| Lie | Caught by |
|---|---|
| Changed the IR, returned `false` | `NIR_DEBUG=progress_validation`: serialises before and after and aborts with "NIR changed but no progress reported" (`nir_validate_progress_finish()`, in `nir_serialize.c`) |
| Returned `true` but kept metadata it broke | `nir_validate_shader()` after every progressing pass recomputes block index, instr index, dominance (always), liveness, divergence and loop info that are marked valid and compares (`validate_metadata_and_ssa_dominance()`, since `b1945fd21ae`, 2024, and `6395c6d6d11`, Jan 2025) |
| Never thought about metadata | `NIR_PASS` sets `nir_metadata_not_properly_reset` before the pass and asserts it is gone after a progressing pass; `nir_progress()` clears it because `nir_metadata_all` excludes it |
| Used metadata it did not require | `NIR_DEBUG=invalidate_metadata`: `nir_metadata_invalidate()` writes garbage indices and drops everything before each pass |

## 5. Writing a pass

**The helpers** (`nir_builder.h`), all `(shader, callback, preserved, data)`: `nir_shader_instructions_pass()`, `nir_shader_intrinsics_pass()`, `nir_shader_alu_pass()`, `nir_shader_tex_pass()`, `nir_shader_phi_pass()`, and since `2f1a66d3ae5` (Jul 2026) `nir_shader_deref_pass()` [log]. Per-impl forms exist for instructions and intrinsics (`nir_function_instructions_pass()`, `nir_function_intrinsics_pass()`). Each walks every block and instruction with the `_safe` iterators, creates one builder per impl with **no cursor set**, ORs the callback's returns, and calls `nir_progress()` with your `preserved`. The callback must set `b->cursor` before it builds anything.

**The lowering helper.** `nir_shader_lower_instructions(shader, filter, lower, data)` (`nir.c`) is for "replace this instruction's value". It places the cursor after the instruction, detaches the old uses before calling `lower`, then points them at the returned def, so the replacement may use the old value itself. Return `NULL` for "no change", `NIR_LOWER_INSTR_PROGRESS` for "changed in place", `NIR_LOWER_INSTR_PROGRESS_REPLACE` for "delete this value-less instruction" (a store). When no use of the old value is left, the old instruction is removed with `nir_instr_free_and_dce()`, which also deletes its sources that became dead; if the replacement reads the old value, the old instruction stays. It preserves `nir_metadata_control_flow` unless the returned def is in a different block (the callback added control flow), and then preserves nothing.

**Builder.** `nir_builder_create(impl)` or `nir_builder_at(cursor)`. Cursors: `nir_before_instr()`, `nir_after_instr()`, `nir_before_block()`, `nir_after_block()`, `nir_before_cf_node()`, `nir_after_cf_node()`, `nir_before_impl()`, and `nir_after_block_before_jump()` for code that must precede a block's final jump. `nir_builder_instr_insert()` moves the cursor after what it inserted, so successive builder calls come out in order. Control flow: `nir_push_if()`, `nir_push_else()`, `nir_pop_if()`, then `nir_if_phi()` to merge (example: `lower_shader_clock()` in `ir3_nir.c`, which therefore passes `nir_metadata_none`).

**The builder's float flags.** `nir_builder::fp_math_ctrl` starts as `nir_fp_fast_math` (`nir_builder_create()`), and every ALU instruction the builder makes takes it (`nir_builder.c`). A lowering that replaces a float operation must copy the original's flags first, or the replacement silently drops the application's NaN, Inf and signed-zero guarantees:

```c
/* illustrative: the idiom from 15eadc12533 */
b->fp_math_ctrl = alu->fp_math_ctrl;
```

**Rewriting** (`nir.h`):

| Call | Effect |
|---|---|
| `nir_def_rewrite_uses(old, new)` | Every use of `old` now reads `new`; `old`'s instruction stays (DCE removes it) |
| `nir_def_replace(old, new)` | The above, then `nir_instr_remove_v()` on `old`'s instruction (`4a37fda8842`) |
| `nir_def_rewrite_uses_after(old, new)` | Only uses after `new`'s instruction: for code that reads `old` to build `new`. Weak with inserted control flow (comment in `nir_function_impl_lower_instructions()`) |
| `nir_src_rewrite(src, def)` | One source, use lists updated |
| `nir_instr_init_src()` | Initialise a source on a live instruction that has none yet; on an existing source it corrupts the use lists |
| `nir_instr_remove()` | Unlink; returns a cursor where the instruction was |

**Iterating while modifying.** Use `nir_foreach_block_safe()` and `nir_foreach_instr_safe()` when the callback can remove or insert instructions; the `_safe` forms fetch the next element first. Inserting *after* the current instruction in a `_safe` loop means the new instructions are not visited by that loop; inserting before means they are already behind it.

**What to preserve.** No new instructions and no CFG change: `nir_metadata_control_flow`. Rewrote instructions without new blocks: `nir_metadata_control_flow` (this is what `nir_shader_lower_instructions()` assumes). Added an if or a loop: `nir_metadata_none`. `nir_metadata_all` only for "did not change anything", which `nir_progress()` already does for you.

## 6. Running passes: the macros and the debug switches

`NIR_PASS(progress, nir, pass, ...)` (`nir.h`, inside `_PASS`), in order:

1. If `NIR_SKIP` (comma-separated pass names, read once) names the pass: print "skipping <pass>" and do nothing.
2. `NIR_DEBUG=invalidate_metadata`: `nir_metadata_invalidate()`; otherwise `NIR_DEBUG=extended_validation`: `nir_metadata_require_most()` (all metadata except divergence, and for unstructured impls also not instr index, loop analysis or liveness), so the validator can check what the pass keeps.
3. Set the `not_properly_reset` marker; take the progress-validation snapshot if asked.
4. Call the pass. On `true`: `nir_validate_shader()`, set `progress = true`, print the shader if printing is on for that stage, assert the marker was cleared. On `false`: validate only under `extended_validation`; compare snapshots under `progress_validation`.
5. `NIR_DEBUG=clone` replaces the shader with `nir_shader_clone()`; `NIR_DEBUG=serialize` round-trips it through `nir_shader_serialize_deserialize()`. Both run after every pass, progress or not, and catch state that clone or serialise forgets (`afae2eadaec`, Nov 2026, fixed `clone_tex()` losing input-attachment flags).

`NIR_PASS(_, nir, pass)` discards progress: the macro declares a local `UNUSED bool _` that the assignment lands in. `progress` is only ever set to true, so the caller must clear it.

Relatives:

- `NIR_LOOP_PASS(progress, skip, nir, pass)` skips a pass whose function pointer is in `skip` (a pointer set) because nothing has changed since it last ran; any progress clears the set. `NIR_LOOP_PASS_NOT_IDEMPOTENT` is for passes that can progress again on their own output (`nir_opt_algebraic`). Two calls of the same pass with different options count as one pass. Do not mix with plain `NIR_PASS` on one `skip`.
- `NIR_PASS_ASSERT_NO_PROGRESS(nir, pass)` (`4e834b43212`, Nov 2025) aborts if the pass makes progress; empty in release builds and under `novalidate`.
- `ir3_nir.c` has its own `OPT()`, a `NIR_PASS` that yields the progress as a value.

**`NIR_DEBUG` flags** (`nir_debug_control[]` in `nir.c`; parsed by `nir_process_debug_variable()`; `NIR_DEBUG()` is `false` under `NDEBUG`):

| Flag | Effect |
|---|---|
| `clone` | Clone and replace the shader after each pass |
| `serialize` | Serialise and deserialise after each pass |
| `novalidate` | No validation (also turns off `NIR_PASS_ASSERT_NO_PROGRESS`) |
| `extended_validation` | Validate after passes without progress too, and require most metadata before each pass so preservation is checked ("can be very slow") |
| `progress_validation` | Abort when a pass changed the shader but returned false |
| `invalidate_metadata` | Scramble all metadata before each pass; overrides `extended_validation` |
| `tgsi` | Dump NIR/TGSI on translation (Gallium only) |
| `print` | Print the shader after each pass that made progress, every stage |
| `print_vs`, `print_tcs`, `print_tes`, `print_gs`, `print_fs`, `print_cs`, `print_ts`, `print_ms`, `print_rgs`, `print_ahs`, `print_chs`, `print_mhs`, `print_is`, `print_cbs`, `print_ks` | Same, one stage |
| `print_no_inline_consts` | Do not print constant values next to their uses |
| `print_internal` | Also print shaders marked internal (`nir_builder_init_simple_shader()` marks them, and Turnip's blit and clear shaders in `tu_clear_blit.cc` are built with it) |
| `print_pass_flags` | Print non-zero `pass_flags` per instruction |
| `print_struct_decls` | Print struct member information for variables |

Printing takes `nir_print_lock` and prints nested pass names with "(finished)", so output from Turnip's compile threads does not interleave. `nir_print_shader()` and `nir_print_instr()` print on demand; Turnip prints the NIR straight out of SPIR-V with `TU_DEBUG=nir` (`tu_spirv_to_nir()`), and ir3's own dump switches are in [09](09-ir3-compiler.md#13-debugging-switches). `GCM=1` or `GCM=2` (read by `debug_get_num_option` in `ir3_optimize_loop()`) adds `nir_opt_gcm` with or without value numbering to ir3's loop.

## 7. Algebraic rules

**Where.** Rules are tuples in `src/compiler/nir/nir_opt_algebraic.py`, grouped into the passes `nir_opt_algebraic`, `nir_opt_algebraic_before_ffma`, `nir_opt_algebraic_before_lower_int64`, `nir_opt_algebraic_late`, `nir_opt_algebraic_distribute_src_mods`, `nir_opt_algebraic_integer_promotion`, `nir_opt_reassociate_matrix_mul` and `nir_opt_reassociate_for_fma`. `nir_algebraic.py` turns each list into a C table and a bottom-up automaton; `nir_search.c` matches and replaces.

**The language** (header comment of `nir_opt_algebraic.py`, parser `_opcode_re` and `class Expression` in `nir_algebraic.py`):

- A rule is `(search, replace[, condition][, TestStatus][, when(...)])`. An expression is `(op, src0, ...)`; a value is a variable name, a number or an expression.
- Variables: `a`, `#a` (constants only), `a@32` (bit size), `a(cond)` (a helper from `nir_search_helpers.h`, such as `is_used_once` or `is_only_used_as_float`), `#b(uint)` (typed constant for `when()`), and `.x` swizzles in the replacement only.
- Opcodes: `op@16` fixes a bit size; `op(cond)` attaches a helper; in the search half `~op` means the rule is not bit-exact; in the replacement `!op` marks the new instruction exact.
- Float conditions inside the parentheses: `nsz`, `ninf`, `nnan`, `contract` mean "this rule may not preserve signed zero / Inf / NaN / may fuse", and the matcher refuses instructions that carry the matching preserve or `no_contract` bit. `preserve_sz`, `preserve_nan_inf`, `preserve_nan_inf_sz` add those bits to the replacement. `vec1` to `vec4` set the replacement's width. `many-comm-expr` silences the limit of 8 commutative operations (`nir_search_max_comm_ops`).
- `~` and `contract` propagate to every sub-expression of the search pattern (`ForceFpCtrl` in `nir_algebraic.py`), and `~` excludes `nir_fp_exact`, that is, any of `nir_fp_no_contract`, `nir_fp_no_reassoc` or `nir_fp_no_transform`.
- The condition string is C over `shader`, `options` and `info`, evaluated once per pass; `when('...')` is C that also sees the search variables (`a`, its def as a_def, `b` as a typed value) and runs per component. At most one of each per rule.
- The replacement inherits the OR of the `fp_math_ctrl` bits of every instruction it matched (`state->fp_math_ctrl` in `nir_search.c`, `a879b9a5d59`), filtered by `nir_op_valid_fp_math_ctrl()`.

**Order matters.** For one instruction the generated table lists its candidate rules, and the first whose condition holds and which matches wins (`nir_algebraic_instr()`). The generated unit tests check each rule alone and cannot see order, so a rule that is only correct because an earlier one catches a case first is untested (`d6767255ce2`, written Nov, landed 1 Dec 2026, rewrote some `bfe` rules for that reason) [log].

**Rule tests.** With tests enabled, the generator also writes nir_opt_algebraic_pattern_test.cpp (split into 8 libraries in `meson.build`), which builds each rule's search and replacement and compares them with constant folding over chosen inputs. A rule the harness cannot model must say `TestStatus.UNSUPPORTED`, or the build fails ("Transform unsupported for unit testing but not marked"); `TestStatus.XFAIL` records a known failure.

**A backend's own rules: ir3's four.** `src/freedreno/ir3/meson.build` runs `ir3_nir_trig.py`, `ir3_nir_imul.py`, `ir3_nir_branch_and_or_not.py` and `ir3_nir_triop_bitwise.py` with `-p` pointing at `src/compiler/nir/`; each imports `nir_algebraic` and prints `AlgebraicPass("<name>", rules).render()`. Backend-only opcodes such as `imadsh_mix16`, `imad24_ir3` and `shrg_ir3` must exist in `nir_opcodes.py`. Where ir3 runs them, and why `ir3_nir_lower_imul` and `ir3_nir_opt_triops_bitwise` come after the last `nir_opt_algebraic`, is in [09, section 3](09-ir3-compiler.md#3-the-pipeline-in-the-order-it-runs).

```python src=src/freedreno/ir3/ir3_nir_triop_bitwise.py
triops_lowering = [
    (('ior',  ('ushr(is_only_used_by_ior)',  'a', 'b'), 'c'), ('shrg_ir3', 'a', 'b', 'c')),
    (('ior',  ('ishl(is_only_used_by_ior)',  'a', 'b'), 'c'), ('shlg_ir3', 'a', 'b', 'c')),
    (('iand', ('ushr(is_only_used_by_iand)', 'a', 'b'), 'c'), ('shrm_ir3', 'a', 'b', 'c')),
    (('iand', ('ishl(is_only_used_by_iand)', 'a', 'b'), 'c'), ('shlm_ir3', 'a', 'b', 'c')),
    (('ior',  ('iand(is_only_used_by_ior)',  'a', 'b'), 'c'), ('andg_ir3', 'a', 'b', 'c')),
]
```

**ir3 and multiply-add.** ir3 sets each of `float_mul_add16`, `float_mul_add32` and `float_mul_add64` to `nir_float_muladd_support_has_fmad` plus `nir_float_muladd_support_fuse`, and never `has_ffma` (`ir3_base_options`, `ir3_compiler.c`). `emit_alu()` in `ir3_compiler_nir.c` has a case for `nir_op_fmad` and none for `nir_op_ffma`; its comment says "at least on a6xx+ mad is unfused". So `ffma_weak` (what SPIR-V's GLSL.std.450 `Fma` becomes, `vtn_glsl450.c`) is split into `fadd(fmul)` by `nir_opt_algebraic` and fused back into `fmad` by `nir_opt_algebraic_late`. Because the plain pass splits `fmad` again, `ir3_context_init()` re-runs `nir_opt_algebraic_late` to a fixed point after the `nir_opt_algebraic` loop that follows `ir3_nir_lower_imul` (comment "would have unfused our fmads, re-fuse them"); that loop, and so the re-fuse, runs only when `ir3_nir_lower_imul` made progress (`needs_late_alg`). The "a6xx+" comment covers a8xx too: `ir3_compiler_create()` changes none of the three `float_mul_add*` fields per generation. [inferred] A pass that emits a strict `ffma` for ir3 produces an opcode ir3 cannot compile; emit `ffma_weak` or `fmad`.

**Fast-math clean-up for DXVK.** `nir_opt_fp_math_ctrl` (`7c217e540cb`, Feb 2026) removes signed-zero, Inf and NaN preserve bits that range analysis proves useless, and back-propagates "sign of zero not needed" from users such as comparisons and texture coordinates. Its comment names DXVK as the reason ("spam float control restriction flags on all ALU instructions"). ir3 runs it right before `nir_opt_algebraic` in every `ir3_optimize_loop()` iteration.

## 8. The compiler options: what a backend asks for

`nir_shader_compiler_options` (`nir_shader_compiler_options.h`) is a static struct the driver owns; `nir_shader::options` points at it and it is not serialised. ir3 starts from `ir3_base_options` and adjusts per GPU in `ir3_compiler_create()` (`ir3_compiler.c`).

| Group | ir3 sets | What it requests |
|---|---|---|
| Lowering of ALU ops the hardware lacks | `lower_fpow`, `lower_scmp`, `lower_flrp16`, `lower_flrp32`, `lower_flrp64`, `lower_ffract`, `lower_fmod`, `lower_fdiv`, `lower_isign`, `lower_ifind_msb`, `lower_ufind_msb`, `lower_mul_high`, `lower_mul_2x32_64`, `lower_hadd`, `lower_hadd64`, `lower_fisnormal`, `lower_extract_byte`, `lower_extract_word`, `lower_insert_byte`, `lower_insert_word`, `lower_bitfield_insert`, `lower_bitfield_extract` (8, 16 too), the `lower_pack_half_2x16`, snorm and unorm pack and unpack options (`lower_unpack_unorm_4x8` and its siblings), `lower_pack_split`, `lower_pack_64_4x16` | Algebraic rules and `nir_lower_alu` rewrite these into simpler ops |
| What the hardware has | `has_find_msb_rev`, `has_imul24`, `has_umul24`, `has_umul_16x16`, `has_icsel_eqz32`, `has_icsel_eqz16`, `has_fsub`, `has_isub`, `has_global_offset`; per GPU `has_iadd3` (= `has_sad`), `has_bfm` (gen 4+), `has_bit_test` (gen 6+), the dot-product `has_*dot_4x8*` (gen 6+ with `has_dp2acc`/`has_dp4acc`) | Rules may produce these opcodes |
| Multiply-add | `float_mul_add16`, `float_mul_add32`, `float_mul_add64`: `has_fmad` and `fuse`; `has_fmulz` with `lower_fmulz_with_abs_min` | Section 7. `fmulz` is "not actually supported" (source comment) but is produced and lowered to `min(abs(a), abs(b)) == 0 ? 0 : a * b` because ir3 has free `abs` on `min` |
| Scalar machine | `lower_to_scalar`, `scalarize_ddx` | Vector ALU is split; ir3 re-vectorises later into repeat groups ([09](09-ir3-compiler.md#7-scheduling-delay-slots-and-legalisation)) |
| Loops and indirects | `max_unroll_iterations = 32`, `force_indirect_unrolling_sampler`, and from gen 6 (also gen 2 and older) `force_indirect_unrolling = nir_var_all` | Unroll loops that index samplers, or anything, indirectly |
| IO and uniforms | `compact_arrays`, `lower_uniforms_to_ubo`, `per_view_unique_driver_locations`, `compact_view_index`, `io_options = nir_io_has_intrinsics` (GL and Gallium only), `support_indirect_inputs` (TCS and TES only), `support_indirect_outputs` (all stages), `max_offset_shift = ir3_nir_max_offset_shift` | How `nir_lower_io` and explicit-IO lowering shape loads and stores |
| 64-bit | `lower_int64_options` and `lower_doubles_options` set to all bits | Every 64-bit integer and double op is lowered |
| System values | `vertex_id_zero_based` (gen 3–5 only), gen 6+: `lower_device_index_to_zero`, `instance_id_includes_base_index`; `lower_base_vertex` when the driver asks; `lower_cs_local_index_to_id`, `lower_wpos_pntc`, `lower_helper_invocation` | |
| Divergence | `divergence_analysis_options = nir_divergence_uniform_load_tears` | Used by every metadata-driven divergence run |
| Other | `support_16bit_alu` (gen 5+, unless `IR3_SHADER_DEBUG=nofp16`), `lower_fquantize2f16` (gen 8+), `max_samples = 4`, `max_workgroup_count` 65535 and `max_workgroup_invocations` (gen 5+), `lower_convert_alu_types = ir3_nir_lower_convert_alu_types`, `cb_data = compiler` | |

Changing any of these changes generated code for every shader. Turnip folds its own `compiler_options` bitfield into the pipeline cache UUID ([05, section 3](05-turnip-architecture.md#3-objects-and-creating-them)), but ir3's NIR options are not hashed separately [inferred: they are fixed per build and GPU, which the build id and chip id in the UUID already cover].

## 9. The optimisation loop

ir3's loop, `ir3_optimize_loop()` in `src/freedreno/ir3/ir3_nir.c`, runs until no pass in it makes progress. Turnip calls it from `tu_spirv_to_nir()`, from `link_opts()` inside `nir_opt_varyings_bulk()`, and after soft-float lowering; ir3 calls it from `ir3_finalize_nir()`, `ir3_nir_post_finalize()` and per variant. One iteration, in order:

1. `nir_lower_vars_to_ssa` (progress ignored), `nir_lower_alu_to_scalar`, `nir_lower_phis_to_scalar`.
2. Clean-up: `nir_opt_copy_prop`, `nir_opt_deref`, `nir_opt_dce`, `nir_opt_cse`.
3. Variables: `nir_opt_find_array_copies`, `nir_opt_copy_prop_vars`, `nir_opt_dead_write_vars`, `nir_split_struct_vars`, `nir_opt_shrink_stores`, `nir_shrink_vec_array_vars`.
4. Optional `nir_opt_gcm` (`GCM` variable); `nir_opt_peephole_select` (limit 16, indirect loads and expensive ALU allowed); `nir_opt_intrinsics`; `nir_opt_phi_precision` for compute and fragment only (a GS output slot above `VARYING_SLOT_MAX` trips `nir_shader_gather_info()` asserts, source comment).
5. Algebra: `nir_opt_fp_math_ctrl`, `nir_opt_algebraic`, `nir_lower_alu`, `nir_lower_pack`, `nir_lower_bit_size` with `ir3_lower_bit_size()` (8-bit ops widened to 16), `nir_opt_constant_folding`, `nir_opt_uub`.
6. `nir_opt_offsets` (uniform offsets up to 511, shared up to 4095, buffer 0, plus `ir3_nir_max_imm_offset()`).
7. `nir_lower_flrp`, once per call.
8. Control flow: `nir_opt_dead_cf`, `nir_opt_loop` (followed by copy-prop and DCE when it progresses, so `nir_opt_if` and unrolling can act), `nir_opt_if`, `nir_opt_loop_unroll`, `nir_opt_phi_to_bool`, `nir_opt_remove_phis`, `nir_opt_undef`.

After the loop, `nir_lower_var_copies`. ir3 asserts that one more loop makes no progress partway through `ir3_nir_lower_variant()` (after `ir3_nir_lower_io_offsets`, before the load-const fix-up and the late algebraic passes), so a new pass in the loop that can oscillate with another trips that assert in debug builds.

## 10. IO: from variables to intrinsics, and linking

**Where Turnip does it.** `tu_lower_nir()` (`tu_shader.cc`) lowers memory with `nir_lower_explicit_io`: push constants to `nir_address_format_32bit_offset`; UBO and SSBO to `nir_address_format_vec2_index_32bit_offset`; global to `nir_address_format_64bit_global_32bit_offset` (after `nir_convert_address_format` from plain 64-bit); compute shared memory to 32-bit offsets after `nir_lower_vars_to_explicit_types`. Then `nir_assign_io_var_locations()` for inputs and outputs, `nir_shader_gather_xfb_info()`, `nir_lower_mem_access_bit_sizes` for push constants and UBOs (must come before `tu_lower_io()` turns them into 32-bit const-file loads), and finally `ir3_nir_lower_io()`.

**`ir3_nir_lower_io()`** (`ir3_nir.c`) calls `nir_lower_io` on shader inputs and outputs with `ir3_glsl_type_size` and the options `nir_lower_io_lower_64bit_to_32 | nir_lower_io_use_interpolated_input_intrinsics`, removes dead IO variables, adds intrinsic transform-feedback info (`nir_io_add_intrinsic_xfb_info`) when there is `xfb_info`, and sets `info.io_lowered`. After it, inputs are `load_input`/`load_interpolated_input` with a `nir_io_semantics` index, outputs are `store_output`.

**IO semantics** (`struct nir_io_semantics`, `nir.h`): `location` (7 bits), `num_slots` (6), `dual_source_blend_index`, `fb_fetch_output`, `gs_streams`, `medium_precision`, `per_view`, `high_16bits`, `high_dvec2`, `no_varying`, `no_sysval_output`, `interp_explicit_strict`, `no_validate` ("any new code that sets it will be NAK'd"), `no_signed_zero`, `clamp`. Passes after IO lowering read the slot from here, not from variables.

**Linking.** `tu_link_shaders()` collects the present stages and calls `nir_opt_varyings_bulk(shaders, n, true, UINT32_MAX, UINT32_MAX, link_opts, compiler, NULL)`. For two or more shaders, `nir_opt_varyings_bulk()` (`nir_opt_varyings.c`):

1. moves FS input loads to the entry block (`nir_opt_move_to_top`) so CSE can merge them;
2. scalarises all varyings (`nir_lower_io_to_scalar`) and runs the driver's optimise callback (ir3's loop);
3. optimises each pair from first to last stage, then back from the highest producer that changed, so constants propagate forward and dead outputs cascade backward;
4. re-vectorises IO (`nir_opt_vectorize_io`), recomputes bases (`nir_recompute_io_bases`), regathers info and xfb info.

For a single shader it only scalarises, re-vectorises and regathers; it does not recompute bases, which is why Turnip then calls `nir_recompute_io_bases` itself. The pass's own requirements (comment under "Usage"): scalar ALU and IO, 64-bit varyings already lowered, and vertex divergence computed on the producer when the consumer is a fragment shader.

## 11. SPIR-V to NIR, and what runs right after

**Entry.** `spirv_to_nir(words, count, spec, stage, entry, spirv_options, nir_options)` (`src/compiler/spirv/nir_spirv.h`). Vulkan drivers reach it through the runtime: `vk_pipeline_shader_stage_to_nir()` → `vk_spirv_to_nir()` (`src/vulkan/runtime/vk_nir.c`), which fills `spirv_options.capabilities` from the physical device's supported features and extensions (`vk_physical_device_get_spirv_capabilities()`; `spirv_to_nir()` only warns about a capability outside that set), the descriptor sizes and alignments from its properties, converts the specialisation info, and validates the result.

**Turnip's options** (`tu_spirv_options`, `tu_shader.cc`): `mediump_16bit_alu = true`; UBO and SSBO address format `vec2_index_32bit_offset`; physical SSBO and global `64bit_global`; push constants `logical`; shared `32bit_offset`; `min_ubo_alignment = 64`; `min_ssbo_alignment = 4`.

**The runtime's clean-up in `vk_spirv_to_nir()`**, in order: `nir_lower_variable_initializers` (function temporaries only), `nir_lower_returns`, `nir_inline_functions`, copy-prop, constant folding, `nir_opt_deref`; `nir_remove_non_cmat_call_entrypoints()` keeps the one entry point; FS input attachments (`vk_nir_lower_input_attachment_loads`); remaining initialisers; `nir_split_var_copies`, `nir_split_per_member_structs`; dead IO and system-value variables removed (keeping xfb outputs, `nir_vk_is_not_xfb_output`); clip/cull merge; xfb info for VS, TES and GS; `nir_propagate_invariant`.

**Then Turnip's `tu_spirv_to_nir()`**: FS `nir_lower_terminate_to_demote` (and if it changed anything, `nir_lower_halt_to_return` + `nir_lower_returns`); `info.num_ubos` and `num_ssbos` reset to 0 because ir3 counts only bindful ones; `nir_lower_global_vars_to_local`; array-copy and copy-prop passes before `nir_lower_mediump_vars` (works around older glslang); FS primitive ID as a varying; ray-query lowering; `nir_lower_system_values`, `nir_lower_is_helper_invocation`; `ir3_optimize_loop()`; a peephole select with limit 0; soft-float lowering when 32-bit denormals must be preserved, and soft fp64 when the shader uses doubles (both link in a NIR library built from SPIR-V by `tu_spirv_to_nir_library()`).

## 12. Serialisation and caches

`nir_serialize(blob, nir, strip)` and `nir_deserialize(mem_ctx, options, reader)` (`nir_serialize.c`). `strip` drops names, labels and debug info. There is no format version inside the blob: the options pointer is supplied on load, and stale blobs are kept out by the cache keys, which include the driver's build id ([05, section 3](05-turnip-architecture.md#3-objects-and-creating-them), `tu_device_get_cache_uuid()`). So a NIR change in a rebuilt driver is safe, while a hand-built cache from another build is not.

What is hashed for Turnip's pipelines (SPIR-V hash, keys, layout) is in [06, section 8](06-turnip-command-stream-and-state.md#8-pipelines-libraries-and-the-cache); the runtime's NIR cache objects (`vk_pipeline_cache_lookup_nir`) are in [04](04-vulkan-runtime.md). `NIR_DEBUG=serialize` exercises the round trip after every pass.

## 13. Unit tests

Tests are gtest, built into one `nir_tests` executable (suite `compiler`, `nir`; timeout 120 s; `src/compiler/nir/meson.build`) plus the Python test `nir_algebraic_parser`. Base class `nir_test` (`src/compiler/nir/tests/nir_test.h`); write the shader with `nir_builder`, run the pass, and compare against a printed reference with `check_nir_string()` and `NIR_REFERENCE_SHADER(...)` (`docs/nir/unit-testing.rst`). `bin/nir-test-runner.py` builds and runs the tests and can rewrite the expected strings. To add a test file, add it to the `files(...)` list of `nir_tests` in `meson.build`.

## Invariants

- **I1.** Every `nir_def` is embedded in its instruction at the common offset; `nir_def_instr()` depends on it (`nir_def_instr_nonconst()`, `nir.h`). Broken: memory corruption with no assert in release builds.
- **I2.** Every use is on its def's `uses` list exactly once. Change a source only through the helpers that maintain the lists (`nir_src_rewrite()`, `nir_instr_init_src()` on a fresh source, `nir_instr_clear_src()`, `nir_instr_move_src()`, and the `nir_def_rewrite_uses()` family); never assign `src->ssa` directly. Broken: the validator reports use-list errors; release builds rewrite the wrong users.
- **I3.** Defs dominate their uses and phis are first in their block (`validate_dominance()`, `nir_validate.c`). Broken: "SSA def does not dominate" style validation failures, or ir3 reading a register before it is written.
- **I4.** A pass's return value tells the truth, and its `preserved` mask covers only what it really kept (`nir_progress()`). Broken: later passes use stale dominance, divergence or loop info; caught only in debug builds (section 4).
- **I5.** Divergence read outside LCSSA goes through `nir_src_is_divergent()` (`nir_divergence_analysis.c`). Broken: a value used after a divergent loop exit is treated as uniform, and ir3 may place it in a shared register.
- **I6.** `nir_shader::options` is the driver's static struct for the whole shader lifetime and is not serialised (`nir_deserialize()` takes it as an argument).
- **I7.** In ir3, `ir3_nir_lower_variant()` reaches a fixed point of `ir3_optimize_loop()` before its late passes (the `assert(!ir3_optimize_loop(...))` after `ir3_nir_lower_io_offsets`). Broken: an assert in debug builds; in release, a variant that differs from what a re-run would give.

## Pitfalls

- **P1.** A lowering that builds float math with the builder's default flags drops the instruction's NaN/Inf/signed-zero guarantees. Copy `alu->fp_math_ctrl` into `b->fp_math_ctrl` first (`15eadc12533`, `nir_lower_frexp.c`; `3a815a59693` for `atan2`) [log].
- **P2.** A pass that adds instructions but preserves `nir_metadata_divergence` makes the next `nir_divergence_analysis()` a no-op. `36c632c5303` (written Sep, landed 17 Nov 2026) fixed this in `nir_opt_load_skip_helpers.c`; `0be2d71ad16` made `nir_opt_uniform_subgroup` copy the replaced value's divergence onto its replacement instead [log].
- **P3.** Progress forgotten for a change that is not "the main one": `97afff90a1d` (`nir_to_lcssa.c`, Jul 2026) did not report progress for derefs it rewrote without a phi. `NIR_DEBUG=progress_validation` finds these [log].
- **P4.** Reassociation ignored exactness inside the chain: `0c49738211f` (`nir_opt_reassociate.c`, Apr 2026) [log]. Any pass that rebuilds a chain of float ops must OR the flags of every instruction it consumes.
- **P5.** Instruction equality for CSE compared only part of a multi-slot intrinsic index (`0281eb2e983`, `nir_instr_set.c`, May 2026), so two different loads could be merged [log]. When you add an index, check `nir_instr_set.c` and `nir_clone.c` and `nir_serialize.c`.
- **P6.** Clone and serialise forget new fields: `afae2eadaec` (`clone_tex()` lost input-attachment flags; visible only after loop unrolling cloned a `subpassLoad`) [log]. Run the pass under `NIR_DEBUG=clone,serialize`.
- **P7.** An algebraic rule that is only right because of an earlier rule is untested (`d6767255ce2`). Make every rule correct alone.
- **P8.** Running `nir_opt_algebraic` after `nir_opt_algebraic_late` splits `fmad` again; ir3 re-runs the late pass to a fixed point for that reason (`ir3_context_init()`). A new ir3 pass that runs `nir_opt_algebraic` late must do the same.
- **P9.** `nir_def_rewrite_uses()` leaves the old instruction in place. If it had side effects (an intrinsic without `CAN_ELIMINATE`), DCE will not remove it either; use `nir_def_replace()` or `nir_instr_remove()`.
- **P10.** A build without `NDEBUG` undefined (a release driver package) runs none of the checks in this file. Reproduce NIR bugs with a debug build of the same commit.
- **P11.** Code written before the 2025–2026 renames does not compile at the pin: `parent_instr`, `nir_src_parent_instr`, `nir_metadata_preserve`, `alu->exact`, `ffma` meaning "maybe fused". Port each to section 3's names; the semantic one is `ffma`, which is now strictly fused.

## How to change it

**Add a lowering pass for Turnip or ir3.**
1. Write the callback with `nir_shader_intrinsics_pass()` (or `_alu_`, `_tex_`, `_instructions_`); set `b->cursor`; copy `fp_math_ctrl` when replacing float ALU; return true only when you changed something; preserve `nir_metadata_control_flow` unless you add control flow. Exemplars: `ir3_nir_lower_layer_id()` in `src/freedreno/ir3/ir3_nir_lower_layer_id.c` (no control flow, `nir_metadata_control_flow`; rewritten to use IO intrinsics in `51db95e2d5b`) and `lower_shader_clock()` in `ir3_nir.c` (adds an if, `nir_metadata_none`).
2. Declare it in `ir3_nir.h` (or `tu_shader.h`), add the file to `src/freedreno/ir3/meson.build`, and call it with `NIR_PASS` at the stage where its inputs exist ([09, section 3](09-ir3-compiler.md#3-the-pipeline-in-the-order-it-runs) lists the order).
3. Test with `NIR_DEBUG=progress_validation,extended_validation` on a debug build, then the relevant dEQP group ([11](11-debugging-and-testing.md#12-tests)).

**Add a backend algebraic rule.** Add the tuple to one of ir3's four Python files; if it needs a new opcode, add it to `nir_opcodes.py` with constant-folding code (that is what the rule tests evaluate). Rebuild; the generator fails on bit-size errors and on too many commutative operations.

**Add a core NIR rule.** Add it to the right list in `nir_opt_algebraic.py` with the narrowest condition; use `~` or `nsz`/`nnan`/`ninf`/`contract` for anything not bit-exact; run `nir_tests` (the generated pattern tests cover it unless marked `UNSUPPORTED`).

## How to check

- `meson test -C <build> --suite nir` runs `nir_tests` and `nir_algebraic_parser`.
- `NIR_DEBUG=print_fs` (debug build) prints each fragment-shader pass that made progress; add `print_internal` to see Turnip's internal shaders.
- `NIR_DEBUG=progress_validation` aborts with "NIR changed but no progress reported after <pass> in <file>:<line>".
- `NIR_DEBUG=extended_validation,clone,serialize` is the strict combination for a new pass; expect it to be slow.
- `NIR_SKIP=nir_opt_gcm,ir3_nir_opt_preamble` (debug build) skips named passes when bisecting a miscompile.
- `TU_DEBUG=nir` prints Turnip's NIR straight out of SPIR-V even in release builds (`tu_spirv_to_nir()`).

## In flux at the pin

- Float controls: the split of `exact` into `nir_fp_no_contract`, `nir_fp_no_reassoc` and `nir_fp_no_transform` (`a42ac8dec66`, Apr 2026) and the `fmad`/`ffma`/`ffma_weak` opcodes (Apr–May 2026) are recent; rules and passes are still being moved off exactness onto the finer bits (`b678899ef8d`, `fbc05622038`, Jan–Feb 2026) [log].
- `nir_opt_varyings` was largely rewritten for indirect IO and duplicated outputs in May 2026 (`6c4dac774d9`, `ca137e545c1`), and its progress reporting changed in Nov 2026 (`2c4e7e3e1f5`, `c8e941dddaf`: the new `nir_progress_producer_builtin_outputs_moved` bit) [log].
- Divergence analysis keeps gaining per-intrinsic cases and options (`nir_divergence_across_subgroups`, `nir_divergence_tcs_invocation_id_uniform`; several commits Aug–Nov 2026) [log].
- `nir_opt_generate_bfi` was removed on 25 Nov 2026 (`db900862c6f`) [log].

## Terms

- **impl**: `nir_function_impl`, the body of a function.
- **def / use**: a `nir_def` (value) and a `nir_src` that reads it.
- **metadata**: analysis results cached on an impl, valid while their bit is set in `valid_metadata`.
- **progress**: a pass's boolean "I changed the shader".
- **LCSSA**: loop-closed SSA; every value used outside a loop goes through a phi at the loop exit (`nir_convert_to_lcssa`).
- **divergent**: may differ between invocations of one subgroup (or, with options, between vertices or subgroups).
- **register (NIR)**: a `decl_reg` handle with `load_reg`/`store_reg` users, used for arrays that stay in registers after `nir_lower_locals_to_regs`.
- **IO semantics**: the `nir_io_semantics` index on IO intrinsics that carries the varying slot after variables are gone.
- **fp_math_ctrl**: per-ALU bits that forbid float transformations.
- **fuse**: rewriting `fadd(fmul)` into one multiply-add instruction.

## Not covered

- `nir_lower_io`'s internals, `nir_lower_explicit_io` address-format arithmetic, and `nir_opt_varyings`' compaction rules beyond what Turnip relies on.
- Loop analysis and unrolling heuristics (`nir_loop_analyze.c`, `nir_opt_loop_unroll.c`) beyond the `nir_loop_info` fields; range analysis (`nir_range_analysis.c`).
- Function calls, `nir_lower_shader_calls`, ray-tracing and mesh stages (Turnip exposes no ray-tracing pipelines or mesh shaders at the pin).
- The full list of `nir_shader_compiler_options` fields; only ir3's are listed.
- Not read: `nir_print.c`, `nir_clone.c` and `nir_sweep.c` in full; `docs/nir/alu.rst` and `docs/nir/tex.rst`.

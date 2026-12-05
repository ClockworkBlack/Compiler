# The ir3 shader compiler: NIR lowering, the IR, register allocation, scheduling, legalisation

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** a shader miscompiles, hangs or faults only on Adreno; you add a NIR lowering, an instruction or a sync rule to ir3; you judge a shader-db result; you need to know what the Adreno 830 changes in the compiler; you read ir3 disassembly.
> **Read first:** [03, NIR](03-nir.md). Turnip's side of shaders (keys, pipelines, descriptors) is in [06](06-turnip-command-stream-and-state.md); the device table the compiler reads is in [10](10-adreno-hardware-generations.md); dumping, overriding and bisecting shaders on a device is in [11](11-debugging-and-testing.md#8-shaders-dump-replace-bisect-and-the-caches-in-the-way).
> **Covers:** `src/freedreno/ir3/` (all passes named below, `ir3.h`, `ir3.c`, `ir3_compiler.c`, `ir3_compiler.h`, `ir3_compiler_nir.c`, `ir3_context.c`, `ir3_nir.c`, `ir3_shader.c`, `ir3_shader.h`, `ir3_disk_cache.cpp`, `ir3_shader_bisect.c`, `src/freedreno/ir3/tests/`), `src/freedreno/isa/`, `src/compiler/isaspec/`, `docs/drivers/freedreno/ir3-notes.rst`, `docs/isaspec.rst`, `src/util/shader_stats.xml`, the ir3 callers in `src/freedreno/vulkan/tu_shader.cc` and `tu_device.cc`, and the git history of `src/freedreno/ir3/` and `src/freedreno/isa/` since January 2025.

## 1. The model in one screen

ir3 turns NIR into Adreno machine code for A3xx to A8xx. One `struct ir3_compiler` exists per device (`ir3_compiler_create()`); it holds generation switches read from the device table (`fd_dev_info`, file [10](10-adreno-hardware-generations.md)). A `struct ir3_shader` is one API shader; it owns a list of `struct ir3_shader_variant`, each compiled for one `struct ir3_shader_key`. A vertex shader that may run in the binning pass gets a second variant hanging off the first (`v->binning`).

```text
Turnip: tu_shader.cc      ir3_finalize_nir()        once per NIR shader: tex lowering, opt loop, idiv, vectorize
ir3_shader_create_variant / ir3_shader_get_variant -> create_variant()
                          ir3_nir_post_finalize()   once per ir3_shader: FS inputs, mediump, subgroups, image size
compile_variant()         ir3_compile_shader_nir()
  ir3_context_init()        nir_shader_clone + ir3_nir_lower_variant(): IO for tess/GS, scratch, 64-bit,
                            consts, preamble, UBO push, descriptor prefetch; then imul, vectorize, LCSSA
  emit_instructions()       NIR -> ir3 SSA (one ir3_block per NIR block)
  ir3 passes                unreachable, array_to_ssa, reconvergence, shared phis,
                            {cf, cp, cse, dce, opt_predicates, shared_fold}*, alias, imm->preamble,
                            sched_add_deps, ir3_sched, cleanup_rpt, ir3_ra, postsched, merge_rpt,
                            legalize_relative, lower_subgroups, quirks, ir3_legalize
assemble_variant()        ir3_shader_assemble() -> isa_assemble() (generated from isa/ir3.xml)
```

The IR is SSA until register allocation and maps almost one to one onto hardware instructions; meta instructions (`OPC_META_INPUT`, `OPC_META_COLLECT` and the rest) stand for splits, collects, phis, parallel copies and inputs. The hardware does not interlock on ALU results: the compiler inserts `nop`s and sync bits (`(ss)`, `(sy)`) itself, in `ir3_legalize()`. A wrong sync rule is the classic ir3 bug: it compiles, passes most tests, and returns garbage or hangs under load.

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/freedreno/ir3/ir3_compiler.c` | Per-generation switches, NIR options, `IR3_SHADER_DEBUG` table | `ir3_compiler_create()`, `shader_debug_options[]` |
| `src/freedreno/ir3/ir3_compiler.h` | `struct ir3_compiler`, `enum ir3_shader_debug`, `IR3_QUIRK` | `shader_debug_enabled()` |
| `src/freedreno/ir3/ir3_nir.c` | The NIR side: optimisation loop, finalize, per-variant lowering, const layout | `ir3_optimize_loop()`, `ir3_finalize_nir()`, `ir3_nir_post_finalize()`, `ir3_nir_lower_variant()`, `ir3_setup_const_state()` |
| `src/freedreno/ir3/ir3_context.c` | Per-variant NIR clone and the last NIR passes | `ir3_context_init()` |
| `src/freedreno/ir3/ir3_compiler_nir.c` | NIR to ir3, and the pass driver | `ir3_compile_shader_nir()`, `emit_alu()`, `emit_intrinsic()`, `emit_tex()`, `emit_if()` |
| `src/freedreno/ir3/ir3_a6xx.c`, `ir3_a4xx.c` | Memory and image instruction emission per generation family | `ir3_a6xx_funcs` |
| `src/freedreno/ir3/ir3.h`, `ir3.c` | The IR, builders, flag rules, sync-producer predicates, occupancy maths | `struct ir3_instruction`, `ir3_valid_flags()`, `is_ss_producer()`, `ir3_should_double_threadsize()` |
| `src/freedreno/ir3/instr-a3xx.h` | Opcode numbers by category, special register numbers | `OPC_META_INPUT`, `REG_A0`, `REG_P0` |
| `src/freedreno/ir3/ir3_sched.c`, `ir3_postsched.c` | Pre-RA and post-RA list schedulers | `ir3_sched()`, `choose_instr()`, `ir3_postsched()` |
| `src/freedreno/ir3/ir3_ra.c`, `ir3_merge_regs.c`, `ir3_spill.c`, `ir3_shared_ra.c`, `ir3_ra_predicates.c`, `ir3_lower_parallelcopy.c`, `ir3_lower_spill.c` | Register allocation | `ir3_ra()`, `get_reg()` |
| `src/freedreno/ir3/ir3_legalize.c`, `ir3_delay.c` | Sync bits, nops, jumps, `(jp)`, `(eq)`, `(last)`, early preamble | `ir3_legalize()`, `legalize_block()`, `ir3_delayslots()` |
| `src/freedreno/ir3/ir3_nir_opt_preamble.c`, `ir3_nir_analyze_ubo_ranges.c`, `ir3_preamble.c` | Preamble, UBO-to-const push, descriptor prefetch | `ir3_nir_opt_preamble()`, `ir3_nir_lower_preamble()`, `ir3_nir_analyze_ubo_ranges()` |
| `src/freedreno/ir3/ir3_shader.c`, `ir3_shader.h` | Variants, keys, const state, assembly, override | `create_variant()`, `struct ir3_shader_key`, `struct ir3_const_state` |
| `src/freedreno/ir3/ir3_parser.y`, `ir3_lexer.l`, `ir3_assembler.c`, `disasm-a3xx.c` | Assembler for overrides and tests; disassembly printer | `ir3_parse()` |
| `src/freedreno/isa/ir3*.xml`, `encode.c`, `ir3-disasm.c` | The ISA in isaspec XML, encoder glue, the `ir3-disasm` tool | `ir3.xml` |
| `src/freedreno/ir3/tests/` | `ir3_disasm` and `ir3_delay_test` unit tests | `disasm.c`, `delay.c` |

## 3. The pipeline, in the order it runs

**Before ir3 sees a variant** (`ir3_finalize_nir()`, `ir3_nir.c`, called by Turnip from `tu_shader.cc`): texture lowering (`nir_lower_tex`, all `txp` lowered on A4xx and later), GS lowering to a VS-like form (`ir3_nir_lower_gs()`), `ir3_nir_lower_sparse_residency()`, `ir3_nir_min_lod_workaround()`, `ir3_nir_lower_array_sampler()` (adds 0.5 to float array indices when `array_index_add_half`, set on A4xx and later; not for OpenCL kernels), `ir3_nir_lower_shader_clock()` (A6xx and later), then `ir3_optimize_loop()`, `nir_opt_idiv_const` and `nir_lower_idiv` (after the loop, so constant divisors are known), `nir_opt_shrink_vectors`, and `nir_opt_load_store_vectorize` with `ir3_nir_should_vectorize_mem()`. Vectorising comes after the first loop because "every SSBO load/store with a different pointer looks like it has a different descriptor" before it (comment in `ir3_finalize_nir()`).

**Once per `ir3_shader`** (`ir3_nir_post_finalize()`, run from `create_variant()` the first time, guarded by `nir_finalized`): fragment input lowering (`ir3_nir_lower_load_sample_pos()`, `ir3_nir_lower_load_barycentric_at_offset()`, `ir3_nir_lower_layer_id()`, shading-rate lowering unless `shading_rate_matches_vk`), mediump varyings to 16 bit on A6xx and later (`nir_lower_mediump_io`, skipped for flat inputs because `flat.b` has no destination type), subgroup lowering (`nir_lower_subgroups` with `ballot_bit_size = 32`, `ir3_nir_lower_shuffle()`), `ir3_nir_apply_trig_workarounds()` (range reduction of `fsin`/`fcos`, `ir3_nir_trig.py`), `nir_lower_image` (cube sizes), and SSBO sizes converted to bytes (`ir3_nir_lower_ssbo_size()`: a left shift by 1 with 16-bit storage, else 2, on A6xx and later).

**Per variant** (`ir3_nir_lower_variant()`, called from `ir3_context_init()` on a clone): `ir3_nir_set_threadsize()`; tess and GS IO to explicit loads and stores (`ir3_nir_lower_to_explicit_output()`, `ir3_nir_lower_tess_ctrl()`, `ir3_nir_lower_tess_eval()`, `ir3_nir_lower_to_explicit_input()`); user clip planes; `lower_binning()` strips outputs a binning VS does not need; `nir_opt_large_constants` (large constant arrays go to the immediates area); `nir_lower_vars_to_scratch_global` against the RA limit (`ir3_vars_to_scratch_cb()`); 64-bit lowering (`ir3_nir_lower_64b_regs()`, `ir3_nir_lower_64b_undef()`, `ir3_nir_lower_64b_image()`, `nir_lower_int64`); `ir3_nir_opt_subgroups()`; `ir3_nir_lower_draw_id()` when the driver asks (Turnip asks on A8XX, `tu_device.cc`); `ir3_setup_const_state()`; then the preamble block of section 8 in this order: `ir3_nir_opt_preamble()`, `ir3_nir_lower_driver_params_to_ubo()`, `ir3_nir_lower_const_global_loads()` (A7xx and later), `ir3_nir_analyze_ubo_ranges()`, `ir3_nir_lower_ubo_loads()`, `ir3_nir_opt_prefetch_descriptors()` (A7xx and later), `ir3_nir_lower_push_consts_to_preamble()`, `ir3_nir_lower_preamble()`; then `nir_lower_ubo_vec4`, `ir3_nir_lower_io_offsets()`, `ir3_nir_fixup_load_const_ir3()`, a late-algebraic loop that also runs `nir_opt_16bit_tex_image` on A5xx and later. The function asserts that one more `ir3_optimize_loop()` makes no progress.

**Last NIR steps** (`ir3_context_init()`): `ir3_nir_lower_imul()` (32-bit `imul` into `imadsh_mix16` chains, `ir3_nir_imul.py`) as late as possible, `nir_opt_algebraic_late` to a fixed point (`3fb7bed416d`, Nov 2026), `ir3_nir_opt_branch_and_or_not()`, `ir3_nir_opt_triops_bitwise()` (`shrg`/`shlg`/`andg` on A5xx and later), `ir3_nir_lower_tex_prefetch()` if `has_fs_tex_prefetch`, `nir_lower_undef_to_zero` for 1-bit undefs (booleans live in 16-bit registers and must be 0 or 1), `nir_opt_vectorize` with `ir3_nir_vectorize_filter()` (vector ALU becomes repeat groups, section 7), `nir_convert_to_lcssa`, `nir_divergence_analysis` last. A fragment shader's prefetch limit is 2 below 50 NIR instructions, 3 below 70, otherwise `IR3_MAX_SAMPLER_PREFETCH` (4).

**ir3 passes** (`ir3_compile_shader_nir()`, in order): `emit_instructions()`; outputs gathered into the `end` (or `chmask`/`chsh` for a VS or TES that chains into the next stage); `ir3_remove_unreachable()`; `ir3_array_to_ssa()`; `ir3_calc_reconvergence()`; `ir3_lower_shared_phis()`; the cleanup loop below; `ir3_create_alias_tex_regs()` and `ir3_create_alias_rt()`; `ir3_imm_const_to_preamble()` (followed by `ir3_cp` with immediate-to-const lowering off, and `ir3_cse`); `ir3_dce`; `ir3_sched_add_deps()`; `ir3_sched()`; fixed registers for chained-stage headers; `ir3_cleanup_rpt()`; `ir3_ra()`; `ir3_remove_noop_subreg_moves()`; `ir3_postsched()`; `ir3_merge_rpt()`; `ir3_legalize_relative()`; `ir3_lower_subgroups()`; input and output register fix-up; the QCTDD13523866 dummy-ALU quirk; `ir3_legalize()`; the compute lock/unlock quirk; `collect_tex_prefetches()`; `ir3_constlen()`.

```c src=src/freedreno/ir3/ir3_compiler_nir.c
   do {
      progress = false;

      /* the folding doesn't seem to work reliably on a4xx */
      if (ctx->compiler->gen != 4)
         progress |= IR3_PASS(ir, ir3_cf, so);
      progress |= IR3_PASS(ir, ir3_cp, so, true);
      progress |= IR3_PASS(ir, ir3_cse);
      progress |= IR3_PASS(ir, ir3_dce, so);
      progress |= IR3_PASS(ir, ir3_opt_predicates, so);
      progress |= IR3_PASS(ir, ir3_shared_fold);
   } while (progress);
```

What each cleanup pass does: `ir3_cf()` folds a half/full `mov` conversion into the producer's output type (`is_safe_conv()`); `ir3_cp()` propagates copies, immediates, consts and source modifiers into users within `ir3_valid_flags()`; `ir3_cse()` and `ir3_dce()` are what they say (DCE keeps `block->keeps`); `ir3_opt_predicates()` removes the `cmps.s.ne` that `ir3_get_predicate()` adds when the source can write a predicate itself; `ir3_shared_fold()` folds a shared-to-normal `mov` into the producer. `IR3_PASS()` (`ir3.h`) prints the IR after a pass that made progress (with `optmsgs`) and runs `ir3_validate()`, which is compiled out under `NDEBUG`.

`docs/drivers/freedreno/ir3-notes.rst` still describes "Flatten", "Grouping" and "Depth" passes and leaves register assignment "TODO". None of those passes exists at the pin; the source wins.

## 4. The IR

- **`struct ir3`** holds `block_list`; `ir3_start_block()`, `ir3_after_preamble()`. **`struct ir3_block`** has two logical `successors`, separate `physical_predecessors`/`physical_successors` (the edges threads really take when a divergent branch parks some of them), `keeps` (instructions DCE must not delete, such as `end` and stores), dominance fields (`imm_dom`, `dom_children`) and reconvergence flags.
- **`struct ir3_instruction`**: `opc`, `dsts[]`, `srcs[]`, `flags` (`IR3_INSTR_SY`, `IR3_INSTR_SS`, `IR3_INSTR_JP`, `IR3_INSTR_SAT`, `IR3_INSTR_S2EN`, `IR3_INSTR_NONUNIF`, `IR3_INSTR_A1EN`, `IR3_INSTR_U`, `IR3_INSTR_NEEDS_HELPERS`, `IR3_INSTR_EOLM`, `IR3_INSTR_EOGM`, `IR3_INSTR_EOSTSC` and more), `repeat`, `nop`, `address` (the `a0.x` source for relative access), barrier classes (`IR3_BARRIER_EVERYTHING`, `IR3_BARRIER_SHARED_R`, …) used to add memory ordering edges in `ir3_sched_add_deps()`, and `rpt_prev`/`rpt_next` links for repeat groups.
- **`struct ir3_register`**: `flags`, `num` (component in the low two bits: register N, component c is `(N << 2) | c`), `wrmask`, `size`, `def` (for an SSA source, the defining destination), `tied` (a destination that must share a register with a source, as in `ray_intersection`), and RA bookkeeping (`merge_set`, `interval_start`, `spill_slot`).
- **Register flags** (`enum ir3_register_flags`): `IR3_REG_CONST`, `IR3_REG_IMMED`, `IR3_REG_HALF`, `IR3_REG_SHARED`, `IR3_REG_RELATIV`, the source modifiers grouped as `IR3_REG_SRC_MODS` (`FNEG`, `FABS`, `SNEG`, `SABS`, `BNOT`, split because "the CP pass needs to know what is intended"), `IR3_REG_SSA`, `IR3_REG_ARRAY`, kill flags (`IR3_REG_KILL`, `IR3_REG_FIRST_KILL`), `IR3_REG_EARLY_CLOBBER`, `IR3_REG_LAST_USE` (the A7xx `(last)` source bit, set after RA), `IR3_REG_PREDICATE`, `IR3_REG_UNIFORM` (a predicate written by the scalar ALU), and the alias flags `IR3_REG_ALIAS`/`IR3_REG_FIRST_ALIAS`.
- **Meta instructions** (`instr-a3xx.h`): `OPC_META_INPUT`, `OPC_META_SPLIT`, `OPC_META_COLLECT`, `OPC_META_TEX_PREFETCH`, `OPC_META_PARALLEL_COPY`, `OPC_META_PHI`, `OPC_META_RAW`. A vector value is made with a collect and read with splits; RA tries to make both free.
- **Arrays** (NIR registers from `nir_lower_locals_to_regs`) are accessed with `IR3_REG_ARRAY` and become SSA-like in `ir3_array_to_ssa()`: a write implicitly reads the previous array value, so arrays stay in CSSA form.
- **Builders**: `ir3_builder_at()` with a cursor from `ir3_before_instr()`, `ir3_after_instr()`, `ir3_before_block()`, `ir3_after_block()`, `ir3_before_terminator()`; per-opcode helpers generated by the `INSTR0` to `INSTR4` macros (`ir3_MOV()`, `ir3_COV()`, `ir3_NOP()`, …); `ir3_create_collect()`, `ir3_split_dest()`.
- **Register file layout** (`ir3.h`): `r0.x` to `r47.w` are GPRs (`GPR_REG_SIZE`), `r48.x` to `r55.w` shared registers (`SHARED_REG_START`, `SHARED_REG_SIZE`), above that non-GPR registers such as `a0.x` (`REG_A0`, 61) and `p0.x` (`REG_P0`, 62), both in `instr-a3xx.h`. `INVALID_REG` (`instr-a3xx.h`) is `r63.x`.

## 5. The instruction set and isaspec

**Categories** (`instr-a3xx.h`, predicates in `ir3.h`): cat0 flow control (`is_flow()`), cat1 moves and conversions, cat2 two-source ALU, cat3 three-source ALU (`mad`, `sel`, `dp4acc`), cat4 SFU (`rcp`, `rsq`, `sin`…; `is_sfu()`, which also counts `getfiberid`), cat5 texture (`is_tex()`), cat6 memory (`is_mem()`), cat7 barriers and fences. cat1 to cat3 are `is_alu()`.

**What a source may be** is decided in one place, `ir3_valid_flags()` (`ir3.c`): cat0 takes no modifiers; cat2 cannot read a const or shared register in both sources (unless its destination is shared), nor an immediate in both, though one const and one immediate are allowed; scalar-ALU (shared or uniform destination) cat2/cat3 instructions must not read normal GPRs; cat3 can read a const except for the alternative-encoding ops (`shrm`, `shlm`, `shrg`, `shlg`, `andg`). `ir3_valid_immediate()`: cat1 takes any 32-bit immediate; other ALU immediates are 10 bits sign-extended; most cat6 immediates 8 bits; the cat3-alt ops 12 bits unsigned; load/store offsets are checked by the front end. Float cat2 immediates go through `ir3_flut()`, a table of encodable float constants.

**Sync and flow**: `(ss)` waits for SFU, local-memory and shared-register producers, `(sy)` for texture and global-memory producers (section 7). Branches carry a 32-bit `IMMED` field (`src/freedreno/isa/ir3-cat0.xml`; the TODO above it says the real width is 16 bits on A3xx, 20 on A4xx and 32 from A5xx), and `resolve_jumps()` writes `target->ip - instr->ip` directly; there is no branch-relaxation pass, and on A5xx and later (the A830 included) there is nothing to relax `[inferred]`. Predication (`predt`/`predf`/`prede`) is used for divergent leaf `if`s whose blocks hold at most 32 instructions (`block_can_be_predicated()`, raised from unlimited by `65362a9c386`, Feb 2026, for −1.99% instructions).

**isaspec.** `src/freedreno/isa/ir3.xml` defines the root `#instruction` bitset (64 bits, `<gen min="300"/>`) and imports `ir3-cat0.xml` to `ir3-cat7.xml`. Bitsets inherit (`extends`), match on `pattern` bits, decode `field`s, and choose a display through `override` expressions; `<gen min=… max=…>` gates an encoding by generation in units of 100 (A8xx is 800). `<encode>` `<map>` entries tie fields to `struct ir3_instruction` members, so one XML drives both directions. At build time `prog_isaspec_decode` makes `ir3-isa.c`/`ir3-isa.h` (decoder) and `prog_isaspec_encode` makes `encode.h`, included by `src/freedreno/isa/encode.c` (`src/freedreno/isa/meson.build`; the generators are `src/compiler/isaspec/decode.py` and `encode.py`). `ir3-disasm` (built with `-Dtools=freedreno`) disassembles raw words. `docs/isaspec.rst` explains bitsets, overrides, expressions and encoding.

**A8xx-era additions in the XML** (written by Rob Clark Aug–Oct 2025, merged on 8 Dec 2025 as merge request 38450 `[log]`): cat3 sources that hold an immediate, either a float-table immediate (`#cat3-src-flut`, `4bc01d11b07`) or an 8-bit integer (`#cat3-src-alt-immed`, `c35b5f9726c`), and `mova.r` (`e53c605adf9`), all three `<gen min="800"/>`; `mul.f.mul2`, `add.f.mul2`, `mul.f.div2`, `add.f.div2` and the mad.f16/mad.f32 forms with mul2 and div2 (`9d3102048e6`, `5c98f110da9`), which the XML gates `<gen min="700"/>` and `src/freedreno/ir3/tests/disasm.c` tests as A7xx encodings; `dp2acc` limited to `<gen max="799"/>` (`aadd1dabde8`, and `has_dp2acc = False` in `a8xx_base`); a gen8 `ldc` encoding fix (`937625c391a`, an `ISA_GPU_ID() >= 800` expression in `ir3-cat6.xml`). The mul2/div2 opcodes are known to the parser (`ir3_parser.y`) but no compiler code emits them at the pin.

## 6. Register allocation

`ir3_ra()` (`ir3_ra.c`) runs, in order: `ir3_calc_dominance()`, `ir3_ra_predicates()` (predicate registers first, because it needs dominance), `ir3_create_parallel_copies()` (CSSA), `ir3_calc_liveness()`, `ir3_merge_regs()`, `ir3_calc_pressure()`, shared-register allocation if needed (`ir3_ra_shared()`), spilling if needed (`ir3_spill()`), the main allocation (`handle_block()` per block), `ir3_ra_validate()`, `ir3_lower_spill()`, `ir3_lower_copies()`.

**The algorithm.** SSA-based, no backtracking ("We currently don't do any backtracking", header of `ir3_ra.c`). Because SSA programs are chordal, allocating in dominance order needs no more registers than the maximum pressure, so the spiller can work against a known limit `[inferred]` (standard SSA-allocation theory; the source does not say it, and vector constraints are why `compress_regs_left()` exists as a last resort). Values are intervals in a tree: the destination of a split or the source of a collect is a child interval "locked" to its parent, so a vector and its components share registers without copies. `get_reg()` tries, in order: half of a subreg-move source; the merge set's preferred register; for a repeat group with its own merge set, a source's register; a gap big enough for the whole merge set; for ALU and SFU, a killed source's register (avoids `(ss)` for write-after-read on SFU); the best free gap (`find_best_gap()`); evicting the fewest intervals (`try_evict_regs()`); and last `compress_regs_left()`, which shuffles everything with parallel copies.

**Merge sets** (`ir3_merge_regs.c`) come from the "Revisiting Out-of-SSA Translation" method, extended to coalesce splits and collects. They serve three uses: one spill slot per merge set (no memory-to-memory copies), overlapping physical registers for overlapping values, and affinity hints for RA.

**Spilling** (`ir3_spill.c`) follows Braun and Hack, "Register Spilling and Live-Range Splitting for SSA-Form Programs", and also computes the maximum pressure with the same split/collect rules as RA so the two agree. Spills are `OPC_SPILL_MACRO`/`OPC_RELOAD_MACRO` into private memory; `ir3_lower_spill()` splits them into `stp`/`ldp` of at most 4 components and fits the 13-bit signed offset. If even one instruction's own footprint exceeds the limit, `ir3_ra()` logs "needs more registers than its register limit allows" and fails (`calc_min_limit_pressure()`).

**Sizes** (`ir3_ra.h`): pressure is counted in half-register units. `RA_FULL_SIZE` is 48 vec4 of full registers, `RA_HALF_SIZE` 48 vec4 of half registers, `RA_SHARED_SIZE` 8 vec4. On A6xx and later `mergedregs` is set (`ir3_compiler_create()`): half registers alias the low halves of full registers and both come out of one file. A compute shader with a control barrier gets a lower full limit so every wave of a workgroup fits (`calc_cs_barrier_reg_budget()`); a forced double wave size halves the limit against `reg_size_vec4` (`ir3_ra_get_reg_file_limits()`). After spilling and before the main allocation, `calc_target_full_pressure()` sets the full-file size RA allocates into: it grows the register count from the pressure up to the point where the wave size or occupancy would change, which gives RA (and so the post-RA scheduler) room.

**Shared registers** (`ir3_shared_ra.c`) are allocated separately, because their liveness follows the physical CFG, whose extra edges are critical; RA cannot place phi copies on them, so `ir3_lower_shared_phis()` demotes awkward shared phis first. Shared values spill to normal registers, not memory.

**Validation.** `ir3_ra_validate()` is a forward dataflow over physical registers (undef, a value, or overdefined) that checks each use still sees its definition; `ir3_lower_copies_validate()` symbolically executes each lowered copy sequence (`48e987b0bc4`, Oct 2026). Both are compiled out under `NDEBUG`, so a release build never checks.

## 7. Scheduling, delay slots and legalisation

**Pre-RA scheduler** (`ir3_sched.c`): per block, a DAG of dependencies, choosing a ready head with `choose_instr()`: first meta instructions except collects (`choose_instr_prio()`); then instructions that free or keep register pressure, Goodman/Hsu CSR (`choose_instr_dec()`), first with deferral and then without; then the instruction whose use is nearest (`choose_instr_inc()`). `should_defer()` holds back users of outstanding `(ss)`/`(sy)` results and stops issuing more than 8 outstanding `(sy)` or `(ss)` producers. Uses of `a0.x`/`a1.x` must not interleave; the scheduler splits address producers (`split_addr()`) when another write would conflict. **Post-RA scheduler** (`ir3_postsched.c`): inputs first, then kills, then expensive instructions, then a ready instruction under soft delays, else the one with maximum cost, so `nop`s fill with real work.

**Delay slots** (`ir3_delayslots()`, `ir3_delay.c`): `mov` to `a0.x`/`a1.x` needs `delay_slots.non_alu`; producers handled by sync bits need none; scalar ALU to scalar ALU of matching size needs none; ALU into flow, SFU, texture or memory needs `non_alu`; ALU to ALU needs `alu_to_alu`, plus 3 when one side reads a half register as full or the reverse (the comment above says 2; the code adds 3), minus `ir3_src_read_delay()` (the third source of `mad` is read `cat3_src2_read` cycles late, which applies only to the `mad` family since `e00bff25130`). The values:

| `ir3_compiler_create()` | `alu_to_alu` | `non_alu` | `cat3_src2_read` |
|---|---|---|---|
| Default, A3xx to A6xx, and **A8xx** | 3 | 6 | 2 |
| A7xx only (`gen == 7`) | 2 | 5 | 1 |

```c src=src/freedreno/ir3/ir3_compiler.c
      compiler->has_alias_tex = (compiler->gen >= 7);

      if (compiler->gen == 7) {
         compiler->delay_slots.alu_to_alu = 2;
         compiler->delay_slots.non_alu = 5;
         compiler->delay_slots.cat3_src2_read = 1;
      }
```

`02a4cc622d8` (written Oct 2025, landed 8 Dec 2025) made the A7xx values `gen == 7` only, with the message "non_alu is still 6. But AFAICT none of this changes since a7xx so these were probably wrong on a7xx as well" `[log]`. So the Adreno 830 is scheduled with the conservative A6xx numbers.

**Sync producers** (`ir3.h`): `is_ss_producer()` is true for SFU, local-memory loads, local atomics, `shfl`, `resinfo`/`resbase` with a real destination, ALU writing a shared or uniform register, and `a1.x` writes in the early preamble; `is_sy_producer()` for texture and prefetch, non-local loads, and non-local atomics. Three fixes written 6 Nov and landed 25 Nov 2026 corrected exactly these predicates (`046f0aea54f`, `923686d15f1`, `5d986098594`), `dad0b94da60` made `ir3_legalize.c` use them instead of its own logic, and `6a25f45fb35` makes `ir3_validate()` reject an instruction that is both.

**`ir3_legalize()`** (`ir3_legalize.c`), in order: decide the early preamble (no GPR, predicate or, with QCTDD10789828, relative access in the preamble; device `has_early_preamble`; preamble speculatable; not `noearlypreamble`); `legalize_block()` on every block until no state changes (sync state flows from predecessors; `(ei)` goes on the last varying input; `nop`s carry `(ss)` for cat5 and cat6, which have no `(ss)` bit, `supports_ss()`); the push-constant `stsc` macro; `block_sched()` (jumps); fine-derivative macros; `opt_jump()` repeatedly; `prede_sched()`; `kill_sched()` for FS; `(eolm)`/`(eogm)` where `has_eolm_eogm`; `(eq)` helper-invocation release with `mark_helpers()`/`helper_sched()`; the debug flags `fullsync` and `fullnop`; `(last)` source bits on A7xx and later (`track_last()`); `ir3_insert_alias_tex()` and `align_aliases()`; `ir3_count_instructions()`; `resolve_jumps()`; `(jp)` on reconvergence points (`mark_xvergence_points()`).

**Repeat groups.** `nir_opt_vectorize` leaves vector ALU, which `emit_alu()` turns into groups of scalar instructions linked by `rpt_next`. `ir3_cleanup_rpt()` (pre-RA) dissolves groups that can never merge; `ir3_merge_rpt()` (post-RA) turns consecutive-register groups into one `(rptN)` instruction. `expandrpt` undoes it for debugging.

## 8. Constants, UBOs and the preamble

**The const file** is in vec4 units. `ir3_const_state` (`ir3_shader.h`) records allocations by `enum ir3_const_alloc_type`: push constants, dynamic descriptor offsets, inline uniform addresses, driver params, UBO ranges, preamble results, inline uniforms (`IR3_CONST_ALLOC_GLOBAL`), and for older paths UBO pointers, TFBO, primitive param/map and bindless base addresses. The order: the driver allocates its API consts first and passes `ir3_const_allocations` in `ir3_shader_options`; `ir3_setup_const_state()` places the fixed-size ones; later passes allocate from `ir3_const_state_get_free_space()`; immediates (`imm_state`) come after (`ir3_const_add_imm()`).

**Limits** (`ir3_compiler_create()`, vec4): on A6xx and later `max_const_pipeline` 512, `max_const_frag` 512, `max_const_geom` 512, `max_const_safe` 100, `max_const_compute` 512 on A7xx and later (256 on A6xx; A702 has its own smaller set). Compute is further limited by the local buffer (`ir3_max_const_compute()`): `(compute_lb_size - shared memory) / wave_granularity / 16`, rounded down to 128, 192, 256 or 512 to match a `CONSTANTRAMMODE` setting, because other splits "can result in hangs". The device table never sets `compute_lb_size`: `freedreno_dev_info.py` computes 40 KiB for A7xx and later, but `GPUInfo.__init__()` takes the argument without storing it, so the generated `struct fd_dev_info` leaves it 0 for every part (checked by generating the device header at the pin). `ir3_compiler_create()` then falls back to `max_const_compute * 16 * wave_granularity + cs_shared_mem_size`, which for the A830 is 512 × 16 × 2 + 32 KiB = 48 KiB. A variable-size workgroup that may use all 32 KiB of shared memory then gets (48 − 32) KiB / 2 / 16 = 512 vec4, the full `max_const_compute` `[inferred]` from those numbers: with the fallback the `CONSTANTRAMMODE` rounding never lowers the limit on any part at the pin. A variant that would exceed `max_const_safe` makes Turnip compile a second `safe_constlen` variant (`tu_shader.cc`), and `ir3_trim_constlen()` picks which stages use it at link time.

**UBO push** (`ir3_nir_analyze_ubo_ranges()`): constant-offset (or bounded) UBO ranges are gathered into at most `IR3_MAX_UBO_PUSH_RANGES` (32) ranges that fit the free const space, and `ir3_nir_lower_ubo_loads()` rewrites those loads as const reads. With `push_ubo_with_preamble` (Turnip sets it) the copies are emitted in the preamble rather than uploaded by the CPU. `nouboopt` turns this off.

**The preamble** is code that runs once per draw or dispatch, before the main shader, and writes results into the const file. `ir3_nir_opt_preamble()` calls NIR's `nir_opt_preamble` with ir3 cost callbacks (`instr_cost()`, `rewrite_cost()`, `avoid_instr()`) and a budget equal to the free const space; `ir3_nir_lower_preamble()` turns `load_preamble`/`store_preamble` into `load_const_ir3`/`store_const_ir3` and wraps the body in `preamble_start_ir3` and `elect_any_ir3`, so one fiber runs it. It runs before UBO analysis because it is "usually higher-value" and can remove indirect UBO loads (comment in `ir3_nir_lower_variant()`). On A7xx and later, `ir3_nir_opt_prefetch_descriptors()` adds descriptor prefetches to the preamble, limited per stage by `max_desc_prefetches_fs`, `max_desc_prefetches_non_fs` and `max_desc_prefetches_binning_vs` (`8d91b02391e`, landed 25 Nov 2026: before it, 32 of each kind on every A7xx and later GPU). With `load_shader_consts_via_preamble` (A7xx gen 3 and all A8xx), immediates and driver params are also loaded by the preamble (`ir3_imm_const_to_preamble()`, `ir3_nir_lower_driver_params_to_ubo()`).

**Early preamble.** On GPUs with `has_early_preamble` the preamble may run before the waves are launched, which is only safe if it touches no GPRs, no non-uniform predicates and nothing non-speculatable: "The early preamble may execute even when no waves are launched, in which case the user is allowed to set arbitrary state" (`cd6564aba7d`, written Jun, landed 26 Aug 2026) `[log]`. `ir3_nir_is_preamble_speculatable()` checks `ACCESS_CAN_SPECULATE` on every preamble intrinsic. On A7xx and later, blocks of an early preamble get `in_early_preamble`, which changes `a1.x` sync to `(ss)`; on A8xx (`gen >= 8`) `legalize_block()` also inserts a `(sy)` `nop` before `shpe` if a shared-register write is pending.

## 9. Variants, keys and caches

`struct ir3_shader_key` (`ir3_shader.h`) is small on purpose: `ucp_enables`, `has_per_samp`, `msaa`, `rasterflat`, `tessellation` (`IR3_TESS_NONE`, `IR3_TESS_QUADS`, `IR3_TESS_TRIANGLES`, `IR3_TESS_ISOLINES`), `has_gs`, `tcs_store_primid`, `safe_constlen`, `force_dual_color_blend`, `sw_multiview` (Apr 2026, `b44e99a957d`), plus A3xx/A4xx sampler workaround masks. `ir3_shader_get_variant()` looks the key up with `ir3_shader_key_equal()` under `variants_lock` and compiles on a miss.

A vertex shader gets a binning variant when `ir3_has_binning_vs()` is true, that is without tessellation or GS (`needs_binning_variant()`). The binning variant shares the draw variant's `const_state` (it is allocated only when `!binning_pass`, `alloc_variant()`), so every const-layout decision is made on the draw variant and read back; on A6xx and later `ir3_compile_shader_nir()` also keeps every VS input the draw variant reads, because both passes use one vertex-fetch state.

**Caches.** ir3's own disk cache (`ir3_disk_cache.cpp`) keys on the serialised NIR, wave-size options, `nir_options` and stream output, and stores a variant and its binning variant together because Android's blob cache guarantees nothing about separate entries. Turnip turns it off (`.disable_cache = true`, `tu_device.cc`) and uses the Vulkan pipeline cache instead; Turnip mixes `ir3_shader_debug_hash_key()` (`ir3_compiler.h`) into its pipeline-cache keys (`tu_pipeline.cc`); it masks out the print-only flags and `nocache`, so `spillall` or `nopreamble` change the key and `fs` or `disasm` do not. The consequences for debugging are in [11](11-debugging-and-testing.md#8-shaders-dump-replace-bisect-and-the-caches-in-the-way).

## 10. Wave size, the register file and occupancy

`threadsize_base` is 64 on A6xx and later (device table). A "double" wave is 128 fibers. `ir3_should_double_threadsize()` (`ir3.c`) refuses doubling for geometry stages, when the branch stack would overflow (`max_branchstack` 64), and with `thread64`; otherwise for FS and compute it allows doubling when `regs * 2 <= reg_size_vec4`, or `<= reg_size_vec4 / 4` for shaders without much 16-bit ALU (tuned on X1-85: max waves should stay at least 8). Register-limited occupancy is `reg_size_vec4 / (regs * (double ? 2 : 1)) * wave_granularity` (`ir3_get_reg_dependent_max_waves()`), capped by `max_waves`, branch stack, shared memory and barriers (`ir3_get_reg_independent_max_waves()`).

**A8xx has no double wave size.** `a8xx_base` sets `supports_double_threadsize = False` and `has_dual_wave_dispatch = True` (`freedreno_devices.py`). Turnip then sets `expose_double_threadsize` false and forces `IR3_SINGLE_ONLY` for both API and real wave size (`tu_shader_key_subgroup_size()`), so the subgroup size is always 64 on the A830, and compute `threadsize` registers are programmed as described in `tu_shader.cc` ("Devices that do not support double threadsize take the threadsize from `A6XX_SP_PS_WAVE_CNTL_THREADSIZE`"). Dual-wave dispatch doubles `branchstack_size` to 512 and makes `ir3_calc_reconvergence()` compute wave reconvergence points for FS and compute before thread reconvergence (`wave_reconvergence_point`). Worked example for the A830 (`reg_size_vec4` 96, `wave_granularity` 2): a shader using 24 full vec4 registers runs at most 96/24×2 = 8 waves per SP; at 12 it reaches 16 `[inferred]`.

## 11. Stage specifics

- **VS, TES chaining into HS or GS**: they end with `chmask` and `chsh` instead of `end`, pass headers in fixed registers (`regid(0, 0)` and up), and the next stage reads them without re-delivery (`ir3_compile_shader_nir()`).
- **Tessellation** (`ir3_nir_lower_tess.c`): producers and consumers agree on varying offsets through "primitive maps" built by the producer; TCS outputs go to memory aligned to 64 bytes; with `tess_use_shared` (set in `a6xx_gen3`, `a6xx_gen4` and `a7xx_base`, so A650-class A6xx and later) VS-to-HS uses `stl`/`ldl` and the HS primitive id starts at bit 16.
- **Geometry**: lowered into a VS-like loop with shadow output variables (`ir3_nir_lower_gs()`); mixed-stream emission is fixed up by duplicating the shader per stream (`lower_mixed_streams()`).
- **Multiview**: NIR options `per_view_unique_driver_locations` and `compact_view_index`; the `sw_multiview` key reads the view index from a driver param when Turnip duplicates draws in software.
- **Compute**: `ir3_nir_lower_subgroup_id_cs()`; linear dispatch when the derivative group is linear; `ir3_nir_set_threadsize()` forces the single wave size when a fixed-size workgroup fits in `threadsize_base` (64 on A6xx and later), because the hardware cannot pack two workgroups into one wave; a barrier with too few concurrent waves is a fatal `exit(1)` with "Compute shader (%s) which has workgroup barrier cannot be used" (`ir3_get_reg_independent_max_waves()`).
- **Subgroups**: macros (`OPC_SCAN_MACRO`, ballot, read-first) stay as single instructions through RA and post-RA scheduling and become control flow in `ir3_lower_subgroups()`; without `has_getfiberid`, non-compute stages see a subgroup size of 1.
- **Ray queries**: `nir_intrinsic_ray_intersection_ir3` becomes `OPC_RAY_INTERSECTION` with a 5-component destination tied to source 4 (`emit_ray_intersection()`); the lowering from Vulkan ray queries is Turnip's (`tu_nir_lower_ray_query.cc`). Turnip exposes `VK_KHR_acceleration_structure` only with `has_ray_intersection` and, on parts with `has_sw_fuse` (the A830 among them), the KGSL fuse set (`tu_device.cc`).

## 12. What changes with the generation

Switches set in `ir3_compiler_create()` from `gen` and device properties:

| Switch | A3xx–A5xx | A6xx | A7xx | A8xx | Effect |
|---|---|---|---|---|---|
| `mergedregs`, `has_preamble`, `num_predicates` 4, `has_branch_and_or`, `has_predication`, `has_shfl`, `has_rpt_bary_f`, `samgq_workaround` | no | yes | yes | yes | Half/full aliasing, preamble, `p0.x`–`p0.w`, `predt`/`predf` |
| `has_alias_tex` | no | no | yes | yes | `alias.tex` remaps texture sources (`noaliastex`) |
| `delay_slots` | 3/6/2 | 3/6/2 | 2/5/1 | 3/6/2 | Section 7 |
| `max_const_compute` | 512 (A5xx 192) | 256 | 512 | 512 | Compute const window |
| `has_shared_regfile`, `has_ldc_ubos`, `has_bitwise_triops`, `bool_type` U16 | A5xx up | yes | yes | yes | |
| NIR `lower_fquantize2f16` | no | no | no | yes | |
| `shared_consts_base_offset` 504, size 8 | no | with `shared_push_consts` | no | no | A6xx shared push consts |
| `branchstack_size` | 256 | 256 | 256 | 512 (`has_dual_wave_dispatch`) | |

Device properties ir3 reads (each defined in `freedreno_devices.py`, file [10](10-adreno-hardware-generations.md)): `has_scalar_alu`, `has_scalar_predicates`, `has_isam_v`, `has_ssbo_imm_offsets`, `has_early_preamble`, `has_eolm_eogm`, `has_alias_rt`, `has_getfiberid`, `has_movs`, `has_sad`, `has_dp2acc`, `has_dp4acc`, `has_compliant_dp4acc`, `has_sel_b_fneg`, `has_fs_tex_prefetch`, `tess_use_shared`, `load_shader_consts_via_preamble`, `shading_rate_matches_vk`, `reading_shading_rate_requires_smask_quirk`, `prefetch_sam_helpers_quirk`, `prede_nop_quirk`, `predtf_nop_quirk`, `round_robin_errata`, `has_salu_int_narrowing_quirk`, `max_desc_prefetches_fs` and its siblings, `reg_size_vec4`, `supports_double_threadsize`, `has_dual_wave_dispatch`, `is_a702`.

**Hardware quirks** are named after Qualcomm defect numbers and read with `IR3_QUIRK()` (`ir3_compiler.h`, wrapping `FD_QUIRK`). The section was added by `a3c6dff67a6` (written Jul, landed 23 Sep 2026) and older `*_quirk` properties were converted to it through Sep 2026. In ir3:

| Quirk | What ir3 does | On the A830 |
|---|---|---|
| `QCTDD13523866_dummy_alu` | A main shader with exactly one non-`mov` ALU instruction that reads a const gets a dummy `mov` before `end` (`apply_QCTDD13523866()`) | yes |
| `QCTDD11183148_alias_pred` | No `alias.tex` inside a `predt`/`predf`/`prede` sequence (`ir3_alias.c`) | yes |
| `QCTDD11147232_alias_mova` | Fake `a0.x` destination so no aliasing texture op lands between `mova` and `(ul)` | no (`a8xx_base` clears it) |
| `QCTDD10204462_flat_ei` | A dummy `bary.f` carries `(ei)` after a final `flat.b` | no |
| `QCTDD10789828_no_a0_ep` | No early preamble if the preamble uses relative addressing | no |
| `QCTDD08901551_stsc_ss` | `stsc` duplicated after an `(ss)` `nop` | no |
| `QCTDD08407086_cs_lock_unlock` | `lock`/`unlock` before a compute shader's `end` | no |
| `QCTDD08517960_fs_constlen` | FS `constlen` at least 4 | no |
| `QCTDD06363318_movs_half` | Half-register `movs` rules | no |

The A830 column was read from the quirk report that `freedreno_devices.py -q` prints at the pin (the A830 also has `QCTDD12766770` and `QCTDD10982019`, which Turnip, not ir3, handles: file [10](10-adreno-hardware-generations.md)).

**Other A8xx-specific code at the pin**: integer narrowing `mov` from a GPR to a shared register on the scalar ALU is wrong on gen8, so `ir3_cp()`, `ir3_shared_ra.c` and `ir3_validate()` avoid or reject it under `has_salu_int_narrowing_quirk` (`6f1faceb6ab`, Jan 2026, which names `dEQP-VK.glsl.builtin.function.integer.bitcount.int_highp_compute`); the `shpe` sync rule of section 8; `draw_id` lowering; the ISA additions of section 5. `has_fs_tex_prefetch` is false on the A810/A812 and on every A8xx gen 2 part, but stays true on the A830 (`a7xx_base`).

## 13. Debugging switches

`IR3_SHADER_DEBUG` (comma list, `shader_debug_options[]` in `ir3_compiler.c`):

| Flag | Effect |
|---|---|
| `vs`, `tcs`, `tes`, `gs`, `fs`, `cs`, `internal` | Print disassembly for that stage (internal shaders need `internal`) |
| `disasm` | Print NIR at each stage of `ir3_finalize_nir()`/`ir3_nir_lower_variant()` and disassembly for all stages |
| `optmsgs` | Print the ir3 IR after every pass that made progress (`ir3_debug_print()`) |
| `schedmsgs`, `ramsgs` | Scheduler and RA traces; only in `MESA_DEBUG` builds |
| `forces2en` | Force `s2en` (register-indexed) sampler mode |
| `nouboopt`, `nofp16`, `nopreamble`, `noearlypreamble`, `nodescprefetch`, `noaliastex`, `noaliasrt` | Turn off one optimisation each |
| `nocache` | Skip ir3's disk cache (no effect in Turnip, which already disables it) |
| `spillall` | Lower the register limit to the minimum, so the spiller runs everywhere |
| `fullsync`, `fullnop` | A `(ss)(sy)` `nop` after every `(ss)` or `(sy)` producer (`dbg_sync_sched()`); a `nop` with repeat 5 before every instruction (`dbg_nop_sched()`) |
| `expandrpt` | Expand `(rptN)` back into single instructions |
| `asmroundtrip` | Disassemble, reassemble and compare every shader (`create_roundtrip_variant()`) |
| `thread64` | Prefer the 64-fiber wave |

Others: `IR3_SHADER_OVERRIDE_PATH` (replace a variant by `<blake3>.asm`), the `IR3_SHADER_BISECT_DUMP_IDS_PATH`, `IR3_SHADER_BISECT_LO` and `IR3_SHADER_BISECT_HI` variables with `ir3_shader_bisect.py` (you must add the `ir3_shader_bisect_select()` call yourself: it has no caller at the pin), and `GCM` (read once in `ir3_optimize_loop()`: 1 or 2 run `nir_opt_gcm` in the loop). Their use on a phone, and why caches hide them, is in [11](11-debugging-and-testing.md#8-shaders-dump-replace-bisect-and-the-caches-in-the-way). The stand-alone `ir3_cmdline` compiler was removed in Jul 2025 (`986530d231a`, "Nobody is using it anymore"); compile through Turnip on drm-shim instead (section "How to check").

## Invariants

- **I1.** Every pass that changes the IR returns progress, and the driver relies on it: the cleanup loop iterates on it and `ir3_compile_shader_nir()` asserts that `ir3_dce` finds nothing after `ir3_sched_add_deps()`; `ir3_nir_lower_variant()` asserts the last `ir3_optimize_loop()` makes no progress. Symptom of a pass that lies: assertion in debug builds, dead code in release.
- **I2.** No `mov` may be added after `ir3_sched()` without thinking about delays: post-RA moves cost `nop`s that nothing reschedules except `ir3_postsched()` (`ir3-notes.rst`, "Shader Passes"). RA copies are the exception and are scheduled by postsched.
- **I3.** An instruction is never both an `(ss)` and a `(sy)` producer (`ir3_validate()`, `6a25f45fb35`). Symptom: wrong-hazard sync, garbage under load.
- **I4.** Booleans are 0 or 1 in 16-bit registers (`bool_type` U16 on A5xx and later); `nir_lower_undef_to_zero` in `ir3_context_init()` keeps 1-bit undefs valid. Symptom: `inot` lowered to `sub(1, x)` gives wrong values.
- **I5.** Within a register-interval tree, all members have the same half-ness (assert in `interval_insert()`, `ir3_ra.c`). A bitcast between half and full is therefore a real copy.
- **I6.** Values in one merge set use one spill slot, and spill and RA compute pressure the same way (`ir3_spill.c` header). Symptom of divergence: "reg pressure calculation was wrong!" in `compress_regs_left()`; the same message was hit for a related cause, a non-merged full file sized below the spilled pressure with `spillall` on A3xx–A5xx, fixed by `93cf589e450` `[log]`.
- **I7.** The binning VS never changes the const layout: its `const_state` belongs to the draw variant and is read-only in `ir3_nir_lower_ubo_loads()`. Symptom: binning and draw pass read different consts.
- **I8.** The early preamble touches no GPRs and nothing non-speculatable (`ir3_legalize()`, `ir3_nir_is_preamble_speculatable()`). Symptom: page faults with no waves running.
- **I9.** `ir3_legalize_relative()` must run before `ir3_lower_subgroups()`, because it assumes `a0.x` is loaded first in each block (its header comment).

## Pitfalls

- **P1.** A jump removed by `opt_jump()` took its `(ss)(sy)` with it, so the next block read texture or `ldg` results unsynchronised; on an Adreno 740 a barrier followed by a loop returned garbage in every invocation `[log]` `a4a7807c0c5` (written 30 Nov, landed 2 Dec 2026). Any pass that deletes an instruction after `legalize_block()` must move its sync flags; `b2a44da9e94` fixed the same for removed `predt`/`predf` ("frame instability in Devil May Cry 5 and Resident Evil 3").
- **P2.** Local atomics, `resinfo`/`resbase` and non-ALU writes to shared registers were classed with the wrong sync bit (`046f0aea54f`, `923686d15f1`, `5d986098594`, Nov 2026) `[log]`. When adding an opcode, update `is_ss_producer()`/`is_sy_producer()` and the soft delays.
- **P3.** `alias.tex` cannot take array sources (`1446d7f9e75`, "a validation error in Enshrouded"), relative or shared sources (`has_valid_alias_flags()`), immediate-offset `isam`, or descriptor-prefetch `sam` (`supports_alias_srcs()`) `[log]`.
- **P4.** The delay table is tested only on an A630: `src/freedreno/ir3/tests/delay.c` creates its compiler for `gpu_id = 630`. A delay change for A7xx or A8xx passes `ir3_delay_test` without being checked `[inferred]`.
- **P5.** Predicating large blocks costs more than branching when the condition is uniform within a wave (`65362a9c386`); predication also must not contain anything that becomes control flow (`vote_all`/`vote_any`, `5e4a7d01fe3`; `getlast`, `a35f26a9837`) `[log]`.
- **P6.** A workaround that counts instructions must count the right blocks: `a08a0b93ac5` fixed QCTDD13523866 filtering on `in_early_preamble`, which is set only later, in `ir3_legalize()` `[log]`.
- **P7.** Preamble consts are not uploaded by the command processor, so aligning them to `const_upload_unit` only wastes space (`2860cb49867`) `[log]`.
- **P8.** On gen8 the scalar ALU narrows GPR integers wrongly (`6f1faceb6ab`); any new copy-propagation into a shared `mov` must respect `has_salu_int_narrowing_quirk` `[log]`.
- **P9.** RA predicate merging must compare reloaded definitions, not only the original (`7e40a350598`, written 28 Nov, landed 2 Dec 2026, caught by the SSA-dominance check of `292c86ab261`) `[log]`.
- **P10.** `ir3_validate()`, `ir3_ra_validate()` and `ir3_lower_copies_validate()` are all compiled out under `NDEBUG`: test compiler changes with a debug build, or the checks never run.

## How to change it

- **Add a NIR lowering or option.** Put it in the stage it belongs to: once per NIR (`ir3_finalize_nir()`), once per shader (`ir3_nir_post_finalize()`), or per variant (`ir3_nir_lower_variant()`), and gate it on `compiler->gen` or a device property. If it needs a driver switch, add a field to `struct ir3_compiler_options` and set it in `tu_device.cc`. Exemplar: `1ae1558b894` (draw-id offset: option, pass in `ir3_nir.c`, driver param in `ir3_shader.h`, one line in `tu_device.cc`). Smallest exemplar: `d161978a18d` (one `nir_lower_subgroups` option, and three CI fails removed).
- **Add an instruction.** Opcode in `instr-a3xx.h`; bitset in the matching `src/freedreno/isa/` cat file (such as `ir3-cat2.xml`) with a `<gen>` range; lexer and parser (`ir3_lexer.l`, `ir3_parser.y`); a line in `src/freedreno/ir3/tests/disasm.c` (`INSTR_8XX` uses chip id `0x44050000`); then emission in `ir3_compiler_nir.c` and the NIR option that produces the op in `ir3_compiler_create()`. Exemplars: `23007dcb077` (`nir_op_bfm` to MGEN: 5 lines in three files) and `9d3102048e6` (gen8 cat2 encodings and tests).
- **Fix a legalisation rule.** `ir3_legalize.c` for flags and `nop`s, `ir3.h` predicates for which instructions produce what, `ir3_delay.c` for counts. Exemplars: `a4a7807c0c5` (12 lines, a reproducer in the message) and `046f0aea54f`.
- **Add a hardware quirk.** Name it in `quirk_names` (`freedreno_dev_info.py`), add the bit to `struct fd_dev_info` (`freedreno_dev_info.h`), set it on the right template in `freedreno_devices.py`, and test it with `IR3_QUIRK()`. Exemplar: `e582d67bc48` (QCTDD10204462, 13 lines in four files).

## How to check

```bash
# Unit tests (defined in src/freedreno/ir3/meson.build whenever src/freedreno is built, that is
# with a freedreno gallium or Vulkan driver or -Dtools=freedreno; not gated on -Dbuild-tests):
meson test -C build --suite freedreno ir3_disasm ir3_delay_test
# Compile real shaders without a GPU: drm-shim (file 11, section 12), e.g. for the A830:
bin/drm-shim.py a830 <command>          # -d adds IR3_SHADER_DEBUG=disasm
# One run per question:
IR3_SHADER_DEBUG=fs,optmsgs  ...        # IR after each pass, for fragment shaders
IR3_SHADER_DEBUG=spillall    ...        # exercise the spiller
IR3_SHADER_DEBUG=asmroundtrip ...       # assembler and disassembler agree
```

- **dEQP groups** that exercise ir3 hardest: `dEQP-VK.glsl.*` (built-ins, the narrowing bug of P8 was found in `dEQP-VK.glsl.builtin.function.integer.*`), `dEQP-VK.subgroups.*`, `dEQP-VK.compute.*`, `dEQP-VK.spirv_assembly.*`, `dEQP-VK.ssbo.*`, `dEQP-VK.ubo.*`, `dEQP-VK.tessellation.*`, `dEQP-VK.geometry.*`. CI runs the dEQP mustpass list `vk-main` on an A750, once in full and again in fractional runs with other settings such as forced GMEM (`src/freedreno/ci/deqp-freedreno-a750-vk.toml`); **no A8xx board is in CI at the pin** (`src/freedreno/ci/gitlab-ci.yml` lists A200 to A750 jobs only), so A8xx compiler changes are tested only by their authors.
- **shader-db statistics.** Merge requests quote "Totals from N (x% of M) affected shaders" with `MaxWaves`, `Instrs`, `CodeSize`, `NOPs`, `MOVs`, `COVs`, `Full`, `Half`, `(ss)`, `(sy)`, `(ss)-stall`, `(sy)-stall`, `Preamble inst`, `Constlen` and per-category counts (for example `65362a9c386`, `2860cb49867`). The statistics are defined in `src/util/shader_stats.xml` (`<isa name="Adreno">`, display names such as `MaxWaves`, `NOPs`, `(ss)-stall`, `Preamble inst`, `Constlen`) and are filled from `struct ir3_info` by `tu_GetPipelineExecutableStatisticsKHR()` (`tu_pipeline.cc`); some spellings in the messages (`Instrs`, `MOVs`, `COVs`, `CodeSize`) differ from the XML's (`Inst`, `MOV`, `COV`), so the report script renames them `[inferred]`. The fossil collection and the report script are outside the tree `[lead]`: the commit messages do not name them. A good result lowers instructions, nops and stalls without lowering `MaxWaves`.

## In flux at the pin

- **Sync producers and the scheduler** were reworked in November 2026 (`dad0b94da60`, `6a25f45fb35`, `9e285a37f99` "allow a0.x/a1.x writes to be scheduled earlier", `9fe3d908e7f`); `a4a7807c0c5` landed on 2 Dec (written 30 Nov). Re-read `is_ss_producer()` and `ir3_sched.c` before relying on details.
- **Descriptor prefetch limits** became per-GPU and per-stage on 25 Nov (`8d91b02391e`, written 24 Nov); only the A725 (`a7xx_gen1`) and the A740/A750/A830 values ("Measured on a740, a750 and a830") are set.
- **A8xx delay slots** use the A6xx defaults by decision (`02a4cc622d8`); if a later commit measures them, section 7 changes.
- **The mul2/div2 opcodes** (`<gen min="700"/>` in the XML) exist only in the assembler and disassembler (section 5).
- **A5xx catch-up** (`5b5d7c0835a`, `69a1e66ee29`, LDC on A4xx-A5xx `3fd60168682`) touched shared code in Nov 2026.

## Terms

- **Variant**: one compiled binary of an `ir3_shader` for one `ir3_shader_key`.
- **Binning variant**: the position-only VS used in the binning pass of tiled rendering.
- **Meta instruction**: an IR-only instruction (`OPC_META_PHI` and its kind) that vanishes by the end of RA.
- **Merge set**: SSA values RA tries to place in the same or overlapping registers.
- **mergedregs**: half registers alias the low halves of full registers (A6xx and later).
- **Shared register / uGPR**: a register with one value per wave (`r48`–`r55`), written by the scalar ALU.
- **`(ss)`, `(sy)`**: instruction bits that wait for outstanding short-latency (SFU, local memory) and long-latency (texture, global memory) results.
- **`(jp)`**: marks a reconvergence point. **`(ei)`**: end of varying input. **`(eq)`**: helper invocations may stop. **`(last)`**: last use of a source register (A7xx and later). **`(ul)`**: last use of `a0.x`.
- **Preamble**: per-draw code that computes uniform values into consts. **Early preamble**: a preamble that may run before waves launch.
- **Repeat group / `(rptN)`**: a scalarised vector op later merged into one repeated instruction.
- **Wave, fiber**: a hardware thread group and one of its lanes; `threadsize_base` fibers per single wave.
- **isaspec**: Mesa's XML ISA description that generates both encoder and decoder.
- **QCTDD number**: a Qualcomm defect id, used as the quirk's name.

## Not covered

- `ir3_a4xx.c`, A3xx–A5xx-only paths, the OpenCL kernel path and `fixup_tg4()`/`fixup_astc_srgb()`: read only enough to label them.
- The internals of `try_evict_regs()`, `compress_regs_left()`, the spiller's next-use distances, and `ir3_lower_parallelcopy.c` cycle breaking were not read line by line.
- `emit_tex()` and the texture-prefetch encoding limits (`ir3_nir_lower_tex_prefetch.c`), image and SSBO emission in `ir3_a6xx.c`, `ir3_ldg_stg.h`, and `ir3_nir_lower_io_offsets.c` beyond their headers.
- `ir3_reconvergence.c`'s algorithm, and how `(jp)` interacts with dual-wave dispatch in hardware.
- The ir3 code in `src/gallium/drivers/freedreno/ir3/` (the OpenGL driver's caller).
- Whether the A830's KGSL reports the ray-tracing fuse set: not read on the phone `[lead]`; `TU_DEBUG=startup` in a logged session would show the device's extensions, and Turnip appends " (raytracing disabled)" to the device name when `has_sw_fuse` is set and the fuse is off (`tu_device.cc`), so `vulkaninfo`'s `deviceName` answers it too.
- The external shader-db and fossil tooling that produces the statistics quoted in merge requests.

<!-- anchors-ignore: ir3-isa.c ir3-isa.h encode.h prog_isaspec_decode prog_isaspec_encode | generated at build time by src/freedreno/isa/meson.build -->

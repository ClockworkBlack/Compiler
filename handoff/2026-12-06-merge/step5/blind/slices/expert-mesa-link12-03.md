# expert/mesa, link 12: NIR, the shader IR Turnip compiles through, and what a release Turnip leaves out

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-mesa-link12-03.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WMD10 | `nir_opt_fp_math_ctrl` (`7c217e540cb`, merged 7 Mar 2026) strips signed-zero, Inf and NaN preserve bits that range analysis proves useless; its comment names DXVK, which "spam[s] float control restriction flags on all ALU instructions". ir3 runs it right before `nir_opt_algebraic` in every iteration of `ir3_optimize_loop()`. | [doc] | src | [expert/mesa/03](../../../../../expert/mesa/03-nir.md), section 7 | link 12 and link 14: a DXVK-specific shader optimisation; V30's base of 25 Apr 2026 has it [inferred, by date] |
| WMD1 | Mesa's AI rules moved through 2026: `AGENTS.md` was added by `015ae9847e` (merged 16 Sep 2026) and changed in seven more commits authored up to 7 Nov; the `LLM` trailers without a model name were made required by `cd876c445d8` (merged 22 Oct). Re-read both files before preparing a Mesa commit. | [doc] | src | [expert/mesa/02](../../../../../expert/mesa/02-contributing-and-style.md), "In flux at the pin" | link 12: dates WLD5 |
| WMD12 | ir3's optimisation loop (`ir3_optimize_loop()`, `src/freedreno/ir3/ir3_nir.c`) runs to a fixed point and is called from `tu_spirv_to_nir()`, from the link step inside `nir_opt_varyings_bulk()`, after soft-float lowering, and from ir3's finalize, post-finalize and per-variant steps; `GCM=1` or `GCM=2` adds global code motion (`debug_get_num_option("GCM", 0)`). | [doc] | src | [expert/mesa/03](../../../../../expert/mesa/03-nir.md), section 9 | link 12: one shader passes through the loop several times, part of Turnip's compile cost (D12.46) [inferred] |
| WMD8 | `NIR_DEBUG` (debug builds only) takes `clone`, `serialize`, `novalidate`, `extended_validation` ("can be very slow"), `progress_validation`, `invalidate_metadata`, `print` and per-stage `print_vs`, `print_fs` and others; `NIR_SKIP` names passes to skip (read once, `os_get_option("NIR_SKIP")` in `nir.h`). | [doc] | src | [expert/mesa/03](../../../../../expert/mesa/03-nir.md), section 6 | link 12: tools for a debug Turnip only (WMD3) |

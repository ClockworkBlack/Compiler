# 17 Dec: Turnip patch 0007 (a census of each shader) and the VKD3D-Proton render-pass switch not built

Facts from Turnip patch 0007 ([kit/turnip/README.md](../../kit/turnip/README.md), "Patch 0007") and [research 25](../../research/25-gpu-time-on-turnip/README.md), levers 6 and 8, in the chain's form. Staged, not in the chain. IDs use an SC prefix (SCD data, SCL logic, SCO open items) so they cannot collide with the memory research's MR lines, which another session is still adding to.

**Result first.**
- The two compute dispatches that take about 700 ms of each frame (MRD50) can now be read in the driver: patch 0007 logs each shader's registers, waves a core, private-memory stores and loads and workgroup size into `turnip-memory.log`, with compute shaders also under VKD3D-Proton's shader hash when `VKD3D_CONFIG=debug_utils` is set.
- Logging only, with the build ID pinned to F7spill1's, so the saved pipelines load.
- The VKD3D-Proton switch that would undo 3.2's render-pass fix around queries is not built: it would break the Vulkan spec to save time in the part of the frame that is not the cost.
- Built at the desk for a Linux host; not run on the phone.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| SCD1 | Turnip patch 0007 (on 0001–0006, Banners-AIO r2's tree): at shader upload, cached pipelines included, one line for every shader that has private-memory stores or loads, uses private memory, keeps 4 waves a core or fewer, or has 4,096 instructions or more (`TU_F7_SHADER_CENSUS=2`: every shader); at compute pipeline creation, one line for each compute shader whose module carries a debug name; a totals line every 500 shaders; lines capped by `TU_F7_SHADER_CENSUS_MAX` (4,000). It reads ir3's records only; the compiler and its options are unchanged | [doc] | [kit/turnip/README.md](../../kit/turnip/README.md), "Patch 0007" | link 12; MRO16 |
| SCD2 | VKD3D-Proton v3.2, `libs/vkd3d/state.c`, `d3d12_pipeline_state_create_shader_module`: under `VKD3D_CONFIG=debug_utils` each `VkShaderModule` it creates is named with `%016` `PRIx64` of the shader's `meta.hash`; `vkd3d_shader_hash` (`vkd3d_shader_main.c`) is FNV-1 over every byte of the DXBC container. When a stage is given by module identifier (no SPIR-V), no module is made, so there is no name. Read in the v3.2 source (`16ff748`), 17 Dec | [doc] | [kit/turnip/README.md](../../kit/turnip/README.md), "Patch 0007" | link 15 |
| SCD3 | VKD3D-Proton commit `1ddfcbe3` (2 Dec, in v3.2): `BeginQuery`, `EndQuery` (scoped and timestamp) and the start of an active query call `d3d12_command_list_check_render_pass_validation(list, NULL, true)`, so a suspended render pass is not resumed across a query command; its message cites the Vulkan spec ("No action or synchronization commands, or other render pass instances, are allowed between suspending and resuming render pass instances"). Six lines in `command.c`. Read in the commit, 17 Dec | [doc] | [research 25](../../research/25-gpu-time-on-turnip/README.md), section 4, lever 8 | link 15 |
| SCD4 | The runner's 16-digit program names are the first 16 hex digits of BLAKE3 over the title's own shader bytes, taken before translation (`crates/larp-gpu/src/pipeline.rs`, `shared_shader`); what reaches `CreateComputePipelineState` is the runner's translation, which VKD3D-Proton hashes with FNV-1 (SCD2). Read by the runner session in the runner's source on 17 Dec, not read again here | [doc] | [kit/xbox-series/runner/README.md](../../kit/xbox-series/runner/README.md) | link 15 |
| SCD5 | `LARP_CARD_TIMES` takes its times with D3D12 timestamp queries (`EndQuery`, `TIMESTAMP`) per host list at each change of kind, and with the sums on, at each change of pipeline inside a list; runner f7.6's `LARP_F7_GPU_TIMES=1` takes marks only where the target set changes, at render-pass boundaries. Read by the runner session in the runner's source on 17 Dec, not read again here | [doc] | [kit/xbox-series/runner/README.md](../../kit/xbox-series/runner/README.md) | link 15; MRD50 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| SCL1 | For each of the two programs, 8 waves a core or more with no private stores or loads means registers are not the limit, so the cost is the work itself (group counts times its loops) and the fix is in what is dispatched (runner f7.7's every-nth-frame or drop switches); few waves, or many stores and loads, makes the compiler a lever a driver change could move without touching the game [inferred] | SCD1, MRL36 | link 12; link 15 |
| SCL2 | **Answered by SCD4 (17 Dec): the names do not match; match by workgroup size and the one-dispatch-a-frame shape.** VKD3D-Proton's FNV-1 hash and the runner's 16-digit program names are not known to be the same hash: a named census line that carries `715da27a0501263f` or `5ff1c28eb25904c0` shows they are; otherwise the match is by workgroup size against runner f7.7's `LARP_F7_PROGRAM_INFO` numthreads [inferred] | SCD2, SCD1 | link 15 |
| SCL3 | Undoing `1ddfcbe3` would hand Turnip command streams the spec forbids, and its gain is bounded by the render passes around queries, inside the 100 to 250 ms a frame that is not the two compute dispatches: not built (research 25, lever 8). Reopen only if a run with both programs skipped leaves draws as the cost and the title issues queries inside render passes | SCD3, MRD50, MRL36 | link 15 |
| SCL4 | **Answered by SCD5 (17 Dec): it does use timestamp queries, so the 05:42 run's per-pipeline draw figures may be inflated on this tiled GPU and are not to be leaned on; its two compute figures stand.** If `LARP_CARD_TIMES=1` takes its times with D3D12 timestamp queries, then under `1ddfcbe3` each one also stops a render pass from resuming, so that run's draw costs may be a little higher than without it; its compute costs are not affected [inferred; how the runner times is unread] | SCD3, MRD50 | link 15 |

## Open items

| ID | What it needs | What we expect, and why |
|---|---|---|
| SCO1 | One cool, unplugged world run of three minutes or more on the F7mem6census build, with `VKD3D_CONFIG=debug_utils` and `F7_KEEP_PIPELINES=1` (the app does not map the new build's own ELF note yet); read `turnip-memory.log` for `shader of compute pipeline cs named` and the `shader census:` totals | Both programs' lines, with registers and waves; which of SCL1's two cases holds is open. Research 25 (lever 6) expects a few shaders with 2 to 4 waves and thousands of spill operations [inferred]; nothing has measured it |
| SCO2 | Runner f7.7's `LARP_F7_PROGRAM_INFO=715da27a0501263f,5ff1c28eb25904c0` in the same run or the next | Numthreads equal to one census line's workgroup each, which names the pair, as the hashes differ (SCD4); the runner session may add the FNV-1 of the translated shader to that line, which would name them outright |

# Turnip's tiled rendering: render passes, GMEM against sysmem, binning, LRZ

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** a game renders wrongly only on Turnip, or only in one rendering mode; frame time depends on resolution or on the number of attachments; you need to know why a render pass ran tiled or direct; LRZ is disabled and you want to know why; you are changing `tu_pass.cc`, `tu_autotune.cc`, `tu_lrz.cc` or the render-pass half of `tu_cmd_buffer.cc`.
> **Read first:** [05](05-turnip-architecture.md) and [06](06-turnip-command-stream-and-state.md) (command streams and draw state); for the Windows path on the phone, [the stack file](../01-stack-on-the-fold7.md).
> **Covers:** `src/freedreno/vulkan/` (`tu_pass.cc`, `tu_cmd_buffer.cc`, `tu_util.cc`, `tu_autotune.cc`, `tu_lrz.cc`, `tu_dynamic_rendering.cc`, `tu_query_pool.cc`, `tu_queue.cc`, `tu_tile_config.cc`), `src/freedreno/common/` (`fd6_gmem_cache.h`, `freedreno_devices.py`, `freedreno_lrz.h`), `src/freedreno/fdl/freedreno_lrz_layout.h`, `docs/drivers/freedreno/`, and DXVK's `dxvk_context.cpp` at `736e80bedeb4` for how it drives Turnip.

## 1. The model in one screen

Adreno renders either **tiled** (GMEM mode: each screen tile is rendered in on-chip memory, then written out) or **direct** (sysmem mode: draws write the images in memory). Turnip does not know which it will use while the application records. So it records every draw of a render pass once, into `draw_cs`, and decides only when the pass ends:

```text
vkCmdBeginRendering / BeginRenderPass   tu_choose_gmem_layout(): GMEM layout and tile config
  subpass begin                         loads and clears for BOTH modes, each under its own condition
  draws, ClearAttachments, queries      appended to cmd->draw_cs (an IB2, not run yet)
vkCmdEndRendering / EndRenderPass       tu_cmd_render() -> use_sysmem_rendering()
  sysmem:  tu_cmd_render_sysmem()       run draw_cs once
  GMEM:    tu_cmd_render_tiles()        binning pass (draw_cs in visibility mode, if useful),
                                        then per tile: tile select, draw_cs, tile_store_cs
```

- **Replay is the contract.** `draw_cs` runs once per tile plus once for binning, so everything in it must give the same result when run many times (queries accumulate per tile; transform feedback forces hardware binning).
- **The decision** (`use_sysmem_rendering()` in `tu_cmd_buffer.cc`) takes hard rules first (attachments do not fit, tessellation, feedback loops, barriers), then asks the autotuner (`tu_autotune::get_optimal_mode()`). The autotuner's default, when it cannot decide, is sysmem.
- **For DXVK and vkd3d-proton, drirc sets the autotuner to `prefer_sysmem`** (`00-turnip-defaults.conf` at the pin; the entry dates from April 2026, when it was in `src/util/00-mesa-defaults.conf`, and moved with the Turnip entries into `00-turnip-defaults.conf` on 28 May 2026, `85ac866f5e`; the file went to `src/freedreno/vulkan/` with `83ea927432`, 29 Jun 2026). With a Turnip that has this entry, nearly every render pass of a Windows game runs direct unless a rule forces GMEM. GMEM-only machinery (binning, tile loads and stores) then costs nothing, and LRZ, the CCU and UBWC carry the performance. Whether the phone's fork build has the entry is a [lead] (section 4).
- **DXVK on Turnip records each render pass into a secondary command buffer** and executes it inside a dynamic render pass. The secondary does not know the GMEM layout, which changes how clears inside it are done (section 10).
- **LRZ** (a low-resolution depth buffer that rejects hidden fragments before shading) works in both modes on parts with `has_lrz_feedback` (from `a6xx_gen3` on in `freedreno_devices.py`: among them the A621, A623, A650, A660, every A7XX and A8XX). It is turned off for the draw, for the rest of the pass, or for the next pass, by the rules in section 9.

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/freedreno/vulkan/tu_pass.cc` | Render-pass objects: attachments, load/store flags, GMEM allocation, dependencies; the dynamic-rendering pass | `tu_CreateRenderPass2()`, `tu_setup_dynamic_render_pass()`, `tu_render_pass_gmem_config()` |
| `src/freedreno/vulkan/tu_pass.h` | `struct tu_render_pass`, `struct tu_render_pass_attachment`, `struct tu_subpass`, `enum tu_gmem_layout` | |
| `src/freedreno/vulkan/tu_cmd_buffer.cc` | Begin/end, the mode decision, binning, per-tile replay, secondaries, suspend/resume merging | `tu_cmd_render()`, `use_sysmem_rendering()`, `tu_cmd_render_tiles()`, `tu_CmdExecuteCommands()` |
| `src/freedreno/vulkan/tu_util.cc` | Tile size and count, VSC pipes, tile divisor; the `TU_DEBUG` table | `tu_tiling_config_update_tile_layout()`, `tu_framebuffer_get_tiling_config()` |
| `src/freedreno/vulkan/tu_autotune.cc` | GMEM-or-sysmem heuristics, render-pass history, preemption tuning | `tu_autotune::get_optimal_mode()` |
| `src/freedreno/vulkan/tu_clear_blit.cc` | Tile loads, stores, resolves, in-pass clears | `tu_choose_gmem_layout()`, `tu_load_gmem_attachment()`, `tu_store_gmem_attachment()`, `tu_CmdClearAttachments()` |
| `src/freedreno/vulkan/tu_lrz.cc` | LRZ rules and emission | the comment at the top, `tu6_calculate_lrz_state()` |
| `src/freedreno/vulkan/tu_dynamic_rendering.cc` | Merging suspend/resume chains that span command buffers, at submit | `tu_insert_dynamic_cmdbufs()` |
| `src/freedreno/vulkan/tu_query_pool.cc` | Queries recorded inside `draw_cs` | `emit_begin_occlusion_query()`, `emit_end_occlusion_query()` |
| `src/freedreno/vulkan/tu_queue.cc` | The device-wide visibility-stream buffer, patched in at submit | `resolve_vis_stream_patchpoints()` |
| `src/freedreno/vulkan/tu_tile_config.cc`, `tu_subsampled_image.cc` | Fragment density map: per-bin scale, bin merging, subsampled images | `tu_calc_tile_config()` |
| `src/freedreno/common/fd6_gmem_cache.h` | How much GMEM is left after the CCU and vertex caches, per generation | `fd6_calc_gmem_cache_offsets()` |
| `src/freedreno/vulkan/00-turnip-defaults.conf`, `tu_drirc_gen.py` | Per-application options, the option list | the `DXVK\|vkd3d` engine entry |
| `docs/drivers/freedreno/hw/lrz.rst`, `docs/drivers/freedreno/fdm.rst` | Hardware notes on LRZ, FDM design notes | |

## 3. Recording a render pass

**Where things go** (`src/freedreno/vulkan/tu_cmd_buffer.cc`):

| Stream | Holds | Runs |
|---|---|---|
| `cmd->draw_cs` | Subpass-begin loads and clears, state, draws, in-pass clears, query packets, stores of non-final subpasses | Once in sysmem; in GMEM once for binning and once per tile |
| `cmd->draw_epilogue_cs` | Work for after the pass, such as query availability writes | Once, after the tiles |
| `cmd->tile_store_cs` | Stores and resolves of the last subpass, built at end of pass by `tu6_emit_tile_store_cs()` | Once per tile, after `draw_cs` |

- **Loads and clears are recorded for both modes.** `tu_emit_subpass_begin()` calls `tu_emit_subpass_begin_gmem()` and `tu_emit_subpass_begin_sysmem()`. Each wraps its packets in `CP_COND_EXEC` on the render mode, so only the half that matches the final decision runs. On chips with `has_generic_clear` (A750 and A8XX) `tu7_emit_subpass_clear()` emits one clear for both.
- **Why at subpass begin, not render-pass begin:** the comment above `tu_emit_subpass_begin()` points to `VK_ATTACHMENT_DESCRIPTION_MAY_ALIAS_BIT`: a load may depend on what an aliased attachment stored at the end of an earlier subpass.
- **Stores of the last subpass go into their own stream**, built at the end (`tu_cmd_render_tiles()`). The comment above `tu6_emit_gmem_stores()` gives the reason: IB2 skipping may leave `draw_cs` early, and stores inside it would be skipped too, so a separate `tile_store_cs` keeps skipping on for the common single-subpass pass. Stores of earlier subpasses do go into `draw_cs`, which is why step 4 below turns skipping off for them; resolves come before stores.

**Building a render pass object** (`src/freedreno/vulkan/tu_pass.cc`, `tu_CreateRenderPass2()`), in this order:

1. Patch input attachments (`tu_render_pass_patch_input_gmem()`). An input attachment that nothing in the pass wrote earlier is read from memory, not GMEM, which avoids a cache invalidate per tile. A feedback loop or a cleared input attachment sets `patch_input_gmem` and `feedback_invalidate`.
2. Find feedback loops (`tu_render_pass_check_feedback_loop()`), then optimise MSRTSS resolves (`tu_render_pass_opt_resolve_unresolve()`).
3. Drop clear and load for attachments that never live in GMEM.
4. `tu_render_pass_check_ib2_skip()`: a store of an attachment whose last use is not the final subpass, or any resolve in a non-final subpass, turns IB2 skipping off.
5. `tu_render_pass_cond_config()`, `tu_render_pass_gmem_config()` (section 6), `tu_render_pass_bandwidth_config()`, views.
6. Explicit, then implicit, dependencies. `tu_render_pass_add_subpass_dep()` ignores self-dependencies (the barrier is handled when `vkCmdPipelineBarrier` is recorded). For any other dependency that `vk_subpass_dependency_is_fb_local()` (`src/vulkan/runtime/vk_render_pass.h`) rejects, it logs "Disabling gmem rendering due to invalid subpass dependency" and sets every `gmem_pixels[]` to 0. That test passes external dependencies, and otherwise requires framebuffer-space stages only and `VK_DEPENDENCY_BY_REGION_BIT`. The comment in `tu_pass.cc` gives the reason: GMEM rendering is the sysmem order with each draw split into one copy per tile and the copies slid past each other, and only a by-region, framebuffer-space dependency allows that.

`TU_DEBUG=dynamic` sends `vkCreateRenderPass2` to `vk_common_CreateRenderPass2`, which emulates the pass with dynamic rendering; CI runs `dEQP-VK.renderpass2.*` that way.

**Dynamic rendering** builds the same structures per `vkCmdBeginRendering` in `tu_setup_dynamic_render_pass()`, with at most a main subpass and a custom-resolve subpass. It runs steps 4 and 5 only. Colour attachments get `gmem = true` and resolve targets `gmem = false`. Every input-attachment slot gets `patch_input_gmem = true`: the comment says the driver cannot know whether an attachment is written before it is read, so the optimisation of step 1 is lost. Feedback loops are not found from layouts here: they come from pipeline flags and dynamic state (section 4).

**Lazily allocated memory** is backed by `tu_allocate_transient_attachments()` at end of pass: always for sysmem, and for GMEM only if the attachment is loaded, stored or is the LRZ image. So a transient attachment saves memory only while every pass that uses it runs tiled [inferred].

## 4. Choosing GMEM or sysmem

`tu_cmd_render()` (`src/freedreno/vulkan/tu_cmd_buffer.cc`) calls `use_sysmem_rendering()` once per render pass, or once per suspend/resume chain. The checks, in order; the first that applies wins:

| # | Condition | Result | `force_render_mode_reason` |
|---|---|---|---|
| 1 | `TU_DEBUG(SYSMEM)` | sysmem | "TU_DEBUG(SYSMEM)" |
| 2 | `!tiling->possible` (some `gmem_pixels[]` is 0, or no tile size fits) | sysmem | "Can't fit attachments into gmem" |
| 3 | A render area (each layer's, with per-view areas) is empty | sysmem | "Render area is empty" |
| 4 | `rp.has_tess`: a bound pipeline has tessellation | sysmem | "Uses tessellation shaders" |
| 5 | `rp.disable_gmem` (below) | sysmem | set where the flag is set |
| 6 | Transform feedback used and hardware binning impossible | sysmem | "XFB is incompatible with non-hw binning GMEM rendering" |
| 7 | A primitives-generated query in or around the pass, binning impossible | sysmem | "QUERY_TYPE_PRIMITIVES_GENERATED is incompatible…" |
| 8 | `TU_DEBUG(GMEM)` | GMEM | "TU_DEBUG(GMEM)" |
| 9 | Binning would be useful (more than 2 tiles) but impossible | sysmem | "Too many tiles and HW binning is not possible" |
| 10 | `tu_autotune::get_optimal_mode()` (section 5) | either | the autotuner's reason, or none if it chose freely |

So `TU_DEBUG=gmem` cannot override rows 2 to 7.

**What sets `rp.disable_gmem`** (all in `tu_cmd_buffer.cc`):

- `tu_pipeline_update_rp_state()`: a bound pipeline whose `feedback_loop_may_involve_textures` is set ("VK_EXT_attachment_feedback_loop_layout may involve textures"). The pipeline copies it from the runtime's `feedback_loop_not_input_only` (`src/vulkan/runtime/vk_graphics_state.c`), which is true when the pipeline is created with `VK_PIPELINE_CREATE_2_COLOR_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT` or `VK_PIPELINE_CREATE_2_DEPTH_STENCIL_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT` (and feedback-loop enable is not dynamic state). The comment says why: the loop may read the attachment through a sampled image, and Turnip cannot point descriptors at GMEM. It expects DXVK to wrap the few such draws in their own passes.
- The draw-time dynamic state `MESA_VK_DYNAMIC_ATTACHMENT_FEEDBACK_LOOP_ENABLE` with any aspect set.
- `tu_barrier()` inside a pass whose source or destination stages include anything outside fragment shader, early and late tests and colour output ("Non-framebuffer-space barrier").
- `tu_CmdBeginConditionalRenderingEXT()` inside a pass on parts with `predicated_binning_quirk`.

**The cost of each mode** [inferred from the code]. Sysmem: one pass over `draw_cs`; every fragment's colour and depth traffic goes through the CCU to memory. GMEM: a binning pass that runs the vertex work of every draw once more, then per tile a replay of `draw_cs` with its state, plus a load and a store of each attachment for the tile area. `tu_render_pass_bandwidth_config()` models the attachment part per pixel: GMEM counts `cpp` once for a load and once for a store; sysmem counts `cpp` for a clear and `cpp + cpp/samples` for a resolve.

**DXVK and vkd3d-proton get `prefer_sysmem`.** The engine entry in `src/freedreno/vulkan/00-turnip-defaults.conf`:

```xml src=src/freedreno/vulkan/00-turnip-defaults.conf
        <engine engine_name_match="DXVK|vkd3d">
...
                DX games almost always tend to prefer SYSMEM over GMEM, so we just hardcode
                this for DXVK and VKD3D-Proton.
            -->
            <option name="tu_autotune_algorithm" value="prefer_sysmem" />
```

It came in `3002d77dfdd` (written 12 Mar 2026, landed 6 Apr), whose message says PC games "tend to almost always run far better in SYSMEM due to the high FS complexity" [log]. DXVK names its engine "DXVK" in `VkApplicationInfo` (`dxvk_instance.cpp`), so the match applies to every DXVK game [src, DXVK tree]. Whether the phone's Turnip build contains this commit depends on the upstream base of the fork [lead: [the stack file](../01-stack-on-the-fold7.md) dates the phone's build 1 May 2026, after the landing; check the fork's history].

## 5. The autotuner

`struct tu_autotune` (`src/freedreno/vulkan/tu_autotune.h`, `tu_autotune.cc`) picks the mode for row 10, and, only in preemption mode, a tile-size divisor.

**Configuration.** `get_env_config()` runs once per process (a static `std::once_flag`).

| Control | Values | Default |
|---|---|---|
| `TU_AUTOTUNE_ALGO` (environment), else drirc `tu_autotune_algorithm` | `bandwidth`, `profiled`, `profiled_imm`, `prefer_sysmem`, `prefer_gmem`; anything else warns "Unknown TU_AUTOTUNE_ALGO" and keeps the default | `bandwidth` (`algorithm::BANDWIDTH`) |
| `TU_AUTOTUNE_FLAGS` (environment only) | `big_gmem`, `tune_small`, `preempt_optimize` | none |

`preempt_optimize` is dropped unless `max_draw_states > TU_DRAW_STATE_AT_WRITE_RP_HASH` and the CP perf counters `PERF_CP_PREEMPTION_REACTION_DELAY` and `PERF_CP_ALWAYS_COUNT` can be reserved (`get_supported_mod_flags()`, the constructor). `TU_DEBUG=startup` logs the final configuration ("TU_AUTOTUNE: …").

**`get_optimal_mode()`, in order:**

1. Forced GMEM: `rp.sysmem_single_prim_mode` ("Uses SINGLE_PRIM_MODE, which is expensive in sysmem"), `pass->has_fdm`, `pass->has_msrtss` (`25d1489966d`).
2. Forced sysmem, the safe default: the command buffer is `SIMULTANEOUS_USE`, or the pass has fewer than 5 draws and no recorded latency spike ("Too few draws to tune"), unless `tune_small`. The comment calls a wrong sysmem choice "far less impactful" than a wrong GMEM one, and says small passes are too hard to hash well enough to recognise across command buffers. The commit that added the threshold says "5 or fewer" (`bf2777c0130`), as does the comment on `TUNE_SMALL`; the code says `drawcall_count < 5`, and the code wins.
3. Early answers without hashing: `big_gmem` with 10 or more draws gives GMEM; `prefer_gmem` gives GMEM; `prefer_sysmem` gives sysmem. With `preempt_optimize` these are taken after the history lookup instead, so a latency-sensitive pass can still get GMEM.
4. Otherwise hash the pass, find or create its history, and run `profiled` or `bandwidth`.

The `enabled` member is initialised true and nothing at the pin clears it, so "Autotuner is disabled" never appears.

**The render-pass key** (`rp_key`): an XXH3 hash of the framebuffer width, height and layers and, per attachment, the image's creation `id`, the view offset and the four load/store flags. Image IDs replaced IOVAs in `af16b1ceb1e` so a trace replay hashes the same [log]. A second identical pass in one command buffer gets a different key, seeded by its occurrence count (`generate_rp_key()`). The source comment names the weakness: a translation layer such as DXVK may split one logical pass differently from frame to frame, and then histories do not match.

**Measurements.** Results are read on the CPU when a later submit calls `on_submit()` (`process_entries()`), not at end of pass. `bandwidth` uses `ZPASS_DONE` sample counts; `profiled` uses GPU timestamps of the whole pass (the binning pass included since `79e16e72329`); preemption mode adds per-tile timestamps.

**`bandwidth`** (`rp_history::bandwidth_algo`): per-pass attachment cost times pixels, plus an estimate of draw traffic = mean samples passed (an exponential average, alpha 0.1) × the average per-draw bytes per sample. The per-draw figure is summed at each draw from colour bandwidth, depth cpp once for test and once for write, and stencil cpp twice when stencil test is on. GMEM's figure is `(gmem*11 + draws)/10`; the comment calls 11 and 10 "randomly chosen". Sysmem wins ties.

**`profiled`** (`rp_history::profiled_algo`): a per-pass probability of picking sysmem, 0 to 100, starting at 50, and a seeded random draw per pass instance.
- Until both modes have 5 samples, it biases toward the less-tried mode (80 or 20).
- Then it steps by 5 within 5..95 and by 1 out to 1..99, toward the faster mode. Each mode's time is kept as a slow and a fast exponential average (alpha 0.1 and 0.5); when the fast one deviates from the slow one by 0.3 or more of the slow one, the result is the slow one moved 30% of the way toward the fast one, which damps spikes (`adaptive_average::get()`).
- It locks the mode for good when the probability is at 1 or 99, both modes have 15 samples, the slower mode takes at least 1 ms, they differ by 30% or more, and the same mode has been winning for 30 s (`da089bf741b`).
- `profiled_imm` decides after one sample of each mode, for CI replays.

**`preempt_optimize`**: a pass becomes latency-sensitive when the CP measures a preemption delay of 1.5 ms or more against its hash (`process_batch_preempt_data()`), or when its average GMEM tile takes more than 1.5 ms. A sensitive pass is forced to GMEM ("High preemption latency risk"), since tiling breaks long draws up. Its divisor then steps up while tiles take more than 1.5 ms (to `TU_GMEM_LAYOUT_DIVISOR_MAX`, 6), steps down when they take under a quarter of that (not within 10 s of a step up), and the pass stops being sensitive when tiles take under a tenth at divisor 1, 30 s after the last change. `get_tile_size_divisor()` returns 1 whenever this mode is off.

**Memory.** At most 1024 histories are kept loosely: every 10 s, the oldest unreferenced ones beyond that are reaped (`reap_old_rp_histories()`).

**Weaknesses, from the code** [inferred]: small passes are not tuned at all. A hash that changes each frame starts a new history each frame: `profiled` then stays at 50/50, and `bandwidth` has no sample count, so it compares attachment traffic alone, which favours sysmem. Both learned algorithms need several frames, so the first frames of a scene run on a guess. And `prefer_sysmem` skips all of it for DXVK.

## 6. GMEM allocation and tile layout

**How much GMEM there is.** The kernel reports the size (on KGSL, `info.gmem_sizebytes` in `src/freedreno/vulkan/tu_knl_kgsl.cc`); the environment variable `TU_GMEM` overrides it; `fd_dev_check_gmem_size()` warns when the device table disagrees (`a959556e649`). `fd6_calc_gmem_cache_offsets()` (`src/freedreno/common/fd6_gmem_cache.h`) then carves out what the hardware caches in GMEM during tiled rendering and returns `usable_gmem_size_gmem`:

| Generation | Carved from the top of GMEM in GMEM mode | Returned |
|---|---|---|
| A6XX, A7XX without the attribute buffer | Colour CCU (and depth CCU below it, for custom resolves) | the whole size |
| A7XX with `has_gmem_vpc_attr_buf` (A750) | Vertex attribute buffer, then colour CCU, then depth CCU | below the attribute buffer |
| A8XX | Per CCU: BV position, attribute, position buffers, colour CCU, depth CCU | below all of them |

**Two layouts** (`enum tu_gmem_layout`, `src/freedreno/vulkan/tu_pass.h`): `TU_GMEM_LAYOUT_FULL` uses the usable size; `TU_GMEM_LAYOUT_AVOID_CCU` stops below `color_ccu_offset` (and below `depth_ccu_offset` when a custom resolve writes depth or stencil, `6b89caf0e02`). AVOID_CCU is needed when a store or resolve goes through the CCU instead of a blit event: `tu_choose_gmem_layout()` in `tu_clear_blit.cc` picks it for FDM, an unaligned store, an S8_UINT store, a resolve that `blit_can_resolve()` refuses, a custom resolve, or a resolve between views of different mutability. On A8XX the usable size already lies below the CCU, so both layouts are the same size [inferred from the table above].

**Allocation** (`tu_render_pass_gmem_config()` in `src/freedreno/vulkan/tu_pass.cc`), for each layout:

1. Unit: `gmem_align = 8 × tile_align_w × tile_align_h` bytes, from the device table. If an attachment has `cpp == 1` (or is single-sampled D32S8, for its stencil plane) and `tile_align_w % 64 != 0`, the pass's `tile_align_w` doubles and the per-allocation block alignment shift drops from 3 to 2, because a texture pitch must be a multiple of 64 for the attachment to be read as an input attachment. The unit itself does not change; tiles of that pass become multiples of the doubled width (192 on the Adreno 830).
2. Attachments whose subpass ranges do not overlap share an allocation of the same or the next larger `cpp` (`tu_gmem_alloc()`). D32S8 gets a second allocation for stencil with `cpp` = samples.
3. Blocks are split in proportion to `cpp`; `gmem_pixels[layout]` is the smallest `nblocks × gmem_align / cpp`. A layout that does not fit gets 0 (`d8169d64a40`). With no GMEM attachments at all, 1024×1024.

**Tile size** (`tu_tiling_config_update_tile_layout()` in `src/freedreno/vulkan/tu_util.cc`), per framebuffer and layout:

- Walk every width that is a multiple of `pass->tile_align_w` up to the smallest of the aligned framebuffer width, `tile_max_w` and the framebuffer's `max_tile_w_constraint`; height = `gmem_pixels / (width × layers)`, capped and rounded down to `tile_align_h`. Then even the height out over the rows.
- Choose the fewest tiles, then the squarest. With FDM, a tile more than twice as wide as tall, or the reverse, adds 1000 to the count it is judged by, because long tiles would distort the density map.
- With more than one layer or view, `tile_align_h` grows until a layer's stride (`tile_align_h × tile_align_w × min_cpp`) is a multiple of 4096 bytes, because the register that takes the layer offset ignores the low 12 bits.
- `TU_DEBUG=forcebin` asks for at least two tiles each way.

**The divisor.** `tu_framebuffer_get_tiling_config()` returns `fb->tiling[TU_GMEM_LAYOUT_COUNT × (divisor − 1) + layout]`, dividing the tile by 1 to 6. A level falls back to the one before when tiling stops being possible, when binning becomes useful but impossible, or above 100 tiles. FDM requires divisor 1 (an assert). The levels are filled in order since `5000d6644db`.

**Worked numbers for the Adreno 830** [inferred: the code above re-run in a script on the table values, not measured]. The table gives 12 MiB of GMEM, 6 CCUs, `tile_align_w` 96, `tile_align_h` 32 (`freedreno_devices.py`). With `a8xx_gen1` and `a8xx_vpc_cache_lg`, 6 × (32 + 48 + 24 + 16 + 256) KiB is carved out, leaving 10,272,768 bytes, exactly 418 units of 24,576 bytes.

| Attachments | `gmem_pixels` | Tiles at 1920×1080 |
|---|---|---|
| RGBA8 + D24S8 | 1,284,096 | 2 of 1056×1088, so no binning |
| RGBA16F + D24S8 | 854,016 | 3 of 768×1088 |
| 4 × RGBA8 + D24S8 | 509,952 | 5 of 384×1088 |
| RGBA8 + D24S8, 4× MSAA | 319,488 | 7 of 288×1088 |

The kernel's GMEM size is what counts on the phone, so these figures hold only if it reports 12 MiB [lead: with a build that has `a959556e649`, the log line "kernel reports %u bytes of GMEM for %s, the device table says %u" (`fd_dev_check_gmem_size()`, a warning, printed only on a mismatch) gives the kernel's figure; `TU_DEBUG=startup` does not print the GMEM size on KGSL].

## 7. Binning, the visibility stream and concurrent binning

**Binning** runs `draw_cs` once in visibility mode (`tu6_emit_binning_pass()` in `src/freedreno/vulkan/tu_cmd_buffer.cc`: `RM6_BIN_VISIBILITY`, `FD_VSC_BINNING_START` … `FD_VSC_BINNING_END`). The hardware writes, per VSC pipe, which draws touch which tile. Each tile pass then skips draws and IBs that miss it.

- **When it runs** (`use_hw_binning()`): always with transform feedback or a primitives-generated query (those must count once, not per tile); otherwise when `binning_possible && binning_useful`.
- **Useful** means more than 2 tiles (`tu_tiling_config_update_binning()`); `forcebin` and `nobin` override it.
- **Possible** means the tiles fit `num_vsc_pipes` pipes with at most 32 tiles per pipe (`tu_tiling_config_update_pipe_layout()`, `is_hw_binning_possible()`). Pipes start at one tile and grow by one tile along their shorter side until the pipe count fits. With FDM and `has_bin_mask`, pipes are 4×8 tiles, because bins can only be merged within one visibility stream.
- **Without binning but with binning possible**, `tu6_tile_render_begin()` writes all ones to `VSC_CHANNEL_VISIBILITY`, so every conditional load and store runs.
- **IB2 skipping** (`CP_SKIP_IB2_ENABLE_GLOBAL`) is enabled after binning only with `allow_ib2_skipping`. The comment says its effect is one "we struggle to even measure".

**The visibility stream buffer.** Pitches start per pipe at `0x1000 + VSC_PAD` for draws and `0x4000 + VSC_PAD` for primitives (`VSC_PAD` is 0x40; `gmem_warmup` starts at `0x4000` and `0x80000`, `tu_device.cc`).
- `emit_vsc_overflow_test()` makes the GPU write the pitch to `vsc_draw_overflow` or `vsc_prim_overflow` when a pipe's stream reached `pitch − VSC_PAD`.
- The next `tu6_lazy_init_vsc()` on the CPU doubles the payload ("VSC draw stream overflow, increasing pitch to %u"). Pitches only grow and are per device.
- The overflow is found only after the fact, for later passes: `099ba5d80e0` says "the previous execution that tried to use binning failed due to overflow" [log]. What the hardware drew for that pass is not described in the tree [lead].
- The buffer itself is device-owned. Command streams carry patch points for its address; `resolve_vis_stream_patchpoints()` (`tu_queue.cc`) sizes it at submit to the largest `vsc_size` in the submit and fills them in. It holds one stream, or with concurrent binning on A7XX and later up to `TU_MAX_VIS_STREAMS` (4), one per render pass in the submit. The comment there says a `BV_BR_OFFSET` of 0 can hang, so there is always at least one.

**Concurrent binning** (A7XX and later): the BV hardware thread runs binning for a later pass while BR renders an earlier one.
- It is **off by default** since `5529f15f31b` (landed 14 May 2026). drirc `tu_allow_concurrent_binning` turns it on; `TU_DEBUG=nocb` and `forcecb` override drirc (`tu_device.cc`).
- The commit's reason [log]: BV has fewer vertex-fetch resources than BR, binning there can be more than 50% slower, and desktop games almost never leave work to overlap with.
- Per pass it is also disabled (`tu7_emit_concurrent_binning_start()`, `tu7_emit_concurrent_binning_gmem()`), with the reason in `cbDisableReason`: "globally disabled" (the drirc default), "LRZ fast clear disabled" (LRZ can only be cleared by fast clear in BV), "partial LRZ fast clear" (the uncovered part needs a blit, which only BR can emit), a transform-feedback, primitives or vertex-statistics query running, "hw binning disabled".
- At run time it is turned off when BV is not far enough ahead of BR, by comparing timestamps written in BR and BV (the comment above the check in `tu7_emit_concurrent_binning_gmem()`).
- The code landed with `ea24dce5e37` (28 Oct 2025), on by default, so an upstream build from between those two dates bins concurrently [inferred from the log].

## 8. Loads, stores, clears and resolves

**How the Vulkan ops map** (`attachment_set_ops()` in `src/freedreno/vulkan/tu_pass.cc`):

| Op | Flag | In GMEM | In sysmem |
|---|---|---|---|
| `LOAD_OP_LOAD` | `load` | Copy the tile area from memory into GMEM | Nothing |
| `LOAD_OP_CLEAR` | `clear_mask` | Clear in GMEM (a blit event, or the generic clear) | Clear the image: a 2D blit, a 3D draw if multisampled, the generic clear on A750 and A8XX |
| `LOAD_OP_DONT_CARE`, `LOAD_OP_NONE` | none | Nothing: GMEM holds garbage | Nothing |
| `STORE_OP_STORE` | `store` | Write the tile to memory | Nothing (draws already wrote it) |
| `STORE_OP_DONT_CARE`, `STORE_OP_NONE` | none | Nothing | Nothing |

- D24S8 merges the stencil ops into `load`, `store` and `clear_mask`. If either aspect uses `STORE_OP_NONE` while the other stores, `load` is forced, so the untouched aspect survives the store.
- D32S8 keeps `load_stencil` and `store_stencil` apart (separate stencil plane); S8_UINT uses the stencil ops.
- drirc `tu_dont_care_as_load` turns DONT_CARE into LOAD, a workaround "for games that confuse these two load ops" (`tu_drirc_gen.py`); `00-turnip-defaults.conf` sets it for Kex Engine games and for Spilled!. Since `7eb79f07408` it no longer touches the internal MSRTSS and custom-resolve attachments.

**Conditional loads and stores** skip a tile's load or store when binning found no geometry in it (`tu6_emit_cond_for_load_stores()`). `tu_render_pass_cond_config()` allows a conditional load for an attachment that is loaded, not cleared and not resolved, and a conditional store for one that is stored and not cleared. At record time they also need binning to be possible and no write to the predicate in `draw_cs` (performance queries write it). It returns early on chips with `has_generic_clear`, because there an in-pass clear is not a draw and the binner would not see it. The Adreno 830 has `has_generic_clear` (through `a7xx_gen3`), so conditional loads and stores are never used there.

**Loads** (`tu_load_gmem_attachment()` in `src/freedreno/vulkan/tu_clear_blit.cc`) use a blit event unless `TU_DEBUG=3d_load`, FDM, or loading into a different attachment (an MSRTSS unresolve: "Replicating unresolve seems to not work"), which take the 3D path. Loads at a subpass other than the first are preceded by `FD_CCU_CLEAN_BLIT_CACHE`, which an MSRTSS CTS test named in the comment needed (`tu_emit_subpass_begin_gmem()`).

**Stores** (`tu_store_gmem_attachment()`): the fast path is a `BLIT_EVENT_STORE`. With the generic clear, the store of an attachment the pass clears becomes `BLIT_EVENT_STORE_AND_CLEAR` (`tu_emit_blit()`); the comment expects it to "swallow" the clear at the start and be more efficient. Resolves are emitted before stores for that reason.

```c src=src/freedreno/vulkan/tu_clear_blit.cc
   bool use_fast_path = !unaligned && !mismatched_mutability &&
                        !resolve_d24s8_s8 &&
                        (a == gmem_a || blit_can_resolve(dst->format)) &&
                        (!cmd->state.pass->has_fdm || CHIP >= A7XX);
```

- **Unaligned** (`tu_attachment_store_unaligned()`): a render-area edge not on `gmem_align_w` (16) or `gmem_align_h` (4), the values for every A6XX to A8XX part (`freedreno_dev_info.py`). A right or bottom edge equal to the view size is allowed, since the store writes into padding (not the bottom edge of a linear level without padding). Subsampled images never count as unaligned.
- **The slow path** asserts `TU_GMEM_LAYOUT_AVOID_CCU` and uses `store_3d_blit()` for multisampled destinations, else `store_cp_blit()` (the 2D engine). `tu_choose_gmem_layout()` must therefore predict every slow-path case at begin.
- **`blit_can_resolve()`** refuses SNORM, colour formats whose first channel is wider than 10 bits (so every float format), R8G8, and since `51b547df505` (landed 3 Dec 2026) the 4444 and 1555 formats, for which the blit-event store "doesn't seem to average samples" [log].
- **A resolve whose destination is itself in GMEM** goes out to memory and back ("TODO: missing GMEM->GMEM resolve path", `tu6_emit_gmem_resolves()`).
- **Sysmem resolves** happen at the end of each subpass in `tu6_emit_sysmem_resolves()` (for the last one from `tu6_sysmem_render_end()`): CCU clean, cache invalidate, then `tu_resolve_sysmem()`.

**`vkCmdClearAttachments` inside a pass** (`tu_CmdClearAttachments()`):
- Any depth aspect disables LRZ for the rest of the pass ("CmdClearAttachments").
- With `has_generic_clear`, and neither predication nor an unknown GMEM layout, it uses the generic clear for both modes.
- Otherwise `tu_clear_attachments()` clears with a quad draw (`tu_clear_sysmem_attachments()`) in both modes when predication is active (a draw respects it), when the GMEM layout is unknown (in a secondary), in a custom resolve, or when an attachment allows conditional load or store (binning sees a draw). In every other case it emits blit-event clears for GMEM and the draw for sysmem, each under its render-mode condition.

**What a translation layer can do that defeats these optimisations** [inferred, from the anchors named]:

- **Pipelines with feedback-loop flags** force the whole pass to sysmem (section 4). Their draws also set `SINGLE_PRIM_MODE` `FLUSH_PER_OVERLAP_AND_OVERWRITE` in sysmem (`tu6_emit_prim_mode_sysmem()` in `tu_pipeline.cc`), to keep UBWC's main and flag buffers in step. DXVK sets the flags from its own feedback-loop tracking (`dxvk_graphics.cpp`). With `unifiedImageLayouts`, which Turnip exposes, it also chains `VkAttachmentFeedbackLoopInfoEXT` with `feedbackLoopEnable` for every attachment whose image has the feedback-loop usage (`dxvk_context.cpp`). No file in `src/vulkan/` or `src/freedreno/` reads that structure at the pin, so it changes nothing on Turnip.
- **Clears after the first draw** cannot be folded into the load op. DXVK hoists a clear into the render pass only while the attachment is still untouched in it (`hoistInlineClear()` in `dxvk_context.cpp`); later clears become `vkCmdClearAttachments` inside its secondary, so a draw, and an LRZ disable for depth.
- **Trimmed render areas.** DXVK shrinks the render area to the drawn rectangle when the pass has no clear or resolve. An edge off the 16×4 grid makes every store of that pass a slow-path store in GMEM mode.
- **Splitting one logical pass into several** breaks GMEM residency (each pass loads and stores) and the autotuner's hash.

## 9. LRZ

LRZ is a per-depth-image buffer of coarse depth bounds. A draw's fragments are tested against it before shading. Binning writes it in GMEM mode, and on parts with `has_lrz_feedback` the depth test feeds it in either mode. The header comment of `src/freedreno/vulkan/tu_lrz.cc` lists the rules; `tu6_calculate_lrz_state()` applies them per draw. Three levels of "off":

| Level | Mechanism | Triggers (reason string where one exists) |
|---|---|---|
| This draw only | `temporary_disable_lrz` | Compare `EQUAL` or `NEVER`; `ALWAYS` or `NOT_EQUAL` without depth write; a direction change without depth write; the fragment shader writes depth or has side effects, when a direction is already known or the GPU cannot track it ("Skipping LRZ due to FS"); stencil may be written on depth fail |
| LRZ write, rest of pass | `tu_lrz_disable_write_for_rp()`, sticky in `rp.lrz_write_disabled` | "Stencil may kill fragments"; "Depth write + blending" (blending, a logic op or a partial colour mask, in the same draw); "Depth write + no color writes" once an earlier draw wrote colour with the depth test on. For one draw only, alpha-to-coverage or a shader that may kill fragments clears `lrz_write` |
| LRZ, rest of pass and the next pass | `tu_lrz_invalidate()` sets `lrz.valid = false` and `lrz_disable_for_next_rp` | "Depth write + ALWAYS/NOT_EQUAL"; "Depth write + compare-op direction change"; the shader case above while no direction is known yet, with GPU tracking; "CmdClearAttachments" on depth; "Depth attachment isn't loaded or cleared"; "Several subpasses with different depth attachments"; "Depth/stencil attachment changed between subpasses"; "Custom resolve writes depth"; "multisampled_render_to_single_sample with LOAD_OP_LOAD" |

- **Direction.** `prev_direction` is recorded only by draws that write depth, so `GREATER → EQUAL → GREATER` keeps LRZ, and `GREATER → EQUAL → LESS` loses it if the LESS draw writes depth (without depth write, only that draw skips LRZ). A shader that writes depth keeps LRZ, with late Z, when its declared depth layout cannot pass fragments LRZ would wrongly reject (for example `FRAG_DEPTH_LAYOUT_LESS` under a GREATER test); drirc `tu_ignore_frag_depth_direction` ignores the declared layout, so every depth-writing shader skips LRZ.
- **GPU direction tracking** (`has_lrz_dir_tracking`, from `a6xx_gen3` on; the header calls it "A650+"): `dir_write` and `disable_on_wrong_dir` let the GPU itself disable LRZ when a pass draws in the wrong direction. That is what makes LRZ usable in secondaries, across suspend/resume and from one pass to the next. Without it (`tu_lrz_init_state()`), LRZ needs a depth clear in this pass. Since `74865282cf8` (landed August 2026) the direction is written only by draws that write depth, so a draw without depth write that changes direction no longer invalidates LRZ. The commit says the direction could also stay unwritten when LRZ write is off for blending, but the hardware hangs when `GRAS_LRZ_CNTL` has `Z_WRITE_ENABLE` without `DIR_WRITE` [log].
- **Reuse across passes.** With GPU tracking, a pass that loads depth without clearing reuses the LRZ contents (`reuse_previous_state`). `tu_lrz_tiling_end()` disables LRZ for the next pass (it writes an all-ones `GRAS_LRZ_VIEW_INFO` and emits `FD_LRZ_CLEAR`) when it was invalidated, when a depth clear covered only part of the image (`0cd184e94fc`: the LRZ clear ignores the render area), or when depth was written with a direction that never reached the GPU. Blits and copies into a depth image call `tu_disable_lrz()`.
- **Fast clear.** A flag RAM marks cleared blocks: 512 bytes on A6XX, 1024 on A7XX, 2048 on A8XX (`freedreno_lrz_layout.h`). When the image needs more, only the covered prefix is fast-cleared and the rest is cleared by a blit (`e999786ac06`); concurrent binning is then off for the pass. A7XX and later can fast-clear to any depth value (`tu_lrzfc_depth_supported()`); the header comment still says fast clear is off for values other than 0.0 and 1.0, which is now true on A6XX only. At 1080p, 1440p and 2160p single-sampled, the A8XX formula needs at most 320 bytes [inferred from `fdl6_lrz_layout_init()` re-run in a script].
- **No LRZ at all** for an image when the device was created with `TU_DEBUG=nolrz` (`device->use_lrz`, read at start; set later through `TU_DEBUG_FILE` it only turns LRZ off per pass), when it has external plane layouts (AHB, explicit DMA-BUF imports: the external allocator reserved no space for it), or when its LRZ height times its layer count exceeds 16384 rows, so one clear could not cover it.
- **A draw must not**, while LRZ is valid: write depth with a compare direction opposite to an earlier depth-writing draw; write depth with `ALWAYS` or `NOT_EQUAL`; or write depth while blending. The first two cost LRZ for the rest of the pass and the next; the third costs LRZ writes for the rest of the pass. drirc `disable_conservative_lrz` drops the blending rules.

The container on the phone sets `TU_DEBUG=nolrz` [F7, via [the stack file](../01-stack-on-the-fold7.md#8-turnips-debug-flags-in-the-container)]: LRZ then does nothing in any pass.

## 10. Secondaries, suspend/resume and DXVK's render passes

**DXVK puts every render pass on Turnip into a secondary.** Tiler mode is on for Turnip (`dxvk_device.cpp`), and with it:

```cpp src=dxvk:src/dxvk/dxvk_context.cpp
    bool useSecondaryCmdBuffer = m_device->perfHints().preferRenderPassOps;

    if (useSecondaryCmdBuffer) {
      // Begin secondary command buffer on tiling GPUs so that subsequent
      // resolve, discard and clear commands can modify render pass ops.
      m_flags.set(DxvkContextFlag::GpRenderPassSecondaryCmd);

      renderingInfo.flags |= VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT;
```

At the end (`renderPassUnbindFramebuffer()`) DXVK ends the secondary, folds pending resolves and discards into the ops, fixes the load and store ops and the render area, then begins rendering in the primary and executes the secondary. Its ops start as `LOAD_OP_LOAD` for every attachment (`resetRenderPassOps()`) until a hoisted clear or a discard changes them.

**A render-pass-continue secondary in Turnip** (`tu_BeginCommandBuffer()` path in `src/freedreno/vulkan/tu_cmd_buffer.cc`):

- It builds a pass from `VkCommandBufferInheritanceRenderingInfo` (`tu_setup_dynamic_inheritance()` in `tu_pass.cc`). It marks every attachment `cond_load_allowed` and `cond_store_allowed`, because it cannot know the primary's ops.
- **It leaves `gmem_layout` at `TU_GMEM_LAYOUT_COUNT`.** The comment says the inherited pass only has to be compatible with the primary's, so GMEM offsets are unknown. In-pass clears in it therefore take the draw path (section 8).
- It assumes FDM might be on if the device enabled the feature.
- LRZ in it is optimistic with GPU tracking (`tu_lrz_init_secondary()`: valid, fast clear on). `tu_lrz_flush_valid_at_secondary_rp_boundary()` disables it on the GPU if the assumption was wrong.
- `tu_CmdExecuteCommands()` appends the secondary's `draw_cs` and `draw_epilogue_cs` to the primary's and merges its state with `tu_render_pass_state_merge()`. That function ORs `disable_gmem`, `has_tess`, `xfb_used`, `sysmem_single_prim_mode` and the query flags, and adds the draw counts that the autotuner uses.

**Suspend/resume chains** (`VK_RENDERING_SUSPENDING_BIT`, `VK_RENDERING_RESUMING_BIT`) are one render pass to Turnip.
- `tu_CmdBeginRendering()` saves the pass on suspend; a resuming begin emits no loads or clears; `tu_CmdEndRendering2EXT()` renders (`tu_cmd_render()`) only when the chain ends.
- When a chain crosses command buffers (`enum tu_suspend_resume_state`: `SR_IN_PRE_CHAIN`, `SR_IN_CHAIN`, …), `tu_insert_dynamic_cmdbufs()` (`tu_dynamic_rendering.cc`) builds an extra command buffer at submit that replays the chain and renders it.
- Without GPU direction tracking, LRZ is off for any suspending or resuming pass (`638b10c5e0b`).
- DXVK at the pin does not use suspend/resume: `VK_RENDERING_SUSPENDING_BIT` and `VK_RENDERING_RESUMING_BIT` appear nowhere in its sources [src, DXVK tree].

## 11. Queries across tiles

- **Occlusion queries** begun inside a pass go into `draw_cs`, so they run once per tile (`emit_begin_occlusion_query()` in `src/freedreno/vulkan/tu_query_pool.cc`). Each tile adds `end − begin` to the slot's result. With `has_event_write_sample_count` (A7XX gen2 and later) the `ZPASS_DONE` event accumulates the difference itself.
- **Availability** is written once, from `draw_epilogue_cs` for a query inside a pass, and on parts with `has_event_write_sample_count` through `RB_DONE_TS` (others use `CP_MEM_WRITE`), because the accumulating write is asynchronous and WFI does not wait for it (`emit_end_occlusion_query()`; `62c89fff00a`, landed 26 Nov 2026).
- **The autotuner's own `ZPASS_DONE` pairs** share the counter. Outside a pass, a query begin also emits a dummy end event right after its begin event, which closes any pair the autotuner left open; inside a pass the query notes its use so the autotuner can skip its own events.
- **Primitives-generated queries** must not be multiplied by the tile count (the comment in `use_hw_binning()` cites GL's primitives-generated query). They force hardware binning, or sysmem when binning is impossible. `tu6_render_tile()` stops the primitive counters around each tile's `draw_cs` when such a query started before the pass. Vertex-statistics queries only turn concurrent binning off.
- **Timestamps** written inside a pass would also repeat per tile [lead: read `tu_CmdWriteTimestamp2()` for how it is placed].

## 12. Fragment density maps, multiview and input attachments

- **FDM** (`VK_EXT_fragment_density_map`) is the one feature that wants GMEM: each bin is rendered at a reduced resolution and scaled when stored. `has_fdm` forces GMEM in the autotuner, AVOID_CCU, near-square tiles and divisor 1. `TU_DEBUG=nofdm`, or any multisampled user attachment that is loaded or stored, disables it (`tu_render_pass_disable_fdm()`).
- **The rest of FDM** (coordinate spaces, aprons, bin merging within a VSC pipe on A7XX (`has_bin_mask`), hardware bin scaling from `a7xx_gen2` on (A735, A740 and newer: `has_hw_bin_scaling`), `VK_EXT_fragment_density_map_offset`) is in `docs/drivers/freedreno/fdm.rst`, `tu_tile_config.cc` and `tu_subsampled_image.cc`. `61b95d331d7` fixed the merge test, which checked the wrong axis; the commit reports 2–4% better GPU frame time on a foveated VR trace [log].
- **Multiview** renders `num_views` layers per tile (`layers = MAX2(fb->layers, num_views)` in the tile-size search), so each view divides the tile area. `VK_QCOM_multiview_per_view_render_areas` gives each view its own render area (`tu_set_render_area()`).
- **Input attachments and feedback loops.** A render-pass input attachment written earlier in the pass is read from GMEM in GMEM mode: descriptors are patched with GMEM offsets (`patch_input_gmem`). A subpass with `feedback_invalidate` starts with `tu_feedback_invalidate()` (wait for blits into GMEM, invalidate UCHE), which, being in `draw_cs`, runs in every tile. Dynamic rendering's local reads (`VK_KHR_dynamic_rendering_local_read`) use the same patching: `tu_CmdSetRenderingInputAttachmentIndicesKHR()` maps them to input-attachment slots at `TU_DYN_INPUT_ATT_OFFSET`, and the invalidate is emitted at draw time when the shader reads them. Loops through sampled images cannot be patched, hence the sysmem rule in section 4.

## Invariants

- **I1. `draw_cs` is replayed, so it must be idempotent per tile.** Anything that must happen once goes to `draw_epilogue_cs`, `tile_store_cs` or the primary `cs`, or forces binning or sysmem (`use_hw_binning()`, `emit_end_occlusion_query()`). Broken: queries or transform-feedback counts multiplied by the tile count, only in GMEM mode.
- **I2. `tu_choose_gmem_layout()` and `tu_store_gmem_attachment()` agree.** Every case that leaves the fast path must make begin pick AVOID_CCU (the slow path asserts it). Broken: an assertion in debug builds; in release, CCU traffic overwriting attachment data in GMEM.
- **I3. "No GMEM" is expressed as `gmem_pixels[] = 0` or `rp.disable_gmem`.** `tiling->possible` and `use_sysmem_rendering()` read only those; the GMEM offsets of an impossible layout are not valid (`d8169d64a40`). Broken: GMEM rendering with stale offsets.
- **I4. Every per-pass flag that steers the decision is merged in `tu_render_pass_state_merge()`.** A flag that is not merged there is lost when the draws come from a secondary, which is every DXVK pass. Broken: GMEM chosen where sysmem is required, only under DXVK or with secondaries.
- **I5. A secondary never uses GMEM offsets** (`gmem_layout == TU_GMEM_LAYOUT_COUNT`). Clears there take the draw path; anything else GMEM-offset-dependent must be patched in the primary. Broken: writes to the wrong GMEM address.
- **I6. LRZ validity flows forward.** `lrz.valid` only goes from true to false within a pass, and a pass that ends with LRZ invalid, or with a direction the GPU never recorded, disables it for the next pass (`tu_lrz_tiling_end()`). Broken: depth-tested fragments wrongly rejected in a later pass.
- **I7. Tile configs are indexed `TU_GMEM_LAYOUT_COUNT × (divisor − 1) + layout` and filled level by level** (`tu_framebuffer_get_tiling_config()`). FDM implies divisor 1.
- **I8. VSC pitches only grow, per device** (`tu6_lazy_init_vsc()`), and the stream buffer is shared by the device and patched at submit (`resolve_vis_stream_patchpoints()`).

## Pitfalls

- **P1. A 32-bit stage mask** [log] `df87847722c`: `~framebuffer_space_stages` computed in 32 bits missed the synchronization2 stages above bit 31, so some non-framebuffer-space barriers left GMEM on. Use `VkPipelineStageFlags2` for every mask.
- **P2. A misleading reason** [inferred]: a non-framebuffer-local subpass dependency sets `gmem_pixels[]` to 0, so the trace says "Can't fit attachments into gmem". Look for "Disabling gmem rendering due to invalid subpass dependency" in `TU_DEBUG=perf` output before shrinking attachments.
- **P3. An impossible GMEM layout treated as valid** [log] `d8169d64a40`: attachments got uninitialised `gmem_offset` values.
- **P4. The LRZ clear ignores the render area** [log] `0cd184e94fc`: reusing LRZ after a partial-area depth clear rejected visible fragments in the next pass.
- **P5. A forgotten CCU** [log] `6b89caf0e02`: AVOID_CCU left the depth CCU inside the attachment area when a custom resolve wrote depth or stencil.
- **P6. A divisor that grew factorially** [log] `5000d6644db`: each level divided the previous level's tile, and skipped levels stayed uninitialised.
- **P7. Formats the blit event cannot resolve** [log] `51b547df505`: 4444 and 1555 MSAA resolves were not averaged. A new exclusion in `blit_can_resolve()` also makes `tu_choose_gmem_layout()` pick AVOID_CCU, which is what keeps I2.
- **P8. Uninitialised VSC registers without binning** [log] `ebdcf841005` hung an Adreno 630. VSC state is now always initialised for tiled rendering.
- **P9. The direction written by draws that do not write depth** [log] `74865282cf8`: a draw without depth write that changed the compare direction invalidated LRZ for the rest of the pass, where skipping LRZ for that draw was enough. The commit adds that the GPU hangs when `Z_WRITE_ENABLE` is set without `DIR_WRITE`, which is why, with direction tracking, `dir_write` follows the depth-write enable and not the LRZ-write decision.
- **P10. Debug options touching internal attachments** [log] `7eb79f07408`: `tu_dont_care_as_load` changed the MSRTSS and custom-resolve attachments as well.
- **P11. A performance feature that is a regression** [log] `5529f15f31b`: concurrent binning slowed desktop games. Measure on a game, not on CTS, before turning a default on.
- **P12. Testing GMEM paths with CTS alone** [src]: the autotuner sends most CTS tests to sysmem (comment in `src/freedreno/ci/deqp-freedreno-a750-vk.toml`), so a GMEM-only bug passes a plain CTS run.

## How to change it

- **Add a rule that forces a mode.**
  1. Set `cmd->state.rp.disable_gmem` and `force_render_mode_reason` where the cause is recorded (`tu_cmd_buffer.cc`), or add a `forced(...)` early return in `tu_autotune::get_optimal_mode()` for a GMEM rule.
  2. OR the new state into `tu_render_pass_state_merge()` (I4).
  3. Imitate `25d1489966d` (MSRTSS forces GMEM: `tu_pass.cc`, `tu_pass.h`, `tu_autotune.cc`) and `df96a4daa7a` (reasons into the trace: `tu_cmd_buffer.cc`, `tu_cmd_buffer.h`, `tu_tracepoints.py`).
  4. Test with `dEQP-VK.renderpass2.*` under `TU_DEBUG=gmem`, `sysmem` and `dynamic`, and with secondaries.
- **Change the policy for one application or engine.** Add an `<application>` or `<engine>` entry in `src/freedreno/vulkan/00-turnip-defaults.conf`. Imitate `7e29b87af30` (Beat Saber: `prefer_gmem`). `3002d77dfdd` edited `src/util/00-mesa-defaults.conf`, before the Turnip entries moved to their own file. A new option goes in `tu_drirc_gen.py` (`aa26be6ea94` moved them there).
- **Change an LRZ rule.**
  1. Decide the level (section 9): temporary for one draw, write-disable for the pass, or invalidate.
  2. Use `tu_lrz_invalidate()` or `tu_lrz_disable_write_for_rp()` with a reason string, so the trace shows it.
  3. Check secondaries and suspend/resume (`tu_lrz_flush_valid_at_secondary_rp_boundary()`, `tu_lrz_flush_valid_at_suspending_rp_boundary()`).
  4. Imitate `84d36193fdf` (depth resolve targets) or `0cd184e94fc`.
- **Change GMEM allocation** in `tu_render_pass_gmem_config()`. Keep `tu_choose_gmem_layout()`, `fd6_calc_gmem_cache_offsets()` and the gallium driver's `fd6_emit.cc` consistent (`6b89caf0e02` touched `fd6_gmem_cache.h`, `fd6_emit.cc` and `tu_render_pass_gmem_config()`; `tu_choose_gmem_layout()` was not changed by it). Test with `TU_GMEM` set small to force many tiles.
- **Trailers.** Under `src/freedreno/`, AI help is disclosed with `Generated-by: LLM` or `Assisted-by: LLM` ([AI rules](../00-ai-rules.md#mesa)).

## How to check

- **Force a mode:** `TU_DEBUG=sysmem`, `TU_DEBUG=gmem` (rows 2 to 7 still win), `gmem,forcebin`, `gmem,nobin`, `gmem,forcebin,forcecb`, `gmem,unaligned_store`. CI runs `gmem,forcebin,forcecb`, `gmem,unaligned_store`, `gmem` with `tu_allow_concurrent_binning`, `sysmem` and `dynamic` on the A750 (`src/freedreno/ci/deqp-freedreno-a750-vk.toml`), and `gmem,forcebin`, `gmem,nobin` and `sysmem` on the A618 and A702 jobs and the A660 full job (`deqp-freedreno-a660-vk-full.toml`; the plain A660 job runs only `gmem,forcebin`); there is no A8XX job at the pin.
- **Change flags while running:** the flags in `tu_runtime_debug_flags` (`tu_util.cc`), among them `sysmem`, `gmem`, `nobin`, `forcebin`, `nolrz`, `nolrzfc`, `3d_load`, `log_skip_gmem_ops`, can be changed through the file named by `TU_DEBUG_FILE`, unless also set in `TU_DEBUG`.
- **See why:** `TU_DEBUG=perf` prints the `perf_debug()` messages quoted in this file. `MESA_GPU_TRACES=print` (or `perfetto`) prints the `render_pass` tracepoint (`tu_tracepoints.py`): `tiledRender`, `forceRenderModeReason`, `numberOfBins`, `binWidth`, `binHeight`, `drawCount`, `lrzDisableReason`, `lrzDisabledAtDraw`, `lrzWriteDisableReason`, `cbDisableReason`. A pass with an empty `forceRenderModeReason` was the autotuner's free choice. Under DXVK expect "TU_AUTOTUNE_ALGO=prefer_sysmem" for passes with 5 or more draws and "Too few draws to tune" for smaller ones (the text names the environment variable even when drirc set the algorithm: `forced()` in `get_optimal_mode()`) and `cbDisableReason` "globally disabled", unless an earlier reason in `tu7_emit_concurrent_binning_start()` (such as "LRZ fast clear disabled") or "hw binning disabled" was recorded first.
- **Steer the autotuner:** `TU_AUTOTUNE_ALGO=bandwidth` (the default for non-DX applications) or `prefer_gmem` against the drirc `prefer_sysmem`, one change per run. The autotuner's own log (`at_log_base()` and its siblings) is compiled out: set `TU_AUTOTUNE_DEBUG_LOG_BASE`, `TU_AUTOTUNE_DEBUG_LOG_BANDWIDTH`, `TU_AUTOTUNE_DEBUG_LOG_PROFILED` or `TU_AUTOTUNE_DEBUG_LOG_PREEMPT` to 1 at the top of `tu_autotune.cc` and rebuild.
- **Count skipped loads and stores:** `TU_DEBUG=log_skip_gmem_ops` logs "[GMEM] loads total: %u skipped: %.1f%%" at most once a second (`tu_dbg_log_gmem_load_store_skips()`).
- **On the phone**, environment variables reach Turnip through the container's settings; see [the stack file](../01-stack-on-the-fold7.md#8-turnips-debug-flags-in-the-container). Measure one change at a time from a cool start, as `research/STATE.md` requires.

## In flux at the pin

Dates are when each commit landed.

- Autotuner history references and reaping: `7c9b2268a84`, `82faea4f58c`, `bda4a67701d` (10 Nov 2026) and `ddccd844257` (20 Nov, a GCC 11 build fix to the same code). Re-read `rp_history_handle` and `reap_old_rp_histories()` before changing them.
- `0bcc50d880b` (1 Dec): GPU-patched visibility-stream packets now go into IB2s.
- Occlusion queries: `62c89fff00a` (availability after the accumulated result) and `98d1136247d` (wait for pending writes before a reset), both 26 Nov.
- `51b547df505` (3 Dec, the day of the pin): the 4444 and 1555 resolve exclusion.
- `b1972b07490` (27 Nov): layered FDM and viewport index off with software multiview.
- Dynamic-rendering input attachments: `a54c80d04d3` (`TU_DYN_INPUT_ATT_OFFSET` used consistently) and `793bc53b92c` (input-attachment index when an MSRTSS attachment is used), 23 Nov.
- GMEM sizes: `3c1e29e0609` records each part's size in the device info, and `a959556e649` warns when the kernel disagrees, both 25 Nov.

## Terms

- **GMEM**: the on-chip tile memory; also the tiled rendering mode.
- **sysmem**: direct rendering to images in memory ("bypass" in CI names).
- **Tile, bin**: one screen rectangle rendered in GMEM at a time; the code uses both words.
- **VSC, pipe, slot**: the visibility-stream unit; a pipe covers up to 32 tiles and writes a draw stream and a primitive stream; a slot is a tile's index within its pipe.
- **Binning pass**: a replay of `draw_cs` in visibility mode that fills the streams.
- **BV, BR**: the binning and rendering hardware threads on A7XX and later.
- **Blit event**: a fixed-function GMEM load, store, clear or resolve (`BLIT_EVENT_LOAD`, `BLIT_EVENT_STORE`, `BLIT_EVENT_CLEAR`, `BLIT_EVENT_STORE_AND_CLEAR`).
- **Generic clear**: the A750 and later clear that works the same in both modes.
- **CCU**: the colour and depth cache, which in GMEM mode lives in part of GMEM.
- **IB2 skipping**: the CP skipping draws and IBs that binning marked invisible for the tile.
- **LRZ**: low-resolution Z, the coarse depth buffer of section 9.
- **Fast clear (LRZ)**: clearing LRZ by flag bits instead of writing it.
- **Direction tracking**: the GPU recording LRZ's compare direction and disabling LRZ on a mismatch.
- **Divisor**: the tile-size divisor of the preemption mode.
- **S/R chain**: render passes joined by the suspending and resuming flags.
- **MSRTSS**: `VK_EXT_multisampled_render_to_single_sampled`.
- **FDM**: fragment density map.

## Not covered

- The draw-state groups and which run in binning, GMEM and sysmem (`tu_cs_emit_draw_state()`): see [06](06-turnip-command-stream-and-state.md).
- FDM in depth: `tu_subsampled_image.cc`, apron calculation, FDM offsets, the bin-merging search, per-view viewports. Only the entry points are named.
- Custom resolve (`VK_EXT_custom_resolve`) beyond its effect on the GMEM layout and LRZ.
- Preemption ambles and the latency tracker of the autotuner, beyond what they do to the mode.
- The A6XX-only paths: pre-A650 LRZ, `lrz_track_quirk`, the `predicated_binning_quirk` firmware.
- `tu_CmdWriteTimestamp2()` inside a pass, the 3D load path `load_3d_blit()`, and `tu6_emit_tile_select()` beyond its role.
- Nothing here was measured on the phone; the Adreno 830 figures are computed from the device table.

<!-- anchors-ignore: 736e80bedeb4 dxvk_context.cpp dxvk_device.cpp dxvk_graphics.cpp dxvk_instance.cpp hoistInlineClear renderPassUnbindFramebuffer resetRenderPassOps | DXVK names and the DXVK pin, checked against the DXVK tree -->

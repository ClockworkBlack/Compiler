# Turnip's command streams and state: tu_cs, draw states, dirty bits, pipelines, shaders and descriptors

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you add or change a dynamic state, a draw-state group or a dirty bit; you chase a GPU hang, a fault or wrong rendering that depends on draw order; you touch pipeline creation, the shader cache, push constants or descriptor sets; you review a patch that emits registers.
> **Read first:** [05, Turnip's architecture](05-turnip-architecture.md) and [04, the Vulkan runtime](04-vulkan-runtime.md). Render passes, tiling and secondaries in render passes are in [07](07-turnip-tiled-rendering.md); the compiler behind the shaders is in [09](09-ir3-compiler.md); debug tools in [11](11-debugging-and-testing.md).
> **Covers:** `src/freedreno/vulkan/` (`tu_cs.h`, `tu_cs.cc`, `tu_cmd_buffer.cc`, `tu_cmd_buffer.h`, `tu_pipeline.cc`, `tu_pipeline.h`, `tu_shader.cc`, `tu_shader.h`, `tu_descriptor_set.cc`, `tu_descriptor_set.h`), `src/freedreno/registers/gen_header.py`, `src/freedreno/common/freedreno_stompable_regs.h`.

## 1. The model in one screen

Turnip records Vulkan commands as PM4 packets into `struct tu_cs` streams. State that changes rarely is pre-built into small IBs ("draw states") and handed to the command processor (CP) by group id with CP_SET_DRAW_STATE; the CP replays the enabled groups before each draw, per pass (binning, GMEM, sysmem).

```text
vkCmdSet*/Bind*   runtime vk_dynamic_graphics_state + Turnip cmd->state.dirty bits
                         |
vkCmdDraw*        tu6_draw_common()
                    tu_emit_draw_state()     rebuild dirty dynamic groups into sub_cs
                    tu_emit_consts()/tu6_emit_descriptor_sets()  more groups
                    CP_SET_DRAW_STATE        all groups (DIRTY_DRAW_STATE) or the changed ones
                  CP_DRAW_INDX_OFFSET / CP_DRAW_INDIRECT_MULTI into draw_cs
vkCreate*Pipelines tu_pipeline_builder_build()  compile or cache-hit; bake static groups
```

- A group is `{iova, size}`, a `struct tu_draw_state`. Groups live in the command buffer's `sub_cs` (dynamic state, constants, descriptors) or in the pipeline (static state, shader programs).
- Two dirty sets drive emission: the runtime's `cmd->vk.dynamic_graphics_state.dirty` bitset and Turnip's `cmd->state.dirty` (`enum tu_cmd_dirty_bits`). Both are cleared at the end of each draw, except that a draw taking the early exit in `tu6_draw_common` (no Turnip bit other than COMPUTE_DESC_SETS set and no dynamic group rebuilt) leaves the runtime bitset as it is.
- `TU_CMD_DIRTY_DRAW_STATE` means "the CP has forgotten every group": the next draw re-sends them all. Command-buffer start (`tu_init_hw`), the end of each render pass (the tile and sysmem loops), 3D resolves, the sysmem path of vkCmdClearAttachments and some GMEM loads and stores set it.
- A pipeline bakes every state group it fully defines; whatever it leaves dynamic is rebuilt by `tu_emit_draw_state<CHIP>` when the bits change.
- Shaders are NIR lowered by Turnip, then handed to ir3 with a const layout Turnip chose (driver params, push constants, dynamic offsets, inline uniforms, bindless bases).
- Descriptor sets are plain GPU memory in 64-byte slots, bound as bindless bases.

## 2. Map

| Piece | Where | What it does |
|---|---|---|
| Streams | `tu_cs.h`, `tu_cs.cc` | `struct tu_cs`, GROW/EXTERNAL/SUB_STREAM, reserve, sub-streams, conditional execution, packet builders |
| Register packing | `src/freedreno/registers/gen_header.py`, `tu_cs.h` | generated `A6XX_*` packers, `tu_cs_emit_regs`, `tu_crb`, `with_crb` |
| Draw-state ids | `tu_cmd_buffer.h` | `enum tu_draw_state_group_id`, `enum tu_cmd_dirty_bits` |
| Dynamic-state ids | `tu_pipeline.h` | `enum tu_dynamic_state` |
| Emitting groups | `tu_cmd_buffer.cc` | `tu_cs_emit_draw_state`, `tu6_draw_common`, `tu_disable_draw_states` |
| Dynamic groups | `tu_pipeline.cc` | `tu_pipeline_builder_emit_state`, `tu_emit_draw_state`, the `tu6_emit_<name>` emitters |
| Pipelines | `tu_pipeline.cc` | `tu_pipeline_builder_build`, `tu_pipeline_builder_compile_shaders`, `tu_hash_shaders`, `tu_hash_compute` |
| Shaders | `tu_shader.cc` | `tu_spirv_to_nir`, `tu_lower_nir`, `tu_lower_io`, `tu_shader_create`, `tu_upload_shader`, the cache blob |
| Descriptors | `tu_descriptor_set.cc` | layouts, pools, writes, templates, `tu_GetDescriptorEXT` |
| Binding | `tu_cmd_buffer.cc` | `tu_bind_descriptor_sets`, `tu6_emit_descriptor_sets`, `tu_CmdBindVertexBuffers2`, `tu_CmdBindPipeline` |
| Compute | `tu_cmd_buffer.cc` | `tu_dispatch` |
| Stale-register stomper | `tu_device.cc` (set-up), `tu_cmd_buffer.cc` (use), `freedreno_stompable_regs.h` | `tu_init_dbg_reg_stomper`, `fd_reg_stomp_allowed` |

## 3. `tu_cs`: streams, reserving, sub-streams

**Modes** (`enum tu_cs_mode`, `tu_cs.h`):

- `TU_CS_MODE_GROW`: grows itself by chaining BOs; needs `tu_cs_begin`/`tu_cs_end`; its entries must be submitted together. The command buffer's main streams are all GROW: `cs` ("cmd cs", 4096 dwords), `draw_cs` (4096), `tile_store_cs` (2048), `draw_epilogue_cs` (4096), and the pre-chain copies of draw and epilogue (4096 each), set up in `tu_cmd_buffer.cc`; only `cs` uses `tu_cs_init_ib1`, the others `tu_cs_init`.
- `TU_CS_MODE_EXTERNAL`: wraps a fixed buffer. It never grows: `tu_cs_reserve_space` hits UNREACHABLE "cannot grow external buffer".
- `TU_CS_MODE_SUB_STREAM`: no direct emission. Callers take a piece with `tu_cs_begin_sub_stream` (a temporary EXTERNAL stream) or `tu_cs_alloc`. The command buffer's `sub_cs` ("draw sub cs", 2048) holds every per-draw group.

**Reserving.** `tu_cs_reserve` is the fast check before each packet. A failed stream fails again. A non-GROW stream only asserts that the space exists, so in a release build an undersized EXTERNAL stream writes past its end [inferred: there is no other check on that path]. A GROW stream calls `tu_cs_reserve_space`, which closes the current entry, allocates a BO of `MAX2(next_bo_size, size)`, doubles `next_bo_size` up to the IB limit of `tu_sanitize_ib_size` (`MIN2(size, 0x0fffff)` dwords), and handles open conditionals (below).

**Failure.** Since `584a0997c8e` (written 28 May, landed 12 Jul 2026) an allocation failure calls `tu_cs_fail()`, which points `cur` and `reserved_end` at a 16384-dword sink (`TU_CS_FAIL_SINK_SIZE`, sized to the largest PM4 packet), so the emitters that follow write into it harmlessly and the error surfaces at `vkEndCommandBuffer`. That is why `tu_cs_end_sub_stream` returns an empty entry on a failed stream: its comment says most callers of `tu_cs_begin_sub_stream` do not check the result.

**Exact sizes.** A sub-stream size is a maximum; `tu_cs_end_sub_stream` records what was emitted and asserts the sub-stream did not overrun. `tu_cs_draw_state` is different: it allocates exactly `size` dwords and callers assert they filled them (`assert(cs->cur == cs->end)`, marked "validate draw state size" in `tu6_emit_descriptor_sets`).

```c src=src/freedreno/vulkan/tu_cs.h
static inline struct tu_draw_state
tu_cs_draw_state(struct tu_cs *sub_cs, struct tu_cs *cs, uint32_t size)
{
   struct tu_cs_memory memory;

   VkResult result = tu_cs_alloc(sub_cs, size, 1, &memory);
   if (result != VK_SUCCESS) {
      /* Freshly declared, nothing owned yet so safe to zero. */
      memset(cs, 0, sizeof(*cs));
      tu_cs_fail(cs, result);
      return (struct tu_draw_state) {};
   }
   tu_cs_init_external(cs, sub_cs->device, memory.map, memory.map + size,
                       memory.iova, memory.writeable);
   tu_cs_begin(cs);
   tu_cs_reserve_space(cs, size);

   return (struct tu_draw_state) {
      .iova = memory.iova,
      .size = size,
      .writeable = sub_cs->writeable,
   };
}
```

`tu_cs_alloc(cs, count, size, mem)` needs a SUB_STREAM, aligns to `size` dwords and asserts `size <= 1024`; a count of 0 returns a NULL map and the fake iova 0xdead0000, which a draw state turns into DISABLE.

**Conditional execution.** `tu_cond_exec_start` opens a CP_COND_REG_EXEC (PRED_TEST, RENDER_MODE or THREAD_MODE) with a placeholder length; `tu_cond_exec_end` patches the length, or rewinds the 3 dwords when nothing was emitted. Nesting is at most `TU_COND_EXEC_STACK_SIZE` (4). When a GROW stream changes BO inside an open conditional, `tu_cs_reserve_space` closes each level in the old BO and re-opens it in the new one, reserving 3 extra dwords per level. The region's length is patched, not precomputed, because the helpers bracket "a large sequence of commands of unknown size" (header comment). `CP_COND_EXEC_0_RENDER_MODE_GMEM` and `CP_COND_EXEC_0_RENDER_MODE_SYSMEM` are the common forms; transform feedback uses SYSMEM|BINNING.

**Other helpers.** `tu_cs_emit_call` (GROW target, one IB per entry), `tu_cs_emit_ib`, `tu_cs_emit_state_ib`, `tu_cs_add_entries`, `tu_cs_set_writeable` (asserts no conditional is open), patchable regions that can later be turned into a NOP, and `tu_cs_sanity_check` (start ≤ cur ≤ reserved_end ≤ end), which `tu6_draw_common` calls at the end of every draw that gets past its early exit. `TU_BREADCRUMBS_ENABLED` is 0 at the pin.

## 4. Register packing

- **`tu_cs_emit_regs(cs, ...)`** builds an array of `fd_reg_pair` from generated packers (`A6XX_GRAS_SC_CNTL(...)` and so on), static-asserts 1 to 16 pairs and emits one pkt4. The registers must be consecutive; `__assert_eq` checks `regs[0].reg + i == regs[i].reg` at run time; a debug build aborts, a release build only prints "assert failed" to stderr and emits the packet anyway. The generator (`gen_header.py`, `dump_reg_variants`) appends a `{ .reg = 0 }` pair after a 64-bit register, which `tu_cs_emit_regs` skips; that is how a 64-bit address takes two consecutive slots. The header comment that a 64-bit address needs a BO is stale: the packers take `.qword` (for example `A6XX_VFD_VERTEX_BUFFER_BASE(i, .qword = ...)`).
- **Variant registers.** Registers that moved between generations have one packer per generation taking a struct with the union of every generation's fields (`dump_reg_variants`). A field a generation lacks is dropped silently, and values are shifted without masking, so in release builds an oversized value spills into the neighbour field (debug builds assert). Example: `tu6_emit_descriptor_sets` sets `.cs_bindless`/`.gfx_bindless` of `SP_UPDATE_CNTL` on every chip; the A8XX layout has no such fields, so they vanish there. The plain register-offset macros of variant registers are marked `__FD_DEPRECATED` (`31d757495e0`, 17 Dec 2025) after `09e758bcd05` converted the remaining raw pkt4s; using them warns under clang. `31d757495e0` also set `FD_NO_DEPRECATED_PACK` for Turnip, and `fdf90697e6e` (18 Dec 2025, "tu: Drop FD_NO_DEPRECATED_PACK") removed it, so Turnip builds with the warning on [log].
- **Packet builders.** `struct tu_pkt` reserves its dwords, leaves the header slot and sets `cs->pkt`; `flush()` writes the pkt7 header (an empty CP_CONTEXT_REG_BUNCH is rewound instead; other empty packets keep a zero-count header). `tu_cs_emit_pkt4`/`tu_cs_emit_pkt7` assert `!cs->pkt`: no mixing raw packets with an open builder. `tu_crb` (`1b93a4b7787`, written 13 Aug, landed 11 Dec 2025) builds CP_CONTEXT_REG_BUNCH, pairs of offset and value that need not be consecutive; on a GROW stream it must be told its register count; `cs->crb(n)` makes one and `with_crb(...)` (improved in `2588040aaa7`, 10 Oct 2026) is a scoped form. New code uses `tu_crb` for scattered context registers.

## 5. Draw-state groups

`enum tu_draw_state_group_id` (`tu_cmd_buffer.h`) fixes the slots. Groups 0–18 are named; dynamic groups start at `TU_DRAW_STATE_DYNAMIC` (19) and add `enum tu_dynamic_state`. `TU_DRAW_STATE_COUNT` is 32, which is exactly the `STATIC_ASSERT(TU_DRAW_STATE_COUNT <= 32)` limit: **there is no free slot** at the pin.

| Group | Holds | Re-emitted when |
|---|---|---|
| PROGRAM_CONFIG | shader config common to all stages | pipeline bind (program) |
| VS, VS_BINNING, HS, DS, GS, GS_BINNING, FS | per-stage shader state, CP_LOAD_STATE of instructions | pipeline bind (every graphics bind, unless DIRTY_DRAW_STATE is set) |
| VPC | varyings linkage | pipeline bind |
| VB | vertex buffer addresses and sizes | at the draw on DIRTY_VERTEX_BUFFERS, which `tu_CmdBindVertexBuffers2` sets |
| CONST | push constants and driver consts (`tu_emit_consts`) | DIRTY_SHADER_CONSTS |
| DESC_SETS | bindless bases (`tu6_emit_descriptor_sets`) | DIRTY_DESC_SETS |
| DESC_SETS_LOAD | descriptor preload (built on A6xx only) | DIRTY_DESC_SETS |
| VS_PARAMS | draw id, vertex and instance base | per draw when changed |
| FS_PARAMS | FS driver params (`tu_emit_fs_params`) | at the draw on the rasterization-samples or alpha-to-coverage dynamic bits, DIRTY_PROGRAM or DIRTY_FDM |
| INPUT_ATTACHMENTS_GMEM / _SYSMEM | input attachment descriptors per mode | `tu_set_input_attachments`, called at subpass begin (`tu_emit_subpass_begin`), `tu_CmdBeginRendering` and `tu_CmdSetRenderingInputAttachmentIndicesKHR`; never in the "all groups" re-send (`tu_flush_dynamic_input_attachments` on DIRTY_FS only invalidates caches) |
| LRZ_AND_DEPTH_PLANE | LRZ and depth-plane state | DIRTY_LRZ, DIRTY_DISABLE_FS, or the depth/stencil, alpha-to-coverage or feedback-loop dynamic bits |
| PRIM_MODE_GMEM | primitive mode for GMEM | pipeline bind (`prim_order_gmem` comes from the pipeline) |
| DYNAMIC + one per `enum tu_dynamic_state` entry | VIEWPORT, SCISSOR, RAST, DEPTH_BIAS, BLEND_CONSTANTS, DS, RB_DEPTH_CNTL, SAMPLE_LOCATIONS, VB_STRIDE, BLEND, VERTEX_INPUT, PATCH_CONTROL_POINTS, PRIM_MODE_SYSMEM | their Vulkan dynamic bits, plus extra conditions (section 6) |

`TU_DYNAMIC_STATE_A7XX_FRAGMENT_SHADING_RATE` shares PRIM_MODE_SYSMEM's slot: A7xx+ with coherent UBWC flag caches does not need a sysmem-only primitive mode, so the slot is reused (a static_assert in `tu_cs_emit_draw_state` pins this). `TU_DRAW_STATE_AT_WRITE_RP_HASH` (33, `3fcec4762f3`) lies past the count and is used only when the chip's `max_draw_states` is above 33 (64 on a7xx_gen3, 32 on a6xx_base) and perf counters are selectable (`tu_autotune.cc`).

**Enable masks** (`tu_cs_emit_draw_state`): VS, FS, VPC and DESC_SETS_LOAD run in GMEM and sysmem only (the blob does not enable DESC_SETS_LOAD for binning); VS_BINNING and GS_BINNING in binning only; each input-attachment group in its own mode; PRIM_MODE_GMEM in GMEM, or everywhere with `has_coherent_ubwc_flag_caches`; the PRIM_MODE_SYSMEM slot in sysmem and binning without those caches (so that no earlier GRAS_SC_CNTL rotation applies), everywhere with them; everything else everywhere. Size 0 or iova 0 sends DISABLE.

**The DIRTY bit.** The firmware skips a group whose address and size match the last draw's. Turnip forces a reload for three reasons, from the comment beside this code:

```c src=src/freedreno/vulkan/tu_cmd_buffer.cc
   if (id == TU_DRAW_STATE_DESC_SETS_LOAD ||
       id == TU_DRAW_STATE_VS ||
       id == TU_DRAW_STATE_VS_BINNING ||
       id == TU_DRAW_STATE_HS ||
       id == TU_DRAW_STATE_DS ||
       id == TU_DRAW_STATE_GS ||
       id == TU_DRAW_STATE_GS_BINNING ||
       id == TU_DRAW_STATE_FS ||
       state.writeable)
      enable_mask |= CP_SET_DRAW_STATE__0_DIRTY;
```

The shader groups contain CP_LOAD_STATE that PROGRAM_CONFIG invalidates; DESC_SETS_LOAD reads descriptor memory that may have changed; a writeable state (FDM viewports patched on the GPU per bin) changes under the same address.

**Forgetting all groups.** `tu_disable_draw_states()` sends DISABLE_ALL_GROUPS and sets DIRTY_DRAW_STATE. Its callers are `tu_init_hw`, the tile and sysmem loops (`tu_cmd_render_tiles`, `tu_cmd_render_sysmem`), `tu_CmdEndRendering2EXT` for a pass kept in the pre-chain, the r3d resolve paths in `tu_clear_blit.cc` (`tu_CmdResolveImage2`, `resolve_sysmem`), and `tu_load_gmem_attachment`/`tu_store_gmem_attachment`. `tu_clear_sysmem_attachments` instead disables every group except the two input-attachment groups itself and sets DIRTY_DRAW_STATE directly. While DIRTY_DRAW_STATE is set, `tu_cmd_dynamic_state()` (which has no callers at the pin), the pipeline bind and `tu6_emit_descriptor_sets` do not emit CP_SET_DRAW_STATE themselves; the next draw sends everything. The source comment gives the second reason: it "avoids emitting draw states before renderpass clears".

## 6. Dirty tracking and `tu6_draw_common`

`enum tu_cmd_dirty_bits` at the pin: VERTEX_BUFFERS, DESC_SETS, COMPUTE_DESC_SETS, SHADER_CONSTS, LRZ, VS_PARAMS, TESS_PARAMS, SUBPASS, FDM, PER_VIEW_VIEWPORT, TES, PROGRAM, RAST_ORDER, FEEDBACK_LOOPS, FS, SHADING_RATE, DISABLE_FS, TCS, VS, RAST, then DRAW_STATE = BIT(20), the last bit ("all draw states were disabled and need to be re-enabled").

**How runtime dynamic state reaches Turnip.** Turnip has no `vkCmdSetViewport`-style entry points of its own: the runtime's common `vkCmdSet*` implementations write `cmd->vk.dynamic_graphics_state` and set its dirty bitset, and Turnip reads that at draw time. Turnip itself calls `vk_cmd_set_vertex_binding_strides`, `vk_cmd_set_index_buffer_type`, `vk_cmd_set_cb_attachment_count` and `vk_cmd_set_rendering_attachment_locations` (render-pass and subpass setup) and, on pipeline bind, `vk_cmd_set_dynamic_graphics_state`.

**`tu_emit_draw_state<CHIP>`** walks the dynamic groups. A group is rebuilt when one of its Vulkan dynamic bits is dirty or its extra condition holds, and the bound pipeline has not baked it (`cmd->state.pipeline_draw_states`). It writes into a sub-stream sized by `tu6_<name>_size` (a maximum) with the `tu6_emit_<name>` emitter and closes it with `tu_cs_end_draw_state`. Extra conditions: vertex input on DIRTY_VS; viewport and scissor on FDM or PER_VIEW_VIEWPORT (`DRAW_STATE_FDM`); fragment shading rate on SUBPASS or SHADING_RATE; blend on SUBPASS; rast on SUBPASS, FDM, PER_VIEW_VIEWPORT or RAST; ds and rb_depth_cntl on SUBPASS; patch control points on PROGRAM; prim_mode_sysmem on RAST_ORDER, FEEDBACK_LOOPS or FS. A change of `disable_fs` sets RAST and LRZ.

**`tu6_draw_common`**, in order:

1. `tu_emit_draw_state` if any runtime bit or any Turnip bit other than COMPUTE_DESC_SETS is dirty; then PRIMITIVE_RESTART_ENABLE is dirtied when the draw switches between indexed and not.
2. On DIRTY_FS, `tu_flush_dynamic_input_attachments`; then `tu_emit_cache_flush_renderpass`.
3. PC_CNTL (and VPC_PC_CNTL on A7xx+) and PC_RESTART_INDEX are emitted directly, not as draw state, when their bits or DRAW_STATE are dirty. `tu_renderpass_begin` re-dirties them because "PC_CNTL isn't a part of a draw state and may be changed by blits" (and the restart index since `f66e3d74cb3`).
4. **Early exit** if `tu_emit_draw_state` rebuilt no group and no Turnip bit other than COMPUTE_DESC_SETS is set; steps 5 to 9 are skipped, so the runtime bitset is not cleared on this path.
5. Tessellation: PC_DS_PARAM; CP_SET_SUBDRAW_SIZE on TES, TCS or patch changes, the smaller of the factor and parameter buffer limits, halved on A8XX because the tessellation BO holds two draws, times the patch control points.
6. LRZ through `tu_cs_draw_state` (exactly 8 dwords, +2 with `lrz_track_quirk`, +2 on A7XX+); a feedback loop disables GMEM.
7. DIRTY_SHADER_CONSTS → `tu_emit_consts`; DIRTY_DESC_SETS → `tu6_emit_descriptor_sets`.
8. **With DIRTY_DRAW_STATE**: one CP_SET_DRAW_STATE of 3×(`TU_DRAW_STATE_COUNT` − 2) dwords, every group except the two input-attachment groups (a secondary has no state IB to restore them, and CmdClearAttachments does not touch them). **Otherwise** only the changed groups: CONST, DESC_SETS_LOAD, VB, the rebuilt dynamic groups, VS_PARAMS, FS_PARAMS, LRZ.
9. `tu_cs_sanity_check`, then `dirty &= TU_CMD_DIRTY_COMPUTE_DESC_SETS` and the runtime bitset is cleared.

Why two dirty sets: the runtime's bits say "the API value changed", Turnip's say "something Turnip derives from changed" (shader, subpass, FDM, LRZ), and a group can depend on both.

## 7. What a pipeline bakes, and binding it

`tu_pipeline_builder_emit_state` goes through the same DRAW_STATE list. For each group whose inputs are all static in this pipeline (and whose extra condition can be decided now), it emits the group into the pipeline's own `cs`, stores it in `dynamic_state[id]`, sets the bit in `set_state_mask`, and adds the inputs to `static_state_mask`. Some states are kept dynamic even when static, because draw-time code reads them: the LRZ-relevant depth and stencil state, alpha-to-coverage, line mode ("MSAA needs line mode"), patch control points, vertex-input validity, every input of the DS and RB_DEPTH_CNTL groups (re-emitted depending on the pass's attachments), and under `HAVE_PERFETTO` the viewports and scissors. Conditions: viewport and scissor bake only when the pipeline has all shader state, no per-view or per-layer viewports and no FDM fragment shader; blend only when the attachments are known; rast needs all shader state; prim_mode_sysmem only without coherent UBWC flag caches; shading rate only with `has_attachment_shading_rate`.

`tu_CmdBindPipeline`:

- **Compute**: emits the shader IB straight into `cmd->cs` and keeps `compute_load_state` for dispatch.
- **Graphics**: sets DESC_SETS, SHADER_CONSTS, VS_PARAMS and PROGRAM; `tu_bind_vs`/`tu_bind_tcs`/`tu_bind_tes`/`tu_bind_fs` dirty VS, TCS, TES (+TESS_PARAMS) or LRZ|FS only when the shader actually changes; `tu_bind_gs` dirties nothing. Then `BITSET_ANDNOT` removes the static states from `cmd->vk.dynamic_graphics_state.set`, the runtime's record of what has been set, before `vk_cmd_set_dynamic_graphics_state` copies in the pipeline's dynamic state, because the runtime must compare against real dynamic values, not static state disguised as dynamic. It drops RB_DEPTH_CNTL or DS from `set_state_mask` when the test is on but there is no pass or no such attachment (`5a3b0ce4612`), so the dynamic path emits a safe value. Finally, unless DIRTY_DRAW_STATE is set, it emits CP_SET_DRAW_STATE for the program groups and every group the pipeline sets.
- Since `2cf3bd78b8d` (25 Nov 2026) `cmd->state.program` is a pointer into the pipeline instead of a copy of about 9 KB per bind. The commit says "The pipeline has to outlive the command buffer". `cmd->state.program` is read only while recording (in `tu_cmd_buffer.cc` and `tu_pipeline.cc`, not at submit), so the use-after-free needs recording to continue after the pipeline is destroyed; Vulkan makes such a command buffer invalid [inferred from the readers].

## 8. Pipelines, libraries and the cache

**`tu_pipeline_builder_build`** parses libraries, then compiles shaders unless a library already supplied them (`program.vs_state.size == 0`), and runs `tu_emit_program_state` once both pre-rasterisation and fragment shaders are present (`set_combined_state`). `tu6_emit_load_state`, the descriptor preload group, is built only on A6XX ("Blob doesn't preload state on A7XX"); since `07f3b0b45d3` it preloads at most 16 combined samplers per stage (`TU_MAX_PRELOAD_COMBINED_SAMPLERS_PER_STAGE`), each costing CP time.

**`tu_pipeline_builder_compile_shaders`**:

- Builds a `tu_shader_key` per stage from subgroup size, robustness, view index, dynamic-rendering input attachments, custom resolve, `emulate_alpha_to_coverage` (drirc), multiview mask, FDM and forced sample interpolation.
- With LINK_TIME_OPTIMIZATION it clones the libraries' retained NIR and relinks; fast linking (no LTO) reuses the libraries' compiled variants. Libraries keep post-link NIR and keys when asked to retain link-time information.
- `tu_hash_shaders` hashes the layout, each stage's SPIR-V hash and key, the library state and `ir3_shader_debug_hash_key()` (so `IR3_SHADER_DEBUG` options split the cache). Each shader's cache key is that BLAKE3 plus a stage byte; the NIR key adds 'N'.
- Lookup via `tu_pipeline_cache_lookup` (`tu_shader_ops`) and, when NIR is retained, `tu_nir_cache_lookup` too: both must hit. APPLICATION_PIPELINE_CACHE_HIT is reported only for an application cache, not `device->mem_cache`; before `f098090d620` the flag started false and was never set. A miss with FAIL_ON_PIPELINE_COMPILE_REQUIRED returns VK_PIPELINE_COMPILE_REQUIRED.
- Unused stages get device-wide empty shaders (`empty_tcs`, `empty_tes`, `empty_gs`, `empty_fs`, `empty_fs_fdm`).
- With no layout given, `tu_pipeline_builder_parse_layout` stitches the libraries' set layouts.

Compute uses `tu_hash_compute`. The cache blob (`tu_shader_cache_process_blob`, `481a0c40f7d`, written 14 Aug, landed 29 Sep 2026) stores the raw `tu_const_state`, dynamic descriptor sizes, view mask, active sets, per-layer viewport flag, the raw TES or FS state of the shader, the variant and its optional safe-const variant; loading re-uploads the binary. Any change to `struct tu_const_state` or `struct tu_shader` that the blob stores needs the serialiser updated. Entries from another build are rejected: `vk_pipeline_cache_load()` (`src/vulkan/runtime/vk_pipeline_cache.c`) compares the whole header including `pipelineCacheUUID`, and the disk cache is named by the same UUID, which hashes the build id ([05](05-turnip-architecture.md#3-objects-and-creating-them)). The exception is a build with `TU_BUILD_ID_OVERRIDE` (meson `tu-build-id`): there old entries survive a layout change, and load with the wrong layout, unless the override or the shader-key version (drirc `tu_override_graphics_shader_version`, `tu_override_compute_shader_version`) changes too [inferred].

## 9. Shaders from the driver side

Order: `tu_spirv_to_nir` → `tu_lower_nir` → `tu_link_shaders` (`nir_opt_varyings_bulk`, or `nir_recompute_io_bases` for a lone shader; tessellation modes merged into the TES) → `tu_shader_create`.

- **`tu_lower_nir`**: access optimisation; FS input attachments are lowered (`nir_lower_input_attachments`) and point coord, layer and (with hardware multiview) view index become varyings; `tu_nir_lower_fdm`; acquire/release barriers; hardware or software multiview; forced sample interpolation; explicit IO with 32-bit offsets for push constants, vec2 index plus 32-bit offset for UBO/SSBO, 64-bit global addresses; compute shared memory with zero-init in 16-byte chunks; `nir_lower_mem_access_bit_sizes` for push constants and UBOs before IO lowering (ordering fix `6f26f219568`); `ir3_nir_lower_io`.
- **`tu_shader_create`**: `tu_lower_io` (const layout and descriptor lowering) → `ir3_finalize_nir` → `tu_nir_lower_ssbo_descriptor` (after vectorising, picks the extra 8-bit or 16-bit SSBO descriptor) → `ir3_shader_from_nir` with the wave size, push-constant type, base and size, and const allocations → `ir3_shader_create_variant`, plus a safe-constlen variant if `ir3_exceeds_safe_constlen`. It also derives the FS LRZ status (kill or sample mask → no LRZ writes; no early-Z → LRZ off; FDM before A7 → off).
- **Variants** (`tu_upload_shader`): normal, binning, safe-const, safe-const binning. A VS with transform feedback serves as its own binning variant. `tu_emit_program_state` calls `ir3_trim_constlen` to pick safe-const variants when the stages together exceed the limit; a GS disables the binning VS. Its space estimate per variant includes VPC state, enlarged with transform feedback; the safe-const GS reservation was missing until `b66336c2fad`.

**The const layout `tu_lower_io` hands to ir3**, first to last:

1. Driver params for the VS (draw id at 0, vertex base 1, instance base 2, view index 5, draw-id offset 6). They come first because CP_DRAW_INDIRECT_MULTI uploads them even for zero instances, when the constlen draw state is not applied, and an offset above 0x3f there hangs the GPU (source comment).
2. Push constants, by `tu_push_consts_type`: NONE for size 0; PER_STAGE under `TU_DEBUG=push_consts_per_stage` (only the used range, `5cf8c6b2fee`); SHARED when they fit the chip's shared consts (A6xx with `shared_push_consts`: 8 vec4 = 128 bytes, at base 504); otherwise SHARED_PREAMBLE on A7xx and later, where the shared size is 0, and PER_STAGE on A6xx. So on A7xx and A8xx (the Fold 7's A830) push constants go through the preamble unless `TU_DEBUG=push_consts_per_stage` is set.
3. The dynamic-offset location when the layout cannot be known at compile time (independent sets); preamble chips read the offsets from `dynamic_offsets_ubo` instead.
4. Inline uniform blocks: on chips without `load_inline_uniforms_via_preamble_ldgk` (set in a7xx_gen3) their contents are pushed into consts, at most `MAX_INLINE_UBOS` (4); a variable-size last binding pushes its address instead. (`24d95921188` fixed an out-of-bounds pointer update for inline uniform block writes in `tu_update_descriptor_sets`, `tu_descriptor_set.cc`, not this path.)
5. Bindless base addresses, only when the device enables SSBO emulation, or texel-buffer emulation without `has_resbase` (`compiler_options`); they take const space only on chips without `load_shader_consts_via_preamble`, and preamble chips read them from a driver UBO.

## 10. Descriptor sets

**Memory format.** A slot is 16 dwords (64 bytes, `FDL6_TEX_CONST_DWORDS`); the shader indexes in 64-byte units. Sizes per type: combined image sampler 2 slots (texture then sampler; 3 when subsampled); storage buffer 1 slot, plus one for 16-bit storage without `isam.v`, plus one for 8-bit storage, so 2 slots (128 bytes) on a7xx_base parts such as the A830; inline uniform block `descriptorCount` bytes; mutable the largest of its type list (pool sizing in `tu_CreateDescriptorPool` assumes 2 slots when no list is given); everything else 1 slot. Sets align to `TU_DESCRIPTOR_SET_ALIGNMENT` (64; the source comment says that otherwise "the hardware reads descriptors from the wrong place"). `MAX_SETS` is 8.

**The reserved set.** `max_sets` is 5 on a6xx_base and 8 on a7xx_base. Set `max_sets − 1` is reserved for dynamic UBO/SSBO descriptors unless drirc `tu_dont_reserve_descriptor_set`, which the defaults file sets for vkd3d-proton ("uses push descriptors for root CBVs on Qualcomm… does not use dynamic buffer descriptor offsets"). `usable_sets` gives maxBoundDescriptorSets.

**Layouts** (`tu_CreateDescriptorSetLayout`): bindings sorted by number, each binding's array aligned to 64 bytes; dynamic buffers take no set space and add to `dynamic_offset_size`; a descriptor-buffer layout behaves as partially bound; embedded immutable samplers get their own BO. Immutable samplers are copied into the set at allocation (+16 dwords inside a combined image sampler).

**Pools.** Without FREE_DESCRIPTOR_SET a pool allocates linearly; with it, from a `util_vma_heap` starting at `TU_POOL_HEAP_START`, low addresses first (`cd38201df6d`, 19 Nov 2026, fixed misaligned sets after a reset). HOST_ONLY pools use malloc'd memory. Errors are VK_ERROR_FRAGMENTED_POOL or VK_ERROR_OUT_OF_POOL_MEMORY.

**Binding** (`tu_bind_descriptor_sets`): stores `va | BINDLESS_DESCRIPTOR_64B`; dirties SHADER_CONSTS only if the program uses bindless base consts (`88b01a7c269`) or the set has inline uniforms. Dynamic offsets are applied on the CPU: Turnip copies the dynamic descriptors, patches each (UBO: address += offset; SSBO before A8xx: the offset split into a 64-byte-aligned base and STARTOFFSETTEXELS; A8xx descriptors take a byte address) and writes a fresh reserved set into `sub_cs` on every bind whose layout has dynamic descriptors (`dynamic_offset_offset` not 0). DESC_SETS is emitted lazily at the draw, because ANGLE and zink make several bind calls per draw (source comment). `tu6_emit_descriptor_sets` writes an exact-size draw state for graphics (A6XX also writes HLSQ_BINDLESS_BASE) and writes straight into `cmd->cs` for compute.

**Push descriptors** (`tu_push_descriptor_set`) copy the whole set into `sub_cs` on each push, then bind it as above. **Descriptor buffers**: the set address is the buffer address plus offset; capture-replay needs the kernel's `has_set_iova`; `tu_GetDescriptorEXT` writes the same format. **Inline uniforms**: without `load_inline_uniforms_via_preamble_ldgk` (A6xx, a7xx_gen1/gen2) `tu6_emit_inline_ubo` loads them from set memory by CP_LOAD_STATE6 at execution; with it (a7xx_gen3 and A8xx such as the A830) `tu7_emit_inline_ubo` writes their addresses into the stream and loads them as a driver UBO. **Updates**: `tu_UpdateDescriptorSets` → `tu_update_descriptor_sets` (per generation); templates through `tu_CreateDescriptorUpdateTemplate` and `tu_UpdateDescriptorSetWithTemplate`. There is no VK_EXT_shader_object or descriptor-heap support at the pin.

## 11. Draws: buffers, parameters, indirect, tessellation, feedback

- **Vertex buffers**: `tu_CmdBindVertexBuffers2` rebuilds the VB group (4 dwords × `max_vbs_bound`) on every bind; strides go to the runtime and the VB_STRIDE dynamic group. `63243bcc3ea` fixed the sizes, which had hung the GPU.
- **Index buffer**: address, count and size are kept; every bind calls `vk_cmd_set_index_buffer_type`, which resets the restart index to the type's default ("Binding an index buffer invalidates the custom index value") and dirties it if it differs (`f66e3d74cb3`, 29 Jun 2026).
- **VS params** (`tu6_emit_vs_params`): VFD_INDEX_OFFSET, VFD_INSTANCE_START_OFFSET and a const load of the driver params (on preamble chips also a driver UBO, and for indirect draws only the UBO), skipped when nothing changed. For indirect draws `tu6_emit_empty_vs_params` invalidates the VS const state on preamble chips: "CP_LOAD_STATE6_GEOM from previous draws can override consts loaded for indirect draws".
- **Multi-draw**: one `tu6_draw_common` per call and per-draw VS params. With tessellation it passes the largest vertex count as `draw_count`, which at the pin only reaches the draw tracepoint (`trace_start_draw`), not the subdraw sizing.
- **Indirect**: a wait-for-me before the draw where `indirect_draw_wfm_quirk` is set (A6xx groups). A8xx has no implicit wait before the CP reads indirect parameters, so `tu_flush_for_stage<CHIP>` requests WAIT_FOR_ME immediately; `9931034dca0` (written 5 Apr, landed 20 Apr 2026) replaced a forced FLUSHALL with that. A8xx splits CP_DRAW_INDIRECT_MULTI into chunks of ((1<<20)−1)×4 / stride draws (`14656cee8c3`, then `7638039f12d`, which fixed GPU faults; both written 2 Sep and landed 22 Oct 2026).
- **Transform feedback**: bind, begin and end are wrapped in SYSMEM|BINNING conditionals; buffer bases are 32-byte aligned with the remainder in the offset (`460ed359164` fixed the size); a pass that uses it falls back to sysmem when binning cannot be used (`xfb_used`).
- **Conditional rendering**: the predicate is copied to a global (for both BR and BV on A7xx+) and drives CP_DRAW_PRED_ENABLE_GLOBAL and CP_SET_DRAW_PREDICATE.
- **Tessellation and geometry**: HS and DS groups carry the shaders; tessellation parameters are DIRTY_TESS_PARAMS; the subdraw sizing in section 6 must match the tessellation BO (`4b9c74d0af5` fixed truncation).

## 12. Compute dispatch

`tu_dispatch` returns on zero work groups (direct dispatch only), re-emits the shader state when the render-pass stomper stream exists (`dbg_renderpass_stomp_cs`, flag `renderpass`) and then dirties COMPUTE_DESC_SETS (`4b1cfc1b6ac`), always calls `tu_emit_cache_flush`, emits the constants as an IB each time, the descriptor sets on COMPUTE_DESC_SETS, sets RM6_COMPUTE, the NDRANGE registers and, on A7XX+, the work-group engine control, then CP_EXEC_CS or CP_EXEC_CS_INDIRECT. Unaligned indirect dispatch goes through CP_RUN_OPENCL, with a WFI on A8XX before its read-modify-writes. When a shader's instruction length exceeds `instr_cache_size` (127 on a7xx_base) it writes SP_PS_INSTR_SIZE as a workaround.

## 13. Secondaries and stale state

- **Secondaries** (`tu_CmdExecuteCommands`): a RENDER_PASS_CONTINUE secondary's draw and epilogue streams are appended and its LRZ state merged; otherwise visibility-stream patch points and the pre-chain are handled ([07](07-turnip-tiled-rendering.md)). A secondary begins with zeroed state (plus DIRTY_SUBPASS if it is RENDER_PASS_CONTINUE), without `tu_init_hw`, so it cannot assume any register. Afterwards the primary sets `cmd->state.dirty = ~0u` ("TODO: set dirty only what needs to be") but leaves the runtime dynamic bitset alone, and resets the cache state.
- **Stale registers**: a register Turnip writes on one path and relies on on another is the classic Adreno bug. `TU_DEBUG_STALE_REGS_RANGE` (two hex offsets, "%x,%x") and `TU_DEBUG_STALE_REGS_FLAGS` (`cmdbuf`, `renderpass`, `inverse`; default cmdbuf) make `tu_init_dbg_reg_stomper` (called from `tu_CreateDevice`) build streams that write 0xffffffff to every register in the range that the XML marks with a `usage=` tag (lists generated by `dump_reg_usages`): at command-buffer start (`tu_init_hw`), and with `renderpass` at each pass begin (`tu_CmdBeginRenderPass2`, `tu_CmdBeginRendering` when not resuming) and at blit setup outside a pass (`r2d_setup_common`, `r3d_setup`). Dispatch does not stomp; with the renderpass stream present, `tu_dispatch` only re-emits the shader state. A bug shows as a hang or wrong output that moves with the range; bisect the range. `0aaea5d038e` fixed a stale GRAS_LRZ_CNTL2 in 3D blits, found with RANGE=0x810b,0x810b.
- `fd_reg_stomp_allowed` (`freedreno_stompable_regs.h`) has cases only for A6XX and A7XX and ends in UNREACHABLE("Unknown GPU"), and UNREACHABLE is an assert plus `__builtin_unreachable`. So on A8xx such as the A830, setting `TU_DEBUG_STALE_REGS_RANGE` aborts `vkCreateDevice` in debug builds and is undefined behaviour in release builds [inferred from the switch; not run]. The CI lines for it are commented out in the a750 and a660 test files, the a750 one with "constant gpu hangs".
- Other stale-state fixes worth knowing: `78fd465cef8` (9 Nov 2026) writes the unused stages' SP_xS_BASE, because a base left by another process caused UCHE faults; `cadc7e42fb7` invalidates A6xx shared consts before disabling them; `42ea820b267` added missing A8xx clear registers; `5cb6e8cb888` re-emits attachment state on resume.

## Invariants

- **I1.** Every register emission goes through a `tu_cs` that was reserved first (`tu_cs_reserve`, or the packet builders). An EXTERNAL or `tu_cs_draw_state` stream never grows; overrunning it in a release build writes past its end, presumably over the next allocation in the sub-stream BO [inferred: `tu_cs_reserve` only asserts on that path].
- **I2.** `tu_cs_draw_state(sub_cs, cs, size)` must be filled to exactly `size` dwords (`assert(cs->cur == cs->end)`). Symptom of a wrong size: the CP executes leftover garbage, or the assert fires.
- **I3.** Any state that a later draw relies on and that blits, clears or other passes can change must either be a draw-state group or be re-dirtied in `tu_renderpass_begin` (as PC_CNTL and the restart index are). Symptom: wrong primitive restart or sample count after a clear.
- **I4.** Code that invalidates the CP's groups calls `tu_disable_draw_states()` (or sets `TU_CMD_DIRTY_DRAW_STATE`), and every immediate CP_SET_DRAW_STATE emitter of a group that the full re-send covers checks that bit first (`tu_CmdBindPipeline`, `tu6_emit_descriptor_sets`). The exception is `tu_set_input_attachments`, which emits unconditionally because the re-send skips its groups. Symptom: a group emitted before a render-pass clear, then lost.
- **I5.** `TU_CMD_DIRTY_DRAW_STATE` is the highest dirty bit, and every bit is distinct. `789e7651610` added a bit equal to it and `6de00252ff7` had to fix the collision.
- **I6.** A pipeline that bakes a group sets it in `set_state_mask`, and its static inputs in `static_state_mask`, so that `tu_CmdBindPipeline` removes them from the runtime's view. Symptom of a mismatch: a later `vkCmdSet*` is ignored, or a dynamic group overrides the baked one.
- **I7.** Unused stages use the device's empty shaders, whose const layout must say "absent" (UINT32_MAX offsets, −1 dynamic sizes), not 0. Symptom: zeros loaded over c0 (P1).
- **I8.** Groups whose contents can change without a new address carry DIRTY (`tu_cs_emit_draw_state`): any new GPU-patched or shader-loading group must be added there.

## Pitfalls

- **P1.** [log] `5de9701e081` (2 Dec 2026): the empty FS had `dynamic_offset_loc` 0 instead of UINT32_MAX, so `tu6_emit_dynamic_offset()` emitted a CP_LOAD_STATE6_FRAG of zeros into c0 for every pipeline without an FS; it broke a DX game on A660. Related: `245fb9d0b81` (empty shaders' dynamic sizes), `497c9e9ef42` (use the empty FS when linking without an FS library).
- **P2.** [log] `789e7651610` (written 20 Mar, landed 1 May 2026) added `TU_CMD_DIRTY_VS` as BIT(18) while DIRTY_DRAW_STATE was BIT(18); `6de00252ff7` (28 May 2026) moved DRAW_STATE up. [inferred] Every VS change then also forced a full re-send at the next draw and stopped the pipeline bind's immediate CP_SET_DRAW_STATE, and every DRAW_STATE set re-dirtied vertex input: extra work rather than wrong state, since both bits are only cleared together in `tu6_draw_common`.
- **P3.** [log] `0e3654a1675`: several `tu_cs` paths did not sanitise IB sizes, so an IB could exceed what the CP accepts; they now go through `tu_sanitize_ib_size`.
- **P4.** [log] `14656cee8c3` (indirect draws) and `7638039f12d` (indirect count draws), both written 2 Sep and landed 22 Oct 2026: A8xx indirect multi-draw needs chunking; the commits say large draws "may trigger GPU faults". [inferred from `tu_indirect_draw_max_count`'s fetch limit of ((1<<20)−1)×4 bytes] Without it the CP fetches past what one packet may read.
- **P5.** [log] `cd38201df6d`: descriptor pools with FREE_DESCRIPTOR_SET returned misaligned sets after `vkResetDescriptorPool`.
- **P6.** [log] `09a0d20517e`: use-after-free in descriptor set creation; `91a36b060e9`: a scissor count of 0; `8628523f0ff`: the FDM re-emit condition of the viewport groups.
- **P7.** [log] `78fd465cef8`: a register Turnip never wrote (an unused stage's base) kept another process's value. [inferred] On KGSL the GPU is shared with other apps, so "never written" is not "zero".
- **P8.** [src] `DRAW_STATE(blend_constants, VK_DYNAMIC_STATE_BLEND_CONSTANTS, ...)` in `tu_pipeline.cc` passes the Vulkan enum where `TU_DYNAMIC_STATE_BLEND_CONSTANTS` is meant; both are 4, so it works by coincidence. Reordering `enum tu_dynamic_state` would break it silently.
- **P9.** [src] Variant register packers drop fields the generation lacks without warning (section 4). Setting a field on A8XX that only A6XX/A7XX have compiles and does nothing.

## How to change it

- **Add a dynamic state to an existing group**: add the `MESA_VK_DYNAMIC_*` bit to the group's `tu_<name>_state[]` array in `tu_pipeline.cc` (the DRAW_STATE lines in `tu_pipeline_builder_emit_state` and `tu_emit_draw_state` take the array, so both see it), read it in `tu6_emit_<name>`, update `tu6_<name>_size`, and expose the feature bit. Exemplar: `3cb4776ede4` (21 Jan 2026) moved `MESA_VK_DYNAMIC_DS_DEPTH_BOUNDS_TEST_BOUNDS` from `tu_ds_state[]` to `tu_rb_depth_cntl_state[]` and changed both groups' sizes.
- **Add a draw-state group**: there is no free slot (32 of 32). A new group needs a shared slot as `TU_DYNAMIC_STATE_A7XX_FRAGMENT_SHADING_RATE` does, or merging two groups. The pattern, from `2ab8eff511d` (1 Nov 2024): the `tu_<name>_state[]` list, `tu6_<name>_size`, `tu6_emit_<name>`, the entry in both DRAW_STATE sites, and its enable mask in `tu_cs_emit_draw_state` if it is not for all passes.
- **Add a dirty bit**: insert it before `TU_CMD_DIRTY_DRAW_STATE` and bump that one, set it where the input changes, consume it in `tu6_draw_common` or as an extra condition. Exemplar: `0edbafcb37d` (12 Jan 2026, TCS); then check that `tu_CmdExecuteCommands`'s `~0u` still covers it.
- **Expose a feature**: `tu_get_features` and properties in `tu_device.cc` plus the state plumbing. Exemplars: `f66e3d74cb3` (primitive restart index, with state plumbing), `6f033320547` (subgroup ballot) and `64adb6a1bf7` (maximal reconvergence), which only advertise.
- New register writes use the generated packers or `tu_crb`, never raw offsets; per-generation differences go under `if (CHIP >= A7XX)` in templated code.

## How to check

- dEQP groups that cover this file (plain names): dEQP-VK.pipeline.fast_linked_library.*, pipeline.pipeline_library.*, pipeline.monolithic.*, binding_model.shader_access.*, transform_feedback.*, conditional_rendering.*, draw.dynamic_rendering.*.
- `TU_DEBUG=flushall` or `syncdraw` ([11](11-debugging-and-testing.md)): if a bug disappears, suspect a missing flush or wait, not state. Any `TU_DEBUG` flag at all skips the early return in `tu_emit_cache_flush_renderpass` (`likely(!tu_env.debug)`), but without `flushall` or `syncdraw` `tu6_emit_flushes` then emits nothing extra, so other flags cost CPU time only [inferred].
- `TU_DEBUG=push_consts_per_stage` switches the push-constant path (section 9); `rast_order` forces rasterisation-order access; `dynamic` routes legacy render passes through the dynamic-rendering code; `nir` prints the NIR straight after SPIR-V translation (`tu_spirv_to_nir`), before Turnip's lowering.
- `TU_DEBUG_STALE_REGS_RANGE`/`_FLAGS` on A6xx or A7xx for state leaks (not A8xx, section 13).
- Debug builds: the `tu_cs_emit_regs` consecutive-register check, the variant packers' field-range asserts, and the draw-state size asserts only fire there.

## In flux at the pin

- A8xx support is being filled in: indirect chunking (Sep 2026), the WAIT_FOR_ME change (Apr 2026), the clear registers, and the stomper's missing A8xx case.
- `cmd->state.program` became a pointer on 25 Nov 2026 (`2cf3bd78b8d`); the descriptor preload limit (`07f3b0b45d3`) on 25 Nov; the cache blob layout (`481a0c40f7d`) on 29 Sep 2026.
- DRAW_STATE was renumbered three times in 2026 (TCS in `0edbafcb37d`, the VS collision fix `6de00252ff7`, RAST in `d88c1837853`): patches based on older trees conflict here.
- The empty-shader const fixes landed between 21 Nov and 2 Dec 2026 (`245fb9d0b81`, `497c9e9ef42`, `5de9701e081` the day before the pin).

## Terms

- **Draw state**: an IB the CP replays before each draw, by group id (CP_SET_DRAW_STATE).
- **Sub-stream**: a piece of the SUB_STREAM `sub_cs`, written through a temporary EXTERNAL stream.
- **Baked** state: a group a pipeline emitted at creation; **dynamic**: rebuilt per command buffer.
- **Safe-const variant**: a variant using fewer consts, picked when stages together exceed the limit.
- **Shared consts / preamble**: push constants shared by all stages; on A7xx+ loaded by a shader preamble.
- **Reserved set**: the last descriptor set, used for patched dynamic buffer descriptors.
- **Stomper**: the debug code that fills registers with 0xffffffff to expose stale state.

## Not covered

- Render passes, GMEM, tiling, LRZ internals, FDM and secondaries inside passes: [07](07-turnip-tiled-rendering.md).
- Image layouts, formats and blits: [08](08-turnip-images-formats-blits.md).
- ir3's own passes, constlen, preambles and register allocation: [09](09-ir3-compiler.md).
- Ray tracing, acceleration structures and queries.
- The runtime's graphics state and pipeline cache internals: [04](04-vulkan-runtime.md).

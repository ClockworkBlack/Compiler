# Recipes: the common Turnip and ir3 changes, step by step

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you are about to make one of the routine changes below and want the files in order, the traps that bit earlier authors, and the tests a reviewer will expect
> **Read first:** [05](05-turnip-architecture.md) and [06](06-turnip-command-stream-and-state.md) for Turnip, [09](09-ir3-compiler.md) for ir3; [14](14-pitfalls-and-review-checklist.md) for the checklist to run before handing over
> **Covers:** twelve recipes, each built from one or two commits read in full at the pin: `f5f841333e6`, `a58e5881f5c`, `64adb6a1bf7`, `f66e3d74cb3`, `15d4459ec6d`, `a4239c5bd99`, `57986ae5ec5`, `e1fd5a4a573`, `24d7df7bc96`, `9e285a37f99`, `6b0df4b01a7`, `3c0803f5a17`, `2ce86eedc5d`, `de38dabcce2`, `01fdb126c01`

## 1. The model in one screen

- **Most routine changes touch three to five files, in a fixed order**: a declaration (an enum, a table, a Python generator), the code that reads it, `docs/features.txt` or the expectation files, and nothing else. The exemplars below are small on purpose: `f5f841333e6` is 3 files, `64adb6a1bf7` is 4, `15d4459ec6d` is 4.
- **Generated code is everywhere.** Device properties and quirks (`freedreno_devices.py`), drirc options (`tu_drirc_gen.py`), tracepoints (`tu_tracepoints.py`), registers (`src/freedreno/registers/adreno/*.xml`) and shader statistics (`src/util/shader_stats.xml`) are all Python or XML that generates C. Edit the source, never the generated file.
- **Anything that changes generated shader code must change a cache key.** `struct tu_shader_key` (in the pipeline hash, `tu_pipeline.cc`) and `compiler_options` (in `tu_device_get_cache_uuid()`) are hashed whole, so a new field is keyed automatically, but only if it is in one of those structs and has no padding ([14](14-pitfalls-and-review-checklist.md#4-turnips-classes-with-lessons), class X).
- **The test is part of the change.** An extension removes `Fail` lines from `src/freedreno/ci/`; a compiler change carries statistics; a fix names the CTS test or game it fixes.
- **Every recipe ends with the same trailers**: `Fixes:` if a commit broke it, otherwise `Backport-to:` if a release needs it, and the AI trailer as `../00-ai-rules.md` says ([14, section 7](14-pitfalls-and-review-checklist.md#7-what-the-trailers-themselves-get-wrong)).

## 2. Map

| # | Recipe | Exemplar | Files in the exemplar |
|---|---|---|---|
| 3 | A `TU_DEBUG` flag | `f5f841333e6` | 3 |
| 4 | A drirc option and a per-application workaround | `a58e5881f5c` (+ `9b322347264`) | 1 (13 in `9b322347264`, which added the option with its feature) |
| 5 | Exposing an extension or feature | `64adb6a1bf7` | 4 |
| 6 | A dynamic state | `f66e3d74cb3` | 3 |
| 7 | A device id or a hardware quirk | `a4239c5bd99`, `15d4459ec6d` | 1, 4 |
| 8 | A register definition fix | `57986ae5ec5` | 8 |
| 9 | A NIR lowering pass in the Turnip/ir3 path | `e1fd5a4a573`, `24d7df7bc96` | 9, 3 |
| 10 | An ir3 optimisation with statistics | `9e285a37f99` | 1 |
| 11 | A tracepoint | `6b0df4b01a7` | 3 |
| 12 | A tiling or LRZ bug fix | `3c0803f5a17`, `2ce86eedc5d` | 1, 2 |
| 13 | A CI expectation or flake | `de38dabcce2` | 1 |
| 14 | A stable backport | `01fdb126c01` | as the original |

## 3. A `TU_DEBUG` flag

**Exemplar:** `f5f841333e6` "tu: Add TU_DEBUG=gmem_warmup to preallocate a large VSC for GMEM rendering" (Emma Anholt, landed 28 Aug 2026). The message says why: performance testing otherwise "may have to loop frames multiple times before getting a real binned execution".

**Files, in order:**
1. `src/freedreno/vulkan/tu_util.h`, `enum tu_debug_flags`: add a bit at the end.
2. `src/freedreno/vulkan/tu_util.cc`, `tu_debug_options[]`: add the lower-case name.
3. The use, behind `TU_DEBUG(NAME)`. Here in `tu_CreateDevice()`: VSC pitches `0x4000` and `0x80000` (plus `VSC_PAD`) instead of `0x1000` and `0x4000`.

```c src=src/freedreno/vulkan/tu_util.h
   TU_DEBUG_COMM                     = BITFIELD64_BIT(33),
   TU_DEBUG_NOFDM                    = BITFIELD64_BIT(34),
   TU_DEBUG_NO_CONCURRENT_BINNING    = BITFIELD64_BIT(35),
   TU_DEBUG_FORCE_CONCURRENT_BINNING = BITFIELD64_BIT(36),
   TU_DEBUG_COMPUTE_ROUND_ROBIN      = BITFIELD64_BIT(37),
   TU_DEBUG_GMEM_WARMUP              = BITFIELD64_BIT(38),
};
```

**Traps:**
- **Bit 23 is free** since `82b868960e0` removed `TU_DEBUG_NOCONFORM`. Do not reuse a freed bit for something with a different meaning in the same release window: old scripts that set the old name are silently ignored (unknown names are not an error), but a reused bit is not.
- **Runtime toggling.** `TU_DEBUG(name)` reads `tu_env.debug` with an atomic load, because some flags can change while the application runs through the `TU_DEBUG_FILE` mechanism. Only flags in `tu_runtime_debug_flags` (`tu_util.cc`) may change at run time. A flag read once at device creation, as `gmem_warmup` is, must not be added there; use `TU_DEBUG_START(name)` if you read it after start-up and need the start-up value.
- **The docs.** The comment above `tu_runtime_debug_flags` says "Keep in sync with the list of flags in 'docs/drivers/freedreno.rst'". At the pin, `gmem_warmup` and `computeroundrobin` are in the code but not in that file `[src]`. Add a line there for a flag users will set.
- **A flag that changes compilation** must reach the compiler options or the shader key, or the pipeline cache will serve shaders built without it: `tu_physical_device_compiler_options_init()` copies `TU_DEBUG(NOMULTIPOS)` and `TU_DEBUG(COMPUTE_ROUND_ROBIN)` into `compiler_options` for exactly this reason.

**Tests:** none in CI for a debug flag. Run one workload with and without it, and say in the message what it is for.

## 4. A drirc option and a per-application workaround

**Exemplar for the workaround:** `a58e5881f5c` "tu: Enable SSBO emulation for Memories in Orbit and Uncharted 4" (landed 1 Dec 2026): one file, six lines.

```xml src=src/freedreno/vulkan/00-turnip-defaults.conf
        <application name="MIO: Memories in Orbit" application_name_match="^mio[.]exe$">
            <option name="tu_enable_ssbo_emulation" value="true" />
        </application>
```

**Files for a workaround using an existing option:** only `src/freedreno/vulkan/00-turnip-defaults.conf`, inside `<device driver="turnip">`. Match on `application_name_match` (a regular expression over the name the application gives Vulkan; under DXVK and vkd3d-proton that is the `.exe` name), or on `<engine engine_name_match=...>` for an engine-wide rule. The file's head declares entities through which vkd3d-proton reports the game engine (`VKD3D_APPLICATION_VERSION_ENGINE_UNREAL_ENGINE_5` and others).

**Files for a new option** (as `9b322347264` added `tu_enable_ssbo_emulation`, 10 Jun 2026):
1. `src/freedreno/vulkan/tu_drirc_gen.py`: a `B(...)`, `I(...)` or `E(...)` entry with a default, a description and a `c_name`. The generator places it in a group (`debug_options`, `perf_options`, a misc group) that becomes `instance->drirc.<group>.<c_name>`.
2. The reader. For a compile-affecting option, copy it into `compiler_options` in `tu_physical_device_compiler_options_init()` (`tu_device.cc`), which `tu_device_get_cache_uuid()` hashes whole.
3. The use.
4. `00-turnip-defaults.conf`: the applications that need it.

**Traps:**
- **The option may do nothing on your GPU.** `enable_ssbo_emulation` is copied only when `max_storage_buffer_range_bytes` is below `TU_D3D12_MAX_STORAGE_BUFFER_RANGE_BYTES`, with `assert(fd_dev_gen(&device->dev_id) <= 7)`. A8xx parts have the real limit (`652864e385f`), so the two games above get no change on an Adreno 830 `[src]`. Check the reader before you add a game to a list.
- **Cache key.** `fd99d813af9` had to add `allow_oob_indirect_ubo_loads` to the cache UUID after the fact; today it is in `compiler_options` with the rest. And `823a324e335` corrected that struct's padding bitfield (five flags plus 28 bits overflowed one `uint32_t`; it is 27 bits now): size the padding again when you add a flag ([14](14-pitfalls-and-review-checklist.md#4-turnips-classes-with-lessons), class X).
- **Old macros.** Before `aa26be6ea94` (2 Jun 2026) Turnip declared options with `DRI_CONF_*` macros in `src/util/driconf.h` and `00-mesa-defaults.conf` (as `e1fd5a4a573` still did). A patch from before June 2026 must be ported to `tu_drirc_gen.py` ([05](05-turnip-architecture.md#in-flux-at-the-pin)).
- **Prefer an engine rule** when the bug is the engine's: `a799b0baca9` extended SSBO emulation from single games to all Unreal Engine 5 titles reported by vkd3d-proton, accepting "some collateral damage" because vkd3d-proton cannot always tell UE4 from UE5.

**Tests:** the game itself; say which GPU and what was wrong ("lose level geometry on Adreno 7xx with the native 128 MiB SSBO limit"). Nothing in CI reads the conf file.

## 5. Exposing an extension or feature

**Exemplar:** `64adb6a1bf7` "tu: Advertise VK_KHR_shader_maximal_reconvergence" (landed 8 Nov 2026). The message gives the hardware condition: the extension "requires subgroup and quad operations to be supported across all shader stages", so it is exposed only where `has_getfiberid` is true.

**Files, in order:**
1. `src/freedreno/vulkan/tu_device.cc`, `get_device_extensions()`: `.KHR_shader_maximal_reconvergence = device->info->props.has_getfiberid,`.
2. The same file, `tu_get_features()`: `features->shaderMaximalReconvergence = pdevice->info->props.has_getfiberid;`. Properties go in `tu_get_properties()`.
3. `docs/features.txt`: add `tu` (or `tu/a7xx+`) to the extension's line.
4. `src/freedreno/ci/`: remove `Fail` lines that now pass (here `dEQP-VK.info.device_extension_dependencies` on the A660), and add slow tests to `freedreno-a6xx-skips.txt` with a comment saying why.

**Traps:**
- **Dependencies.** `dEQP-VK.info.device_extension_dependencies` fails if an exposed extension's required extension or Vulkan version is missing. `825523d2eac` exposed quad control and left that test failing until this commit [inferred: the removed `Fail` line]; `67a59892af1` had to limit `KHR_internally_synchronized_queues` to devices reporting Vulkan 1.1, and `8116745e085` did the same for the layered FDM extension. (`82b868960e0` later made every A6xx part Vulkan 1.3, removed that helper and set the queues gate back to `true`: re-check such gates when the API version changes.)
- **Condition the extension and the feature the same way**, or a device reports a feature bit for an extension it does not expose.
- **The A702** lacks much (`is_a702` gates line rasterisation, geometry and tessellation shaders); check its props before writing `true`.
- **`Fixes:` makes it a backport.** This commit carries `Fixes: 825523d2eac`, so it was picked into 26.3.1 as `01fdb126c01`. Leave the trailer off a feature you do not mean to backport ([14, section 7](14-pitfalls-and-review-checklist.md#7-what-the-trailers-themselves-get-wrong)).
- **Implementation is usually elsewhere.** Exposure is the last commit of a series; the series implements the lowering in NIR or ir3 first (for quad control, `24d7df7bc96` later fixed a terminate interaction).

**Tests:** the extension's `dEQP-VK` group on every generation the condition enables, plus `dEQP-VK.info.*` and `dEQP-VK.api.info.*`.

## 6. A dynamic state

**Exemplar:** `f66e3d74cb3` "tu: Implement VK_EXT_primitive_restart_index" (landed 14 Jul 2026), three files.

**Files and pattern:**
1. `src/freedreno/vulkan/tu_device.cc`: extension and feature bit (recipe 5).
2. `src/freedreno/vulkan/tu_cmd_buffer.cc`, three places:
   - In `tu_renderpass_begin()`: `BITSET_SET(cmd->vk.dynamic_graphics_state.dirty, MESA_VK_DYNAMIC_IA_PRIMITIVE_RESTART_INDEX)`, because `PC_RESTART_INDEX` "is emitted directly into draw_cs and must be re-emitted for each renderpass".
   - In `tu_CmdBindIndexBuffer2KHR()`: `vk_cmd_set_index_buffer_type(&cmd->vk, indexType)`, quoting the spec: "Binding an index buffer invalidates the custom index value."
   - In `tu6_draw_common()`: emit `PC_RESTART_INDEX` when that dynamic bit is dirty or `TU_CMD_DIRTY_DRAW_STATE` is set.
3. `docs/features.txt`.

The Vulkan runtime does the API side: `vkCmdSetPrimitiveRestartIndexEXT` is implemented once in `src/vulkan/runtime/` and stores the value in `cmd->vk.dynamic_graphics_state`. The driver only reads it and decides when to emit ([04](04-vulkan-runtime.md)).

**Two ways to emit**, and the traps of each ([06, section 6](06-turnip-command-stream-and-state.md#6-dirty-tracking-and-tu6_draw_common)):
- **Directly into `draw_cs`**, as here. Cheap, but the value is lost at every render-pass boundary and when draw states are disabled, hence the two re-dirty sites. Missing one is class D.
- **In a draw-state group** (`TU_DYNAMIC_STATE_*`), for state that pipelines also bake. Each `MESA_VK_DYNAMIC_*` bit must be mapped to the group that emits it; `3cb4776ede4` fixed `DS_DEPTH_BOUNDS_TEST_BOUNDS` missing from `TU_DYNAMIC_STATE_RB_DEPTH_CNTL`.
- **A new `TU_CMD_DIRTY_*` bit** goes before `TU_CMD_DIRTY_DRAW_STATE`, which must stay the highest: `6de00252ff7` fixed a collision where `TU_CMD_DIRTY_DRAW_STATE` was `BIT(18)` and another bit had the same value.

**Tests:** the message says it "Passes dEQP-VK.pipeline.*.primitive_restart_index.* on VK CTS main"; also run the dynamic-state groups with secondaries (`dEQP-VK.dynamic_state.*`).

## 7. A device id or a hardware quirk

**A new chip id for a known part.** `a4239c5bd99` "freedreno: Add chip-id support for Adreno 831" (landed 20 Nov 2026) adds one line to an existing `add_gpus([...])` list in `src/freedreno/common/freedreno_devices.py`:

```python src=src/freedreno/common/freedreno_devices.py
        GPUId(chip_id=0xffff44050000, name="Adreno (TM) 830"),
        GPUId(chip_id=0xffff44050001, name="Adreno (TM) 830"),
        GPUId(chip_id=0x44050001, name="Adreno (TM) 830"), # KGSL
        GPUId(chip_id=0x44050100, name="Adreno (TM) 831"), # KGSL
```

**Traps for ids:**
- **Two kernels, two ids.** drm/msm reports the chip id with the speed-bin fuse in the top 16 bits (`0xffff` here means "any fuse"); KGSL reports it without. `712e23c1b30` found the same A830 named "830v1" under msm and "830" under KGSL, and renamed the msm entry. Add both forms, with the same name, when the part runs under both.
- **Wildcards match first-found.** An entry with a wildcard byte matches every revision; `85dea57e567` now orders wildcards after exact entries, but a new wildcard can still shadow a neighbour's id. Run the generator's dump and check the id you added resolves to your entry.
- **The name is an API.** It appears as the Vulkan device name, so drirc rules and outside tools may match on it.
- **Copying a neighbour's entry copies every value** ([14, section 6](14-pitfalls-and-review-checklist.md#6-the-common-register-and-layout-classes)).

**A new quirk.** `15d4459ec6d` "tu/a6xx: Add and handle QCTDD05884411_stencil_toggle quirk" (landed 2 Dec 2026), four files in this order:
1. `src/freedreno/common/freedreno_dev_info.h`: a bit in the `quirks` struct, with a comment stating the hardware bug ("Two back-to-back draws in EARLY_Z_LATE_Z mode with D32_SFLOAT_S8_UINT depth/stencil, which differ in whether stencil test is enabled, may hang the GPU").
2. `src/freedreno/common/freedreno_dev_info.py`, `quirk_names`: `"QCTDD05884411": "stencil_toggle"`. The generator turns the bug number and the suffix into the field name `QCTDD05884411_stencil_toggle`.
3. `src/freedreno/common/freedreno_devices.py`: `QCTDD05884411 = True` on the templates that have the bug (four A6xx templates here).
4. The use, read with `FD_QUIRK(info, QCTDD05884411_stencil_toggle)` in Turnip or `IR3_QUIRK(compiler, name)` in ir3. Here `tu6_build_depth_plane_z_mode()` forces `A6XX_LATE_Z` for those draws, under `CHIP == A6XX`.

**Traps for quirks:** set the quirk on templates, not on single parts, unless only one part has it; keep the `CHIP ==` guard in Turnip as well, because templates are shared across generations; `FD_DEV_FEATURES=QCTDD05884411_stencil_toggle=0` turns it off for testing (the full field name, [10](10-adreno-hardware-generations.md)); and `python3 src/freedreno/common/freedreno_devices.py -p <build>/src/freedreno/registers/adreno/ -q` (the generator's entry point, as `src/freedreno/common/meson.build` runs it; needs PyYAML and a build that generated the register `.py` files) lists the quirks of every A6xx-and-later part to check the result.

**Tests:** for an id, that the driver loads on the part (only the author's device can show it; no A8xx board is in CI). For a quirk, the hang or failure it avoids, and the performance cost where it forces a slower path.

## 8. A register definition fix

**Exemplar:** `57986ae5ec5` "freedreno/a6xx: Define CONSTANTRAMMODE" (Connor Abbott, landed 30 Apr 2025), which carries `Fixes: 5879eaac185`. A register known only as `SP_CS_UNKNOWN_A9B1` with bits `UNK5` and `UNK6` was understood: bits 5–6 select how the local buffer is split between constants and local memory, and "the programmed value must be at least the actual CONSTLEN".

**Files, in order:**
1. `src/freedreno/registers/adreno/a6xx.xml`: a new `<enum name="a6xx_const_ram_mode">` (`CONSTLEN_128`, `_192`, `_256`, `_512`, the last "a7xx only"), the register renamed, and one two-bit `<bitfield ... type="a6xx_const_ram_mode">` replacing the two unknown bits, with a `<doc>`.
2. Every user of the old names: `src/freedreno/vulkan/tu_shader.cc`, `tu_device.cc`, `src/gallium/drivers/freedreno/a6xx/fd6_compute.cc`, `src/freedreno/computerator/a6xx.cc`.
3. The decoder reference logs, because the decoder prints register and field names: at the time under `src/freedreno/.gitlab-ci/reference/`, at the pin `src/freedreno/tests/reference/` (for example `crash.log`).

**Traps:**
- **Names keep moving.** At the pin the same register is `SP_CS_CNTL_1` (`usage="compute"`), not the `SP_CS_CTRL_REG1` this commit chose. Find a register's history with `git log -S'0xa9b1' -- src/freedreno/registers/` rather than by name.
- **Both drivers share the XML.** A rename breaks the gallium driver and the tools as well as Turnip; build with `-Dgallium-drivers=freedreno -Dtools=freedreno` too.
- **Decoder output is tested.** `src/freedreno/decode/meson.build` defines `cffdump-*` and `crashdec-*` tests that diff the decoder's output against `src/freedreno/tests/reference/*.log`, and `checkregs-a6xx`, `-a7xx`, `-a8xx` tests that check the XML for overlapping definitions. A rename that is not reflected in the reference logs fails `meson test --suite freedreno`.
- **Per-generation registers.** A field that exists only on some generations must be marked so in the XML (`variants=`) and emitted under `CHIP` conditions; the A8xx register files are separate (`a8xx_descriptors.xml`, `a8xx_enums.xml`).
- **Units.** `7ea5e51c8a3` "tu: Fix gen8 TEX_LINE_OFFSET" is the companion lesson: on A8xx the field is in bits, so `tu_desc_set_tex_line_offset()` multiplies by 8 for `CHIP >= A8XX`. Write units in the XML `<doc>`.

**Tests:** `meson test -C <build> --suite freedreno`, then the CTS group the register affects (here compute with large constant counts, `5879eaac185`'s area).

## 9. A NIR lowering pass in the Turnip/ir3 path

**Wiring an existing NIR pass:** `24d7df7bc96` "tu: Lower terminate to demote in fragment shaders" (landed 8 Nov 2026, `Fixes: 825523d2eac`). "Terminate did not stop the fiber from executing in fragment shaders, and terminated fibers incorrectly participated in subsequent subgroup operations." The fix is nine lines in `tu_spirv_to_nir()` (`tu_shader.cc`): for `MESA_SHADER_FRAGMENT`, `NIR_PASS(progress, nir, nir_lower_terminate_to_demote)`, and only if that made progress, `nir_lower_halt_to_return` then `nir_lower_returns`. It removes the now-passing test from two expectation files.

**Writing a new pass:** `e1fd5a4a573` "tu: Enable alpha-to-coverage emulation" (Connor Abbott, landed 20 Mar 2026), nine files. The hardware's alpha-to-coverage "gives visually poor results for many games", so a drirc option replaces it with shader code.
1. `src/freedreno/vulkan/tu_nir_lower_demote_samples.cc` (new): turns `demote_samples` into writes to a local `sample_mask` initialised to `~0`, and ends with `return nir_progress(progress, entrypoint, nir_metadata_control_flow);`.
2. `src/freedreno/vulkan/meson.build`: the new file. `src/freedreno/vulkan/tu_shader.h`: the declaration.
3. `src/freedreno/vulkan/tu_shader.h`, `struct tu_shader_key`: `emulate_alpha_to_coverage : 1`. Because the key is hashed whole (`_mesa_blake3_update(ctx, key, sizeof(*key))` in `tu_pipeline.cc`), the variant is cached separately with no further work.
4. `src/freedreno/vulkan/tu_pipeline.cc`: set the key bit from the drirc option and the pipeline's state.
5. `src/freedreno/vulkan/tu_shader.cc`: run it late, after `ir3_nir_lower_io()`: `if (key->emulate_alpha_to_coverage) lower_alpha_to_coverage(nir);`, which runs NIR's `nir_lower_alpha_to_coverage` with a run-time enable read from `nir_load_alpha_to_coverage_enable_ir3`, then the new pass.
6. The option (recipe 4; this commit predates the generator).

**Where to put a pass:** Turnip-only lowering goes in `tu_shader.cc` (`tu_spirv_to_nir()` early, before linking; `tu_shader_create()` after ir3's I/O lowering). Lowering that every ir3 user needs (gallium too) goes in `ir3_nir.c`, at the point [09, section 3](09-ir3-compiler.md#3-the-pipeline-in-the-order-it-runs) describes.

**Traps:**
- **Progress and metadata.** Return `nir_progress(progress, impl, preserved)`; claiming `nir_metadata_control_flow` is right only if the pass adds no blocks. An earlier ir3 pass crashed after the `nir_progress` rewrite (`16738249087`), another reported no progress when it scalarised (`fca143946e6`).
- **Order.** A pass that can re-create what an earlier lowering removed must run before it, once (`8f491f606a1`: `nir_opt_shrink_vectors` after `nir_lower_int64`).
- **Conditional follow-ups.** `24d7df7bc96` runs the halt and return lowering only when terminate was lowered, keeping other shaders unchanged.
- **Current NIR API.** `nir_def_instr()`, `nir_src_use_instr()`, `fp_math_ctrl`, strict `ffma` ([12, section 9](12-bleeding-edge-2026.md#9-nirs-core-api-what-an-older-patch-has-to-change)).

**Tests:** a debug build, which validates the NIR after each `NIR_PASS` (`NIR_DEBUG=novalidate` turns that off, so do not set it); the CTS tests named in the message; `IR3_SHADER_DEBUG=disasm` to see the result.

## 10. An ir3 optimisation, with statistics

**Exemplar:** `9e285a37f99` "ir3/sched: allow a0.x/a1.x writes to be scheduled earlier" (Job Noorman, landed 25 Nov 2026), one file, `src/freedreno/ir3/ir3_sched.c`.

**The shape of a good ir3 optimisation commit:**
1. **The problem, with the instruction pattern.** Preambles repeat `mova1 ...; isam.v ..., a1.x; ...; mova1 ...; stc c[a1.x]`; when the scheduler refused to write `a1.x` again while it had unscheduled users, all the loaded values "pile up" and register pressure explodes.
2. **The change and its limits.** Address writes may now be scheduled earlier, splitting the current address register (`split_addr()`), but `should_defer()` returns true for them and `check_instr()` allows them only after a number of users (`addr0_scheduled_uses < 4`, `addr1_scheduled_uses < 1`, the second "experimentally" chosen).
3. **Statistics** over a shader collection:

```text
Totals from 7554 (4.29% of 176258) affected shaders:
MaxWaves: 72534 -> 73212 (+0.93%); split: +0.95%, -0.02%
Instrs: 10997465 -> 11004521 (+0.06%); split: -0.06%, +0.12%
CodeSize: 21639718 -> 21504392 (-0.63%); split: -0.89%, +0.26%
STPs: 7303 -> 29 (-99.60%)
LDPs: 7335 -> 29 (-99.60%)
Preamble Instrs: 2497693 -> 2396297 (-4.06%); split: -6.32%, +2.26%
```

(Six of the 23 lines in the message, as plain text because a commit message is not a source file.)

**Where the statistics come from.** The names map to `<isa name="Adreno">` in `src/util/shader_stats.xml` (for example "Max Waves Per Core" with `display="MaxWaves"`, "STP Count", "Estimated cycles stalled on SY"), generated into C by `src/util/process_shader_stats.py` and exposed by `tu_GetPipelineExecutableStatisticsKHR()` through `vk_add_adreno_stats()`. So any Vulkan tool that reads pipeline executable statistics can collect them. The tool that replays a shader collection and prints the "Totals from" block is not in the tree `[lead]`: ask the area's maintainers which replay and report scripts they use, and which shader collection gives "176258" shaders.

**Traps:**
- **Report what got worse too.** The full message shows `(sy)-stall` +1.13 % and the block above `Instrs` +0.06 % alongside the gains; reviewers read the "split" columns.
- **Statistics are not frame times.** Wave count and spills are proxies. For a scheduler change, a frame-time measurement on one or two games is worth adding.
- **Correctness first.** Scheduler and RA changes produce the IR, IS and ID classes of [14](14-pitfalls-and-review-checklist.md#5-ir3s-classes-with-lessons). Run the CTS compute and subgroup groups, and `IR3_SHADER_DEBUG=spillall` for anything near RA.
- **A new statistic** goes into `shader_stats.xml` and `struct adreno_stats`; do not print private counters in the message.

## 11. A tracepoint

**Exemplar:** `6b0df4b01a7` "tu: Add concurrent_binning_barrier tracepoint" (Danylo Piliaiev, landed 7 Nov 2025): "Makes easy to spot the synchronization points for CB." Three files, six lines:
1. `src/freedreno/vulkan/tu_tracepoints.py`: `begin_end_tp('concurrent_binning_barrier')`. Arguments, if any, are declared here and stored in the trace buffer.
2. `src/freedreno/vulkan/tu_perfetto.cc`: `CREATE_EVENT_CALLBACK(concurrent_binning_barrier, CONCURRENT_BINNING_STAGE_ID)`, which places it on a Perfetto stage track.
3. The call sites: `trace_start_concurrent_binning_barrier(&cmd_buffer->trace, cs, cmd_buffer)` and `trace_end_concurrent_binning_barrier(&cmd_buffer->trace, cs)` around the barrier in `tu_emit_cache_flush()`.

**Traps:**
- **Each tracepoint writes a GPU timestamp** into the command stream whenever tracing is on (Perfetto, or `MESA_GPU_TRACES`); with tracing off the generated inline `trace_*()` returns after one atomic read of `enabled_traces` (`src/util/perf/u_trace.py`). In a hot path, consider `tp_default_enabled=False`, which keeps it out of the default set of tracepoints.
- **Begin and end must be on the same command stream and pipe**; with concurrent binning, BV and BR have separate timestamps, and `98e30a598c9` fixed a BV/BR race in trace cloning.
- **Tracing code runs on another thread** at submission completion: the U class in [14](14-pitfalls-and-review-checklist.md#4-turnips-classes-with-lessons).

**Tests:** a Perfetto capture with the new slice visible ([11](11-debugging-and-testing.md)).

## 12. A tiling or LRZ bug fix

**A small one:** `3c0803f5a17` "tu: Dirty LRZ after changing attachment locations disable LRZ writes" (landed 27 Jul 2026). `tu_CmdSetRenderingAttachmentLocationsKHR()` called `tu_lrz_disable_write_for_rp()` but did not set `TU_CMD_DIRTY_LRZ`, so the LRZ state was not emitted again. The fix adds the dirty bit and skips the call when writes are already disabled. `Fixes: 7ee9835475c`.

**A layout one:** `2ce86eedc5d` "tu/lrz: Fix partial LRZ fast-clear on A8XX" (landed 4 Nov 2026), "Fixes e.g. 'Conan Exiles' game". On A8xx "each LRZ slice has its own fast-clear bits: one bit per 128 bytes of the slice, padded to 256 bits, with layers padded to 512 bits", and when a fast clear needs more bits than the flag RAM has, only the slices whose bits fit get any. Files: `src/freedreno/fdl/freedreno_lrz_layout.h` (`lrz_fc_slice_pitch` and `fdl6_lrz_fc_first_uncovered_offset()`), then `tu6_clear_lrz_partial()` in `tu_clear_blit.cc`.

**How to approach one:**
1. **Find the mode.** `TU_DEBUG=sysmem` versus `gmem`, `nolrz`, `nolrzfc`, `nobin`, `forcebin`, `nocb`; and `TU_DEBUG=flushall` and `syncdraw` to tell an ordering bug from a state bug ([11](11-debugging-and-testing.md)).
2. **Find who disables or invalidates.** LRZ decisions carry a reason string (`tu_lrz_disable_write_for_rp(cmd, "CmdSetRenderingAttachmentLocations")`), and `tu_lrz.cc` logs them through `perf_debug()`, which prints only with `TU_DEBUG=perf`.
3. **Fix the state, then the re-emit.** A decision that changes LRZ needs `TU_CMD_DIRTY_LRZ`; one that changes the binning layout needs a new tile configuration.

**Traps:**
- **Shared layout code.** `freedreno_lrz_layout.h` is used by Turnip (`tu_image.cc`, `tu_clear_blit.cc`) and gallium (`fd6_resource.cc`); a layout change must work for both.
- **A8xx has its own rules** (slices, pitch alignment 32 instead of 64 since `e1852a339be`); keep them behind `CHIP >= A8XX`.
- **Latched conditions.** `701d26be9d1` fixed a `force_late_z` that stayed set, "a big perf regression in some games": a condition that disables LRZ must be recomputed each time.
- **No trailer, no backport.** `2ce86eedc5d` has no `Fixes:`, so it is not in 26.3.0 or 26.3.1 ([12, section 4](12-bleeding-edge-2026.md#4-adreno-8xx-at-the-pin)).

**Tests:** the CTS groups in GMEM mode (`TU_DEBUG=gmem,forcebin`, as CI's `gmem-` jobs do) and the game; for A8xx, only your device.

## 13. A CI expectation or flake

**Exemplar:** `de38dabcce2` "turnip/ci: Generalize the a702 shader clock flakes" (Emma Anholt, landed 29 Nov 2026): "Different ones flake in different nightlies." Four exact test names in `src/freedreno/ci/freedreno-a702-flakes.txt` became two regular expressions, `dEQP-VK.glsl.shader_clock.*.clock.*ARB` and `dEQP-VK.glsl.shader_clock.*.clockRealtime.*EXT`.

**The files** (`src/freedreno/ci/`):
- `deqp-freedreno-<gpu>-vk.toml`: what each job runs. A `[[deqp]]` block with `prefix = "gmem-"` and `[deqp.env] TU_DEBUG = "gmem,forcebin,forcecb"` reruns a fraction of the CTS in GMEM mode; its results carry the prefix.
- `freedreno-<gpu>-fails.txt`: `test,Fail` (or `Crash`, `Timeout`) lines for known failures, grouped under comments such as "# Nightly run expectations update" or "# VKCTS 1.4.6.2 -> 1.4.7.0 uprev".
- `freedreno-<gpu>-flakes.txt`: test names or regular expressions that may pass or fail.
- `freedreno-<gpu>-skips.txt`, `freedreno-a6xx-skips.txt`: tests not run, usually for time.

**Traps:**
- **A fix removes its `Fail` lines in the same commit** (`24d7df7bc96` removed one from the A660 and one from the A750 file); a test that passes but is still listed fails the job as an unexpected pass.
- **Prefixed results.** A failure only in the GMEM job is listed as `gmem-dEQP-...`.
- **Flakes hide bugs.** A flake line is the last resort, after showing it is not your change; `62c89fff00a` turned "flaky" occlusion queries into a real ordering fix. Prefer a narrow regex.
- **No A8xx or KGSL job.** Expectation files exist for the A6xx and A7xx boards only ([01](01-tree-build-ci.md#pitfalls)).

**Tests:** the CI pipeline on the merge request; locally, `deqp-runner` with the same toml ([11, section 12](11-debugging-and-testing.md#12-tests)).

## 14. A stable backport

**Exemplar:** `01fdb126c01`, the 26.3 copy of `64adb6a1bf7`. Its message is the original's, then:

```text
Fixes: 825523d2eac ("tu: Advertise VK_KHR_shader_quad_control")
(cherry picked from commit 64adb6a1bf7cbdb94bee9348415cbf955e3bd733)

Conflicts:
	src/freedreno/ci/freedreno-a660-fails.txt

Part-of: <https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46396>
```

**How a fix gets there:**
1. **Automatic**, the normal way: the release manager's `bin/pick-ui.py` nominates commits by trailer (`resolve_nomination()`, [14, section 7](14-pitfalls-and-review-checklist.md#7-what-the-trailers-themselves-get-wrong)), cherry-picks them with `-x`, and records each decision in `.pick_status.json` on the stable branch (the file exists at `mesa-26.3.1`, not on `main`).
2. **By hand**, when the fix was not nominated or does not apply: a merge request "based on and target[ing] the `YY.N` branch" (`docs/submittingpatches.rst`), made with `git cherry-pick -x` so the "(cherry picked from commit ...)" line is there; the release manager retargets it to the staging branch. "Do not merge your backport MR yourself."
3. **Dependencies.** A fix that needs a helper from `main` brings the helper as its own pick; `939b4edf843` in 26.3.1 is such a pick of `1e24fd20a9b`.

**Traps:**
- **Conflicts in expectation files** are the commonest (as above); resolve them to what the stable branch's CI expects.
- **A fix for a commit that is not in the branch** is never nominated, and its `Backport-to:` is ignored.
- **Check before asking.** `git log --oneline 26.3-branchpoint..mesa-26.3.1 --grep="cherry picked from commit <full hash>"` shows whether it is already there (start at the branch point: picks made before 26.3.0 are not after `mesa-26.3.0`).

## Invariants

- I1. Every exemplar hash in this file was read in full with `git show` at the pin; file lists are from `git show --stat`.
- I2. Every excerpt is from the file at the pin, except the two `text` fences, which are commit messages.
- I3. Recipes give files in the order a reviewer reads them: declaration, reader, use, docs, tests.

## Pitfalls

- **P1. Following a recipe from an old exemplar without checking the pin.** `57986ae5ec5`'s register name and reference-log path and `e1fd5a4a573`'s drirc macros have both changed since.
- **P2. Treating "builds and passes the named test" as done.** Each recipe's traps list the classes of [14](14-pitfalls-and-review-checklist.md#3-the-taxonomy-counted) that followed similar commits.
- **P3. Editing generated files.** The device table, drirc options, tracepoints, registers and statistics are generated; edit the Python or XML.

## How to change it

Add a recipe only when a kind of change recurs at least three times in the 2025–2026 log, and build it from one commit read in full, with its files from `git show --stat` at the new pin. When an exemplar's files move or are renamed, keep the exemplar and add the new location, as recipe 8 does.

## How to check

```bash
cd <mesa>
git show --stat <exemplar>                         # files in the recipe
git log --oneline -S'TU_DEBUG_GMEM_WARMUP' -- src/freedreno/vulkan   # when a symbol appeared
meson test -C <build> --suite freedreno            # decoder, register and ir3 unit tests
python3 src/freedreno/common/freedreno_devices.py -p <build>/src/freedreno/registers/adreno/ -q   # quirks per part, after a table change
```

## In flux at the pin

- drirc options moved to `tu_drirc_gen.py` in June 2026; patches older than that use macros.
- Register definitions in `a6xx.xml` keep changing: fields gain formats (`fa073b37d10`, 2 Oct 2026, `PC_AUTO_VERTEX_STRIDE`) and registers are added (`eb76c4a7599`, 20 Nov 2026, snapshot registers).
- The CI expectation files change with every CTS uprev; their comments say which.

## Terms

| Term | Meaning |
|---|---|
| Exemplar | The commit a recipe is built from |
| drirc | Mesa's per-application configuration, XML matched on application, executable or engine name |
| Quirk | A `struct fd_dev_info` bit for a hardware bug, named by its Qualcomm bug number |
| Tracepoint | A `u_trace` begin/end pair that writes GPU timestamps for Perfetto |
| Expectation file | A list of tests CI expects to fail, flake or skip on one GPU |

## Not covered

- Gallium freedreno recipes (GL), except where they share files.
- Adding a new GPU generation (that is the A8xx bring-up of [10](10-adreno-hardware-generations.md#12-the-a8xx-bring-up-by-date)).
- The tool that prints shader statistics totals (not in the tree, [lead]).
- Building and testing on the phone ([15](15-turnip-on-android.md)).

<!-- anchors-ignore: nocb nolrzfc | TU_DEBUG option names; check tu_debug_options[] -->
<!-- anchors-ignore: TU_DEBUG_NOCONFORM SP_CS_UNKNOWN_A9B1 SP_CS_CTRL_REG1 src/freedreno/.gitlab-ci/reference/ DRI_CONF_ | names removed or renamed before the pin; see the commits cited beside them -->
<!-- anchors-ignore: TU_DYNAMIC_STATE_ TU_CMD_DIRTY_ | prefixes of enum families in tu_pipeline.h and tu_cmd_buffer.h -->
<!-- anchors-ignore: device_extension_dependencies | a CTS test name -->
<!-- anchors-ignore: .pick_status.json | exists on stable branches (git show mesa-26.3.1:.pick_status.json), not on main -->

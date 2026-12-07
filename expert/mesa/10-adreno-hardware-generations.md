# Adreno hardware generations: the device table, the register database, packets and tools

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** a GPU is not recognised or gets the wrong properties; you add a device id, a property or a hardware quirk; you add or correct a register or a packet in the XML; you need to know what the Adreno 830's entry says and which code reads it; you meet a GMEM, CCU, BV/BR, UBWC, magic-register or guard-band term in Turnip; you want to know which freedreno tools work on a KGSL phone.
> **Read first:** [05, Turnip architecture](05-turnip-architecture.md) (section 11, how one source serves three generations). The compiler's side of the same table is in [09](09-ir3-compiler.md#12-what-changes-with-the-generation); register packing in Turnip is in [06](06-turnip-command-stream-and-state.md#4-register-packing); GMEM use, binning and concurrent binning in [07](07-turnip-tiled-rendering.md); capture and decode in [11](11-debugging-and-testing.md#9-command-stream-capture-rd-files-and-the-decode-tools).
> **Covers:** `src/freedreno/common/` (`freedreno_devices.py`, `freedreno_dev_info.py`, `freedreno_dev_info.h`, `freedreno_dev_info.c`, `fd6_gmem_cache.h`, `freedreno_guardband.h`, `freedreno_stompable_regs.h`, `freedreno_ubwc.h`, `freedreno_pm4.h`), `src/freedreno/registers/` (`gen_header.py`, `rules-fd.xsd`, `text-format.txt`, the XML in `src/freedreno/registers/adreno/` and both `meson.build` files), `src/freedreno/decode/checkregs.c`, `src/freedreno/computerator/`, `src/freedreno/perfcntrs/`, `src/freedreno/ds/`, `src/freedreno/drm-shim/`, `docs/drivers/freedreno.rst`, the consumers in `src/freedreno/vulkan/` named below, and the git history of these paths.

## 1. The model in one screen

Every freedreno component (Turnip, the OpenGL driver, ir3, the tools) learns what the GPU is from one generated table. The kernel reports a **chip id** (64 bits on drm/msm, 32 on KGSL); `fd_dev_info_raw()` (`src/freedreno/common/freedreno_dev_info.c`) finds the first table entry that matches it; the entry is a `struct fd_dev_info` with sizes (GMEM, CCUs, slices, tile alignment), a `props` struct of feature switches, a `quirks` struct of named hardware defects, and a list of "magic" register values. `FD_DEV_FEATURES` can override any property or quirk at run time.

```text
freedreno_devices.py  --(mako, freedreno_dev_info.py)-->  freedreno_devices.h: __infoN structs + fd_dev_recs[]
   uses A6XXRegs.* from a6xx.py  <--(gen_header.py py-defines)--  registers/adreno/a6xx.xml
registers/adreno/*.xml --(gen_header.py c-defines / c-pack-structs / perfcntrs)--> *.xml.h, a6xx-pack.xml.h
kernel chip id -> fd_dev_info(): table entry + FD_DEV_FEATURES -> tu_physical_device, ir3_compiler_create()
```

The register database is XML in the "rules-ng" dialect. A6xx, A7xx and A8xx share one file, `src/freedreno/registers/adreno/a6xx.xml`, and a register or field that exists only on some generations carries `variants="A7XX-"` or similar. The generator turns it into offset macros, field macros, packers that take a generation, and per-usage register lists. The packet vocabulary (`adreno_pm4.xml`) is in the same dialect.

A generation is coarse (`chip` 6, 7 or 8, the `CHIP` template parameter in Turnip); finer differences are properties in the table, grouped by templates such as `a7xx_gen3` and `a8xx_gen1`. Code should test a property, not a GPU name.

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/freedreno/common/freedreno_devices.py` | Every GPU entry and the property templates | `a7xx_base`, `a7xx_gen3`, `a8xx_base`, `a8xx_gen1`, the `add_gpus()` call for the Adreno 830 |
| `src/freedreno/common/freedreno_dev_info.py` | The table classes, the quirk names, the C template, the generator's options | `GPUId`, `A6xxGPUInfo`, `GPUProps`, `quirk_names`, `main()` |
| `src/freedreno/common/freedreno_dev_info.h` | `struct fd_dev_info`, `struct fd_dev_id`, `FD_QUIRK`, the CCU size constants | `fd_dev_info()`, `fd_dev_gen()`, `fd_dev_gpu_id()` |
| `src/freedreno/common/freedreno_dev_info.c` | Matching a chip id against the table | `dev_id_compare()`, `fd_dev_check_gmem_size()` |
| `src/freedreno/common/fd6_gmem_cache.h` | Where the CCU and VPC caches sit inside GMEM | `fd6_calc_gmem_cache_offsets()` |
| `src/freedreno/common/freedreno_guardband.h` | Guard-band register value from a viewport | `fd_calc_guardband()` |
| `src/freedreno/common/freedreno_stompable_regs.h` | Registers the stale-register debugger must not stomp | `fd_reg_stomp_allowed()` |
| `src/freedreno/common/freedreno_ubwc.h` | UBWC format-compatibility classes | `fd6_ubwc_compat_mode()` |
| `src/freedreno/common/freedreno_pm4.h` | Packet header builders and parsers | `pm4_pkt4_hdr()`, `pm4_pkt7_hdr()` |
| `src/freedreno/registers/gen_header.py` | XML to C and Python headers, schema validation | `Parser`, `dump_reg_variants()`, `dump_reg_usages()`, `do_validate()` |
| `src/freedreno/registers/adreno/a6xx.xml` | A6xx, A7xx and A8xx registers | The usage comment at the top, `domain name="A6XX"` |
| `src/freedreno/registers/adreno/adreno_pm4.xml` | Packet types, opcodes, packet payloads | `adreno_pm4_type3_packets` |
| `src/freedreno/registers/adreno/a8xx_enums.xml`, `a8xx_descriptors.xml`, `a8xx_perfcntrs.xml` | Gen8-only enums, texture and sampler descriptors, counters | |
| `src/freedreno/decode/checkregs.c` | Overlap check for each generation's registers | `main()` |
| `src/freedreno/computerator/` | Run hand-written ir3 assembly as a compute shader | `README.rst`, `main.cc` |
| `src/freedreno/perfcntrs/` | Counter groups per generation, `fdperf`, derived counters | `fd_perfcntrs()`, `fd8_perfcntr.c` |
| `src/freedreno/ds/` | Perfetto producer for counters (pps) | `fd_pps_driver.cc`, `fd_pps_a8xx.cc` |
| `src/freedreno/drm-shim/freedreno_noop.c` | Fake msm kernel for compiling without a GPU | `rec_chip_id()` |

## 3. Identifying the GPU

**Two ids.** `struct fd_dev_id` holds `gpu_id` (a decimal like 630, "deprecated" for newer parts in its comment) and `chip_id`. A chip id is `core << 24 | major << 16 | minor << 8 | patch`, with a fuse id in bits 47..32 on drm/msm (`GPUId` in `freedreno_dev_info.py`). `GPUId(630)` builds chip id `0x060300ff`: patch `0xff` is a wildcard. An entry whose bits 47..32 are `0xffff` matches any fuse id.

**Matching** (`dev_id_compare()`): if both sides have a `gpu_id`, compare those; otherwise an exact chip-id match, then a patch wildcard, then the same two with the device's fuse bits forced to `0xffff`. The search returns the **first** match in `fd_dev_recs[]`, and `main()` in `freedreno_dev_info.py` sorts entries by their number of wildcards so exact entries come first (`85dea57e567`, written Sep, landed 25 Nov 2026, after an A305B was answered with the A305's entry) `[log]`.

**On KGSL** (`tu_knl_kgsl_load()`, `src/freedreno/vulkan/tu_knl_kgsl.cc`): Turnip reads `KGSL_PROP_DEVICE_INFO`, sets `chip_id` from it (32 bits, no fuse), derives `gpu_id` from it, checks the GMEM size with `fd_dev_check_gmem_size()` (a warning "kernel reports %u bytes of GMEM for %s, the device table says %u", since `a959556e649`), and takes `gmem_size` from the kernel unless `TU_GMEM` overrides it. So a KGSL Adreno 830 matches `0x44050001` (or `0x44050100` for the 831) exactly, and those entries sort first; a KGSL id with no exact entry can still match a fuse-wildcard entry such as `0xffff44050000`, because rule (c) ORs `0xffff` into the device's empty fuse bits. Which chip id the owner's phone reports was not read `[lead]`: `vulkaninfo` prints it as `deviceID`, or a `TU_DEBUG=startup` log.

**Overrides.** `fd_dev_info()` copies the raw entry and applies `fd_dev_info_apply_dbg_options()`, which parses `FD_DEV_FEATURES=name=value:name=value`. The generated parser accepts every name that any entry sets, props and quirks alike (`GPUProps.unique_props`), so `FD_DEV_FEATURES=has_fs_tex_prefetch=0` works and so does a quirk by its full field name such as `QCTDD13523866_dummy_alu=0` (the C generated at the pin compares exactly that string; the bare `QCTDD13523866` is not accepted). Top-level fields such as `gmem_size`, `num_ccu` or `wave_granularity` are not props and cannot be overridden. An unknown name logs "Invalid feature" and calls `exit(1)`. Only callers of `fd_dev_info()` see overrides; `fd_dev_info_raw()` does not apply them.

## 4. The device table

**Classes** (`freedreno_dev_info.py`): `A2xxGPUInfo` to `A5xxGPUInfo` take a few sizes; `A6xxGPUInfo` serves A6xx, A7xx and A8xx and takes `chip`, a template or list of templates, `num_ccu`, tile alignment and maxima, `num_vsc_pipes`, `cs_shared_mem_size`, `wave_granularity`, `fibers_per_sp`, `raw_magic_regs`, `highest_bank_bit` (default 15), `ubwc_swizzle` (6), `macrotile_mode` (1), `threadsize_base` (64), `max_waves` (16), `num_slices` and `gmem_size`. `A6xxGPUInfo` computes `compute_lb_size` as 0 on A6xx and 40 KiB on A7xx and later ("on a7xx the compute_lb_size is 40KB for all known parts for now"), but `GPUInfo.__init__()` never stores it, so the generated struct leaves `compute_lb_size` 0 for every part and ir3 uses its fallback (checked by generating the header at the pin; the consequence is in [09](09-ir3-compiler.md#8-constants-ubos-and-the-preamble)).

**Templates.** A `GPUProps` is a dict of property values. They apply in list order, so a later template overrides an earlier one: the Adreno 830's list `[a7xx_base, a7xx_gen3, a8xx_base, a8xx_gen1, a8xx_vpc_cache_lg]` means "an A7xx gen 3, corrected for gen 8". `GPUProps.apply_props()` sends a key that starts with `QCTDD` to `quirks`, appends the suffix from `quirk_names` (`QCTDD13523866` becomes `QCTDD13523866_dummy_alu`), and refuses a key that already contains `_`.

```python src=src/freedreno/common/freedreno_devices.py
a8xx_base = GPUProps(
        has_dp2acc = False,
        reg_size_vec4 = 96,
        supports_double_threadsize = False,
        has_dual_wave_dispatch = True,
        round_robin_errata = False,
        max_texel_buffer_range_elements = (1 << 29) - 1,
        max_storage_buffer_range_bytes = (1 << 31) - 1,

        QCTDD10204462 = False,
        QCTDD10497382 = False,
        QCTDD11147232 = False,
    )
```

**What is generated.** `freedreno_devices.h` (`src/freedreno/common/meson.build`) holds one `static const struct fd_dev_info __infoN` per distinct info and `fd_dev_recs[]` of `{ {gpu_id, chip_id}, name, &__infoN }`. The ids listed in one `add_gpus()` call share that call's struct (`State.info_index()` compares the info objects, which have no `__eq__`, so by identity). The generator's other modes: `-q`/`--quirks` prints a YAML report of each A6xx-and-later entry's quirks and magic registers (needs PyYAML); `--nvtop` prints an id-to-name table; `--drm-shim-targets` prints the targets `bin/drm-shim.py` offers, one per GPU number (`a830`, `a831`, …) among the entries that have a `gmem_size` (`shim_targets()`).

**Magic registers** (`magic_raw[64]`, from `raw_magic_regs`): register and value pairs that Turnip writes in `tu6_init_static_regs()` (`src/freedreno/vulkan/tu_cmd_buffer.cc`), called from `tu_init_hw()` at command-buffer start and from `tu_emit_bin_preamble()`, stopping at the first zero register. Four of them are patched from properties on the way: `TPL1_DBG_ECO_CNTL` (`supports_linear_mipmap_threshold_in_blocks`), `TPL1_DBG_ECO_CNTL1` (`enable_tp_ubwc_flag_hint`), `SP_CHICKEN_BITS` (`has_eolm_eogm`) and `SP_CHICKEN_BITS_2` on A7xx (`has_independent_icache_miss` with the drirc option). The values copy what Qualcomm's driver writes and are mostly undocumented. On A8xx "the chicken bit and most other non-ctx reg programming moves into the kernel" (comment above `a8xx_base_raw_magic_regs`), and all A8xx entries share that one list of 22 pairs (`81512122939`, Feb 2026). `src/freedreno/computerator/a6xx.cc` writes the same list.

**Sizes the drivers trust but the kernel knows better.** `highest_bank_bit`, `ubwc_swizzle` and `macrotile_mode` are "fallback values that should match what drm/msm programs, for kernels that don't support returning them" (`freedreno_dev_info.h`). `gmem_size` exists "For the drm-shim, which has no kernel to ask" (`3c1e29e0609`, Nov 2026).

## 5. The generations as the code sees them

The `chip` field is all that `CHIP`-templated code tests. In `src/freedreno/vulkan/` at the pin there are about 105 `CHIP >= A7XX`, 50 `CHIP == A6XX`, 57 `CHIP >= A8XX`, 12 `CHIP < A8XX` and 11 `CHIP == A7XX` tests (`grep` counts). Sub-generations exist only as templates:

| Template | Parts at the pin | What it changes (selection) |
|---|---|---|
| `a6xx_gen1_low` | A610-class low end | `reg_size_vec4` 48, no GMEM fast clear, no hardware multiview, no double wave, small CCU caches |
| `a6xx_gen1` | A630-class | `reg_size_vec4` 96, `indirect_draw_wfm_quirk`, `predicated_binning_quirk` |
| `a6xx_gen2` | A640-class | multiview mask, `broken_msaa_z24s8_ubwc_quirk`, no 8bpp UBWC |
| `a6xx_gen3` | A650-class | `reg_size_vec4` 64, `tess_use_shared`, 16-bit storage, LRZ direction tracking, scalar ALU, early preamble |
| `a6xx_gen4` | A660-class | getfiberid, `movs`, `dp4acc`, `isam.v`, `has_lpac`, no `CP_REG_WRITE` (`has_cp_reg_write` False) |
| `a7xx_base` | every A7xx and A8xx | `reg_size_vec4` 96, `instr_cache_size` 127 ("Blob limits it to 128 but we hang with 128"), `max_sets` 8, early preamble, `eolm`/`eogm`, QCTDD10204462, 11147232, 11183148, the descriptor-prefetch limits 16/16/32 |
| `a7xx_gen1` | A710, A720, A722, A725, A730 | prefetch limits 4/8/16, QCTDD08049535, 08407086, 08517960 |
| `a7xx_gen2` | A735, X1-45, A740, X1-85, A32, A740v3 | 64-bit atomics, ray intersection, primitive shading rate, `has_resbase` |
| `a7xx_gen3` | A750, A753, and every A8xx | `load_shader_consts_via_preamble`, `has_generic_clear`, `has_sw_fuse`, `has_alias_rt`, `new_control_regs`, `max_draw_states` 64, QCTDD10497382, 12766770, 13523866 |
| `a8xx_base` | every A8xx | no `dp2acc`, single wave size only, dual-wave dispatch, larger buffer limits |
| `a8xx_gen1` | A810, A812, A825, A830 | `reg_size_vec4` 96, CCU sizes, `has_salu_int_narrowing_quirk`, QCTDD10982019 |
| `a8xx_gen2` | A829, A840, X2-85, X2-45, X2-90 | `reg_size_vec4` 128, `has_fs_tex_prefetch` False, QCTDD10982019 False |
| `a8xx_vpc_cache_sm`/`_med`/`_lg` | A810/A812; A825, A829; A830, A840, X2 parts | Sizes of the VPC attribute and position buffers in GMEM and sysmem modes |

The A6xx part lists come from the entries' names in `freedreno_devices.py`; the "class" labels are this file's shorthand `[inferred]`.

**A7xx and A8xx entries** (`freedreno_devices.py`, sizes in the `A6xxGPUInfo` call):

| Entry name(s) | Chip ids (selection) | Templates | GMEM | CCUs | Slices |
|---|---|---|---|---|---|
| FD710 | `0x07010000` | gen1 | 512 KiB | 1 | |
| FD720, Adreno 722 | `0x43020000`, `0x43020100` | gen1 | 1 MiB | 2 | |
| FD725, FD730 | `0x07030002`, `0x07030001` | gen1 (725 adds QCTDD09112208) | 2 MiB | 4 | |
| X1-45, FD735 | `0xffff43030c00`, `0xffff43030B00` | gen2 | 1.5 MiB | 3 | |
| FD740, X1-85, FDA32, FD740v3 | `0x43050a01`, `0xffff43050c01`, `0x43050a00`, `0x43050b00` | gen2 | 3 MiB | 6 | |
| FD750, Adreno 753 | `0x43051401`, `0xffff43051701` | gen3, plus QCTDD10789828 | 3 MiB | 6 | |
| Adreno 810, 812 | `0xffff44010000`, `0xffff44010200` | a8xx gen1, sm, no tex prefetch | 576 KiB | 1 | 1 |
| Adreno 825 | `0xffff44030000` | a8xx gen1, med | 2432 KiB | 4 | 2 |
| **Adreno 830, 831** | `0xffff44050000`, `0xffff44050001`, `0x44050001`, `0x44050100` | a8xx gen1, lg | 12 MiB | 6 | 3 |
| Adreno 829 | `0x44030a20` | a8xx gen2, med | 2432 KiB | 4 | 2 |
| Adreno 840 | `0xffff44050A31` / `0xffff44050A21` | a8xx gen2, lg | 18 / 12 MiB | 6 / 4 | 3 / 2 |
| X2-85, X2-45, X2-90 | `0xffff44070031`, `0xffff44060020`, `0xffff44070041` | a8xx gen2, lg | 15.75 / 10.5 / 21 MiB | 6 / 4 / 8 | 3 / 2 / 4 |

## 6. The Adreno 830's entry, and who reads it

Sizes (`add_gpus()` for "Adreno (TM) 830"): `gmem_size` 12 MiB, `num_ccu` 6, `num_slices` 3, tiles aligned 96 × 32 and at most 16416 × 16384, `num_vsc_pipes` 32, `cs_shared_mem_size` 32 KiB, `wave_granularity` 2, `fibers_per_sp` 4096 (`64 * 2 * 32`). Properties after the templates, read from the generated struct: `reg_size_vec4` 96, `supports_double_threadsize` False, `has_dual_wave_dispatch` True, `has_fs_tex_prefetch` True (the A810 entry's comment: "This is possibly also needed for a830"), `load_shader_consts_via_preamble`, `has_early_preamble`, `has_ray_intersection` and `has_sw_fuse` True, `max_draw_states` 64. Quirks: `QCTDD10982019_double_pvtmem_size`, `QCTDD11183148_alias_pred`, `QCTDD12766770_r8g8_fc_alignment`, `QCTDD13523866_dummy_alu` (the quirk report of `freedreno_dev_info.py -q` lists them by bare number, `get_quirks()`; the generated struct has the same four set).

| Property or quirk | Consumer | Effect on the A830 |
|---|---|---|
| `supports_double_threadsize` False | `tu_shader.cc`, `ir3_compiler_create()` | Every wave is 64 fibers; subgroup size 64 ([09](09-ir3-compiler.md#10-wave-size-the-register-file-and-occupancy)) |
| `QCTDD10982019_double_pvtmem_size` | `tu_shader.cc`, `src/freedreno/computerator/a6xx.cc`, the gallium driver | Per-wave private memory doubled, "Hw calculates pvtmem address using wave128" (`791d6d0fafe`, Nov 2026) |
| `QCTDD12766770_r8g8_fc_alignment` | `tu_clear_blit.cc` | R8G8 images are not cleared with the generic clear (`use_generic_clear_for_image_clear()`: a fast-clear value, some sizes and a following GMEM pass "may lead to a GPU fault") |
| `QCTDD13523866_dummy_alu`, `QCTDD11183148_alias_pred` | ir3 | [09](09-ir3-compiler.md#12-what-changes-with-the-generation) |
| `has_sw_fuse` | `tu_device.cc` | Ray-tracing extensions only if `KGSL_PROP_IS_RAYTRACING_ENABLED` says so (`tu_kgsl_get_raytracing()`) |
| GMEM, CCU, VPC sizes | `fd6_calc_gmem_cache_offsets()` | Sets `usable_gmem_size_gmem` (`tu_device.cc`); section 9 |
| `magic_raw` | `tu6_init_static_regs()` | The 22 shared A8xx values |

## 7. Quirks

A quirk is a named Qualcomm defect number with a bit in `quirks` and a code path keyed on it with `FD_QUIRK(info, name)` (`freedreno_dev_info.h`) or, in ir3, `IR3_QUIRK()`. The section was introduced by `a3c6dff67a6` (Rob Clark, written 28 Jul, landed 23 Sep 2026) and older `*_quirk` properties were converted to it, landing the same day (for example `e582d67bc48` QCTDD10204462, `c503b0a1302` QCTDD13523866) `[log]`. Properties that end in `_quirk` (`prede_nop_quirk`, `ubwc_coherency_quirk`, `gs_vpc_adjacency_quirk`, …) still exist alongside them.

| Quirk | Set on | Consumer |
|---|---|---|
| `QCTDD04536579` | The A630 entry | `tu_clear_blit.cc`: `RB_DBG_ECO_CNTL` bit 24 for 2D blits |
| `QCTDD05884411_stencil_toggle` | A6xx templates | `tu_cmd_buffer.cc`, A6xx only (`15d4459ec6d`, 2 Dec 2026) |
| `QCTDD06363318_movs_half` | `a6xx_base` | ir3 |
| `QCTDD08049535_numnonposvar_alignment` | A7xx gen1, gen2 | VPC varying-count padding |
| `QCTDD09112208_cmdbuf_start_cs` | FD725, FDA32 | `tu_init_cmdbuf_QCTDD09112208()`: a copied compute dispatch at each command buffer start ("It is unknown what this workaround is for") |
| `QCTDD10497382_rt_workaround` | A7xx gen3, cleared on A8xx | Ray tracing, "a750-specific" |
| `QCTDD10982019_double_pvtmem_size` | `a8xx_gen1` | Section 6 |
| `QCTDD12766770_r8g8_fc_alignment` | A7xx gen3 and A8xx | Section 6 |
| ir3 quirks (`08407086`, `08517960`, `08901551`, `10204462`, `10789828`, `11147232`, `11183148`, `13523866`) | | [09](09-ir3-compiler.md#12-what-changes-with-the-generation) |

## 8. The register database

**Files** (`src/freedreno/registers/adreno/meson.build`): `a2xx.xml` to `a5xx.xml` one per generation; `a6xx.xml` for A6xx, A7xx and A8xx, which imports `adreno_common.xml`, `adreno_pm4.xml`, the A6xx/A7xx/A8xx enum, counter and descriptor files; `a6xx_gmu.xml`, `adreno_control_regs.xml`, `adreno_pipe_regs.xml` and `ocmem.xml` for blocks outside the 3D core. The per-generation counter lists are JSON (`a6xx_perfcntrs.json`, `a7xx_perfcntrs.json`, `a8xx_perfcntrs.json`) combined with the XML.

**Elements** (`rules-fd.xsd`): `domain`, `reg32`, `reg64`, `array`, `stripe`, `bitset`, `bitfield`, `enum`, `value`, `doc`, `import`. Attributes the generator uses: `offset`, `name`, `low`/`high` or `pos`, `type` (enums, `boolean`, `float`, `fixed`, `address`, `waddress`, …), `shr`, `radix`, `stride`, `length`, `variants`, `varset`, `prefix`, `usage`. `text-format.txt` describes a shorter text form that converts to and from the XML.

**Variants.** The `A6XX` domain is declared `varset="chip" prefix="variant"`. `variants="A7XX-"` means A7xx and later, `"A6XX-A7XX"` a closed range, `"A8XX"` one generation. At the pin `a6xx.xml` has 563 elements marked `A8XX-`, 382 `A6XX-A7XX`, 178 `A6XX`, 161 `A7XX`, 135 `A7XX-` and 73 `A8XX` (`grep -c` of each `variants` value). A register defined with different fields per generation becomes one C++ packer struct with the union of all fields (`dump_reg_variants()`); the consequences for Turnip are in [06](06-turnip-command-stream-and-state.md#4-register-packing). `parse_variants()` reads only the first entry of a comma list, and the `TODO` in `add_all_variants()` says open-ended and mixed lists are not handled fully: write one range per element.

**Usage.** Each register the driver writes should carry `usage` (`init`, `cmd`, `draw`, `compute`, `blit`, `resolve`), explained in the comment at the top of `a6xx.xml`. `dump_reg_usages()` turns them into `template<chip CHIP> constexpr uint16_t INIT_REGS[]`, `CMD_REGS[]` and so on, per generation; Turnip's stale-register debugger writes `0xffffffff` to those registers (`tu_cs_dbg_stomp_regs()`, `tu_device.cc`), filtered by `fd_reg_stomp_allowed()` (section 10).

**Outputs** (`src/freedreno/registers/adreno/meson.build`): for each XML file `<name>.xml.h` from `c-defines` (with `--validate`); `a6xx-pack.xml.h` and `adreno-pm4-pack.xml.h` from `c-pack-structs`; `<counters>.json.h` from `perfcntrs`; and `<name>.py` from `py-defines`, which is how `freedreno_devices.py` can name `A6XXRegs.REG_A8XX_PC_MODE_CNTL`.

**Validation.** `--validate` checks the file against `rules-fd.xsd` with `lxml`; without `lxml` it prints "lxml not found, skipping validation" and carries on (`do_validate()`), so a schema error can pass a local build. `checkregs` (`src/freedreno/decode/checkregs.c`) reports overlapping registers ("Conflict: …") for one generation; meson registers it as the tests `checkregs-a6xx`, `checkregs-a7xx` and `checkregs-a8xx` in suite `freedreno` (`src/freedreno/decode/meson.build`). Variant field sizes must agree (`assert` in `add_all_variants()`).

## 9. Packets

**Types** (`adreno_pm4_packet_type` in `adreno_pm4.xml`; builders in `freedreno_pm4.h`): type 0 (A2xx–A4xx register writes), type 3 (A2xx–A4xx commands), and on A5xx and later **type 4** (`pm4_pkt4_hdr()`: register offset in bits 8–25, a 7-bit count that the builder asserts is below 127, so at most 126 dwords, odd-parity bits on both) and **type 7** (`pm4_pkt7_hdr()`: a 7-bit opcode and a 14-bit count, also with parity). The type-3 opcode numbers carry over into type 7. Some numbers were reused for different packets, so `adreno_pm4_type3_packets` gives `variants` per value ("They may not be completely accurate", comment above the enum).

Packets a driver author meets in Turnip (values from `adreno_pm4.xml`):

| Packet | Value | What it does as Turnip uses it |
|---|---|---|
| `CP_NOP` | 0x10 | Padding; also carries debug markers (`CP_NOP_MESG`, `freedreno_pm4.h`) |
| `CP_INDIRECT_BUFFER` | 0x3f | Call an IB (IB1 from the ring, IB2 from an IB1) |
| `CP_SET_DRAW_STATE` | 0x43 | Register groups replayed per draw, per mode (sysmem, binning, GMEM); `docs/drivers/freedreno.rst` "Draw states" |
| `CP_LOAD_STATE6_GEOM`, `CP_LOAD_STATE6_FRAG`, `CP_LOAD_STATE6` | 0x32, 0x34, 0x36 | Upload shaders, constants and descriptors |
| `CP_DRAW_INDX_OFFSET`, `CP_DRAW_INDIRECT_MULTI`, `CP_DRAW_AUTO` | 0x38, 0x2a, 0x24 | Draws |
| `CP_EXEC_CS`, `CP_EXEC_CS_INDIRECT` | 0x33, 0x41 | Dispatches |
| `CP_EVENT_WRITE` / `CP_EVENT_WRITE7` | 0x46 | Pipeline events: cache flushes, timestamps, resolves; A7xx reuses the number with a new payload |
| `CP_WAIT_FOR_IDLE`, `CP_WAIT_FOR_ME`, `CP_WAIT_REG_MEM` | 0x26, 0x13, 0x3c | Waits |
| `CP_MEM_WRITE`, `CP_REG_TO_MEM`, `CP_MEM_TO_REG`, `CP_MEMCPY`, `CP_REG_RMW` | 0x3d, 0x3e, 0x42, 0x75, 0x21 | Memory and register moves on the CP |
| `CP_COND_REG_EXEC`, `CP_COND_EXEC`, `CP_REG_TEST` | 0x47, 0x44, 0x39 | Conditional execution (per tile, per mode, predicates) |
| `CP_SET_MARKER`, `CP_SET_MODE` | 0x65, 0x63 | "Tells CP the current mode of GPU operation" (binning, GMEM, sysmem, blit) |
| `CP_SET_BIN_DATA5`, `CP_SET_BIN_DATA5_OFFSET`, `CP_SET_VISIBILITY_OVERRIDE` | 0x2f, 0x2e, 0x64 | Visibility streams for tiled rendering ([07](07-turnip-tiled-rendering.md)) |
| `CP_SKIP_IB2_ENABLE_GLOBAL`, `CP_SKIP_IB2_ENABLE_LOCAL` | 0x1d, 0x23 | Skip IB2s that miss the tile |
| `CP_BLIT` | 0x2c | The 2D engine |
| `CP_CONTEXT_REG_BUNCH`, `CP_NON_CONTEXT_REG_BUNCH` | 0x5c, 0x5d | Scattered register writes as offset/value pairs (`tu_crb`) |
| `CP_SET_PSEUDO_REG` | 0x56 | "Instruct CP to set a few internal CP registers" (save areas for preemption) |
| `CP_THREAD_CONTROL` | 0x17 | A7xx and later: choose BR, BV or both (`CP_SET_THREAD_BR`, `CP_SET_THREAD_BV`, `CP_SET_THREAD_BOTH`) for the following packets |
| `CP_BV_BR_COUNT_OPS` | 0x1b | "Can clear BV/BR counters, or wait until one catches up to another" |
| `CP_CCHE_INVALIDATE` | 0x3a | Invalidate the "CCHE" cache "introduced on a740" |
| `CP_SCOPE_CNTL`, `CP_RESOURCE_LIST`, `CP_SKIP_IB_MODE`, `CP_FIXED_STRIDE_DRAW_TABLE` | 0x6c, 0x18, 0x27, 0x7f | A7xx and later |
| `CP_BARRIER`, `CP_MEMORY_MAP_UPDATE` | 0x59, 0x58 | A8xx only; Turnip uses `CP_BARRIER` in `tu_query_pool.cc` |

`CP_REG_WRITE` (0x6d) is marked `A6XX` only and gated on `has_cp_reg_write` in the table.

## 10. Concepts the driver code assumes

- **GMEM** is on-chip memory for tile attachments; the CCU and, on newer parts, VPC buffers are carved out of it. `fd6_calc_gmem_cache_offsets()` (`src/freedreno/common/fd6_gmem_cache.h`) places, from the top of GMEM down, the BV position buffer, the VPC attribute buffer, the VPC position buffer, the colour CCU and the depth CCU, each `num_ccu` times its per-CCU size, and returns the space left for tiles. For the A830 in GMEM mode that is 6 × (32 + 48 + 24 + 16 + 256) KiB = 2256 KiB, leaving 10032 KiB of the 12 MiB `[inferred]` from the `a8xx_gen1` and `a8xx_vpc_cache_lg` values (on KGSL the starting size is the kernel's `gmem_size`, or `TU_GMEM`). Turnip stores the result as `usable_gmem_size_gmem` (`tu_device.cc`) and lays out GMEM attachments inside it (`tu_pass.cc`); on A8xx it already excludes the CCUs, while on A6xx and A7xx the return value still contains them and only the `TU_GMEM_LAYOUT_AVOID_CCU` layout cuts down to `color_ccu_offset`; asserts fire if the table's sizes exceed GMEM. On A7xx with `has_gmem_vpc_attr_buf` only the attribute buffer and the two CCUs are placed, and only the attribute buffer is subtracted from the return value; older parts place only the CCUs and return the whole GMEM.
- **CCU** (colour cache unit): one per SP (`num_ccu` is a union with `num_sp_cores`). It caches sysmem rendering and 2D blits; its tag mixes in the attachment, so it must be flushed between uses of memory as different attachments (`docs/drivers/freedreno.rst`, "Cache hierarchy"). Sizes per mode are properties such as `sysmem_per_ccu_color_cache_size` and `gmem_per_ccu_depth_cache_size`; `A6XX_CCU_DEPTH_SIZE` and `A6XX_CCU_GMEM_COLOR_SIZE` are the A6xx constants (`freedreno_dev_info.h`).
- **Clusters and contexts** (A6xx and later): registers live in per-stage clusters with two contexts each, so state for the next draw can be written while the previous one runs; a register that is not banked needs `CP_WAIT_FOR_IDLE` before it is changed (`docs/drivers/freedreno.rst`, "Pipelining").
- **BV and BR** (A7xx and later): the CP has a visibility (binning) thread and a render thread. `CP_THREAD_CONTROL` routes packets, `CP_BV_BR_COUNT_OPS` synchronises them, and concurrent binning (`tu7_emit_concurrent_binning()`, `tu_cmd_buffer.cc`) lets binning of the next pass run beside rendering ([07](07-turnip-tiled-rendering.md#7-binning-the-visibility-stream-and-concurrent-binning)). VSC registers are shared between the two threads, which is why the stale-register debugger skips them on A7xx (`fd_reg_stomp_allowed()`).
- **Slices** (A8xx): `num_slices` groups of CCUs; Turnip programs slice selectors for queries (`ca616c2b643`) and uses `FD_SUBPASS_SLICE_FENCE` where A7xx uses a subpass fence (`10b1ef466fa`).
- **UBWC** (bandwidth compression): its addressing depends on `highest_bank_bit`, `bank_swizzle_levels` and `macrotile_mode`. On KGSL Turnip reads `KGSL_PROP_HIGHEST_BANK_BIT` and `KGSL_PROP_UBWC_MODE` and maps UBWC 1.0–6.0 to swizzle and macrotile settings, failing with "unknown UBWC version" otherwise (`tu_knl_kgsl_load()`; UBWC 5 and 6 since `75fad9e2c4e`, written Jan, landed 2 Apr 2026, first in 26.1). Which formats may share compressed data is `fd6_ubwc_compat_mode()` (`freedreno_ubwc.h`). Image-side rules are in [08](08-turnip-images-formats-blits.md#4-ubwc-when-it-is-on-and-what-turns-it-off).
- **Guard band** (`fd_calc_guardband()`, `freedreno_guardband.h`): the rasteriser handles coordinates in [-32768, 32767] on A4xx and later; the function converts that range to NDC through the viewport transform and encodes it in a 9-bit float-like field (`MAX_GB` 0x1ff when the range cannot be represented).
- **Stompable registers** (`fd_reg_stomp_allowed()`): `TU_DEBUG_STALE_REGS_RANGE` and `TU_DEBUG_STALE_REGS_FLAGS` make Turnip write garbage to the registers of a usage list at command-buffer or render-pass start, to find state the driver forgot to set (`docs/drivers/freedreno.rst`, "Debugging random failures"). Registers known to fault when stomped are excluded per generation, each with the dEQP test that faulted. The function has cases for A6XX and A7XX only and hits `UNREACHABLE("Unknown GPU")` for A8XX, so the stale-register debugger cannot be used on an A830 at the pin `[inferred]`.

## 11. Tools around the driver

| Tool | Source | What it is for | On a KGSL phone |
|---|---|---|---|
| `cffdump`, `crashdec`, `replay`, `rddecompiler` | `src/freedreno/decode/` | Decode captures and devcoredumps | Described in [11](11-debugging-and-testing.md#9-command-stream-capture-rd-files-and-the-decode-tools); decode runs on a PC |
| `checkregs` | `src/freedreno/decode/checkregs.c` | Overlapping register definitions per generation | Build-time test |
| `computerator` | `src/freedreno/computerator/` | Run ir3 assembly with `@localsize`, `@buf`, `@const`, `@invocationid`, `@wgid`, `@numwg` headers; A4xx to A8xx back ends (`main.cc`) | No: `fd_device_open()` (`src/freedreno/drm/freedreno_device.c`) opens a drm `msm` or virtio node `[inferred]` |
| `fdperf` | `src/freedreno/perfcntrs/fdperf.c` | Curses counter viewer; groups per generation from `fd_perfcntrs()` (`fd8_perfcntr.c` for A8xx) | No (drm) `[inferred]` |
| pps producer | `src/freedreno/ds/` | Perfetto counters, with `fd_pps_a8xx.cc` | No: it uses `drm_msm_perfcntr_config` (`fd_pps_driver.cc`) |
| drm-shim | `src/freedreno/drm-shim/freedreno_noop.c` | Fake msm device for compiling shaders without a GPU; `FD_GPU_ID` or `FD_CHIP_ID` select the chip, default a630 (`README.md`) | Runs on a PC; `bin/drm-shim.py a830` ([11](11-debugging-and-testing.md#12-tests)) |

Turnip itself reads counters on KGSL only through the kernel's interface: `is_perf_cntr_selectable` is false there ("KGSL doesn't allow writing the perf counter selector", `tu_knl_kgsl.cc`), and `c2708afbc7e` (Apr 2026) limits user-space-managed counters to A7xx and earlier `[log]`.

## 12. The A8xx bring-up, by date

All `[log]`, from `git log` of the paths above (Rob Clark wrote most of it):

- **Jul–Oct 2025, registers and decode**: `1d2895b2322` "Add gen8 regs", `d7db333b0ed` decode support, `8a68c6684b3` gen8 descriptor layout, `6195826826a` and `39bf9c02227` pm4 updates, `fa45a48843b` "Add gen8 chip template-fu", `d786b6ad3eb` drm-shim a830, `f448ad3adf7` layout descriptors; ir3 encodings in merge request 38450 (see [09](09-ir3-compiler.md#5-the-instruction-set-and-isaspec)), `02a4cc622d8` gen8 timings.
- **Nov 2025, device info**: `96d6755e1f9` "Add gen8 device info", `49c2271f267` placeholder A8xx device, `6e3598177b8` A840 and X2-85, `43dd11ca6a2` "Flatten fd_dev_info props", `e81defa52d5` and `17a6456b845` registers moved into `raw_magic_regs`.
- **Dec 2025 – Jan 2026, Turnip**: `a9f05399ae4` "tu: gen8 support", `eee7a6fb358` descriptors, `77e83d1449b` samplers, `88ae2365b26` LRZ re-enabled, `eb43e95d619` double wave size disabled, `7958a19ee9f` RT workaround disabled, `75fad9e2c4e` KGSL UBWC 5 and 6 (written 13 Jan, landed 2 Apr 2026, first in 26.1).
- **Feb–Mar 2026, the A830 itself**: `9da2ebf09c0` (Zan Dobersek) A830 properties, `81512122939` common A8xx magic registers, `36109534948` `reg_size_vec4` fix for `a8xx_gen1` (which `Fixes:` the previous), `cd1770a0774` rename, `48be91d14ba` "Fix upstream a830 chip_id" (missing fuse bits), `f560760b273` A810, `6fb261147bb` A829.
- **Apr–Nov 2026, corrections**: `9931034dca0` stopped forcing `TU_DEBUG_FLUSHALL` on A8xx, `652864e385f` real buffer limits, `2061a5ee618` A830v1 chip id, `14656cee8c3` and `7638039f12d` split large indirect draws ("large indirect draws may trigger GPU faults"; each `CP_DRAW_INDIRECT_MULTI` covers at most `((1 << 20) - 1) * 4` bytes of indirect records, `stride` bytes each and at least one draw, `tu_indirect_draw_max_count()`), `2ce86eedc5d` and `e1852a339be` LRZ fixes, `d6007622331` gen8 VPC GMEM cache rework, `901c006e67b` VPC size typos, `f6e1717e242` `fibers_per_sp`, `791d6d0fafe` QCTDD10982019, `a4239c5bd99` A831, `955dffdd67d` A825, `ce19b2e1875` A812.

## Invariants

- **I1.** A device matches the first entry that `dev_id_compare()` accepts; exact entries must sort before wildcards (`main()` in `freedreno_dev_info.py`). Symptom of a broken order: a part gets a neighbour's properties.
- **I2.** Templates apply in list order and a later one overrides (`A6xxGPUInfo.__init__()`). Symptom: a property set in `a7xx_gen3` silently survives on A8xx unless `a8xx_base`, `a8xx_gen1` or `a8xx_gen2` resets it (as with `QCTDD10497382`).
- **I3.** Quirk keys in `freedreno_devices.py` are the bare `QCTDD` number; the suffix comes from `quirk_names` and must match the field in `struct fd_dev_info` (`GPUProps.apply_props()` raises on `_`). Symptom of a missing name: the generated C refers to a field that does not exist, a build error.
- **I4.** The GMEM carve-outs must fit in GMEM (`assert` in `fd6_calc_gmem_cache_offsets()` on gen 8). Symptom in release builds: the unsigned subtraction wraps, so the usable size is garbage and tiles overlap the carve-outs `[inferred]`.
- **I5.** All variants of one register have the same bit size (`assert` in `add_all_variants()`), and no two registers of one generation overlap (`checkregs`).
- **I6.** `magic_raw` ends at the first zero register (`tu6_init_static_regs()`); register 0 cannot be a magic register.

## Pitfalls

- **P1.** A KGSL chip id has no fuse bits, so an entry written only with the `0xffff` fuse wildcard does match it, but an entry with a specific fuse id (neither 0 nor `0xffff`, such as `0x00be06030500`) never does (`dev_id_compare()`); `48be91d14ba` fixed an A830 id that lacked the fuse bits `[log]`.
- **P2.** `FD_DEV_FEATURES` with a typo exits the process (`exit(1)` in `fd_dev_info_apply_dbg_options()`), inside whatever app loaded the driver.
- **P3.** A wrong property value is a silent misrender, not an error: `36109534948` (Feb 2026) fixed `reg_size_vec4` on `a8xx_gen1` nine days after the A830 properties were written (`9da2ebf09c0`), and `901c006e67b` fixed VPC sizes in Nov 2026 `[log]`.
- **P4.** A schema error in the XML passes a build machine without `lxml` (section 8).
- **P5.** The stale-register debugger is unusable on A8xx (section 10).
- **P6.** Testing a generation (`CHIP >= A8XX`) where a property exists makes the next part wrong: the A829 and A840 differ from the A830 in `reg_size_vec4` and `has_fs_tex_prefetch` while sharing `CHIP` 8.

## How to change it

- **Add a device id.** Add a `GPUId(chip_id=…, name=…)` to the right `add_gpus()` list in `freedreno_devices.py` (a new part also needs its `A6xxGPUInfo` and, for drm-shim, `gmem_size`). Exemplars: `2061a5ee618` (one line, A830v1) and `f560760b273` (A810: 26 lines plus drm-shim). Check that the generator still runs (section "How to check") and that `bin/drm-shim.py` lists the target.
- **Add a property or quirk.** Field in `struct fd_dev_info` (`freedreno_dev_info.h`, in `props` or `quirks`), for a quirk a `quirk_names` entry in `freedreno_dev_info.py`, the value on a template or entry in `freedreno_devices.py`, then the consumer. Exemplars: `e582d67bc48` (QCTDD10204462, four files) and `c503b0a1302` (QCTDD13523866, with the ir3 code).
- **Fix or name a register.** Edit `a6xx.xml` (or the enum or descriptor file) with the right `variants` and `usage`, build, run the `checkregs-*` tests. Exemplars: `843ec5dbe75` (name `RB_LRZ_CNTL2`, and update its magic-register uses) and `d3e479b5c57` (gen8 swizzle enum across the XML and `fd6_view.cc`).

## How to check

```bash
# Quirk report from the Mesa tree; -p is the build directory that holds the generated a6xx.py,
# and -B keeps __pycache__ out of the source tree:
python3 -B src/freedreno/common/freedreno_devices.py -p build/src/freedreno/registers/adreno/ -q
# Register tests (needs -Dbuild-tests=true, -Dtools=freedreno and libxml2, src/freedreno/meson.build):
meson test -C build --suite freedreno checkregs-a8xx
# Override one property for a run:
FD_DEV_FEATURES=has_fs_tex_prefetch=0 <command>
```

`freedreno_dev_info.py` puts the `-p` directory on `sys.path` and imports `a6xx` from it, so the registers must have been generated first (`src/freedreno/common/meson.build` passes the build directory the same way); it also imports `mako` and `yaml` unconditionally. The output is YAML listing each A6xx-and-later entry's `name`, `chip_id`, `quirks` and `magic`. Without `-q` it prints the C table, which is the quickest check that a new entry or property generates.

## In flux at the pin

- **The A8xx entries** changed throughout Nov 2026 (`f6e1717e242`, `791d6d0fafe`, `901c006e67b`, `d6007622331`, `342b904e1bf`, new parts `955dffdd67d`, `ce19b2e1875`, `a4239c5bd99`, `02d8e720ee7`); `shading_rate_matches_vk = True,  # TODO confirm this` on the A829 and the A810 comment about `has_fs_tex_prefetch` on the A830 are open questions in the table.
- **The device-table generator** was reworked in Sep–Nov 2026 (`85dea57e567`, `3c1e29e0609`, `f1cf7ad1cc4`, `ffb5da1b935` drm-shim targets from the table).
- **A5xx register documentation** (Emma Anholt, Nov 2026) and `25d87cf84c3` (renamed the predicate packet to `CP_SET_DRAW_PREDICATE`, 30 Nov) touch `adreno_pm4.xml`.
- **Quirks** keep moving from `*_quirk` properties into `quirks` (`15d4459ec6d`, 2 Dec 2026).

## Terms

- **Chip id**: the kernel's 64-bit (drm/msm) or 32-bit (KGSL) GPU identifier; `core.major.minor.patch` plus a fuse id.
- **Template**: a `GPUProps` dict applied to an entry; later templates override earlier ones.
- **Property**: a field of `fd_dev_info.props`. **Quirk**: a field of `fd_dev_info.quirks`, named after a Qualcomm defect number.
- **Magic registers**: undocumented register values copied from Qualcomm's driver, written at command-buffer start.
- **Variant**: the generation range an XML element applies to.
- **Usage**: the XML tag saying which kind of command stream writes a register.
- **GMEM**: on-chip tile memory. **CCU**: colour cache unit, one per SP, carved from GMEM. **VPC buffers**: varying and position storage carved from GMEM on A7xx gen 3 and A8xx.
- **BV / BR**: the CP's binning (visibility) and rendering threads on A7xx and later.
- **Slice**: an A8xx group of CCUs.
- **UBWC**: Qualcomm's lossless bandwidth compression for images.
- **Guard band**: the coordinate range the rasteriser clips against instead of the viewport.

## Not covered

- `src/freedreno/fdl/` layout code: left to [08](08-turnip-images-formats-blits.md); only its gen8 history was read here.
- Most of `a6xx.xml`'s content, `a6xx_gmu.xml`, `adreno_control_regs.xml`, the A2xx–A5xx files, `ocmem.xml`.
- The per-packet payload domains in `adreno_pm4.xml` beyond their names.
- `freedreno_lrz.h`, `freedreno_vrs.h`, `freedreno_gpu_event.h`, `freedreno_rd_output.c` (capture is in [11](11-debugging-and-testing.md)), `freedreno_uuid.c`.
- `crashdec` internals, `pgmdump`, `dumpregs`, the lua scripts in `src/freedreno/decode/scripts/`.
- The meaning of each magic-register value; the upstream tree does not explain them.
- The owner's phone's actual chip id, UBWC version and ray-tracing fuse `[lead]`: `vulkaninfo` or a Turnip startup log would show them.

<!-- anchors-ignore: freedreno_devices.h a6xx.py a6xx-pack.xml.h adreno-pm4-pack.xml.h __infoN INIT_REGS CMD_REGS A6XXRegs.REG_A8XX_PC_MODE_CNTL | generated at build time by src/freedreno/common/meson.build and src/freedreno/registers/adreno/meson.build -->

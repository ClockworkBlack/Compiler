# Verification: Adreno 830 silicon and microarchitecture

> *Corrected 3 Dec 2026:* 9 statements below were overturned by later work; each is marked where it stands.

Checked 3 December 2026 against the notes in `silicon-architecture.md`.
Every row below rests on a page or file opened in this session. Nothing is from memory. Code was read at each branch's tip on 3 December 2026 (raw.githubusercontent.com); GitHub's web pages and API were refused to this session, so branch reads have no commit date.

Result in one paragraph: 46 claims checked.
- 34 confirmed: C01, C02, C03, C04, C05, C10, Tables 2–3 with C77, C14, C16–C17, C18, C19, C20, C21, C22, C28, C29 with C43, C33–C34, C35–C38, C41, C42 with C73, C44 with C46 and Table 4, C47, C51, C53, C56–C57, C59, C60–C61, C62, C63, C65, C66 with C68, C67, C70, and the "UBWC v6" contradiction row.
- 7 corrected: C09; Summary 3 ("an older table"); the Banners lead with the section 9 risk; the V38 advice (recommendation 3); C48; C55 ("reserved"); and "39 bits is the real figure".
- 2 refuted: W5's "Adreno830v2" used as evidence; the section 9 claim, with recommendation 4, that DirectX scene passes tile under Turnip. *Corrected 3 Dec 2026 (further finding 12):* the first refutation holds only for Qualcomm's master and Samsung's revision-1 file: Samsung's revision-2 device tree sets "Adreno830v2" with `gen8_0_1` and `0x44050001`.
- 3 not confirmed: the "cut to 16 bits" reading of the probe's device ID; "the Fold 7 is an `FC_AC` part" as shown by its clock table; C30.

The finding that matters most: the note's headline "waves are 64 wide, and only 64" holds for upstream Mesa, but not for the driver the Fold 7 actually ran.
- GameNative's default Turnip Gen8 V30 was built from whitebelyash/mesa-tu8. That branch switches 128-wide waves on for A8xx on purpose; it is not "an older table".
- Banners-Turnip reports that with this switch on, all 660 subgroup tests it ran failed on an Adreno 830. With Mesa's own setting, 629 passed, and Qualcomm's driver passed all [report].
- The source branch of V38, the planned comparison driver, has the same switch.
- On V30 itself, the environment variable `FD_DEV_FEATURES=supports_double_threadsize=0` should turn it off [inferred from source, untested].

Second: upstream Turnip and mesa-tu8 both force direct (system-memory) rendering for every DXVK and VKD3D-Proton program. So the tile counts, and "choose render sizes by tile count", do not apply to GTA V under default settings.

## Verdicts

| id | verdict | what the source actually says | URL | date |
|---|---|---|---|---|
| C01 | confirmed | KGSL `gen8_0_1`: `.compatible = "qcom,adreno-gpu-gen8-0-1"`, `.chipid = 0x44050001,`, `.gpu_model = "Adreno830",`, `.gmem_size = 12 * SZ_1M,`. `gen8_0_0` (`"qcom,adreno-gpu-gen8-0-0"`) has the same `12 * SZ_1M`, `gen80000_aqe.fw` / `gen80000_sqe.fw` / `gen80000_gmu.bin` and `(13536 * SZ_1K)` context record, and no `.chipid` or `.gpu_model` line. | https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h | read 3 Dec 2026 (master) |
| C02 | confirmed | `.chip_ids = ADRENO_CHIP_IDS(0x44050001),` `.family = ADRENO_8XX_GEN1,` `[ADRENO_FW_SQE] = "gen80000_sqe.fw",` `[ADRENO_FW_AQE] = "gen80000_aqe.fw",` `.gmem = 12 * SZ_1M,` `.max_slices = 3,`; adreno_gpu.h has the "a830 family" comment. | https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_catalog.c ; https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/adreno_gpu.h | read 3 Dec 2026 (master) |
| C03 | confirmed | `GPUId(chip_id=0xffff44050000, name="Adreno (TM) 830"),` `GPUId(chip_id=0xffff44050001, name="Adreno (TM) 830"),` `GPUId(chip_id=0x44050001, name="Adreno (TM) 830"), # KGSL` `GPUId(chip_id=0x44050100, name="Adreno (TM) 831"), # KGSL`, then `CHIP.A8XX, [a7xx_base, a7xx_gen3, a8xx_base, a8xx_gen1, a8xx_vpc_cache_lg]`. | https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py | read 3 Dec 2026 (main) |
| C04 | confirmed | sun-gpu.dtsi: `compatible = "qcom,adreno-gpu-gen8-0-0", "qcom,kgsl-3d0";` `qcom,gpu-model = "Adreno830";` `qcom,chipid = <0x44050000>;` `qcom,ubwc-mode = <5>;`. Samsung adreno.c: "Check to see if any of the entries match on a compatible string", then "We matched compat string, set chipid based on" the device tree. | https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi ; https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno.c | commit 72b1dfe, read 3 Dec 2026 |
| C05 | confirmed (as a record) | Probe: "adapter 0: Adreno (TM) 830 (), vendor 0x5143, device 0x0001, video memory 11327 MB, shared 11327 MB"; "dxgi.dll C:\windows\system32\dxgi.dll (native)". | `kit/wine/results/2026-12-02-d3d12-probe-1.txt` | 2 Dec 2026 15:38 [F7] |
| Section 1 inference: "device 0x0001" is the low 16 bits of `0x44050001`, cut by the translation layer | not confirmed | The probe prints `"  adapter %u: %ls, vendor 0x%04x, device 0x%04x, ..."`: `%04x` prints every digit, so DXGI itself returned 0x0001. DXVK keeps 32 bits: `uint32_t deviceId = 0u;`, `result.deviceId = properties.core.properties.deviceID;`, `pDesc->DeviceId = m_desc.DeviceId;`. It replaces the ID only for `customDeviceId` or when hiding an NVIDIA, AMD or Intel GPU. Turnip, both Mesa main and mesa-tu8, sets `props->deviceID = pdevice->dev_id.chip_id;`. mesa-tu8 names the device `"%s%s", fd_name, rt_suffix`, giving "Adreno (TM) 830", while the probe shows "Adreno (TM) 830 ()". So a layer between Turnip and DXGI rewrote both the name and the ID [inferred]; it is not a 16-bit cut in DXVK. | `kit/wine/tools/d3d12probe/f7d3d12probe.c` line 448 ; https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxvk/dxvk_adapter.h ; https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxvk/dxvk_adapter.cpp ; https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxgi/dxgi_adapter.cpp ; https://raw.githubusercontent.com/whitebelyash/mesa-tu8/master/src/freedreno/vulkan/tu_device.cc | read 3 Dec 2026 |
| Section 1 inference: W5's "Adreno830v2" as evidence for `0x44050001` | refuted | KGSL master `gen8_0_1`: `.gpu_model = "Adreno830",`. Samsung: `qcom,gpu-model = "Adreno830";`. KGSL picks the model from the device tree's `qcom,gpu-model`, then the socinfo part name, then `gpucore->gpu_model`. Only after those does it fall back to `"Adreno%u%u%uv%u"`, built from chip-ID bits 31–24, 23–16, 15–8 and the patch number + 1. For `0x44050001` that fallback gives "Adreno6850v2" (computed), not "Adreno830v2". The string "830v2" occurs in no file read (KGSL, Samsung, Linux, Mesa, mesa-tu8, mesa-unified). The "v2" in the name `sun-v2-gpu-pwrlevels.dtsi` is no evidence either: that file holds only ACD values and `qcom,gpu-pwrlevel-bins`, no chip ID. *Corrected 3 Dec 2026 (further finding 12):* this holds only for Qualcomm's master and Samsung's revision-1 file (sun-gpu.dtsi). Samsung's revision-2 set-up includes another file, sun-v2-gpu.dtsi, whose lines 9–13 set `qcom,adreno-gpu-gen8-0-1`, `"Adreno830v2"` and chipid `0x44050001`, and KGSL returns the device tree's model first (`adreno_get_gpu_model`, adreno.c lines 1024–1058). So "Adreno830v2" is a real model string, paired with `0x44050001` in revision 2; W5 only gave it the wrong source (KGSL's entry list). | https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.c ; https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.h ; Samsung sun-gpu.dtsi and sun-v2-gpu-pwrlevels.dtsi (URLs in Sources) | read 3 Dec 2026 |
| C09 | corrected | Node 5: `qcom,sku-codes = <SKU_CODE(PCODE_UNKNOWN, FC_AC) SKU_CODE(PCODE_UNKNOWN, FC_UNKNOWN)>;` with `qcom,gpu-freq = <1200000000>;` at level 0. sun-gpu.dtsi: `#define FC_UNKNOWN 0x0`, `#define PCODE_UNKNOWN 0`, `#define SKU_CODE(pcode, featurecode) ((pcode << 16) + featurecode)`, so the second code is 0. Samsung adreno.c matches `(sku_code == 0 \|\| device->soc_code == sku_code)` and uses the first matching node (`return 0;`). The node order is 0 (speed bin `0xbe`), 1 (`0xdd`), 2 (`0xe8`), 3 (`FC_AA`, `FC_AB`), 4 (`0xf2`), 5. So node 5 is both the `FC_AC` table and the catch-all for every chip that matched nothing earlier. | https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi ; Samsung sun-gpu.dtsi, adreno.c | commit 72b1dfe, read 3 Dec 2026 |
| Summary 1 and section 1 inference: "the Fold 7 is an `FC_AC` part", shown by its clock table | not confirmed | As C09: a 15-step, 1,200 MHz table proves only "none of nodes 0–4 matched". That the for-Galaxy chip is SM8750-AC is press (Notebookcheck, not re-opened here). That `FC_AC` means "-AC" stays the note's own inference. | same files | read 3 Dec 2026 |
| C10 | confirmed | Node 3: `qcom,sku-codes = <SKU_CODE(PCODE_UNKNOWN, FC_AA) SKU_CODE(PCODE_UNKNOWN, FC_AB)>;`, top 1,100 MHz, 14 levels. | Samsung sun-v2-gpu-pwrlevels.dtsi | commit 72b1dfe |
| Tables 2–3, C77 | confirmed | Every node, top clock and step count in Table 2, and every `qcom,bus-freq` / `bus-min` / `bus-max` index in Table 3, match the file. `qcom,bus-table-ddr` tops out at `MHZ_TO_KBPS(4761, 4)`. The bandwidth and FP32 columns are arithmetic on those values. | Samsung sun-v2-gpu-pwrlevels.dtsi, sun-gpu.dtsi | commit 72b1dfe |
| C14 | confirmed | KGSL `#define GEN8_0_0_NUM_PHYSICAL_SLICES 3`; Linux `.max_slices = 3,`; Mesa `num_slices = 3,`. | https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.h ; Linux a8xx_catalog.c ; Mesa freedreno_devices.py | read 3 Dec 2026 |
| C16–C17 | confirmed | Mesa A830: `num_ccu = 6,`; freedreno_dev_info.py: `num_sp_cores = num_ccu, # The # of SP cores seems to always match # of CCU`. | https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.py | read 3 Dec 2026 |
| C18 | confirmed (Mesa's model) | Mesa main `a8xx_base`: `supports_double_threadsize = False,` and `has_dual_wave_dispatch = True,`. freedreno_dev_info.h: "Dual-wave dispatch replaces THREAD128 (supports_double_threadsize) on newer devices. This has some implications for marking join-points (jp), because while a wave may not diverge, a pair of waves might, for example subgroup-ops." A830: `wave_granularity = 2,`. `a7xx_base` sets `True`, but the templates are applied in list order with `setattr`, so `a8xx_base`'s `False` wins: `for template in templates: template.apply_props(self)`. | Mesa freedreno_devices.py, freedreno_dev_info.h, freedreno_dev_info.py | read 3 Dec 2026 |
| C19 | confirmed | tu_device.cc: `tu_subgroup_size = threadsize_base * (expose_double_threadsize ? 2 : 1)` and `expose_double_threadsize = info.props.supports_double_threadsize && !instance->drirc.misc.restrict_subgroup_size_64`, so 64–64 on Mesa main. This is a code reading, not a device run. | https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_device.cc | read 3 Dec 2026 |
| C20 | confirmed | Probe: "wave ops yes (lanes 64-128)". | probe file | 2 Dec 2026 [F7] |
| Summary 3 and section 2: V30 "carries an older table" and "still believes" in 128-wide mode | corrected | mesa-tu8 master (VERSION `26.2.0-devel`) `a8xx_base`: `supports_double_threadsize = True,` and `has_dual_wave_dispatch = True,`. Its tu_device.cc: `p->maxSubgroupSize = pdevice->info->props.supports_double_threadsize ? ...` and `p->requiredSubgroupSizeStages = VK_SHADER_STAGE_ALL;`, with no `restrict_subgroup_size_64` check. Banners patch: "gen8 commit "freedreno/common: update a8xx family configs" (DVD, 2026-04-15) turns it on." It is a deliberate setting of the out-of-tree gen8 branch, still there today; upstream Mesa's value is `False`. | https://raw.githubusercontent.com/whitebelyash/mesa-tu8/master/src/freedreno/common/freedreno_devices.py ; mesa-tu8 tu_device.cc ; https://raw.githubusercontent.com/The412Banner/Banners-Turnip/A8xx/patches/a8xx_no_double_threadsize.py | read 3 Dec 2026 |
| C21 | confirmed | `options1->WaveLaneCountMin = device->device_info.vulkan_1_3_properties.minSubgroupSize;` and `options1->WaveLaneCountMax = device->device_info.vulkan_1_3_properties.maxSubgroupSize;`. | https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/libs/vkd3d/device.c | read 3 Dec 2026 (master) |
| Section 2 Gemini lead ("0/660 → 660/660 CTS pass") and section 9 "(a risk, not shown)" | corrected | Banners patch docstring: "With it on, the subgroup and reconvergence compute tests fail on an Adreno 830 (660 of 660 tested: subgroupAdd and the other arithmetic, shuffle / rotate, clustered, ballot broadcast, uniform control flow), while Mesa's own value passes 629 of them; the Qualcomm driver passes all. Found 2026-11-05 by leaving each of the 14 gen8 commits out in turn. Speed with it off, DriverLab 10 scenes: within +-1.5 %, compute unchanged." So with the fix, 629 of 660 pass (31 still fail), not 660/660. *Corrected 5 Dec 2026:* of the 31, 20 fail and 11 are not supported (Banners' note, section "Re-read 5 Dec 2026"). The wrong results are a third-party measurement, not only a risk. | Banners patch URL above | read 3 Dec 2026 (branch A8xx) [report] |
| Recommendation 3 and section 9: V38 "should print 'lanes 64-64' if that build carries Mesa main's A8xx table" | corrected | whitebelyash/mesa-unified `turnip/gen8` (VERSION `26.3.0-devel`) `a8xx_base`: `supports_double_threadsize = True,` and `has_dual_wave_dispatch = True,`. custom-drivers.md (line 125) quotes V38 as built from whitebelyash/mesa-unified turnip/gen8 "+ mesa Upstream". So V38 will most likely also print 64–128 [inferred]. | https://raw.githubusercontent.com/whitebelyash/mesa-unified/turnip/gen8/src/freedreno/common/freedreno_devices.py | read 3 Dec 2026 |
| C22 | confirmed | `a8xx_base` `reg_size_vec4 = 96`; `a8xx_gen2` `reg_size_vec4 = 128`. | Mesa freedreno_devices.py | read 3 Dec 2026 |
| C28 | confirmed | "Adreno's scalar architecture can be twice as power-efficient and deliver twice the performance while processing a fragment shader – if that fragment shader uses medium-precision 16-bit floating point (mediump)". Generic Adreno, not A8xx-specific. | https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md | "Last Published: Sep 22, 2026" [vendor] |
| C29, C43 | confirmed (aggregator text) | "Pipelines 1536 - unified"; "1100 (Boost) MHz"; "three slices with 1.1 GHz each. All slices can jointly access 12 MB L2 cache". No primary source for 1,536 was found in this session either. | https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html | published 26 Oct 2024, modified 29 May 2025 [report] |
| C30 | not confirmed | CPU-Monkey refused automated readers (403; not retried). HMC-Tech was seen only as a search snippet (3.38 TFLOPS FP32). Snippets also show CPU-Monkey 1.95 TFLOPS at 1.20 GHz and Geektopia 3.69 TFLOPS at 1,200 MHz; none could be opened [lead]. | https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_830 ; https://hmc-tech.com/gpus/qualcomm-adreno-830-vs-qualcomm-adreno-530 | unknown |
| C33–C34 | confirmed | Both 830 entries carry the note's list (APRIV through GMU_AB, with `ADRENO_AQE`); Samsung's entries carry it without `ADRENO_GMU_AB`. `ADRENO_GMU_BASED_DCVS` appears in `gen8_2_0` and `gen8_2_1` (840), not in `gen8_0_x`. | KGSL adreno-gpulist.h ; https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h | read 3 Dec 2026 |
| C35–C38 | confirmed | The `adreno_pipe_type` enum: `PIPE_BR=1`, `PIPE_BV=2`, `PIPE_LPAC=3`, `PIPE_AQE0=4`, `PIPE_AQE1=5`, `PIPE_DDE_BR=6`, `PIPE_DDE_BV=7`. Firmware comments: "/* Program the ucode base for AQE0 (BV coprocessor) */" and "/* Program the ucode base for AQE1 (LPAC coprocessor) */". The first boot returns the error from `gen8_aqe_microcode_read()`. `#define KGSL_PROP_IS_AQE_ENABLED 0x30` is in both uapi headers. | https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.h ; https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8_hwsched.c ; https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/include/uapi/linux/msm_kgsl.h ; Samsung msm_kgsl.h | read 3 Dec 2026 |
| C41 | confirmed | `.ctxt_record_size = (13536 * SZ_1K),` (`gen8_0_x`); `(4208 * SZ_1K)` (`gen7_9_0`); `(19708 * SZ_1K)` (`gen8_2_0`). | KGSL adreno-gpulist.h | read 3 Dec 2026 |
| C42, C73 | confirmed | `.gmem_size = 12 * SZ_1M,` (KGSL), `.gmem = 12 * SZ_1M,` (Linux), `gmem_size = 12 * 1024 * 1024,` (Mesa). `gen7_9_0`: `.gmem_size = 3 * SZ_1M,`, features with `ADRENO_AQE`, `ADRENO_LPAC` and `ADRENO_DMS` and without `ADRENO_CLX` or `ADRENO_GMU_THERMAL_MITIGATION`, `.aqefw_name = "gen70900_aqe.fw",`. | KGSL, Linux and Mesa files above | read 3 Dec 2026 |
| C44, C46, Table 4 | confirmed (re-derived independently) | My own script, written from fd6_gmem_cache.h, tu_pass.cc and tu_util.cc with Mesa main's A830 values, gives: 10,272,768 B = 10,032 KiB = 418 blocks of 24,576 B; pixels per tile 1,284,096 / 854,016 / 509,952 / 319,488 / 211,968; D32S8 1,136,640. Every Table 4 cell (tiles, tile size, grid) and the D32S8 counts 5 / 2 / 1 match. Valid only when Turnip renders in GMEM mode (see C48). | Mesa tu_pass.cc, tu_util.cc, fd6_gmem_cache.h | read 3 Dec 2026 |
| C47 | confirmed | `vsc->binning_useful = (vsc->tile_count.width * vsc->tile_count.height) > 2;` | https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_util.cc | read 3 Dec 2026 |
| C48 | corrected | tu_autotune.cc: `BANDWIDTH = 0`, `PREFER_SYSMEM = 3, /* Always use SYSMEM unless we have strong evidence that GMEM is better. */`, `DEFAULT = BANDWIDTH`. But 00-turnip-defaults.conf has `<engine engine_name_match="DXVK\|vkd3d">`: "DX games almost always tend to prefer SYSMEM over GMEM, so we just hardcode this for DXVK and VKD3D-Proton." `<option name="tu_autotune_algorithm" value="prefer_sysmem" />`. In tu_autotune.cc, with `can_early_return = !config.test(mod_flag::PREEMPT_OPTIMIZE)`, prefer_sysmem returns `render_mode::SYSMEM` "(early)". mesa-tu8's src/util/00-mesa-defaults.conf has the same block. | https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_autotune.cc ; https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/00-turnip-defaults.conf ; https://raw.githubusercontent.com/whitebelyash/mesa-tu8/master/src/util/00-mesa-defaults.conf | read 3 Dec 2026 |
| Section 9 ("light passes go direct ... heavy scene passes still tile") and recommendation 4 for GTA V | refuted (for Turnip's defaults) | Same sources: under DXVK and VKD3D-Proton every pass goes to SYSMEM, light or heavy. In upstream Turnip the environment variable is read before the driconf value: `const char *algo_str = os_get_option("TU_AUTOTUNE_ALGO");` ... `else if (device->instance->drirc.perf.autotune_algo)`. | Mesa tu_autotune.cc | read 3 Dec 2026 |
| C51 | confirmed (default now read) | tu_drirc_gen.py: `B("tu_allow_concurrent_binning", False, "Allow concurrent binning on A7XX+, the CB is disabled by default because it regresses performance on desktop games", ...)`. No engine or application entry in 00-turnip-defaults.conf turns it on (searched). | https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_drirc_gen.py | read 3 Dec 2026 |
| C53 | confirmed | `{ .compatible = "qcom,sm8750", .data = &ubwc_5_0_hbb16, },`; `qcom,sm8650` and `qcom,x1e80100` map to `&ubwc_4_0_hbb16`. KGSL `gen8_0_1`: `.ubwc_mode = 5,` `.mal = 32,`; `gen8_2_1`: `.ubwc_mode = 6,`. Samsung: `qcom,ubwc-mode = <5>;`. | https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/ubwc_config.c ; KGSL adreno-gpulist.h ; Samsung sun-gpu.dtsi | read 3 Dec 2026 |
| C55, Summary 6 ("reserved for the GPU") | corrected | `sm8750_data`: `LLCC_GPU` `.slice_id = 9, .max_cap = 5632, .priority = 1, .fixed_size = true, .bonus_ways = 0xffffffff, .write_scid_en = true, .write_scid_cacheable_en = true`; `LLCC_GPUHTW` `.max_cap = 512, .fixed_size = true, .bonus_ways = 0xffffffff`. Field docs: "@max_cap: The maximum capacity of the cache slice provided in KB"; "@fixed_size: Boolean indicating if the slice has a fixed capacity"; "@res_ways: Reserved ways for the cache slice, the reserved ways cannot be used by any other client"; bonus ways "are allocated only if they are not reserved for some other client". Neither GPU entry sets `res_ways`. | https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/llcc-qcom.c | read 3 Dec 2026 |
| C56–C57 | confirmed (the GB/s figure is inferred) | KGSL: `.bus_width = 32,` `.num_ddr_channels = 4,` `MHZ_TO_KBPS(2736, 4)`. Samsung: `#define MHZ_TO_KBPS(mhz, w) ((mhz * 1000000 * w) / (1024))`, with the top DDR entry `MHZ_TO_KBPS(4761, 4)`. 4,761 MHz × 4 B × 4 = 76.2 GB/s is arithmetic; that the vote is per channel is the note's inference, not documented. | KGSL adreno-gpulist.h ; Samsung sun-gpu.dtsi | read 3 Dec 2026 |
| C59 | confirmed | `KGSL_IOMMU_SVM_BASE64 0x1000000000ULL`, `SVM_END64 0x4000000000ULL`, `VA_BASE64 0x4000000000ULL`, `VA_END64 0x8000000000ULL`. Turnip's comment: "place virtual BOs in the same 256 GiB region (0x4000000000-0x8000000000) that newer kernels report". | https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/kgsl_iommu.h ; https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_knl_kgsl.cc | read 3 Dec 2026 |
| Section 5 and Summary 8: "39 bits is the real figure" | corrected | Samsung adreno.c: `else if (param->type == KGSL_PROP_DEVICE_BITNESS)` / `val = adreno_support_64bit(adreno_dev) ? 48 : 32;`, and KGSL master answers the same property. The window ending at 2^39 is the kernel's address layout, 256 GiB wide; the device reports 48-bit addressing. | Samsung adreno.c ; KGSL adreno.c | read 3 Dec 2026 |
| C60–C61 | confirmed | `options->MaxGPUVirtualAddressBitsPerResource = 40; /* XXX */`; `data->TileBasedRenderer = FALSE;` (two places). | vkd3d-proton device.c | read 3 Dec 2026 |
| C62 | confirmed | `device->has_sparse = kgsl_is_virtual_bo_supported(fd);`. Probe: "tiled resources tier 2"; "tiled (reserved) buffer: ok; tiled texture: ok". | Mesa tu_knl_kgsl.cc ; probe file | 3 Dec 2026 ; 2 Dec 2026 [F7] |
| C63 | confirmed | fd6_format_table.c has `_T_` (texture-only) entries for ETC2/EAC, DXT1/3/5, BPTC including FLOAT and UFLOAT, RGTC1/2 `_FAST` and ASTC. tu_device.cc: `features->textureCompressionBC = !pdevice->info->props.is_a702;` ("no BC6H & BC7 support on A702") and `textureCompressionASTC_HDR = pdevice->info->props.has_astc_hdr`. `a7xx_base` has `has_astc_hdr = True,`, and no A8xx template overrides it. | https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/fdl/fd6_format_table.c ; Mesa tu_device.cc, freedreno_devices.py | read 3 Dec 2026 |
| C65 | confirmed | `a7xx_gen3`: `has_ray_intersection = True,` `has_sw_fuse = True,`. freedreno_dev_info.h: "Whether the ray_intersection instruction is present." and "Whether features may be fused off by the SW_FUSE. So far, this is just raytracing." tu_device.cc: "If it does have a fuse, enable raytracing if the fuse is set and we have ray_intersection", then `.KHR_acceleration_structure = has_raytracing,` and `.KHR_ray_query = has_raytracing,`. | Mesa freedreno_devices.py, freedreno_dev_info.h, tu_device.cc | read 3 Dec 2026 |
| C66, C68 | confirmed | Spec sheets: "The optimal ray query subgroup size on A8x is 64"; acceleration-structure builds "On A8x, this number is 32"; "BVH \| 128 bit". Gen 5 brief: "18 MB of dedicated memory", "Support for Mesh Shading allows developers to group geometry more efficiently", "Tile Memory Heap", "23% increase in overall performance and a 20% reduction in power consumption". | https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/spec_sheets.md ; https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf | Sep 22, 2026 ; Rev B, undated [vendor] |
| C67 | confirmed | Probe: "ray tracing tier 0.0, mesh shader tier 0, sampler feedback tier 90, variable shading tier 2, render passes tier 0"; "rasterizer-ordered views no, conservative rasterization tier 2"; "barycentrics no"; "highest feature level: 12_0; shader model 6.6". | probe file | 2 Dec 2026 [F7] |
| C70 | confirmed | KGSL 840: `.gmem_size = 18 * SZ_1M,`, `ADRENO_GMU_BASED_DCVS`, `.chipid = 0x44050a01,`, `.ubwc_mode = 6,`, `.gpu_model = "Adreno840",`, `gen80200_aqe.fw`, `(19708 * SZ_1K)`. Mesa: `a8xx_gen2` `reg_size_vec4 = 128`; `0xffff44050A31` with 18 MiB and 6 CCUs; `0xffff44050A21` with 12 MiB and 4 CCUs. Linux: `{ .compatible = "qcom,kaanapali", .data = &ubwc_6_0_hbb16 }`. | KGSL adreno-gpulist.h ; Mesa freedreno_devices.py ; Linux ubwc_config.c | read 3 Dec 2026 |
| Contradictions row: research/10's "UBWC v6" for the 830 | confirmed (the note's correction holds) | As C53: the SM8750 is UBWC 5.0 in Linux, mode 5 in KGSL and in Samsung's device tree; mode 6 is the 840's. | as C53 | read 3 Dec 2026 |

## Cross-note questions

### 1. V30's wave size: does Turnip Gen8 V30 allow 128 on A8xx, and is wave128 a correctness risk?

**Yes, and yes.** V30 most likely reports, and compiles for, 128-wide waves on the Fold 7. A third-party test says that gives wrong subgroup results on an Adreno 830.

**Evidence:**
- **Which source V30 comes from.** custom-drivers.md (line 13) quotes V30 as StevenMXZ's release of 1 May 2026, "Built from whitebelyash/mesa-tu8". GitHub's web pages were refused here, so StevenMXZ's page was not re-opened.
- **mesa-tu8 master** (VERSION `26.2.0-devel`, read 3 Dec 2026; its `gen8` branch gave identical files):
  - `a8xx_base` has `supports_double_threadsize = True,` next to `has_dual_wave_dispatch = True,`;
  - its tu_device.cc reports `p->maxSubgroupSize = pdevice->info->props.supports_double_threadsize ? ...` (so 128) with `p->requiredSubgroupSizeStages = VK_SHADER_STAGE_ALL;`;
  - it has no `restrict_subgroup_size_64` escape;
  - this is exactly the probe's "lanes 64-128" [F7].
- **When the switch came in.** Banners dates it to the gen8 commit "freedreno/common: update a8xx family configs" (DVD, 2026-04-15), before V30's 1 May. That V30 contains it is [inferred] from the dates and the probe.
- **Correctness:**
  - Banners-Turnip's patch `a8xx_no_double_threadsize.py` (branch A8xx) says that with the switch on, "the subgroup and reconvergence compute tests fail on an Adreno 830 (660 of 660 tested ...), while Mesa's own value passes 629 of them; the Qualcomm driver passes all", and that turning it off cost nothing ("within +-1.5 %, compute unchanged") [report]. The patch reports device runs, though it does not name the device. *Corrected 5 Dec 2026 (section "Re-read 5 Dec 2026"):* Banners' note of the same day names it, an AYANEO Pocket FIT Elite. That differs from custom-drivers.md's line 198, which calls Banners' daily builds CI-only; both can be true.
  - Mesa's own header says dual-wave dispatch "replaces THREAD128 (supports_double_threadsize) on newer devices" [doc].
  - Upstream keeps the value `False`.
  - A second, separate risk: even on GPUs where 128 is real, Mesa restricts some games to 64 ("our 128 subgroup size results in vertical banding", No Man's Sky; "work around games assuming desktop GPU 32/64 sizes") [doc].
- **What a game sees.** VKD3D-Proton passes these numbers straight to the game as `WaveLaneCountMin` and `WaveLaneCountMax` [doc]. Because V30 also advertises required subgroup sizes for every stage, a shader model 6.6 game may ask for `WaveSize(128)` [inferred].
- **The Gemini lead** (research/10, line 110) has the numbers wrong: "0/660 → 660/660 CTS pass". The patch says 660 of 660 failed with the switch on and 629 of 660 passed with it off.


## Re-read 5 Dec 2026

Banners-Turnip's note `docs/A8XX_DOUBLE_THREADSIZE.md` (branch A8xx, added in `c659d6a`, 5 Nov 2026; read 5 Dec 2026), the write-up behind the patch read on 3 Dec [report]:

- **The device:** "Found: 2026-11-05 on an AYANEO Pocket FIT Elite (Snapdragon 8 Elite, Adreno 830), Android 16." The test harness, DriverLab, ran "as root on the device"; "GPU at 1100 MHz in every run". So the figures are [8E], not from a Fold 7, whose top GPU step is 1,200 MHz.
- **How the 660 were chosen:** an overnight Vulkan CTS run (3.2 million tests, 4–5 Nov) had about 13,900 failures on the Adreno 830 with both of its Elite drivers (A8xx and Banners-AIO), about 4,800 of which pass on Qualcomm's driver. The 660 are "110 each" from six of those groups, "all failing on both Elite drivers, all passing on Qualcomm". So 660 of 660 failing is how the sample was picked; the finding is that they pass once the switch is off.
- **With Mesa's value** (`supports_double_threadsize = False`, or Mesa main without the gen8 stack): 629 pass, 20 fail, 11 not supported; "The 20 tests that still fail also fail with Mesa's own driver." Every one of the 14 builds that left out one other gen8 commit failed all 660.
- **Speed with the fix:** DriverLab, 10 scenes, 3 rounds each: A8xx −0.1 % to +1.0 % on every scene, Banners-AIO −0.2 % to +1.5 %; Bannerlator's AIO test (8 APIs) within ±1 %, pictures correct.
- The patch file itself still names no device; the note does. The note also says the fix was "not reported to the gen8 stack's authors yet".

**What follows for the owner:**
- V38's base branch (whitebelyash/mesa-unified `turnip/gen8`, VERSION `26.3.0-devel`) also has `True`, so the planned V38 probe run will most likely still say 64–128 [inferred].
- Drivers built on upstream Mesa should say 64–64 [inferred]:
  - Banners-Turnip, which carries the off patch;
  - StevenMXZ R3/v40 (custom-drivers.md: "build from upstream mesa"), unless its added patches put the switch back.
- Cheapest test, staying on V30: add `FD_DEV_FEATURES=supports_double_threadsize=0` to the container's environment variables (where `TU_DEBUG` is set). Then rerun the DirectX 12 probe from a cool start and look for "lanes 64-64" [inferred from source, untested]. See further finding 1 for the evidence and the one danger.

### 2. UBWC 5 against "up to 6" in custom-drivers.md

**The Adreno 830 uses UBWC 5.** "Up to 6" describes Turnip's code, not the phone.

**Evidence:**
- Linux maps `qcom,sm8750` to `ubwc_5_0_hbb16`.
- Qualcomm's KGSL `gen8_0_1` has `.ubwc_mode = 5,`; only the 840's `gen8_2_1` has `.ubwc_mode = 6,`.
- Samsung's device tree has `qcom,ubwc-mode = <5>;`, and Samsung's kernel answers `KGSL_PROP_UBWC_MODE` straight from that device-tree value (`of_property_read_u32(..., "qcom,ubwc-mode", &val)`). Samsung's uapi header defines the UBWC constants only up to `KGSL_UBWC_5_0`.
- Turnip's KGSL backend handles `KGSL_UBWC_1_0` to `KGSL_UBWC_6_0`, with `case KGSL_UBWC_5_0: case KGSL_UBWC_6_0:` sharing one configuration. On the Fold 7 it will receive 5.

**Suggested wording for custom-drivers.md:**
- Line 26: "has LRZ on and UBWC 5 compression (the kernel reports mode 5 on the Adreno 830; Turnip's code also handles 6, the Adreno 840's)".
- Line 39: "UBWC 5 on the Adreno 830 (Turnip supports up to 6)".
- Line 89's description of the code range is accurate.

## Corrected statements for the final report

1. **C09, Table 2 row 5, Summary 1, section 1 Takeaway.** "Samsung's clock-table node 5 (1,200 MHz, 15 steps) is listed for SKU code `FC_AC` and also for SKU code 0, which Samsung's kernel accepts for any chip. The kernel takes the first node that matches. So the Fold 7's 15-step table shows only that its chip matched none of the earlier nodes (speed bins `0xbe`, `0xdd`, `0xe8`, `0xf2`; feature codes `FC_AA`, `FC_AB`) [doc]."
2. **"The Fold 7 is an `FC_AC` part" (not confirmed).** "That the Fold 7 has the for-Galaxy SM8750-AC comes from the press [report]. Its clock table neither proves nor contradicts it, and no document ties `FC_AC` to '-AC'."
3. **The probe's device ID (not confirmed).** "The probe's 'device 0x0001' is not the chip ID cut to 16 bits by DXVK: DXVK passes Vulkan's 32-bit device ID unchanged, Turnip sets it to the full chip ID, and the probe prints every digit. The adapter name 'Adreno (TM) 830 ()' is not Turnip's own name either. So a layer between Turnip and DirectX rewrote both the name and the ID [inferred]; it is probably GameNative's wrapper (not checked). The probe cannot tell `0x44050000` from `0x44050001`." *Corrected 3 Dec 2026 ([translation check](translation-layers.verify.md), translation-layers-12):* the name is Turnip Gen8's own: it appends " (" + its version + ")" to "Adreno (TM) 830", and an empty version gives exactly "Adreno (TM) 830 ()", so nothing renamed it. Why the device ID reads 0x0001 stays unexplained ([the report](../../README.md), section 4.1).
4. **W5's "Adreno830v2" (refuted as evidence).** "Qualcomm's KGSL master names `gen8_0_1` 'Adreno830', and Samsung's tree says 'Adreno830'. No source read contains '830v2', and KGSL's own fallback format would give 'Adreno6850v2'. The `sun-v2` file name is no evidence either; that file holds only clock tables. Which chip ID the Fold 7 reports stays open: a Vulkan device ID read on the phone, through Turnip or Qualcomm's driver, would settle it." *Corrected 3 Dec 2026 (further finding 12; chain D11.46, L11.26):* the refutation holds only for Qualcomm's master and Samsung's revision-1 file. Samsung's revision-2 file, sun-v2-gpu.dtsi (lines 9–13), sets "Adreno830v2" with `gen8_0_1` and `0x44050001`, and only revision 2's tables reach the 1,200 MHz this phone logs, so `0x44050001` is very likely **[inferred]**; the Vulkan read still settles it.
5. **Summary 3, section 2 "older table".** "The probe's 'lanes 64-128' comes from GameNative's Turnip Gen8 V30, built from whitebelyash/mesa-tu8. That branch switches 128-wide waves on for A8xx on purpose (commit 'freedreno/common: update a8xx family configs', 15 April 2026, per Banners-Turnip), and still does on 3 December 2026. Upstream Mesa keeps it off: current upstream Turnip reports 64 to 64 [doc]."
6. **Section 2 lead and section 9 risk.** "Banners-Turnip reports that with 128-wide waves on, all 660 subgroup and reconvergence compute tests it ran failed on an Adreno 830. With Mesa's setting 629 passed, Qualcomm's driver passed all, and speed was the same within ±1.5 % in 10 DriverLab scenes [report, not reproduced here]. So the wrong results have been measured by a third party; they are not only a risk."
7. **Recommendation 3 and section 9 (V38).** "Turnip Gen8 V38 is built from whitebelyash/mesa-unified `turnip/gen8`, which also switches 128-wide waves on (read 3 December 2026), so V38 will most likely also print 'lanes 64-128' [inferred]. Look instead for 'lanes 64-64' from a build of upstream Mesa (Banners-Turnip, or StevenMXZ R3/v40 unless its patches restore the switch), or keep V30 and add `FD_DEV_FEATURES=supports_double_threadsize=0` [inferred, untested]."
8. **C48.** "By default Turnip chooses tiled or direct rendering by its memory-traffic estimate, except for DXVK and VKD3D-Proton. For those two, both upstream Mesa and mesa-tu8 set the autotune algorithm to `prefer_sysmem`, which renders every pass directly: 'DX games almost always tend to prefer SYSMEM over GMEM' [doc]. In upstream Turnip the environment variable `TU_AUTOTUNE_ALGO` is read before that setting [doc]; whether V30 reads it the same way was not checked."
9. **Section 9 and recommendation 4 (refuted).** "For GTA V, and any DXVK or VKD3D-Proton game on Turnip, Table 4's tile counts do not apply by default: every pass is rendered directly in system memory. A smaller render size still costs less, but by pixel count, not by tiles. Table 4 holds for native Vulkan programs on Turnip (Dolphin, or Banana Native when it runs on Turnip), and for DirectX games only if `TU_AUTOTUNE_ALGO` is changed (untested)."
10. **C55, Summary 6.** "Linux gives the GPU a system-cache slice with a fixed maximum of 5,632 KB (5.5 MiB), plus 512 KB for its page-table walker. No cache ways are reserved for it: the slice uses shared ('bonus') ways that no other client has reserved [doc]. Whether the Fold 7's kernel turns the slice on was not read." *Corrected 3 Dec 2026 (further finding 12; chain D11.48):* Samsung's Galaxy S25 and S25+ kernels, whose tree also holds the Fold 7's folders, take both slices at probe (GPU slice 9 of 5,632 KB; walker slice 11 of 512 KB) and turn them on at every GPU start, in `adreno_probe_llcc` and `gen8_start` [doc]. The Fold 7's own kernel is unread.
11. **Section 5 and Summary 8, "39 bits".** "VKD3D-Proton reports 40 address bits as a constant. KGSL places ordinary 64-bit GPU allocations in a 256 GiB window from `0x4000000000` to `0x8000000000`, which ends at 2^39, and reports a 48-bit device [doc]. So: 'the kernel's GPU address window ends at 2^39'. There is no single 'real' bit count."
12. **C30 (not confirmed).** "The FP32 figures of HMC-Tech (3.38 TFLOPS) and CPU-Monkey (1.79 TFLOPS at 1.10 GHz) could not be opened: CPU-Monkey refuses automated readers, and HMC-Tech appeared only in a search snippet [lead]."

## Further findings the researcher missed

1. **A switch that turns 128-wide waves off without changing driver.**
   - Mesa's device table says "Props could be modified with env var: FD_DEV_FEATURES=%feature_name%=%value%:..." (example `FD_DEV_FEATURES=has_fs_tex_prefetch=0:max_sets=4`). The same comment is in Mesa main and in mesa-tu8.
   - The generated parser sets `info->props.<name>` for every template property, and `supports_double_threadsize` is one.
   - mesa-tu8's Turnip takes its table from `fd_dev_info(&device->dev_id)`, which calls `fd_dev_info_apply_dbg_options(&modified)`, then sets `device->info = &device->dev_info;` (mesa-tu8 tu_device.cc and freedreno_dev_info.c, read 3 Dec 2026).
   - So `FD_DEV_FEATURES=supports_double_threadsize=0` should make V30 report 64–64 [inferred, untested]. Whether the shader compiler reads the same overridden copy was not checked; the probe line shows only what Vulkan reports.
   - **Danger:** a misspelt feature name makes Mesa log "Invalid feature ... in FD_DEV_FEATURES" and call `exit(1)`, so the game would close at start.
2. **No shader model is lost with 64-only waves.**
   - VKD3D-Proton: "If minSize == maxSize, we are trivially guaranteed the desired wave size anyways".
   - Its check `d3d12_device_supports_required_subgroup_size_for_stage` returns true when the two are equal.
   - So a wave-64 Turnip keeps shader model 6.6 [doc].
3. **Turnip forces direct rendering for every DirectX translator, in both upstream Mesa and mesa-tu8.** See C48. For an A/B on a Turnip built from current Mesa, the knob is the environment variable `TU_AUTOTUNE_ALGO`: `bandwidth` or `prefer_gmem` (parsed in tu_autotune.cc) [doc; untested on the phone]. Mesa's own comment expects SYSMEM to win for DirectX games.
4. **Concurrent binning is off by default in Turnip.** "the CB is disabled by default because it regresses performance on desktop games". No driconf entry turns it on. This answers the note's gap and its open question 7 for upstream Turnip; V30 was not checked.
5. **KGSL reports a 48-bit GPU** (`KGSL_PROP_DEVICE_BITNESS`: `adreno_support_64bit(adreno_dev) ? 48 : 32`).
6. **The probe's adapter line was rewritten between Turnip and DirectX.** *Corrected 3 Dec 2026 ([translation check](translation-layers.verify.md), translation-layers-12):* not for the name: Turnip Gen8 appends its empty version as " ()", which is exactly the probe's "Adreno (TM) 830 ()". The device ID 0x0001 stays unexplained.
   - Turnip's own name for the GPU is "Adreno (TM) 830" (mesa-tu8) or "Turnip Adreno (TM) 830" (Mesa main), never "Adreno (TM) 830 ()".
   - DXVK copies the 32-bit Vulkan ID.
   - So neither the name nor "device 0x0001" in the probe comes straight from the driver. A plain Vulkan read of the device ID on the phone is the way to learn the chip ID.
7. **The ray-tracing fuse can be read from Turnip's device name.**
   - When the fuse turns ray tracing off, Turnip appends " (raytracing disabled)" to its Vulkan device name: `const char *rt_suffix = raytracing_disabled ? " (raytracing disabled)" : "";`. This is in both Mesa main and mesa-tu8.
   - Any app that prints Turnip's GPU name (vulkaninfo, a Dolphin or Banana Native log on Turnip) shows the fuse state.
   - The probe's name passed through another layer, so it says nothing either way. *Corrected 3 Dec 2026 ([translation check](translation-layers.verify.md), translation-layers-12):* the name is Turnip Gen8's own, so its missing suffix weakly suggests the fuse leaves ray tracing on, if V30 has the suffix code ([the report](../../README.md), section 2). *Corrected 3 Dec 2026 ([custom-drivers check](custom-drivers.verify.md), "Added 3 Dec 2026", item 15; chain D12.73):* V30 has it: at mesa-tu8 `d185f62a24`, `tu_device.cc` offers the A830's ray queries only with the fuse on and adds " (raytracing disabled)" to the name when it is off or the query fails [doc]. So the fuse most likely reads on [inferred]; a direct read is still to come.
8. **Table 4 most likely holds for V30's GMEM mode too.**
   - mesa-tu8's A830 entry lacks `gmem_size` and `a8xx_vpc_cache_lg`, but its `a8xx_gen1` carries the same carve-outs: `gmem_vpc_attr_buf_size = 49152`, `gmem_vpc_pos_buf_size = 24576`, `gmem_vpc_bv_pos_buf_size = 32768`, colour `16 * 1024`, depth `256 * 1024`.
   - With KGSL's 12 MiB the tile budget is the same 10,032 KiB [inferred; where V30 takes its GMEM size from was not read].
9. **Why Mesa main lands on 64.** `a7xx_base` sets `supports_double_threadsize = True`, and the A830 gets `False` only because `a8xx_base` comes later in its template list and later templates overwrite earlier ones. A fork that edits `a8xx_base`'s line, as the gen8 branches did, silently gives the A830 128-wide waves.
10. **Both 840 entries carry `ADRENO_GMU_BASED_DCVS`,** `gen8_2_1` as well as `gen8_2_0`. This is minor; the note names only `gen8_2_0` in C34.
11. **Matching a plain `0x44050000`.**
    - Mesa main's A830 entry lists the plain KGSL ID `0x44050001` and the wildcard-style `0xffff44050000` and `0xffff44050001`, but no plain `0x44050000`; mesa-tu8 lists `0xffff44050000` and `0x44050001`.
    - How a kernel that reports `0x44050000`, as Samsung's device tree suggests, matches these entries was not read. *Corrected 3 Dec 2026 (further finding 12):* Samsung's revision-2 set-up, which the phone's clock steps fit, reports the plain `0x44050001` that Mesa lists; only a revision-1 kernel would report `0x44050000`.
    - V30 did find an entry on the phone (it named the GPU), so whichever ID the Fold 7 reports is matched there [inferred].
12. **Added 3 Dec 2026 (desk read O10.9; chain D11.46 and D11.48): the two chip revisions in Samsung's tree, and the cache slices.** Read in three GitHub mirrors of Samsung's shared SM8750 tree, which also holds the Fold 7's `q7q` folders: `android_kernel_samsung_pa1q` (Galaxy S25, branch ORSC, `f43746fc9b8e`, kernel 6.6.30), `-android_kernel_sm_s931b` (SM-S931B, `f51ca7b1a8da`, 6.6.77) and `android_kernel_samsung_sm8750_pa2q` (Galaxy S25+ S936NKSU5BYI3, `aa4ef59c060e`, 6.6.77).
    - `vendor/qcom/opensource/graphics-devicetree/gpu/`: the six sun GPU files are the same git blobs in all three (sun-gpu.dts `3d660679`, sun-gpu.dtsi `be457660`, sun-gpu-pwrlevels.dtsi `58b57d26`, sun-v2-gpu.dts `662cfb91`, sun-v2-gpu.dtsi `b9366d3f`, sun-v2-gpu-pwrlevels.dtsi `3f05ecd8`).
    - Revision 1: sun-gpu.dts (line 25: msm-id `0x26a` and `0x27f` with version `0x10000`) includes sun-gpu.dtsi (line 33 `qcom,adreno-gpu-gen8-0-0`, 52 `"Adreno830"`, 54 chipid `0x44050000`) and sun-gpu-pwrlevels.dtsi: node 0 (FC_AB) 12 steps from 900 to 125 MHz, node 1 (FC_UNKNOWN) 15 steps from 1,150 to 125 MHz.
    - Revision 2: sun-v2-gpu.dts (lines 19–25: version `0x20000`) includes sun-v2-gpu.dtsi, which includes sun-gpu.dtsi and overrides three properties (lines 9–13: `qcom,adreno-gpu-gen8-0-1`, `"Adreno830v2"`, chipid `0x44050001`), and sun-v2-gpu-pwrlevels.dtsi: six nodes, all ending at 160 MHz; only node 5 (lines 901–1099; FC_AC and FC_UNKNOWN; initial level 13, 222 MHz) reaches 1,200 MHz, with Table 2's 15 steps.
    - `vendor/qcom/opensource/graphics-kernel/` (adreno-gpulist.h `08c20ec2` and adreno.c `aaee28f5`, the same in all three): `gen8_0_0` (lines 2921–2961) and `gen8_0_1` (2963–3003) have the same features, `ADRENO_AQE` among them, 12 MiB of GMEM, `gen80000_aqe.fw` and `acv_perfmode_ddr_freq` 2,736 MHz. `_get_gpu_core` (adreno.c 472–503) matches the device tree's compatible and takes the chip ID from it; `adreno_get_gpu_model` (1024–1058) returns the device tree's `qcom,gpu-model` first. So corrected statement 4 holds for revision 1 only, and finding 11 settles for revision 2: its kernel reports the plain `0x44050001`.
    - The cache: `kernel_platform/msm-kernel/drivers/soc/qcom/llcc-qcom.c`, table `sun_data` (lines 434–499, the same rows at `f43746f` and `aa4ef59`): `LLCC_GPUHTW` slice 11 of 512 KB (line 449) and `LLCC_GPU` slice 9 of 5,632 KB (451), the sizes of C55. `adreno_probe_llcc` (adreno.c 1087–1122) takes both slices, and `gen8_start` turns them on at every GPU start (adreno_gen8.c 1178–1214, called at 1477–1479). `kernel_platform/msm-kernel/arch/arm64/configs/vendor/sun_perf.config` line 181: `CONFIG_QCOM_LLCC=m`.

## Sources

Every source was opened or read in this session (3 December 2026). Dates are the source's own where it shows one. The GitHub API and web pages (github.com) were refused ("GitHub access to this repository is not enabled for this session"); raw.githubusercontent.com worked. Downloads were kept outside the repository. The tile re-derivation script is [`../../tools/a830_tiles.py`](../../tools/a830_tiles.py).

**Repository** (read 3 Dec 2026):
- `research/adreno-830/notes/silicon-architecture.md` (the note checked)
- `research/adreno-830/notes/custom-drivers.md` (lines 13, 26, 39, 89, 125, 198)
- `kit/wine/results/2026-12-02-d3d12-probe-1.txt` (the Fold 7, 2 Dec 2026 15:38) and `kit/wine/tools/d3d12probe/f7d3d12probe.c` (line 448)
- `research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md` (line 65)

**Qualcomm KGSL** (qualcomm-linux/kgsl, master, read 3 Dec 2026):
- https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h
- https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.h
- https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.c
- https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.h
- https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.c
- https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8_hwsched.c
- https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/kgsl_iommu.h
- https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/include/uapi/linux/msm_kgsl.h

**Samsung SM8750 kernel** (GoRhanHee/android_kernel_samsung_sm8750_pa2q at commit 72b1dfe, read 3 Dec 2026):
- .../72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h
- .../graphics-kernel/adreno.c
- .../graphics-kernel/adreno_gen8_hwsched.c
- .../graphics-kernel/include/uapi/linux/msm_kgsl.h
- .../graphics-devicetree/gpu/sun-gpu.dtsi
- .../graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi

The full prefix is https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/

**Mainline Linux** (torvalds/linux, master, read 3 Dec 2026):
- drivers/gpu/drm/msm/adreno/a8xx_catalog.c, adreno_gpu.h, a8xx_gpu.c, a6xx_gpu.c
- drivers/soc/qcom/llcc-qcom.c, drivers/soc/qcom/ubwc_config.c

The full prefix is https://raw.githubusercontent.com/torvalds/linux/master/

**Mesa** (the GitHub mirror chaotic-cx/mesa-mirror, main, read 3 Dec 2026):
- src/freedreno/common/: freedreno_devices.py, freedreno_dev_info.py, freedreno_dev_info.h, freedreno_dev_info.c, fd6_gmem_cache.h
- src/freedreno/fdl/fd6_format_table.c
- src/freedreno/ir3/: ir3.c, ir3_compiler.c
- src/freedreno/vulkan/: tu_device.cc, tu_pass.cc, tu_util.cc, tu_knl_kgsl.cc, tu_cmd_buffer.cc, tu_autotune.cc, 00-turnip-defaults.conf, tu_drirc_gen.py

The full prefix is https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/

**whitebelyash/mesa-tu8** (master, VERSION `26.2.0-devel`, read 3 Dec 2026; the `gen8` branch gave identical files; `main`, `tu8`, `turnip/gen8` and `a8xx` gave 404; its `src/freedreno/vulkan/00-turnip-defaults.conf` gave 404):
- src/freedreno/common/: freedreno_devices.py, freedreno_dev_info.py, freedreno_dev_info.c
- src/freedreno/vulkan/tu_device.cc
- src/util/00-mesa-defaults.conf

The full prefix is https://raw.githubusercontent.com/whitebelyash/mesa-tu8/master/

**whitebelyash/mesa-unified** (`turnip/gen8`, VERSION `26.3.0-devel`, read 3 Dec 2026):
- https://raw.githubusercontent.com/whitebelyash/mesa-unified/turnip/gen8/src/freedreno/common/freedreno_devices.py

**vkd3d-proton** (master, read 3 Dec 2026):
- https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/libs/vkd3d/device.c

**DXVK** (master, read 3 Dec 2026):
- https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxgi/dxgi_adapter.cpp
- https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxvk/dxvk_adapter.cpp
- https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxvk/dxvk_adapter.h

**Banners-Turnip** (third party, untrusted):
- https://raw.githubusercontent.com/The412Banner/Banners-Turnip/A8xx/docs/A8XX_DOUBLE_THREADSIZE.md (branch A8xx, commit `c659d6a` of 5 Nov 2026, read 5 Dec 2026)
- https://raw.githubusercontent.com/The412Banner/Banners-Turnip/A8xx/patches/a8xx_no_double_threadsize.py (branch A8xx, read 3 Dec 2026; the finding inside is dated 2026-11-05)
- https://github.com/The412Banner/Banners-Turnip/releases, read with the research fetch tool: newest release v27.0.0-20261202, read 3 Dec 2026

**Qualcomm:**
- "Adreno GPU on Mobile: Best Practices" 80-78185-2, "Last Published: Sep 22, 2026":
  - https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md
  - https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/spec_sheets.md
- https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf (©2024)
- https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf (Rev B, undated)

**Press and aggregators:**
- https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html: published 26 Oct 2024, modified 29 May 2025
- https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_830: 403 to automated readers; not retried
- HMC-Tech and Geektopia: search snippets only, dates unknown

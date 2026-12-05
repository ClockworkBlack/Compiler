# Adreno 830: silicon and microarchitecture, for the Galaxy Z Fold 7

Research notes, written 3 December 2026. Sources were read on 2–3 December 2026. The GPU is in the Fold 7's Snapdragon 8 Elite for Galaxy (SM-F966U1, Android 16, Qualcomm driver 512.800.39, `0x80320027`).

Each hardware fact is tied to the three ways the phone uses it:
- Windows games through Wine with DXVK or VKD3D-Proton (GameNative);
- Switch 2 recompiles on a native Vulkan runner (Banana Native);
- GameCube games in Dolphin.

**How to read the grades:**
- **measured-fold7:** from this phone's own logs.
- **measured-fold7-other:** measured on another Galaxy Z Fold 7, named.
- **measured-same-soc:** measured on another SM8750 phone that is not a Fold 7.
- **measured-other-device:** measured on some other device.
- **read-in-source-or-docs:** read in driver source code or official documentation.
- **vendor-statement:** Qualcomm marketing or a product brief.
- **community-report:** press, aggregators, third-party patches.
- **inferred:** worked out here; the working is shown.
- **unverified-lead:** seen but not checked.

**Authority:** source code beats official documentation, documentation beats marketing slides, and slides beat press and aggregators.

**Commit dates are unknown.** The GitHub API was blocked for this session, so the code sources are dated "read 3 Dec 2026" (the branch tip on that day).

## Summary

1. **It is the Adreno 830 in every driver.**
   - Qualcomm's kernel driver (KGSL), mainline Linux and Mesa all name chip ID `0x44050001` the Adreno 830. KGSL calls it entry `gen8_0`, Linux "a830 family", Mesa `A8XX` "gen1".
   - Only Qualcomm's product briefs stopped printing the number.
   - The Fold 7 has the for-Galaxy part, SM8750-AC. Its GPU clock table tops out at **1,200 MHz** in 15 steps, which matches the phone's own logs. The standard 8 Elite tops out at 1,100 MHz.
2. **12 MiB of on-chip tile memory (GMEM), four times the Adreno 750's 3 MiB.**
   - Turnip keeps 10,032 KiB of it for tiles (inferred from Mesa's tables).
   - A plain frame (colour plus depth, 8 bytes per pixel) fits **1 tile at 1280×720, 2 at 1920×1080 and 4 at the inner screen (2184×1968)**.
   - MSAA 4x at the inner screen needs 15 tiles.
3. **Waves (the GPU's thread groups) are 64 wide, and only 64.**
   - Mesa: "Dual-wave dispatch replaces THREAD128" on A8xx, and current Turnip reports subgroup sizes 64 to 64.
   - The DirectX 12 probe's "lanes 64-128" came from GameNative's Turnip Gen8 V30, which carries an older table. Plan DirectX wave operations for 64.
4. **BCn, the DirectX texture compression, is in the hardware.**
   - Turnip exposes it natively.
   - The probe container still had the wrapper's BCn emulation set (`WRAPPER_EMULATE_BCN=3`).
   - Worth an A/B test with emulation off whenever the driver is Turnip.
5. **The AQE is real and switched on.**
   - The AQE is two helper cores in the command processor: AQE0 serves the binning pipe, AQE1 low-priority compute.
   - Qualcomm's and Samsung's kernel sources enable it on the 830. While that flag is set, the GPU's first boot fails without the AQE firmware.
   - The only native mesh-shader path that uses it is a third-party Turnip patch, tested on the 840 and X2-90, never on an 830.
6. **Memory:**
   - Four DRAM channels. The GPU's highest DRAM request is 4,761 MHz, about **76 GB/s** (inferred).
   - Below 1,050 MHz the GPU asks for less: about 68 GB/s by default from 967 MHz, 51 GB/s at 734 MHz, and at most 51 GB/s from 660 MHz down (Table 3).
   - Compression is UBWC 5.0, not 6.
   - A 5.5 MiB slice of the chip's system cache is reserved for the GPU.
7. **No primary source pins raw compute.**
   - The common 1,536-ALU figure gives **3.69 TFLOPS FP32 at 1.2 GHz** (inferred).
   - Qualcomm says 16-bit maths can be twice as fast in fragment shaders.
   - Texture and pixel rates are not public.
   - A vkpeak or clpeak run on a cool phone would settle all three.
8. **Three probe lines describe the software, not the chip:**
   - "GPU addresses 40 bits": VKD3D-Proton hard-codes 40, while KGSL's GPU addresses end at 2^39.
   - "tile-based no": VKD3D-Proton hard-codes FALSE.
   - "lanes 64-128": a driver table (item 3).
9. **What the Adreno 840 adds, and the 830 cannot get from a driver update:**
   - 18 MB of tile memory;
   - a third more registers per shader core;
   - clock control in the GPU's own power controller (GMU);
   - UBWC mode 6;
   - mesh shading in Qualcomm's driver.

   Tile Memory Heap (`VK_QCOM_tile_memory_heap`) is a driver feature. It reached the 830 in Qualcomm driver 891.14, not in the Fold 7's 512.800.39.
10. **The ray-tracing hardware is one instruction (`ray_intersection`).**
    - It has been present since the 750 and can be switched off by a fuse.
    - On the tested driver, the probe saw no DirectX ray tracing (tier 0.0) and no mesh shaders (tier 0).

## Claims table

Short source names; full links and dates are in "Sources".

| id | statement | value | grade | source | source date | device | conditions |
|---|---|---|---|---|---|---|---|
| C01 | Chip ID and model of KGSL entry `gen8_0_1` | `0x44050001`, "Adreno830" | read-in-source-or-docs | [KGSL adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h) | read 3 Dec 2026 | SM8750 | Qualcomm master; `gen8_0_0` has the same features, GMEM and firmware, with no chip ID or model string |
| C02 | Mainline Linux family of chip `0x44050001` | `ADRENO_8XX_GEN1`, "a830 family" | read-in-source-or-docs | [Linux a8xx_catalog.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_catalog.c), [adreno_gpu.h](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/adreno_gpu.h) | read 3 Dec 2026 | SM8750 | desktop Linux driver; not the Fold 7's |
| C03 | Mesa entry for the 830 | "Adreno (TM) 830" for `0x44050001`; also "Adreno (TM) 831" for `0x44050100` | read-in-source-or-docs | [Mesa freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py) | read 3 Dec 2026 | — | Turnip and freedreno |
| C04 | Samsung's SM8750 device tree | `compatible = "qcom,adreno-gpu-gen8-0-0"`, `qcom,gpu-model = "Adreno830"`, `qcom,chipid = <0x44050000>` | read-in-source-or-docs | [Samsung sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi) | 20 Sep 2026 | SM8750, Galaxy S25+ tree | KGSL matches the compatible string first, then takes this chip ID. *Corrected 3 Dec 2026 ([check](verification/silicon-architecture.verify.md), further finding 12; chain D11.46, D10.50):* that is chip revision 1's file (version `0x10000`). Samsung's tree also has revision 2: sun-v2-gpu.dts (lines 19–25, msm-id `0x26a` and `0x27f` with `0x20000`) includes sun-v2-gpu.dtsi, whose lines 9–13 read `qcom,adreno-gpu-gen8-0-1`, `"Adreno830v2"`, `0x44050001`. These files are the same in three Galaxy S25 and S25+ releases (`f43746fc`, `f51ca7b1`, `aa4ef59`). Samsung's KGSL list matches both 830 entries by compatible string, with no chip ID or model string (adreno-gpulist.h at `aa4ef59`, lines 2921–2925 and 2963–2967), so the model and chip ID come from the device tree |
| C05 | The Fold 7's DirectX adapter | "Adreno (TM) 830", vendor `0x5143`, device `0x0001` | measured-fold7 | [probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt) | 2 Dec 2026 | Fold 7 | GameNative: Graphics Driver Wrapper with Turnip Gen8 V30, VKD3D 3.1 ([ENHANCED.md](../../../kit/wine/ENHANCED.md) step 4) |
| C06 | Qualcomm's brief gives the GPU no number | "Qualcomm® Adreno™ GPU" | vendor-statement | [8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf) | ©2024 | SM8750-AB | — |
| C07 | GPU part numbers dropped | "Qualcomm no longer officially assigns part numbers for its GPUs" | community-report | [Android Authority](https://www.androidauthority.com/snapdragon-8-gen-5-vs-8-elite-gen-5-3618967/) | 26 Nov 2025 | — | press |
| C08 | The for-Galaxy part and its GPU clock | SM8750-AC; "a 100 MHz boost to 1,200 MHz", "up to 9% faster" | community-report | [Notebookcheck news](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-for-Galaxy-falls-short-in-early-CPU-and-GPU-benchmarks.951471.0.html) | 23 Jan 2025, modified 5 Oct 2026 | SM8750-AC | press, from Qualcomm and Samsung details |
| C09 | GPU table for SKU code `FC_AC` | 15 steps: 1,200 down to 160 MHz | read-in-source-or-docs | [Samsung sun-v2-gpu-pwrlevels.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi) | 20 Sep 2026 | SM8750 | node `qcom,gpu-pwrlevels-5` |
| C10 | GPU table for SKU codes `FC_AA` and `FC_AB` | top 1,100 MHz, 14 steps | read-in-source-or-docs | same file | 20 Sep 2026 | SM8750 (standard parts, inferred) | node `qcom,gpu-pwrlevels-3` |
| C11 | The Fold 7's own GPU steps | 15 steps, top 1,200 MHz | measured-fold7 | [STATE.md](../../STATE.md), [W5](../../12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md) | 1–2 Dec 2026 | Fold 7 | phone logs |
| C12 | Manufacturing process | "3nm Process Technology" | vendor-statement | [8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf) | ©2024 | SM8750 | — |
| C13 | Foundry node | TSMC N3E | measured-other-device | [TechInsights](https://www.techinsights.com/ja/node/59746) | unknown | an SM8750 sample | only the page title was readable |
| C14 | Physical GPU slices | 3 | read-in-source-or-docs | [KGSL adreno_gen8.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.h), Linux `max_slices`, Mesa `num_slices` | read 3 Dec 2026 | SM8750 | fixed on the 830; fused on the 840 |
| C15 | Each slice has its own memory | "dedicated memory for each slice" | vendor-statement | [8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf) | ©2024 | SM8750 | — |
| C16 | Colour and depth units (CCUs) | 6 | read-in-source-or-docs | [Mesa freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py) | read 3 Dec 2026 | A830 | — |
| C17 | Shader processors (SPs) | 6 (Mesa's rule: SPs = CCUs) | read-in-source-or-docs | [freedreno_dev_info.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.py), [freedreno_dev_info.h](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.h) | read 3 Dec 2026 | A830 | Mesa: "seems to always match" |
| C18 | Wave width | 64 lanes, launched in pairs, no 128-wide mode | read-in-source-or-docs | Mesa `a8xx_base`, `freedreno_dev_info.h` | read 3 Dec 2026 | A8xx | — |
| C19 | Subgroup sizes current Turnip reports | min 64, max 64 | read-in-source-or-docs | [tu_device.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_device.cc) | read 3 Dec 2026 | A8xx | Mesa main; code reading, not a device run |
| C20 | Wave lane counts the probe saw | 64–128 | measured-fold7 | [probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt) | 2 Dec 2026 | Fold 7 | Turnip Gen8 V30 under GameNative's wrapper |
| C21 | Where VKD3D-Proton gets the lane counts | Vulkan `minSubgroupSize` and `maxSubgroupSize` | read-in-source-or-docs | [vkd3d-proton device.c](https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/libs/vkd3d/device.c) | read 3 Dec 2026 | — | — |
| C22 | Register file size in Mesa's occupancy model | `reg_size_vec4` 96 (A830), 128 (A840) | read-in-source-or-docs | Mesa `a8xx_gen1`, `a8xx_gen2` | read 3 Dec 2026 | A830, A840 | — |
| C23 | Register file per SP | about 192 KiB; 1,152 KiB for all 6 SPs | inferred | 96 × 16 B × 64 lanes × 2 waves per pair | — | A830 | Mesa's model, not a die figure |
| C24 | Waves per SP, upper limit | 16 | read-in-source-or-docs | [freedreno_dev_info.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.py) | read 3 Dec 2026 | Mesa default | the A830 entry does not override it |
| C25 | Waves per SP at 48, 32 and 24 vec4 registers per thread | 4, 6 and 8 | inferred | [ir3.c](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/ir3/ir3.c) formula | — | A830 | — |
| C26 | Shared memory per compute workgroup | 32 KiB | read-in-source-or-docs | Mesa `cs_shared_mem_size` | read 3 Dec 2026 | A830 | — |
| C27 | Instruction cache size | 127 × 128 B in Mesa ("Blob limits it to 128 but we hang with 128") | read-in-source-or-docs | Mesa `a7xx_base` | read 3 Dec 2026 | A7xx base, inherited by A830 | — |
| C28 | 16-bit against 32-bit maths in fragment shaders | up to 2× the performance | vendor-statement | [Qualcomm best practices](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md) | 22 Sep 2026 | all Adreno | — |
| C29 | ALU count | 1,536 ("Pipelines 1536 - unified") | community-report | [Notebookcheck Adreno 830](https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html) | 26 Oct 2024, modified 29 May 2025 | SM8750 at 1.1 GHz | aggregator; no primary source found |
| C30 | Published FP32 figures disagree | 3.38 TFLOPS (HMC-Tech); 1.79 TFLOPS at 1.10 GHz (CPU-Monkey) | unverified-lead | [HMC-Tech](https://hmc-tech.com/gpus/qualcomm-adreno-830-vs-qualcomm-adreno-530), [CPU-Monkey](https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_830) | unknown | standard part | conflict |
| C31 | Peak FP32 at 1.2 GHz | 3.69 TFLOPS | inferred | 1,536 × 2 FLOP × 1.2 GHz | — | Fold 7 | only if C29 holds; a peak, not a sustained rate |
| C32 | The X1-85 sibling | "up to 4.6 TFLOPs" (Qualcomm); 1,536 ALUs up to 1.5 GHz (Notebookcheck) | vendor-statement / community-report | [Qualcomm X Elite brief copy](https://connection.com/media/ad1fdbdo/snapdragon-x-elite-product-brief.pdf), [Notebookcheck X1-85](https://www.notebookcheck.net/Qualcomm-Adreno-X1-85-4-6-TFLOPS-GPU-Benchmarks-and-Specs.850228.0.html) | unknown | X1E-84-100 | search snippets only |
| C33 | KGSL features of `gen8_0_0` and `gen8_0_1` | APRIV, IOCOHERENT, CONTENT_PROTECTION, LPAC, AQE, GMU_WARMBOOT, L3_VOTE, BCL, IFPC, HW_FENCE, PREEMPTION, ACD, CLX, GMU_THERMAL_MITIGATION, GMU_AB | read-in-source-or-docs | [KGSL adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h); [Samsung adreno-gpulist.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h) | read 3 Dec 2026; 20 Sep 2026 | SM8750 | the same in both entries; Samsung's lists are the same without GMU_AB |
| C34 | Clock control in the GMU (the GPU's power controller) | absent on the 830; present on the 840 (`gen8_2_0`) | read-in-source-or-docs | KGSL adreno-gpulist.h | read 3 Dec 2026 | A830, A840 | — |
| C35 | Command-processor pipes | BR, BV, LPAC, AQE0, AQE1, DDE_BR, DDE_BV | read-in-source-or-docs | [KGSL adreno.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.h) | read 3 Dec 2026 | gen8 | — |
| C36 | What the two AQEs serve | AQE0 "(BV coprocessor)", AQE1 "(LPAC coprocessor)" | read-in-source-or-docs | [KGSL adreno_gen8_hwsched.c](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8_hwsched.c) | read 3 Dec 2026 | gen8 | AQE1 is programmed only when LPAC is enabled |
| C37 | AQE firmware at first boot | first boot returns an error if the AQE firmware cannot be read, while the AQE flag is set | read-in-source-or-docs | KGSL adreno_gen8_hwsched.c | read 3 Dec 2026 | gen8 | — |
| C38 | Query that tells user space whether the AQE is on | `KGSL_PROP_IS_AQE_ENABLED` = `0x30` | read-in-source-or-docs | [KGSL msm_kgsl.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/include/uapi/linux/msm_kgsl.h), [Samsung msm_kgsl.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/include/uapi/linux/msm_kgsl.h) | read 3 Dec 2026; 20 Sep 2026 | SM8750 | not yet read on the Fold 7 |
| C39 | AQE and native mesh shading in a third-party Turnip patch | "KGSL always loads the AQE on A8XX"; the native mesh path only with the AQE | community-report | [airidosas252 patch 0009](https://raw.githubusercontent.com/airidosas252/turnip-patches/main/patches/mesh_shader/0009-tu-Use-the-native-mesh-path-only-when-the-kernel-ena.patch) | 25 Oct 2026 | X2-90, 840 | never tested on an 830 |
| C40 | AQE needs preemption in Linux | "AQE uses preemption context record as scratch pad" | read-in-source-or-docs | [Linux a6xx_gpu.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a6xx_gpu.c) | read 3 Dec 2026 | — | desktop Linux |
| C41 | Preemption context record | 13,536 KiB (830); 4,208 KiB (750); 19,708 KiB (840) | read-in-source-or-docs | KGSL adreno-gpulist.h | read 3 Dec 2026 | — | — |
| C42 | Tile memory (GMEM) | 12 MiB | read-in-source-or-docs | KGSL, Linux, Mesa, Samsung tree | read 3 Dec 2026 | A830 | — |
| C43 | Notebookcheck's description of GMEM | "All slices can jointly access 12 MB L2 cache" | community-report | [Notebookcheck Adreno 830](https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html) | modified 29 May 2025 | — | the 12 MB is GMEM, not an L2 cache |
| C44 | GMEM left for tiles under Turnip | 10,032 KiB (10,272,768 B) | inferred | Mesa `a8xx_gen1` and `a8xx_vpc_cache_lg` values, [fd6_gmem_cache.h](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/fd6_gmem_cache.h) | read 3 Dec 2026 | A830 | GMEM mode |
| C45 | Tile alignment, largest tile, visibility pipes | 96×32 px; 16,416×16,384 px; 32 pipes | read-in-source-or-docs | Mesa freedreno_devices.py | read 3 Dec 2026 | A830 | the A750's largest tile is 2,016×2,032 px |
| C46 | Pixels per tile at 8 B per pixel | 1,284,096 | inferred | a script mirroring [tu_pass.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_pass.cc) and [tu_util.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_util.cc) | — | A830 | Turnip only; Qualcomm's driver may tile differently |
| C47 | Turnip and the binning pass | no binning pass when a frame has 2 tiles or fewer | read-in-source-or-docs | tu_util.cc (`binning_useful = … > 2`) | read 3 Dec 2026 | — | — |
| C48 | How Turnip chooses tiled or direct rendering by default | an estimate of memory traffic; direct when its estimate ≤ 1.1 × the tiled load and store traffic + 0.1 × the draws' traffic | read-in-source-or-docs | [tu_autotune.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_autotune.cc) | read 3 Dec 2026 | — | `DEFAULT = BANDWIDTH` |
| C49 | FlexRender in Qualcomm's driver | chooses between binned and direct "mid-frame" | vendor-statement | [Qualcomm best practices](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md) | 22 Sep 2026 | all Adreno | Qualcomm's driver |
| C50 | Concurrent binning | since A7x; "No additional steps are required to activate concurrent binning" | vendor-statement | [Qualcomm overview](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/overview.md), best practices | 22 Sep 2026 | A7x and later | Qualcomm's driver |
| C51 | Concurrent binning in Turnip | behind the driconf option `allow_concurrent_binning`; turned off for a render pass when LRZ (low-resolution depth) fast clear is unavailable | read-in-source-or-docs | [tu_cmd_buffer.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_cmd_buffer.cc), tu_device.cc | read 3 Dec 2026 | A7xx and later | default value not read |
| C52 | LRZ (low-resolution depth) in direct mode | "much less performance benefit than with binned rendering" | vendor-statement | Qualcomm best practices | 22 Sep 2026 | all Adreno | — |
| C53 | UBWC (bandwidth compression) version | 5.0 on SM8750, 4.0 on SM8650 and X1E80100; KGSL mode 5 (830), 6 (840) | read-in-source-or-docs | [Linux ubwc_config.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/ubwc_config.c), KGSL adreno-gpulist.h | read 3 Dec 2026 | — | — |
| C54 | What switches UBWC off | compute shaders, LINEAR tiling, CPU readback, fragment shading rate, fragment density map, aliased, mutable-format and sparse images | vendor-statement | Qualcomm best practices | 22 Sep 2026 | all Adreno | Qualcomm's driver; Turnip's rules not read |
| C55 | System-cache slices for the GPU | 5,632 KB, plus 512 KB for its page-table walker | read-in-source-or-docs | [Linux llcc-qcom.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/llcc-qcom.c) `sm8750_data` | read 3 Dec 2026 | SM8750 | fixed size |
| C56 | DRAM channels; the GPU's highest DRAM request | 4 channels; 4,761 MHz | read-in-source-or-docs | KGSL adreno-gpulist.h; [Samsung sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi) | read 3 Dec 2026; 20 Sep 2026 | SM8750 | — |
| C57 | DRAM bandwidth at the GPU's highest request | about 76.2 GB/s | inferred | 4,761 MHz × 4 B × 4 channels | — | SM8750 | peak; other users share it |
| C58 | Qualcomm's memory specification | "dual-channel LP-DDR5x memory, up to 5.3GHz", "Up to 24 GB" | vendor-statement | [8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf), [SM8750-3-AB brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-SM8750-3-AB-Product-Brief.pdf) | ©2024 | SM8750 | the Fold 7's own memory speed is unknown |
| C59 | GPU address window in KGSL | `0x4000000000`–`0x8000000000` (ends at 2^39) | read-in-source-or-docs | [KGSL kgsl_iommu.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/kgsl_iommu.h) | read 3 Dec 2026 | — | 64-bit processes |
| C60 | GPU address bits VKD3D-Proton reports | 40, hard-coded ("`/* XXX */`") | read-in-source-or-docs | vkd3d-proton device.c | read 3 Dec 2026 | — | — |
| C61 | Tile-based rendering as VKD3D-Proton reports it | `TileBasedRenderer = FALSE`, hard-coded | read-in-source-or-docs | vkd3d-proton device.c | read 3 Dec 2026 | — | — |
| C62 | Sparse (tiled) resources | Turnip offers them when KGSL supports "virtual" buffers; the Fold 7 probe: tiled resources tier 2, tiled texture ok | read-in-source-or-docs / measured-fold7 | [tu_knl_kgsl.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_knl_kgsl.cc), [probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt) | read 3 Dec 2026; 2 Dec 2026 | Fold 7 | — |
| C63 | Compressed texture formats in the hardware | BCn (DXT1/3/5, BPTC including float, RGTC1/2), ETC2, ASTC LDR and HDR; Turnip exposes BC on all but the A702 | read-in-source-or-docs | [fd6_format_table.c](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/fdl/fd6_format_table.c), tu_device.cc | read 3 Dec 2026 | A6xx and later | — |
| C64 | Qualcomm on texture formats | "Adreno GPUs support both HDR and LDR profiles for ASTC"; "BC - Block Compression (for DirectX)" | vendor-statement | Qualcomm overview | 22 Sep 2026 | all Adreno | — |
| C65 | Ray-tracing hardware | the `ray_intersection` instruction (A750 and A830), which a software fuse can turn off; Turnip then exposes acceleration structures and ray queries | read-in-source-or-docs | Mesa `a7xx_gen3`, freedreno_dev_info.h, tu_device.cc | read 3 Dec 2026 | A750, A830 | — |
| C66 | Qualcomm's ray-tracing guidance for A8x | ray-query subgroup size 64; 32 acceleration-structure builds per call; a 128-bit BVH texture format | vendor-statement | [Qualcomm spec sheets](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/spec_sheets.md) | 22 Sep 2026 | A8x | — |
| C67 | DirectX 12 features the Fold 7 reported | ray tracing tier 0.0, mesh tier 0, variable rate shading tier 2, conservative rasterization tier 2, no rasterizer-ordered views, no barycentrics, shader model 6.6 | measured-fold7 | [probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt) | 2 Dec 2026 | Fold 7 | Turnip Gen8 V30 |
| C68 | Adreno 840 (8 Elite Gen 5) | "18 MB of dedicated memory", "Support for Mesh Shading", "Tile Memory Heap", "23% increase in overall performance and a 20% reduction in power consumption" | vendor-statement | [Gen 5 brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf) | Rev B, date not shown | SM8850 | — |
| C69 | Adreno 840 clock | "1.20GHz, up 100MHz from the Adreno 830" | community-report | [TweakTown](https://www.tweaktown.com/news/107876/qualcomm-intros-snapdragon-8-elite-gen-5-up-to-4-6hz-boost-dubbed-fastest-mobile-cpu/index.html) | about 25 Sep 2025 | SM8850 | compared with the standard 830 |
| C70 | Adreno 840 in the drivers | registers 128 (against 96); GMU clock control; UBWC mode 6; 18 MiB GMEM; a 2-slice version with 12 MiB and 4 CCUs | read-in-source-or-docs | Mesa freedreno_devices.py, KGSL adreno-gpulist.h | read 3 Dec 2026 | A840 | — |
| C71 | Tile-memory extensions on the 830 | `VK_QCOM_tile_memory_heap` and `VK_QCOM_tile_shading` appear only with Qualcomm driver 891.14 | community-report | [W12](../../12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md) (fauxvkdb comparison) | read 2 Dec 2026 | A830, other phones | not in the Fold 7's 512.800.39 |
| C72 | Gain from Tile Memory Heap | "over 29% bandwidth reduction" | vendor-statement | Qualcomm spec sheets | 22 Sep 2026 | A8x | a deferred renderer |
| C73 | Adreno 750 in KGSL (`gen7_9_0`) | GMEM 3 MiB; has AQE, LPAC and DMS; no CLX or GMU thermal mitigation | read-in-source-or-docs | KGSL adreno-gpulist.h | read 3 Dec 2026 | SM8650 | — |
| C74 | Colour cache per CCU in direct mode | 64 KiB (A7xx) → 128 KiB (A830) | read-in-source-or-docs | Mesa `a7xx_base`, `a8xx_gen1` | read 3 Dec 2026 | — | Mesa's values |
| C75 | Qualcomm's generational claim | "40% Adreno GPU performance improvement and 40% greater power efficiency" | vendor-statement | [8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf) | ©2024 | SM8750 | against the previous generation |
| C76 | The for-Galaxy part in Vulkan benchmarks | "upwards of a 6% lead in Geekbench 6.3 Vulkan" | measured-same-soc | [Notebookcheck news](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-for-Galaxy-falls-short-in-early-CPU-and-GPU-benchmarks.951471.0.html) | 23 Jan 2025 | SM8750-AC (a Galaxy S25) | early results |
| C77 | GPU step versus DRAM request (for-Galaxy table) | 1,200, 1,100 and 1,050 MHz → 4,761 MHz fixed; 734 MHz → default 3,187 MHz; 660 MHz → ceiling 3,187 MHz | read-in-source-or-docs | Samsung sun-v2-gpu-pwrlevels.dtsi, sun-gpu.dtsi | 20 Sep 2026 | SM8750-AC | `qcom,bus-freq`, `bus-min` and `bus-max` indexes |

## Spec and measurement tables

### Table 1. The 830 against its neighbours (from the drivers unless marked)

| | Adreno 750 (SM8650) | **Adreno 830 (SM8750, the Fold 7)** | Adreno 840 (SM8850) | Adreno X1-85 (X1E) |
|---|---|---|---|---|
| KGSL entry | `gen7_9_0` | `gen8_0_0`, `gen8_0_1` | `gen8_2_0`, `gen8_2_1` | — |
| Chip ID | `0x43051401` (Mesa) | `0x44050001` | `0x44050a01` (KGSL); `0xffff44050A31` with 3 slices (Mesa) | `0xffff43050c01` (Mesa) |
| Slices | not modelled for A7xx | 3, fixed | 3 (some parts 2; the fused count goes into the chip ID) | — |
| CCUs, which Mesa counts as SPs | 6 | 6 | 6 (4 in the 2-slice part) | 6 |
| GMEM | 3 MiB | **12 MiB** | 18 MiB ("18 MB of dedicated memory", Qualcomm) | 3 MiB |
| Wave width | 64 or 128 | **64 only (paired)** | 64 only | 64 or 128 |
| `reg_size_vec4` | 96 | 96 | 128 | 96 |
| UBWC | 4.0 | **5.0** (mode 5) | mode 6 | 4.0 |
| Largest tile | 2,016×2,032 px | 16,416×16,384 px | not read | 2,016×2,032 px |
| `ray_intersection` instruction | yes | yes | yes | not in Mesa's table for its generation |
| AQE | yes | yes | yes (`gen80200_aqe.fw`) | — |
| GMU clock control | — | no | yes | — |
| Preemption context record | 4,208 KiB | 13,536 KiB | 19,708 KiB | — |
| Top GPU clock | not researched | 1,100 MHz (standard), **1,200 MHz (for Galaxy)** | 1.2 GHz (press) | up to 1.5 GHz (Qualcomm page, top SKUs; search snippet) |

### Table 2. GPU clock tables in Samsung's SM8750 tree ([sun-v2-gpu-pwrlevels.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi), 20 Sep 2026)

| Node | Selected by | Top clock | Steps |
|---|---|---|---|
| `gpu-pwrlevels-0` | speed-bin fuse `0xbe` (190) | 900 MHz | 11 |
| `gpu-pwrlevels-1` | speed-bin fuse `0xdd` (221) | 1,050 MHz | 13 |
| `gpu-pwrlevels-2` | speed-bin fuse `0xe8` (232) | 1,100 MHz | 14 |
| `gpu-pwrlevels-3` | SKU codes `FC_AA`, `FC_AB` | 1,100 MHz | 14 |
| `gpu-pwrlevels-4` | speed-bin fuse `0xf2` (242) | 1,150 MHz | 14 |
| **`gpu-pwrlevels-5`** | SKU codes `(PCODE_UNKNOWN, FC_AC)`, `(PCODE_UNKNOWN, FC_UNKNOWN)` | **1,200 MHz** | **15** (the Fold 7's table) |

### Table 3. The for-Galaxy table: each GPU step, its DRAM request and its peak rates

For the DRAM requests, the device tree's index points into its `bus-table-ddr`:

| Index | DRAM clock |
|---|---|
| 2 | 547 MHz |
| 3 | 1,353 MHz |
| 4 | 1,555 MHz |
| 6 | 2,092 MHz |
| 7 | 2,736 MHz |
| 8 | 3,187 MHz |
| 10 | 4,224 MHz |
| 11 | 4,761 MHz |

Bandwidth = DRAM clock × 4 B × 4 channels (inferred, see question 5). FP32 assumes 1,536 lanes (C29, unverified).

| GPU step | Voltage corner | DRAM request: default / lowest / highest | Bandwidth at the default / highest request | FP32 peak if 1,536 lanes |
|---|---|---|---|---|
| 1,200 MHz | TURBO_L4 | 4,761 / 4,761 / 4,761 MHz | 76.2 / 76.2 GB/s | 3.69 TFLOPS |
| 1,100 MHz | TURBO_L3 | 4,761 / 4,761 / 4,761 MHz | 76.2 / 76.2 GB/s | 3.38 TFLOPS |
| 1,050 MHz | TURBO_L1 | 4,761 / 4,761 / 4,761 MHz | 76.2 / 76.2 GB/s | 3.23 TFLOPS |
| 967 MHz | NOM_L1 | 4,224 / 4,224 / 4,761 MHz | 67.6 / 76.2 GB/s | 2.97 TFLOPS |
| 900 MHz | NOM | 4,224 / 2,736 / 4,224 MHz | 67.6 / 67.6 GB/s | 2.76 TFLOPS |
| 832 MHz | SVS_L2 | 4,224 / 2,736 / 4,224 MHz | 67.6 / 67.6 GB/s | 2.56 TFLOPS |
| 734 MHz | SVS_L1 | 3,187 / 2,092 / 4,224 MHz | 51.0 / 67.6 GB/s | 2.25 TFLOPS |
| 660 MHz | SVS_L0 | 2,092 / 1,555 / 3,187 MHz | 33.5 / 51.0 GB/s | 2.03 TFLOPS |
| 607 MHz | SVS | 2,092 / 1,555 / 3,187 MHz | 33.5 / 51.0 GB/s | 1.86 TFLOPS |
| 525 MHz | LOW_SVS_L1 | 1,555 / 547 / 2,092 MHz | 24.9 / 33.5 GB/s | 1.61 TFLOPS |
| 443 MHz | LOW_SVS | 1,555 / 547 / 2,092 MHz | 24.9 / 33.5 GB/s | 1.36 TFLOPS |
| 389 MHz | LOW_SVS_D0 | 1,555 / 547 / 2,092 MHz | 24.9 / 33.5 GB/s | 1.20 TFLOPS |
| 342 MHz | LOW_SVS_D1 | 1,353 / 547 / 1,353 MHz | 21.6 / 21.6 GB/s | 1.05 TFLOPS |
| 222 MHz | LOW_SVS_D2 | 547 / 547 / 547 MHz | 8.8 / 8.8 GB/s | 0.68 TFLOPS |
| 160 MHz | LOW_SVS_D3 | 547 / 547 / 547 MHz | 8.8 / 8.8 GB/s | 0.49 TFLOPS |

The initial step is 13 (222 MHz). These are the GPU's own requests; the DRAM runs at the highest request of all its users (inferred).

### Table 4. Tiles (bins) per frame under Turnip on the A830 (inferred: a script mirroring Turnip's code, using Mesa main's A830 values)

One tile holds:

| Frame format | Pixels per tile |
|---|---|
| 8 B/px | 1,284,096 |
| 12 B/px | 854,016 |
| 20 B/px | 509,952 |
| 32 B/px | 319,488 |
| 48 B/px | 211,968 |

Each cell gives the tiles, the tile size and the grid. A star (*) marks frames of 2 tiles or fewer, where Turnip runs no binning pass.

| Frame size | RGBA8 + D24S8 (8 B/px) | RGBA16F + D32 (12 B/px) | 4 × RGBA8 + D24S8 G-buffer (20 B/px) | MSAA 4x RGBA8 + D24S8 (32 B/px) | MSAA 4x RGBA16F + D32 (48 B/px) |
|---|---|---|---|---|---|
| Inner screen 2184×1968 | 4 (1152×992, 2×2) | 6 (768×992, 3×2) | 9 (2208×224, 1×9) | 15 (768×416, 3×5) | 21 (2208×96, 1×21) |
| Cover screen 2520×1080 | 3 (1056×1088, 3×1) | 4 (768×1088, 4×1) | 6 (864×544, 3×2) | 9 (288×1088, 9×1) | 14 (384×544, 7×2) |
| 1920×1080 | 2* (1056×1088) | 3 (768×1088) | 5 (384×1088) | 7 (288×1088) | 10 (384×544) |
| 1600×900 | 2* (960×928) | 2* (864×928) | 4 (864×480) | 5 (1632×192) | 8 (1632×128) |
| 1280×720 | 1* (1344×736) | 2* (768×736) | 2* (672×736) | 4 (672×384) | 5 (288×736) |
| Dolphin 2× (1280×1056) | 2* (1056×1056) | 2* (768×1056) | 3 (480×1056) | 5 (288×1056) | 7 (192×1056) |
| Dolphin 3× (1920×1584) | 3 (768×1600) | 4 (960×800) | 7 (288×1600) | 10 (384×800) | 15 (384×544) |

With D32S8 instead of D24S8, stencil is stored separately at 1 B/px. That forces tile widths in steps of 192 px and gives 1,136,640 px per tile:
- inner screen: 5 tiles;
- 1920×1080: 2 tiles;
- 1280×720: 1 tile.

### Table 5. Waves in flight per SP against registers used (inferred from Mesa's formula)

Formula: waves = `reg_size_vec4` ÷ registers (whole number) × 2, at most 16. A register here is a vec4 of 32-bit values per thread.

| vec4 registers per thread | A830 waves per SP | Threads per SP (×64) | A840 waves per SP |
|---|---|---|---|
| 8 | 16 (limit) | 1,024 | 16 (limit) |
| 12 | 16 | 1,024 | 16 (limit) |
| 16 | 12 | 768 | 16 |
| 24 | 8 | 512 | 10 |
| 32 | 6 | 384 | 8 |
| 48 | 4 | 256 | 4 |
| 64 | 2 | 128 | 4 |
| 96 | 2 | 128 | 2 |

### Table 6. Frame-buffer memory traffic per frame (inferred; the assumptions are stated)

Assumptions:
- no texture reads, no geometry and no compositor;
- no cache reuse and no UBWC, so these are upper bounds for each model;
- "Overdraw 2" means every pixel is shaded twice, each time reading and writing depth (8 B) and writing colour (4 B);
- percentages are shares of the GPU's 76.2 GB/s top request.

| Model | B/px | Inner screen per frame | 30 fps | 60 fps | 1920×1080 per frame | 30 fps | 60 fps |
|---|---|---|---|---|---|---|---|
| Tiled: clear, then store colour only (RGBA8) | 4 | 17.2 MB | 0.52 GB/s (0.7 %) | 1.03 GB/s (1.4 %) | 8.3 MB | 0.25 GB/s | 0.50 GB/s |
| Tiled: load and store colour and depth | 16 | 68.8 MB | 2.06 GB/s | 4.13 GB/s (5.4 %) | 33.2 MB | 1.00 GB/s | 1.99 GB/s |
| Direct: clear plus overdraw 2 | 32 | 137.5 MB | 4.13 GB/s | 8.25 GB/s (10.8 %) | 66.4 MB | 1.99 GB/s | 3.98 GB/s |
| Direct, MSAA 4x: the same per sample, plus a resolve (16 B read, 4 B written) | 148 | 636 MB | 19.1 GB/s | 38.2 GB/s (50 %) | 307 MB | 9.2 GB/s | 18.4 GB/s |

## 1. Identity and naming

### Takeaway
- Every driver names this GPU the Adreno 830, chip ID `0x44050001`:
  - Qualcomm's KGSL: entry `gen8_0`, firmware prefix `gen80000`;
  - mainline Linux: `ADRENO_8XX_GEN1`;
  - Mesa: `CHIP.A8XX`, properties `a8xx_gen1`.
- Qualcomm's own briefs say only "Adreno GPU".
- The Fold 7's for-Galaxy SM8750-AC uses the clock table selected by SKU code `FC_AC`, which tops out at 1,200 MHz. The standard parts top out at 1,100 MHz.

### Cited Findings
- **Qualcomm's KGSL** ([adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h), read 3 Dec 2026). Entry `gen8_0_1` has:
  - `.compatible = "qcom,adreno-gpu-gen8-0-1"`, `.chipid = 0x44050001`, `.gpu_model = "Adreno830"`;
  - `.sqefw_name = "gen80000_sqe.fw"`, `.gmufw_name = "gen80000_gmu.bin"`, `.aqefw_name = "gen80000_aqe.fw"`.

  Entry `gen8_0_0` has the same values with no chip ID.
- **Mainline Linux:**
  - [adreno_gpu.h](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/adreno_gpu.h): `ADRENO_8XX_GEN1, /* a830 family */` and `ADRENO_8XX_GEN2, /* a840 family */`;
  - [a8xx_catalog.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_catalog.c): `.chip_ids = ADRENO_CHIP_IDS(0x44050001), .family = ADRENO_8XX_GEN1`, with firmware `gen80000_sqe.fw`, `gen80000_gmu.bin` and `[ADRENO_FW_AQE] = "gen80000_aqe.fw"`.

  Both read 3 Dec 2026.
- **Mesa** ([freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py), read 3 Dec 2026). One entry holds:
  - `GPUId(chip_id=0xffff44050000, name="Adreno (TM) 830")` and `0xffff44050001`;
  - `GPUId(chip_id=0x44050001, name="Adreno (TM) 830"), # KGSL`;
  - `GPUId(chip_id=0x44050100, name="Adreno (TM) 831"), # KGSL`;
  - `CHIP.A8XX` with `[a7xx_base, a7xx_gen3, a8xx_base, a8xx_gen1, a8xx_vpc_cache_lg]`.
- **Samsung's device tree** ([sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi), commit 72b1dfe, 20 Sep 2026): `compatible = "qcom,adreno-gpu-gen8-0-0", "qcom,kgsl-3d0"`, `qcom,gpu-model = "Adreno830"`, `qcom,chipid = <0x44050000>`.
  - Samsung's KGSL first checks whether "any of the entries match on a compatible string", then ("We matched compat string, set chipid based on dtsi") takes the chip ID from the device tree ([Samsung adreno.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno.c)). On this tree that selects entry `gen8_0_0`.
  - `sun-v2-gpu-pwrlevels.dtsi` overrides only the clock tables, not the compatible string or chip ID. *Corrected 3 Dec 2026 ([check](verification/silicon-architecture.verify.md), further finding 12; chain D11.46):* sun-gpu.dtsi, and with it entry `gen8_0_0`, is revision 1's set-up (sun-gpu.dts, version `0x10000`). Revision 2's sun-v2-gpu.dts (version `0x20000`) includes sun-v2-gpu.dtsi, which overrides the compatible string, model and chip ID (lines 9–13: `qcom,adreno-gpu-gen8-0-1`, `"Adreno830v2"`, `0x44050001`), and sun-v2-gpu-pwrlevels.dtsi's six tables, the only ones that reach 1,200 MHz (node 5). In Samsung's KGSL, `_get_gpu_core` (adreno.c lines 472–503) matches the compatible string and takes the chip ID from the device tree, and `adreno_get_gpu_model` (lines 1024–1058) returns the device tree's `qcom,gpu-model` first.
  - Samsung's tree has both `gen8_0_0` and `gen8_0_1`, each with the same features ([Samsung adreno-gpulist.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h)).
  - The tree is a GitHub mirror of Samsung's Galaxy S25+ (pa2q) kernel. [W5](../../12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md) describes it as a "common SM8750 tree with q7q folders"; the repository calls the Fold 7's device tree "q7q" ([W6](../../12-fold7-heat-fix/evidence/W6-charging-and-battery-heat.md)).
- **The Fold 7 itself** ([probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt), 2 Dec 2026): "adapter 0: Adreno (TM) 830 (), vendor 0x5143, device 0x0001".
  - Run under GameNative's "Graphics Driver Wrapper" with "Turnip Gen8 V30" ([ENHANCED.md](../../../kit/wine/ENHANCED.md) step 4 and the "Passed" note).
- **Qualcomm's driver on other phones:** the fauxvkdb comparison in [W12](../../12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md) indexes this GPU as `5143-44050001` (read 2 Dec 2026).
- **Qualcomm's brief** ([8 Elite Platform Product Brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf), ©2024):
  - "Newly minted Qualcomm® Adreno™ GPU uses a revolutionary sliced architecture with dedicated memory for each slice";
  - "Part Number: SM8750-AB";
  - "830" does not appear.
- **The SM8750-3-AB brief** ([87-86431-1 Rev B](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-SM8750-3-AB-Product-Brief.pdf), date not shown): "First-ever sliced Qualcomm® Adreno™ GPU architecture"; "Part Number: SM8750-3-AB".
- **Press:**
  - [Android Authority](https://www.androidauthority.com/snapdragon-8-gen-5-vs-8-elite-gen-5-3618967/) (26 Nov 2025): "Qualcomm no longer officially assigns part numbers for its GPUs". Its table lists "Snapdragon 8 Elite Adreno 830 (Sliced architecture)".
  - [Notebookcheck](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-for-Galaxy-falls-short-in-early-CPU-and-GPU-benchmarks.951471.0.html) (23 Jan 2025, modified 5 Oct 2026): "the new Snapdragon 8 Elite for Galaxy chipset, codenamed SM8750-AC"; "Qualcomm also allows its Adreno 830 GPU to run at up to 9% faster in the SM8750-AC than in the SM8750-AB or SM8750-3-AB, courtesy of a 100 MHz boost to 1,200 MHz."
  - [GSMArena](https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php) (2025, quoted in W5): "1200 MHz as opposed to around 1100 MHz on the regular variant".
- **Clock tables** ([sun-v2-gpu-pwrlevels.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi), 20 Sep 2026):
  - node `qcom,gpu-pwrlevels-5` has `qcom,sku-codes = <SKU_CODE(PCODE_UNKNOWN, FC_AC) SKU_CODE(PCODE_UNKNOWN, FC_UNKNOWN)>` and `qcom,gpu-freq = <1200000000>` at level 0, then 15 levels down to 160 MHz;
  - node `-3` (`FC_AA`, `FC_AB`) tops out at 1,100 MHz.
- **The phone's own logs:** 15 GPU steps, top 1,200 MHz ([STATE.md](../../STATE.md); W5 matched them to bin 5).
- **Process:**
  - Qualcomm: "3nm Process Technology" ([brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf));
  - TechInsights page title: "Qualcomm Snapdragon 8 Elite SM8750 Processor TSMC N3E FinFET Process 4.9-Track Height CPU Library" ([TechInsights](https://www.techinsights.com/ja/node/59746), date unknown, body not readable);
  - Notebookcheck: "3 nm" TSMC ([Adreno 830 page](https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html)).

### Inferences
- `0x5143` is ASCII "QC": `0x51` is "Q", `0x43` is "C".
- The probe's "device 0x0001" equals the low 16 bits of `0x44050001`. The translation layer probably cut it to 16 bits (not checked).
- **The Fold 7's chip ID is `0x44050000` or `0x44050001`; which one is not settled.** *Corrected 3 Dec 2026 ([check](verification/silicon-architecture.verify.md), further finding 12; chain L11.26, D11.46, D5.20):* very likely `0x44050001`, entry `gen8_0_1`, chip revision 2 **[inferred]**. Only revision 2's node 5 reaches the 1,200 MHz this phone logs, and every revision-2 node ends at the 160 MHz it logs, where revision 1's tables top out at 900 and 1,150 MHz and end at 125; the probe's device `0x0001` stays a lead. The S25+ tree names `0x44050000` only in its revision-1 file. The Fold 7's own kernel package is unread; test 1's Vulkan read of the device ID settles it.
  - For `0x44050001`: the probe's "device 0x0001" matches its low 16 bits; Qualcomm's KGSL `gen8_0_1`, Linux and Mesa's KGSL entry list it; fauxvkdb indexes Qualcomm's driver on 830 phones as `5143-44050001`; W5 quoted that entry's model string as "Adreno830v2"; and the Fold 7's 15-step table sits in the file named `sun-v2-…`.
  - For `0x44050000`: the S25+ base device tree names it, with entry `gen8_0_0`.
  - Both entries carry the same features, GMEM and firmware, so nothing in these notes depends on which one it is.
- **The Fold 7 is a `FC_AC` part:** its 15-step table with a 1,200 MHz top matches node 5 exactly, and only that node has 15 steps. That `FC_AC` means "SM8750-AC" is inferred from the matching suffix and the matching 1,200 MHz; no document says so.
- **Qualcomm still uses the number in its own code** (KGSL `gpu_model = "Adreno830"`). Only the marketing dropped it.
- **The 831 is not the Fold 7.** "Adreno (TM) 831" (`0x44050100`) is a sibling chip ID in the same Mesa entry, likely another SKU or revision.

### Gaps
- No Qualcomm or Samsung document links SKU code `FC_AC` to the part number SM8750-AC. `PCODE_UNKNOWN` is not explained anywhere I read.
- N3E rests on a page title. The body of the TechInsights page could not be read.
- [W5](../../12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md) (line 65) quoted KGSL's `gen8_0_1` as "chipid 0x44050001, "Adreno830v2"". Qualcomm's master read on 3 Dec 2026 has `.gpu_model = "Adreno830"` in that entry, and Samsung's device tree says "Adreno830". Which entry, chip ID and model string the Fold 7's own kernel uses is not read. *Corrected 3 Dec 2026 ([check](verification/silicon-architecture.verify.md), further finding 12; chain D11.46):* only Samsung's revision-1 file (sun-gpu.dtsi) says "Adreno830". Its revision-2 file (sun-v2-gpu.dtsi, lines 9–13) says "Adreno830v2", with `gen8_0_1` and `0x44050001`, so W5's name and chip ID are right for revision 2; only W5's attribution to KGSL's entry list was wrong: Qualcomm's master list says "Adreno830", and Samsung's list holds no model strings. The Fold 7's own kernel is unread, but its logged clock steps fit revision 2 **[inferred]**.

## 2. Organization: slices, shader processors, waves, registers, ALUs

### Takeaway
- 3 slices and 6 shader processors (SPs), so 2 per slice (inferred).
- Waves are 64 lanes wide and launched in pairs ("dual-wave dispatch"). The A8xx has **no 128-wide mode**.
- Mesa models about 192 KiB of registers per SP and up to 16 waves per SP.
- The ALU count (1,536) has no primary source.

### Cited Findings
- **Slices:**
  - KGSL `#define GEN8_0_0_NUM_PHYSICAL_SLICES 3` ([adreno_gen8.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.h));
  - Linux `.max_slices = 3` ([a8xx_catalog.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_catalog.c));
  - Mesa `num_slices = 3` ([freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py)); all read 3 Dec 2026;
  - press: "The Snapdragon 8 Elite and Snapdragon 8 Elite Gen 5 have three GPU slices, while the Snapdragon 8 Gen 5 has just two slices" ([Android Authority](https://www.androidauthority.com/snapdragon-8-gen-6-pro-gpu-upgrade-leak-3694681/), 5 Aug 2026).
- **Slices on the 840 against the 830** ([KGSL adreno_gen8.c](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.c)):
  - on the 840 and X2 parts, KGSL reads a fused slice mask and writes the active count into the chip ID ("Update the chipid with the number of active slices", `chipid |= FIELD_PREP(GENMASK(7, 4), hweight32(slice_mask))`);
  - on the 830 it uses a fixed 3-slice mask.
- **SPs:**
  - Mesa: `num_ccu = 6` for the 830;
  - [freedreno_dev_info.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.py): `num_sp_cores = num_ccu, # The # of SP cores seems to always match # of CCU`;
  - [freedreno_dev_info.h](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.h): "number of CCU is always equal to the number of SP".
- **Wave width** (Mesa `a8xx_base`): `supports_double_threadsize = False`, `has_dual_wave_dispatch = True`. freedreno_dev_info.h explains:
  - "Dual-wave dispatch replaces THREAD128 (supports_double_threadsize) on newer devices. This has some implications for marking join-points (jp), because while a wave may not diverge, a pair of waves might, for example subgroup-ops."
  - "On at least a6xx, waves are always launched in pairs." The 830 entry has `wave_granularity = 2`.
  - Defaults: `threadsize_base = 64, max_waves = 16` ("The maximum number of simultaneous waves per core").
- **What Turnip reports** ([tu_device.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_device.cc)):
  - `p->minSubgroupSize = pdevice->info->threadsize_base; p->maxSubgroupSize = tu_subgroup_size(pdevice);`, where the size is `threadsize_base * (device->expose_double_threadsize ? 2 : 1)`;
  - `expose_double_threadsize = info.props.supports_double_threadsize && !…restrict_subgroup_size_64`.
- **VKD3D-Proton** ([device.c](https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/libs/vkd3d/device.c), read 3 Dec 2026): `options1->WaveLaneCountMin = …minSubgroupSize; options1->WaveLaneCountMax = …maxSubgroupSize;`.
- **The Fold 7 probe:** "wave ops yes (lanes 64-128)" on Turnip Gen8 V30 ([probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt), 2 Dec 2026).
- **Qualcomm's guidance:**
  - mesh shaders: `requiredSubgroupSize` "On A7x and A8x, this number is 64";
  - ray queries: "The optimal ray query subgroup size on A8x is 64" ([spec sheets](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/spec_sheets.md), last published 22 Sep 2026).
- **Registers and other limits:**
  - `reg_size_vec4 = 96` in `a8xx_base` and `a8xx_gen1`; `128` in `a8xx_gen2` (840) (Mesa);
  - occupancy formula ([ir3.c](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/ir3/ir3.c)): `compiler->reg_size_vec4 / (reg_count * (double_threadsize ? 2 : 1)) * compiler->info->wave_granularity`;
  - `fibers_per_sp = 64 * 2 * 32` ("Information for private memory calculations"); `cs_shared_mem_size = 32 * 1024`;
  - `instr_cache_size = 127` under the comment "# Blob limits it to 128 but we hang with 128", in `a7xx_base`, which the 830 inherits. Units are "instrlen units (128 bytes)" per freedreno_dev_info.h;
  - `branchstack_size = has_dual_wave_dispatch ? 512 : 256` ([ir3_compiler.c](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/ir3/ir3_compiler.c)).
- **The core is scalar:** Mesa sets `has_scalar_alu = True` (`a7xx_base`); Qualcomm says "Adreno GPUs have a scalar component architecture" ([overview](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/overview.md), 22 Sep 2026).
- **16-bit maths:**
  - Qualcomm: "Adreno's scalar architecture can be twice as power-efficient and deliver twice the performance while processing a fragment shader – if that fragment shader uses medium-precision 16-bit floating point (mediump)" ([best practices](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md), 22 Sep 2026);
  - Mesa, about 128-wide waves on the X1-85: "For fp16 apps, the increased ALU rate made it worth it regardless" (ir3.c).
- **ALUs:**
  - Notebookcheck: "Pipelines 1536 - unified", "three slices with 1.1 GHz each" ([Adreno 830](https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html), 26 Oct 2024, modified 29 May 2025);
  - [HMC-Tech](https://hmc-tech.com/gpus/qualcomm-adreno-830-vs-qualcomm-adreno-530): 3.38 TFLOPS; [CPU-Monkey](https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_830): 1.79 TFLOPS at 1.10 GHz. The two conflict; dates unknown.
- **The X1-85 sibling:**
  - Qualcomm's X Elite brief, via a reseller copy: "up to 4.6 TFLOPs" for X1E-84-100 and X1E-00-1DE ([brief copy](https://connection.com/media/ad1fdbdo/snapdragon-x-elite-product-brief.pdf), search snippet);
  - Notebookcheck: 1,536 ALUs up to 1,500 MHz ([X1-85 page](https://www.notebookcheck.net/Qualcomm-Adreno-X1-85-4-6-TFLOPS-GPU-Benchmarks-and-Specs.850228.0.html), search snippet);
  - Mesa gives the X1-85 6 CCUs ([freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py)).

### Inferences
- **SPs per slice:** 6 SPs ÷ 3 slices = 2.
- **Register file per SP:** 96 vec4 × 16 B × 64 lanes × 2 waves per pair = 196,608 B, about 192 KiB.
  - All 6 SPs: about 1,152 KiB.
  - The 840 with 128: 256 KiB per SP, about 1.5 MiB for 6 SPs.
  - These are Mesa's occupancy model, not die figures.
- **Occupancy (Table 5):** a shader at 48 vec4 registers per thread runs 4 waves per SP (256 threads); at 24 it runs 8.
  - Repository notes say ir3 keeps costly shaders in 48 registers ([driver-mesh notes](../../fps/notes/ocarina-adreno830-driver-mesh.md), claim 27). At that budget the 830 hides texture latency with only 4 waves per SP.
- **1,536 lanes and 3.69 TFLOPS:** 1,536 ÷ 6 SPs = 256 FP32 lanes per SP.
  - The X1-85 shows the same pattern: 4.6 TFLOPS ÷ (2 × 1.5 GHz) ≈ 1,533 lanes over 6 SPs.
  - So 1,536 is plausible for the 830, but the A8xx shader core changed (paired 64-wide waves, more register-file tables), so this is not proof.
  - At 1.2 GHz: 1,536 × 2 × 1.2 GHz = 3.69 TFLOPS.
- **Translated PC games:** DirectX wave operations under current Turnip see exactly 64 lanes, the same width as AMD's wave64.
  - A shader that requires 32 or 128 lanes has no native path on current Turnip.
  - A third-party patch "Emulate[s] 32-wide subgroups" on A8XX ([airidosas252 README](https://raw.githubusercontent.com/airidosas252/turnip-patches/main/README.md), patch 0003), so 32-wide code exists in the wild.
- **Why older Turnip builds had subgroup bugs:** Mesa's own comment says a wave pair can diverge even when each wave does not. That fits the "subgroup" bugs older builds had on the A830 ([prior-gtav](../../fps/notes/prior-gtav.md), row prior-gtav-101).
  - A lead in the same direction, from the raw Gemini report 10 (unchecked): a Banners-Turnip patch that "Forces supports_double_threadsize = False; fixes corrupted compute subgroup math on Adreno 830 (0/660 → 660/660 CTS pass)" ([research/10](../../10-gemini-fact-check-of-research-archive.md), line 110). If true, 128-wide subgroups gave wrong results on this chip.
- **What "lanes 64-128" means:** Turnip Gen8 V30 still believes this chip has a 128-wide mode.

### Gaps
- No primary source gives the ALU count per SP, the FP16 rate on A8xx (the 2× statement is generic Adreno), or the integer rate.
- Texture units per SP, render-backend pixel rates, and the L1 and UCHE (the GPU's L2) cache sizes appear in no source read. Mesa does not need them.
- `fibers_per_sp` (4,096) is larger than 16 waves × 64 lanes (1,024). How many waves the hardware can really hold is not stated.
- Whether Qualcomm's own driver 512.800.39 reports subgroup sizes up to 128 on the 830 was not checked.

## 3. Command processor, AQE, GMU and power features

### Takeaway
- The command processor runs its own firmware (`gen80000_sqe.fw`) and feeds separate pipes:
  - BR, rendering;
  - BV, binning (finding which triangles touch which tile);
  - LPAC, low-priority compute.
- **Two AQE coprocessors** assist the BV and LPAC pipes. The 750 already had an AQE.
- The GMU, the GPU's power controller, handles power collapse between frames (IFPC), droop control (ACD), battery current limiting (BCL), CLX, thermal mitigation, hardware fences and bandwidth votes.
- On the 830 the kernel, not the GMU, picks the clock; the 840 moves that into the GMU.
- On Android the AQE is enabled for the 830, and its firmware loads at first boot (read in source; not measured on the Fold 7).

### Cited Findings
- **Pipes** ([KGSL adreno.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.h)): `enum adreno_pipe_type { PIPE_NONE=0, PIPE_BR=1, PIPE_BV=2, PIPE_LPAC=3, PIPE_AQE0=4, PIPE_AQE1=5, PIPE_DDE_BR=6, PIPE_DDE_BV=7 }`.
- **Feature comments** in the same file:
  - "/* AQE supported on this target */" (`ADRENO_AQE BIT(18)`);
  - "/* LPAC is supported */";
  - "/* The GPU supports CLX */";
  - "/* Enable GMU support for GMU based thermal mitigation */";
  - "/* Dynamic Mode Switching supported on this target */" (`ADRENO_DMS`);
  - "/* Warm Boot supported on this target */";
  - "/* L3 voting is supported with L3 constraints */".
- **`gen8_0_0` and `gen8_0_1` features**, the same in both ([KGSL adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h)):
  - `ADRENO_APRIV | ADRENO_IOCOHERENT | ADRENO_CONTENT_PROTECTION | ADRENO_LPAC | ADRENO_AQE | ADRENO_GMU_WARMBOOT | ADRENO_L3_VOTE | ADRENO_BCL | ADRENO_IFPC | ADRENO_HW_FENCE | ADRENO_PREEMPTION | ADRENO_ACD | ADRENO_CLX | ADRENO_GMU_THERMAL_MITIGATION | ADRENO_GMU_AB`;
  - `gen8_0_1`'s `features_standard` also includes `ADRENO_AQE`;
  - Samsung's tree has the same list in both entries, without `ADRENO_GMU_AB` and without `features_standard` ([Samsung adreno-gpulist.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h), 20 Sep 2026).
- **Neighbours** (KGSL adreno-gpulist.h):
  - the 840's `gen8_2_0` adds `ADRENO_GMU_BASED_DCVS`, `DEFER_GMEM_ALLOC`, `GMU_MINBW` and `DCVS_PROFILE`, and loads `gen80200_aqe.fw`;
  - the 750's `gen7_9_0` has `ADRENO_AQE`, `ADRENO_LPAC` and `ADRENO_DMS`, no CLX and no GMU thermal mitigation, with `aqefw_name = "gen70900_aqe.fw"`.
- **What the AQEs serve** ([KGSL adreno_gen8_hwsched.c](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8_hwsched.c)): "/* Program the ucode base for AQE0 (BV coprocessor) */" and "/* Program the ucode base for AQE1 (LPAC coprocessor) */". AQE1 is programmed only `if (adreno_dev->lpac_enabled)`.
- **AQE firmware at first boot** (same file):
  - `gen8_aqe_microcode_read()` returns 0 when `!ADRENO_FEATURE(adreno_dev, ADRENO_AQE)`, and otherwise loads `aqefw_name`;
  - `gen8_hwsched_first_boot()` does `ret = gen8_aqe_microcode_read(adreno_dev); if (ret) return ret;`.
- **AQE scratch memory:** `GEN8_CP_AQE_CTXRECORD_SIZE_IN_BYTES (16 * 1024)` ([adreno_gen8.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.h)).
- **The user-space query:**
  - `#define KGSL_PROP_IS_AQE_ENABLED 0x30` ([KGSL msm_kgsl.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/include/uapi/linux/msm_kgsl.h));
  - answered by `val = ADRENO_FEATURE(adreno_dev, ADRENO_AQE) ? 1 : 0` ([KGSL adreno.c](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.c));
  - Samsung's tree has the same property ([Samsung msm_kgsl.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/include/uapi/linux/msm_kgsl.h), [Samsung adreno.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno.c)).
- **Upstream Linux:**
  - "AQE uses preemption context record as scratch pad, so check if preemption is enabled" ([a6xx_gpu.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a6xx_gpu.c));
  - `case MSM_PARAM_AQE:` ([adreno_gpu.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/adreno_gpu.c));
  - "/* We don't have support for LPAC yet */" and "/* Disable concurrent binning before sending CP init */" ([a8xx_gpu.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_gpu.c)). All read 3 Dec 2026.
- **Third-party patch 0009** ([airidosas252](https://raw.githubusercontent.com/airidosas252/turnip-patches/main/patches/mesh_shader/0009-tu-Use-the-native-mesh-path-only-when-the-kernel-ena.patch), dated 25 Oct 2026):
  - "The native A8XX mesh path hands the 0x7a packet to the AQE. msm loads the AQE firmware only for some GPUs and reports it through MSM_PARAM_AQE; on the Adreno X2-90 it is not loaded yet, so a native mesh draw would hang the GPU. … KGSL always loads the AQE on A8XX."
  - Its KGSL backend sets `device->has_aqe = true;`.
  - The README says it was "Developed and tested on a Snapdragon X2 Elite Extreme laptop (Adreno X2-90), partly also on an Adreno 840 phone". Its patch 0014 turns `mesh_native` on by default ([README](https://raw.githubusercontent.com/airidosas252/turnip-patches/main/README.md)).
- **Turnip main does not use the AQE:** the word "aqe" does not appear in the Turnip sources read (tu_device.cc, tu_knl_kgsl.cc, tu_cmd_buffer.cc, read 3 Dec 2026).
- **Repository evidence on power** (from the phone and its kernel source):
  - KGSL's power constraint allows only min and max;
  - IFPC (power collapse between frames) after 300 µs idle;
  - slumber after 80 ms ([W5](../../12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md), items 4 and 12).

### Inferences
- **The AQE is very probably on in the Fold 7's kernel.** Both Qualcomm's and Samsung's SM8750 sources set `ADRENO_AQE` in both 830 entries (`gen8_0_0` and `gen8_0_1`), and with the flag set, boot needs the AQE firmware. Per W5, Samsung's tree has the Fold 7's (q7q) folders. Reading `KGSL_PROP_IS_AQE_ENABLED` once on the phone would turn this into a measurement.
- **It is not a mesh-shader engine for the 830.** The AQE helps the binning and low-priority compute pipes. Nothing read shows that the 830's AQE firmware (`gen80000_aqe.fw`, different from the 840's `gen80200_aqe.fw`) accepts the mesh packet `0x7a`.
- **The danger:** a third-party Turnip build with patches 0009 and 0014 would turn the native mesh path on by default on the Fold 7 (KGSL means `has_aqe = true`). Nobody has tested that on an 830. The patch's own reasoning says a missing AQE path hangs the GPU.
- **Clock control is cruder on the 830 than on the 840.** The kernel picks clocks (no GMU clock control), so the frequency changes Banana Native and GameNative see come from KGSL's governor and Samsung's thermal limits (report 12), not from the GPU's own controller.

### Gaps
- What "AQE" stands for was found in no source.
- The meaning of CLX is not explained beyond "The GPU supports CLX".
- `KGSL_PROP_IS_AQE_ENABLED` has not been read on the Fold 7.
- Whether Qualcomm's own Vulkan driver uses the AQE on the 830 (for ray tracing or anything else) is not documented.

## 4. Tile rendering: GMEM, FlexRender, concurrent binning, LRZ

### Takeaway
- 12 MiB of GMEM, four times the 750's 3 MiB.
- In tiled (GMEM) mode, Turnip reserves 2,256 KiB of it for caches and leaves 10,032 KiB for tiles (inferred from Mesa's values).
- A8xx tiles can be huge (up to 16,416×16,384 px), so 1280×720 at 8 B per pixel is a single tile.
- Qualcomm's driver switches between tiled and direct rendering by its own heuristics ("FlexRender"); Turnip decides by an estimate of memory traffic.
- Concurrent binning exists in hardware (BV pipe), in Qualcomm's driver and in Turnip.

### Cited Findings
- **GMEM size:** `.gmem_size = 12 * SZ_1M` (KGSL `gen8_0_1`), `.gmem = 12 * SZ_1M` (Linux), `gmem_size = 12 * 1024 * 1024` (Mesa); all read 3 Dec 2026.
  - The 750's `gen7_9_0` has `3 * SZ_1M`.
  - Qualcomm: "dedicated memory for each slice" ([8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf)).
  - Notebookcheck calls it "12 MB L2 cache" that "All slices can jointly access" ([Adreno 830](https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html)).
- **Tile limits** (Mesa, 830): `tile_align_w = 96, tile_align_h = 32, tile_max_w = 16416, tile_max_h = 16384, num_vsc_pipes = 32`. The A750 and X1-85 entries have `tile_max` 2016×2032.
- **What Turnip keeps out of GMEM in tiled mode** (per CCU, × 6 CCUs; [freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py)):
  - vertex caches `gmem_vpc_attr_buf_size = 48 * 1024`, `gmem_vpc_pos_buf_size = 24 * 1024`, `gmem_vpc_bv_pos_buf_size = 32 * 1024` (`a8xx_vpc_cache_lg`);
  - colour cache `gmem_per_ccu_color_cache_size = 16 * 1024` (an eighth);
  - depth cache `gmem_per_ccu_depth_cache_size = 256 * 1024` (full) (`a8xx_gen1`).
- **In direct mode** the colour cache is 128 KiB and the depth cache 256 KiB per CCU. [fd6_gmem_cache.h](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/fd6_gmem_cache.h): "Offset within GMEM of various "non-GMEM" things that GMEM is used to cache. These offsets differ for gmem vs sysmem rendering (in sysmem mode, the entire GMEM can be used)". On chip 8 the function subtracts each of these, times `num_ccu`, from the top of GMEM.
- **Turnip's GMEM layout** ([tu_pass.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_pass.cc)):
  - `block_align_shift = 3`; `gmem_align = (1 << block_align_shift) * tile_align_w * tile_align_h`, which is 24,576 B;
  - each attachment gets `nblocks = MAX2((gmem_blocks * alloc->cpp / cpp_total) & ~(align - 1), align)`, and the tile holds `pixels = MIN2(pixels, nblocks * gmem_align / alloc->cpp)`;
  - D32S8 gets a separate stencil allocation, and a 1-byte attachment doubles the width alignment when `tile_align_w % 64 != 0`.
- **Turnip's tile search** ([tu_util.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_util.cc)):
  - it walks every width in steps of `tile_align_w`;
  - "Drop the height of the tile down to split tiles more evenly across the screen for a given tile count.";
  - "Pick the layout with the minimum number of bins (lowest CP overhead and amount of cache flushing), but the most square tiles in the case of a tie";
  - `vsc->binning_useful = (vsc->tile_count.width * vsc->tile_count.height) > 2;`;
  - hardware binning needs `tiles_per_pipe <= 32`.
- **When Turnip forces direct rendering** ([tu_cmd_buffer.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_cmd_buffer.cc)):
  - "Can't fit attachments into gmem";
  - "Render area is empty";
  - "Uses tessellation shaders";
  - transform feedback ("XFB") without hardware binning;
  - a primitives-generated query in the pass;
  - "Too many tiles and HW binning is not possible";
  - `TU_DEBUG(SYSMEM)`.

  Otherwise the autotuner decides.
- **Turnip's autotuner** ([tu_autotune.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_autotune.cc)):
  - `BANDWIDTH = 0, /* Uses estimated BW for determining rendering mode. */`, `DEFAULT = BANDWIDTH`;
  - "Drawcalls access the memory in SYSMEM rendering (ignoring CCU)";
  - `gmem_bandwidth = (gmem_bandwidth * 11 + total_draw_call_bandwidth) / 10; bool select_sysmem = sysmem_bandwidth <= gmem_bandwidth;`;
  - the per-pixel terms ([tu_pass.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_pass.cc)): tiled mode adds `cpp` for each attachment load and each store; direct mode adds `cpp` for each clear, and `cpp + cpp / samples` for each resolve.
  - Other algorithms: `PREFER_SYSMEM = 3`, `PREFER_GMEM = 4`.
  - The `preempt_optimize` flag, which divides tiles when a tile runs longer than 1.5 ms ("Threshold of longest non-preemptible duration before activating latency optimization: 1.5ms"), is off unless `TU_AUTOTUNE_FLAGS` sets it (`mod_flags = 0` by default).
- **Qualcomm on FlexRender:**
  - "FlexRender™, mid-frame, constantly chooses between binning/GMEM and direct/system-memory mode" ([best practices](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md), 22 Sep 2026);
  - "The driver and GPU analyze the rendering parameters for a given render target and selects the mode automatically" ([overview](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/overview.md));
  - direct-mode triggers: "High ratio of texture samples in vertex shaders to vertices", "Small number of vertices and/or draws", "Use of tessellation or geometry shaders".
- **Qualcomm on tiles and MSAA:**
  - "If a triangle spans multiple tiles in binning mode, the full triangle will be rasterized per tile – there are no added vertices at tile boundaries";
  - "MSAAx2 is likely to be practically free" (best practices).
- **Concurrent binning:**
  - Qualcomm: "Concurrent binning was introduced by the Snapdragon A7x series… allows the binning pass to run asynchronously before vertex shader execution" (overview); "No additional steps are required to activate concurrent binning" (best practices);
  - Turnip has it (`tu7_emit_concurrent_binning_start`). It is turned off when "LRZ fast clear disabled" or "partial LRZ fast clear" applies, or when `allow_concurrent_binning` is false, which `TU_DEBUG` `NO_CONCURRENT_BINNING` and `FORCE_CONCURRENT_BINNING` override ([tu_cmd_buffer.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_cmd_buffer.cc), [tu_device.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_device.cc));
  - mainline Linux's A8xx start-up code has "/* Disable concurrent binning before sending CP init */" ([a8xx_gpu.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_gpu.c); desktop Linux only).
- **LRZ** (low-resolution depth, early rejection of hidden pixels):
  - Qualcomm: "LRZ is fully active during direct rendering … but typically produces much less performance benefit than with binned rendering" (best practices);
  - Mesa `a7xx_base` has `has_lrz_dir_tracking`, `has_lrz_feedback` and `enable_lrz_fast_clear`;
  - Mesa 26.1.0 has "`tu: Re-enable LRZ for gen8`" ([research/02](../../02-cutting-edge-fixes-build-vs-use-roadmap.md));
  - the probe container ran with `TU_DEBUG=noconform,nolrz` ([probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)).
- **Resolves:** the Linux register list for the 830 has "/* Enable full concurrent resolve and unresolves */" ([a8xx_catalog.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_catalog.c)), and Turnip has `NO_CONCURRENT_RESOLVES` and `NO_CONCURRENT_UNRESOLVES` debug switches.

### Inferences
- **GMEM left for tiles:** 12,288 KiB − 6 × (32 + 48 + 24 + 16 + 256) KiB = 12,288 − 2,256 = **10,032 KiB** (10,272,768 B) = 418 blocks of 24,576 B.
- **Pixels per tile at 8 B per pixel:** 209 blocks each for colour and depth, × 24,576 B ÷ 4 B = **1,284,096 px**. The other formats are in Table 4.
  - The script [`../tools/a830_tiles.py`](../tools/a830_tiles.py) (the fact-check's independent rebuild; this researcher's own script was not kept) reproduces Turnip's two functions. Hand checks agree: inner screen 2×2 tiles of 1152×992; cover screen 3×1 of 1056×1088.
- **GMEM per slice:** about 4 MiB (12 ÷ 3), if Qualcomm's "dedicated memory for each slice" means an equal split. How tiles are spread over slices is not documented.
- **The preemption record holds the GMEM.** It is GMEM plus about 1.1–1.3 MiB on all three generations:

  | GPU | Record | GMEM | Difference |
  |---|---|---|---|
  | 750 | 4,208 KiB | 3,072 KiB | 1,136 KiB |
  | 830 | 13,536 KiB | 12,288 KiB | 1,248 KiB |
  | 840 | 19,708 KiB | 18,432 KiB | 1,276 KiB |

  So the 4× GMEM made preemption save about 3.2× more on the 830.
- **Bin counts against the 750:** with a quarter of the GMEM and tiles capped at 2,016×2,032 px, the 750 needs roughly four times as many bins for the same frame (rough; not computed with its own carve-outs).

### Gaps
- Qualcomm's own driver may size tiles differently from Turnip. Its heuristics "are not exposed to the developer" (best practices).
- How the 12 MiB is split and addressed across the three slices is not documented.
- The default of Turnip's `allow_concurrent_binning` (a driconf value) was not read.
- Whether GameNative's Turnip Gen8 V30 has the 20 Nov 2026 VPC cache-size fix is unknown ([prior-gtav](../../fps/notes/prior-gtav.md) row 58). The fix changes the carve-out above. *Answered 3 Dec 2026 ([custom-drivers check](verification/custom-drivers.verify.md), claim 28; [Adreno 830 report](../README.md), section 3.2):* no gap. V30's A830 vertex-cache sizes already equal Mesa's fixed values; only builds of Mesa main from the 28-hour window of 19–20 Nov carry the typo.

## 5. Memory system: UBWC, system cache, DRAM, addresses

### Takeaway
- UBWC 5.0 compression with highest bank bit 16.
- A fixed 5.5 MiB system-cache slice for the GPU, plus 512 KiB for its page-table walker.
- Four DRAM channels. The GPU's highest request is 4,761 MHz, about 76 GB/s (inferred), below Qualcomm's 5,300 MHz ceiling (about 85 GB/s).
- GPU addresses under KGSL end at 2^39.

### Cited Findings
- **UBWC version:**
  - [Linux ubwc_config.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/ubwc_config.c): `{ .compatible = "qcom,sm8750", .data = &ubwc_5_0_hbb16, }`, where `ubwc_5_0_hbb16` is `.ubwc_enc_version = UBWC_5_0, .highest_bank_bit = 16`; `qcom,sm8650` and `qcom,x1e80100` map to `ubwc_4_0_hbb16`;
  - KGSL `gen8_0_1`: `.ubwc_mode = 5, .mal = 32, .highest_bank_bit = 16`; the 840's `gen8_2_1` has `.ubwc_mode = 6`;
  - Samsung's device tree: `qcom,ubwc-mode = <5>`, `qcom,min-access-length = <32>`.
- **Qualcomm on UBWC** ([best practices](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md), 22 Sep 2026):
  - "UBWC is supported by all GPUs since A5x" (overview); UBWC "supports all these formats" for D16, D24_S8 and D32;
  - UBWC is not used with: "Compute Shaders", "VK_IMAGE_TILING_LINEAR", "Any kind of Cpu readback from the Gpu, including VK_EXT_host_image_copy", "VK_KHR_fragment_shading_rate", "VK_EXT_fragment_density_map", "Aliased images: VK_IMAGE_CREATE_ALIAS_BIT", "Mutable images: VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT", "Sparse residency of any kind".
- **System cache** ([Linux llcc-qcom.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/llcc-qcom.c), `sm8750_data`):
  - `LLCC_GPU`: `.slice_id = 9, .max_cap = 5632, .fixed_size = true`;
  - `LLCC_GPUHTW` (page-table walker): `.slice_id = 11, .max_cap = 512, .fixed_size = true`;
  - `LLCC_CPUSS`: 5,120;
  - the total cache size is not in this file.
- **DRAM:**
  - KGSL `gen8_0_1`: `.bus_width = 32, .num_ddr_channels = 4`, `.acv_perfmode_ddr_freq = MHZ_TO_KBPS(2736, 4)`;
  - Linux: interconnect `SH0` bus width 16, `MC0` bus width 4, `ACV` `perfmode_bw = 10687500`.
- **Samsung's device tree** ([sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi), 20 Sep 2026):
  - `#define MHZ_TO_KBPS(mhz, w) ((mhz * 1000000 * w) / (1024))`;
  - `qcom,bus-table-ddr`: 0, 200, 547, 1353, 1555, 1708, 2092, 2736 ("NOM index=7"), 3187, 3686 ("TURBO index=9"), 4224 ("TURBO_L1 index=10") and 4761 ("TURBO_L3 index=11") MHz, each `MHZ_TO_KBPS(…, 4)`;
  - `qcom,gmu-perf-ddr-bw = <MHZ_TO_KBPS(1555, 4)>`.
  - Each GPU step's `qcom,bus-freq`, `bus-min` and `bus-max` are listed in [sun-v2-gpu-pwrlevels.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi) (Table 3).
- **Qualcomm's memory specification:**
  - "Support for dual-channel LP-DDR5x memory, up to 5.3GHz", "Up to 24 GB" ([8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf), ©2024);
  - "Support for LP-DDR5x memory, up to 5300 MHz" ([SM8750-3-AB brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-SM8750-3-AB-Product-Brief.pdf)).
- **GPU addresses:**
  - KGSL `KGSL_IOMMU_SVM_BASE64 0x1000000000ULL`, `SVM_END64 0x4000000000ULL`, `VA_BASE64 0x4000000000ULL`, `VA_END64 0x8000000000ULL` ([kgsl_iommu.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/kgsl_iommu.h));
  - Turnip reads `KGSL_PROP_GPU_VA64_SIZE` and falls back to `0x4000000000`, with `va_start = 0x100000000` ([tu_knl_kgsl.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_knl_kgsl.cc));
  - VKD3D-Proton: `options->MaxGPUVirtualAddressBitsPerResource = 40; /* XXX */`, the same value per process, and `data->TileBasedRenderer = FALSE;` ([device.c](https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/libs/vkd3d/device.c)).
- **The Fold 7 probe:** "unified memory yes, tile-based no; GPU addresses 40 bits per resource, 40 per process"; "video memory 11327 MB" ([probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)).
- **The repository on RAM:** 12 GB on the 256 and 512 GB models and 16 GB on the 1 TB model, LPDDR5X ([research/01](../../01-windows-pc-games-on-galaxy-z-fold-7.md) section 6). STATE.md measured MemTotal 15,103 MiB.

### Inferences
- **The DRAM request is per channel.** `MHZ_TO_KBPS(mhz, 4)` is the DRAM clock × 4 B: a 16-bit LPDDR5X channel moves 2 B twice per clock, which is 4 B per clock (inferred).
  - With 4 channels: 4,761 MHz × 4 B × 4 = **76.2 GB/s** at the GPU's highest request.
  - Qualcomm's 5,300 MHz gives 84.8 GB/s.
  - Linux's `ACV perfmode_bw = 10687500` equals `MHZ_TO_KBPS(2736, 4)` (2,736 × 4,000,000 ÷ 1,024 = 10,687,500), which supports this reading.
- **Two channel counts:** "dual-channel" (Qualcomm) and `num_ddr_channels = 4` (KGSL) count different things. The driver's figure is the one the GPU's requests use (inferred).
- **Throttling costs bandwidth too.** From 967 MHz down the GPU's default request falls to 4,224 MHz (68 GB/s), at 734 MHz to 3,187 MHz (51 GB/s), and from 660 MHz down its ceiling is 3,187 MHz or less (Table 3). A thermally capped GPU loses clock and DRAM request together, so memory-heavy settings (direct rendering, MSAA, big textures) hurt more on a warm phone.
- **Frame-buffer traffic is small; textures, geometry and heat dominate.** For tiled frames at the inner screen, frame-buffer traffic is 1–5 % of the 76 GB/s even at 60 fps, and direct rendering with overdraw 2 is about 11 % (Table 6). MSAA 4x in direct mode would use half the bandwidth by itself.
  - DRAM traffic also costs energy. Qualcomm says UBWC "reduces battery power". Fewer bytes means less heat on a phone that is heat-limited (report 12).
- **The probe's 40 bits is a constant.** KGSL's window ends at `0x8000000000` = 2^39 (512 GiB of address space), so 39 bits is the real figure.

### Gaps
- The Fold 7's memory part and speed grade (LPDDR5X-9600 or -10667?) appear in no source read. Samsung's spec pages and the press give only "LPDDR5X".
- The UCHE size (the GPU's L2) is not in KGSL, Linux or Mesa. `uche_gmem_alignment = SZ_64M` is an address alignment, not a size.
- Whether KGSL actually activates the GPU's system-cache slice on the Fold 7 was not read.
- Turnip's own rules for when an image loses UBWC (mutable formats, sparse) were not read. Qualcomm's list describes its own driver.

## 6. Fixed-function features: textures, sparse resources, ray tracing, VRS, mesh

### Takeaway
- **Textures:** BCn, ETC2 and ASTC (LDR and HDR) are hardware formats. Turnip exposes all three, including BCn for DirectX games.
- **Sparse resources** work through KGSL "virtual" buffers; the Fold 7 probe passed tiled resources tier 2 (*corrected 5 Dec 2026, chain-inbox GRD7, GRL5:* tier 2 is reported and a reserved buffer and texture are created, but the probe maps no tile (it never calls `UpdateTileMappings`), so binding them is untested).
- **Ray tracing** is a hardware `ray_intersection` instruction (since the 750) behind a software fuse.
- **Variable rate shading:** per draw, per primitive and from an attachment.
- **Mesh shading:** no shipping driver has it natively on the 830.

### Cited Findings
- **Hardware format table** ([fd6_format_table.c](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/fdl/fd6_format_table.c)): ETC2, DXT1, DXT3, DXT5, BPTC (including `BPTC_FLOAT` and `BPTC_UFLOAT`) and RGTC1/2 (as `RGTC1_UNORM_FAST` and so on) are `_T_` entries: hardware formats for sampling, not for vertex input or render targets.
- **What Turnip exposes** ([tu_device.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_device.cc)):
  - `features->textureCompressionETC2 = true; features->textureCompressionASTC_LDR = true; features->textureCompressionBC = !pdevice->info->props.is_a702;`, with the comment "no BC6H & BC7 support on A702";
  - `textureCompressionASTC_HDR = pdevice->info->props.has_astc_hdr`, which `a7xx_base` sets true for the 830.
- **Qualcomm:**
  - "Adreno GPUs support both HDR and LDR profiles for ASTC";
  - its texture-compression list includes "BC - Block Compression (for DirectX)" ([overview](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/overview.md), 22 Sep 2026).
- **The probe container** set `WRAPPER_EMULATE_BCN=3`, `WRAPPER_BCN_GPU=0`, `WRAPPER_USE_BCN_CACHE=1` and `WRAPPER_ASTC_BLOCK=8x8` ([probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)).
- **Sparse resources:**
  - Turnip: `device->has_sparse = kgsl_is_virtual_bo_supported(fd);` ([tu_knl_kgsl.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_knl_kgsl.cc));
  - the Fold 7: "tiled resources tier 2", "tiled (reserved) buffer: ok; tiled texture: ok" ([probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt), 2 Dec 2026).
- **Ray tracing in Mesa:**
  - `a7xx_gen3` (A750 and A830) has `has_ray_intersection = True` and `has_sw_fuse = True` ([freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py));
  - freedreno_dev_info.h: "Whether the ray_intersection instruction is present." and "Whether features may be fused off by the SW_FUSE. So far, this is just raytracing.";
  - tu_device.cc: "If it does have a fuse, enable raytracing if the fuse is set and we have ray_intersection". It then exposes `KHR_acceleration_structure` and `KHR_ray_query`.
- **Qualcomm on ray tracing:**
  - "Real-time Hardware-Accelerated Ray Tracing with Global Illumination" ([8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf));
  - A8x guidance: "The optimal ray query subgroup size on A8x is 64"; acceleration-structure builds per call "On A8x, this number is 32"; a "BVH | 128 bit" texture format ([spec sheets](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/spec_sheets.md), 22 Sep 2026).
- **Third-party ray tracing** ([airidosas252 README](https://raw.githubusercontent.com/airidosas252/turnip-patches/main/README.md)): "0026 ray_stack ir3/isa: A8XX `ray_stack` instruction"; "Hardware BVH traversal step, 10 to 17% faster"; "Ray stack in GMEM, up to 2x faster". Tested on the X2-90 and 840.
- **The Fold 7's DirectX 12 features:** "ray tracing tier 0.0, mesh shader tier 0, sampler feedback tier 90, variable shading tier 2, render passes tier 0"; "rasterizer-ordered views no, conservative rasterization tier 2"; "barycentrics no"; native shader model 6.6 ([probe](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)).
- **Variable rate shading:**
  - Mesa `a7xx_base` has `has_attachment_shading_rate` and `a7xx_gen3` has `has_primitive_shading_rate`;
  - Qualcomm: "VRS is exposed through the VK_KHR_fragment_shading_rate extension" ([best practices](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md));
  - the 840 brief lists "Auto Variable Rate Shading".
- **Mesh shading:**
  - the 840 brief: "Support for Mesh Shading allows developers to group geometry more efficiently" ([Gen 5 brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf));
  - Qualcomm's mesh guidance: `requiredSubgroupSize` "On A7x and A8x, this number is 64"; a slowdown "every time a mesh shader payload exceeds a multiple of 32kB" (spec sheets);
  - the repository's driver notes ([driver-mesh notes](../../fps/notes/ocarina-adreno830-driver-mesh.md)):
    - the June 2026 stock Qualcomm build seen on another Fold 7 and on Galaxy S25 phones (512.800.64) has no `VK_EXT_mesh_shader` (Summary items 1–2);
    - Qualcomm's 891.14 has none on an 830 either (row adreno830-driver-mesh-10);
    - the Turnip builds that advertise it do it "by compute emulation inside the driver" (item 4, row 14).
- **Vertex cache:** "On A7x, the vertex cache size is 32 4D vertices" (spec sheets; the A8x figure is not given).

### Inferences
- **PC games under Wine:** with Turnip, BCn textures can be sampled directly. That avoids decoding at upload time and the memory growth it causes.
  - By the formats' definitions (not sourced here), a BC1 block of 4×4 texels takes 8 B and a BC7 block 16 B, against 64 B decoded to RGBA8. So decoding grows texture memory 8× for BC1 and 4× for BC7.
  - Whether GameNative's wrapper actually emulates BCn when the Turnip it wraps reports native BC is unknown. The meaning of `WRAPPER_EMULATE_BCN=3` was not read.
- **GTA V Enhanced (DirectX 12):** tiled resources are created on Turnip, and binding them is untested, as the probe maps no tile (*corrected 5 Dec 2026, chain-inbox GRD7, GRL5: it said they work*). On Qualcomm's own driver, sparse images lose UBWC; Turnip is unchecked.
  - With ray tracing tier 0.0 on the tested driver, no DirectX ray tracing is available. Ray-traced options must stay off.
- **Ocarina (Banana Native):** ASTC LDR and HDR are native, so ASTC textures need no transcoding on the 830.
  - No driver gives the 830 a hardware mesh path, so on this phone there is nothing to switch to.
- **Variable rate shading:** it switches off UBWC on Qualcomm's driver (`VK_KHR_fragment_shading_rate` is in the list). Its gain has to beat the lost compression.

### Gaps
- Whether Qualcomm's own Vulkan driver 512.800.39 on the Fold 7 reports `textureCompressionBC` was not checked.
- Whether the Fold 7's ray-tracing software fuse is set (KGSL reports it to Turnip) is unknown. So is which ray-tracing extensions Turnip Gen8 V30 exposes.
- Whether the 830 has the `ray_stack` instruction that the third-party patches use on A8XX is unknown; they were tested on the X2-90 and 840 only.

## 7. Peak rates at 1.2 GHz

### Takeaway
- Primary sources pin only the clocks, the tile memory and the DRAM requests.
- FP32 is about 3.69 TFLOPS at 1.2 GHz if the aggregators' 1,536 lanes is right, and FP16 up to about twice that by Qualcomm's general guidance.
- Pixel and texel rates are not public. Measure on the phone.

### Cited Findings
- **Clocks:** 1,200 MHz top for `FC_AC`, the Fold 7's table (C09, C11); 1,100 MHz for `FC_AA`/`FC_AB` (C10).
- **ALUs and TFLOPS:**
  - 1,536 "Pipelines" ([Notebookcheck](https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html));
  - 3.38 TFLOPS ([HMC-Tech](https://hmc-tech.com/gpus/qualcomm-adreno-830-vs-qualcomm-adreno-530)) against 1.79 TFLOPS at 1.10 GHz ([CPU-Monkey](https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_830)).
- **16-bit maths:** "twice the performance" in fragment shaders ([Qualcomm best practices](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md)).
- **Generation claim:** "40% Adreno GPU performance improvement and 40% greater power efficiency" ([8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf)).
- **For-Galaxy benchmark:** "upwards of a 6% lead in Geekbench 6.3 Vulkan" for the for-Galaxy part ([Notebookcheck news](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-for-Galaxy-falls-short-in-early-CPU-and-GPU-benchmarks.951471.0.html), 23 Jan 2025).
- **Memory:** 4 channels; the GPU's highest request 4,761 MHz (C56).

### Inferences
- **FP32:** 1,536 lanes × 2 FLOP per fused multiply-add × 1.2 GHz = **3.69 TFLOPS**; 3.38 at 1.1 GHz. Every step is in Table 3. These are peaks: the phone holds lower steps once warm (report 12).
- **FP16:** if it runs at 2×, about 7.4 TFLOPS at 1.2 GHz. Mesa's comment ties the higher 16-bit rate to 128-wide waves on the X1-85, and the A8xx has none, so the A8xx 16-bit rate is open.
- **The aggregators' conflict:** HMC-Tech's 3.38 TFLOPS equals 1,536 × 2 × 1.1 GHz, so it assumes the same 1,536 lanes. CPU-Monkey's 1.79 TFLOPS at 1.10 GHz implies about 814 lanes, which fits no driver data (6 SPs).
- **The 1,200 MHz gain:** the clock gives at most +9 % (1,200 ÷ 1,100). Notebookcheck's early Vulkan result (+6 %) fits that.

### Gaps
- Pixel fill rate (Gpixel/s), texel rate (Gtexel/s), texture units and render outputs per CCU: no source.
- The real FP32, FP16 and INT32 throughput on the Fold 7: no measurement. vkpeak or clpeak from a cool start would give it.

## 8. Generations: what changed from the Adreno 750, what the 840 added, and the X1-85

### Takeaway
**The 830 is the first A8xx.** Against the 750 it has:
- four times the tile memory (12 against 3 MiB) in three slices;
- no 128-wide waves (paired 64-wide waves instead);
- UBWC 5.0 instead of 4.0;
- huge tiles;
- twice the direct-mode colour cache per CCU;
- new power features (CLX, thermal mitigation in the GMU).

It keeps the 750's ray-intersection instruction, the AQE and LPAC.

**The 840 then adds:**
- 18 MB of tile memory;
- a larger register file in Mesa's model;
- clock control in the GMU;
- UBWC mode 6;
- slice fusing;
- mesh shading in Qualcomm's driver.

### Cited Findings
- **The 750** (KGSL `gen7_9_0`):
  - `.gmem_size = 3 * SZ_1M`;
  - features include `ADRENO_AQE`, `ADRENO_LPAC` and `ADRENO_DMS`; no CLX and no thermal mitigation in the GMU;
  - `aqefw_name = "gen70900_aqe.fw"`; `ctxt_record_size = (4208 * SZ_1K)` ([KGSL adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h)).
- **The 750 in Mesa:** `[a7xx_base, a7xx_gen3]` (ray intersection, 128-wide waves allowed), 3 MiB, 6 CCUs, largest tile 2,016×2,032 px; direct-mode colour cache 64 KiB per CCU (`a7xx_base`) against 128 KiB in `a8xx_gen1` ([freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py)).
- **UBWC:** `qcom,sm8650` → `ubwc_4_0_hbb16`; `qcom,sm8750` → `ubwc_5_0_hbb16` ([Linux ubwc_config.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/ubwc_config.c)).
- **Qualcomm on the 830:** "Newly minted … sliced architecture"; "40% Adreno GPU performance improvement and 40% greater power efficiency" ([8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf)).
- **The 840 in the drivers:**
  - KGSL `gen8_2_1`: `0x44050a01`, "Adreno840", 18 MB, UBWC mode 6, `gen80200_aqe.fw`, context record 19,708 KiB; `gen8_2_0` adds `ADRENO_GMU_BASED_DCVS`;
  - Mesa `a8xx_gen2`: `reg_size_vec4 = 128`, direct-mode depth cache 192 KiB (three quarters), `has_fs_tex_prefetch = False`; a 3-slice entry with 18 MiB and 6 CCUs, and a "2 slice configuration of a840" with 12 MiB and 4 CCUs ([freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py)).
- **The 840 in Qualcomm's brief** ([Gen 5 brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf)):
  - "Adreno HPM, provides 18 MB of dedicated memory";
  - "Tile Memory Heap maximizes the impact of Adreno RAM";
  - "Support for Mesh Shading allows developers to group geometry more efficiently";
  - "introduction of Adreno High Performance Memory (HPM) and support for next-gen gaming features, like Tile Memory Heap and Mesh Shading";
  - "23% increase in overall performance and a 20% reduction in power consumption";
  - "Part Number: SM8850-AC, SM8850-1-AD".
- **The 840 in the press:**
  - "The Adreno 840 has a maximum GPU clock of 1.20GHz, up 100MHz from the Adreno 830" ([TweakTown](https://www.tweaktown.com/news/107876/qualcomm-intros-snapdragon-8-elite-gen-5-up-to-4-6hz-boost-dubbed-fastest-mobile-cpu/index.html), about 25 Sep 2025);
  - TechTimes says the Gen 5 is on "N3E (3nm)" ([TechTimes](https://www.techtimes.com/articles/327921/20260923/snapdragon-8-elite-gen-6-hits-5ghz-how-qualcomm-split-its-flagship-two.htm), 23 Sep 2026).
- **Tile Memory Heap on the 830:**
  - Qualcomm: "A8x: On a deferred rendering implementation, we were able to achieve an over 29% bandwidth reduction using VK_QCOM_tile_memory_heap." ([spec sheets](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/spec_sheets.md), 22 Sep 2026);
  - on 830 phones, `VK_QCOM_tile_memory_heap` and `VK_QCOM_tile_shading` are listed among "Extensions only in v891.14", not in 512.800.39 ([W12](../../12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md), fauxvkdb, read 2 Dec 2026).
- **The X1-85:**
  - Mesa puts it in the same entry as the A740 (`[a7xx_base, a7xx_gen2]`, 3 MiB, 6 CCUs), with no `ray_intersection` (that comes with `a7xx_gen3`);
  - Qualcomm's X Elite page lists "DirectX 12" and up to 1.5 GHz on the top SKUs ([Qualcomm X Elite](https://www.qualcomm.com/laptops/products/snapdragon-x-elite), search snippet).

### Inferences
- **Where the 830's gain over the 750 comes from:** with the same 6 CCUs and SPs in Mesa, it must come from the clock, from far fewer tiles (4× GMEM) and from shader-core changes. The 750's clock and ALU count were not researched.
- **What the 840 has that the 830 cannot get from a driver:** 18 MB of tile memory, 33 % more registers per SP in Mesa's model (128 against 96 vec4), GMU clock control and UBWC 6. These are hardware.
- **Tile Memory Heap is a driver feature on the 830.** The 840 brief presents it as new, but Qualcomm's 891.14 driver exposes it on 830 phones. The Fold 7 would need a newer Qualcomm driver, a One UI update (repository decision: do not update yet).
- **The X1-85 is a different, older generation (A7xx).** It shows that Qualcomm's DirectX 12 driver on Windows runs on this shader-core family, and that BCn is native on the hardware side.

### Gaps
- The 750's clock and ALU count, and which shader-core changes the A8xx made beyond what the drivers show.
- Whether `VK_QCOM_tile_memory_heap` appears on the Fold 7 after an official One UI driver update.

## 9. Worked implications: tiles, direct against tiled rendering, memory traffic, DirectX wave size

### Takeaway
- At the inner screen, a plain frame is 4 tiles, an HDR frame 6, and MSAA 4x 15.
- At 1280×720 a plain frame is 1 tile, and at 1920×1080 it is 2 with no binning pass.
- Turnip renders directly when a pass draws little but would have to load and store its attachments anyway.
- Frame-buffer traffic is a small share of bandwidth except with MSAA in direct mode.
- DirectX wave operations should assume 64 lanes.

### Cited Findings
- **Tile counts:** Table 4, from Turnip's layout and tile search ([tu_pass.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_pass.cc), [tu_util.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_util.cc)) with Mesa main's A830 values. No binning pass at 2 tiles or fewer.
- **Turnip's choice rule** ([tu_autotune.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_autotune.cc)): direct when its traffic ≤ (11 × tiled load and store traffic + draw traffic) ÷ 10.
- **Qualcomm's direct-mode triggers and MSAA advice:** question 4.
- **The probe:** "lanes 64-128" on Turnip Gen8 V30. Current Turnip on A8xx has no 128-wide mode (question 2).

### Inferences
- **A light pass, tiled or direct?** Take a full-screen post-process at 1920×1080 that loads and stores one RGBA8 target, drawing each pixel once (4 B write).
  - Tiled estimate: 1.1 × (4 + 4) B × 2.07 Mpx + 0.1 × 8.3 MB ≈ 19.1 MB.
  - Direct estimate: the draw's own traffic, about 4 B × 2.07 Mpx ≈ 8.3 MB.
  - Turnip renders it directly.
- **A heavy pass?** A scene pass with depth, overdraw 3 and a colour store.
  - Draw traffic: about 3 × 12 B × 2.07 Mpx ≈ 75 MB.
  - Tiled estimate: 1.1 × 4 B × 2.07 Mpx + 0.1 × 75 MB ≈ 16.6 MB.
  - Turnip tiles it.
  - Rough: Turnip's per-sample cost term was not read in detail.
- **Translation layers and load/store.** DXVK and VKD3D-Proton often have to load and store attachments, because DirectX does not say when contents can be discarded. That makes light passes go direct under this rule, while heavy scene passes still tile.
- **The four kinds of frame:**
  - GTA V-class deferred G-buffers (about 20 B per pixel): 2 tiles at 1280×720, 5 at 1920×1080, 9 at the inner screen.
  - HDR lighting (12 B/px): 2, 3 and 6 tiles.
  - Dolphin at 2× internal resolution (about 1280×1056, twice the GameCube's 640×528 frame buffer; that size is general knowledge, not checked here): 2 tiles with no binning pass at 8 B per pixel, 3 tiles with binning at 3×.
  - Banana Native at 1920×1080 with a plain colour and depth pass: 2 tiles.
- **More tiles cost geometry, not memory.** Each extra tile re-processes the geometry that touches it ("the full triangle will be rasterized per tile").
- **Memory traffic (Table 6):** a tiled frame that stores only colour costs 1.03 GB/s at 60 fps at the inner screen (1.4 % of 76 GB/s). Direct rendering with overdraw 2 costs 8.25 GB/s (11 %). MSAA 4x in direct mode costs 38 GB/s (50 %).
  - This is why the 12 MiB matters: it keeps MSAA and overdraw on the chip.
  - It is also why MSAA 4x in tiled mode, at 15 tiles, trades memory traffic for geometry work.
- **DirectX wave size.** Under current Turnip, VKD3D-Proton would report `WaveLaneCountMin = WaveLaneCountMax = 64`, and code tuned for AMD's wave64 fits.
  - Under Turnip Gen8 V30 the game is told 64–128. If V30 then compiles some shaders as 128-wide on a chip with no 128-wide mode, wave-dependent shaders could compute wrong results (a risk, not shown).
  - Rerunning the probe with another Turnip (the planned V38 comparison run, or any build from current Mesa main) should print "lanes 64-64" if that build carries Mesa main's A8xx table.

### Gaps
- Qualcomm's own driver's tile sizes for the same frames (Banana Native on the system driver) cannot be computed. Its heuristics are not public.
- Real per-frame traffic needs GPU counters (Turnip's autotune debug logs, or Snapdragon Profiler). None were collected.

## What the Fold 7 can use

The first four items are settings to try; the rest are measurements and rules.

1. **Try Turnip's LRZ again (GTA V and the DirectX 12 probe).**
   - The probe container ran `TU_DEBUG=noconform,nolrz`. Mesa 26.1 re-enabled LRZ for gen8, and Qualcomm says LRZ helps most in tiled rendering.
   - A/B: remove `nolrz` from `TU_DEBUG` in the container's environment variables, from a cool start, changing one thing per run as in `kit/wine/ENHANCED.md` Step 2, item 5.
2. **Test the wrapper's BCn emulation off while the driver is Turnip.**
   - Turnip samples BCn natively; the probe container had `WRAPPER_EMULATE_BCN=3`.
   - First find out what `3` means in GameNative's wrapper, then A/B for memory use and load times.
3. **Pick a newer Turnip than Gen8 V30 once it passes the probe.**
   - Target: "lanes 64-64" in the probe, and a build dated after 20 Nov 2026 (VPC cache fix).
   - The probe itself checks this: its planned comparison run with **Graphics Driver Version** Turnip Gen8 V38 (`ENHANCED.md` Step 2, item 5) prints the "wave ops" line for that build.
4. **Choose render sizes by tile count.**
   - 1280×720 is 1 tile for a plain frame and 2 for a deferred G-buffer; 1600×900 is 2 and 4; 1920×1080 is 2 and 5.
   - The inner screen's native 2184×1968 is 4 and 9.
   - For GTA V, the planned 1280×720 start (`ENHANCED.md`) is the cheapest point.
5. **MSAA:** keep it off or at 2x. 4x at the inner screen is 15 tiles in tiled mode and about 38 GB/s at 60 fps in direct mode. Qualcomm calls 2x "likely to be practically free".
6. **Dolphin (NFL Street):** 2× internal resolution is the sweet spot, 2 tiles with no binning pass. 3× adds a binning pass (3 tiles). This supports the manifest's plan: 2x, with 3x as the A/B.
7. **Banana Native (Ocarina):**
   - Keep render passes at few targets and 8–12 B per pixel. At 1920×1080 that is 2–3 tiles.
   - Prefer 16-bit maths, and keep heavy shaders at or below about 24 vec4 registers to hold 8 waves per SP.
   - On Qualcomm's driver, avoid mutable-format, aliased and sparse images where possible, because they lose UBWC.
8. **Warm phone, smaller frames.** Below 1,050 MHz the GPU also asks for less DRAM bandwidth (about 68 GB/s by default from 967 MHz, 51 GB/s at 734 MHz, at most 51 GB/s from 660 MHz down). When the phone is warm, favour lower resolution and no MSAA. Banana Native F7 build 4's Automatic settings (`research/STATE.md`) already lowers draw distance when warm, which goes the same way.
9. **Read two properties once, on a cool phone.**
   - `KGSL_PROP_IS_AQE_ENABLED` (`0x30`) tells whether the AQE is on.
   - A vkpeak or clpeak run settles FP32 and FP16 (open items).
   - Both need a small native program or a Turnip debug build; no root needed (inferred: Turnip reads KGSL properties from an app's own process).
10. **Do not turn on native mesh shading on the 830.** A Turnip build with airidosas252's patches 0009 and 0014 would enable it by default under KGSL. It was never tested on an 830, and the patch's own reasoning says a missing path hangs the GPU.
11. **GTA V Enhanced (DirectX 12):** tiled resources are created on Turnip; binding them is untested, as the probe maps no tile (*corrected 5 Dec 2026, chain-inbox GRD7, GRL5: it said they work*). Expect no DirectX ray tracing and no mesh shaders with the tested driver; keep ray-traced options off.

## Contradictions with the repository

| File | Said | Now | Source |
|---|---|---|---|
| `kit/wine/results/2026-12-02-d3d12-probe-1.txt` | "wave ops yes (lanes 64-128)" | A correct record of what Turnip Gen8 V30 reported, but the A8xx has no 128-wide mode: "Dual-wave dispatch replaces THREAD128", and current Turnip reports 64–64 | [freedreno_dev_info.h](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.h), [tu_device.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_device.cc), read 3 Dec 2026 |
| same file | "GPU addresses 40 bits per resource, 40 per process" | VKD3D-Proton hard-codes 40 (`/* XXX */`); KGSL's GPU address window ends at 2^39 | [vkd3d-proton device.c](https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/libs/vkd3d/device.c), [kgsl_iommu.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/kgsl_iommu.h) |
| same file | "tile-based no" | VKD3D-Proton hard-codes `TileBasedRenderer = FALSE`; the GPU renders in tiles with 12 MiB of GMEM | same sources |
| `research/10-gemini-fact-check-of-research-archive.md` (raw Gemini, unchecked) | "UBWC v6" for the Adreno 830 | UBWC 5.0 (`qcom,sm8750` → `ubwc_5_0_hbb16`; KGSL `ubwc_mode = 5`); mode 6 is the 840's | [Linux ubwc_config.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/ubwc_config.c), [KGSL adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h) |
| same file | "LPDDR5X-10667 (~85.3 GB/s)" for the Fold 7 | Unverified. The GPU's own highest request is 4,761 MHz (about 76 GB/s); Qualcomm's ceiling is 5,300 MHz (about 85 GB/s); the Fold 7's memory grade is unknown | [Samsung sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi), [8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf) |
| same file | "Vulkan 1.4" | Qualcomm's brief says Vulkan 1.3; the Fold 7's system driver reports Vulkan 1.3.284 (`kit/manifests/oot-switch2.json`); Turnip's version was not checked | [8 Elite brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf), [oot-switch2.json](../../../kit/manifests/oot-switch2.json) |
| same file | "1,536 FP32 ALUs … 3.69 TFLOPS" | The arithmetic is right, but the input has only aggregator support; no primary source | C29–C31 |
| `research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md` (line 65) | KGSL `gen8_0_1` is "chipid 0x44050001, "Adreno830v2"" | Qualcomm's KGSL master read on 3 Dec 2026 has `.gpu_model = "Adreno830"` in `gen8_0_1`, and Samsung's device tree (20 Sep 2026) says "Adreno830"; the string may have changed between the two reads. *Corrected 3 Dec 2026 ([check](verification/silicon-architecture.verify.md), further finding 12):* W5's "chipid 0x44050001, Adreno830v2" matches Samsung's revision-2 device tree (sun-v2-gpu.dtsi lines 9–13), so its name and chip ID are right for this chip's revision 2; only its attribution to KGSL's entry list is wrong: Qualcomm's master gpulist entry says "Adreno830", and Samsung's list holds no model strings | [KGSL adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h), [Samsung sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi) |
| `research/fps/notes/ocarina-adreno830-driver-mesh.md`, claim 31 | The AQE-gated native mesh path: "nothing shows it on an Adreno 830 or an Android kernel" | The AQE itself is enabled in the Android kernel sources for the 830: Qualcomm's and Samsung's KGSL set `ADRENO_AQE` in both 830 entries, name `gen80000_aqe.fw`, and need it at first boot. Still unshown: a native mesh path on the 830 | [KGSL adreno_gen8_hwsched.c](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8_hwsched.c), [Samsung adreno-gpulist.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h) |
| same file, claim 46 | Mesh shading on the 8 Elite Gen 5 was an unverified lead | Qualcomm's Gen 5 brief: "Support for Mesh Shading allows developers to group geometry more efficiently" (vendor-statement) | [Gen 5 brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf) |
| `research/08-claude-build-plan-fold7-runtime-layer.md`, line 133 | A 25 Nov 2026 issue claims the A830 shares a native mesh path with the 8 Elite Gen 5 (unverified) | Still unverified. What the two share is the AQE hardware family; their AQE firmware files differ (`gen80000_aqe.fw` against `gen80200_aqe.fw`) | [KGSL adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h) |

**Outside the repository:**
- Notebookcheck's Adreno 830 page calls the 12 MB "L2 cache": it is GMEM.
- The same page lists the 8 Elite for Galaxy at 1,100 MHz. Samsung's tree and Notebookcheck's own news say 1,200 MHz.

## Dead ends

- **gitlab.freedesktop.org (Mesa's home):** refused by the session's proxy (403, policy). Not retried, per the proxy rules. Mesa was read from the GitHub mirror `chaotic-cx/mesa-mirror` (main); the `mesa3d/mesa` and `Mesa3D/mesa` paths on GitHub returned 404.
- **The GitHub API and atom feeds:** refused ("GitHub access to this repository is not enabled for this session"). So no commit dates for the KGSL, Linux, Mesa or vkd3d-proton files: all are "read 3 Dec 2026".
- **Qualcomm's PDFs:** curl was refused (CONNECT 403); the research fetch tool read them.
- **Pages that could not be read:**
  - Geekbench browser: 403;
  - TechInsights: page body not exposed, title only;
  - developer.qualcomm.com Game Developer Guide: needs JavaScript.
- **No public figure anywhere read** for texture units, render outputs, L1 or UCHE sizes, or the Adreno 830's integer rate.
- **The AQE acronym:** not expanded in any source read.
- **Patents:** Qualcomm patent US9928565B2 ("Flex rendering…") turned up in searches. It was not read and is not used.
- **Unverified leads, not used:**
  - an AnandTech forum post putting the 8 Elite's GPU at about 23 mm² from die shots ([post](https://forums.anandtech.com/threads/qualcomm-snapdragon-thread.2616013/post-41314134));
  - a Geekbench snippet calling it a "12-compute-unit Adreno 830";
  - memory speeds quoted for other Galaxy phones: 10.7 Gbps (GSMArena snippet) and 8.5 Gbps (SamMobile snippet), which disagree with each other and are not for the Fold 7.

## Open questions

1. **The real FP32 and FP16 throughput** at 1,200 MHz on a cool Fold 7 (vkpeak or clpeak). This settles the 1,536-lane question.
2. **Is the AQE on?** Read `KGSL_PROP_IS_AQE_ENABLED` once on the phone. Then: does the 830's `gen80000_aqe.fw` accept the mesh packet `0x7a`? Nobody has tested that.
3. **Which Mesa does GameNative's Turnip Gen8 V30 carry?** Does it compile 128-wide shaders on the A830? Does V38 report 64–64?
4. **What does the wrapper do with BCn on Turnip?** The meaning of `WRAPPER_EMULATE_BCN=3`, and whether the emulation is skipped when the driver reports native BC.
5. **Does Qualcomm's own driver 512.800.39 report `textureCompressionBC`,** and what subgroup sizes does it report on the 830?
6. **The Fold 7's memory:** the part and speed grade (LPDDR5X-9600 or -10667). None of the sources read for these notes gives them.
7. **The default of Turnip's `allow_concurrent_binning`,** and whether concurrent binning runs on A8xx under KGSL in GameNative's builds.
8. **How GMEM is split across the three slices,** and whether a tile is rendered by one slice or by all.
9. **Is the ray-tracing fuse set on the Fold 7?** Which ray-tracing extensions does each Turnip build expose here? *Corrected 3 Dec 2026 ([custom-drivers check](verification/custom-drivers.verify.md), "Added 3 Dec 2026", item 15; chain D12.73):* most likely on **[inferred]**: V30's source (mesa-tu8 at `d185f62a24`) offers the A830's ray queries only if KGSL reports the fuse on, and otherwise, or if the query fails, ends the GPU name " (raytracing disabled)" **[doc]**; the probe's name on the phone, "Adreno (TM) 830 ()", lacks that suffix **[F7]**. A direct read (the Adreno 830 report's test 9) is still to come.
10. **Pixel and texel rates, texture units per SP, and the UCHE and L1 sizes.**
11. **Which KGSL entry and chip ID the Fold 7's kernel uses:** `gen8_0_0` with `0x44050000` (the S25+ base device tree), or `0x44050001` (what the probe's device ID suggests). Both entries have the same features. *Corrected 3 Dec 2026 ([check](verification/silicon-architecture.verify.md), further finding 12; chain L11.26):* narrowed. Samsung's tree gives revision 1 `gen8_0_0` with `0x44050000` and revision 2 `gen8_0_1` with `0x44050001`, and only revision 2 fits the phone's logged 1,200 and 160 MHz steps, so `0x44050001` is very likely **[inferred]**. The probe's `0x0001` stays a lead. A Vulkan read of the device ID on the phone settles it (the Adreno 830 report's test 1).

## Sources

Code was read on 3 Dec 2026 at the branch tip of that day, unless a commit is given. The GitHub API was blocked, so commit dates are unknown.

**Qualcomm KGSL** (github.com/qualcomm-linux/kgsl, branch master), read 3 Dec 2026:
- [adreno-gpulist.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h)
- [adreno.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.h)
- [adreno.c](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.c)
- [adreno_gen8.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.h)
- [adreno_gen8.c](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8.c)
- [adreno_gen8_hwsched.c](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno_gen8_hwsched.c)
- [kgsl_iommu.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/kgsl_iommu.h)
- [include/uapi/linux/msm_kgsl.h](https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/include/uapi/linux/msm_kgsl.h)

**Samsung SM8750 kernel source**, a GitHub mirror of the Galaxy S25+ (pa2q) source at commit 72b1dfe, 20 Sep 2026. Per W5 it is a common SM8750 tree with Fold 7 (q7q) folders.
- [graphics-kernel/adreno-gpulist.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h)
- [graphics-kernel/adreno.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/adreno.c)
- [graphics-kernel/include/uapi/linux/msm_kgsl.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/include/uapi/linux/msm_kgsl.h)
- [graphics-devicetree/gpu/sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi)
- [graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi)

**Mainline Linux** (torvalds/linux, branch master), read 3 Dec 2026:
- [drivers/gpu/drm/msm/adreno/a8xx_catalog.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_catalog.c)
- [adreno_gpu.h](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/adreno_gpu.h)
- [a8xx_gpu.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a8xx_gpu.c)
- [a6xx_gpu.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/a6xx_gpu.c)
- [adreno_gpu.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/gpu/drm/msm/adreno/adreno_gpu.c)
- [drivers/soc/qcom/llcc-qcom.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/llcc-qcom.c)
- [drivers/soc/qcom/ubwc_config.c](https://raw.githubusercontent.com/torvalds/linux/master/drivers/soc/qcom/ubwc_config.c)

**Mesa** (the GitHub mirror chaotic-cx/mesa-mirror, branch main), read 3 Dec 2026:
- [common/freedreno_devices.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_devices.py)
- [common/freedreno_dev_info.py](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.py)
- [common/freedreno_dev_info.h](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/freedreno_dev_info.h)
- [common/fd6_gmem_cache.h](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/common/fd6_gmem_cache.h)
- [fdl/fd6_format_table.c](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/fdl/fd6_format_table.c)
- [ir3/ir3.c](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/ir3/ir3.c)
- [ir3/ir3_compiler.c](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/ir3/ir3_compiler.c)
- [vulkan/tu_device.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_device.cc)
- [vulkan/tu_knl_kgsl.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_knl_kgsl.cc)
- [vulkan/tu_pass.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_pass.cc)
- [vulkan/tu_util.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_util.cc)
- [vulkan/tu_cmd_buffer.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_cmd_buffer.cc)
- [vulkan/tu_autotune.cc](https://raw.githubusercontent.com/chaotic-cx/mesa-mirror/main/src/freedreno/vulkan/tu_autotune.cc)

**vkd3d-proton** (HansKristian-Work/vkd3d-proton, branch master), read 3 Dec 2026:
- [libs/vkd3d/device.c](https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/libs/vkd3d/device.c)

**airidosas252/turnip-patches** (third party, untrusted; branch main):
- [README.md](https://raw.githubusercontent.com/airidosas252/turnip-patches/main/README.md), read 3 Dec 2026; its base commit is from 20 Nov 2026
- [patch 0009](https://raw.githubusercontent.com/airidosas252/turnip-patches/main/patches/mesh_shader/0009-tu-Use-the-native-mesh-path-only-when-the-kernel-ena.patch), dated 25 Oct 2026

**Qualcomm documents:**
- [Snapdragon 8 Elite Platform Product Brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf), ©2024
- [Snapdragon 8 Elite (SM8750-3-AB) Product Brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-SM8750-3-AB-Product-Brief.pdf), 87-86431-1 Rev B, date not shown
- [Snapdragon 8 Elite Gen 5 Product Brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf), 87-93124-1 Rev B, date not shown
- "Adreno GPU on Mobile: Best Practices", 80-78185-2, "Last Published: Sep 22, 2026": topics [spec_sheets](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/spec_sheets.md), [mobile_best_practices](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md) and [overview](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/overview.md)
- [Snapdragon X Elite page](https://www.qualcomm.com/laptops/products/snapdragon-x-elite) and a [reseller copy of its product brief](https://connection.com/media/ad1fdbdo/snapdragon-x-elite-product-brief.pdf): search snippets only, dates unknown

**Press and aggregators:**
- Notebookcheck, [Qualcomm Adreno 830](https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html): published 26 Oct 2024, modified 29 May 2025
- Notebookcheck, [Snapdragon 8 Elite for Galaxy falls short in early CPU and GPU benchmarks](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-for-Galaxy-falls-short-in-early-CPU-and-GPU-benchmarks.951471.0.html): 23 Jan 2025, modified 5 Oct 2026
- Notebookcheck, [Adreno X1-85](https://www.notebookcheck.net/Qualcomm-Adreno-X1-85-4-6-TFLOPS-GPU-Benchmarks-and-Specs.850228.0.html): search snippet, date unknown
- GSMArena, [Galaxy Z Fold7 review, page 4](https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php): 2025, quoted from W5
- Android Authority, [Snapdragon 8 Gen 5 vs 8 Elite Gen 5](https://www.androidauthority.com/snapdragon-8-gen-5-vs-8-elite-gen-5-3618967/): 26 Nov 2025
- Android Authority, [The Snapdragon 8 Elite Gen 6 Pro could get a hefty GPU upgrade](https://www.androidauthority.com/snapdragon-8-gen-6-pro-gpu-upgrade-leak-3694681/): 5 Aug 2026
- TweakTown, [Qualcomm intros Snapdragon 8 Elite Gen 5](https://www.tweaktown.com/news/107876/qualcomm-intros-snapdragon-8-elite-gen-5-up-to-4-6hz-boost-dubbed-fastest-mobile-cpu/index.html): about 25 Sep 2025
- TechTimes, [Snapdragon 8 Elite Gen 6 hits 5 GHz](https://www.techtimes.com/articles/327921/20260923/snapdragon-8-elite-gen-6-hits-5ghz-how-qualcomm-split-its-flagship-two.htm): 23 Sep 2026
- TechInsights, [Snapdragon 8 Elite SM8750 … TSMC N3E](https://www.techinsights.com/ja/node/59746): title only, date unknown
- [HMC-Tech](https://hmc-tech.com/gpus/qualcomm-adreno-830-vs-qualcomm-adreno-530) and [CPU-Monkey](https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_830): dates unknown

**Repository** (paths relative to this file):
- [kit/wine/results/2026-12-02-d3d12-probe-1.txt](../../../kit/wine/results/2026-12-02-d3d12-probe-1.txt): the Fold 7, 2 Dec 2026
- [kit/wine/ENHANCED.md](../../../kit/wine/ENHANCED.md): the probe's settings
- [kit/manifests/oot-switch2.json](../../../kit/manifests/oot-switch2.json): the system driver 0x80320027, Vulkan 1.3.284
- [research/STATE.md](../../STATE.md): 2 Dec 2026
- [W5](../../12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md), [W6](../../12-fold7-heat-fix/evidence/W6-charging-and-battery-heat.md) and [W12](../../12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md): report 12 evidence
- [research/fps/notes/ocarina-adreno830-driver-mesh.md](../../fps/notes/ocarina-adreno830-driver-mesh.md)
- [research/fps/notes/prior-gtav.md](../../fps/notes/prior-gtav.md)
- [research/02](../../02-cutting-edge-fixes-build-vs-use-roadmap.md), [research/08](../../08-claude-build-plan-fold7-runtime-layer.md), [research/10](../../10-gemini-fact-check-of-research-archive.md) (raw Gemini) and [research/01](../../01-windows-pc-games-on-galaxy-z-fold-7.md)

# The Adreno 830 in the Fold 7: what it can use

> *Corrected 3 Dec 2026:* 58 statements below were overturned by later work; each is marked where it stands.

> 3 December 2026. What the Adreno 830 GPU in the owner's Galaxy Z Fold 7 (SM-F966U1, 16 GB, Snapdragon 8 Elite for Galaxy, Android 16, no root) can use: in GameNative for GTA V Legacy (DirectX 11) and Enhanced (DirectX 12), in Banana Native for Ocarina of Time, in Dolphin for NFL Street Reborn, and in Ship of Harkinian. It covers the chip, the drivers, the translation layers, Android's own graphics features, how to measure the GPU without root, and what is coming.
>
> Built from eight research notes and eight independent fact-checks ([notes/](notes/README.md)). Where a fact-check corrected a note, this report uses the correction. Nothing new was measured on the phone for it.

**How to read the brackets.**
- A bold label says where a number comes from (full table in section 11): **[F7]** the owner's phone, from its own logs or the DirectX 12 probe, and nothing else; **[F7-other, review unit]** or **[F7-other, another unit]** another Galaxy Z Fold 7, never the owner's; **[8E]** another Snapdragon 8 Elite / Adreno 830 device that is not a Fold 7, which the text names; **[other]** different hardware, named; **[doc]** source code, release notes or official documentation; **[vendor]** a vendor about its own product; **[report]** a user report without a stated method; **[inferred]** reasoning from sourced facts; **[lead]** unverified.
- A plain link after a statement names the note or fact-check it rests on, for example [Translation check] (the fact-check of the translation-layers note). The original source follows it.
- Fan-cooled handhelds (the AYN Odin 3 and others) are always named. Their numbers are a ceiling for the first minutes, not what the bare phone holds.

## 1. The short answer

### Per app

1. **GTA V Enhanced (DirectX 12): stay on Turnip, at feature level 12_0.**
   - The DirectX 12 probe of 2 December passed on GameNative's **Wrapper** with **Turnip Gen8 V30** (the set-up record in [`kit/wine/ENHANCED.md`][ENHANCED]). With GameNative's overrides removed it reached **feature level 12_0 and shader model 6.6** **[F7]**. That second pass is the only real measurement in the file; most "create at feature level … ok" lines are not tests (section 4.1).
   - Set **VKD3D Feature Level 12_0**, not GameNative's default 12_1 and never 12_2. 12_1 makes VKD3D-Proton claim rasterizer-ordered views that Turnip does not have; 12_2 claims ray tracing it does not have **[doc]** ([Translation check] 05).
   - The phone's own Qualcomm driver would most likely stop at 11_1 by itself: it has no sparse aliasing, so no tiled resources **[F7]** (log line 141) **[inferred]** ([Stock check] 45–47).
   - No ray tracing and no mesh shaders on either driver **[F7]**. *Corrected 3 Dec 2026 (chain D8.27; section 9.2, test 7):* only Turnip Gen8 V30 was probed, in both passes of one run: tier 0 for both there **[F7]**. The phone's own driver has not been probed, so tier 0 there is likely but **[inferred]**.
2. **GTA V Legacy (DirectX 11): keep GameNative's default for this chip.** Wrapper + Turnip Gen8 V30, DXVK 2.4.1-gplasync with the async cache on **[doc]** ([Translation check] 28; [Emulators check] cross-note 1). Turnip has the graphics pipeline library that DXVK uses against shader stutter; Qualcomm's driver has none **[F7]** (log line 154). Legacy is still blocked by its activation code, not by the GPU (STATE).
3. **Ocarina (Banana Native): nothing in the driver world changes run A.** Keep Game settings › **GPU driver**: **System**. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/java/dev/nxnative/android/GameSettings.java` lines 353 and 427 and `res/values/strings.xml` lines 1051 and 1136, read 3 Dec 2026; chain D3.22):* the path is the game's page (Game settings) › **Performance** › **Speed** › **GPU driver**: leave it on **Recommended (System)** or pick **System (the phone's own driver)**. On an AYN Odin 3 (fan-cooled, same chip) Qualcomm's driver drew Kokiri Forest in about 38 ms of GPU time against 46 ms on Turnip R3 **[8E]** ([Stock] "What the Fold 7 can use" 4). No Turnip has mesh shaders upstream.
4. **NFL Street Reborn (Dolphin): 2609b or newer, Vulkan, system driver first.**
   - 2609b is the first release that works around Qualcomm's colour-shader miscompile on drivers from 512.700 on, which covers the phone's 512.800.39 **[doc]** ([Emulators check] 01–08).
   - The kit's per-game `GFXBackend = Vulkan` line is honoured **[doc]**. Keep **Skip EFB Access from CPU** off for this game.
   - Play on the inner screen, held the way that needs no turn: Dolphin never pre-rotates **[doc]** ([Platform check] pv-23, finding 2). *Corrected 8 Dec 2026 (chain {{ours:L19.27}}, C19.4):* the grip does not choose the direction: set Dolphin's Settings › Config › Interface › Screen Orientation During Emulation to the landscape that needs no turn; holding the phone the other way does not turn Dolphin's picture.
5. **Ship of Harkinian: OpenGL ES 3.0 only.** No driver choice applies. If it opens black, delete `imgui.ini` and keep MSAA at 1 **[doc]** ([Emulators check] 49).

### The five things that matter most

1. **The phone's own driver has never been profiled in public. Record it before any update.**
   - Its 1 December log names build **4316f069ec** of 25 April 2025 (512.800.39, `0x80320027`) **[F7]**. FauxVkDB holds ten stock builds for this GPU and not this one **[doc]** ([Horizon check] finding 1).
   - One UI 9 would bring Android 17's loader (six presentation extensions), one driver extension and a newer shader compiler, and no new GPU features (section 7). The update is one-way and empties Banana Native's pipeline cache (STATE). The GPU gives no reason to update.
2. **The probe passed on Turnip, not on "the Fold 7's driver".** Three repository lines say otherwise (STATE, ENHANCED.md, the probe's README); section 10 lists the fixes. *Corrected 3 Dec 2026 ([STALE-FIXED.md](../STALE-FIXED.md), the ENHANCED.md, STATE.md and probe README rows; chain D8.27):* all three have since been fixed and name Turnip Gen8 V30 behind the Wrapper. The chain's D8.13 is replaced by D8.27, which gives that set-up as recorded and says the probe's file itself names no driver.
3. **GameNative's default Turnip, V30 of 1 May 2026, differs from current Mesa in three ways that can matter** **[doc]** ([Custom check]; [Silicon check]):
   - it turns on 128-wide waves, which a third-party test found gives wrong subgroup results on an Adreno 830 **[report]**;
   - it runs concurrent binning, which upstream switched off because "it regresses performance on desktop games";
   - it lacks the KGSL fix for zero-timeout waits (Mesa MR 44838, 8 October 2026).

   Each can be tested without building anything (section 9, tests 8, 12 and 13). *Corrected 3 Dec 2026 (chain D17.44):* test 12 only by an untested route, since GameNative's `TU_DEBUG` pick-list has no `nocb` (section 9.3).
4. **Check the F7 GameNative build's first log for "Found no drivers".** Its base, `c1dc119`, uses GameNative's 20261127 wrapper archives. On 1 December a fork found one of them failing to load the driver on a Samsung Galaxy Tab S12+ (Android 16, a Mali GPU) **[report]**. The archive an Adreno phone uses is a different file, and nobody has tested it ([Horizon check], "What the Fold 7 can use" item 2). If the line appears, keep GTA V in the official app. *Corrected 5 Dec 2026 (chain D16.51):* the Adreno archive in `c1dc119` and the 1.4.2 prerelease carries the same `libandroid.so` dependency, and GameNative's own fix, #2562 (4 Dec, on master, in no tag yet), says game processes on Samsung and Xiaomi devices cannot load it: rebuild the F7 app on master, at or after `27468b6`, before its first game start.
5. **Most GPU state is probably readable without root, but nobody has shown it on this chip.** *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* on this phone's firmware the adb shell cannot read the GPU clock (`gpuclk`): `f7 doctor` found it unreadable on 2 Dec **[F7]**; the other KGSL files were not reported one by one. Apps read the clock and its cap on this phone **[F7]**. A one-minute adb test settles what the shell can read (section 6). Two pitfalls: every reader shares one busy window, and a heat cap can hold the GPU while every cooling device reads 0.

## 2. The chip

**The result.** A 12 MiB tile memory, a 1,200 MHz top clock in 15 steps, 64-wide waves in Mesa, UBWC 5 compression and about 76 GB/s of memory bandwidth at the GPU's top request. The ray-tracing hardware is one instruction behind a fuse. What the newer Adreno 840 adds cannot come from a driver update.

### Identity

- **Name and ID.** Qualcomm's kernel GPU driver (KGSL) names entry `gen8_0_1`, chip ID `0x44050001`, "Adreno830". Samsung's device tree gives chip ID `0x44050000` **[doc]** ([Silicon check] C01–C05). *Corrected 3 Dec 2026 ([Silicon check] finding 12; chain D11.46):* Samsung's shared SM8750 tree (Galaxy S25 and S25+, three releases, GPU files identical) gives both IDs. Chip revision 1 (version `0x10000`) gets `gen8_0_0`, "Adreno830", `0x44050000` (sun-gpu.dtsi). Revision 2 (`0x20000`) gets `gen8_0_1`, "Adreno830v2", `0x44050001` (sun-v2-gpu.dtsi lines 9–13), and its node 5 holds the 15 steps from 1,200 to 160 MHz **[doc]**.
  - Which ID the Fold 7 itself reports is open. A plain Vulkan read of the device ID on the phone settles it. *Corrected 3 Dec 2026 (chain L11.26, D11.46, D11.47):* most likely `0x44050001`, revision 2 **[inferred]**: the phone's logged 1,200 and 160 MHz sit together only in revision 2's node 5 **[F7]**, and another owner's Fold 7 (an SM-F966U) is in FauxVkDB under GPU ID 5143-44050001 **[F7-other, another unit]**. Test 1's vkjson settles it (section 9).
  - "Adreno830v2" is not KGSL's name: KGSL master says "Adreno830", and its fallback format would give "Adreno6850v2" **[doc]** ([Silicon check], corrected statement 4). Phones do print such strings, though: a Galaxy S25 read `gpu_model` as "Adreno830v21200000000" **[report]**, and DroidDeck reports show "Adreno830v2" **[report]** ([Power check] 56–57; [Emulators check] 35). *Corrected 3 Dec 2026 ([Silicon check] finding 12: adreno.c lines 1024–1058, sun-v2-gpu.dtsi lines 9–13):* "Adreno830v2" is revision 2's `qcom,gpu-model` in Samsung's sun-v2-gpu.dtsi, and KGSL returns the device tree's model first (`adreno_get_gpu_model`) **[doc]**. Only Qualcomm's master entry and Samsung's revision-1 file say "Adreno830". So a phone that prints "Adreno830v2" runs a revision-2 set-up **[inferred]**.
- **The part.** The Fold 7 carries the for-Galaxy Snapdragon 8 Elite. That it is the SM8750-AC comes from the press **[report]**. Samsung's 15-step table (node 5) serves both the `FC_AC` code and any chip that matched none of the earlier nodes, so it neither proves nor contradicts that **[doc]** ([Silicon check] C09).

### Clock steps and memory bus

The GPU's 15 steps: 1,200, 1,100, 1,050, 967, 900, 832, 734, 660, 607, 525, 443, 389, 342, 222 and 160 MHz **[doc]** (Samsung's SM8750 tree; [Silicon] Table 2). The phone's logs show the 1,200 MHz top **[F7]** (STATE). The standard 8 Elite stops at 1,100 MHz.

Each step asks the memory (DDR) for a speed. Bandwidth here is the DDR request × 4 bytes × 4 channels **[inferred]**: the arithmetic holds, but that the vote is per channel is the note's reading, not documented ([Silicon] Table 3; [Silicon check] C56–C57):

| GPU step | DDR request | About |
|---|---|---|
| 1,050–1,200 MHz | 4,761 MHz | 76 GB/s |
| 967 MHz | 4,224 (up to 4,761) | 68 GB/s |
| 832–900 MHz | 4,224 | 68 GB/s |
| 734 MHz | 3,187 | 51 GB/s |
| 607–660 MHz | 2,092 | 34 GB/s |
| 389–525 MHz | 1,555 | 25 GB/s |
| 342 MHz | 1,353 | 22 GB/s |
| 160–222 MHz | 547 | 9 GB/s |

What this means:
- **From 1,050 MHz up, only the voltage changes.** The memory bus is already at its top request, so 1,050 → 1,200 MHz buys clock at the highest voltage corner **[doc]** ([Power] contradictions, W5-12).
- **A hot phone loses memory bandwidth too.** At 160–222 MHz, where the owner's phone sat at thermal status 4 **[F7]**, the GPU asks for a ninth of its top bandwidth.
- **The memory "performance mode" starts lower than the top.** The GPU's DDR vote table sets a performance-mode bit on every DDR level of 2,736 MHz or more, so every step from 734 MHz up carries it by default **[doc]** ([Power check] 25, finding 7).
- **The initial step is 222 MHz** (step 13) **[doc]**.

### Tile memory (GMEM) and how each driver uses it

- **12 MiB of GMEM**, four times the Adreno 750's 3 MiB **[doc]**. Turnip keeps 10,032 KiB of it for tiles **[inferred]**: [`tools/a830_tiles.py`](tools/a830_tiles.py) re-derives Turnip's layout from Mesa's tables.
- **Qualcomm's own driver** chooses between tiled and direct rendering "mid-frame" by its own rules (FlexRender) **[vendor]** ([Silicon] C49; Qualcomm's best-practices guide).
- **Turnip renders DXVK and VKD3D-Proton games directly, not in tiles, by default.** Both upstream Mesa and V30's source set `tu_autotune_algorithm=prefer_sysmem` for engines named DXVK or vkd3d: "DX games almost always tend to prefer SYSMEM over GMEM" **[doc]** ([Silicon check] C48, statement 9). So the tile counts below do **not** apply to GTA V. A smaller render size still costs less, by pixel count.
- **The tile counts apply to native Vulkan on Turnip:** Dolphin or Banana Native with a Turnip driver.

Tiles per frame for a plain frame (colour + depth, 8 bytes per pixel) and an HDR frame (12 B/px). A star means 2 tiles or fewer, where Turnip runs no binning pass **[inferred]** ([Silicon] Table 4; the tool):

| Frame | 8 B/px | 12 B/px |
|---|---|---|
| Inner screen 2184×1968 | 4 | 6 |
| Cover screen 2520×1080 | 3 | 4 |
| 1920×1080 | 2* | 3 |
| 1280×720 | 1* | 2* |
| Dolphin 2× (1280×1056) | 2* | 2* |
| Dolphin 3× (1920×1584) | 3 | 4 |

MSAA 4x at the inner screen needs 15 tiles at 8 B/px **[inferred]**. The Dolphin frame sizes assume twice and three times a 640×528 frame buffer, which the note did not check.

- **LRZ** (early rejection of hidden pixels) works in direct rendering too, "but typically produces much less performance benefit than with binned rendering" **[vendor]** ([Silicon] C52, section 4).
- **Concurrent binning** runs the binning pass alongside the scene. Upstream Turnip keeps it off by default ("it regresses performance on desktop games") **[doc]** ([Silicon check] C51); V30 runs it wherever its own checks allow (section 3.2).

### Waves, registers and compute

- **Waves are 64 wide in current Mesa.** Mesa's own header says dual-wave dispatch "replaces THREAD128 (supports_double_threadsize) on newer devices", and upstream Turnip reports subgroup sizes 64 to 64 **[doc]** ([Silicon check], cross-note 1).
- **V30 turns 128-wide waves on, on purpose.** Its source branch (whitebelyash/mesa-tu8) sets `supports_double_threadsize = True` for the A8xx, from a commit of 15 April 2026. That is the probe's "wave ops yes (lanes 64-128)" **[F7]**.
- **That setting gives wrong results on an Adreno 830.** Banners-Turnip reports, from an AYANEO Pocket FIT Elite (Snapdragon 8 Elite, Android 16), that with it on, all 660 subgroup and reconvergence compute tests of its sample failed (110 from each of six groups that had failed on its drivers and passed on Qualcomm's); with Mesa's value 629 passed, 20 failed (as on Mesa's own driver) and 11 were not supported, Qualcomm's driver passed all, and speed stayed within ±1.5 % in 10 scenes **[8E]** ([Silicon check] statement 6 and "Re-read 5 Dec 2026"; Banners-Turnip `a8xx_no_double_threadsize.py` and `docs/A8XX_DOUBLE_THREADSIZE.md`). *Device named 5 Dec 2026.*
- **Nothing is lost by going back to 64.** VKD3D-Proton keeps shader model 6.6 when the minimum and maximum wave size are equal: "If minSize == maxSize, we are trivially guaranteed the desired wave size anyways" **[doc]** ([Silicon check] finding 2).
- **Registers.** `reg_size_vec4` is 96 (the 840: 128). A shader using 16 vec4 registers per thread gets 12 waves per shader core, 24 registers 8 waves, 32 registers 6 **[inferred]** ([Silicon] Table 5). Fewer registers mean more waves to hide memory waits.
- **Raw compute has no primary source.** The common 1,536-ALU figure would give 3.69 TFLOPS FP32 at 1.2 GHz, but the ALU count itself comes only from aggregator sites that could not be opened **[lead]** ([Silicon check] C29–C31, statement 12).

### Compression, formats, addresses

- **UBWC 5.** Linux maps `qcom,sm8750` to UBWC 5.0, KGSL's 830 entry has `.ubwc_mode = 5`, and Samsung's tree says 5 **[doc]**. Mode 6 is the 840's. Turnip's code accepts 1.0 to 6.0 ([Custom check] cross-note 2).
  - A Turnip built before Mesa 26.1.0's "Add UBWC_5 and UBWC_6 support" most likely stops at device creation on this kernel **[inferred]** ([Custom check] finding 11).
- **BC (DirectX) texture compression is in the hardware.** Both drivers expose it natively **[doc]**.
- **System cache.** Linux gives the GPU a slice of up to 5,632 KB, plus 512 KB for its page-table walker. No cache ways are reserved for it: it uses shared ways **[doc]** ([Silicon check] C55). Whether the Fold 7's kernel turns the slice on was not read. *Corrected 3 Dec 2026 ([Silicon check] finding 12: llcc-qcom.c lines 434–499, adreno.c lines 1087–1122, adreno_gen8.c lines 1178–1214; chain D11.48):* Samsung's Galaxy S25 and S25+ kernels, whose tree also holds the Fold 7's folders, take both slices at probe (GPU slice 9 of 5,632 KB; walker slice 11 of 512 KB) and turn them on at every GPU start, in `adreno_probe_llcc` and `gen8_start` **[doc]**. The Fold 7's own kernel is unread.
- **Addresses.** KGSL places 64-bit GPU allocations in a window ending at 2^39 and reports a 48-bit device. The probe's "GPU addresses 40 bits" and "tile-based no" are constants hard-coded in VKD3D-Proton, not facts about the chip **[doc]** ([Silicon check] statement 11).

### Ray tracing, mesh shading and the AQE

- **Ray tracing is one instruction (`ray_intersection`), behind a fuse.** Turnip offers ray queries only when the kernel reports ray tracing enabled, and then appends nothing to the device name. When the fuse turns it off, Turnip appends " (raytracing disabled)" **[doc]** ([Silicon check] finding 7; [Custom] claim 13).
  - The probe's adapter name, "Adreno (TM) 830 ()", carries no such suffix. If V30 has that suffix code (it is in mesa-tu8 today) and nothing renamed the adapter (section 4.1), the fuse did not turn ray tracing off **[inferred, weak]**. A Banana Native or Dolphin log on Turnip prints the name and settles it. *Corrected 3 Dec 2026 ([Custom check], "Added 3 Dec 2026", item 15; chain D12.73):* V30 has that code (mesa-tu8 at `d185f62a24`): it offers the A830's ray queries only if KGSL reports the fuse on, and otherwise, or if the query fails, ends the GPU name " (raytracing disabled)" **[doc]**. The probe's name lacks the suffix **[F7]**, so the fuse most likely reads on **[inferred]**. Test 9 still reads it directly.
  - DirectX ray tracing stays at tier 0 either way: VKD3D-Proton needs `VK_KHR_ray_tracing_pipeline`, which neither driver has **[F7]** ([Translation] summary 5). *Corrected 3 Dec 2026 ([Stock], "Inferred cells" and the ray-tracing table; section 9.2, test 7):* the **[F7]** holds for Turnip Gen8 V30 only, the one driver probed (tier 0 in both passes). For the phone's own driver the missing extension is inferred from FauxVkDB's builds of other phones, not read on .39, and that driver has not been probed, so tier 0 there is likely but **[inferred]**.
  - Qualcomm's spec sheet: "The optimal ray query subgroup size on A8x is 64" **[vendor]** ([Silicon check] C66).
- **No mesh shaders in any driver for this phone.** *Corrected 3 Dec 2026 (section 8.3):* none has them natively, but community A8xx Turnip builds such as StevenMXZ's R3 (v40) offer them by emulating them with compute. Qualcomm's stock driver has no `VK_EXT_mesh_shader` **[F7]** (log lines 155–156); upstream Turnip has none **[doc]**. Banana Native draws mesh work through compute on the stock driver **[F7]** (13,871 draws in 6,143 batches, log line 1425).
- **The AQE is switched on in the kernel sources.** It is two helper cores in the command processor: AQE0 serves the binning pipe, AQE1 low-priority compute. Qualcomm's and Samsung's kernel sources enable it on the 830 (`gen80000_aqe.fw`), and while that flag is set the GPU's first boot fails without the firmware **[doc]** ([Silicon] C37; [Silicon check] C33–C34). Not read on the phone itself. The only native mesh path that uses it is a third-party Turnip patch tested on the 840 and X2-90, never on an 830. Do not enable it (airidosas252 patches 0009/0014) ([Silicon] recommendations).
- **The main processor picks the clock.** The kernel's `msm-adreno-tz` governor chooses the step, and the 830's power code passes that choice to the GPU's own power controller (GMU) **[doc]** ([Power check] 18). Two readings of one flag, both true of their sources:
  - Qualcomm's current KGSL list marks both Adreno 840 entries with `ADRENO_GMU_BASED_DCVS`, and not the 830's ([Silicon check] C33–C34);
  - Samsung's Galaxy S25+ (SM8750) kernel tree, which the performance check read, defines no such flag at all, so its absence from the 830 entry there proves nothing ([Power check] 18).

  Either way, on the 830 the host decides.

### What the Adreno 840 has that no update brings

18 MiB of GMEM, a third more registers per core (`reg_size_vec4` 128), the GMU-based clock-control flag in Qualcomm's list, UBWC mode 6, and mesh shading in Qualcomm's driver ("Support for Mesh Shading", Gen 5 brief) **[doc]**, **[vendor]** ([Silicon] Table 1; [Silicon check] C66, C70).

### How fast it is, and what heat takes

All from Notebookcheck. The Fold 7 rows are its 12 GB review unit, not the owner's phone ([Power check] 01–04, 12–14):

| Test | Fold 7 **[F7-other, review unit]** |
|---|---|
| Wild Life Unlimited | 26,398 |
| Wild Life Extreme | 6,126 (class average 6,722) |
| Wild Life Extreme Unlimited | 5,575 (class average 6,651) |
| Steel Nomad Light | 2,255 |
| Aztec Normal offscreen 1080p | 196 fps |
| Aztec High offscreen 1440p | 71 fps |
| Stress-test stability, Wild Life | 51.5 % |
| Stress-test stability, Steel Nomad Light | 57.8 % |

- The review unit is the lowest of the "for Galaxy" phones in all ten GPU tests, 1.8 % to 36.4 % behind their average. The gap is largest in the Aztec runs and does not grow with the weight of the test. Notebookcheck blames "the weaker cooling" ([Power check] 02).
- A Galaxy S25 Ultra kept 52.3 % in the Wild Life Extreme stress test **[8E: Galaxy S25 Ultra]** ([Power check] 04). An AYN Odin 3 Portal Max kept 94.1 % in a 20-minute stress test, with a fan, plugged in, at 23–26 °C **[8E: AYN Odin 3 Portal Max, fan-cooled]** ([Emulators check] 43). The bare phone keeps about half.
- **Power.** In Aztec Normal offscreen the Galaxy S25 drew 14.1 W and the Xiaomi 15 9.27 W; the Xiaomi never went above 9.3 W in any reading, which looks like a vendor ceiling **[8E]** **[inferred]**. The pair shows Samsung's larger power budget, not the cost of the 1,200 MHz step ([Power check] 14).

## 3. The drivers

**The result.** Three kinds of Vulkan driver can run on the phone, all without root:
- **the phone's own Qualcomm driver** ("System" in every app), 512.800.39;
- **Turnip**, Mesa's open driver for Adreno, which GameNative, Banana Native and Dolphin can each load for themselves;
- **Qualcomm drivers taken from other phones' firmware** (891.x), loaded the same way.

A driver an app loads changes nothing outside that app. If it fails to load, the app quietly falls back to the system driver **[doc]** ([Custom] summary 13).

### 3.1 The phone's own driver

From the phone's own Banana Native log of 1 December **[F7]** (line numbers are that log's; [Stock check]; [Horizon check] finding 1):

| | |
|---|---|
| Build | 4316f069ec, 25 April 2025 (L47) |
| Version | 512.800.39 (`0x80320027`), Vulkan 1.3.284 |
| Shader compiler | E031.47.18.30 |
| Public profiles of this build | none: FauxVkDB holds ten stock builds for the Adreno 830, not this one |

What it has and lacks, from the same log **[F7]**:

| Feature | On 512.800.39 | Why it matters |
|---|---|---|
| Sparse aliasing | no, "aliased 0" (L141) | no tiled resources, so DirectX 12 stops at 11_1. *Corrected 3 Dec 2026 (the paragraph below; section 9, test 7):* most likely, **[inferred]** from VKD3D-Proton's rules; no probe has run on this driver |
| Graphics pipeline library | no (L154) | DXVK compiles whole pipelines at first draw |
| Mesh shaders | no (L155–156) | Banana Native draws mesh work through compute |
| Placed memory maps | no (L144) | — |
| `VK_QCOM_queue_perf_hint` | no (L146) | no clock floor from the driver; KGSL offers "highest clock only" (L147) |
| Subgroups | size 64; fragment and compute stages (L157) | — |
| Display timing | yes (L163) | — |
| QCOM extensions | 12 (L142) | — |

- **DirectX 12 on it.** VKD3D-Proton's own rules give this driver no tiled resources, so feature level 11_1 and shader model 6.0, if nothing in between changes the properties **[inferred]** ([Stock check] 45–46; [Translation check] 13–16, from a 512.800.72 dump of another 8 Elite phone **[8E]**). With a forced 12_0 it would claim tiled resources it lacks.
- **DirectX 11 on it.** It meets DXVK's hard requirements, so it is a fair fallback for Legacy if Turnip shows black screens. DXVK turns `multi_draw` off on Qualcomm's driver by itself: "EXT_multi_draw is broken on proprietary qcom on some devices" **[doc]** ([Stock] "What the Fold 7 can use" 2; [Stock check] 49).
- **Its full extension list is unread.** On Android 16 it most likely lists 164 extensions **[inferred]** ([Stock check], statement 17).
- **The patch number is not a date.** Samsung's July 2025 S25 build is 512.800.1, while this phone's older April 2025 build is .39. Compare builds by build hash and date ([Stock check] finding 2; [Horizon check] finding 1).

**Defects reported on Samsung's newer builds, none tested on .39** ([Stock check] 10, 63–65):

| Date | Device | Build | What broke |
|---|---|---|---|
| 7 Oct 2026 | Adreno 830 phone, model not named **[report]** | .64.7 | null-pointer crash in `vkCreateFramebuffer` |
| 4 Nov 2026 | another Galaxy Z Fold 7 **[F7-other, another unit]** | .64.8 | a WebGPU compute shader gave all-zero results (issue written with AI help) |
| 27 Nov 2026 | Galaxy S25 Ultra **[8E]** | .64.8 | GPU-driven draws failed in 9 of 42 launches; cause unknown |

**How it changes.** Only with firmware. Samsung's "GameDriver" Play app covers only the S20 and Note 20 and was last updated 7 December 2020. Android's updatable-driver route needs the firmware to set `ro.gfx.driver.0` or `.1`. No phone driver release from Qualcomm was found **[doc]** ([Stock check] 71–72). Each driver build has its own pipeline-cache ID, so a new build empties Banana Native's cache **[8E]** **[inferred]** ([Stock check] finding 3). *Corrected 3 Dec 2026 ([Stock check] row stock-driver-73; chain D18.9, partly replaced by D3.21):* that is shown for six builds only: five of FauxVkDB's ten stock builds and Qualcomm's 891.14 each have their own ID **[8E]**; this phone's .39 ID was not seen. Banana Native v0.3.54 drops a cache file whose header names another pipeline-cache ID and starts empty **[doc]** (chain D3.21).

**What the apps already do about it** ([Stock] "What each project does"):
- Banana Native turns on `DM_VK_GS_FILL`, `DM_VK_HOSTMEM_ARENA` and `DM_VK_PUSH_AFTER_SET` and draws mesh work through compute **[F7]** (L155, L158–160);
- Dolphin 2609b uses a 24-bit depth buffer instead of 32-bit floats ("32-bit depth clears are broken"), applies the colour fix of section 4.4, and compiles shaders ahead on one thread **[doc]**;
- DXVK and VKD3D-Proton detect the driver and apply their own fixes **[doc]**.

### 3.2 Turnip builds that know the Adreno 830

**GameNative's default, Turnip Gen8 V30,** is StevenMXZ's build of 1 May 2026: Mesa 26.2.0-devel from whitebelyash/mesa-tu8, commit `d185f62a24` **[doc]** ([Custom check] statement 1). Its source already has:
- the Adreno 830 entry, UBWC 5 and 6, LRZ on, and no forced cache flushing;
- the direct-rendering preference for DXVK and VKD3D-Proton.

It lacks two later changes that Turnip Gen8 V38 has **[doc]**: *Corrected 3 Dec 2026 ([Custom check], "Added 3 Dec 2026", items 3–5; chain L12.4, D12.62–D12.64):* GameNative's `Turnip_Gen8_V38.zip` is 2,765,405 bytes, the size of the release's plain zip, so most likely that build **[inferred]**. A V30-to-V38 switch changes at least five things at once: the KGSL wait, forced `nocb` (concurrent binning off), compute shared memory from 32 to 64 KiB, per-sample interpolation off on every GPU, and a Mesa base six months newer; both run 128-wide waves **[doc]**. A win belongs to the driver, not to one fix.
- **the KGSL zero-timeout wait fix** (Mesa MR 44838, 8 October 2026). A zero-timeout wait now reads the GPU's timestamp instead of calling the kernel. It matters for DirectX 12 through VKD3D-Proton; DXVK (DirectX 11) "was not throttled". On an AYANEO Pocket FIT a small DirectX 12 demo went from 378 to 1,422 fps on X11 and from 588 to 3,449 on Wayland, at 76–80 °C; in a mixed graphics test the gain was 270 to 342 fps on X11 and inside noise on Wayland **[other: AYANEO Pocket FIT, Snapdragon 8 Gen 3 / Adreno 750]** ([Custom check] finding 2; FPS check `../fps/notes/verification/gtav-translation-stack.verify.md` row 28). *Corrected 3 Dec 2026 (that FPS check, row 28 and its note 4; [DXVK 20](../upstream-dxvk/20-dxvk-on-the-fold-7.md), section 7; chain D14.23, L14.21, D12.75):* "was not throttled" was measured with DXVK 2.4.1-gplasync, which "does not signal a timeline per submit the same way". From DXVK 2.5 every submission signals and waits on a timeline semaphore, so whether the fix helps DXVK 2.5 or later is untested **[lead]**. If 2.5 or later loses to 2.4.1-gplasync, retry it only on a Turnip with Mesa's KGSL timeline rework !39751, which no build named here has;
- **concurrent binning off by default.** V30 bins concurrently wherever its own checks allow; only `TU_DEBUG=nocb` turns that off ([Custom check] statement 6). *Corrected 3 Dec 2026 ([Custom check], "Added 3 Dec 2026", items 2 and 17; chain D12.59, D17.44):* `TU_DEBUG=nocb`, a running query or V30's own per-pass timing check turns it off; GameNative's forced `nolrz` does not. GameNative's `TU_DEBUG` list cannot set `nocb` (section 9.3, test 12).

It also turns 128-wide waves on (section 2). Whether any of this changes GTA V's pacing on the Fold 7 is unmeasured.

The other builds that matter ([Custom check] findings 5–6; [Horizon check] 47):

| Build | Mesa base, date | Where |
|---|---|---|
| **V30** (default) | 26.2.0-devel, 1 May 2026 | GameNative, default for 830–839 |
| **V38** | 27.0.0-devel `f28352d117`, 19 Oct 2026; "for a8xx" | GameNative's version list |
| **R1** | same base; its own label: "27.0.0-1 for a6xx/a7xx" | GameNative's version list |
| **T30** (MrPurple666) | 26.3.0-devel; "Unified: A6XX, A7XX, A8XX" | GameNative's version list |
| **Rutabaga-26.10.10** | 26.3.0-devel, built 10 Oct 2026; a6xx/a7xx/a8xx | GameNative's version list; default for 850–859 |
| **R3 (v40)** | Mesa main + patches, 23 Nov 2026; A6xx–A8xx in one | import |
| **faux123 v1.2.10** | upstream Mesa, 10 Nov 2026; rated Verified on the 830 | import |

- **V38 most likely still runs 128-wide waves** (its source branch turns them on) **[inferred]** ([Silicon check] statement 7). *Corrected 3 Dec 2026 ([Custom check], "Added 3 Dec 2026", items 3–5; chain D17.39, D12.64):* V38 runs 128-wide waves: its maker's recipe of that day (`b3b32ad`) builds it from a gen8 stack that turns them on **[doc]**; that GameNative's zip is that build rests on its size (2,765,405 bytes, the plain zip) **[inferred]**.
- **faux123's checks.** A OnePlus 13 passed 72 checks on v1.2.10, and an AYN Odin 3 passed 76 on v1.2.8 **[8E]** ([Horizon check] 47).
- **Avoid:**
  - WinNative's "-p" builds, which force the GPU to its top clock ("PWR_MAX") and break the start-cool rule ([Custom] summary 9);
  - Turnip builds older than Mesa 26.1.0, such as Weab-chan's 25.3.0-devel, which most likely stop at device creation on this kernel ([Custom check] finding 11);
  - generic pre-8xx builds: v26.0.0 R8 did not start Vulkan on an Odin 3 **[8E]** ([Emulators check] 39).
- **Two warnings for any build of Mesa main** (Banners-Turnip release notes, 2 December **[report]**; [Horizon check] finding 11):
  - the 128-wide-wave setting gives wrong subgroup results (section 2);
  - a typo in Mesa's new A8xx cache groups was reported to hang every app on an Adreno 840. It lived about 28 hours, from 19 November 18:03 to 20 November 21:41 UTC **[doc]** ([Custom check] finding 7). V30 is not affected: its sizes equal Mesa main's.

  If a custom Turnip is ever tried, prefer one built after 20 November that keeps Mesa's 64-wide waves.

**Public test results.** FauxVkDB lists 29 Turnip builds. The 20 that carry a driver check all offer the sparse residency, residency and min-LOD features that DirectX 12's tiled resources need; V30 is not among them **[doc]** ([Stock check] 77). One correctness check, `compute_udiv`, passes on the stock builds and on faux123's and Qualcomm's custom builds, and fails on most Turnip builds ([Stock check] finding 6). FauxVkDB itself warns that GameNative's and Winlator's wrapper "can hide a missing feature … a hidden gap is not a working feature" ([Stock check] finding 5).

### 3.3 Qualcomm drivers from other firmware

- **891.14** (6 November 2026): build bb2281a779, Vulkan 1.3.351, compiler E17.52.10.13, `minApi` 36 **[doc]** ([Custom check] finding 10; [Stock check] 44). Against the stock driver it adds 24 extensions, among them tile memory heaps, tile shading, an elapsed-time query and image_processing3. Its library names mesh shaders, ray queries and placed maps, which does not prove it offers them on the 830. It still lacks min-LOD, so DirectX 12 stays at 11_1 **[inferred]** ([Stock check] 46).
- **891.17** (24 November): no profile read. **891.7** (5 October) was built on 7 September 2026 ([Horizon check], 891.7 dates).
- **For Ocarina** it is the one candidate: Kokiri Forest ran at 23 fps on 891.14 against 12–14 fps on Turnip **[8E: POCO F7 Ultra]**, with two GPU-loss logs ([Custom] summary 10, from MESH-18, MESH-40 and MESH-41 of `../fps/notes/ocarina-adreno830-driver-mesh.md`). Unmeasured against the phone's own driver.
- **Not for this phone:** 886.6 is "for Adreno A7xx". The GameHub-extracted 842.6 and 842.8 date from 27 October **2025** ([Emulators check] 34).
- **FauxVkDB figures for 891.x** were not re-checked ([Custom check], claim 46 not confirmed).

### 3.4 How GameNative picks and loads a driver

**Defaults by GPU name** (master, v1.4.1 and v1.4.2-prerelease **[doc]**; [Custom check] statement 9; [Translation check] 28):

| GPU | Graphics Driver Version |
|---|---|
| Adreno 830–839 | Turnip Gen8 V30, behind **Wrapper** |
| Adreno 840–849 | Turnip Adreno Driver T26 (@Mr_Purple_666) |
| Adreno 850–859 | Rutabaga-26.10.10 |

The 83x default also sets Proton 11.0-2 arm64ec-13, VKD3D 2.14.1 and DXVK 2.4.1-gplasync with the async cache on. It was V23 in January 2026 and V25 until 4 June ([Emulators check] finding 12), so an 830 report made in GameNative before June ran a different default. A per-game "best config" matched to another GPU gets V30 on an 83x phone ([Emulators check], cross-note 1).

**Two driver lists** ([Custom check] statement 3):
- **Library › the game › Edit container › Graphics › Graphics Driver Version**: GameNative's manifest (120 drivers, updated 25 November). Picking one that is not installed downloads it. V38, R1, T30 and Rutabaga are here.
- **Settings › Emulation › Driver Manager**: a second list of 93 entries from GameNative's website. V30, V38, R1, T30 and Rutabaga are not in it. **Import ZIP from device** installs any package.

**When something goes wrong** ([Custom check] statement 4):
- importing a driver whose name is already installed shows "Failed to install driver: driver already installed or .zip corrupted". Delete the old one in Driver Manager first;
- a driver missing at game start is only logged: "Driver not found: … - Falling back to System driver". Nothing shows on screen.

**The wrapper.** **Graphics Driver: Wrapper** puts GameNative's Vulkan wrapper between DXVK or VKD3D-Proton and the driver. With a Turnip version and **Use Adrenotools Turnip** off, GameNative loads Turnip directly, without the wrapper; the switch is on by default **[doc]** ([Translation check] 35). Section 4.1 explains why this matters for the probe.

**What GameNative adds by itself** **[doc]**:
- `TU_DEBUG=noconform` by default, plus `nolrz` for every driver name containing "gen8", after the container's own variables. So V30 and V38 always run with LRZ off; T30 and Rutabaga do not get it ([Translation check] 32–33). What `nolrz` costs on the 830 is unmeasured.
- **Vulkan Version** offers only 1.1, 1.2 and 1.3, and GameNative adds the system driver's patch number, so games see 1.3.284 even on Turnip ([Custom] summary 7). If the background query has not finished, it becomes 1.3.0 ([Custom check] finding 4). *Corrected 3 Dec 2026 (chain D17.16; GameNative's `GraphicsTab.kt` at v1.4.1 `14c5905`, `645da3f` and `f674209`):* a Bionic container, the Fold 7's, shows no Vulkan Version control: only Glibc containers with Vortek-type drivers (vortek, adreno, sd-8-elite) get one, which writes `vkMaxVersion`. The stored default `vulkanVersion=1.3` stays, and with the patch number added the Wrapper reports 1.3.284, as above. There is no Sync Every Frame switch in these versions either, although the container stores `syncFrame`.
- Gamescope has been the default renderer on Adreno since v1.4.0 (6 November). Under it, GameNative removes `MESA_VK_WSI_PRESENT_MODE` and `WRAPPER_MAX_IMAGE_COUNT`: the present mode comes from the game's own request ([Translation check] 34).
- Its glibc Turnip path (not the Wrapper default) can append `sysmem` to the container's saved variables. Check `TU_DEBUG` in the container's **Environment** tab after any switch to such a driver ([Custom check] finding 3).

**Versions** ([Horizon check] 42 and findings 8–10; [Translation check] 51–52):
- v1.4.1 (25 November) uses the 20261120 wrapper archives; v1.4.2-prerelease came on 2 December. *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`, `c1dc119` and `f674209`: `app/src/main/assets/graphics_driver_download.json` lines 100–129, read 3 Dec 2026):* in v1.4.1 only Wrapper-gamenative's archive (`wrapper-gamenative-20261120.tzst`) and `extra_libs-20261120.tzst` carry that date; **Wrapper**, the phone's driver, downloads the undated `wrapper.tzst`, as do Wrapper-v2, Wrapper-legacy and Wrapper-leegao. `c1dc119` and the prerelease name a `-20261127` archive for each of the five and keep `extra_libs-20261120.tzst` **[doc]**.
- The F7 build's base `c1dc119` has #2520, GameNative's fix for custom drivers on Android 17, which this phone on Android 16 does not need (tested on an Odin 3 under Android 15; "unverified" on Android 17), and the 20261127 archives that came with it (*corrected 5 Dec 2026, chain D16.51:* their `libandroid.so` dependency most likely stops custom drivers on Samsung phones). It is the parent of #2548, so it lacks the experimental x86-64 mode, Proton 11.0-3, #2542 (Steam downloads to USB drives) and #2555.
- In v1.4.2-prerelease the experimental x86-64 switch turns ntsync off for the whole container **[inferred]** ([Horizon check], sweep row 3 Dec 02:51). Do not use it for GTA V: STATE keeps ntsync on. *Corrected 3 Dec 2026 (section 8.4; chain D17.24, D16.46, D13.50):* that holds for builds from before #2555, such as `645da3f`, where the tag pointed on 2 Dec, and GameNative's test APKs of 1–2 Dec; no release APK was built from them. The tag moved to `f674209` on 3 Dec, and both of the prerelease's APKs were built there (the standard one and the Quest headsets' `-legacy-xr` build): in it the switch keeps userspace ntsync on and turns esync and fsync off **[doc]**. Keep it off for GTA V all the same: it runs the game's programs as x86-64 Wine under FEX, at a cost nobody has measured (chain C17.4).
- New containers get FEX 2611-gn-13 since 2 December; existing containers keep their FEX version.
- If the Enhanced download (about 105 GB) goes to a USB drive, use internal storage with the F7 build, or a build with #2542.

### 3.5 Turnip's switches

Mesa main knows 38 `TU_DEBUG` names, and an unknown name is skipped silently ([Custom check] statement 5). For this phone:

| Switch | Use |
|---|---|
| `a`, `al`, `all` | **never**: each sets every flag, `flushall` and `syncdraw` included |
| `forcecb` | **never**: forces the concurrent binning upstream turned off for speed |
| `flushall`, then `sysmem,flushall` | only to get past a hang or `DEVICE_LOST` on Turnip, at a large frame-rate cost |
| `syncdraw` | avoid: in Baldur's Gate 3 it took about 30 fps down to 15 on an Adreno 830 phone **[8E: OnePlus PJZ110]** |
| `sysmem` | only if tiled rendering glitches ("write page faults" on gen8 builds **[report]**) |
| `nocb` | test on V30 (section 9, test 12). *Corrected 3 Dec 2026 (chain D17.44):* GameNative's `TU_DEBUG` pick-list has no `nocb`, so that test needs one of the untested routes in test 12 |
| `nolrz` | test on T30 or Rutabaga (section 9, test 14). *Corrected 3 Dec 2026 (chain L12.10, O12.2):* the LRZ arm is a Banners-AIO of 24 Nov 2026 or later, or R3, with `nolrz` set the same on both arms (test 14) |
| `noconform` | harmless; not an upstream name, and on Turnip Gen8 it only affects GPUs without hardware multiview **[inferred]** |
| `startup` | logs the flags that took effect |
| `FD_DEV_FEATURES=supports_double_threadsize=0` | test on V30 (section 9, test 8). A misspelt name makes Mesa exit, so the game closes at start |
| `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` | **no**: an Adreno 740 flicker fix; A8xx does not use that register |
| `MESA_VK_VERSION_OVERRIDE` | **no**: none of the five Turnip packages reads it |

Sources: [Custom] variable table; [Custom check] statements 5–7, findings 1, 5 and 12; [Silicon check] finding 1; [Emulators check] 35 (DroidDeck #2768, a bare phone on Android 17, where `sysmem,flushall` gave about 35 fps outdoors and was "the best usable workaround"). These flags do nothing on Qualcomm's driver. Which package knows which name: `nolrz` and `nocb` all five; `noconform` V30, T30 and Rutabaga; `deck_emu` V30, T30 and V38 **[doc]**. Do not pick the "Turnip v26.2.0_R4_OneUI" build either: its fix is for the Adreno 740 **[inferred]** ([Custom] summary 8).

**Apps without a variables screen** ([Custom check], cross-note 3):
- Turnip also reads the Android property `debug.mesa.tu.debug` when `TU_DEBUG` is not set. V30 and R1 contain that lookup **[doc]**.
- AOSP lets the adb shell set `debug.*` properties and every app read them **[doc]**. Untested on Samsung.
- The value is gone after a reboot. Set it before the app starts its first Vulkan instance (force-stop the app first).
- GameNative never consults it, because it always sets `TU_DEBUG`.
- Banana Native has a per-game **Extra environment** field (`banana/README.md`, line 68). Whether a `TU_DEBUG` line there reaches Mesa is untested.

## 4. Per app

### 4.1 GTA V Enhanced (DirectX 12) in GameNative

**The result.** Feature level 12_0 is real on Turnip Gen8 V30 behind GameNative's Wrapper. Keep that set-up, set **VKD3D Feature Level 12_0**, and re-run the probe whenever the driver chain changes. Enhanced itself has never run on the phone.

**What the probe of 2 December measured** **[F7]** ([`kit/wine/results/2026-12-02-d3d12-probe-1.txt`][probe]; [Translation check] 01–02, statement 02):
- **The measurement** is the second pass, with GameNative's overrides removed: "highest feature level: 12_0; shader model 6.6". The summary's "without VKD3D_FEATURE_LEVEL=12_0 the GPU reaches 12_0" repeats it.
- **Not tests:** VKD3D-Proton keeps one Direct3D 12 device per adapter in each process and hands it back with "ok" without checking the level asked for. So in each pass only the first line ("create at feature level 11_0") creates a device; the 11_1 to 12_2 "ok" lines, and the summary's "Feature level 12_0 (GTA V Enhanced asks for it): yes", test nothing.
- **The summary's "Shader model 6.0"** is the first pass, which `VKD3D_SHADER_MODEL=6_0` sets. It shows the override, not the GPU.
- **Also real, in both passes:** tiled resources tier 2, and a tiled texture and a reserved buffer created; no rasterizer-ordered views; no barycentrics; ray tracing tier 0; mesh shaders tier 0; wave operations with lanes 64–128.
- **Constants, not chip facts:** "tile-based no" and "GPU addresses 40 bits" are hard-coded in VKD3D-Proton ([Silicon check] statement 11).
- **Memory:** video memory 11,327 MB is Turnip's rule of three quarters of the phone's memory; the 4,805 MB budget is 90 % of the memory free at that moment, with "5334 MB free" of 15,102 **[F7]** **[doc]** ([Translation check] 11). The budget follows free memory, so close other apps before Enhanced **[inferred]**.

**Which driver it ran on.** `kit/wine/ENHANCED.md` line 51 records the set-up: VKD3D 3.1, Wrapper, Turnip Gen8 V30. The file itself names no driver ([Stock check] 47). Its `TU_DEBUG=noconform,nolrz` proves the container held a "gen8" driver name, not that the package loaded, because a silent fallback to System leaves the same mark ([Emulators check] cross-note 1). Four of its numbers point away from the phone's own driver: lanes 64–128, the unforced tier 2, the 11,327 MB heap (the stock driver's is 15,103 MiB) and the 4,805 MB budget, which DXVK can report only through an extension the stock driver lacks **[inferred]** ([Stock check] 76).

**The adapter name, settled** ([Translation check] 12, statement 12):
- "Adreno (TM) 830 ()" is Turnip Gen8's own name. Turnip Gen8 appends " (" + its version + ")" to "Adreno (TM) 830" (`tu_device.cc` lines 1286–1287), so an empty version string gives exactly "()". Nothing renamed it.
- The silicon check read the name as rewritten by a layer between Turnip and DirectX ([Silicon check] statement 3, finding 6). That reading is overruled: it did not see the Gen8 version suffix.
- Both public wrapper sources (GameNative/mesa at 43688d9 of 20 November, and Pipetto-crypto) would have renamed the GPU "Wrapper(…)" and removed all subgroup operations, which gives shader model 5.1 and no wave operations. The probe shows neither.
- **So one of two things is true:** (a) the phone's "Wrapper" package is different code from both public sources, or (b) the wrapper was not loaded, which happens when **Use Adrenotools Turnip** is off. That switch is on by default, so (a) is likelier **[inferred]**. The probe cannot tell them apart: Wine hides every `VK_` variable, so `VK_ICD_FILENAMES` never shows ([Translation check] 34).
- **One run settles it:** the probe with Graphics Driver Version **System** (the wrapper is always loaded then). An adapter named "Wrapper(…)", or shader model 5.1 with "wave ops no", means the phone runs the public wrapper code, and the Turnip probe ran without it (section 9, test 7).
- **"device 0x0001" stays unexplained.** It is not cut off by the probe or DXVK, not `WRAPPER_DEVICE_ID` (absent) and not Turnip's Steam Deck disguise (not set). Turnip's source would report the full chip ID. Qualcomm's own driver on another 8 Elite phone reports `0x44050001`, whose low 16 bits are 1; that may be coincidence **[lead]** ([Translation check] finding 7).

**Why it matters.** A wrapper built from the public sources would cripple DirectX 12 on any driver. Re-run `f7d3d12probe` before Enhanced whenever GameNative updates its wrapper packages (now 20261127), the container's **Graphics Driver** changes (Wrapper, Wrapper-v2, Wrapper-gamenative, Wrapper-leegao, Wrapper-legacy) or **Use Adrenotools Turnip** changes ([Translation check] finding 2). *Corrected 3 Dec 2026 (section 3.4, "Versions"; GameNative's `graphics_driver_download.json` at `14c5905`, `c1dc119` and `f674209`, lines 100–129):* the 20261127 archives are those of `c1dc119` (the F7 build's base) and the 1.4.2 prerelease, not of the phone's official v1.4.1, where the probe ran: its **Wrapper** downloads the undated `wrapper.tzst`, with `extra_libs-20261120.tzst` **[doc]**. So the F7 build or 1.4.2 is such an update: re-run the probe there before Enhanced.

**Settings for Enhanced** (the game's **Edit container**; [Translation] "What the Fold 7 can use" with [Translation check] corrections):

| Setting | Value |
|---|---|
| Graphics Driver | **Wrapper** |
| Graphics Driver Version | **Turnip Gen8 V30** |
| Use Adrenotools Turnip | as in the passing probe; the setting was not recorded, so read it and write it down |
| DX Wrapper | **VKD3D** |
| VKD3D Version | **3.1** |
| VKD3D Feature Level | **12_0** (GameNative shows 12_1) |
| Vulkan Version | leave **1.3**. *Corrected 3 Dec 2026 (section 3.4; chain D17.16):* a Bionic container shows no such control; 1.3 is its stored default and stays |
| BCn Emulation | leave **auto** |
| Max Device Memory | leave **0** |
| Environment (tab) | keep `VKD3D_SHADER_MODEL=6_0` for the first start |
| Frame rate | GameNative's FPS limiter at **30**. *Corrected 3 Dec 2026 ([ENHANCED], step 5):* the limiter stays off for the first, cold reading; set 30 once that run passes |

- **Feature level.** Never pick 12_2 on Turnip: VKD3D-Proton then claims ray tracing whatever the GPU has. That is how Hitman crashed under DroidDeck 0.5.0 on an 8 Elite phone **[8E: OPPO Find X8 Ultra]**; DroidDeck stopped forcing 12_2 in 0.7.11 (30 November). 12_1 claims rasterizer-ordered views Turnip lacks ([Translation check] 05, cross-note 2; [Emulators check] 36).
- **`VKD3D_CONFIG=nodxr`.** Do not combine it with 12_1, as the emulator note advised (its line 171). At 12_0 ray tracing already stays at tier 0, so `nodxr` adds nothing there ([Translation check] cross-note 2). The emulator check calls `nodxr` alone "a harmless first try" if Enhanced crashes on a ray-tracing check. Both are true: harmless, and most likely useless at 12_0. The translation check read the code, so its reading is stronger.
- **VKD3D 3.1.** Keep it because it is the newest stable release. Its "various fixes catering to QCOM hardware" were made for the Steam Frame, which runs Turnip; they are untested on the Fold 7 ([Horizon check] 38). GameNative's 8 Elite default, 2.14.1, lacks the tiled-GPU render-pass fix of 3.0 ([Translation check] 45).
- **Shader model.** If Enhanced stops with a shader or DirectX 12 error, delete the `VKD3D_SHADER_MODEL` line and try once more. Turnip reaches 6.6 without it; which model Enhanced needs is unknown **[inferred, untested]** ([Translation] "What the Fold 7 can use").
- **Max Device Memory** is a graphics-driver setting, not a DXVK one. Above 0 it sets `WRAPPER_VMEM_MAX_SIZE`, which in the public wrapper source sets the reported size of the first memory heap, up as well as down. At 0, DXGI shows Turnip's 11,327 MB, over Enhanced's 4,096 MB ([Translation check], Max Device Memory).
- **The phone's own driver is not an option for Enhanced.** It would most likely stop at 11_1 (section 3.1).

### 4.2 GTA V Legacy (DirectX 11) in GameNative

**The result.** GameNative's default for this chip is the right start: Wrapper + Turnip Gen8 V30 and DXVK 2.4.1-gplasync. Legacy is still blocked by its activation code (STATE), not by the GPU.

- **Why Turnip.** It has the graphics pipeline library that DXVK uses against shader stutter; Qualcomm's driver has none in any of three dumps, so DXVK compiles whole pipelines at first draw **[inferred]** ([Translation] summary; log L154 **[F7]**). If Turnip shows black screens, the phone's own driver meets DXVK's hard requirements and is a fair fallback ([Stock] "What the Fold 7 can use" 2).
- **The async cache.** If the game crashes at start, turn the async cache off first: dxvk-gplasync says it "May cause crashes on some drivers", and v2.7-1 removed it. Async itself draws frames before shaders are ready; its README warns "USE AT YOUR OWN RISK IN GAMES WITH ANTICHEAT", so keep it to story mode **[doc]** ([Translation] settings). *Corrected 3 Dec 2026 (chain D17.3, L17.12; GameNative's `GraphicsTab.kt` lines 611–626, `DXVKHelper.java` lines 58–64 and `XServerScreen.kt` line 4713 at v1.4.1, `14c5905`; dxvk-gplasync's `patches/dxvk-gplasync-2.4-1.patch`, the same in 2.3.1-1 and 2.5-1, gitlab.com/Ph42oN/dxvk-gplasync):* there is no switch for either. GameNative sets `DXVK_ASYNC=1` when the DXVK version's name contains "async" and `DXVK_GPLASYNCCACHE=1` when it contains "gplasync" **[doc]**. To turn only the cache off, add the variable `DXVK_GPLASYNCCACHE` with value `0` in the game's **Edit container › Environment › +**: GameNative merges the container's own variables after its own, and gplasync turns the cache on only when the variable reads `1` or DXVK's configuration (a `dxvk.conf` or `DXVK_CONFIG`) sets `dxvk.gplAsyncCache` **[doc]**, so the cache should go off with the DXVK build unchanged **[inferred]**.
- **The frame cap.** GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` from the environment before launch, the container's own included, so DXVK's built-in limiter is unreachable by that name **[doc]** ([Translation check] 31). Use GameNative's limiter at 30, as STATE decided. Its quick-menu limiter is on at 60 by default (ATN, on an Odin 3 **[report]**; [Emulators check] 38), so set 30 in every new container.
- **`DXVK_CONFIG`.** A value typed in the container's **Environment** tab replaces GameNative's own, and nothing that works is lost: GameNative's own value is in a form DXVK cannot read. A typed value in DXVK's format works, for example `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048` (values in MB). GameNative's Optimize changes also store DXVK options there; if a value is already there, add to it with ";" instead of replacing it **[doc]** ([Translation check] 30–31).
- **DXVK 3.x is an experiment only.** DXVK 3.0 (25 June 2026) needs Vulkan 1.3 in code and says many Vulkan 1.4 features "are now required"; whether both drivers meet the full list was not re-checked ([Translation check] 19–20). It removed `DXVK_FRAME_RATE` (the option `dxvk.maxFrameRate` stays) and its new compiler "is not expected to improve overall performance" ([Translation check] 24). GameNative's list has 3.1.1. The A/B is already planned in `../fps/notes/gtav-translation-stack.md` (row 7 of its A/B table).
- **DXVK 3.2's frame pacing does not apply.** It needs `VK_EXT_present_timing`, which this phone gets only with Android 17's loader, plus VSync on (STATE keeps the game's VSync off) and Gamescope's WSI **[inferred]** ([Horizon check] 36, 56, finding 6).
- **Shader caches** ([Translation check] 24; [Custom] variable table):
  - DXVK 2.4.1: GameNative points `DXVK_STATE_CACHE_PATH` at its own cache folder;
  - DXVK 3.x: inside the prefix's `AppData/Local`, unless `DXVK_SHADER_CACHE_PATH` is set;
  - Mesa's cache serves Turnip; GameNative caps it at 512 MB (Mesa's default is 1 GB). Keep it on.
- **OpenGL games (not GTA V)** run through Zink in GameNative's Bionic containers; leave its Zink defaults ([Translation] "OpenGL games").

### 4.3 Ocarina of Time in Banana Native

**The result.** Nothing in the driver world changes report 12's run A. Keep Game settings › **GPU driver**: **System**. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `GameSettings.java` lines 353 and 427, `strings.xml` lines 1051 and 1136, read 3 Dec 2026; chain D3.22):* the path is the game's page (Game settings) › **Performance** › **Speed** › **GPU driver**: **Recommended (System)** or **System (the phone's own driver)**. The open questions are about heat and the panel, not the driver.

- **Driver.** On an AYN Odin 3 (fan-cooled), Qualcomm's driver 512.800.72 drew Kokiri Forest in about 38 ms of GPU time against 46 ms on Turnip R3: "R3 is still about 20% behind Qualcomm's system driver" **[8E: AYN Odin 3]** ([Stock] "What the Fold 7 can use" 4, from MESH-15). On a POCO F7 Ultra, Turnip ran Kokiri at 12–14 fps against 23 fps on Qualcomm 891.14 **[8E: POCO F7 Ultra]** ([Custom] summary 10, MESH-18). Later, only 891.14 or 891.17 are worth an A/B (section 3.3); check the driver line in the log each time.
- **No clock floor from the driver.** No Adreno 830 driver seen has `VK_QCOM_queue_perf_hint` (L146); the kernel route offers "highest clock only" (L147) **[F7]**. STATE keeps **Keep GPU clock up** off because it adds heat.
- **Read the floor before reading a clock.** The log sets a KGSL floor ("GPU clock floor (KGSL): 100 % (highest): 0", L240). With that floor active, KGSL holds the GPU at the highest step the caps allow, so "clock equals cap" is expected by design and says nothing about load. L148 ("KGSL_CONTEXT_PWR_CONSTRAINT added to 0") does not show whether the floor took effect **[doc]** **[lead]** ([Power check] finding 13).
- **Heat took the GPU to its floor.** The 1 December session ran at thermal status 4 with the GPU at 160 MHz in 22 pace lines and 222 MHz in 4 (L484) **[F7]** ([Power check] 55). At those steps the GPU asks the memory for 547 MHz, about a ninth of its top request **[inferred]** (section 2).
- **Presentation is already right.** Banana Native pre-rotates every swapchain (1080×2520, FIFO, pre-rotated, 120.67 Hz at L183) **[F7]**, so it pays no rotation pass ([Platform] summary 1).
- **The 30 fps vote and the panel** ([Platform check], corrected statement on pv-73/74) **[F7]**, one session at thermal status 4:
  - Banana Native votes 30 fps as FIXED_SOURCE with Android's "only if seamless" strategy. Each time, the cover panel came down from about 120 Hz to 30.16–30.17 Hz soon after (L423, L549, L1310).
  - It did not always hold: about 120 Hz at two new windows on the cover screen until the vote was sent again (L470; L1234–L1235), once in play during long shader compiles (L1375), and on the inner screen after a 180° turn, where it stayed at 120.02–120.05 Hz for the last 21 s despite a fresh vote (L1478–L1479). The unfold itself did not raise it (L1469: 30.00 Hz).
  - How often the panel sat at 30 Hz cannot be read from this log: that build read the panel only at each swapchain and for 300 presents after each vote, so 11 of the 22 cover pace lines repeat one reading. Of the other 11, 6 read near 30 Hz and 5 near 120 Hz.
  - Touch is not established as the cause: another 1 December log went from 30.00 to 120.64 Hz within a second with a DualSense connected and the on-screen controls hidden.
- **Three ways to test the panel** (one per cool session):
  - in the app, under the game's **Extra environment**: `DM_VK_FRAME_RATE_COMPAT=1` (votes as Android's DEFAULT game type, which SurfaceFlinger spares from touch boost) or `DM_VK_FRAME_RATE_TOUCH=0` (turns the window's touch boost off, Android 15+, restart) (build 3, patch 0010; `banana/research/2026-12-02-build3/README.md`);
  - from outside, `adb shell cmd game set --fps 30 dev.nxnative.android.f7` (section 5.2), if the app has the game category. That rests only on the repository's parse of the APK; `adb shell cmd game list-modes dev.nxnative.android.f7` prints "is not of game type" if it does not ([Platform check] pv-49, not confirmed). *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/AndroidManifest.xml` line 24, read 3 Dec 2026; chain D18.29):* the official v0.3.54 manifest declares `android:appCategory="game"` **[doc]**, and no F7 pick or patch touches the manifest, so the F7 build should declare it too **[inferred]**; test 4 confirms it on the phone.
- **ADPF.** The phone offers hint sessions with GPU time, not Android 16's graphics-pipeline sessions ("graphics pipeline 0", L172). Yet L177 reads "ADPF session (graphics pipeline): 1 threads, target 16.67 ms"; whether the session was made as one or refused is not logged **[lead]** ([Platform check] finding 13).
- **Upscaler.** SGSR 1 is Banana Native's default (L58) **[F7]**. Qualcomm's own cost figures are 0.29–0.48 ms in its edge modes and 0.16–0.25 ms in plain bilinear mode, for a 1,240×576 input on Snapdragon 888 to 8 Gen 2 phones at top clock; the cost scales with output pixels **[vendor]** ([Platform check] pv-60, finding 10). No Adreno 830 figure exists.
- **Before Banana Native's key change** (STATE item 9): back up saves and export the pack.

### 4.4 NFL Street Reborn in Dolphin

**The result.** Use Dolphin **2609b** or newer, the Vulkan backend for this game and the system driver first. 2609b is the first release that works around Qualcomm's shader miscompile, and its gate covers the phone's driver.

**Why 2609b** ([Emulators check] 01–08, findings 3 and 6):
- Some Qualcomm drivers "miscompile specialized TEV pixel shaders when color input A or B is Zero", which gives wrong colours. 2609b (tag "Second hotfix for 2609", 7 November 2026) carries the fix and the "Vulkan: Fetch driverVersion" change it needs. 2609a's version checks were blind on Vulkan.
- The gate is Qualcomm's driver from 512.700 on, with no end; the phone's 512.800.39 is inside it **[doc]**. No source shows the miscompile on an 800-series driver, so whether 2609a shows wrong colours on this phone is **[inferred]**.
- Cost of the fix on a Galaxy S26 (driver not named): 0.4–6.3 %, against 6.0–21.5 % for the old cure, Exclusive Ubershaders **[other: Galaxy S26]**.

**Settings** (2609b; [Emulators check] cross-note 2). "Settings" is the main screen's menu; "per game" is long-press the game › **Edit Game Settings** › **Graphics Settings**:

| Setting | Path | Value |
|---|---|---|
| Video Backend | Graphics Settings › Video Backend | **Vulkan** for this game; OpenGL is the A/B |
| GPU Driver | Settings › Graphics Settings › GPU Driver (last item) | **Default** first |
| Shader compilation | Graphics Settings › Shader Compilation Mode | **Hybrid Ubershaders** (the kit's value 2) |
| Compile ahead | Graphics Settings › Compile Shaders Before Starting | on (the kit's choice) |
| Resolution | Graphics Settings › Enhancements › Internal Resolution | 2x; 3x as the A/B |
| EFB | Graphics Settings › Hacks › Skip EFB Access from CPU | **off** |
| XFB | Graphics Settings › Hacks › Immediately Present XFB | off |
| Custom textures | Graphics Settings › Advanced › Load Custom Textures, Prefetch Custom Textures | as the kit says |

- **The kit's per-game file works.** `GFXBackend = Vulkan` under `[Core]` in the game's INI is honoured on Android: Dolphin re-activates the backend after loading the game's settings, so the global backend can stay OpenGL **[doc]**, read in source and not tried on the phone ([Emulators check] finding 1). The kit's five `[Video_Settings]` keys are the right names.
- **Skip EFB Access from CPU is an inverted switch.** Dolphin's own file for NFL Street 2 (GN7.ini) turns EFB access on ("Avoids broken custom character portraits"), so the switch should show off. It also keeps Immediately Present XFB off ("Avoids stuck screens during FMVs") **[doc]**.
- **The GPU Driver item** is global only and shown only while no game runs; in 2609b it also needs Android 9 or later and the Adreno kernel device. It does not depend on the chosen backend; the driver is used only when a game runs on Vulkan **[doc]** (the emulator note's "after you pick Vulkan" is refuted). The tip to leave the settings with Back, because a force-stop lost the change, is one tester's report on an Odin 3 **[other]**. *Corrected 3 Dec 2026 (section 11, labels):* the Odin 3 has the same chip, so the label is **[8E: AYN Odin 3]**, as elsewhere in this report. Dolphin uninstalls a driver whose `minApi` is above the phone's SDK 36; V30, V38 and R1 (28), T30 (30) and 891.14 (36) all pass ([Custom check] statement 11).
- **Dolphin on Turnip skips the Qualcomm workarounds.** In 2609b's code Turnip's driver ID maps to Mesa/freedreno, and no workaround entry names freedreno. So on Turnip, Dolphin uses 32-bit float depth instead of the 24-bit substitute, and no colour fix (none is needed: the PR says newer Turnip fixes the bug) **[doc]** ([Emulators check] 09). The stock note's reading that "the same workarounds run on Turnip too" rests on a source comment ("Currently only the Qualcomm binary driver exists for Adreno") read on master ([Stock check] 50–52). The 2609b code is the stronger evidence.
- **The OpenGL default.** 2609b starts on OpenGL because that backend is added to the list first; the "we prefer OpenGL" comment is on master only ([Emulators check] 12). Only the OpenGL backend has framebuffer fetch ([Emulators check] finding 13), one more reason to keep OpenGL as the A/B.
- **Compile Shaders Before Starting** runs on one thread on Android, for every vendor, so starts get longer as the cache grows **[doc]**.
- **A pending change.** Dolphin PR #14819 (open, approved 3 November) would end five old Qualcomm workarounds at drivers 494, 512.494.0 and 512.676.0. If merged, the phone's driver would lose them, including the 24-bit depth substitute **[inferred]** from the diff ([Emulators check] 11).
- **Rotation.** Dolphin never pre-rotates: its Vulkan backend prefers the identity transform, and it ignores Android's SUBOPTIMAL warning on purpose ("Android 10+ requires prerotation") ([Platform check] finding 2). On a Pixel 4 XL the compositor's extra pass cost "1-3ms hits to frametimes" **[other: Pixel 4 XL]**. So play on the inner screen, held the way that needs no turn, and check with `adb shell dumpsys gpu --gpustats` (field `falsePrerotation`). Game Booster+'s PreTransform might help on the cover screen; nobody has tested it with an emulator **[report]** ([Platform] summary 1 and 7).
- **What same-chip handhelds show** (ATN, AYN Odin 3 Portal Max: fan, plugged in, stock driver 512.800.72, Dolphin 2609a) **[8E: AYN Odin 3 Portal Max, fan-cooled]** ([Emulators check] 16):
  - at 3x: Rogue Leader 55–59 fps, F-Zero GX 58–60, Tatsunoko vs. Capcom and Super Mario Galaxy 60; Monster Hunter Tri 19–21 against its 30 cap;
  - Super Mario Galaxy 39–51 fps on OpenGL with the stock driver (resolution not stated), against 60 at 3x on Vulkan with Turnip Gen8 V39;
  - ATN's pages disagree on the driver behind several results. Its Rogue Leader "60" and F-Zero GX "59.7–60" belong to an Odin 2 Portal Max **[other: Snapdragon 8 Gen 2]**.
  - Read Dolphin's speed percentage as well as the frame counter: Sonic Colors showed about 29 fps at 100 % on an Odin 3 Portal.
  - A hot Fold 7 may hold about half of a fan-cooled handheld's GPU-bound speed (section 2).
- **Reborn itself.** It needs the US NFL Street 2 and is published for PC, Apple-silicon Mac, Steam Deck and Linux, not Android; Android reports are older than 3.0. Its team says its "Launcher and Dolphin fork has features that Dev Mode simply cannot support" and will release an Xbox Dev Mode version after Reborn 3.0's last update (27 November). That build may be the first 3.0 package usable in stock Dolphin **[inferred]** ([Emulators] Dolphin section; [Emulators check] finding 9).
- **NFL Street 2 itself:** "There are no reported problems with this title" (Dolphin wiki; one Windows test, none on Android).

### 4.5 Ship of Harkinian

- **OpenGL ES 3.0 only.** Both Android ports say so: Waterdish's (last commit 10 July 2025) and linkzenic's (updated 28 October 2026). No driver choice applies **[doc]** ([Emulators check] 49).
- **Black screen:** "Delete the imgui.ini file and don't raise MSAA above 1."
- **ANGLE** (OpenGL ES on top of Vulkan) is a per-app experiment only, for glitches, reversible and untested on One UI ([Stock] "What the Fold 7 can use" 7; [Platform] summary 4):
  - on: `adb shell settings put global angle_gl_driver_selection_pkgs <package>` and `adb shell settings put global angle_gl_driver_selection_values angle`;
  - off: `adb shell settings delete global angle_gl_driver_selection_pkgs` and `adb shell settings delete global angle_gl_driver_selection_values`;
  - whether Samsung ships ANGLE's libraries is unknown.
  - Never touch Developer options › **Experimental: Enable ANGLE**. Android 16 disables it in code, a property cannot force it ([Platform check] finding 3), and one Samsung owner had to factory-reset a phone after forcing it on **[report]**.
- Its target is 60 fps (STATE). Nothing has run on the phone.

## 5. Settings in one place, and what not to touch

### 5.1 The settings

STATE's decisions are marked "(STATE)"; the rest come from sections 3 and 4.

| App | Setting | Value |
|---|---|---|
| GameNative, both games | Graphics Driver / Graphics Driver Version | Wrapper / Turnip Gen8 V30 |
| | FPS limiter | 30, in every new container (STATE). *Corrected 3 Dec 2026 ([ENHANCED], step 5; STATE, decisions):* except Enhanced's first cold reading, which runs with the limiter off for five minutes; then 30 |
| | ntsync, Multiblock, TSO | on (STATE) |
| | experimental x86-64 mode | off |
| | Max Device Memory; BCn Emulation | 0; auto |
| GameNative, Enhanced | VKD3D Version / Feature Level | 3.1 / **12_0** |
| GameNative, Legacy | DXVK Version | 2.4.1-gplasync, async cache on |
| | game's VSync; Automatic FPS reduction | off; off (STATE) |
| Banana Native | GPU driver | System |
| | Keep GPU clock up | off (STATE) |
| | Automatic settings (build 4) | off for run A (STATE) |
| Dolphin | version | 2609b or newer |
| | Video Backend for NFL Street 2 | Vulkan (the kit's game INI) |
| | GPU Driver | Default |
| | Skip EFB Access from CPU | off |
| Ship of Harkinian | MSAA | 1 |
| The phone | One UI update | none before a cool-start baseline (STATE) |

### 5.2 Android's own levers, without root

**Game Mode's frame-rate override** ([Platform check] pv-42, pv-43, the undo statement and findings 1, 9):
- `adb shell cmd game set --fps 30 <package>` makes a 30 fps vote of the top priority (type ExplicitDefault) for the app's visible layers, ahead of the app's own vote. That type also stops Android's global touch boost. AOSP's Android 15, 16 and 17 release configurations turn the needed flag (`game_default_frame_rate`) on **[doc]**. Whether it caps a Vulkan app's frame rate, or only the panel's rate, is not shown in the code read. Untested on One UI.
- **Check:** `adb shell dumpsys SurfaceFlinger | grep -A1 GameFrameRateOverrides`. The override sits in the Scheduler section, not in the per-app `FrameRateOverrides` list.
- **Undo:** `adb shell cmd game reset <package>`; if a Game Mode configuration exists for the app, then also `adb shell cmd game mode standard <package>`.
- **Restart the app after every Game Mode change** (Google's own instruction).
- **Only for apps with the game category.** Check each with `adb shell cmd game list-modes <package>`; it prints "is not of game type" otherwise. GameNative (`app.gamenative`) declares it. Banana Native F7 (`dev.nxnative.android.f7`) declares it according to the repository's parse of the APK only. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/AndroidManifest.xml` line 24, read 3 Dec 2026; chain D18.29):* the official v0.3.54 manifest declares it **[doc]**, and no F7 pick or patch touches the manifest, so the F7 build should too **[inferred]**; test 4 confirms it. Dolphin (`org.dolphinemu.dolphinemu`) declares only the old `isGame`, which does not set the category, though an installer or Samsung's lists might **[doc]** ([Platform check] pv-49, finding 4). The F7 GameNative build is `app.gamenative.f7`.
- **The 60 fps game default** (`ro.surface_flinger.game_default_frame_rate_override`, 60 when unset) has the lowest priority: it applies only to an app that casts no vote, and never overrides Banana Native's 30 fps vote. Samsung's value is unread.
- **Downscale** (`cmd game set --downscale 0.3` to `0.9`) shrinks the app's window and needs a restart. Google claims it saves "up to 30% of GPU and 10% of overall system power" **[vendor]**. On a Galaxy A54 under One UI 7 it was accepted but not applied **[report]** ([Platform check] pv-50).

**Samsung's switches** ([Platform] summary 7, Q4):
- Good Lock's **Game Booster+** has per-game PreTransform, Texture Filter and MSAA, since One UI 7 **[report]**. PreTransform is "meant for Vulkan games"; whether it reaches an emulator is untested.
- The AP clock limitation and per-game CPU/GPU settings came with One UI 8.5. Which One UI the phone runs is open: research 12 reads its driver as One UI 8.0's. `adb shell getprop ro.build.version.oneui` settles it. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* settled: `f7 doctor` read firmware F966U1UES5AYJ3 on 2 Dec, a One UI 8.0 build on Android 16 **[F7]**, so the two One UI 8.5 settings are most likely not on this phone **[inferred]**.
- On Samsung, Developer options › **Graphics Driver Preferences** offers only Default and the system driver **[report]**.
- In One UI 9 the Game Booster tools themselves are unchanged; they open by swiping right from the left edge while playing **[report]** ([Horizon] 16, Engadget).

**Qualcomm's game features.** The Snapdragon 8 Elite brief (Rev D, the revision for SM8750-AB and SM8750-AC at 4.47 GHz) lists AFME 2.1 frame generation, SGSR, Adaptive Game Configuration, a Game Post Processing Accelerator and a Shadow Denoiser **[vendor]**. Only SGSR has a public release (open source, BSD 3-clause); no public API for the others was found. The "additional fee" sentence is only in the older Rev A brief and names no feature. Qualcomm's own product page says AFME 2.0. Adreno Neural Fusion needs an 8 Elite Gen 6 or newer ([Platform check] pv-54, findings 6–7).

**ADPF.** Hint sessions with GPU time work on this phone **[F7]** (L172); Android 16's graphics-pipeline sessions, surface binding and automatic timing are reported unsupported. A program that asks for GPU headroom should discard its first reading, which can be slow ([Platform check] finding 12).

### 5.3 What not to touch

- **`TU_DEBUG`**: `a`, `al`, `all`, `forcecb`, `syncdraw` (section 3.5).
- **VKD3D Feature Level 12_2** on Turnip, and 12_1 for Enhanced; `VKD3D_CONFIG=nodxr` together with 12_1 (section 4.1).
- **The "One UI" Turnip fixes**: `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` and the "_OneUI" builds are for the Adreno 740 ([Custom] summary 8).
- **`MESA_VK_VERSION_OVERRIDE`**: Turnip never reads it.
- **WinNative "-p" Turnip**: forces the top clock.
- **The AQE mesh patches** (airidosas252 0009 and 0014): never tested on an 830.
- **GameNative's experimental x86-64 mode** for GTA V: it turns ntsync off in v1.4.2-prerelease. *Corrected 3 Dec 2026 (section 3.4):* only in builds from before #2555, such as `645da3f`; the prerelease's APK, built from `f674209`, keeps userspace ntsync on in this mode. It stays on this list because it runs the game's programs as x86-64 Wine under FEX, at a cost nobody has measured.
- **Max Device Memory** above 0; **BCn Emulation** off auto.
- **Developer options**: Force 4x MSAA (adds GPU work in OpenGL ES 2.0 apps), Disable HW overlays (GPU composition of the whole screen), Force peak refresh rate (holds 120 Hz and costs power), Experimental: Enable ANGLE ([Platform] Q4 inferences; [Platform check] finding 3).
- **The phone's own driver for Enhanced**: it would most likely stop at 11_1.
- **The One UI update** (STATE). The GPU gives no reason for it (section 7).

## 6. Measuring the GPU without root

**The result.** Apps read the GPU clock and its cap on this phone **[F7]** (Banana Native's pace lines). Whether the adb shell can read the same files on a Samsung 8 Elite phone has never been shown in public; it is likely, because a One UI 8 tablet's shell reads `max_gpuclk` **[report]**, but unproven ([Power check] cross-note 1). *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* on this phone the shell cannot read the GPU clock: `f7 doctor` found `gpuclk` unreadable over adb on 2 Dec **[F7]**; which other files it can read is still open. The one-minute test below settles it. Run everything from the Chromebook over wireless debugging, phone unplugged and cool. All commands only read; Perfetto writes one trace file on the phone.

### 6.1 The one-minute test (once, game closed)

```sh
adb shell 'k=/sys/class/kgsl/kgsl-3d0; for f in gpu_model gpuclk clock_mhz max_gpuclk max_clock_mhz min_clock_mhz max_pwrlevel min_pwrlevel thermal_pwrlevel default_pwrlevel num_pwrlevels freq_table_mhz gpu_busy_percentage gpubusy gpu_clock_stats thermal_time temp idle_timer ifpc ifpc_count acd bcl throttling perfcounter gpufaults ft_policy; do echo "$f: $(cat $k/$f 2>&1)"; done'
adb shell 'for f in gpu_model gpu_clock gpu_max_clock gpu_min_clock gpu_freq_table gpu_busy gpu_tmu gpu_info; do echo "kernel/gpu/$f: $(cat /sys/kernel/gpu/$f 2>&1)"; done'
adb shell 'ls -l /sys/class/kgsl/kgsl-3d0/devfreq/ 2>&1; ls /sys/class/devfreq/ 2>&1'
adb shell 'd=/sys/class/kgsl/kgsl-3d0/devfreq; for f in cur_freq gpu_load mod_percent max_freq min_freq governor trans_stat; do echo "devfreq/$f: $(cat $d/$f 2>&1)"; done'
```

- "Permission denied" means SELinux refuses the shell; "No such file" means the file is not on this firmware. `gpu_info` is closed to the shell by its file mode alone.
- On a readable phone, expect `freq_table_mhz` to print `1200 1100 1050 967 900 832 734 660 607 525 443 389 342 222 160`, `num_pwrlevels` 15, `max_pwrlevel` 0 on a cool phone, and `gpu_clock_stats` 15 large numbers **[inferred]** from the source.
- `trans_stat` (time per frequency) is the fact-check's addition: a Galaxy S25 read it, with no time above 832 MHz since boot **[report]** ([Power check] finding 6).

The heat cooling device:

```sh
adb shell 'for d in /sys/class/thermal/cooling_device*; do echo "$d $(cat $d/type 2>&1) $(cat $d/cur_state 2>&1)/$(cat $d/max_state 2>&1)"; done' | grep -i kgsl
```

**A state of 0 does not mean "not capped".** Heat reaches the GPU by two paths: the "kgsl" cooling device, which moves its own state and `thermal_time`, and PM QoS (KGSL's own cap, Samsung's `gpu_max_clock`, skin mitigation), which moves neither. Both show in `max_gpuclk` and `max_clock_mhz`. A Galaxy S25 sat at 222 MHz with every kgsl cooling device at 0 **[report]** ([Power check] 30, finding 1).

### 6.2 Per run

At the start and the end of a run:

```sh
adb shell 'cat /sys/class/kgsl/kgsl-3d0/gpu_clock_stats; cat /sys/class/kgsl/kgsl-3d0/thermal_time; cat /sys/class/kgsl/kgsl-3d0/ifpc_count' > gpu-start.txt
adb shell 'cat /sys/class/kgsl/kgsl-3d0/gpu_clock_stats; cat /sys/class/kgsl/kgsl-3d0/thermal_time; cat /sys/class/kgsl/kgsl-3d0/ifpc_count' > gpu-end.txt
```

- **Clock steps.** Subtract start from end, column by column: 15 columns, levels 0–14 (1,200 … 160 MHz), in microseconds of busy time. The share at 1,050 MHz and above is work done with the memory bus at its top request.
- **`thermal_time`** grows only when the kgsl cooling device acts, so on Samsung it will probably stay at 0 and cannot measure capped time **[inferred]**. Use `max_gpuclk` or `max_clock_mhz`.

Once a second during play:

```sh
adb shell 'k=/sys/class/kgsl/kgsl-3d0; while true; do echo "$(date +%T) mhz=$(cat $k/clock_mhz) heatcap=$(cat $k/max_clock_mhz) usercap=$(cat $k/max_pwrlevel) floor=$(cat $k/min_pwrlevel) busy=$(cat $k/gpubusy) temp=$(cat $k/temp)"; sleep 1; done' | tee gpu-1s.log
```

- **The real ceiling** is the lower of `heatcap` and the step `usercap` names.
- **The GPU is held by a cap** when `mhz` equals the ceiling at high busy. But with Banana Native's KGSL "highest clock" floor active, the clock equals the cap by design, so check the floor first (section 4.3).
- **Busy share** is the first `gpubusy` number divided by the second.

**One busy window for everyone.** `gpu_busy_percentage`, Samsung's `/sys/kernel/gpu/gpu_busy` and `gpubusy` share one window. It holds the last completed second, and a read by any process while the GPU is off zeroes it for every reader, a GameNative HUD or Samsung's services included **[doc]** **[inferred]** ([Power check] finding 9). The kit's 5-second samples therefore see a fifth of the run's busy time ([Power] contradictions).

**The busy burst.** The governor asks for the top step after more than 50 ms of busy time builds up between its decisions, but KGSL still holds that request to every cap, so it reaches 1,200 MHz only on an uncapped phone. That a shader compile triggers it is not shown by the code ([Power check] 20).

### 6.3 Android's GPU service and Perfetto

```sh
adb shell cat /sys/kernel/tracing/events/power/gpu_work_period/format
adb shell dumpsys gpu --gpuwork > gpuwork-start.txt
adb shell dumpsys gpu --gpumem > gpumem.txt
adb shell dumpsys gpu --gpudriverinfo > gpudriverinfo.txt
adb shell cmd gpu vkjson > vkjson.json
```

- **Per-app GPU time.** Android's vendor test VSR-3.3-004 requires the `gpu_work_period` tracepoint on phones launched with Android 14 or later, and KGSL emits it, so `--gpuwork` very likely prints rows on the Fold 7 **[inferred]**. Wait a minute after boot: the service starts 30 s late and retries for up to 30 s. The table resets whenever statsd collects it, so treat a falling total as a reset ([Power check] cross-note 2, findings 2–3).
- **`cmd gpu vkjson`** gives the driver's full Vulkan profile, including its extension list, which is still unread (section 3.1).

A 60-second Perfetto trace, no root. Save as `gpu.pbtx` on the Chromebook:

```
duration_ms: 60000
buffers { size_kb: 65536 fill_policy: RING_BUFFER }
data_sources {
  config {
    name: "linux.ftrace"
    ftrace_config {
      ftrace_events: "power/gpu_frequency"
      ftrace_events: "power/gpu_work_period"
      ftrace_events: "gpu_mem/gpu_mem_total"
      ftrace_events: "thermal/thermal_temperature"
      ftrace_events: "thermal/cdev_update"
    }
  }
}
data_sources { config { name: "android.surfaceflinger.frametimeline" } }
```

```sh
adb shell perfetto --query > perfetto-query.txt
cat gpu.pbtx | adb shell perfetto --txt -c - -o /data/misc/perfetto-traces/gpu.perfetto-trace
adb pull /data/misc/perfetto-traces/gpu.perfetto-trace
```

- Open the trace at ui.perfetto.dev, which "runs fully locally, in-browser". **Never commit a trace**: it lists every process on the phone.
- **What it cannot show** ([Power check] findings 4, 12; 53):
  - Qualcomm's own `kgsl/*` trace events are probably closed on a retail build, unless Samsung relabels them;
  - no Qualcomm `gpu.counters` or `gpu.renderstages` source was found on any Samsung phone;
  - FrameTimeline does not cover SurfaceView windows;
  - Android GPU Inspector's last release is 3.3.3 (20 January 2025). It needs a debuggable app and a validated device, and its GPU counters need the root-only `perfcounter` switch on Samsung Qualcomm phones. *Corrected 3 Dec 2026 ([Power check] 53, finding 12):* a validated device is not strictly needed: AGI 3.3.2 added "an option to bypass validation for unsupported devices", and Google's two pages disagree on whether an unlisted phone passes. The bypass does not open the `perfcounter` switch.

### 6.4 What the kit could add

In order of value for effort ([Power] "What the kit could add"):
1. `gpu_clock_stats`, `thermal_time` and `ifpc_count` at the start and end of every `f7 bench` run, with the share of work per step.
2. Both caps in every sample: `max_pwrlevel`, `min_pwrlevel` and `thermal_pwrlevel` beside `max_gpuclk`. *Done in part 4 Dec 2026:* `heat check`, `heat wait` and `bench` read `thermal_pwrlevel` and `max_pwrlevel` each sample (adb read both on the Fold 7 on 3 Dec, `gpuclk` refused; [chain-inbox](../../chain-inbox/2026-12-04-fold7-runs/data.md), RD4), and `f7 doctor` keeps both answers; `min_pwrlevel` is not read. Whether the level rises as the cap falls on this phone is staged as RO9.
3. Busy from `gpubusy` once a second; treat "0 0" as "GPU asleep at the read", not idle.
4. The GPU's own `temp` beside the battery temperature.
5. A per-step memory-vote table in `heatlog.py`.
6. `f7 doctor` probes: `--gpuwork`, `cmd gpu vkjson`, `perfetto --query`, the devfreq listing, `/sys/kernel/gpu/*`.
7. Per-app GPU time from `--gpuwork` deltas, with reset detection.
8. An optional `f7 trace` for one 60-second window, kept out of the repository.
9. Rules in the summaries: the ceiling is the lower cap; "clock equals cap" means capped, not GPU-limited; a run whose work sits mostly at 160–222 MHz is void.

## 7. Android 17 / One UI 9, and which firmware carries which driver

**The result.** For the GPU, One UI 9 brings presentation features from Android 17's own Vulkan loader, one driver extension and a newer shader compiler. It brings no new GPU feature, limit or format. Against that: the update is one-way, a new driver build empties Banana Native's pipeline cache, and Android 17 breaks the library apps use to load custom drivers. *Corrected 3 Dec 2026 (chain D7.29, D16.50; [FPS 06](../fps/06-memory-and-platform-stability.md), section 6.3):* that crash (SIGILL in libadrenotools' loader) depends on the Android base, not the API level: Google found it "not reproducible on Android 17 public builds yet" (9 Nov) **[vendor]**, it was reproduced on QPR3 Beta 4 on a Pixel, and a Galaxy S23+ on Samsung's Android 17 ran custom drivers **[report]**. So exposure starts after One UI 9's CP2A base, with One UI 9.5 at the earliest **[inferred]**. The evidence gives no GPU reason to update; the decision stays with the owner, under STATE's rule (no update before a cool-start baseline).

**What Android 17's loader adds, for any driver** ([Platform check] cross-notes 1–2; [Stock check] Q2):
- six device extensions: `VK_EXT_present_mode_fifo_latest_ready`, `VK_EXT_present_timing`, `VK_KHR_present_id`, `VK_KHR_present_id2`, `VK_KHR_present_wait2` and `VK_KHR_swapchain_maintenance1`;
- the FIFO_LATEST_READY present mode, the instance extension `VK_KHR_surface_maintenance1`, and HDR metadata without the HDR-display condition;
- in the NDK, `ANativeWindow_setProducerThrottlingEnabled` (API 37), which lets a Vulkan app stop `vkQueuePresentKHR` stalling the CPU.

Android 16's loader adds 8 entries ahead of the driver's list; Android 17's adds 13. The proof is a natural experiment: one Qualcomm build, a97e8c1cc4 (512.800.74), lists none of the six on two Android 16 phones and all six on an Android 17 phone **[8E]**.

**What it does not change:** no present-wait version 1, IMMEDIATE or FIFO_RELAXED still refused, pre-rotation unchanged (FALSE_PREROTATION logged and SUBOPTIMAL returned on every present while the transform differs), and nothing in GPU features, limits or formats. None of the owner's apps is shown to use the new extensions.

**What the driver itself adds.** Against the 2025 builds, `VK_EXT_rasterization_order_attachment_access`, and newer compilers: E031.47.18.30 on this phone **[F7]**, .50 on One UI 8.5 **[8E]**, .56 on One UI 9 **[F7-other, another unit]** ([Stock check] statements 14–17). *Corrected 3 Dec 2026 ([Stock] rows stock-driver-09 to -11, "measured-fold7-other, other units"; [Stock check] stock-driver-10 and -11):* .30 is this phone's own **[F7]** (log line 47). The One UI 8.5 and 9 builds were seen on other owners' Fold 7s **[F7-other, another unit]**: f61dec9117 on an SM-F966U (gen1recomp #1612), 0603ba43d2 on an SM-F966U (FauxVkDB report #2484, Android 17) and an SM-F966U1 (gen1recomp #3165). Of the compiler numbers, .56 is from FauxVkDB's page of that build and a developer's Fold 7 (orbis #23) **[F7-other, another unit]**, and .50 from FauxVkDB's page of f61dec9117 and an Adreno 830 phone whose model is not named (skia #4148) **[8E]**. Samsung's March and June 2026 builds are the same driver in every extension, feature, limit and format FauxVkDB compares.

**Firmware and driver** ([Stock check] Q1; [Horizon check] finding 1):

| One UI (Android) | Fold 7 driver build | Seen on |
|---|---|---|
| 8.0 (16) | 4316f069ec, 25 Apr 2025, 512.800.39 | this phone **[F7]**; an SM-F966B (31 Dec 2025) |
| 8.5 (16) | f61dec9117, 26 Mar 2026, 512.800.64 | an SM-F966U (20 Aug 2026) |
| 9 (17) | 0603ba43d2, 22 Jun 2026, 512.800.64 | an SM-F966U (report #2484, 15 Nov); an SM-F966U1 (28 Nov) |

- **This phone is most likely on One UI 8.0:** .39 on Android 16 fits 8.0 only **[inferred]**. Settings › About phone › Software information, or `adb shell getprop ro.build.display.id`, settles it. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* settled: `f7 doctor` read firmware F966U1UES5AYJ3 (build BP2A.250605.031.A3) on 2 Dec, a One UI 8.0 build **[F7]**, so the table's first row holds for this phone.
- **The patch number does not separate 8.5 from 9:** both report `0x80320040`. Only the build string or the compiler (.50 against .56) does.
- **The "after" side has been measured on another Fold 7** (#2484); the "before" side, this phone's own build, has not (section 9, test 1).

**Samsung's SM-F966U1 builds** (Samsung's list, read 3 December; [Stock check] 73; [Horizon check] finding 2): F966U1UES9AZC8 (14 Apr 2026), UEU9BZDN (13 May, "One UI 8.5"), UESABZE3 (26 May), UEUABZF1 (16 Jun), UESBBZG3 (15 Jul), **UESCBZH3 (1 Sep, the last Android 16)**, UEUCCZIH (6 Oct, "One UI 9"), UEUDCZJB (5 Nov), UESECZK2 (17 Nov, the newest on 3 December).

**The build ID names the AOSP flag set.** The Fold 7's Android 17 build is CP2A.260605.016; an S25 Ultra on Android 16 shows BP4A.251205.006, a OnePlus 13 BP2A.250605.015. `adb shell getprop ro.build.id` shows which set this phone's framework was built from **[inferred]** ([Platform check] finding 8).

**What does not count as evidence for the update** ([Horizon check] findings 3–4):
- the "38 % faster" figure on FauxVkDB's comparison is about the clock difference (1,200 against 832 MHz on different S25-family phones), not the driver;
- the extra passed checks come from a newer FauxVkTest app version (101 checks against 66), not the driver.

**Android 17 risks** ([Horizon check] 23, findings 10, 13; [Custom] summary 14):
- **libadrenotools**, which GameNative, Banana Native and Dolphin use to load custom drivers, crashes on Android 17 builds. Its upstream fix is still a draft (PR 27), issue 26 is open, and the last upstream commit is from 10 September 2024. Dolphin pins the library. GameNative's own fix (#2520) says "Custom drivers on an Adreno device with Android 17 are unverified." *Corrected 3 Dec 2026 (chain D7.29, D16.50; [FPS 06](../fps/06-memory-and-platform-stability.md), section 6.3):* not on every Android 17 build: the crash (SIGILL in the loader) depends on the Android base, not the API level. Google found it "not reproducible on Android 17 public builds yet" (9 Nov) **[vendor]**; it was reproduced on QPR3 Beta 4 on a Pixel, and a Galaxy S23+ on Samsung's Android 17 ran custom drivers **[report]**; so exposure starts after One UI 9's CP2A base, with One UI 9.5 at the earliest **[inferred]**. Banana Native's **System** driver path never loads the library. #2520 was checked on an AYN Odin 3 under Android 15 **[8E]**, not yet with custom drivers on an Adreno phone on Android 17.
- Android 17 QPR3 Beta 5 for Pixels (1 December) names no GPU driver, Vulkan or linker fix ([Horizon check] sweep).
- Wi-Fi drop reports after One UI 9 still list the Fold 7, but the one named Fold 7 owner lost Wi-Fi calling, not Wi-Fi itself **[report]**. Wireless debugging depends on Wi-Fi.
- On Android 17, DXVK 3.2's pacing would find `VK_EXT_present_timing`, but it also needs VSync on, which STATE keeps off.

## 8. What is coming, and what changed on 2–3 December

**The result.** Nothing dated in the next three months changes what the Adreno 830 can do in the owner's apps. What does touch the phone:
- a December firmware for the SM-F966U1, likely soon. It will be Android 17, so installing it is the one-way move of section 7;
- GameNative v1.4.2, Banana Native's change of signing key, and a steady flow of community drivers;
- Qualcomm's "DirectX 12 driver" is a rumour about its newest chips, not about the 830.

Everything below comes from [Horizon] with the corrections of [Horizon check], read up to about 03:55 UTC on 3 December. Dates not stated by a source are marked **[inferred]**.

### 8.1 Announced

- **Snapdragon 8 Elite Gen 6** (22 September 2026), with the Adreno 845 and the Adreno 850. Qualcomm's figures, as the press reports them: "35% improved GPU performance and 40% power efficiency" over the Gen 5, and 44 % more GPU performance for the Extreme, which has 18 MB of High Performance Memory **[vendor]** ([Horizon check] 01). Qualcomm's kernel patch says the 845 "doesn't have the MALU block", the matrix cores the 850 has **[doc]** ([Horizon check] 05). The press disagrees on whether the standard Gen 6 has any of that memory **[report]** ([Horizon check] 02, not confirmed). None of it reaches the 830; section 2 lists what even the 840 has.
- **Upstream work is for the newer GPUs.** Qualcomm posted kernel patches for the 850 and 845 on 23 September and wrote "We will post the Mesa support and linux-firmware support soon". Its XDC 2026 slides say "Gen8 (a8xx, x2-*) support!" and, for its own test lab, "Upcoming devices: a8xx (prob a840?)"; the slides' platform table has no Adreno 830 row **[doc]** ([Horizon check] 05, 06).
- **Turnip is improving for every Adreno.** Igalia, which works on Turnip for Valve's Steam Frame, wrote on 3 November that "in many cases Turnip is now faster than the proprietary driver" **[vendor]**. Its "168 changes" figure was not found in the passages the check read ([Horizon check] 34).
- **Mesa releases.** 26.3.0 (9 November) added "ci: add Qualcomm LAVA lab". 26.3.1 (18 November) brought three Turnip changes: `VK_KHR_shader_maximal_reconvergence`, "Lower terminate to demote in fragment shaders" and "Disable LRZ for imported depth images" **[doc]** ([Horizon check] 32, 33).
- **No new Qualcomm Vulkan extension.** The Vulkan spec's releases 1.4.362 to 1.4.369 (4 September to 20 November) added nine extensions, none from Qualcomm **[doc]** ([Horizon check] 53).

### 8.2 The calendar, to about March 2027

| What | When | Basis |
|---|---|---|
| SM-F966U1 December build (Android 17) | December, no date | likely soon **[inferred]** |
| FEX-2612 | early December | monthly so far **[inferred]**; not out on 3 Dec |
| GameNative v1.4.2 | mid-December | prerelease on 2 Dec **[inferred]** |
| Mesa 26.3.2 to 26.3.8 | every two weeks to 24 Feb 2027 | Mesa calendar **[doc]**; 26.3.2 is late |
| Mesa 27.0 | rc1 13 Jan 2027; final 3 Feb at the earliest | Mesa calendar **[doc]** |
| Newer Qualcomm A8xx extraction | within weeks | 23 Oct, 6 Nov, 24 Nov **[inferred]** |
| VKD3D-Proton 3.2 | no date | by March **[inferred]** |
| Banana Native under the new key | next release, no date | its v0.3.54 notes **[doc]** |
| Android 17 QPR3, Pixels | early 2027 | press **[report]** |
| One UI 9.5 | "early 2027", Galaxy S26 first | press **[report]** |
| One UI 10 (Android 18) | "July or August 2027" | press **[report]** |
| Turnip mesh shaders upstream | none announced | unlikely by March **[inferred]** |
| Qualcomm DirectX 12 driver | none given | rumour (8.3) |

What each means for the owner ([Horizon] forward look):
- **The December build:** against One UI 9's driver it is unlikely to bring a new GPU driver (the November builds had no GPU notes). Against this phone's April 2025 driver it most likely brings One UI 9's **[inferred]**. Not before the cool-start baseline and test 1 (section 9).
- **FEX builds** reach new GameNative containers only; the GTA V container keeps its FEX until it is changed by hand. The menu path was not checked.
- **GameNative v1.4.2:** rebase the F7 patches only if it brings something needed; `c1dc119` already has #2520.
- **Mesa releases:** nothing to do. The community A8xx Turnip builds come from Mesa main, so release dates matter little.
- **A new Qualcomm extraction:** try it only from a cool start. FauxVkDB has no Adreno 830 report on 891.17 yet.
- **VKD3D-Proton 3.2:** keep Enhanced on 3.1 until 3.2 has been tried. Its author calls 3.1 "the last 'stable' release before plunging into uncharted territory" ([Horizon check] 38).
- **Banana Native's key:** back up saves and export the pack before the next release (STATE item 9).
- **One UI 9.5:** no Fold 7 build seen; Samsung's Q1 2027 timing "hasn't been confirmed" ([Horizon check] 18). It is also one-way.

### 8.3 Rumours and absences

- **Qualcomm's DirectX 12 driver.** Geekerwan, a YouTube channel, ran Cyberpunk 2077 and Black Myth: Wukong in DirectX 12 mode on a Qualcomm reference phone with a Gen 6 chip and said Qualcomm staff told it the company has begun such drivers. VideoCardz and TweakTown say no frame rates were given; only XDA says both "averaged just over 30fps". Qualcomm "has not confirmed the plans, performance, supported devices, or release timing" (TweakTown), and nothing newer appeared by 3 December **[report]** ([Horizon check] 09–11). It is about Gen 6 hardware. Keep planning Enhanced on VKD3D-Proton.
- **The Android 17 bypass crash on a Samsung phone:** none reported (searches of 3 December). The crash is pinned to Google's QPR3 betas for Pixels: GameNative's report names QPR3 Beta 4 ([Horizon check] summary 4, 20, 21).
- **Turnip mesh shaders:** none upstream. Banners-Turnip's 2 December build of Mesa main says its Standard build has "no mesh shaders, no wave32"; mesh shaders come only in community A8xx builds that emulate them with compute ([Horizon check] summary 5). Keep Banana Native on the system driver.
- **Snapdragon Profiler:** no 2026 release found ([Horizon] section 6). Android GPU Inspector's last release is 3.3.3 (section 6.3).

### 8.4 Translation layers and apps

- **VKD3D-Proton 3.1** (28 October): "various fixes catering to QCOM hardware" and Wave32 workarounds, made for the Steam Frame, which runs Turnip. Untested on the Fold 7; keep 3.1 because it is the newest stable release ([Horizon check] 38). *Corrected 3 Dec 2026 (section 10.1, row 51; chain D8.27):* the DirectX 12 probe of 2 Dec ran on 3.1 (the set-up as recorded); no game has run on it yet.
- **vkd3d-proton after 3.1**, commit titles only **[lead]** ([Translation check] finding 8):
  - "vkd3d: Flip the default for descriptor heap" (4 November), which 3.1 left off;
  - "vkd3d-shader: Validate RayQuery capability against exposed RT tier." (23 November);
  - "vkd3d: Add optimized vtable for descriptor heap copies on Turnip." (26 October).

  *Corrected 3 Dec 2026 (chain D15.44, D12.54; the vkd3d-proton repository read with git on 3 Dec):* the Turnip commit is in 3.1: `e2bc8fe` (26 October) is an ancestor of tag v3.1 **[doc]**. Only the descriptor-heap default (`de580e7`, 4 November) and the RayQuery tier check (`166ff4e`, 23 November) came after it, on master. Its copy routine runs only on 3.1's `VK_EXT_descriptor_heap` path, which no driver on this phone offers **[doc]**.

  So a later vkd3d-proton may behave differently on Turnip. Re-run the probe on any new version.
- **DXVK 3.2** (26 November): its frame pacing needs `VK_EXT_present_timing`, VSync on, and Gamescope's WSI (`ENABLE_GAMESCOPE_WSI=1`) or a Wayland Proton. Android 16 lacks the extension whatever the settings, so nothing changes for Legacy ([Horizon check] 36, 56). Whether GameNative ships 3.2 was not checked.
- **FEX-2611** (5 November): "around a 1.9x perf improvement for heavy SHA code", meaning x86 SHA instructions that FEX translates, and arm64ec "Makes Arxan protected games run slightly faster" **[doc]**. F7 Wine patch 0003 moves Wine's own SHA-256 to the ARMv8 instructions, so the two overlap only in part. Keep 0003 until an A/B says otherwise **[inferred]** ([Horizon check] 39, 57).
- **GameNative after the F7 base:**
  - **v1.4.2-prerelease** (2 December, `645da3f`): #2520, the 20261127 archives, FEX 2611-gn-13 for new containers, the experimental x86-64 Wine mode (#2548) and Steam downloads to USB drives (#2542). On Android 16 only #2542 is of use ([Horizon check] sweep). *Corrected 3 Dec 2026 (chain D16.49, L16.2):* since 3 Dec the prerelease (`f674209`) also has in-game upscaling (#2554), off by default and unmeasured, for games that themselves call DLSS, FSR or XeSS. On Android 16 what may be of use is #2542 (a USB drive), the anti-cheat switch (a slower fallback) and, untested, that upscaler.
  - **#2555** (3 December) came after it, so in the prerelease the x86-64 switch sets `PROTON_NO_NTSYNC=1` for the whole container **[inferred]**. Keep that switch off for GTA V (section 3.4). *Corrected 3 Dec 2026 (chain O16.2, D16.46):* the tag then moved to `f674209`, which holds #2555, and both of the prerelease's APKs (3 Dec: the standard one and the Quest headsets' `-legacy-xr` build) were built from it, so in that APK the x86-64 mode keeps in-process sync on (unmeasured); only builds from before #2555, such as `645da3f`, turn ntsync off for the whole container.
  - **Proton Wine 11.0-3** test builds are "provided for testing purposes only" and were rebuilt on 1 and 3 December. F7 Wine is on 11.0-2, so the patch port (STATE item 6) can wait ([Horizon check] 42).
- **Banana Native** v0.3.54 and v0.3.55-preview (28 November) are the last builds under the current key: "It installs once as a new app" ([Horizon check] 43).
- **Dolphin:** 2609b (8 November) is still the newest release ([Horizon check] 44).

### 8.5 Community drivers: the newest

- **Qualcomm 891.17** for the A8xx (StevenMXZ, 24 November): no Adreno 830 report yet. Before it: 891.7 (5 October, built 7 September, "extracted from Honor Firmware"), 891.11 (23 October, "extracted from Xiaomi sources") and 891.14 (6 November) ([Horizon check] 45 and the 891.7 row).
- **Turnip R3 / v40** (23 November): mesh shaders by emulation (section 3.2).
- **faux123 v1.2.10** (10 November): rated Verified on the Adreno 830 **[8E]** ([Horizon check] 47).
- **Banners-Turnip v27.0.0-20261202** (Mesa main `3d0986d`): "not tested on a device". Its notes repeat section 3.2's warning: with double threadsize on, "subgroup math in compute shaders (subgroupAdd, shuffle, ballot, …) returns wrong results on an Adreno 830" **[report]** ([Horizon check] sweep, finding 11).
- **Samsung's own driver:** FauxVkDB's newest stock build for the 830 is still One UI 9's 0603ba43d2 (latest report 29 November). The phone's 4316f069ec has no report ([Horizon check] 46, finding 1).

### 8.6 The sweep of 2–3 December

Feeds and pages read between about 02:30 and 03:55 UTC on 3 December ([Horizon check] sweep):

| When (UTC) | What happened | For the Fold 7 |
|---|---|---|
| 1 Dec | A GameNative fork: the 20261127 wrapper archives fail to load the driver on a Galaxy Tab S12+ (Mali); fixed in the fork | the F7 build uses these archives: test 6 |
| 1 Dec | Android 17 QPR3 Beta 5, Pixels; no GPU, Vulkan or linker fix | nothing |
| 1 Dec | GameNative #2548 (x86-64 mode, Proton 11.0-3 in the manifest), FEX gn-10 and gn-11 | not in `c1dc119` |
| 1 and 3 Dec | Proton Wine 11.0-3 test builds | the port can wait |
| 2 Dec | Valve: six experimental-bleeding-edge-11.0 Proton builds | nothing directly |
| 2 Dec 07:00 | GameNative #2552: FEX gn-13 the default for new containers | the GTA V container keeps its FEX |
| 2 Dec 11:15 | Banners-Turnip v27.0.0-20261202 | no mesh upstream; the wave warning |
| 2 Dec 12:42 | GameNative #2542: downloads finish on USB drives Samsung mounts only at `/mnt/media_rw/` | only if Enhanced goes to a USB drive |
| 2 Dec 15:24 | GameNative v1.4.2-prerelease | on Android 16 only #2542 helps. *Corrected 3 Dec 2026 (chain L16.2):* also the anti-cheat switch, a slower fallback, and, since the tag moved to `f674209`, in-game upscaling (#2554), off by default and unmeasured |
| 2 Dec | One UI 9.5 Beta 2 ("ZZKU", 5 December patch), Galaxy S26 only | no Fold 7 build |
| 2 Dec | Pixel Android 17 December update | Pixels only |
| 2 Dec | ACNH-Universal merges a copy of the open libadrenotools fixes: "No NDK build ran." | apps fix the crash one by one |
| 3 Dec 02:51 | GameNative #2555: ntsync stays on in the x86-64 mode | after the prerelease's first tag; in the moved tag `f674209` and its APK (corrected 3 Dec 2026) |
| 3 Dec | Samsung's SM-F966U1 page still ends at UESECZK2 (17 Nov); no December bulletin | a build is likely soon; Android 17 |
| 3 Dec | Mesa 26.3.2, due 2 Dec, not out | nothing |

**Nothing new on 2–3 December from:** Qualcomm; StevenMXZ (newest 891.17 and 886.6, 24 November); K11MCH1, whitebelyash, faux123 and WinNative's driver page; WinNative, Winlator Ludashi and Winlator; Banana Native; Dolphin; DXVK (3.2), VKD3D-Proton (3.1) and FEX (2611.1; 2612 not out); the Vulkan spec and loader (1.4.369); Phoronix (30 November to 2 December). No Samsung phone was reported with the bypass crash.

## 9. Tests, cheapest first

**How to run them.** Tests 1–10 read what the phone and its drivers offer, not how fast they run, so heat does not void them. Tests 11–15 are measurements, and STATE's rules apply: a cool start, one change per session, unplugged over wireless debugging, never back to back. Everything runs from the Chromebook, and nothing here touches the firmware. Read every file for personal details before it goes near the repository (CLAUDE.md).

### 9.1 Read only, about 15 minutes in all

**Test 1. Record the phone and its driver** (5 minutes; before any update). Do it together with STATE's open item 1 (`python3 kit/f7.py doctor` and `adb shell dumpsys thermalservice`), on a cool phone ([Stock] and [Platform], "What the Fold 7 can use"):

```sh
adb shell getprop ro.build.display.id
adb shell getprop ro.build.id
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.security_patch
adb shell getprop ro.build.version.oneui
adb shell getprop ro.boot.bootloader
adb shell getprop ro.gfx.driver.0
adb shell getprop ro.gfx.driver.1
adb shell settings get global updatable_driver_all_apps
adb shell pm list packages | grep -i -E "gamedriver|driver"
adb shell cmd gpu vkjson > vkjson.json
```

| Result | Means |
|---|---|
| One UI 8.0 | as section 7 expects for driver .39. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* already read: `f7 doctor` found F966U1UES5AYJ3, One UI 8.0, on 2 Dec |
| One UI 8.5 | section 7's firmware-to-driver table does not hold for this phone |
| `ro.gfx.driver.0` and `.1` empty | Android has no updatable GPU driver here, so no developer setting can change the system driver |
| a driver package listed | new: record its name |
| `updatable_driver_all_apps` "null" or 0 | the default |
| `vkjson.json` | the driver's full profile: count the extensions (164 expected **[inferred]**), read the device ID (0x44050001 or 0x44050000, section 2), and look for `VK_KHR_performance_query`. *Corrected 3 Dec 2026 (chain L11.26, O11.1):* 0x44050001 is expected (revision 2); 0x44050000 would mean revision 1, whose tables never reach the 1,200 MHz this phone logs |

**Test 2. Can the shell read the GPU?** (1 minute, game closed.) Section 6.1's four commands and the cooling-device line.

| Result | Means |
|---|---|
| values print | the kit can log clock, both caps, busy and GPU temperature once a second without root (section 6.4) |
| "Permission denied" | SELinux closes them to the shell; follow the GPU through the apps' own logs and Perfetto (test 3) |
| `freq_table_mhz` is not section 2's 15 steps | this phone's table differs from Samsung's SM8750 tree; redo section 2's memory table |

**Test 3. Per-app GPU time and Perfetto** (2 minutes, at least a minute after boot). Section 6.3's first two commands, then `adb shell perfetto --query > perfetto-query.txt`.

| Result | Means |
|---|---|
| the format prints and `--gpuwork` lists apps | per-app GPU time is readable without root (section 6.4, item 7) |
| `--gpuwork` still empty | the service did not attach; no per-app GPU time this way |
| a `gpu.counters` or `gpu.renderstages` source is listed | new: none was found on any Samsung phone |

**Test 4. Which apps Android treats as games** (1 minute):

```sh
adb shell cmd game list-modes app.gamenative
adb shell cmd game list-modes app.gamenative.f7
adb shell cmd game list-modes dev.nxnative.android.f7
adb shell cmd game list-modes org.dolphinemu.dolphinemu
```

| Result | Means |
|---|---|
| modes listed | Android's Game Mode levers (section 5.2) reach the app |
| "is not of game type" | they do not. For Banana Native it also means the repository's reading of its manifest is wrong (section 10). *Corrected 3 Dec 2026 (chain D18.29):* the official v0.3.54 manifest declares the category (line 24) and no F7 pick or patch touches it, so modes are expected for `dev.nxnative.android.f7` **[inferred]**; this result would prove that inference wrong |

**Test 5. Does the system turn Dolphin's frames?** (1 minute, after a Dolphin session.) Restart the phone, play Dolphin the way you mean to, then run `adb shell dumpsys gpu --gpustats`. Find `appPackageName = org.dolphinemu.dolphinemu` and read `falsePrerotation`; read the same for `app.gamenative` ([Platform] "What the Fold 7 can use" 1; open question 9).

| Result | Means |
|---|---|
| 1 | at least once since the restart the system had to turn Dolphin's frames, an extra composition pass (1–3 ms on a Pixel 4 XL **[other]**). Hold the phone the other way, or use the inner screen |
| 0 | no turn |

That the count clears on restart is **[inferred]**: the stats live in a service's memory.

### 9.2 One short app run each, no measurement

**Test 6. The F7 GameNative build's first log** (no extra time). At the first start of any game in `app.gamenative.f7`, with wireless debugging connected:

```sh
adb logcat -d | grep -E "Found no drivers|libvulkan_wrapper.so|Falling back to System driver"
```

`python3 kit/f7.py winediag collect --zip` also keeps GameNative's logcat lines (`kit/wine/README.md`).

| Result | Means |
|---|---|
| no line | the 20261127 Adreno wrapper archive loads on this phone |
| "Found no drivers", or "loader_icd_scan: Failed loading library … libvulkan_wrapper.so" | it fails here as on the Galaxy Tab S12+, as GameNative's #2562 expects on Samsung phones (chain D16.51). Keep GTA V in the official app, which stays installed beside the F7 build; rebuild the F7 build on master at or after `27468b6` (#2562), which drops the `libandroid.so` dependency |
| "Driver not found: … - Falling back to System driver" | that run used the phone's own driver. Pick the driver again under **Graphics Driver Version** before trusting any result |

Sources: [Horizon check], "What the Fold 7 can use" item 2; [Custom check] statement 4.

**Test 7. The DirectX 12 probe on the phone's own driver** (5–10 minutes). As in `kit/wine/tools/d3d12probe/README.md`, "Run it in GameNative", with every setting as in the passing run except **Graphics Driver Version: System** (keep **Graphics Driver: Wrapper**). Rename the earlier `Download/F7/d3d12-probe.txt` first, because each run overwrites it. Read the second pass ("without VKD3D_FEATURE_LEVEL"), not the summary's "Feature level 12_0" or "Shader model" lines ([Translation] experiment 1; [Translation check] finding 1).

| Result | Means |
|---|---|
| the adapter is named "Wrapper(…)", or shader model 5.1 and "wave ops no" | the phone's Wrapper is the public code, and the passing Turnip probe ran without it. Read **Use Adrenotools Turnip** in the probe's container (expect off) and set Enhanced's container the same way |
| no "Wrapper(" in the name; 11_1, shader model 6.0, lanes 64–64; tiled texture probably FAILS | the phone's Wrapper passes the driver through, unlike the public sources, and the phone's own driver stops at 11_1, as section 3.1 expects **[inferred]** |
| 12_0 or higher | section 3.1 is wrong: the phone's own driver is a second option for Enhanced |

**Test 8. 64-wide waves on V30** (5–10 minutes). The probe again on the passing set-up (Turnip Gen8 V30), with one variable added: **Edit container › Environment › +**, name `FD_DEV_FEATURES`, value `supports_double_threadsize=0`. Copy it exactly: a misspelt feature name makes Mesa exit, and the probe closes at start ([Silicon check] finding 1).

| Result | Means |
|---|---|
| "lanes 64-64", still 12_0 and shader model 6.6 | the switch works on V30. The evidence favours keeping it for Enhanced: the 128-wide setting gave wrong compute results on an Adreno 830, and 64 cost no speed there **[report]**. The owner decides |
| still "lanes 64-128" | the variable does not reach V30 through GameNative; only a build of current Mesa (Banners-Turnip, R3) gives 64 **[inferred]** |
| the probe closes at once | check the spelling, then remove the line |

Whether V30's shader compiler follows the switch too was not checked; the probe shows only what Vulkan reports. *Added 5 Dec 2026:* from version 2 the probe answers that itself. Its **wave check** ([the probe's README](../../kit/wine/tools/d3d12probe/README.md), "The wave check") runs a compute shader with `WaveActiveSum`, `WavePrefixSum`, `WaveActiveBallot` and `WaveReadLaneAt`, with the whole wave and in a branch two lanes in three take, checks every thread's results on the CPU and records the wave width each one actually ran at. It does this three times: once as the driver picks the width, as for a game, then at `WaveSize(64)` and at `WaveSize(128)`. It needs no step of its own: tests 7 and 8 and the driver probes of `kit/wine/ENHANCED.md` step 2, item 5, read it from the same runs (V30, V30 with the switch, System).

| Wave check, driver's choice | Means |
|---|---|
| "all right, 64-lane waves" on V30 with the switch | the switch reaches the compiler too, and wave operations are right at 64 lanes |
| "all right, 128-lane waves" on V30 | Banners' failures do not show in these four operations through VKD3D-Proton on this phone; it does not clear every wave operation a game uses **[inferred]** |
| "N of 49152 threads WRONG" on V30, and "all right" with the switch or on System | the 128-wide setting gives wrong wave results on this phone too: keep the switch for Enhanced (S15.5), and that is a first [F7] reading of what Banners measured on an AYANEO Pocket FIT Elite |
| wrong on every driver | look at the probe first (its first wrong value is in the report), not the drivers |

**Test 9. Turnip outside GameNative: the property route and the device name** (10 minutes). Use an app that loads Turnip without setting `TU_DEBUG`: Dolphin, with a Turnip from current Mesa (R3 or faux123 v1.2.10) under **GPU Driver** and a game on Vulkan, or Banana Native after run A and the flicker A/B. Force-stop the app, then:

```sh
adb shell setprop debug.mesa.tu.debug startup
adb shell getprop debug.mesa.tu.debug
# start the game, then:
adb logcat -d | grep "TU_DEBUG=0x"
```

Read the GPU name in the app's own log (Dolphin's `Logs/dolphin.log` when logging is on; Banana Native's shared log). A reboot clears the property ([Custom check] cross-note 3; [Silicon check] finding 7).

| Result | Means |
|---|---|
| a `TU_DEBUG=0x…` line | the property route works without root, so Banana Native and Dolphin can get Turnip switches this way |
| no such line | the property is not read, or Mesa's log does not reach logcat (not checked); in Banana Native, try **Extra environment** |
| the name ends " (raytracing disabled)" | the fuse turns ray tracing off on this chip; research 02's ray-query line is wrong for this phone (section 10) |
| no such suffix | ray queries are open to Vulkan apps on Turnip; DirectX ray tracing stays at tier 0 regardless (section 2) |

**Test 10. A public profile of the phone's driver** (about a minute; the owner's call). FauxVkTest (Play Store `com.faux.vktest`) checks the driver and publishes the phone model and driver to FauxVkDB, a public database. It would be the first public profile of build 4316f069ec. Do it before any update, or the build is gone ([Stock] "What the Fold 7 can use" 6).

### 9.3 Measured, one per cool session

**Test 11. Holding Banana Native's panel at 30 Hz.** Three routes, one per session, in a light scene at the 30 fps cap (section 4.3):
- `DM_VK_FRAME_RATE_COMPAT=1` in the game's **Extra environment**;
- `DM_VK_FRAME_RATE_TOUCH=0` in the same field;
- only if test 4 lists modes for `dev.nxnative.android.f7`: `adb shell cmd game set --fps 30 dev.nxnative.android.f7`, checked with `adb shell dumpsys SurfaceFlinger | grep -A1 GameFrameRateOverrides`, and undone with `adb shell cmd game reset dev.nxnative.android.f7` (section 5.2). Restart the app after setting and after undoing.

| Result | Means |
|---|---|
| the panel stays near 30 Hz through new windows and touches | that route holds the panel where the app's own vote did not; whether to keep it is the owner's call |
| it still climbs back to about 120 Hz | neither vote priority nor touch boost is the cause; keep reading the panel line in each log |

The 1 December build read the panel only at each swapchain and for 300 presents after each vote, so between those points Developer options › **Show refresh rate** is the only witness ([Platform] open question 9). With the Game Mode override at 30, a 20 fps cap would meet a 30 Hz panel, which 20 does not divide, so try that route only at 30 **[inferred]**.

**Tests 12–14 need GTA V running** (Legacy is blocked by its activation code, Enhanced is not downloaded). Use one scene, `f7 bench`, and its late-frame verdict for each.

**Test 12. Concurrent binning off on V30.** In the game's **Edit container › Environment**, change `TU_DEBUG` from `noconform` to `noconform,nocb`; GameNative still appends `nolrz` ([Custom check] finding 1). *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`: `app/src/main/java/com/winlator/core/envvars/EnvVarInfo.kt` lines 197–205, `SettingsEnvVars.kt` lines 47–72, `EnvironmentTab.kt` lines 83–181; the same at `645da3f` and `f674209`; read 3 Dec 2026; chain D17.44):* GameNative cannot set `nocb` that way. The `TU_DEBUG` line is a pick-list of 26 names (startup, nir, nobin, sysmem, gmem, forcebin, layout, noubwc, nomultipos, nolrz, nolrzfc, perf, perfc, flushall, syncdraw, push_consts_per_stage, rast_order, unaligned_store, log_skip_gmem_ops, dynamic, bos, 3d_load, fdm, noconform, rd, deck_emu) without `nocb`; ticking a name rewrites the line from listed names only, and **+** offers the same list once the Name reads `TU_DEBUG` **[doc]**. Two untested routes: in **+**, type the Value before the Name, which most likely keeps it **[inferred]**; or the game's menu › **Export config**, edit `TU_DEBUG` in the file, then **Import config**, which applies the file's variables as text (`ContainerConfigTransfer.kt` lines 78–121, `BestConfigService.kt` lines 1060–1074) **[doc]**. Otherwise binning goes off only with a driver that forces `nocb` itself, such as GameNative's V38 (test 13), which changes more than binning.

| Result | Means |
|---|---|
| fewer late frames with `nocb` | V30's concurrent binning costs this game, as upstream found on desktop games; keep `nocb` while on V30 |
| no difference | the likely outcome: Turnip draws DXVK and VKD3D-Proton games directly, where binning rarely runs **[inferred]** |

**Test 13. V38 against V30.** **Graphics Driver Version: Turnip Gen8 V38**, nothing else changed. V38 adds the KGSL zero-timeout fix and turns concurrent binning off ([Custom check] finding 1; [Silicon check] statement 7). *Corrected 3 Dec 2026 (chain O12.4, from the maker's build recipe of 30 Sep and GameNative's manifest; chain L12.4, D12.64):* GameNative's `Turnip_Gen8_V38.zip` has the size of the release's plain zip (2,765,405 bytes), not the Patched one's, so it is most likely the plain build, which shares only the three A8XX fixes of the Patched recipe's six patches and has no mesh-shader emulation **[inferred]**. Its recipe ("Patchs2") polls KGSL instead of sending a 0 ms wait, forces `nocb`, raises compute shared memory from 32 to 64 KiB, turns per-sample interpolation off on every GPU (V30: the A810 only) and, like V30, runs 128-wide waves **[doc]**. With a Mesa base six months newer, a V30-to-V38 switch changes at least five things at once (the KGSL wait, `nocb`, 64 KiB, per-sample interpolation, the base), not two. In GTA V's driver order this A/B comes after V30 against a Banners-AIO of 24 Nov 2026 or later (chain C12.3, O12.2, O17.6).

| Result | Means |
|---|---|
| better on V38 | one of those changes helps; test 12's result says whether it was binning |
| no difference | V30 stays. The KGSL fix mattered for DirectX 12 in the demo, so for Legacy a null result is expected **[inferred]** |

**Test 14. LRZ on.** **Turnip T30** or **Rutabaga-26.10.10**, whose names lack "gen8", so GameNative adds no `nolrz`: one session as they come, one with `nolrz` typed into `TU_DEBUG`. Same driver both times, so only LRZ changes ([Translation check], corrected statement on Summary 7 and Experiment 2, which replaces the refuted R1 test). *Added 3 Dec 2026 (chain O12.4):* that T30 and Rutabaga run with LRZ on is inferred from their Mesa bases (LRZ on for gen8 in Mesa main since January 2026); their makers' patches are not published. Both predate Mesa's 4 Nov fix for partial LRZ fast clears on A8xx (`2ce86eedc5`, "Fixes e.g. Conan Exiles"), as do V30 and V38, so a corrupted picture with LRZ on may be that bug rather than LRZ itself **[inferred]**. *Corrected 3 Dec 2026 (chain L12.10, D12.72, O12.2, D17.44):* the LRZ arm is the driver A/B's Banners-AIO of 24 Nov 2026 or later (arm B2 of O12.2) or R3, not T30 or Rutabaga. GameNative adds `nolrz` only to driver names with "gen8", and the AIO's and R3's names lack it, so they run with LRZ on; they also have Mesa's 4 Nov A8XX LRZ fix, which T30 and Rutabaga, by date, most likely lack, as V30 and V38 do. A fair A/B sets `nolrz` the same on both arms: it is one of the names in GameNative's `TU_DEBUG` list (**Edit container › Environment**, tick it in the `TU_DEBUG` line).

| Result | Means |
|---|---|
| better without `nolrz` | LRZ helps this game, and GameNative's forced `nolrz` costs V30 and V38 the same; that is a GameNative patch question |
| no difference | expected in direct rendering, where LRZ "typically produces much less performance benefit than with binned rendering" **[vendor]** |

**Test 15. Dolphin A/Bs** (NFL Street 2; one change per session). The kit's manifest already plans two: internal resolution 2x against 3x, and the system driver against a Turnip A8xx (`kit/manifests/nfl-street-reborn.json`, with the corrected menu paths of section 10). *Corrected 3 Dec 2026 (chain S19.3, O19.2, C12.6, D7.14, C7.8):* the driver arm is the system driver against a current Turnip, a Banners-AIO of 24 Nov 2026 or later or StevenMXZ's R3, not Banners' zip named "A8xx", and it comes last. Each arm needs three alternated runs of at least 21 minutes, each from a cool start (`f7 bench --package org.dolphinemu.dolphinemu --target 60 --minutes 21`): the late-frame verdict judges minute 2 onwards and needs 20 judged minutes, and one run per arm is only a hint. Add a third: Vulkan against OpenGL, the backend Dolphin starts on (section 4.4). Read Dolphin's speed percentage beside the frame counter. On 2609b with the system driver, wrong colours would mean the colour fix's gate misses this driver; on Turnip, Dolphin uses none of its Qualcomm workarounds.

**Not yet, or only after run A:**
- Qualcomm 891.14 or 891.17 in Banana Native, against the system driver (sections 3.3 and 4.3);
- `TU_AUTOTUNE_ALGO=prefer_gmem` (or `bandwidth`) for GTA V on a Turnip of current Mesa: tiles instead of direct rendering. Mesa's own comment expects direct rendering to win for DirectX games ([Silicon check] finding 3);
- `MESA_SHADER_CACHE_MAX_SIZE=1G`, Mesa's own default, instead of GameNative's 512MB: look for fewer hitches in the second session ([Translation] experiment 4);
- the DXVK A/B already planned in `../fps/notes/gtav-translation-stack.md` (row 7 of its A/B table);
- Game Booster+'s PreTransform for Dolphin on the cover screen, then test 5 again; untested, and it may restart the game ([Platform] "What the Fold 7 can use" 2).

## 10. Corrections for the repository

These are for the session that updates the repository; this report changed no other file. How to apply them:
- Reports 01–11 keep their body text. Add each item to the dated note at the top of the report and to the corrections log in the top-level `README.md`.
- Add a row for each fix to [STALE-FIXED.md](../STALE-FIXED.md), where STATE.md's "Stale statements fixed" tables moved on 3 Dec (CLAUDE.md).
- The eight notes in this folder were not edited either. Where a fact-check corrects a note, the fact-check wins, and this report uses its wording.

Each row gives the line as read on 3 December, a short quote of what it says, and what it should say, with the fact-check that supports it.

### 10.1 The DirectX 12 probe and GTA V Enhanced

*Corrected 5 Dec 2026 (chain-inbox GRD7, GRL5):* the probe creates a reserved buffer and texture and maps no tile; where a wording below says tiled resources "work", read "are created; binding them is untested".

**`research/STATE.md`**

| Line | Says now | Should say |
|---|---|---|
| 19, Enhanced row | "feature level 12_0 is real, not claimed; tiled resources work" | Add: on Turnip Gen8 V30 behind the Wrapper, the set-up ENHANCED.md records (the file names no driver). The measurement is the second pass's "highest feature level: 12_0; shader model 6.6"; the "create … ok" lines are not tests. The phone's own driver would most likely stop at 11_1 ([Translation check] 02, 12; [Stock check] 47, 76) |
| 91, Stale statements, ENHANCED row | "On the Fold 7's driver, tiled resources work and 12_0 is real" | "On Turnip Gen8 V30 (GameNative's Wrapper), tiled resources work and 12_0 is real; the phone's own Qualcomm driver lacks sparse aliasing, so with it VKD3D-Proton stops at 11_1" ([Stock] contradiction 1; [Stock check] 45–47) |

**`kit/wine/ENHANCED.md`** (do not copy its release link, which names an account)

| Line | Says now | Should say |
|---|---|---|
| 8 | "(Turnip, or Qualcomm's through a wrapper)" | Add: the passing probe ran on Turnip; Qualcomm's own driver would most likely give 11_1 ([Stock check] 45–47) |
| 9 | Turnip "reported without the sparse memory" (Adreno 740) | Keep as context; add that on the 830 Turnip has tiled resources and Qualcomm's driver lacks sparse aliasing ([Stock check] 45–47; probe **[F7]**) |
| 37 | "Turnip Gen8 V30 (GameNative's default for Adreno 8xx)" | "for Adreno 830–839"; 840–849 get T26, 850–859 Rutabaga ([Custom check] statement 9) |
| 40, step 5 | compare VKD3D 2.14.1, then Turnip Gen8 V38 | Add: V38 most likely still runs 128-wide waves; for 64-wide waves use `FD_DEV_FEATURES=supports_double_threadsize=0` on V30 (test 8) ([Silicon check] statement 7, finding 1). *Corrected 3 Dec 2026 (chain D17.39, D12.64, C12.3):* V38 runs 128-wide waves **[doc]** (its recipe's gen8 stack; that GameNative's zip is that build rests on its size **[inferred]**). GTA V's driver order is chain C12.3: before Enhanced's first start, probe V30, V38 and a Banners-AIO of 24 Nov 2026 or later; V30 starts the game, since a pass makes a driver eligible, not better; then V30 against that AIO, with `nolrz` set the same on both; V38's game A/B follows |
| 51 | "the run was set as in step 2 above (VKD3D 3.1, Wrapper, Turnip Gen8 V30)" | Right. Add: the file proves only a "gen8" driver name (`TU_DEBUG=noconform,nolrz`), not that the package loaded; the name "Adreno (TM) 830 ()" is Turnip Gen8's own ([Translation check] 12; [Emulators check] cross-note 1) |
| 53 | "Feature level 12_0 is real, not claimed … shader model 6.6" | Add "on Turnip Gen8 V30"; the "create at … ok" lines are not tests, because VKD3D-Proton hands back one device per adapter ([Translation check] 01–02) |
| 54 | "Tiled resources work on this driver … does not apply to the Fold 7" | "on Turnip"; the phone's own driver lacks sparse aliasing ([Stock] contradiction 1) |

**`kit/wine/tools/d3d12probe/README.md`**

| Line | Says now | Should say |
|---|---|---|
| 8 | "which feature levels a device can be created at" | Only the first creation in each pass is a test; later ones get the same device back with "ok". Releasing the device before each attempt would make the lines real ([Translation] contradictions; [Translation check] 01) |
| 9 | what a claimed 12_0 is missing "on Adreno with Turnip: tiled resources" | On the 830, Turnip has tiled resources; Qualcomm's driver lacks sparse aliasing ([Stock check] 45–47; probe **[F7]**) |
| 32, reading table | "Feature level 12_0 \| `yes`" | That line rests on a create call that always says ok: read the second pass's "highest feature level". The summary's "Shader model" line is the first pass's override ([Translation check] finding 3) |

### 10.2 GameNative, DXVK and Turnip

**`kit/f7kit/manifest.py`**

| Line | Says now | Should say |
|---|---|---|
| 24–27, `GAMENATIVE_DEFAULT_ENV` | `TU_DEBUG=noconform`, `MESA_VK_WSI_PRESENT_MODE=mailbox` | Right as GameNative's stored default. Add a comment: at launch GameNative appends `nolrz` for "gen8" driver names (effective `noconform,nolrz`, as the probe shows) and, under Gamescope (the default renderer since v1.4.0), removes `MESA_VK_WSI_PRESENT_MODE` and `WRAPPER_MAX_IMAGE_COUNT`. `noconform` is not an upstream Mesa name ([Translation check] 32–34; [Custom check] statement 5) |

**`research/fps/notes/gtav-translation-stack.md`**

| Line | Says now | Should say |
|---|---|---|
| 12, summary 6 | V30 "predates Mesa 26.1.0 (… upstream A830 setup, LRZ re-enabled for gen8) and the KGSL zero-timeout fix" | V30's own source already has the A830 entry, UBWC 5 and 6 and LRZ on. Its gaps against V38 are MR 44838 and the concurrent-binning default, plus 128-wide waves. The 378 → 1,422 fps demo is DirectX 12 on an Adreno 750 ([Custom check] statement 1, finding 1). *Corrected 3 Dec 2026 (chain L12.4, D12.64):* the 128-wide waves are a gap against current Mesa, not against V38, which runs them too. V38 fixes the KGSL wait and turns binning off, and adds 64 KiB compute shared memory and per-sample interpolation off on every GPU, on a base six months newer |
| 42, claim 19 | the frame rate "is passed only as the environment variable DXVK_FRAME_RATE" | GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` before launch, the container's own included, so the field reaches no DXVK version ([Translation check] 31). *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`: `DXVKHelper.java` lines 11 and 40–42, `XServerScreen.kt` lines 4713–4717, read 3 Dec 2026; chain D17.42, L14.13, C14.5):* there is no such field: the `framerate` key defaults to 0 and no screen sets it, and both variables are removed after the container's own are merged in. No DXVK version is capped that way; cap with GameNative's FPS limiter, with `DXVK_CONFIG=dxgi.maxFrameRate=30` as the fallback |
| 43, claim 20 | "3.0 requires Vulkan 1.4 features"; date "3.0: 23 Jul" | 3.0 came on 25 June 2026. Its code gate is Vulkan 1.3; its notes say many Vulkan 1.4 features "are now required" ([Translation check] 19, 23) |
| 51, claim 28 | "Whether 'Turnip Gen8 V30' has the fault is not verified" | V30 has it: its code sends a 0 ms wait to the kernel; V38's base reads the GPU's timestamp instead **[doc]** ([Custom check] finding 2) |
| 59, claim 36 | default `TU_DEBUG=noconform` | Effective `noconform,nolrz` for "gen8" driver names ([Translation check] 32–33) |
| 197, gaps | meaning of `noconform` not found | Not an upstream name; in Turnip Gen8 it only lets multiview count as supported on GPUs without hardware multiview ([Translation check] 32–33) |
| 231, sources | "3.0.1 (23 Jul 2026)" | 3.0 25 June, 3.0.1 5 July, 3.0.2 17 July, 3.1 28 August, 3.1.1 19 September, 3.2 26 November 2026; 23 July is a feed edit time ([Translation check] 23) |

**`research/fps/04-gta-v-in-gamenative.md`**

| Line | Says now | Should say |
|---|---|---|
| 185 | `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048` | Right: DXVK's own format, values in MB. Add: a typed value replaces GameNative's own; if Optimize already wrote one, add to it with ";" ([Translation check] 30–31) |

### 10.3 Dolphin and NFL Street

**`kit/manifests/nfl-street-reborn.json`**

| Line | Says now | Should say |
|---|---|---|
| 21, settings | "Vulkan, system driver first, internal resolution 2x …" | Add: keep Skip EFB Access from CPU off (Dolphin's GN7.ini turns EFB access on) ([Emulators check] 20, cross-note 2) |
| 37, resolution A/B | "Game properties > Graphics > Internal resolution: 3x" | "long-press the game › Edit Game Settings › Graphics Settings › Enhancements › Internal Resolution: 3x" ([Emulators check] cross-note 2) |
| 39, driver A/B | "Dolphin > GPU driver manager: Turnip" | "Settings › Graphics Settings › GPU Driver › Install driver (a Turnip zip with A8xx support that contains meta.json), with no game running; it applies to every game, and only on Vulkan" ([Emulators check] cross-note 2, row 14) |
| 42, known issues | "Reborn 3.0 on Android is unconfirmed" | Stronger: 3.0 ships with its own launcher and "Dolphin fork", whose features "Dev Mode simply cannot support"; Android is not a listed platform ([Emulators] contradictions; [Emulators check] 23–24) |

**`kit/manifests/templates/gamecube-dolphin.json`**

| Line | Says now | Should say |
|---|---|---|
| 16 | "it fixes Adreno texture colours" | "it works around Qualcomm's shader miscompile that gives wrong colours (drivers from 512.700 on)" ([Emulators check] 01–08) |
| 17 | "a Turnip A8xx build from Dolphin's driver manager" | "Settings › Graphics Settings › GPU Driver" ([Emulators check] cross-note 2) |
| 27 | "Game properties > Graphics > Internal resolution: 3x" | the per-game path as in the NFL row above |

**`kit/f7kit/nfl.py`**

| Line | Says now | Should say |
|---|---|---|
| 118 | "Graphics > Enhancements: check Load Custom Textures and Prefetch Custom Textures" | "Graphics Settings › Advanced" ([Emulators check] finding 2) |
| 120–121 | "a Turnip A8xx build through Dolphin's driver manager" | "Settings › Graphics Settings › GPU Driver" ([Emulators check] finding 2) |

### 10.4 Measuring

**`kit/f7kit/bench.py`**

| Line | Says now | Should say |
|---|---|---|
| 55 | the sample script reads `gpuclk` and `gpu_busy_percentage` | The busy node holds only the last completed 1-s window, one window for every reader, and a read while the GPU sleeps zeroes it for all ([Power check] finding 9) |
| 165 | `sample_s: float = 5.0` | 5-s samples see one second in five of busy time; sample busy once a second ([Power] contradictions) |

**`banana/research/2026-12-02-build3/dossiers.json`**

| Line | Says now | Should say |
|---|---|---|
| 902, 907 | now==cap "points to" or "fits a thermal limit" | With the KGSL "highest clock" floor active, the clock equals the cap by design; read the floor first ([Power check] finding 13) |
| 312 | the F7 manifest "declares appCategory=game" | Not confirmed outside the repository; test 4 settles it ([Platform check] pv-49). *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/AndroidManifest.xml` line 24, read 3 Dec 2026; chain D18.29):* confirmed for the official v0.3.54 manifest **[doc]**; no F7 pick or patch touches the manifest, so the F7 build should declare it too **[inferred]**; test 4 confirms it on the phone |

**`research/fps/07-proving-a-30-fps-floor.md`**

| Line | Says now | Should say |
|---|---|---|
| 65 | Android GPU Inspector "needs a debuggable app" | Add: its last release is 3.3.3 (20 January 2025), and its GPU counters need the root-only `perfcounter` switch on Samsung Qualcomm phones ([Power check] 53) |

**`research/12-fold7-heat-fix/evidence/`**

| File, line | Says now | Should say |
|---|---|---|
| W1, 156 | "Wild Life Extreme run … 5575 … (average 6651, +19 %)" | 5,575 is Wild Life Extreme **Unlimited**; in Wild Life Extreme the review unit scored 6,126 (average 6,722, +10 %). Notebookcheck's 12 GB review unit ([Power check], W1 row) |
| W5, 12 (W5-6) | the bottom two steps vote 547 MHz against 4,761 at the top | Right, and more precise: 547 MHz only at 222 and 160 MHz; 342 MHz votes 1,353; 4,761 is fixed from 1,050 MHz up and allowed at 967 ([Power] contradictions) |
| W5, 18 (W5-12) | a pinned top clock runs "with the memory bus at its top step" | Right; from 1,050 MHz only the voltage corner changes. The memory performance-mode bit starts at DDR 2,736 MHz, so every step from 734 MHz carries it ([Power check] 25, finding 7) |
| W5, 65 | `gen8_0_1` (…, "Adreno830v2") | "Adreno830" in KGSL; "830v2" is not KGSL's name, though phones print such strings ([Silicon check] statement 4) |
| W5, 178 | open: can the app or the shell read the busy, clock-stats and cap files? | Partly answered: apps read clock and cap on this phone; the shell is untested (test 2). `gpu_clock_stats` is busy time per step, not residency ([Power] contradictions) |

### 10.5 Platform and driver notes

**`research/fps/notes/ocarina-adreno830-driver-mesh.md`**

| Line | Says now | Should say |
|---|---|---|
| 57, MESH-31 | nothing shows the AQE mesh path "on an Adreno 830 or an Android kernel" | Qualcomm's and Samsung's kernel sources enable the AQE on the 830 (`gen80000_aqe.fw`); the native mesh path itself is still untested on an 830 ([Silicon check] C33–C34) |
| 60, MESH-34 | "crueter/GameHub-8Elite-Drivers" | eden-emulator/GameHub-8Elite-Drivers (formerly under crueter, whose address now serves it); its 842.6 and 842.8 date from 27 October **2025** ([Emulators check] 34) |
| 73, MESH-46 | no Qualcomm statement of mesh shading; graded a lead | The Gen 5 brief says "Support for Mesh Shading allows developers to group geometry more efficiently" **[vendor]**; still nothing for the 830 ([Silicon check] C66) |
| 201, open question 6 | which six extensions Android 17 added | Answered: six presentation extensions from Android 17's own Vulkan loader (section 7) ([Platform check] cross-notes 1–2; [Stock check] Q2) |

**Other FPS notes**

| File, line | Says now | Should say |
|---|---|---|
| `cross-android17-platform.md` 76 | "v26.0.0 R4-R8, 22 Nov to 8 Jan (year not shown …)" | rc04 2025-11-22 to rc08 2026-01-08, by the release feed ([Custom] contradictions, claim 42; not re-checked) |
| `device-samsung-software-levers.md` 1–3 | "One UI 9 / Android 17" | The phone runs Android 16 (STATE); the `cmd game` commands match Android 16's source, so they still apply ([Platform] contradiction 3) |
| `device-samsung-software-levers.md` 45, row 17 | "Android 15 and later default games to 60 Hz" | Right for AOSP, and only for game-category apps that cast no vote; the default never overrides Banana Native's 30 fps vote; Samsung's value is unread ([Platform check] pv-43) |
| `cross-framegen-upscaling.md` 16, 72, 105 | "Adreno Frame Motion Engine 2.0" | "AFME 2.x": Qualcomm's product page says 2.0, the 8 Elite brief (Rev D, which covers the Fold 7's chip) 2.1. No public API either way ([Platform check] pv-54, pv-55) |

### 10.6 Reports 01–11 (dated note and corrections log only)

| File, line | Says now | Should say |
|---|---|---|
| `research/01-…` 330 | "If you get black screens or corruption, switch to the system (Qualcomm) driver" | Add: for DirectX 11 games, not for DirectX 12 games that need 12_0, because the system driver stops at 11_1 ([Stock] contradiction 2; [Stock check] 45–47) |
| `research/02-…` 57 | "ray-tracing pipelines (ray queries work)" | Ray queries only where the kernel's fuse reports ray tracing enabled; unknown on the Fold 7 (test 9) ([Custom check] 13; [Silicon check] finding 7). *Corrected 3 Dec 2026 (chain D12.73):* most likely on **[inferred]**: V30's source offers the A830's ray queries only if KGSL reports the fuse on, and otherwise ends the GPU name " (raytracing disabled)" **[doc]**; the probe's name on the phone lacks that suffix **[F7]**. Test 9 still reads it directly |
| `research/08-…` 133 | the A830 shares a native mesh path with the 8 Elite Gen 5: "unverified" | Still unverified. The AQE firmware files differ (`gen80000_aqe.fw` against the 840's `gen80200_aqe.fw`), and nothing shows the 830's firmware accepts mesh packet 0x7a ([Silicon] AQE section; [Silicon check] C33–C34) |
| `research/10-…` 42 | 1,536 ALUs, 3.69 TFLOPS | The ALU count has no primary source **[lead]** ([Silicon check] C29–C31, statement 12) |
| `research/10-…` 47 | "UBWC v6", "Vulkan 1.4" | UBWC 5 (v6 is the 840's); the stock driver is Vulkan 1.3.284, Turnip 1.4 ([Custom check] cross-note 2; log **[F7]**) |
| `research/10-…` 48 | "LPDDR5X-10667 (~85.3 GB/s)" | The GPU's top memory request is 4,761 MHz, about 76 GB/s **[inferred]** (section 2; [Silicon check] C56–C57) |
| `research/10-…` 82, 107, 108, 143, 153 | the "One UI" UBWC hint `enable_tp_ubwc_flag_hint=1` for the Fold 7; line 107 "UBWC v6 detection" | An Adreno 740 fix: the A8xx never writes that register ([Custom check] 20–21). The 830 is UBWC 5 |
| `research/10-…` 110 | "(0/660 → 660/660 CTS pass)" | 0 of 660 with double threadsize on, 629 of 660 with Mesa's setting **[report]** ([Silicon check] statement 6) |

The probe's result file itself (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`) stays as recorded; its reading is in section 4.1.

## 11. How this was checked

**Eight notes, eight independent checks.** One research note per angle ([notes/](notes/README.md)), each claim graded by where it came from. A second agent, working separately, then re-opened the source of each decisive claim in each note, checked the number, device, date and conditions, searched for newer or contradicting evidence, and gave a verdict ([notes/verification/](notes/verification/README.md)). Where they disagree, this report follows the check.

**The verdicts, in all:** 375 checked; 304 confirmed, 58 corrected, 5 refuted, 8 not confirmed. Three of the eight files count table rows rather than single claims (some rows group several claims); the fact-check index says which.

**What the checks changed most:**
- the probe ran on Turnip, not on the phone's own driver, and most of its "create … ok" lines test nothing (sections 4.1 and 10.1);
- V30 runs 128-wide waves and concurrent binning that current Mesa does not, and lacks the KGSL wait fix (section 3.2);
- the six "new" One UI 9 extensions come from Android 17's own Vulkan loader (section 7);
- the phone's own driver build has no public profile (sections 1 and 9, test 10);
- Dolphin 2609b's colour fix covers the phone's driver, and the kit's per-game Vulkan line is honoured (section 4.4);
- heat reaches the GPU by two paths, and one of them leaves every cooling device at 0 (section 6.1).

**What was downloaded, and how it was handled.**
- Driver packages (V30, V38, R1, T30, Rutabaga-26.10.10 and Qualcomm 891.14, from their public release pages) were downloaded into an empty scratch folder and read as data only: zip listings, strings and disassembly. Nothing was run.
- Source code was read from blobless git clones of public repositories in a scratch folder: GameNative (master `3b608bb8`, tags v1.4.0, v1.4.1 and v1.4.2-prerelease), Dolphin, libadrenotools and others. Nothing was built or run from them.
- GameNative's own download server was blocked, so its wrapper packages were never opened. What section 4.1 says about the wrapper rests on its public sources.

**What could not be reached, and what was used instead.**
- Mesa's merge requests on gitlab.freedesktop.org: Mesa's release notes, a GitHub mirror of Mesa's source (chaotic-cx/mesa-mirror), community build notes and Phoronix.
- android.googlesource.com raw files: the LineageOS and GrapheneOS copies of AOSP and aosp-mirror.
- lore.kernel.org: Phoronix's quotes of Qualcomm's patch cover letter.
- Some sessions could not open Qualcomm's own pages, docs.mesa3d.org, FauxVkDB, vulkan.gpuinfo.org, Android Authority or Reddit; others could. What came only through a search summary is graded as such in the notes.

**Nothing new was measured on the phone for this report.** The phone's facts come from its own Banana Native log of 1 December (line numbers as cited), the DirectX 12 probe of 2 December, and STATE. Web sources were read on 2–3 December 2026; the last sweep ended at about 03:55 UTC on 3 December.

**The labels** (the FPS research's set, as in `research/fps/`):

| Label | Meaning |
|---|---|
| **[F7]** | Measured on the owner's Galaxy Z Fold 7 (SM-F966U1) and nothing else |
| **[F7-other]** | Measured on another Galaxy Z Fold 7 (a review unit, another owner's phone, a database or issue report), which the text names |
| **[8E]** | Measured on another Snapdragon 8 Elite / Adreno 830 device that is not a Fold 7, which the text names |
| **[other]** | Measured on different hardware, which the text names |
| **[doc]** | Read in a project's source, release notes, wiki or official platform documentation |
| **[vendor]** | A vendor's statement about its own product |
| **[report]** | A user report without a stated method |
| **[inferred]** | Reasoning from sourced facts, with the working shown |
| **[lead]** | Unverified |

This report adds **[F7-other, review unit]** and **[F7-other, another unit]** for Fold 7s that are not the owner's.

## 12. Files in this folder

| File | What it is |
|---|---|
| `README.md` | this report |
| `notes/README.md` | index of the eight research notes |
| `notes/*.md` | the eight notes, one per angle |
| `notes/verification/README.md` | index of the fact-checks, with the counts per verdict |
| `notes/verification/*.verify.md` | the eight fact-checks |
| `tools/a830_tiles.py` | Turnip's tile layout for the Adreno 830, re-derived |

**`tools/a830_tiles.py`** re-derives how Turnip splits a frame into tiles on the Adreno 830, from Mesa main as read on 3 December (`fd6_gmem_cache.h`, `freedreno_devices.py`, `tu_pass.cc`, `tu_util.cc`). It needs only Python 3:

```sh
cd research/adreno-830/tools
python3 a830_tiles.py
```

- It prints the usable tile memory ("usable GMEM for tiles: 10272768 B = 10032 KiB"), then, for six attachment formats, the pixels per tile and the tile count, size and grid for seven frame sizes.
- A star marks 2 tiles or fewer, where Turnip runs no binning pass.
- It assumes one subpass, one layer, no fragment density map and no `TU_DEBUG` flags. The Dolphin frame sizes (2×: 1280×1056, 3×: 1920×1584) assume a 640×528 frame buffer, which was not checked.
- It does not apply to GTA V: Turnip renders DXVK and VKD3D-Proton games directly, not in tiles (section 2).

[Silicon]: notes/silicon-architecture.md
[Silicon check]: notes/verification/silicon-architecture.verify.md
[Stock]: notes/stock-driver.md
[Stock check]: notes/verification/stock-driver.verify.md
[Custom]: notes/custom-drivers.md
[Custom check]: notes/verification/custom-drivers.verify.md
[Translation]: notes/translation-layers.md
[Translation check]: notes/verification/translation-layers.verify.md
[Power]: notes/performance-power-observability.md
[Power check]: notes/verification/performance-power-observability.verify.md
[Platform]: notes/platform-vendor-features.md
[Platform check]: notes/verification/platform-vendor-features.verify.md
[Emulators]: notes/emulator-ecosystem.md
[Emulators check]: notes/verification/emulator-ecosystem.verify.md
[Horizon]: notes/horizon.md
[Horizon check]: notes/verification/horizon.verify.md
[ENHANCED]: ../../kit/wine/ENHANCED.md
[probe]: ../../kit/wine/results/2026-12-02-d3d12-probe-1.txt

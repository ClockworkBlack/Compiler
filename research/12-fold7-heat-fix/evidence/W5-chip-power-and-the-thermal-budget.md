# Evidence W5: Chip power and the thermal budget

> *Corrected 3 Dec 2026:* 4 statements below were overturned by later work; each is marked where it stands.

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W5-1 | The folded Fold 7 can probably shed about 3 to 4 W (best estimate 3.5 W) at about 42 C peak skin in a 22 C room. This is inferred from one 7 % battery reading over a 20-minute stress run that held 98 % stability, a surface-area model and a literature figure; it is not a measured limit, and the reviews do not state fold position. | inferred | Fold 7 direct | corrected | — |
| W5-2 | Ocarina of Time gameplay cost about 29 million GPU cycles a frame on an Odin 3 (standard 8 Elite, settings not stated), and about 46 million in this throttled session, whose heavy frame had about 660 to 690 render passes (1,379 begin, end and clear calls) for 2,410 draws. Thirty fps needs about 880 million cycles a second: the 900 to 1,050 MHz steps nearly full. | measured | same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| W5-3 | Estimate, within about 1.5x: menus at 30 fps 1.6 to 2.1 W (fits); gameplay at 30 fps as rendered today about 10 W or more (does not fit); gameplay at a 20 fps cap with free clocks about 3.6 to 5.6 W, which is borderline against a folded budget of 3 to 4 W. Whether a pass cut or airflow is required must be decided by measuring battery watts. | inferred | Fold 7 direct | corrected | — |
| W5-4 | On the Adreno 830 the kernel's GPU power constraint has two values only: lowest clock, or the highest clock thermal allows. It is re-applied on every submission and overrides the governor. Qualcomm's newest public driver gives percentage floors only to GPUs with GMU-based DCVS, a feature the 830's entry lacks, so no update will add a middle setting. | read in source | same chip (Snapdragon 8 Elite / Adreno 830) | confirmed | Ship our build with the KGSL floor off on Adreno 830. If kept at all, allow it only as a short burst after missed frames while thermal status is 0, never as a standing default. |
| W5-5 | Flat out, this chip puts 14 to 17 W into a phone: Notebookcheck measured 13.8 W average and 16.7 W peak load on the S25 Ultra and 15.9 W in a GPU benchmark; Geekerwan measured 16.5 W in a multi-core CPU test. That is four to five times what the folded Fold 7 sheds, so sustained play has to sit near a quarter of full power. | measured | same chip (Snapdragon 8 Elite / Adreno 830) | confirmed | Design every default (clock hints, thread counts, caps) for a quarter of peak power. Never let loading, compiling or a clock floor run the chip uncapped before a 30-minute session. |
| W5-6 | The Galaxy part's GPU has 15 clock steps: 1200, 1100, 1050, 967, 900, 832, 734, 660, 607, 525, 443, 389, 342, 222, 160 MHz (Samsung's kernel source, identical to Qualcomm's table). 285 and 916 MHz are not steps of this chip. At thermal status 4 the phone sat on the bottom two, where the memory-bus vote is also 547 MHz against 4,761 MHz at the top. *More precisely (3 Dec 2026, research/adreno-830):* 547 MHz only at 222 and 160 MHz; 342 MHz votes 1,353; 4,761 is fixed from 1,050 MHz up and allowed at 967. | read in source | Fold 7 direct. *Corrected 3 Dec 2026 (chain D5.20, D10.50, L10.22; the note of 3 Dec under W5-6 below):* same chip, not read on this phone. The table is node 5 of the revision-2 GPU set-up in Samsung's SM8750 kernel source, one identical file in three Galaxy S25 and S25+ releases. That the Fold 7 uses it is [inferred], though very likely: only that node reaches 1,200 MHz, and every GPU clock and cap this phone has logged is one of its steps [F7] | confirmed | Label logs and set targets with this table (607 to 734 MHz at 20 fps). Treat any run that reads 160 to 222 MHz as void: the phone was too hot to measure anything. |
| W5-7 | A tuner's whole-phone figures (device and method unstated): six loaded performance cores 3.7 W at 2.0 GHz, 4.8 W at 2.4 GHz, over 10 W at 3.3 GHz; prime pair 3.5 W at 2.4 GHz, 10 W at 4.1 GHz. Per clock a prime core costs roughly 1.75 to 2 times a performance core (assumption-dependent). About 2 GHz gave 20 to 24 fps on an Odin 3; the 3 GHz figure for 30 fps is an extrapolation. | user reports | same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| W5-8 | The runner's notes record the stock governor sitting at 342 to 389 MHz with the GPU about 75 % busy at 30 fps on an Adreno 830 (one observation), 1,050 MHz held by the system driver, 1,200 MHz under the KGSL constraint on an Adreno 840 phone, and 572 to 986 MHz in a menu with the clock-keeping report rule. The same Adreno 840 run rose from thermal status 1 to 3, cause not isolated. | measured | same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| W5-9 | Under throttled load this session's skin reading fell about 2.4 to 3.6 C in about 2.5 minutes (headroom 1.13 or 1.16 to 1.04; AOSP scales 30 C per 1.0, assumed unchanged in One UI), about 1.1 to 1.4 C a minute. A lumped model (215 g, 0.27 W per K folded) gives an 11-minute time constant: about 25 minutes folded at rest to lose nine tenths of the excess. Model figures, unmeasured. | inferred | Fold 7 direct | corrected | — |
| W5-10 | On a Qualcomm reference phone a native open-world game drew 4.1 W at 60 fps and 3.3 W when set to 30 fps with frame interpolation back to 60 running, so that pair understates a plain cap; the runner's own notes show a hard 30 fps limit halving a game's temperature rise. Emulators at full speed averaged 5.6 to 7.6 W on a Xiaomi 15 Ultra. A cap is a real lever but not sufficient alone. | measured | same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| W5-11 | On a cool phone, four compile threads at uncapped clocks would cost roughly 6 to 10 W by a tuner's per-step table (an estimate), about 2 to 3 C of whole-body warming a minute. In the logged session the clocks were already capped near 1 to 2 GHz, so the prewarm cost much less there. The cited paper's figures were not re-checked. | inferred | Fold 7 direct | corrected | — |
| W5-12 | Between frames the GPU core can power-collapse after 300 microseconds idle and slumbers after 80 ms (driver defaults). A pinned top clock makes all GPU work run at the top voltage corner with the memory bus at its top step (*3 Dec 2026, research/adreno-830:* from 1,050 MHz up only the voltage corner changes; the memory performance-mode bit starts at DDR 2,736 MHz, so every step from 734 MHz carries it); the extra energy per unit of work is unmeasured (estimated 2 to 4 times), and its cost in menus is not established either way. | inferred | same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |

## Sources and re-check notes

**W5-1**

- https://www.digitaltrends.com/phones/samsung-galaxy-z-fold-7-review/ (2025-07-17): "The 20-minute 3DMark stress test drained considerably less battery life on the Fold 7 (7%) than the average Snapdragon 8 Elite phone (13%), the Galaxy S25 Ultra (13%)"; specs table "215 g", "4,400 mAh"
- https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21): "Maximum: 42.1 °C ... Average: 35.1 °C", "Room Temperature 22 °C", "Steel Nomad Light Stress Test Stability ... 57.8 %"
- https://eprints.soton.ac.uk/439709/1/tus_accepted_paper.pdf (Bantock et al., IEEE 2020): "A typical sustainable thermal envelope for a smartphone is approximately 3.5W"
- https://www.electronics-cooling.com/2023/09/a-figure-of-merit-for-smart-phone-thermal-management-2/ (2023-09-19): "every 1°C skin temperature difference leads to 0.16 W change in power"
- https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (2025-07-25): "scored just 52% for stability. I even saw a score as low as 22% when the ambient temperatures were higher"
- Arithmetic and area model: the research notes section 4.1
- Re-check (corrected): Quotes and arithmetic hold: Digital Trends table "Galaxy Z Fold 7 / 8008 / 7883 / 7%" (3.6 W), Notebookcheck "Average: 35.1 °C", "Room Temperature 22 °C". But 7 % is one battery-gauge reading (3.3-3.8 W), an average draw, not heat shed; the run held 98 % stability, so 3.6 W is a level held for 20 minutes, not a proven ceiling. Fold state unknown. Grade: inferred. Applies: Fold 7 direct.
  - https://www.digitaltrends.com/phones/samsung-galaxy-z-fold-7-review/ (2025-07-17)
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21)
  - https://www.electronics-cooling.com/2023/09/a-figure-of-merit-for-smart-phone-thermal-management-2/ (2023-09-19)

**W5-2**

- Banana Native F7 source: docs/reference/frame-rate.md:578: "`GPU MHz 734/1100` or lower, where other runs of the same build and save hold 1050 MHz and 30 fps. GPU busy p50 39 ms against 28 ms (1050 / 734 = 1.43)" (device and game named at lines 579-580: Odin 3, System Driver v800.72, OoT)
- session log:1444: "4.5 fps; GPU busy p50/p90 209.0/286.0 ms ... 2424 draws ... GPU MHz 222/222"
- same log:1445: "passes 30.33 (1379)", "draws 2.69 (2410)", "waiting for a command buffer slot's GPU work 141.6"
- Re-check (corrected): 29 M (28 ms x 1050 MHz, frame-rate.md:578) and 46 M (209 ms x 222 MHz, log:1444) reproduce. "1,379 render passes" is wrong: vka_enc.c:573 groups "E_vkCmdBeginRendering // E_vkCmdEndRendering // ... E_vkCmdClearAttachments ? G_PASS", so it counts begin, end and clear calls; log:1419 gives "1211 draws, 333 render passes". Odin 3 preset is unstated. Grade: measured (runner's notes), read-in-source. Applies: same chip.
  - Banana Native F7 source: dm/gfx/vk_android/vka_enc.c:573
  - session log:1419,1425,1444,1445
  - Banana Native F7 source: docs/reference/frame-rate.md:578-580

**W5-3**

- Worked table and assumptions: the research notes sections 2.5 and 6
- Inputs: frame-rate.md:578 (29 M cycles a frame, quoted in W5-2); frame-rate.md:580: "the session then let the replay's CPU drop to 1996 MHz and OoT ran at 20-24 fps in 6 of 6 with the GPU at full clock"
- https://github.com/helloklf/scheduler/blob/master/scene9/9.0/ep/sun/8GEN4 (first added 2024-11-11): "1996800 3.7w", "2918400 7.2w" (six threads, whole device)
- https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html (2025-02-28): "1920x1080 Aztec Ruins Normal Offscreen: Ø15.9 (12.7-16.6) Watt"; Honor Magic7 Pro same test "Ø11.4 (11.1-11.7) Watt"
- GPU watts per step are not published; scaled from the top-step figure with the CPU curve's exponent (about 2.45)
- Re-check (corrected): Inputs are real and the table's arithmetic reproduces, but GPU watts per step are unmeasured (I found none either). Digital Trends' pair (Fold 7 7883-8008 Solar Bay at 3.6 W; S25 Ultra 10500-12119 at 7.6 W) supports the steep curve yet puts case C nearer 3.6-4.5 W. With a stated 1.5x error and a 3-4 W budget, "case C does not fit folded" is not established. Grade: inferred. Applies: Fold 7 direct (estimate).
  - https://www.digitaltrends.com/phones/samsung-galaxy-z-fold-7-review/ (2025-07-17)
  - https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html (2025-02-28)
  - https://github.com/helloklf/scheduler/blob/master/scene9/9.0/ep/sun/8GEN4

**W5-4**

- Samsung S25+ kernel source (common SM8750 tree with q7q folders), https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q commit 72b1dfe (2026-09-20), vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.h:27-28: "/* Only two supported levels, min & max */ #define KGSL_CONSTRAINT_PWR_MAXLEVELS 2"
- same tree, kgsl_pwrctrl.c:105-108: "case KGSL_CONSTRAINT_PWR_MAX: return max_pwrlevel; case KGSL_CONSTRAINT_PWR_MIN: return min_pwrlevel;"; adreno.c:2531: "if (pwr.level >= KGSL_CONSTRAINT_PWR_MAXLEVELS) { status = -EINVAL;"
- same tree, adreno_ringbuffer.c:185 and adreno_gen8_hwsched_hfi.c:3447 (constraint applied per submission); config/sun_consolidate_gpuconf: "CONFIG_QCOM_KGSL_IDLE_TIMEOUT=80"
- https://github.com/qualcomm-linux/kgsl master (read 2026-12-02), adreno.c:3368-3369: "max_supported_level = (device->host_based_dcvs) ? KGSL_CONSTRAINT_PWR_MAXLEVELS - 1 : KGSL_CONSTRAINT_PWR_PERC_MAX;"; adreno-gpulist.h entry adreno_gpu_core_gen8_0_1 has no ADRENO_GMU_BASED_DCVS
- session log:147: "host DCVS: highest clock only"
- Local copies: a working file and w5src/qlk
- Re-check (confirmed): Re-downloaded and byte-compared. kgsl_pwrctrl.h:27-28 "Only two supported levels, min & max"; kgsl_pwrctrl.c:105-108 "case KGSL_CONSTRAINT_PWR_MAX: return max_pwrlevel"; adreno.c:2531 -EINVAL; upstream master adreno.c:3368-3369 and gen8_0_1 (chipid 0x44050001, "Adreno830v2"; *corrected 3 Dec 2026, research/adreno-830:* KGSL names it "Adreno830", and "830v2" is not KGSL's name, though phones print such strings; *corrected again 3 Dec 2026, chain D11.46, L11.26:* the chip ID and "Adreno830v2" are those of Samsung's revision-2 device tree, sun-v2-gpu.dtsi lines 9–13, which this phone very likely runs [inferred], though KGSL's own entry list says "Adreno830") without ADRENO_GMU_BASED_DCVS. "No update will add" is a forecast: true wording is that no public driver version offers a middle value. Grade: read-in-source. Applies: same chip.
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.h
  - https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno.c
  - https://raw.githubusercontent.com/qualcomm-linux/kgsl/master/adreno-gpulist.h
  - a working file:93-120,152-196

**W5-5**

- https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html (2025-02-28): "Load 13.81 / 16.69 Watt"; "1920x1080 Aztec Ruins Normal Offscreen: Ø15.9 (12.7-16.6) Watt"; "Idle 0.55 / 0.77 / 0.91 Watt" (Metrahit Energy meter)
- https://www.notebookcheck.net/Snapdragon-8-Elite-fails-to-match-A18-Pro-in-CPU-efficiency-Dimensity-9400-lags-even-further-behind.906617.0.html (2024-10-23): "the A18 Pro pulls in around 12 watts during Geekbench's multi-core test, compared to the Snapdragon 8 Elite's 16.5 watts"
- https://beebom.com/snapdragon-8-elite-vs-a18-pro/ (2024-10-22): "consuming up to 17W ... And under 10W, the Snapdragon 8 Elite scores around 9,000 points"
- https://eprints.soton.ac.uk/439709/1/tus_accepted_paper.pdf (IEEE 2020): "can exceed 7W for a modern smartphone SoC [11], which exceeds the aforementioned sustainable thermal envelope of 3.5W. SoC thermal throttling is therefore unavoidable"
- Re-check (confirmed): Notebookcheck S25 Ultra: "Load / 13.81 / 16.69 Watt", "Aztec Ruins Normal Offscreen: Ø15.9 (12.7-16.6) Watt" (Metrahit meter, at the supply). Notebookcheck 2024-10-23: "Snapdragon 8 Elite's 16.5 watts". Beebom: "up to 17W". These are an S25 Ultra and a reference device; the Fold 7 is tuned lower (Geekbench multi 8143 against 9475), so its own peak is probably less. Grade: measured. Applies: same chip.
  - https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html (2025-02-28)
  - https://www.notebookcheck.net/Snapdragon-8-Elite-fails-to-match-A18-Pro-in-CPU-efficiency-Dimensity-9400-lags-even-further-behind.906617.0.html (2024-10-23)
  - https://beebom.com/snapdragon-8-elite-vs-a18-pro/ (2024-10-22)

**W5-6**

- https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q commit 72b1dfe (2026-09-20), vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi:906-913: "qcom,sku-codes = <SKU_CODE(PCODE_UNKNOWN, FC_AC) ...>; /* TURBO_L4 */ ... qcom,gpu-freq = <1200000000>;" (bin 5, lines 901-1095)
- https://github.com/LineageOS/android_kernel_qcom_sm8750-devicetrees/blob/lineage-22.2/qcom/graphics/gpu/sun-v2-gpu-pwrlevels.dtsi (Qualcomm reference; differs from Samsung's file in one comment only)
- same Samsung tree, gpu/sun-gpu.dtsi:72-84: "<MHZ_TO_KBPS(547, 4)>, /* LowSVS index=2 */ ... <MHZ_TO_KBPS(4761, 4)>; /* TURBO_L3 index=11 */"
- https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php (2025): "the Adreno GPU runs at higher clock speeds - 1200 MHz as opposed to around 1100 MHz on the regular variant"
- session log:484: "thermal 4, headroom 1.13; CPU MHz 960/960 1017/1017; GPU MHz 160/160"
- GitHub code search 2026-12-02: 285 MHz only in older chips' tables (waipio, shima, diwali, cape); no qcom,gpu-freq = <916000000> anywhere
- Re-check (confirmed): sun-v2-gpu-pwrlevels.dtsi bin 5 (FC_AC, lines 901-1095) lists 1200 1100 1050 967 900 832 734 660 607 525 443 389 342 222 160; 222 and 160 have "qcom,bus-freq = <2>" (547 MHz), top three <11> (4761). LineageOS copy differs in one comment. Code search: 916 none, 285 only older chips. Source is an S25+ tree mirror; whether One UI lets the Fold 7 reach 1200 MHz is unread. Grade: read-in-source. Applies: same chip (Galaxy part).
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi
  - https://raw.githubusercontent.com/LineageOS/android_kernel_qcom_sm8750-devicetrees/lineage-22.2/qcom/graphics/gpu/sun-v2-gpu-pwrlevels.dtsi
  - https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php
- Added 3 Dec 2026 (desk read O10.9, re-read for chain D5.20): sun-v2-gpu-pwrlevels.dtsi is one git blob (3f05ecd8) at the S25+ mirror's import commit aa4ef59 and in two Galaxy S25 releases (the GitHub mirrors android_kernel_samsung_pa1q, branch ORSC, f43746fc, and -android_kernel_sm_s931b, f51ca7b1), as are sun-v2-gpu.dts and sun-v2-gpu.dtsi. It is the revision-2 set-up: sun-v2-gpu.dts lines 19-25 (msm-id 0x26a and 0x27f with 0x20000) include sun-v2-gpu.dtsi, whose lines 9-13 read "qcom,adreno-gpu-gen8-0-1", gpu-model "Adreno830v2", chipid 0x44050001. Of its nodes only node 5 (line 901) reaches 1,200 MHz; every node ends at 160. Revision 1 (sun-gpu-pwrlevels.dtsi) tops at 900 and 1,150 MHz and ends at 125. This Fold 7 logged 1,200 and 160 MHz, and its DirectX 12 probe read device 0x0001 (kit/wine/results/2026-12-02-d3d12-probe-1.txt line 37), most likely the low half of 0x44050001. *Corrected 3 Dec 2026 ([the silicon check](../../adreno-830/notes/verification/silicon-architecture.verify.md), its row on section 1's inference; [the Adreno 830 report](../../adreno-830/README.md), section 4.1; chain D11.47):* that reading is not confirmed, and device 0x0001 stays unexplained. The probe prints every digit, DXVK passes Vulkan's 32-bit device ID on unchanged and Turnip reports the full chip ID, so nothing on the way cut 0x44050001 to its low half; that its low bits are 1 may be coincidence [lead].

**W5-7**

- https://github.com/helloklf/scheduler/blob/master/scene9/9.0/ep/sun/8GEN4 (first added 2024-11-11, commit f2c2564), lines 4-37: "mix2 6t / 频率 整机功耗 ... 1996800 3.7w ... 2400000 4.8w ... 3321600 10w+"; prime: "2438400 3.5w ... 3513600 6.5w ... 4089600 10w"; frequency lists for CPU 0-5 and 6-7 on lines 2 and 23
- same repo, scene9/9.0/lp/sun/_Games.json: "@cpu_freqs_max", "#2400000", "#3283200" in the fastest game mode (root tool; design reference)
- session log:1445: "replay thread on a core 45.8 ms ... encoder on a core 52.5 ms" with caps "CPU MHz 1996/1996 1958/1958" (line 1444)
- Banana Native F7 source: docs/reference/frame-rate.md:580: "let the replay's CPU drop to 1996 MHz and OoT ran at 20-24 fps in 6 of 6"
- Per-core split (1.1 W phone floor, two threads on the prime pair) is my arithmetic: notes W5.md section 2.1
- Re-check (corrected): Table real: "1996800 3.7w", "2400000 4.8w", "3321600 10w+"; prime "2438400 3.5w", "4089600 10w". Device, method and prime thread count are unstated. The 2x per-core ratio rests on an assumed 1.1 W floor (1.75x to 2x over plausible floors) and is per clock, not per unit of work. "3 GHz for 30 fps" is linear scaling from a throttled, swapping session (log:1445), not measured. Grade: user-reports plus inferred. Applies: same chip.
  - https://raw.githubusercontent.com/helloklf/scheduler/master/scene9/9.0/ep/sun/8GEN4
  - https://raw.githubusercontent.com/helloklf/scheduler/master/scene9/9.0/lp/sun/_Games.json
  - session log:1444-1445

**W5-8**

- Banana Native F7 source: docs/reference/frame-rate.md:563: "the GPU clock sits at 342-389 MHz whenever the game runs at 30 fps ... the frame's 23-24 ms of GPU time ... the GPU idles a quarter of the time and its governor sees no reason to raise the clock ... The system driver holds 1,050 MHz and 60 fps in the same place."
- same file:559 (Honor PNM-N49, Adreno 840): "the ADPF floor left the GPU at 282-646 MHz (mean 380) ...; with the KGSL constraint `power/gpu_frequency` read 1,200 MHz throughout ... Battery 36 → 39 °C over the run (thermal status 1 → 3)"
- same file:581: "Its cost is heat ... higher wherever a frame is light, in menus and loading screens (572 to 986 MHz in a menu on the Odin 3, the PR author's measurement)"
- same file:607: "`DM_FPS_LIMIT=30` holds it (33.33 ms every frame, the phone 12 C warmer over a run in place of 23 C)"
- Re-check (corrected): Quotes real. frame-rate.md:563 is one observation with custom drivers on an unnamed game ("the GPU idles a quarter of the time", so 75 % busy); the governor's rule is not in open source. :559 is an Adreno 840 phone in runs of "about 20 s" with no floor-off temperature control, so status 1 to 3 is not shown to be caused by the floor. :581's 572-986 MHz is the ADPF report rule. Grade: measured (runner's notes). Applies: same chip, partly other.
  - Banana Native F7 source: docs/reference/frame-rate.md:559,563,581,607

**W5-9**

- session log:123: "throttle red: thermal status 4, headroom 1.16"; line 1574: "thermal 4, headroom 1.04"
- AOSP frameworks/base tag android-16.0.0_r1, services/core/java/com/android/server/power/ThermalManagerService.java:2046-2055: "DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f", "float zeroNormalized = severeThreshold - DEGREES_BETWEEN_ZERO_AND_ONE;" (read via github.com/aosp-mirror/platform_frameworks_base)
- https://nmsl.kaist.ac.kr/pdf/MobiCom19_Fire.pdf (Kang et al., MobiCom 2019): "converged to their steady-state temperatures within 20 minutes"; "restarting has a larger coefficient τ: video (45 vs. 62) and PUBG (61 vs. 73) (in units of 10−4/s)"
- https://www.electronics-cooling.com/2023/09/a-figure-of-merit-for-smart-phone-thermal-management-2/ (2023-09-19): "Wait 40 mins until surface temperatures reach steady-state"
- Model and its check against the log (predicted 1.0 C a minute, observed 0.8): notes W5.md section 4.2
- Re-check (corrected): The session is about 150 s, not 4.5 minutes (log: "at 149.7 s"; pace lines sum to 137.5 s). On the runner's own readings headroom went 1.13 to 1.04-1.05: 2.4-2.7 C in about 2.2 minutes, 1.1-1.2 C a minute (1.4 if the overlay's 1.16 is mixed in). AOSP "DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f" confirmed. The 11-minute constant is a lumped model; Kang et al. quotes not re-read (host blocked). Grade: inferred. Applies: Fold 7 direct.
  - session log:123,484,1574
  - a working file:2046-2055
  - https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php

**W5-10**

- https://android.ithome.com/archiver/804/077.htm (IT Home, 2024-10, Qualcomm reference phone): "游戏运行时的平均功耗只有 4.1W"; with the game at 30 fps plus frame doubling: "功耗则降低到了 3.3W，降幅可以达到 20% 左右"
- https://www.androidauthority.com/snapdragon-8-elite-gen-5-gaming-test-3641353/ (2026-02-28, read from the Internet Archive copy): "It averaged 5.4W in NFS and 5.0W in Mario Kart, compared to 7.6W and 5.6W for the last-gen phone"
- https://beebom.com/snapdragon-8-elite-vs-a18-pro/ (2024-10-22, relaying Geekerwan): "In the Wuthering Waves game, the Snapdragon 8 Elite delivers 58.4 FPS while drawing 5.3W"
- https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (2025-07-25): "I noticed some throttling and slowdowns when playing Wuthering Waves at 60fps ... Despite having the same chip inside, the Z Fold 7 can't keep pace."
- Re-check (corrected): Numbers real, conclusion overstated. IT Home's 3.3 W run had frame interpolation on: "将《原神》的帧率设置为 30 FPS ... 然后开启 AFME 2.0 30 FPS 插帧到 60 FPS 的功能 ... 降低到了 3.3W". It is not a plain cap. The runner's own note (frame-rate.md:607) has a hard 30 fps limit halving the temperature rise ("12 C warmer ... in place of 23 C"). Android Authority 7.6 W / 5.6 W (Xiaomi 15 Ultra) and Tech Advisor quotes confirmed. Grade: measured. Applies: same chip.
  - https://www.ithome.com/0/804/077.htm (2024-10)
  - https://web.archive.org/web/20260802190016id_/https://www.androidauthority.com/snapdragon-8-elite-gen-5-gaming-test-3641353/ (2026-02-28)
  - https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (2025-07-25)
  - Banana Native F7 source: docs/reference/frame-rate.md:607

**W5-11**

- session log:365: "prewarm: 3469 pipeline keys of earlier runs made ahead on 4 background threads (DM_VK_PREWARM=0 off)"
- https://github.com/helloklf/scheduler/blob/master/scene9/9.0/ep/sun/8GEN4: "3321600 10w+" (six performance cores), "3513600 6.5w", "4089600 10w" (prime pair)
- https://arxiv.org/abs/1904.09814 (Bhat, Gumussoy, Ogras, 2019): "the total power consumption jumps to 3.65 W, and the contribution of the big core cluster increases from 38% to 60% ... the thermal governor starts to throttle the frequency of the system"
- https://nmsl.kaist.ac.kr/pdf/MobiCom19_Fire.pdf (2019): "app restarting may result in different temperature increment trends due to high power consumption during the initialization phase"
- Heat-capacity arithmetic (about 180 J per K): notes W5.md section 4.2
- Re-check (corrected): Log:365 "made ahead on 4 background threads" confirmed; the 6-10 W and 2-3 C arithmetic reproduces from the tuner table and a 183 J/K body, but only for a cool phone whose scheduler runs those threads at top clock. In the logged session the CPU was capped at 960-1996 MHz, so the burst cost far less there. The Bhat et al. quote could not be re-read (arxiv blocked); its platforms are a Nexus 6P and an Odroid. Grade: inferred. Applies: Fold 7 (estimate).
  - session log:365,484
  - https://raw.githubusercontent.com/helloklf/scheduler/master/scene9/9.0/ep/sun/8GEN4

**W5-12**

- https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q commit 72b1dfe, vendor/qcom/opensource/graphics-kernel/adreno_gen8_gmu.c:2337: "/* Default IFPC timer (300usec) value */"; adreno-gpulist.h:2971 (ADRENO_IFPC for gen8_0_1)
- same tree, Kconfig:45-52: "default 80 ... This value decides after how long the GPU will go into slumber."
- same tree, graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi:909-920: 1200 MHz at "RPMH_REGULATOR_LEVEL_TURBO_L4" with "qcom,bus-freq = <11>"; 443 MHz at LOW_SVS with bus-freq 4
- https://en.wikipedia.org/wiki/Processor_power_dissipation (read 2026-12-02): "The dynamic power consumed by a CPU is approximately proportional to the CPU frequency, and to the square of the CPU voltage"
- Energy ratio taken from the measured CPU curve of the same chip (exponent about 2.4 to 2.5): notes W5.md sections 2.1 and 2.5; searches for a per-step Adreno 830 power table found none (section 7)
- Re-check (corrected): Source facts confirmed: adreno_gen8_gmu.c:2337 "Default IFPC timer (300usec) value"; Kconfig "default 80 ... how long the GPU will go into slumber"; dtsi 1200 MHz at TURBO_L4 bus 11, 443 MHz at LOW_SVS bus 4. "2 to 4 times the energy" and "costs little in menus" are inferences with no measurement; frame-rate.md:581 records upstream reverting a clock-keeping default over heat in menus. Grade: read-in-source plus inferred. Applies: same chip.
  - https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-kernel/Kconfig
  - a working file:2337
  - Banana Native F7 source: docs/reference/frame-rate.md:581

## Found by the re-check

- The log's "passes 30.33 (1379)" counts begin, end and clear calls (vka_enc.c:573), so the heavy frame has about 660-690 render passes. Log:1425 ties them to mesh draws through compute: "13871 draws in 6143 batches ... 2311 render passes split for one". The pass-cut target is that batching.
- The session lasted about 150 s (log: "at 149.7 s"), not 4.5 minutes. Headroom fell 1.13 to 1.04-1.05 on the runner's lines: about 1.1 to 1.4 C a minute under throttled load, faster than the 0.8 the researcher used to check the cooling model.
- IT Home's 3.3 W "30 fps" figure had AFME frame interpolation to 60 fps running, so it understates a plain cap. The runner's own note (frame-rate.md:607) shows a hard 30 fps limit halving a temperature rise: "12 C warmer over a run in place of 23 C".
- Digital Trends (2025-07-17): the Fold 7 held 7883 of 8008 in a 20-minute Solar Bay stress run at 7 % battery, about 3.6 W, with no further throttling; the S25 Ultra took 13 % (7.6 W) for about 1.4x the throughput. This is the only public two-point power curve found for this GPU.
- At thermal status 4 the KGSL "highest" level equals the thermal cap (kgsl_pwrctrl.c:96-99, max_t of max_pwrlevel and thermal_pwrlevel; log "GPU MHz 160/160", "222/222"). The floor added no clock in the logged session; turning it off changes heat only on a cool phone.

## Open questions

- Does One UI expose the 1200 MHz step to this app on a cool Fold 7, or hold max_pwrlevel lower (the brief says about 1.1 GHz)? Read max_pwrlevel, max_clock_mhz and gpu_available_frequencies on a cool phone.
- GPU cycles a frame for the first outdoor scene on a cool Fold 7: near 29 million (Odin 3) or near 46 million (this throttled session)? This decides whether a 20 fps cap can fit at all.
- Real GPU watts per clock step on this phone: none is published. Log battery power next to the GPU MHz line to replace the estimate.
- The reviews do not say whether the Fold 7 was folded or open during stress tests. Measure steady watts folded and unfolded directly (30-minute fixed load, read watts once headroom is flat).
- Is a prime core at about 2.5 GHz cheaper than a performance core at about 3 GHz for the replay thread? No published per-core figure; needs an A/B run with thread affinity.
- Can the app or adb shell read gpu_busy_percentage, gpu_clock_stats and thermal_pwrlevel under One UI 8? The runner already reads clock and cap on this phone. *Partly answered (3 Dec 2026, research/adreno-830):* apps read clock and cap on this phone; the shell is untested (that report's test 2). `gpu_clock_stats` is busy time per step, not residency. *Corrected 3 Dec 2026 ([STATE.md](../../STATE.md), "The phone"):* the shell has been tried in part: `f7 doctor` on 2 Dec found the GPU clock not readable over adb on this firmware (its check reads `gpuclk`, `max_pwrlevel` and `thermal_pwrlevel` together and says "not readable" only when `gpuclk` gives no number, so whether the two cap files could be read is not recorded); `gpu_busy_percentage` and `gpu_clock_stats` were not tried.
- Does Samsung's system move max_pwrlevel from userspace in answer to ADPF reports, as the runner's notes show the Odin 3's system does?

# 25. Where the GTA VI runner's GPU time goes on Turnip, and what can cut it

17 Dec 2026. A deep-research run on the question "why is the GPU at 99 % and the world at about 1 fps, and how do we get more frames, and steadier ones, out of it". It searched 5 angles, fetched 21 sources and put 25 claims to three independent checks each: 17 held and 8 were refuted. Its findings are read here beside the phone's own runs of 17 Dec.

**Where the runs are.** The runner work is on branches `claude/awesome-bohr-i69w8v` and `claude/modest-hypatia-le15pw`, not yet on this one. The stack is the Vodka Legacy 0.8.5 runner in GameNative F7, with F7 Wine, the VKD3D-Proton 3.2 F7 builds and Turnip Banners-AIO 20261215-r2 with the F7 patches. IDs such as MRD27 or WLL47 are lines of those branches' `chain-inbox/2026-12-16-memory-research/` and `chain-inbox/2026-12-15-wrapper-loader-console/`, and "the kit's Turnip README" is `kit/turnip/README.md` there. **Nothing in this report was run on the phone.**

## 1. Result first

- **"99 % busy" means the GPU never went idle. It does not mean the GPU was busy drawing the picture.** The figure is the share of each one-second window in which the GPU had work (chain D11.11). A GPU that is stalled waiting on memory most likely counts as busy too [inferred; no checked source says what KGSL counts]. So 99 % says the GPU is the limit (WLL47). It does not say what the GPU spends that time on.
- **Pixels are not the cost.** Rendering at 432x240 instead of 640x368 did not shorten the GPU's frame: 734 ms against 464 ms, at the same 4,500 draws a frame (MRD41, MRD42, MRL25) [F7]. The one setting that helped was the title's quality keys, set low: 30–50 % less GPU wait a frame, 1.1–1.4 fps against 0.9–1.0 (MRL20) [F7].
- **The most likely cost is the title's very large shaders running short of registers** [inferred, from the [doc] and [F7] lines in section 3]:
  - Turnip's compiler gives a shader fewer waves when it uses more registers. Fewer waves leave the GPU less to switch to while it waits on memory.
  - A shader that still runs out of registers stores values in private memory and loads them back, 4 values at a time.
  - This title has a compute shader of 8,592 blocks and 135,196 values (the kit's Turnip README) [F7], and 240–396 MB of private memory, with layouts up to 4,096 B a fiber (MRD29, MRD42) [F7].
  - That cost falls on the passes that do not follow render resolution: shadows, reflections, volumetrics and long view distances. Those are the passes the quality keys cut.
- **The honest ceiling is a single-digit frame rate.**
  - 30 fps needs 33 ms of GPU a frame: 14–22 times less than now. 10 fps needs 100 ms: 5–7 times less.
  - The nearest public figures for this family of runners on shared-memory hardware are 4–5 fps on a Ryzen laptop's Vega 6 (MRD22) and 3.5 fps for a native Metal engine on an M1 Max (MRD24) [other].
  - Steady frames come after the GPU time falls. Below about 2 fps there is no pacing to fix.
- **What to do now, settings only** (section 4, levers 1–5):
  1. Start cool and unplugged, with the cooler on.
  2. Keep the quality keys low, and set the keys that set the draw count to their lowest.
  3. Set the upscaler back to `performance`.
  4. Run one LRZ A/B, to diagnose the device losses.
- **What to build next** (levers 6–8):
  - a Turnip census line for each pipeline: registers, waves, spill stores and loads, private memory;
  - runs on the already-built F7mem4 or F7mem5, to read each submit's real GPU time;
  - a VKD3D-Proton switch for one 3.2 change that may split render passes again.
- **Not worth trying:** 128-wide waves (wrong results on an Adreno 830, no speed gain), `ultra performance` (MRL25), and waiting for the KGSL zero-timeout fix (it is already in every Banners build used).

## 2. What the phone measured on 17 Dec [F7]

| What | Figure | Line |
|---|---|---|
| Frame rate in the world | 0.5–1.4 fps a minute, across the runs of 00:58 to 03:30 UTC | MRD27, MRD35, MRD39, MRD41, MRD42, WLD136 |
| GPU time a frame (median) | 464 ms at 640x368 (61 samples, 02:16); 734 ms at 432x240 (83 samples, 02:37) | MRD41, MRD42 |
| Draws a frame | about 4,500 in both: 0.10–0.16 ms of GPU a draw | MRD42 |
| GPU busy | 71–99 % in four of nine reads (00:58); 99 % in the f7.5 runs | MRD27, WLL47 |
| Quality keys low (`[untested]`, 45 of 120 options) | GPU wait a frame 30–50 % lower; GPU memory moved under 0.1 GB | MRD39, MRL20 |
| Private memory (spill and scratch) | 396 MB in 5 buffers (F7mem1k); 240 MB in 2 with one size (F7mem3); per-wave layouts up to 4,096 B a fiber | MRD29, MRD42, MRL26 |
| The largest shader | one compute shader: 8,592 blocks, 135,196 values | the kit's Turnip README |
| Heat | every run reached thermal status 2 by about 150 s; a cooler, unplugged start ran the world about a third faster than the hot, plugged-in run | MRD26, MRD35, MRD41, MRL15 |
| Device losses | a single kernel submit's wait ended at 2,001 ms and the device was lost at once; heavy submits hold 14–29 command buffers | MRD39, MRL19, MRL24 |

For scale only: Banana Native on Qualcomm's own driver costs about 0.013 ms of GPU a draw on this phone (chain-inbox XL8 of 5 Dec) [F7]. It is a different workload on a different driver and compiler, so it does not bound this one.

## 3. What the checked sources say

| # | Finding | Confidence (vote) | Label |
|---|---|---|---|
| 1 | Turnip's compiler (ir3) sets a shader's waves from its registers: waves = register file (96 vec4 on the Adreno 830) ÷ registers used, × 2, capped by the hardware's limit. A8xx never doubles the wave to 128, and fragment shaders round down to an even number of wave pairs. A fragment shader with more than 48 vec4 registers gets one pair: 2 waves of 64 a core | high (3-0) | [doc] Mesa ir3, commit fd7960e1915d; current `freedreno_devices.py` |
| 2 | Mesa's own comment: on an Adreno X1-85, fragment and compute shaders ran best while they still had 8 or more waves. With fewer, the GPU has less to switch to while it waits on memory, and such shaders also tend to branch more | read here | [doc] Mesa 26.3 `ir3.c` (the wave-size choice) [other: X1-85] |
| 3 | A shader over the register limit spills to private memory rather than failing. Each spilled value gets its own slot, added on top of the shader's own private memory and never reused. Each spill and reload is a private-memory store or load (`stp`, `ldp`) of at most 4 components | high (3-0) | [doc] Mesa 26.3.2 `ir3_spill.c`, `ir3_lower_spill.c`; commit 613eaac7b53 |
| 4 | ir3 already counts each shader's private stores and loads (`stp_count`, `ldp_count`, in components) and its wave count (`max_waves`); `pvtmem_size` is bytes a fiber | read here | [doc] Mesa 26.3 `ir3.c`, `ir3_shader.h` |
| 5 | 128-wide waves are off on A8xx in Mesa and in Banners-AIO. With them on, subgroup tests fail on an Adreno 830 with no gain in speed. Wave size is not a lever here | high (3-0) | [report] Banners-Turnip notes, 5 Nov–17 Dec; chain D12.22 |
| 6 | The KGSL zero-timeout fix (Mesa e984ef29, 8 Oct) is in every Mesa 27-dev Banners build. It ended the CPU and GPU taking turns; it does not shorten GPU work | high (3-0) | [doc]; its figures are from an Adreno 750 [other] |
| 7 | VKD3D-Proton 3.2 already has 3.0.1's work for tiled GPUs: deferred clears and discards, render-pass suspend and resume (on for Turnip), and queries moved so they break fewer render passes. But 3.2's commit 1ddfcbe3 (2 Dec) blocks render-pass resume around query commands again, for correctness. No checked `VKD3D_CONFIG` option batches submits or targets tiled GPUs | high (3-0) | [doc] vkd3d-proton releases and git log |
| 8 | On an Odin 3 (Adreno 830) under Linux, a hang that ended in the same 0x887A0005 under VKD3D-Proton was an LRZ fault: `TU_DEBUG=nolrz` cured it, forcing sysmem did not, and a one-line A8XX fix followed (`LRZ_CNTL` after the LRZ flush) | medium (3-0) | [8E] armada-os/armada issue 863; Armada commits 9fe5407, 194fb46 |
| 9 | Without root, Turnip's only candidate for a GPU-time breakdown is its in-process Perfetto render-stage trace. Its hardware counters need root. Whether the trace works from an app on an unrooted phone is unproven, and the Turnip must be built with Perfetto | high (3-0) | [doc] Mesa `docs/perfetto.rst`, `tu_perfetto.cc` |

## 4. Levers, ranked

Each comes with what we expect before it runs, so a result can surprise us. "Where" is the menu or file as the app shows it.

| # | Lever | Where | Why | Expect | Label |
|---|---|---|---|---|---|
| 1 | Start cool and unplugged, with the Black Shark cooler on in Intelligent mode on a firm mount; `f7 heat check` must pass first | the phone; chain S5.1 | Every run reached status 2 by about 150 s (section 2), and in Ocarina the GPU's cap fell to 900–967 MHz while still at status 0 and to 607–734 MHz at status 3 (chain-inbox RD9, RD20). GPU time follows the clock at α about 0.86 (chain-inbox XC1) | 1.2–1.8 times the world's frame rate, if the runs' clock fell as far as Ocarina's; the cooler start alone gave about a third (MRL15) | [inferred] from [F7] |
| 2 | Keep the `[untested]` quality keys low, and set the draw-count keys to their lowest: `object_detail_distance = 0.25`, `grass_lod = 0.25`, `small_cull_threshold = 4`, `vehicle_hd_count = 0`, `water_reflection_res_x = 256`, `water_reflection_res_y = 128` | the runner's `settings.ini` (the ranges are MRD32's) | GPU time runs about 0.1 ms a draw, and the keys are the one measured lever (MRL20) | fewer draws, and GPU time down about in step; look for missing small objects at the cull threshold | [inferred]: which way each key cuts is read from its range, not tested |
| 3 | `upscaler_mode = performance` (not `ultra performance`) | `settings.ini` (the container variable is `LARP_UPSCALER_SCALE`; MRD41) | 432x240 bought nothing (MRL25) | the same GPU time, a better picture | [F7] |
| 4 | Leave the wave size alone | — | finding 5 | — | [report] |
| 5 | One LRZ A/B, for the device losses: **Turnip LRZ (F7) › Off** for one run | the game's menu › Edit container › Graphics › Turnip LRZ (F7) (patch 0075, chain-inbox GD14) | Finding 8: on another Adreno 830 the same code was an LRZ hang, not long work | If the losses stop while the per-submit times stay under 2 s, it was LRZ. If a submit still runs past 2 s, it is the timer (MRL19). LRZ off may cost GPU time: judge on lever 7's figures | [inferred] from [8E] |
| 6 | **Built 17 Dec as Turnip patch 0007 ([kit/turnip/README.md](../../kit/turnip/README.md)); not run on the phone.** A Turnip census line for each pipeline, written when its shader is uploaded (also for pipelines from the cache: MRD31): stage, instructions, registers, `max_waves`, `stp_count` and `ldp_count`, `pvtmem_size`; the 20 worst by spill ops in `turnip-memory.log` | kit/turnip, a patch after 0006; pin the build ID as for F7mem3, so the pipelines stay (MRL23) | Findings 1–4: the data is already in ir3's records, just not logged | A few shaders with 2–4 waves and thousands of spill operations, in shadow, volumetric and compute passes. That tells us whether a fix belongs in the runner's translated shaders, in dxil-spirv or in ir3 | [inferred] |
| 7 | **Run what is built:** Turnip F7mem4 or F7mem5 (patch 0005 asks KGSL for each submit's queued, start and end times) | the game's menu › Try a set-up (F7 tests) › Driver… (or Import ZIP), with `F7_KEEP_PIPELINES=1` | Busy % cannot split stall from work. Each submit's GPU run time can | Submits of 14–29 command buffers run tens to hundreds of ms each, and a loss shows one past 2,000 ms (MRL27's expectation) | [doc] built, not run |
| 8 | **Not built (17 Dec).** 1ddfcbe3 is a spec fix (no action or synchronization command may sit between a suspended and a resumed render pass), so undoing it would hand Turnip command streams the spec forbids; and MRD50 puts 700 of the 800–950 ms a frame in two compute dispatches, so the render passes it touches hold at most the other 100–250 ms. Reopen only if a run with the two programs skipped leaves draws as the cost and the title issues queries inside render passes. The idea was: a VKD3D-Proton F7 variable that restores 3.1's render-pass resume around queries, with `vkd3d_build` pinned to build 5's so no pipeline is made again (MRL29) | kit/vkd3d | Finding 7: 3.2 may split more render passes on a tiled GPU in a title with many queries | Fewer render passes a frame and less GPU time, if the title issues queries inside passes; risk of wrong occlusion results (things popping) | [lead] |

Lever 6 decides most of what follows. If the spills sit in a few shaders, the cheapest fix is in the runner, by lowering those passes' work or skipping them, as the quality keys already do in part. If they are everywhere, the work is in the compiler, and on this phone it is a long road.

## 5. The device losses: LRZ hang or the 2-second timer

The staged lines read the losses as KGSL's 2-second limit on one long submit (MRL19, MRL22, MRL24), and the waits of 1,993 and 2,001 ms fit that. Finding 8 adds a second suspect with the same error code. 0x887A0005 is VKD3D-Proton's code for any lost device, so the code alone tells the two apart no more than it tells them from anything else. Lever 5 with lever 7's per-submit times separates them:

- **LRZ:** the losses go away with LRZ off, and no submit gets near 2 s.
- **The timer:** a submit runs past 2,000 ms whatever LRZ is set to. Then MRL21's per-command-buffer kernel split, or less work per frame (levers 1–3), are the fixes.

Whether the 20261215-r2 tree already has the one-line A8XX LRZ fix (`LRZ_CNTL` written after the LRZ flush in `tu_lrz_tiling_end`) was not checked. Read it in the build's Mesa tree before lever 5 runs.

## 6. What no checked source answered, and what was refuted

**Not answered by any checked source:** what KGSL's busy figure counts; the 2-second timer and ways round it (splitting submits, preemption, `long_ib_detect`); Turnip's GMEM and sysmem choice and its autotuner for this title; barrier-driven render-pass splits inside Turnip; UBWC and descriptor-heap cost; Turnip against Qualcomm's driver for Direct3D 12 on the 8 Elite (with Qualcomm's driver VKD3D-Proton most likely stops at feature level 11_1: STATE.md); and anything users of these runners report on a Steam Deck or an integrated GPU.

**Refuted, do not reuse:**

- that whitebelyash's A8xx builds force sysmem on an Adreno 830 (1-2);
- a list of ten `VKD3D_CONFIG` flags (1-2);
- a `no_staggered_submit` flag (0-3);
- a large Turnip speed-up from 3.2's per-sample shading change (0-3);
- the Perfetto data-source names `gpu.renderstages.msm` and `gpu.counters.msm` as required on Android (0-3);
- the figures given for double-size waves and the branch stack (0-3 each).

**Limits:**

- freedesktop.org refused automated reads, so Mesa was read from release tarballs and mirrors.
- The Banners notes are built by CI and never tested on a device.
- The LRZ evidence is from Linux's msm driver on an Odin 3, and its root cause is unconfirmed.
- The wave figures are checked for the Adreno 830 except the hardware cap of 16, which was not.

## 7. Sources

- Mesa: `docs/perfetto.rst`; `src/freedreno/ir3/ir3.c`, `ir3_spill.c`, `ir3_lower_spill.c`, `ir3_shader.h` (26.3 and 26.3.2); `src/freedreno/common/freedreno_devices.py` (main); `src/freedreno/vulkan/tu_perfetto.cc` (26.3.2); commits fd7960e1915d (MR 9498), 613eaac7b53 (MR 12033) and e984ef294eaf (MR 44838).
- Banners-Turnip releases, through v27.0.0-20261217, and the tag v27.0.0-20261126-r2: github.com/The412Banner/Banners-Turnip/releases.
- VKD3D-Proton releases (3.0.1, 3.2) and commits 1ddfcbe3 and 6b7c882b–82ddede8: github.com/HansKristian-Work/vkd3d-proton.
- Armada OS issue 863 and commits 9fe5407, 194fb46: github.com/armada-os/armada/issues/863.
- This project: chain D11.11, D12.22, S5.1; chain-inbox RD9, RD20, XC1 and XL8 (this branch); MRD22–MRD42, MRL15–MRL29, WLD136–WLD137, WLL47–WLL48, GD14 and the kit's Turnip README (the runner branches).

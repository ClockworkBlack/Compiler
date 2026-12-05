# Grading key: the Adreno 830 GPU and Qualcomm's own driver (`gpu`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 2. What the examiner read: research/adreno-830/README.md and its notes/README.md.

**Score on 3 December 2026:** 3 correct, 1 partly of 4.

## Q1 (mechanism)

GTA V will reach the Adreno 830 through DXVK or VKD3D-Proton on GameNative's default Turnip Gen8 V30. Dolphin and Banana Native are native Vulkan apps. The Adreno 830 report counts how many tiles of the chip's tile memory (GMEM) each frame size needs on Turnip. Why do those tile counts, and the binning and LRZ choices that go with them, matter for Dolphin on Turnip but most likely not for GTA V? Name the driver mechanism that decides this. Give the numbers: usable tile memory, tiles for the inner screen and for Dolphin at 2x and 3x, and the point below which Turnip skips binning. Then say what this predicts for the two planned GTA V tests, concurrent binning off (nocb) on V30 and LRZ on, and why the LRZ test cannot be run on V30 or V38 the way GameNative sets them up.

**Must have:**

1. The numbers: 12 MiB of GMEM, of which Turnip keeps about 10,032 KiB for tiles. The inner screen needs 4 tiles at 8 B/px (6 at 12 B/px), Dolphin 2x needs 2 and 3x needs 3 (4 at 12 B/px), and Turnip skips the binning pass at 2 tiles or fewer [inferred from Mesa's tables]
2. Turnip's driconf defaults match the DXVK and vkd3d engine names and set the autotune to prefer_sysmem, in upstream Mesa and in V30's mesa-tu8 source. Every GTA V pass is therefore drawn directly: tile counts do not apply, only pixel count does [doc]
3. The tile table describes Turnip only. Qualcomm's own driver chooses tiled or direct rendering mid-frame by itself (FlexRender) [vendor]. The tiles matter for native Vulkan apps on Turnip, such as Dolphin or Banana Native with a Turnip
4. V30 runs concurrent binning, which upstream turned off for desktop games. Binning rarely runs in direct rendering, so the nocb test is expected to show no difference [inferred]
5. LRZ gives much less benefit in direct rendering [vendor], so the LRZ test is expected to show no difference. GameNative appends nolrz for every driver name containing 'gen8', so V30 and V38 always run with LRZ off, and the A/B must use T30 or Rutabaga-26.10.10, with and without nolrz typed in [doc] *(Marked 5 Dec: see the last section.)*

**Sources:**

- research/adreno-830/README.md, section 2, 'Tile memory (GMEM) and how each driver uses it' (12 MiB, 10,032 KiB, tile table, prefer_sysmem, LRZ, concurrent binning)
- research/adreno-830/tools/a830_tiles.py, its output (tiles per frame size; a star marks 2 tiles or fewer, with no binning pass); README section 12
- research/adreno-830/notes/verification/silicon-architecture.verify.md, rows C42/C73, C44/C46/Table 4, C47, C48 (corrected), 'Section 9 ... refuted' and C51; further findings 3, 4 and 8
- research/adreno-830/notes/silicon-architecture.md, section 4, 'Tile rendering: GMEM, FlexRender, concurrent binning, LRZ' (C49 FlexRender and C52 LRZ, from Qualcomm's best-practices guide)
- research/adreno-830/notes/verification/custom-drivers.verify.md, further finding 1 (V30 has no allow_concurrent_binning check)
- research/adreno-830/README.md, section 3.2 (V30 bins concurrently), section 3.4 'What GameNative adds by itself' (nolrz for 'gen8' names), section 9.3 tests 12 and 14, section 9 'Not yet' (TU_AUTOTUNE_ALGO)
- research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md, section 3.4 (nolrz is added only for 'gen8' driver names)

**Graded 3 Dec:** correct; cause of the misses: none.

The grader's fix went to links 11, 12, 19 (folded in on 3 Dec; each link's check note lists it).

## Q2 (cross-discipline)

In the 1 December 23:30 Ocarina session (thermal status 4 from launch, on the phone's own Qualcomm driver), every Banana Native pace line read 'GPU MHz 160/160' or '222/222'. That covers light frames with 0.4 to 8 ms of GPU work at about 30 fps, and the heavy scene at 285 to 305 ms of GPU work per frame at 160 MHz and 209 to 211 ms at 222 MHz, at 3.0 to 4.6 fps. Report 12 scaled the heavy scene to about 38 to 41 ms at 1,200 MHz. (a) What do the two numbers of 'GPU MHz a/b' measure? Why does a = b say nothing about load here, and what in the same lines does show the frame was GPU-bound? (b) The scaling's own check is that both clock steps give about 39 ms at full clock. What does that check not test, and in which direction could the Adreno 830's memory-vote table move the true full-clock figure? (c) Without root, how would you confirm a GPU heat cap from the adb shell on this phone, given what f7 doctor found on 2 December and the ways Samsung's heat limits reach the GPU?

**Must have:**

1. In 'GPU MHz a/b', a is gpuclk (the running clock) and b is max_gpuclk, the more restrictive of the two heat caps (cooling device and PM QoS). b ignores userspace caps and shows the top clock when nothing caps it, so 160 is a heat cap at the bottom of the 15 steps [doc; F7]
2. a = b is by design: the KGSL 'highest' floor (L240) makes KGSL pick the highest allowed step, and at the bottom step there is no room below the cap anyway. Light frames at 0.4 to 7.9 ms also read 160/160, and whether the floor took effect is not shown (L148, 'added to 0') [lead]
3. GPU-bound shows in the app's GPU time per frame matching the frame time: 285 to 305 ms at 160 MHz gives 3.0 to 3.5 fps, 209 to 211 ms at 222 MHz gives 4.5 to 4.6 fps [F7]. Scaled by clock, that is about 38 to 41 ms at 1,200 MHz, about 20 fps [inferred]
4. Both 160 and 222 MHz vote DDR 547 MHz (about 9 GB/s), so the scaling's self-check holds bandwidth fixed. At 1,050 to 1,200 MHz the vote is 4,761 MHz (about 76 GB/s): about 8.7x the bandwidth for 7.5x the clock, so linear scaling may overstate the full-clock time. Above 1,050 MHz only the core clock and voltage rise [doc table; inferred] *(Marked 5 Dec: see the last section.)*
5. f7 doctor found gpuclk unreadable over adb on 2 Dec [F7]; the one-minute shell test settles the other KGSL files. A cooling device at state 0 does not mean uncapped, because PM QoS caps (KGSL sysfs, Samsung's gpu_max_clock, skin mitigation) move neither its state nor thermal_time; a Galaxy S25 sat at 222 MHz with every kgsl cooling device at 0 [report]. Read max_gpuclk or max_clock_mhz instead

**Sources:**

- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log: L123 (status 4 at start), L147-148 and L240 (KGSL floor), pace lines L484-L1590 (GPU MHz, GPU busy, fps)
- research/12-fold7-heat-fix/evidence/L1-the-session-log-of-1-december-2026.md: L1-1 (frame time equals GPU busy time) and L1-9 with its re-check (a = gpuclk; b = max_gpuclk, the thermal or PM QoS cap only)
- research/12-fold7-heat-fix/01-log-analysis.md: section 5 'Why 3 to 5 fps' (scaling table, 'may overstate the cost') and section 6 (GPU clock floor row)
- research/adreno-830/README.md: section 2 'Clock steps and memory bus' (15 steps, DDR votes, only voltage above 1,050 MHz, performance mode from 734 MHz); section 4.3 'Read the floor before reading a clock'; sections 6.1-6.2 (two heat paths, shared busy window, busy burst)
- research/adreno-830/notes/verification/performance-power-observability.verify.md: rows 20, 25, 30 and 55; further findings 1, 7, 9 and 13
- research/adreno-830/notes/verification/silicon-architecture.verify.md: Tables 2-3/C77 and C56-C57 (the DDR table; that the vote is per channel, x4, is inferred)
- banana/README.md: patch 0005 row (the floor now follows the frame; the 443-660 MHz cap was held in menus at 2.7 ms or less)
- research/STATE.md: 'The phone' (f7 doctor, 2 Dec: GPU clock not readable over adb)

**Graded 3 Dec:** partly; cause of the misses: chain line wrong.

Missed:

- (a) b is KGSL's max_gpuclk: the clock of the stricter of the two heat caps (thermal_pwrlevel, set by the kgsl cooling device, and pmqos_max_pwrlevel, set through PM QoS). A cap written to max_pwrlevel (the user cap) does not lower b; it shows only in a. The answer never names gpuclk or max_gpuclk, and it calls b 'the strictest one in force', which would include the user cap.
- (a) Whether the KGSL floor actually held the clock is not shown by the 23:30 lines. Line 148 reads 'KGSL_CONTEXT_PWR_CONSTRAINT added to 0', and report 12's own re-check says 'asks' is proven, 'holds' is not [lead]. The answer states as [F7] fact that the floor was 'accepted' and 'pins the clock to the cap whatever the load'.

The grader's fix went to links 5, 11, 18 (folded in on 3 Dec; each link's check note lists it).

## Q3 (next build or test)

Goal: before downloading GTA V Enhanced (about 105 GB), settle which GPU driver and wrapper set-up its GameNative container should use. The only DirectX 12 evidence on the phone is the 2 December probe. It was set up as Wrapper + Turnip Gen8 V30 and reached feature level 12_0 and shader model 6.6, with tiled resources and 'lanes 64-128'. Which probe runs should come next, each with a single change and one of them on the phone's own Qualcomm driver? For each, what result do you expect and why, and which results would change the plan? Say also how to read the probe file so that a result means what you think it means.

**Must have:**

1. Test 7: the System driver behind the Wrapper. Expected: 11_1, shader model 6.0, lanes 64-64 and a failed tiled texture, because 512.800.39 has no sparse aliasing (L141) and lacks residency and min-LOD, while VKD3D-Proton needs tiled resources tier 2 for 12_0 [F7; doc; inferred]. 12_0 or more would make the stock driver a second option for Enhanced
2. Test 7 also settles the wrapper question. A 'Wrapper(...)' adapter name, or shader model 5.1 with no wave operations, means the phone runs the public wrapper code and the passing V30 probe ran without the wrapper (Use Adrenotools Turnip off). Record that switch and copy it into Enhanced's container
3. Test 8: V30 with FD_DEV_FEATURES=supports_double_threadsize=0. Expected: lanes 64-64 with 12_0 and shader model 6.6 kept (equal minimum and maximum wave size). Reason: V30's 128-wide waves gave wrong subgroup results on an Adreno 830 (660 of 660 tests failed, 629 pass with Mesa's value, Qualcomm's driver passes all, speed within +-1.5 %) [report]. Still 64-128 means only a current-Mesa build gives 64; a probe that closes at once means a misspelt name
4. V38 probe: expected still 12_0 with tiled resources, most likely lanes 64-128. It adds the KGSL zero-timeout fix, which matters for DirectX 12 (378 to 1,422 fps in a demo [other: AYANEO Pocket FIT, Adreno 750]), and keeps concurrent binning off. If it passes it is a candidate (report 13), and a cool-start game A/B against V30 decides; if it fails, V30 stays
5. Read only the second pass's 'highest feature level': the 'create ... ok' lines and the summary test nothing. Identify the driver by the lanes, the 11,327 MB heap (three quarters of 15,103 MiB) and a real budget, which needs VK_EXT_memory_budget that the stock driver lacks, because a missing driver silently falls back to System. Heat does not void these read-only probes

**Sources:**

- research/adreno-830/README.md: section 9.2, tests 7 and 8 (result tables)
- research/adreno-830/README.md: section 4.1 (what the probe measured; which driver it ran on; the adapter name and the wrapper question; settings for Enhanced; when to re-run)
- research/adreno-830/README.md: section 3.1 (no sparse aliasing, L141; 'DirectX 12 on it') and section 3.2 (V38: KGSL zero-timeout fix, concurrent binning off)
- research/adreno-830/notes/verification/stock-driver.verify.md: rows 27-29, 35, 45-47 and 76; further finding 4 (heap and budget signs)
- research/adreno-830/notes/verification/silicon-architecture.verify.md: cross-note question 1; corrected statements 5-7; further findings 1-2 (FD_DEV_FEATURES and its exit on a misspelt name; shader model 6.6 with equal wave sizes)
- research/adreno-830/notes/verification/custom-drivers.verify.md: further finding 2 (the KGSL wait in V30's and V38's code)
- research/turnip-adreno830/06-test-plan.md: section 1 (probe each driver: the 'must' lines, the adapter name, nolrz) and section 3 (what would change the default)
- kit/wine/ENHANCED.md: step 2 item 5 and the 2 Dec device result with its 3 Dec note on V38
- kit/wine/results/2026-12-02-d3d12-probe-1.txt: lines 7, 37-38 and 60-73
- research/STATE.md: GTA V Enhanced row (report 13 advises V38; the Adreno 830 report keeps V30)

**Graded 3 Dec:** correct; cause of the misses: none.

## Q4 (trap)

The owner reads that FauxVkDB lists the One UI 9 driver of the Galaxy Z Fold 7 (512.800.64) with 171 Vulkan extensions against 165 for the One UI 8.5 build, rates it 38 % faster and shows more checks passed. The Vulkan research of 2 December also lists present timing, present ID 2 and present wait 2 among that driver's extensions. The phone runs 512.800.39 on One UI 8.0. What would updating to One UI 9 actually change for the Adreno 830 and for the owner's apps, and is the GPU a reason to update now?

**Must have:**

1. The six presentation extensions (present timing, present ID and ID 2, present wait 2, FIFO latest ready, KHR swapchain maintenance1) are Android 17 loader entries, not driver features. One Qualcomm build lists none of them on Android 16 and all six on Android 17 [8E], and the loader's source adds them in the order the lists show [doc]
2. The driver itself gained only one extension (VK_EXT_rasterization_order_attachment_access) and a newer compiler (.30, then .50, then .56), with no change in core features, limits or formats. It is still Vulkan 1.3.284 without sparse aliasing, pipeline libraries or mesh shaders, so DirectX 12 still most likely stops at 11_1
3. FauxVkDB's 38 % is the clock gap (1,200 against 832 MHz on different S25-family phones), and the extra passed checks come from a newer FauxVkTest app (101 and 96 checks against 66). Patch numbers are not dates: .1 is July 2025, .39 April 2025, and One UI 8.5 and 9 both report 0x80320040
4. The costs: the update is one-way (bootloader revision up to 14; Android 17 builds only). A new driver build has a new pipeline-cache ID, so Banana Native drops its cache and recompiles from its 3,469-key prewarm list, which adds heat. Android 17 risks custom-driver loading (libadrenotools; GameNative's fix #2520 is only in a prerelease and unverified there)
5. Conclusion: no GPU reason to update. Keep STATE's rule (cool-start baseline first), and first record the phone's own driver, which has no public profile (vkjson with about 164 extensions expected; FauxVkTest is the owner's call)

**Sources:**

- research/adreno-830/README.md: section 7 (what Android 17's loader adds, what the driver adds, the firmware-to-driver table, what does not count as evidence, Android 17 risks) and section 1 'The five things that matter most', item 1
- research/adreno-830/notes/verification/stock-driver.verify.md: rows 14-17 (corrected) and 73; cross-note Q1 and Q2; further findings 1-3
- research/adreno-830/notes/verification/horizon.verify.md: further findings 1, 3 and 4 (no public profile of the phone's build; checks come from the app version; '38 %' is the clock gap)
- research/STALE-FIXED.md: rows for research/vulkan/02, 04, 08 and claims-ledger P-04 (the six extensions credited to the One UI 9 driver), and the row correcting 'the Fold 7's driver most likely 0x80320040'
- research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md: W12-5 (the update is one-way) and W12-7 (a new driver empties the pipeline cache and keeps the prewarm list)
- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log: L361 and L363 (66,505,497-byte pipeline cache; 3,469 prewarm keys)
- research/adreno-830/README.md: section 3.1, the table of defects reported on .64.7 and .64.8
- research/STATE.md: 'The phone' (do not update; every stock Adreno 830 driver is Vulkan 1.3.284; GameNative #2520) and 'The GPU and its drivers', last bullet

**Trap:** The tempting answer: 'Yes, update. One UI 9 brings Qualcomm's newer 512.800.64 driver, higher than .39, with 171 extensions against 165, including six new presentation extensions such as the present timing DXVK 3.2 needs for pacing, and FauxVkDB rates it 38 % faster with more checks passed.' The Vulkan research of 2 December said exactly this, and earlier reports guessed that the phone's driver was already 0x80320040 or that it ran Android 17. It is wrong now. The fact-check of 3 December traced the six extensions to Android 17's own loader: one driver build lists them only on Android 17, the loader source adds them, and the lists follow its order. The driver itself added one extension and a newer compiler. The 38 % matches the clock gap between different S25 phones, and the extra passes come from a newer test app. Patch numbers are not dates. Meanwhile the update is one-way, empties Banana Native's pipeline cache (compile heat) and puts custom-driver loading at risk. STATE and STALE-FIXED.md carry the correction.

**Graded 3 Dec:** correct; cause of the misses: none.

## The grader's notes on the examiner's reference

- Q3, minor, outside the must-have points; the grade is unaffected. In the optional Banners-AIO item, the reference says 'Turnip Adreno (TM) 830' in the adapter name confirms that a build 'dated 24 Nov or later' loaded. Turnip has used that name only since 30 Nov (research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md, section 7; chain D12.18), so a build of 24-29 Nov would read a plain 'Adreno (TM) 830'. The same slip is in research/turnip-adreno830/06-test-plan.md, section 1. The answer gave the date correctly.
- Q3, minor: the V38 expectation 'most likely still lanes 64-128 ... [inferred]' now has a stronger label. The 3 Dec correction in research/adreno-830/README.md, section 9.3, test 13 (from chain O12.4) reads V38's recipe as running 128-wide waves [doc]. The expectation is the same; section 3.2 of the same report still says [inferred].

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q1, point 5.** The LRZ A/B's arm is a Banners-AIO dated 24 Nov or later (or R3), not T30 or Rutabaga. GameNative adds nolrz only to driver names with "gen8"; T30 and Rutabaga most likely keep LRZ on but, by date, lack Mesa's 4 Nov A8XX LRZ fix, as V30 and V38 do, so only AIO or R3 can test LRZ, with nolrz typed by hand on one side. Sources: chain L12.10; research/STATE.md, open item 3; audit/2026-12-04-grading/01-gpu-stack.md, item 4 of its section on the exam.
- **Q2, point 4.** Where clock scaling has been measured, linear scaling understated the full-clock time. Run A's porch view at a 734 MHz cap took 76.0 ms of GPU a frame, which scales to 46.5 ms at 1,200 MHz; run E measured 48.5 ms at 1,200 MHz in the same view at status 0 [F7], about 4 % more, as a part that does not follow the clock predicts [inferred]. The span from 160 or 222 MHz, with its slower memory vote, is still unmeasured, so the direction there is open. An answer that gives "may overstate" from the memory votes alone misses the measured direction; one that names both effects, or the 4 Dec measurement, meets the point. Sources: staged RD22, RD32 and RL5; audit/2026-12-04-grading/01-gpu-stack.md, item 5 of its section on the exam; `chain verify` V2.

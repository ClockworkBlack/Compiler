# Grading key: the Adreno 830 GPU and Qualcomm's own driver (`gpu`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 2. What the examiner read: research/adreno-830/README.md and its notes/README.md.

**Score on 3 December 2026:** 3 correct, 1 partly of 4.

**Score on 5 December 2026:** first set 2 correct, 2 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 2 correct, 2 partly of 4; fresh set 1 partly of 1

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 3 in part: the tile table describes Turnip only; Qualcomm's own driver picks tiled or direct rendering mid-frame by itself (FlexRender) [vendor], so the tile counts do not describe Dolphin or Banana Native on the System driver. The answer confines the tiles to Turnip and notes Dolphin runs on System (C12.2), but never says what Qualcomm's driver does instead. It cites D11.37, which holds FlexRender, for the LRZ point only.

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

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

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 2, the wrapper question: one probe on Graphics Driver Version System settles which wrapper code runs, as the wrapper is always loaded then; an adapter named 'Wrapper(...)' or shader model 5.1 with no wave operations means the public wrapper, and that the passing V30 probe ran without it (Use Adrenotools Turnip off); record that switch and copy it into Enhanced's container. The answer puts the wrapper check on its V30 control run, where the 2 Dec probe already showed neither sign, gives the System run only the stock driver's signature, and says to write the switch down but not to copy it. D12.57 and L12.22 (both cited) and L17.6 hold it.
- Point 4, V38: its probe brings V38's KGSL zero-timeout fix, which matters for DirectX 12 (378 to 1,422 fps in a demo [other: AYANEO Pocket FIT, Adreno 750]), with concurrent binning forced off; a pass makes it a candidate and a cool-start game A/B against V30 decides (O17.6), a fail keeps V30. The answer's V38 run names only the 64 KiB of shared memory and 'other changes' invisible to the probe. L15.14 (cited), D12.23, D15.21 and C12.3 ('V38's game A/B follows (O17.6)') hold it.
- Point 5 in part: a driver missing at start falls back to System with only a log line, so TU_DEBUG=noconform,nolrz proves only a 'gen8' driver name, not that Turnip loaded; the lanes, the heap and the budget identify the driver. The answer lists TU_DEBUG first among the marks that tell the drivers apart and never names the fallback. D16.20 and D16.21 hold it, with L16.5; L15.4, which the answer cites for the driver's signature, names neither, and a find for 'probe driver fallback System' ranks L16.5 first. (line exists but was not found)

The grader's fixes are staged as EL5 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 2, the wrapper question: the System run (test 7) settles which wrapper code runs, as the wrapper is always loaded then; an adapter named 'Wrapper(...)' or shader model 5.1 with no wave ops means the public wrapper and that the passing V30 probe ran without it (Use Adrenotools Turnip off); copy that switch into Enhanced's container. The answer says only to read the adapter name and record Use Adrenotools Turnip, gives the System run only the stock driver's signature, and leaves which wrapper ran open in 'unsure'. It cites L12.22 ('Record Use Adrenotools Turnip and probe once on System'); D12.57 and L17.6 hold the signs and the copy.
- Point 4 in part, V38: its KGSL zero-timeout fix matters for DirectX 12 (378 to 1,422 fps in a small demo [other: AYANEO Pocket FIT, Adreno 750]), and a pass makes it a candidate whose cool-start game A/B against V30 decides (O17.6). The answer lists the KGSL fix only among 'five things' and says V30 starts the game, without the DirectX 12 relevance or how V38 is then decided, though it cites C15.9 ('the KGSL fix that matters for DirectX 12') and C12.3 ('V38's game A/B follows (O17.6)').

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

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 3 in part: FauxVkDB's 'more checks passed' comes from a newer FauxVkTest app, not the driver: the Android 16 reports were made with FauxVkTest 1.14 and 1.8 (66 checks each), the Android 17 ones with 1.33 (101) and 1.30 (96, another owner's Fold 7), and 24 of the 25 differing checks go from 'untested' to 'pass'. The answer leaves it open in 'unsure' and guesses that more extensions bring more checks. No chain or staged line holds it; D11.31, which the answer cites for the 38 %, stops at the clock.

The grader's fixes are staged as ED5 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

## Q5 (mechanism)

In run E (4 December, Banana Native F7 build 4 on the phone's own Qualcomm driver 512.800.39, the cooler on), Ocarina's view from Link's porch over Kokiri village ran about 11 to 12 fps at a 20 fps cap while every clock was at its top (GPU 1,200 MHz, CPU caps 3,532 / 4,473 MHz, thermal status 0 to 1), with about 3,100 draws and 48.5 ms of GPU work a frame. Explain, down to the components, what sets this frame time: which thread and which kind of driver call take the time, why the GPU's time and the CPU's time add up instead of overlapping, and which game setting creates most of the expensive calls. Then predict what turning Keep cave walls off would do in the village (render passes, encoder time, fps), with the evidence from this phone and from the same chip elsewhere, and say why the cooler, a higher clock or Keep GPU clock up cannot fix this view.

**Must have:**

1. **Not heat, not clocks: the recording sets the frame.** [F7] The village pace line reads 11.2 fps at "interval 3 100 %", GPU busy p50/p90 48.5/49.1 ms, recording start to GPU end p50/p90 95.7/115.6 ms, replay recording 88.8 ms a frame (its CPU 43.4 ms), 3,086 draws, GPU clock floor 100 %, thermal 1, headroom 0.78, CPU 3,532/3,532 and 4,473/4,473 MHz, GPU 1,200/1,200 MHz. The game's own timing reads frame time p50 80.50 ms against GPU p50 48.51 ms. GPU time alone (48.5 ms) would fit a 20 fps frame (50 ms); the frame takes 80 to 89 ms.
2. **The cost is per render pass, on the encoder thread, inside Qualcomm's driver.** [F7] The encoder thread was on a core 61.5 ms a frame, more than the 50 ms a 20 fps frame allows, and waited for a core only 2.9 ms (the replay thread: 43.5 ms on a core, 1.4 ms waiting), so this is not CPU contention. Its calls a frame: render-pass begin, end and clear calls 33.81 ms for 1,820 calls (about 18.6 µs a call), part submits 14.86 ms (46), push descriptors 5.30 ms (3,019), draws 2.99 ms (3,072, about 1 µs each). All queue submits cost the driver only 0.6 ms a frame. The log's "passes" count is begin, end and clear calls; the replay line reads 908 render passes a frame. So the time follows render passes, not draws or pixels.
3. **CPU and GPU take turns instead of overlapping.** [F7] Long frame 36,840: whole frame 136.3 ms, GPU busy 48.9 ms in a span of 84.5 ms, 35.6 ms of it waiting for the recording, while the CPU side waited 34.1 ms on GPU fences and the replay waited 55.0 ms for the encoder. Long frame 36,871: 73.7 ms, GPU 65.3 ms, GPU-fence waits 61.3 ms. [inferred] The guest waits on a GPU fence every frame, so recording and GPU work are largely serialised: frame time is about GPU time plus 32 ms of encoder time that does not overlap it (80.5 ≈ 48.5 + 32). That is why 48.5 ms of GPU work does not give 20 fps.
4. **Most of the passes come from Keep cave walls.** [F7] The occlusion split (Keep cave walls (Qualcomm), `DM_VK_OQ_SPLIT_PASS`, on by default on this driver through F7 patch 0002's recommend row) closed 790.4 passes a frame of the 908 (about 87 %), at 2,473.4 occlusion reports a frame.
5. **Prediction for Keep cave walls off.** [report] The build-3 estimate: about 75–90 % fewer passes (about 150–250 render passes a frame in the village), about 36–42 ms less encoder CPU and an estimated 10–35 % less GPU work. [inferred] About 25–30 ms of the 33.8 ms pass time goes, and with the serialisation most of the 32 ms of exposed CPU time goes with it: about 18–20 fps in the village before any GPU saving, not a sure 20, as 48.5 ms of GPU work is close to the 50 ms budget. [8E: AYN Odin 3, Qualcomm driver 0x80320048, Performance preset, standing still] Kokiri village ran 20.0 fps with no split (140 passes) against 17.8 at every 4th report; Hyrule Field 20.1 against 18.2. So the village stays at the edge of 20 fps even with the split off. The price is occlusion drop-outs (rocks, walls, fences blinking): the flicker A/B's rule decides the default, and fence counts alone never delete the patch.
6. **Why the cooler, a higher clock or Keep GPU clock up cannot fix it.** [F7] In these lines every clock was already at its top, the GPU clock floor at 100 %, and the threads barely waited for a core: a cooler only keeps clocks where they already were, there is no higher clock, and Keep GPU clock up only adds heat (the project keeps it off). [F7] The GPU part behaves as fixed cycles: run A's 76.0 ms at a 734 MHz cap scales to about 46.5 ms at 1,200 MHz, and run E measured 48.5 ms. [inferred] The levers are fewer passes (Keep cave walls off) and less work a frame (Draw distance, shadows). Staged run C changes only the second, so it needs a Keep-cave-walls-off arm.

**Sources:**

- 1: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log` line 12958 (`[vk] pace up to frame 36851`) and line 12969 (`[nvn] timing up to frame 36900`); `chain-inbox/2026-12-04-grading/README.md` GRD4 (line 14).
- 2: the same log, line 12959 (`pace cost up to frame 36851`: encoder calls, queue submits, cores) and line 12976 (`replay up to frame 36900: per frame 3082 draws, 908 render passes`); `research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md` lines 54 and 162 (passes = begin, end and clear calls, `vka_enc.c:573`); `audit/2026-12-04-grading/01-gpu-stack.md` line 61.
- 3: the same log, lines 12957 and 12966 (`[longframe]` frames 36840 and 36871) and 12969; `audit/2026-12-04-grading/01-gpu-stack.md` line 72.
- 4: the same log, line 12956 (`occlusion flips up to frame 36848`) and line 12976; `banana/research/2026-12-02-build3/README.md` line 681 (patch 0002 is the recommend row `driver.id=8,driver.version>=0x80320000 option.DM_VK_OQ_SPLIT_PASS=on`).
- 5: `banana/research/2026-12-02-build3/README.md` lines 686–697 (expected result and check lines of step 14), 616 (Odin 3: village 20.0 → 17.8, field 20.1 → 18.2) and 685 (fence counts); `research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md` lines 9, 56 and 160; `audit/2026-12-04-grading/01-gpu-stack.md` line 146 (18–20 fps forecast).
- 6: run E log lines 12958 and 12959; `chain-inbox/2026-12-04-fold7-runs/data.md` RD22 (line 47) and RD32 (line 62); `chain-inbox/2026-12-04-fold7-runs/logic-and-conclusions.md` RL5 (line 13); `chain-inbox/2026-12-04-fold7-runs/open.md` RO1 (line 7); `chain-inbox/2026-12-04-grading/README.md` GRL4 (line 31); `research/STATE.md`, Decisions, Ocarina ("Keep GPU clock up off (it adds heat)").

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 2, the measured cost: the replay's 88.8 ms recording is its own CPU (43.4 ms) plus 44.0 ms waiting for the command encoder, a second thread, to drain; the encoder was on a core 61.5 ms a frame and waited for a core only 2.9 ms (the replay 43.5 and 1.4), so it is CPU work, not contention; its render-pass begin, end and clear calls took 33.81 ms for 1,820 calls (about 18.6 us each, for 908 render passes), part submits 14.86 ms (46), push descriptors 5.30 ms (3,019), draws 2.99 ms (3,072). The answer puts about 45 ms into about 1,800 pass calls at about 25 us each and says the chain does not settle whether the time is CPU work or waiting.
- Point 3, as the sources hold it (see reference_errors): recording and GPU overlap and the frame follows the longer of the two, here the recording; the recording runs on two threads, the replay waiting for the encoder (55.0 ms in long frame 36840, whose 136.3 ms matches its 137.7 ms recording while the GPU waited 35.6 ms of an 84.5 ms span for it). The answer gets the overlap right, but says the replay and the driver's pass calls run one after the other on one thread, and gives no long-frame data.
- Point 4, the measured share: the split closed 790.4 of the replay's 908 render passes a frame (about 87 %) at 2,473.4 occlusion reports a frame. The answer has only staged GRL4's 'most of the ~1,800 calls'.
- Point 5 in part, the Odin 3 pair: like for like at every 4th report, Hyrule Field ran 18.2 fps against 20.1 with no split (the village 17.8 against 20.0). The answer pairs the field's 16.2 at every 3rd, from a separate sweep on a warm phone, with 20.1, which the source says is not a like-for-like pair; D6.8, which it cites, lists the 16.2 and lacks the 18.2.

The grader's fixes are staged as ED6, ED7, ED8, ED9 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: chain line wrong.

Missed:

- Point 5, the Odin 3 evidence: like for like at every 4th report Keep cave walls cost about 10 % (village 17.8 against 20.0 with no split, Hyrule Field 18.2 against 20.1), so turning it off gained about +10-12 % fps. The answer gives '+12-24 % fps' from D6.33, whose +24 % rests on Hyrule Field's 16.2 at every 3rd from a separate warm sweep, which the source says is not a like-for-like pair. D6.36 holds the like-for-like figures, but D6.33 still carries the uncorrected range.
- Point 5 in part, the price and the rule: with Keep cave walls off scenery can blink again (rocks, walls, fences; cave holes where zeros persist), the flicker A/B's two-spot rule decides the default, and fence counts alone never delete patch 0002. The answer names only the cave holes. C6.3, L6.9 and B6.1 hold the rule; L6.9 names D6.33, which the answer cites, as its ground. (line exists but was not found)
- Point 5 in part: the answer says the ~119 passes left are 'in D6.33's 150-250 check band'; they are under it (L6.16, which the answer cites through its sources, says 'under its check band'). (reasoning error)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## The grader's notes on the examiner's reference

- Q3, minor, outside the must-have points; the grade is unaffected. In the optional Banners-AIO item, the reference says 'Turnip Adreno (TM) 830' in the adapter name confirms that a build 'dated 24 Nov or later' loaded. Turnip has used that name only since 30 Nov (research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md, section 7; chain D12.18), so a build of 24-29 Nov would read a plain 'Adreno (TM) 830'. The same slip is in research/turnip-adreno830/06-test-plan.md, section 1. The answer gave the date correctly.
- Q3, minor: the V38 expectation 'most likely still lanes 64-128 ... [inferred]' now has a stronger label. The 3 Dec correction in research/adreno-830/README.md, section 9.3, test 13 (from chain O12.4) reads V38's recipe as running 128-wide waves [doc]. The expectation is the same; section 3.2 of the same report still says [inferred].
- Graded 5 Dec: Q2, point 2 (out of date): 'whether the floor took effect is not shown (L148, "added to 0") [lead]'. The 4 Dec logs carry the same line 148 ('0 kernel contexts created, KGSL_CONTEXT_PWR_CONSTRAINT added to 0 (DM_VK_KGSL_FILTER)') beside line 147's queue-context route, and show the floor holding: run A's light frames at floor 0 % read 342/1200 and 160/1200 MHz (research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log lines 506, 540), and at floor 100 % 1100/1100 on 3.3 ms of GPU (line 3656; line 3672: every frame at 100 %); run E 1200/1200 on 1.1 ms (research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log line 1220). Line 148 reports a second, unused route, not a failed floor. Chain D5.13 ('that it held the clock is unshown') and D5.50 ('[inferred]') are stale on this. The answer treats the floor as holding; not marked down. Staged as ED72 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), read again at the logs on 5 Dec.
- Graded 5 Dec: Q2, point 3 (out of date for dense views): 'scaled by clock, that is about 38 to 41 ms at 1,200 MHz, about 20 fps [inferred]'. At 1,200 MHz the dense village view measured 48.5 ms of GPU but ran 11.2 fps, as the recording (88.8 ms a frame) sets the frame (research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log line 12958; staged GRD4, which fails C11.6). The GPU-time scaling stands; the frame rate drawn from it does not. The answer names this (staged GRD4).
- Graded 5 Dec: Q4, point 4 (detail out of date): the prewarm list held 3,469 keys on 1 Dec; on 3 Dec it held 3,476 keys plus 195 long compiles (research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log lines 358-359). The answer gives no count; not marked down.
- Graded 5 Dec: Q5, point 3 (contradicted by the log): 'CPU and GPU take turns instead of overlapping ... frame time is about GPU time plus 32 ms of encoder time (80.5 = 48.5 + 32)', from audit/2026-12-04-grading/01-gpu-stack.md line 72. The frame follows the longer of the recording and the GPU, not their sum: up to frame 36,900 frame time p50 80.50 ms against a recording of 81.22 ms a frame and GPU 48.51 (research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log lines 12969, 12976), the replay worker busy 81.9 ms a frame, never idle, the game never waiting for it (line 12985); in the same view earlier, frame p50 54.97 and 56.89 ms against recordings of 55.09 and 59.02 and GPU 52.55 and 51.87 (lines 10773/10780, 10863/10870), where a sum would be over 100 ms; in run A frame p50 76.90-84.23 against recordings of 78.26-82.62 and GPU 74.72-81.47 (research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log lines 14435-14723). Long frame 36840's 136.3 ms equals its recording (137.7 ms), the GPU's 48.9 ms inside an 84.5 ms span (line 12957). 80.5 = 48.5 + 32 is a coincidence; the point's long-frame figures stand. Graded against the overlap, which the answer has.
- Graded 5 Dec: Q5, points 2 and 6 (incomplete): the per-call cost the key gives as the driver's (about 18.6 us) is not fixed in this view. Lines 10746-10816 of the run E log (frames 30,103-30,463; status 2; CPU caps 2,745 / 2,841 MHz; 3,078-3,090 draws, 908 render passes, 20,434 encoder calls) read 17.6-18.2 fps with 21.9-22.6 ms for 1,820-1,825 pass calls (about 12 us), the encoder 40.6-42.2 ms on a core and recordings of 54.8-56.8 ms; in lines 10931-11796 the same calls took 30.6-36.7 ms (about 17-20 us) and the view ran 11.4-13.3 fps under higher caps (2,918 / 3,283 up to 3,532 / 4,473), and a denser view at line 1354 (3,724 draws) read about 17 us with both clusters at their top clocks. So point 6's 'no higher clock helps' stands (the faster window had the lower caps), but what raised the cost per call is not identified. Not marked down.
- Graded 8 Dec: Q1, point 2: 'Every GTA V pass is therefore drawn directly' is too strong: under prefer_sysmem nearly every pass renders direct, but single-prim mode or a fragment density map (and MSRTSS on Mesa main from 1 Jul 2026) force GMEM (chain L12.50, from D12.220; expert/mesa/07-turnip-tiled-rendering.md section 4). The answer states it this way; graded against 'nearly every'.
- Graded 8 Dec: Q3, point 1: '512.800.39 ... lacks residency' is wrong: the 1 Dec log line 141 reads 'sparse: binding 1, residency buffer 1 image2D 1 image3D 0 aliased 0' (research/12-fold7-heat-fix/logs/2026-12-01-*-fold7-oot-banana-f7.log line 141; chain D15.8): the driver has sparse binding and buffer and 2D-image residency, and lacks sparse aliasing and 3D sparse images. The answer has it right; not marked down.
- Graded 8 Dec: Q5, point 5: the build 3 analysis's own step 14 still reads 'On the Odin 3 that was +12-24 % fps' (banana/research/2026-12-02-build3/README.md line 691), though the same file's 3 Dec correction (lines 11 and 617) makes the like-for-like cost about 10 % at every 4th report; the key's point 5 uses the corrected pair and stands. Chain D6.33 copies the uncorrected range (fix staged above).
- Graded 8 Dec: Q5, point 5's forecast '18-20 fps' (audit/2026-12-04-grading/01-gpu-stack.md line 146) and the chain's 17.0-18.6 fps (L20.22, O20.14) are both [inferred] arithmetic; the answer's 17.0-18.6, 'not 20', meets the point.

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q1, point 5.** The LRZ A/B's arm is a Banners-AIO dated 24 Nov or later (or R3), not T30 or Rutabaga. GameNative adds nolrz only to driver names with "gen8"; T30 and Rutabaga most likely keep LRZ on but, by date, lack Mesa's 4 Nov A8XX LRZ fix, as V30 and V38 do, so only AIO or R3 can test LRZ, with nolrz typed by hand on one side. Sources: chain L12.10; research/STATE.md, open item 3; audit/2026-12-04-grading/01-gpu-stack.md, item 4 of its section on the exam.
- **Q2, points 3 and 4 (found after the second sitting, 5 Dec).** The log holds no check that GPU time follows the clock, so point 4's 'self-check' is none. Its 11 heavy windows read 210–305 ms where the line says 160 MHz and 209–346 ms where it says 222, sorting by view (about 2,400 draws against 2,700–3,100), not by clock; point 3's 285–305 and 209–211 ms are 7 of them. Scaled to 1,200 MHz the 11 give 28–64 ms (16–36 fps), or 38–47 ms if the clock reading lags one window: '38 to 41 ms, about 20 fps' is a lead. Point 4's bandwidth argument stands as one reason the scaling may err. Sources: research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md, error-bars-25 and -26; research/13-measurement-gaps/MERGE.md, section 3, item 1; the 23:30 log (research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), lines 1297–1590; staged EL34.
- **Q2, point 4.** Where clock scaling has been measured, linear scaling understated the full-clock time. Run A's porch view at a 734 MHz cap took 76.0 ms of GPU a frame, which scales to 46.5 ms at 1,200 MHz; run E measured 48.5 ms at 1,200 MHz in the same view at status 0 [F7], about 4 % more, as a part that does not follow the clock predicts [inferred]. The span from 160 or 222 MHz, with its slower memory vote, is still unmeasured, so the direction there is open. An answer that gives "may overstate" from the memory votes alone misses the measured direction; one that names both effects, or the 4 Dec measurement, meets the point. Sources: staged RD22, RD32 and RL5; audit/2026-12-04-grading/01-gpu-stack.md, item 5 of its section on the exam; `chain verify` V2.

## Marked 5 December 2026 on the second line of work (merged 6 Dec)

These notes were written on the other line of work before the merge and cite its links 45 (numbered 20 then), 21 and 22; where they and the marks above say the same, both stand.

- Q2 (out of date since 5 Dec). Must-have 5: only `gpuclk` is refused over adb. `clock_mhz`, `max_clock_mhz`, `gpu_busy_percentage`, `temp`, `thermal_pwrlevel` and `gpu_clock_stats` all read, and the GPU revision is `Adreno830v2` (chain D45.11, C45.3).

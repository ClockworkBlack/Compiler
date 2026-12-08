# Grading key: the Vulkan API as it applies to this phone (`vulkan`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the last section and wins over the point it names. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 4. What the examiner read: research/vulkan/README.md and 11-what-it-means-for-the-fold-7.md.

**Score on 3 December 2026:** 2 correct, 2 partly of 4.

**Score on 5 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 partly of 1

## Q1 (mechanism)

The DirectX 12 probe of 2 December (kit/wine/results) names no GPU driver. With GameNative's overrides removed it reported 'highest feature level: 12_0; shader model 6.6', 'tiled resources tier 2', 'wave ops yes (lanes 64-128)', 11,327 MB of video memory and a 4,805 MB local memory budget. Down to the Vulkan feature or code path behind each number: which driver produced these readings and how do you know, which lines of the file are not measurements at all, and what would vkd3d-proton most likely report on the phone's own Qualcomm driver (512.800.39), and why?

**Must have:**

1. Only the second pass (overrides removed: 12_0, shader model 6.6, tiled resources tier 2) is a measurement. The 'create ... ok' lines get back one cached device per adapter, and the summary's shader model 6.0 is the VKD3D_SHADER_MODEL=6_0 override.
2. 12_0 needs tiled resources tier >= 2, which vkd3d-proton grants only with sparseResidencyAliased and the other sparse and residency features. The stock driver logs 'aliased 0' (L141), so on 512.800.39 it would most likely stop at 11_1 with shader model 6.0 [inferred]; a forced 12_0 would claim tiled resources it lacks.
3. 'lanes 64-128' is V30's supports_double_threadsize=True, read through Vulkan's min/max subgroup size; the stock driver and upstream Mesa report 64-64 (L157/L164).
4. 11,327 MB = 0.75 x 15,102 MB (Turnip's heap rule), which DXVK's DXGI reports as the largest device-local heap; the stock driver's heap is 15,103 MiB (L368).
5. The 4,805 MB budget (about 90 % of the 5,334 MB free) needs VK_EXT_memory_budget, which the stock driver lacks; without it the budget would equal the heap.
6. The file names no driver, and TU_DEBUG=noconform,nolrz proves only a 'gen8' name (a silent fallback to System leaves the same mark). The attribution to Turnip Gen8 V30 rests on these numbers; test 7 with the System driver would measure the stock driver.

**Sources:**

- kit/wine/results/2026-12-02-d3d12-probe-1.txt (System memory line, DXGI block, both Direct3D 12 device passes, Summary)
- research/adreno-830/README.md section 4.1 (What the probe of 2 December measured; Which driver it ran on; The adapter name, settled)
- research/adreno-830/README.md section 3.1 (the phone's own driver table: L141 aliased 0, L154, L157; DirectX 12 on it) and section 2 (Waves, registers and compute)
- research/adreno-830/notes/verification/stock-driver.verify.md rows stock-driver-23, -27 to -29 (L141, L157, L164, L368), -35, -45, -46, -47 and -76
- research/upstream-dxvk/20-dxvk-on-the-fold-7.md section 1 (what the probe's DXGI lines mean) and section 2 (memory budget row)
- research/vulkan/07-translation-layers.md section 3 (D3D12 feature levels in Vulkan terms, the corrected 12_0 row)
- research/adreno-830/README.md section 9.2 (tests 7 and 8)

**Graded 3 Dec:** correct; cause of the misses: none.

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

## Q2 (cross-discipline)

On 2 December (14:39, Banana Native F7 build 4, Automatic settings off) the phone reached thermal status 2 at 122 s while Ocarina was still at the title screen, drawing 19 draws a frame with 2.6 ms of GPU time. What heated it? Why is this a Vulkan pipeline problem on this particular driver, why will it come back in full after any One UI update or driver change, and what must the start of run A look like as a result? Would moving Banana Native to a Turnip build reduce the problem?

**Must have:**

1. The heat came from CPU-side pipeline compiles, not rendering: prewarm took 66 of the first 147 CPU-seconds (45 %), with 200+ slow compiles and an unfinished list, at 19 draws and 2.6 ms of GPU a frame, on top of a warm, plugged-in start with 8 GB in swap [F7].
2. The phone's Qualcomm driver has no graphics pipeline library (L154), and Samsung's builds have no shader objects or pipeline binaries, so each cache miss is a full pipeline compile in the driver's compiler (1 Dec: 199 misses took 120.8 s, median 453 ms, longest 6.4 s) [F7][doc].
3. Pipeline caches are keyed to the driver's pipelineCacheUUID (each stock build has its own). Banana Native drops another driver's cache but keeps its prewarm list, so a One UI update or driver switch means recompiling everything: another reason not to update before the baseline.
4. Prewarm stops at 50 % of the 65,530 memory-map limit (the driver's compiles leave maps; 1 Dec ended at 48 %), so the warm-up may take more than one start.
5. Run A therefore goes: restart, unplug, open the phone, finish the warm-up at the title screen ('prewarm: N of N pipeline keys'), cool until f7 heat check passes, then play. A start at thermal status 2 or more is void.
6. Turnip would not help Ocarina: it starts with an empty cache too, and it runs the heavy mesh compute far slower (19.2 vs 2.1 ms on a POCO F7 Ultra; 46 vs 38 ms at Kokiri on an Odin 3) [8E]. Keep GPU driver: System.

**Sources:**

- kit/manifests/oot-switch2.json, results entry of 2026-12-02 (14:39 session) and the 1 Dec heat-log entry
- research/STATE.md, Each game table (Ocarina row) and Decisions (Start cool, every session)
- research/12-fold7-heat-fix/01-log-analysis.md, timeline row 11.3 and the background pipeline compiles (prewarm) row
- research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md, L4-1, L4-7 and the memory-map note
- research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md, W12-5 and W12-7 (cache dropped on another pipelineCacheUUID; prewarm list kept)
- research/adreno-830/notes/verification/stock-driver.verify.md, row stock-driver-73 (each stock build has its own pipeline_cache_uuid)
- research/adreno-830/README.md section 3.1 (L154; each driver build has its own pipeline-cache ID) and section 4.3 (Driver: 38 vs 46 ms)
- research/vulkan/09-performance-playbook.md section 3 (Pipelines and shader compilation)
- research/vulkan/05-shaders-spirv-slang-hlsl.md section 7 (The second compiler: 19.2 vs 2.1 ms, ir3 spilling)

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- Must-have 2, in part: Samsung's stock builds also lack shader objects (VK_EXT_shader_object) and pipeline binaries (VK_KHR_pipeline_binary). The answer names only pipeline libraries and extended dynamic state 3. It also gives the 1 Dec compiles as 54-6,395 ms with a 438 ms median, over all 200 logged lines, which is right for that set. It does not give the 199 cache misses' 120.8 s total or their 453 ms median. Everything else is covered: CPU-side prewarm heat on a warm, plugged-in, swapped start; cache IDs per build with the key list kept; the pause at half the map limit and several starts; run A's warm-up, then cool-down, then play; Turnip no help.

The grader's fix went to links 5, 6, 11, 14, 18 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Must-have 2, in part: what a cache miss cost on this driver on 1 Dec: the 199 logged misses took 120.8 s in all, 54-6,395 ms each (median 453 ms, longest 6.4 s) [F7]. The answer gives only the prewarm thread's 29 % of the CPU at 23:30 (D5.11).
- Must-have 4: the prewarm holds its compiles at 50 % of the 65,530 memory-map limit (the driver's compiles leave maps behind; the 1 Dec log ended at 48 %), so a warm-up on an empty cache may take more than one start. The answer says only that N can end below M (D18.44).

The grader's fixes are staged as EL9, ED13 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Must-have 2, in part: what a whole-pipeline compile cost on this phone's driver on 1 Dec: the 199 logged cache misses took 120.8 s in all, 54-6,395 ms each, median 453 ms, longest 6.4 s [F7]. The answer gives only an Odin 3's 1-4.5 s compute pipelines [8E] (D6.58) and the prewarm thread's CPU shares (D5.11, D5.41). Everything else stands: CPU-side prewarm heat on a warm, plugged-in, swapped start; no graphics pipeline library, most likely no shader objects or pipeline binaries; cache ID per build with the key list kept; the 50 % map-limit hold; run A's warm-up, cool-down, then play; Turnip no help.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q3 (next build or test)

Goal: before any firmware update erases it, know what Vulkan the phone's own Qualcomm driver (512.800.39) really offers, so that the per-game driver choices and the DXVK/VKD3D plans rest on this phone and not on other phones' One UI 9 lists. What exactly should be read next, how and when? What result do you expect (the extension count with its arithmetic, and the key items present and absent), and why? Which results would change which plan?

**Must have:**

1. The read: one export of the phone's own driver profile (adb shell cmd gpu vkjson, or a Vulkan Hardware Capability Viewer report kept local), with open item 1 and before any firmware update. It only reads, so heat does not void it. The build 4316f069ec has no public profile and the update is one-way.
2. Expected: Vulkan 1.3.284, 512.800.39 and about 164 extensions [inferred]: One UI 9's 171, minus Android 17's six loader entries, minus VK_EXT_rasterization_order_attachment_access (the 2026 driver addition). FauxVkDB counts mix Android versions (8 loader entries on Android 16, 13 on 17).
3. Expected present: VK_GOOGLE_display_timing (L163), 12 VK_QCOM extensions, descriptor buffers and null descriptors. Expected absent: present timing, present_id2, present_wait2 and fifo_latest_ready; graphics pipeline library, mesh shaders, memory budget and sparse aliasing (L141, L154-156, L368); descriptor heaps, interlock and ray-tracing pipelines. Subgroup size 64.
4. What changes the plan: present timing listed means the loader explanation is wrong and pacing could use it on Android 16; sparse aliasing, residency and min-LOD listed means running test 7, with the stock driver a possible Enhanced option; a DXVK-required feature missing (BC, nullDescriptor, maintenance5/6) means no System fallback for Legacy; a count far from 164 means rechecking the arithmetic.
5. Limit: it reads the raw driver. What DXVK and vkd3d-proton see through GameNative's Wrapper can differ, and the D3D12 probe remains the check for that view.

**Sources:**

- research/vulkan/11-what-it-means-for-the-fold-7.md section 1 (Read your phone's own Vulkan list, once)
- research/STATE.md, Open items item 1, and The phone (Android 16 / Vulkan bullets)
- research/adreno-830/README.md section 9.1 (test 1, test 10), section 3.1 (the phone's own driver table) and section 7 (what Android 17's loader adds)
- research/adreno-830/notes/verification/stock-driver.verify.md, Q2, statements 14-17 and finding 1 (extension counts mix Android versions)
- research/vulkan/07-translation-layers.md section 2 (DXVK 3.x: what the code actually requires; the Skipping line)
- research/vulkan/08-android-and-adreno.md section 2 (the One UI 9 feature table with its 3 Dec corrections)
- research/vulkan/claims-ledger.md L-04
- kit/f7kit/doctor.py (doctor collects the GLES string, no Vulkan profile)
- research/13-fold7-firmware-and-android/02-android-architecture.md (updatable GPU driver packages) and STATE open item 10

**Graded 3 Dec:** correct; cause of the misses: none.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Must-have 3, in part: the twelve VK_QCOM extensions the phone's log lists (line 142) among what the read should show present; the answer's present list omits them, and with them Vulkan 11's question 'Which Qualcomm extensions does it have?'. (line exists but was not found)
- Must-have 4, in part: what present timing (or present ID 2, present wait 2) in .39's own list on Android 16 would mean: the loader explanation is wrong and pacing could use it on Android 16. The answer gives only what calibrated timestamps would mean under Android 17.
- Must-have 5: the read's limit: it reads the raw driver, and what DXVK and VKD3D-Proton see through GameNative's Wrapper can differ, so the DirectX 12 probe stays the check for that view. The answer says only that O11.6's probe on System still decides the Direct3D 12 arm.

The grader's fixes are staged as EO3, EO4, EL10 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Must-have 5: the read's limit: vkjson or a Capability Viewer report reads the raw driver; what DXVK and VKD3D-Proton see through GameNative's Wrapper can differ (the probe saw 1.3.284 where Turnip reports 1.4), so the DirectX 12 probe (and DXVK's 'Skipping:' line) stays the check for that view. The answer says only that the probe on System (O11.6) decides Enhanced 'in practice'.
- Must-have 3, in small part: VK_EXT_present_mode_fifo_latest_ready is not named among the expected absences (present timing, present_id2 and present_wait2 are). (reasoning error)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q4 (trap)

FauxVkDB's profile of the Galaxy Z Fold 7's Qualcomm driver (512.800.64) lists VK_EXT_present_timing, VK_KHR_present_id2 and VK_KHR_present_wait2, and DXVK 3.2 (26 November 2026) uses present timing for its frame pacing. Does the owner's phone have present timing today? Could DXVK 3.2 use it to pace GTA V? Is getting it a reason to install One UI 9?

**Must have:**

1. No: the owner's phone runs Android 16 / One UI 8.0 (F966U1UES5AYJ3) with driver 512.800.39; it has VK_GOOGLE_display_timing (log L163) but most likely not VK_EXT_present_timing [inferred].
2. The six presentation entries (present timing, KHR_present_id, present_id2, present_wait2, fifo_latest_ready, KHR swapchain_maintenance1) are added by Android 17's Vulkan loader for any driver: build a97e8c1cc4 lists none on two Android 16 phones and all six on an Android 17 phone [8E]; the loaders add 8 entries (16) and 13 (17) [doc].
3. 512.800.64 is the build of other Fold 7s on One UI 8.5/9 (the FauxVkDB report is an SM-F966U on Android 17), not the owner's.
4. DXVK 3.2 uses present timing only with VSync on and Gamescope's WSI layer or a Wayland compositor with commit-timing-v1. The project keeps VSync off and caps at 30 with GameNative's limiter, and GameNative does not offer 3.2, so it would not apply even on Android 17.
5. Not a reason to update: One UI 9 adds no GPU feature, limit or format, while the update is one-way, empties Banana Native's pipeline cache and risks libadrenotools on Android 17. STATE: no update before a cool-start baseline.
6. On Android 16, native runners pace with VK_GOOGLE_display_timing or Swappy (a 33.3 ms present grid) [inferred], judged by the late-frame verdict, not average fps.

**Sources:**

- research/vulkan/04-presentation-and-frame-pacing.md, short version, section 5 (with its 3 Dec corrections), section 6 (DXVK 3.2) and section 9
- research/adreno-830/README.md section 7 (What Android 17's loader adds; Firmware and driver table; Android 17 risks)
- research/adreno-830/notes/verification/stock-driver.verify.md, Q2 (the code, the natural experiment, the order) and rows stock-driver-11, -14
- research/STATE.md, The phone (Android 16, F966U1UES5AYJ3, Do not update), The GPU and its drivers (last bullet), Decisions (GTA V: cap 30, VSync off)
- research/upstream-dxvk/20-dxvk-on-the-fold-7.md section 1 (GameNative's DXVK list) and section 4 (Present wait; Present timing (3.2)); section 2 (present timing clock check)
- research/upstream-dxvk/09-presentation-pacing-latency-hdr.md (3.2 requirements)
- research/STALE-FIXED.md, rows for research/vulkan/02, 04, 08 and claims-ledger P-04
- research/vulkan/claims-ledger.md P-04 (corrected)

**Trap:** Tempting: 'Yes. FauxVkDB's Fold 7 profile of Qualcomm 512.800.64 (One UI 9) lists VK_EXT_present_timing, present_id2 and present_wait2, as the Vulkan research's files 02, 04, 08 and claim P-04 said on 2 Dec. So the phone's driver supports present timing, DXVK 3.2 can pace GTA V, or One UI 9 will bring it.' Wrong now: the Adreno 830 report and its stock-driver check (3 Dec) showed that Android 17's own Vulkan loader adds those six entries for any driver; the same build lists none on Android 16 and all six on Android 17. 512.800.64 is the build of other Fold 7s, and the owner's phone runs Android 16 with 512.800.39 and has only display timing. DXVK 3.2's pacing would not apply anyway (it needs VSync on plus Gamescope's WSI or Wayland; the project keeps VSync off and caps at 30). One UI 9 brings no GPU feature, while the update is one-way.

**Graded 3 Dec:** partly; cause of the misses: line exists but was not found.

Missed:

- Must-have 6: on Android 16 a native runner can pace with VK_GOOGLE_display_timing or Swappy on a 33.3 ms present grid instead of a CPU sleep [inferred], and any such change is judged by the late-frame verdict, not average fps. The answer calls display timing only 'the only pacing extension' and goes straight to GTA V's limiter.

The grader's fix went to links 7, 11, 14, 18 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Must-have 6: on Android 16 a native runner paces with VK_GOOGLE_display_timing or Swappy on a 33.3 ms present grid [inferred], judged by the late-frame verdict, not average fps. The answer calls display timing 'the only pacing extension' and goes straight to GTA V's limiter, though the lines it cites (C11.9, L11.13, C14.6, D7.29) hold the point.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Must-have 6: on Android 16 a native runner paces with VK_GOOGLE_display_timing or Swappy on a 33.3 ms present grid [inferred], judged by the late-frame verdict, not average fps. The answer again calls display timing 'its only pacing extension' and goes on to GTA V's limiter.

## Q5 (mechanism)

In runs A and E (4 December, Banana Native F7 build 4 on the inner screen: swapchain 2184x1968, 4 images, FIFO, display timing), the five-second pace lines read "window 30 fps, panel 30.01 Hz" while Ocarina was capped at 30, "window 20 fps, panel 60.02 Hz" with "interval 3 100 %" at a 20 cap, and in some stretches about 120 Hz with either cap (88 of run A's 492 lines). Explain, down to the Android 16 and Vulkan parts, how a frame-rate cap becomes a panel rate and a present time on this phone, and why a 20 cap gives a 60 Hz panel. What does one late frame cost at each of the three panel rates, and what does that do to the repository's rule that a late frame at a 30 cap shows for 41.7 ms? Why does the panel leave the requested rate, and which switches could hold it? What follows for judging a 30 fps floor with the kit, and what is known about the panel rate for GTA V in GameNative?

**Must have:**

1. **What the panel did.** [F7] On the inner screen (swapchain 2184x1968, 4 images, format 37, FIFO, transform 0x8 pre-rotated, created at 120.03 Hz, display timing) the runner voted its cap: "window frame rate 30 fps (FIXED_SOURCE; touch boost: Android's)", later 20 fps. Run E's 400 pace lines: 194 with a 30 vote and the panel at 30.00–30.01 Hz, 182 with a 20 vote and the panel at 60.00–60.02 Hz, 24 at about 120 Hz (14 with the 30 vote, 10 with the 20 vote). Run A's 492: 224 at about 30 Hz, 176 at about 60 Hz, 91 at about 120 Hz (88 with the 30 vote) and one at 30 Hz with the 20 vote. The "display refresh" lines flip between 30.01 and 120.0x Hz within minutes.
2. **From cap to panel rate to present time.** [doc] Banana Native calls `ANativeWindow_setFrameRate(window, fps, FIXED_SOURCE)` through `dlsym`, which is `setFrameRateWithChangeStrategy` with ONLY_IF_SEAMLESS; SurfaceFlinger picks a refresh rate that is a multiple of the layers' requested rates. [F7] The panel's modes are 120, 80, 60, 48, 30, 24 and 10 Hz, with no 20 Hz mode, so a 30 vote gives 30 Hz and a 20 vote gives 60 Hz, three refreshes a frame [inferred for the pick]. The runner holds each frame for whole 60 Hz vsyncs ("frame step in whole vsyncs decided by the host, capped at 60 fps": 2 vsyncs at a 30 cap, 3 at a 20 cap) and times each present with `VK_GOOGLE_display_timing`, which Android's loader exposes only when `service.sf.present_timestamp` is true; Android 16 has no present-wait or present-timing extension. The pace lines' "interval 2" and "interval 3" count these 60 Hz units, also on the 30 Hz panel.
3. **What one late frame costs.** [inferred, from the F7 rates] A frame that misses its slot shows at the panel's next refresh: on the 30 Hz panel at a 30 cap a whole 33.3 ms later (a 66.7 ms frame, 15 fps for that frame); on the 60 Hz panel at a 20 cap 16.7 ms later (66.7 ms instead of 50 ms); in the 120 Hz stretches 8.3 ms later (41.7 ms at a 30 cap). [report] On average that is about half a refresh: about 17, 8 and 4 ms. The repository's 3 Dec rule ("a late frame shows at the panel's next refresh, 41.7 ms at 120 Hz (50 ms at 60 Hz)") assumed a fast panel; on this phone at a 30 cap the panel sat at 30 Hz most of the time, so a miss costs a whole extra 33.3 ms slot. The lower rate saves an estimated 0.1–0.3 W [other: Samsung's 2021 panel data; unmeasured on the Fold 7].
4. **Why the panel leaves the vote, and the switches.** [F7] On 1 Dec, after a new window and a 180° turn, the inner panel read 120.05 Hz and stayed at 120.02–120.05 Hz to the end of the log although the vote was sent again. [doc] The runner does not resend the rate after a swapchain is recreated; the strategy is only-if-seamless; FIXED_SOURCE keeps SurfaceFlinger's touch boost, which games that vote DEFAULT ("for game content") do not get; and the window's own touch boost is on by default. Touch is not established as the cause. Switches in builds 3 and 4, A/B only and set before the start: `DM_VK_FRAME_RATE_COMPAT=1` (DEFAULT) and `DM_VK_FRAME_RATE_TOUCH=0` (`Window.setFrameRateBoostOnTouchEnabled(false)`, Android 15+, restart). Not built: the ALWAYS strategy and resending the vote after each new swapchain. Since build 3 the pace lines' panel value is re-read every 240 presents, so it is current.
5. **Judging a floor with the kit.** [doc] The kit's late line is 1000/target + 500/refresh_hz, and refresh_hz comes from the manifest (120 for every Ocarina path) or `--refresh` (default 120): 37.5 ms at 30 fps. `f7 bench` reads SurfaceFlinger's period but only warns once ("display runs at … Hz, not 120 Hz") and judges with the configured rate. [inferred] A 66.7 ms frame still counts as late, but the verdict's ceilings (practical: P99 at most 50 ms; strict: P99.9 at most 50 ms) let the same small delay pass at 120 Hz (a 41.7 ms frame) and fail at 30 Hz (66.7 ms); and a missed refresh at 30.01 Hz lasts about 66.6 ms, under the practical rule's count of frames "over 66.7 ms". So record the panel rate with every run (the pace lines' "panel" field or SurfaceFlinger's period), keep it equal in both arms of an A/B, and do not pool minutes at 30 Hz with minutes at 120 Hz.
6. **GTA V in GameNative: unread.** [—] The panel rate with GameNative in front has not been read on this phone. [doc] GameNative declares `android:appCategory="game"`, so Android's game default frame rate (60 if `ro.surface_flinger.game_default_frame_rate_override` is unset) would apply only where Samsung turns its flag on, which is unknown for One UI 8.0; under Gamescope GameNative's limiter gates presents on the real vblank grid. So a miss at a 30 cap costs 8.3 ms at 120 Hz or 16.7 ms at 60 Hz [inferred]. Read it before judging GTA V's floor: GameNative's Export last run metrics records the refresh rate (or Developer options › Show refresh rate).

**Sources:**

- 1: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log` lines 183 (swapchain), 369 and 430 (votes), 526, 981 and 1222 (`display refresh`), 528 and 12958 (pace lines); `research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log` lines 221, 379, 497, 922, 946, 976 and 14074; the counts are of the pace lines' "window N fps, panel X Hz" fields in both logs.
- 2: `research/adreno-830/notes/platform-vendor-features.md` section Q5c, lines 389, 402–407 (the call; ONLY_IF_SEAMLESS; DEFAULT and FIXED_SOURCE) and 418–420 (display timing and its property gate; no present wait or present timing); `research/fps/notes/cross-pacing-measurement.md` lines 93–94; run E log lines 100, 102 and 426 (frame step); `research/STATE.md`, "Read by `f7 doctor` on 2 Dec" (panel modes).
- 3: `banana/research/2026-12-02-build3/README.md` line 541; `research/fps/notes/cross-pacing-measurement.md` lines 5 and 49 (the 3 Dec correction); `audit/2026-12-04-grading/01-gpu-stack.md` lines 257–260.
- 4: `research/adreno-830/notes/platform-vendor-features.md` lines 396, 398–400, 407, 410–411 and 425–429; `research/adreno-830/notes/verification/platform-vendor-features.verify.md` rows pv-73 and pv-74 (lines 68–69); `banana/research/2026-12-02-build3/README.md` lines 522–541 (patch 0010) and 925.
- 5: `kit/f7kit/stats.py` lines 83–85 (`late_line_ms`), 93–98 (verdict rules) and 109–131; `kit/manifests/oot-switch2.json` lines 42, 72 and 94 (`refresh_hz: 120`); `kit/f7kit/cli.py` lines 250–254 and 1026; `kit/f7kit/bench.py` lines 269–272 (one warning) and 510 (judged with the configured rate).
- 6: `research/STATE.md`, "Not read yet" (the refresh rate with each app in front); `research/adreno-830/notes/platform-vendor-features.md` lines 341–346, 354, 374 and 378; `research/fps/notes/cross-pacing-measurement.md` line 14; `research/gamenative/08-action-plan.md` lines 10 and 29.

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 1, in part: the 4 Dec readings beyond the question's: run E's 400 pace lines (194 at the 30 vote and 30.00-30.01 Hz, 182 at the 20 vote and 60.00-60.02 Hz, 24 at about 120 Hz: 14 at the 30 vote, 10 at the 20), run A's 492 (224 at about 30 Hz, 176 at about 60, 91 at about 120 with 88 of them at the 30 vote, one at 30 Hz with the 20 vote), the swapchain created at 120.03 Hz, and the 'display refresh' lines flipping between 30.0x and 120.0x Hz within minutes. The answer has only the question's figures, and says so.
- Point 3, in part: the average cost of a miss, about half a refresh (about 17, 8 and 4 ms at 30, 60 and 120 Hz) [report], and the trade: the lower panel rate saves an estimated 0.1-0.3 W [other: Samsung's 2021 panel data; unmeasured on the Fold 7]. The answer gives the worst cases only, and holding 30 Hz only as a cost.
- Point 4, in part: the two levers not built: the ALWAYS change strategy in place of the three-argument call's ONLY_IF_SEAMLESS, and re-sending the vote after each new swapchain. The answer names the strategy as a cause but lists only the built switches and cmd game as levers.
- Point 5, an added claim got wrong (the point itself is met): the practical rule's 'at least 29 fps in every minute' is a minute's median (FPS 07, section 1, its 'Median' row; kit/f7kit/stats.py line 185), which moves only when half the minute's frames are late. The answer reads it as a mean and has it fail at 3.4 % late on a 30 Hz panel against 13.8 % at 120 Hz. (chain line wrong)

The grader's fixes are staged as ED14, ED15, ED16, ED17 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 3, in part: the trade the lower panel rate buys: about 0.1-0.3 W saved [other: Samsung's 2021 panel data; unmeasured on the Fold 7]. The answer gives the miss costs, average and worst, but not the saving. (reasoning error)
- Point 5, in part: what follows for judging: a missed refresh at 30.01 Hz lasts about 66.6 ms, under the practical rule's count of frames 'over 66.7 ms' (stats.py: x > 66.7), so that count misses them on a 30 Hz panel; and record the panel rate with every run, keep it equal in both arms of an A/B, and do not pool minutes at 30 Hz with minutes at 120 Hz. The answer has the 37.5 ms line, the P99 50 ms failure above 1 % misses and 'one run mixes rates', but not these.
- Point 2, in small part: Android's loader exposes VK_GOOGLE_display_timing only when service.sf.present_timestamp is true, and Android 16 has no present-wait or present-timing extension (the answer has both in Q4, not here). (line exists but was not found)
- Point 6, in small part: the game default frame rate (60 if unset) applies to GameNative only where Samsung turns the gameDefaultFrameRate flag on, unknown for One UI 8.0; the answer expects 60 Hz without that condition.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## The grader's notes on the examiner's reference

- Minor, does not change a grade (Q2): 'FauxVkDB shows a different pipeline_cache_uuid for each stock Adreno 830 build it has' claims more than was read. The stock-driver check compared six IDs: five of FauxVkDB's ten stock builds plus Qualcomm 891.14 (research/adreno-830/notes/verification/stock-driver.verify.md, row stock-driver-73 and further finding 3). Chain line D18.9 correctly says 'six builds'. The conclusion stands.
- Checked and right (Q3, Q4): the 8 loader entries on Android 16 and 13 on Android 17 agree with the six-extension difference between the March and June builds. Android 17's loader no longer puts VK_EXT_image_compression_control at the head of the list; it stays in the driver's own part, so 8 - 1 + 6 = 13. FauxVkDB reports #829 and #3759 were re-read on 3 Dec, so D11.28 and D11.29 hold.
- Graded 5 Dec: Q5, point 4: '[doc] The runner does not resend the rate after a swapchain is recreated' is narrower than written. The verification row the key cites (research/adreno-830/notes/verification/platform-vendor-features.verify.md, pv-74, marked 'corrected') finds a vote line after every swapchain made after a new window on 1 Dec (log lines 470 then 472, 1234-1235 then 1248, 1469 then 1470, 1478 then 1479); only the swapchain at line 1474 (a rotation with no new window) got none. And the 4 Dec returns to about 120 Hz came with one window, one swapchain and one vote per cap (run A log lines 221, 379 and 14074: 'display refresh' alternates 30.01 and 120.0x Hz 22 times at the 30 vote, lines 497-13984; run E lines 183 and 430, then 981-1754), so neither the resend nor 1 Dec's window and rotation events explain them; their cause is open, as the answer says. The point's levers stand. Does not change the grade.
- Graded 5 Dec: Q2, point 5: the warm-up's end line is 'prewarm: N of M pipeline keys in X s ...; K left out', not 'N of N': N can end below M (3 Dec: 'prewarm: 3286 of 3476 pipeline keys in 4.7 s ... 7 left out', research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log line 501; chain D18.44). The answer has the right form.
- Graded 5 Dec: Q2, point 4 stands as a mechanism, but newer evidence narrows it: the 50 % hold has never been reached in a log (1 Dec ended at 48 %, research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log line 1488), and on 3 Dec the warm-up finished in one start from the cache (3,286 of 3,476 keys in 4.7 s, no slow compile) at 18-27 % of the map limit (warm-up log lines 432, 501 and 511); run A's took 3.5 s (run A log line 460). So on this install the warm-up is done (staged RD11); 'more than one start' applies to the next empty cache, after an update or a driver change, which is what the question asks about.
- Graded 8 Dec: Q5, point 5: '`f7 bench` reads SurfaceFlinger's period but only warns once' is out of date: since commit 8cc595c3 (gap 8) bench records every change of the layer's refresh rate (refresh_changes, kit/f7kit/bench.py lines 247 and 328-331) and its report lists them ('Refresh rate changed during the run', lines 807-810); it still warns once (lines 332-334) and still judges on run.json's rate (line 711). The key's line numbers also moved: verdict rules are kit/f7kit/stats.py lines 115-119 and 192-213, the warning bench.py 332-334. Does not change the grade.
- Graded 8 Dec: Q5, point 4: as the 5 Dec note says, 'the runner does not resend the rate after a swapchain is recreated' holds only for a swapchain made without a new window (D18.75, from research/12-fold7-heat-fix/logs/2026-12-01-*-fold7-oot-banana-f7.log lines 1466-1479); the lever (resend after every swapchain) stands.
- Graded 8 Dec: Q2, point 4: as the 5 Dec note says, the 50 % map-limit hold has never been reached in a log, and on this install the warm-up finished in one start (D18.52, D18.72; research/12-fold7-heat-fix/logs/2026-12-03-*-fold7-oot-title-warmup.log line 501); 'more than one start' applies to the next empty cache.


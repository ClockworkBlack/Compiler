# Grading key: Turnip (Mesa) and custom GPU drivers on Android (`turnip`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 3. What the examiner read: research/turnip-adreno830/README.md and 06-test-plan.md.

**Score on 3 December 2026:** 1 correct, 3 partly of 4.

**Score on 5 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 4 partly of 4; fresh set 1 partly of 1

## Q1 (mechanism)

On 2 December the DirectX 12 probe ran in GTA V Enhanced's GameNative container on the default driver set-up. It reported 'wave ops yes (lanes 64-128)'. Upstream Mesa gives the Adreno 830 64-lane waves only, and Samsung's own Qualcomm driver on this phone reports 64 only. (a) Where does the 128 come from, down to the code path and the hardware feature it stands in for? (b) Why is it a correctness risk and not a speed gain? Give the numbers. (c) The probe file names no driver. How do we know these readings came from Turnip, and not from a silent fallback to the system driver? (d) How can the owner get 64-only waves without building a driver? What should the probe then read, and why is switching to Turnip Gen8 V38 not the cure?

**Must have:**

1. Source of the 128: GameNative's default is Wrapper plus Turnip Gen8 V30 (1 May 2026, Mesa 26.2.0-devel from the out-of-tree mesa-tu8 fork), whose A8xx table sets supports_double_threadsize = True. Upstream has had 128-lane waves off for all gen 8 since 20 Jan 2026 (64-64; the A8xx's dual-wave dispatch replaces THREAD128). The stock 512.800.39 reports 64-64 [F7, 1 Dec log].
2. Risk, with numbers: with 128-wide waves on, all 660 subgroup and reconvergence tests failed on an Adreno 830; with Mesa's value 629 of 660 passed; Qualcomm passed all; speed within ±1.5 % [report: Banners-Turnip]. VKD3D-Proton passes the range to games, so a shader model 6.6 game may request WaveSize(128) [inferred]. Untested in any game.
3. Provenance: TU_DEBUG=noconform,nolrz proves only a 'gen8' name, and a silent fallback to System leaves the same mark. Four readings exclude the stock driver [inferred]: lanes 64-128; unforced tiled tier 2 (the stock driver has no sparse aliasing); 11,327 MB, Turnip's three quarters of RAM, against the 15,103 MiB stock heap; and the 4,805 MB budget, which needs VK_EXT_memory_budget. 'Adreno (TM) 830 ()' is Turnip Gen8's own name format.
4. Fix without building: FD_DEV_FEATURES=supports_double_threadsize=0 in Edit container › Environment, spelled exactly (a misspelling makes the driver exit). Expect lanes 64-64 with 12_0 and shader model 6.6 kept, because VKD3D-Proton keeps 6.6 when min == max [inferred, untested]. If it still reads 64-128, the variable does not reach V30, and only a current-Mesa build (Banners-AIO, R3) gives 64.
5. V38 is not the cure: GameNative's plain V38 zip is built by a recipe that runs 128-wide waves (and 64 KiB shared memory) [doc, 3 Dec], so it should also read 64-128 [inferred].

**Sources:**

- research/adreno-830/README.md, section 2 'Waves, registers and compute' (V30 turns 128-wide waves on; wrong results on an Adreno 830; nothing is lost by going back to 64)
- research/adreno-830/README.md, section 4.1 (what the probe of 2 December measured; which driver it ran on; the adapter name, settled)
- research/adreno-830/README.md, section 9.2 test 8 (expected readings) and section 9.3 test 13 (3 Dec correction: V38's recipe)
- research/adreno-830/notes/verification/silicon-architecture.verify.md, statements 6–7, finding 2 and 'What a game sees' (WaveLaneCountMin/Max, WaveSize(128), the min == max quote)
- research/adreno-830/notes/stock-driver.md, row stock-driver-23 and notes 23–25 (log line 164: 'subgroups 64 (64-64)')
- research/turnip-adreno830/01-upstream-mesa.md, section 1 timeline (20 Jan 2026: double-wide waves off for gen 8) and the device table
- research/turnip-adreno830/06-test-plan.md, section 1 (wave ops row: 64-64 is Mesa's setting)
- kit/wine/results/2026-12-02-d3d12-probe-1.txt (TU_DEBUG, adapter, memory, budget and lanes lines)
- kit/wine/ENHANCED.md, step 2 item 5 (FD_DEV_FEATURES, exact spelling)
- research/STALE-FIXED.md, row on research/adreno-830/README.md section 9 test 13 (V38's Patchs2 recipe)

**Graded 3 Dec:** correct; cause of the misses: none.

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 1 in part, the hardware feature the 128 stands in for: V30's supports_double_threadsize = True turns back on THREAD128, the double-wave mode that upstream's A8xx entry replaces with dual-wave dispatch (a8xx_base: has_dual_wave_dispatch = True; Mesa's header: dual-wave dispatch 'replaces THREAD128 (supports_double_threadsize) on newer devices'). The answer names the double-threadsize mode and says upstream allows it only on A6xx/A7xx, but not that the A8xx has replaced it with dual-wave dispatch, which the question asks for directly.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q2 (cross-discipline)

The owner's Fold 7 runs One UI 8.0 (Android 16), and One UI 9 (Android 17) is available for it. Answer four things. (a) Which per-app driver paths in GameNative, Banana Native and Dolphin could Android 17's linker change break? By what mechanism, and on which builds? (b) Which builds carry a fix? (c) What is still unproven about those fixes? (d) Taking the GPU driver, the firmware and the heat-testing facts together, what do they say about updating the phone now?

**Must have:**

1. Mechanism, and that it depends on the base build: the liblinkernsbypass constructor in adrenotools faults (SIGILL at libdl.so+0x1058) when the call target sits on another 4 KB page and a wrong-address mprotect leaves BTI on. It was reproduced on QPR3 Beta 4 (Pixel); Google says 'not reproducible on Android 17 public builds yet' [vendor]; an S23+ on Samsung's Android 17 worked unpatched [report]. One UI 9 is on the first-release CP2A base, so the risk starts with One UI 9.5 or later [inferred].
2. GameNative: 1.4.1 (installed) runs the unpatched constructor at app start and in every game process. #2520 is in v1.4.2-prerelease and the F7 build's base, in no stable release; Vortek stays unpatched. Custom drivers on Android 17 are unverified. The fix cost no frames (about 13 fps in a menu [8E: AYN Odin 3]), but one new archive failed to load a driver [report], hence the 'Found no drivers' check (test 6).
3. Other apps: Banana Native's system-driver path never opens libnxadreno.so, so Ocarina is immune; its custom-driver path is exposed. Dolphin pins the 2024 libadrenotools, so its custom-driver slot is exposed. Upstream (liblinkernsbypass PR #6, libadrenotools PR #27) is unmerged.
4. No GPU reason to update: One UI 9's six presentation extensions come from Android 17's loader (proved by one Qualcomm build on Android 16 vs 17 phones [8E]); the driver stays Vulkan 1.3.284 with no new feature, limit or format.
5. Costs and the rule: the update is one-way (bootloader binary up to 14 against revision 5 [F7]); a new driver empties Banana Native's cache (3,469 keys plus 128 long compiles, 6,395 ms for one cold compile [F7]); record the driver first. STATE: no update before a cool-start baseline and a stable GameNative release with #2520 proven with custom drivers on an Adreno phone on Android 17.

**Sources:**

- research/fps/notes/cross-android17-platform.md, summary item 4; claims android17-platform-15 to -21 and -40; contradiction 1
- research/11-claude-fact-check-of-gemini-f7rk-unified.md, D2b–D2e (mprotect given a local variable's address)
- research/fps/06-memory-and-platform-stability.md, Android 17 section (owner not exposed today; S23+ report; exposure from a base later than CP2A) and its stale-statement row 'Android 17 broke custom drivers'
- research/13-wine-proton/02-open-questions-answered.md, question 4 (liblinkernsbypass PR #6 unmerged; wait for a stable GameNative release)
- research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md, section 2 (per-app loading, no root) and section 5 (Android 16 now, Android 17 later)
- research/adreno-830/README.md, section 7 (loader extensions, the natural experiment, firmware and driver table, Android 17 risks)
- research/adreno-830/README.md, section 9.1 test 1, section 9.2 test 6, test 10 (public profile)
- research/adreno-830/notes/emulator-ecosystem.md, finding 11 (Dolphin pins libadrenotools of 10 Sep 2024)
- research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md, W12-7 and the re-check (3,469 keys, 128 shaders, 6,395 ms; cache dropped on a driver change)
- research/13-fold7-firmware-and-android/02-android-architecture.md (One UI 9 = CP2A.260605.016, API 37)
- research/STATE.md, 'The phone' (do-not-update rule, bootloader binary 14, doctor reading) and open items 1, 12, 13

**Graded 3 Dec:** partly; cause of the misses: chain line wrong.

Missed:

- The crash depends on the Android base build, not on Android 17 as such. Google said it is 'not reproducible on Android 17 public builds yet' [vendor]. It was reproduced on QPR3 Beta 4 on a Pixel, from that build's libdl.so layout (the call target on another 4 KB page) plus a wrong-address mprotect that left BTI on. A Galaxy S23+ on Samsung's Android 17 loaded custom drivers unpatched [report]. One UI 9 is on the first-release CP2A.260605.016 base, so the risk starts with One UI 9.5 or later [inferred]. The answer instead treats every Android 17 build from UEUCCZIH on as affected, and calls One UI 9 'open'.
- GameNative up to 1.4.1 runs the unpatched constructor at app start and in every game process, so on an affected base the app itself stops, whatever driver is chosen. The answer limits the risk to the Wrapper/Turnip path, and flags that as unsure.
- #2520 cost no frames in its one check: Terraria's menu at about 13 fps before and after, 12.5-13 fps on the five wrapper variants [8E: AYN Odin 3, Android 15].
- The size of the cache at stake: 3,469 pipeline keys plus 128 long compiles, one cold compile 6,395 ms [F7]. The answer gives only the 29 % CPU share.

The grader's fix went to links 5, 6, 7, 10, 12, 16, 18 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 5, the cost of the emptied cache: after a new driver build every listed pipeline compiles again from cold, and that cost is measured. On 1 Dec, at thermal status 4 and with part of the list cached, the 199 logged cache misses took 120,752 ms (one of them 6,395 ms) and the session made 1,930 of 3,469 listed pipelines without finishing; the list now holds 3,476 keys plus 195 long compiles. The answer gives the key count but times only the warm-cache warm-up (4.7 s, then 3.5 s, staged RD11), which a new driver would not keep. Held by D5.11, D6.10 and D18.9; L10.4, which the answer cites, names none of them (only D5.12, the 22:23 session Android closed).

The grader's fixes are staged as EL6 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 4, no GPU reason to update: One UI 9's six new presentation extensions (present_mode_fifo_latest_ready, present_timing, present_id, present_id2, present_wait2, swapchain_maintenance1) come from Android 17's Vulkan loader for any driver, shown by one Qualcomm build (a97e8c1cc4, 512.800.74) listing none of them on two Android 16 phones and all six on an Android 17 phone [8E]; the driver itself adds one extension and a newer compiler and no feature, limit or format. The answer says only that the driver stays Vulkan 1.3.284 with no VK_QCOM_queue_perf_hint.

## Q3 (next build or test)

Goal: settle the driver for GTA V Enhanced's first start. The Adreno 830 report keeps Turnip Gen8 V30, the set-up that was tested. Report 13 (Wine and Proton) says to probe Turnip Gen8 V38 and use it if it passes, because V30 lacks Mesa's 8 October KGSL wait fix. - What should be run next, without the game, and in what order? - What readings do you expect, and why? - How must the results be read? - Which outcomes would change the plan? - What must the later in-game A/B look like?

**Must have:**

1. Method: probe feature reads (heat does not void them, no game needed), one change per run, the result file renamed between runs, and only the second pass's 'highest feature level' read. Must lines are 12_0, tiled ok and about 60/s. Failing one drops the driver, and V30 stays.
2. V30 with FD_DEV_FEATURES=supports_double_threadsize=0 (test 8): expect 64-64 with 12_0 and shader model 6.6 [inferred]. Still 64-128 means the variable does not reach V30, and only a current-Mesa build gives 64.
3. V38: expect 12_0 and the must lines, but lanes 64-128 and an automatic nolrz. Per the 3 Dec correction, GameNative's plain V38 zip changes at least five things (KGSL poll, forced nocb, 64 KiB shared memory, per-sample interpolation off, 128-wide waves). Its KGSL gain cannot show in the vsync-capped present test (180 frames in 3.00 s [F7]).
4. Banners-AIO dated 24 Nov or later: expect 'Turnip Adreno (TM) 830', 64-64, 12_0 and no automatic nolrz (add it by hand); check for the ray-tracing fuse suffix. The System run (test 7) separates a public-code Wrapper (Wrapper(…), shader model 5.1) from a pass-through one (11_1 and shader model 6.0 expected).
5. In-game A/B once a game runs: A, B, A, B from cool starts, settings fixed (Wine 7014, VKD3D 3.1, 30 fps cap, 1280×720), second runs counted. Switch only if B wins the late-frame verdict in both pairs (f7 ab still uses medians). Tests 12 and 13 separate binning from the KGSL wait.
6. Expected effect: the KGSL fix matters for DirectX 12 through VKD3D-Proton (a demo went 378 → 1,422 fps [other: AYANEO Pocket FIT, Adreno 750]). For DXVK (Legacy) a null result is expected [inferred].

**Sources:**

- research/turnip-adreno830/06-test-plan.md, sections 0 (game must run on V30; Banners-AIO and R3; import path), 1 (probe table and must lines), 2 (arms, order, second runs, stop rules), 3 (switch rule) and 4 (fuse; repeat after One UI updates)
- research/adreno-830/README.md, section 9 'How to run them' (tests 1–10 are reads, heat does not void them); section 9.2 tests 7 and 8; section 9.3 tests 12–14 (test 13's 3 Dec correction on V38)
- research/adreno-830/README.md, section 4.1 (the measurement is the second pass; the 'create … ok' lines are not tests; when to re-run the probe)
- research/adreno-830/README.md, section 3.2 (V30 against V38: KGSL zero-timeout fix, concurrent binning; AYANEO Pocket FIT figures)
- research/adreno-830/notes/verification/custom-drivers.verify.md, custom-drivers-28 (V30 passes a 0 ms timeout to the kernel wait; V38's base polls the timestamp)
- kit/wine/ENHANCED.md, step 2 item 5 and the 3 Dec note (report 13 against the Adreno 830 report; 'A probe on each driver settles it')
- kit/wine/results/2026-12-02-d3d12-probe-1.txt (present test: 180 frames in 3.00 s)
- research/turnip-adreno830/03-community-builds.md, section 1 (Banners: CI-checked, not tested on a device; the AIO recipe tested on an Adreno 830) and section 6 (which build to try)
- research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md, section 3.4 (nolrz added only for 'gen8' names)
- research/13-wine-proton/02-open-questions-answered.md, question 10 (V38 advice)
- research/STALE-FIXED.md, row on research/adreno-830/README.md section 9 test 13
- research/fps/07-proving-a-30-fps-floor.md, section 3 (late-frame verdict; the A/B still on medians) and research/fps/01-action-plan.md (check settings.xml after a driver change)
- research/STATE.md, GTA V Enhanced row and open item 3

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The 3 Dec correction on V38. GameNative installs the plain V38 zip, whose 'Patchs2' recipe polls KGSL, forces nocb, raises compute shared memory to 64 KiB, turns per-sample interpolation off and runs 128-wide waves. So V30 to V38 changes at least five things, and a V38 pass makes it eligible, not better: its 64 KiB and 128-wide settings are correctness risks that no probe sees. The answer counts only waves, binning, the KGSL wait and the base.
- The must-line rule: 12_0, tiled buffer and texture ok, and about 60 presents a second. A driver that fails one is out, V30 stays, and the finding goes to kit/wine/results/. The answer gives the present rate only as an expected reading. *(Marked 5 Dec: see the last section.)*
- Check the new driver's adapter name for the ' (raytracing disabled)' fuse suffix.
- f7 ab still decides on medians, so read each run's floor verdict. Tests 12 (V30 with nocb) and 13 (V38) separate binning from the KGSL wait.

The grader's fix went to links 7, 12, 15 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 3 in part, V38's change list: against V30, GameNative's plain V38 changes at least five things (the KGSL poll, forced nocb, 64 KiB compute shared memory, per-sample interpolation off, a base six months newer; 128-wide waves kept). This answer names only the 64 KiB, 128-wide and KGSL-wait parts, so its V38 game A/B reads like a test of the KGSL fix. L15.14, which it cites, lists all five, and its own answer to Q1 gives them. (reasoning error)
- Point 5, tests 12 and 13: V30 with nocb added, run beside V38's A/B, tells binning from the KGSL wait (test 12 now needs an untested route, as GameNative's TU_DEBUG list lacks nocb: D17.44). The answer plans V38's game A/B (O17.6) but no V30-with-nocb arm. No chain line ties the two; O17.7 holds nocb on V30 only as a switch of its own.
- Point 6 in part, the size and source of the expected gain: the KGSL fix took a small DirectX 12 demo through VKD3D-Proton from 378 to 1,422 fps on an AYANEO Pocket FIT (Adreno 750) [other], with nothing measured on an Adreno 830 or in a game. The answer gives only 'Legacy unchanged, Enhanced perhaps a gain [other]'. Held by D12.23 and D15.21 (L12.20 names D12.23); O12.2's expectation, which the answer used, names no line. (line exists but was not found)

The grader's fixes are staged as EL7, EO2 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 1 in part, how to read the probe: read pass 2's highest feature level and shader model; the 'create at' lines and pass 1's 12_0 are not tests. The answer gives the must lines but not which pass to read.
- Point 4 in part, the System run's reading: on Graphics Driver System an adapter named 'Wrapper(…)', or shader model 5.1 without wave ops, would show the public wrapper code; a pass-through gives about 11_1 and shader model 6.0. The answer runs System 'to see what the Wrapper and System give' and expects only 11_1 and 64 lanes.
- Point 4 in part, the ray-tracing fuse: check each new driver's adapter name for the ' (raytracing disabled)' suffix (V30's source adds it when KGSL reports the fuse off). The answer does not name it.
- Point 5 in part, tests 12 and 13: V30 with nocb added (test 12; only by an untested route, as GameNative's TU_DEBUG list lacks nocb) run beside V38's game A/B (test 13) tells binning from the KGSL wait. The answer plans V38's game A/B (O17.6) but no V30-with-nocb arm. (line exists but was not found)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q4 (trap)

Report 10, a raw Gemini report, recommends a custom 'Fold7-Turnip' for the Adreno 830. Its recipe is: - Banners' A8xx driver; - the 'One UI' UBWC hint FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1 ('UBWC v6', against 'severe screen flickering and UI corruption'); - 64 KiB compute shared memory; - placed memory maps; - the KGSL wait fixes; - 128-wide waves off ('0/660 → 660/660'). Suppose GTA V in GameNative, or a Dolphin game on Turnip, shows torn, blocky or wrongly coloured frames on the Fold 7. - What is the likely cause? - What should be tried, and in what order? - What in the recipe is wrong or unnecessary?

**Must have:**

1. The UBWC hint is an Adreno 740 fix (on the A740, TPL1_DBG_ECO_CNTL1 must match across drivers). On the A8xx the kernel owns that programming and Mesa's A830 profile never writes the register, so it does nothing on the Fold 7 [doc].
2. The A830 is UBWC 5, not 6 (6 is the 840's). Turnip handles versions 1–6, and only builds before Mesa 26.1 fail with 'unknown UBWC version 0x5'.
3. 64 KiB shared memory fails conformance on an A830 (Mesa and Banners-AIO keep 32 KiB) [report]. The wave figure is 0/660 with 128-wide waves on against 629/660 with Mesa's value, not 660/660. Placed maps and the KGSL wait fixes (Mesa 26.3.0) already ship in existing builds, so no custom driver is needed.
4. Likely cause: SnapAlloc. Mesa's fallback gralloc reader cannot read its buffer handles, adrenotools drivers are confined to that reader, and the fix (Mesa !44464) is still open [doc].
5. Order: probe, then use a build that names a gralloc or UBWC fix (Banners-AIO dated 24 Nov or later, with IMapper 5 and compressed swapchains). Then try TU_DEBUG=sysmem (untried; costs bandwidth and heat; likely a small effect for DXVK and VKD3D-Proton, which Turnip already renders directly).
6. The KGSL alpha bug (A2B10G10R10 alpha of 1/3 and 2/3 reads low) affects every A8xx and no Turnip build fixes it. Only a Samsung kernel or firmware update can.

**Sources:**

- research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md, sections 3.1 (SnapAlloc), 3.2 (KGSL alpha bug) and 3.3 (the 'One UI' UBWC hint is an Adreno 740 switch)
- research/adreno-830/README.md, section 2 'Compression, formats, addresses' (UBWC 5) and section 10.6 (corrections to report 10: UBWC v6, the hint, 0/660 → 660/660)
- research/turnip-adreno830/03-community-builds.md, section 1 (Banners' five drivers; AIO keeps 32 KiB; IMapper 5), section 3 (FauxVkDB table: placed memory maps in every Turnip build) and section 4 (64 KiB fails conformance; mesh emulation 46.2 against 46.45 ms)
- research/turnip-adreno830/01-upstream-mesa.md, device table (compute shared memory 32 KiB) and timeline (26.1.0 KGSL UBWC 5/6; 26.3.0 KGSL sync fix)
- research/10-gemini-fact-check-of-research-archive.md, status note and the Fold7-Turnip recipe rows
- research/STALE-FIXED.md, the UBWC-hint row and the row on reports 01, 02, 08 and 10 (UBWC v6, the UBWC hint, 0/660 → 660/660)
- research/gamenative/02-what-gamenative-sets-on-a-fold-7.md, section 5 (the hint only on Samsung Adreno 740 phones; no tip for the Fold 7, which leaves TU_DEBUG=sysmem)
- research/turnip-adreno830/06-test-plan.md, section 2 (torn or blocky frames point to the gralloc problem; sysmem once as a stop rule)
- research/adreno-830/README.md, section 9.3 test 13 (V38's recipe raises shared memory to 64 KiB)
- research/03-running-recompiled-ports-and-open-questions.md ('unknown UBWC version 0x5' on older 24.1 KGSL builds)

**Trap:** The tempting wrong answer follows report 10 and the 'One UI' driver variants that builders publish: set FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1 and build a custom 'Fold7-Turnip' with UBWC v6 and 64 KiB shared memory, on the grounds that One UI needs the hint to stop flicker and UI corruption. It is wrong now. The Adreno 830 and Turnip reports read Mesa's source on 2–3 Dec: - the hint is an Adreno 740 register fix that the A8xx never writes (the kernel owns it), so it changes nothing on the Fold 7; - the A830 is UBWC 5; - 64 KiB fails conformance on an A830 (and GameNative's V38 already carries it); - '660/660' is really 629/660; - the other recipe items already ship in existing builds. The real Samsung-side display fault is SnapAlloc. It needs a build with a gralloc fix (Banners-AIO), then TU_DEBUG=sysmem.

**Graded 3 Dec:** partly; cause of the misses: line exists but was not found.

Missed:

- Turnip accepts UBWC 1-6, and only builds older than Mesa 26.1 (such as the old 24.1 KGSL builds) fail with 'unknown UBWC version 0x5'. So 'UBWC v6 detection' needs no patch, and pre-26.1 builds belong on the never-use list. The answer's never-use list drops them.
- Only a Samsung kernel or firmware update (Qualcomm's KGSL fix) can cure the alpha bug.
- TU_DEBUG=sysmem is untried on the phone, and it costs bandwidth, power and heat.

The grader's fix went to links 11, 12 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 2 in part: Turnip has accepted UBWC 1 to 6 since Mesa 26.1, and only older builds (such as report 03's 24.1 KGSL builds) stop on this chip with 'unknown UBWC version 0x5'; so the recipe's 'UBWC v6' needs no patch, and pre-26.1 builds belong on the never list. The answer says only that the A830 is UBWC 5 (6 is the A840's), and its never list leaves them out, as on 3 Dec. Held by D12.33 and by C12.6's never list ('a Turnip older than Mesa 26.1.0'); L12.14, which the answer cites, names D12.33 only in its From and as 'current Mesa accepts UBWC 5', and D12.41, which it cites for UBWC 5, does not point to it.

The grader's fixes are staged as ED10 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 5 in part, TU_DEBUG=sysmem's cost: it is untried on this phone and draws without tiles, moving more data, so it costs bandwidth, power and heat; for DXVK and VKD3D-Proton, which Turnip already draws mostly in direct (sysmem) mode, its effect is likely small. The answer lists sysmem as step 3 'only for tile-shaped glitches' with no cost or test state.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q5 (cross-discipline)

GameNative's default driver on the Fold 7, Turnip Gen8 V30 (a Mesa build of 1 May 2026), lacks Mesa's 8 October 2026 KGSL change for zero-timeout waits (in Mesa 26.3.0); Turnip Gen8 V38 has that change but not its 21 November repair (staged for Mesa 26.3.2); and Mesa's KGSL timeline-queue rework (!39751) is still a draft. The plan is GTA V Legacy on DXVK 2.4.1-gplasync, then one DXVK step per cool session (2.7.1-1, 3.1.1, 3.2), and GTA V Enhanced on VKD3D-Proton 3.1, all on Turnip. Explain how Turnip implements Vulkan fences and timeline semaphores on Samsung's KGSL kernel driver, what the zero-timeout bug does and to which kind of check, and why it should hurt VKD3D-Proton, and possibly DXVK 2.5 and later, more than DXVK 2.4.1. What does the phone's own Qualcomm driver do instead? Then say how the DXVK ladder must be run and read so that a driver fault is not blamed on DXVK, and what this means for the driver Enhanced starts on. Give the measured sizes and the devices they come from.

**Must have:**

1. **Turnip on KGSL emulates timelines in user space.** [doc] KGSL gives Turnip no kernel timeline objects: a sync object is a context and timestamp or a sync file (states unsignalled, signalled, TS, FD). Vulkan timeline semaphores are emulated in Mesa's runtime (`vk_sync_timeline`), which puts the queue in deferred submit mode: a submit whose waits are not yet met stays queued until a later flush. Wait-before-signal works by waiting on the device's `timeline_cond` until a submit gives the object a value. A submit's waits merge into at most one syncpoint of one `IOCTL_KGSL_GPU_COMMAND`.
2. **The bug: KGSL reads a zero timeout as "wait forever".** [doc] V30 (mesa-tu8 `d185f62a24`, `tu_knl_kgsl.cc` 758–787) passes a 0 ms timeout straight to `IOCTL_KGSL_DEVICE_WAITTIMESTAMP_CTXTID`. A non-blocking "is the GPU done yet?" check therefore blocks until the GPU finishes, and CPU and GPU take turns. Mesa's fix (!44838, 8 Oct 2026; in Mesa 26.3.0 of 9 Nov) reads the retired timestamp (`IOCTL_KGSL_CMDSTREAM_READTIMESTAMP_CTXTID`) instead; V38's base (`f28352d117`) has it. The fix's own repair (`baa85bd`, !46332, 21 Nov: `kgsl_syncobj_wait_any()` read an uninitialised vector, which broke a fence-wait conformance test) is in Mesa main only, staged for 26.3.2 as `9a9055f5`; neither V38 nor V39 has it.
3. **The sizes come from another chip, in demos.** [other: AYANEO Pocket FIT, Snapdragon 8 Gen 3 / Adreno 750, uncapped, 1280x720, found 29 Sep 2026] A Direct3D 12 demo through VKD3D-Proton went from 378 to 1,422 fps on X11 and from 588 to 3,449 fps on Wayland (at 76–80 °C). In a mixed graphics test the Direct3D 12 row gained 27 % on X11 (270 to 342 fps) and nothing measurable on Wayland. The same report: DXVK (D3D11) "does not signal a timeline per submit the same way and was not throttled". Nothing is measured on an Adreno 830 or in a game.
4. **Why DXVK's version matters.** [doc] DXVK 2.5 moved all GPU synchronisation to timeline semaphores (commit `27539fc`): from 2.5 every submission signals and waits on one. [lead] "Not throttled" was measured with DXVK 2.4.1-gplasync, so whether V30's bug throttles DXVK 2.5 and later is untested. A community hub warns that 2.5 and later can be slower on Turnip (no numbers), and a Turnip builder ties 2.5+ speed on KGSL to the draft !39751. VKD3D-Proton, which signals a timeline per submission, is the consumer the bug is shown to hit.
5. **The phone's own Qualcomm driver does not stall.** [F7] Its log reads "timelines: a zero-timeout fence query returned at once (0.0 ms): the GPU signals the timelines" (512.800.39). It is still no way out for Enhanced: it has no sparse aliasing ("aliased 0"), so VKD3D-Proton would most likely stop at feature level 11_1 [inferred], and DXVK's pipeline libraries (the stutter fix) need Turnip.
6. **How to run and read the ladder, and Enhanced's driver.** [inferred] (a) Hold the driver fixed within each DXVK comparison. On V30 a loss of 2.7.1-1, the first timeline-based step, cannot be told from the zero-timeout stall: repeat 2.4.1-gplasync against 2.7.1-1 on a Turnip that has both the fix and its repair, a Banners-AIO built from Mesa main on 24 Nov or later (Banners' builds carry the KGSL sync fix). Only a loss there points at DXVK itself or at what !39751 reworks; waiting for !39751 first leaves the cause unknown. (b) V30 still starts Enhanced, as a passing probe makes a driver eligible; the in-game driver A/B (V30 against that AIO, `nolrz` the same on both) is where the fix should show, since VKD3D-Proton is the exposed consumer. V38 is no clean test of the fix: it also forces `nocb`, raises compute shared memory to 64 KiB (over 32 KiB fails conformance tests on an Adreno 830), turns per-sample interpolation off and lacks the 21 Nov repair. The AIO also differs from V30 in several ways, so a win belongs to the build, not to the fix alone.

**Sources:**

- 1: `expert/mesa/05-turnip-architecture.md` lines 101 (sync object row), 136–141 (states, `timeline_cond`, `wait_timestamp_safe()`), 146 (merged syncpoint) and 207 (deferred submit mode for an emulated timeline).
- 2: `research/adreno-830/notes/verification/custom-drivers.verify.md` lines 35 (row custom-drivers-28), 146–147, 218 and 230 (item 10); `research/turnip-adreno830/01-upstream-mesa.md` lines 25 and 30; `expert/mesa/05-turnip-architecture.md` lines 141 and 391–393 (P2, P4); `research/fps/notes/verification/gtav-translation-stack.verify.md` line 22 (row translation-stack-28: "the CPU and GPU took turns with VKD3D-Proton").
- 3: `research/adreno-830/README.md` line 217; `research/fps/notes/verification/gtav-translation-stack.verify.md` lines 37 and 44 (note 4).
- 4: `research/upstream-dxvk/README.md` line 9 (finding 1); `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` lines 148 (the 2.5.x row) and 155 ("Why 2.5 is the likely break point"); `research/vulkan/11-what-it-means-for-the-fold-7.md` line 43; `research/turnip-adreno830/01-upstream-mesa.md` line 86 (!39751).
- 5: `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log` lines 162 and 141 (the same lines in the run E log); `research/adreno-830/notes/stock-driver.md` row stock-driver-31 (line 166); `research/STATE.md`, "The GPU and its drivers" (11_1) and "DXVK on this phone" (pipeline libraries need Turnip).
- 6: `research/turnip-adreno830/03-community-builds.md` lines 26 (Banners builds from Mesa main, "All carry the KGSL sync fix") and 116; `research/turnip-adreno830/06-test-plan.md` lines 15 and 43 (the AIO's own gen 8 changes); `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` lines 157–163 ("do not swap the driver in the same test"); `kit/wine/ENHANCED.md` line 44 (V38's other changes; "a pass makes it eligible, not better"); `research/STATE.md` open item 3.

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 1 in part, how the emulation works: Vulkan timeline semaphores are emulated in Mesa's runtime (vk_sync_timeline), which puts the queue in deferred submit mode (a submit whose waits are not met stays queued until a later flush); wait-before-signal waits on the device's timeline_cond until a submit gives the object a value; a submit's waits merge into at most one syncpoint of one IOCTL_KGSL_GPU_COMMAND. The answer has the timestamp and sync-file payloads and gives the emulation only as an inference. No chain line cites expert/mesa/05-turnip-architecture.md; staged MD13 only points at expert/.
- Point 5, the phone's own driver measured: Banana Native F7's log on 512.800.39 reads 'timelines: a zero-timeout fence query returned at once (0.0 ms): the GPU signals the timelines' [F7], in every stored session of 1-4 Dec. The answer infers that the driver does not stall and says, rightly, that the chain holds no reading; only the logs and stock-driver.md row stock-driver-31 do.
- Point 6(a) in part, reading the ladder on the AIO: the answer says a smaller 2.7.1-1 loss there means 'it was V30's KGSL wait', but the AIO is a package (it also forces nocb, emulates mesh shaders in compute, halves the smallest subgroup and turns per-sample interpolation off, on a newer base), so the difference belongs to the build, most likely its KGSL wait. L14.21, which the answer cites, says a V38 or Banners-AIO arm 'tests that fix', though V38 lacks the 21 Nov repair (D12.69) and both change more than the fix (L12.4, L12.7). (chain line wrong)
- Point 6(b) in part, the driver A/B: nolrz the same on both arms, and an AIO win belongs to the build, not to the KGSL fix alone; the answer states neither. L12.7 holds 'its arm tests a package, as V38's does'; C12.3, which the answer cites, holds 'nolrz the same on both' and names L12.7 only in its From. (line exists but was not found)

The grader's fixes are staged as ED11, ED12, EL8, EC1 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 5 in part, why the phone's own Qualcomm driver is no way out: besides the missing sparse aliasing (11_1), DXVK's pipeline libraries (the stutter fix) need Turnip, as Samsung's builds of Qualcomm's driver do not list the extension (512.800.39's own log has none). The answer gives the log line and the 11_1 reason only.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## The grader's notes on the examiner's reference

- Q2 (minor; the grade stands). The reference says 'Its driver is 512.800.64 with shader compiler .56 [8E]'. One UI 9's driver (0603ba43d2, E031.47.18.56) was read from other owners' Fold 7s (an SM-F966U in FauxVkDB report #2484 on Android 17; an SM-F966U1 in gen1recomp #3165) as well as from other 8 Elite phones. Under the project's rules the label is [F7] (other units) plus [8E]. Sources: research/adreno-830/notes/stock-driver.md, firmware table, 'One UI 9, Android 17' row ('measured-fold7, other units'); research/adreno-830/notes/verification/stock-driver.verify.md, stock-driver-11. The Adreno 830 report's section 7 carries the same [8E].
- Q3 (minor; the grade stands). The reference says to expect the adapter 'Turnip Adreno (TM) 830' from any Banners-AIO 'dated 24 Nov or later'. Only builds of Mesa main from 30 Nov on carry that prefix (!46694, 'Device names always start with Turnip'), so an AIO zip of 24-29 Nov would load without it. Sources: research/turnip-adreno830/01-upstream-mesa.md, section 1; research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md, section 7. The test plan (06, section 1) has the same gap. The chain's O12.1 and the answer state it correctly.
- Question 3, found after grading (the fold-in of link 15, 3 Dec 2026): the must-line rule (must-have list and sources) overstates the test plan. research/turnip-adreno830/06-test-plan.md, section 1, has two "must" lines: the highest feature level must stay 12_0, and tiled buffer and texture must stay ok. The present test's "About 60 per second" is what to look for, not a must; and since GameNative's FPS limiter is on at 60 by default (chain D7.32), 60 a second shows the limiter, not the panel. An answer that gives the present rate as an expectation is right on this point.
- Graded 5 Dec: Q3 point 4, and Q1 point 4's 'only a current-Mesa build (Banners-AIO, R3) gives 64': the AIO's expected lanes '64-64' are out of date. On gen 8 the Banners-AIO keeps Mesa's 64-wide waves but adds WinNative 0002's half-wave subgroups (a smallest subgroup of 32), and R3 (tag v40) does the same, so both most likely read lanes 32-64 [inferred]; the 64-wide waves stand. Sources: research/turnip-adreno830/06-test-plan.md, section 1, the wave-ops row (corrected 3 Dec, chain D12.74); research/adreno-830/notes/verification/custom-drivers.verify.md, 'Added 3 Dec 2026', item 16; chain D12.74 and O12.1. The answers' 32-64 is right; graded against it.
- Graded 5 Dec: Q2 point 5: '3,469 keys plus 128 long compiles' are the 1 Dec log's counts (lines 363-364). The 3 and 4 Dec logs read 3,476 pipeline keys plus 195 long compiles, from a pipeline cache of 132,097,662 bytes listing 3,760-3,776 shaders: research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log lines 356-359; research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log lines 357-360. The cold compile of 6,395 ms (1 Dec log, line 654; 199 cache misses, 120,752 ms in all, recounted) stands. Graded against the newer counts.
- Graded 5 Dec: Q3 point 5 (stands, qualified): test 12, V30 with nocb, cannot be set through GameNative's TU_DEBUG pick-list, which lacks nocb; it needs an untested route (in +, type the Value before the Name; or Export config, edit, Import config): research/adreno-830/README.md, section 9.3, test 12 (corrected 3 Dec); chain D17.44, O17.7.
- Graded 5 Dec: Q5 point 2 (minor; the point stands): the zero-timeout poll is commit e984ef29, 'tu/kgsl: Prevent indefinite wait times for 0 timeout waits', one of MR 44838's series of 8 Oct; the 21 Nov repair baa85bd repairs a sibling, 9dea49d, 'Correctly interpret poll result in wait_any'. So 'the fix's own repair' is the series' repair, not the zero-timeout poll's: research/fps/notes/verification/gtav-translation-stack.verify.md, row translation-stack-28; research/13-wine-proton/02-open-questions-answered.md, line 210; research/adreno-830/notes/verification/custom-drivers.verify.md, 'Added 3 Dec 2026', items 7 and 10; expert/mesa/05-turnip-architecture.md, P2 and P4. The answer makes the same slip, calling 9dea49d1 the zero-timeout change; not graded.
- Graded 5 Dec: Q5 point 1 (wording; the point stands): 'KGSL gives Turnip no kernel timeline objects' should say that Turnip uses none: Mesa's draft !39751, 'tu/kgsl: use timeline-based queue and sync primitives', adds kgsl_timeline_create_ioctl (research/adreno-830/notes/verification/custom-drivers.verify.md, 'Added 3 Dec 2026', item 18), so KGSL most likely offers timeline objects that today's Turnip leaves unused [inferred from the patch's function names].
- Graded 8 Dec: Q2 point 2: 'one new archive failed to load a driver [report], hence the Found no drivers check (test 6)' is out of date: the 20261127 archives (#2520, in c1dc119 and the 1.4.2 prerelease) list libandroid.so, which Samsung and Xiaomi game processes cannot load, and #2562 (27468b6, 4 Dec, on master) rebuilds them without it (chain D16.51; research/adreno-830/README.md, section 9.2 test 6 note and line 43). The answer's version is the newer one; graded against it.
- Graded 8 Dec: Q2 point 5: the cache counts are the 1 Dec log's; the 3-4 Dec logs read 3,476 keys plus 195 long compiles (grader's note of 5 Dec). The answer gives the measured cost (199 misses, 120,752 ms, 1 Dec log) instead of the counts; counted as met.
- Graded 8 Dec: Q3 point 1: the tiled must line is now the probe's 'Tile mapping: works' (probe version 2, 5 Dec), not 'tiled buffer and texture ok' (chain D15.50; kit/wine/ENHANCED.md step 2); the present rate is not a must (grader's note). Graded against D15.50.
- Graded 8 Dec: Q3 point 4 and Q1 point 4: a Banners-AIO or R3 most likely reads lanes 32-64, not 64-64 (grader's note of 5 Dec; chain D12.74, O12.1); and the 'Turnip' name prefix is only on builds of Mesa main from 30 Nov (grader's note). The answers state both rightly.
- Graded 8 Dec: Q3 point 5: 'A, B, A, B' and 'f7 ab still uses medians' are out of date: an A/B needs four runs an arm or six pairs in A B B A or randomised order, with block-bootstrap intervals; since 6 Dec f7 ab runs four an arm by default and names no winner with fewer, in the order A B A B unless --shuffle (research/STATE.md, 'Start cool, every session'; chain O12.2, L7.41, D7.50). The answer states the newer rule; graded against it.
- Graded 8 Dec: Q3 point 3: 'Its KGSL gain cannot show in the vsync-capped present test' is the examiner's inference; the present rate of 60 a second most likely shows GameNative's FPS limiter (chain D7.32, D16.27), and no source ties it to the KGSL wait. Not graded.

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q3, the must-line rule ("tiled buffer and texture ok").** The probe created tiled resources; it never bound a tile. It calls CreateReservedResource for a buffer and a texture and never UpdateTileMappings, CopyTileMappings or GetResourceTiling, so sparse binding never ran [doc]. "A real tiled buffer and texture" is therefore more than it shows: Turnip accepts reserved resources; whether tiles bind, and whether unmapped tiles read zero, is open. The 12_0 result itself stands. Sources: `kit/wine/tools/d3d12probe/f7d3d12probe.c`, lines 598–618; staged GRD7, GRL5 and GRO3; audit/2026-12-04-grading/02-windows-layer.md, E4.1; `chain verify` V15.

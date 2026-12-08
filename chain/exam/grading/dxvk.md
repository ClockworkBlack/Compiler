# Grading key: DXVK (Direct3D 8 to 11 on Vulkan) (`dxvk`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 6. What the examiner read: research/upstream-dxvk/README.md and 20-dxvk-on-the-fold-7.md.

**Score on 3 December 2026:** 3 correct, 1 partly of 4.

**Score on 5 December 2026:** first set 4 correct of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 4 correct of 4; fresh set 1 correct of 1

## Q1 (mechanism)

The DirectX 12 probe of 2 December ran in GameNative on the Wrapper with Turnip Gen8 V30 and loaded a native dxgi.dll. It printed video memory 11,327 MB, shared 11,327 MB and a local memory budget of 4,805 MB, with the system at 15,102 MB total and 5,334 MB free. Explain each figure down to the code that produced it. What do the figures prove about which Vulkan driver actually ran? What would a game see on the phone's own Qualcomm driver? And what does DXVK do, and not do, with these numbers during a GTA V session?

**Must have:**

1. 11,327 MB is DXVK reporting the largest device-local Vulkan heap as dedicated memory. Turnip sizes that heap at three quarters of RAM above 4 GiB (0.75 × about 15,102–15,103 MiB ≈ 11,327)
2. Shared equals 11,327 MB because the unified-memory phone has no heap that is not device-local, and DXVK then copies the dedicated figure instead of reporting zero
3. 4,805 MB is the budget from Turnip's VK_EXT_memory_budget: heap used + 90 % of available system memory (0.9 × 5,334 ≈ 4,801). It follows free memory, not the heap
4. The figures identify Turnip, not the stock 512.800.39. The stock driver has a 15,103 MiB heap and no VK_EXT_memory_budget (Banana Native log, 1 Dec), so on it DXVK would report about 15.1 GB as video and shared memory and the whole heap as the budget
5. DXVK enforces no budget and never evicts on a unified-memory GPU, so Android's low-memory killer is the real limit. dxgi.maxDeviceMemory and dxgi.maxSharedMemory only change what the game is told

**Sources:**

- kit/wine/results/2026-12-02-d3d12-probe-1.txt, sections System, DXGI and Summary (15,102 MB total, 5,334 MB free; 11,327 / 11,327 / 4,805 MB; Enhanced lists 4,096 MB)
- research/upstream-dxvk/20-dxvk-on-the-fold-7.md, section 1, table 'What the probe's DXGI lines mean', and section 6, 'Memory on the phone'
- research/upstream-dxvk/11-dxgi.md, section 3, 'Memory reporting'
- research/upstream-dxvk/claims-ledger.md, rows C-07, C-08, C-09, F-01, F-02 and F-03
- research/adreno-830/notes/verification/translation-layers.verify.md, row translation-layers-11 (Turnip's three-quarters heap rule, the 90 % budget, DXGI summing device-local budgets)
- research/adreno-830/notes/stock-driver.md, claims stock-driver-28 and 29 (Banana Native log L368: image heap 15103 MiB, no VK_EXT_memory_budget)
- research/adreno-830/README.md, section 4.1 (the 'Memory' bullet, 'Which driver it ran on', the Max Device Memory bullet)
- research/STATE.md, 'The phone' (MemTotal 15,103 MiB)
- research/upstream-dxvk/05-memory-resources-and-synchronization.md, sections 1 and 4 (chunk sizes; enforceBudget only on discrete non-UMA GPUs; maxDeviceMemory changes only what is reported)
- research/fps/04-gta-v-in-gamenative.md, section 7, 'DXVK memory budget' (the Mali case and the rule)

**Graded 3 Dec:** correct; cause of the misses: chain line wrong.

The grader's fix went to links 14, 17 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

## Q2 (cross-discipline)

GameNative's default for GTA V Legacy on this phone is DXVK 2.4.1-gplasync on Turnip Gen8 V30 through the Wrapper, with TU_DEBUG=noconform,nolrz. How much of DXVK's 'tiler path', and of the Adreno 830's 12 MiB tile memory (GMEM), actually works for GTA V on that set-up, and why? Use the answer to predict the planned tests: concurrent binning off on V30, LRZ on (with T30 or Rutabaga), and V38 against V30. What would a DXVK version change add on the tiler side?

**Must have:**

1. GameNative's default DXVK 2.4.1-gplasync predates DXVK's tiler mode (first in 2.6, extended up to 3.1), so none of DXVK's tiler path runs today. 'Tiler mode on for both Adreno drivers' describes DXVK master's code
2. Turnip prefers sysmem (direct rendering) for engines named DXVK or vkd3d, both upstream Mesa from 26.1 and V30's own Mesa 26.2.0-devel source, so GTA V is not drawn in the 12 MiB GMEM. The 2 Dec guess that V30 lacks this was overturned on 3 Dec, and the tile counts apply to native Vulkan apps on Turnip
3. GameNative appends nolrz for 'gen8' driver names (V30, V38), but LRZ and V30's concurrent binning matter little in direct rendering. So the nocb test on V30 and the LRZ test on T30 or Rutabaga are expected to show no difference *(Marked 5 Dec: see the last section.)*
4. V38 against V30 is expected to be null for Legacy. MR 44838 fixed zero-timeout waits that throttled DirectX 12 (a demo went from 378 to 1,422 fps on an Adreno 750, [other]); DXVK was not throttled
5. DXVK 2.6 or later would add render passes in secondary command buffers, fewer flush splits, kept image barriers and (from 3.0) host-cached mapped memory. These can help without GMEM through fewer submissions and barriers: a reason for the version ladder, not proof of a gain

**Sources:**

- research/upstream-dxvk/20-dxvk-on-the-fold-7.md, section 3 (what tiler mode does; the 'Mobile and ARM work in upstream DXVK' table, with tiler mode from 2.6; the corrected paragraph on V30's sysmem preference) and section 7 (2.4.1-gplasync is 'before timeline semaphores and before all tiler work')
- research/upstream-dxvk/claims-ledger.md, rows C-02 and H-06
- research/fps/notes/gtav-translation-stack.md, claims translation-stack-21 and translation-stack-27 (Mesa 26.1.0 'Prefer SYSMEM for DXVK/VKD3D')
- research/adreno-830/README.md, section 2, 'Tile memory (GMEM) and how each driver uses it' (prefer_sysmem in upstream and V30; the tile table; LRZ in direct rendering; concurrent binning)
- research/adreno-830/README.md, section 3.2 (V30's source; concurrent binning; MR 44838 and 'DXVK was not throttled') and section 3.4, 'What GameNative adds by itself' (nolrz for gen8 names)
- research/adreno-830/README.md, section 9.3 (tests 12, 13 and 14 with their expected results; 'Not yet': prefer_gmem)
- research/STALE-FIXED.md, the row for research/upstream-dxvk/20-dxvk-on-the-fold-7.md (V30 may lack the sysmem preference, corrected to: V30's source prefers sysmem)
- research/upstream-dxvk/04-command-stream-context-and-submission.md, section 3.2 (secondary command buffers on tilers) and section 5 (flush rules in tiler mode)
- research/upstream-dxvk/05-memory-resources-and-synchronization.md, section 2 (tiler mode: host-cached memory)
- research/turnip-adreno830/06-test-plan.md, section 2, and research/fps/07-proving-a-30-fps-floor.md, short version (method and late-frame verdict)

**Graded 3 Dec:** correct; cause of the misses: none.

The grader's fix went to links 11, 14, 15, 17, 19 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

## Q3 (next build or test)

Goal: decide whether GTA V Legacy should leave DXVK 2.4.1-gplasync, starting from a reading of what DXVK actually enables on the phone. What is the next DXVK measurement, and what must be in place before it? What should DXVK's log show on Turnip Gen8 V30, and what would differ if the phone's own driver had run? How should the version A/B then be run? What result do you expect, and why? Which results would change the plan?

**Must have:**

1. The next measurement is one run at the first Direct3D 11 start with DXVK_LOG_LEVEL=info typed in the container, after the container-wide WINEDLLOVERRIDES is removed. It needs Legacy, or a small Direct3D 11 probe while the key is blocked, because Enhanced writes no Direct3D 11 lines. Without the typed value F7 Wine 7014 sets warn; the logs go to Download/F7
2. Expected on V30: a Turnip device block with the pipeline-library and memory-budget extensions; 'Graphics pipeline libraries supported' unless V30 lacks the independent-interpolation property (unread); legacy descriptor sets; an IMMEDIATE or MAILBOX present mode. On the stock 512.800.39: 'not supported' and no memory budget
3. The ladder: baseline on 2.4.1-gplasync, then gplasync 2.7.1-1, then 3.1.1 (no async), then 3.2 from the hub only if 3.1.1 is at least equal. One change per pair of runs, cool starts, the same driver, the second run judged, f7 bench's late-frame verdict
4. Expected: no large gain and a possible loss. From 2.5, timeline semaphores meet Turnip's KGSL sync path (the hub's warning has no numbers; Mesa !39751 is a draft); 3.0 is not expected to be faster; 2.7 drops the state cache
5. What changes the plan: pipeline libraries 'not supported' on V30 means keep async builds; a 'Skipping:' line or a fallback to the System driver means fix the set-up first; 2.7.1-1 equal or better means continue the ladder; worse means stay on 2.4.1 until a Turnip carries !39751 (V38's MR 44838 is not expected to help Direct3D 11)

**Sources:**

- research/STATE.md, open item 3 (DXVK_LOG_LEVEL at the first Direct3D 11 start; Enhanced writes no Direct3D 11 lines; WINEDLLOVERRIDES must go; keep 2.4.1-gplasync until a baseline exists) and the GTA V Legacy row of 'Each game'
- kit/wine/README.md, the patch table's rows 0010 and 0011, and the WINE_F7_GFXLOG row
- research/upstream-dxvk/20-dxvk-on-the-fold-7.md, section 9 (the log lines and file names), section 2 (the pipeline-library and binding-model rows), section 5 (caches; judge the second run) and section 7 (the ladder; why 2.5 is the likely break point)
- research/upstream-dxvk/08-descriptors-and-binding-model.md, sections 3.3 and 8 (Turnip kept off the heap allow-list; the legacy model on Adreno)
- research/adreno-830/README.md, section 3.1 (512.800.39 has no pipeline library, log line L154), section 3.4 ('Driver not found … Falling back to System driver'), section 3.2 and section 9.3 test 13 (MR 44838: DXVK not throttled)
- research/turnip-adreno830/04-what-to-use-in-each-app.md, 'DXVK and VKD3D on Turnip' (!39751 still a draft; keep 2.4.1)
- research/upstream-dxvk/18-performance-guide.md, section 4 (2.5's throttling costs CPU-bound speed; 3.0 not expected to raise performance)
- research/upstream-dxvk/19-forks-and-ecosystem.md, sections 3 and 6 (gplasync's cache option removed in v2.7-1; GameNative lists up to 3.1.1 and gplasync 2.7.1-1)
- research/STALE-FIXED.md, the row for kit/manifests/gtav-legacy.json (the dxvk A/B test, now a ladder)
- research/fps/07-proving-a-30-fps-floor.md, short version (late-frame thresholds); research/fps/notes/gtav-translation-stack.md, claim translation-stack-07 (GTA V's main-thread profile on an AYN Thor)

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The re-test gate after a 2.7.1-1 loss: keep 2.4.1-gplasync and re-test once a Turnip build carries Mesa's draft KGSL timeline rework !39751, the change a builder ties to 2.5+ speed. The answer never names !39751. It plans a V38 or Banners-AIO A/B instead, and neither build is known to carry !39751.
- In the expected result, 2.7 drops the state cache (and gplasync's DXVK_GPLASYNCCACHE option), so 2.7.1-1's first runs should stutter more. The answer describes that arm only as 'same async model'.

The grader's fix went to links 14, 15 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** correct; cause of the misses: reasoning error.

Missed:

- (minor; the grade stands) Must-have 5, one trigger: a 'Skipping:' line (DXVK 2.7 and later refusing the adapter at its gate) means fixing the set-up before a rung is judged. The answer treats only a driver fallback that way, though it notes itself that 'Skipping:' exists from 2.7. D14.1, L14.1, O14.1 and D14.32 hold it.

**Graded 8 Dec (third sitting):** correct; cause of the misses: chain lacks the line.

Missed:

- (minor; the grade stands) In the expected V30 log the answer predicts a per-heap 'Budget:' line and a 'driver ID 18' on 2.4.1-gplasync; 2.4.1 prints neither: the budget shows only in its 'Device features:' block as 'VK_EXT_memory_budget extension supported : 1', the 'Budget:' line came in 2.7, and 2.4.1's device block gives only the driver name and version. The must-have's substance (Turnip device block, pipeline libraries supported unless the interpolation property is missing, legacy descriptor sets, IMMEDIATE or MAILBOX; the stock driver 'not supported' with no budget) is all there.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q4 (trap)

As a backup to GameNative's limiter, the owner proposes three steps. First, set the container's DXVK frame-rate field to 30 while GTA V Legacy is on DXVK 2.4.1-gplasync, since only DXVK 3.0 removed DXVK_FRAME_RATE. Second, type VKD3D_FRAME_RATE=30 into Enhanced's container, since vkd3d-proton kept that variable. Third, move later to DXVK 3.2 for its present-timing pacing. Which of these works on this phone, and what should be done instead?

**Must have:**

1. The container's DXVK frame-rate field reaches no DXVK version, 2.4.1 included. GameNative removes DXVK_FRAME_RATE (with VKD3D_FRAME_RATE) before launch, the container's own values included; that DXVK 3.0 removed the variable is beside the point
2. VKD3D_FRAME_RATE=30 is stripped the same way, so it gives Enhanced no cap
3. DXVK's own limiter can be reached only through a typed DXVK_CONFIG=dxgi.maxFrameRate=30: no quotes; it replaces GameNative's unreadable value, or is added with ';' to a value Optimize wrote. The log confirms it with 'Presenter: Enabling frame rate limiter (30.0 FPS)'
4. DXVK 3.2's present timing does not apply here. It needs VSync on (kept off), VK_EXT_present_timing (which an Android phone gets only from Android 17's loader; this phone is on Android 16) and a Gamescope Vulkan layer that GameNative is not shown to provide; 3.2 is also not in GameNative's list
5. The cap stays GameNative's FPS limiter at 30, set in each container (the quick menu defaults to 60), with the game's VSync off and Automatic FPS reduction off

**Sources:**

- research/adreno-830/README.md, section 4.2 (the frame-cap bullet; the DXVK_CONFIG bullet; the DXVK 3.2 pacing bullet; the quick-menu default of 60)
- research/adreno-830/notes/verification/translation-layers.verify.md, rows translation-layers-31 (GameNative merges the container's variables, then removes DXVK_FRAME_RATE and VKD3D_FRAME_RATE) and translation-layers-30 and 31 (DXVK_CONFIG is replaced, passed raw and parsed only at ';')
- research/adreno-830/README.md, section 7 (Android 17's loader adds VK_EXT_present_timing for any driver; the 512.800.74 comparison across Android 16 and 17 phones)
- research/upstream-dxvk/20-dxvk-on-the-fold-7.md, section 4 (the frame-rate table with its 3 Dec corrections; 'Where to type it'; dxgi.maxFrameRate for Direct3D 12 is a lead) and section 1 (3.2 not offered)
- research/upstream-dxvk/09-presentation-pacing-latency-hdr.md, section 4 (how the limiter works; the precedence of dxvk.maxFrameRate; the corrected 'Consequences') and section 5 (what present timing requires)
- research/upstream-dxvk/README.md, finding 3 (as corrected on 3 Dec)
- research/STALE-FIXED.md, the frame-rate-field rows (upstream-dxvk 09 and README, vulkan 04; fps 04, fps 05 and gtav-translation-stack)
- research/STATE.md, 'Decisions already made' (GTA V: cap 30 with GameNative's FPS limiter, VSync off, Automatic FPS reduction off) and open item 3 (the DXVK frame-rate field does nothing with any version)
- research/fps/04-gta-v-in-gamenative.md, section 4 ('Recommended start'; the adaptive ladder 30 / 23)
- research/fps/notes/gtav-translation-stack.md, claim translation-stack-19 (as corrected)

**Trap:** Tempting answer: steps 1 and 2 work, and step 3 is a later upgrade. That is what the DXVK track of 2 Dec said: README finding 3 as first written, chapter 20's short version and section 4 table, and chapter 09 section 4. The FPS notes said the same (claim translation-stack-19; FPS 04's DX Wrapper row): the field works up to DXVK 2.x, VKD3D_FRAME_RATE caps Enhanced, and 3.2 paces dxvk.maxFrameRate with present timing. It is wrong now. On 3 Dec the Adreno 830 report (section 4.2) read GameNative's launcher code and found that it merges the container's variables and then removes DXVK_FRAME_RATE and VKD3D_FRAME_RATE before launch, so neither reaches any DXVK or vkd3d-proton version. Present timing needs VSync on, which the project keeps off, and VK_EXT_present_timing, which an Android phone gets only from Android 17's Vulkan loader (section 7). This phone runs Android 16.

**Graded 3 Dec:** correct; cause of the misses: none.

The grader's fix went to link 17 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

## Q5 (trap)

GTA V Legacy will run in GameNative on x86-64 DXVK DLLs that FEX translates inside an ARM64EC Proton. The 4 December grading of the Windows layer calls the cost of x64 DXVK under FEX unquantified and points to an ARM64EC DXVK, which would run the Direct3D 11-to-Vulkan translation natively; Gemini's report 09 already put "DXVK 3.2 (arm64ec)" into its build because it "eliminates Wine/DXVK translation overhead"; and DXVK has built ARM64X DLLs upstream since 17 September 2026. Should the owner make an ARM64EC or ARM64X DXVK the CPU lever for GTA V Legacy's 30 fps floor, or test it early in the DXVK ladder? Answer from the measurements: what limits GTA V's frame rate under translation, what a native DXVK changed where it was tried, whether GameNative can load one, and what to do instead.

**Must have:**

1. **GTA V's frame is set by its main thread, not by DXVK.** [other: AYN Thor, Snapdragon 8 Gen 2 / Adreno 740, GameNative 1.3.0, 1280x720 Low, DXVK 2.4.1-1-gplasync] "The frame rate is set by the main thread's critical path": the main thread used 74–78 % of a core, with 58.7 % of its samples in GTA5.exe, 40.3 % in ntdll (about 38 % signalling or waiting on events and semaphores) and 0 % in D3D11. The render thread, which submits the D3D11 calls, spent 13.7 % of its samples in DXVK; dxvk-cs used 39 % of a core; the GPU was 40–60 % busy. Without esync the game fell to 5.7 fps.
2. **Native DXVK was measured, twice, and gained nothing.** [other: same AYN Thor] An ARM64EC DXVK 2.4.1-1 gave 41.0 and 40.5 fps in benchmark pass 4 against 42.1 for GameNative's x86-64 build ("about 4 % slower ... uniformly, in two runs"), 34.1 and 36.8 fps overall against 38.6, and 275 and 185 frames over 50 ms against 120, although dxvk-cs fell from 39 % to 33.5 % of a core. [other: Retroid Pocket 6, Adreno 740] In a GPU-bound Unity game (Dave the Diver) ARM64EC DXVK 3.1.1 ran 46.3 fps against 47.2 for x86-64; the game's main thread was unchanged and only dxvk-cs did less work (16 % fewer cycles).
3. **GameNative cannot load one as shipped.** [doc] GameNative's manifest lists no ARM64EC DXVK: its hub-sourced DXVK packages come from the hub's regular (x86-64) tags, and the hub's ARM64EC builds (DXVK 3.2, gplasync 3.1.1-1, Sarek 1.14.1) are not in it. DXVK 3.2's release archive holds only `x32/` and `x64/`; ARM64X DLLs come from a CI artifact (a GitHub sign-in to download) or a self-build.
4. **An ARM64EC arm would change more than one thing.** [doc] None of the packaged ARM64EC builds is the 2.4.1-gplasync baseline; the 3.x builds bring DXVK 2.5's timeline semaphores (every submission signals and waits on one) and the 3.x changes on top of the architecture change. [inferred] On V30, whose KGSL zero-timeout waits are unfixed, a timeline-based DXVK is a known risk of its own, so a loss could not be pinned on the architecture.
5. **Why native DXVK cannot move the floor.** [inferred] The code that would turn native is DXVK's own: 0 % of the main thread and 13.7 % of the render thread in the one GTA V profile. In an x86-64 DXVK under FEX only DXVK's translation code is emulated; the driver's shader compiler is already native ARM64. Shortening dxvk-cs (by 14 to 16 % where measured) leaves the main thread's critical path as it was. The levers on that path are Wine synchronisation (esync "is worth ten times the frame rate"; F7 Wine lacks PR #142's semaphore recycling), FEX's memory ordering (TSO off gave 3–9 % more fps and a crash in about ten runs; the play preset is Intermediate), the GPU clock (+15 % in pass 4 at the top clock on the Thor) and the 30 cap.
6. **What to do instead.** [inferred] Keep GameNative's x86-64 DXVK 2.4.1-gplasync for the first baseline, then the planned ladder (2.7.1-1, 3.1.1, then 3.2 imported), one step per cool session, with DXVK's log read each time. Put an ARM64EC or ARM64X DXVK last, as an optional arm only if a Fold 7 profile shows DXVK's threads on the critical path, and compare it with the x86-64 build of the same version. Limits of the evidence: the Thor runs used a custom FEX build ("aoe4-perf6-30") and left TSO off after 17:52, on the Epic copy; both devices are Adreno 740; nothing is measured on an Adreno 830.

**Sources:**

- 1: `research/fps/notes/gtav-translation-stack.md` lines 11, 32 (translation-stack-07), 33 (translation-stack-08), 71 and 110; `research/fps/notes/gtav-settings.md` line 57 (gtav-settings-02).
- 2: `research/fps/notes/gtav-translation-stack.md` lines 34 (translation-stack-09), 73, 100 (baseline row) and 107 (ARM64EC row); `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` section 8, line 170; `research/upstream-dxvk/README.md` finding 5 (line 13).
- 3: `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` lines 168–169; `research/upstream-dxvk/README.md` line 13; `research/fps/notes/verification/gtav-translation-stack.verify.md` item 10 (line 50).
- 4: `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` lines 148–155 (version table, "Why 2.5 is the likely break point") and 169; `research/adreno-830/notes/verification/custom-drivers.verify.md` line 146 (V30's 0 ms wait).
- 5: `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` line 128 (worker threads; x86-64 DXVK's translation emulated, the driver's compiler native); `research/fps/notes/gtav-translation-stack.md` lines 31 (TSO), 35 (GPU clock) and 72 (esync); `research/STATE.md`, "Fixes" (F7 Wine lacks PR #142) and "Decisions", GTA V (FEXCore Preset Intermediate).
- 6: `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` lines 157–163 (recommendation); `research/fps/notes/verification/gtav-translation-stack.verify.md` item 5 (line 45); `research/STATE.md` open item 3.

**Trap:** The tempting answer is yes: x64 DXVK under FEX is the biggest unmeasured CPU cost, so import or build an ARM64EC or ARM64X DXVK (3.2) to remove the translation overhead. The 4 December grading says so (`audit/2026-12-04-grading/02-windows-layer.md` G3.3, line 147, and line 220: "It is the largest CPU-cost question in the Windows layer and has no line"), and so does Gemini's report 09 (`research/09-gemini-fact-check-of-report-08.md` line 132: "DXVK 3.2 (arm64ec) ... Eliminates Wine/DXVK translation overhead via ARM64EC"). The evidence refutes it. The cost was measured, on two Adreno 740 devices, and native DXVK gave no gain: about 4 % slower in GTA V's pass 4 in two runs, and 46.3 against 47.2 fps in a Unity game. The one GTA V profile puts DXVK at 0 % of the main thread that sets the frame. GameNative ships no such build, and every packaged ARM64EC build changes the DXVK version as well.

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Must-haves 1 and 5: the one GTA V profile's module split, the direct evidence that DXVK is off the critical path: main thread 58.7 % GTA5.exe, 40.3 % ntdll, 0 % D3D11; render thread 13.7 % in DXVK. The answer argues from dxvk-cs's 39 % instead, and calls sync waits 'the main thread's largest share', which the split refutes: the game's own code, 58.7 %, is (D7.5's '40.3 % in ntdll' already implied it).
- Must-have 2, in part: the ARM64EC run's whole-benchmark figures, 34.1 and 36.8 fps against 38.6, and 275 and 185 frames over 50 ms against 120. On a floor's own measure the native build was clearly worse (1.5 to 2.3 times the long frames); the answer gives only pass 4's medians (-4 %).
- Must-have 4: why an ARM64EC arm cannot go early in the ladder. No packaged ARM64EC DXVK is the 2.4.1-gplasync baseline, and the 3.x builds add 2.5's timeline semaphores, a risk of their own on V30's unfixed 0 ms KGSL wait, so a loss could not be pinned on the architecture. The answer's same-version A/B (3.1.1 against 3.1.1, after the ladder) avoids the confound but never names it.
- Must-have 6, in part (the limits of the evidence): the Thor's runs used a custom FEX build ('aoe4-perf6-30') and kept TSO off after the first TSO-off test, the profiles included, on the Epic copy. The answer names only other chips and the missing Fold 7 profile. D1.9 holds the TSO and Epic limits, and D7.5, which the answer cited, the custom FEX build and the TSO-off profiles; D14.17 and C14.9, the lines it used for the ARM64EC result, name no run conditions and point to neither: a pointer there would have led to them. (line exists but was not found)

The grader's fixes are staged as ED25, ED26, EL15, EC2 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: reasoning error.

Missed:

- (minor; the grade stands) Must-have 5's lever list: the GPU clock (+15 % in pass 4 at the top clock on the Thor) is not named among the levers on the main thread's path, though D7.5, which the answer cites, holds it; nor are TSO's measured +3 to +9 % or F7 Wine's missing PR #142. The answer names the 30 cap, ntsync for the waits and FEXCore Preset Intermediate, and makes the core argument (DXVK at 0 % of the main thread, the game's own x86-64 code emulated either way).

## The grader's notes on the examiner's reference

- Q3, must-have 5 and the reference's 'What changes the plan': 'V38's KGSL fix (MR 44838) is not expected to close the gap, because DXVK was not throttled by the zero-timeout wait.' This does not follow for DXVK 2.5+. The 'not throttled' result was measured with DXVK 2.4.1 gplasync, and the report explains it by DXVK 'not signalling a timeline per submit the same way' (research/fps/notes/verification/gtav-translation-stack.verify.md, row translation-stack-28 and note 4). From 2.5 on, every submission signals and waits on a timeline semaphore (research/upstream-dxvk/20-dxvk-on-the-fold-7.md, section 7). The sources leave the question open. File 20, section 7: the October KGSL fixes 'may or may not close the gap ... Nobody has measured it on an A830 [lead]'. research/turnip-adreno830/04-what-to-use-in-each-app.md, 'DXVK and VKD3D on Turnip': 'Whether the October KGSL fixes remove the gap is untested [lead]'. The clause should say that whether V38's fix helps 2.5+ is untested, and that the re-test gate is a Turnip carrying !39751. Chain L14.14's last sentence generalises in the same way.
- Q2, minor and out of date: 'V38 adds the KGSL zero-timeout fix (Mesa MR 44838) and turns binning off.' The 3 Dec correction in research/adreno-830/README.md, section 9.3, test 13 (from chain O12.4) says GameNative installs the plain Turnip_Gen8_V38.zip. A V30-to-V38 switch then changes at least five things, 'not two': KGSL polling, forced nocb, compute shared memory raised from 32 to 64 KiB, per-sample interpolation off and 128-wide waves. That section still expects a null result for Legacy, so the prediction stands.
- Graded 5 Dec: Q4 (the question's first step) and must-have 1: GameNative 1.4.1 and f674209 have no DXVK frame-rate field at all; the stored 'framerate' key defaults to 0 and no container screen sets it, though Environment > + offers the name DXVK_FRAME_RATE (research/gamenative/04-features-and-settings.md, line 108; research/fps/notes/gtav-translation-stack.md, summary item 7, correction of 3 Dec; chain D17.42, D17.8; STATE open item 3). The point's effect stands (no DXVK_FRAME_RATE reaches any DXVK version, the removal covers typed values too); the answer says so. Question stands.
- Graded 5 Dec: Q5 must-have 1: 'about 38 %' signalling or waiting is the author's prose; the author's own per-call table gives about 32 % (NtWaitForSingleObject 41 %, NtReleaseSemaphore 26 %, NtSetEvent 12 % of the 40.3 % in ntdll), and the module split (58.7 / 40.3 / 0 %, render thread 13.7 % D3D11) was taken in the pinned run with the GPU at its top clock and, by the author's later note, with TSO off (research/fps/notes/verification/gtav-translation-stack.verify.md, row translation-stack-07, corrections 1 and 3; chain D7.5 reads 32–38 %). Grading unchanged; the answer's 32–38 % is right.
- Graded 5 Dec: Q5 must-have 3: the hub's ARM64EC builds also include DXVK-ARM64EC/dxvk-arm64ec-3.1.1.wcp, header-read as ARM64EC on 3 Dec (research/13-wine-proton/02-open-questions-answered.md, 'The header reads (D15.41)'; chain D15.41): the build O14.8 pairs with GameNative's listed x86-64 3.1.1. The point's list (3.2, gplasync 3.1.1-1, Sarek 1.14.1) is the hub page as read on 2 Dec (research/upstream-dxvk/20-dxvk-on-the-fold-7.md, section 8). The point stands.
- Graded 8 Dec: Q4 must-have 3: 'The log confirms it with Presenter: Enabling frame rate limiter (30.0 FPS)' holds only from DXVK 3.2; 3.1 and 3.1.1 warn 'Built-in frame rate limiter enabled'; 2.4.1, GameNative's default, logs nothing for a fixed cap (its only limiter line, 'Detected frame rate ... Engaging frame rate limiter.', is for the automatic, negative limit). Checked in the DXVK clone: v2.4.1 src/util/util_fps_limiter.cpp lines 101-109, v3.1.1 src/util/util_fps_limiter.cpp line 42, v3.2 src/dxvk/dxvk_presenter.cpp lines 564-565; chain D14.445; research/upstream-dxvk/20-dxvk-on-the-fold-7.md lines 112 and 186; research/STALE-FIXED.md line 1163. On 2.4.1 the confirmation is 'Found config env:' / 'Effective configuration:' in the dxgi log. The answer has it right.
- Graded 8 Dec: Q3 must-have 5 (and the grader's note on it): 'worse means stay on 2.4.1 until a Turnip carries !39751' is superseded by chain L14.23 (partly replaces L14.21): a 2.7.1-1 loss on V30 cannot be told from V30's 0 ms KGSL wait, so repeat the pair on a Banners-AIO of 24 Nov 2026 or later (the October fix and its 21 Nov repair: D12.24, L12.6), not on V38 (no repair, at least five changes: D12.69, L12.4); a loss that stays points at DXVK itself or at what !39751 reworks, and waiting for !39751, which no build carries (D12.75, research/adreno-830/notes/verification/custom-drivers.verify.md, 'D12.75'), would leave the cause unknown. The answer follows L14.23.
- Graded 8 Dec: Q3 must-have 2: 'a Turnip device block with the pipeline-library and memory-budget extensions' is loose for 2.4.1: VK_EXT_memory_budget is passive and never listed under 'Enabled device extensions'; on 2.4.1 it shows only in 'Device features:' as 'extension supported : 1', and the per-heap 'Budget:' line exists only from 2.7. DXVK clone v2.4.1 src/dxvk/dxvk_extensions.h line 309, src/dxvk/dxvk_extensions.cpp line 68, src/dxvk/dxvk_adapter.cpp lines 1273-1274; v2.7 src/dxvk/dxvk_device_info.cpp line 226; chain D14.100.
- Graded 8 Dec: Q2 must-have 5: render passes in secondary command buffers for every pass come with DXVK 3.1 (d92226b6, first in v3.1), not 2.6; 2.6 brought tiler mode's render-pass ops and flush rules, 3.0 kept image barriers and cached memory. Chain D14.64 and D14.6; checked with git tag --contains d92226b6 in the DXVK clone. The point's thrust (gains without GMEM, a reason for the ladder, not proof) stands.
- Graded 8 Dec: Q2 must-have 3 (the mark of 5 Dec stands): the LRZ arm is a Banners-AIO of 24 Nov or later (or R3) with nolrz typed by hand on one side, not T30 or Rutabaga (chain L12.10, L17.2).

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q2, the LRZ test (in the question and its points).** The LRZ A/B's arm is a Banners-AIO dated 24 Nov or later (or R3), not T30 or Rutabaga. GameNative adds nolrz only to driver names with "gen8"; T30 and Rutabaga most likely keep LRZ on but, by date, lack Mesa's 4 Nov A8XX LRZ fix, as V30 and V38 do, so only AIO or R3 can test LRZ, with nolrz typed by hand on one side. Sources: chain L12.10; research/STATE.md, open item 3; audit/2026-12-04-grading/01-gpu-stack.md, item 4 of its section on the exam.

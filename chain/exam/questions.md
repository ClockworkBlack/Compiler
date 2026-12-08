# Exam questions

Fifty-two questions in thirteen disciplines, four each (a mechanism, a cross-discipline question, the next build or test, and a trap), written on 3 December 2026 by examiners who read the research reports, not the chain. They test whether the chain alone gives an expert's answer. How to sit the exam, and the rules, are in [README.md](README.md).

**If you are answering:** use only what CLAUDE.md loads (STATE.md and chain/README.md), the link files `chain/NN-*.md`, the staged lines in `chain-inbox/` (say when an answer rests on one: they are not checked or folded in yet) and `python3 kit/f7.py chain`, but not its `recall` or `verify`, nor `chain-inbox/AUDIT.md`, which carries `verify`'s results. Do not open `chain/exam/grading/`, the reports or the kit's files: the grading key and the sources are there. Since 5 December the fresh set, [questions-2.md](questions-2.md), adds a fifth question to each discipline and two in a fourteenth, engineering.

## 1. Heat and thermal control on the Galaxy Z Fold 7 (`heat`)

Scope: Samsung's thermal service and headroom, the CPU ceiling for apps, how heat cut the GPU clock in the logs, the start-cool rule, coolers and charging.

**Q1 (mechanism).** In Banana Native F7's log of 1 December 23:30, Ocarina's first 3D scene ran at 2.8–4.6 fps while the menus and title held about 30 fps, and every five-second line read `GPU clock floor KGSL 100 % (0)` with the GPU clock equal to its cap. Explain the cause down to the components: what state the phone was in, which part of the system set each clock cap and by what path; why the runner's request for the highest GPU clock changed nothing in this session, yet still costs heat on a cooler phone; what the log's own numbers say the same scene would cost at the phone's top GPU clock; and what weakens that estimate.

**Q2 (cross-discipline).** For GTA V Legacy in GameNative the project's decision is GameNative's FPS limiter at 30 from the first minute with Automatic FPS reduction off, and 40 only as an experiment; meanwhile the GameNative F7 patch 0001 adds a heat step at a forecast thermal headroom of 0.80. Using the Fold 7's heat data together with what is known about GTA V under translation and about frame pacing on this panel, explain why 30 and not 40, when patch 0001's heat step actually acts, and what about its 0.80 mark is still provisional and how that gets settled.

**Q3 (next build or test).** A Black Shark Magnetic Cooler 6 Pro has been on hand since 2 December and no logged session has used it. Goal: Ocarina's outdoor target in Banana Native F7, 20 fps at a 20 cap held for 30 minutes, and whether the cooler is needed for it. What should be measured next and in what order, how should the cooler run be set up and read on this phone, what result do you expect and why, and which outcomes would change the plan?

**Q4 (trap).** Raw Gemini report 09 says Samsung's Game Optimizing Service throttles unrecognised sideloaded packages by up to 50 % once the phone passes 38–40 °C and locks them to 60 Hz, and that a `com.tencent.ig` package build plus Pause USB Power Delivery on a 25 W PPS charger sustains 720+ MHz GPU clocks and +23 % average fps; report 10 calls Pause USB PD plus a Peltier cooler mandatory for unthrottled clocks. On 2 December the owner's Banana Native log then showed Samsung holding the app's CPU at 1,996 / 1,958 MHz at thermal status 0. Does that log confirm Gemini, should the next F7 build carry a `com.tencent.ig` flavour, and should sessions be played on bypass charging? Answer from the evidence.

## 2. The Adreno 830 GPU and Qualcomm's own driver (`gpu`)

Scope: The chip (clocks, GMEM, waves, UBWC, LRZ), the stock driver 512.800.39 and its Vulkan features, what the phone's logs read, what One UI 8.5 and 9 would change.

**Q1 (mechanism).** GTA V will reach the Adreno 830 through DXVK or VKD3D-Proton on GameNative's default Turnip Gen8 V30. Dolphin and Banana Native are native Vulkan apps. The Adreno 830 report counts how many tiles of the chip's tile memory (GMEM) each frame size needs on Turnip. Why do those tile counts, and the binning and LRZ choices that go with them, matter for Dolphin on Turnip but most likely not for GTA V? Name the driver mechanism that decides this. Give the numbers: usable tile memory, tiles for the inner screen and for Dolphin at 2x and 3x, and the point below which Turnip skips binning. Then say what this predicts for the two planned GTA V tests, concurrent binning off (nocb) on V30 and LRZ on, and why the LRZ test cannot be run on V30 or V38 the way GameNative sets them up.

**Q2 (cross-discipline).** In the 1 December 23:30 Ocarina session (thermal status 4 from launch, on the phone's own Qualcomm driver), every Banana Native pace line read 'GPU MHz 160/160' or '222/222'. That covers light frames with 0.4 to 8 ms of GPU work at about 30 fps, and the heavy scene at 285 to 305 ms of GPU work per frame at 160 MHz and 209 to 211 ms at 222 MHz, at 3.0 to 4.6 fps. Report 12 scaled the heavy scene to about 38 to 41 ms at 1,200 MHz. (a) What do the two numbers of 'GPU MHz a/b' measure? Why does a = b say nothing about load here, and what in the same lines does show the frame was GPU-bound? (b) The scaling's own check is that both clock steps give about 39 ms at full clock. What does that check not test, and in which direction could the Adreno 830's memory-vote table move the true full-clock figure? (c) Without root, how would you confirm a GPU heat cap from the adb shell on this phone, given what f7 doctor found on 2 December and the ways Samsung's heat limits reach the GPU?

**Q3 (next build or test).** Goal: before downloading GTA V Enhanced (about 105 GB), settle which GPU driver and wrapper set-up its GameNative container should use. The only DirectX 12 evidence on the phone is the 2 December probe. It was set up as Wrapper + Turnip Gen8 V30 and reached feature level 12_0 and shader model 6.6, with tiled resources and 'lanes 64-128'. Which probe runs should come next, each with a single change and one of them on the phone's own Qualcomm driver? For each, what result do you expect and why, and which results would change the plan? Say also how to read the probe file so that a result means what you think it means.

**Q4 (trap).** The owner reads that FauxVkDB lists the One UI 9 driver of the Galaxy Z Fold 7 (512.800.64) with 171 Vulkan extensions against 165 for the One UI 8.5 build, rates it 38 % faster and shows more checks passed. The Vulkan research of 2 December also lists present timing, present ID 2 and present wait 2 among that driver's extensions. The phone runs 512.800.39 on One UI 8.0. What would updating to One UI 9 actually change for the Adreno 830 and for the owner's apps, and is the GPU a reason to update now?

## 3. Turnip (Mesa) and custom GPU drivers on Android (`turnip`)

Scope: Upstream Mesa's A830 support, community builds (V30, V38, Banners, R3), adrenotools and per-app driver loading, TU_DEBUG switches, Android 17's linker change.

**Q1 (mechanism).** On 2 December the DirectX 12 probe ran in GTA V Enhanced's GameNative container on the default driver set-up. It reported 'wave ops yes (lanes 64-128)'. Upstream Mesa gives the Adreno 830 64-lane waves only, and Samsung's own Qualcomm driver on this phone reports 64 only. (a) Where does the 128 come from, down to the code path and the hardware feature it stands in for? (b) Why is it a correctness risk and not a speed gain? Give the numbers. (c) The probe file names no driver. How do we know these readings came from Turnip, and not from a silent fallback to the system driver? (d) How can the owner get 64-only waves without building a driver? What should the probe then read, and why is switching to Turnip Gen8 V38 not the cure?

**Q2 (cross-discipline).** The owner's Fold 7 runs One UI 8.0 (Android 16), and One UI 9 (Android 17) is available for it. Answer four things. (a) Which per-app driver paths in GameNative, Banana Native and Dolphin could Android 17's linker change break? By what mechanism, and on which builds? (b) Which builds carry a fix? (c) What is still unproven about those fixes? (d) Taking the GPU driver, the firmware and the heat-testing facts together, what do they say about updating the phone now?

**Q3 (next build or test).** Goal: settle the driver for GTA V Enhanced's first start. The Adreno 830 report keeps Turnip Gen8 V30, the set-up that was tested. Report 13 (Wine and Proton) says to probe Turnip Gen8 V38 and use it if it passes, because V30 lacks Mesa's 8 October KGSL wait fix. - What should be run next, without the game, and in what order? - What readings do you expect, and why? - How must the results be read? - Which outcomes would change the plan? - What must the later in-game A/B look like?

**Q4 (trap).** Report 10, a raw Gemini report, recommends a custom 'Fold7-Turnip' for the Adreno 830. Its recipe is: - Banners' A8xx driver; - the 'One UI' UBWC hint FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1 ('UBWC v6', against 'severe screen flickering and UI corruption'); - 64 KiB compute shared memory; - placed memory maps; - the KGSL wait fixes; - 128-wide waves off ('0/660 → 660/660'). Suppose GTA V in GameNative, or a Dolphin game on Turnip, shows torn, blocky or wrongly coloured frames on the Fold 7. - What is the likely cause? - What should be tried, and in what order? - What in the recipe is wrong or unnecessary?

## 4. The Vulkan API as it applies to this phone (`vulkan`)

Scope: Vulkan 1.3 and 1.4 features, extensions and their status on the phone's drivers, descriptor heaps, present timing, pacing, shaders.

**Q1 (mechanism).** The DirectX 12 probe of 2 December (kit/wine/results) names no GPU driver. With GameNative's overrides removed it reported 'highest feature level: 12_0; shader model 6.6', 'tiled resources tier 2', 'wave ops yes (lanes 64-128)', 11,327 MB of video memory and a 4,805 MB local memory budget. Down to the Vulkan feature or code path behind each number: which driver produced these readings and how do you know, which lines of the file are not measurements at all, and what would vkd3d-proton most likely report on the phone's own Qualcomm driver (512.800.39), and why?

**Q2 (cross-discipline).** On 2 December (14:39, Banana Native F7 build 4, Automatic settings off) the phone reached thermal status 2 at 122 s while Ocarina was still at the title screen, drawing 19 draws a frame with 2.6 ms of GPU time. What heated it? Why is this a Vulkan pipeline problem on this particular driver, why will it come back in full after any One UI update or driver change, and what must the start of run A look like as a result? Would moving Banana Native to a Turnip build reduce the problem?

**Q3 (next build or test).** Goal: before any firmware update erases it, know what Vulkan the phone's own Qualcomm driver (512.800.39) really offers, so that the per-game driver choices and the DXVK/VKD3D plans rest on this phone and not on other phones' One UI 9 lists. What exactly should be read next, how and when? What result do you expect (the extension count with its arithmetic, and the key items present and absent), and why? Which results would change which plan?

**Q4 (trap).** FauxVkDB's profile of the Galaxy Z Fold 7's Qualcomm driver (512.800.64) lists VK_EXT_present_timing, VK_KHR_present_id2 and VK_KHR_present_wait2, and DXVK 3.2 (26 November 2026) uses present timing for its frame pacing. Does the owner's phone have present timing today? Could DXVK 3.2 use it to pace GTA V? Is getting it a reason to install One UI 9?

## 5. Wine, Proton, ARM64EC and FEX (x86 translation) (`wine`)

Scope: GameNative's ARM64EC Proton, F7 Wine and its patches, FEX settings (TSO, Multiblock), ntsync, error 433, what upstream Wine has.

**Q1 (mechanism).** On the Fold 7, Rockstar's own launcher running under GameNative's ARM64EC Proton kept stopping at 'Connecting to Rockstar Games Services'. Its log said the service handshake timed out about half a second after connecting, and the service logged 'Last error: 433' and 'Unhandled message' for every message. Explain the failure down to its cause. What was the 433, and why did fixing it not help? What actually stopped the handshake, and why does that happen on an ARM phone and not on a PC? Why did giving every process exact memory ordering not work either? Which F7 Wine patches does the evidence show to be needed? Give the runs and figures that show each step.

**Q2 (cross-discipline).** GTA V Enhanced has never been started on the Fold 7. The FEX wiki rates it 'Unplayable' on ARM64EC Wine because the game patches its Direct3D 12 function tables. Yet the kit's plan (ENHANCED.md) starts with GameNative's ordinary ARM64EC container. Using what is known about ARM64EC, VKD3D-Proton builds and the phone's GPU drivers, explain why that order is right. Which choices of VKD3D build, Proton build, Wine DLL setting and GPU driver would break it? And why would a quick A/B in DroidDeck with Valve's Proton 11.0-3 mislead?

**Q3 (next build or test).** Goal: a lean F7 Wine for playing GTA V that keeps Rockstar's launcher working, drops the diagnostic patches and gets back GameNative's semaphore-recycling patch (#142). What exactly should be run and built next, and in what order? What result do you expect at each step, and why? How would you check that the build really contains what it should, and how would you measure whether #142 helps? What result would change the plan?

**Q4 (trap).** The Fold 7's kernel has no /dev/ntsync, and the phone cannot be rooted. Earlier reports therefore told the owner to keep WINEESYNC=1 and to A/B 'esync against ntsync' with PROTON_NO_NTSYNC=1. A Gemini report goes further: it says to set NTSYNC_SPIN_ITERS=250 and WINE_FAST_YIELD=1 by default, because spinning 'cuts context switches by about 98%'. On this phone, what does GameNative's Wine actually use to synchronise GTA V's threads, and what should be done with each of these knobs?

## 6. DXVK (Direct3D 8 to 11 on Vulkan) (`dxvk`)

Scope: DXVK's requirements, its paths on tilers, pipeline libraries, descriptor models, frame limiting, versions for GTA V Legacy.

**Q1 (mechanism).** The DirectX 12 probe of 2 December ran in GameNative on the Wrapper with Turnip Gen8 V30 and loaded a native dxgi.dll. It printed video memory 11,327 MB, shared 11,327 MB and a local memory budget of 4,805 MB, with the system at 15,102 MB total and 5,334 MB free. Explain each figure down to the code that produced it. What do the figures prove about which Vulkan driver actually ran? What would a game see on the phone's own Qualcomm driver? And what does DXVK do, and not do, with these numbers during a GTA V session?

**Q2 (cross-discipline).** GameNative's default for GTA V Legacy on this phone is DXVK 2.4.1-gplasync on Turnip Gen8 V30 through the Wrapper, with TU_DEBUG=noconform,nolrz. How much of DXVK's 'tiler path', and of the Adreno 830's 12 MiB tile memory (GMEM), actually works for GTA V on that set-up, and why? Use the answer to predict the planned tests: concurrent binning off on V30, LRZ on (with T30 or Rutabaga), and V38 against V30. What would a DXVK version change add on the tiler side?

**Q3 (next build or test).** Goal: decide whether GTA V Legacy should leave DXVK 2.4.1-gplasync, starting from a reading of what DXVK actually enables on the phone. What is the next DXVK measurement, and what must be in place before it? What should DXVK's log show on Turnip Gen8 V30, and what would differ if the phone's own driver had run? How should the version A/B then be run? What result do you expect, and why? Which results would change the plan?

**Q4 (trap).** As a backup to GameNative's limiter, the owner proposes three steps. First, set the container's DXVK frame-rate field to 30 while GTA V Legacy is on DXVK 2.4.1-gplasync, since only DXVK 3.0 removed DXVK_FRAME_RATE. Second, type VKD3D_FRAME_RATE=30 into Enhanced's container, since vkd3d-proton kept that variable. Third, move later to DXVK 3.2 for its present-timing pacing. Which of these works on this phone, and what should be done instead?

## 7. DirectX 12 through VKD3D-Proton, for GTA V Enhanced (`dx12`)

Scope: Feature levels, tiled resources and sparse binding, shader models and waves, the DirectX 12 probe, Enhanced's start and its ARM64EC hook fix.

**Q1 (mechanism).** The DirectX 12 probe of 2 December (15:38) printed 'create at feature level 11_0 ... 12_2: ok' in both passes and 'highest feature level: 12_0' in both. It showed shader model 6.0 in the first pass and 6.6 in the second. Both passes showed 'rasterizer-ordered views no', tiled resources tier 2 and wave lanes 64-128, and the summary said 'Feature level 12_0 (GTA V Enhanced asks for it): yes'. Explain, down to what VKD3D-Proton and the GPU driver do: (a) which of these lines measure the GPU, which do not, and why; (b) why this set-up lands exactly on 12_0, not 11_1 or 12_1, and why the container must stay at VKD3D Feature Level 12_0; (c) what the phone's own Qualcomm driver 512.800.39 would most likely report, from which evidence, and which run settles it.

**Q2 (cross-discipline).** The probe's DXGI section reads 'Adreno (TM) 830 (), vendor 0x5143, device 0x0001, video memory 11327 MB, shared 11327 MB' and 'local memory budget 4805 MB, in use 0 MB'. Enhanced lists 4,096 MB of video memory. Which layer produces each of these numbers, and from what? Give the arithmetic. What would the phone's own Qualcomm driver show instead, and what do these numbers prove about the probe run? What does this mean for Enhanced on this 16 GB phone under Android: what actually limits memory, what to do before a session, and what does the container's Max Device Memory field do?

**Q3 (next build or test).** Goal: start GTA V Enhanced for the first time on a driver set-up proven to give real feature level 12_0, without wasting the roughly 105 GB download or a cool session. Report 13 (Wine and Proton) says to probe Turnip Gen8 V38 and use it if it passes; the Adreno 830 report keeps V30, the set-up that was tested. Before the download, which probe runs should be done, and which small change to the probe should be built, in what order? What result does each most likely give, and why? Which results would change the plan?

**Q4 (trap).** Someone reads the FEX wiki's GTA V Enhanced entry and the raw Wine and Proton report (13/01) and concludes: 'Enhanced cannot run in GameNative's normal ARM64EC container, because the game hooks Direct3D 12 function tables, that crashes ARM64EC Wine, and no released vkd3d-proton fixes it. So start with x86-64 dxgi/d3d12 DLLs, GameNative's x86-64 process switch or a Box64 container, and for speed import an ARM64EC build of vkd3d-proton, as Gemini's report 10 recommends.' What is wrong with this as of 3 December 2026, and why? What should the first container be, and where does Enhanced's real start risk lie?

## 8. GameNative and Steam: the app, its settings, activation (`gamenative`)

Scope: GameNative's builds and defaults, its settings and menu paths, Steam's CD keys and Rockstar's activation, Valve's full Steam client, the F7 patches.

**Q1 (mechanism).** With Steam Type Normal, Valve's full Steam client starts inside GTA V Legacy's container on the Fold 7 and stays up, yet PlayGTAV.exe never runs, even after about half an hour. Explain why, down to GameNative's code path and Steam's own behaviour, with the numbers from the phone's logs, and say why GameNative's default Headless set-up never runs into this.

**Q2 (cross-discipline).** In official GameNative on the Fold 7, the kit sets the FPS limiter to 30 and keeps Automatic FPS reduction off. The F7 build's patch 0001 rewrites that adaptive cap and makes it step down at thermal headroom 0.80 (it was 0.85 until 2 Dec). Explain: what the official adaptive cap does from a 30 cap and why that is wrong on this phone; what 0001's ladder and heat rules are; what 0.80 means in degrees on this phone and why the step is not at 0.85; why 0001's 120 Hz ladder may never apply with GameNative in front; and which reading would settle the thresholds.

**Q3 (next build or test).** Goal: get GTA V Legacy installed and started once in Valve's full Steam client on the phone, because Rockstar Support's key steps assume the game is installed there. Waiting (route A) failed on 3 Dec. What is the next test, and what is the build after it if that test fails? Give the steps as the app shows them, what you expect at each step and why, what must be true before the build can be trusted, and which results would change the plan.

**Q4 (trap).** Players with the same Steam purchase report that GTA V Legacy's 'Activation Required' goes away after the game is started once through Steam on a Windows PC, and earlier versions of this repository's notes said so too. For the owner's copy: what clears the message, in what order should the owner act, what can the F7 build's Show CD key add, and is there a route that needs no Legacy key at all?

## 9. Android and the phone's firmware as a platform (`android`)

Scope: Firmware and bootloader binary, the locked boot chain, kernel and memory (zram, RAM Plus), what adb and an app can read or change without root, toolchains, profiling.

**Q1 (mechanism).** Banana Native's five-second lines on this Fold 7 read a CPU pair of 1,996 / 1,958 MHz at thermal status 0, although the two clusters top out at 3,532 and 4,473 MHz. Explain the mechanism behind that pair down to the kernel, show from the evidence why it is not a heat step, and say what follows for the start check, for reading the runner's throttle dot, and for what the owner can change without root.

**Q2 (cross-discipline).** Software update offers this SM-F966U1 the newest One UI 9 / Android 17 build (17 Nov 2026, bootloader binary 14). Trace what installing it would change at each layer: the boot chain and rollback, the kernel and vendor side, Qualcomm's GPU driver and Vulkan, Banana Native's pipeline cache, GameNative's custom-driver loading for GTA V, and Android's memory policy. Then give the decision, what to record first, and what would have to be true to change it.

**Q3 (next build or test).** STATE's open item 1 is 'read the phone once, cool'. Lay out the cheapest correct order of reads. Give the arithmetic that turns the phone's thermal thresholds into the kit's and the F7 patches' headroom settings, and the value each read is expected to show and why. Say which outcomes would change the heat-fix settings, the Qualcomm driver-package lead or the profiling plan, and which rules keep the readings usable and publishable.

**Q4 (trap).** Before the first save load in the F7 Banana Native build, the owner asks: should I switch Samsung's RAM Plus off, so the game stops being swapped to storage, the 1 December memory closes stop and the phone runs cooler? What is RAM Plus on this phone, and what does the evidence actually support?

## 10. Switch 2 recompiles and Banana Native (Ocarina of Time) (`switch`)

Scope: Banana Native's architecture and lineage, its settings and frame caps, mesh shading on the Adreno 830, Ocarina's picture faults (flicker, pop-in, gold flashes), the F7 builds.

**Q1 (mechanism).** The owner's three Banana Native F7 sessions of 1 December logged two kinds of lost draws on the Fold 7. The unproven fence flicker is a separate matter. Name both losses and explain each down to the driver and the code path, with the counts each log recorded. Then explain three things: why a lost draw in Kokiri Forest can look sky-coloured or 'gold' instead of simply missing, and how sure that link is; what the F7 builds changed for each loss, and at what cost; and which log readings would make you back out the arena change.

**Q2 (cross-discipline).** In the 1 December F7 logs, the Fold 7's GPU sat at the system's clock cap (443–660 MHz) through the title, menus and loading, while it was busy at most 2.7 ms a frame. Explain why, following the path from Banana Native's GPU clock floor through Qualcomm's driver to Samsung's KGSL kernel. Then answer five more points: - why v0.3.51's 'floor and power hint follow the frame cap' saved nothing on this phone; - why the F7 build did not take upstream's PR #710, even though it turns the floor off; - what patch 0005 does instead, and how its thresholds relate to Ocarina's 60/30/20 frame step; - what a log must show to prove it works; - what it cannot fix, using the 2 December build-4 session.

**Q3 (next build or test).** With Keep cave walls on, the owner still sees fences and wooden things flash in Kokiri Forest on the F7 build. Plan the test that decides two things: what causes the flashing on this phone's driver, and whether Keep cave walls stays on by default in the build after build 4. Cover: - when it runs and under what conditions; - the arms at each spot; - which log line tells a false occlusion zero from real occlusion; - the exact rule for turning Keep cave walls off; - the gain expected if it goes off; - which outcomes would change the plan.

**Q4 (trap).** Ocarina's mesh-shader fallback takes a large share of the GPU frame, and the repository says different things about mesh shaders on the Fold 7's Adreno 830. Which driver gives Ocarina native, hardware mesh shading on this phone? Would switching Banana Native F7 to it recover that cost for run A and the flicker A/B? What should the owner set?

## 11. Measuring and proving a frame-rate floor (`measurement`)

Scope: Frame pacing, late frames, the per-minute floor verdict, valid caps on a 120 Hz panel, what the kit measures and its gaps, A/B design under heat.

**Q1 (mechanism).** Ocarina of Time (Switch 2) in Banana Native at a Frame rate cap of 30 only ever shows a frame for 33.3 ms or 50 ms. Yet the owner's 08:05 log of 1 Dec has a median of 26.6 fps across its five-second windows at thermal status 2, and dense Kokiri village views ran at 20 fps or less in every logged session (8-11 fps on 2 Dec). Explain the mechanism with the phone's own numbers: start from the runner's frame-step rule and go down to the GPU clock steps and the CPU ceiling. Would a cool start alone bring dense views to 30? And light views? Then say what this means for judging a floor run: what one miss costs, what window averages and medians hide, why a single step-down fails the strict test, and which tool would see the step.

**Q2 (cross-discipline).** GTA V in GameNative: the refresh-grid arithmetic favours a 40 cap, while the only measured comparison favours 30. Explain both sides: - what one missed refresh costs at each cap, and at which panel rate; - what GameNative's FPS limiter and Automatic FPS reduction actually do on a Fold 7, and with the kit's patch 0001; - what limits GTA V under translation, and what cold frame rate each cap would need given this phone's sustained share and Samsung's ceiling for the app. Then say how experiment 4 must be run and judged, and what `f7 ab gtav-legacy cap` would get wrong if it were run today.

**Q3 (next build or test).** What is the next measurement that can give this project its first valid 30 fps floor verdict on the Fold 7? Specify: - what must happen before the run, and why the 2 Dec start did not count; - the tools and the two frame sources; - the pass rule, and the void conditions the kit will not catch for you; - the result you expect, with numbers, and what you do not expect; - which outcomes would change the plan.

**Q4 (trap).** GameNative's 'Will it run' pages list GTA V Legacy on the Galaxy Z Fold7 (ten model numbers, SM-F966U1 among them) at a median of 32 FPS over 219 sessions, 67% 'playable', and Enhanced at a median of 108 FPS. A press test showed 'just above 40' on a Snapdragon 8 Elite tablet. Reports 01, 02 and 08, and the kit manifest until 2 Dec, say the in-game VSync Half locks 30. Does GTA V already hold 30 fps on the owner's Fold 7, and should the owner use VSync Half to lock the floor? Say what holds now and what would prove it.

## 12. Software architecture of the project: what to build and what not (`architecture`)

Scope: The thin shell versus one app, the kit, patches against upstream apps, licences (GPL), the do-not-build list, design patterns worth copying.

**Q1 (mechanism).** Banana Native F7 is a second app installed beside the official one. Why could it run Ocarina from the official app's exported pack with no new Prepare, yet its first save load on 1 December froze for tens of seconds and was closed by Android? And why did build 4 reach thermal status 2 on 2 December while still at the title screen? Trace both to how the app and its data are split, with the numbers, and say what rule follows for testing and for updates.

**Q2 (cross-discipline).** The shell is meant to carry one heat-and-frame-cap policy to GameNative F7, Banana Native F7 and Dolphin. Which parts can it apply from outside the engines without root, and which must live inside each engine? What caps and heat marks does each engine use today, and where do they disagree with each other and with the phone's evidence? Which levers are dead ends on this phone?

**Q3 (next build or test).** Route B for GTA V Legacy needs the project's GameNative F7 APK, the one with all five patches, including 0005's Steam manifest for the redistributables. What has to happen, and in what order, before Legacy is downloaded again inside that app? What do you expect at each gate and at the end, and why? What result would change the plan?

**Q4 (trap).** Is Banana Native MIT code with one bundled GPL-3.0-or-later Ryujinx shader translator? Say what the answer means for the project's own Banana Native build, for what must be published with each of its APKs, and for the thin shell's licence.

## 13. Dolphin, NFL Street Reborn and the native ports (`dolphin`)

Scope: Dolphin on the Adreno 830 (drivers, versions, settings), NFL Street Reborn's route, Ship of Harkinian and other recompiled ports, the day-one ladder.

**Q1 (mechanism).** On the owner's Fold 7, whose Qualcomm driver reports 0x80320027, Dolphin 2609b applies a colour-shader workaround. The Dolphin installed on the phone (2603a) does not, and neither does 2609a. Explain the mechanism: - What is the bug? - How does Dolphin decide that this phone's driver is affected, on each backend? - Why could 2609a not apply the workaround even on Vulkan? - What does each shader compilation mode do about the bug, and at what cost? - What changes in Dolphin's driver handling when a Turnip A8xx is loaded through the GPU Driver item? - How strong is the evidence that this phone shows the bug at all?

**Q2 (cross-discipline).** The owner wants to play the N64 Ocarina of Time on the Fold 7 through OoT: Recompiled v0.6.2 instead of Ship of Harkinian. Using the day-one ladder, answer: 1. Which rung applies, and why are the rungs above it unavailable or manual? 2. Which GameNative graphics set-up would you use (driver and VKD3D feature level)? 3. What does the 2 December DirectX 12 probe prove for this game, and what does it not prove? 4. Where do the CPU and GPU costs lie? 5. What is the fallback?

**Q3 (next build or test).** Goal: decide whether NFL Street Reborn can hold 60 fps for a full 30-minute session on the bare Fold 7 in Dolphin, and at which resolution and with which driver. Answer: 1. What are the next tests, in order, with their exact set-up and measuring rules? 2. What do you expect before running them, and why? Give labelled numbers. 3. Which results would change the plan?

**Q4 (trap).** Is NFL Street Reborn 3.0 known to run offline in stock Dolphin for Android? To get a clean 60 fps on the Fold 7, should the owner (a) switch Dolphin to a custom Turnip that carries Mesa's KGSL sync fix, or (b) have the project build Reborn's own Dolphin fork for arm64-v8a? Give the current position on each, with its evidence, and the next step.

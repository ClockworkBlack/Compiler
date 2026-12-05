# Chain index: chain-inbox/2026-12-04-queue

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 147; cited by the chain: 0; not cited: 147.
- Sections: 0; in the chain: 0; not cited yet: 0.
- The same list for a program, none here: 0 ready to fold in, 0 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 0 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: The queue of 4 December, staged for the chain
- `chain-inbox-2026-12-04-fold7-runs-link5.md`: chain-inbox/2026-12-04-fold7-runs, link 5: the phone's heat table, run A and run E (3–4 Dec)
- `chain-inbox-2026-12-04-merged-branches-link16.md`: chain-inbox/2026-12-04-merged-branches, link 16: facts from the branches merged on 4 December
- `expert-dolphin-link1.md`: expert/dolphin, link 19 (queued under link 1): Dolphin's asynchronous shader compiler
- `expert-dolphin-link11.md`: expert/dolphin, link 19 (queued under link 11): Dolphin's Vulkan start-up, its driver-bug table and the 2026 driver work
- `expert-dolphin-link12.md`: expert/dolphin, link 19 (queued under link 12): how Dolphin tells Qualcomm's driver from Turnip on the Fold 7
- `expert-dolphin-link16.md`: expert/dolphin, link 19 (queued under link 16): building Dolphin for Android, its invariants and a dependency update
- `expert-dolphin-link17-01.md`: expert/dolphin, link 19 (queued under link 17, part 1): Dolphin's threads, JIT settings, fastmem, shader modes, texture cache and metrics
- `expert-dolphin-link17-02.md`: expert/dolphin, link 19 (queued under link 17, part 2): Dolphin's driver loading, thread settings, the Android app's lifecycle and settings, and the config layers
- `expert-dolphin-link17-03.md`: expert/dolphin, link 19 (queued under link 17, part 3): Dolphin's game defaults, host settings table, frame-time log, release contents and the AI limits
- `expert-dolphin-link19-01.md`: expert/dolphin, link 19, part 1: Dolphin's tree, build, contribution rules and boot sequence
- `expert-dolphin-link19-02.md`: expert/dolphin, link 19, part 2: Dolphin's pause and stop, cross-thread rules, CoreTiming, save states and the JIT's analyser
- `expert-dolphin-link19-03.md`: expert/dolphin, link 19: the JIT's block cache, code memory and JitArm64's host-side machinery
- `expert-dolphin-link19-04.md`: expert/dolphin, link 19: JitArm64's host checks and history; VideoCommon's start-up, threads and back-end contract
- `expert-dolphin-link19-05.md`: expert/dolphin, link 19: VideoCommon's config latching, batching, shader caches, copies and presentation; the Vulkan back end's shape
- `expert-dolphin-link19-06.md`: expert/dolphin, link 19: Dolphin's Vulkan back end at work (submission, passes on a tiler, caches, the Android swap chain) and the Android Gradle project
- `expert-dolphin-link19-07.md`: expert/dolphin, link 19: Dolphin for Android's start-up, JNI, threads, storage, input, platform hooks and launch; where its config files live and how a game's INI is matched
- `expert-dolphin-link19-08.md`: expert/dolphin, link 19: game-INI pitfalls and checks; Dolphin's tests, logs, recorders, debugger, tools, fault-finding on the phone, bisecting and bug reports
- `expert-dolphin-link19-09.md`: expert/dolphin, link 19: the end of the testing note, and Dolphin in 2026: releases, the Android app's year, the JIT, video, core threads, build, security, policy and open pull requests
- `expert-dolphin-link19-10.md`: expert/dolphin, link 19: the end of the 2026 note, the recipes for host-side changes, and the folder's index
- `expert-dolphin-link3.md`: expert/dolphin, link 19 (queued under link 3): Dolphin's configuration layers and their precedence
- `expert-dolphin-link4.md`: expert/dolphin, link 4: Dolphin's licences and file headers
- `expert-dolphin-link5.md`: expert/dolphin, link 19 (queued under link 5): Dolphin's throttle, speed limit and audio pacing
- `expert-dxvk-link11.md`: expert/dxvk, link 11: how DXVK negotiates with a driver, and what it does differently on Qualcomm's own driver
- `expert-dxvk-link12.md`: expert/dxvk, link 12: what DXVK expects of Turnip: memory, Direct3D 9 paths, required extensions and the watch list
- `expert-dxvk-link13.md`: expert/dxvk, link 13: building DXVK as ARM64X for an ARM64EC Wine, and how DXVK lands in a Wine prefix
- `expert-dxvk-link14-01.md`: expert/dxvk, link 14: DXVK's tree, build, shared utility code and how changes are made
- `expert-dxvk-link14-02.md`: expert/dxvk, link 14: DXVK's CS thread, render passes, flushes and submission on a tiler
- `expert-dxvk-link14-03.md`: expert/dxvk, link 14: DXVK's allocator, resources, staging and samplers on a one-heap phone
- `expert-dxvk-link14-04.md`: expert/dxvk, link 14: DXVK's descriptors, shader cache and pipeline paths, and where a draw still stalls
- `expert-dxvk-link14-05.md`: expert/dxvk, link 14: DXVK's compile workers on a tiler, its pipeline checks, and dxbc-spirv's options and shader math on Turnip
- `expert-dxvk-link14-06.md`: expert/dxvk, link 14: dxbc-spirv's robustness and tessellation rules, its tools, and the Direct3D 11 front end's device, binding and state objects
- `expert-dxvk-link14-07.md`: expert/dxvk, link 14: DXVK's Direct3D 11 mapping, flushes, stubs, DXGI and options, and the Direct3D 9 front end's identity on an Adreno
- `expert-dxvk-link14-08.md`: expert/dxvk, link 14: DXVK's Direct3D 9 locking, formats and options, and the path of one presented frame
- `expert-dxvk-link14-09.md`: expert/dxvk, link 14: DXVK's frame-rate limiter, present timing, HUD and the device gate at the pin
- `expert-dxvk-link14-10.md`: expert/dxvk, link 14: DXVK's driver adaptations, tiler paths, configuration rules, environment variables and logs
- `expert-dxvk-link14-11.md`: expert/dxvk, link 14: DXVK's testing gaps, and its releases from 2.5 to the pin, read against the phone
- `expert-dxvk-link14-12.md`: expert/dxvk, link 14: reading DXVK 2.4.1 against the pin, the gplasync fork, and upstream's change recipes
- `expert-dxvk-link14-13.md`: expert/dxvk, link 14: DXVK's thread and presenter fixes, its bug taxonomy, hand-over rules, and the folder index
- `expert-dxvk-link4.md`: expert/dxvk, link 4: DXVK's licence and the third-party code in its tree
- `expert-fex-link10.md`: expert/fex, link 13 (indexed as link 10): FEX's vDSO thunks and gdb stub in its Linux mode
- `expert-fex-link11.md`: expert/fex, link 13 (indexed as link 11): FEX's 2026 vector work, SVE256 and new x86 extensions
- `expert-fex-link13-01.md`: expert/fex, link 13: FEX's tree, build, configuration layers, host features and releases
- `expert-fex-link13-02.md`: expert/fex, link 13: how FEX decodes x86 code and chooses memory ordering, and the tail of its configuration file
- `expert-fex-link13-03.md`: expert/fex, link 13: FEX's decoder tail, its IR, the emitter and the pass pipeline
- `expert-fex-link13-04.md`: expert/fex, link 13: FEX's IR pitfalls and its ARM64 back end (registers, calls, block caches, code buffers)
- `expert-fex-link13-05.md`: expert/fex, link 13: checking FEX's back end, and FEX's flags, x87, vectors, MXCSR and CPUID
- `expert-fex-link13-06.md`: expert/fex, link 13: FEX's memory model: TSO options and code, unaligned atomics, SMC, signals, threads, 32-bit space
- `expert-fex-link13-07.md`: expert/fex, link 13: FEX's code caches (disk cache and AOT cache), lookup costs, profiling and accuracy-for-speed options
- `expert-fex-link13-08.md`: expert/fex, link 13: the code caches still in flux, and FEX's Linux user mode (loader, server, system calls, memory, threads, seccomp, thunks)
- `expert-fex-link13-09.md`: expert/fex, link 13: FEX's two Windows modules under Wine (ARM64EC and WOW64)
- `expert-fex-link13-10.md`: expert/fex, link 13: what FEX's tests prove, and how to corner a FEX fault on the phone
- `expert-fex-link13-11.md`: expert/fex, link 13: FEX in 2026, release by release, and what a FEX-2611 build lacks
- `expert-fex-link13-12.md`: expert/fex, link 13: what to watch on the phone's FEX path, and how FEX's developers make changes
- `expert-fex-link13-13.md`: expert/fex, link 13: the classes of real FEX fixes, the two checklists, and the folder's index
- `expert-fex-link3.md`: expert/fex, link 13 (indexed as link 3): FEX's test runners and the CPU class an 8 Elite falls into
- `expert-link0.md`: expert, link 0: the expert notes' rules of evidence and exclusions
- `expert-link12.md`: expert, link 12: how settings reach each layer, how each project names the Adreno 830, and Turnip's flags in the container
- `expert-link13.md`: expert, link 13: FEX's two Wine modules, its defaults, and the Turnip option FEX sets by itself
- `expert-link14.md`: expert, link 14: DXVK's rules for AI help, what DXVK at the pin needs from a driver, and the stack's invariants
- `expert-mesa-link11-01.md`: expert/mesa, links 11 and 12: Turnip's KGSL back end, its memory and limits, and the Adreno 830's device entry
- `expert-mesa-link11-02.md`: expert/mesa, link 11: device loss, Mesa's 2026 releases for the A830, the KGSL back end and the Android allow list
- `expert-mesa-link12-01.md`: expert/mesa, link 12: Mesa's tree, build options, CI and stable releases, as they bear on a Turnip package for the phone
- `expert-mesa-link12-02.md`: expert/mesa, link 12: Mesa's CI terms, and how a Turnip change gets into Mesa
- `expert-mesa-link12-03.md`: expert/mesa, link 12: NIR, the shader IR Turnip compiles through, and what a release Turnip leaves out
- `expert-mesa-link12-04.md`: expert/mesa, link 12: Mesa's common Vulkan runtime under Turnip: dispatch, state, submission on KGSL, caches and WSI
- `expert-mesa-link12-05.md`: expert/mesa, link 12: Turnip's architecture on KGSL: device set-up, submission, drirc, TU_DEBUG, tracing and command streams
- `expert-mesa-link12-06.md`: expert/mesa, link 12: Turnip's draw state, pipelines, shaders, descriptors and draws, and how a render pass is recorded
- `expert-mesa-link12-07.md`: expert/mesa, link 12: Turnip's GMEM and sysmem choice, the autotuner, binning, LRZ and DXVK's render passes
- `expert-mesa-link12-08.md`: expert/mesa, link 12: Turnip's UBWC, image layout, formats, copies and sampling, and the ir3 compiler's front half
- `expert-mesa-link12-09.md`: expert/mesa, link 12: ir3 on the Adreno 830, and the device table that feeds it
- `expert-mesa-link12-10.md`: expert/mesa, link 12: the A8xx register and packet layer, and how Turnip's switches and logs behave on a phone
- `expert-mesa-link12-11.md`: expert/mesa, link 12: Turnip's tests and bisecting, and what each 2026 Mesa release brought the A830
- `expert-mesa-link12-12.md`: expert/mesa, link 12: Mesa outside the tree, and the routine Turnip changes that decide what a build has
- `expert-mesa-link12-13.md`: expert/mesa, link 12: Turnip and ir3 bugs counted, and the late-2026 fixes no driver in use carries
- `expert-mesa-link12-14.md`: expert/mesa, link 12: how a Turnip package reaches the phone, what its build hides, and the folder's index
- `expert-mesa-link2.md`: expert/mesa, link 12 (queued under link 2): NIR's metadata contract and Turnip's IO lowering
- `research-12-fold7-heat-fix-link5.md`: research/12-fold7-heat-fix, link 5: the 1 December sessions and what not to do
- `research-13-banana-native-link11.md`: research/13-banana-native, link 11: the "Recommended" rows and Qualcomm's 512.800 line
- `research-13-banana-native-link18.md`: research/13-banana-native, link 18: Banana Native's engine patterns read in its source
- `research-13-fold7-firmware-and-android-link10.md`: research/13-fold7-firmware-and-android, link 10: firmware files, support dates, One UI's layers and Samsung's SDK
- `research-13-measurement-gaps-link11.md`: research/13-measurement-gaps, link 11: reading the GPU clock and its cap without root
- `research-13-measurement-gaps-link5.md`: research/13-measurement-gaps, link 5: error bars on the heat numbers and the CPU's share of the heat
- `research-13-measurement-gaps-link7.md`: research/13-measurement-gaps, link 7: the bottom line of the measurement-gaps study
- `research-13-measurement-gaps-link9.md`: research/13-measurement-gaps, link 9: how the study maps onto the research chain
- `research-13-wine-proton-link10.md`: research/13-wine-proton, link 10: Samsung DeX with GameNative
- `research-13-wine-proton-link13.md`: research/13-wine-proton, link 13: Wine, Proton, FEX, Box64 and graphics-layer versions to December 2026
- `research-adreno-830-link10.md`: research/adreno-830, link 10: the Fold 7 GPU bin's voltage corners and boot level
- `research-adreno-830-link11.md`: research/adreno-830, link 11: observability nodes, power points, the wrapper's variables and DXVK 3's cache path
- `research-adreno-830-link12.md`: research/adreno-830, link 12: custom drivers, Turnip's switches and the probe's reading
- `research-adreno-830-link14.md`: research/adreno-830, link 14: GTA V Legacy's DXVK settings on the Adreno 830
- `research-adreno-830-link15.md`: research/adreno-830, link 15: GTA V Enhanced's DirectX 12 settings and the 12_2 trap
- `research-adreno-830-link18.md`: research/adreno-830, link 18: Banana Native's driver choice and Turnip switches
- `research-adreno-830-link19.md`: research/adreno-830, link 19: Dolphin's driver menu and what other emulators found on the Adreno 830
- `research-adreno-830-link5.md`: research/adreno-830, link 5: the power note's corrections to the heat reports
- `research-fps-link10.md`: research/fps, link 10: day-one reads, charging, memory, process limits and the firmware
- `research-fps-link11.md`: research/fps, link 11: frame generation and upscaling, the memory-map table, and old driver claims
- `research-fps-link13.md`: research/fps, link 13: GTA V's container, the stack's levers and the translation stack's open questions
- `research-fps-link14.md`: research/fps, link 14: DXVK's memory values in GameNative, and the DXVK and VKD3D versions
- `research-fps-link16.md`: research/fps, link 16: GTA V Enhanced in GameNative, the summary, and frame generation in brief
- `research-fps-link17.md`: research/fps, link 17: GTA V's in-game settings, scaling, and Banana Native's memory settings
- `research-fps-link18.md`: research/fps, link 18: Banana Native's settings, memory on 12 and 16 GB, pacing and driver claims
- `research-fps-link5-01.md`: research/fps, link 5: the start-cool routine, the reviewers' throttling data and the watt budget
- `research-fps-link5-02.md`: research/fps, link 5: telling heat from policy, posture, and the tools and open questions of a floor run
- `research-fps-link7-01.md`: research/fps, link 7: what to expect, the experiments, and the adaptive caps
- `research-fps-link7-02.md`: research/fps, link 7: counting, memory, the floor's definition and order, and the earlier ledgers
- `research-fps-link8.md`: research/fps, link 8: GTA V Enhanced's first test and the launcher's helper memory
- `research-gamenative-link10.md`: research/gamenative, link 10: Android 17 and One UI 9 for GameNative
- `research-gamenative-link11.md`: research/gamenative, link 11: components for the Adreno 830, and where drivers come from
- `research-gamenative-link12.md`: research/gamenative, link 12: Samsung-only driver rules that do not reach the Fold 7
- `research-gamenative-link13.md`: research/gamenative, link 13: components to add, the anti-cheat mode's limits, and upstream Proton
- `research-gamenative-link16.md`: research/gamenative, link 16: features, caches, help, branches and the track's short answer
- `research-gamenative-link17.md`: research/gamenative, link 17: GameNative's audio drivers
- `research-gamenative-link5.md`: research/gamenative, link 5: trying GameNative's anti-cheat mode on a cool phone
- `research-gamenative-link8.md`: research/gamenative, link 8: stores, launchers, accounts and saves in GameNative
- `research-link11.md`: research, link 11: STATE.md's GPU and driver summary, checked against the log and Mesa
- `research-link13.md`: research, link 13: the Thor's GTA V container, round 4 and the source check
- `research-link16.md`: research, link 16: the fold-ins, the exam and the desk reads of open items
- `research-link5.md`: research, link 5: the audit's stale fixes of 3 Dec (night), read against the logs and run A
- `research-memory-maps-link10.md`: research/memory-maps, link 10: the kernel's map limit on the Fold 7, and how to read it
- `research-memory-maps-link11.md`: research/memory-maps, link 11: why the driver's maps never merge, and what each new thing costs
- `research-memory-maps-link18.md`: research/memory-maps, link 18: what fills Banana Native's maps on the Fold 7, and how to watch it
- `research-memory-maps-link3.md`: research/memory-maps, link 3: the Banana Native upstream sources behind the map figures
- `research-objects-link6.md`: research/objects, link 6: the gold flash's open questions
- `research-pool-link0.md`: research/pool, link 0: how far to trust each pool line
- `research-turnip-adreno830-link11.md`: research/turnip-adreno830, link 11: what each app offers, two tracker issues, and the Mesa merge requests to follow
- `research-turnip-adreno830-link12.md`: research/turnip-adreno830, link 12: the A830 in Mesa, Mesa's open A830 issues, Termux, and the probe's driver checks
- `research-turnip-adreno830-link19.md`: research/turnip-adreno830, link 19: Ship of Harkinian and the driver choice
- `research-upstream-dxvk-link11.md`: research/upstream-dxvk, link 11: DXVK's version and feature gate, as the phone's drivers meet it
- `research-upstream-dxvk-link13.md`: research/upstream-dxvk, link 13: how DXVK is deployed in Wine and Proton, Proton 11's DXVK, and reporting upstream
- `research-upstream-dxvk-link14-01.md`: research/upstream-dxvk, link 14 (part 1): DXVK's project, layers, threads, queues, command stream, render passes, barriers, submission and allocator
- `research-upstream-dxvk-link14-02.md`: research/upstream-dxvk, link 14 (part 2): DXVK's allocator, memory types, images, sparse pages, staging, and the dxbc-spirv shader compiler
- `research-upstream-dxvk-link14-03.md`: research/upstream-dxvk, link 14 (part 3): pipeline objects and refused fast links, the binding models, push data and samplers, and the present blit, Reflex and HDR
- `research-upstream-dxvk-link14-04.md`: research/upstream-dxvk, link 14 (part 4): fullscreen and pacing checks, Direct3D 11's feature levels, contexts and map paths, and DXGI's adapters, IDs, memory and options
- `research-upstream-dxvk-link14-05.md`: research/upstream-dxvk, link 14 (part 5): Direct3D 9 and 8, the HUD, app profiles, and how DXVK is built and packaged
- `research-upstream-dxvk-link14-06.md`: research/upstream-dxvk, link 14 (part 6): Windows, debugging and capture, DXVK's own performance costs, its forks and Android packaging, the Fold 7 summary, and the track's ledger
- `research-upstream-dxvk-link4.md`: research/upstream-dxvk, link 4 (belongs to link 14): DXVK's pipeline-library path, its lifetime options, the state cache and async
- `research-vulkan-link10.md`: research/vulkan, link 10: present timing, present modes and GL on Vulkan
- `research-vulkan-link11-01.md`: research/vulkan, link 11: the Vulkan versions, Roadmap 2026 and the 2025–2026 extensions, against the phone's drivers
- `research-vulkan-link11-02.md`: research/vulkan, link 11: descriptor heaps, present IDs, shaders and drivers, against the phone's drivers
- `research-vulkan-link11-03.md`: research/vulkan, link 11: what the Adreno 830's drivers lack, and the report's verdicts for the Fold 7
- `research-vulkan-link12.md`: research/vulkan, link 12: Mesa release by release, tiler rules, and the short list for translated games
- `research-vulkan-link13.md`: research/vulkan, link 13: the translation layers in short, and what they mean for the Fold 7
- `research-vulkan-link14.md`: research/vulkan, link 14: DXVK 3.x and its presentation, release notes and memory on the phone
- `research-vulkan-link15.md`: research/vulkan, link 15: the heap model, HLSL and the shader translators
- `research-vulkan-link18.md`: research/vulkan, link 18: upscaling, frame generation and shader-compile cost
- `research-vulkan-link5.md`: research/vulkan, link 5: pacing, clocks and heat in the playbook

## Files

### README.md

- **Title:** The queue of 4 December, staged for the chain
- **Labels used:** [F7] [F7-other] [8E] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** the summary of this folder's slice files (not in the chain yet)

### chain-inbox-2026-12-04-fold7-runs-link5.md

- **Title:** chain-inbox/2026-12-04-fold7-runs, link 5: the phone's heat table, run A and run E (3–4 Dec)
- **Labels used:** [F7] [vendor] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 6 sections read; staged 39 data, 7 logic, 3 open items (not in the chain yet)

### chain-inbox-2026-12-04-merged-branches-link16.md

- **Title:** chain-inbox/2026-12-04-merged-branches, link 16: facts from the branches merged on 4 December
- **Labels used:** [F7] [8E] [doc] [vendor] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 15 data, 3 logic, 4 open items (not in the chain yet)

### expert-dolphin-link1.md

- **Title:** expert/dolphin, link 19 (queued under link 1): Dolphin's asynchronous shader compiler
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 8 data, 1 logic, 0 open items (not in the chain yet)

### expert-dolphin-link11.md

- **Title:** expert/dolphin, link 19 (queued under link 11): Dolphin's Vulkan start-up, its driver-bug table and the 2026 driver work
- **Labels used:** [8E] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 7 sections read; staged 26 data, 3 logic, 2 open items (not in the chain yet)

### expert-dolphin-link12.md

- **Title:** expert/dolphin, link 19 (queued under link 12): how Dolphin tells Qualcomm's driver from Turnip on the Fold 7
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 3 sections read; staged 7 data, 1 logic, 1 open items (not in the chain yet)

### expert-dolphin-link16.md

- **Title:** expert/dolphin, link 19 (queued under link 16): building Dolphin for Android, its invariants and a dependency update
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 13 data, 1 logic, 0 open items (not in the chain yet)

### expert-dolphin-link17-01.md

- **Title:** expert/dolphin, link 19 (queued under link 17, part 1): Dolphin's threads, JIT settings, fastmem, shader modes, texture cache and metrics
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 17 sections read; staged 44 data, 3 logic, 1 open items (not in the chain yet)

### expert-dolphin-link17-02.md

- **Title:** expert/dolphin, link 19 (queued under link 17, part 2): Dolphin's driver loading, thread settings, the Android app's lifecycle and settings, and the config layers
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 17 sections read; staged 28 data, 2 logic, 1 open items (not in the chain yet)

### expert-dolphin-link17-03.md

- **Title:** expert/dolphin, link 19 (queued under link 17, part 3): Dolphin's game defaults, host settings table, frame-time log, release contents and the AI limits
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 15 sections read; staged 20 data, 2 logic, 1 open items (not in the chain yet)

### expert-dolphin-link19-01.md

- **Title:** expert/dolphin, link 19, part 1: Dolphin's tree, build, contribution rules and boot sequence
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 18 data, 1 logic, 1 open items (not in the chain yet)

### expert-dolphin-link19-02.md

- **Title:** expert/dolphin, link 19, part 2: Dolphin's pause and stop, cross-thread rules, CoreTiming, save states and the JIT's analyser
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 17 data, 2 logic, 1 open items (not in the chain yet)

### expert-dolphin-link19-03.md

- **Title:** expert/dolphin, link 19: the JIT's block cache, code memory and JitArm64's host-side machinery
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 42 data, 4 logic, 3 open items (not in the chain yet)

### expert-dolphin-link19-04.md

- **Title:** expert/dolphin, link 19: JitArm64's host checks and history; VideoCommon's start-up, threads and back-end contract
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 33 data, 3 logic, 1 open items (not in the chain yet)

### expert-dolphin-link19-05.md

- **Title:** expert/dolphin, link 19: VideoCommon's config latching, batching, shader caches, copies and presentation; the Vulkan back end's shape
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 39 data, 3 logic, 2 open items (not in the chain yet)

### expert-dolphin-link19-06.md

- **Title:** expert/dolphin, link 19: Dolphin's Vulkan back end at work (submission, passes on a tiler, caches, the Android swap chain) and the Android Gradle project
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 33 data, 3 logic, 2 open items (not in the chain yet)

### expert-dolphin-link19-07.md

- **Title:** expert/dolphin, link 19: Dolphin for Android's start-up, JNI, threads, storage, input, platform hooks and launch; where its config files live and how a game's INI is matched
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 29 data, 3 logic, 1 open items (not in the chain yet)

### expert-dolphin-link19-08.md

- **Title:** expert/dolphin, link 19: game-INI pitfalls and checks; Dolphin's tests, logs, recorders, debugger, tools, fault-finding on the phone, bisecting and bug reports
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 26 data, 3 logic, 1 open items (not in the chain yet)

### expert-dolphin-link19-09.md

- **Title:** expert/dolphin, link 19: the end of the testing note, and Dolphin in 2026: releases, the Android app's year, the JIT, video, core threads, build, security, policy and open pull requests
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 23 data, 3 logic, 1 open items (not in the chain yet)

### expert-dolphin-link19-10.md

- **Title:** expert/dolphin, link 19: the end of the 2026 note, the recipes for host-side changes, and the folder's index
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 21 data, 3 logic, 1 open items (not in the chain yet)

### expert-dolphin-link3.md

- **Title:** expert/dolphin, link 19 (queued under link 3): Dolphin's configuration layers and their precedence
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 8 data, 2 logic, 1 open items (not in the chain yet)

### expert-dolphin-link4.md

- **Title:** expert/dolphin, link 4: Dolphin's licences and file headers
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 5 data, 1 logic, 0 open items (not in the chain yet)

### expert-dolphin-link5.md

- **Title:** expert/dolphin, link 19 (queued under link 5): Dolphin's throttle, speed limit and audio pacing
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 11 data, 1 logic, 1 open items (not in the chain yet)

### expert-dxvk-link11.md

- **Title:** expert/dxvk, link 11: how DXVK negotiates with a driver, and what it does differently on Qualcomm's own driver
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 4 sections read; staged 9 data, 2 logic, 1 open items (not in the chain yet)

### expert-dxvk-link12.md

- **Title:** expert/dxvk, link 12: what DXVK expects of Turnip: memory, Direct3D 9 paths, required extensions and the watch list
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 7 sections read; staged 12 data, 3 logic, 2 open items (not in the chain yet)

### expert-dxvk-link13.md

- **Title:** expert/dxvk, link 13: building DXVK as ARM64X for an ARM64EC Wine, and how DXVK lands in a Wine prefix
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 6 data, 2 logic, 1 open items (not in the chain yet)

### expert-dxvk-link14-01.md

- **Title:** expert/dxvk, link 14: DXVK's tree, build, shared utility code and how changes are made
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 22 data, 3 logic, 1 open items (not in the chain yet)

### expert-dxvk-link14-02.md

- **Title:** expert/dxvk, link 14: DXVK's CS thread, render passes, flushes and submission on a tiler
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 34 data, 4 logic, 2 open items (not in the chain yet)

### expert-dxvk-link14-03.md

- **Title:** expert/dxvk, link 14: DXVK's allocator, resources, staging and samplers on a one-heap phone
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 21 data, 4 logic, 1 open items (not in the chain yet)

### expert-dxvk-link14-04.md

- **Title:** expert/dxvk, link 14: DXVK's descriptors, shader cache and pipeline paths, and where a draw still stalls
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 26 data, 3 logic, 2 open items (not in the chain yet)

### expert-dxvk-link14-05.md

- **Title:** expert/dxvk, link 14: DXVK's compile workers on a tiler, its pipeline checks, and dxbc-spirv's options and shader math on Turnip
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 17 data, 4 logic, 2 open items (not in the chain yet)

### expert-dxvk-link14-06.md

- **Title:** expert/dxvk, link 14: dxbc-spirv's robustness and tessellation rules, its tools, and the Direct3D 11 front end's device, binding and state objects
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 18 data, 3 logic, 2 open items (not in the chain yet)

### expert-dxvk-link14-07.md

- **Title:** expert/dxvk, link 14: DXVK's Direct3D 11 mapping, flushes, stubs, DXGI and options, and the Direct3D 9 front end's identity on an Adreno
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 21 data, 3 logic, 1 open items (not in the chain yet)

### expert-dxvk-link14-08.md

- **Title:** expert/dxvk, link 14: DXVK's Direct3D 9 locking, formats and options, and the path of one presented frame
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 19 data, 3 logic, 2 open items (not in the chain yet)

### expert-dxvk-link14-09.md

- **Title:** expert/dxvk, link 14: DXVK's frame-rate limiter, present timing, HUD and the device gate at the pin
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 30 data, 6 logic, 3 open items (not in the chain yet)

### expert-dxvk-link14-10.md

- **Title:** expert/dxvk, link 14: DXVK's driver adaptations, tiler paths, configuration rules, environment variables and logs
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 30 data, 4 logic, 2 open items (not in the chain yet)

### expert-dxvk-link14-11.md

- **Title:** expert/dxvk, link 14: DXVK's testing gaps, and its releases from 2.5 to the pin, read against the phone
- **Labels used:** [other] [doc] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 20 data, 4 logic, 2 open items (not in the chain yet)

### expert-dxvk-link14-12.md

- **Title:** expert/dxvk, link 14: reading DXVK 2.4.1 against the pin, the gplasync fork, and upstream's change recipes
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 15 data, 3 logic, 1 open items (not in the chain yet)

### expert-dxvk-link14-13.md

- **Title:** expert/dxvk, link 14: DXVK's thread and presenter fixes, its bug taxonomy, hand-over rules, and the folder index
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 15 sections read; staged 6 data, 2 logic, 0 open items (not in the chain yet)

### expert-dxvk-link4.md

- **Title:** expert/dxvk, link 4: DXVK's licence and the third-party code in its tree
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 3 data, 1 logic, 0 open items (not in the chain yet)

### expert-fex-link10.md

- **Title:** expert/fex, link 13 (indexed as link 10): FEX's vDSO thunks and gdb stub in its Linux mode
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 2 data, 1 logic, 1 open items (not in the chain yet)

### expert-fex-link11.md

- **Title:** expert/fex, link 13 (indexed as link 11): FEX's 2026 vector work, SVE256 and new x86 extensions
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 4 data, 1 logic, 1 open items (not in the chain yet)

### expert-fex-link13-01.md

- **Title:** expert/fex, link 13: FEX's tree, build, configuration layers, host features and releases
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 16 data, 3 logic, 1 open items (not in the chain yet)

### expert-fex-link13-02.md

- **Title:** expert/fex, link 13: how FEX decodes x86 code and chooses memory ordering, and the tail of its configuration file
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 15 data, 3 logic, 1 open items (not in the chain yet)

### expert-fex-link13-03.md

- **Title:** expert/fex, link 13: FEX's decoder tail, its IR, the emitter and the pass pipeline
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 30 data, 3 logic, 2 open items (not in the chain yet)

### expert-fex-link13-04.md

- **Title:** expert/fex, link 13: FEX's IR pitfalls and its ARM64 back end (registers, calls, block caches, code buffers)
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 32 data, 4 logic, 2 open items (not in the chain yet)

### expert-fex-link13-05.md

- **Title:** expert/fex, link 13: checking FEX's back end, and FEX's flags, x87, vectors, MXCSR and CPUID
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 31 data, 4 logic, 3 open items (not in the chain yet)

### expert-fex-link13-06.md

- **Title:** expert/fex, link 13: FEX's memory model: TSO options and code, unaligned atomics, SMC, signals, threads, 32-bit space
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 26 data, 4 logic, 1 open items (not in the chain yet)

### expert-fex-link13-07.md

- **Title:** expert/fex, link 13: FEX's code caches (disk cache and AOT cache), lookup costs, profiling and accuracy-for-speed options
- **Labels used:** [other] [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 29 data, 3 logic, 1 open items (not in the chain yet)

### expert-fex-link13-08.md

- **Title:** expert/fex, link 13: the code caches still in flux, and FEX's Linux user mode (loader, server, system calls, memory, threads, seccomp, thunks)
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 26 data, 2 logic, 2 open items (not in the chain yet)

### expert-fex-link13-09.md

- **Title:** expert/fex, link 13: FEX's two Windows modules under Wine (ARM64EC and WOW64)
- **Labels used:** [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 48 data, 5 logic, 2 open items (not in the chain yet)

### expert-fex-link13-10.md

- **Title:** expert/fex, link 13: what FEX's tests prove, and how to corner a FEX fault on the phone
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 27 data, 3 logic, 2 open items (not in the chain yet)

### expert-fex-link13-11.md

- **Title:** expert/fex, link 13: FEX in 2026, release by release, and what a FEX-2611 build lacks
- **Labels used:** [other] [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 30 data, 3 logic, 2 open items (not in the chain yet)

### expert-fex-link13-12.md

- **Title:** expert/fex, link 13: what to watch on the phone's FEX path, and how FEX's developers make changes
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 20 data, 2 logic, 0 open items (not in the chain yet)

### expert-fex-link13-13.md

- **Title:** expert/fex, link 13: the classes of real FEX fixes, the two checklists, and the folder's index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 15 sections read; staged 13 data, 2 logic, 1 open items (not in the chain yet)

### expert-fex-link3.md

- **Title:** expert/fex, link 13 (indexed as link 3): FEX's test runners and the CPU class an 8 Elite falls into
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 3 data, 1 logic, 1 open items (not in the chain yet)

### expert-link0.md

- **Title:** expert, link 0: the expert notes' rules of evidence and exclusions
- **Labels used:** [F7] [other] [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 8 data, 1 logic, 0 open items (not in the chain yet)

### expert-link12.md

- **Title:** expert, link 12: how settings reach each layer, how each project names the Adreno 830, and Turnip's flags in the container
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 3 sections read; staged 17 data, 3 logic, 1 open items (not in the chain yet)

### expert-link13.md

- **Title:** expert, link 13: FEX's two Wine modules, its defaults, and the Turnip option FEX sets by itself
- **Labels used:** [F7] [other] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 11 data, 2 logic, 2 open items (not in the chain yet)

### expert-link14.md

- **Title:** expert, link 14: DXVK's rules for AI help, what DXVK at the pin needs from a driver, and the stack's invariants
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 3 sections read; staged 12 data, 1 logic, 2 open items (not in the chain yet)

### expert-mesa-link11-01.md

- **Title:** expert/mesa, links 11 and 12: Turnip's KGSL back end, its memory and limits, and the Adreno 830's device entry
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 13 sections read; staged 27 data, 4 logic, 1 open items (not in the chain yet)

### expert-mesa-link11-02.md

- **Title:** expert/mesa, link 11: device loss, Mesa's 2026 releases for the A830, the KGSL back end and the Android allow list
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 13 sections read; staged 29 data, 5 logic, 2 open items (not in the chain yet)

### expert-mesa-link12-01.md

- **Title:** expert/mesa, link 12: Mesa's tree, build options, CI and stable releases, as they bear on a Turnip package for the phone
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 24 data, 5 logic, 0 open items (not in the chain yet)

### expert-mesa-link12-02.md

- **Title:** expert/mesa, link 12: Mesa's CI terms, and how a Turnip change gets into Mesa
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 26 data, 4 logic, 1 open items (not in the chain yet)

### expert-mesa-link12-03.md

- **Title:** expert/mesa, link 12: NIR, the shader IR Turnip compiles through, and what a release Turnip leaves out
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 17 data, 3 logic, 1 open items (not in the chain yet)

### expert-mesa-link12-04.md

- **Title:** expert/mesa, link 12: Mesa's common Vulkan runtime under Turnip: dispatch, state, submission on KGSL, caches and WSI
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 19 data, 2 logic, 1 open items (not in the chain yet)

### expert-mesa-link12-05.md

- **Title:** expert/mesa, link 12: Turnip's architecture on KGSL: device set-up, submission, drirc, TU_DEBUG, tracing and command streams
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 24 data, 4 logic, 2 open items (not in the chain yet)

### expert-mesa-link12-06.md

- **Title:** expert/mesa, link 12: Turnip's draw state, pipelines, shaders, descriptors and draws, and how a render pass is recorded
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 18 data, 2 logic, 2 open items (not in the chain yet)

### expert-mesa-link12-07.md

- **Title:** expert/mesa, link 12: Turnip's GMEM and sysmem choice, the autotuner, binning, LRZ and DXVK's render passes
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 29 data, 5 logic, 2 open items (not in the chain yet)

### expert-mesa-link12-08.md

- **Title:** expert/mesa, link 12: Turnip's UBWC, image layout, formats, copies and sampling, and the ir3 compiler's front half
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 24 data, 4 logic, 1 open items (not in the chain yet)

### expert-mesa-link12-09.md

- **Title:** expert/mesa, link 12: ir3 on the Adreno 830, and the device table that feeds it
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 33 data, 4 logic, 2 open items (not in the chain yet)

### expert-mesa-link12-10.md

- **Title:** expert/mesa, link 12: the A8xx register and packet layer, and how Turnip's switches and logs behave on a phone
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 32 data, 3 logic, 2 open items (not in the chain yet)

### expert-mesa-link12-11.md

- **Title:** expert/mesa, link 12: Turnip's tests and bisecting, and what each 2026 Mesa release brought the A830
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 22 data, 3 logic, 1 open items (not in the chain yet)

### expert-mesa-link12-12.md

- **Title:** expert/mesa, link 12: Mesa outside the tree, and the routine Turnip changes that decide what a build has
- **Labels used:** [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 13 data, 2 logic, 1 open items (not in the chain yet)

### expert-mesa-link12-13.md

- **Title:** expert/mesa, link 12: Turnip and ir3 bugs counted, and the late-2026 fixes no driver in use carries
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 10 data, 2 logic, 0 open items (not in the chain yet)

### expert-mesa-link12-14.md

- **Title:** expert/mesa, link 12: how a Turnip package reaches the phone, what its build hides, and the folder's index
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 18 data, 2 logic, 2 open items (not in the chain yet)

### expert-mesa-link2.md

- **Title:** expert/mesa, link 12 (queued under link 2): NIR's metadata contract and Turnip's IO lowering
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 8 data, 1 logic, 0 open items (not in the chain yet)

### research-12-fold7-heat-fix-link5.md

- **Title:** research/12-fold7-heat-fix, link 5: the 1 December sessions and what not to do
- **Labels used:** [other]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 2 data, 1 logic, 0 open items (not in the chain yet)

### research-13-banana-native-link11.md

- **Title:** research/13-banana-native, link 11: the "Recommended" rows and Qualcomm's 512.800 line
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 3 data, 1 logic, 0 open items (not in the chain yet)

### research-13-banana-native-link18.md

- **Title:** research/13-banana-native, link 18: Banana Native's engine patterns read in its source
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 8 sections read; staged 11 data, 2 logic, 1 open items (not in the chain yet)

### research-13-fold7-firmware-and-android-link10.md

- **Title:** research/13-fold7-firmware-and-android, link 10: firmware files, support dates, One UI's layers and Samsung's SDK
- **Labels used:** [F7-other] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 10 sections read; staged 9 data, 2 logic, 0 open items (not in the chain yet)

### research-13-measurement-gaps-link11.md

- **Title:** research/13-measurement-gaps, link 11: reading the GPU clock and its cap without root
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 10 data, 2 logic, 1 open items (not in the chain yet)

### research-13-measurement-gaps-link5.md

- **Title:** research/13-measurement-gaps, link 5: error bars on the heat numbers and the CPU's share of the heat
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 5 sections read; staged 17 data, 4 logic, 3 open items (not in the chain yet)

### research-13-measurement-gaps-link7.md

- **Title:** research/13-measurement-gaps, link 7: the bottom line of the measurement-gaps study
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 3 data, 1 logic, 0 open items (not in the chain yet)

### research-13-measurement-gaps-link9.md

- **Title:** research/13-measurement-gaps, link 9: how the study maps onto the research chain
- **Labels used:** none
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 0 data, 0 logic, 0 open items (not in the chain yet)

### research-13-wine-proton-link10.md

- **Title:** research/13-wine-proton, link 10: Samsung DeX with GameNative
- **Labels used:** [8E] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 2 data, 1 logic, 0 open items (not in the chain yet)

### research-13-wine-proton-link13.md

- **Title:** research/13-wine-proton, link 13: Wine, Proton, FEX, Box64 and graphics-layer versions to December 2026
- **Labels used:** [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 8 sections read; staged 11 data, 2 logic, 0 open items (not in the chain yet)

### research-adreno-830-link10.md

- **Title:** research/adreno-830, link 10: the Fold 7 GPU bin's voltage corners and boot level
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 1 data, 2 logic, 0 open items (not in the chain yet)

### research-adreno-830-link11.md

- **Title:** research/adreno-830, link 11: observability nodes, power points, the wrapper's variables and DXVK 3's cache path
- **Labels used:** [F7] [F7-other] [8E] [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 15 sections read; staged 16 data, 3 logic, 2 open items (not in the chain yet)

### research-adreno-830-link12.md

- **Title:** research/adreno-830, link 12: custom drivers, Turnip's switches and the probe's reading
- **Labels used:** [F7] [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 15 sections read; staged 28 data, 3 logic, 1 open items (not in the chain yet)

### research-adreno-830-link14.md

- **Title:** research/adreno-830, link 14: GTA V Legacy's DXVK settings on the Adreno 830
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 1 data, 1 logic, 0 open items (not in the chain yet)

### research-adreno-830-link15.md

- **Title:** research/adreno-830, link 15: GTA V Enhanced's DirectX 12 settings and the 12_2 trap
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 3 sections read; staged 4 data, 1 logic, 0 open items (not in the chain yet)

### research-adreno-830-link18.md

- **Title:** research/adreno-830, link 18: Banana Native's driver choice and Turnip switches
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 2 data, 1 logic, 0 open items (not in the chain yet)

### research-adreno-830-link19.md

- **Title:** research/adreno-830, link 19: Dolphin's driver menu and what other emulators found on the Adreno 830
- **Labels used:** [8E] [other] [doc] [vendor] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 7 data, 2 logic, 0 open items (not in the chain yet)

### research-adreno-830-link5.md

- **Title:** research/adreno-830, link 5: the power note's corrections to the heat reports
- **Labels used:** [F7-other] [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 3 data, 1 logic, 0 open items (not in the chain yet)

### research-fps-link10.md

- **Title:** research/fps, link 10: day-one reads, charging, memory, process limits and the firmware
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 12 sections read; staged 27 data, 2 logic, 1 open items (not in the chain yet)

### research-fps-link11.md

- **Title:** research/fps, link 11: frame generation and upscaling, the memory-map table, and old driver claims
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 7 sections read; staged 35 data, 3 logic, 1 open items (not in the chain yet)

### research-fps-link13.md

- **Title:** research/fps, link 13: GTA V's container, the stack's levers and the translation stack's open questions
- **Labels used:** [8E] [other] [doc] [report] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 7 sections read; staged 17 data, 1 logic, 3 open items (not in the chain yet)

### research-fps-link14.md

- **Title:** research/fps, link 14: DXVK's memory values in GameNative, and the DXVK and VKD3D versions
- **Labels used:** [other] [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 5 data, 1 logic, 0 open items (not in the chain yet)

### research-fps-link16.md

- **Title:** research/fps, link 16: GTA V Enhanced in GameNative, the summary, and frame generation in brief
- **Labels used:** [doc] [vendor] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 2 data, 0 logic, 0 open items (not in the chain yet)

### research-fps-link17.md

- **Title:** research/fps, link 17: GTA V's in-game settings, scaling, and Banana Native's memory settings
- **Labels used:** [8E] [other] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 6 sections read; staged 9 data, 1 logic, 1 open items (not in the chain yet)

### research-fps-link18.md

- **Title:** research/fps, link 18: Banana Native's settings, memory on 12 and 16 GB, pacing and driver claims
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 10 sections read; staged 22 data, 2 logic, 2 open items (not in the chain yet)

### research-fps-link5-01.md

- **Title:** research/fps, link 5: the start-cool routine, the reviewers' throttling data and the watt budget
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 11 sections read; staged 15 data, 3 logic, 1 open items (not in the chain yet)

### research-fps-link5-02.md

- **Title:** research/fps, link 5: telling heat from policy, posture, and the tools and open questions of a floor run
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 11 sections read; staged 15 data, 3 logic, 0 open items (not in the chain yet)

### research-fps-link7-01.md

- **Title:** research/fps, link 7: what to expect, the experiments, and the adaptive caps
- **Labels used:** [8E] [other] [doc] [vendor] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 14 sections read; staged 6 data, 6 logic, 1 open items (not in the chain yet)

### research-fps-link7-02.md

- **Title:** research/fps, link 7: counting, memory, the floor's definition and order, and the earlier ledgers
- **Labels used:** [F7] [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 13 sections read; staged 6 data, 5 logic, 0 open items (not in the chain yet)

### research-fps-link8.md

- **Title:** research/fps, link 8: GTA V Enhanced's first test and the launcher's helper memory
- **Labels used:** [F7-other] [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 4 sections read; staged 9 data, 2 logic, 1 open items (not in the chain yet)

### research-gamenative-link10.md

- **Title:** research/gamenative, link 10: Android 17 and One UI 9 for GameNative
- **Labels used:** none
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 0 data, 0 logic, 0 open items (not in the chain yet)

### research-gamenative-link11.md

- **Title:** research/gamenative, link 11: components for the Adreno 830, and where drivers come from
- **Labels used:** [doc] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 3 data, 0 logic, 0 open items (not in the chain yet)

### research-gamenative-link12.md

- **Title:** research/gamenative, link 12: Samsung-only driver rules that do not reach the Fold 7
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 2 data, 0 logic, 0 open items (not in the chain yet)

### research-gamenative-link13.md

- **Title:** research/gamenative, link 13: components to add, the anti-cheat mode's limits, and upstream Proton
- **Labels used:** [8E] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 5 sections read; staged 6 data, 1 logic, 1 open items (not in the chain yet)

### research-gamenative-link16.md

- **Title:** research/gamenative, link 16: features, caches, help, branches and the track's short answer
- **Labels used:** [F7-other] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 13 sections read; staged 8 data, 1 logic, 1 open items (not in the chain yet)

### research-gamenative-link17.md

- **Title:** research/gamenative, link 17: GameNative's audio drivers
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 1 data, 0 logic, 1 open items (not in the chain yet)

### research-gamenative-link5.md

- **Title:** research/gamenative, link 5: trying GameNative's anti-cheat mode on a cool phone
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 1 data, 0 logic, 0 open items (not in the chain yet)

### research-gamenative-link8.md

- **Title:** research/gamenative, link 8: stores, launchers, accounts and saves in GameNative
- **Labels used:** [doc] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 4 data, 1 logic, 0 open items (not in the chain yet)

### research-link11.md

- **Title:** research, link 11: STATE.md's GPU and driver summary, checked against the log and Mesa
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 4 data, 1 logic, 1 open items (not in the chain yet)

### research-link13.md

- **Title:** research, link 13: the Thor's GTA V container, round 4 and the source check
- **Labels used:** [other] [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 3 sections read; staged 10 data, 3 logic, 1 open items (not in the chain yet)

### research-link16.md

- **Title:** research, link 16: the fold-ins, the exam and the desk reads of open items
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 1 data, 1 logic, 0 open items (not in the chain yet)

### research-link5.md

- **Title:** research, link 5: the audit's stale fixes of 3 Dec (night), read against the logs and run A
- **Labels used:** [F7] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 5 data, 2 logic, 1 open items (not in the chain yet)

### research-memory-maps-link10.md

- **Title:** research/memory-maps, link 10: the kernel's map limit on the Fold 7, and how to read it
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 15 sections read; staged 16 data, 1 logic, 1 open items (not in the chain yet)

### research-memory-maps-link11.md

- **Title:** research/memory-maps, link 11: why the driver's maps never merge, and what each new thing costs
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 4 data, 1 logic, 0 open items (not in the chain yet)

### research-memory-maps-link18.md

- **Title:** research/memory-maps, link 18: what fills Banana Native's maps on the Fold 7, and how to watch it
- **Labels used:** [F7] [8E] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 7 sections read; staged 12 data, 3 logic, 4 open items (not in the chain yet)

### research-memory-maps-link3.md

- **Title:** research/memory-maps, link 3: the Banana Native upstream sources behind the map figures
- **Labels used:** [8E] [doc] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 2 data, 0 logic, 0 open items (not in the chain yet)

### research-objects-link6.md

- **Title:** research/objects, link 6: the gold flash's open questions
- **Labels used:** none
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 0 data, 0 logic, 4 open items (not in the chain yet)

### research-pool-link0.md

- **Title:** research/pool, link 0: how far to trust each pool line
- **Labels used:** [F7] [doc] [vendor] [report] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 1 data, 1 logic, 0 open items (not in the chain yet)

### research-turnip-adreno830-link11.md

- **Title:** research/turnip-adreno830, link 11: what each app offers, two tracker issues, and the Mesa merge requests to follow
- **Labels used:** [doc] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 3 sections read; staged 4 data, 1 logic, 0 open items (not in the chain yet)

### research-turnip-adreno830-link12.md

- **Title:** research/turnip-adreno830, link 12: the A830 in Mesa, Mesa's open A830 issues, Termux, and the probe's driver checks
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 12 sections read; staged 16 data, 1 logic, 1 open items (not in the chain yet)

### research-turnip-adreno830-link19.md

- **Title:** research/turnip-adreno830, link 19: Ship of Harkinian and the driver choice
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 1 data, 1 logic, 0 open items (not in the chain yet)

### research-upstream-dxvk-link11.md

- **Title:** research/upstream-dxvk, link 11: DXVK's version and feature gate, as the phone's drivers meet it
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 4 data, 1 logic, 0 open items (not in the chain yet)

### research-upstream-dxvk-link13.md

- **Title:** research/upstream-dxvk, link 13: how DXVK is deployed in Wine and Proton, Proton 11's DXVK, and reporting upstream
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 6 sections read; staged 12 data, 1 logic, 1 open items (not in the chain yet)

### research-upstream-dxvk-link14-01.md

- **Title:** research/upstream-dxvk, link 14 (part 1): DXVK's project, layers, threads, queues, command stream, render passes, barriers, submission and allocator
- **Labels used:** [other] [doc] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 26 data, 2 logic, 1 open items (not in the chain yet)

### research-upstream-dxvk-link14-02.md

- **Title:** research/upstream-dxvk, link 14 (part 2): DXVK's allocator, memory types, images, sparse pages, staging, and the dxbc-spirv shader compiler
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 24 data, 2 logic, 1 open items (not in the chain yet)

### research-upstream-dxvk-link14-03.md

- **Title:** research/upstream-dxvk, link 14 (part 3): pipeline objects and refused fast links, the binding models, push data and samplers, and the present blit, Reflex and HDR
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 22 data, 1 logic, 1 open items (not in the chain yet)

### research-upstream-dxvk-link14-04.md

- **Title:** research/upstream-dxvk, link 14 (part 4): fullscreen and pacing checks, Direct3D 11's feature levels, contexts and map paths, and DXGI's adapters, IDs, memory and options
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 22 data, 1 logic, 0 open items (not in the chain yet)

### research-upstream-dxvk-link14-05.md

- **Title:** research/upstream-dxvk, link 14 (part 5): Direct3D 9 and 8, the HUD, app profiles, and how DXVK is built and packaged
- **Labels used:** [doc] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 21 data, 1 logic, 1 open items (not in the chain yet)

### research-upstream-dxvk-link14-06.md

- **Title:** research/upstream-dxvk, link 14 (part 6): Windows, debugging and capture, DXVK's own performance costs, its forks and Android packaging, the Fold 7 summary, and the track's ledger
- **Labels used:** [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 17 sections read; staged 19 data, 1 logic, 0 open items (not in the chain yet)

### research-upstream-dxvk-link4.md

- **Title:** research/upstream-dxvk, link 4 (belongs to link 14): DXVK's pipeline-library path, its lifetime options, the state cache and async
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 4 sections read; staged 10 data, 1 logic, 1 open items (not in the chain yet)

### research-vulkan-link10.md

- **Title:** research/vulkan, link 10: present timing, present modes and GL on Vulkan
- **Labels used:** [F7] [doc] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 5 sections read; staged 11 data, 1 logic, 1 open items (not in the chain yet)

### research-vulkan-link11-01.md

- **Title:** research/vulkan, link 11: the Vulkan versions, Roadmap 2026 and the 2025–2026 extensions, against the phone's drivers
- **Labels used:** [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 12 data, 1 logic, 1 open items (not in the chain yet)

### research-vulkan-link11-02.md

- **Title:** research/vulkan, link 11: descriptor heaps, present IDs, shaders and drivers, against the phone's drivers
- **Labels used:** [doc] [report]
- **Cited as a whole by:** no line
- **Staging for the chain:** 20 sections read; staged 6 data, 1 logic, 0 open items (not in the chain yet)

### research-vulkan-link11-03.md

- **Title:** research/vulkan, link 11: what the Adreno 830's drivers lack, and the report's verdicts for the Fold 7
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 19 sections read; staged 2 data, 1 logic, 0 open items (not in the chain yet)

### research-vulkan-link12.md

- **Title:** research/vulkan, link 12: Mesa release by release, tiler rules, and the short list for translated games
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 3 sections read; staged 5 data, 0 logic, 0 open items (not in the chain yet)

### research-vulkan-link13.md

- **Title:** research/vulkan, link 13: the translation layers in short, and what they mean for the Fold 7
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 2 data, 0 logic, 0 open items (not in the chain yet)

### research-vulkan-link14.md

- **Title:** research/vulkan, link 14: DXVK 3.x and its presentation, release notes and memory on the phone
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 3 sections read; staged 4 data, 0 logic, 0 open items (not in the chain yet)

### research-vulkan-link15.md

- **Title:** research/vulkan, link 15: the heap model, HLSL and the shader translators
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 5 sections read; staged 3 data, 0 logic, 0 open items (not in the chain yet)

### research-vulkan-link18.md

- **Title:** research/vulkan, link 18: upscaling, frame generation and shader-compile cost
- **Labels used:** [doc]
- **Cited as a whole by:** no line
- **Staging for the chain:** 2 sections read; staged 2 data, 0 logic, 0 open items (not in the chain yet)

### research-vulkan-link5.md

- **Title:** research/vulkan, link 5: pacing, clocks and heat in the playbook
- **Labels used:** [F7] [doc] [report] [inferred]
- **Cited as a whole by:** no line
- **Staging for the chain:** 1 sections read; staged 2 data, 1 logic, 0 open items (not in the chain yet)

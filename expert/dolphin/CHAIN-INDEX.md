# Chain index: expert/dolphin

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 12; cited by the chain: 0; not cited: 12.
- Sections: 267; in the chain: 0; not cited yet: 267.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/dolphin`): 255 ready to fold in, 0 need a label first, 12 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-tree-build-contributing.md`: Dolphin's tree, its build, and its contribution rules
- `02-core-threads-timing-state.md`: The core as software: the system object, threads, the scheduler, save states
- `03-jit-infrastructure.md`: The CPU cores and the JIT's shared machinery
- `04-jitarm64.md`: JitArm64: the ARM64 JIT's host-side machinery
- `05-videocommon.md`: VideoCommon: the video code as software
- `06-vulkan-backend.md`: The Vulkan back end
- `07-android-app.md`: The Android app: Kotlin front end, JNI bridge, settings, storage, input, drivers
- `08-config-and-game-inis.md`: Configuration: the layered settings system and game INI files
- `09-testing-debugging-tools.md`: Testing, debugging and tools: unit tests, logs, recorders, profilers, and finding a host-side fault on a phone
- `10-bleeding-edge-2026.md`: Dolphin in 2026: what moved, what shipped, what is open
- `11-recipes-and-pitfalls.md`: Dolphin recipes and pitfalls: host-side changes, one exemplar each
- `README.md`: Dolphin: index

## Files

### 01-tree-build-contributing.md

- **Title:** Dolphin's tree, its build, and its contribution rules
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The zone table: which library is on which side | **not cited yet** |
| 4. Externals | **not cited yet** |
| 5. Data/Sys | **not cited yet** |
| 6. The build | **not cited yet** |
| · 6.1 CMake: requirements and the options that matter | **not cited yet** |
| · 6.2 Presets | **not cited yet** |
| · 6.3 Android through Gradle | **not cited yet** |
| 7. The legal rules, and what they mean in practice | **not cited yet** |
| 8. Coding style | **not cited yet** |
| 9. Pull requests, commit messages and releases | **not cited yet** |
| 10. Licences and file headers | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 02-core-threads-timing-state.md

- **Title:** The core as software: the system object, threads, the scheduler, save states
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Core::System and what it owns | **not cited yet** |
| 4. Start, run, pause, stop: the state machine | **not cited yet** |
| · 4.1 Boot sequence | **not cited yet** |
| · 4.2 Pause, resume, frame step | **not cited yet** |
| · 4.3 Stop and shut-down | **not cited yet** |
| 5. Threads at run time | **not cited yet** |
| 6. Touching state from another thread | **not cited yet** |
| 7. Determinism as a host switch | **not cited yet** |
| 8. CoreTiming as software | **not cited yet** |
| 9. The throttle, the speed limit and audio: host pacing | **not cited yet** |
| 10. Save states as a software mechanism | **not cited yet** |
| · 10.1 PointerWrap | **not cited yet** |
| · 10.2 The order of the top-level pass | **not cited yet** |
| · 10.3 Saving and loading | **not cited yet** |
| 11. Source/Core/Common/: what a contributor uses | **not cited yet** |
| 12. The emulated-behaviour directories: a map only | **not cited yet** |
| 13. The host interface | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 03-jit-infrastructure.md

- **Title:** The CPU cores and the JIT's shared machinery
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The CPU cores, and how one is chosen | **not cited yet** |
| 4. JitBase: options, state and the settings it watches | **not cited yet** |
| 5. The analyser as a producer of data | **not cited yet** |
| 6. The block cache as a data structure | **not cited yet** |
| 7. Invalidation and full clears: which event clears what | **not cited yet** |
| 8. Assumptions that are checked at run time | **not cited yet** |
| 9. Fastmem as a host mechanism | **not cited yet** |
| 10. Code memory, W^X and the BLR stack guard | **not cited yet** |
| 11. Profiling and debugging hooks | **not cited yet** |
| 12. The cached interpreter | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 04-jitarm64.md

- **Title:** JitArm64: the ARM64 JIT's host-side machinery
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Class layout and start-up | **not cited yet** |
| 4. The instruction table and the interpreter fallback | **not cited yet** |
| 5. The ARM64 emitter | **not cited yet** |
| 6. The register cache | **not cited yet** |
| 7. Generated code: the dispatcher and the shared routines | **not cited yet** |
| 8. Code regions and how space is reused | **not cited yet** |
| 9. Block exits and linking | **not cited yet** |
| 10. Fast-memory code paths and back-patching | **not cited yet** |
| 11. Block-local optimisations as mechanisms | **not cited yet** |
| 12. Host CPU features and the host floating-point environment | **not cited yet** |
| 13. What the JIT tells you about host performance | **not cited yet** |
| 14. 2025–2026 history of this directory, by theme | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 05-videocommon.md

- **Title:** VideoCommon: the video code as software
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Back-end selection and start-up | **not cited yet** |
| 4. Threads, queues and where the CPU waits | **not cited yet** |
| · 4.1 Threading modes | **not cited yet** |
| · 4.2 AsyncRequests: the CPU thread's way in | **not cited yet** |
| · 4.3 Where the CPU or the video thread waits | **not cited yet** |
| 5. The abstract graphics interface | **not cited yet** |
| · 5.1 AbstractGfx | **not cited yet** |
| · 5.2 The resource objects | **not cited yet** |
| · 5.3 The vertex manager contract | **not cited yet** |
| · 5.4 Capability flags and how features are gated | **not cited yet** |
| 6. Configuration: latching and change bits | **not cited yet** |
| 7. Batching and draw submission | **not cited yet** |
| 8. Shaders and pipelines | **not cited yet** |
| · 8.1 Unique IDs | **not cited yet** |
| · 8.2 Compilation modes | **not cited yet** |
| · 8.3 The asynchronous compiler | **not cited yet** |
| · 8.4 Start-up, reload and waiting | **not cited yet** |
| · 8.5 What causes a compile stall, and what trades it | **not cited yet** |
| 9. On-disk shader caches | **not cited yet** |
| 10. The texture cache as a cache | **not cited yet** |
| 11. Framebuffer copies as data paths | **not cited yet** |
| 12. CPU access to the frame (EFB peeks and pokes) | **not cited yet** |
| 13. Custom textures, assets and graphics mods | **not cited yet** |
| 14. Presentation | **not cited yet** |
| 15. Performance metrics and statistics | **not cited yet** |
| 16. History, January 2025 to the pin | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 06-vulkan-backend.md

- **Title:** The Vulkan back end
- **Labels used:** [F7] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Start-up: library, instance, device, capabilities | **not cited yet** |
| · 3.1 Loading the library, and a user-supplied driver on Android | **not cited yet** |
| · 3.2 Instance and device | **not cited yet** |
| · 3.3 The capability struct | **not cited yet** |
| · 3.4 Identifying the driver | **not cited yet** |
| 4. Driver workarounds (DriverDetails) | **not cited yet** |
| · 4.1 How matching works | **not cited yet** |
| · 4.2 Every Vulkan entry that can match on the Fold 7 | **not cited yet** |
| · 4.3 Qualcomm's driver against Turnip, on the Fold 7 | **not cited yet** |
| · 4.4 Adding an entry | **not cited yet** |
| 5. Command buffers and submission | **not cited yet** |
| 6. When the back end submits, and why | **not cited yet** |
| 7. State tracking and binding | **not cited yet** |
| 8. Render passes, and what a tiled GPU pays | **not cited yet** |
| 9. Memory: rings, staging, uploads, readbacks | **not cited yet** |
| 10. Textures, framebuffers, pipelines | **not cited yet** |
| 11. Shaders: GLSL to SPIR-V | **not cited yet** |
| 12. Swap chain and presentation on Android | **not cited yet** |
| 13. On-disk caches | **not cited yet** |
| 14. Multithreading options and their defaults | **not cited yet** |
| 15. Bounding box and perf queries | **not cited yet** |
| 16. History, January 2025 to the pin | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 07-android-app.md

- **Title:** The Android app: Kotlin front end, JNI bridge, settings, storage, input, drivers
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The Gradle project, beyond the version table | **not cited yet** |
| 4. Start-up and directory initialisation | **not cited yet** |
| 5. The JNI bridge | **not cited yet** |
| 6. Threads: who calls what | **not cited yet** |
| 7. The emulation screen and its lifecycle | **not cited yet** |
| 8. Settings: how an item reaches the core | **not cited yet** |
| 9. The settings screens, with the keys behind the performance-relevant items | **not cited yet** |
| 10. Storage | **not cited yet** |
| 11. Input | **not cited yet** |
| 12. Custom GPU drivers | **not cited yet** |
| 13. Performance-related platform integration: what is there and what is not | **not cited yet** |
| 14. Manifest, permissions, launching from other apps, TV, analytics | **not cited yet** |
| 15. Build, install side by side, capture logs | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 08-config-and-game-inis.md

- **Title:** Configuration: the layered settings system and game INI files
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Where the files live | **not cited yet** |
| 4. Layers and their precedence | **not cited yet** |
| 5. Reading, setting, and reacting to changes | **not cited yet** |
| 6. How game INI files reach the config system | **not cited yet** |
| · 6.1 Matching a game | **not cited yet** |
| · 6.2 Loading | **not cited yet** |
| · 6.3 Saving | **not cited yet** |
| · 6.4 When the layers are loaded | **not cited yet** |
| 7. What the tree ships for one game family: NFL Street | **not cited yet** |
| 8. How a default for a game gets into the tree | **not cited yet** |
| 9. Settings for host performance and host graphics | **not cited yet** |
| 10. Settings whose effect is on emulated behaviour | **not cited yet** |
| 11. Command line, movies, NetPlay and Android | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 09-testing-debugging-tools.md

- **Title:** Testing, debugging and tools: unit tests, logs, recorders, profilers, and finding a host-side fault on a phone
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The unit test harness (host-side) | **not cited yet** |
| 4. What each test directory covers | **not cited yet** |
| 5. Running the tests | **not cited yet** |
| 6. Adding a test | **not cited yet** |
| 7. Continuous integration and automated checks (host-side) | **not cited yet** |
| 8. Recording and replay as software | **not cited yet** |
| 9. Logging (host-side machinery) | **not cited yet** |
| 10. The debugger and the GDB stub (interfaces) | **not cited yet** |
| 11. Performance investigation on the host | **not cited yet** |
| 12. DolphinTool, DSPTool and the scripts | **not cited yet** |
| 13. Locating a host-side problem on the phone, layer by layer | **not cited yet** |
| 14. Bisecting between development builds | **not cited yet** |
| 15. Bug reports | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 10-bleeding-edge-2026.md

- **Title:** Dolphin in 2026: what moved, what shipped, what is open
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. How releases are cut, and what the clone holds | **not cited yet** |
| 4. By area: what changed and what is still moving | **not cited yet** |
| · 4.1 The Android app | **not cited yet** |
| · 4.2 Vulkan, driver workarounds and other host graphics | **not cited yet** |
| · 4.3 The ARM64 JIT and the shared JIT code | **not cited yet** |
| · 4.4 Video infrastructure | **not cited yet** |
| · 4.5 The core's host-side structure | **not cited yet** |
| · 4.6 Build system and dependencies | **not cited yet** |
| · 4.7 The desktop user interface | **not cited yet** |
| · 4.8 Tooling and tests | **not cited yet** |
| · 4.9 The security wave | **not cited yet** |
| · 4.10 Project policy | **not cited yet** |
| 5. Per release: notable changes between tags | **not cited yet** |
| 6. Open at the pin: pull requests that show direction | **not cited yet** |
| 7. Who works on what (2026, non-merge commits) | **not cited yet** |
| 8. What to watch on a recent Snapdragon phone | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 11-recipes-and-pitfalls.md

- **Title:** Dolphin recipes and pitfalls: host-side changes, one exemplar each
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Walk-throughs of host-side changes | **not cited yet** |
| · 3.1 A configuration setting, end to end | **not cited yet** |
| · 3.2 A graphics driver workaround | **not cited yet** |
| · 3.3 Using a Vulkan extension | **not cited yet** |
| · 3.4 An Android lifecycle fix | **not cited yet** |
| · 3.5 An Android storage or file-access fix | **not cited yet** |
| · 3.6 A build-system or dependency update | **not cited yet** |
| · 3.7 A unit test for a host-side utility | **not cited yet** |
| · 3.8 A desktop UI fix | **not cited yet** |
| 4. A taxonomy of host-side bugs, 2025–2026 | **not cited yet** |
| 5. Checklist before handing an AI-assisted change to the owner | **not cited yet** |
| 6. Requests an AI must decline | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### README.md

- **Title:** Dolphin: index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The files | **not cited yet** |
| By symptom on the phone | **not cited yet** |
| Facts that hold across the folder | **not cited yet** |
| How these files were checked | **not cited yet** |

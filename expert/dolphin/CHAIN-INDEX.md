# Chain index: expert/dolphin

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 12; cited by the chain: 0; not cited: 12.
- Sections: 267; in the chain: 0; not cited yet: 267.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/dolphin`): 0 ready to fold in, 0 need a label first, 266 staged in `chain-inbox/` (read, waiting to be folded in), 1 hold nothing to fold in.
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
| 1. The model in one screen | **not cited yet**; staged as QQD1 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-01 |
| 3. The zone table: which library is on which side | **not cited yet**; staged as QQD2 |
| 4. Externals | **not cited yet**; staged as QQD3, QQD4 |
| 5. Data/Sys | **not cited yet**; staged as QND1, QND2 |
| 6. The build | **not cited yet**; staged as QQD5, QQD6, QQD7, expert-dolphin-link17-01 |
| · 6.1 CMake: requirements and the options that matter | **not cited yet**; staged as QQD5 |
| · 6.2 Presets | **not cited yet**; staged as expert-dolphin-link17-01 |
| · 6.3 Android through Gradle | **not cited yet**; staged as QQD6, QQD7 |
| 7. The legal rules, and what they mean in practice | **not cited yet**; staged as QQD8 |
| 8. Coding style | **not cited yet**; staged as QMD1 |
| 9. Pull requests, commit messages and releases | **not cited yet**; staged as QQD10, QQD9 |
| 10. Licences and file headers | **not cited yet**; staged as QID1, QID2, QID3, QID4 … |
| Invariants | **not cited yet**; staged as QMD1, QMD2, QMD3, QMD4 … |
| Pitfalls | **not cited yet**; staged as QQD11 |
| How to change it | **not cited yet**; staged as QMD7 |
| How to check | **not cited yet**; staged as QQD12 |
| In flux at the pin | **not cited yet**; staged as QPD17 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-01 |
| Not covered | **not cited yet**; staged as expert-dolphin-link19-01 |

### 02-core-threads-timing-state.md

- **Title:** The core as software: the system object, threads, the scheduler, save states
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QQD13, QQD14 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-01 |
| 3. Core::System and what it owns | **not cited yet**; staged as QQD15 |
| 4. Start, run, pause, stop: the state machine | **not cited yet**; staged as QQD16, QQD17, QQD18, QRD1 … |
| · 4.1 Boot sequence | **not cited yet**; staged as QQD16, QQD17, QQD18 |
| · 4.2 Pause, resume, frame step | **not cited yet**; staged as QRD1 |
| · 4.3 Stop and shut-down | **not cited yet**; staged as QRD2 |
| 5. Threads at run time | **not cited yet**; staged as QND3, QND4, QND5, QND6 |
| 6. Touching state from another thread | **not cited yet**; staged as QRD3 |
| 7. Determinism as a host switch | **not cited yet**; staged as QRD4 |
| 8. CoreTiming as software | **not cited yet**; staged as QRD5, QRD6 |
| 9. The throttle, the speed limit and audio: host pacing | **not cited yet**; staged as QJD1, QJD10, QJD11, QJD2 … |
| 10. Save states as a software mechanism | **not cited yet**; staged as QRD10, QRD7, QRD8, QRD9 … |
| · 10.1 PointerWrap | **not cited yet**; staged as QRD8 |
| · 10.2 The order of the top-level pass | **not cited yet**; staged as expert-dolphin-link19-02 |
| · 10.3 Saving and loading | **not cited yet**; staged as QRD10, QRD7, QRD8, QRD9 |
| 11. Source/Core/Common/: what a contributor uses | **not cited yet** |
| 12. The emulated-behaviour directories: a map only | **not cited yet**; staged as QQD2 |
| 13. The host interface | **not cited yet**; staged as QRD11 |
| Invariants | **not cited yet**; staged as QND7, QND8 |
| Pitfalls | **not cited yet**; staged as QRD12 |
| How to change it | **not cited yet**; staged as QND8 |
| How to check | **not cited yet**; staged as QRD13, QRD14 |
| In flux at the pin | **not cited yet**; staged as QQD14 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-02 |
| Not covered | **not cited yet**; staged as QPD7 |

### 03-jit-infrastructure.md

- **Title:** The CPU cores and the JIT's shared machinery
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QRD15 |
| 2. Map | **not cited yet**; staged as QND18 |
| 3. The CPU cores, and how one is chosen | **not cited yet**; staged as QND10, QND11, QND9 |
| 4. JitBase: options, state and the settings it watches | **not cited yet**; staged as QND12, QND13, QND14, QND15 |
| 5. The analyser as a producer of data | **not cited yet**; staged as QRD16, QRD17 |
| 6. The block cache as a data structure | **not cited yet**; staged as QSD1, QSD2, QSD3, QSD4 |
| 7. Invalidation and full clears: which event clears what | **not cited yet**; staged as QND16, QND17 |
| 8. Assumptions that are checked at run time | **not cited yet**; staged as QSD5, QSD6 |
| 9. Fastmem as a host mechanism | **not cited yet**; staged as QND18, QND19, QND20, QND21 |
| 10. Code memory, W^X and the BLR stack guard | **not cited yet**; staged as QSD7, QSD8, QSD9 |
| 11. Profiling and debugging hooks | **not cited yet**; staged as QSD10, QSD11, QSD12, QSD13 |
| 12. The cached interpreter | **not cited yet**; staged as QSD14 |
| Invariants | **not cited yet**; staged as QND22 |
| Pitfalls | **not cited yet**; staged as QND23, QND24 |
| How to change it | **not cited yet**; staged as QND25 |
| How to check | **not cited yet**; staged as QSD15, QSD16 |
| In flux at the pin | **not cited yet**; staged as QSD17, QSD18 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-03 |
| Not covered | **not cited yet**; staged as QSD19 |

### 04-jitarm64.md

- **Title:** JitArm64: the ARM64 JIT's host-side machinery
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QSD20 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-03 |
| 3. Class layout and start-up | **not cited yet**; staged as QSD21 |
| 4. The instruction table and the interpreter fallback | **not cited yet**; staged as QND26, QND27 |
| 5. The ARM64 emitter | **not cited yet**; staged as QSD22, QSD23, QSD24, QSD25 |
| 6. The register cache | **not cited yet**; staged as QSD26, QSD27, QSD28, QSD29 … |
| 7. Generated code: the dispatcher and the shared routines | **not cited yet**; staged as QSD31, QSD32 |
| 8. Code regions and how space is reused | **not cited yet**; staged as QSD33, QSD34, QSD35 |
| 9. Block exits and linking | **not cited yet**; staged as QSD36, QSD37 |
| 10. Fast-memory code paths and back-patching | **not cited yet**; staged as QSD38, QSD39, QSD40 |
| 11. Block-local optimisations as mechanisms | **not cited yet**; staged as QSD41, QSD42 |
| 12. Host CPU features and the host floating-point environment | **not cited yet**; staged as QTD1, QTD2, QTD3 |
| 13. What the JIT tells you about host performance | **not cited yet**; staged as QTD4, QTD5 |
| 14. 2025–2026 history of this directory, by theme | **not cited yet**; staged as QTD6 |
| Invariants | **not cited yet**; staged as QTD7 |
| Pitfalls | **not cited yet**; staged as QTD8 |
| How to change it | **not cited yet**; staged as QTD9 |
| How to check | **not cited yet**; staged as QTD10 |
| In flux at the pin | **not cited yet**; staged as QSD18 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-04 |
| Not covered | **not cited yet**; staged as expert-dolphin-link19-04 |

### 05-videocommon.md

- **Title:** VideoCommon: the video code as software
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QTD11, QTD12 |
| 2. Map | **not cited yet**; staged as QTD13 |
| 3. Back-end selection and start-up | **not cited yet**; staged as QTD14, QTD15, QTD16 |
| 4. Threads, queues and where the CPU waits | **not cited yet**; staged as QTD17, QTD18, QTD19, QTD20 … |
| · 4.1 Threading modes | **not cited yet**; staged as QTD17, QTD18, QTD19, QTD20 |
| · 4.2 AsyncRequests: the CPU thread's way in | **not cited yet**; staged as QTD21, QTD22 |
| · 4.3 Where the CPU or the video thread waits | **not cited yet**; staged as QTD23, QTD24, QTD25, QTD26 … |
| 5. The abstract graphics interface | **not cited yet**; staged as QTD28, QTD29, QTD30, QTD31 … |
| · 5.1 AbstractGfx | **not cited yet**; staged as QTD28, QTD29, QTD30 |
| · 5.2 The resource objects | **not cited yet**; staged as QTD31, QTD32 |
| · 5.3 The vertex manager contract | **not cited yet**; staged as QTD33 |
| · 5.4 Capability flags and how features are gated | **not cited yet**; staged as QUD1, QUD2 |
| 6. Configuration: latching and change bits | **not cited yet**; staged as QUD3, QUD4, QUD5 |
| 7. Batching and draw submission | **not cited yet**; staged as QUD6, QUD7, QUD8 |
| 8. Shaders and pipelines | **not cited yet**; staged as QGD1, QGD2, QGD3, QGD4 … |
| · 8.1 Unique IDs | **not cited yet**; staged as QUD9 |
| · 8.2 Compilation modes | **not cited yet**; staged as QND28, QND29 |
| · 8.3 The asynchronous compiler | **not cited yet**; staged as QGD1, QGD2, QGD3, QGD4 … |
| · 8.4 Start-up, reload and waiting | **not cited yet**; staged as QUD10, QUD11 |
| · 8.5 What causes a compile stall, and what trades it | **not cited yet**; staged as QUD12, QUD13 |
| 9. On-disk shader caches | **not cited yet**; staged as QUD14, QUD15, QUD16 |
| 10. The texture cache as a cache | **not cited yet**; staged as QND30, QND31, QND32, QND33 |
| 11. Framebuffer copies as data paths | **not cited yet**; staged as QUD17, QUD18, QUD19 |
| 12. CPU access to the frame (EFB peeks and pokes) | **not cited yet**; staged as QUD20, QUD21, QUD22, QUD23 |
| 13. Custom textures, assets and graphics mods | **not cited yet**; staged as QND34, QND35, QND36, QND37 |
| 14. Presentation | **not cited yet**; staged as QUD24, QUD25, QUD26 |
| 15. Performance metrics and statistics | **not cited yet**; staged as QND38, QND39, QND40, QND41 … |
| 16. History, January 2025 to the pin | **not cited yet**; staged as QUD27 |
| Invariants | **not cited yet**; staged as QUD28 |
| Pitfalls | **not cited yet**; staged as QUD29, QUD30 |
| How to change it | **not cited yet**; staged as QND43, QND44 |
| How to check | **not cited yet**; staged as QOD1, QOD2 |
| In flux at the pin | **not cited yet**; staged as QUD31 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-05 |
| Not covered | **not cited yet**; staged as QUD32 |

### 06-vulkan-backend.md

- **Title:** The Vulkan back end
- **Labels used:** [F7] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QUD33, QUD34, QUD35 |
| 2. Map | **not cited yet**; staged as QUD36 |
| 3. Start-up: library, instance, device, capabilities | **not cited yet**; staged as QKD1, QKD2, QKD3, QKD4 … |
| · 3.1 Loading the library, and a user-supplied driver on Android | **not cited yet**; staged as QOD3, QOD4, QOD5, QOD6 |
| · 3.2 Instance and device | **not cited yet**; staged as QKD1, QKD2, QKD3, QKD4 … |
| · 3.3 The capability struct | **not cited yet**; staged as QUD37, QUD38, QUD39 |
| · 3.4 Identifying the driver | **not cited yet**; staged as QLD1, QLD2, QLD3 |
| 4. Driver workarounds (DriverDetails) | **not cited yet**; staged as QKD10, QKD6, QKD7, QKD8 … |
| · 4.1 How matching works | **not cited yet**; staged as QVD1, QVD2 |
| · 4.2 Every Vulkan entry that can match on the Fold 7 | **not cited yet**; staged as QKD6, QKD7, QKD8, QKD9 |
| · 4.3 Qualcomm's driver against Turnip, on the Fold 7 | **not cited yet**; staged as QLD4, QLD5 |
| · 4.4 Adding an entry | **not cited yet**; staged as QKD10 |
| 5. Command buffers and submission | **not cited yet**; staged as QVD3, QVD4, QVD5 |
| 6. When the back end submits, and why | **not cited yet**; staged as QVD6, QVD7 |
| 7. State tracking and binding | **not cited yet**; staged as QVD8 |
| 8. Render passes, and what a tiled GPU pays | **not cited yet**; staged as QVD10, QVD11, QVD9 |
| 9. Memory: rings, staging, uploads, readbacks | **not cited yet**; staged as QVD12, QVD13 |
| 10. Textures, framebuffers, pipelines | **not cited yet**; staged as QVD14 |
| 11. Shaders: GLSL to SPIR-V | **not cited yet**; staged as QVD15 |
| 12. Swap chain and presentation on Android | **not cited yet**; staged as QVD16, QVD17, QVD18, QVD19 |
| 13. On-disk caches | **not cited yet**; staged as QVD20, QVD21, QVD22 |
| 14. Multithreading options and their defaults | **not cited yet**; staged as QOD7, QOD8 |
| 15. Bounding box and perf queries | **not cited yet**; staged as QVD23 |
| 16. History, January 2025 to the pin | **not cited yet**; staged as QVD24, QVD25 |
| Invariants | **not cited yet**; staged as QVD26 |
| Pitfalls | **not cited yet**; staged as QVD27 |
| How to change it | **not cited yet**; staged as QVD28 |
| How to check | **not cited yet**; staged as QOD9 |
| In flux at the pin | **not cited yet**; staged as QTD33 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-06 |
| Not covered | **not cited yet**; staged as QVD29 |

### 07-android-app.md

- **Title:** The Android app: Kotlin front end, JNI bridge, settings, storage, input, drivers
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QOD10 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link17-02 |
| 3. The Gradle project, beyond the version table | **not cited yet**; staged as QVD30, QVD31, QVD32, QVD33 |
| 4. Start-up and directory initialisation | **not cited yet**; staged as QWD1, QWD2 |
| 5. The JNI bridge | **not cited yet**; staged as QWD3, QWD4 |
| 6. Threads: who calls what | **not cited yet**; staged as QWD5, QWD6 |
| 7. The emulation screen and its lifecycle | **not cited yet**; staged as QOD11, QOD12, QOD13, QOD14 |
| 8. Settings: how an item reaches the core | **not cited yet**; staged as QOD15, QOD16, QOD17, QOD18 … |
| 9. The settings screens, with the keys behind the performance-relevant items | **not cited yet**; staged as QOD19 |
| 10. Storage | **not cited yet**; staged as QWD7, QWD8, QWD9 |
| 11. Input | **not cited yet**; staged as QWD10, QWD11 |
| 12. Custom GPU drivers | **not cited yet**; staged as QOD20, QOD21 |
| 13. Performance-related platform integration: what is there and what is not | **not cited yet**; staged as QWD12, QWD13, QWD14 |
| 14. Manifest, permissions, launching from other apps, TV, analytics | **not cited yet**; staged as QWD15, QWD16 |
| 15. Build, install side by side, capture logs | **not cited yet**; staged as QWD17, QWD18 |
| Invariants | **not cited yet**; staged as QOD22 |
| Pitfalls | **not cited yet**; staged as QOD23, QOD24 |
| How to change it | **not cited yet**; staged as expert-dolphin-link17-02 |
| How to check | **not cited yet**; staged as QWD19 |
| In flux at the pin | **not cited yet**; staged as QWD20 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-07 |
| Not covered | **not cited yet**; staged as QWD21 |

### 08-config-and-game-inis.md

- **Title:** Configuration: the layered settings system and game INI files
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QOD25 |
| 2. Map | **not cited yet**; staged as QND1 |
| 3. Where the files live | **not cited yet**; staged as QWD22 |
| 4. Layers and their precedence | **not cited yet**; staged as QHD1, QHD2, QHD3, QHD4 … |
| 5. Reading, setting, and reacting to changes | **not cited yet**; staged as QOD26 |
| 6. How game INI files reach the config system | **not cited yet**; staged as QOD27, QOD28, QWD23, QWD24 … |
| · 6.1 Matching a game | **not cited yet**; staged as QWD23 |
| · 6.2 Loading | **not cited yet**; staged as QOD27, QOD28 |
| · 6.3 Saving | **not cited yet**; staged as QWD24 |
| · 6.4 When the layers are loaded | **not cited yet**; staged as QWD25 |
| 7. What the tree ships for one game family: NFL Street | **not cited yet**; staged as QWD26 |
| 8. How a default for a game gets into the tree | **not cited yet**; staged as QPD1 |
| 9. Settings for host performance and host graphics | **not cited yet**; staged as QPD2, QPD3, QPD4, QPD5 |
| 10. Settings whose effect is on emulated behaviour | **not cited yet**; staged as QWD27, QWD28 |
| 11. Command line, movies, NetPlay and Android | **not cited yet**; staged as QPD6 |
| Invariants | **not cited yet**; staged as QWD29 |
| Pitfalls | **not cited yet**; staged as QXD1, QXD2 |
| How to change it | **not cited yet**; staged as QPD13 |
| How to check | **not cited yet**; staged as QXD3 |
| In flux at the pin | **not cited yet**; staged as QXD4 |
| Terms | **not cited yet**; staged as expert-dolphin-link17-03 |
| Not covered | **not cited yet**; staged as QPD7 |

### 09-testing-debugging-tools.md

- **Title:** Testing, debugging and tools: unit tests, logs, recorders, profilers, and finding a host-side fault on a phone
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QXD5 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-08 |
| 3. The unit test harness (host-side) | **not cited yet**; staged as QXD6, QXD7 |
| 4. What each test directory covers | **not cited yet**; staged as QXD8 |
| 5. Running the tests | **not cited yet**; staged as QXD9 |
| 6. Adding a test | **not cited yet**; staged as QXD10 |
| 7. Continuous integration and automated checks (host-side) | **not cited yet**; staged as QXD11 |
| 8. Recording and replay as software | **not cited yet**; staged as QXD12, QXD13, QXD14 |
| 9. Logging (host-side machinery) | **not cited yet**; staged as QXD15, QXD16, QXD17 |
| 10. The debugger and the GDB stub (interfaces) | **not cited yet**; staged as QXD18 |
| 11. Performance investigation on the host | **not cited yet**; staged as QPD10, QPD11, QPD8, QPD9 |
| 12. DolphinTool, DSPTool and the scripts | **not cited yet**; staged as QXD19 |
| 13. Locating a host-side problem on the phone, layer by layer | **not cited yet**; staged as QXD20, QXD21 |
| 14. Bisecting between development builds | **not cited yet**; staged as QXD22, QXD23 |
| 15. Bug reports | **not cited yet**; staged as QXD24 |
| Invariants | **not cited yet**; staged as QXD25 |
| Pitfalls | **not cited yet**; staged as QXD26 |
| How to change it | **not cited yet**; staged as expert-dolphin-link17-03 |
| How to check | **not cited yet**; staged as QYD1 |
| In flux at the pin | **not cited yet**; staged as QYD2 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-09 |
| Not covered | **not cited yet**; staged as QYD3 |

### 10-bleeding-edge-2026.md

- **Title:** Dolphin in 2026: what moved, what shipped, what is open
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QYD4, QYD5 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-09 |
| 3. How releases are cut, and what the clone holds | **not cited yet**; staged as QYD6, QYD7, QYD8 |
| 4. By area: what changed and what is still moving | **not cited yet**; staged as QKD11, QKD12, QKD13, QKD14 … |
| · 4.1 The Android app | **not cited yet**; staged as QYD10, QYD11, QYD12, QYD9 |
| · 4.2 Vulkan, driver workarounds and other host graphics | **not cited yet**; staged as QKD11, QKD12, QKD13, QKD14 … |
| · 4.3 The ARM64 JIT and the shared JIT code | **not cited yet**; staged as QYD13 |
| · 4.4 Video infrastructure | **not cited yet**; staged as QYD14 |
| · 4.5 The core's host-side structure | **not cited yet**; staged as QYD15, QYD16 |
| · 4.6 Build system and dependencies | **not cited yet**; staged as QYD17 |
| · 4.7 The desktop user interface | **not cited yet**; staged as expert-dolphin-link19-09 |
| · 4.8 Tooling and tests | **not cited yet**; staged as QXD10 |
| · 4.9 The security wave | **not cited yet**; staged as QYD18 |
| · 4.10 Project policy | **not cited yet**; staged as QYD19 |
| 5. Per release: notable changes between tags | **not cited yet**; staged as QPD12, QPD13 |
| 6. Open at the pin: pull requests that show direction | **not cited yet**; staged as QYD20, QYD21 |
| 7. Who works on what (2026, non-merge commits) | **not cited yet**; staged as QYD22 |
| 8. What to watch on a recent Snapdragon phone | **not cited yet**; staged as QKD17, QKD18, QKD19, QKD20 |
| Invariants | **not cited yet**; staged as QYD23 |
| Pitfalls | **not cited yet**; staged as QZD1, QZD2 |
| How to check | **not cited yet**; staged as expert-dolphin-link19-10 |
| In flux at the pin | **not cited yet**; staged as QZD3, QZD4 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-10 |
| Not covered | **not cited yet**; staged as QZD5 |

### 11-recipes-and-pitfalls.md

- **Title:** Dolphin recipes and pitfalls: host-side changes, one exemplar each
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QZD10, QZD6, QZD7 |
| 2. Map | **not cited yet**; staged as QZD10, expert-dolphin-link17-03 |
| 3. Walk-throughs of host-side changes | **not cited yet**; staged as QKD21, QKD22, QKD23, QKD24 … |
| · 3.1 A configuration setting, end to end | **not cited yet**; staged as QPD14, QPD15, QZD10 |
| · 3.2 A graphics driver workaround | **not cited yet**; staged as QKD21, QKD22, QKD23, QZD10 |
| · 3.3 Using a Vulkan extension | **not cited yet**; staged as QKD24, QKD25, QKD26, QZD10 |
| · 3.4 An Android lifecycle fix | **not cited yet**; staged as QZD10, QZD8, QZD9 |
| · 3.5 An Android storage or file-access fix | **not cited yet**; staged as QZD10, QZD11, QZD12 |
| · 3.6 A build-system or dependency update | **not cited yet**; staged as QMD10, QMD11, QMD12, QMD13 … |
| · 3.7 A unit test for a host-side utility | **not cited yet**; staged as QZD10, QZD13, QZD14 |
| · 3.8 A desktop UI fix | **not cited yet**; staged as QZD10, expert-dolphin-link17-03 |
| 4. A taxonomy of host-side bugs, 2025–2026 | **not cited yet**; staged as QPD16, QZD10 |
| 5. Checklist before handing an AI-assisted change to the owner | **not cited yet**; staged as QZD10, QZD15 |
| 6. Requests an AI must decline | **not cited yet**; staged as QPD17, QPD18, QPD19, QZD10 |
| Invariants | **not cited yet**; staged as QZD10, QZD16 |
| Pitfalls | **not cited yet**; staged as QZD10 |
| How to change it | **not cited yet**; staged as QZD10, expert-dolphin-link19-10 |
| How to check | **not cited yet**; staged as QZD10, QZD15 |
| In flux at the pin | **not cited yet**; staged as QZD10, QZD17 |
| Terms | **not cited yet**; staged as QZD10, expert-dolphin-link19-10 |
| Not covered | **not cited yet**; staged as QZD10, QZD18 |

### README.md

- **Title:** Dolphin: index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The files | **not cited yet**; staged as QPD20 |
| By symptom on the phone | **not cited yet**; staged as QLD6, QLD7 |
| Facts that hold across the folder | **not cited yet**; staged as QZD19, QZD20 |
| How these files were checked | **not cited yet**; staged as QZD21 |

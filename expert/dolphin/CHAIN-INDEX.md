# Chain index: expert/dolphin

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 12; cited by the chain: 12; not cited: 0.
- Sections: 267; in the chain: 178; not cited yet: 89.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/dolphin`): 0 ready to fold in, 0 need a label first, 88 staged in `chain-inbox/` (read, waiting to be folded in), 1 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files

### 01-tree-build-contributing.md

- **Title:** Dolphin's tree, its build, and its contribution rules
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QQD1 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-01 |
| 3. The zone table: which library is on which side | D19.149 |
| 4. Externals | D19.150, D19.151 |
| 5. Data/Sys | D19.88, D19.89 |
| 6. The build | (inside it) |
| · 6.1 CMake: requirements and the options that matter | D19.152 |
| · 6.2 Presets | **not cited yet**; staged as expert-dolphin-link17-01 |
| · 6.3 Android through Gradle | D19.153, D19.154 |
| 7. The legal rules, and what they mean in practice | D19.131, D19.155 |
| 8. Coding style | **not cited yet**; staged as QMD1 |
| 9. Pull requests, commit messages and releases | D19.156, D19.157 |
| 10. Licences and file headers | D4.46, D4.47 |
| Invariants | D19.82, D19.83 |
| Pitfalls | D19.158 |
| How to change it | **not cited yet**; staged as QMD7 |
| How to check | D19.159 |
| In flux at the pin | **not cited yet**; staged as QPD17 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-01 |
| Not covered | **not cited yet**; staged as expert-dolphin-link19-01 |

### 02-core-threads-timing-state.md

- **Title:** The core as software: the system object, threads, the scheduler, save states
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D19.160, D19.161 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-01 |
| 3. Core::System and what it owns | D19.162 |
| 4. Start, run, pause, stop: the state machine | (inside it) |
| · 4.1 Boot sequence | D19.163, D19.164, D19.165 |
| · 4.2 Pause, resume, frame step | D19.166 |
| · 4.3 Stop and shut-down | D19.167 |
| 5. Threads at run time | D19.90, D19.91, D19.92 |
| 6. Touching state from another thread | D19.168 |
| 7. Determinism as a host switch | D19.169 |
| 8. CoreTiming as software | D19.170, D19.171 |
| 9. The throttle, the speed limit and audio: host pacing | D19.77, D19.78, D19.79, D19.80, D19.81 |
| 10. Save states as a software mechanism | (inside it) |
| · 10.1 PointerWrap | **not cited yet**; staged as QRD8 |
| · 10.2 The order of the top-level pass | **not cited yet**; staged as expert-dolphin-link19-02 |
| · 10.3 Saving and loading | D19.67, D19.172, D19.173, D19.174, D19.175 |
| 11. Source/Core/Common/: what a contributor uses | **not cited yet** |
| 12. The emulated-behaviour directories: a map only | **not cited yet**; staged as QQD2 |
| 13. The host interface | D19.176 |
| Invariants | D19.93 |
| Pitfalls | D19.177 |
| How to change it | **not cited yet**; staged as QND8 |
| How to check | D19.178, D19.179 |
| In flux at the pin | **not cited yet**; staged as QQD14 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-02 |
| Not covered | **not cited yet**; staged as QPD7 |

### 03-jit-infrastructure.md

- **Title:** The CPU cores and the JIT's shared machinery
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D19.180 |
| 2. Map | **not cited yet**; staged as QND18 |
| 3. The CPU cores, and how one is chosen | D19.94, D19.95, D19.96 |
| 4. JitBase: options, state and the settings it watches | D19.97, D19.98, D19.99, D19.100 |
| 5. The analyser as a producer of data | D19.181, D19.182 |
| 6. The block cache as a data structure | D19.183, D19.184, D19.185, D19.186 |
| 7. Invalidation and full clears: which event clears what | D19.101, D19.102 |
| 8. Assumptions that are checked at run time | D19.187, D19.188 |
| 9. Fastmem as a host mechanism | D19.103, D19.104, D19.105, D19.106 |
| 10. Code memory, W^X and the BLR stack guard | D19.189, D19.190, D19.191 |
| 11. Profiling and debugging hooks | D19.192, D19.193, D19.194, D19.195 |
| 12. The cached interpreter | D19.196 |
| Invariants | **not cited yet**; staged as QND22 |
| Pitfalls | D19.107 |
| How to change it | **not cited yet**; staged as QND25 |
| How to check | D19.197, D19.198 |
| In flux at the pin | D19.199, D19.200 |
| Terms | **not cited yet**; staged as expert-dolphin-link19-03 |
| Not covered | D19.201 |

### 04-jitarm64.md

- **Title:** JitArm64: the ARM64 JIT's host-side machinery
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D19.202 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-03 |
| 3. Class layout and start-up | D19.203 |
| 4. The instruction table and the interpreter fallback | D19.108, D19.109 |
| 5. The ARM64 emitter | D19.204, D19.205, D19.206, D19.207 |
| 6. The register cache | D19.208, D19.209, D19.210, D19.211, D19.212 |
| 7. Generated code: the dispatcher and the shared routines | D19.213, D19.214 |
| 8. Code regions and how space is reused | D19.215, D19.216, D19.217 |
| 9. Block exits and linking | D19.218, D19.219 |
| 10. Fast-memory code paths and back-patching | D19.220, D19.221, D19.222 |
| 11. Block-local optimisations as mechanisms | D19.223, D19.224 |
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
- **Cited as a whole by:** D19.62, D19.63, D19.64, D19.66

| Section | Chain lines |
|---|---|
| 1. The model in one screen | (the file as a whole) |
| 2. Map | (the file as a whole) |
| 3. Back-end selection and start-up | (the file as a whole) |
| 4. Threads, queues and where the CPU waits | (the file as a whole) |
| · 4.1 Threading modes | (the file as a whole) |
| · 4.2 AsyncRequests: the CPU thread's way in | (the file as a whole) |
| · 4.3 Where the CPU or the video thread waits | (the file as a whole) |
| 5. The abstract graphics interface | (the file as a whole) |
| · 5.1 AbstractGfx | (the file as a whole) |
| · 5.2 The resource objects | (the file as a whole) |
| · 5.3 The vertex manager contract | (the file as a whole) |
| · 5.4 Capability flags and how features are gated | (the file as a whole) |
| 6. Configuration: latching and change bits | (the file as a whole) |
| 7. Batching and draw submission | (the file as a whole) |
| 8. Shaders and pipelines | (inside it) |
| · 8.1 Unique IDs | (the file as a whole) |
| · 8.2 Compilation modes | D19.110, D19.111 |
| · 8.3 The asynchronous compiler | D19.73, D19.74, D19.75, D19.76 |
| · 8.4 Start-up, reload and waiting | (the file as a whole) |
| · 8.5 What causes a compile stall, and what trades it | (the file as a whole) |
| 9. On-disk shader caches | (the file as a whole) |
| 10. The texture cache as a cache | D19.112, D19.113, D19.114, D19.115 |
| 11. Framebuffer copies as data paths | (the file as a whole) |
| 12. CPU access to the frame (EFB peeks and pokes) | (the file as a whole) |
| 13. Custom textures, assets and graphics mods | D19.116, D19.117, D19.118, D19.119 |
| 14. Presentation | (the file as a whole) |
| 15. Performance metrics and statistics | D19.120, D19.121, D19.122, D19.123 |
| 16. History, January 2025 to the pin | (the file as a whole) |
| Invariants | (the file as a whole) |
| Pitfalls | (the file as a whole) |
| How to change it | (the file as a whole) |
| How to check | (the file as a whole) |
| In flux at the pin | (the file as a whole) |
| Terms | (the file as a whole) |
| Not covered | (the file as a whole) |

### 06-vulkan-backend.md

- **Title:** The Vulkan back end
- **Labels used:** [F7] [inferred]
- **Cited as a whole by:** D19.62, D19.63, D19.66

| Section | Chain lines |
|---|---|
| 1. The model in one screen | (the file as a whole) |
| 2. Map | (the file as a whole) |
| 3. Start-up: library, instance, device, capabilities | (inside it) |
| · 3.1 Loading the library, and a user-supplied driver on Android | D19.67 |
| · 3.2 Instance and device | D19.133, D19.134, D19.135, D19.136 |
| · 3.3 The capability struct | (the file as a whole) |
| · 3.4 Identifying the driver | D19.58 |
| 4. Driver workarounds (DriverDetails) | (inside it) |
| · 4.1 How matching works | (the file as a whole) |
| · 4.2 Every Vulkan entry that can match on the Fold 7 | D19.137 |
| · 4.3 Qualcomm's driver against Turnip, on the Fold 7 | D19.59 |
| · 4.4 Adding an entry | D19.139 |
| 5. Command buffers and submission | (the file as a whole) |
| 6. When the back end submits, and why | (the file as a whole) |
| 7. State tracking and binding | (the file as a whole) |
| 8. Render passes, and what a tiled GPU pays | (the file as a whole) |
| 9. Memory: rings, staging, uploads, readbacks | (the file as a whole) |
| 10. Textures, framebuffers, pipelines | (the file as a whole) |
| 11. Shaders: GLSL to SPIR-V | (the file as a whole) |
| 12. Swap chain and presentation on Android | (the file as a whole) |
| 13. On-disk caches | (the file as a whole) |
| 14. Multithreading options and their defaults | (the file as a whole) |
| 15. Bounding box and perf queries | (the file as a whole) |
| 16. History, January 2025 to the pin | (the file as a whole) |
| Invariants | (the file as a whole) |
| Pitfalls | (the file as a whole) |
| How to change it | (the file as a whole) |
| How to check | (the file as a whole) |
| In flux at the pin | (the file as a whole) |
| Terms | (the file as a whole) |
| Not covered | (the file as a whole) |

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
| 8. Settings: how an item reaches the core | D19.67, D19.70, D19.171 |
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
- **Cited as a whole by:** D19.64, D19.65

| Section | Chain lines |
|---|---|
| 1. The model in one screen | (the file as a whole) |
| 2. Map | (the file as a whole) |
| 3. Where the files live | (the file as a whole) |
| 4. Layers and their precedence | D19.68, D19.69, D19.70, D19.71, D19.72 |
| 5. Reading, setting, and reacting to changes | (the file as a whole) |
| 6. How game INI files reach the config system | (the file as a whole) |
| · 6.1 Matching a game | (the file as a whole) |
| · 6.2 Loading | (the file as a whole) |
| · 6.3 Saving | (the file as a whole) |
| · 6.4 When the layers are loaded | (the file as a whole) |
| 7. What the tree ships for one game family: NFL Street | (the file as a whole) |
| 8. How a default for a game gets into the tree | D19.124 |
| 9. Settings for host performance and host graphics | D19.90, D19.98, D19.125 |
| 10. Settings whose effect is on emulated behaviour | D19.91 |
| 11. Command line, movies, NetPlay and Android | D19.126 |
| Invariants | (the file as a whole) |
| Pitfalls | D19.225, D19.226 |
| How to change it | (the file as a whole) |
| How to check | D19.227 |
| In flux at the pin | D19.228 |
| Terms | (the file as a whole) |
| Not covered | (the file as a whole) |

### 09-testing-debugging-tools.md

- **Title:** Testing, debugging and tools: unit tests, logs, recorders, profilers, and finding a host-side fault on a phone
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D19.229 |
| 2. Map | **not cited yet**; staged as expert-dolphin-link19-08 |
| 3. The unit test harness (host-side) | D19.230, D19.231 |
| 4. What each test directory covers | D19.232 |
| 5. Running the tests | D19.233 |
| 6. Adding a test | D19.234 |
| 7. Continuous integration and automated checks (host-side) | D19.235 |
| 8. Recording and replay as software | D19.236, D19.237, D19.238 |
| 9. Logging (host-side machinery) | D19.239, D19.240, D19.241 |
| 10. The debugger and the GDB stub (interfaces) | D19.242 |
| 11. Performance investigation on the host | D19.121, D19.127, D19.128 |
| 12. DolphinTool, DSPTool and the scripts | D19.243 |
| 13. Locating a host-side problem on the phone, layer by layer | D19.244, D19.245 |
| 14. Bisecting between development builds | D19.246, D19.247 |
| 15. Bug reports | D19.248 |
| Invariants | D19.249 |
| Pitfalls | D19.250 |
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
| 4. By area: what changed and what is still moving | D19.132 |
| · 4.1 The Android app | (by its parent section) |
| · 4.2 Vulkan, driver workarounds and other host graphics | D19.137, D19.138, D19.140, D19.141 |
| · 4.3 The ARM64 JIT and the shared JIT code | (by its parent section) |
| · 4.4 Video infrastructure | D19.115 |
| · 4.5 The core's host-side structure | (by its parent section) |
| · 4.6 Build system and dependencies | (by its parent section) |
| · 4.7 The desktop user interface | (by its parent section) |
| · 4.8 Tooling and tests | (by its parent section) |
| · 4.9 The security wave | (by its parent section) |
| · 4.10 Project policy | D19.131, D19.155 |
| 5. Per release: notable changes between tags | **not cited yet**; staged as QPD12, QPD13 |
| 6. Open at the pin: pull requests that show direction | **not cited yet**; staged as QYD20, QYD21 |
| 7. Who works on what (2026, non-merge commits) | **not cited yet**; staged as QYD22 |
| 8. What to watch on a recent Snapdragon phone | D19.142, D19.143, D19.144 |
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
| 3. Walk-throughs of host-side changes | (inside it) |
| · 3.1 A configuration setting, end to end | D19.129, D19.130 |
| · 3.2 A graphics driver workaround | D19.139, D19.145, D19.146 |
| · 3.3 Using a Vulkan extension | D19.147, D19.148 |
| · 3.4 An Android lifecycle fix | **not cited yet**; staged as QZD10, QZD8, QZD9 |
| · 3.5 An Android storage or file-access fix | **not cited yet**; staged as QZD10, QZD11, QZD12 |
| · 3.6 A build-system or dependency update | D19.84, D19.85, D19.86, D19.87 |
| · 3.7 A unit test for a host-side utility | **not cited yet**; staged as QZD10, QZD13, QZD14 |
| · 3.8 A desktop UI fix | **not cited yet**; staged as QZD10, expert-dolphin-link17-03 |
| 4. A taxonomy of host-side bugs, 2025–2026 | **not cited yet**; staged as QPD16, QZD10 |
| 5. Checklist before handing an AI-assisted change to the owner | **not cited yet**; staged as QZD10, QZD15 |
| 6. Requests an AI must decline | D19.131, D19.132 |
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
| By symptom on the phone | D19.60 |
| Facts that hold across the folder | **not cited yet**; staged as QZD19, QZD20 |
| How these files were checked | **not cited yet**; staged as QZD21 |

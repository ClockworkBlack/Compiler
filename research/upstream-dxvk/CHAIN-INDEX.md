# Chain index: research/upstream-dxvk

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 35; cited by the chain: 23; not cited: 12.
- Sections: 228; in the chain: 70; not cited yet: 158.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/upstream-dxvk`): 0 ready to fold in, 0 need a label first, 154 staged in `chain-inbox/` (read, waiting to be folded in), 4 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `02-architecture-overview.md`: DXVK 02: architecture overview
- `08-descriptors-and-binding-model.md`: DXVK 08: descriptors and the three binding models (legacy sets, descriptor buffers, descriptor heaps)
- `12-d3d9-and-d3d8.md`: DXVK 12: the D3D9 and D3D8 implementations
- `22-glossary.md`: DXVK 22: glossary
- `data/app-profiles.tsv`: Table (tab-separated), 259 lines; first: list	section	line	game	regex	options
- `data/commit-subject-tags.tsv`: Table (tab-separated), 29 lines; first: subject_tag	commits
- `data/commits-per-year.tsv`: Table (tab-separated), 11 lines; first: year	commits
- `data/config-options.tsv`: Table (tab-separated), 112 lines; first: option	section	type	code_default	in_dxvk_conf	dxvk_conf_shows	read_at
- `data/env-vars.tsv`: Table (tab-separated), 25 lines; first: variable	read_at
- `data/source-tree.tsv`: Table (tab-separated), 587 lines; first: path	lines
- `data/top-authors.tsv`: Table (tab-separated), 31 lines; first: author	commits_no_merges
- `sources.md`: Upstream DXVK: sources

## Files

### 01-what-dxvk-is-and-history.md

- **Title:** DXVK 01: what DXVK is, who makes it, and how it got here
- **Labels used:** [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZAD1, ZAD2 |
| 1. What DXVK is, and is not | **not cited yet**; staged as YZD5 |
| 2. People and pace | **not cited yet**; staged as ZAD3 |
| 3. Release history | D14.21 |
| · 0.x: making D3D11 work (2018) | (by its parent section) |
| · 1.x: stability and D3D9 (2019–2022) | (by its parent section) |
| · 2.x: Vulkan 1.3 and the modern core (2022–2025) | (by its parent section) |
| · 3.x: one shader compiler for DXVK and vkd3d-proton (2026) | (by its parent section) |
| 4. What was removed, and when | **not cited yet**; staged as JGD1, JGD2 |
| 5. Where to go next | **not cited yet**; staged as research-upstream-dxvk-link14-07 |

### 02-architecture-overview.md

- **Title:** DXVK 02: architecture overview
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZAD4 |
| 1. The layers | **not cited yet**; staged as ZAD4, ZAD5 |
| 2. The object model | **not cited yet**; staged as VND11 |
| 3. One draw call, end to end | **not cited yet**; staged as ZAD12 |
| 4. Threads | **not cited yet**; staged as ZAD6 |
| 5. Configuration flow | **not cited yet**; staged as VED15 |
| 6. Outside dependencies | **not cited yet**; staged as ZBD24 |

### 03-vulkan-requirements-and-device-selection.md

- **Title:** DXVK 03: what DXVK needs from a Vulkan driver, and how it picks and tunes a GPU
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | D14.1 |
| 1. The version and feature gate | **not cited yet**; staged as YYD1, YYD2, YYD3, YYD4 |
| 2. The 53 required features, grouped, and what DXVK uses them for | D14.2, M14.2 |
| · Vulkan 1.0 core (22) | (by its parent section) |
| · Vulkan 1.1 (2) | (by its parent section) |
| · Vulkan 1.2 (14) | (by its parent section) |
| · Vulkan 1.3 (8) | (by its parent section) |
| · Extensions (7 entries: 5 extensions, VK_EXT_robustness2 with two features, plus the swapchain) | (by its parent section) |
| 3. Optional features and what you lose without them | D14.10 |
| 4. Features DXVK switches off on purpose | D14.7, D14.10 |
| 5. Queues | **not cited yet**; staged as ZAD7, ZAD8 |
| 6. Choosing the GPU | **not cited yet**; staged as ZAD9 |
| 7. Per-driver tuning, in one table | D14.5 |
| 8. The Vulkan profile file | **not cited yet**; staged as ZAD10 |
| 9. Instance setup worth knowing | **not cited yet**; staged as ZAD11 |

### 04-command-stream-context-and-submission.md

- **Title:** DXVK 04: from a D3D call to a GPU submission (CS thread, context, command buffers, flushing)
- **Labels used:** [other] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | D14.16 |
| 1. The front end records closures, not Vulkan calls | **not cited yet**; staged as ZAD12, ZAD13 |
| 2. The CS thread | **not cited yet**; staged as ZAD14 |
| 3. DxvkContext: the state machine that records Vulkan | **not cited yet**; staged as VGD11, ZAD15, ZAD16, ZAD17 … |
| · 3.1 State tracking and commit | **not cited yet**; staged as ZAD15 |
| · 3.2 Render passes without render-pass objects | **not cited yet**; staged as ZAD16, ZAD17 |
| · 3.3 Barriers and hazard tracking | **not cited yet**; staged as ZAD18 |
| · 3.4 Hoisting: the init and transfer command buffers | **not cited yet**; staged as ZAD19 |
| · 3.5 Other context duties | **not cited yet**; staged as VGD11 |
| 4. Submitting a command list | **not cited yet**; staged as ZAD20 |
| 5. When DXVK decides to submit | D14.41 |
| 6. The submission and completion threads | **not cited yet**; staged as ZAD21, ZAD22 |
| 7. Every thread DXVK starts | **not cited yet**; staged as ZAD23, ZAD6 |
| 8. Synchronisation primitives used across the stack | **not cited yet**; staged as ZAD24 |
| 9. What this means in practice | D14.16 |

### 05-memory-resources-and-synchronization.md

- **Title:** DXVK 05: memory, resources, renaming, defragmentation and eviction
- **Labels used:** [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZAD25, ZAD26 |
| 1. The allocator's building blocks | **not cited yet**; staged as ZBD1, ZBD2 |
| 2. Picking memory types | **not cited yet**; staged as ZBD3 |
| 3. Renaming, relocation and stable addresses | **not cited yet**; staged as ZBD4 |
| 4. Budget, defragmentation and eviction | D14.14 |
| 5. Images: layouts, views and usage | **not cited yet**; staged as ZBD5, ZBD6 |
| 6. Sparse (tiled) resources | **not cited yet**; staged as ZBD7 |
| 7. Staging and uploads | **not cited yet**; staged as ZBD8 |
| 8. Shared resources and interop | **not cited yet**; staged as ZBD9 |
| 9. Reading the HUD's memory items | **not cited yet**; staged as ZBD10 |

### 06-shader-compilation-dxbc-spirv.md

- **Title:** DXVK 06: shader compilation, from DXBC and D3D9 bytecode to SPIR-V (dxbc-spirv)
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZBD11 |
| 1. A short history of DXVK's shader compilers | **not cited yet**; staged as ZBD11 |
| 2. dxbc-spirv in one page | **not cited yet**; staged as ZBD12 |
| 2.1 The legalisation pipeline, in order | **not cited yet**; staged as ZBD13 |
| 3. How DXVK drives it | **not cited yet**; staged as ZBD14, ZBD15, ZBD16, ZBD17 … |
| · 3.1 Creating a shader (D3D11 example) | **not cited yet**; staged as ZBD14, ZBD15 |
| · 3.2 Converting on a worker: DxvkIrShader::convertIr() | **not cited yet**; staged as ZBD16 |
| · 3.3 Per-pipeline code: getCode(bindings, linkage) | **not cited yet**; staged as ZBD17 |
| · 3.4 Device-level compile options | **not cited yet**; staged as ZBD18, ZBD19 |
| · 3.5 D3D11 slot mapping | **not cited yet**; staged as ZBD20 |
| 4. The IR shader cache (3.0+) | D14.19 |
| 5. Dumping and inspecting shaders | **not cited yet**; staged as ZBD21 |
| 6. Correctness rules worth knowing | **not cited yet**; staged as ZBD22, ZBD23 |
| 7. Built-in shaders | **not cited yet**; staged as ZBD24 |
| 8. Performance notes | **not cited yet**; staged as research-upstream-dxvk-link14-03 |

### 07-pipelines-gpl-and-stutter.md

- **Title:** DXVK 07: pipelines, graphics pipeline libraries and shader stutter
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | D14.11 |
| 1. Objects | **not cited yet**; staged as ZCD1, ZCD2 |
| 2. The GPL path step by step | **not cited yet**; staged as YXD1, YXD2, YXD3, YXD4 |
| 3. When the fast path is refused | **not cited yet**; staged as ZCD3 |
| 4. Worker threads and priorities | D14.18 |
| 5. Memory and lifetime | **not cited yet**; staged as YXD5, YXD6, YXD7 |
| 6. The state cache, 2018–2025 | **not cited yet**; staged as YXD8 |
| 7. Why upstream has no async, and what the forks do | **not cited yet**; staged as YXD10, YXD9 |
| 8. Practical rules | **not cited yet**; staged as ZCD4 |

### 08-descriptors-and-binding-model.md

- **Title:** DXVK 08: descriptors and the three binding models (legacy sets, descriptor buffers, descriptor heaps)
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZCD5 |
| 1. What D3D asks for | **not cited yet**; staged as ZCD6 |
| 2. Set layout | **not cited yet**; staged as ZCD7 |
| 3. The three models | **not cited yet**; staged as ZCD10, ZCD11, ZCD12, ZCD8 … |
| · 3.1 Legacy descriptor sets | **not cited yet**; staged as ZCD8 |
| · 3.2 Descriptor buffers (2.7, deprecated by 3.0) | **not cited yet**; staged as ZCD9 |
| · 3.3 Descriptor heaps (3.0) | **not cited yet**; staged as ZCD10, ZCD11 |
| · 3.4 Choosing, and overriding | **not cited yet**; staged as ZCD12 |
| 4. Push data | **not cited yet**; staged as ZCD13 |
| 5. Samplers | **not cited yet**; staged as ZCD14 |
| 6. Null descriptors and robustness | **not cited yet**; staged as ZCD15 |
| 7. Descriptor work off the CS thread | **not cited yet**; staged as ZAD6 |
| 8. What the models mean for a phone | **not cited yet**; staged as ZCD16 |

### 09-presentation-pacing-latency-hdr.md

- **Title:** DXVK 09: presentation, frame pacing, frame limiting, latency, Reflex and HDR
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZCD17, ZCD18 |
| 1. The presenter | D14.27 |
| · Present-mode policy (pickPresentMode) | (by its parent section) |
| 2. The blit at present | **not cited yet**; staged as ZCD19 |
| 3. Frame latency and the frame thread | D14.26 |
| 4. Frame-rate limiting | D14.26 |
| 5. Present timing (3.2) | D14.28 |
| 6. Reflex and latency markers | **not cited yet**; staged as ZCD20 |
| 7. HDR | **not cited yet**; staged as ZCD21, ZCD22 |
| 8. Fullscreen behaviour | **not cited yet**; staged as ZDD1 |
| 9. VR | **not cited yet**; staged as ZAD11 |
| 10. Practical checklist for pacing problems | **not cited yet**; staged as ZDD2 |

### 10-d3d11-and-d3d10.md

- **Title:** DXVK 10: the D3D11 and D3D10 implementations
- **Labels used:** [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZDD3 |
| 1. Device and feature levels | **not cited yet**; staged as ZDD4, ZDD5, ZDD6 |
| 2. Contexts | **not cited yet**; staged as ZDD7 |
| 3. Resources and mapping | **not cited yet**; staged as ZDD10, ZDD11, ZDD8, ZDD9 |
| · 3.1 Buffers | **not cited yet**; staged as ZDD8 |
| · 3.2 Textures: the five map modes | **not cited yet**; staged as ZDD9 |
| · 3.3 Initial data and creation-time uploads | **not cited yet**; staged as ZDD10 |
| · 3.4 Views and formats | **not cited yet**; staged as ZDD11 |
| 4. Pipeline state and draws | **not cited yet**; staged as ZDD12 |
| 5. Queries, events, fences | **not cited yet**; staged as ZDD13 |
| 6. Interop and extension interfaces | **not cited yet**; staged as ZDD14 |
| 7. Video | **not cited yet**; staged as ZDD15 |
| 8. D3D10 | D14.39 |
| 9. Things that surprise people | **not cited yet**; staged as ZDD16 |

### 11-dxgi.md

- **Title:** DXVK 11: the DXGI implementation (adapters, vendor spoofing, memory reports, outputs, swap chains)
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZDD17, ZDD18 |
| 1. Factories, adapters, devices | **not cited yet**; staged as ZDD18, ZDD19 |
| 2. Vendor and device ID reporting | **not cited yet**; staged as ZDD20 |
| 3. Memory reporting | D14.13 |
| 4. Outputs, monitors and modes | **not cited yet**; staged as ZDD21 |
| 5. Swap chains | D15.30 |
| 6. DXGI options at a glance | **not cited yet**; staged as ZDD22 |

### 12-d3d9-and-d3d8.md

- **Title:** DXVK 12: the D3D9 and D3D8 implementations
- **Labels used:** [doc] [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZED1 |
| 1. D3D9 architecture | **not cited yet**; staged as JGD3, JGD4, JGD5, JGD6 … |
| 2. Shaders | **not cited yet**; staged as ZED2 |
| 3. The fixed-function pipeline (3.0) | **not cited yet**; staged as ZED3 |
| 4. Resources and memory | **not cited yet**; staged as ZED4 |
| 5. Formats and vendor behaviour | **not cited yet**; staged as ZED5 |
| 6. Rendering features with D3D9-specific handling | **not cited yet**; staged as ZED6 |
| 7. D3D8 | **not cited yet**; staged as ZED7 |
| 8. Beyond D3D8: d7vk | **not cited yet**; staged as ZED8 |
| 9. D3D9 options in one place | **not cited yet** |

### 13-configuration-reference.md

- **Title:** DXVK 13: configuration reference (every option, every environment variable, the HUD)
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. How configuration is resolved | D17.17 |
| 2. Environment variables | D17.8 |
| 3. Options | M14.6 |
| · 3.1 dxvk. (backend, all APIs) | (by its parent section) |
| · 3.2 dxgi. (DXGI, D3D10/11 and D3D12 via vkd3d-proton) | (by its parent section) |
| · 3.3 d3d11. | (by its parent section) |
| · 3.4 d3d9. (also used by D3D8) | (by its parent section) |
| · 3.5 d3d8. | (by its parent section) |
| · 3.6 Options that no longer exist (seen in old guides) | (by its parent section) |
| 4. The HUD | **not cited yet**; staged as ZED9 |
| 5. Ready-made snippets | **not cited yet**; staged as research-upstream-dxvk-link14-05 |

### 14-app-profiles.md

- **Title:** DXVK 14: built-in app profiles (what DXVK changes per game, and why)
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZED10 |
| 1. How a profile is chosen | **not cited yet**; staged as ZED11, ZED12 |
| 2. Categories | **not cited yet**; staged as ZED13 |
| 3. Patterns worth recognising | D14.30 |
| 4. Changing or adding a profile for yourself | D14.30 |
| 5. Observations | **not cited yet**; staged as ZED14 |

### 14a-app-profile-list.md

- **Title:** DXVK 14a: every built-in app profile
- **Labels used:** [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| D3D12 games (vkd3d-proton on DXVK's DXGI) (7) | **not cited yet**; staged as JGD8 |
| D3D11 (and D3D10) games (90) | D14.30, M14.9 |
| D3D9 games (121) | **not cited yet**; staged as JGD9 |
| D3D8 games (39) | **not cited yet**; staged as JHD1 |
| Steam Deck only (SteamDeck=1) (1) | **not cited yet** |

### 15-build-packaging-native-arm64x.md

- **Title:** DXVK 15: building, packaging, DXVK-native and the new ARM64X builds
- **Labels used:** [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZED15 |
| 1. Requirements and submodules | **not cited yet**; staged as ZED16 |
| 2. Meson specifics | **not cited yet**; staged as ZED17, ZED18 |
| 3. The packaging scripts | **not cited yet**; staged as ZED19 |
| 4. ARM64X (2026) | D14.29, M14.15 |
| 5. DXVK-native | **not cited yet**; staged as ZED20 |
| 6. Continuous integration | **not cited yet**; staged as ZED21 |
| 7. Contributor rules (for anyone patching DXVK) | D14.34 |

### 16-deployment-wine-proton-windows.md

- **Title:** DXVK 16: getting DXVK into a game (Wine prefixes, Proton, launchers, Windows)
- **Labels used:** [doc] [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as YZD1, YZD9 |
| 1. Which DLLs an API needs | D15.30 |
| 2. A plain Wine prefix | **not cited yet**; staged as YZD4, YZD5 |
| 3. Proton | **not cited yet**; staged as YZD2, YZD3, YZD6, YZD7 … |
| 4. Launchers | **not cited yet**; staged as research-upstream-dxvk-link13 |
| 5. Windows | **not cited yet**; staged as ZFD1 |
| 6. Checking what is actually running | D14.36 |

### 17-debugging-and-profiling.md

- **Title:** DXVK 17: debugging, profiling and reporting
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZFD2 |
| 1. Logging | D14.31, M14.8 |
| 2. The HUD as a profiler | D14.36 |
| 3. DXVK_DEBUG modes | D14.37 |
| 4. Hang debugging (3.0.2) | D14.37 |
| 5. Capture tools | **not cited yet**; staged as ZFD3, ZFD4 |
| 6. Making problems reproducible | D14.33 |
| 7. Reporting upstream | **not cited yet**; staged as YZD10, YZD11 |

### 18-performance-guide.md

- **Title:** DXVK 18: performance, for players and for developers
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as research-upstream-dxvk-link14-06 |
| 1. For players and tuners | D14.33 |
| 2. For developers and porters (paraphrasing the guidelines) | **not cited yet**; staged as ZFD5 |
| 3. Costs DXVK adds that native drivers don't | **not cited yet**; staged as ZFD6 |
| 4. Upstream's own expectations by version | D14.41 |

### 19-forks-and-ecosystem.md

- **Title:** DXVK 19: forks, spin-offs and neighbouring projects
- **Labels used:** [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZFD7 |
| 1. Lineage | **not cited yet**; staged as ZFD8 |
| 2. Proton and Valve | **not cited yet**; staged as YZD12 |
| 3. Asynchronous shader compilation | D17.19 |
| 4. DXVK-Sarek (older GPUs) | **not cited yet**; staged as ZFD10, ZFD9 |
| 5. D7VK (Direct3D 7, 6, 5 and 3) | **not cited yet**; staged as ZFD11 |
| 6. Android packaging | **not cited yet**; staged as ZFD12 |
| 7. Neighbours that DXVK works with | D15.32 |
| 8. Choosing between upstream and a fork | **not cited yet**; staged as ZFD13 |

### 20-dxvk-on-the-fold-7.md

- **Title:** DXVK 20: DXVK on the Fold 7
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as research-upstream-dxvk-link14-06 |
| 1. What is running now | D2.22, D14.15, D16.18, M16.14, D17.3, D17.4 |
| 2. What DXVK decides when it meets these drivers | D14.3, D14.4, D14.7, D14.9, D14.28, M14.3 |
| 3. Tiler mode: what changes on the phone | D14.6 |
| 4. Frame pacing, the cap and latency | D14.27, D14.28, D17.17, M17.7 |
| 5. Shader compilation and stutter on the phone | D14.12, D14.18, D14.19, D14.20, D14.36 |
| 6. Memory on the phone | D14.14, D17.18 |
| 7. Which DXVK for GTA V on the Fold 7 | D14.20, D14.22, D14.23, D14.24, D14.25, M14.4 |
| 8. ARM64EC and ARM64X builds | D14.17 |
| 9. Seeing what DXVK decided | D14.32, M14.5, D17.20 |
| 10. What upstream will and will not do | D14.34 |

### 21-source-map.md

- **Title:** DXVK 21: source map
- **Labels used:** [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Where to look for… | **not cited yet**; staged as research-upstream-dxvk-link14-08 |
| 2. src/dxvk: the backend (69 file stems, about 76,000 lines with HUD and shaders) | **not cited yet**; staged as ZAD4 |
| 3. Front ends | D14.39 |
| 4. Support code | **not cited yet**; staged as VDD2 |
| 5. dxbc-spirv (subprojects/dxbc-spirv, about 76,000 lines with tests) | **not cited yet**; staged as ZAD4 |

### 22-glossary.md

- **Title:** DXVK 22: glossary
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

### README.md

- **Title:** Upstream DXVK (December 2026)
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The findings that matter most | M14.1 |
| Files | **not cited yet** |
| Labels | **not cited yet** |
| How this was done | **not cited yet**; staged as ZFD17 |

### claims-ledger.md

- **Title:** Upstream DXVK: claims ledger
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| History and project | **not cited yet**; staged as ZFD14, ZFD15 |
| Core behaviour | D14.5, D14.13 |
| On the Fold 7 | D14.35 |
| Ecosystem | **not cited yet**; staged as ZFD16 |
| Observations about upstream (not reported anywhere; filing is the owner's call) | D14.38 |
| Corrections made while writing | **not cited yet**; staged as JHD2, JHD3 |
| Earlier repository claims this folder changes | **not cited yet**; staged as ZFD12 |

### data/app-profiles.tsv

- **Title:** Table (tab-separated), 259 lines; first: list	section	line	game	regex	options
- **Labels used:** none
- **Cited as a whole by:** no line

### data/commit-subject-tags.tsv

- **Title:** Table (tab-separated), 29 lines; first: subject_tag	commits
- **Labels used:** none
- **Cited as a whole by:** no line

### data/commits-per-year.tsv

- **Title:** Table (tab-separated), 11 lines; first: year	commits
- **Labels used:** none
- **Cited as a whole by:** no line

### data/config-options.tsv

- **Title:** Table (tab-separated), 112 lines; first: option	section	type	code_default	in_dxvk_conf	dxvk_conf_shows	read_at
- **Labels used:** none
- **Cited as a whole by:** no line

### data/env-vars.tsv

- **Title:** Table (tab-separated), 25 lines; first: variable	read_at
- **Labels used:** none
- **Cited as a whole by:** no line

### data/releases.tsv

- **Title:** Table (tab-separated), 97 lines; first: tag	tag_date	commits_since_previous_tag
- **Labels used:** none
- **Cited as a whole by:** D14.21

### data/source-tree.tsv

- **Title:** Table (tab-separated), 587 lines; first: path	lines
- **Labels used:** none
- **Cited as a whole by:** no line

### data/top-authors.tsv

- **Title:** Table (tab-separated), 31 lines; first: author	commits_no_merges
- **Labels used:** none
- **Cited as a whole by:** no line

### data/vulkan-features.tsv

- **Title:** Table (tab-separated), 171 lines; first: feature_or_extension	group	status
- **Labels used:** none
- **Cited as a whole by:** D14.2, M14.7

### sources.md

- **Title:** Upstream DXVK: sources
- **Labels used:** [F7] [doc] [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Primary sources read locally (cloned 2 December 2026) | **not cited yet**; staged as YZD2 |
| DXVK release pages | **not cited yet**; staged as ZFD15 |
| Forks, packagers and neighbours (project pages read on 2 December 2026) | **not cited yet**; staged as JHD4 |
| This repository | **not cited yet**; staged as ZFD17 |
| How sources were weighed | **not cited yet**; staged as ZFD18, ZFD19 |

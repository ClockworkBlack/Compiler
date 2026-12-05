# Chain index: expert/mesa

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 16; cited by the chain: 0; not cited: 16.
- Sections: 296; in the chain: 0; not cited yet: 296.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/mesa`): 0 ready to fold in, 0 need a label first, 296 staged in `chain-inbox/` (read, waiting to be folded in), 0 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-tree-build-ci.md`: Mesa's tree, its build, its CI and its releases, seen from Turnip
- `02-contributing-and-style.md`: Contributing to Mesa: style, commit messages, review and merging, for Turnip, ir3, NIR and the Vulkan runtime
- `03-nir.md`: NIR: the shared shader IR, its passes and how Turnip drives it
- `04-vulkan-runtime.md`: The common Vulkan runtime under Turnip: objects, dispatch, state, queues, caches and WSI
- `05-turnip-architecture.md`: Turnip's architecture: objects, kernel back ends, memory, submission, options and tracing
- `06-turnip-command-stream-and-state.md`: Turnip's command streams and state: tu_cs, draw states, dirty bits, pipelines, shaders and descriptors
- `07-turnip-tiled-rendering.md`: Turnip's tiled rendering: render passes, GMEM against sysmem, binning, LRZ
- `08-turnip-images-formats-blits.md`: Turnip's images, formats, clears and blits
- `09-ir3-compiler.md`: The ir3 shader compiler: NIR lowering, the IR, register allocation, scheduling, legalisation
- `10-adreno-hardware-generations.md`: Adreno hardware generations: the device table, the register database, packets and tools
- `11-debugging-and-testing.md`: Debugging and testing Turnip and its compilers
- `12-bleeding-edge-2026.md`: Mesa in 2026: what changed, what is moving, what is missing
- `13-recipes.md`: Recipes: the common Turnip and ir3 changes, step by step
- `14-pitfalls-and-review-checklist.md`: Turnip and ir3 bugs, counted: a taxonomy and two checklists
- `15-turnip-on-android.md`: Turnip on Android: the build, the two ways in, KGSL, buffers, options and packages
- `README.md`: Mesa: index

## Files

### 01-tree-build-ci.md

- **Title:** Mesa's tree, its build, its CI and its releases, seen from Turnip
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as SBD1, SBD10, SBD2, SBD3 … |
| 2. Map | **not cited yet**; staged as SBD11, SBD12, SBD13, SBD14 … |
| 3. src/freedreno/, directory by directory | **not cited yet**; staged as SBD28, SBD29, SBD30, SBD31 … |
| 4. The top-level build: defaults and what a build type turns on | **not cited yet**; staged as SBD42, SBD43, SBD44, SBD45 … |
| 5. The options that change a Turnip build | **not cited yet**; staged as SBD48, SBD49, SBD50, SBD51 … |
| 6. Code generated at build time | **not cited yet**; staged as SBD57, SBD58, SBD59, SBD60 … |
| 7. CI | **not cited yet**; staged as SBD63, SBD64, SBD65, SBD66 … |
| · 7.1 How the files fit together | **not cited yet**; staged as SBD63, SBD64, SBD65, SBD66 … |
| · 7.2 Which changes trigger Turnip jobs | **not cited yet**; staged as SBD70, SBD71, SBD72, SBD73 … |
| · 7.3 The Turnip jobs at the pin | **not cited yet**; staged as SBD77, SBD78, SBD79, SBD80 … |
| · 7.4 Suites and expectation files | **not cited yet**; staged as WKD16, WKD17 |
| · 7.5 Traces, fossils and performance | **not cited yet**; staged as WKD18 |
| · 7.6 The merge bot and farm switches | **not cited yet**; staged as WKD19 |
| 8. Building for Turnip | **not cited yet**; staged as SBD85, WKD15 |
| 9. Releases and stable branches | **not cited yet**; staged as SBD86, SBD87, SBD88, SBD89 … |
| Invariants | **not cited yet**; staged as SBD100, SBD95, SBD96, SBD97 … |
| Pitfalls | **not cited yet**; staged as SBD101, SBD102, SBD103, SBD104 … |
| How to change it | **not cited yet**; staged as SBD113, SBD114, WKD24 |
| How to check | **not cited yet**; staged as SBD115, expert-mesa-link12-01 |
| In flux at the pin | **not cited yet**; staged as SBD116, SBD117, SBD118, SBD119 … |
| Terms | **not cited yet**; staged as SBD121, SBD122, SBD123, SBD124 … |
| Not covered | **not cited yet**; staged as expert-mesa-link12-02 |

### 02-contributing-and-style.md

- **Title:** Contributing to Mesa: style, commit messages, review and merging, for Turnip, ir3, NIR and the Vulkan runtime
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WLD3, WLD4, WLD5 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-02 |
| 3. Formatting, as configured | **not cited yet**; staged as WLD6, WLD7, WLD8 |
| 4. How Turnip's C++ is written | **not cited yet**; staged as WLD10, WLD11, WLD9 |
| 5. Commit messages, as the log shows them | **not cited yet**; staged as WLD12, WLD13, WLD14, WLD15 … |
| · 5.1 Subject prefixes (2026, counted from git log --format=%s) | **not cited yet**; staged as WLD12 |
| · 5.2 Body | **not cited yet**; staged as WLD13 |
| · 5.3 Trailers | **not cited yet**; staged as WLD14, WLD15, WLD16 |
| · 5.4 Compiler statistics in commit messages | **not cited yet**; staged as WLD17 |
| 6. The merge-request workflow | **not cited yet**; staged as WLD18 |
| 7. What Turnip and ir3 reviewers evidently expect [inferred] | **not cited yet**; staged as WLD19, WLD20, WLD21 |
| 8. Who reviews these areas | **not cited yet**; staged as WLD22 |
| 9. The MR description and comments | **not cited yet**; staged as WLD23 |
| 10. Practical consequences for a commit prepared by an AI in this tree | **not cited yet**; staged as WLD24, WLD25 |
| 11. Reporting a bug | **not cited yet**; staged as WLD26 |
| Invariants | **not cited yet**; staged as WLD5 |
| Pitfalls | **not cited yet**; staged as WLD7 |
| How to change it | **not cited yet**; staged as WLD21 |
| How to check | **not cited yet**; staged as WLD12 |
| In flux at the pin | **not cited yet**; staged as WMD1 |
| Terms | **not cited yet**; staged as expert-mesa-link12-03 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-03 |

### 03-nir.md

- **Title:** NIR: the shared shader IR, its passes and how Turnip drives it
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WMD2, WMD3 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-03 |
| 3. The data model at the pin | **not cited yet**; staged as WMD4, WMD5, WMD6 |
| 4. Metadata and progress | **not cited yet**; staged as WHD1, WHD2, WHD3, WHD4 |
| 5. Writing a pass | **not cited yet**; staged as WMD7 |
| 6. Running passes: the macros and the debug switches | **not cited yet**; staged as WMD8 |
| 7. Algebraic rules | **not cited yet**; staged as WMD10, WMD9 |
| 8. The compiler options: what a backend asks for | **not cited yet**; staged as WMD11 |
| 9. The optimisation loop | **not cited yet**; staged as WMD12 |
| 10. IO: from variables to intrinsics, and linking | **not cited yet**; staged as WHD5, WHD6, WHD7, WHD8 |
| 11. SPIR-V to NIR, and what runs right after | **not cited yet**; staged as WMD13, WMD14 |
| 12. Serialisation and caches | **not cited yet**; staged as WMD15 |
| 13. Unit tests | **not cited yet**; staged as WMD16 |
| Invariants | **not cited yet**; staged as WMD3 |
| Pitfalls | **not cited yet**; staged as WMD3 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-03 |
| How to check | **not cited yet**; staged as WMD17 |
| In flux at the pin | **not cited yet**; staged as WND1 |
| Terms | **not cited yet**; staged as expert-mesa-link12-04 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-04 |

### 04-vulkan-runtime.md

- **Title:** The common Vulkan runtime under Turnip: objects, dispatch, state, queues, caches and WSI
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WND2 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-04 |
| 3. Objects: bases, casts, lifetimes | **not cited yet**; staged as WND3 |
| 4. Dispatch: generated tables, per-generation entry points, common fallbacks | **not cited yet**; staged as WND4, WND5 |
| 5. Extensions, features and properties | **not cited yet**; staged as WID1 |
| 6. Graphics state: dynamic state, pipeline state, libraries | **not cited yet**; staged as WND6 |
| 7. Queues, submission and sync | **not cited yet**; staged as WND7, WND8, WND9 |
| 8. Shader stages, pipeline caches and the disk cache | **not cited yet**; staged as WND10, WND11, WND12 |
| 9. Render passes: the runtime's versus Turnip's | **not cited yet**; staged as WND13 |
| 10. Command buffers | **not cited yet**; staged as expert-mesa-link12-04 |
| 11. Helpers: errors, logging, pNext chains, out-arrays, allocation, formats | **not cited yet**; staged as WND14 |
| 12. Android glue and WSI | **not cited yet**; staged as WND15, WND16, WND17 |
| Invariants | **not cited yet**; staged as WND8 |
| Pitfalls | **not cited yet**; staged as WND8 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-04 |
| How to check | **not cited yet**; staged as WND18 |
| In flux at the pin | **not cited yet**; staged as WND19 |
| Terms | **not cited yet**; staged as expert-mesa-link12-05 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-05 |

### 05-turnip-architecture.md

- **Title:** Turnip's architecture: objects, kernel back ends, memory, submission, options and tracing
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WOD1, WOD2 |
| 2. Map | **not cited yet**; staged as WLD12 |
| 3. Objects, and creating them | **not cited yet**; staged as WOD3, WOD4, WOD5 |
| 4. The kernel back ends | **not cited yet**; staged as WID2, WID3, WID4, WID5 … |
| · KGSL in depth | **not cited yet**; staged as WID2, WID3, WID4, WID5 … |
| · msm and virtio, briefly | **not cited yet**; staged as WID2, WID3, WOD1 |
| 5. Buffer objects and memory | **not cited yet**; staged as WID10, WID11, WID12, WID9 |
| 6. Queue submission, end to end | **not cited yet**; staged as WOD6, WOD7, WOD8 |
| 7. Features and properties | **not cited yet**; staged as WID14, WID15, WID16 |
| 8. drirc: per-application options | **not cited yet**; staged as WOD10, WOD11, WOD12, WOD13 … |
| 9. TU_DEBUG and the other variables | **not cited yet**; staged as WOD15, WOD16 |
| 10. Tracing: u_trace, perfetto and RMV | **not cited yet**; staged as WOD17 |
| 11. One source, three generations | **not cited yet**; staged as WOD18 |
| Invariants | **not cited yet**; staged as WID17 |
| Pitfalls | **not cited yet**; staged as WID13, WID18, WID19 |
| How to change it | **not cited yet**; staged as WOD9 |
| How to check | **not cited yet**; staged as WOD19 |
| In flux at the pin | **not cited yet**; staged as WOD20, WOD21 |
| Terms | **not cited yet**; staged as expert-mesa-link11-01 |
| Not covered | **not cited yet**; staged as WOO1 |

### 06-turnip-command-stream-and-state.md

- **Title:** Turnip's command streams and state: tu_cs, draw states, dirty bits, pipelines, shaders and descriptors
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WOD22 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-05 |
| 3. tu_cs: streams, reserving, sub-streams | **not cited yet**; staged as WOD23 |
| 4. Register packing | **not cited yet**; staged as WOD24 |
| 5. Draw-state groups | **not cited yet**; staged as WPD1 |
| 6. Dirty tracking and tu6_draw_common | **not cited yet**; staged as WND6 |
| 7. What a pipeline bakes, and binding it | **not cited yet**; staged as WPD2 |
| 8. Pipelines, libraries and the cache | **not cited yet**; staged as WPD3, WPD4 |
| 9. Shaders from the driver side | **not cited yet**; staged as WPD5 |
| 10. Descriptor sets | **not cited yet**; staged as WPD6, WPD7 |
| 11. Draws: buffers, parameters, indirect, tessellation, feedback | **not cited yet**; staged as WPD8, WPD9 |
| 12. Compute dispatch | **not cited yet**; staged as expert-mesa-link12-06 |
| 13. Secondaries and stale state | **not cited yet**; staged as WPD10, WPD11 |
| Invariants | **not cited yet**; staged as WOD24 |
| Pitfalls | **not cited yet**; staged as WPD12, WPD9 |
| How to change it | **not cited yet**; staged as WPD1 |
| How to check | **not cited yet**; staged as WPD13 |
| In flux at the pin | **not cited yet**; staged as WPD3 |
| Terms | **not cited yet**; staged as expert-mesa-link12-06 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-06 |

### 07-turnip-tiled-rendering.md

- **Title:** Turnip's tiled rendering: render passes, GMEM against sysmem, binning, LRZ
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WPD14, WPD15 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-06 |
| 3. Recording a render pass | **not cited yet**; staged as WPD16, WPD17, WPD18 |
| 4. Choosing GMEM or sysmem | **not cited yet**; staged as WQD1, WQD2, WQD3 |
| 5. The autotuner | **not cited yet**; staged as WQD4, WQD5, WQD6, WQD7 |
| 6. GMEM allocation and tile layout | **not cited yet**; staged as WQD10, WQD8, WQD9 |
| 7. Binning, the visibility stream and concurrent binning | **not cited yet**; staged as WQD11, WQD12, WQD13 |
| 8. Loads, stores, clears and resolves | **not cited yet**; staged as WQD14, WQD15, WQD16, WQD17 |
| 9. LRZ | **not cited yet**; staged as WQD18, WQD19, WQD20 |
| 10. Secondaries, suspend/resume and DXVK's render passes | **not cited yet**; staged as WQD21, WQD22 |
| 11. Queries across tiles | **not cited yet**; staged as WQD23 |
| 12. Fragment density maps, multiview and input attachments | **not cited yet**; staged as WQD4 |
| Invariants | **not cited yet**; staged as WQD21 |
| Pitfalls | **not cited yet**; staged as WQD12 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-07 |
| How to check | **not cited yet**; staged as WQD24, WQD25 |
| In flux at the pin | **not cited yet**; staged as WQD26 |
| Terms | **not cited yet**; staged as expert-mesa-link12-07 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-07 |

### 08-turnip-images-formats-blits.md

- **Title:** Turnip's images, formats, clears and blits
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WQD27, WQD28 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-07 |
| 3. Tile modes and the layout | **not cited yet**; staged as WQD29 |
| 4. UBWC: when it is on and what turns it off | **not cited yet**; staged as WRD1, WRD2, WRD3, WRD4 … |
| 5. Forced linear, and the other per-image decisions | **not cited yet**; staged as WRD6 |
| 6. Image views and the per-view state | **not cited yet**; staged as expert-mesa-link12-08 |
| 7. Formats and their feature bits | **not cited yet**; staged as WRD7, WRD8, WRD9 |
| 8. Copies, blits, resolves and clears | **not cited yet**; staged as WRD10, WRD11 |
| 9. Buffers, buffer views, sparse and external memory | **not cited yet**; staged as WRD12, WRD13, WRD14 |
| 10. Samplers and border colours | **not cited yet**; staged as WRD15 |
| 11. Sample locations and MSAA outside the tiles | **not cited yet**; staged as WRD7 |
| Invariants | **not cited yet**; staged as expert-mesa-link12-08 |
| Pitfalls | **not cited yet**; staged as WRD4 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-08 |
| How to check | **not cited yet**; staged as WRD16 |
| In flux at the pin | **not cited yet**; staged as WRD17 |
| Terms | **not cited yet**; staged as expert-mesa-link12-08 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-08 |

### 09-ir3-compiler.md

- **Title:** The ir3 shader compiler: NIR lowering, the IR, register allocation, scheduling, legalisation
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WRD18 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-08 |
| 3. The pipeline, in the order it runs | **not cited yet**; staged as WRD19, WRD20, WRD21, WRD22 … |
| 4. The IR | **not cited yet**; staged as WRD24 |
| 5. The instruction set and isaspec | **not cited yet**; staged as WSD1, WSD2 |
| 6. Register allocation | **not cited yet**; staged as WSD3, WSD4, WSD5 |
| 7. Scheduling, delay slots and legalisation | **not cited yet**; staged as WSD6, WSD8 |
| 8. Constants, UBOs and the preamble | **not cited yet**; staged as WSD10, WSD11, WSD12, WSD13 … |
| 9. Variants, keys and caches | **not cited yet**; staged as WSD14 |
| 10. Wave size, the register file and occupancy | **not cited yet**; staged as WSD15, WSD16, WSD17, WSD18 |
| 11. Stage specifics | **not cited yet**; staged as WSD19 |
| 12. What changes with the generation | **not cited yet**; staged as WSD20, WSD21, WSD22 |
| 13. Debugging switches | **not cited yet**; staged as WSD23, WSD24 |
| Invariants | **not cited yet**; staged as WSD25 |
| Pitfalls | **not cited yet**; staged as WSD26, WSD7 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-09 |
| How to check | **not cited yet**; staged as WSD27, WSD28 |
| In flux at the pin | **not cited yet**; staged as WSD7 |
| Terms | **not cited yet**; staged as expert-mesa-link12-09 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-09 |

### 10-adreno-hardware-generations.md

- **Title:** Adreno hardware generations: the device table, the register database, packets and tools
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WSD29 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-09 |
| 3. Identifying the GPU | **not cited yet**; staged as WID20, WID21 |
| 4. The device table | **not cited yet**; staged as WSD30, WSD31, WSD32, WSD33 |
| 5. The generations as the code sees them | **not cited yet**; staged as WID22 |
| 6. The Adreno 830's entry, and who reads it | **not cited yet**; staged as WID23, WID24, WID25 |
| 7. Quirks | **not cited yet**; staged as WID26 |
| 8. The register database | **not cited yet**; staged as WTD1 |
| 9. Packets | **not cited yet**; staged as WTD2 |
| 10. Concepts the driver code assumes | **not cited yet**; staged as WTD3, WTD4, WTD5, WTD6 |
| 11. Tools around the driver | **not cited yet**; staged as WTD7 |
| 12. The A8xx bring-up, by date | **not cited yet**; staged as WTD8, WTD9 |
| Invariants | **not cited yet**; staged as WTD10 |
| Pitfalls | **not cited yet**; staged as WID27 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-10 |
| How to check | **not cited yet**; staged as WTD11 |
| In flux at the pin | **not cited yet**; staged as WJD1 |
| Terms | **not cited yet**; staged as WJD2 |
| Not covered | **not cited yet**; staged as WTO1 |

### 11-debugging-and-testing.md

- **Title:** Debugging and testing Turnip and its compilers
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WTD12, WTD13 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-10 |
| 3. How options are read, and when | **not cited yet**; staged as WTD14, WTD15, WTD16, WTD17 |
| 4. Where messages go, and what a release build hides | **not cited yet**; staged as WTD18, WTD19 |
| 5. Mesa-wide and runtime switches that matter for a Vulkan driver | **not cited yet**; staged as WTD20, WTD21, WTD22, WTD23 |
| 6. TU_DEBUG as an isolation tool | **not cited yet**; staged as WTD24, WTD25 |
| 7. Locating a bug, layer by layer | **not cited yet**; staged as WTD26 |
| 8. Shaders: dump, replace, bisect, and the caches in the way | **not cited yet**; staged as WTD27 |
| 9. Command-stream capture: rd files and the decode tools | **not cited yet**; staged as WTD28, WTD29 |
| 10. Faults, hangs and device loss | **not cited yet**; staged as WJD3, WJD4, WJD5, WJD6 |
| 11. Performance: u_trace, Perfetto, counters and autotune | **not cited yet**; staged as WTD30, WTD31, WTD32 |
| 12. Tests | **not cited yet**; staged as WUD1, WUD2, WUD3 |
| 13. Bisecting a driver package on a phone | **not cited yet**; staged as WUD4 |
| 14. RenderDoc, validation and capture replay | **not cited yet**; staged as WUD5 |
| Invariants | **not cited yet**; staged as WSD14 |
| Pitfalls | **not cited yet**; staged as WUD21, WUL2 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-11 |
| How to check | **not cited yet**; staged as WTD14 |
| In flux at the pin | **not cited yet**; staged as expert-mesa-link12-11 |
| Terms | **not cited yet**; staged as expert-mesa-link12-11 |
| Not covered | **not cited yet**; staged as WTD29 |

### 12-bleeding-edge-2026.md

- **Title:** Mesa in 2026: what changed, what is moving, what is missing
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WJD7, WJD8 |
| 2. Map | **not cited yet**; staged as WUD6 |
| 3. The release train, and what each release brought Turnip | **not cited yet**; staged as WUD22, WUD7, WUD8, WUD9 |
| 4. Adreno 8xx at the pin | **not cited yet**; staged as WJD10, WJD11, WJD12, WJD13 … |
| 5. Features: what Turnip has, and what it lacks | **not cited yet**; staged as WUD10, WUD11, WUD12, WUD13 |
| 6. Tiling, the autotuner and LRZ in 2026 | **not cited yet**; staged as WUD14, WUD15, WUD16 |
| 7. The KGSL back end in 2026 | **not cited yet**; staged as WJD15, WJD16 |
| 8. ir3 in 2026 | **not cited yet**; staged as WSD7 |
| 9. NIR's core API: what an older patch has to change | **not cited yet**; staged as WUD17 |
| 10. The Vulkan runtime and its generators | **not cited yet**; staged as WUD18 |
| 11. The AI policy, as the log shows it | **not cited yet**; staged as WUD19 |
| 12. Who works on what (2026, from the log) | **not cited yet**; staged as WUD20 |
| 13. Outside the tree | **not cited yet**; staged as WVD1 |
| Pitfalls | **not cited yet**; staged as WVD2 |
| How to check | **not cited yet**; staged as WUD6 |
| In flux at the pin | **not cited yet**; staged as expert-mesa-link12-12 |
| Terms | **not cited yet**; staged as expert-mesa-link12-12 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-12 |

### 13-recipes.md

- **Title:** Recipes: the common Turnip and ir3 changes, step by step
- **Labels used:** [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WSD14 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-12 |
| 3. A TU_DEBUG flag | **not cited yet**; staged as WVD5 |
| 4. A drirc option and a per-application workaround | **not cited yet**; staged as WVD3, WVD4, WVD6 |
| 5. Exposing an extension or feature | **not cited yet**; staged as WJD17, WJD18 |
| 6. A dynamic state | **not cited yet**; staged as WVD7 |
| 7. A device id or a hardware quirk | **not cited yet**; staged as WVD8 |
| 8. A register definition fix | **not cited yet**; staged as WVD9 |
| 9. A NIR lowering pass in the Turnip/ir3 path | **not cited yet**; staged as WVD10, WVD11 |
| 10. An ir3 optimisation, with statistics | **not cited yet**; staged as WJD19 |
| 11. A tracepoint | **not cited yet**; staged as WVD12 |
| 12. A tiling or LRZ bug fix | **not cited yet**; staged as WVD13 |
| 13. A CI expectation or flake | **not cited yet**; staged as WUD1 |
| 14. A stable backport | **not cited yet**; staged as expert-mesa-link12-12 |
| Invariants | **not cited yet**; staged as expert-mesa-link12-12 |
| Pitfalls | **not cited yet**; staged as expert-mesa-link12-13 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-13 |
| How to check | **not cited yet**; staged as WTD11 |
| In flux at the pin | **not cited yet**; staged as WVD6 |
| Terms | **not cited yet**; staged as expert-mesa-link12-13 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-13 |

### 14-pitfalls-and-review-checklist.md

- **Title:** Turnip and ir3 bugs, counted: a taxonomy and two checklists
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WWD1 |
| 2. Map | **not cited yet**; staged as WWD1 |
| 3. The taxonomy, counted | **not cited yet**; staged as WWD2 |
| 4. Turnip's classes, with lessons | **not cited yet**; staged as WWD3, WWD4, WWD6, WWD7 |
| 5. ir3's classes, with lessons | **not cited yet**; staged as WWD5 |
| 6. The common, register and layout classes | **not cited yet**; staged as WWD8 |
| 7. What the trailers themselves get wrong | **not cited yet**; staged as WWD9 |
| 8. Before you hand over a patch | **not cited yet**; staged as WUD1 |
| 9. Reviewing someone else's Turnip or ir3 patch | **not cited yet**; staged as expert-mesa-link12-13 |
| Invariants | **not cited yet**; staged as WWD1 |
| Pitfalls | **not cited yet**; staged as WWD10 |
| How to change it | **not cited yet**; staged as expert-mesa-link12-13 |
| How to check | **not cited yet**; staged as WWD1 |
| In flux at the pin | **not cited yet**; staged as WSD7 |
| Terms | **not cited yet**; staged as expert-mesa-link12-14 |
| Not covered | **not cited yet**; staged as expert-mesa-link12-14 |

### 15-turnip-on-android.md

- **Title:** Turnip on Android: the build, the two ways in, KGSL, buffers, options and packages
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WXD1 |
| 2. Map | **not cited yet**; staged as expert-mesa-link12-14 |
| 3. Building for Android with the NDK | **not cited yet**; staged as WXD2, WXD3 |
| 4. The Android allow list: why a package can hide KHR extensions | **not cited yet**; staged as WJD20, WJD21, WJD22 |
| 5. The KGSL back end, from the Android side | **not cited yet**; staged as WJD23, WJD24, WJD25 |
| 6. Window-system integration and buffers on Android | **not cited yet**; staged as WXD5, WXD6 |
| 7. libadrenotools: how a package is loaded without root [web] | **not cited yet**; staged as WXD7 |
| 8. Options, logs and caches on a phone | **not cited yet**; staged as WXD8, WXD9 |
| 9. The Adreno 830 at the pin, and this phone | **not cited yet**; staged as WXD10 |
| 10. Who builds packages, and what cannot be verified [web] | **not cited yet**; staged as WXD11, WXD12 |
| Invariants | **not cited yet**; staged as WID3, WJD26 |
| Pitfalls | **not cited yet**; staged as WXD13, WXD4 |
| How to change it | **not cited yet**; staged as WJD27 |
| How to check | **not cited yet**; staged as WXD14 |
| In flux at the pin | **not cited yet**; staged as WJD28, WJD29 |
| Terms | **not cited yet**; staged as expert-mesa-link12-14 |
| Not covered | **not cited yet**; staged as WXO2 |

### README.md

- **Title:** Mesa: index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The files | **not cited yet**; staged as expert-mesa-link12-14 |
| By symptom on the phone | **not cited yet**; staged as WXD15 |
| Facts that hold across the folder | **not cited yet**; staged as WXD16, WXD17, WXD18 |
| How these files were checked | **not cited yet**; staged as expert-mesa-link12-14 |

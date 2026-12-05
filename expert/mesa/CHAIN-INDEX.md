# Chain index: expert/mesa

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 16; cited by the chain: 0; not cited: 16.
- Sections: 296; in the chain: 0; not cited yet: 296.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/mesa`): 294 ready to fold in, 0 need a label first, 2 hold nothing to fold in.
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
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. src/freedreno/, directory by directory | **not cited yet** |
| 4. The top-level build: defaults and what a build type turns on | **not cited yet** |
| 5. The options that change a Turnip build | **not cited yet** |
| 6. Code generated at build time | **not cited yet** |
| 7. CI | **not cited yet** |
| · 7.1 How the files fit together | **not cited yet** |
| · 7.2 Which changes trigger Turnip jobs | **not cited yet** |
| · 7.3 The Turnip jobs at the pin | **not cited yet** |
| · 7.4 Suites and expectation files | **not cited yet** |
| · 7.5 Traces, fossils and performance | **not cited yet** |
| · 7.6 The merge bot and farm switches | **not cited yet** |
| 8. Building for Turnip | **not cited yet** |
| 9. Releases and stable branches | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 02-contributing-and-style.md

- **Title:** Contributing to Mesa: style, commit messages, review and merging, for Turnip, ir3, NIR and the Vulkan runtime
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Formatting, as configured | **not cited yet** |
| 4. How Turnip's C++ is written | **not cited yet** |
| 5. Commit messages, as the log shows them | **not cited yet** |
| · 5.1 Subject prefixes (2026, counted from git log --format=%s) | **not cited yet** |
| · 5.2 Body | **not cited yet** |
| · 5.3 Trailers | **not cited yet** |
| · 5.4 Compiler statistics in commit messages | **not cited yet** |
| 6. The merge-request workflow | **not cited yet** |
| 7. What Turnip and ir3 reviewers evidently expect [inferred] | **not cited yet** |
| 8. Who reviews these areas | **not cited yet** |
| 9. The MR description and comments | **not cited yet** |
| 10. Practical consequences for a commit prepared by an AI in this tree | **not cited yet** |
| 11. Reporting a bug | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 03-nir.md

- **Title:** NIR: the shared shader IR, its passes and how Turnip drives it
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The data model at the pin | **not cited yet** |
| 4. Metadata and progress | **not cited yet** |
| 5. Writing a pass | **not cited yet** |
| 6. Running passes: the macros and the debug switches | **not cited yet** |
| 7. Algebraic rules | **not cited yet** |
| 8. The compiler options: what a backend asks for | **not cited yet** |
| 9. The optimisation loop | **not cited yet** |
| 10. IO: from variables to intrinsics, and linking | **not cited yet** |
| 11. SPIR-V to NIR, and what runs right after | **not cited yet** |
| 12. Serialisation and caches | **not cited yet** |
| 13. Unit tests | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 04-vulkan-runtime.md

- **Title:** The common Vulkan runtime under Turnip: objects, dispatch, state, queues, caches and WSI
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Objects: bases, casts, lifetimes | **not cited yet** |
| 4. Dispatch: generated tables, per-generation entry points, common fallbacks | **not cited yet** |
| 5. Extensions, features and properties | **not cited yet** |
| 6. Graphics state: dynamic state, pipeline state, libraries | **not cited yet** |
| 7. Queues, submission and sync | **not cited yet** |
| 8. Shader stages, pipeline caches and the disk cache | **not cited yet** |
| 9. Render passes: the runtime's versus Turnip's | **not cited yet** |
| 10. Command buffers | **not cited yet** |
| 11. Helpers: errors, logging, pNext chains, out-arrays, allocation, formats | **not cited yet** |
| 12. Android glue and WSI | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 05-turnip-architecture.md

- **Title:** Turnip's architecture: objects, kernel back ends, memory, submission, options and tracing
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Objects, and creating them | **not cited yet** |
| 4. The kernel back ends | **not cited yet** |
| · KGSL in depth | **not cited yet** |
| · msm and virtio, briefly | **not cited yet** |
| 5. Buffer objects and memory | **not cited yet** |
| 6. Queue submission, end to end | **not cited yet** |
| 7. Features and properties | **not cited yet** |
| 8. drirc: per-application options | **not cited yet** |
| 9. TU_DEBUG and the other variables | **not cited yet** |
| 10. Tracing: u_trace, perfetto and RMV | **not cited yet** |
| 11. One source, three generations | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 06-turnip-command-stream-and-state.md

- **Title:** Turnip's command streams and state: tu_cs, draw states, dirty bits, pipelines, shaders and descriptors
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. tu_cs: streams, reserving, sub-streams | **not cited yet** |
| 4. Register packing | **not cited yet** |
| 5. Draw-state groups | **not cited yet** |
| 6. Dirty tracking and tu6_draw_common | **not cited yet** |
| 7. What a pipeline bakes, and binding it | **not cited yet** |
| 8. Pipelines, libraries and the cache | **not cited yet** |
| 9. Shaders from the driver side | **not cited yet** |
| 10. Descriptor sets | **not cited yet** |
| 11. Draws: buffers, parameters, indirect, tessellation, feedback | **not cited yet** |
| 12. Compute dispatch | **not cited yet** |
| 13. Secondaries and stale state | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 07-turnip-tiled-rendering.md

- **Title:** Turnip's tiled rendering: render passes, GMEM against sysmem, binning, LRZ
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Recording a render pass | **not cited yet** |
| 4. Choosing GMEM or sysmem | **not cited yet** |
| 5. The autotuner | **not cited yet** |
| 6. GMEM allocation and tile layout | **not cited yet** |
| 7. Binning, the visibility stream and concurrent binning | **not cited yet** |
| 8. Loads, stores, clears and resolves | **not cited yet** |
| 9. LRZ | **not cited yet** |
| 10. Secondaries, suspend/resume and DXVK's render passes | **not cited yet** |
| 11. Queries across tiles | **not cited yet** |
| 12. Fragment density maps, multiview and input attachments | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 08-turnip-images-formats-blits.md

- **Title:** Turnip's images, formats, clears and blits
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Tile modes and the layout | **not cited yet** |
| 4. UBWC: when it is on and what turns it off | **not cited yet** |
| 5. Forced linear, and the other per-image decisions | **not cited yet** |
| 6. Image views and the per-view state | **not cited yet** |
| 7. Formats and their feature bits | **not cited yet** |
| 8. Copies, blits, resolves and clears | **not cited yet** |
| 9. Buffers, buffer views, sparse and external memory | **not cited yet** |
| 10. Samplers and border colours | **not cited yet** |
| 11. Sample locations and MSAA outside the tiles | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 09-ir3-compiler.md

- **Title:** The ir3 shader compiler: NIR lowering, the IR, register allocation, scheduling, legalisation
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The pipeline, in the order it runs | **not cited yet** |
| 4. The IR | **not cited yet** |
| 5. The instruction set and isaspec | **not cited yet** |
| 6. Register allocation | **not cited yet** |
| 7. Scheduling, delay slots and legalisation | **not cited yet** |
| 8. Constants, UBOs and the preamble | **not cited yet** |
| 9. Variants, keys and caches | **not cited yet** |
| 10. Wave size, the register file and occupancy | **not cited yet** |
| 11. Stage specifics | **not cited yet** |
| 12. What changes with the generation | **not cited yet** |
| 13. Debugging switches | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 10-adreno-hardware-generations.md

- **Title:** Adreno hardware generations: the device table, the register database, packets and tools
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Identifying the GPU | **not cited yet** |
| 4. The device table | **not cited yet** |
| 5. The generations as the code sees them | **not cited yet** |
| 6. The Adreno 830's entry, and who reads it | **not cited yet** |
| 7. Quirks | **not cited yet** |
| 8. The register database | **not cited yet** |
| 9. Packets | **not cited yet** |
| 10. Concepts the driver code assumes | **not cited yet** |
| 11. Tools around the driver | **not cited yet** |
| 12. The A8xx bring-up, by date | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 11-debugging-and-testing.md

- **Title:** Debugging and testing Turnip and its compilers
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. How options are read, and when | **not cited yet** |
| 4. Where messages go, and what a release build hides | **not cited yet** |
| 5. Mesa-wide and runtime switches that matter for a Vulkan driver | **not cited yet** |
| 6. TU_DEBUG as an isolation tool | **not cited yet** |
| 7. Locating a bug, layer by layer | **not cited yet** |
| 8. Shaders: dump, replace, bisect, and the caches in the way | **not cited yet** |
| 9. Command-stream capture: rd files and the decode tools | **not cited yet** |
| 10. Faults, hangs and device loss | **not cited yet** |
| 11. Performance: u_trace, Perfetto, counters and autotune | **not cited yet** |
| 12. Tests | **not cited yet** |
| 13. Bisecting a driver package on a phone | **not cited yet** |
| 14. RenderDoc, validation and capture replay | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 12-bleeding-edge-2026.md

- **Title:** Mesa in 2026: what changed, what is moving, what is missing
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The release train, and what each release brought Turnip | **not cited yet** |
| 4. Adreno 8xx at the pin | **not cited yet** |
| 5. Features: what Turnip has, and what it lacks | **not cited yet** |
| 6. Tiling, the autotuner and LRZ in 2026 | **not cited yet** |
| 7. The KGSL back end in 2026 | **not cited yet** |
| 8. ir3 in 2026 | **not cited yet** |
| 9. NIR's core API: what an older patch has to change | **not cited yet** |
| 10. The Vulkan runtime and its generators | **not cited yet** |
| 11. The AI policy, as the log shows it | **not cited yet** |
| 12. Who works on what (2026, from the log) | **not cited yet** |
| 13. Outside the tree | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 13-recipes.md

- **Title:** Recipes: the common Turnip and ir3 changes, step by step
- **Labels used:** [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. A TU_DEBUG flag | **not cited yet** |
| 4. A drirc option and a per-application workaround | **not cited yet** |
| 5. Exposing an extension or feature | **not cited yet** |
| 6. A dynamic state | **not cited yet** |
| 7. A device id or a hardware quirk | **not cited yet** |
| 8. A register definition fix | **not cited yet** |
| 9. A NIR lowering pass in the Turnip/ir3 path | **not cited yet** |
| 10. An ir3 optimisation, with statistics | **not cited yet** |
| 11. A tracepoint | **not cited yet** |
| 12. A tiling or LRZ bug fix | **not cited yet** |
| 13. A CI expectation or flake | **not cited yet** |
| 14. A stable backport | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 14-pitfalls-and-review-checklist.md

- **Title:** Turnip and ir3 bugs, counted: a taxonomy and two checklists
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The taxonomy, counted | **not cited yet** |
| 4. Turnip's classes, with lessons | **not cited yet** |
| 5. ir3's classes, with lessons | **not cited yet** |
| 6. The common, register and layout classes | **not cited yet** |
| 7. What the trailers themselves get wrong | **not cited yet** |
| 8. Before you hand over a patch | **not cited yet** |
| 9. Reviewing someone else's Turnip or ir3 patch | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 15-turnip-on-android.md

- **Title:** Turnip on Android: the build, the two ways in, KGSL, buffers, options and packages
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Building for Android with the NDK | **not cited yet** |
| 4. The Android allow list: why a package can hide KHR extensions | **not cited yet** |
| 5. The KGSL back end, from the Android side | **not cited yet** |
| 6. Window-system integration and buffers on Android | **not cited yet** |
| 7. libadrenotools: how a package is loaded without root [web] | **not cited yet** |
| 8. Options, logs and caches on a phone | **not cited yet** |
| 9. The Adreno 830 at the pin, and this phone | **not cited yet** |
| 10. Who builds packages, and what cannot be verified [web] | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### README.md

- **Title:** Mesa: index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The files | **not cited yet** |
| By symptom on the phone | **not cited yet** |
| Facts that hold across the folder | **not cited yet** |
| How these files were checked | **not cited yet** |

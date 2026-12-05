# Chain index: expert/dxvk

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 13; cited by the chain: 0; not cited: 13.
- Sections: 280; in the chain: 0; not cited yet: 280.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/dxvk`): 269 ready to fold in, 0 need a label first, 11 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-tree-build-contributing.md`: DXVK: the tree, the build, shared utility code and how changes are made
- `02-device-context-and-cs-thread.md`: DXVK's core runtime: instance, device, the CS thread, the context and submission
- `03-memory-and-resources.md`: DXVK memory and resources: the allocator, buffers, images, lifetime, formats, descriptors
- `04-pipelines-and-shaders.md`: Pipelines and shaders: how a D3D shader becomes a Vulkan pipeline, and when that stalls
- `05-dxbc-spirv-compiler.md`: The dxbc-spirv shader compiler: DXBC and Shader Model 1–3 to IR to SPIR-V
- `06-d3d11-and-dxgi.md`: The Direct3D 11 and DXGI front end (and Direct3D 10 on top of it)
- `07-d3d9-and-d3d8.md`: The Direct3D 9 and Direct3D 8 front ends
- `08-presentation-and-frame-pacing.md`: Presentation and frame pacing: from Present to the display
- `09-vulkan-requirements-and-drivers.md`: Vulkan requirements and drivers: what DXVK asks of a device, and what it does with the answer
- `10-config-debugging-testing.md`: Configuration, logs, debugging and testing in DXVK
- `11-bleeding-edge-2026.md`: DXVK in 2026: the 3.x series, what is moving, and reading older DXVK
- `12-recipes-and-pitfalls.md`: Recipes from real DXVK commits, the bugs of 2025–2026, and two checklists
- `README.md`: DXVK: index

## Files

### 01-tree-build-contributing.md

- **Title:** DXVK: the tree, the build, shared utility code and how changes are made
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The build | **not cited yet** |
| · Options | **not cited yet** |
| · Windows builds (MinGW) | **not cited yet** |
| · MSVC | **not cited yet** |
| · ARM64X (for ARM64EC Wine) | **not cited yet** |
| · Native (non-Windows) build | **not cited yet** |
| · What is generated | **not cited yet** |
| · Installing into a Wine prefix | **not cited yet** |
| 4. Commit history at a glance | **not cited yet** |
| 5. Shared utility code (src/util/) | **not cited yet** |
| · Reference counting | **not cited yet** |
| · Threads and locks | **not cited yet** |
| · Logging | **not cited yet** |
| · The config store | **not cited yet** |
| · Small helpers a patch is expected to use | **not cited yet** |
| 6. Coding style, as the code shows it | **not cited yet** |
| 7. Contributing | **not cited yet** |
| 8. Licence and third-party code | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 02-device-context-and-cs-thread.md

- **Title:** DXVK's core runtime: instance, device, the CS thread, the context and submission
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Start-up: instance, adapters, device | **not cited yet** |
| 4. The CS command stream | **not cited yet** |
| · Recording | **not cited yet** |
| · Dispatch and execution | **not cited yet** |
| 5. When work is submitted | **not cited yet** |
| 6. DxvkContext: state, draws and render passes | **not cited yet** |
| · 6.1 State and dirty flags | **not cited yet** |
| · 6.2 How a draw is prepared | **not cited yet** |
| · 6.3 Render passes, clears, discards and resolves | **not cited yet** |
| · 6.4 Barriers | **not cited yet** |
| · 6.5 Side command buffers ("init" and "SDMA") | **not cited yet** |
| · 6.6 Queries and events | **not cited yet** |
| 7. Command lists, submission and completion | **not cited yet** |
| 8. Threads, and what each may touch | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 03-memory-and-resources.md

- **Title:** DXVK memory and resources: the allocator, buffers, images, lifetime, formats, descriptors
- **Labels used:** [F7]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The allocator | **not cited yet** |
| · 3.1 Heaps, types and pools | **not cited yet** |
| · 3.2 Choosing a memory type | **not cited yet** |
| · 3.3 Chunks and suballocation | **not cited yet** |
| · 3.4 Small mappable allocations: the caches | **not cited yet** |
| · 3.5 Freeing chunks | **not cited yet** |
| · 3.6 Timed tasks, defragmentation and eviction | **not cited yet** |
| 4. DxvkResourceAllocation: the storage | **not cited yet** |
| 5. Buffers | **not cited yet** |
| 6. Images | **not cited yet** |
| 7. Lifetime: who keeps what alive | **not cited yet** |
| · 7.1 One counter per resource | **not cited yet** |
| · 7.2 What a command list holds | **not cited yet** |
| · 7.3 CPU waits | **not cited yet** |
| · 7.4 The recycler | **not cited yet** |
| 8. Uploads: staging and the unbound buffer | **not cited yet** |
| 9. Samplers | **not cited yet** |
| 10. Formats | **not cited yet** |
| 11. Descriptors, the resource side | **not cited yet** |
| · 11.1 Which binding model | **not cited yet** |
| · 11.2 Legacy pools | **not cited yet** |
| · 11.3 How a draw writes descriptors | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 04-pipelines-and-shaders.md

- **Title:** Pipelines and shaders: how a D3D shader becomes a Vulkan pipeline, and when that stalls
- **Labels used:** [other] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. What a shader is at the pin | **not cited yet** |
| 4. The shader cache (dxvk_shader_cache.cpp) | **not cited yet** |
| 5. Pipeline layouts and the binding model (dxvk_pipelayout.) | **not cited yet** |
| 6. Graphics pipelines: state, instances, libraries | **not cited yet** |
| 7. When a draw stalls | **not cited yet** |
| 8. Specialisation constants | **not cited yet** |
| 9. Stage interface matching and the fix-ups | **not cited yet** |
| 10. Compute pipelines (dxvk_compute.cpp) | **not cited yet** |
| 11. Compiler workers (dxvk_pipemanager.cpp) | **not cited yet** |
| 12. On a tile-based mobile driver | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 05-dxbc-spirv-compiler.md

- **Title:** The dxbc-spirv shader compiler: DXBC and Shader Model 1–3 to IR to SPIR-V
- **Labels used:** [other] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. What it replaced, and what changed for users | **not cited yet** |
| 4. The IR (subprojects/dxbc-spirv/ir/ir.h, subprojects/dxbc-spirv/ir/ir.md) | **not cited yet** |
| 5. The passes, in the order legalizeIr() runs them | **not cited yet** |
| 6. The options DXVK passes, and why | **not cited yet** |
| 7. Hard semantics, as the code handles them | **not cited yet** |
| · Floating point, denormals, NaN | **not cited yet** |
| · Integer division | **not cited yet** |
| · Float-to-int and f32-to-f16 | **not cited yet** |
| · Min-precision | **not cited yet** |
| · Derivatives and control flow | **not cited yet** |
| · Uninitialised values and out-of-bounds scratch | **not cited yet** |
| · Raw and structured buffers | **not cited yet** |
| · Tessellation and geometry | **not cited yet** |
| · Compute synchronisation and ROVs | **not cited yet** |
| · Direct3D 9 | **not cited yet** |
| 8. Analyses: dominance and divergence | **not cited yet** |
| 9. Tests and tools, and reproducing a shader bug outside a game | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 06-d3d11-and-dxgi.md

- **Title:** The Direct3D 11 and DXGI front end (and Direct3D 10 on top of it)
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Device creation, identity and feature reporting | **not cited yet** |
| 4. The context: state, redundancy filtering, lazy binding, draw batching | **not cited yet** |
| 5. Immediate and deferred contexts, command lists | **not cited yet** |
| 6. State objects and their caches | **not cited yet** |
| 7. Resources and mapping | **not cited yet** |
| 8. Flushes and multithread protection, from the front end's side | **not cited yet** |
| 9. Queries, predication, stream output, tessellation, UAVs, tiled resources | **not cited yet** |
| 10. Shaders, class linkage, video, 11-on-12, annotations | **not cited yet** |
| 11. DXGI: factory, swap-chain wrapping, full screen, HDR | **not cited yet** |
| 12. DXGI adapter: what a game sees | **not cited yet** |
| 13. Direct3D 10 on top of D3D11 | **not cited yet** |
| 14. Front-end options | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 07-d3d9-and-d3d8.md

- **Title:** The Direct3D 9 and Direct3D 8 front ends
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The adapter: what a game sees, and what that switches on | **not cited yet** |
| 4. The device: state, dirty flags, CS commands and draw batching | **not cited yet** |
| 5. Fixed function at the pin | **not cited yet** |
| 6. Programmable shaders, constants and samplers | **not cited yet** |
| 7. Buffers and the draw paths | **not cited yet** |
| 8. Textures, surfaces and locking | **not cited yet** |
| 9. Formats, conversion and the special depth formats | **not cited yet** |
| 10. Software vertex processing and ProcessVertices | **not cited yet** |
| 11. State blocks, queries and presentation objects | **not cited yet** |
| 12. Direct3D 8 on top of D3D9 | **not cited yet** |
| 13. Options | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 08-presentation-and-frame-pacing.md

- **Title:** Presentation and frame pacing: from Present to the display
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The path of one D3D11 frame | **not cited yet** |
| 4. The blit: scaling, colour space, HDR, gamma, cursor and HUD | **not cited yet** |
| 5. Surface and swap chain: creation, re-creation, loss | **not cited yet** |
| 6. Present modes, image count and the sync interval | **not cited yet** |
| 7. Frame latency, the brake on the app thread | **not cited yet** |
| 8. Frame-rate limits at the pin | **not cited yet** |
| 9. Present timing (VK_EXT_present_timing) and frame statistics | **not cited yet** |
| 10. Latency: Reflex only | **not cited yet** |
| 11. Window-system back ends (src/wsi/) | **not cited yet** |
| 12. The HUD | **not cited yet** |
| 13. A 120 Hz phone panel under the Android compositor, at 30 or 40 fps [inferred] | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 09-vulkan-requirements-and-drivers.md

- **Title:** Vulkan requirements and drivers: what DXVK asks of a device, and what it does with the answer
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Negotiation: how a device's answer becomes DXVK's choice | **not cited yet** |
| 4. Hard requirements at the pin | **not cited yet** |
| · The profile file disagrees with the code | **not cited yet** |
| 5. Optional features: what each one switches | **not cited yet** |
| · Extensions | **not cited yet** |
| · Core features that are optional | **not cited yet** |
| 6. Driver workarounds | **not cited yet** |
| · In the policy (disableUnusedFeatures) | **not cited yet** |
| · In the device (getPerfHints, determineShaderOptions) | **not cited yet** |
| · Elsewhere | **not cited yet** |
| · Qualcomm and Turnip, in one list | **not cited yet** |
| 7. Device filtering and selection | **not cited yet** |
| 8. Tile-based GPUs: every place the core adapts | **not cited yet** |
| 9. Feature levels | **not cited yet** |
| 10. The owner's phone | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 10-config-debugging-testing.md

- **Title:** Configuration, logs, debugging and testing in DXVK
- **Labels used:** [other] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Where options come from, and who wins | **not cited yet** |
| 4. Syntax and value types | **not cited yet** |
| 5. Built-in application profiles | **not cited yet** |
| 6. Every environment variable DXVK reads | **not cited yet** |
| 7. The option reference | **not cited yet** |
| 8. Logs | **not cited yet** |
| 9. Debug modes and tools | **not cited yet** |
| 10. Debugging method under DXVK's rules | **not cited yet** |
| 11. Testing: what exists, and how changes are checked | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 11-bleeding-edge-2026.md

- **Title:** DXVK in 2026: the 3.x series, what is moving, and reading older DXVK
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map of the instruments | **not cited yet** |
| 3. The releases, one table each | **not cited yet** |
| · v2.5 (tag 56b7c8cd, 11 Nov 2024) | **not cited yet** |
| · v2.6 (tag ad253b8a, 12 Mar 2025): tiler mode arrives | **not cited yet** |
| · v2.7 (tag 54e9c1ba, 5 Jul 2025) | **not cited yet** |
| · v3.0 (tag 97fe0c66, 23 Jun 2026; release page 25 Jun) | **not cited yet** |
| · v3.1 (tag 70d7508c, 26 Aug 2026) | **not cited yet** |
| · v3.2 (tag 1011dd97, 26 Nov 2026) | **not cited yet** |
| 4. The architecture story, and what to unlearn | **not cited yet** |
| 5. After 3.2, up to the pin | **not cited yet** |
| 6. Open pull requests and issues [web] | **not cited yet** |
| 7. Who works on what | **not cited yet** |
| 8. The shader compiler's own history | **not cited yet** |
| 9. Watch list for the phone's path | **not cited yet** |
| 10. Reading this folder for an older DXVK | **not cited yet** |
| · Per area | **not cited yet** |
| · Two settings the owner's notes use, read against 2.4.1 | **not cited yet** |
| · The gplasync fork [web] | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 12-recipes-and-pitfalls.md

- **Title:** Recipes from real DXVK commits, the bugs of 2025–2026, and two checklists
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map of the recipes | **not cited yet** |
| 3. Adding a configuration option | **not cited yet** |
| 4. Adding a per-game profile entry | **not cited yet** |
| 5. A game workaround in a front end | **not cited yet** |
| 6. A mapping or lifetime bug | **not cited yet** |
| 7. Using an optional Vulkan feature | **not cited yet** |
| 8. A driver workaround | **not cited yet** |
| 9. A shader-compiler fix | **not cited yet** |
| 10. A presenter fix | **not cited yet** |
| 11. A CS-thread or queue-thread change | **not cited yet** |
| 12. What broke in 2025–2026: a taxonomy | **not cited yet** |
| 13. Commit conventions, as the log shows them | **not cited yet** |
| 14. Checklist: before handing a DXVK patch to the owner | **not cited yet** |
| 15. Checklist: reviewing someone else's DXVK patch | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### README.md

- **Title:** DXVK: index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The files | **not cited yet** |
| By symptom on the phone | **not cited yet** |
| Facts that hold across the folder | **not cited yet** |
| How these files were checked | **not cited yet** |

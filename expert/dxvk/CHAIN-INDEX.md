# Chain index: expert/dxvk

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 13; cited by the chain: 0; not cited: 13.
- Sections: 280; in the chain: 0; not cited yet: 280.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/dxvk`): 0 ready to fold in, 0 need a label first, 280 staged in `chain-inbox/` (read, waiting to be folded in), 0 hold nothing to fold in.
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
| 1. The model in one screen | **not cited yet**; staged as VED1 |
| 2. Map | **not cited yet**; staged as VED2 |
| 3. The build | **not cited yet**; staged as VDD1, VDD2, VDD3, VDD4 … |
| · Options | **not cited yet**; staged as VED3 |
| · Windows builds (MinGW) | **not cited yet**; staged as VED4, VED5 |
| · MSVC | **not cited yet**; staged as expert-dxvk-link14-01 |
| · ARM64X (for ARM64EC Wine) | **not cited yet**; staged as VDD1, VDD2, VDD3 |
| · Native (non-Windows) build | **not cited yet**; staged as expert-dxvk-link14-01 |
| · What is generated | **not cited yet**; staged as VED6, VED7 |
| · Installing into a Wine prefix | **not cited yet**; staged as VDD4, VDD5, VDD6 |
| 4. Commit history at a glance | **not cited yet**; staged as VED8 |
| 5. Shared utility code (src/util/) | **not cited yet**; staged as VDD2, VED10, VED11, VED12 … |
| · Reference counting | **not cited yet**; staged as VED9 |
| · Threads and locks | **not cited yet**; staged as VED10, VED11, VED12 |
| · Logging | **not cited yet**; staged as VED13, VED14 |
| · The config store | **not cited yet**; staged as VED15, VED16 |
| · Small helpers a patch is expected to use | **not cited yet**; staged as VDD2 |
| 6. Coding style, as the code shows it | **not cited yet**; staged as expert-dxvk-link14-01 |
| 7. Contributing | **not cited yet**; staged as VED17, VED18 |
| 8. Licence and third-party code | **not cited yet**; staged as VAD1, VAD2, VAD3 |
| Invariants | **not cited yet**; staged as VED19 |
| Pitfalls | **not cited yet**; staged as VDD2 |
| How to change it | **not cited yet**; staged as VED20 |
| How to check | **not cited yet**; staged as VED21 |
| In flux at the pin | **not cited yet**; staged as VED22 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-02 |
| Not covered | **not cited yet**; staged as expert-dxvk-link14-02 |

### 02-device-context-and-cs-thread.md

- **Title:** DXVK's core runtime: instance, device, the CS thread, the context and submission
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VFD1, VFD2 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-02 |
| 3. Start-up: instance, adapters, device | **not cited yet**; staged as VFD3, VFD4, VFD5, VFD6 … |
| 4. The CS command stream | **not cited yet**; staged as VFD10, VFD11, VFD12, VFD8 … |
| · Recording | **not cited yet**; staged as VFD8, VFD9 |
| · Dispatch and execution | **not cited yet**; staged as VFD10, VFD11, VFD12 |
| 5. When work is submitted | **not cited yet**; staged as VFD13, VFD14, VFD15, VFD16 |
| 6. DxvkContext: state, draws and render passes | **not cited yet**; staged as VFD17, VFD18, VFD19, VFD20 … |
| · 6.1 State and dirty flags | **not cited yet**; staged as VFD17 |
| · 6.2 How a draw is prepared | **not cited yet**; staged as VFD18, VFD19 |
| · 6.3 Render passes, clears, discards and resolves | **not cited yet**; staged as VFD20, VFD21, VFD22, VFD23 |
| · 6.4 Barriers | **not cited yet**; staged as VFD24 |
| · 6.5 Side command buffers ("init" and "SDMA") | **not cited yet**; staged as VFD25, VFD26 |
| · 6.6 Queries and events | **not cited yet**; staged as VFD27 |
| 7. Command lists, submission and completion | **not cited yet**; staged as VFD28, VFD29, VFD30 |
| 8. Threads, and what each may touch | **not cited yet**; staged as VFD31, VFD32 |
| Invariants | **not cited yet**; staged as VFD8 |
| Pitfalls | **not cited yet**; staged as VFD33 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-02 |
| How to check | **not cited yet**; staged as VFD34 |
| In flux at the pin | **not cited yet**; staged as VGD1 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-03 |
| Not covered | **not cited yet**; staged as VFO1 |

### 03-memory-and-resources.md

- **Title:** DXVK memory and resources: the allocator, buffers, images, lifetime, formats, descriptors
- **Labels used:** [F7]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as expert-dxvk-link14-03 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-03 |
| 3. The allocator | **not cited yet**; staged as VGD10, VGD11, VGD12, VGD2 … |
| · 3.1 Heaps, types and pools | **not cited yet**; staged as VGD2 |
| · 3.2 Choosing a memory type | **not cited yet**; staged as VGD3, VGD4, VGD5 |
| · 3.3 Chunks and suballocation | **not cited yet**; staged as VGD6, VGD7 |
| · 3.4 Small mappable allocations: the caches | **not cited yet**; staged as VGD8 |
| · 3.5 Freeing chunks | **not cited yet**; staged as VGD10, VGD9 |
| · 3.6 Timed tasks, defragmentation and eviction | **not cited yet**; staged as VGD11, VGD12 |
| 4. DxvkResourceAllocation: the storage | **not cited yet**; staged as VGD13 |
| 5. Buffers | **not cited yet**; staged as VGD14 |
| 6. Images | **not cited yet**; staged as VGD15, VGD16 |
| 7. Lifetime: who keeps what alive | **not cited yet**; staged as VFD16, VGD17, expert-dxvk-link14-03 |
| · 7.1 One counter per resource | **not cited yet**; staged as expert-dxvk-link14-03 |
| · 7.2 What a command list holds | **not cited yet**; staged as expert-dxvk-link14-03 |
| · 7.3 CPU waits | **not cited yet**; staged as VGD17 |
| · 7.4 The recycler | **not cited yet**; staged as VFD16 |
| 8. Uploads: staging and the unbound buffer | **not cited yet**; staged as VGD18, VGD19 |
| 9. Samplers | **not cited yet**; staged as VGD20, VGD21 |
| 10. Formats | **not cited yet**; staged as VHD1 |
| 11. Descriptors, the resource side | **not cited yet**; staged as VHD2, VHD3, VHD4 |
| · 11.1 Which binding model | **not cited yet**; staged as VHD2 |
| · 11.2 Legacy pools | **not cited yet**; staged as VHD3 |
| · 11.3 How a draw writes descriptors | **not cited yet**; staged as VHD4 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-04 |
| Pitfalls | **not cited yet**; staged as VCD1, VCD2, VCD3 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-04 |
| How to check | **not cited yet**; staged as VHD5 |
| In flux at the pin | **not cited yet**; staged as VGD3 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-04 |
| Not covered | **not cited yet**; staged as VHD6 |

### 04-pipelines-and-shaders.md

- **Title:** Pipelines and shaders: how a D3D shader becomes a Vulkan pipeline, and when that stalls
- **Labels used:** [other] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VHD7 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-04 |
| 3. What a shader is at the pin | **not cited yet**; staged as VHD10, VHD8, VHD9 |
| 4. The shader cache (dxvk_shader_cache.cpp) | **not cited yet**; staged as VHD11, VHD12, VHD13, VHD14 |
| 5. Pipeline layouts and the binding model (dxvk_pipelayout.) | **not cited yet**; staged as VHD15, VHD16 |
| 6. Graphics pipelines: state, instances, libraries | **not cited yet**; staged as VHD17, VHD18, VHD19 |
| 7. When a draw stalls | **not cited yet**; staged as VHD20, VHD21, VHD22, VHD23 |
| 8. Specialisation constants | **not cited yet**; staged as VHD24 |
| 9. Stage interface matching and the fix-ups | **not cited yet**; staged as VHD25 |
| 10. Compute pipelines (dxvk_compute.cpp) | **not cited yet**; staged as VHD26 |
| 11. Compiler workers (dxvk_pipemanager.cpp) | **not cited yet**; staged as VID1 |
| 12. On a tile-based mobile driver | **not cited yet**; staged as VID2, VID3 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-05 |
| Pitfalls | **not cited yet**; staged as VID4, VID5 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-05 |
| How to check | **not cited yet**; staged as VID6 |
| In flux at the pin | **not cited yet**; staged as VID7 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-05 |
| Not covered | **not cited yet**; staged as VIO1 |

### 05-dxbc-spirv-compiler.md

- **Title:** The dxbc-spirv shader compiler: DXBC and Shader Model 1–3 to IR to SPIR-V
- **Labels used:** [other] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VID8 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-05 |
| 3. What it replaced, and what changed for users | **not cited yet**; staged as VID10, VID9 |
| 4. The IR (subprojects/dxbc-spirv/ir/ir.h, subprojects/dxbc-spirv/ir/ir.md) | **not cited yet**; staged as expert-dxvk-link14-05 |
| 5. The passes, in the order legalizeIr() runs them | **not cited yet**; staged as VHD8 |
| 6. The options DXVK passes, and why | **not cited yet**; staged as VID11, VID12 |
| 7. Hard semantics, as the code handles them | **not cited yet**; staged as VID12, VID13, VID14, VID15 … |
| · Floating point, denormals, NaN | **not cited yet**; staged as VID13, VID14 |
| · Integer division | **not cited yet**; staged as VID15 |
| · Float-to-int and f32-to-f16 | **not cited yet**; staged as VID16 |
| · Min-precision | **not cited yet**; staged as VID17 |
| · Derivatives and control flow | **not cited yet**; staged as expert-dxvk-link14-05 |
| · Uninitialised values and out-of-bounds scratch | **not cited yet**; staged as VJD1 |
| · Raw and structured buffers | **not cited yet**; staged as VID12 |
| · Tessellation and geometry | **not cited yet**; staged as VJD2 |
| · Compute synchronisation and ROVs | **not cited yet**; staged as VJD3 |
| · Direct3D 9 | **not cited yet**; staged as expert-dxvk-link14-06 |
| 8. Analyses: dominance and divergence | **not cited yet**; staged as expert-dxvk-link14-06 |
| 9. Tests and tools, and reproducing a shader bug outside a game | **not cited yet**; staged as VJD4 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-06 |
| Pitfalls | **not cited yet**; staged as VJD5, VJD6 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-06 |
| How to check | **not cited yet**; staged as VJD7 |
| In flux at the pin | **not cited yet**; staged as VID7 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-06 |
| Not covered | **not cited yet**; staged as VIO2 |

### 06-d3d11-and-dxgi.md

- **Title:** The Direct3D 11 and DXGI front end (and Direct3D 10 on top of it)
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VFD1 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-06 |
| 3. Device creation, identity and feature reporting | **not cited yet**; staged as VJD10, VJD11, VJD8, VJD9 |
| 4. The context: state, redundancy filtering, lazy binding, draw batching | **not cited yet**; staged as VJD12, VJD13 |
| 5. Immediate and deferred contexts, command lists | **not cited yet**; staged as VJD14, VJD15 |
| 6. State objects and their caches | **not cited yet**; staged as VJD16, VJD17, VJD18 |
| 7. Resources and mapping | **not cited yet**; staged as VKD1, VKD2, VKD3, VKD4 |
| 8. Flushes and multithread protection, from the front end's side | **not cited yet**; staged as VKD5, VKD6 |
| 9. Queries, predication, stream output, tessellation, UAVs, tiled resources | **not cited yet**; staged as VKD7, VKD8 |
| 10. Shaders, class linkage, video, 11-on-12, annotations | **not cited yet**; staged as VKD9 |
| 11. DXGI: factory, swap-chain wrapping, full screen, HDR | **not cited yet**; staged as VKD10, VKD11 |
| 12. DXGI adapter: what a game sees | **not cited yet**; staged as VKD12 |
| 13. Direct3D 10 on top of D3D11 | **not cited yet**; staged as expert-dxvk-link14-07 |
| 14. Front-end options | **not cited yet**; staged as VKD13, VKD14 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-07 |
| Pitfalls | **not cited yet**; staged as VKD15 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-07 |
| How to check | **not cited yet**; staged as VKD16 |
| In flux at the pin | **not cited yet**; staged as VKD3 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-07 |
| Not covered | **not cited yet**; staged as expert-dxvk-link14-07 |

### 07-d3d9-and-d3d8.md

- **Title:** The Direct3D 9 and Direct3D 8 front ends
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VKD17 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-07 |
| 3. The adapter: what a game sees, and what that switches on | **not cited yet**; staged as VKD18, VKD19 |
| 4. The device: state, dirty flags, CS commands and draw batching | **not cited yet**; staged as VKD20 |
| 5. Fixed function at the pin | **not cited yet**; staged as VKD21 |
| 6. Programmable shaders, constants and samplers | **not cited yet**; staged as VCD4, VCD5 |
| 7. Buffers and the draw paths | **not cited yet**; staged as VLD1 |
| 8. Textures, surfaces and locking | **not cited yet**; staged as VLD2 |
| 9. Formats, conversion and the special depth formats | **not cited yet**; staged as VLD3 |
| 10. Software vertex processing and ProcessVertices | **not cited yet**; staged as VCD6 |
| 11. State blocks, queries and presentation objects | **not cited yet**; staged as VLD4 |
| 12. Direct3D 8 on top of D3D9 | **not cited yet**; staged as VLD5 |
| 13. Options | **not cited yet**; staged as VLD6 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-08 |
| Pitfalls | **not cited yet**; staged as VLD7 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-08 |
| How to check | **not cited yet**; staged as VLD8 |
| In flux at the pin | **not cited yet**; staged as VKD20 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-08 |
| Not covered | **not cited yet**; staged as VLO1 |

### 08-presentation-and-frame-pacing.md

- **Title:** Presentation and frame pacing: from Present to the display
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VLD9 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-08 |
| 3. The path of one D3D11 frame | **not cited yet**; staged as VLD10, VLD11 |
| 4. The blit: scaling, colour space, HDR, gamma, cursor and HUD | **not cited yet**; staged as VLD12, VLD13 |
| 5. Surface and swap chain: creation, re-creation, loss | **not cited yet**; staged as VLD14 |
| 6. Present modes, image count and the sync interval | **not cited yet**; staged as VLD15, VLD16, VLD17 |
| 7. Frame latency, the brake on the app thread | **not cited yet**; staged as VLD18, VLD19 |
| 8. Frame-rate limits at the pin | **not cited yet**; staged as VMD1, VMD2, VMD3, VMD4 … |
| 9. Present timing (VK_EXT_present_timing) and frame statistics | **not cited yet**; staged as VMD10, VMD11, VMD8, VMD9 |
| 10. Latency: Reflex only | **not cited yet**; staged as VMD12 |
| 11. Window-system back ends (src/wsi/) | **not cited yet**; staged as VMD13, VMD14 |
| 12. The HUD | **not cited yet**; staged as VMD15, VMD16 |
| 13. A 120 Hz phone panel under the Android compositor, at 30 or 40 fps [inferred] | **not cited yet**; staged as VMD17, VMD18 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-09 |
| Pitfalls | **not cited yet**; staged as VMD19 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-09 |
| How to check | **not cited yet**; staged as VMD20 |
| In flux at the pin | **not cited yet**; staged as VMD21 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-09 |
| Not covered | **not cited yet**; staged as expert-dxvk-link14-09 |

### 09-vulkan-requirements-and-drivers.md

- **Title:** Vulkan requirements and drivers: what DXVK asks of a device, and what it does with the answer
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VMD22 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-09 |
| 3. Negotiation: how a device's answer becomes DXVK's choice | **not cited yet**; staged as VBD1, VBD2, VBD3, VBD4 |
| 4. Hard requirements at the pin | **not cited yet**; staged as VMD23, VMD24, VMD25, VMD26 |
| · The profile file disagrees with the code | **not cited yet**; staged as VMD23, VMD24, VMD25, VMD26 |
| 5. Optional features: what each one switches | **not cited yet**; staged as VMD27, VMD28, VMD29 |
| · Extensions | **not cited yet**; staged as VMD27, VMD28 |
| · Core features that are optional | **not cited yet**; staged as VMD29 |
| 6. Driver workarounds | **not cited yet**; staged as VBD5, VBD6, VBD7, VBD8 … |
| · In the policy (disableUnusedFeatures) | **not cited yet**; staged as VMD30 |
| · In the device (getPerfHints, determineShaderOptions) | **not cited yet**; staged as VND1 |
| · Elsewhere | **not cited yet**; staged as VBD5, VBD6 |
| · Qualcomm and Turnip, in one list | **not cited yet**; staged as VBD7, VBD8 |
| 7. Device filtering and selection | **not cited yet**; staged as VND2 |
| 8. Tile-based GPUs: every place the core adapts | **not cited yet**; staged as VND3, VND4, VND5 |
| 9. Feature levels | **not cited yet**; staged as VND6 |
| 10. The owner's phone | **not cited yet**; staged as VND7 |
| Invariants | **not cited yet**; staged as VBD9 |
| Pitfalls | **not cited yet**; staged as VND8, VND9 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-10 |
| How to check | **not cited yet**; staged as expert-dxvk-link14-10 |
| In flux at the pin | **not cited yet**; staged as VND10 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-10 |
| Not covered | **not cited yet**; staged as expert-dxvk-link12 |

### 10-config-debugging-testing.md

- **Title:** Configuration, logs, debugging and testing in DXVK
- **Labels used:** [other] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VND11 |
| 2. Map | **not cited yet**; staged as expert-dxvk-link14-10 |
| 3. Where options come from, and who wins | **not cited yet**; staged as VND12, VND13, VND14 |
| 4. Syntax and value types | **not cited yet**; staged as VND15 |
| 5. Built-in application profiles | **not cited yet**; staged as VND16, VND17 |
| 6. Every environment variable DXVK reads | **not cited yet**; staged as VND18, VND19, VND20 |
| 7. The option reference | **not cited yet**; staged as VND21, VND22, VND23, VND24 |
| 8. Logs | **not cited yet**; staged as VND25, VND26, VND27 |
| 9. Debug modes and tools | **not cited yet**; staged as VND28, VND29 |
| 10. Debugging method under DXVK's rules | **not cited yet**; staged as VND30 |
| 11. Testing: what exists, and how changes are checked | **not cited yet**; staged as VOD1 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-11 |
| Pitfalls | **not cited yet**; staged as VOD2 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-11 |
| How to check | **not cited yet**; staged as expert-dxvk-link14-11 |
| In flux at the pin | **not cited yet**; staged as VOD3 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-11 |
| Not covered | **not cited yet**; staged as expert-dxvk-link14-11 |

### 11-bleeding-edge-2026.md

- **Title:** DXVK in 2026: the 3.x series, what is moving, and reading older DXVK
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VOD4 |
| 2. Map of the instruments | **not cited yet**; staged as VOD5 |
| 3. The releases, one table each | **not cited yet**; staged as VOD10, VOD11, VOD12, VOD13 … |
| · v2.5 (tag 56b7c8cd, 11 Nov 2024) | **not cited yet**; staged as VOD6 |
| · v2.6 (tag ad253b8a, 12 Mar 2025): tiler mode arrives | **not cited yet**; staged as VOD7, VOD8 |
| · v2.7 (tag 54e9c1ba, 5 Jul 2025) | **not cited yet**; staged as VOD9 |
| · v3.0 (tag 97fe0c66, 23 Jun 2026; release page 25 Jun) | **not cited yet**; staged as VOD10 |
| · v3.1 (tag 70d7508c, 26 Aug 2026) | **not cited yet**; staged as VOD11 |
| · v3.2 (tag 1011dd97, 26 Nov 2026) | **not cited yet**; staged as VOD12, VOD13 |
| 4. The architecture story, and what to unlearn | **not cited yet**; staged as VOD14 |
| 5. After 3.2, up to the pin | **not cited yet**; staged as VOD15 |
| 6. Open pull requests and issues [web] | **not cited yet**; staged as VOD16, VOD17, VOD18 |
| 7. Who works on what | **not cited yet**; staged as VOD19, VOD20 |
| 8. The shader compiler's own history | **not cited yet**; staged as VPD1 |
| 9. Watch list for the phone's path | **not cited yet**; staged as VCD10, VCD7, VCD8, VCD9 |
| 10. Reading this folder for an older DXVK | **not cited yet**; staged as VPD2, VPD3, VPD4, VPD5 … |
| · Per area | **not cited yet**; staged as VPD2, VPD3, VPD4 |
| · Two settings the owner's notes use, read against 2.4.1 | **not cited yet**; staged as VPD2, VPD5 |
| · The gplasync fork [web] | **not cited yet**; staged as VPD2, VPD6 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-12 |
| Pitfalls | **not cited yet**; staged as expert-dxvk-link14-12 |
| How to check | **not cited yet**; staged as VPD7 |
| In flux at the pin | **not cited yet**; staged as expert-dxvk-link14-12 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-12 |
| Not covered | **not cited yet**; staged as VPO1 |

### 12-recipes-and-pitfalls.md

- **Title:** Recipes from real DXVK commits, the bugs of 2025–2026, and two checklists
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VPD8 |
| 2. Map of the recipes | **not cited yet**; staged as expert-dxvk-link14-12 |
| 3. Adding a configuration option | **not cited yet**; staged as VPD9 |
| 4. Adding a per-game profile entry | **not cited yet**; staged as VPD10 |
| 5. A game workaround in a front end | **not cited yet**; staged as expert-dxvk-link14-12 |
| 6. A mapping or lifetime bug | **not cited yet**; staged as VPD11 |
| 7. Using an optional Vulkan feature | **not cited yet**; staged as VPD12 |
| 8. A driver workaround | **not cited yet**; staged as VPD13 |
| 9. A shader-compiler fix | **not cited yet**; staged as VPD14, VPD15 |
| 10. A presenter fix | **not cited yet**; staged as VQD1 |
| 11. A CS-thread or queue-thread change | **not cited yet**; staged as VQD2, VQD3 |
| 12. What broke in 2025–2026: a taxonomy | **not cited yet**; staged as VQD4, VQD5, VQD6 |
| 13. Commit conventions, as the log shows them | **not cited yet**; staged as expert-dxvk-link14-13 |
| 14. Checklist: before handing a DXVK patch to the owner | **not cited yet**; staged as expert-dxvk-link14-13 |
| 15. Checklist: reviewing someone else's DXVK patch | **not cited yet**; staged as expert-dxvk-link14-13 |
| Invariants | **not cited yet**; staged as expert-dxvk-link14-13 |
| Pitfalls | **not cited yet**; staged as expert-dxvk-link14-13 |
| How to change it | **not cited yet**; staged as expert-dxvk-link14-13 |
| How to check | **not cited yet**; staged as VQD4 |
| In flux at the pin | **not cited yet**; staged as expert-dxvk-link14-13 |
| Terms | **not cited yet**; staged as expert-dxvk-link14-13 |
| Not covered | **not cited yet**; staged as VCO2 |

### README.md

- **Title:** DXVK: index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The files | **not cited yet**; staged as expert-dxvk-link14-13 |
| By symptom on the phone | **not cited yet**; staged as VCD11, VCD12 |
| Facts that hold across the folder | **not cited yet**; staged as expert-dxvk-link14-13 |
| How these files were checked | **not cited yet**; staged as expert-dxvk-link14-13 |

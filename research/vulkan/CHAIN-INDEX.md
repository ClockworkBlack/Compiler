# Chain index: research/vulkan

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 14; cited by the chain: 11; not cited: 3.
- Sections: 111; in the chain: 20; not cited yet: 91.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/vulkan`): 0 ready to fold in, 0 need a label first, 89 staged in `chain-inbox/` (read, waiting to be folded in), 2 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `02-new-extensions-2025-2026.md`: Vulkan 02: every new extension of 2025 and 2026, and what each is for
- `README.md`: Vulkan research (December 2026)
- `sources.md`: Vulkan research: sources

## Files

### 01-vulkan-in-december-2026.md

- **Title:** Vulkan 01: where the API stands in December 2026
- **Labels used:** [F7] [F7-other] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | D11.26 |
| 1. Versions and how to read them | **not cited yet**; staged as ZID1, ZID2 |
| 2. What Vulkan 1.4 guarantees | **not cited yet**; staged as ZID1 |
| 3. Roadmap milestones: the "you can rely on this" lists | **not cited yet**; staged as ZID3 |
| 4. Direction: replacing subsystems instead of patching them | **not cited yet**; staged as research-vulkan-link11-01 |
| 5. Deprecations and removals | **not cited yet**; staged as ZID4 |
| 6. Conformance, SDK and people | **not cited yet**; staged as ZID1, ZID12 |
| 7. What to watch in 2027 | **not cited yet**; staged as research-vulkan-link11-01 |

### 02-new-extensions-2025-2026.md

- **Title:** Vulkan 02: every new extension of 2025 and 2026, and what each is for
- **Labels used:** [8E] [doc] [vendor] [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZID4 |
| 1. Binding resources and addressing memory | **not cited yet**; staged as ZID5, ZID6 |
| 2. Synchronization, queues and memory | **not cited yet**; staged as ZID7, ZID8 |
| 3. Shaders, pipelines and debugging | **not cited yet**; staged as ZID6, ZID9 |
| 4. Presentation and frame pacing | **not cited yet**; staged as research-vulkan-link11-01 |
| 5. Mobile and tile-based GPUs | **not cited yet**; staged as ZID10 |
| 6. Ray tracing and very large geometry | **not cited yet**; staged as research-vulkan-link11-01 |
| 7. Machine learning and new number types | **not cited yet**; staged as research-vulkan-link11-01 |
| 8. Video | **not cited yet**; staged as research-vulkan-link11-01 |
| 9. Platforms and tools | **not cited yet**; staged as research-vulkan-link11-01 |
| 10. The full timeline | **not cited yet**; staged as ZID11 |

### 03-descriptor-heaps.md

- **Title:** Vulkan 03: descriptor heaps, the biggest API change since 1.0
- **Labels used:** [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZID5 |
| 1. The problem it solves | **not cited yet**; staged as research-vulkan-link11-01 |
| 2. The model in one page | **not cited yet**; staged as ZOD1 |
| 3. Shaders: two ways in | **not cited yet**; staged as research-vulkan-link11-02 |
| 4. Interactions | **not cited yet**; staged as research-vulkan-link11-02 |
| 5. Who ships it, and how well | D12.54, D15.25 |
| 6. Translation layers: why Valve cares | D15.25 |
| 7. How to use it well (developer notes) | **not cited yet**; staged as research-vulkan-link11-02 |
| 8. What it means for the Fold 7 | **not cited yet**; staged as ZJD1 |

### 04-presentation-and-frame-pacing.md

- **Title:** Vulkan 04: presentation, frame pacing and latency
- **Labels used:** [F7] [8E] [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZHD1, ZHD4, ZHD6, ZHD7 |
| 1. Three clocks | **not cited yet**; staged as research-vulkan-link11-02 |
| 2. Present modes in 2026 | **not cited yet**; staged as ZHD5 |
| 3. Present IDs, waits and swapchain fixes | **not cited yet**; staged as ZJD2 |
| 4. VK_EXT_present_timing in detail | **not cited yet**; staged as ZJD3 |
| 5. Who supports present timing | D11.30, D12.55 |
| 6. Translation layers | **not cited yet**; staged as ZND1 |
| 7. Android specifics | D18.30 |
| 8. Upscaling and frame generation on Vulkan | **not cited yet**; staged as ZPD2 |
| 9. What it means for the Fold 7 | **not cited yet**; staged as ZHD3 |

### 05-shaders-spirv-slang-hlsl.md

- **Title:** Vulkan 05: shaders in 2026 (SPIR-V, Slang, HLSL, GLSL and the translators)
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as research-vulkan-link11-02 |
| 1. SPIR-V: still 1.6, growing by extension | **not cited yet**; staged as research-vulkan-link11-02 |
| · Untyped pointers and poison | **not cited yet**; staged as research-vulkan-link11-02 |
| 2. HLSL | **not cited yet**; staged as ZOD2 |
| 3. Slang | **not cited yet**; staged as research-vulkan-link11-02 |
| 4. GLSL and others | **not cited yet**; staged as research-vulkan-link11-02 |
| 5. The translators that matter for this project | **not cited yet**; staged as ZOD2, ZOD3 |
| 6. Shader compilation cost and caching | **not cited yet**; staged as ZPD1 |
| 7. The second compiler, the one on the phone | D12.46 |

### 06-drivers-2026.md

- **Title:** Vulkan 06: the drivers in 2026 (Mesa, Turnip and the vendors)
- **Labels used:** [F7] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZJD4 |
| 1. Mesa release by release (Vulkan highlights) | **not cited yet**; staged as ZLD1, ZLD2, ZLD3, ZLD4 … |
| 2. Turnip, the open driver for Adreno | D12.43, M12.15 |
| 3. The other Mesa drivers | **not cited yet**; staged as research-vulkan-link11-02 |
| 4. Vendor drivers | **not cited yet**; staged as research-vulkan-link11-02 |
| 5. How to tell which driver an app is really using | **not cited yet**; staged as ZJD5 |

### 07-translation-layers.md

- **Title:** Vulkan 07: translation layers on Vulkan (DXVK, vkd3d-proton, Proton on Arm, Zink, ANGLE)
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZMD1, ZMD2 |
| 1. DXVK 3.x, release by release | **not cited yet**; staged as ZND1, ZND3 |
| 2. DXVK 3.x: what the code actually requires | M14.12 |
| 3. vkd3d-proton 3.x | D15.1, D15.3, M15.10 |
| 4. Proton on Arm, and the Steam Frame | D13.16 |
| 5. OpenGL on Vulkan | **not cited yet**; staged as ZHD10, ZHD8, ZHD9 |
| 6. Apple and Windows layers (for completeness) | **not cited yet**; staged as research-vulkan-link11-02 |
| 7. GameNative's Wrapper, as seen on the owner's phone | D17.37 |
| 8. What it means for the Fold 7 | **not cited yet**; staged as research-vulkan-link13 |

### 08-android-and-adreno.md

- **Title:** Vulkan 08: Vulkan on Android and on the Adreno 830
- **Labels used:** [F7] [8E] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as research-vulkan-link11-02 |
| 1. Android's Vulkan platform in 2026 | D7.29 |
| 2. The Adreno 830 as a Vulkan target | D11.24, M11.8 |
| 3. Qualcomm's extensions, explained | **not cited yet**; staged as ZJD6 |
| 4. Turnip on the Adreno 830 | **not cited yet**; staged as research-vulkan-link11-02 |
| 5. What comes next on Snapdragon | **not cited yet**; staged as research-vulkan-link11-03 |
| 6. What it means for the Fold 7 | **not cited yet**; staged as research-vulkan-link11-03 |

### 09-performance-playbook.md

- **Title:** Vulkan 09: performance playbook for the Adreno 830 and for translated games
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as research-vulkan-link11-03 |
| 1. Render passes and bandwidth | **not cited yet**; staged as ZLD4 |
| 2. Synchronization | **not cited yet**; staged as research-vulkan-link11-03 |
| 3. Pipelines and shader compilation | D11.51 |
| 4. Descriptors | **not cited yet**; staged as research-vulkan-link11-03 |
| 5. Memory | **not cited yet**; staged as ZND2, ZND4 |
| 6. Shaders on Adreno | **not cited yet**; staged as research-vulkan-link11-03 |
| 7. Pacing, clocks and heat | **not cited yet**; staged as ZGD1, ZGD2 |
| 8. Measuring on an Adreno | M10.15 |
| 9. A short list for translated games on this phone | **not cited yet**; staged as research-vulkan-link12 |

### 10-ray-tracing-mesh-ml-video.md

- **Title:** Vulkan 10: ray tracing, mesh shading, work graphs, machine learning and video
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as ZKD1 |
| 1. Ray tracing | D15.23 |
| 2. Mesh shading | **not cited yet**; staged as ZKD1 |
| 3. Work graphs | **not cited yet**; staged as research-vulkan-link15 |
| 4. Machine learning | **not cited yet**; staged as ZKD1 |
| 5. Video | **not cited yet**; staged as ZKD1 |
| 6. Vulkan SC (safety-critical) | **not cited yet**; staged as research-vulkan-link11-03 |

### 11-what-it-means-for-the-fold-7.md

- **Title:** Vulkan 11: what all this means for the Fold 7 project
- **Labels used:** [F7] [8E] [other] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet**; staged as research-vulkan-link11-03 |
| 1. Read your phone's own Vulkan list, once | M11.9 |
| 2. Answers to open questions in the repository | D15.3 |
| 3. Per game, through the Vulkan lens | **not cited yet**; staged as research-vulkan-link11-03 |
| 4. New A/B tests worth adding | M17.9 |
| 5. What not to do | **not cited yet**; staged as research-vulkan-link11-03 |
| 6. Watch list | **not cited yet**; staged as NHD1, NHD2 |

### README.md

- **Title:** Vulkan research (December 2026)
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The findings that matter most | **not cited yet**; staged as ZKD2 |
| Files | **not cited yet** |
| Labels | **not cited yet** |
| How this was done | **not cited yet**; staged as research-vulkan-link11-04 |

### claims-ledger.md

- **Title:** Vulkan research: claims ledger
- **Labels used:** [F7] [other] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Specification and registry | **not cited yet**; staged as ZKD2 |
| Presentation | **not cited yet**; staged as ZHD1, ZHD11, ZHD2 |
| Drivers | D11.51 |
| Translation layers | **not cited yet**; staged as research-vulkan-link11-03 |
| Android, Adreno and Snapdragon | **not cited yet**; staged as research-vulkan-link11-03 |
| Shaders, ML and tools | **not cited yet**; staged as research-vulkan-link15 |
| Not confirmed (used only as leads) | **not cited yet**; staged as research-vulkan-link11-03 |

### sources.md

- **Title:** Vulkan research: sources
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Primary sources read locally (cloned from GitHub on 2 December 2026) | **not cited yet**; staged as NMD1 |
| Khronos and LunarG | **not cited yet**; staged as NHD2 |
| Drivers | **not cited yet**; staged as ZID5 |
| Translation layers and Valve | **not cited yet**; staged as NLD1 |
| Android and Qualcomm | **not cited yet**; staged as research-vulkan-link11-04 |
| Shaders, ML and tools | **not cited yet**; staged as NHD2 |
| The repository's own evidence | **not cited yet**; staged as research-vulkan-link11-04 |

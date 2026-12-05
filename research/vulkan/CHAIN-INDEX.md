# Chain index: research/vulkan

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 14; cited by the chain: 11; not cited: 3.
- Sections: 111; in the chain: 20; not cited yet: 91.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/vulkan`): 80 ready to fold in, 9 need a label first, 2 hold nothing to fold in.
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
| 1. Versions and how to read them | **not cited yet** |
| 2. What Vulkan 1.4 guarantees | **not cited yet** |
| 3. Roadmap milestones: the "you can rely on this" lists | **not cited yet** |
| 4. Direction: replacing subsystems instead of patching them | **not cited yet** |
| 5. Deprecations and removals | **not cited yet** |
| 6. Conformance, SDK and people | **not cited yet** |
| 7. What to watch in 2027 | **not cited yet** |

### 02-new-extensions-2025-2026.md

- **Title:** Vulkan 02: every new extension of 2025 and 2026, and what each is for
- **Labels used:** [8E] [doc] [vendor] [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. Binding resources and addressing memory | **not cited yet** |
| 2. Synchronization, queues and memory | **not cited yet** |
| 3. Shaders, pipelines and debugging | **not cited yet** |
| 4. Presentation and frame pacing | **not cited yet** |
| 5. Mobile and tile-based GPUs | **not cited yet** |
| 6. Ray tracing and very large geometry | **not cited yet** |
| 7. Machine learning and new number types | **not cited yet** |
| 8. Video | **not cited yet** |
| 9. Platforms and tools | **not cited yet** |
| 10. The full timeline | **not cited yet** |

### 03-descriptor-heaps.md

- **Title:** Vulkan 03: descriptor heaps, the biggest API change since 1.0
- **Labels used:** [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. The problem it solves | **not cited yet** |
| 2. The model in one page | **not cited yet** |
| 3. Shaders: two ways in | **not cited yet** |
| 4. Interactions | **not cited yet** |
| 5. Who ships it, and how well | D12.54, D15.25 |
| 6. Translation layers: why Valve cares | D15.25 |
| 7. How to use it well (developer notes) | **not cited yet** |
| 8. What it means for the Fold 7 | **not cited yet** |

### 04-presentation-and-frame-pacing.md

- **Title:** Vulkan 04: presentation, frame pacing and latency
- **Labels used:** [F7] [8E] [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. Three clocks | **not cited yet** |
| 2. Present modes in 2026 | **not cited yet** |
| 3. Present IDs, waits and swapchain fixes | **not cited yet** |
| 4. VK_EXT_present_timing in detail | **not cited yet** |
| 5. Who supports present timing | D11.30, D12.55 |
| 6. Translation layers | **not cited yet** |
| 7. Android specifics | D18.30 |
| 8. Upscaling and frame generation on Vulkan | **not cited yet** |
| 9. What it means for the Fold 7 | **not cited yet** |

### 05-shaders-spirv-slang-hlsl.md

- **Title:** Vulkan 05: shaders in 2026 (SPIR-V, Slang, HLSL, GLSL and the translators)
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. SPIR-V: still 1.6, growing by extension | **not cited yet** |
| · Untyped pointers and poison | **not cited yet** |
| 2. HLSL | **not cited yet** |
| 3. Slang | **not cited yet** |
| 4. GLSL and others | **not cited yet** |
| 5. The translators that matter for this project | **not cited yet** |
| 6. Shader compilation cost and caching | **not cited yet** |
| 7. The second compiler, the one on the phone | D12.46 |

### 06-drivers-2026.md

- **Title:** Vulkan 06: the drivers in 2026 (Mesa, Turnip and the vendors)
- **Labels used:** [F7] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. Mesa release by release (Vulkan highlights) | **not cited yet** |
| 2. Turnip, the open driver for Adreno | D12.43, M12.15 |
| 3. The other Mesa drivers | **not cited yet** |
| 4. Vendor drivers | **not cited yet** |
| 5. How to tell which driver an app is really using | **not cited yet** |

### 07-translation-layers.md

- **Title:** Vulkan 07: translation layers on Vulkan (DXVK, vkd3d-proton, Proton on Arm, Zink, ANGLE)
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. DXVK 3.x, release by release | **not cited yet** |
| 2. DXVK 3.x: what the code actually requires | M14.12 |
| 3. vkd3d-proton 3.x | D15.1, D15.3, M15.10 |
| 4. Proton on Arm, and the Steam Frame | D13.16 |
| 5. OpenGL on Vulkan | **not cited yet** |
| 6. Apple and Windows layers (for completeness) | **not cited yet** |
| 7. GameNative's Wrapper, as seen on the owner's phone | D17.37 |
| 8. What it means for the Fold 7 | **not cited yet** |

### 08-android-and-adreno.md

- **Title:** Vulkan 08: Vulkan on Android and on the Adreno 830
- **Labels used:** [F7] [8E] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. Android's Vulkan platform in 2026 | D7.29 |
| 2. The Adreno 830 as a Vulkan target | D11.24, M11.8 |
| 3. Qualcomm's extensions, explained | **not cited yet** |
| 4. Turnip on the Adreno 830 | **not cited yet** |
| 5. What comes next on Snapdragon | **not cited yet** |
| 6. What it means for the Fold 7 | **not cited yet** |

### 09-performance-playbook.md

- **Title:** Vulkan 09: performance playbook for the Adreno 830 and for translated games
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. Render passes and bandwidth | **not cited yet** |
| 2. Synchronization | **not cited yet** |
| 3. Pipelines and shader compilation | D11.51 |
| 4. Descriptors | **not cited yet** |
| 5. Memory | **not cited yet** |
| 6. Shaders on Adreno | **not cited yet** |
| 7. Pacing, clocks and heat | **not cited yet** |
| 8. Measuring on an Adreno | M10.15 |
| 9. A short list for translated games on this phone | **not cited yet** |

### 10-ray-tracing-mesh-ml-video.md

- **Title:** Vulkan 10: ray tracing, mesh shading, work graphs, machine learning and video
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. Ray tracing | D15.23 |
| 2. Mesh shading | **not cited yet** |
| 3. Work graphs | **not cited yet** |
| 4. Machine learning | **not cited yet** |
| 5. Video | **not cited yet** |
| 6. Vulkan SC (safety-critical) | **not cited yet** |

### 11-what-it-means-for-the-fold-7.md

- **Title:** Vulkan 11: what all this means for the Fold 7 project
- **Labels used:** [F7] [8E] [other] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short version | **not cited yet** |
| 1. Read your phone's own Vulkan list, once | M11.9 |
| 2. Answers to open questions in the repository | D15.3 |
| 3. Per game, through the Vulkan lens | **not cited yet** |
| 4. New A/B tests worth adding | M17.9 |
| 5. What not to do | **not cited yet** |
| 6. Watch list | **not cited yet** |

### README.md

- **Title:** Vulkan research (December 2026)
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The findings that matter most | **not cited yet** |
| Files | **not cited yet** |
| Labels | **not cited yet** |
| How this was done | **not cited yet** |

### claims-ledger.md

- **Title:** Vulkan research: claims ledger
- **Labels used:** [F7] [other] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Specification and registry | **not cited yet** |
| Presentation | **not cited yet** |
| Drivers | D11.51 |
| Translation layers | **not cited yet** |
| Android, Adreno and Snapdragon | **not cited yet** |
| Shaders, ML and tools | **not cited yet** |
| Not confirmed (used only as leads) | **not cited yet** |

### sources.md

- **Title:** Vulkan research: sources
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Primary sources read locally (cloned from GitHub on 2 December 2026) | **not cited yet** |
| Khronos and LunarG | **not cited yet** |
| Drivers | **not cited yet** |
| Translation layers and Valve | **not cited yet** |
| Android and Qualcomm | **not cited yet** |
| Shaders, ML and tools | **not cited yet** |
| The repository's own evidence | **not cited yet** |

# Vulkan research (December 2026)

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

A separate research track on **Vulkan itself**: where the API stands, what changed in 2025–2026, how the drivers and translation layers use it, how to get speed out of a tile-based phone GPU, and what all of it means for the owner's Galaxy Z Fold 7 (Adreno 830). Compiled on 2 December 2026 from the specification sources, registry and code (cloned and read directly), release notes, vendor material and the repository's own phone results.

**Reading order:** this page, then [file 11](11-what-it-means-for-the-fold-7.md) (what to do on the phone), then any topic file below. [STATE.md](../STATE.md) still wins wherever it and these files differ.

## The findings that matter most

1. **The newest specification is Vulkan 1.4.369 (20 November 2026). There is no Vulkan 1.5** **[doc]**. Vulkan now changes through spec updates every one to two weeks and through roadmap milestones; Roadmap 2026 (January 2026) is the new high-end baseline ([file 01](01-vulkan-in-december-2026.md)).
2. **2026's biggest change is descriptor heaps** (`VK_EXT_descriptor_heap`), which replace the whole descriptor-set system with plain GPU memory, match Direct3D 12, and already run on NVIDIA and AMD drivers and in DXVK and vkd3d-proton **[doc]** ([file 03](03-descriptor-heaps.md)).
3. **Frame pacing finally has a standard API:** `VK_EXT_present_timing` (November 2025), in Mesa since May 2026 and in Android 17 **[doc]** ([file 04](04-presentation-and-frame-pacing.md)).
4. **97 new extensions in 2025–2026,** with a strong turn toward simpler synchronization, mobile tilers and machine learning **[doc]** ([file 02](02-new-extensions-2025-2026.md)).
5. **Valve is now invested in the Fold 7's kind of hardware:** its Snapdragon-based Steam Frame runs Turnip, Zink, FEX and Arm64 Proton, and vkd3d-proton 3.1 added Qualcomm fixes for it **[doc]** ([file 07](07-translation-layers.md)).
6. **The Fold 7's drivers are "Vulkan 1.3 plus most of 1.4":** enough for DXVK and vkd3d-proton (DirectX 12 level 12_0 is real on the phone **[F7]**), not enough for hardware mesh shaders, DXR or descriptor heaps on Qualcomm's driver or on the Turnip build GameNative ships **[doc]** **[F7]** ([file 08](08-android-and-adreno.md)). *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 4.1):* 12_0 was measured on Turnip Gen8 V30 behind GameNative's Wrapper, not on the phone's own Qualcomm driver, which has no sparse aliasing and would most likely stop at 11_1 **[inferred]**.
7. **DXVK 3.x checks for Vulkan 1.3, not 1.4, in its code,** so GameNative's "Vulkan Version 1.3" does not block it; its feature list decides **[doc]** ([file 07](07-translation-layers.md), section 2).
8. **Qualcomm's stock driver has no graphics pipeline libraries, shader objects or memory-budget query** **[doc]**, which predicts more first-run shader stutter under DXVK than on Turnip and blind spots about Android's memory pressure **[inferred]** ([file 09](09-performance-playbook.md)).
9. **One new test is worth adding:** GameNative's containers run Turnip with `TU_DEBUG=nolrz`, switching off the GPU's cheap hidden-surface rejection; on a post-Mesa-26.1 Turnip it may be unnecessary **[F7]** **[inferred]** ([file 11](11-what-it-means-for-the-fold-7.md), section 4). *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.4 and 9.3):* GameNative adds `nolrz` itself, after the container's own variables, to every driver whose name contains "gen8" (V30 and V38), so the test needs Turnip T30 or Rutabaga-26.10.10 (that report's test 14). V30's own source already has LRZ on.

## Files

| # | File | Answers |
|---|---|---|
| 01 | [Vulkan in December 2026](01-vulkan-in-december-2026.md) | Versions and how to read them, what 1.4 guarantees, Roadmap 2022/2024/2026, the "subsystem replacement" strategy, deprecations, SDKs, conformance, events, what to expect in 2027 |
| 02 | [New extensions 2025–2026](02-new-extensions-2025-2026.md) | Every new extension, grouped by purpose, what each is for, where it ships; the full dated timeline |
| 03 | [Descriptor heaps](03-descriptor-heaps.md) | The new binding model in depth: model, shaders, interactions, who ships it, bugs, translation layers, usage notes, the Fold 7 |
| 04 | [Presentation and frame pacing](04-presentation-and-frame-pacing.md) | Present modes, present IDs and waits, present timing in detail, platform support, DXVK and vkd3d-proton, latency, Android, upscaling and frame generation |
| 05 | [Shaders: SPIR-V, Slang, HLSL](05-shaders-spirv-slang-hlsl.md) | SPIR-V 1.6 and its 2025–2026 extensions, untyped pointers and poison, HLSL and Shader Model 6.9/7, Slang, GLSL, the DXBC/DXIL translators, the driver's own compiler on the phone |
| 06 | [Drivers in 2026](06-drivers-2026.md) | Mesa 26.0–26.3 by release, Turnip in depth, the other Mesa drivers, NVIDIA, AMD, Intel, Qualcomm's Adreno 830 builds, how to tell which driver is running |
| 07 | [Translation layers](07-translation-layers.md) | DXVK 3.x (including what its code requires), vkd3d-proton 3.x, D3D12 feature levels in Vulkan terms, Proton on Arm and the Steam Frame, Zink and ANGLE, GameNative's wrapper settings |
| 08 | [Android and the Adreno 830](08-android-and-adreno.md) | Android's Vulkan platform and profiles, ANGLE, the Adreno 830's hardware and its driver's full feature picture, Qualcomm extensions explained, Turnip on the 830, Adreno 840/845 |
| 09 | [Performance playbook](09-performance-playbook.md) | Rules for tilers and Adreno: render passes, synchronization, pipelines, descriptors, memory, shaders, pacing, and how to measure |
| 10 | [Ray tracing, mesh shading, ML, video](10-ray-tracing-mesh-ml-video.md) | Ray-tracing changes and DXR mapping, mesh shading, work graphs, Vulkan for machine learning, Vulkan Video, Vulkan SC |
| 11 | [What it means for the Fold 7](11-what-it-means-for-the-fold-7.md) | Reading the phone's own driver list, answers to open repository questions, per-game notes, new A/B tests, what not to do, a watch list |
| — | [sources.md](sources.md) | Every source with dates |
| — | [claims-ledger.md](claims-ledger.md) | The decisive claims, their labels and how each was checked |

## Labels

The same labels as the rest of the repository ([FPS research](../fps/README.md)):

| Label | Meaning |
|---|---|
| **[F7]** | Measured or read on the owner's Galaxy Z Fold 7 |
| **[F7-other]** | Measured or read on another Galaxy Z Fold 7, which the text names |
| **[8E]** | Measured on another Snapdragon 8 Elite / Adreno 830 device that is not a Fold 7, which the text names |
| **[other]** | Measured on different hardware, which the text names |
| **[doc]** | Read in a specification, registry, source code, release notes, wiki or official documentation |
| **[vendor]** | A vendor's statement about its own product |
| **[report]** | A user report or press report without a stated method |
| **[inferred]** | Reasoning from sourced facts, with the working shown |
| **[lead]** | Unverified |

## How this was done

- **Primary sources first.** The Vulkan specification repository (at 1.4.369), the SPIR-V registry and DXVK's source were cloned and read directly: the change log for every extension and date, `vk.xml` for promotions, deprecations and counts, the proposal documents for what each extension does, and DXVK's code for its real requirements.
- **Release notes and official pages next:** Mesa 26.0–26.3, DXVK and vkd3d-proton releases, Khronos and LunarG posts, Android's developer pages, Qualcomm's documentation and briefs.
- **Press and community reports last,** labelled as such.
- **Checked by re-reading primary sources**, not by an independent second agent; see the [claims ledger](claims-ledger.md) for what was checked how. Dates come from release pages, because GitHub's feeds showed edit times.
- **Nothing here is from a game.** No captures, dumps or driver files are in this folder.

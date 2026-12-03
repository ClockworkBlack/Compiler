# Vulkan research: sources

> Everything the files in this folder rely on, read on 2 December 2026 unless a date says otherwise. "Published" is the source's own date where it has one. Numbers are used by the [claims ledger](claims-ledger.md).

## Primary sources read locally (cloned from GitHub on 2 December 2026)

| # | Source | What was used |
|---|---|---|
| S1 | [KhronosGroup/Vulkan-Docs](https://github.com/KhronosGroup/Vulkan-Docs), `main` at spec 1.4.369 (20 Nov 2026) | `ChangeLog.adoc` (every spec update and new extension since 2016); `xml/vk.xml` (extension metadata, promotions, deprecations, counts); `appendices/roadmap/Roadmap-2022.adoc`, `Roadmap-2024.adoc`, `Roadmap-2026.adoc`; `appendices/versions.adoc`; `proposals/` (`VK_EXT_descriptor_heap`, `VK_EXT_present_timing`, `VK_KHR_unified_image_layouts`, `VK_KHR_internally_synchronized_queues`, `VK_KHR_device_address_commands`, `VK_KHR_extended_flags`, `VK_KHR_shader_untyped_pointers`, `VK_KHR_shader_abort`, `VK_KHR_device_fault`, `VK_KHR_shader_constant_data`, `VK_KHR_maintenance7`–`12`, `VK_KHR_present_id2`, `VK_KHR_present_wait2`, the `VK_QCOM_*`, `VK_ARM_*`, ray-tracing and ML proposals, `VulkanBase`, `Roadmap`) |
| S2 | [KhronosGroup/SPIRV-Registry](https://github.com/KhronosGroup/SPIRV-Registry), `main` | Extension documents and their "last modified" dates since January 2025 |
| S3 | [doitsujin/dxvk](https://github.com/doitsujin/dxvk), `main` at 736e80b (2 Dec 2026) and tag `v3.0` (25 Jun 2026) | `src/dxvk/dxvk_instance.h` (`DxvkVulkanApiVersion`), `dxvk_device_info.cpp` (required features, compatibility check), `dxvk_device.cpp` (tiler mode, hints), `dxvk_device_filter.cpp` (log line) |
| S4 | GitHub tag feeds of [Vulkan-Docs](https://github.com/KhronosGroup/Vulkan-Docs/tags) and [Vulkan-Headers](https://github.com/KhronosGroup/Vulkan-Headers/tags) | Latest tags v1.4.360–v1.4.369 and the SDK tag 1.4.363.0 |

## Khronos and LunarG

| # | Source | Published |
|---|---|---|
| K1 | [Vulkan Introduces Roadmap 2026 and New Descriptor Heap Extension](https://www.khronos.org/blog/vulkan-introduces-roadmap-2026-and-new-descriptor-heap-extension) | 23 Jan 2026 |
| K2 | [Simplifying Vulkan One Subsystem at a Time](https://www.khronos.org/blog/simplifying-vulkan-one-subsystem-at-a-time) (Tobias Hector, AMD) | 5 Feb 2026 |
| K3 | [VK_EXT_present_timing: the Journey to State-of-the-Art Frame Pacing in Vulkan](https://www.khronos.org/blog/vk-ext-present-timing-the-journey-to-state-of-the-art-frame-pacing-in-vulkan) (Lionel Duc, NVIDIA) | 4 Dec 2025 |
| K4 | [So Long, Image Layouts: Simplifying Vulkan Synchronization](https://www.khronos.org/blog/so-long-image-layouts-simplifying-vulkan-synchronisation) (Shahbaz Youssefi, Google) | 26 Jun 2025 |
| K5 | [From Portability to Conformance: A New Chapter for Layered Vulkan on Apple](https://www.khronos.org/blog/from-portability-to-conformance-a-new-chapter-for-layered-vulkan-on-apple) | 25 Nov 2026 |
| K6 | [Khronos at SIGGRAPH 2026](https://www.khronos.org/blog/khronos-at-siggraph-2026) | 21 Aug 2026 |
| K7 | [Vulkan 1.4 press release](https://www.khronos.org/news/press/khronos-streamlines-development-and-deployment-of-gpu-accelerated-applications-with-vulkan-1.4) | 3 Dec 2024 |
| K8 | [Khronos Vulkan news](https://www.khronos.org/news/tags/tag/vulkan): KosmicKrisp 1.4 conformance (1 Oct 2026); Vulkanised and RTSS 2027 programmes (10 Nov 2026); Qualcomm Vulkan–OpenCL interop tutorial (26 Oct 2026); NVIDIA 615.71.09 (9 Sep 2026); RuneScape Vulkan beta (9 Sep 2026); Khronos president interview (9 Sep 2026); SDK 1.4.357 (2 Aug 2026); Vulkanised 2027 dates (16 Jul 2026); host-side AS deprecation (8 Jul 2026); Firefox Vulkan Video (6 Jul 2026); FFmpeg APV encoder (2 Jul 2026); NVIDIA descriptor-heap blog (29 Jun 2026); and 2024 items (FIFO latest ready, DGC, AV1 encode, DirectX adopting SPIR-V) | read 2 Dec 2026 |
| K9 | Khronos news feed: [Vulkan Video in browsers](https://www.khronos.org/blog/vulkan-video-acceleration-comes-to-browsers) (23 Nov 2026); [AMD FSR SDK 2.4](https://gpuopen.com/learn/amd-fsr-sdk-2-4-rx-6000-ryzen-apus/) (29 Oct 2026); [Vulkan SC SDK](https://www.khronos.org/blog/vulkan-sc-sdk-released-an-integrated-toolchain-for-vulkan-safety-critical-development) (6 May 2026); [host AS deprecation](https://www.khronos.org/blog/vulkan-ray-tracing-deprecating-host-side-acceleration-structure-builds) (8 Jul 2026) | as listed |
| K10 | [2026 Shader Ecosystem Survey results](https://www.khronos.org/blog/shader-ecosystem-survey-results-2026) | 21 Jul 2026 |
| K11 | [Vulkan conformant products](https://www.khronos.org/conformance/adopters/conformant-products/vulkan) | read 2 Dec 2026 |
| L1 | [LunarG releases Vulkan SDK 1.4.341.0](https://www.lunarg.com/lunarg-releases-vulkan-sdk-1-4-341-0/) | 2 Feb 2026 |
| L2 | [Vulkan SDK 1.4.363.1 and 1.4.363.0 release notes](https://vulkan.lunarg.com/doc/view/latest/windows/release_notes.html) | 2 Nov and 29 Sep 2026 |
| L3 | [2026 Ecosystem Survey: your feedback, our responses](https://www.lunarg.com/2026-ecosystem-survey-your-feedback-our-responses/) | 7 Apr 2026 |
| L4 | [How Samsung built its new Android GPU profiler on GFXReconstruct](https://www.lunarg.com/how-samsung-built-its-new-android-gpu-profiler-on-lunargs-gfxreconstruct/) | 12 Mar 2026 |
| L5 | Vulkanised talk slides: [Jeff Bolz (NVIDIA), Vulkan ML in ggml/llama.cpp](https://vulkan.org/user/pages/09.events/vulkanised-2026/0930-Jeff-Bolz-NVIDIA.pptx.pdf); [Srihari Alla (Qualcomm), Power Friendly Vulkan – QCOM Extensions](https://vulkan.org/user/pages/09.events/vulkanised-2026/1645-Srihari-Alla-Qualcomm.pptx.pdf); [Lucas Silva, mobile GPUs and LRZ](https://vulkan.org/user/pages/09.events/vulkanised-2026/1415-Lucas-Silva-DevshGraphicsProgramming.pptx.pdf); [Chris Steinberg (Samsung), Sokatoa, 2025](https://vulkan.org/user/pages/09.events/vulkanised-2025/T26-Chris-Steinberg-Samsung.pdf) | Feb 2026, Feb 2025 |
| L6 | [Vulkan Guide: Tile Based Rendering best practices](https://docs.vulkan.org/guide/latest/tile_based_rendering_best_practices.html) | read 2 Dec 2026 |

## Drivers

| # | Source | Published |
|---|---|---|
| M1 | Mesa release notes [26.0.0](https://docs.mesa3d.org/relnotes/26.0.0.html), [26.1.0](https://docs.mesa3d.org/relnotes/26.1.0.html), [26.2.0](https://docs.mesa3d.org/relnotes/26.2.0.html), [26.3.0](https://docs.mesa3d.org/relnotes/26.3.0.html) | 11 Feb, 6 May, 5 Aug, 9 Nov 2026 |
| M2 | Phoronix: [RADV merges descriptor heap](https://www.phoronix.com/news/RADV-Merges-Descriptor-Heap); [vkd3d-proton merges descriptor heaps](https://www.phoronix.com/news/VKD3D-Proton-Descriptor-Heaps); [Steam Frame uses Zink](https://www.phoronix.com/news/Steam-Frame-Uses-Zink) (18 Sep 2026); [Valve's foveated rendering for Turnip](https://www.phoronix.com/news/Steam-Frame-Turnip-Foveated) (30 Sep 2026); [DXC with better Vulkan interop](https://www.phoronix.com/news/DX-Shader-Compiler-Better-VLK) (Feb 2026) | as listed |
| M3 | [Collabora: Mesa on Android CI](https://www.collabora.com/news-and-blog/news-and-events/mesa-on-android-how-we-brought-turnip,-skiavk,-and-cuttlefish-to-ci.html) | 10 Sep 2026 |
| M4 | [Igalia: helping Valve](https://igalia.com/2025/11/helpingvalve.html); [GamingOnLinux summary](https://www.gamingonlinux.com/2025/11/igalia-detail-their-open-source-work-for-valves-steam-frame-and-steam-machine) | Nov 2025 |
| M5 | Turnip ray tracing: [Mesa MR 28447](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/28447) (read through a search summary; the site blocks automated readers); [XDC 2024 talk](https://indico.freedesktop.org/event/6/contributions/302/) | 2024 |
| M6 | [Particle: Turnip for Adreno 8xx](https://particle.news/story/open-source-turnip-driver-targets-snapdragon-8-elite-gpus-to-boost-emulator-performance) | 20 Nov 2025 |
| M7 | [Piperella-Turnip README](https://github.com/Piperella/Piperella-Turnip) | read 2 Dec 2026 |
| M8 | AMDVLK end: [GamingOnLinux](https://www.gamingonlinux.com/2025/09/amdvlk-has-been-discontinued-as-amd-are-throwing-their-full-support-behind-radv), [heise](https://heise.de/-10672263), [AMDVLK repository](https://github.com/GPUOpen-Drivers/AMDVLK) | 15 Sep 2025 |
| M9 | [FauxVkDB: Qualcomm driver on Adreno 830 (One UI 9 build)](https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858) | reports to 29 Nov 2026 |
| M10 | [NVIDIA forum: descriptor heap and ray query device lost](https://forums.developer.nvidia.com/t/vk-ext-descriptor-heap-ray-query-causes-vk-error-device-lost/376527) | Jul–Aug 2026 |

## Translation layers and Valve

| # | Source | Published |
|---|---|---|
| T1 | [DXVK releases](https://github.com/doitsujin/dxvk/releases): 3.0 (25 Jun), 3.0.1 (5 Jul), 3.0.2 (17 Jul), 3.1 (28 Aug), 3.1.1 (15 Sep), 3.2 (26 Nov 2026) | as listed |
| T2 | [DXVK wiki: Driver support](https://github.com/doitsujin/dxvk/wiki/Driver-support) | read 2 Dec 2026 |
| T3 | [vkd3d-proton releases](https://github.com/HansKristian-Work/vkd3d-proton/releases): 3.0 (17 Nov 2025), 3.0a (18 Nov), 3.0b (10 Dec 2025), 3.0.1 (6 May 2026), 3.1 (28 Oct 2026); [README](https://github.com/HansKristian-Work/vkd3d-proton) | as listed |
| T4 | [Proton releases](https://github.com/ValveSoftware/Proton/releases) (experimental bleeding-edge 11.0 builds of 2 Dec 2026) | 2 Dec 2026 |
| T5 | Proton on Arm and the Steam Frame: [Tom's Hardware](https://www.tomshardware.com/video-games/handheld-gaming/steam-shown-running-on-nintendo-switch-thanks-to-latest-proton-beta-fex-2604-translates-x86-to-arm-friendly-instructions-on-linux) (Apr 2026); [GamingOnLinux, Proton 11.0-1 Beta 3](https://www.gamingonlinux.com/2026/05/proton-11-0-1-beta-3-brings-fex-upgrades-for-linux-arm64-like-the-steam-frame/page=1/) (13 May 2026); [TechSpot, Lepton and FEX](https://techspot.com/news/113337-valve-publicly-releases-lepton-fex-compatibility-tools-power.html); [PC Gamer](https://www.pcgamer.com/hardware/vr-hardware/valve-may-be-putting-the-finishing-touches-to-the-steam-frame-software-stack-because-lepton-and-fex-are-now-on-steam/); [hwbusters](https://hwbusters.com/news/valve-ships-lepton-and-fex-on-steam-steam-frames-software-stack-goes-public/); [PCWorld](https://www.pcworld.com/article/3266419/valve-escaped-windows-now-steam-is-breaking-free-from-the-pc-itself.html) | 2026 |

## Android and Qualcomm

| # | Source | Published |
|---|---|---|
| A1 | Android developers: [Vulkan frame pacing extensions](https://developer.android.com/games/develop/vulkan/frame-pacing-extensions); [Use Vulkan for graphics](https://developer.android.com/games/develop/vulkan/overview); [Native and proprietary engines](https://developer.android.com/games/develop/vulkan/native-engine-support); [Android Vulkan Profiles](https://developer.android.com/ndk/guides/graphics/android-vulkan-profile); [Tools and advanced features](https://developer.android.com/games/develop/vulkan/tools-and-advanced-features) | read 2 Dec 2026 |
| A2 | [Ian Elliott (Google), Vulkan on Android, Vulkanised 2025](https://vulkan.org/user/pages/09.events/vulkanised-2025/T15-Ian-Elliott-Google-Vulkan-on-Android.pdf) | Feb 2025 |
| A3 | [Digital Trends: Android 17 timeline](https://www.digitaltrends.com/computing/android-17-everything-we-know-so-far/) | 15 Jun 2026 |
| Q1 | Qualcomm [Snapdragon 8 Elite Gen 5 product brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-product-brief.pdf) and [V-Series brief](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-SM8850-1-AB-V-Series.pdf) | Sep 2025 |
| Q2 | Adreno 830 and 840 specifications: [HotHardware, Snapdragon 8 Elite](https://hothardware.com/news/qualcomm-snapdragon-8-elite-oryon-for-phones); [Notebookcheck Adreno 830](https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html), [840](https://www.notebookcheck.net/Qualcomm-Adreno-840-Benchmarks-and-Specs.1123170.0.html), [840 V-Series](https://www.notebookcheck.net/Qualcomm-Adreno-840-V-Series-Benchmarks-and-Specs.1408631.0.html); [cpu-monkey Adreno 830](https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_830); [wccftech](https://wccftech.com/qualcomm-snapdragon-8-elite-press-image-leaked-showing-various-details/amp); [Counterpoint](https://counterpointresearch.com/de/insights/qualcomm-snapdragon-8-elite-gen-5-redefines-mobile-performance-and-ai-efficiency) | 2024–2025 |
| Q3 | Snapdragon 8 Elite Gen 6 (Sep 2026): [9to5Google](https://9to5google.com/2026/09/22/snapdragon-8-elite-gen-6/); [Android Authority, GPU](https://androidauthority.com/qualcomm-snapdragon-8-elite-gen-6-gpu-3705379); [Android Authority, Extreme](https://www.androidauthority.com/snapdragon-8-elite-extreme-gen-6-3712924/); [SamMobile](https://sammobile.com/news/qualcomm-snapdragon-8-elite-extreme-gen-6-chips-unveiled-galaxy-s27); [ServeTheHome](https://www.servethehome.com/qualcomm-unveils-snapdragon-8-elite-gen-6-and-elite-extreme-gen-6-next-gen-flagship-mobile-chips/); [HotHardware](https://hothardware.com/news/snapdragon-8-elite-extreme-gen-6-release); [The Next Web](https://thenextweb.com/news/snapdragon-8-elite-gen-6-extreme-qualcomm-phones) | 2–25 Sep 2026 |
| Q4 | Qualcomm Adreno documentation: [Adreno GPU on Mobile: Best Practices](https://docs.qualcomm.com/doc/80-78185-2/topic/mobile_best_practices.html); Game Developer Guide pages on [tiling](https://developer.qualcomm.com/sites/default/files/docs/adreno-gpu/snapdragon-game-toolkit/gdg/gpu/best_practices_tiling.html), [overview](https://developer.qualcomm.com/sites/default/files/docs/adreno-gpu/snapdragon-game-toolkit/gdg/gpu/overview.html) and [FAQ](https://developer.qualcomm.com/sites/default/files/docs/adreno-gpu/snapdragon-game-toolkit/gdg/gpu/faq.html); Snapdragon Profiler app notes on [GMEM loads](https://developer.qualcomm.com/software/snapdragon-profiler/app-notes/avoid-gmem-loads) and [unused render targets](https://developer.qualcomm.com/software/snapdragon-profiler/app-notes/remove-unused-render-targets) | read 2 Dec 2026 |
| Q5 | [Qualcomm GPU driver updates via Play Store (Slashdot, from HotHardware)](https://tech.slashdot.org/story/19/12/06/2132212/qualcomm-to-offer-gpu-driver-updates-on-google-play-store-for-some-snapdragon-chips) | 6 Dec 2019 |

## Shaders, ML and tools

| # | Source | Published |
|---|---|---|
| H1 | DirectX Shader Compiler: [daily.dev summary of the February 2026 release](https://daily.dev/posts/microsoft-updates-directx-shader-compiler-with-improved-vulkan-driver-interoperability-ztxfrpbxj); [NuGet package history](https://www.nuget.org/packages/Microsoft.Direct3D.DXC/1.10.2605.37-preview) | Feb–May 2026 |
| H2 | Shader Model 6.9: [Igor's Lab](https://www.igorslab.de/en/directx-12-agility-sdk-1-619-introduces-shader-model-6-9-microsoft-is-bringing-modern-gpu-features-out-of-preview-and-into-everyday-use/) (25 Apr 2026); [TechPowerUp](https://www.techpowerup.com/346810/microsoft-intros-directx-12-shader-model-6-9-and-new-direct3d-12-improvements) | 2026 |
| H3 | [DirectX adopting SPIR-V (vulkan.org news)](https://vulkan.org/news/auto-23100-55d2813eb9a9b2d5f85f4941d861f544) | 19 Sep 2024 |
| H4 | [Adam Sawicki: DirectX 12 news from GDC 2026](https://asawicki.info/news_1801_directx_12_news_from_gdc_2026_-_my_comments) | 15 Mar 2026 |
| H5 | [Clang HLSL documentation](https://clang.llvm.org/docs/HLSL/HLSLDocs.html) | read 2 Dec 2026 |
| H6 | Slang: [4D Pipeline tutorial](https://blog.4dpipeline.com/hands-on-with-slang-a-practical-tutorial-for-graphics-teams) (29 Jan 2026); [Slang at SIGGRAPH 2026](https://shader-slang.org/landing/siggraph-26/); [vcpkg version history](https://vcpkg.link/ports/shader-slang/versions); [issue 11718](https://github.com/shader-slang/slang/issues/11718) (24 Jun 2026) | 2026 |
| H7 | ML: [whisper.cpp on Adreno 840](https://github.com/ggml-org/whisper.cpp/discussions/3943); [llama.cpp coopmat PR 10597](https://github.com/ggml-org/llama.cpp/pull/10597) (Dec 2024); [llama.cpp issue 20603](https://github.com/ggml-org/llama.cpp/issues/20603) (Mar 2026); llama.cpp release notes [b9969](https://newreleases.io/project/github/ggml-org/llama.cpp/release/b9969) and [b11158](https://prismix.dev/news/fdb481481e58); [IWOCL 2026 llama.cpp OpenCL talk](https://www.iwocl.org/wp-content/uploads/IWOCL-2026-Wang-Llamacpp.pdf) | 2024–2026 |
| R1 | RenderDoc: [releases](https://github.com/baldurk/renderdoc/releases); [v1.40 notes (mirror)](https://www.sourceforge.net/projects/renderdoc.mirror/files/v1.40/); [v1.41 and v1.43 notes (Adaptiva)](https://adaptiva.com/patch-library/1000006198_patch_for_renderdoc_x64); [v1.47 listing](https://newreleases.io/project/github/baldurk/renderdoc/release/v1.47) | 2025–2026 |
| R2 | Sokatoa: [Samsung Semiconductor](https://news.samsungsemiconductor.com/global/samsung-launches-sokatoa-to-enhance-gpu-performance-analysis-on-android/); [Android Authority](https://www.androidauthority.com/samsung-sokatoa-multi-frame-gpu-profiler-3648819); [Eclipse Theia adopter story](https://www.eclipse.org/topics/ide/articles/theia-adopter-story-samsung-sokatoa-gpu-profiling-and-debugging-for-android); [Khronos GFXReconstruct deck](https://www.khronos.org/developers/linkto/gfxreconstruct-an-engine-for-vulkan-debugging-and-profiling) | Mar 2026 |

## The repository's own evidence

| # | File | What was used |
|---|---|---|
| F1 | [kit/wine/results/2026-12-02-d3d12-probe-1.txt](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt) | The owner's phone: D3D12 feature levels, wave sizes, memory, and the container's graphics environment variables |
| F2 | [research/STATE.md](../STATE.md) | Phone facts (Android 16, driver 512.800.39, 1,200 MHz), decisions and open items |
| F3 | [research/fps/notes/ocarina-adreno830-driver-mesh.md](../fps/notes/ocarina-adreno830-driver-mesh.md) | Adreno 830 driver builds and versions; Turnip mesh emulation; ir3 spilling; shader timings on other Adreno 830 devices |
| F4 | [research/fps/notes/gtav-translation-stack.md](../fps/notes/gtav-translation-stack.md) | GameNative defaults, Turnip builds, the KGSL wait fix, DXVK questions |
| F5 | [research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md](../12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md) | One UI 9 driver details; `VK_QCOM_queue_perf_hint` only on Adreno 840 drivers |
| F6 | [research/fps/notes/cross-pacing-measurement.md](../fps/notes/cross-pacing-measurement.md) | How pacing is measured on the phone; the open Gamescope question |

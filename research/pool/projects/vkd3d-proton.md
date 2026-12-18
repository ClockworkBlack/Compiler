# vkd3d-proton

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/HansKristian-Work/vkd3d-proton · checked weekly · followed because in the registry

**Why it matters:** GTA V Enhanced is DirectX 12: ENHANCED.md step 4 names VKD3D 3.1. A newer release is a candidate once Enhanced starts.

**The research is built on:** v3.1. Nothing newer has been released.

## Releases

- [**v3.2**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.2) “Version 3.2” · 4 Dec 2026 · 1 file
  - This version marks some major changes to the backend and is light on features and performance changes. Descriptor heap now default This is now default across the board. The older descriptor buffer path is still well supported, and will be supported for the foreseeable future behind a …
- [**v3.1**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.1) “Version 3.1” · 28 Oct 2026 · 1 file
  - This release is mostly just tagged now to facilitate bumping the build version shortly after to 3.2. A ton of important changes will happen for 3.2, so this marks the last "stable" release before plunging into uncharted territory. Features · Add VK\_EXT\_descriptor\_heap support. This has been …
- [**v3.0.1**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.0.1) “Version 3.0.1” · 6 May 2026 · 1 file
  - This is likely the last release before VK\_EXT\_descriptor\_heap lands. There are some practical reasons why this is 3.0.1 instead of 3.1, but numbers don't really matter that much anyway. A ton of work on descriptor heaps have been happening in the background as well, but that is not included in this …
- [**v3.0b**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.0b) “Version 3.0b (bugfix)” · 10 Dec 2025 · 1 file
  - Another tiny bugfix release: · Fix silly regression in synchronization when VK\_KHR\_unified\_image\_layouts is not supported. · Update shader workaround hash for Wuthering Waves
- [**v3.0a**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.0a) “Version 3.0a (bugfix)” · 18 Nov 2025 · 1 file
  - Tiny bugfix release that addresses a silly performance regression in the new unified image layout path.
- [**v3.0**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.0) “Version 3.0” · 17 Nov 2025 · 1 file
  - A new major release, yay! A few milestones have been reached over the last year, warranting a new major bump. It's been quite a while since the last release due to new things coming up constantly. These tags are mostly arbitrary anyway, and tend to be done when islands of calm and stability emerge. …
- [**v2.14.1**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v2.14.1) “Version 2.14.1” · 10 Jan 2025 · 1 file
  - This is a bug-fix release which resolves some regressions introduced in 2.14. · Fix a crash on start-up which affected GPUs without sparse support. E.g. Intel iGPU or Turnip. Crash could happen even if that GPU was the secondary GPU on the system. · Fix a memory allocation issue affecting NVK. · …
- [**v2.14**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v2.14) “Version 2.14” · 13 Dec 2024 · 1 file
  - Rolls up the usual collection of new features, performance improvements, bug fixes and the copious amount of game workarounds, just in time for the holidays. Features · Implement DXGI frame statistics (exposed by DXVK DXGI). · Implement a global frame rate limiter (see VKD3D\_FRAME\_RATE or …
- [**v2.13**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v2.13) “Version 2.13” · 21 Jun 2024 · 1 file
  - Features · Implement Shader Model 6.8 min-spec · SV\_StartInstanceLocation · SV\_StartVertexLocation · WaveSize range · Implement Vulkan texturing catch-up features (esoteric comparison sampling functions) · Implement interop for OpenVR / OpenXR on Proton · Correctly support NULL index buffers with …
- [**v2.12**](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v2.12) “Version 2.12” · 15 Mar 2024 · 1 file
  - Features · Implement support for NVIDIA Reflex through VK\_NV\_low\_latency2. Thanks to NVIDIA for contributing implementation · Implement D3D12 render pass API (tier 0) · Implement ID3D12DeviceRemovedExtendedDataSettings stubs. Fixes some games that rely on this existing · Implement …

## Pull requests and issues the research follows

- [#2399](https://github.com/HansKristian-Work/vkd3d-proton/issues/2399) issue: **closed** 26 Mar 2025 · “Grand Theft Auto 5 Enhanced black textures on distant objects.” · cited in research/fps/notes/gap-gtav-enhanced.md
- [#2498](https://github.com/HansKristian-Work/vkd3d-proton/issues/2498) issue: **closed** 27 Feb 2026 · “Grand Theft Auto V: Enhanced Edition - Broken cutscene DoF, Depth Artifacts” · cited in research/fps/notes/gap-gtav-enhanced.md
- [#3217](https://github.com/HansKristian-Work/vkd3d-proton/pull/3217) pull request: **merged** 19 Aug 2026 · “Support hybrid\_patchable on the command queue vtable” · cited in research/13-wine-proton/sources.md, research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gap-gtav-enhanced.md, research/fps/notes/verification/gap-gtav-enhanced.verify.md, research/fps/notes/verification/gtav-translation-stack.verify.md
- [#3297](https://github.com/HansKristian-Work/vkd3d-proton/pull/3297) pull request: **merged** 16 Sep 2026 · “build: Add arm64ec cross-file.” · cited in research/fps/notes/verification/gtav-measurements.verify.md
- [#3510](https://github.com/HansKristian-Work/vkd3d-proton/issues/3510) issue: **open** 26 Nov 2026 · “Grand Theft Auto V Enhanced (3240220) - GPU hang / VK\_ERROR\_DEVICE\_LOST on RX 9070 XT when frame generation is enabled” · cited in research/fps/notes/gap-gtav-enhanced.md

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#3586](https://github.com/HansKristian-Work/vkd3d-proton/issues/3586) “For Turnip avoid disabling image compression and unnecessary adding VK\_IMAGE\_CREATE\_MUTABLE\_FORMAT\_BIT” · open 17 Dec 2026 · matches "Turnip"
- [#3583](https://github.com/HansKristian-Work/vkd3d-proton/issues/3583) “GTA V Enhanced (3240220): Xid 13 MMU Fault / Xid 109 on NVIDIA (no\_descriptor\_heap) from OOB 0x00FFFFFF bindless fetch in shader …” · open 16 Dec 2026 · matches gtav-enhanced, "GTA", "Rockstar"
- [#3577](https://github.com/HansKristian-Work/vkd3d-proton/issues/3577) “Navi 14 (RDNA1): compute pipeline creation fails with E\_INVALIDARG, barycentrics unsupported — UI presents but 3D scene never draws” · open 16 Dec 2026 · matches "GTA"
- [#3575](https://github.com/HansKristian-Work/vkd3d-proton/issues/3575) “Navi 14 (RDNA1): compute pipeline creation fails with E\_INVALIDARG, barycentrics unsupported — UI presents but 3D scene never draws” · closed 14 Dec 2026 · matches "GTA"
- [#3573](https://github.com/HansKristian-Work/vkd3d-proton/issues/3573) “Workaround meant for UE5 globally disables mesh shaders if there is no bary support ("Mesh shaders are supported, but not barycentrics. …” · open 11 Dec 2026 · matches "mesh"
- [#1712](https://github.com/HansKristian-Work/vkd3d-proton/issues/1712) “Cyberpunk 2077 2.0 Stuttering performance” · closed 2 Dec 2026 · matches "mesh"
- [#1298](https://github.com/HansKristian-Work/vkd3d-proton/issues/1298) “Warhammer Darktide Mesh Issues” · closed 30 Nov 2026 · matches "mesh"
- [#3539](https://github.com/HansKristian-Work/vkd3d-proton/issues/3539) “DXGI: dxgi\_vk\_swap\_chain\_create\_surface rejects mode-less Xlib (Xvfb) presentation — reproduces on 3.1.0, 3.2.0 and master; fine under …” · closed 29 Nov 2026 · matches "GTA"
- [#3151](https://github.com/HansKristian-Work/vkd3d-proton/issues/3151) “Resident Evil Requiem / RE9 on Adreno 840 + Turnip triggers repeatable GPU page faults and missing mesh surfaces” · closed 29 Nov 2026 · matches d3d12-arm, "Adreno", "Turnip", "mesh"
- [#3147](https://github.com/HansKristian-Work/vkd3d-proton/issues/3147) “GTA V Enhanced: geometry stretches to infinity on Michael character (Intel Iris Xe / TGL) #3146” · open 29 Nov 2026 · matches gtav-enhanced, "GTA"
- [#2774](https://github.com/HansKristian-Work/vkd3d-proton/issues/2774) “South of Midnight runs worse with newer VKD3D versions (Turnip)” · open 29 Nov 2026 · matches d3d12-arm, windows-arm, "arm64ec", "Adreno", "Turnip"
- [#2647](https://github.com/HansKristian-Work/vkd3d-proton/issues/2647) “Starfield (and other high-end DX12 games) crash when compiling shaders (Turnip)” · open 29 Nov 2026 · matches "Adreno", "Turnip"
- [#3536](https://github.com/HansKristian-Work/vkd3d-proton/issues/3536) “A DIRECT queue stops executing after two submissions while other queues on the same device run the same lists” · closed 27 Nov 2026 · matches "sparse"
- [#3535](https://github.com/HansKristian-Work/vkd3d-proton/issues/3535) “DXIL -\> SPIR-V: block exits a loop "not via a structured exit", NVIDIA refuses the module” · closed 27 Nov 2026 · matches "mesh"
- [#3530](https://github.com/HansKristian-Work/vkd3d-proton/issues/3530) “Sparse fallback for D16\_UNORM silently commits the resource and drops every tile mapping (caller cannot tell)” · closed 27 Nov 2026 · matches "sparse"

## Code the research quotes

The latest commit that touched each file on its branch.

- [`CHANGELOG.md` on master](https://github.com/HansKristian-Work/vkd3d-proton/blob/master/CHANGELOG.md): 3 Dec 2026 “meta: Changelog for 3.2.” · quoted in research/13-wine-proton/01-deep-research-report.md
- [`README.md` on master](https://github.com/HansKristian-Work/vkd3d-proton/blob/master/README.md): 4 Nov 2026 “meta: Update README with more modern recommendations.” · quoted in research/adreno-830/notes/translation-layers.md
- [`include/vkd3d_d3d12.idl` on master](https://github.com/HansKristian-Work/vkd3d-proton/blob/master/include/vkd3d_d3d12.idl): 24 Nov 2026 “vkd3d: Handle ALLOW\_DATA\_ACCESS RTAS build flag.” · quoted in research/adreno-830/notes/verification/translation-layers.verify.md
- [`libs/vkd3d/device.c` on master](https://github.com/HansKristian-Work/vkd3d-proton/blob/master/libs/vkd3d/device.c): 16 Dec 2026 “vkd3d: Assign hash\_fnv1\_iterate\_u32() return value for QA checks” · quoted in research/adreno-830/notes/silicon-architecture.md, research/adreno-830/notes/translation-layers.md, research/adreno-830/notes/verification/custom-drivers.verify.md, research/adreno-830/notes/verification/silicon-architecture.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md

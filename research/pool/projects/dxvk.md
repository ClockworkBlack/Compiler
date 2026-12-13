# DXVK

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/doitsujin/dxvk · checked weekly · followed because in the registry

**Why it matters:** Legacy runs on DXVK 2.4.1-gplasync. A 3.x release matters only if it brings the frame-rate limit back or fixes Adreno.

**The research is built on:** v3.2 (26 Nov 2026). **Newer:** v3.2.1 (8 Dec 2026)

## Releases

- [**v3.2.1**](https://github.com/doitsujin/dxvk/releases/tag/v3.2.1) “Version 3.2.1” · 8 Dec 2026 · 1 file
  - Bug fixes and Improvements · Temporarily disabled descriptor heaps on Blackwell GPUs (RTX 50 series) to work around a driver issue causing GPU hangs. (#6067). · Fixed a D3D9 regression that broke the launchers of DayZ, Warhammer 40k: Darktide, and potentially others. (PR #5972) · Fixed a regression …
- [**v3.2**](https://github.com/doitsujin/dxvk/releases/tag/v3.2) “Version 3.2” · 26 Nov 2026 · 1 file
  - Present timing If sufficiently supported by the compositor and graphics driver, VK\_EXT\_present\_timing can now be used to achieve more consistent frame pacing in the following scenarios: · Running a game in full-screen mode with a non-native refresh rate. Since we cannot perform mode switches on …
- [**v3.1.1**](https://github.com/doitsujin/dxvk/releases/tag/v3.1.1) “Version 3.1.1” · 15 Sep 2026 · 2 files
  - Bug fixes and Improvements · Implemented DXGI\_SCALING\_NONE and SetBackgroundColor methods for DXGI swap chains. This reportedly fixes some Adobe software. (PR #5871) · Fixed shader compiler crash with certain ENB shaders. (PR https://github.com/doitsujin/dxbc-spirv/pull/94) · Call of Duty: Ghosts: …
- [**v3.1**](https://github.com/doitsujin/dxvk/releases/tag/v3.1) “Version 3.1” · 28 Aug 2026 · 1 file
  - Feature support DXGI incremental presentation Added basic support for DXGI present parameters. This fixes UI rendering issues in VirtualDJ (#5853), and is also used by various game launchers, such as Ubisoft Connect. If supported by the driver, VK\_KHR\_incremental\_present is leveraged to forward …
- [**v3.0.2**](https://github.com/doitsujin/dxvk/releases/tag/v3.0.2) “Version 3.0.2” · 17 Jul 2026 · 2 files
  - Hang debugging In case of a GPU hang or driver crash resulting in VK\_ERROR\_DEVICE\_LOST errors, the environment variable DXVK\_DEBUG=hang can now be used to help narrow down the crash location. Resulting log files may provide useful information in bug reports. This works best on AMD and Nvidia GPUs. …
- [**v3.0.1**](https://github.com/doitsujin/dxvk/releases/tag/v3.0.1) “Version 3.0.1” · 5 Jul 2026 · 2 files
  - Bug fixes and Improvements · Disabled secondary command buffer usage on all desktop GPUs. This may slightly impact performance in a small number of games with suboptimal MSAA resolve patterns, but has been a constant source of hard-to-debug rendering issues and GPU hangs, and the main benefits are …
- [**v3.0**](https://github.com/doitsujin/dxvk/releases/tag/v3.0) “Version 3.0” · 25 Jun 2026 · 2 files
  - Shader compiler changes DXVK now uses dxbc-spirv for shader compilation, replacing the legacy shader translation code for all supported shader models. This fixes a number of issues that were previously impossible to address: · Rendering issues in games that are caused either by games relying on …
- [**v2.7.1**](https://github.com/doitsujin/dxvk/releases/tag/v2.7.1) “Version 2.7.1” · 30 Aug 2025 · 2 files
  - Bug fixes and Improvements · Fixed a regression that would cause MSAA resolves to look like MSAA was not working in a number of D3D9 games. · Improved performance in some D3D9 games by avoiding unnecessary render pass barriers, such as Dead Space 2 (PR #5112). · Fixed the way tessellation factors …
- [**v2.7**](https://github.com/doitsujin/dxvk/releases/tag/v2.7) “Version 2.7” · 5 Jul 2025 · 2 files
  - Driver support The Vulkan extension VK\_KHR\_maintenance5 is now required. DXVK has been relying on guarantees made by this extension since version 2.5, so in order to remove some maintenance burden, fallbacks that would allow older drivers to run were now removed. Please check the driver support …
- [**v2.6.2**](https://github.com/doitsujin/dxvk/releases/tag/v2.6.2) “Version 2.6.2” · 10 Jun 2025 · 2 files
  - This is a maintenance release intended to fix some bugs and regressions from version 2.6.1. It is not based on latest development code and does not use or require any new Vulkan features. Bug fixes and Improvements · Added DXVK\_FILTER\_DEVICE\_UUID environment variable to filter devices by their …

## Pull requests and issues the research follows

- [#1314](https://github.com/doitsujin/dxvk/issues/1314) issue: **closed** 4 Jan 2020 · “Grand Theft Auto V runs at 10 FPS with vsync enabled” · cited in research/fps/notes/verification/gtav-settings.verify.md

## Merged in the last 30 days that match our words

- [#6096](https://github.com/doitsujin/dxvk/pull/6096) “\[dxvk\] Do not link preraster-only pipelines on Turnip” · 3 Dec 2026 · matches "Turnip"
- [#6057](https://github.com/doitsujin/dxvk/pull/6057) “Add ARM64 NEON support for bit utilities in util\_bit.h” · 21 Nov 2026 · matches "arm64ec", "ARM64"
- [#6056](https://github.com/doitsujin/dxvk/pull/6056) “修复 DXVK 在 ARM64EC MinGW 环境下的架构识别问题” · 20 Nov 2026 · matches "arm64ec"
- [#6049](https://github.com/doitsujin/dxvk/pull/6049) “\[dxgi\] Add DXVK\_HOTPATCHABLE to swapchain dispatcher (Round #2)” · 16 Nov 2026 · matches windows-arm, "arm64ec"
- [#6040](https://github.com/doitsujin/dxvk/pull/6040) “\[dxgi\] Add DXVK\_HOTPATCHABLE to swapchain dispatcher” · 16 Nov 2026 · matches windows-arm, "arm64ec"

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#6068](https://github.com/doitsujin/dxvk/issues/6068) “Stutters when pausing the game - GTA IV” · open 9 Dec 2026 · matches "GTA"
- [#6102](https://github.com/doitsujin/dxvk/issues/6102) “Feature request: Don't require storageBuffer8BitAccess/storageBuffer16BitAccess for SWVP to make latest DXVK run on Adreno A6XX” · closed 8 Dec 2026 · matches "Adreno"
- [#6077](https://github.com/doitsujin/dxvk/issues/6077) “Missing terrain & buildings in AC Syndicate (Adreno 730 / 7xx)” · closed 27 Nov 2026 · matches "Adreno"
- [#6010](https://github.com/doitsujin/dxvk/issues/6010) “D3D9\]\[Windows\] GTA IV: Repeated "InitTexture: map failed" errors, DxvkError exceptions and NVIDIA shader-compiler crash” · closed 25 Nov 2026 · matches "GTA"
- [#5552](https://github.com/doitsujin/dxvk/pull/5552) “add arm build” · closed 22 Nov 2026 · matches "ARM64"
- [#2623](https://github.com/doitsujin/dxvk/issues/2623) “Bully scholarship edition Crash while loading the game” · closed 16 Jun 2026 · matches "Rockstar"

## Code the research quotes

The latest commit that touched each file on its branch.

- [`dxvk.conf` on master](https://github.com/doitsujin/dxvk/blob/master/dxvk.conf): 1 Dec 2026 “\[d3d8\] Drop selective draw call batching” · quoted in research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/notes/cross-memory-stability.md, research/fps/notes/gtav-translation-stack.md
- [`src/dxgi/dxgi_adapter.cpp` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxgi/dxgi_adapter.cpp): 18 Nov 2026 “\[dxgi\] Rework Intel XeSS workaround” · quoted in research/adreno-830/notes/translation-layers.md, research/adreno-830/notes/verification/silicon-architecture.verify.md, research/adreno-830/notes/verification/translation-layers.verify.md
- [`src/dxgi/dxgi_swapchain.cpp` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxgi/dxgi_swapchain.cpp): 6 Nov 2026 “\[dxvk\] Remove latency trackers” · quoted in research/fps/07-proving-a-30-fps-floor.md, research/fps/notes/verification/cross-pacing-measurement.verify.md
- [`src/dxvk/dxvk_adapter.cpp` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_adapter.cpp): 10 Dec 2026 “\[dxvk\] Reuse driver memory budget for 10ms in getMemoryHeapInfo” · quoted in research/adreno-830/notes/verification/silicon-architecture.verify.md
- [`src/dxvk/dxvk_adapter.h` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_adapter.h): 10 Dec 2026 “\[dxvk\] Reuse driver memory budget for 10ms in getMemoryHeapInfo” · quoted in research/adreno-830/notes/verification/silicon-architecture.verify.md
- [`src/dxvk/dxvk_device.cpp` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_device.cpp): 7 Dec 2026 “\[dxvk\] Re-enable compute mip gen on Nvidia” · quoted in research/fps/notes/gtav-translation-stack.md
- [`src/dxvk/dxvk_device_info.cpp` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_device_info.cpp): 7 Dec 2026 “\[dxvk\] Temporarily disable descriptor heaps on Blackwell” · quoted in research/adreno-830/notes/translation-layers.md
- [`src/dxvk/dxvk_instance.h` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_instance.h): 28 Sep 2026 “\[dxvk\] Move EXT\_swapchain\_colorspace to instance extensions” · quoted in research/adreno-830/notes/translation-layers.md
- [`src/dxvk/dxvk_limits.h` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_limits.h): 15 Jun 2026 “\[dxvk\] Pump per-stage push data size to 40 bytes” · quoted in research/adreno-830/notes/translation-layers.md
- [`src/dxvk/dxvk_presenter.cpp` on master](https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_presenter.cpp): 6 Nov 2026 “\[dxvk\] Restore missing check to skip over present\_wait” · quoted in research/fps/notes/verification/cross-pacing-measurement.verify.md
- [`src/util/config/config.cpp` on master](https://github.com/doitsujin/dxvk/blob/master/src/util/config/config.cpp): 1 Dec 2026 “\[d3d8\] Drop selective draw call batching” · quoted in research/adreno-830/notes/verification/translation-layers.verify.md, research/fps/04-gta-v-in-gamenative.md, research/fps/06-memory-and-platform-stability.md, research/fps/notes/verification/gtav-measurements.verify.md

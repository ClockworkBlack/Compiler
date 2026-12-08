# Upstream DXVK (December 2026)

A separate research track on **DXVK itself**, the Direct3D 8/9/10/11-to-Vulkan layer that GameNative uses for GTA V Legacy: how upstream DXVK works inside, what it needs from a driver, every option and game profile, how it is built and shipped, its forks, and what all of it means on the owner's Galaxy Z Fold 7. Compiled on 2 December 2026 from DXVK's own source (`master` at `736e80b`, 16 commits past the 3.2 release), its history, wiki and release notes, the dxbc-spirv compiler, Proton, the forks' own pages and this repository's device results.

**Reading order:** this page, then [20 DXVK on the Fold 7](20-dxvk-on-the-fold-7.md) (what it means on the phone), then any topic chapter. [STATE.md](../STATE.md) still wins wherever it and these files differ.

## The findings that matter most

1. **Keep GameNative's DXVK 2.4.1-gplasync for GTA V until a baseline exists** **[inferred]**. DXVK 2.5 moved all GPU synchronisation to timeline semaphores, the most likely reason a community hub warns that 2.5 and later can be slower with Turnip; Turnip's KGSL sync rework is still a draft **[doc]**. Newer DXVK (2.7.1-gplasync, 3.1.1, 3.2) are later A/B items, one at a time ([20](20-dxvk-on-the-fold-7.md), section 7).
2. **On this phone DXVK runs its "tiler" path with legacy descriptor sets, on either Adreno driver** **[doc]**. Graphics pipeline libraries, DXVK's main stutter fix, exist only with Turnip: no Samsung build of Qualcomm's driver lists them **[8E]** + **[F7-other: another owner's SM-F966U]**. So Turnip stays the right driver for DXVK ([20](20-dxvk-on-the-fold-7.md), section 2).
3. **The frame cap stays GameNative's limiter at 30.** DXVK's own limiter is a fallback, and since DXVK 3.0 only `DXVK_CONFIG=dxgi.maxFrameRate=30` sets it: the container's DXVK frame-rate field writes a variable that 3.0 removed **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 4.2):* the field reaches no DXVK version, because GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` before launch, the container's own included; `DXVK_CONFIG=dxgi.maxFrameRate=30` is the way for every version. *Corrected again 3 Dec 2026 (GameNative v1.4.1, `14c5905`: `app/src/main/java/com/winlator/core/DXVKHelper.java` lines 11 and 40–42, `XServerScreen.kt` lines 4713–4717; at `f674209` lines 4759–4764, and only `DXVKHelper.java` holds the key "framerate"; read 3 Dec 2026; chain D17.42, D17.8, L14.13, C14.5):* there is no such field. The DX Wrapper config's `framerate` key defaults to 0 and no screen sets it, and GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` after merging the container's variables, so neither reaches the game whatever set it. The cap is GameNative's FPS limiter; `DXVK_CONFIG=dxgi.maxFrameRate=30` is the fallback. DXVK 3.2's new present-timing pacing needs VSync on and a window system that GameNative is not known to provide **[doc]** + **[inferred]**.
4. **What the phone reports through DXVK is explained:** 11,327 MB of "video memory" is the driver's device-local heap (three quarters of RAM), reported twice because the phone has no separate system heap; the 4,805 MB budget follows free memory only because Turnip offers a budget query **[F7]** + **[doc]**.
5. **ARM64X DXVK is real upstream since 17 September 2026** (CI builds every commit; in the 3.2 tree), which corrects report 11. GameNative offers no ARM64EC DXVK, and the one measurement found an ARM64EC build 4% slower in GTA V on an 8 Gen 2 **[doc]** + **[other]**. *Corrected 3 Dec 2026 ([GameNative pull request #2343](https://github.com/utkarshdalal/GameNative/pull/2343), read 3 Dec 2026; the release archive `dxvk-3.2.tar.gz`, listed 3 Dec 2026; chain D14.44, D2.34, D14.42):* there are two measurements, and neither shows a gain: in a GPU-bound Unity game on a Retroid Pocket 6 (Adreno 740) ARM64EC DXVK 3.1.1 ran 46.3 fps against 47.2 for the x86-64 build **[other]**. And the 3.2 release archive holds only `x32/` and `x64/`: ARM64X DLLs come from a CI artifact (a GitHub sign-in to download) or a self-build **[doc]**.
6. **To see what DXVK decided on the phone,** add `DXVK_LOG_LEVEL=info` under the container's Environment Variables for one run; F7 Wine writes `GTA5_d3d11.log` and `GTA5_dxgi.log` to `Download/F7` ([20](20-dxvk-on-the-fold-7.md), section 9). *Corrected 3 Dec 2026 (GameNative v1.4.1, `14c5905`, `EnvironmentTab.kt` lines 84–96 and 105–181, read 3 Dec 2026):* the tab has no "Environment Variables" heading: the game's menu › **Edit container** › **Environment** › **+**, then **Name** and **Value**.
7. **DXVK 3.x is a new DXVK:** one shader compiler shared with vkd3d-proton (dxbc-spirv), descriptor heaps, an on-disk shader cache, D3D9 fixed-function ubershaders, Reflex rewritten and present timing in 3.2 **[doc]** ([01](01-what-dxvk-is-and-history.md)).
8. **Upstream does not support Android** and its contributor rules keep AI agents out of its issue tracker; filing anything stays the owner's call. Four small upstream inconsistencies are recorded, unreported, in the [claims ledger](claims-ledger.md) **[doc]**.

## Files

| # | File | Answers |
|---|---|---|
| 01 | [What DXVK is, and its history](01-what-dxvk-is-and-history.md) | Scope, people, every release from 0.20 to 3.2 with what it added, what was removed when |
| 02 | [Architecture overview](02-architecture-overview.md) | Modules and DLLs, the object model, one draw call end to end, threads, configuration flow |
| 03 | [Vulkan requirements and device selection](03-vulkan-requirements-and-device-selection.md) | The 53 required features, optional features, per-driver policies, queues, device filter, tiler mode |
| 04 | [Command stream, context and submission](04-command-stream-context-and-submission.md) | CS chunks and thread, `DxvkContext`, render passes, barriers, the five command buffers, flush heuristics |
| 05 | [Memory, resources and synchronisation](05-memory-resources-and-synchronization.md) | The allocator, memory types, renaming, budgets, defragmentation, eviction, sparse resources, staging |
| 06 | [Shader compilation (dxbc-spirv)](06-shader-compilation-dxbc-spirv.md) | The IR, pass order, DXVK's integration, slot mapping, the disk cache, built-in shaders |
| 07 | [Pipelines, GPL and stutter](07-pipelines-gpl-and-stutter.md) | Pipeline libraries step by step, worker threads, the state cache's history, async forks |
| 08 | [Descriptors and binding models](08-descriptors-and-binding-model.md) | Legacy sets, descriptor buffers, descriptor heaps, samplers, push data, the descriptor thread |
| 09 | [Presentation, pacing, latency, HDR](09-presentation-pacing-latency-hdr.md) | Present modes, the frame thread, the limiter, present timing, Reflex, HDR, fullscreen |
| 10 | [D3D11 and D3D10](10-d3d11-and-d3d10.md) | Feature levels, contexts, map modes, views, interop interfaces, vendor libraries |
| 11 | [DXGI](11-dxgi.md) | Adapters, vendor spoofing, memory reports, outputs and modes, swap chains |
| 12 | [D3D9 and D3D8](12-d3d9-and-d3d8.md) | The D3D9 front end, ubershaders, map modes, formats, the D3D8 bridge |
| 13 | [Configuration reference](13-configuration-reference.md) | All 111 options, all 24 environment variables, removed options, the HUD |
| 14 | [App profiles](14-app-profiles.md) and [14a, the full list](14a-app-profile-list.md) | What DXVK changes per game and why; all 258 profiles |
| 15 | [Build, packaging, DXVK Native, ARM64X](15-build-packaging-native-arm64x.md) | Meson, cross files, release scripts, CI, ARM64EC/ARM64X, native builds, contributor rules |
| 16 | [Deployment: Wine, Proton, Windows](16-deployment-wine-proton-windows.md) | DLLs and overrides, which DXVK each Proton ships, launchers, Windows |
| 17 | [Debugging and profiling](17-debugging-and-profiling.md) | Logs, the HUD as a profiler, `DXVK_DEBUG`, hang reports, frame capture, writing a good report |
| 18 | [Performance guide](18-performance-guide.md) | What players can change, what developers should do, what DXVK itself costs |
| 19 | [Forks and ecosystem](19-forks-and-ecosystem.md) | Proton, gplasync, GPLALL, Sarek, D7VK, WCP hubs, vkd3d-proton, dxvk-nvapi |
| 20 | [DXVK on the Fold 7](20-dxvk-on-the-fold-7.md) | What runs now, what DXVK decides on Turnip and Qualcomm's driver, tiler mode, pacing, memory, which version, ARM64X, reading the log |
| 21 | [Source map](21-source-map.md) | Where each thing lives in DXVK and dxbc-spirv, with sizes |
| 22 | [Glossary](22-glossary.md) | Terms in plain words |
| — | [sources.md](sources.md) | Every source with dates |
| — | [claims-ledger.md](claims-ledger.md) | The decisive claims, how each was checked, corrections, observations |
| — | [data/](data) | Machine-readable tables: options, environment variables, Vulkan features, releases, authors, app profiles, source sizes |
| — | [tools/](tools) | The scripts that generated `data/` and chapter 14a from a DXVK checkout |

## Labels

The same labels as the rest of the repository ([FPS research](../fps/README.md)):

| Label | Meaning |
|---|---|
| **[F7]** | Measured or read on the owner's Galaxy Z Fold 7 |
| **[F7-other]** | Measured or listed on another Galaxy Z Fold 7, which the text names |
| **[8E]** | Measured or listed on another Snapdragon 8 Elite / Adreno 830 device that is not a Fold 7, which the text names |
| **[other]** | Measured on different hardware, which the text names |
| **[doc]** | Read in source code, git history, release notes, a wiki or official documentation |
| **[vendor]** | A vendor's statement about its own product |
| **[report]** | A user or community report without a stated method |
| **[inferred]** | Reasoning from sourced facts, with the working shown |
| **[lead]** | Unverified |

## How this was done

- **Code first.** DXVK, dxbc-spirv, the DXVK wiki and Proton were cloned and read directly; the `data/` tables were generated from the source by the scripts in `tools/` (`python3 -I tools/extract_dxvk_data.py <dxvk checkout> data`). Every version a feature, option or removal is tied to was checked with `git log -S` and `git tag --contains`, and every commit hash in the chapters was resolved against the clones.
- **Release notes, the wiki and project pages next,** summarised in our own words, never copied.
- **The phone side** comes from this repository's own device results (the DirectX 12 probe, F7 Wine's patches), GameNative's manifest, and the Adreno 830 driver lists the parallel Turnip research collected.
- **Checked by re-reading primary sources**, not by a second agent; see the [claims ledger](claims-ledger.md), including the errors found and fixed while writing.
- **Pinned versions:** DXVK `736e80b` (2 Dec 2026), dxbc-spirv `ffb2ce3` (29 Nov 2026), wiki `b206a6d` (11 Nov 2026), Proton `proton_11.0` at `e78e123` (19 Nov 2026).
- **Nothing here is from a game.** No game files, captures, shader dumps, caches or driver binaries are in this folder, and nothing was posted to DXVK or any other project.

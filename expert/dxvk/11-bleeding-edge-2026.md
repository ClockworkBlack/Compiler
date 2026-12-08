# DXVK in 2026: the 3.x series, what is moving, and reading older DXVK

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** you need to know which release introduced or removed something; a piece of DXVK knowledge (yours, a forum post, a wiki page) may predate 3.0; you are about to work on something that is mid-change; you want to know whose commits to study in an area; you work on the phone's path (ARM64EC Wine, Turnip or Qualcomm's driver on an Adreno 8xx, a tiler); you are reading or tuning the owner's default DXVK, 2.4.1-gplasync.
> **Read first:** [01](01-tree-build-contributing.md) (tree and build), then the topic file for the area you care about. This file links to each one's "In flux" section instead of repeating it.
> **Covers:** `git log`, `git show` and `git describe --contains` on the pinned tree from v2.4.1 to the pin; `git diff --stat v2.4.1..HEAD -- src/`; the file lists of `src/` at v2.4.1 and at the pin; the shader compiler's own history (`subprojects/dxbc-spirv/`, full history in a separate checkout); the release notes on github.com/doitsujin/dxvk/releases, the open pull requests and the open issues (all read 3 Dec 2026); the README of the gplasync fork on gitlab.com (read 3 Dec 2026).

## 1. The model in one screen

Between v2.4.1 (September 2024) and the pin, DXVK replaced almost every large subsystem once, and some twice. One maintainer wrote most of it.

```
 2.4.1  Sep 2024   state cache, legacy DXBC/DXSO compilers, chunk allocator, descriptor sets, no tiler code
 2.5    Nov 2024   new page allocator, defragmentation, new lifetime tracking, one present per frame
 2.6    Mar 2025   TILER MODE (secondary cmd buffers, flush heuristic), Reflex tracker, swap-chain rework
 2.7    Jul 2025   state cache removed, descriptor buffer option, capability class, maintenance5 required
 3.0    Jun 2026   dxbc-spirv for every shader model, IR shader cache, descriptor heap, D3D9 FF ubershaders,
                   cached memory on tilers, DXVK_FRAME_RATE gone, many Vulkan 1.4 features required
 3.0.x  Jul 2026   secondaries off on desktop, old D3D9 unmapping gone, DXVK_DEBUG=hang
 3.1    Aug 2026   secondaries for every pass on tilers, frame capture, ARM64EC hot-patch marks
 3.2    Nov 2026   present timing, Reflex rewritten, legacy limiter removed, ARM64X builds, eviction rework
 pin    2 Dec 2026 16 commits: fixes, AGENTS.md, D3D8 batching dropped, queue threads deferred
```

- **What to unlearn first**: anything about `DXVK_STATE_CACHE`, `.dxvk-cache` files, `DXVK_FRAME_RATE`, the DXBC and DXSO compilers in `src/dxbc/` and `src/dxso/`, or "DXVK does not care about tilers". None holds at the pin. `DXVK_ASYNC` was never upstream: it belongs to forks (section 10).
- **Release does not equal author date.** Many commits were authored months before the release that carries them (`287fbbfa`, authored June 2025, first in v3.0; `54ebf7f2`, May 2026, first in v3.2). Ask `git describe --contains <hash>`.
- **The owner's DXVK is not the pin.** GameNative's default for the GTA V Legacy container is "2.4.1-gplasync" [F7: `kit/manifests/gtav-legacy.json`]. Section 10 says, area by area, what in this folder does not apply to it.
- **The phone's path** has its own watch list (section 9): ARM64X packages exist only from 3.2, tiler mode from 2.6, cached-memory rerouting from 3.0.

## 2. Map of the instruments

| Question | Command at the pin | What a pass looks like |
|---|---|---|
| Which release first had commit X? | `git describe --contains X` | `v3.0~253`: 253 commits before v3.0. Empty: in no release |
| What changed between two releases? | `git log --no-merges --format='%h %ad %an %s' --date=short v3.1..v3.2 -- src/dxvk` | one line per commit |
| How big was a release? | `git log --no-merges --oneline v3.1..v3.2 \| wc -l` | 274 for 3.2 |
| When did a file appear or go? | `git log --diff-filter=A` (or `D`) `--format='%h %ad %s' -- <path>` | the creating or deleting commit |
| When did an option appear? | `git log -S'"dxvk.tilerMode"' --reverse --format=%h -- src` | first line is the adding commit |
| What did an area look like in 2.4.1? | `git show v2.4.1:src/dxvk/dxvk_device.cpp`, `git ls-tree -r --name-only v2.4.1 -- src/dxvk` | |
| The shader compiler's history | in the dxbc-spirv checkout: `git log --format='%h %ad %s' --date=short` | its own repository, own hashes |
| Release notes, PRs, issues | github.com/doitsujin/dxvk/releases, /pulls, /issues | label [doc] or [web] with the date read |

Commit counts per release, no merges, from `git log --oneline A..B | wc -l` [log]:

| Range | Commits | Range | Commits |
|---|---|---|---|
| v2.4.1..v2.5 | 460 | v2.7..v3.0 | 898 |
| v2.5..v2.5.3 | 102 | v3.0..v3.1 | 127 |
| v2.5.3..v2.6 | 306 | v3.1..v3.2 | 274 |
| v2.6..v2.7 | 446 | v3.2..HEAD | 16 |

v3.0 took almost a year: most of its range was written between July 2025 and June 2026 (21 of its 898 commits are older by author date: one from July 2024, 18 from May 2025, two from June 2025), and the busiest month of 2026 was June (224 commits by author date), the month of the release.

## 3. The releases, one table each

Dates are those of the tagged commit [log]; the release page can be a day or two later. Notes marked [doc] come from github.com/doitsujin/dxvk/releases, read 3 Dec 2026. Every hash was read with `git show` and placed with `git describe --contains`.

### v2.5 (tag `56b7c8cd`, 11 Nov 2024)

| Area | Change | Evidence |
|---|---|---|
| Memory | New page allocator (`dxvk_allocator.cpp`), the base of everything in [03, section 3](03-memory-and-resources.md#3-the-allocator); defragmentation; "best with memory_budget and maintenance5" | `5efaa06c`; [doc] |
| Lifetime | `DxvkTrackingRef` replaces the old lifetime tracker | `4a00623c`, `3a587c51` |
| Presentation | One present per frame whatever the sync interval; 2.4.1 presented interval-2 frames twice | `c678e8c8`; [08](08-presentation-and-frame-pacing.md) |
| Samplers | sampler pool | [doc] |
| D3D11 | staging throttling; `maxDynamicImageBufferSize` and `maxImplicitDiscardSize` removed | `bdf4cb76`, `d4f25c81` |
| Mobile | "changes to improve performance on certain mobile GPUs (PR #4358)" | [doc] |
| Native | SDL3 back end | `469025d2` |

v2.5.1 (17 Nov 2024): `dxgi.enableUe4Workarounds` (`482e758a`). v2.5.2 (20 Dec 2024): `d3d9.enableDialogMode` removed (`d7bd3cd5`). v2.5.3 (13 Jan 2025): `dxvk.allowFse` (`efb9d444`).

### v2.6 (tag `ad253b8a`, 12 Mar 2025): tiler mode arrives

| Area | Change | Evidence |
|---|---|---|
| Tilers | `DxvkDevicePerfHints::preferRenderPassOps`, Turnip only at first | `4a92b92f` |
| Tilers | render passes recorded into secondary command buffers so load, store and resolve can be decided at the end of the pass | `00299b26` |
| Tilers | `dxvk.tilerMode` | `821386ae` |
| Tilers | flush heuristic for D3D9 and D3D11 | `80fb7e22` |
| Tilers | more drivers, then the proprietary ones: "Not like it really hurts anyone." | `ac17d5f9`, `60bf1f9e` |
| Qualcomm | `VK_EXT_multi_draw` disabled on Qualcomm's proprietary driver | `9c395fd6` |
| Latency | Reflex through `VK_NV_low_latency2` | `0e9efa51`; [doc] |
| Presentation | swap-chain rework (PR #4609) | [doc] |
| Resolves | implicit resolve when an app samples a multisampled image | `c100d30b` |
| Options | `tilerMode`, `forceComputeUavBarriers`, `relaxedGraphicsBarriers`, `shadowPerspectiveDivide`, `extraFrontbuffer`, `enableDummyCompositionSwapchain` added; `dcSingleUseMode`, `ignoreGraphicsBarriers`, both `numBackBuffers` removed | `821386ae`, `6b5d595b`, `d37a1384`, `0aebedae`, `fe10e443`, `76f9bec7`, `e3f047a9`, `0f9245ff` |
| Android | fixes a 2.5 UMA memory regression that hit Qualcomm's proprietary driver, with the note "This does not mean that DXVK will officially support Android" | [doc] |

v2.6.1 (7 Apr 2025): sparse buffer usage removed, tiler render-pass improvements [doc], for example secondaries for passes with several colour attachments and no depth (`1a31c33f`). v2.6.2 (10 Jun 2025) is a branch off the main line [log]; it backported `DXVK_FILTER_DEVICE_UUID` and `d3d9.hide*Gpu` [doc].

### v2.7 (tag `54e9c1ba`, 5 Jul 2025)

| Area | Change | Evidence |
|---|---|---|
| Pipelines | state cache removed: "everyone (bar some unsupported Android drivers) supports GPL" | `57d5a1e4` |
| Descriptors | `DxvkResourceDescriptorHeap`, the descriptor property class, a descriptor update worker thread; `dxvk.enableDescriptorBuffer` | `71fc0ab6`, `725a849e`, `11f88ee8`, `2e70f2f9` |
| Device creation | the capability class (`dxvk_device_info.cpp`); the old extension code removed | `5a4d8921`, `44518bb9` |
| Requirements | maintenance5 required [doc]; details in [09, section 4](09-vulkan-requirements-and-drivers.md#4-hard-requirements-at-the-pin) | |
| Memory | VRAM budget enforcement and eviction on discrete GPUs; defragmentation on by default on Battlemage and Lunar Lake [doc]; `dxvk.maxMemoryBudget` | `6a785068` |
| Tilers | render-pass boundary submission heuristic reworked for D3D11 | `a1456344` |
| D3D11 | zero-initialisation of shader variables and groupshared memory [doc]; `zeroInitWorkgroupMemory` and `forceSwapchainMSAA` removed | `7570fd1a`, `e668e335` |
| Other options | `disableDirectImageMapping`, `forceRefreshRate`, `d3d9.hide*Gpu` added; `enableStateCache`, `supportD16Lockable`, `supportVCache` removed | `4b4bbc5f`, `dedeee19`, `d121ec5d`, `1b2923ce` |
| Selection | `DXVK_FILTER_DEVICE_UUID` | `1e64bb8b` |

v2.7.1 (30 Aug 2025, on the main line): `d3d9.allowDiscard` (`5bf84f39`), `dxgi.modeCountCompatibility` (`61eec753`).

### v3.0 (tag `97fe0c66`, 23 Jun 2026; release page 25 Jun)

| Area | Change | Evidence |
|---|---|---|
| Shader compiler | dxbc-spirv as a submodule, the IR shader class, D3D11 on it by default, the legacy DXBC compiler deleted (14,739 lines) | `83661d18`, `dd36f85a`, `1344f8e3`, `fcc91dc8`; [05, section 3](05-dxbc-spirv-compiler.md#3-what-it-replaced-and-what-changed-for-users) |
| D3D9 shaders | D3D9 on dxbc-spirv (SM1–3), the DXSO module and the fixed-function shader builder deleted | `64df9525`, `aeb0f217`, `cf983c1a` |
| D3D9 fixed function | ubershaders, on by default (PR #5192) | `f5b82033`, `4b079535`; [doc] |
| Shader cache | an IR cache on disk, in AppData/Local by default; `DXVK_SHADER_CACHE=0` advised for developers | `0bdba365`; [doc]; [04, section 4](04-pipelines-and-shaders.md#4-the-shader-cache-dxvk_shader_cachecpp) |
| Built-in shaders | built from the same IR | `756c3246` |
| Descriptors | `VK_EXT_descriptor_heap` behind an option, later on by default on AMD and Lavapipe; the release notes name NVIDIA 595.84+; descriptor buffer deprecated | `287fbbfa`, `ba5ae90e`; [doc] |
| Images | unified image layouts where supported | `98937809` |
| Tilers | image barriers kept intact; mapped allocations re-routed to cached memory; Flush-drop heuristic back; image copies by drawing with input attachments ("Needs maintenance10 to not regress performance") | `fd704f42`, `e3d3f69f`, `c276b56b`, `ec9111c0` |
| Submission | GPU execution cost heuristic | `f4b58194` |
| Driver policy | immediate constant buffers lowered on every driver not in a Mesa list (Turnip is in it, Qualcomm's driver is not) | `5264dcaa` |
| Pacing | `DXVK_FRAME_RATE` removed; built-in latency tracker removed and re-added | `dae35be7`, `3902edbe`, `43178ea8` |
| Requirements | scalarBlockLayout, maintenance6, depthClipEnable, load_store_op_none, inlineUniformBlock, 8- and 16-bit storage required; pipeline_library no longer required; maintenance11 used | `0bf468ba`, `9ca8f647`, `36563ac5`, `a26f90e2`, `8c14cb8a`, `701579e6`, `3a57d414`, `2008eaa5` |
| Debug | `MESA_VK_TRACE` turns debug info on | `6c57d672` |
| Options | 11 added, 7 removed (section 10) | |

v3.0.1 (5 Jul 2026): secondary command buffers turned off on desktop GPUs (`8b751b0b`); the old D3D9 unmapping code (`d3d9_mem`) removed (`d117019f`); descriptor buffer enabled on ANV [doc]. v3.0.2 (16 Jul 2026): `DXVK_DEBUG=hang` (`c8117237`, PR #5790 [doc]); `ignoreDefaultBufferLockRange`, `enableDescriptorUpdateTemplates`, `enableNvRawAccessChains` added.

### v3.1 (tag `70d7508c`, 26 Aug 2026)

| Area | Change | Evidence |
|---|---|---|
| Tilers | secondaries for every render pass, "Allows us to modify render area for trivial passes"; KosmicKrisp added to the tiler list | `d92226b6`, `1aecb5d9` |
| ARM64EC | `DXVK_HOTPATCHABLE` as `hybrid_patchable`; a hot-patchable entry for overlay hooks | `8c4fd272`, `fd666dae`, `9370ef15` |
| Debug | `DXVK_CAPTURE_FRAMES` | `840930c1` |
| DXGI | incremental present; buffer render-target views; Intel extension libraries | [doc] |
| Options | `dxvk.enableNvCudaInterop` | `9cd6755b` |

v3.1.1 (15 Sep 2026): `DXGI_SCALING_NONE` [doc]; `d3d8.forceLegacyBuffers` replaces `d3d8.forceLegacyDiscard` (`c833ea7e`).

### v3.2 (tag `1011dd97`, 26 Nov 2026)

| Area | Change | Evidence |
|---|---|---|
| Presentation | `VK_EXT_present_timing` used when supported; a config switch; a long tail of robustness fixes (QPC calibration, non-FIFO modes) | `54ebf7f2`, `1e299d06`, `ca53d543`, `0ac7e284`; [08, section 9](08-presentation-and-frame-pacing.md#9-present-timing-vk_ext_present_timing-and-frame-statistics) |
| Latency | latency trackers and the legacy frame limiter removed; Reflex re-implemented in D3D11 | `a248e216`, `e7162359`, `bf621af8`; [08, section 10](08-presentation-and-frame-pacing.md#10-latency-reflex-only) |
| Memory | eviction keeps one chunk free and considers dead chunks; VRAM eviction (PR #6006 [doc]) | `9c51dd8b`, `bd395bf0` |
| DXGI | integrated GPUs report a fake non-local heap, because Unreal Engine treats its absence as an old Intel IGP | `02e2028c` |
| Display | libdisplay-info's high-level display metadata getters (they also find HDR metadata in DisplayID 2 extensions); the fork submodule updated. The submodule itself is older (since v2.1, doitsujin's fork since 2.6.1, `79d7b372`) | `adcd4e95`, `7d49212e` |
| Features | mixed sample count extensions | `0cbcd0fd` |
| Descriptors | heap disabled on the AMD Windows driver (#5837) | [doc] |
| ARM64 | ARM64X cross file, packaging and CI; hot-patch round 2; ARM64EC architecture detection and NEON helpers from an outside contributor | `7dd5edc1`, `1015c599`, `0f5c295c`, `1f1dfc65`, `c6f453f7`, `7abe35f7`, `3d584633` |
| WSI | xlib removed, xcb and Wayland split | `aabbf004` |
| Options | `ignoreExplicitFlush`, `adapterGroups`, `enableNvLowLatency2`, `enablePresentTiming`, `zeroShaderScratchMemory` | `6fd968e9`, `13f2afc3`, `a7e278a6`, `1e299d06`, `eae53c4a` |

## 4. The architecture story, and what to unlearn

Each row: what older knowledge says, what is true at the pin, where the new mechanism is described.

| Area | Older DXVK (2.4.1 and before) | At the pin | Turned at | Read |
|---|---|---|---|---|
| Shader translation | `src/dxbc/` and `src/dxso/` emitted SPIR-V directly | dxbc-spirv lowers DXBC and SM1–3 to an IR, runs passes, then emits SPIR-V; `src/dxbc/` and `src/dxso/` are gone | v3.0 | [05](05-dxbc-spirv-compiler.md) |
| Disk caches | `.dxvk-cache` state cache, replaying pipeline state | no state cache (2.7); an IR shader cache (3.0) | v2.7, v3.0 | [04, section 4](04-pipelines-and-shaders.md#4-the-shader-cache-dxvk_shader_cachecpp) |
| Pipelines | GPL where supported, the state cache as fallback | GPL where supported, no disk fallback; pipeline_library optional (`3a57d414`) | v2.7, v3.0 | [04, section 7](04-pipelines-and-shaders.md#7-when-a-draw-stalls) |
| Descriptors | descriptor sets with update templates | three binding models: Legacy, descriptor buffer, descriptor heap; a worker thread; templates off by default | v2.7, v3.0 | [04, section 5](04-pipelines-and-shaders.md#5-pipeline-layouts-and-the-binding-model-dxvk_pipelayout), [03, section 11](03-memory-and-resources.md#11-descriptors-the-resource-side) |
| Memory | chunk allocator, no defragmentation | page allocator, defragmentation, budgets, eviction, cached memory on tilers | v2.5, v2.7, v3.0, v3.2 | [03, section 3](03-memory-and-resources.md#3-the-allocator) |
| D3D9 fixed function | a generated shader per state | ubershaders by default | v3.0 | [07, section 5](07-d3d9-and-d3d8.md#5-fixed-function-at-the-pin) |
| D3D9 mapping | `d3d9_mem` for 32-bit address space | `MemoryFilePool` (`d117019f`) | v3.0.1 | [07, section 8](07-d3d9-and-d3d8.md#8-textures-surfaces-and-locking) |
| D3D8 | batching of selected draws | dropped after 3.2 (`2fd91e36`) | after v3.2 | [07, section 12](07-d3d9-and-d3d8.md#12-direct3d-8-on-top-of-d3d9) |
| Tilers | nothing | tiler mode: secondaries, deferred load and store ops, trimmed render area, kept barriers, fewer flushes, cached memory | v2.6 to v3.1 | [09, section 8](09-vulkan-requirements-and-drivers.md#8-tile-based-gpus-every-place-the-core-adapts) |
| Frame limits | `DXVK_FRAME_RATE`, `dxgi.maxFrameRate` and `d3d9.maxFrameRate` through `util_fps_limiter` | `dxvk.maxFrameRate`, falling back to `dxgi.maxFrameRate` or `d3d9.maxFrameRate` (`src/dxgi/dxgi_options.cpp`, `src/d3d9/d3d9_options.cpp`), paced in the presenter; `DXVK_FRAME_RATE` read nowhere | v3.0, v3.2 | [08, section 8](08-presentation-and-frame-pacing.md#8-frame-rate-limits-at-the-pin) |
| Latency | none | Reflex and a built-in latency tracker with `dxvk.latencySleep` (2.6, `552470de`, `0e9efa51`), the built-in tracker removed and re-added within the 3.0 range (`3902edbe`, `43178ea8`), only Reflex again (3.2) | v2.6, v3.0, v3.2 | [08, section 10](08-presentation-and-frame-pacing.md#10-latency-reflex-only) |
| Requirements | Vulkan 1.3 (`apiVersion` 1.3.0 in `dxvk_instance.cpp`), robustness2, swapchain; depth clip and maintenance5 optional | Vulkan 1.3 (`DxvkVulkanApiVersion`) plus maintenance5 and 6 and a long feature list | v2.7, v3.0 | [09, section 4](09-vulkan-requirements-and-drivers.md#4-hard-requirements-at-the-pin) |
| Debugging | `DXVK_DEBUG=validation` and markers | plus hang checkpoints (3.0.2) and frame capture (3.1) | v3.0.2, v3.1 | [10, section 9](10-config-debugging-testing.md#9-debug-modes-and-tools) |

Why so much at once [log, inferred from the commit messages]: the state-cache removal says it was no longer needed because nearly every driver supports GPL, and that it had not been a maintenance burden only because "we haven't touched pipeline states in a very long time, but that is about to change" (`57d5a1e4`). The descriptor rework, the compiler replacement and the IR cache followed in that order. A commit-message reading: the old structures were removed first so that the new ones did not have to keep them working.

## 5. After 3.2, up to the pin

All 16 commits from v3.2 to `736e80bedeb4`, read with `git show` [log]:

| Hash | Date | Author | What | Kind |
|---|---|---|---|---|
| `85ff3014` | 28 Nov | Philip Rebohle | libdisplay-info fork submodule points to the `dxvk` branch | build |
| `5621b786`, `39c40ec7`, `3ae9055e` | 28–29 Nov | Philip Rebohle | dxbc-spirv updates | compiler |
| `6ff50c08` | 29 Nov | cyy | Clang 23 and C++20/26 compatibility | build |
| `b381f708` | 30 Nov | cyy | string-literal pointer arithmetic in a SWVP debug name | fix |
| `ddda14fc` | 30 Nov | Philip Rebohle | `ScopedDeviceGuard` move constructor exchanged its own member, not `other`'s | fix |
| `3334d185` | 30 Nov | Philip Rebohle | `align()`, `alignDown()`: the mask is built in the result type | fix |
| `94c9033e` | 30 Nov | Philip Rebohle | the secondary-buffer render flag no longer overwrites the other flags | tiler fix |
| `08e97350`, `a541938e` | 30 Nov | Philip Rebohle | D3D9 light enables become a plain array; `bitvector` deleted | cleanup |
| `c5a1e635` | 30 Nov | Robin Kertels | D3D9 `StretchRect` rejects more invalid calls | D3D9 |
| `2fd91e36` | 30 Nov | WinterSnowfall | D3D8 selective draw batching dropped | D3D8 |
| `626ca91f` | 1 Dec | Philip Rebohle | `AGENTS.md` added; the subject says it is meant to stop unwanted language-model contributions | policy |
| `6c737a0c` | 1 Dec | WinterSnowfall | warn once about invalid gamma ramps | log |
| `736e80be` | 2 Dec | Philip Rebohle | queue threads start after the members they use are initialised; fixes #6092 | race fix |

What is evidently in progress at the pin:

- **dxbc-spirv optimisation.** Three submodule bumps in two days. In its own repository, October and November 2026 are a run of IR passes: integer range comparisons, re-rolling indexed buffer loads, boolean select patterns, compile-time evaluation, LDS and scratch clean-up [log: dxbc-spirv `git log --since=2026-10-01`]. Expect shader output to change from build to build; see [05, In flux](05-dxbc-spirv-compiler.md#in-flux-at-the-pin).
- **Clean-up after 3.2.** `bitvector` removal, alignment and move-constructor fixes: the kind of tidy-up that follows a release.
- **AI policy.** `AGENTS.md` came the day before the pin. It is the project's rule for AI work, summarised in [00-ai-rules.md](../00-ai-rules.md#dxvk), and the reason the checklists in [12](12-recipes-and-pitfalls.md) say what they say.
- **Thread start-up order.** `736e80be` was reported from a stress test with a suggested fix (#6092 [web], github.com/doitsujin/dxvk/issues/6092, read 3 Dec 2026, closed by the fix).

## 6. Open pull requests and issues [web]

Read on github.com/doitsujin/dxvk/pulls and /issues on 3 Dec 2026. State is as of that day.

**Pull requests (8 open):**

| PR | Title (short) | Opened | State | Why it matters |
|---|---|---|---|---|
| #5972 | D3D9: sync data to imported pointer | 11 Oct 2026 | open, marked ready 2 Dec | D3D9 shared resources |
| #5962 | [native] macOS build | 9 Oct 2026 | open | native builds |
| #5929 | Nuke descriptor buffer path | 25 Sep 2026 | draft, by the maintainer; its commit is "[dxvk] Remove descriptor buffer binding model" | the 3.0 notes called the descriptor buffer deprecated; this removes it |
| #5862 | d3d11: guard destroyed view | 25 Aug 2026 | open | lifetime |
| #5828 | NVAPI multiview | 5 Aug 2026 | open | |
| #5824 | macOS native build | 2 Aug 2026 | open | |
| #4402 | clang-cl | 25 Oct 2024 | open | build |
| #3365 | None WSI | 19 Apr 2023 | open | |

**Issues:** 250 open on 3 Dec 2026. Those that show direction or touch the phone's path:

| Issue | Title (short) | State on 3 Dec | Note |
|---|---|---|---|
| #6092 | queue threads started before members were initialised | closed (fixed by `736e80be`) | found by stress testing |
| #6072 | alternative to `dxvk.latencySleep` | open (26 Nov) | users missing the removed latency tracker |
| #6071 | Dishonored regression after 2.6.2 | open | |
| #6068 | GTA IV stutters on pause | open (25 Nov) | |
| #6067 | GPU hang with descriptor heap on NVIDIA | open (24 Nov) | heap default is young |
| #6023 | Hedgehog Engine 2 black characters | open | |
| #6022 | Sonic, Hedgehog Engine 2 games on Turnip: UNORM8 halfway rounding | closed 3 Nov | the reporter's workaround subtracts 1/127500, as DXMT does |
| #6077 | AC Syndicate missing terrain, Adreno 7xx via Winlator | closed 27 Nov | |
| #5899 | tiler rendering broken on Qualcomm 842.xx driver (Adreno 840; The Witcher 3 and GTA V freeze; tiler mode off avoids it) | closed 14 Sep 2026 | the proprietary driver and tiler mode |
| #4975 | Winlator Glibc after 2.6.1 | not recorded | Android wrappers |

A search for "turnip" in the issue tracker gave 44 results that day [web]. Android reports are accepted and sometimes fixed, but the 2.6 notes still say DXVK does not officially support Android [doc].

## 7. Who works on what

Counts are commits since 1 Jan 2026, no merges, from `git log --since=2026-01-01 --format='%an'` [log]. `--since` filters on the committer date, so 20 of the 901 were authored in 2025. Use them to know whose commits to study in an area, nothing more.

| Area | Main authors (commits in 2026) |
|---|---|
| Whole tree (901 commits, 51 authors) | Philip Rebohle 688, Robin Kertels 82, WinterSnowfall 40, Blisto91 14, Zhiyi Zhang 6 |
| `src/dxvk/` (core) | Philip Rebohle 393, Robin Kertels 17, Danylo Piliaiev 3, cyy 3 |
| `src/d3d11/` | Philip Rebohle 52, Zhiyi Zhang 4, Paul Gofman 2 |
| `src/dxgi/` | Philip Rebohle 21, Zhiyi Zhang 2, Ryan Houdek 2 |
| `src/d3d9/` | Philip Rebohle 159, Robin Kertels 57, WinterSnowfall 24, IJsbrand Slob 4 |
| `src/d3d8/` | WinterSnowfall 16, Philip Rebohle 3 |
| `src/util/config/` (profiles) | WinterSnowfall 9, Blisto91 8, Philip Rebohle 5, Robin Kertels 4 |
| Build and CI (`meson.build`, `.github/`, submodules) | Philip Rebohle 81, Blisto91 6 |
| ARM64EC and ARM64X | Jacek Caban (hot-patch attribute), Arkadiusz Hiler (ARM64X), Ryan Houdek (swap-chain hot-patch), Paul Gofman, an outside contributor (`7abe35f7`, `3d584633`) |
| dxbc-spirv (its own repository) | Philip Rebohle 210, Robin Kertels 124, Danylo Piliaiev 2 |

Danylo Piliaiev's 2026 DXVK commits are bug fixes in pipeline-state comparison and queue lookup (`0cfe0898`, `2097f566`, `c42bd323`). In dxbc-spirv he fixed a boolean-operand rewrite and the `OutputVertices` execution mode [log]. That the author works on Turnip is [lead]: the commits do not say so.

## 8. The shader compiler's own history

dxbc-spirv started on 29 Jun 2025 and has 813 commits dated 2025 and 291 dated 2026 [log: dxbc-spirv checkout]. DXVK pins it as a submodule; the pin's submodule is the head of that checkout (29 Nov 2026). Everything about its passes and tests is in [05](05-dxbc-spirv-compiler.md). Two points for this file:

- A DXVK commit that says "[meta] Update dxbc-spirv" can change any shader. Bisecting a shader regression across such a commit means bisecting inside dxbc-spirv next.
- dxbc-spirv hashes belong to its own repository. Do not look for them in DXVK's log.

## 9. Watch list for the phone's path

The phone runs DXVK inside GameNative's Wine (ARM64EC Proton with FEX) on Turnip or Qualcomm's driver, on an Adreno 830 [F7: `research/STATE.md`, `kit/wine/README.md`]. What to watch, with the commits that already landed:

| Topic | At the pin | Watch for | Evidence |
|---|---|---|---|
| ARM64X packages | built by CI from 3.2; ARM64EC source support since v2.3.1 (`0776d764`) | GameNative's choice of x86-64 or ARM64X DXVK; report 04 cites an ARM64EC DXVK about 4% slower [other: Thor, in `research/fps/04-gta-v-in-gamenative.md`] | `7dd5edc1`, `0f5c295c`; [01](01-tree-build-contributing.md#arm64x-for-arm64ec-wine) |
| Hot-patching on ARM64EC | `hybrid_patchable` marks on entry points and the swap-chain dispatcher | games or overlays that hook `Present` | `8c4fd272`, `c6f453f7` |
| Tiler mode | on for Turnip, Qualcomm's driver and the other tiler drivers in `dxvk_device.cpp`; `dxvk.tilerMode` overrides | further tiler commits; #5899 shows a proprietary driver version that broke under it | [09, section 8](09-vulkan-requirements-and-drivers.md#8-tile-based-gpus-every-place-the-core-adapts) |
| Copies inside a pass | drawn with input attachments, which "Needs maintenance10 to not regress performance" | maintenance10 in Turnip (absent at the Mesa pin, per [09, section 10](09-vulkan-requirements-and-drivers.md#10-the-owners-phone)) | `ec9111c0` |
| Qualcomm's driver | multi_draw off; constant arrays lowered; present-time calibration not trusted (the trusted list in `dxvk_presenter.cpp` is Intel's Mesa driver, RADV, llvmpipe, Turnip, NVK and NVIDIA's driver) | | `9c395fd6`, `5264dcaa`, `ca53d543` |
| Turnip | treated like the other Mesa drivers for constant arrays and timing; tiler | #6022's rounding issue | `5264dcaa`, `ca53d543` |
| UMA reporting | DXGI reports a non-local heap with the VRAM budget on unified-memory devices | games that size pools from it | `02e2028c` |
| Descriptor model | upstream Turnip has descriptor buffer but no heap, so the Legacy model ([09, section 10](09-vulkan-requirements-and-drivers.md#10-the-owners-phone)) | #5929 removes only the descriptor buffer path, so Turnip stays on Legacy [inferred]; if Legacy were ever removed, Turnip would need `VK_EXT_descriptor_heap` [inferred] | |
| Requirements | maintenance5 and 6 among many | a Turnip build or wrapper that hides them fails device creation ([01, section 7](../01-stack-on-the-fold7.md#7-what-dxvk-at-the-pin-needs-from-the-driver)) | `9ca8f647` |
| Android support | not official | | 2.6 notes [doc]; `57d5a1e4` |

## 10. Reading this folder for an older DXVK

GameNative's default DXVK for the owner's GTA V Legacy container is "2.4.1-gplasync with async shader compiling" [F7: `kit/manifests/gtav-legacy.json`], and the app offers newer versions. Every other file in this folder describes the pin. This section says what does not hold for v2.4.1 (tag `0cf05780`, 26 Sep 2024).

**Size of the gap** [log: `git diff --stat v2.4.1..HEAD -- src/` and `git log --no-merges v2.4.1..HEAD -- <dir> | wc -l`]:

| Directory | Files changed | Lines | Commits |
|---|---|---|---|
| `src/dxvk/` | 199 | +52,018 / −21,873 | 1,367 |
| `src/d3d9/` | 87 | +13,793 / −9,242 | 616 |
| `src/d3d11/` | 75 | +8,649 / −3,929 | 336 |
| `src/util/` | 43 | +3,986 / −1,289 | 242 |
| `src/d3d8/` | 36 | +2,824 / −2,897 | 103 |
| `src/dxgi/` | 18 | +878 / −392 | 56 |
| `src/wsi/` | 25 | +1,639 / −92 | 16 |
| `src/vulkan/` | 5 | +262 / −21 | 25 |
| `src/dxbc/`, `src/dxso/`, `src/spirv/` | 69 | +15 / −25,948 (`src/dxbc/` and `src/dxso/` deleted; five `src/spirv/` files, the code buffer, remain) | 92 (104 summed per directory) |
| `src/d3d10/` | 0 | 0 | 0 |

### Per area

| Area (file here) | In v2.4.1 | What in that file does not apply |
|---|---|---|
| Tree and build ([01](01-tree-build-contributing.md)) | ARM64EC buildable (`0776d764`, v2.3.1); no ARM64X package, no hot-patch marks | the ARM64X package (3.2), `util_hotpatch.h` (3.1), the dxbc-spirv submodule (3.0). The libdisplay-info submodule was already there (since v2.1; doitsujin's fork since 2.6.1, `79d7b372`) |
| Device, context, CS thread ([02](02-device-context-and-cs-thread.md)) | the CS thread existed (`dxvk_cs.cpp` is in both trees); old lifetime tracker (`dxvk_lifetime.cpp`) | `DxvkTrackingRef` (2.5), the capability class (2.7), the descriptor worker thread (2.7), the GPU cost heuristic (3.0), secondary command buffers (2.6), deferred queue-thread start (after 3.2) |
| Memory ([03](03-memory-and-resources.md)) | `dxvk_memory.cpp` chunk allocator; no `dxvk_allocator.cpp` | page allocator and defragmentation (2.5), budgets and `dxvk.maxMemoryBudget` (2.7), cached memory on tilers (3.0), eviction rework (3.2) |
| Pipelines and shaders ([04](04-pipelines-and-shaders.md)) | GPL plus the state cache (`dxvk_state_cache.cpp`, `DXVK_STATE_CACHE`, `DXVK_STATE_CACHE_PATH`) | no state cache (2.7); the IR shader cache and `DXVK_SHADER_CACHE`, `DXVK_SHADER_CACHE_PATH` (3.0); the three binding models (2.7, 3.0) |
| Shader compiler ([05](05-dxbc-spirv-compiler.md)) | `src/dxbc/` and `src/dxso/`, direct DXBC and SM1–3 to SPIR-V | all of file 05 (3.0) |
| D3D11 and DXGI ([06](06-d3d11-and-dxgi.md)) | context, deferred contexts and mapping as before; GTA V's profile already set `d3d11.cachedDynamicResources = vi` (`977669c6`, 2023) | tiler flush heuristics (2.6, 2.7, 3.0), Reflex (2.6, rewritten 3.2), incremental present (3.1), the fake non-local heap on UMA (3.2) |
| D3D9 and D3D8 ([07](07-d3d9-and-d3d8.md)) | DXSO, generated fixed-function shaders, `d3d9_mem`, D3D8 batching | ubershaders (3.0), dxbc-spirv (3.0), `MemoryFilePool` (3.0.1); D3D8 batching still present in 2.4.1 |
| Presentation ([08](08-presentation-and-frame-pacing.md)) | interval 2 presented each frame twice; `util_fps_limiter` with `DXVK_FRAME_RATE` and `dxgi.maxFrameRate`/`d3d9.maxFrameRate` | one present per frame (2.5), swap-chain rework (2.6), present timing (3.2), the 3.2 limiter. File 08's section 13 already covers VSync Half on 2.4.1 |
| Requirements and drivers ([09](09-vulkan-requirements-and-drivers.md)) | requirements chosen per feature level; maintenance5 optional; **no tiler code at all** (no match for tiler in `dxvk_device.cpp` at v2.4.1) | every row of 09's section 8; the Qualcomm multi_draw workaround (2.6); the capability class (2.7). 09's section 4 has a paragraph on 2.4.1 |
| Config, logs, debugging ([10](10-config-debugging-testing.md)) | the same parser and precedence; 90 option keys read by the code (92 names with the HUD's `scale` and `opacity`) | the option tables below; `DXVK_FILTER_DEVICE_UUID` (2.7), `DXVK_CAPTURE_FRAMES` (3.1), `DXVK_DEBUG=hang` (3.0.2), `MESA_VK_TRACE` (3.0) |

**Environment variables** [src: `getEnvVar` calls at v2.4.1 and at the pin]. Read by 2.4.1 and not at the pin: `DXVK_FRAME_RATE`, `DXVK_STATE_CACHE`, `DXVK_STATE_CACHE_PATH`. Read at the pin and not by 2.4.1: `DXVK_CAPTURE_FRAMES`, `DXVK_FILTER_DEVICE_UUID`, `DXVK_SHADER_CACHE`, `DXVK_SHADER_CACHE_PATH`, `ENABLE_GAMESCOPE_WSI`, `ENABLE_VULKAN_RENDERDOC_CAPTURE`, `MESA_VK_TRACE`, and `HOME`, `LOCALAPPDATA`, `XDG_CACHE_HOME` (for the cache path).

**Options added since v2.4.1**, by release (key only where the prefix is obvious) [log: `git log -S` per key]:

| Release | Added | Commits |
|---|---|---|
| 2.5 | `dxvk.enableMemoryDefrag`, `dxvk.zeroMappedMemory` | `ec625514`, `ed835349` |
| 2.5.1 | `dxgi.enableUe4Workarounds` | `482e758a` |
| 2.5.3 | `dxvk.allowFse` | `efb9d444` |
| 2.6 | `dxvk.tilerMode`, `forceComputeUavBarriers`, `relaxedGraphicsBarriers`, `shadowPerspectiveDivide`, `extraFrontbuffer`, `enableDummyCompositionSwapchain` | `821386ae`, `6b5d595b`, `d37a1384`, `0aebedae`, `fe10e443`, `76f9bec7` |
| 2.7 | `disableDirectImageMapping`, `forceRefreshRate`, `d3d9.hide*Gpu`, `dxvk.enableDescriptorBuffer`, `dxvk.maxMemoryBudget` | `4b4bbc5f`, `dedeee19`, `d121ec5d`, `2e70f2f9`, `6a785068` |
| 2.7.1 | `d3d9.allowDiscard`, `dxgi.modeCountCompatibility` | `5bf84f39`, `61eec753` |
| 3.0 | `forceComputeLdsBarriers`, `d3d8.textureUAFGuard`, `cachedWriteOnlyBuffers`, `forceDrawTimeBufferUpload`, `supportCubeDepthFormats`, `d3d9.useFP16`, `dxvk.enableDescriptorHeap`, `enableImplicitResolves`, `dxvk.enableUnifiedImageLayouts`, `lowerSinCos`, `dxvk.maxFrameRate` | `54746cea`, `f1fa1a53`, `ae26b84d`, `817081a9`, `48d852b0`, `061202cf`, `287fbbfa`, `7bf18e6e`, `7ffd67af`, `0b614ff9`, `3db36db2` |
| 3.0.2 | `ignoreDefaultBufferLockRange`, `dxvk.enableDescriptorUpdateTemplates`, `dxvk.enableNvRawAccessChains` | `00023717`, `a137f784`, `5098f1d0` |
| 3.1 | `dxvk.enableNvCudaInterop` | `9cd6755b` |
| 3.1.1 | `d3d8.forceLegacyBuffers` | `c833ea7e` |
| 3.2 | `d3d11.ignoreExplicitFlush`, `adapterGroups`, `dxvk.enableNvLowLatency2`, `dxvk.enablePresentTiming`, `dxvk.zeroShaderScratchMemory` | `6fd968e9`, `13f2afc3`, `a7e278a6`, `1e299d06`, `eae53c4a` |

Both tables compare v2.4.1 with the pin. Options that came and went in between are in neither: `dxvk.latencySleep` and `dxvk.latencyTolerance` (2.6 to 3.2, `552470de`, `a248e216`), `dxvk.disableNvLowLatency2` (2.6, renamed in 3.2 by `a7e278a6`), `d3d11.sincosEmulation` and `d3d9.sincosEmulation` (in 2.7 and 2.7.1 only), and four switches that lived only between releases inside the 3.0 cycle: `d3d11.useDxbcSpirv`, `d3d9.useDxbcSpirv`, `d3d9.ffUbershaderVS`, `d3d9.ffUbershaderFS` [log: `git log -S` per key; `git grep` at each tag].

**Options removed since v2.4.1** (a 2.4.1 `dxvk.conf` that sets them is silently ignored by a newer DXVK, and the reverse) [log]:

| Release | Removed | Commits |
|---|---|---|
| 2.5 | `maxDynamicImageBufferSize`, `maxImplicitDiscardSize` | `bdf4cb76`, `d4f25c81` |
| 2.5.2 | `d3d9.enableDialogMode` | `d7bd3cd5` |
| 2.6 | `dcSingleUseMode`, `ignoreGraphicsBarriers`, `d3d9.numBackBuffers`, `dxgi.numBackBuffers` | `e3f047a9`, `d37a1384`, `0f9245ff` |
| 2.7 | `d3d11.zeroInitWorkgroupMemory`, `forceSwapchainMSAA`, `supportD16Lockable`, `supportVCache`, `dxvk.enableStateCache` | `7570fd1a`, `e668e335`, `d121ec5d`, `1b2923ce` |
| 3.0 | `floatControls`, `d3d11.invariantPosition`, `forceVolatileTgsmAccess` (renamed), `cachedDynamicBuffers`, `d3d9.invariantPosition`, `strictConstantCopies`, `strictPow` | `34a37f3c`, `54746cea`, `ae26b84d`, `0b600963` |
| 3.1.1 | `d3d8.forceLegacyDiscard` | `c833ea7e` |
| after 3.2 | `d3d8.batching` | `2fd91e36` |

### Two settings the owner's notes use, read against 2.4.1

- **Memory.** Report 04 sets `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048` [F7: `research/fps/04-gta-v-in-gamenative.md`]. In 2.4.1 and at the pin, `dxgi.maxDeviceMemory` only lowers the memory size DXGI reports to the game (`DxgiAdapter` in `src/dxgi/dxgi_adapter.cpp`, "Some games are silly and need their memory limited"). It caps nothing in DXVK's allocator. The allocator's own cap, `dxvk.maxMemoryBudget`, came in 2.7 (`6a785068`), works only with `VK_EXT_memory_budget` (`DxvkMemoryAllocator::updateMemoryHeapBudgets()`), and `dxvk.conf` calls it "*only* intended to be a debug option". So on 2.4.1 the setting helps only if GTA V sizes its streaming from the reported number [inferred].
- **Frame rate.** `DXVK_FRAME_RATE` cannot cap the game in GameNative 1.4.1: no screen sets its frame-rate key, and GameNative removes the variable before launch, a typed value included [doc: `research/gamenative/04-features-and-settings.md`, "DXVK's log"; `research/adreno-830/README.md`, section 4.2] (report 04's "DX Wrapper" row, which said the field sets it, is older). 2.4.1 reads the variable; 3.0 and later do not (`dae35be7`). The cap is GameNative's FPS limiter; `DXVK_CONFIG=dxgi.maxFrameRate=30` is the fallback on every version ([chain link 14](../../chain/14-dxvk.md), C14.5).

### The gplasync fork [web]

From the README of gitlab.com/Ph42oN/dxvk-gplasync, read 3 Dec 2026:

- It is Sporif's dxvk-async patch updated for newer DXVK and graphics pipeline libraries, stated "Compatible with dxvk 2.1 and above".
- Async compiling lets frames draw before their shaders finish compiling. It is enabled with `DXVK_ASYNC=1` or `dxvk.enableAsync = true`.
- Its own state-cache option (`dxvk.gplAsyncCache`, `DXVK_GPLASYNCCACHE`) was removed in its v2.7-1. Upstream had removed its own state cache in 2.7 (`57d5a1e4`).
- It adds a global `dxvk.conf` lookup (`~/.config/dxvk.conf`, `%APPDATA%/dxvk.conf`) that upstream does not have: upstream reads only `DXVK_CONFIG_FILE` or `dxvk.conf` in the working directory, then `DXVK_CONFIG` (`Config::getUserConfig()`, [10, section 3](10-config-debugging-testing.md#3-where-options-come-from-and-who-wins)).
- It warns about anti-cheat, and that defragmentation may glitch with async.

Not known [lead]:
- whether GameNative's "2.4.1-gplasync" is built from this repository;
- whether it sets `DXVK_ASYNC=1`;
- whether it carries other patches, such as its own tiler or Android changes.

GameNative's build scripts or the package's DLL version strings would answer it. Until then, read 2.4.1-gplasync as v2.4.1 (which still has upstream's state cache) plus async pipeline compiling and, per the current README, the `dxvk.gplAsyncCache` option and the global `dxvk.conf` lookup; whether the 2.4.1-era fork already had the global lookup is not known [lead].

## Invariants

- **I1. A hash means a release only through `git describe --contains`.** The author date says when it was written, not when it shipped (`287fbbfa` written June 2025, first in v3.0). Broken: a reader assumes a feature was in an earlier build.
- **I2. Removed options and variables fail silently.** `Config::getOption()` reads only the keys the code asks for, and a key nobody asks for is never reported ([10, section 3](10-config-debugging-testing.md#3-where-options-come-from-and-who-wins)). Broken: a 2.4.1 setting such as `dxvk.enableStateCache` or `DXVK_FRAME_RATE` does nothing on 3.x, with no message.
- **I3. Tiler behaviour depends on the driver ID and the version.** It needs 2.6 or later and a driver in the list in `DxvkDevice` (`dxvk_device.cpp`), or `dxvk.tilerMode = True`. Broken: tiler advice from 09 applied to 2.4.1.
- **I4. dxbc-spirv changes enter DXVK only through submodule bumps.** Broken: a shader regression bisected in DXVK lands on "[meta] Update dxbc-spirv" and stops there.

## Pitfalls

- **P1. Trusting a pre-3.0 guide.** State-cache files, `DXVK_FRAME_RATE`, anything about the DXBC or DXSO compiler's code: all gone at the pin. `DXVK_ASYNC` is a fork's variable, not upstream's. Check the tables in section 10 first.
- **P2. Reading the 3.0 tag date as the date of its features.** v3.0 holds commits written mostly from July 2025 onward, and some earlier (`287fbbfa`, June 2025). `git log v2.7..v3.0` is 898 commits.
- **P3. v2.6.2 is off the main line.** `git log v2.6.2..v2.7` is not "what 2.7 added after 2.6.2": the backports in 2.6.2 appear again in 2.7 under other hashes [log: v2.6.2 is not an ancestor of v2.7].
- **P4. Treating `dxgi.maxDeviceMemory` as a memory cap.** It is a reported number (section 10).
- **P5. Assuming the gplasync fork equals upstream 2.4.1.** It adds async compiling and a global config file. Any statement about its build for GameNative is [lead].
- **P6. Assuming the owner's phone runs ARM64X DXVK.** The package exists upstream only from 3.2; GameNative's choice is not read.
- **P7. Copying an upstream issue's workaround as a fix.** #6022's subtract-1/127500 workaround came from another translation layer. The issue is closed; check how it was closed before copying anything.

## How to check

- Which release introduced X: `git log -S'X' --reverse --format=%h -- src | head -1`, then `git describe --contains <hash>`.
- Whether 2.4.1 had a file: `git ls-tree -r --name-only v2.4.1 -- src/dxvk | grep <name>`.
- Whether 2.4.1 read an option: `git grep -n '"dxvk.tilerMode"' v2.4.1 -- src` (no output: it did not).
- The owner's running DXVK version: the first lines of a DXVK log name it ([10, section 8](10-config-debugging-testing.md#8-logs)).
- Re-read section 6 on the web before relying on a PR or issue state: it is a snapshot of 3 Dec 2026.

## In flux at the pin

- dxbc-spirv optimisation passes (section 5).
- Descriptor buffer removal (#5929, draft) and the heap allow-list ([09, In flux](09-vulkan-requirements-and-drivers.md#in-flux-at-the-pin)).
- Present timing and Reflex, rewritten in 3.2 ([08, In flux](08-presentation-and-frame-pacing.md#in-flux-at-the-pin)).
- ARM64EC and ARM64X ([01, In flux](01-tree-build-contributing.md#in-flux-at-the-pin)).
- Memory eviction ([03, In flux](03-memory-and-resources.md#in-flux-at-the-pin)).
- The tiler local-read flag fix `94c9033e` is in no release yet.
- `AGENTS.md`, one day old at the pin.

## Terms

- **Pin:** `736e80bedeb4`, the tree this folder was written from.
- **Tiler mode:** DXVK's `preferRenderPassOps` hint and everything it switches.
- **IR shader cache:** the 3.0 disk cache of dxbc-spirv IR, which replaced the state cache.
- **gplasync:** a third-party DXVK fork with asynchronous pipeline compiling.
- **ARM64X:** a PE file holding ARM64 and ARM64EC code.
- **Main line:** the history of the default branch; a release tagged on a branch (v2.6.2) is off it.

## Not covered

- Release notes before 2.5 and the full text of each note: read only for the points tabled here.
- Pull requests and issues beyond the first page of each list: the state of anything not named is unknown.
- GameNative's DXVK builds, their patches and which DXVK the app ships by default today [lead].
- The gplasync fork's source: only its README was read.
- Commits between releases that touch only tests, CI or profiles, beyond the counts.
- Whether the Adreno 830's Qualcomm driver version scheme matches #5899's "842.xx" [lead].

<!-- anchors-ignore: dxvk_state_cache.cpp dxvk_lifetime.cpp d3d9_mem util_fps_limiter DXVK_STATE_CACHE DXVK_STATE_CACHE_PATH DXVK_FRAME_RATE src/dxbc/ src/dxso/ src/spirv/ dxvk.enableStateCache maxDynamicImageBufferSize maxImplicitDiscardSize d3d9.enableDialogMode dcSingleUseMode ignoreGraphicsBarriers d3d9.numBackBuffers dxgi.numBackBuffers d3d11.zeroInitWorkgroupMemory forceSwapchainMSAA supportD16Lockable supportVCache floatControls d3d11.invariantPosition forceVolatileTgsmAccess cachedDynamicBuffers d3d9.invariantPosition strictConstantCopies strictPow d3d8.forceLegacyDiscard d3d8.batching DXVK_ASYNC dxvk.enableAsync enableAsync APPDATA zeroInitWorkgroupMemory enableStateCache numBackBuffers dxvk.gplAsyncCache DXVK_GPLASYNCCACHE dxvk.latencySleep | removed before the pin (from git history), or names from the gplasync fork's README and an issue title -->
<!-- anchors-ignore: d3d9.hide*Gpu .dxvk-cache | a family of options written with a wildcard, and the state cache's old file extension -->
<!-- anchors-ignore: dxvk.latencyTolerance latencyTolerance dxvk.disableNvLowLatency2 disableNvLowLatency2 d3d11.sincosEmulation d3d9.sincosEmulation sincosEmulation d3d11.useDxbcSpirv d3d9.useDxbcSpirv useDxbcSpirv d3d9.ffUbershaderVS d3d9.ffUbershaderFS ffUbershaderVS ffUbershaderFS | options that came and went between v2.4.1 and the pin (git history) -->

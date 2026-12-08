# Upstream DXVK: claims ledger

> The decisive claims behind chapters 01–22, with label, source (numbers from [sources.md](sources.md)) and how each was checked. Compiled on 2 December 2026.

**How this was checked.** No second, independent agent re-checked these claims. Instead each "primary" claim was read in the code or history itself (S1, S2), usually by `grep` at `736e80b` plus `git log -S`/`git tag --contains` for dates and releases; every commit hash cited in the chapters was resolved against the clones. Two errors found this way in earlier drafts were fixed before commit (see "Corrections made while writing"). *Corrected 3 Dec 2026 ("Corrections made while writing", below):* that table lists four: three found in the code or its history (chapters 12, 13 and 03) and one on the projects' own pages (chapter 19).

## History and project

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| H-01 | First commit 10 Oct 2017 by Philip Rebohle; 8,522 commits (8,480 without merges); Rebohle 6,121 (72%); 232 authors | [doc] | S1 | primary: `git log`, `git shortlog -sn --no-merges` |
| H-02 | Licence is zlib/libpng | [doc] | S1 | primary: `LICENSE` |
| H-03 | D3D10 arrived in 0.70 (as `d3d10.dll`, `d3d10_1.dll`, `d3d10core.dll`); state cache in 0.80; D9VK in 1.5; frame limiter in 1.9; D8VK in 2.4 | [doc] | S1 | primary: first commits of `src/d3d10`, `dxvk_state_cache.cpp`, `src/d3d9`, `maxFrameRate`, `src/d3d8`, mapped to tags |
| H-04 | 2.0 requires Vulkan 1.3, adds pipeline libraries and the WSI module (DXVK Native), drops `d3d10.dll`/`d3d10_1.dll` | [doc] | S1, R1 | primary: header update, `canUseGraphicsPipelineLibrary` and `src/wsi` first commits, `c72c6ec` |
| H-05 | 2.5 moved all submission tracking to timeline semaphores (`27539fc`) and added the defragmenting allocator | [doc] | S1 | primary: commit message and `enableMemoryDefrag` first commit |
| H-06 | Tiler mode arrived in 2.6 (Feb 2025 commits) and was extended in 2.6.1, 2.7, 3.0 and 3.1 | [doc] | S1 | primary: 20 commits mapped with `git tag --contains` (chapter 20 table) |
| H-07 | 3.0 removed the legacy DXBC compiler (`fcc91dc`), DXSO (`aeb0f21`) and `DXVK_FRAME_RATE` (`dae35be`); added descriptor heaps and the shader cache | [doc] | S1 | primary |
| H-08 | Release dates are the tag dates in [data/releases.tsv](data/releases.tsv); 3.0–3.0.2 binaries carry 23 Jul 2026 upload dates | [doc] | S1, R1 | primary (tags) and release asset lists |
| H-09 | Valve's fork stops at `proton_7.0` (on 1.9.4); its `master` is 0.65+58 | [doc] | S5 | primary: `git ls-remote` + `git describe` |

## Core behaviour

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| C-01 | DXVK's API floor is Vulkan 1.3 plus a list of required features (53, chapter 03); failed adapters are logged with `Skipping:` and hidden since 2.7 | [doc] | S1 | primary: `dxvk_device_info.cpp`, `dxvk_instance.cpp` |
| C-02 | Tiler mode is on for Turnip, Qualcomm's driver, Honeykrisp, MoltenVK, panvk, Arm, v3dv, Broadcom, both Imagination drivers and KosmicKrisp; it sets `preferRenderPassOps` and `preferCachedMemory` | [doc] | S1 | primary: `dxvk_device.cpp` |
| C-03 | `VK_EXT_multi_draw` is forced off on Qualcomm's proprietary driver | [doc] | S1 | primary |
| C-04 | Descriptor heaps only on RADV, NVK, llvmpipe, ANV and NVIDIA ≥ 595.84; Turnip deliberately excluded; descriptor buffers only on RADV, NVK, llvmpipe plus conditional NVIDIA/AMD/Intel cases | [doc] | S1 | primary: `disableUnusedFeatures()` |
| C-05 | Pipeline libraries need both the extension and `graphicsPipelineLibraryIndependentInterpolationDecoration`; the log says `Graphics pipeline libraries supported/not supported` | [doc] | S1 | primary: `canUseGraphicsPipelineLibrary()`, `DxvkPipelineManager` |
| C-06 | 8 CPUs give 8 compile workers: 5 normal-capable (2 also low), 3 high-only; same formula in 2.4.1 | [doc] | S1 | primary: `startWorkers()` at `736e80b` and `v2.4.1` |
| C-07 | Budget enforcement and eviction only on discrete, non-UMA GPUs | [doc] | S1 | primary: `dxvk_memory.cpp` |
| C-08 | DXGI reports the largest device-local heap as dedicated memory, sets shared = dedicated when there is no non-local heap, subtracts 32 MiB from exact 4 GiB multiples | [doc] | S1 | primary: `dxgi_adapter.cpp`, `dxvk_adapter.cpp` |
| C-09 | Without `VK_EXT_memory_budget`, `QueryVideoMemoryInfo` reports the heap size as budget | [doc] | S1 | primary: `getMemoryHeapInfo()` |
| C-10 | Present wait is only used in FIFO modes; present timing needs VSync, `present_timing`, `present_id2`, calibrated timestamps and a supporting WSI; Turnip is a trusted calibration driver, Qualcomm's is not | [doc] | S1, R1 | primary: `runFrameThread()`, presenter code; 3.2 notes |
| C-11 | `DXVK_CONFIG` is split on `;` only; spaces, tabs and CR are whitespace, LF is not; an entry starting with a quote is dropped | [doc] | S1 | primary: `parseUserConfigLine()`, `isWhitespace()` |
| C-12 | User config (file, then `DXVK_CONFIG`) wins over built-in app profiles | [doc] | S1 | primary: `DxvkInstance` constructor, `Config::merge` |
| C-13 | DXGI passes the frame-rate limit to the presenter through `IDXGIVkSwapChain2::SetTargetFrameRate`; without that interface no limit is applied | [doc] | S1 | primary: `dxgi_swapchain.cpp` |
| C-14 | Log files are named `<exe>_<module>.log`; `DXVK_LOG_LEVEL` accepts trace/debug/info/warn/error/none, default info | [doc] | S1 | primary: `log.cpp` |
| C-15 | The IR cache file name hashes only the last path separator and the file name, not the directory the comment promises | [doc] + [inferred] | S1 | primary, with a test program built from the same code (chapter 06) |

## On the Fold 7

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| F-01 | The probe loaded a native `dxgi.dll` and reported Adreno 830, vendor 0x5143, 11,327 MB video and shared memory, 4,805 MB budget, 8 processors, `WRAPPER_VK_VERSION=1.3.284`, `MESA`/`TU_DEBUG`/`WRAPPER_*` variables | [F7] | G1 | primary: the probe file |
| F-02 | 11,327 MB is three quarters of the phone's 15,102 MB | [inferred] | G1 | arithmetic |
| F-03 | No Samsung build of Qualcomm's A830 driver lists `VK_EXT_graphics_pipeline_library` or `VK_EXT_memory_budget`; every Turnip build does; only Qualcomm 891.14 lists fragment-shader interlock; no A830 driver lists descriptor heaps or `maintenance10`; only Samsung's One UI 9 build lists present timing | [8E]; [F7-other: another owner's SM-F966U] | G6 | FauxVkDB lists via the Turnip research data file; not the owner's phone |
| F-04 | GameNative's default for an Adreno 83x is DXVK 2.4.1-gplasync with async, Turnip Gen8 V30 through the Wrapper, VKD3D 2.14.1 | [doc] | G3, G4, G6 | read in GameNative's source by earlier research |
| F-05 | GameNative's manifest offers DXVK up to 3.1.1 and gplasync up to 2.7.1-1, all from the WCP hub's standard (non-ARM64EC) packages; no 3.2 | [doc] | F8 | primary: manifest URLs |
| F-06 | F7 Wine sets `DXVK_LOG_LEVEL=warn` and `DXVK_LOG_PATH` for listed programs when unset | [doc] | G2 | primary: patch 0011 |
| F-07 | GameNative's container memory setting does not reach DXVK (quote and line breaks) | [doc] | G4, S1 | the repository's finding, consistent with C-11 |
| F-08 | An ARM64EC DXVK 2.4.1-1 was about 4% slower in GTA V on an AYN Thor (8 Gen 2) | [other] | G3 | repository notes |
| F-09 | DXVK 2.5+ being slower with Turnip is plausibly the timeline-semaphore change meeting KGSL's sync path (draft Mesa !39751) | [inferred] | S1, G6, F7 | reasoning from H-05 and a builder's note; unmeasured |
| F-10 | `MESA_VK_WSI_PRESENT_MODE` overrides the app's present mode in Mesa's WSI | [doc] | F9 | primary: Mesa docs |
| F-11 | Upstream does not support Android or mobile drivers | [doc] | S3 | primary: wiki |

## Ecosystem

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| E-01 | Proton 11.0 pins DXVK's `proton-11` branch at `4ea31ab`; the branch's merge base with master is `3731c2f` (9 Feb 2026) and its tip `05c7689` (24 Nov 2026) is 3 commits past the pin | [doc] | S4, S1 | primary: `git merge-base`, `git rev-list --count` |
| E-02 | ARM64X cross file, packaging and CI landed 17 Sep 2026 (`7dd5edc`, `1015c59`, `0f5c295`), first in the 3.2 tag | [doc] | S1 | primary |
| E-03 | gplasync dropped its state-cache option in v2.7-1 because upstream removed the state cache; no gplasync tag for 3.2 yet | [doc] | F1 | primary: tags API and README |
| E-04 | vkd3d-proton 3.0 shares DXVK's DXBC front end and kept only `VKD3D_FRAME_RATE` | [doc] | F6 | primary |
| E-05 | Sarek continues 1.10.x for Vulkan 1.1/1.2 GPUs and marks extensions optional; Proton-Sarek is discontinued | [doc] | F4 | primary |
| E-06 | D7VK proxies DirectDraw into a modified D3D9 backend, immediate mode only, and will not be upstreamed | [doc] | F5 | primary |
| E-07 | The WCP hub says DXVK 2.5+ may be slower with Turnip, without numbers | [report] | F7 | primary (the hub's own words); the claim itself is unmeasured |

## Observations about upstream (not reported anywhere; filing is the owner's call)

| ID | Observation | Label | Where |
|---|---|---|---|
| O-1 | Earth Defense Force 5's app profile sets `dxgi.tearFree`, which nothing has read since `ab00591` (31 May 2023, released in 2.3) | [doc] + [inferred] | chapter 14 |
| O-2 | The README still lists the `samplers` HUD item, removed on 13 Jun 2025 (`5afe688`, 2.7) | [doc] | chapter 13 |
| O-3 | `dxvk.conf` shows `dxvk.enablePresentTiming = False` and advises it only for VRR, while the code default is `true` | [doc] | chapter 09 |
| O-4 | The IR cache's file-name hash does not include the directory, against its comment (C-15) | [doc] + [inferred] | chapter 06 |

## Corrections made while writing

| Where | Draft said | Fixed to | How found |
|---|---|---|---|
| Chapter 12 | The D3D8 bridge interfaces are `IDxvkD3D8Bridge`/`IDxvkD3D8InterfaceBridge` | `IDxvkLegacyD3DDeviceBridge`/`IDxvkLegacyD3DInterfaceBridge` since 3.1 (`6c7162f`) | header read again |
| Chapter 13 | The `samplers` HUD item went in 2024 | 13 Jun 2025, released in 2.7 | `git log -S` |
| Chapter 03 | "Don't hard-require KHR_pipeline_library" is `5d62622` | `3a57d41` on `master` (3.0); `5d62622` is the `proton-11` cherry-pick | hash resolved against branches |
| Chapter 19 | An unverified claim about a fork lowering an async draw threshold; a 1.13.0 memory feature | Removed; Sarek's memory rework is 1.14.0 | the projects' own pages |

## Earlier repository claims this folder changes

| Claim | Where | Now |
|---|---|---|
| "-marm64x" builds of DXVK/VKD3D-Proton are unsupported, with no build recipe | [report 11](../11-claude-fact-check-of-gemini-f7rk-unified.md), D13b | Upstream DXVK has had an ARM64X recipe and CI builds since 17 Sep 2026 (E-02). VKD3D-Proton was not checked. Entered in the [corrections log](../../README.md#corrections-log). *Corrected 3 Dec 2026 (VKD3D-Proton at tag v3.1, `4522cc1`: `build-arm64x.txt`, `package-release.sh` lines 3, 29, 47–48 and 94–99, `.github/workflows/artifacts.yml` lines 3, 15 and 28, commits `c1e0926`, `d5f57ce`, `bf78375` and `7f0c30a`; the release archives `vkd3d-proton-3.1.tar.zst` and `dxvk-3.2.tar.gz`, listed and their DLL headers read; read 3 Dec 2026; chain D2.33, D2.34):* VKD3D-Proton has had the same recipe since 15–22 Sep 2026, all in tag v3.1: a cross file, `package-release.sh --build-arm64x` and a CI job with llvm-mingw 20260908. Neither project's release archive holds `arm64x/`: VKD3D-Proton 3.1 has `x86/` and `x64/`, DXVK 3.2 `x32/` and `x64/`, all plain i386 or x86-64 DLLs. ARM64X DLLs come only from a CI artifact or a self-build |
| DXVK 3.0.1 is dated 23 Jul 2026 | [FPS notes](../fps/notes/gtav-translation-stack.md), sources | Tagged 5 Jul 2026; its binaries were re-uploaded on 23 Jul |
| Open question 5: are GameNative's DXVK 3.1.1 and gplasync 2.7.1-1 ARM64EC builds? | FPS notes | The manifest points both at the hub's standard packages, so a version A/B keeps the DLL architecture (F-05) |

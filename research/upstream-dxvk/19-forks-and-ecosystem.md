# DXVK 19: forks, spin-offs and neighbouring projects

> Compiled on 2 December 2026 from upstream git history and branches, the Proton repository, `git ls-remote` of Valve's fork, the forks' own READMEs, release pages and APIs (GitHub, GitLab), the WCP hub's page and GameNative's manifest, listed in [sources.md](sources.md). Facts read on a project's own pages are **[doc]**; third-party descriptions are **[report]**.

## The short version

- **"Upstream DXVK"** is `github.com/doitsujin/dxvk`, led by Philip Rebohle, who wrote 72% of its commits. Proton takes DXVK from upstream; Valve's own `ValveSoftware/dxvk` fork has no branch newer than `proton_7.0` **[doc]**.
- **Three outside projects were merged in:** D9VK (D3D9, in 1.5), dxvk-native (2.0) and D8VK (D3D8, 2.4) **[doc]**.
- **Forks cover what upstream will not do:** asynchronous shader compilation (**dxvk-gplasync**, **DXVK-GPLALL**), GPUs below DXVK 2.x's requirements (**DXVK-Sarek**), and Direct3D 7 and older (**D7VK**, a spin-off) **[doc]**.
- **On Android, DXVK arrives through packagers:** Winlator-style WCP hubs and GameNative's own list, in standard and ARM64EC builds and as forks. Upstream supports none of it **[doc]**.

## 1. Lineage

| When | Event | Source |
|---|---|---|
| 10 Oct 2017 | First commit (`Initial commit`) by Philip Rebohle | git **[doc]** |
| Aug 2018 | Valve's Proton launches with DXVK; Valve funds the work | widely reported; Valve's fork has Proton branches from 3.7 on **[report]** |
| Sep 2018 | 0.80 adds the pipeline state cache | release notes **[doc]** |
| 25 Feb 2019 | 1.0 | tag **[doc]** |
| 16 Dec 2019 | 1.5 merges **D9VK** (Joshua Ashton) | release notes **[doc]** |
| 2 Aug 2022 | **1.10.3**, the last 1.x release and the last for Vulkan 1.1 drivers | tags, wiki **[doc]** |
| 10 Nov 2022 | 2.0: Vulkan 1.3, graphics pipeline libraries, **dxvk-native** merged | release notes **[doc]** |
| 10 Jul 2024 | 2.4 merges **D8VK** (AlpyneDreams, WinterSnowfall) | release notes **[doc]** |
| 29 Jun 2025 | dxbc-spirv started, as a separate repository | git **[doc]** |
| 25 Jun 2026 | 3.0: dxbc-spirv for every shader model, descriptor heaps | release notes **[doc]** |
| 17 Sep 2026 | ARM64X builds in CI | git **[doc]** |

**People** (`git shortlog`, merges excluded) **[doc]**: Philip Rebohle 6,121 of 8,480 commits; Joshua Ashton 706; Robin Kertels 479; WinterSnowfall 288; Blisto91 168; Georg Lehmann 88; then Paul Gofman, Rémi Bernon, pchome, Jacek Caban, Mikhail Paulyshka, Ethan Lee and others: **232 authors** in all. Since 2.7 (July 2025): Rebohle 947, Kertels 143, WinterSnowfall 93, Blisto91 29, Bernon 17. Commits per year peaked in 2018 (1,554), 2022 (1,217) and 2025 (1,223) ([data](data/commits-per-year.tsv), [authors](data/top-authors.tsv)).

## 2. Proton and Valve

- `ValveSoftware/dxvk` holds historical branches only: `proton_3.7` to `proton_7.0`, `experimental_5.13` to `experimental_7.0`, and `d9vk-release-*` **[doc]** (`git ls-remote`, 2 Dec 2026).
- Proton 10.0's `.gitmodules` points its `dxvk` submodule at upstream; Proton 11.0 pins upstream's `proton-11` branch (chapter 16) **[doc]**.
- Upstream itself keeps maintenance branches (`v2.6.x`, `v3.0.x`), Proton branches (`proton-9.0-4`, `proton-11`) and about 320 short-lived topic branches (`descriptor-heap`, `dxbc-spirv`, `tiler-copies`, `reflex-rework`, …) **[doc]**.

## 3. Asynchronous shader compilation

| Project | Base | Status | What it adds |
|---|---|---|---|
| **dxvk-async** (Sporif) | DXVK 1.x up to 2.0 | Archived; last code push 11 Nov 2022; tags up to `2.0` **[doc]** | The original patch: draw without a pipeline until it has compiled |
| **dxvk-gplasync** (Ph42oN, GitLab) | DXVK 2.1 and later | Active **[doc]**: `v2.7-1` (13 Jul 2025), `v2.7.1-1` (17 Sep 2025), `v3.0-1` (28 Jun 2026), `v3.1.1-1` (19 Sep 2026); no 3.2 tag yet | Async together with graphics pipeline libraries. `DXVK_ASYNC=1` or `dxvk.enableAsync = true`. The state-cache option (`DXVK_GPLASYNCCACHE`, `dxvk.gplAsyncCache`) was removed in v2.7-1 because upstream 2.7 dropped the state cache. A patch also looks for a global `dxvk.conf` |
| **DXVK-GPLALL**, formerly dxvk-gplasync-lowlatency (Digger1955) | DXVK 2.6.x and 2.7 lines | Active **[doc]** | gplasync plus a low-latency pacing mode (`DXVK_FRAME_PACE`), its own frame limiter, a state cache brought back for 2.7, an MSAA path for GPUs without 64-bit shader integers, and a 2.6-based line for drivers that cannot meet 2.7 or 3.0's requirements |

**gplasync's own warnings** **[doc]** (README): use it at your own risk in games with anti-cheat; graphics pipeline libraries can raise video-memory use (`dxvk.enableGraphicsPipelineLibrary = false` if short); 2.5's memory defragmentation once caused glitches with async, so it was off by default in v2.5.1-2 and back on from v2.5.2-1, with `dxvk.enableMemoryDefrag = false` as the escape hatch.

**Why upstream does not do this** **[inferred]** (from the GPL design and the forks' warnings): async trades correctness, objects missing for a frame or two, for smoothness, and modified Direct3D DLLs can worry anti-cheat software. Pipeline libraries compile at shader-creation time instead, which is correct by construction. The WCP hub says the same in its own words: gplasync's gain shrinks on newer DXVK and drivers where libraries already do most of the work **[report]**.

**Where async still matters most:** drivers without graphics pipeline libraries, such as Qualcomm's Android drivers on the Adreno 830, where every new pipeline compiles at its first draw (chapter 20) **[inferred]**.

## 4. DXVK-Sarek (older GPUs)

- **What it is** (README) **[doc]**: maintained by pythonlover02; a Vulkan 1.1/1.2 implementation of D3D3, 5, 6, 7, 8, 9, 10 and 11, continuing DXVK's **1.10.x** code with fixes, options and game profiles backported from current DXVK. It marks many Vulkan extensions optional, so a missing one shows up as a glitch rather than an error; `DXVK_HUD=devinfo` then shows `[DEGRADED]`, and `DXVK_SAREK_STRICT=1` restores the strict checks to tell driver gaps from Sarek bugs.
- **Releases** **[doc]**: 1.11.0 "Red River" (19 Jul 2025; made transform feedback optional so older Adreno 6xx Qualcomm drivers can run D3D10/11), 1.12.0 (16 Apr 2026), **1.13.0 "Pacemaker"** (24 Aug 2026; frame pacing, a low-latency mode and limiter methods), 1.14.0 (8 Oct 2026; a memory rework, no defragmentation yet) and 1.14.1 (12 Oct 2026; a D3D10 crash fix by The412Banner, who also builds Turnip drivers).
- **Its own options** **[doc]**: `dxvk.shaderCompilationMethod` (including async and "dyasync"), `dxvk.numShaderCompilerThreads` (default about half the cores), `DXVK_ALL_CORES=1`, `dxvk.framePace`/`DXVK_FRAME_PACE`. These are not upstream options.
- **ARM and mobile** **[doc]**: Sarek carries fixes for Box64, FEX and Android PC emulators and runs on Mali and Adreno by making extensions optional, while warning that the experience on those GPUs will likely not be ideal.
- **Proton:** Proton-Sarek is discontinued; Proton-CachyOS with `PROTON_DXVK_SAREK=1` is the supported way **[doc]**. GameNative lists Sarek 1.10.9 and 1.12.0 **[doc]** (manifest).

## 5. D7VK (Direct3D 7, 6, 5 and 3)

WinterSnowfall's D7VK puts a **modified copy of DXVK's D3D9 backend** behind Wine's (or Windows') own DirectDraw and acts as a proxy between the two **[doc]** (README):

- Immediate mode only; retained-mode applications are not supported, and games that mix DirectDraw or old D3D with GDI are not expected to work properly.
- D3D7 came first, then D3D6 and D3D5, then D3D3 (in v1.5, with CkNoSFeRaTU) **[doc]**. v2.0 shipped in July 2026 **[doc]** (release assets dated 18 Jul 2026); v2.3 put the project into maintenance mode, and v2.4 followed in late October 2026 **[doc]**.
- It will not be upstreamed: the README says DXVK's developers do not want to merge or maintain anything older than D3D8 **[doc]**.
- It needs a current driver like DXVK itself, which checks for Vulkan 1.3 plus its required features, not 1.4 (`DxvkVulkanApiVersion` in `src/dxvk/dxvk_instance.h`; chain D14.1); DXVK's wiki only advises a Vulkan 1.4 driver. Sarek carries a backport for older GPUs **[doc]**.
- DXVK's D3D9 options, such as frame-rate limits, apply to it, because everything ends in DXVK's D3D9 backend **[doc]**.

## 6. Android packaging

- **WCP hubs.** Arihany's Winlator WCP Hub (read 2 Dec 2026) publishes DXVK **3.2**, DXVK-gplasync **3.1.1-1**, DXVK-Sarek **1.14.1** and VKD3D-Proton **3.1**, each with a separate ARM64EC release **[doc]**. Its one performance note: "DXVK 2.5 and later may show reduced performance when used with the Turnip driver", with no numbers or cause **[report]**. It describes its ARM64EC builds as a way for FEX to run more code natively instead of emulating it **[report]**; upstream now builds the same kind of binary itself (`arm64x`, chapter 15) **[doc]**.
- **GameNative** (the owner's front end) defaults to **2.4.1-gplasync** on an Adreno 830 and lists DXVK up to **3.1.1** and gplasync up to **2.7.1-1**, all pointing at the hub's standard packages, none at its ARM64EC ones (manifest, 2 Dec 2026; [chapter 20](20-dxvk-on-the-fold-7.md)) **[doc]**.

## 7. Neighbours that DXVK works with

| Project | Relationship |
|---|---|
| **vkd3d-proton** | D3D12 on Vulkan. Uses DXVK's DXGI in Proton (chapter 11). Since vkd3d-proton 3.0 (17 Nov 2025) both share the DXBC front end Rebohle wrote; vkd3d-proton 3.0 also dropped `DXVK_FRAME_RATE` and kept `VKD3D_FRAME_RATE` **[doc]**. Supplies the D3D12 device behind DXVK's D3D11On12 |
| **dxvk-nvapi** | NVAPI for Proton: DLSS (through DXVK's CUDA interop), Reflex (through `ID3DLowLatencyDevice`), UAV-overlap barriers (through `ID3D11VkExtContext`) **[doc]** |
| **wined3d** | Wine's own Direct3D (OpenGL or Vulkan): Proton's fallback with `PROTON_USE_WINED3D=1`, and the path for DirectDraw-era games without D7VK |
| **Gamescope** | Valve's compositor. Its Vulkan layer (`ENABLE_GAMESCOPE_WSI=1`) is one of the two ways DXVK 3.2 gets present timing, and a common HDR path **[doc]** |
| **MangoHud, Gamescope limiters** | External frame limiters, which `dxvk.conf` prefers to DXVK's own **[doc]** |
| **apitrace, RenderDoc, GFXReconstruct** | Capture tools (chapter 17) |
| **FEX, Box64, Proton ARM64EC** | x86 emulation under which an x86 DXVK runs on ARM; an ARM64X DXVK runs natively there (chapter 20) |

## 8. Choosing between upstream and a fork

**[inferred]** from the above:

- **Upstream** for correctness, current fixes and the shader cache; it is what Proton and the maintainers test.
- **gplasync** (or GPLALL) when a game creates shaders late, or the driver lacks pipeline libraries, and brief pop-in is better than stutter; never in online games with anti-cheat.
- **Sarek** only when the driver cannot meet DXVK 2.x's requirements, accepting that missing features show up as glitches.
- **Report problems to the project you actually run.** Upstream supports neither forks nor Android drivers.

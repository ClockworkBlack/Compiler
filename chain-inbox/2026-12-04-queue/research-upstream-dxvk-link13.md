# research/upstream-dxvk, link 13: how DXVK is deployed in Wine and Proton, Proton 11's DXVK, and reporting upstream

> **Slice:** `research-upstream-dxvk-link13` · **Prefix:** `YZ` · **Sections:** 6 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 7 of 12 data lines

These sections place DXVK inside Wine and Proton. The finding for the chain, read again in DXVK's own clone: Valve's Proton 11.0 does not ship a DXVK release but upstream's `proton-11` branch, a 9 Feb 2026 master snapshot plus 56 cherry-picks to 24 Nov whose version files say 2.7.1, with the new Direct3D 10/11 compiler and descriptor heaps but Direct3D 9 still on the old compiler; so any "Proton's DXVK" arm is neither 2.7.1 nor 3.x. Nothing here contradicts the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The short version | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), "The short version" | YZD1, YZD2, YZD3, YZD9 | D14.39 |
| 2. A plain Wine prefix | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 2 | YZD4, YZD5 | D14.31, D14.36 |
| 3. Proton | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 3 | YZD2, YZD3, YZD6, YZD7, YZD8 | — |
| 4. Launchers | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 4 | nothing new: GameNative's WCP packages and variables are chain lines | D14.40, D15.40, D17.17 |
| 7. Reporting upstream | [upstream-dxvk/17](../../research/upstream-dxvk/17-debugging-and-profiling.md), section 7 | YZD10, YZD11 | D14.34, C14.11, B14.11 |
| 2. Proton and Valve | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 2 | YZD12 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YZD1 | A manual DXVK install copies the x64 DLLs to the prefix's `system32` and the x32 DLLs to `syswow64` and sets native overrides for d3d8, d3d9, d3d10core, d3d11 and dxgi (DXVK README at 736e80b); `wineboot -u` undoes it. The helper `setup_dxvk.sh` was removed by commit 64cb1ad2 (25 Nov 2022), first missing in v2.1. | [doc] | src | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), "The short version" | link 13 and link 14; the five overrides are what a GameNative container's DX Wrapper sets and what the launcher's container-wide override took away (L14.19) |
| YZD2 | Valve's Proton 11.0 pins upstream DXVK's `proton-11` branch at 4ea31ab2, 3 commits behind the branch tip 05c76893 (24 Nov 2026, "[dxvk] Disable compute mip gen on Nvidia"); the branch's merge base with master is 3731c2f5 (9 Feb 2026) and it carries 56 commits after it. Its `RELEASE` and `meson.build` say 2.7.1. | [doc] | src | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 3 | link 13; Proton's DXVK is a branch snapshot between 2.7.1 and 3.0, so its "2.7.1" names no release; the pin 4ea31ab2 is the report's (Proton's tree not re-read) |
| YZD3 | DXVK's `proton-11` branch (tip 05c76893) holds `subprojects/dxbc-spirv`, `dxvk_descriptor_heap.cpp`, `dxvk_shader_cache.cpp` and no state cache, but still `src/dxso` and a 3,016-line `d3d9_fixed_function.cpp` (149 lines on master): Direct3D 10 and 11 shaders go through dxbc-spirv, Direct3D 9 shader-model 1–3 shaders through the old DXSO compiler, unlike DXVK 3.0 and later. | [doc] | src | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 3 | link 13 and link 14; Valve's DXVK behaves like 3.x for GTA V's Direct3D 11 (D14.20) but has neither 3.x's version nor its Direct3D 9 path |
| YZD4 | DXVK loads `winevulkan.dll` directly where possible since 2.1; under Wine it writes its log to stderr and, since 2.2, no log file unless `DXVK_LOG_PATH` is set (`wine game.exe > game.log 2>&1` captures it). | [doc] | report | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 2 | link 14; adds the version to D14.31 (files only with DXVK_LOG_PATH, which F7 Wine 7014's patch 0011 sets) |
| YZD5 | A visible DXVK_HUD (for example `DXVK_HUD=1`) shows DXVK is drawing; without it Wine's own wined3d is. A pure 32-bit prefix takes the x32 DLLs in `system32`. | [doc] | report | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 2 | link 14; already D14.36 for the HUD; restated as the install check |
| YZD6 | Upstream DXVK keeps maintenance branches `v2.6.x` and `v3.0.x` and Proton branches `proton-9.0-4` and `proton-11` (DXVK clone at 736e80b: 331 remote branches, most short-lived topic branches). | [doc] | src | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 3 | link 14; a fix on `proton-11` need not be in any tagged release |
| YZD7 | Proton switches named by DXVK's wiki and README: `PROTON_USE_WINED3D=1` (wined3d in place of DXVK), `PROTON_ENABLE_NVAPI=1` (dxvk-nvapi, and DXVK stops hiding NVIDIA GPUs through `DXVK_ENABLE_NVAPI`), `PROTON_LOG=1` (writes `steam-<appid>.log`); all `DXVK_*` variables pass through Proton. | [doc] | report | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 3 | link 13; Valve's Proton switches, not GameNative's, which sets DX Wrapper and its own variables (D17.17) |
| YZD8 | DXVK release-note couplings: DXVK 2.1 and later need vkd3d-proton 2.8 or later; Direct3D 11-on-12 (2.2) needs vkd3d-proton 26c4fed or later; dxvk-nvapi before ac00a42 broke Red Dead Redemption 2 with DXVK 2.1; NVAPI HDR (2.3) needs dxvk-nvapi c3a1c48 or later; Reflex (2.6) needed Proton Experimental at the time. | [doc] | report | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 3 | link 13 and link 15; GameNative's pairs (DXVK 2.4.1-gplasync with VKD3D-Proton 3.1, D17.3) meet the vkd3d-proton 2.8 floor |
| YZD9 | DXVK's README (master 736e80b): changing Direct3D libraries "in multi-player games may be considered cheating and can get your account banned", also for single-player games with a multiplayer part; the 3.0.2 and 3.1.1 notes record anti-virus tools flagging DXVK's 32-bit builds. Windows is unsupported but works on clean systems, exclusive fullscreen off by default. | [doc] | src | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), "The short version" | link 13; GTA V Online would fall under the README's warning; the anti-virus note concerns Windows users only |
| YZD10 | DXVK's bug template (`.github/ISSUE_TEMPLATE/bug_report.yml`, master 736e80b) makes the reporter confirm "I have not copy-pasted an LLM-generated response into the description", and asks for description, game and settings, GPU, driver, Wine and DXVK versions, an apitrace file when possible, and logs (`PROTON_LOG=1 %command%` and its `steam-xxxxx.log` under Proton). | [doc] | src | [upstream-dxvk/17](../../research/upstream-dxvk/17-debugging-and-profiling.md), section 7 | link 14; adds to D14.34 and B14.7: what the owner's hand-filed report of D14.38 must hold |
| YZD11 | DXVK's `AGENTS.md` (present at master 736e80b) asks AI-assisted triage for a clear reproducer and debug info, uploaded by the user through the template; agents must not open issues or pull requests or write their descriptions, should bisect regressions and not speculate about fixes before a reproducer exists. | [doc] | src | [upstream-dxvk/17](../../research/upstream-dxvk/17-debugging-and-profiling.md), section 7 | link 14; already D14.34 in part; confirms C14.11 and B14.7's "the owner's call" |
| YZD12 | `ValveSoftware/dxvk` holds only historical branches (`proton_3.7` to `proton_7.0`, `experimental_5.13` to `experimental_7.0`, `d9vk-release-*`), by `git ls-remote` on 2 Dec 2026; Proton 10.0's `.gitmodules` points DXVK at upstream directly. | [doc] | report | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 2 | link 13; there is no current Valve DXVK fork to follow; D2.22 and D15.43 (Valve's ARM64X builds) are built from upstream branches |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YZL1 | A DXVK arm taken from Valve's Proton 11 (for example D15.43's ARM64X build) is neither 2.7.1 nor 3.x: it has 3.x's Direct3D 10/11 compiler, heaps and shader cache on a February base, so a result from it cannot be credited to a tagged DXVK version in C14.4's order, and its log's "2.7.1" must not be read as gplasync 2.7.1-1's base. | YZD2, YZD3, D14.25, D15.43, D2.22 | link 13 and link 14; refines L14.15 and S15.14's Valve arm |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YZO1 | Which DXVK commit Valve's Proton 11.0-3 ARM64 build (D15.43) bundles: the `proton-11` pin 4ea31ab2 or a later one. | Read `.gitmodules` and the `dxvk` submodule pointer at Proton's 11.0-3 tag. | nothing but reading | Whether YZL1 applies to the Valve arm of S15.14 |

## Corrections found

None.

# research/upstream-dxvk, link 13: how DXVK is deployed in Wine and Proton, Proton 11's DXVK, and reporting upstream

> **Slice:** `research-upstream-dxvk-link13` · **Prefix:** `YZ` · **Sections:** 6 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 6 data lines (as staged: 7 of 12)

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
| YZD4 | DXVK loads `winevulkan.dll` directly where possible since 2.1; under Wine it writes its log to stderr and, since 2.2, no log file unless `DXVK_LOG_PATH` is set (`wine game.exe > game.log 2>&1` captures it). | [doc] | report | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 2 | link 14; adds the version to D14.31 (files only with DXVK_LOG_PATH, which F7 Wine 7014's patch 0011 sets) |
| YZD5 | A visible DXVK_HUD (for example `DXVK_HUD=1`) shows DXVK is drawing; without it Wine's own wined3d is. A pure 32-bit prefix takes the x32 DLLs in `system32`. | [doc] | report | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 2 | link 14; already D14.36 for the HUD; restated as the install check |
| YZD6 | Upstream DXVK keeps maintenance branches `v2.6.x` and `v3.0.x` and Proton branches `proton-9.0-4` and `proton-11` (DXVK clone at 736e80b: 331 remote branches, most short-lived topic branches). | [doc] | src | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 3 | link 14; a fix on `proton-11` need not be in any tagged release |
| YZD10 | DXVK's bug template (`.github/ISSUE_TEMPLATE/bug_report.yml`, master 736e80b) makes the reporter confirm "I have not copy-pasted an LLM-generated response into the description", and asks for description, game and settings, GPU, driver, Wine and DXVK versions, an apitrace file when possible, and logs (`PROTON_LOG=1 %command%` and its `steam-xxxxx.log` under Proton). | [doc] | src | [upstream-dxvk/17](../../research/upstream-dxvk/17-debugging-and-profiling.md), section 7 | link 14; adds to D14.34 and B14.7: what the owner's hand-filed report of D14.38 must hold |
| YZD11 | DXVK's `AGENTS.md` (present at master 736e80b) asks AI-assisted triage for a clear reproducer and debug info, uploaded by the user through the template; agents must not open issues or pull requests or write their descriptions, should bisect regressions and not speculate about fixes before a reproducer exists. | [doc] | src | [upstream-dxvk/17](../../research/upstream-dxvk/17-debugging-and-profiling.md), section 7 | link 14; already D14.34 in part; confirms C14.11 and B14.7's "the owner's call" |
| YZD12 | `ValveSoftware/dxvk` holds only historical branches (`proton_3.7` to `proton_7.0`, `experimental_5.13` to `experimental_7.0`, `d9vk-release-*`), by `git ls-remote` on 2 Dec 2026; Proton 10.0's `.gitmodules` points DXVK at upstream directly. | [doc] | report | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 2 | link 13; there is no current Valve DXVK fork to follow; D2.22 and D15.43 (Valve's ARM64X builds) are built from upstream branches |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YZO1 | Which DXVK commit Valve's Proton 11.0-3 ARM64 build (D15.43) bundles: the `proton-11` pin 4ea31ab2 or a later one. | Read `.gitmodules` and the `dxvk` submodule pointer at Proton's 11.0-3 tag. | nothing but reading | Whether YZL1 applies to the Valve arm of S15.14 |

## Corrections found

None.

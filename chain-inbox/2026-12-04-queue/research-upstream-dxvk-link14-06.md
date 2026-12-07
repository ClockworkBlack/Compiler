# research/upstream-dxvk, link 14 (part 6): Windows, debugging and capture, DXVK's own performance costs, its forks and Android packaging, the Fold 7 summary, and the track's ledger

> **Slice:** `research-upstream-dxvk-link14-06` · **Prefix:** `ZF` · **Sections:** 17 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 4 data lines (as staged: 6 of 19)

These sections close the DXVK track: Windows use, debugging and capture tools, the costs DXVK adds over a native driver, the forks (gplasync, Sarek, D7VK) and how they reach Android, chapter 20's summary and the track's claims ledger. The history claims re-checked in DXVK's clone all hold (8,522 commits, 8,480 without merges, 232 authors; timeline semaphores 27539fc in 2.5; the ARM64X commits of 17 Sep 2026, first in 3.2). One statement is older than the chain: DXVK 19 says D7VK "needs a current, Vulkan-1.4-class driver like DXVK itself", where D14.1 (from DXVK's code) has DXVK gate on Vulkan 1.3 plus 53 features.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. Windows | [upstream-dxvk/16](../../research/upstream-dxvk/16-deployment-wine-proton-windows.md), section 5 | ZFD1 | — |
| The short version | [upstream-dxvk/17](../../research/upstream-dxvk/17-debugging-and-profiling.md), "The short version" | ZFD2 | D14.31, D14.32, D14.34, D14.37 |
| 5. Capture tools | [upstream-dxvk/17](../../research/upstream-dxvk/17-debugging-and-profiling.md), section 5 | ZFD3, ZFD4 | — |
| The short version | [upstream-dxvk/18](../../research/upstream-dxvk/18-performance-guide.md), "The short version" | nothing new: the CPU and GPU split, the stutter source and the knobs are chain lines or staged in slices link14-01 and link4 | D14.16, D14.11, D14.33, C14.8 |
| 2. For developers and porters (paraphrasing the guidelines) | [upstream-dxvk/18](../../research/upstream-dxvk/18-performance-guide.md), section 2 | ZFD5 | — |
| 3. Costs DXVK adds that native drivers don't | [upstream-dxvk/18](../../research/upstream-dxvk/18-performance-guide.md), section 3 | ZFD6 | — |
| The short version | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), "The short version" | ZFD7 | D14.22, D14.34 |
| 1. Lineage | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 1 | ZFD8 | D14.21 |
| 4. DXVK-Sarek (older GPUs) | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 4 | ZFD9, ZFD10 | D14.43 |
| 5. D7VK (Direct3D 7, 6, 5 and 3) | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 5 | ZFD11 | D14.1 |
| 6. Android packaging | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 6 | ZFD12 | D14.23, D14.40, D15.41 |
| 8. Choosing between upstream and a fork | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 8 | ZFD13 | D14.34, C14.11 |
| The short version | [upstream-dxvk/20](../../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), "The short version" | nothing new: every bullet and its 3 Dec corrections are chain lines | D14.4, D14.7, D14.8, D14.9, D14.15, D14.17, D14.23, D14.27, D14.31, D14.44, L14.13, D17.42 |
| History and project | [upstream-dxvk/claims-ledger](../../research/upstream-dxvk/claims-ledger.md), "History and project" | ZFD14, ZFD15 | D14.21, D14.23 |
| Ecosystem | [upstream-dxvk/claims-ledger](../../research/upstream-dxvk/claims-ledger.md), "Ecosystem" | ZFD16 | D14.19, D14.23, D14.29 |
| This repository | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "This repository" | ZFD17 | D14.15, D14.31, D14.35 |
| How sources were weighed | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "How sources were weighed" | ZFD18, ZFD19 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZFD7 | Valve's `ValveSoftware/dxvk` fork has no branch newer than `proton_7.0`; three outside projects were merged upstream (D9VK in 1.5, dxvk-native in 2.0, D8VK in 2.4); forks cover async compilation (dxvk-gplasync, DXVK-GPLALL), GPUs below DXVK 2.x's needs (DXVK-Sarek) and Direct3D 7 and older (D7VK). | [doc] | report | [upstream-dxvk/19](../../research/upstream-dxvk/19-forks-and-ecosystem.md), "The short version" | link 14; GameNative's default is one of these forks (gplasync, D14.22) |
| ZFD17 | The DXVK track's phone readings come only from this repository's probe result (`kit/wine/results/2026-12-02-d3d12-probe-1.txt`: DXGI adapter, memory, container variables), F7 Wine's patch 0011 and its README (log level and folder), and the FPS notes (GameNative's defaults, the ARM64EC measurement). | [doc] | repo | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "This repository" | link 14; already D14.35 (no DXVK option has a recorded effect on the phone); the probe file exists in `kit/wine/results/` |
| ZFD18 | The DXVK track's rule: where release notes, the wiki or `dxvk.conf` disagree with the code, the code at 736e80b is what the chapters state, and the difference goes to the claims ledger; release dates are git tag dates. | [doc] | report | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "How sources were weighed" | link 14; the basis for D14.38 and D14.21 |
| ZFD19 | The DXVK track labels fork READMEs [doc] for what the forks do and their speed claims [report]. | [doc] | report | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "How sources were weighed" | link 14; why D14.23's hub warning is [report] |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/upstream-dxvk/19-forks-and-ecosystem.md`, section 5: says D7VK "needs a current, Vulkan-1.4-class driver like DXVK itself". DXVK's code (`DxvkVulkanApiVersion` = Vulkan 1.3 plus 53 required features; D14.1, re-read in slice link11 as YYD1) gates on 1.3, not 1.4. Staged as ZFD11 against D14.1 (the chain line is newer and from the code).

# research/upstream-dxvk, link 13: how DXVK is deployed in Wine and Proton, Proton 11's DXVK, and reporting upstream

> **Slice:** `research-upstream-dxvk-link13` · **Prefix:** `YZ` · **Sections:** 6 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 7 of 12)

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

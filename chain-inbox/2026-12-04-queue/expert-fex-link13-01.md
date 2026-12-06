# expert/fex, link 13: FEX's tree, build, configuration layers, host features and releases

> **Slice:** `expert-fex-link13-01` · **Prefix:** `VU` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines (as staged: 15 of 16)

> **Folded into the chain on 6 Dec 2026:** VUD1 is chain L13.29, VUD2 and VUD3 D13.279, VUD4 D13.280, VUD5 D13.281, VUD6 D13.282, VUD7 D13.125, VUD8 D13.121, VUD10 D13.283, VUD11 D13.284, VUD12 D13.75, VUD13 D13.285, VUD14 D13.286 (its part number is [F7] by D10.173), VUD15 D13.287; VUD16 is held by D13.267; VUD9 was not folded (the link was near its size budget: FEX ships no profile for GTA V); VUL1 is L13.64, VUL2 L13.65, VUL3 L13.66; VUO1 is O13.29. Sections 2 and 4, section 7, "External code (.gitmodules and vendored)", "The documentation, and what each file gives you", "Invariants" and "Pitfalls" staged nothing new and are cited from M34.1.

These sections say how FEX reads its settings and the CPU, which decides whether a setting written by GameNative or by F7 Wine's patches takes effect on the phone. The variables in this repository (`FEX_TSOENABLED=1`, `FEX_SMCCHECKS=full` and the others) are all in a form FEX reads, and the phone's probe showing the CPU as "Oryon-1" means FEX's Oryon random-number erratum applies there. One contradiction: the chain's count of FEX commits waiting after FEX-2611.1 (349) does not match the pinned tree (149).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. The model in one screen | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 1 | VUD1 | — |
| 2. Map | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 2 | nothing new: a directory map | — |
| External code (.gitmodules and vendored) | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "External code (.gitmodules and vendored)" | nothing new: submodules and vendored libraries | — |
| The documentation, and what each file gives you | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "The documentation, and what each file gives you" | nothing new: a reading list | — |
| 3.1 Requirements | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 3.1 | VUD2 | — |
| 3.2 Every option() and cache variable at the pin | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 3.2 | VUD2 | — |
| 3.3 Windows modules (ARM64EC and WOW64) | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 3.3 | VUD3 | — |
| 3.4 What is generated at build time | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 3.4 | VUD4 | — |
| 4. Memory allocation rules | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 4 | nothing new: FEXCore allocates through `fextl::`, not glibc; matters for 32-bit guests, not for GTA V | — |
| 5.1 Declaring an option | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.1 | VUD5 | — |
| 5.2 Layers and precedence | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.2 | VUD6, VUD7 | D8.16 |
| 5.3 Where the files live | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.3 | VUD8, VUD9 | D8.16 |
| 5.4 How values are parsed | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.4 | VUD10, VUD11 | — |
| 5.5 Every option at the pin | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.5 | VUD12 | D13.53, D13.57 |
| 6. Host feature detection | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 6 | VUD13, VUD14 | D2.9, D13.23 |
| 7. The core's public interface | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 7 | nothing new: the order a front end calls FEXCore in; compilation is per thread and synchronous | — |
| 8. Releases and versions | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 8 | VUD15, VUD16 | D13.18 |
| Invariants | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "Invariants" | nothing new: I3 and I4 are VUD6 and VUD14; the rest are build rules | — |
| Pitfalls | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "Pitfalls" | nothing new: P1, P2, P3 and P4 are VUD10, VUD11, VUD7 and VUD13; P5 is VUD12's `SilentLog` | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VUD3 | The ARM64EC module is built with the `arm64ec-w64-mingw32` triple and `Data/CMake/toolchain_mingw.cmake`, which defines both `ARCHITECTURE_arm64` and `ARCHITECTURE_arm64ec`; after linking, the 32 bytes of `Source/Windows/wine_builtin.bin` are written into the DLL so Wine treats it as a built-in module. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 3.3 | link 13; code under `#ifdef ARCHITECTURE_arm64` (such as the Oryon erratum, VUD14) is in the phone's module |
| VUD9 | FEX installs two application profiles at the pin: `client.json` sets `HideHypervisorBit` to 1; `steamwebhelper.json` sets only `ThunksDB` (`"GL": 0`). Neither names a Rockstar program. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.3 | link 13; FEX ships no GTA V profile |
| VUD16 | At the pin (2 Dec 2026), main holds 149 commits not in FEX-2611.1 (96 without merges; 109 committed since 11 Nov), among them `5009290f7` "WOW64: Enable AVX support" (PR #6147). D13.18 says 349. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 8 (counted with `git rev-list` at the pin) | link 13; corrects D13.18's count |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VUL2 | Changing the FEX preset (TSO, Multiblock, x87) or updating the FEX pack between two runs starts FEX's code cache cold in the second run, so an A/B of FEX settings compares a cold cache with whatever the first run left. Run each arm twice and compare the second runs. | VUD4, VUD5, D13.53 | link 13; the method for any FEX preset A/B [inferred] |
| VUL3 | On the phone FEX uses neither SVE (forced off on Windows) nor the CPU's RNDRRS (Oryon erratum); 256-bit AVX is split into two NEON halves. None of these can be changed by a container setting. | VUD13, VUD14, D2.9, D13.23 | link 13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

| Line | Says | The source says |
|---|---|---|
| D13.18 | "main has 349 commits since" FEX-2611.1, on 2 Dec 2026 | The FEX tree at `efe2bb7` (2 Dec) has 149 commits on main not in FEX-2611.1 (96 without merges); FEX-2611.1 is a side branch, so "since" counts from FEX-2611 (VUD16) |
| expert/fex/01, section 6 | Which part number the Fold 7 reports "is not in the tree"; a lead to read it over adb | Not read directly, but the phone's DirectX 12 probe already shows FEX naming the CPU "Oryon-1", which FEX gives only to part 0x001 (VUD14) |

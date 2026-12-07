# expert/fex, link 13: FEX in 2026, release by release, and what a FEX-2611 build lacks

> **Slice:** `expert-fex-link13-11` · **Prefix:** `WE` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 4 data lines (as staged: 16 of 30)

These sections date FEX's 2026 changes against the build the phone can run (GameNative's 2611-gn series) and list what is open upstream on the ARM64EC path. The most important finding for the chain: GameNative's FEX author says on FEX PR #6150 that their FEX-2611-based build carries the extended-volatile-metadata range change and a load fence that upstream lacks, so on the phone a range-only exemption may work where upstream FEX ignores it; and FEX's `HideHybrid` (default true since FEX-2603) presents the 8 Elite's two core types to x86 code as one. The pinned history also confirms the pin is FEX-2611 plus 149 commits (96 ordinary, 53 merges), against D13.18's 349, and that FEX-2611 and FEX-2611.1 do not even share disk caches.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In flux at the pin | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "In flux at the pin" | nothing new: the synchronous-fault rework, the MinGW tests and the ARMv9.0 runner are staged in `expert-fex-link13-09` and `-10` (WCD26, WDD3, WDD8, WDD9) | — |
| Not covered | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "Not covered" | nothing new: its two Wine/GameNative leads are WDO1 and WDO2 | — |
| 1. The model in one screen | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 1 | WED1, WED2 | D13.18 |
| 2. Map | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 2 | WED3 | — |
| 3.1 The AOT code cache and image tracking (December 2025 to August 2026) | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.1 | WED4 | D13.53, D17.28 |
| 3.2 The disk cache (August to November 2026) | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.2 | WED5, WEO1 | D1.17 |
| 3.3 ARM64EC and WOW64 | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.3 | WED6 | — |
| 3.4 TSO and volatile metadata | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.4 | WED7 | D13.57 |
| 3.5 x87 | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.5 | WED8 | D8.17 |
| 3.7 Memory use | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.7 | WED9, WED10 | D13.29 |
| 3.8 Threads and locks | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.8 | WED11 | — |
| 3.9 CPU-specific work, Oryon included | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.9 | WED12, WED13, WED14 | D13.12, D13.25 |
| 3.10 Debugging features in the core | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.10 | nothing new: developer single-stepping, watchpoints and CPUID faulting, none reachable from a GameNative container | — |
| 3.11 Removals | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.11 | WED15, WED16 | — |
| 4. The monthly releases | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 4 | WED17, WED18 | D13.21 |
| 5. From FEX-2611 to the pin | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 5 | WED19, WED20, WED21, WED22, WEL1 | D13.18 |
| 6. The launcher's own build of FEX-2611 | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 6 | WED23, WED24, WED25, WEL2, WEO2 | D13.17, D16.7 |
| 7. Open at the pin | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 7 | WED26, WED27, WED28, WED29, WEL3 | — |
| 8. Who works on what | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 8 | WED30 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WED7 | FEX `788959a98` (27 Apr 2026) makes FIST operations avoid TSO on general registers, and `38cbd2aeb` and `8a4982383` let `FEXGetConfig` print the host's TSO-relevant facts. | [doc] | report | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.4 | link 13; `FEXGetConfig` is a Linux tool, not in a GameNative container |
| WED15 | FEX removed its old non-unixlib Windows path (`51c241d1f`, Aug), the syscall optimisation (`a6e74cdbe`, Aug), the `FEXInterpreter` binary (`37265b109`, Jul) and, after FEX-2611, `CONTEXT_ARM64_FEX_YMMSTATE` (`15f30601b`, 11 Nov), `ExitOnHLT` and the backend synchronous-fault path (`065ea01e1`). | [doc] | src | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 3.11 | link 13; old notes or patches naming these do not apply to the pin |
| WED21 | FEX's disk-cache folder name hashes `FormatVersion` into its machine bucket (`MachineBucketData` in `DiskCache.cpp`), and the version is 42 in FEX-2611, 43 in FEX-2611.1 and 52 at the pin, so FEX-2611, 2611.1 and pin builds share no disk cache. | [doc] | src | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 5 | link 13; with WDD7, WDL2 |
| WED30 | FEX's Windows modules (`Source/Windows`) had 116 commits dated 2026, mostly by Ryan Houdek (51) and Jacek Caban (19, WOW64 and ARM64EC against Wine's interfaces); the disk cache is mostly Pierre-Loup A. Griffais's (27 of 35 commits to `DiskCache.cpp`). | [doc] | report | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 8 | link 13; whose commits to read for a Windows-module fault |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| WEO1 | Whether GameNative's FEX turns on the disk cache (`DiskCache`) in a container, and where the cache folder lies | Read the container's FEX `Config.json` (Edit container's files, or the prefix under GameNative's data) and GameNative's `FEXCoreManager.java` at v1.4.1 | desk; phone for the file | Whether FEX step changes cost a cold cache on the phone (WDL2) and whether cache size is a storage concern |
| WEO2 | Which FEX base (FEX-2611 or 2611.1) and which downstream patches the gn-7 to gn-13 packages carry | Unpack a gn `.wcp` and read the DLLs' embedded `git describe` (or run WDL3's CPUID probe in the container); read GameNative's FEX build log | desk; phone for the probe | Whether WCD23 (volatile-metadata switch), WED19 and WED25 hold for the phone's FEX; contradicts or confirms D13.17's "FEX 2611-gn-8" base |

## Corrections found

- **Chain D13.18** says FEX main had 349 commits since FEX-2611.1 on 2 Dec 2026. The pinned tree (`efe2bb7c6`, 2 Dec) counts 149 (96 ordinary, 53 merges) since FEX-2611, and also 149 not in FEX-2611.1. Held in WED2 (and WDD21).

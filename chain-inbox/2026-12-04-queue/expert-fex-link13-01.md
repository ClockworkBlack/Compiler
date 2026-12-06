# expert/fex, link 13: FEX's tree, build, configuration layers, host features and releases

> **Slice:** `expert-fex-link13-01` · **Prefix:** `VU` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 15 of 16 data lines

> **Folded into the chain on 6 Dec 2026:** VUD1 is chain D34.18, VUD2 and VUD3 D34.19, VUD4 D34.20, VUD5 D34.21, VUD6 D34.22, VUD7 D34.23, VUD8 D34.24, VUD10 D34.25, VUD11 D34.26, VUD12 D34.27, VUD13 D34.28, VUD14 D34.29 (its part number is [F7] by D45.9), VUD15 D34.30; VUD16 is held by D22.13; VUD9 was not folded (the link was near its size budget: FEX ships no profile for GTA V); VUL1 is L34.5, VUL2 L34.6, VUL3 L34.7; VUO1 is O34.3. Sections 2 and 4, section 7, "External code (.gitmodules and vendored)", "The documentation, and what each file gives you", "Invariants" and "Pitfalls" staged nothing new and are cited from M34.1.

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
| VUD1 | The phone runs FEX inside Wine as the ARM64EC module (`arm64ecfex`); FEX's Linux front end (FEXInterpreter, FEXServer, the Linux syscall layer) is not used there. (Labels: [doc]; that the phone runs this module [inferred] from GameNative's arm64ec Wine.) | [doc] | report | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 1 | link 13; which parts of the FEX expert files apply to the phone |
| VUD2 | FEX builds only with Clang (`CMakeLists.txt` stops on GCC and MSVC), needs Python 3.9 or newer for its generators, and `TUNE_CPU` defaults to `native`. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 3.1 | link 13; a private FEX build for the phone sets the tuning explicitly, not `native` on the build machine [inferred] |
| VUD3 | The ARM64EC module is built with the `arm64ec-w64-mingw32` triple and `Data/CMake/toolchain_mingw.cmake`, which defines both `ARCHITECTURE_arm64` and `ARCHITECTURE_arm64ec`; after linking, the 32 bytes of `Source/Windows/wine_builtin.bin` are written into the DLL so Wine treats it as a built-in module. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 3.3 | link 13; code under `#ifdef ARCHITECTURE_arm64` (such as the Oryon erratum, VUD14) is in the phone's module |
| VUD4 | The build writes the git hash into the binary, and FEX's ahead-of-time code cache refuses a cache made by a build with a different hash (`FEXVersion` in `CodeCache.cpp`). | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 3.4 | link 13; every FEX update (a new GameNative FEX pack) starts the code cache cold [inferred] |
| VUD5 | The disk-cache configuration key holds only options marked `AffectsCodeGen`; `strenum` and `strarray` options are never in it (`SerializeForCache()` skips them as "Unsupported"), and an option not marked is skipped. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.1 | link 13; a cache made under one TSO or Multiblock setting is not reused under another (`CheckConfigMatches()`) |
| VUD6 | FEX merges its configuration layers in the `LoadOrder` array, later wins: global Config.json, user Config.json, the global then the local Steam and application files, arguments, the file named by `FEX_APP_CONFIG`, then every `FEX_*` environment variable, which beats all files. `LoadOrder` differs from the `LayerType` enum's order. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.2 | link 13; confirms D8.16's "FEX ranks `FEX_*` variables above the files", and that F7 Wine patch 0009's TSO variables override GameNative's per-program file |
| VUD7 | In the Windows modules the program name for application files is the executable's base name (`ProcessInit()` in `Source/Windows/ARM64EC/Module.cpp`: `BaseName(GetExecutableFilePath())`), so a profile is `AppConfig/<name>.exe.json`. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.2 | link 13; GameNative's per-program file for `RockstarService.exe` (D8.16) is matched by name |
| VUD8 | The user configuration directory is `FEX_APP_CONFIG_LOCATION` if set (used as given, no `fex-emu` added; a relative path is put after the interpreter's path), else the legacy `~/.fex-emu/`, else the XDG path. On Windows the home is `WINEHOMEDIR`, else `LOCALAPPDATA`; the cache directory is `FEX_APP_CACHE_LOCATION`, else `%LOCALAPPDATA%\fex-emu\`. (Labels: [doc]; the relative-path rule is from the source, not the expert file.) | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.3 | link 13; the three variables D8.16 says `services.exe` keeps are exactly the ones that find the files |
| VUD9 | FEX installs two application profiles at the pin: `client.json` sets `HideHypervisorBit` to 1; `steamwebhelper.json` sets only `ThunksDB` (`"GL": 0`). Neither names a Rockstar program. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.3 | link 13; FEX ships no GTA V profile |
| VUD10 | Booleans and integers in FEX's JSON files and variables go through `strtoull`/`strtoll` with base 0 (`FEXCore::StrConv::Conv()`), so `"1"`, `"0"` and `"0x10"` work and `"true"` reads as 0, false. A `strenum` number is kept only from an environment variable; a number in a JSON file leaves it unset. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.4 | link 13; every `FEX_*` value written in this repository is a number or a valid name (checked 4 Dec); GameNative's file format is open as WGO1 (slice `expert-fex-link13-13`) |
| VUD11 | `FEX_SMCCHECKS` accepts only lower-case `none`, `mtrack` or `full` (`SMCCheckHandler()` in `FEXCore/include/FEXCore/Config/Config.h`) and gives 0, no self-modifying-code checks, for anything else; a JSON file needs the number 0, 1 or 2. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.4 | link 13; Denuvo's `FEX_SMCCHECKS=full` (D8.16, D8.17) is spelled right |
| VUD12 | FEX defaults at the pin (`Config.json.in`): Multiblock on, MaxInst 5000, SMCChecks mtrack, TSOEnabled on, VectorTSOEnabled off, MemcpySetTSOEnabled off, HalfBarrierTSOEnabled on, VolatileMetadata on, X87ReducedPrecision off, DiskCache off, HideHybrid on, HideHypervisorBit off, SmallTSCScale on, SilentLog on. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 5.5 | link 13; FEX's own default is Stability-like on TSO; GameNative's presets change it (D8.16); FEX logs nothing unless `SilentLog` is 0 |
| VUD13 | In the Windows modules SVE128 and SVE256 are forced off "until wine/windows gain support for SVE context save/restore" (`Source/Windows/Common/CPUFeatures.cpp`, `f44a7c95f`, 28 Jul 2025), after detection and overrides; and FEX sets SVE128 from SVE2, not SVE. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 6 | link 13; on the phone FEX emits no SVE whatever the CPU has; agrees with D13.23 and D2.9 |
| VUD14 | `HandleErrata()` turns off FEX's use of RNDRRS (`SupportsRAND = false`) when the MIDR passed in has implementer 0x51 and part 0x001 or 0x002, Qualcomm Oryon, because RNDRRS never returns a random number and an x86 RDSEED loop must eventually succeed. `856fb1e63` (19 Apr 2026) says Oryon-1 and Oryon-2 both report part 1; FEX's CPUID names part 1 "Oryon-1". Overrides run after errata, so `enablerng` would turn it back on. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 6 | link 13; the phone's probe saw the CPU as "Oryon-1" (D2.9, [F7]), so its cores report part 1 and the erratum applies [inferred]; this answers section 6's lead on the part number |
| VUD15 | FEX tags in 2026: FEX-2601, 2603, 2604, 2605, 2607, 2608, 2609, 2610, 2611 (5 Nov); no FEX-2602 or 2606. The point releases FEX-2609.1 and FEX-2611.1 are side branches, not ancestors of main. The pinned tree describes itself as `FEX-2611-149-gefe2bb7`; a build without git reports `FEX-Unknown`. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 8 | link 13; refines D13.18 |
| VUD16 | At the pin (2 Dec 2026), main holds 149 commits not in FEX-2611.1 (96 without merges; 109 committed since 11 Nov), among them `5009290f7` "WOW64: Enable AVX support" (PR #6147). D13.18 says 349. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), section 8 (counted with `git rev-list` at the pin) | link 13; corrects D13.18's count |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VUL1 | A FEX value set as a variable on a program beats anything GameNative writes into FEX's files for it, and a file value written as `"true"` would silently be false. So when a preset seems not to take effect, read the values as numbers in the container's FEX `Config.json` and in the variables the program starts with, before blaming FEX. | VUD6, VUD10, VUD11, D8.16 | link 13; WGO1 decides whether GameNative's own files are affected |
| VUL2 | Changing the FEX preset (TSO, Multiblock, x87) or updating the FEX pack between two runs starts FEX's code cache cold in the second run, so an A/B of FEX settings compares a cold cache with whatever the first run left. Run each arm twice and compare the second runs. | VUD4, VUD5, D13.53 | link 13; the method for any FEX preset A/B [inferred] |
| VUL3 | On the phone FEX uses neither SVE (forced off on Windows) nor the CPU's RNDRRS (Oryon erratum); 256-bit AVX is split into two NEON halves. None of these can be changed by a container setting. | VUD13, VUD14, D2.9, D13.23 | link 13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VUO1 | The FEX version string and git hash of the FEX pack the phone's container uses | Read FEX's log line with `FEX_SILENTLOG=0` once, or the pack's name in GameNative's container settings | The phone, one start of any program | Which FEX commits (errata, AVX for WOW64, the cache format) the phone has, and when its code cache is discarded |

## Corrections found

| Line | Says | The source says |
|---|---|---|
| D13.18 | "main has 349 commits since" FEX-2611.1, on 2 Dec 2026 | The FEX tree at `efe2bb7` (2 Dec) has 149 commits on main not in FEX-2611.1 (96 without merges); FEX-2611.1 is a side branch, so "since" counts from FEX-2611 (VUD16) |
| expert/fex/01, section 6 | Which part number the Fold 7 reports "is not in the tree"; a lead to read it over adb | Not read directly, but the phone's DirectX 12 probe already shows FEX naming the CPU "Oryon-1", which FEX gives only to part 0x001 (VUD14) |

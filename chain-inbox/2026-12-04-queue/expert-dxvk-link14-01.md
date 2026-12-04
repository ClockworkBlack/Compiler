# expert/dxvk, link 14: DXVK's tree, build, shared utility code and how changes are made

> **Slice:** `expert-dxvk-link14-01` · **Prefix:** `VE` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 20 of 22 data lines

This note is the groundwork for reading a DXVK log from the phone and for any DXVK package or patch built here (B14.1, B14.5). The parts that matter on the Fold 7: DXVK's first log line names its version, which the DirectX 12 probe's file could not show (D14.15); `DXVK_LOG_LEVEL` also takes `trace`, which D14.31 leaves out; under Wine the "lowest" priority of DXVK's compile workers is Win32's `THREAD_PRIORITY_LOWEST`, not Linux's idle class; and a user `dxvk.conf` in the game's working directory, or `DXVK_CONFIG`, is merged before the built-in GTA V profile and so wins over it.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. The model in one screen | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 1 | VED1 | D14.39 (Direct3D 10 inside `d3d11.dll`) |
| 2. Map | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 2 | VED2 | — |
| Options | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Options" | VED3 | — |
| Windows builds (MinGW) | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Windows builds (MinGW)" | VED4, VED5 | — |
| MSVC | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "MSVC" | nothing new: a build for Windows hosts (PDBs, D3D8 headers from an old SDK); no package for Wine or the phone uses it | — |
| Native (non-Windows) build | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Native (non-Windows) build" | nothing new: Linux shared objects for ports that call Direct3D without Wine; nothing on the phone loads them | — |
| What is generated | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "What is generated" | VED6, VED7 | — |
| 4. Commit history at a glance | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 4 | VED8 | — |
| Reference counting | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Reference counting" | VED9 | — |
| Threads and locks | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Threads and locks" | VED10, VED11, VED12 | D14.18 (8 workers at the lowest priority) |
| Logging | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Logging" | VED13, VED14 | D14.31 (levels, Wine's debug output, log files) |
| The config store | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "The config store" | VED15, VED16 | D14.30 (GTA V's built-in profile) |
| Small helpers a patch is expected to use | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Small helpers a patch is expected to use" | nothing new: a list of helpers for patch writers; the NEON versions of the bit helpers are VDD2 in `expert-dxvk-link13` | — |
| 6. Coding style, as the code shows it | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 6 | nothing new: style rules for a patch, no fact about the phone | — |
| 7. Contributing | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 7 | VED17, VED18 | D14.34 (AGENTS.md: no issues or pull requests by agents) |
| Invariants | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Invariants" | VED19 | — |
| Pitfalls | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Pitfalls" | nothing new: P1, P2 and P6 are VDD2, VDD3 and VDD4 in `expert-dxvk-link13`; P3 is VED7; P4 is VED18 | — |
| How to change it | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "How to change it" | VED20 | D14.30 |
| How to check | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "How to check" | VED21 | S14.1 (`DXVK_LOG_LEVEL=info`) |
| In flux at the pin | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "In flux at the pin" | VED22 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VED1 | DXVK (pin `736e80be`) is one Meson project that builds up to five DLLs, `d3d8`, `d3d9`, `d3d10core`, `d3d11` and `dxgi`, from front ends over one static core library, `libdxvk` (`src/dxvk/`); it is C++17, and its tree has no unit tests. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 1 | link 14; agrees with D14.39 |
| VED2 | At DXVK's pin `RELEASE` reads 3.2, `dxvk.conf` documents 104 options as commented lines, and `VP_DXVK_requirements.json` (a Vulkan profiles file) is read by nothing in the build. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 2 | link 14; adds to D14.1: the requirement list is the code, not the JSON |
| VED3 | DXVK's `meson.build` declares version 3.2.0, Meson 0.58 or newer, `cpp_std=c++17`, `warning_level=2`; `meson_options.txt` has `enable_dxgi`, `enable_d3d8`, `enable_d3d9`, `enable_d3d10`, `enable_d3d11` (all on) and native window-system switches. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Options" | link 14; for B14.5 |
| VED4 | DXVK's MinGW builds link the runtime statically (`-static -static-libgcc -static-libstdc++`) and align PE sections at 4,096 bytes so Wine's loader can map the file without a copy; release builds use short section names; debug builds use DWARF 4 for Wine's back traces. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Windows builds (MinGW)" | link 14; for B14.5: a DXVK package needs no MinGW runtime DLL in the container |
| VED5 | DXVK adds `-msse -msse2 -msse3 -mfpmath=sse` through `get_supported_arguments()`, so an ARM compiler drops them without an error; `util_bit.h` refuses AVX builds with MinGW GCC ('AVX-enabled builds not supported due to stack alignment issues.'). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Windows builds (MinGW)" | link 14; new: an ARM64X build needs no change to the SSE flags [inferred] |
| VED6 | DXVK's `version.h` takes `DXVK_VERSION` from `git describe --dirty=+`, and the instance logs it first, at info level, as 'DXVK: <version>' (`dxvk_instance.cpp`). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "What is generated" | link 14; adds to D14.15 and D14.32: an info-level run names the DXVK version that ran (2.4.1-gplasync or another) |
| VED7 | DXVK's own GLSL shaders are compiled at build time with `glslang --target-env vulkan1.3`; most internal shaders (clears, copies, blits, resolves) were rewritten in February 2026 to be built at run time with the dxbc-spirv IR (`756c3246`, first in 3.0); only present, cursor, mip generation, a dummy fragment shader and the HUD remain GLSL. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "What is generated" | link 14; adds to D14.20 |
| VED8 | DXVK's history from 1 Jan to 2 Dec 2026: 901 commits and no merge commits; prefixes `[dxvk]` 416, `[d3d9]` 217, `[meta]` 96 (68 of them 'Update dxbc-spirv'), `[d3d11]` 46, `[util]` 42, `[dxgi]` 21, `[d3d8]` 17; one author wrote 688, the next two 82 and 40. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 4 | link 14; new: Direct3D 11, GTA V Legacy's API, saw 46 front-end commits in 2026 |
| VED9 | DXVK's COM objects keep two counts, the one the game sees and a private one; an object is deleted only when the private count reaches zero, so DXVK can keep objects the game has released (`com_object.h`). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Reference counting" | link 14; new; for any DXVK patch |
| VED10 | In DXVK's Windows builds `dxvk::thread` wraps Win32 threads, `dxvk::mutex` is an SRW lock ('implemented with futex in wine') and `ThreadPriority::Lowest` becomes `THREAD_PRIORITY_LOWEST`; only native Linux builds map it to `SCHED_IDLE` (`thread.cpp`, `thread.h`). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Threads and locks" | link 14; refines D14.18: on the phone the compile workers' priority is whatever Wine makes of Win32's lowest priority [inferred] |
| VED11 | DXVK's spin locks probe 200 times between yields (2,000 for the recursive lock), using `_mm_pause` on x86 and the `yield` instruction on ARM64 (`sync_spinlock.h`). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Threads and locks" | link 14; new: under FEX an x86-64 DXVK's `_mm_pause` is emulated, an ARM64EC one uses `yield` [inferred] |
| VED12 | DXVK's device, Direct3D 11 immediate context, swap chain and Direct3D 9 device destructors return early when `RtlDllShutdownInProgress` says the process is exiting, because their worker threads are already gone. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Threads and locks" | link 14; new |
| VED13 | `DXVK_LOG_LEVEL` takes `trace`, `debug`, `info` (the default), `warn`, `error` and `none` (`Logger::getMinLogLevel()`, the same six in 2.4.1); each line carries a prefix such as 'info:  ' or 'warn:  '. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Logging" | link 14; corrects D14.31, which lists five levels and leaves out `trace` |
| VED14 | Under Wine DXVK writes its log through ntdll's `__wine_dbg_output`; it writes a file `<exe>_<component>.log` only when `DXVK_LOG_PATH` names a folder (or, outside Wine, always), `DXVK_LOG_PATH=none` disables files, and on Windows without Wine it writes nothing to stderr. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Logging" | link 14; agrees with D14.31 |
| VED15 | DXVK reads user options from `$DXVK_CONFIG_FILE`, else `dxvk.conf` in the working directory, then the `;`-separated `DXVK_CONFIG`; built-in profiles match the executable path by case-insensitive extended regular expression, Steam Deck profiles first when `SteamDeck=1`, and log 'Found built-in config:'. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "The config store" | link 14; adds to D14.30 and S14.3 |
| VED16 | DXVK's `Config::merge()` inserts without overwriting, so the configuration merged first wins; a `Tristate` option forces a detected default only when the user set True or False. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "The config store" | link 14; agrees with L14.16: a user `DXVK_CONFIG` entry overrides GTA V's built-in profile |
| VED17 | DXVK's issue forms disable blank issues and require the tick 'I have not copy-pasted an LLM-generated response into the description.'; the bug form asks for GPU, driver, Wine version, DXVK version, an apitrace and a full Proton or Wine log. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 7 | link 14; adds to D14.34 and B14.7: what the owner's report of the four slips must carry |
| VED18 | DXVK's CI (`artifacts.yml`, `test-build-windows.yml`) builds on every push and pull request and runs no tests: green CI means it compiles. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), section 7 | link 14; new: a CI artifact (D14.42) is untested by DXVK itself |
| VED19 | One DXVK class holds a `std::thread` rather than `dxvk::thread`: `DxvkDescriptorCopyWorker` (`dxvk_descriptor_worker.h`); every other shared thread or lock uses the `dxvk::` types. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Invariants" | link 14; new |
| VED20 | A DXVK app profile is an entry in `g_profiles` in `src/util/config/config.cpp`, committed as `[util] …` with a comment naming the game; an info-level log then shows 'Found built-in config:' and its options. | [doc] | report | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "How to change it" | link 14; adds to D14.30: the way to propose an Enhanced profile, if one is ever found needed |
| VED21 | The note's check for which Vulkan DLL DXVK loaded and which version ran is `DXVK_LOG_LEVEL=info`, filtering lines that begin 'info:  DXVK' or 'info:  Vulkan'. | [doc] | report | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "How to check" | link 14; adds to S14.1 and B14.1 |
| VED22 | DXVK's ARM64EC work came in autumn 2026 (cross file and CI 17 Sep; hot-patch marks 20 Aug and Nov; architecture detection and NEON 20 Nov); the 64-bit package folder was `x86/` only between `1015c599` (17 Sep) and `9e57fa0b` (21 Nov), so the 3.1.1 and 3.2 tags both ship `x64/`. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "In flux at the pin" | link 14; new: a package script for B14.5 can copy from `x64/` and `arm64x/` |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VEL1 | The first info-level DXVK run on the phone (S14.1) settles which DXVK version GameNative unpacked, which D14.15 could only infer: the 'DXVK:' line comes before any device line. | VED6, VED13, VED21, D14.15, S14.1 | link 14; adds to O14.2 and C14.10 |
| VEL2 | A `dxvk.conf` or `DXVK_CONFIG` entry for GTA V beats the built-in 'GTA V performance issues' profile, so an A/B of `d3d11.cachedDynamicResources` must state the user value on both arms. | VED15, VED16, D14.30, L14.16 | link 14; refines L14.16 |
| VEL3 | Whether the compile workers run truly in the background on the phone depends on how Wine maps `THREAD_PRIORITY_LOWEST` to Linux; D14.18's 'lowest priority' is the Win32 request, not a measured scheduling class. | VED10, D14.18 | link 14; qualifies L14.8 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VEO1 | What scheduling priority DXVK's compile workers get on the phone under GameNative's Wine (nice value or class of the `dxvk-shader-*` threads) | During a GTA V session, `adb shell ps -T -o tid,ni,cls,name -p <wine pid>` and look at the DXVK worker threads | the phone, wireless adb | Whether shader compiles can steal time from the game's main thread and dxvk-cs (L14.8) |

## Corrections found

- VED13: D14.31 says `DXVK_LOG_LEVEL` takes none, error, warn, info or debug; DXVK also takes `trace` (`Logger::getMinLogLevel()`, at the pin and in 2.4.1). The rest of D14.31 stands.

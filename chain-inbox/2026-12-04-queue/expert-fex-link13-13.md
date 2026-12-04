# expert/fex, link 13: the classes of real FEX fixes, the two checklists, and the folder's index

> **Slice:** `expert-fex-link13-13` · **Prefix:** `WG` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 10 of 13 data lines

These sections classify 176 FEX fixes of 2025–2026 and give the checklists for a private FEX patch and for the facts of an upstream report the owner writes. The most useful fact for the phone is in the folder's index and was re-read in FEX's source: FEX converts every boolean option from text with `strtoull`, so a value written as `true` reads as false; any `FEX_*` variable or FEX JSON value in a GameNative container must be `1` or `0`. The taxonomy adds that Wine hides FEX's Windows-module mistakes inside its own handlers, so they tend to look like slowness rather than crashes, and that 14 of 21 Windows-module fixes are from May 2026 or later.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.10 A syscall fix: 32-bit ftruncate (c7b6231cd, 26 Feb 2026) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.10 | nothing new: a Linux-mode syscall fix (FEX-2603), off the phone's Wine path; its lesson on widths is WGD3 | — |
| 4. A taxonomy of real fixes, 2025–2026 | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 4 | WGD1, WGD2, WGD3, WGL1 | D8.15 |
| 5. Checklist: a private FEX patch for the owner's build | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 5 | WGD4 | — |
| 6. Checklist: the facts for an upstream bug report the owner writes | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 6 | WGD5 | — |
| Invariants | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), "Invariants" | nothing new: its five invariants restate WFD11, WFD13, WFD16 (`expert-fex-link13-12`) and FEX's AI rule | — |
| Pitfalls | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), "Pitfalls" | WGD6 | — |
| How to change it | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), "How to change it" | nothing new: how to refresh the note | — |
| How to check | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), "How to check" | nothing new: `git show` and the test files of section 3, read in `expert-fex-link13-12` | — |
| In flux at the pin | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), "In flux at the pin" | nothing new: the synchronous-fault rework and MinGW tests are WCD26, WDD8 | — |
| Terms | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), "Terms" | nothing new: a glossary | — |
| Not covered | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), "Not covered" | nothing new: review culture and pre-2025 fixes, no phone fact | — |
| The files | [expert/fex/README](../../expert/fex/README.md), "The files" | WGD7 | D13.16 |
| By symptom on the phone | [expert/fex/README](../../expert/fex/README.md), "By symptom on the phone" | WGD8, WGL2, WGO1 | — |
| Facts that hold across the folder | [expert/fex/README](../../expert/fex/README.md), "Facts that hold across the folder" | WGD9, WGD10, WGD11 | — |
| How these files were checked | [expert/fex/README](../../expert/fex/README.md), "How these files were checked" | WGD12, WGD13 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WGD1 | Of FEX's 356 non-merge commits from 1 Jan 2025 to the pin `efe2bb7c6` whose title contains "fix", 264 remain after build, format, CI, typo, warning and test-only titles are removed, and 176 sort into fourteen classes: Windows modules 21, operand size and prefixes 20, Linux syscalls 20, vectors 18, x87 15, caches 14, JIT internals 13, address space 11, CPUID 11, TSO and atomics 8, SMC 7, signals 6, flags 6, thunks 6. Fixes titled without "fix" are not counted. | [inferred] (the classification); [doc] (the 356) | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 4 | link 13; where FEX faults have clustered |
| WGD2 | Examples of FEX Windows-module fixes: `a69539e58` (1 Jan 2026, FEX-2601) a wrong `RtlWaitOnAddress` signature caused "loops of segfaults that wine handled behind the scenes"; `154ff43d7` FEX allocations in the low 4 GB starved a game's LuaJIT; `71444c94b` the termination race. 14 of the class's 21 fixes are from May 2026 or later. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 4 | link 13; a FEX Windows-module bug can show only as slowness under Wine |
| WGD3 | Other FEX fix classes with a phone-path example: CPUID must act as an instruction fence ("common practice for games", `00f8181c3`, Apr 2025, FEX-2505); ARM64EC inline SMC missed when two blocks share a page (`573d0858a`, Jul 2025, FEX-2508); a wrong `FP_XSTATE_MAGIC` without AVX could crash Wine's context saving in ntdll (`1fe17d55d`, Jul 2025); 32-bit widths at the WOW64 boundary (`07a51e7f6`). | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 4 | link 13; all but `07a51e7f6` are in every 2611-gn build |
| WGD4 | The note's checklist for a private FEX patch: it is marked AI-written, private and not for upstream; its version string carries a private suffix (FEX's version comes from `git describe` unless `OVERRIDE_VERSION` is set); its base (FEX-2611, 2611.1 or main) is named; a code-generation change bumps `FormatVersion`; a new option sets `AffectsCodeGen`; both Windows DLLs build with llvm-mingw; and it gets one run on the phone from a cool start. | [doc] | report | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 5 | link 13 (link 4); the form any F7 FEX patch would take; none is planned (C13.5) |
| WGD5 | The facts the note lists for an upstream FEX report the owner writes: the launcher's FEX build name and the upstream `git describe` it reports (CPUID leaf 0x40000001), its downstream patches and whether upstream FEX-2611, 2611.1 or main reproduces the fault; ARM64EC or WOW64; Proton, Wine and the GPU driver; the one switch that changes the result; the CPU part as FEX names it ("Oryon-1" for Qualcomm part 0x001); a cool start; logs without personal details; nothing from the game. | [doc] | report | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 6 | link 13 (link 9); the FEX counterpart of the WineHQ and GameNative reports (B13.5, B8.3) |
| WGD6 | FEX pitfall: a private patch written for 2025 FEX can build at the pin and still be wrong if it lacks the `AffectsCodeGen` field or predates the November 2026 synchronous-fault path. | [inferred] | report | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), "Pitfalls" | link 13 |
| WGD7 | On the owner's phone FEX runs inside GameNative's Wine as two Windows modules, `libarm64ecfex.dll` (64-bit code, ARM64EC) and `libwow64fex.dll` (32-bit code, WOW64); FEX's Linux user-mode side (FEXInterpreter, FEXServer, thunks) is not on that path but shares the core. | [doc] | src | [expert/fex/README](../../expert/fex/README.md), "The files" | link 13; true for the normal container; GameNative's anti-cheat mode uses FEX's Linux mode (D13.51) |
| WGD8 | FEX converts every integer and boolean option from text with `strtoull` (`FEXCore::StrConv::Conv`, `FEXCore/Source/Common/StringConv.h`), and its JSON loader reads option values as text (`json_getValue` in `Source/Common/Config.cpp`), so a value written `true` reads as 0, false; only `1` turns a boolean option on. | [doc] | src | [expert/fex/README](../../expert/fex/README.md), "By symptom on the phone" | link 13 (link 17); a `FEX_TSOENABLED=true` typed in a container, or a FEX file with `true`, silently turns the option off |
| WGD9 | Under Wine FEX turns SVE off, so AVX always runs on 128-bit Neon (`Source/Windows/Common/CPUFeatures.cpp`). | [doc] | src | [expert/fex/README](../../expert/fex/README.md), "Facts that hold across the folder" | link 13; with WCD34; the 8 Elite has no SVE either (D13.23) |
| WGD10 | A FEX disk code cache is tied to its format version: one written by FEX-2611 is not reused by a later build. | [doc] | src | [expert/fex/README](../../expert/fex/README.md), "Facts that hold across the folder" | link 13; with WED21, WDD7 |
| WGD11 | Extended volatile-metadata entries that give only a range or only a module add to an image's own metadata and change nothing in an image without it (upstream FEX at the pin). | [doc] | src | [expert/fex/README](../../expert/fex/README.md), "Facts that hold across the folder" | link 13; with WCD20; GameNative's build may differ (WEL2) |
| WGD12 | Each file of `expert/fex/` was written from the pinned FEX tree (`efe2bb7c6`) and then checked claim by claim by an independent second reader; file 05 had a second full pass. Statements not read in the source carry [inferred], [lead], [web], [doc] or [F7]. | [doc] | repo | [expert/fex/README](../../expert/fex/README.md), "How these files were checked" | link 13; why expert/fex lines enter the chain as [doc] |
| WGD13 | Two statements in `expert/fex/` about the phone's runs are older than the chain: file 09 section 6 says the Rockstar service ran on FEX defaults before patch 0006 (overturned by D8.16, L8.9), and the folder's claim that `FEX_SMCCHECKS=full` keeps write faults contradicts `kit/wine/README.md` (FEX's source agrees with the folder). The second reading did not catch the first. | [inferred] | repo | [expert/fex/README](../../expert/fex/README.md), "How these files were checked" | link 13 (link 8); see `expert-fex-link13-09`'s corrections |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WGL1 | On the phone a FEX Windows-module fault is likelier to show as a slow or stalled launcher than as a crash, since Wine absorbs FEX's faults in its own handlers; D8.15's slow service messages are of the shape the taxonomy predicts, though they were traced to SMC write faults, not to a FEX bug [inferred]. | WGD2, D8.15, WCD31 | link 13 (link 8) |
| WGL2 | Every FEX switch typed into a GameNative container (S13.5's `FEX_EXP_VOLATILE=1`, any TSO or SMC A/B) must use `1` and `0`: `true` silently means off. Whether GameNative's own preset writer uses numbers is unread (WGO1) [inferred]. | WGD8, S13.5, D8.16 | link 13 (link 17); a check before any FEX A/B |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| WGO1 | Whether GameNative 1.4.1 writes FEX values as `1`/`0` or as `true`/`false` in the container's FEX `Config.json`, the per-program files (`RockstarService.exe`) and its `FEX_*` variables | Read `FEXCoreManager.java` and `BionicProgramLauncherComponent.java` at v1.4.1 (the D8.16 sources), or the container's FEX files on the phone | desk; phone for the files | Whether GameNative's presets and its Stability file for the service do what their names say (D8.16, D17.21); a `true` would mean the option was off |

## Corrections found

None in these sections against their sources. Two older statements elsewhere in `expert/fex/` are listed in WGD13 and corrected in `expert-fex-link13-09`.

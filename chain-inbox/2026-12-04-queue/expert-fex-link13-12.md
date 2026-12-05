# expert/fex, link 13: what to watch on the phone's FEX path, and how FEX's developers make changes

> **Slice:** `expert-fex-link13-12` · **Prefix:** `WF` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 15 of 20 data lines

These sections turn FEX's 2026 history into watch items for the phone (per-module TSO exemptions, the volatile-metadata switch, cache formats, SMC under Wine, lock hangs, RDRAND on Oryon) and walk through nine real FEX commits. What they add to the chain is mostly which fixes a 2611-gn build has: SERIALIZE (FEX-2611) is in it, but its decoder row was too wide until `bfad5d692` (main only, 9 Nov), so a 2611-based FEX runs reserved group-7 encodings silently instead of raising an invalid-instruction fault; the SecuROM `repne bsf`/`bsr` decode, the WOW64 syscall-result fix and the SHUFPS lowering are main-only too. No section contradicts the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 9. What to watch on the phone's path | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 9 | WFD1, WFD2, WFL1 | D13.18, D13.12 |
| Invariants | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "Invariants" | WFD3 | — |
| Pitfalls | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "Pitfalls" | WFD4 | — |
| How to change it | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "How to change it" | nothing new: the steps to refresh the note at a new pin, no fact about the phone | — |
| How to check | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "How to check" | nothing new: `git show` and the counting commands of section 2 | — |
| In flux at the pin | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "In flux at the pin" | nothing new: its items are staged in `expert-fex-link13-11` (WED20, WED21, WED22, WED26) | — |
| Terms | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "Terms" | nothing new: a glossary (monthly tag, point release, AOT and disk cache, volatile metadata) | — |
| Not covered | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "Not covered" | nothing new: its lead on the launcher's build scripts and `.wcp` contents is WEO2 | — |
| 1. The model in one screen | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 1 | WFD5 | — |
| 2. Map: kind of change → files → tests → exemplar | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 2 | nothing new: an index of the walk-throughs, staged from sections 3.1–3.9 | — |
| 3.1 Supporting a new instruction: SERIALIZE (f256d97dd, 19 Oct 2026, and bfad5d692, 9 Nov) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.1 | WFD6, WFD7, WFL2 | — |
| 3.2 Fixing a decode: repne bsf and repne bsr (059a623b4, 11 Nov 2026) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.2 | WFD8 | — |
| 3.3 Fixing a flags bug: SHLD by the operand size (6646a5cc7, 25 Aug 2026) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.3 | WFD9 | — |
| 3.4 Adding a configuration option: HideHybrid (8bfa6b817, 1 Feb 2026; merge 217d039bb, #5277) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.4 | WFD10, WFD11 | — |
| 3.5 Adding an IR op: VXar (9d3c38866, 12 Jul 2026) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.5 | WFD12 | D13.23 |
| 3.6 Changing an IR op's properties: guest loads kept (4e1ad46b1, 29 Oct 2026; merge 46acbde3c, #6074) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.6 | WFD13 | — |
| 3.7 Changing code generation: SHUFPS with one source (604f0188f and 257703d10, 25 Nov 2026; merge 2498816b3, #6169) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.7 | WFD14, WFD15, WFD16 | D13.18, D13.19 |
| 3.8 Adding an assembly test: single-source SHUFPS (b5a4954f2, 26 Nov 2026) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.8 | WFD17, WFD18 | — |
| 3.9 A Windows-module fix: WOW64 syscall results (07a51e7f6, 20 Nov 2026) | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.9 | WFD19, WFD20 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WFD1 | FEX's watch list for Wine ARM64EC and WOW64 on a Snapdragon 8 Elite (note of 3 Dec 2026): per-module TSO exemptions that may do nothing upstream; the volatile-metadata switch (dead in FEX-2611, live in 2611.1); the November synchronous-fault rework and cache bump (main only); SMC under Wine (#6197, #6185, #6107, #6023, #6022); lock hangs (#6073, `71444c94b`); RDRAND on Oryon; RLIMIT_DATA and the L1/L2 cache defaults; and the next release. | [inferred] | report | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 9 | link 13; the items are staged one by one in `expert-fex-link13-09` and `-11` |
| WFD2 | No FEX-2612 tag existed at FEX's pin (2 Dec 2026); the newest tags were FEX-2611 (5 Nov) and FEX-2611.1 (11 Nov). | [doc] | src | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), section 9 | link 13; agrees with D13.18 (FEX-2612 not out on 2 Dec) |
| WFD3 | A FEX monthly tag is a main commit and a point release is not: `git describe` on main never shows a `.1` release, and a fix in a `.1` has a different hash on main (for example `0ec72ac1a` in FEX-2611.1 is `feee41a76` on main). | [doc] | src | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "Invariants" | link 13; a gn build's `git describe` (WDD14) names its base only if read against the right branch |
| WFD4 | FEX pitfalls for dating a fix: the FEX-2611.1 notes say only "FEX Release FEX-2611.1", so its content shows only in `git log FEX-2611..FEX-2611.1`; an option's existence is no proof it works (`VolatileMetadata` before `feee41a76`; range-only `ExtendedVolatileMetadata` entries); timings across builds with caches on are not comparable. | [doc] | report | [expert/fex/11](../../expert/fex/11-bleeding-edge-2026.md), "Pitfalls" | link 13; applies to any FEX A/B on the phone |
| WFD5 | FEX's own change pattern: one concern per commit, the regenerated expectations as a separate "InstcountCI: Update" commit; the commit message carries the x86 semantics; a bug fix usually comes with a test that fails without it; generated code is pinned by the InstructionCountCI JSON and by `FormatVersion`, which `CodeSizeValidation` refuses to leave unchanged when a listing changes. | [doc] | report | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 1 | link 13; what a private F7 FEX patch must follow to rebase cleanly; FEX accepts no AI-written code upstream |
| WFD6 | FEX `f256d97dd` (19 Oct 2026, in FEX-2611 and 2611.1, merge `d7b8e1497`, #6043) adds SERIALIZE: CPUID leaf 7 bit 14 set, the group 7 `/5` decoder row bound to `SerializeOp` (an instruction fence plus a store fence), `FormatVersion` 31 → 32. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.1 | link 13; every 2611-gn build tells x86 code SERIALIZE exists |
| WFD7 | `f256d97dd` bound the whole group 7 `/5` row, so reserved encodings next to SERIALIZE ran silently; `bfad5d692` (9 Nov 2026, "Ensure serialize isn't covering too much of the instruction space") narrows it through the second-level ModRM tables and returns `UNIMPLEMENTED_INST` for the reserved encodings. `bfad5d692` is on main only, in no release tag at the pin. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.1 | link 13; a FEX-2611 or 2611.1 build executes those reserved encodings instead of faulting |
| WFD8 | FEX `059a623b4` (11 Nov 2026, main only) decodes `repne bsf` and `repne bsr` as BSF and BSR; before it they decoded as invalid. Its message: "Turns out this is used in the wild by SecuROM. Helps get #6124 further, but doesn't quite fix the game." | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.2 | link 13; copy-protection code paths a 2611-gn build still faults on |
| WFD9 | FEX `6646a5cc7` (25 Aug 2026, in FEX-2609 and later) fixes SHLD's carry flag for a shift equal to the operand size: double-wide shifts are undefined only when the shift is greater than the operand size (`CalculateFlags_ShiftLeftImmediate` with `DoubleWide`, `FEXCore/Source/Interface/Core/OpcodeDispatcher/Flags.cpp`). | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.3 | link 13; in every 2611-gn build |
| WFD10 | FEX's `HideHybrid` (`8bfa6b817`, 1 Feb 2026, message "Required for Denuvo?"; FEX-2603) defaults to true from its first commit; when set, `CPUIDEmu::SetupHostHybridFlag()` clears the hybrid flag and gives every core core 0's MIDR. At the pin it is marked `"AffectsCodeGen": "false"`. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.4 | link 13 (link 10); Denuvo-protected x86 code on the phone sees one uniform core type |
| WFD11 | Since `8ccc8dab4` (#5865, 28 Aug 2026, FEX-2609) every FEX option must carry `AffectsCodeGen`, and `FEXCore/Scripts/config_generator.py` asserts "All config options must be marked if they affect codegen."; an option that changes generated code enters the disk-cache key. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.4 | link 13; a private option patch written for an older FEX fails the build without the field |
| WFD12 | FEX's `VXar` IR op (`9d3c38866`, 12 Jul 2026, FEX-2608) is used for SHA1NEXTE only when the host supports SVE128 (`CTX->HostFeatures.SupportsSVE128` in `Crypto.cpp`). | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.5 | link 13; never taken on the phone: the 8 Elite lacks SVE (D13.23) and FEX forces SVE off under Wine (WCD34) |
| WFD13 | FEX `4e1ad46b1` (29 Oct 2026; merge `46acbde3c`, #6074; in FEX-2611 and 2611.1) marks guest load ops `"HasSideEffects": true` in `IR.json` (`LoadMem`, `LoadMemTSO`, `VLoadVectorMasked` and others), so the dead-flag pass no longer removes a load that can fault; HotSpot's C1 null checks rely on that fault. | [doc] | report | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.6 | link 13; in every 2611-gn build |
| WFD14 | FEX `604f0188f` (25 Nov 2026, by K1r0h, main only; merge `2498816b3`, #6169) lowers SHUFPS with both sources the same register and 32-bit elements as PSHUFD (`SHUFOpImpl`, `FEXCore/Source/Interface/Core/OpcodeDispatcher/Vector.cpp`); its message justifies it with same-register SHUFPS counts from a real executable and the hot block they formed "under FEX on Android". | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.7 | link 13; refines D13.18, D13.19: the upstream half of the FEX-xla shuffle work, not in any gn build |
| WFD15 | The SHUFPS change's companion `257703d10` (109 files) moves `FormatVersion` from 47 to 48 and every InstructionCountCI JSON's `BinaryCacheVersion` with it. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.7 | link 13; with WDD7: one of the bumps between 43 (2611.1) and 52 (pin) |
| WFD16 | FEX's `CodeSizeValidation` prints "InstcountCI results have changed but the FEXCore::DiskCache::FormatVersion hasn't been updated!" and deletes the update file when listings change without a version bump (`Source/Tools/CodeSizeValidation/Main.cpp`). | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.7 | link 13 |
| WFD17 | FEX's behaviour test for the SHUFPS change, `unittests/ASM/FEX_bugs/shufps_single_source.asm` (`b5a4954f2`, 26 Nov 2026), loads sixteen YMM registers from random data and needs `"HostFeatures": ["AVX"]`; its expected values come from x86 hardware. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.8 | link 13 |
| WFD18 | A FEX assembly test generated by running FEX proves nothing (the harness compares against the header), and a test whose host features the runner lacks counts as a pass. | [inferred] | report | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.8 | link 13; with WDD5 |
| WFD19 | FEX `07a51e7f6` (20 Nov 2026, "Fixes #6145") changes `WowSyscallHandler::HandleSyscallImpl` (`Source/Windows/WOW64/Module.cpp`) to keep `ReturnRIP`, `ReturnRSP` and `ReturnRAX` as `uint32_t` and to cast the results of `WineUnixCall` and `Wow64SystemServiceEx` to `uint32_t`; its message: "in some cases it can return garbage in the upper-bits. In particular the UnixCalls are a bit weird." No test was added. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.9 | link 13; with WCD8: main only, not in a 2611-gn build |
| WFD20 | FEX's Windows-module fixes ship with no run-time test, since the MinGW tests that would cover them are only built in CI. | [doc] | src | [expert/fex/12](../../expert/fex/12-recipes-and-pitfalls.md), section 3.9 | link 13; with WDD8, WDL1 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WFL1 | Every watch item on the phone's FEX path depends on which build runs: the TSO-range and volatile-metadata switches behave differently in FEX-2611, 2611.1, GameNative's gn series and the pin. So no FEX option A/B in GTA V's container means anything until the container's FEX build is read (O13.5, WEO2) [inferred]. | WFD1, WFD4, WED25, WCD23, O13.5 | link 13; a precondition for any S13.5-style test |
| WFL2 | A protected Windows program that probes reserved group-7 encodings for an invalid-instruction fault sees none on a 2611-based FEX (they run as SERIALIZE), and SecuROM's `repne bsf`/`bsr` faults; both are fixed only on main. Neither is shown to matter for GTA V; they are candidates if a protected launcher dies on an illegal instruction [inferred]. | WFD7, WFD8, WED20 | link 13 (link 8) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

None new: the missing data these sections point to (the phone's FEX build and its patches) is WEO2 and O13.5.

## Corrections found

None.

# expert/fex, link 13: how FEX decodes x86 code and chooses memory ordering, and the tail of its configuration file

> **Slice:** `expert-fex-link13-02` · **Prefix:** `VV` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 13 of 15 data lines

These sections say how FEX turns the game's x86 code into its own code, and which of its settings decide memory ordering, self-modifying-code checks and timers on the phone. Three things matter for GTA V: `TSOEnabled` does not order the string copies (`MemcpySetTSOEnabled` does), `SMCChecks=full` adds a check before every instruction, and in the Windows module RDTSCP and RDPID are not slow, they are missing unless the kernel fills `TPIDRRO_EL0`. The last overturns the chain's L13.17.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How to change it | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "How to change it" | nothing new: adding an option or an erratum, for private builds | — |
| How to check | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "How to check" | nothing new: `FEXGetConfig` is a Linux tool, with no counterpart in the phone's ARM64EC module | — |
| In flux at the pin | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "In flux at the pin" | VVD1 | D13.20 |
| Terms | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "Not covered" | nothing new: its lead on the Fold 7's part number is answered in slice `expert-fex-link13-01` | — |
| 1. The model in one screen | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 1 | VVD2 | D2.9 |
| 2. Map | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 2 | nothing new: file sizes and roles | — |
| 3.1 The tables | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 3.1 | nothing new: how the decode tables are built | — |
| 3.2 One instruction: DecodeInstructionImpl() | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 3.2 | VVD3 | — |
| 3.3 Blocks and multiblocks: DecodeLoop() | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 3.3 | VVD4, VVD5 | D7.7 |
| 4.1 The translation loop | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.1 | VVD6 | D8.17 |
| 4.2 The register cache and block boundaries | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.2 | nothing new: guest values cross blocks only through fixed registers or the context | — |
| 4.3 Operands, sizes and addressing | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.3 | VVD8 | — |
| 4.4 Choosing TSO ordering per access | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.4 | VVD7, VVD8, VVD9 | D13.57, S13.5 |
| 4.5 Flags, as the dispatcher produces them | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.5 | nothing new: the flag layout and the acid-test bugs (a debug option, off by default) | — |
| 4.6 Control flow and special instructions | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.6 | VVD10, VVD11, VVD12 | D13.20, L13.17 |
| 4.7 Strings, locks, x87 and vectors: which file | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.7 | VVD13, VVD14 | — |
| Invariants | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "Invariants" | VVD15 (I8); I7 is VVD4; the rest are internal rules | — |
| Pitfalls | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "Pitfalls" | nothing new: P9 is VVD8; the rest are decoder bug classes with their fixes | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VVD1 | FEX `2d4f40bf7` (2 Nov 2026), which reads the core number from `TPIDRRO_EL0`, is in FEX-2611.1. In the Windows modules `SupportsCPUIndexInTPIDRRO` is set from the Unix library's check (`FEXUnixLib_CheckSupportsTPIDRRO_CPUHandler()` in `Source/Windows/UnixLib/FEXUnixLib.cpp`), not from Linux's own front end. | [doc] | src | [expert/fex/01](../../expert/fex/01-tree-build-config.md), "In flux at the pin" | link 13; refines D13.20 for the ARM64EC module |
| VVD2 | FEX uses its 256-bit AVX table only when the host has both AVX support and SVE256 (`Decoder::Decoder()` in `Frontend.cpp`); otherwise every VEX instruction goes through `VEXTableOps_AVX128` and `AVX_128.cpp`, which splits 256-bit work into two 128-bit halves. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 1 | link 13; on the phone SVE is forced off (slice `expert-fex-link13-01`), so GTA V's AVX always takes the 128-bit path; agrees with D2.9 |
| VVD3 | A LOCK prefix on an instruction whose table row lacks `FLAGS_SUPPORTS_LOCK` decodes as unimplemented (SIGILL with `X86_TRAPNO_UD`); a handler that forgets the lock is logged as "Missing LOCK HANDLER". | [doc] | report | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 3.2 | link 13; the two messages to look for in a FEX log after an unexplained crash |
| VVD4 | Multiblock follows a branch only to a target at or above the compile unit's entry and less than 4 pages (`FEX_PAGE_SIZE * 4`) past the branch, and under ARM64EC never into code `RtlIsEcCode()` reports as native ARM64. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 3.3 | link 13; what Multiblock on (C7.3) buys: loops compiled whole when entered at their head |
| VVD5 | A compile unit stops at `MaxInst` instructions (default 5000) or a decode buffer of 0x10000 bytes (`DefaultDecodedBufferSize` in `Frontend.h`). | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 3.3 | link 13 |
| VVD6 | With `SMCChecks` full (or a block marked for full detection), FEX emits before each guest instruction a CRC32 of its bytes and a compare (`_ValidateCode`), with an exit that drops the compiled code if the bytes changed (`GenerateIR()` in `Core.cpp`). The default, mtrack, adds no inline check. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.1 | link 13; the cost of Denuvo's `FEX_SMCCHECKS=full` (D8.17) is paid on every instruction of every program that gets the variable [inferred] |
| VVD7 | Volatile metadata (`AddForceTSOInformation()`) changes ordering per decoded block only when the whole block lies inside one registered range and holds at least one listed instruction: the listed instructions get ordering forced on, every other instruction of that block forced off. A block that crosses a range edge, or holds no listed instruction, follows the global TSO options. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.4 | link 13; how `VolatileMetadata` (default on) relaxes TSO for code built with it |
| VVD8 | Accesses whose base or index is RSP (`MemoryAccessType::DEFAULT`) are never ordered (`IsNonTSOReg()`), even when TSO is forced on. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.4 | link 13; a data race through a stack slot is not covered by any TSO preset |
| VVD9 | REP MOVS and REP STOS become single `_MemCpy` and `_MemSet` ops whose ordering the back end takes from `MemcpySetTSOEnabled` (`IsMemcpyAtomicTSOEnabled()` in `JIT/MemoryOps.cpp`), not from `TSOEnabled`; nothing in `FEXCore/Source/` reads the op's own `IsAtomic` operand. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.4 | link 13; FEX's default leaves string copies unordered even with TSO on; F7 Wine patch 0009 sets `FEX_MEMCPYSETTSOENABLED=1` with the other three |
| VVD10 | In the ARM64EC and WOW64 modules INT 0x2E is a system call, and INT 0x81 returns the ARM counter CNTVCT in RAX, which recent Windows uses for `QueryPerformanceCounter`. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.6 | link 13; a Windows game's timer reads the ARM counter directly, without a system call |
| VVD11 | RDTSC reads the ARM cycle counter; with `SmallTSCScale` on (the default) FEX shifts it left until its rate reaches 1 GHz (`TSC_SCALE_MAXIMUM`, `Core.cpp` and `OpcodeDispatcher.cpp`). | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.6 | link 13; RDTSC ticks in steps of a power of two on a counter slower than 1 GHz [inferred] |
| VVD12 | On a host that is not Linux (the ARM64EC and WOW64 modules) without `SupportsCPUIndexInTPIDRRO`, RDTSCP and RDPID are unimplemented (`RDTSCPOp()`, `RDPIDOp()` raise #UD), and CPUID clears their bits (`SUPPORTS_RDTSCP`, `SUPPORTS_RDPID` in `CPUID.cpp`). On Linux there is a slower system-call path. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.6 | link 13; corrects L13.17 |
| VVD13 | FEX chooses 80-bit soft-float x87 or reduced 64-bit x87 once, when the decoder is built (`X87F80Ops` or `X87F64Ops` from `X87ReducedPrecision`, default off). | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.7 | link 13; GameNative's Stability preset keeps full precision (D8.16) |
| VVD14 | REP string instructions are not partially faulting: a fault inside a REP MOVS or STOS does not leave RCX, RSI and RDI at the faulting element ("FEX doesn't support partial faulting REP instructions"). | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), section 4.7 | link 13; anti-tamper or guard-page code that resumes a REP after a fault can misbehave [inferred] |
| VVD15 | `Is64BitMode` is fixed for the process; code that switches CS between 32-bit and 64-bit segments at run time is not supported. | [doc] | report | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "Invariants" | link 13 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VVL1 | In the phone's Wine, unless Android's kernel fills `TPIDRRO_EL0`, the game sees no RDTSCP or RDPID in CPUID and gets #UD if it runs them anyway; there is no slow path. A game that checks CPUID falls back to RDTSC or a system call. | VVD12, VVD1, D13.20 | link 13; replaces L13.17's "slow path" |
| VVL2 | Exact x86 ordering needs both `TSOEnabled` and `MemcpySetTSOEnabled`: string copies are ordered only by the second. That is why patch 0009 gives the launcher all four TSO settings, and why a preset that turns only `TSOEnabled` on is not the exact ordering. | VVD9, VVD8, D8.16 | link 13 |
| VVL3 | `FEX_SMCCHECKS=full` costs a check on every instruction, so it belongs only on the programs that need it (Denuvo's), not on the whole container. | VVD6, D8.17 | link 13; method [inferred] |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VVO1 | Whether the phone's FEX reports RDTSCP and RDPID in CPUID (that is, whether Android's kernel fills `TPIDRRO_EL0` for it) | Add the two CPUID bits (leaf 0x80000001 EDX bit 27; leaf 7 ECX bit 22) to the DirectX 12 probe's CPU line and run it once | The phone, a probe rebuild | Whether L13.17's inference holds, and whether a game that requires RDTSCP can run at all |

## Corrections found

| Line | Says | The source says |
|---|---|---|
| L13.17 | On this phone RDTSCP and RDPID "keep FEX's slow path" | The phone runs FEX's ARM64EC module, where without `SupportsCPUIndexInTPIDRRO` both instructions are unimplemented and hidden from CPUID; the slow system-call path exists only on Linux hosts (VVD12) |

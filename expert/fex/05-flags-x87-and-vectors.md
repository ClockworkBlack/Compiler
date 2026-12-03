# FEX flags, x87 and vectors: EFLAGS on NZCV, the two x87 engines, SSE to AVX2, and what CPUID tells the guest

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand, diagnose and configure FEX; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** a game computes wrong numbers, wrong physics or wrong comparisons under FEX; a branch goes the wrong way after an arithmetic instruction; an old game's x87 maths is slow or inaccurate; you have to decide on `X87ReducedPrecision`; an AVX path behaves differently from SSE; a game picks a code path from CPUID and you need to know what FEX reports.
> **Read first:** [04](04-arm64-jit-backend.md) for the registers that hold the flags and vectors; [03](03-ir-and-passes.md) for the flag-elimination pass.
> **Covers:** `FEXCore/Source/Interface/Core/OpcodeDispatcher/Flags.cpp`, the flag parts of `FEXCore/Source/Interface/Core/OpcodeDispatcher.h`, `X87.cpp`, `X87F64.cpp`, `Vector.cpp`, `AVX_128.cpp`, `Crypto.cpp` (all in `FEXCore/Source/Interface/Core/OpcodeDispatcher/`), `FEXCore/Source/Interface/IR/Passes/x87StackOptimizationPass.cpp`, `FEXCore/Source/Interface/Core/Interpreter/Fallbacks/`, `FEXCore/Source/Common/SoftFloat.h`, the FPCR parts of `FEXCore/Source/Interface/Core/ArchHelpers/Arm64Emitter.cpp` and `FEXCore/Source/Interface/Core/JIT/MiscOps.cpp`, `FEXCore/Source/Interface/Core/JIT/EncryptionOps.cpp`, `FEXCore/Source/Interface/Core/CPUID.cpp` and `.h`, `docs/CPUID.md`, `Source/Common/HostFeatures.cpp`, and the history of these since January 2026.

## 1. The model in one screen

```
x86 EFLAGS            where FEX keeps it                                 when it is exact
OF SF ZF CF   ->  host NZCV (V C Z N), CF stored INVERTED at block ends   always, in NZCV
PF            ->  pinned GPR holding the raw result byte; parity is       computed only when read
                  computed on read (popcount of low 8 bits)
AF            ->  pinned GPR holding src1^src2; bit 4 of (AF ^ PF raw)    computed only when read
DF            ->  context byte holding 1 or -1                            always
TF, others    ->  context bytes                                           always
full EFLAGS   ->  GetPackedRFLAG() in the JIT (PUSHF); outside it          on PUSHF, signals, gdb
                  ReconstructCompactedEFLAGS()
```

- **Flags.** x86's four arithmetic flags map one to one onto ARM's NZCV, so most arithmetic sets flags with one host instruction. The mismatch is carry after subtraction: ARM's carry means "no borrow", x86's means "borrow". FEX tracks whether NZCV's C is currently inverted (`CFInverted`) and normalises it to inverted at every block boundary (`CFInvertedABI`). PF and AF are lazy: FEX stores the inputs and computes the flag only when something reads it.
- **x87.** By default x87 is exact: 80-bit values in 128-bit vector registers, each arithmetic op a call into a soft-float handler (SoftFloat-3e, with cephes quad-precision routines for transcendentals). `X87ReducedPrecision` swaps the whole decoder table for one that uses host doubles: much faster, but 53-bit mantissas, no precision control and fewer exceptions.
- **Vectors.** SSE to SSE4.2 run on NEON. AVX and AVX2 run either on 256-bit SVE (only when the host has SVE2 with 256-bit vectors) or, on every other host including the Fold 7's Oryon cores, as pairs of 128-bit NEON operations with the upper halves kept in the context (`AVX_128.cpp`).
- **MXCSR.** Rounding mode and FTZ go into FPCR; DAZ goes into FPCR.FIZ only with the AFP extension; exception flags are not kept.
- **CPUID.** CPUID tells the guest it is a "GenuineIntel" Skylake-family CPU, with the host's ARM core name as the brand string. AVX, AVX2, FMA3, BMI1 and BMI2 are reported together. AVX-512 is never reported.

## 2. Map

| Area | File | Entry symbols |
|---|---|---|
| Flag storage and carry inversion | `FEXCore/Source/Interface/Core/OpcodeDispatcher.h` | `IndexNZCV`, `CFInverted`, `CFInvertedABI`, `RectifyCarryInvert`, `FlushRegisterCache` |
| Flag calculation per instruction | `FEXCore/Source/Interface/Core/OpcodeDispatcher/Flags.cpp` | `CalculateFlags_ADC`, `CalculateFlags_SBB`, `CalculatePF`, `CalculateAF`, `LoadPFRaw`, `LoadAF`, `FixupAF` |
| Flag elimination pass | `FEXCore/Source/Interface/IR/Passes/RedundantFlagCalculationElimination.cpp` | `ReadsParity` (F1's file [03](03-ir-and-passes.md) covers the pass) |
| EFLAGS for the outside world | `FEXCore/Source/Interface/Core/Core.cpp` | `ReconstructCompactedEFLAGS` |
| x87 table choice | `FEXCore/Source/Interface/Core/Frontend.cpp` | `Decoder::Decoder`, `X87F64Ops`, `X87F80Ops` |
| x87, 80-bit | `FEXCore/Source/Interface/Core/OpcodeDispatcher/X87.cpp`, `FEXCore/Source/Interface/Core/Interpreter/Fallbacks/F80Fallbacks.h`, `FEXCore/Source/Common/SoftFloat.h`, `External/SoftFloat-3e`, `External/cephes` | `SoftFloatStateFromFCW`, `HandleX87Exception`, `X80SoftFloat` |
| x87, 64-bit | `FEXCore/Source/Interface/Core/OpcodeDispatcher/X87F64.cpp`, `FEXCore/Source/Interface/Core/JIT/VectorOps.cpp`, `FEXCore/Source/Interface/Core/Dispatcher/Dispatcher.cpp` | `X87FLDCWF64`, `ConvertNZCVToX87`, `EmitF64Sin`, `F64SinHandler` |
| x87 stack | `FEXCore/Source/Interface/IR/Passes/x87StackOptimizationPass.cpp` | `FixedSizeStack`, `ReducedPrecisionMode` |
| SSE, AVX on SVE256 | `FEXCore/Source/Interface/Core/OpcodeDispatcher/Vector.cpp` | `VZEROOp`, `RestoreMXCSRState`, `GetMXCSR` |
| AVX on 128-bit hosts | `FEXCore/Source/Interface/Core/OpcodeDispatcher/AVX_128.cpp` | `AVX128_LoadXMMRegister`, `AVX128_StoreXMMRegister`, `AVX128_VZERO`, `AVX128_Zext` |
| FPCR | `FEXCore/Source/Interface/Core/ArchHelpers/Arm64Emitter.cpp`, `FEXCore/Source/Interface/Core/JIT/MiscOps.cpp` | `FillSpecialRegs`, `SpillStaticRegs`, `DEF_OP(SetRoundingMode)`, `DEF_OP(PushRoundingMode)` |
| Crypto and bit ops | `FEXCore/Source/Interface/Core/JIT/EncryptionOps.cpp`, `FEXCore/Source/Interface/Core/JIT/ALUOps.cpp` | `DEF_OP(VAESEnc)`, `DEF_OP(PCLMUL)`, `DEF_OP(CRC32)`, `DEF_OP(PDep)`, `DEF_OP(Popcount)` |
| Host features | `Source/Common/HostFeatures.cpp`, `FEXCore/include/FEXCore/Core/HostFeatures.h` | `FetchHostFeatures`, `HandleErrata`, `OverrideFeatures` |
| CPUID | `FEXCore/Source/Interface/Core/CPUID.cpp`, `CPUID.h`, `docs/CPUID.md` | `CPUIDEmu::Function_01h`, `Function_07h`, `Function_4000_0000h`, `SetupHostHybridFlag` |

## 3. The carry inversion

**Where each flag lives [src].** `IndexNZCV()` in `OpcodeDispatcher.h` gives the bit of each x86 flag inside NZCV: OF at 28 (V), CF at 29 (C), ZF at 30 (Z), SF at 31 (N). NZCV is the host's own NZCV register while generated code runs. When the state is spilled it goes to `State.flags[24]` (`RFLAG_NZCV_LOC`) as a 32-bit word. PF's raw byte and AF's raw value live in two pinned host GPRs (x26 and x27 on Linux; [04](04-arm64-jit-backend.md) gives the full table and the ARM64EC differences).

**Why the inversion exists.** ARM's `subs` sets C to 1 when there was no borrow; x86's `sub` sets CF to 1 when there was. Converting after every compare would cost an instruction per compare. FEX keeps a compile-time bit, `CFInverted`, saying whether NZCV's C holds CF or its inverse at this point in the block [src]:
- subtraction and compare set it to inverted: `CalculateFlags_SUB` (SUB, CMP) sets `CFInverted = true` at every operand size; for 32- and 64-bit operands `CalculateFlags_SBB` calls `RectifyCarryInvert(true)` (8- and 16-bit SBB computes CF with `Select01` and `SetCFInverted`), and `SetCFDirect_InvalidateNZV` builds a carry with `0 - x`;
- addition sets it to not inverted: `CalculateFlags_ADD` sets `CFInverted = false` at every size ("Adds match between x86 and arm64"); for 32- and 64-bit operands `CalculateFlags_ADC` calls `RectifyCarryInvert(false)` and then `_AdcWithFlags`, but 8- and 16-bit ADC computes CF with `Select01` and `SetCFInverted`, so it leaves C inverted;
- conditional branches and selects read the bit and choose the condition code to match.

**The block-boundary rule [src].** `FlushRegisterCache()` calls `RectifyCarryInvert(CFInvertedABI)`, and `CFInvertedABI` is `true`: **at every block exit, NZCV's C holds the inverse of x86 CF**. `RectifyCarryInvert()` flips the bit with `_CarryInvert` (the FlagM instruction `cfinv`) when the host has FlagM and NZCV is not dirty, otherwise with `mrs`, an XOR of bit 29 and `msr`. `OpcodeDispatcher.h` has two comments about this convention that contradict each other (one says "current convention: NOT INVERTED", the other "FEX convention for CF at the end of blocks: INVERTED"): the code, `CFInvertedABI {true}`, is what holds.

**Initial state [src].** `CPUState()` sets `flags[RFLAG_NZCV_3_LOC] = 1 << (29-24)`: host C set, so guest CF is 0 at thread start.

**Reading the flags out [src].** `ReconstructCompactedEFLAGS()` in `Core.cpp` turns this into an x86 EFLAGS word for code outside the JIT: it XORs CF with 1, computes PF as the inverted popcount parity of `(pf_raw & 0xff)`, takes AF as bit 4 of `af_raw ^ pf_raw`, reads DF from the sign of its byte (it is stored as 1 or -1) and TF from bit 0 of its byte. Its callers are the signal delegator (`Source/Tools/LinuxEmulation/LinuxSyscalls/SignalDelegator.cpp`), the gdb server (`Source/Tools/LinuxEmulation/LinuxSyscalls/GdbServer.cpp`) and the Windows ARM64EC and WOW64 context code (`Module.cpp`). PUSHF does not use it: `PUSHFOp` in `OpcodeDispatcher.cpp` packs the flags inside the JIT with `GetPackedRFLAG()`.

**Example from the instruction-count tests [src].** `unittests/InstructionCountCI/Primary.json`, `add bl, cl`, run with FlagM and FlagM2 among its `DisabledHostFeatures` (8 instructions):

```json src=unittests/InstructionCountCI/Primary.json
"ExpectedInstructionCount": 8,
"eor x27, x6, x7",
"lsl w0, w6, #24",
"cmn w0, w7, lsl #24",
"add w26, w6, w7",
"bfxil x6, x26, #0, #8",
"mrs x20, nzcv",
"eor w20, w20, #0x20000000",
"msr nzcv, x20"
```

Line by line: AF raw is `src1 ^ src2`; the 8-bit add is done in the top byte so N, Z, C and V come out right; PF raw is the result; BL is written; the addition left C not inverted and the block ends here, so C (bit 29) is inverted by hand. The same entry in `unittests/InstructionCountCI/FlagM/Primary.json`, where FlagM is allowed, is 6 instructions: the last three become one `cfinv`.

## 4. Parity, auxiliary carry and the flag extensions

**PF is deferred [src].** `CalculatePF()` stores the result itself into `RFLAG_PF_RAW_LOC` (the pinned register). Only a reader, through `LoadPFRaw()`, computes parity, and `LoadPFRaw()` sets `CurrentHeader->ReadsParity` so later passes know the block needs it. The JIT's `DEF_OP(Parity)` is an `eor` cascade by 4, 2 and 1 (with `eon` when the inverted sense is wanted), then an `and` with 1 only when the op's `Mask` is set. `CPUState::pf_raw` starts at 1 so that PF reads as 0, the x86 reset state (`FEXCore/include/FEXCore/Core/CoreState.h`, which also asserts that `pf_raw` and `af_raw` sit next to each other so one `ldp` loads both); `unittests/ASM/FEX_bugs/InitialPFFlag.asm` expects EFLAGS 0x202 at start.

**AF is deferred [src].** `CalculateAF()` stores `Src1 ^ Src2` (folding constants). `LoadAF()` is `_Bfe(1, 4, AFraw ^ PFraw)`: because PF raw holds the result, bit 4 of `src1 ^ src2 ^ result` is the carry out of bit 3. `SetAFAndFixup()` stores a wanted AF value pre-XORed with PF raw so that `LoadAF()` gives it back (used by the BCD instructions in `OpcodeDispatcher.cpp`); `FixupAF()` does the same for a value already in the AF register but nothing in the pin calls it. **Invariant:** AF is read through the current PF raw, so a site that overwrites PF raw while AF must stay defined has to re-store AF; sites where x86 leaves AF undefined call `InvalidateAF()` instead (for example `CalculateFlags_Logical`).

**Which host features change the code [src].**

| Feature (`HostFeatures.h`) | What it changes | Where tested |
|---|---|---|
| FlagM | `cfinv` for carry flips; `rmif` to insert flags (`InsertNZCV`, `PreferRmif`); `setf8`/`setf16` for 8- and 16-bit N, Z, V (`DEF_OP(SetSmallNZV)`) | `unittests/InstructionCountCI/FlagM/` |
| FlagM2 | `axflag` for COMISS, UCOMISS and the 64-bit-mode FCOMI (`ComissFlags`, which passes `SupportsFlagM2 ? Invalid() : V_inv` to `DEF_OP(AXFlag)`; without FlagM2 the op is emulated with `csetm` and `ccmn`). `ConvertNZCVToX87` (64-bit-mode FCOM and FTST condition codes) emits `axflag` only with FlagM2 and otherwise ORs V into C and Z. The 80-bit FCOMI does not use NZCV from a host compare at all | same, `x87.json` |
| CSSC | scalar `cnt` for POPCNT (`DEF_OP(Popcount)`) | `unittests/InstructionCountCI/FlagM/Secondary_REP_CSSC.json` |

**Undefined flags [src].** Option `UndefinedFlagAcidTest` (default false, added in `651b94f43`, 19 Oct 2026) sets every flag an instruction leaves undefined to zero. Turn it on when a game behaves differently under FEX and might be reading flags that x86 leaves undefined. FEX's normal undefined values come from whatever the cheapest ARM sequence leaves, so they need not match a real x86 CPU, and the option's description ("Ensures that all undefined flags generate consistent results") implies they are not guaranteed to be consistent either [inferred].

**Fix commits worth knowing [log].**
- `6646a5cc7` (25 Aug 2026): SHLD by 16 on 16-bit operands is defined, not undefined (the manual's `ge` is `gt`). Test: `unittests/ASM/FEX_bugs/SHLD_CF.asm`.
- `7f0bdf8d6`: FCOMI now zeroes OF, SF and AF. Test: `unittests/ASM/FEX_bugs/fcomi_flags.asm`.
- `unittests/ASM/FEX_bugs/` also holds `BEXTR_flags.asm`, `BLSI_flags.asm`, `BLSMSK_flags.asm`, `BLSR_flags.asm`, `BT_flags.asm`, `SmallShiftFlags.asm` and `ShiftZeroFlagsUpdate.asm`: each is a flag bug that was fixed.

## 5. x87: two engines, chosen at decode time

**The switch [src].** `Decoder::Decoder()` in `Frontend.cpp` reads `X87REDUCEDPRECISION` once per decoder and points `X87Table` at `X87F64Ops` or `X87F80Ops` (both built in `FEXCore/Source/Interface/Core/X86Tables/X87Tables.cpp` from `X87F64OpTable` and `X87F80OpTable`). The config key is `X87ReducedPrecision`, in the Hacks section, default false: "Emulates X87 floating point using 64-bit precision. This reduces emulation accuracy and may result in rendering bugs" (`FEXCore/Source/Interface/Config/Config.json.in`). Because the choice is made when the decoder is built, it is per process in practice; set it per application with an app profile.

**80-bit mode (default) [src].**
- Each x87 register is a 128-bit vector holding an 80-bit value.
- Arithmetic, compare and most conversion IR ops (`F80ADD`, `F80MUL`, `F80CMP` and the rest) have no inline code: the JIT calls the handlers registered in `FEXCore/Source/Interface/Core/Interpreter/Fallbacks/InterpreterFallbacks.cpp` (`OpHandlers<IR::OP_F80ADD>` and so on, in `F80Fallbacks.h`). The handlers carry `FEXCORE_PRESERVE_ALL_ATTR`, so where the build supports the preserve_all convention the JIT spills little around the call. The exception is conversion into 80-bit from i16, i32, f32 and f64: since `11a5229f3` (11 Feb 2026) these are hand-written dispatcher routines (`EmitI16ToExtF80`, `EmitI32ToExtF80`, `EmitF32ToExtF80`, `EmitF64ToExtF80`) with no soft-float [log].
- The maths is SoftFloat-3e, kept in the tree at `External/SoftFloat-3e` (not a submodule), wrapped by `FEXCore/Source/Common/SoftFloat.h`. Transcendentals (FSIN, FCOS, FPTAN, FPATAN, F2XM1, FYL2X) convert to 128-bit quad and call `cephes_128bit::sinl` and friends from `External/cephes`.
- `SoftFloatStateFromFCW()` maps FCW precision control 0 to 32 bits, 2 to 64, 3 to 80 (1 is reserved and asserts), and rounding control 0 to nearest-even, 1 to down, 2 to up, 3 to towards zero. `HandleX87Exception()` copies only soft-float's invalid flag into FSW.IE. FEX's state has no other x87 exception bit: `ReconstructFSW_Helper` (X87.cpp) builds FSW from C0 to C3, TOP and IE alone, so DE, ZE, OE, UE and PE always read 0, in both engines.
- Each handler call bumps `AccumulatedFloatFallbackCount` in the thread's statistics (`FEXCore/include/FEXCore/Utils/SHMStats.h`): with `ProfileStats` on, this counter is how to see that a game spends its time in x87.

**64-bit mode (`X87ReducedPrecision`) [src].**
- Values are host doubles. Add, multiply, compare and the rest are inline NEON scalar instructions.
- Transcendentals are calls into hand-written dispatcher routines: `DEF_OP(F64SIN)` in `FEXCore/Source/Interface/Core/JIT/VectorOps.cpp` loads `Pointers.F64SinHandler`, generated by `Dispatcher::EmitF64Sin()`, which has a fallback label for inputs it does not handle. The handlers exist for sin, cos, tan, F2XM1, FSCALE, FPATAN, FYL2X, FYL2XP1, FPREM and FPREM1 (`F64SinHandlerAddress` and its siblings in `FEXCore/Source/Interface/Core/Dispatcher/Dispatcher.h`). They moved to dispatcher code in steps [log]: sin, cos and tan in `30e853305` (3 Mar 2026), FPREM and FPREM1 in `84d968c7d` (14 Apr), FSCALE and F2XM1 in `6bf19ffe3` (16 Apr), FPATAN and FYL2X in `db50b0466` (17 Apr); `37b010795` (11 May) optimised FYL2X again and is where FYL2XP1 first appears.
- `X87FLDCWF64` and `X87LDENVF64` pass FCW bits 12:10 (`_Bfe(3, 10, FCW)`: the rounding field and bit 12, the old infinity-control bit) to `_SetRoundingMode`, so FCW bit 12 lands in FPCR.FZ (section 7). **Precision control is ignored** ("ignore the rounding precision, we're always 64-bit in F64"): a game that sets 24-bit precision for speed still gets double results.
- Observable differences: no 64-bit mantissa (long-double results differ in the last bits; 64-bit integers above 2^53 loaded with FILD lose bits [inferred]), and the invalid-operation bit is incomplete: `X87F64.cpp` never sets IE itself (open PR #4729 below). The missing precision, underflow and other FSW exception flags are missing in 80-bit mode too (above).

**Stack model [src].** `x87StackOptimizationPass.cpp` keeps a virtual stack of 8 (`FixedSizeStack`) while it walks a block, so pushes and pops inside a block become plain register moves. The frontend emits `_StackForceSlow` before instructions that need the real stack in memory (for example in `X87.cpp` and `X87F64.cpp`), and the pass also moves to the slow path (`MigrateToSlowPathIf`) when it cannot follow the stack, for example a value pushed in an earlier block; it stays on the slow path until the block ends. The valid and invalid masks it tracks become `AbridgedTagWord`. `ReducedPrecisionMode` in the pass picks 64-bit or 128-bit element sizes.

**Control and status words [src].** FCW starts at 0x37F. The state has `AbridgedFTW` (FXSAVE's 8-bit tag form) and `FIP`. FIP (the last x87 instruction pointer) is only kept when `JITFeatures` includes `enablex87fip` (`983aa475c`, `648f88326`, October 2026) [log]; otherwise FSTENV and FXSAVE report no usable FIP. With an SVE host, 80-bit loads and stores use predicate `PRED_X87_SVEOPT` (`ptrue` with pattern VL5, set in `FillSpecialRegs`) to move exactly 10 bytes; the test is `unittests/InstructionCountCI/X87ldst-SVE.json`.

**x87 accuracy fixes in 2026 [log].** Each fixed a mismatch with real hardware, mostly in tag words and condition codes, which old games test:

| Commit | Fix |
|---|---|
| `7236c2bf0` | tag word after FST ST(0) |
| `e4e45bcc5` | FXCH tags |
| `d1b233319` | C1 for FDECSTP and FINCSTP |
| `21b8f8e20` | ST(0) tag on pop |
| `4a7fda451` | IE kept by FCOMI and FTST |
| `7f0bdf8d6` | FCOMI zeroes OF, SF and AF |
| `6788bcf26` | FXAM |
| `fc680388e` | FXTRACT of Inf and NaN (tests `FXTRACT_nan.asm`, `FXTRACT_nan_f64.asm`) |
| `7c826e35b` | FSCALE(0, +Inf) raises IE |
| `e2fc91fc1` | 16-bit FIST raises IE for denormal inputs |
| `788959a98` | not an accuracy fix but a speed-up: FIST follows the vector TSO option instead of a GPR round trip and an atomic TSO store ("3.8x - 6.05x" in the author's microbenchmark) |

**Open x87 pull requests [web]** (https://github.com/FEX-Emu/FEX/pulls?q=is%3Apr+is%3Aopen+x87, read 3 Dec 2026; none is in the pin):
- #6083 "Fix X87 FIST overflow/nan check in reduced precision mode" (2 Nov 2026): [inferred from the title] in 64-bit mode FIST of an out-of-range value or a NaN does not yet give the x86 integer-indefinite result.
- #5867 "Clear C1 for fcomi" (28 Aug 2026).
- #5025 "Reimplementation of quiet and signalling nan propagation on x87" (5 Nov 2025): [inferred from the title] NaN propagation in the 80-bit path does not match hardware in all cases.
- #4905 "x87: optimize fild/fist memcpy" (25 Sep 2025).
- #4729 "Implement x87 invalid operation bit on F64 mode" (28 Jul 2025).

**Choosing for a game [inferred].** Use 64-bit mode when profiling shows many float fallbacks and the game only needs double precision (most Direct3D 9-era games set 24- or 53-bit precision). Keep 80-bit mode when physics jitters, a game's maths uses 80-bit intermediates, or numbers are wrong. The instruction-count tests have game-derived blocks for both modes (`unittests/InstructionCountCI/FlagM/x87-HalfLife.json`, `x87-Oblivion.json`, `x87-Psychonauts.json`, `x87-Crysis2Max-fmodel.json` and their 64-bit-mode twins, whose names start with x87_f64-): compare them to see the cost.

## 6. SSE, AVX and AVX2: NEON, SVE256 or 128-bit pairs

**Which path [src].** `Decoder::Decoder()` picks the VEX table:
- `VEXTableOps` when the host has AVX support and SVE256;
- `VEXTableOps_AVX128` when it has AVX support but not SVE256;
- none (VEX opcodes are undefined) when AVX support is off.

"AVX support" is `HostFeatures.SupportsAVX()`, which returns `SupportsAVXInst`; `FetchHostFeatures()` sets that to true on every ARM host, and only `HostFeatures=disableavx` clears it. `SupportsSVE256` needs SVE2 *and* a vector length of at least 256 bits. On the Fold 7 AVX takes the AVX_128 path whatever the cores implement: GameNative runs FEX as Wine's ARM64EC module (Proton arm64ec, `research/STATE.md`), and `CPUFeatures::FetchHostFeatures()` in `Source/Windows/Common/CPUFeatures.cpp` force-disables SVE128 and SVE256 under Windows and Wine ("until wine/windows gain support for SVE context save/restore"). Whether the Oryon cores implement SVE at all is not shown by any log in this repository [lead: `/proc/cpuinfo` read on the phone]. The phone's DirectX 12 probe sees the CPU as GenuineIntel "Oryon-1" with AVX, AVX2, FMA, F16C, BMI1, BMI2, SSE4.2 and AES reported and AVX-512F not [F7: [the probe](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)].

**SSE to SSE4.2 [src].** NEON throughout. Shuffles with an immediate (PSHUFLW, PSHUFHW, PSHUFD, SHUFPS) use `tbl` with tables generated in `CPUBackend.cpp` ([04](04-arm64-jit-backend.md)). Lane preservation for scalar ops (the upper lanes of the destination stay) is covered by `unittests/ASM/SSELanePreservation/`. With AFP, FPCR.NEP makes ARM scalar ops keep the upper lanes the x86 way, which saves an `ins` per scalar op [inferred from the `ins` in the non-AFP paths of `FEXCore/Source/Interface/Core/JIT/VectorOps.cpp`] (section 7).

**AVX on 128-bit hosts (`AVX_128.cpp`) [src].** A YMM register is a `RefPair`: the low half is the normal XMM host register; the high half is not in a register but in the context, `State.avx_high[]`. `AVX128_LoadXMMRegister(XMM, true)` reads `LoadContext(AVXHigh0Index + XMM)` and `AVX128_StoreXMMRegister` writes it back; both go through the frontend's register cache (`RegCache` in `OpcodeDispatcher.h`), so inside a block the high half stays an SSA value and is written to the context when the cache is flushed. Memory operands load and store pairs with `_LoadMemPairFPRAutoTSO`. `AVX128_Zext` pairs a 128-bit result with a zero high half, which is how VEX.128 encodings zero bits 255:128.

**The upper-half rules [src].**
- A VEX.128 instruction zeroes bits 255:128 of its destination (`AVX128_Zext`); a legacy SSE instruction leaves them alone, because SSE code writes only the low register.
- VZEROUPPER and VZEROALL clear only the first 16 registers (8 in 32-bit mode), on purpose: "Despite the name being VZEROALL, this will still only ever zero out up to the first 16 registers" (`AVX128_VZERO`). Both call `InvalidateHighAVXRegisters()` and then `_ContextClear` the `avx_high` array. VZEROALL also writes `movi #0` into each low register, using `LoadUncachedZeroVector` so each gets its own move.
- With SVE256, `DEF_OP(StoreRegister)` moves all 256 bits under `PRED_TMP_32B`; legacy SSE writes keep the upper half because the frontend first inserts the 128-bit result into the low lane of the full register (`StoreXMMRegister_WithAVXInsert` in `OpcodeDispatcher.h`).
- `4564325bc` (28 Jun 2026) fixed the upper-half zeroing of `vcvtps2ph` [log].

**Cost on the Fold 7 [inferred].** Each 256-bit AVX operation is two NEON operations, plus a context load and store for the high half at block edges. AVX2 code is therefore not faster than SSE4 code under FEX on a 128-bit host, and can be slower; a game with both paths (for example one that checks CPUID for AVX2) may run better if AVX is hidden with `HostFeatures=disableavx` [lead: measure; it also hides FMA3, BMI1 and BMI2, see section 9].

**Recent additions [log].** AVX-IFMA (`2ba64baef`), AVX-VNNI (`89a13cd5f`), AVX-VNNI-INT8 and INT16 (`fcd1998ef`), SVE dot products (`61433d12d`, `6b7063bbf`), AVX-NE-CONVERT (`a98c5a3e3`, fixed in `13c30c2b6`), and VEX float compares with all 32 predicates (`b27506856`, 23 Feb 2026, fixes issue #5326).

**Vector maths accuracy [src, log].**
- RCPPS, RCPSS, RSQRTPS and RSQRTSS: with `SupportsRPRES` and 32-bit elements the JIT uses `frecpe` and `frsqrte` (12-bit estimates, as x86 has; the higher-precision variant applies only while FPCR.AH is 1 [web: QEMU's target/arm/tcg/vfp_helper.c, https://raw.githubusercontent.com/qemu/qemu/master/target/arm/tcg/vfp_helper.c, read 3 Dec 2026], and FEX sets AH only on AFP hosts, section 7); without it it computes an exact `1.0 / x` with `fdiv` (`DEF_OP(VFRecp)`, `DEF_OP(VFRecpScalarInsert)`, `DEF_OP(VFRSqrtScalarInsert)` in `FEXCore/Source/Interface/Core/JIT/VectorOps.cpp`). The results differ from x86 in the low bits either way; without RPRES they are more accurate and slower. Tests: `unittests/InstructionCountCI/RPRES/`.
- `8d7071e54`: MAXPS and MAXPD return the second operand for NaN and for signed zeros, as x86 does (test `unittests/ASM/FEX_bugs/MAXPS_NaN.asm`, `MinMaxNaN.asm`).
- `6ebcf6545`: f64 to i32 conversion precision without SVE. `ede09a03d`: 256-bit FADDV. `613e9ef70`: `PushRoundingMode` cleared the wrong bits for round-up and round-down.

## 7. MXCSR, FPCR, NaN and denormals

**What MXCSR keeps [src].** `RestoreMXCSRState()` (LDMXCSR, FXRSTOR, XRSTOR) masks the value with `0xFFC0`, stores it to `State.mxcsr`, extracts 3 bits from bit 13 (RC at 14:13 and FZ at 15) and emits `_SetRoundingMode(RoundingMode, true, MXCSR)`. `GetMXCSR()` (STMXCSR) masks with `0xFFC0` too. So:
- the six sticky exception flags (bits 5:0) always read as zero: a guest that tests MXCSR for an inexact or overflow flag never sees one;
- exception masks (12:7) are stored and read back but never unmasked on the host: SSE floating-point exceptions are never raised;
- the default MXCSR is 0x1F80 (all masked, round to nearest).

**`DEF_OP(SetRoundingMode)` [src].** It reverses the bits of x86's rounding field (x86 order is nearest, down, up, zero; ARM's is nearest, up, down, zero) with `rbit`, inserts them into FPCR.RMode (23:22), inserts MXCSR.FZ into FPCR.FZ (bit 24), and, when the op's `SetDAZ` is set and the host has AFP, copies MXCSR.DAZ (bit 6) into FPCR.FIZ (bit 0). x87's FLDCW uses the same op with `SetDAZ` false.

**Temporary rounding [src].** Only VCVTPS2PH with an immediate rounding mode (`VCVTPS2PHOp` in `Vector.cpp` and its twin in `AVX_128.cpp`) uses `_PushRoundingMode` and `_PopRoundingMode` (`DEF_OP(PushRoundingMode)` saves FPCR, writes the new RMode, and the pop restores it), because "No ARM float conversion instructions allow passing in a rounding mode as an immediate". ROUNDPS and friends do not touch FPCR: `VectorRoundImpl` passes the mode to `_Vector_FToI` (`TranslateRoundType`).

**AFP [src].** `FillSpecialRegs()` in `Arm64Emitter.cpp`, run whenever generated code is entered, sets two FPCR bits if the host has AFP (FEAT_AFP):
- NEP (bit 2): ARM scalar SIMD instructions keep the destination's upper bits, which is what x86 scalar SSE does;
- AH (bit 1): x86-like NaN and zero handling in some instructions, "specifically fmin, fmax".

`SpillStaticRegs()` clears NEP, AH and FIZ again before calling host code, so host C code never runs in the x86 FP mode. The ARM64EC entry in `FEXCore/Source/Interface/Core/Dispatcher/Dispatcher.cpp` (`AbsoluteLoopTopAddressEnterEC`) calls `FillSpecialRegs` with `SetFIZ = false`; `FillStaticRegs()`, used on the other dispatcher entries and to refill registers after a call into host code, uses `SetFIZ = true`. Tests: `unittests/InstructionCountCI/AFP/`, `unittests/ASM/DAZTest.asm` (which needs host features AFP and AVX).

**Denormals, by host [inferred from the code above and the Arm rule as QEMU implements it: "A64: Flush denormalized inputs to zero if FPCR.FIZ = 1, or both FPCR.AH = 0 and FPCR.FZ = 1"; web: https://raw.githubusercontent.com/qemu/qemu/master/target/arm/tcg/vfp_helper.c, read 3 Dec 2026].**

| Guest setting | Host with AFP | Host without AFP |
|---|---|---|
| FTZ only | FPCR.FZ: outputs flushed | FPCR.FZ: outputs flushed, and inputs too (ARM's FZ without AFP flushes both) |
| DAZ only | FPCR.FIZ: inputs flushed | ignored: denormal inputs are used as they are |
| both | FZ and FIZ | FZ |

**NaNs [src, inferred].** On AFP hosts the 128-bit MAXPS and MAXPD are one `fmax` ("AFP.AH lets fmax behave like x86 max", `DEF_OP(VFMax)`); without AFP, and on SVE256, they are compare-and-select sequences (`fcmgt` and `bif`, or an SVE predicated merge) so that x86's "second source wins" rule holds for NaN and equal zeros; `8d7071e54` (29 Apr 2026) fixed their polarity. The NaN that an invalid operation produces is ARM's default NaN unless FPCR.DN is changed; FEX does not set DN [lead: confirm against x86's negative QNaN "real indefinite"].

## 8. Crypto, bit manipulation and other extensions

| x86 | Host instruction | Without it | Source |
|---|---|---|---|
| AES-NI | `aese`, `aesd`, `aesmc`, `aesimc` with a zero key, then `eor` with the round key (x86 adds the key last, ARM first) | not reported in CPUID (`SupportsAES`) | `DEF_OP(VAESEnc)` and its siblings in `FEXCore/Source/Interface/Core/JIT/EncryptionOps.cpp` |
| VAES (256-bit) | the 128-bit AES instructions, twice | not reported; `SupportsAES256` is simply AVX and AES together (`FetchHostFeatures`) | `Function_07h` |
| PCLMULQDQ | `pmull`, `pmull2` (128-bit PMULL); `pmullb`, `pmullt` with SVE256 | not reported (`SupportsPMULL_128Bit`) | `DEF_OP(PCLMUL)` |
| SHA | `sha1h`, `sha1c`, `sha256h` and so on | not reported (`Features.SHA`) | `DEF_OP(VSha1C)` and siblings |
| CRC32 (SSE4.2) | `crc32cb`, `crc32ch`, `crc32cw`, `crc32cx` | SSE4.2 not reported (`SupportsCRC`) | `DEF_OP(CRC32)` |
| POPCNT, LZCNT, TZCNT | `cnt` (CSSC) or vector `cnt`; `clz`; `rbit` and `clz` | always available | `DEF_OP(Popcount)`, `DEF_OP(CountLeadingZeroes)`, `DEF_OP(FindTrailingZeroes)` |
| PDEP, PEXT | SVE2 `bdep`, `bext` in a vector register (`SupportsSVEBitPerm`) | a loop over the mask's bits | `DEF_OP(PDep)`, `DEF_OP(PExt)` in `FEXCore/Source/Interface/Core/JIT/ALUOps.cpp` |
| RDRAND, RDSEED | `mrs` of RNDR or RNDRRS (FEAT_RNG, `DEF_OP(RDRAND)` in `FEXCore/Source/Interface/Core/JIT/MiscOps.cpp`) | not reported unless `SoftwareRNG` is set, which uses `RDRANDFallback` in `FEXCore/Source/Interface/Core/JIT/JIT.cpp` | `Function_01h`, `Function_07h` |
| CLZERO | `dc zva` when its block is 64 bytes | not reported | `FetchHostFeatures` |
| 3DNow!, SSE4a | emulated | 3DNow! is reported by default (`Supports3DNow = true` in `FetchHostFeatures`; `HostFeatures=disable3dnow` hides it); SSE4a is off unless `HostFeatures=enablesse4a` | `Function_8000_0001h`, `unittests/ASM/3DNow/`, `unittests/ASM/SSE4a/` |

Whether the Fold 7 takes the PDEP and PEXT loop is a [lead]: the fast path needs SVE2's BitPerm (`SupportsSVEBitPerm`), which the Wine SVE switch-off of section 6 does not clear, and the phone's features have not been read. On a host without it, games that use BMI2 heavily (some newer engines' compression code) pay for the loop [inferred].

**Host errata [src].** `HandleErrata()` in `Source/Common/HostFeatures.cpp` turns off RAND on Qualcomm (implementer 0x51) parts 0x001 and 0x002 ("RNDRRS will never read a random number"), which covers Oryon. The Fold 7's first core is Qualcomm part 0x001: the probe's brand string "Oryon-1" is the `ProductNames` entry for that part [F7: [the probe](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)], and `HandleErrata()` also runs on the Wine path (`CPUFeatures::FetchHostFeatures()` calls `FEX::FetchHostFeatures`). So on the phone RDRAND and RDSEED are reported only if `SoftwareRNG` (default false) is set [inferred; `856fb1e63` says Oryon-1 and Oryon-2 both report part 1]. LRCPC2 is turned off on several Arm cores for erratum 3877900 (see [06](06-memory-model-tso-smc-signals.md)).

**`HostFeatures` overrides [src].** `OverrideFeatures()` accepts enable and disable entries for sve, sve2p1, avx, afp, lrcpc, lrcpc2, cssc, pmull128, rng, clzero, atomics, fcma, flagm, flagm2, frintts, crypto, rpres, svebitperm, preserveallabi, wfxt, 3dnow, sse4a, mops, i8mm, dotprod, bf16 and tpidrro. **Surprise:** when any override is given, it also sets SVE256 from `ForceSVEWidth >= 256`, so an override list on a real SVE256 machine without `ForceSVEWidth` turns SVE256 off. This does not matter on the Fold 7 (SVE is off under Wine, section 6), but it does in CI-style runs on SVE hardware.

## 9. What CPUID tells the guest

**Mechanism [src].** CPUID ends the block: `CPUIDOp()` computes deferred flags, stores RIP of the instruction, flushes the register cache and emits `_CPUID`. The dispatcher's handler does an `isb`, checks `CoreFlags` for `CPUID_ENABLED` (CPUID faulting, added in `05293166c`), advances RIP by the instruction size and calls `CPUIDEmu::RunFunction`. XGETBV calls `RunXCRFunction`, and the register-allocation pass folds an XGETBV with a constant index into constants (`DoesXCRFunctionReportConstantData` in `RegisterAllocationPass.cpp`). `CPUID.h` still has `DoesFunctionReportConstantData` tables for CPUID leaves, but nothing in the pin calls them.

**Vendor and family [src].** `Function_0h` returns "GenuineIntel" with maximum leaf 0x16 ("Let's say we are a Skylake") unless FEX is built with `CPUID_AMD`, which is commented out in `CPUID.h`.

**Brand string [src].** Leaves 0x8000_0002 to 0x8000_0004 return the host core's name from `ProductNames` for the core the thread runs on (`PerCPUData`, found by MIDR in `SetupHostHybridFlag`). Qualcomm part 0x001 is "Oryon-1" and part 0x002 "Oryon-3". The current core comes from `GetCPUID_TPIDRRO` when the kernel exposes the CPU index in TPIDRRO, otherwise from a syscall.

**Hybrid cores [src].** `HideHybrid` (default true, added in `8bfa6b817`, 1 Feb 2026) makes every core report the product name found from the first core's MIDR and clears the hybrid flag, so a game sees identical cores. Whether the Fold 7's cores would differ at all without it depends on their MIDRs, which have not been read from the phone [lead].

**Feature bits, and what they depend on [src].** In `Function_01h` and `Function_07h`, `SupportsAVX()` is `XCR0 & XCR0_AVX`, and XCR0 gets AVX only if the host features have AVX (`SetupFeatures`). One switch then sets FMA3, XSAVE, OSXSAVE, AVX and F16C (leaf 1), and BMI1, AVX2 and BMI2 (leaf 7). AVX-VNNI needs AVX plus I8MM or DotProd; AVX-IFMA needs AVX plus SVE; AVX-NE-CONVERT needs AVX plus BF16; VPCLMULQDQ needs 128-bit PMULL plus AVX. Every AVX-512 bit is 0.

**Hypervisor bit [src].** Leaf 1 ECX bit 31 is set unless `HideHypervisorBit` (default false) is on: "Should only be used for applications that have issues with this set". Some anti-cheat or DRM code treats it as a virtual machine [inferred].

**FEX's own leaves [src, doc].** Leaf 0x4000_0000 returns the signature "FEXIFEXIEMU" (`Function_4000_0000h`). Leaf 0x4000_0001 gives the host architecture (2 for AArch64) in EAX[3:0], the FEX version string in sub-leaves 1 and 2, and, since `505d2502e` (30 Nov 2026), the host's ARM ID registers (ISAR0 to CTR_EL0) in sub-leaves 3 to 10 (`docs/CPUID.md`). A guest program can use these to tell that it runs under FEX and on which ARM features.

**Recent CPUID fixes [log].** `f00813de7`, `65da98d64`, `eb7a9f233` (10 Nov 2026: leaf 4 with AMD, APIC ID size, CPU count), `b9fc587ac` (crash), `849d60253` (MIDR walk in `SetupHostHybridFlag`), `9e860a852` (claims FRED), `b9c0af7c3` (AVX10 leaf).

## Invariants

- **I1.** At every block boundary, NZCV's C is the inverse of x86 CF (`CFInvertedABI`, enforced by `FlushRegisterCache` through `RectifyCarryInvert`). Anything that reads or writes NZCV across a block edge (dispatcher, signal frames, `ReconstructCompactedEFLAGS`) assumes it.
- **I2.** PF raw holds the last result and AF raw holds `src1 ^ src2`; AF is only meaningful when read together with PF raw (`LoadAF`). Setting AF to a known value goes through `SetAFAndFixup`, and a PF raw write that must keep AF defined has to re-store AF.
- **I3.** The x87 engine is fixed when the decoder is built (`Decoder::Decoder`); the 80-bit and 64-bit stacks have different layouts and must not mix inside one process.
- **I4.** Generated code runs with FPCR.NEP and AH set on AFP hosts, and host code never does (`FillSpecialRegs` and `SpillStaticRegs`). Any new path from generated code into C++ must spill first.
- **I5.** On non-SVE256 hosts the upper 128 bits of YMM registers live in `State.avx_high`. Code that saves or restores guest vector state (signals, XSAVE, thread creation) must handle both halves.
- **I6.** MXCSR exception flags are never stored (`0xFFC0` in `RestoreMXCSRState` and `GetMXCSR`).
- **I7.** One switch, `SupportsAVX()`, gates AVX, AVX2, FMA3, F16C, BMI1 and BMI2 in CPUID; the decoder tables and CPUID must agree, or a guest may run instructions FEX does not decode.

## Pitfalls

- **P1.** Reading `OpcodeDispatcher.h`'s comment "current convention: NOT INVERTED" and trusting it: the code says inverted (section 3).
- **P2.** Expecting `X87ReducedPrecision` to honour FCW precision control: `X87FLDCWF64` sets rounding (and moves FCW bit 12 into FPCR.FZ), never precision. A game that depends on 24-bit precision for exact results gets double results.
- **P3.** Treating a wrong number in 64-bit x87 mode as a bug: first rerun in 80-bit mode. Two of the open PRs (#6083, #4729) are gaps of 64-bit mode [inferred from their titles].
- **P4.** Assuming that DAZ works on every host: without AFP it is silently ignored (`SetDAZ && HostSupportsAFP` in `DEF_OP(SetRoundingMode)`).
- **P5.** Assuming a guest can detect SSE floating-point exceptions through MXCSR: the flags read zero (I6).
- **P6.** Debugging an AVX bug on a desktop with SVE256 and expecting the same code on the phone: the phone runs `AVX_128.cpp`, a different implementation of every VEX instruction. Reproduce with `HostFeatures=disablesve`, on a NEON-only host, or under Wine on ARM64, where SVE is always off (section 6).
- **P7.** Using `HostFeatures` overrides on an SVE256 test machine without `ForceSVEWidth`: SVE256 silently turns off (section 8).
- **P8.** `disableavx` hides more than AVX: FMA3, F16C, BMI1 and BMI2 disappear too, and some games refuse to start without BMI or FMA [inferred from I7].

## How to change it

The FEX rule in the header applies: changes are for the owner's private builds.
- **A flag behaviour.** Find the instruction's flag helper (for example `CalculateFlags_ADC`) in `Flags.cpp`. Keep `CFInverted` right for every path out, and add a test in `unittests/ASM/FEX_bugs/` with the expected flags in `RegData`. Update the InstCountCI JSON (section How to check) when the code changes.
- **An x87 behaviour.** Change both engines, or state why only one: `X87.cpp` with the handlers in `F80Fallbacks.h` and `SoftFloat.h`, and `X87F64.cpp` with the `F64*` dispatcher routines. Tests go in `unittests/ASM/X87/` and `unittests/ASM/X87_F64/`.
- **A vector instruction.** Change `Vector.cpp` (SVE256 path) and `AVX_128.cpp` (128-bit path) together, and the VEX tables in `FEXCore/Source/Interface/Core/X86Tables/VEXTables.cpp` for both tables.
- **A CPUID bit.** Change the leaf in `CPUID.cpp` and make sure the decoder handles the instructions it advertises (I7).

## How to check

- **Tests that cover this area [src].**
  - Flags: `unittests/ASM/Flags/`, the `*_flags.asm` files in `unittests/ASM/FEX_bugs/`, `unittests/InstructionCountCI/FlagM/`.
  - x87: `unittests/ASM/X87/`, `unittests/ASM/X87_F64/`, `unittests/ASM/x87_stack.asm`, `unittests/InstructionCountCI/x87.json`, `x87_f64.json`, `x87_32Bit.json`, `x87_f64_32Bit.json`.
  - Vectors: `unittests/ASM/VEX/`, `unittests/ASM/H0F38/`, `unittests/ASM/H0F3A/`, `unittests/ASM/SSELanePreservation/`, `unittests/InstructionCountCI/AVX128/`, `unittests/InstructionCountCI/AFP/`, `unittests/InstructionCountCI/RPRES/`, `unittests/InstructionCountCI/Crypto/`.
- **Host-feature variants.** An ASM test's `HostFeatures` list in its CONFIG header (as in `DAZTest.asm`) says which host features it needs. InstCountCI files carry `DisabledHostFeatures` and are split by feature (for example `H0F3A_SVE128.json`, `VEX_map1_FCMA.json`, `VEX_map2_I8MM.json`, `VEX_map2_svebitperm.json`). The JSON format and the CI are in [10](10-testing-and-debugging.md).
- **On the phone [inferred].** Make sure the AFP, FlagM, FlagM2, RPRES and SVE lines of FEX's host-feature report match what you expect before reading a performance result. A guest program can also read CPUID leaf 0x4000_0001 sub-leaves 3 to 10 for the raw ARM ID registers (section 9).
- **x87 time.** With `ProfileStats` on, a rising `AccumulatedFloatFallbackCount` means the game runs 80-bit x87 through soft-float.

## In flux at the pin

- The five open x87 PRs (section 5) [web].
- CPUID changed eight times in November 2026 (section 9), the last on 30 Nov [log].
- FIP emulation is new (October 2026) and off by default [log].

## Terms

- **NZCV**: ARM's four condition flags, Negative, Zero, Carry, oVerflow.
- **CF inversion**: the state where NZCV.C holds NOT x86 CF.
- **PF raw, AF raw**: the stored inputs from which PF and AF are computed when read.
- **AFP**: FEAT_AFP, Arm's alternate floating-point behaviour (FPCR.AH, FIZ, NEP).
- **RPRES**: FEAT_RPRES, 12-bit precision for reciprocal estimates.
- **FlagM, FlagM2, CSSC**: Arm extensions for flag manipulation and common short sequences.
- **SVE256**: FEX's name for a host with SVE2 and vectors of at least 256 bits.
- **F80, F64 mode**: FEX's 80-bit soft-float x87 and its reduced-precision double x87.

## Not covered

- The flag-elimination pass and constant folding of flags: [03](03-ir-and-passes.md).
- How the decoder reads VEX prefixes: [02](02-frontend-and-opcode-dispatcher.md).
- TSO for vector memory accesses (`VectorTSOEnabled`): [06](06-memory-model-tso-smc-signals.md).
- Signal frames that carry the FP state: [06](06-memory-model-tso-smc-signals.md) and [08](08-linux-usermode.md).

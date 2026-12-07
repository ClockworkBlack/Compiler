# JitArm64: the ARM64 JIT's host-side machinery

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** you are reading JitArm64's generated code, logs or crash dumps on an ARM64 phone; a crash report points into JIT code or `Arm64Emitter`; you want to know what the register cache, the far code or the back-patching does; you are reviewing a host-side change to the emitter or the dispatcher.
> **Read first:** [03](03-jit-infrastructure.md) (cores, block cache, fastmem arena, fault handler).
> **Covers:** `Source/Core/Core/PowerPC/JitArm64/` (all files; the instruction handlers by name only), `Source/Core/Common/Arm64Emitter.h`, `Source/Core/Common/Arm64Emitter.cpp`, `Source/Core/Common/ArmCommon.h`, `Source/Core/Common/ArmCPUDetect.cpp`, `Source/Core/Common/ArmFPURoundMode.cpp`, `Source/Core/Core/PowerPC/JitArmCommon/BackPatch.h`, the ARM64 unit tests in `Source/UnitTests/`, and `git log` of these paths from January 2025 to the pin.

## 1. The model in one screen

**The rule first.** JitArm64 turns guest instructions into ARM64 code, and how each guest instruction is turned into code is emulated behaviour. An AI reads this directory to understand and diagnose: to follow what the JIT does on the phone, read its logs and settings, and understand host-side performance. It does not write changes to instruction emulation ([00-ai-rules](../00-ai-rules.md#dolphin)). This file describes the host-side machinery: the emitter, the register cache as a data structure, the dispatcher, exits and linking, code memory, back-patching, CPU feature detection. The instruction handlers are named, not explained.

```
JitArm64::Jit(pc)
  FreeRanges()
  PPCAnalyzer::Analyze()                                CodeOp list (03 §5)
  SetEmitterStateToFreeCodeRegion()                     pick near/far region pair 0 or 1
  DoJit():
    block entry checks (GQR guess, speculative constants)
    for each CodeOp:
      gather-pipe / FPU-enable / breakpoint checks      (cold paths in far code)
      ConstantPropagation::EvaluateInstruction()        skip the handler if fully known
      CompileInstruction() → s_dyna_op_table[OPCD]      handler, or FallBackToInterpreter
      register cache: discard / flush by liveness masks
    WriteExit(...)                                      3-instruction link stub + far-code tail
  FlushIcache(); FinalizeBlock()                        03 §6

Host registers:  X29 = PPC_REG (&ppcState)   X28 = MEM_REG (memory base)
                 W26 = DISPATCHER_PC at exits   SP = host stack (BLR return stack)
Generated code:  enter_code → dispatcher → block → block … → do_timing → CoreTiming::GlobalAdvance
```

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `Source/Core/Core/PowerPC/JitArm64/Jit.h` | `class JitArm64`, `MemAccessMode`, the code-region layout comment, `m_fault_to_handler` | the comment above `m_near_code_0` |
| `Source/Core/Core/PowerPC/JitArm64/Jit.cpp` | `Init()`, `Jit()`, `DoJit()`, exits, `FallBackToInterpreter()`, `HandleFault()`, code-space management | `JitArm64::DoJit()` |
| `Source/Core/Core/PowerPC/JitArm64/JitAsm.cpp` | The dispatcher and the shared routines (`GenerateAsm()`, `GenerateCommonAsm()`, quantized loads and stores) | `JitArm64::GenerateAsm()` |
| `Source/Core/Core/PowerPC/JitArm64/JitArm64Cache.cpp` | ARM64 link stubs and block destruction | `JitArm64BlockCache::WriteLinkBlock()` |
| `Source/Core/Core/PowerPC/JitArm64/JitArm64_RegCache.h` | `PPC_REG`, `MEM_REG`, `DISPATCHER_PC`, `PPCSTATE_OFF`, `OpArg`, `FlushMode`, `Arm64GPRCache`, `Arm64FPRCache` | `class Arm64RegCache` |
| `Source/Core/Core/PowerPC/JitArm64/JitArm64_RegCache.cpp` | Allocation order, binding, flushing | `Arm64GPRCache::BindForWrite()` |
| `Source/Core/Core/PowerPC/JitArm64/JitArm64_BackPatch.cpp` | `EmitBackpatchRoutine()`, `HandleFastmemFault()`, `DoBacktrace()` | `JitArm64::EmitBackpatchRoutine()` |
| `Source/Core/Core/PowerPC/JitArm64/JitArm64_LoadStore.cpp` | `SafeLoadToReg()`, `SafeStoreFromReg()`, `CheckIfSafeAddress()` and the load/store handlers | `JitArm64::SafeLoadToReg()` |
| `Source/Core/Core/PowerPC/JitArm64/Jit_Util.cpp` | Byte-swap helpers, MMIO access emitters | `ByteswapAfterLoad()`, `MMIOLoadToReg()` |
| `Source/Core/Core/PowerPC/JitArm64/JitArm64_Tables.cpp` | The opcode → handler tables | `JitArm64::CompileInstruction()` |
| `JitArm64_Branch.cpp`, `JitArm64_Integer.cpp`, `JitArm64_FloatingPoint.cpp`, `JitArm64_Paired.cpp`, `JitArm64_SystemRegisters.cpp`, `JitArm64_LoadStoreFloating.cpp`, `JitArm64_LoadStorePaired.cpp` (all in `Source/Core/Core/PowerPC/JitArm64/`) | Instruction handlers, grouped as the interpreter groups them. Emulated behaviour | the `JITDISABLE` line at the top of each handler |
| `Source/Core/Common/Arm64Emitter.h`, `Arm64Emitter.cpp` | `ARM64XEmitter`, `ARM64FloatEmitter`, `ARM64CodeBlock`, `LogicalImm`, `FixupBranch` | `ARM64XEmitter::MOVI2R()`, `ARM64XEmitter::ABI_CallFunction()` |
| `Source/Core/Common/ArmCPUDetect.cpp` | `CPUInfo::Detect()` for ARM64 | `CPUInfo::Detect()` |
| `Source/Core/Common/ArmFPURoundMode.cpp` | Host FPCR handling | `Common::FPU::SetSIMDMode()` |

## 3. Class layout and start-up

Zone: host-side.

`JitArm64` inherits from `JitBase` (the shared JIT state, [03](03-jit-infrastructure.md#4-jitbase-options-state-and-the-settings-it-watches)), `Arm64Gen::ARM64CodeBlock` (it *is* the near-code emitter) and `CommonAsmRoutinesBase` (the table of routine entry points in `Source/Core/Core/PowerPC/JitCommon/JitAsmCommon.h`). Its members include `gpr` (`Arm64GPRCache`), `fpr` (`Arm64FPRCache`), `m_constant_propagation`, `blocks` (`JitArm64BlockCache`), `m_float_emit` (an `ARM64FloatEmitter` that writes through `this`), the four code regions plus `m_far_code`, the free-range sets and `m_disassembler`.

`JitArm64::Init()` (`Source/Core/Core/PowerPC/JitArm64/Jit.cpp`), in order: `CheckValidity()`; `InitFastmemArena()`; `RefreshConfig()`; `AllocCodeSpace(TOTAL_CODE_SIZE)` and four `AddChildCodeSpace()` calls (§8); `jo.optimizeGatherPipe = true`; `SetBlockLinkingEnabled(true)`; `SetOptimizationEnabled(true)`; `gpr.Init()`, `fpr.Init()`; `blocks.Init()`; `InitBLROptimization()`; `GenerateAsmAndResetFreeMemoryRanges()`. If any step fails, `JitInterface::InitJitCore()` discards the JIT and the default core is tried ([03](03-jit-infrastructure.md#3-the-cpu-cores-and-how-one-is-chosen)).

`Run()` and `SingleStep()` are the same: `ProtectStack()`, `JitInterface::UpdateMembase()`, call `enter_code`, `UnprotectStack()`. Single-stepping is handled inside `Jit()` by compiling one-instruction blocks with linking and optimisation off when debugging is on, profiling is off and the CPU is stepping.

## 4. The instruction table and the interpreter fallback

Zone: the mechanism is host-side; what each handler emits is emulated behaviour.

`JitArm64::CompileInstruction()` (`Source/Core/Core/PowerPC/JitArm64/JitArm64_Tables.cpp`) indexes `s_dyna_op_table` by the primary opcode field and calls the member function, then `PPCTables::CountInstructionCompile()`. Five primary entries (`DynaRunTable4`, `DynaRunTable19`, `DynaRunTable31`, `DynaRunTable59`, `DynaRunTable63`) index secondary tables (`s_dyna_op_table4` … `s_dyna_op_table63`) by a sub-opcode field. Every table is built at compile time (`consteval` lambdas) from short template arrays of `{opcode, handler}` and pre-filled with `&JitArm64::FallBackToInterpreter`; an `ASSERT` catches two templates claiming the same slot. **Any opcode without an entry is run by the interpreter.**

Inside a handler, two macros from `Source/Core/Core/PowerPC/JitCommon/JitBase.h` send one instruction to the interpreter:

- `FALLBACK_IF(cond)`: if `cond`, call `FallBackToInterpreter(inst)` and return.
- `JITDISABLE(setting)`: `FALLBACK_IF(bJITOff || setting)`. Each handler starts with the switch for its group. At the pin JitArm64 uses `bJITBranchOff` (`JitArm64_Branch.cpp`), `bJITIntegerOff`, `bJITLoadStoreOff`, `bJITLoadStoreFloatingOff`, `bJITLoadStorePairedOff`, `bJITFloatingPointOff`, `bJITPairedOff` and `bJITSystemRegistersOff`. `bJITRegisterCacheOff` is read in `DoJit()` instead (it flushes everything around every instruction and disables constant propagation).

The other `FALLBACK_IF` conditions at the pin, by kind (counted with grep): the floating-point exception settings `jo.fp_exceptions` and `jo.div_by_zero_exceptions` (`JitArm64_FloatingPoint.cpp`, `JitArm64_Paired.cpp`, `mtmsr` in `JitArm64_SystemRegisters.cpp`); `m_accurate_cpu_cache_enabled` (one site in `JitArm64_LoadStore.cpp`); instruction-form bits the handler does not implement (`inst.Rc`, `inst.OE` and similar); `FALLBACK_IF(true)` for some special-purpose registers in `mfspr`/`mtspr` (`JitArm64_SystemRegisters.cpp`); and `psq_lXX`/`psq_stXX` when `jo.fastmem` is on, `FEATURE_FLAG_MSR_DR` is clear and `js.assumeNoPairedQuantize` is false (`JitArm64_LoadStorePaired.cpp`). So turning on Float Exceptions, Divide-by-Zero Exceptions or Accurate CPU Cache moves work from JIT code to the interpreter [inferred: from the `FALLBACK_IF` sites].

`FallBackToInterpreter()` (`Jit.cpp`) is the host side of a fallback: flush the carry and both register caches (`FlushMode::Full`, `IgnoreDiscardedRegisters::Yes`); if the op can end the block, store `pc` and `npc`; `ABI_CallFunction()` the interpreter's handler from `Interpreter::GetInterpreterOp()`; reset the cache entries for the registers it wrote (`ResetRegisters()`, `ResetCRRegisters()`) and clear them from constant propagation; reload `MEM_REG` if the instruction has `FL_SET_MSR`; then emit an exception exit if `npc` changed, if the op can raise a floating-point exception, or if `jo.memcheck` and it is a load or store. **A fallback costs a full register flush on both sides and a C++ call**, which is why `JITDISABLE` settings slow games so much.

## 5. The ARM64 emitter

Zone: host-side.

`ARM64XEmitter` (`Source/Core/Common/Arm64Emitter.h`) writes 32-bit instruction words at `m_code` until `m_code_end`. `ARM64FloatEmitter` wraps a pointer to an `ARM64XEmitter` and adds the scalar, vector and load/store forms for the FP/SIMD registers (`LDR(u8 size, …)`, `STR`, `LD1`, `ST1`, `FMOV`, `INS`, `DUP`, `UMOV`, `FCVT`, `FCVTL`, `FCVTN`, `FMADD`, `MOVI` and many more). `ARM64CodeBlock` is `Common::CodeBlock<ARM64XEmitter>` whose `PoisonMemory()` fills with `BRK #0` (`0xD4200000`).

**Registers.** `enum class ARM64Reg` encodes the width in the value: `W0`…`W30`, `X0`…`X30`, `WZR`/`ZR`, `SP`, `S`, `D` and `Q` registers, and `INVALID_REG`. Helpers convert and test: `EncodeRegTo32()`, `EncodeRegTo64()`, `EncodeRegToSingle()`, `EncodeRegToDouble()`, `DecodeReg()`, `Is64Bit()`, `IsGPR()`, `IsVector()`. Condition codes are `CCFlags` in `Source/Core/Common/ArmCommon.h` (`CC_EQ` … `CC_LE`, with `CC_HS`/`CC_LO` aliases).

**Overflow is a flag, not a crash.** `Write32()` refuses a write that would pass `m_code_end`, parks `m_code` at the end and sets `m_write_failed`. `HasWriteFailed()` must be checked after generating a block: `DoJit()` returns false if the near or the far emitter failed, and `Jit()` then clears the cache and retries once ([03](03-jit-infrastructure.md#7-invalidation-and-full-clears-which-event-clears-what)). `SetCodePtr()` clears the flag; `SetCodePtrUnsafe()` carries a given flag over, which is how `SwitchToFarCode()` / `SwitchToNearCode()` swap emitter states without losing a failure.

**Immediates.** `MOVI2R(Rd, imm)` chooses the shortest of five approaches in `MOVI2RImpl()`: `MOVZ` base, `MOVN` base, `ADR` base and `ADRP` base (both 64-bit only), or `ORR` with a logical immediate (with a few rotated patterns for 64-bit), then `MOVK` for the remaining 16-bit parts; an `ADRP` base is followed by `ADD` for the low part because that pair "is specifically optimized in hardware". **Its length depends on the value and on the current code address** (the ADR and ADRP choices). `MOVI2R2()` tries two values and keeps the shorter. `MOVP2R()` asserts a 64-bit destination. `MOVPage2R()` loads the 4 KiB page of a pointer and returns the offset, so the next `LDR` can use it as an immediate. For arithmetic and logic with immediates, `ADDI2R`, `SUBSI2R`, `CMPI2R`, `ANDI2R`, `ORRI2R` and friends use the immediate form when it encodes and otherwise need a scratch register; the `Try…` variants return false instead. `LogicalImm(value, GPRSize)` is `constexpr` and has a `valid` flag; `EncodeLogicalImmInst()` asserts on an invalid one.

**Branches.** `B()`, `BL()`, `B(cond)`, `CBZ`, `CBNZ`, `TBZ`, `TBNZ` without a target return a `FixupBranch` (`ptr` plus the partly encoded `instruction`); `SetJumpTarget()` patches in the distance and asserts the range: 26 bits for `B`/`BL` (±128 MiB), 19 bits for `B.cond`/`CBZ`/`CBNZ` (±1 MiB), 14 bits for `TBZ`/`TBNZ` (±32 KiB). The overloads that take a `const void*` encode directly and assert likewise. `819553ea` (Aug 2026) shrank `FixupBranch` to two words by encoding everything except the distance up front.

**Calls and the ABI.** `CALLER_SAVED_GPRS` is `0x4007FFFF` (X0–X18 and X30) and `CALLER_SAVED_FPRS` is `0xFFFF00FF` (all but Q8–Q15). `ABI_PushRegisters()` / `ABI_PopRegisters()` save a register set with `STP` pairs, padding to 16 bytes. `ABI_CallFunction(func, args...)` is a variadic template: it `static_assert`s at most eight arguments, no floating-point arguments and no argument or return value wider than allowed; moves register arguments into X0…X7 solving cycles with `ParallelMoves()`; then materialises constant and pointer arguments; then `QuickCallFunction()` emits `BL` if the target is in range, else `MOVI2R` into X8 and `BLR`. It does **not** save anything: the caller pushes the caller-saved registers it needs (`gpr.GetCallerSavedUsed()`, `fpr.GetCallerSavedUsed()`). `ABI_CallLambdaFunction()` calls a `std::function` through a static trampoline.

**Cache maintenance.** `FlushIcache()` flushes from the last flush point to the current pointer; `FlushIcacheSection()` is described in [03](03-jit-infrastructure.md#10-code-memory-wx-and-the-blr-stack-guard).

Common mistakes the design invites:

- Assuming a fixed length for `MOVI2R`. Code that must have a fixed size pads explicitly (`WriteLinkBlock()` inserts a `NOP` so the `BL` lands on the last slot; `WriteExit()` emits `BRK #101` padding).
- Passing the wrong kind of operand: `058c7021` (May 2026) fixed `MSRUpdated()` passing a `LogicalImm` mask to `TBZ`, which takes a bit index [log].
- Encoding bugs in rarely used forms: `84261cfc` (Aug 2025) fixed the Q bit of vector `SHL`/`URSHR`, unnoticed because every caller used quad registers [log]; `596b2901` added a missing `ORR` pattern to `MOVI2RImpl()` [log].
- Forgetting that a `FixupBranch` taken before `SwitchToFarCode()` must be resolved in the right emitter state: the code always takes the branch in one state and calls `SetJumpTarget()` after switching (see `WriteConditionalExceptionExit()`).

## 6. The register cache

Zone: host-side data structure; which guest registers an instruction reads or writes is emulated behaviour.

**Reserved host registers** (`Source/Core/Core/PowerPC/JitArm64/JitArm64_RegCache.h`): `PPC_REG` = X29 holds `&ppcState`, and every guest-state access is `[PPC_REG, #PPCSTATE_OFF(field)]`; `MEM_REG` = X28 holds the memory base (`ppcState.mem_ptr`); `DISPATCHER_PC` = W26 carries the next guest PC into the dispatcher. `static_assert`s check that the offsets reach (`PPCSTATE_OFF_SPR(1023) <= 16380` for a 32-bit `LDR`, `xer_ca` and `xer_so_ov` below 4096 for `STRB`, FPRs 8-byte aligned). Several exits use `STP DISPATCHER_PC, DISPATCHER_PC, [PPC_REG, #pc]` and rely on `npc` following `pc` and `pc` being at most 252.

**The data structure.** `Arm64RegCache` keeps `m_guest_registers`, a vector of `OpArg`, and `m_host_registers`, a vector of `HostReg` in allocation order. An `OpArg` has the host register (`m_reg`), for FPRs a `RegType`, a `m_last_used` counter, `m_in_ppc_state` ("the value in ppcState is current", that is, not dirty) and `m_in_host_register`. A `HostReg` is the register plus `m_locked`. The GPR cache holds 32 GPRs and then 8 CR fields (`GUEST_GPR_OFFSET`, `GUEST_CR_OFFSET`); the FPR cache holds 32 paired FPRs.

**Allocation order** (`GetAllocationOrder()`): GPRs `W27` down to `W19` (callee-saved first, so values survive calls), then `W17` down to `W0`, then `W30`. `W18` is not in the list [src]; that leaves the platform register alone [inferred: no comment in the tree gives the reason, and the history at the pin starts in 2024]. X28 and X29 are reserved. `W26` (`DISPATCHER_PC`) **is** allocatable: the exits write it only after the cache has been flushed or on a path that leaves the block [inferred: from the order of `Flush()` and `MOVI2R(DISPATCHER_PC, …)` in `WriteExit()` and `WriteExceptionExit()`]. FPRs: `Q8`–`Q15` first, then `Q16`–`Q31`, then `Q7` down to `Q0`. Q8–Q15 are callee-saved only in their low 64 bits, so `Arm64FPRCache::GetCallerSavedUsed()` also reports a callee-saved register whose value uses the top half (`IsTopHalfUsed()`, `RegType::Register`).

**FPR representation.** `RegType` says how a paired guest FPR sits in a host vector register: `Register` (both halves, 64-bit each), `LowerPair` (first half only), `Duplicated` (halves equal, one stored), and the 32-bit forms `Single`, `LowerPairSingle`, `DuplicatedSingle`. `fpr.R(preg, type)` returns the value converted to the requested form; `fpr.RW(preg, type, set_dirty)` binds for writing and, if the caller asks for a lower-only form while the upper half is dirty, first stores the upper half to ppcState. `FlushMode::Undirty` deliberately skips 32-bit forms "to avoid extra conversions".

**Binding GPRs.**

- `gpr.R(preg)` (`BindForRead()`): returns the host register, loading from ppcState or materialising a known constant with `MOVI2R` if needed.
- `gpr.BindToRegister(preg, will_read, will_write)` (`BindForWrite()`): allocates; loads only if `will_read`; marks dirty and clears the constant only if `will_write`. The header explains the `will_write = false` trick for loads that may be rolled back: bind without dirtying, emit the access, then bind again with `will_write = true` after any exception path, so a stale value is never flushed.
- `gpr.SetImmediate(preg, imm, dirty)`: drops any host register and records the constant in `m_constant_propagation` (§11). Since `2995aa5b` (Sep 2024) constants live only there, not in `OpArg`.
- `gpr.IsImm()`, `gpr.GetImm()`: query the constant. `GetImm()` asserts it is still known.

**Temporaries.** `gpr.GetReg()` returns an unlocked register, locking it; if none is free it first flushes the most stale guest register (`FlushMostStaleRegister()`), and if every register is locked it asserts `All available registers are locked!`. `gpr.GetScopedReg()` returns an RAII `ScopedARM64Reg` that unlocks on destruction; most code uses it. `gpr.Lock(W1, W30)` evicts whatever guest value is in those registers (`FlushByHost()`) and locks them, for code that needs specific registers (calls, the back-patch routine's fixed registers); `Unlock()` releases them.

**Flush modes** (`FlushMode`): `Full` writes dirty values back and empties the cache; `MaintainState` writes them back but keeps the cache's idea of what is where, for a side exit after a conditional branch, and needs a temporary GPR when constants must be stored; `Undirty` writes them back and marks them clean, keeping them in registers. `FlushRegisters()` stores two adjacent dirty GPRs with one `STP` when it can.

**Discipline in `DoJit()`.** Before each instruction: `UpdateLastUsed()` with the op's registers (skipped for two multiple-word load/store opcodes). After it: `DiscardRegisters(op.gprDiscardable)` and the FPR and CR equivalents (values known dead); `FlushRegisters()` in `Full` mode for registers used here and not needed later in the block; `Undirty` for registers written here and not written again. At block exits the caller flushes `Full`; on side exits `MaintainState`. Around a C++ call the caller pushes `GetCallerSavedUsed()`.

Mistakes the history shows:

- Reading a constant after binding the register for writing: `BindToRegister()` clears the "is a constant" fact, so `GetImm()` must come first. `49e9cd42` (Nov 2025) fixed this in `subfcx`; the assert added by `2995aa5b` had turned it into panic alerts [log].
- Using a register before it holds a value: `da45cbe8` (Jun 2026) fixed an uninitialised register in `dcbx` [log].
- Unlocking the wrong register in a paired flush: `502b48a6` (Nov 2024) made the `FlushRegisters()` unlock condition robust [log].

## 7. Generated code: the dispatcher and the shared routines

Zone: host-side.

`GenerateAsm()` (`Source/Core/Core/PowerPC/JitArm64/JitAsm.cpp`) emits, at the start of `m_near_code_1`:

1. `enter_code`: push X19–X30 and Q8–Q15 (`ALL_CALLEE_SAVED`, `ALL_CALLEE_SAVED_FPR`), load `PPC_REG`, save SP in `ppcState.stored_stack_pointer`, push the sentinel `{nullptr, -1}` for the BLR return stack, jump to the timing slice start.
2. `dispatcher` (page-aligned with `AlignCodePage()`): `B.LE` to `do_timing` (the flags come from the caller's downcount subtraction). `dispatcher_no_timing_check`: with debugging on, exit if the CPU state is not `Running`. `dispatcher_no_check`: the block lookup. With the large entry-points map it builds `(feature_flags << 33) | (pc << 1)` with `LSL` and `BFI` and loads the entry from the map; non-zero → `BR`. With the fallback map it indexes by `pc` bits, compares `effectiveAddress` and `feature_flags` (one `LDP`) and branches to `normalEntry`; on a miss it calls the C++ `JitBase::Dispatch()`. Still no block → `ResetStack()`, `ABI_CallFunction(&JitTrampoline, …)` (which compiles), reload PC and `MEM_REG`, loop.
3. `do_timing`: store `pc`/`npc`, exit if the CPU state is not `Running`, else `CoreTiming::GlobalAdvance()`, reload `MEM_REG` and PC, back to `dispatcher_no_check`.
4. `dispatcher_exit`: restore SP from `stored_stack_pointer` (the BLR stack may hold unpopped entries), pop, `RET`.

`GenerateCommonAsm()` then emits the shared routines whose entry points live in `CommonAsmRoutinesBase`: `fres`, `frsqrte`, `cdts`, `cstd`, `fprf_single`, `fprf_double`, `fmadds_eft`, `ps_madd_eft`, and the quantized load and store tables (`paired_load_quantized`, `single_load_quantized`, `paired_store_quantized`, `single_store_quantized`; the pointer tables themselves are written into code memory with `AlignCode16()`). What these routines compute is emulated behaviour. Each is registered with `JitRegister` (`JIT_Dispatcher`, `JIT_fres`, `JIT_QuantizedLoad` …).

The routine sizes are measured at start-up, and `ResetFreeMemoryRanges()` starts the free ranges of `m_near_code_1` and `m_far_code_1` after them, and of `m_far_code_0` after a gap the size of the near-code routines (§8).

## 8. Code regions and how space is reused

Zone: host-side.

`Jit.cpp` defines `NEAR_CODE_SIZE` and `FAR_CODE_SIZE` as 64 MiB each and allocates `TOTAL_CODE_SIZE` = 256 MiB as one region, split by `AddChildCodeSpace()` so that memory holds, in order, `m_far_code_0`, `m_near_code_0`, `m_near_code_1`, `m_far_code_1` (the calls run in reverse because children are taken from the end; `ASSERT`s check adjacency). The comment above `m_near_code_0` in `Jit.h` gives the reason: `B` reaches ±128 MiB, so

- near code 0 and far code 0 can reach each other, as can near 1 and far 1;
- any near code can reach any near code, and any code can reach the asm routines (which sit at the start of `m_near_code_1`);
- far 0 and far 1 need not reach each other, because every block's entry point is in near code.

Far code is bigger on ARM64 than on x86 because "JitArm64 always emits farcode for the slow path of each loadstore instruction" (comment above `FAR_CODE_SIZE`).

**Near and far.** Hot code goes to near code; cold paths (exception exits, slow memory access, failed speculation, the exit tails) go to far code. `SwitchToFarCode()` saves the near emitter state, points the emitter at `m_far_code`'s pointer and aligns to 16 bytes; `SwitchToNearCode()` swaps back. `IsInFarCode()` lets helpers avoid a nested switch.

**Free-space management.** Each region has a `Common::RangeSizeSet<u8*>` of free ranges (`m_free_ranges_near_0` … `m_free_ranges_far_1`). `SetEmitterStateToFreeCodeRegion()` takes the largest free range of each kind: it prefers pair 1 while both its near and far largest ranges are at least 1 MiB ("This improves cache friendliness"), else the pair whose smaller largest range is bigger; if both pairs have a zero-sized side it returns `std::nullopt` and logs which kind ran out. After a successful `DoJit()` the used ranges are erased from the set and stored in the block (`near_begin` … `far_end`). Destroyed blocks queue their ranges in `JitArm64BlockCache::m_ranges_to_free_on_next_codegen_near` / `_far`; `FreeRanges()` returns them at the start of the next `Jit()` and erases the block's `m_fault_to_handler` entry. If a cache clear and retry still finds no space, the JIT shows `JIT failed to find code space after a cache clear. This should never happen.` and calls `exit(-1)`.

## 9. Block exits and linking

Zone: host-side.

Every exit to a known address goes through `WriteExit(u32 destination, LK, …)` (`Jit.cpp`):

1. `Cleanup()`: a gather-pipe check if bytes were written since the last one, and the performance-monitor call when `FEATURE_FLAG_PERFMON` is set;
2. `EndProfiling` if profiling is on;
3. `DoDownCount()`: load `ppcState.downcount`, `SUBSI2R` the block's cycle count, store it; **the flags of this subtraction are what the link stub and the dispatcher branch on**;
4. if `LK` and the BLR optimisation is on: push `{host return address, guest return PC | feature_flags << 32}` with `ADR` and `STP … [SP, #-16]!`;
5. record a `LinkData` (`exitPtrs` = here, `exitFarcode` = a far-code tail) and emit the link stub with `blocks.WriteLinkBlock(*this, linkData)`;
6. in far code: `MOVI2R(DISPATCHER_PC, destination)` and `B` (or `BL` for a call) to `do_timing`.

The stub is exactly `BLOCK_LINK_SIZE` = 3 instructions (`JitArm64BlockCache::WriteLinkBlock()` in `JitArm64Cache.cpp`), padded with `BRK #101`:

| State | Non-call exit | Call exit |
|---|---|---|
| Unlinked | `MOVI2R DISPATCHER_PC, dest` ; `B dispatcher` | `MOVI2R DISPATCHER_PC, dest` (padded with `NOP`) ; `BL dispatcher` |
| Linked, destination within ±1 MiB | `B.GT dest_entry` ; `B exitFarcode` | `B.GT +8` ; `B exitFarcode` ; `BL dest_entry` |
| Linked, farther | `B.LE +8` ; `B dest_entry` ; `B exitFarcode` | as above |

So a linked exit jumps straight to the next block while the downcount is positive, and otherwise falls to its far tail and `do_timing`. The `BL` of a call exit must be the last word so that its return address equals the one pushed in step 4 (`BLOCK_LINK_FAST_BL_OFFSET`); `WriteExit()` computes the `ADR` offset as `BLOCK_LINK_SIZE + sizeof(u32) * 2` on that assumption. Re-linking and unlinking rewrite the stub in place through `WriteLinkBlock(source, dest)` with its own `ARM64XEmitter` bounded to the stub, inside `ScopedJITPageWriteAndNoExecute`, followed by `FlushIcache()`.

Other exits:

- `WriteExit(ARM64Reg dest, …)`: an exit to a computed address goes to `dispatcher` (or, for a call, `BL dispatcher` followed by a linkable exit to the return address).
- `WriteBLRExit(dest)`: pops `{host address, guest PC | flags}`; if it matches the destination and current flags, `RET` to the host address (the guest return returns into the caller block directly); if not, `ResetStack()` and go to the dispatcher. Off when the BLR optimisation is off.
- `FakeLKExit()`: pushes a return entry for a call the analyser followed inline, so a later return can still match.
- `WriteExceptionExit()`: stores `pc`/`npc`, calls `PowerPC::CheckExceptionsFromJIT()` (or the external-only variant), reloads `MEM_REG` and `npc`, goes to the dispatcher. `WriteConditionalExceptionExit()` tests one exception bit and does that in far code.

## 10. Fast-memory code paths and back-patching

Zone: host-side (how the access is emitted and patched); which guest addresses go where is emulated behaviour.

All loads and stores funnel into `EmitBackpatchRoutine(flags, mode, RS, addr, gprs_to_push, fprs_to_push, emitting_routine)` (`Source/Core/Core/PowerPC/JitArm64/JitArm64_BackPatch.cpp`). `flags` are `BackPatchInfo` bits (`FLAG_STORE`, `FLAG_LOAD`, sizes, `FLAG_FLOAT`, `FLAG_PAIR`, `FLAG_REVERSE`, `FLAG_EXTEND`, `FLAG_ZERO_256`) from `Source/Core/Core/PowerPC/JitArmCommon/BackPatch.h`. `MemAccessMode` (`Jit.h`) is `AlwaysSlowAccess`, `AlwaysFastAccess` or `Auto`. `m_accurate_cpu_cache_enabled` forces `AlwaysSlowAccess`.

The fast path:

- with `jo.fastmem`: one host load or store at `MEM_REG + W(addr)`, plus byte-swapping (`ByteswapAfterLoad()`, `ByteswapBeforeStore()` in `Jit_Util.cpp`);
- without it: `LSR` the address by `PowerPC::BAT_INDEX_SHIFT`, load a host page pointer from the table at `MEM_REG`, and if it is null branch to the slow path; else access `pointer + (addr & (BAT_PAGE_SIZE - 1))`;
- in an asm routine with fastmem (`emitting_routine`): a table check with `CheckIfSafeAddress()` first, because routines are shared and cannot be patched.

When a fast path is also emitted, the slow path goes to far code (`AlwaysSlowAccess` emits it inline). With fastmem and not in a routine, the start and end of the fast access and the slow path's address are recorded as a `FastmemArea` in `m_fault_to_handler_temp`; `Jit()` moves the block's vector into `m_fault_to_handler`, a `std::map` keyed by block entry with `std::greater` so `lower_bound()` finds the containing block. The slow path pushes the needed registers, stores `pc` (and the registers used by memory-watchpoint conditions: `FlushPPCStateBeforeSlowAccess()`), calls `PowerPC::ReadFromJit<T>`, `WriteFromJit<T>`, the byte-reversed writers or `ClearDCacheLineFromJit()`, pops, optionally emits a DSI exception check (`jo.memcheck`), and ends with `RET X30` when reached by back-patching.

**Back-patching** (`HandleFastmemFault()`): the fault handler ([03](03-jit-infrastructure.md#9-fastmem-as-a-host-mechanism)) finds the block by `lower_bound(pc)`, finds the `FastmemArea` containing the faulting PC, overwrites the fast access with `BL slow_access_code` and `NOP`s to its end, erases the entry, flushes the instruction cache and sets the context PC to the start of the patched area. The access then runs through the slow path every time after that; the patch is never undone until the block is recompiled.

**What this requires of callers** (the register table above `EmitBackpatchRoutine()` in `Jit.h` is the contract): the address must be in X1 for loads and X2 for stores (W1 is the store scratch), unless `AlwaysFastAccess`; X0, X3 and X30 are scratch in the listed cases; callee-saved registers not in `gprs_to_push` may be clobbered on the slow path. Because the patched `BL` overwrites X30, **X30 must not hold a guest value across an `Auto` fastmem access**: `SafeLoadToReg()` (`JitArm64_LoadStore.cpp`) locks W1 and W30 (and W0 when `jo.memcheck` or no fastmem), and `SafeStoreFromReg()` locks W1, W2 and W30 (and W0 without fastmem), before binding anything. `a06bc541` (Dec 2024) documented the X30 assumption [log]. `4c9019d6` (Sep 2026) changed `m_fault_to_handler` from one entry per access to one vector per block, because inserting into the map showed up when profiling code generation [log].

Constant addresses take shortcuts in `SafeLoadToReg()`: `AlwaysFastAccess` when `MMU::IsOptimizableRAMAddress()` is true, a direct MMIO handler call (`MMIOLoadToReg()`, `MMIOWriteRegToAddr()` in `Jit_Util.cpp`) when `MMU::IsOptimizableMMIOAccess()` returns an address, else `Auto`.

## 11. Block-local optimisations as mechanisms

Zone: host-side as data flow; the per-instruction evaluation rules are emulated behaviour.

- **Constant propagation** (`JitCommon::ConstantPropagation`, `Source/Core/Core/PowerPC/JitCommon/ConstantPropagation.h`): a `BitSet32` of known GPRs and their values, cleared at each block start. In `DoJit()`, unless `bJITRegisterCacheOff`, `EvaluateInstruction()` returns a `ConstantPropagationResult`; if `instruction_fully_executed`, no handler runs and the JIT only records the result with `gpr.SetImmediate()` and emits the side outputs (`ComputeCarry()`, `GenerateConstantOverflow()`, `ComputeRC0()`). Handlers query constants through `gpr.IsImm()`. The class is shared with Jit64; most of its evaluators were moved out of the handlers in 2023–2024.
- **Speculative constants** (`IntializeSpeculativeConstants()`, spelled so in the code): for block inputs whose compile-time value looks like a gather-pipe or MMIO address, emit an entry check and treat them as constants; a failed check marks the address in `noSpeculativeConstantsAddresses` and recompiles ([03](03-jit-infrastructure.md#8-assumptions-that-are-checked-at-run-time)).
- **GQR assumption:** when a block uses one GQR that is zero at compile time and not modified, an entry check sets `js.assumeNoPairedQuantize`.
- **Carry in host flags:** `js.carryFlag` (`CarryFlag::InPPCState`, `InHostCarry`, `ConstantTrue`, `ConstantFalse`) lets the guest carry stay in the host carry flag or as a known constant between adjacent integer instructions. `FlushCarry()` writes it to `ppcState.xer_ca`; `DoJit()` calls it unless the next instruction can be merged and is an integer op. Anything that clobbers host flags must flush the carry first.
- **Branch following and idle loops:** decided by the analyser ([03](03-jit-infrastructure.md#5-the-analyser-as-a-producer-of-data)); `69b75fed` (Dec 2025) made the branch handlers read the analyser's `BranchAction` instead of assuming [log].

## 12. Host CPU features and the host floating-point environment

Zone: host-side.

`CPUInfo::Detect()` (`Source/Core/Common/ArmCPUDetect.cpp`) sets `vendor = CPUVendor::ARM`, `bFMA = true`, `bFlushToZero = true`, `num_cores`, then per OS: on Linux and Android, `bAES`, `bCRC32`, `bSHA1`, `bSHA2` from `AT_HWCAP` and `bAFP` from `AT_HWCAP2` (`HWCAP2_AFP`, if the headers define it), and `cpu_id` from `MIDR_EL1` (sysfs first, then a direct read when `HWCAP_CPUID` allows) formatted by `MIDRToString()`.

In JitArm64 only **`bAFP`** changes code generation at the pin: one check in `JitArm64_FloatingPoint.cpp` and one in `GeneratePsMaddEft()` (the `ps_madd_eft` routine) in `JitAsm.cpp` (choosing `FCMP` or `FMOV` + `CBNZ`). [src: a grep for cpu_info. over `Source/Core/Core/PowerPC/JitArm64/` and `Source/Core/Common/Arm64Emitter.cpp`.]

The host FPCR: `Common::FPU::SetSIMDMode(rounding_mode, non_ieee_mode)` (`Source/Core/Common/ArmFPURoundMode.cpp`) writes the rounding-mode field and the `FZ`/`AH` bits on top of the FPCR value captured at start-up. It is called by `PowerPC::RoundingModeUpdated()` (CPU thread only, `ASSERT(Core::IsCPUThread())`), which the JIT calls from generated code through `UpdateRoundingMode()`. The FPCR is per thread ("The rounding mode is separate for each thread", `RoundingModeUpdated()`), so when GPU work runs on the CPU thread, `FifoManager::RunGpuOnCpu()` (`Source/Core/VideoCommon/Fifo.cpp`) saves the CPU thread's state, loads the default and restores it afterwards (`SaveSIMDState()`, `LoadDefaultSIMDState()`, `LoadSIMDState()`). Without FEAT_AFP the first non-IEEE request logs `Non-IEEE mode was requested, but host CPU is not known to support FEAT_AFP` once. Whether the Snapdragon 8 Elite reports `HWCAP2_AFP` under Android 16 was not read [lead: search the Dolphin log for that warning, or `adb shell cat /proc/cpuinfo` for `afp` in the Features line].

## 13. What the JIT tells you about host performance

Zone: host-side.

- **Block profile:** the dump of [03](03-jit-infrastructure.md#11-profiling-and-debugging-hooks) ranks blocks by time; the hostNearSize and hostFarSize columns show code bloat, and a large share of time in a few blocks points at a hot loop.
- **Code-space churn:** `flushing code caches, please report if this happens a lot`, `Failed to find free memory region in near code regions.` / `far code regions.`, and `JIT ran out of space in near code region during code generation.` / `far code region` (all `DYNA_REC` warnings in `Jit.cpp`).
- **Faults:** `Exception handler - Unhandled fault` with `DoBacktrace()`: all registers, the faulting address, the PC, and 64 bytes of code around it as hex words ("Memory Around PC"). Decode the hex with any AArch64 disassembler; a `0xD4200000` (`BRK #0`) is poisoned memory or alignment padding (`ReserveCodeSpace()` behind `AlignCode16()` and `AlignCodePage()`), `BRK #0x123` a destroyed block's entry, `BRK #101` stub padding. Executing a `BRK` does not reach `HandleFault()`: `InstallExceptionHandler()` registers the handler for `SIGSEGV` only (and `SIGBUS` on Apple), so there is no `Unhandled fault` dump and the system's crash handling takes over [inferred: that Linux reports `BRK` as `SIGTRAP` is kernel behaviour, not in Dolphin's tree].
- **BLR:** `BLR cache disabled due to excessive BL in the emulated program.` means one full recompile and slower returns for the rest of the session.
- **Fallback weight:** `Log JIT Instruction Coverage` in the desktop JIT menu writes `inst_log<n>.txt` with each instruction's compile count (`PPCTables::LogCompiledInstructions()`); no Android equivalent.
- **Generated code:** the desktop JIT widget shows each block's host code via `DisassembleNearCode()` / `DisassembleFarCode()`; on builds without LLVM it is raw hex.

## 14. 2025–2026 history of this directory, by theme

Zone: a guide to what is moving. The table also names a few late-2024 commits that the 2025–2026 work builds on (`2995aa5b`, `b9d9f36c`, `502b48a6`, `87498556`, `a06bc541`). About 100 commits touched `Source/Core/Core/PowerPC/JitArm64/` since 1 January 2025, merges included; most are by JosJuice, then Sintendo and Martino Fontana [log: `git log --since=2025-01-01 --format=%an`].

| Theme | Commits | Nature |
|---|---|---|
| Register cache and constants | `2995aa5b`, `b9d9f36c`, `4114a0b5`, `49e9cd42`, `74b1930d`, `502b48a6` | host-side data structure |
| Code-cache data structures | `4c9019d6`, `94070473`, `c1a26808` | host-side |
| Emitter | `819553ea`, `84261cfc`, `596b2901`, `c5533442`, `97161482` | host-side |
| Debug features cost | `c9457cf9` (Branch Watch code only while recording), `31ba2af9` (profiling needs debugging) | host-side |
| MSR / memory base | `87498556`, `058c7021` | host-side plumbing of an emulated event |
| Integer handler code quality (`subfcx`, `subfex`, `subfzex`, `cmp`) | `e3d889fe`, `fc9f2d9c`, `85497993`, `9be878cd`, `21c26052`, `01eed0a7`, `4a29e0e4` | emulated behaviour: read only |
| Floating-point accuracy (FMA, conversions) | `58487f16`, `caad84c6`, `addedede`, `3b1a4739`, `1e9c7b40` | emulated behaviour: read only |
| Fixes to individual handlers | `a6278030` (`twx`), `da45cbe8` (`dcbx`), `c5480730` (`mfspr`) | emulated behaviour: read only |

## Invariants

- **I1.** A link stub is exactly `BLOCK_LINK_SIZE` bytes and a call stub's `BL` is its last word (`WriteLinkBlock()`, `ASSERT(emit.GetCodePtr() == end)`). `WriteExit()`'s `ADR` offset assumes it. Symptom of a break: guest returns land mid-stub, `BRK #101` crashes.
- **I2.** The flags at a link stub and at `dispatcher` are those of `DoDownCount()`'s subtraction. Nothing may be emitted between `DoDownCount()` and the stub that changes flags. Symptom: blocks chain past the end of a timing slice, or bail out every time.
- **I3.** Every block entry point is in near code; far 0 and far 1 never branch to each other (`Jit.h` layout comment). A block must be generated into one region pair, which `SetEmitterStateToFreeCodeRegion()` guarantees by setting both emitters together.
- **I4.** X30 holds no guest value across an `Auto` fastmem access; callers lock W30 (`SafeLoadToReg()`, `a06bc541`). Symptom: a guest register corrupted only after the first fault on that access.
- **I5.** `HasWriteFailed()` is checked for both emitters before the block is finalised (`DoJit()`); generated code from a failed write must never run.
- **I6.** `GetImm()` before `BindToRegister(…, will_write = true)` for the same register (`49e9cd42`).
- **I7.** `ABI_CallFunction()` saves nothing; the caller pushes `gpr.GetCallerSavedUsed()` and `fpr.GetCallerSavedUsed()` (see `UpdateRoundingMode()`, the gather-pipe check in `DoJit()`). Symptom: caller-saved guest values lost after a C++ call.
- **I8.** `JitBlockData` field order is used by the fallback dispatcher's `LDP` (`static_assert` in `JitAsm.cpp`).

## Pitfalls

- **P1. Fixed-size patch sites with variable-size `MOVI2R`.** Its length depends on the value and the code address; pad explicitly. [src: `MOVI2RImpl()`, `WriteLinkBlock()`]
- **P2. `TBZ`/`TBNZ` take a bit number.** `058c7021` [log].
- **P3. Vector encodings tested only in one width.** `84261cfc` [log]. The emitter tests cover calls and immediates, not every encoding.
- **P4. Reading a constant after binding.** `49e9cd42` [log].
- **P5. Profiling without debugging.** Crashed until `31ba2af9` [log]; now silently records nothing.
- **P6. A fallback that changes the MSR.** Needs `EmitUpdateMembase()` after the call (`FL_SET_MSR` branch in `FallBackToInterpreter()`; `87498556`) [log].
- **P7. Assuming W26 is free.** It is in the allocation order (§6).
- **P8. Diagnosing "slow JIT" with debug settings on.** Each `JITDISABLE` switch, Float Exceptions, Divide-by-Zero Exceptions, Accurate CPU Cache or a memory watchpoint moves work to the interpreter or the slow memory path (§4, [03](03-jit-infrastructure.md#9-fastmem-as-a-host-mechanism)); reset them before measuring.

## How to change it

Host-side only, by a human who discloses AI help. Never instruction handlers.

- **An emitter instruction or helper:** declare in `Source/Core/Common/Arm64Emitter.h`, encode in `Arm64Emitter.cpp` with range `ASSERT_MSG`s like its neighbours, and add a test to `Source/UnitTests/Common/Arm64EmitterTest.cpp` or `Source/UnitTests/Core/PowerPC/JitArm64/MovI2R.cpp`. Exemplars: `596b2901` (immediate pattern), `819553ea` (branch fix-ups).
- **Code-space or cache plumbing:** `Jit.cpp` (`SetEmitterStateToFreeCodeRegion()`, `FreeRanges()`), `JitArm64Cache.cpp`; keep I1–I3. Exemplar: `4c9019d6`.
- **Test:** `Arm64EmitterTest` (built only on ARM64: `Source/UnitTests/Common/CMakeLists.txt`) and `PowerPCTest`, whose ARM64 sources are `ConvertSingleDouble.cpp`, `FPRF.cpp`, `Fres.cpp`, `Frsqrte.cpp` and `MovI2R.cpp` (`Source/UnitTests/Core/CMakeLists.txt`); then a game with a block dump before and after.

## How to check

- Build the unit tests for Android and run `Tools/run-unit-tests-android.sh` from the test binaries folder; a pass is gtest's `[  PASSED  ]` line with no `[  FAILED  ]` line, not the script's "Total failed tests" total, which sums every entry's exit status, the pushed Sys/ folder included ([09, section 5](09-testing-debugging-tools.md#5-running-the-tests)).
- `MovI2R` tests compare emitted constants against expected values (`MovI2R_32BitValues`, `MovI2R_Rand`, `MovI2R_LogImm`, `MovI2R_ADP`, `MovI2R_ADRP`); `Arm64Emitter` tests check `ABI_CallFunction()` argument shuffling including cycles (`CallFunction_TwoRegistersCycle`, `CallFunction_EightRegistersMixed`).
- On the phone: compare the same scene with the JIT and with Config › Advanced › CPU Options › CPU Core set to "Cached Interpreter (slower)" to separate JIT problems from emulation problems ([03](03-jit-infrastructure.md#12-the-cached-interpreter)).

## In flux at the pin

- The fault-to-handler map shape (`4c9019d6`, Sep 2026) and `FixupBranch` (`819553ea`, Aug 2026): recent; re-check `HandleFastmemFault()` and `SetJumpTarget()` before relying on details.
- Floating-point accuracy work (`1e9c7b40`, Nov 2026, and the 2025 FMA series): emulated behaviour, still moving.

## Terms

- **Near code / far code:** hot path / cold path regions; every block starts in near code.
- **Link stub:** the 3-instruction exit sequence that is patched to jump to the next block.
- **Far tail:** the far-code `MOVI2R DISPATCHER_PC` + branch to `do_timing` an exit falls to when the slice is used up.
- **Back-patching:** replacing a fast memory access with a `BL` to its slow path after the first fault.
- **Fallback:** running one guest instruction in the interpreter from JIT code (`FallBackToInterpreter()`).
- **Flush / discard / undirty:** write back and forget / forget without writing (value dead) / write back and keep.
- **Scoped register:** an RAII temporary from `GetScopedReg()`.

## Not covered

- What any instruction handler emits, the asm routines' arithmetic, MMIO handler semantics, and the GQR, FPSCR and MSR meanings: emulated behaviour, deliberately left out.
- `Arm64Emitter.cpp` encodings one by one; the full `ARM64FloatEmitter` surface.
- Jit64 and the x86-64 emitter.
- `ArmCPUDetect.cpp` on Windows, macOS and the BSDs beyond what is named.
- How the Branch Watch code is emitted (`WriteBranchWatch()`).
- Nothing here was measured on the Fold 7.

# FEX's ARM64 back end: from IR to host code, the dispatcher and the block caches

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand, diagnose and configure FEX; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** a crash or hang points into JIT code or the dispatcher; a disassembly dump or an instruction-count diff needs reading; a game stutters on compilation or code-buffer resets; you need to know which host register holds which guest register, what a helper call saves, or how blocks are linked and unlinked.
> **Read first:** [03](03-ir-and-passes.md) for the IR and the register allocator that feed this back end; [05](05-flags-x87-and-vectors.md) for flags, x87 and vectors in the generated code; [06](06-memory-model-tso-smc-signals.md) for TSO, invalidation and faults.
> **Covers:** `FEXCore/Source/Interface/Core/JIT/` (all files), `FEXCore/Source/Interface/Core/Dispatcher/`, `FEXCore/Source/Interface/Core/ArchHelpers/Arm64Emitter.cpp` and its header, `FEXCore/Source/Interface/Core/LookupCache.h` and `.cpp`, `FEXCore/Source/Interface/Core/SharedCodeBufferManager.h` and `.cpp`, `FEXCore/Source/Interface/Core/CPUBackend.h` and `.cpp`, the compile path of `FEXCore/Source/Interface/Core/Core.cpp`, `FEXCore/include/FEXCore/Core/CoreState.h`, `FEXCore/include/FEXCore/Core/HostFeatures.h`, `Source/Common/HostFeatures.cpp`, `CodeEmitter/CodeEmitter/`, and the back-end history since January 2026.

## 1. The model in one screen

One `Arm64JITCore` exists per guest thread; one `Dispatcher` exists per `ContextImpl` (process) and is shared. Generated code always holds the thread's `CpuStateFrame` in `x28` (`STATE`), the x86 GPRs and XMM registers in fixed host registers (static register allocation, "SRA"), and a shadow call-return stack pointer in a pinned register.

```
dispatcher loop top (per process, ~4 pages)          per-thread caches            shared, per code buffer
  load RIP from State.rip                              L1: direct-mapped,           L3: GuestToHostMap
  [ARM64EC: EC bitmap check -> native]                 8 Ki..1 Mi entries            robin_map RIP -> host
  TF set? -> CompileSingleStep                          (State.L1Pointer/L1Mask)     + block links + code pages
  L2 page table (OFF by default) -> L1 fill -> br      L2: page table (DisableL2Cache=1)
  miss: spill SRA -> CompileBlock() -> fill SRA -> br
                     |
                     v
CompileBlock: L1/L2/L3 lookup -> disk cache -> frontend+IR+passes -> EmitJITCode()
EmitJITCode: emit into a per-thread temp buffer -> bump-allocate in the shared CodeBuffer -> memcpy -> icache flush
block end:   constant target -> jump thunk -> ExitFunctionLink() patches a b/bl (or a literal) to the target
             register target -> call-ret stack (returns) -> inline L1 probe -> dispatcher loop top
```

- **A compiled unit is a multiblock**: several IR code blocks with internal branches and any number of guest entry points, each registered in the caches (`CompiledCode.EntryPoints`).
- **Calls to C++** (syscalls, CPUID, block linking, compilation, soft-float) spill the SRA registers to `CpuStateFrame::State` and fill them back. Some go through ABI thunks in the dispatcher.
- **Code buffers** start at 16 MiB and double up to 128 MiB. A full buffer is not compacted: the thread starts a new, larger buffer with an empty L3 map, and other threads move over at their next compile.
- **Exactness**: guest RIP is recovered from a host PC with a per-block table in the block tail; guest registers are exact only at the points described in [06](06-memory-model-tso-smc-signals.md).

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `FEXCore/Source/Interface/Core/JIT/JIT.cpp` | Block emission loop, entry points, jump thunks, block tail, linking, interpreter fallbacks | `Arm64JITCore::EmitJITCode()`, `Arm64JITCore::ExitFunctionLink()`, `Arm64JITCore::Op_Unhandled()` |
| `FEXCore/Source/Interface/Core/JIT/JITClass.h` | The back-end class, register lookup, `b_OrRestart()`-style branch helpers, `DEF_OP` | `class Arm64JITCore`, `EmitLinkedBranch()` |
| `FEXCore/Source/Interface/Core/JIT/BranchOps.cpp` | Block exits, internal jumps, syscalls, thunks, CPUID, SMC validation | `Op_ExitFunction` (`DEF_OP(ExitFunction)`) |
| `FEXCore/Source/Interface/Core/JIT/MemoryOps.cpp` | Context, SRA, spill, guest memory, TSO loads and stores | `DEF_OP(LoadMemTSO)`, `DEF_OP(StoreMemTSO)` |
| `FEXCore/Source/Interface/Core/JIT/ALUOps.cpp`, `AtomicOps.cpp`, `VectorOps.cpp`, `ConversionOps.cpp`, `EncryptionOps.cpp`, `MiscOps.cpp`, `MoveOps.cpp` | One `DEF_OP` per IR op, grouped by kind | the IR op's name |
| `FEXCore/Source/Interface/Core/JIT/Relocations.h`, `Arm64Relocations.cpp` | Relocation records for code caching | `enum class RelocationTypes` |
| `FEXCore/Source/Interface/Core/ArchHelpers/Arm64Emitter.cpp` | Register tables, constant loading, spill/fill, preserve_all spills | `namespace x64`, `LoadConstant()`, `SpillStaticRegs()` |
| `FEXCore/Source/Interface/Core/Dispatcher/Dispatcher.cpp` | Dispatcher loop, linker entry, syscall/CPUID handlers, ABI thunks, reduced-precision x87 routines | `Dispatcher::EmitDispatcher()` |
| `FEXCore/Source/Interface/Core/LookupCache.h` | L1, L2, L3, block links, code-page index | `LookupCache::FindBlock()`, `GuestToHostMap::Erase()` |
| `FEXCore/Source/Interface/Core/SharedCodeBufferManager.cpp` | Code buffer allocation and growth | `SharedCodeBufferManager::StartLargerCodeBuffer()` |
| `FEXCore/Source/Interface/Core/CPUBackend.h` | `JITCodeHeader`, `JITCodeTail`, code-buffer generations | `CPUBackend::CheckCodeBufferUpdate()` |
| `FEXCore/Source/Interface/Core/Core.cpp` | Compile path, cache clearing, invalidation, RIP recovery | `ContextImpl::CompileBlock()`, `ContextImpl::RestoreRIPFromHostPC()` |
| `FEXCore/include/FEXCore/Core/CoreState.h` | `CPUState`, `CpuStateFrame`, `JITPointers` | `struct CpuStateFrame` |
| `CodeEmitter/CodeEmitter/Emitter.h` and the `.inl` files | FEX's own AArch64 assembler | `class Emitter`, `Bind()` |
| `Source/Common/HostFeatures.cpp` | Host feature detection, errata, `HostFeatures` overrides | `FetchHostFeatures()`, `HandleErrata()`, `OverrideFeatures()` |

## 3. From IR to machine code

`Arm64JITCore::EmitJITCode()` in `FEXCore/Source/Interface/Core/JIT/JIT.cpp` takes an `IRListView` that has already been through the passes, including register allocation (`RegisterAllocationPass`, F1's file [03](03-ir-and-passes.md)).

1. It sets a restart point with `FEXCore::UncheckedLongJump::SetJump(ThreadState->RestartJump)`. Two failures come back here: a branch that does not encode (`RestartOptions::Control::EnableFarARM64Jumps`) and an overflow of the temporary buffer (`NeedsLargerJITSpace`, which doubles `SSANodeMultiplier`). `UncheckedLongJump` is used because Windows-on-ARM setups do not get `std::longjmp`.
2. It claims a per-thread temporary buffer of `AlignUp(2 * FEX_PAGE_SIZE + SSACount * SSANodeMultiplier, FEX_PAGE_SIZE)` bytes. `SSANodeMultiplier` starts at 24 bytes (six instructions) per SSA node. The last page is a guard: `ThreadState->JITGuardPage` points at it and the fault handlers long-jump back with `NeedsLargerJITSpace` (`Source/Tools/LinuxEmulation/LinuxSyscalls/SignalDelegator.cpp`; `Source/Windows/Common/JITGuardPage.h` `HandleJITGuardPage()`).
3. It writes a `JITCodeHeader` (one `uint32_t` offset to the tail) and then walks `IR->GetBlocks()`. For each op a `switch` generated from `IR.json` (`IRDefines_Dispatch.inc`, `REGISTER_OP`) calls `Op_<Name>(IROp, Node)`. An op with no handler goes to `Op_Unhandled()`, which calls an interpreter fallback if `InterpreterOps::GetFallbackHandler()` has one; otherwise it asserts in assertion builds and emits nothing in a release build.
4. Internal branches are lazy. `Op_Jump` only records `PendingTargetLabel`; the next block's start emits `b` unless the target is the block that follows (fall-through). `Op_CondJump` emits a `b.cond` on NZCV, or `cbz`/`cbnz`/`tbz`/`tbnz` on a GPR, and leaves the false target pending. A pending branch whose label is already bound (a backward branch, a loop) first gets `EmitSuspendInterruptCheck()`.
5. Each block marked `EntryPoint` gets a guest entry: `EmitEntryPoint()` stores the address of the header in `State.InlineJITBlockHeader` (this is how fault handlers find the block), checks TF when `CheckTF` is set, reserves the spill area on the host stack, and runs the suspend check.
6. After the last block it emits one jump thunk per linked exit (section 6), the shared literal for the exit linker, and the `JITCodeTail` followed by the RIP table.
7. It bump-allocates the final size in the shared code buffer, `memcpy`s the code there, rebases the entry points by the delta, and flushes the instruction cache for the code part (`ClearICache()`).

**Why a temporary buffer:** emission takes no lock, and the shared buffer is touched once, by an atomic compare-and-swap on `CodeBuffer::CodeBufferOffset` (`CodeBuffer::AtomicAllocateBuffer()`). The cost is that the cursor address during emission is not the run-time address, which is why the ADRP/ADR constant path in `LoadConstant()` is disabled (`&& false` in the condition) [src].

**Ops are organised by kind**, one `DEF_OP(Name)` per IR op: at the pin `VectorOps.cpp` has 135, `ALUOps.cpp` 74, `MemoryOps.cpp` 47, `ConversionOps.cpp` and `EncryptionOps.cpp` 17 each, `MiscOps.cpp` 14, `AtomicOps.cpp` 11, `BranchOps.cpp` 10, `MoveOps.cpp` 2 (counted with `grep -c 'DEF_OP('`).

**The block tail** (`CPUBackend::JITCodeTail` in `FEXCore/Source/Interface/Core/CPUBackend.h`) holds the block size, entry `RIP`, `GuestSize`, `SingleInst`, `SpinLockFutex` and the RIP table: pairs of variable-length integers (`FEXCore::Utils::vl64pair`) giving host-PC and guest-RIP deltas from the previous entry, one per guest instruction start. `ContextImpl::RestoreRIPFromHostPC()` walks them linearly. The comment explains the trade: smaller tails, slower recovery, and recovery is rare.

## 4. Registers: the static mapping, temporaries and the allocator's pool

The tables are in `FEXCore/Source/Interface/Core/ArchHelpers/Arm64Emitter.cpp`, `namespace x64` (64-bit guests, two variants) and `namespace x32` (32-bit guests). The constructor `Arm64Emitter::Arm64Emitter()` picks them by `Config.Is64BitMode()`. The index into `SRA` is the `X86State::X86Reg` value (`REG_RAX` = 0 … `REG_R15` = 15, `FEXCore/include/FEXCore/Core/X86Enums.h`); `GetX86RegRelationToARMReg()` relies on that order.

**GPRs, 64-bit guest:**

| Guest | RAX | RCX | RDX | RBX | RSP | RBP | RSI | RDI | R8 | R9 | R10 | R11 | R12 | R13 | R14 | R15 | PF | AF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Linux, WOW64 (`#ifndef ARCHITECTURE_arm64ec`) | x4 | x7 | x5 | x6 | x8 | x9 | x10 | x11 | x12 | x13 | x14 | x15 | x16 | x17 | x19 | x29 | x26 | x27 |
| ARM64EC | x8 | x0 | x1 | x27 | x23 | x29 | x25 | x26 | x2 | x3 | x4 | x5 | x19 | x20 | x21 | x22 | x9 | x24 |

- RAX and RDX sit in x4 and x5 "so we can coalesce cmpxchg": they form an even/odd pair for `CASP` (section 6 of [06](06-memory-model-tso-smc-signals.md)).
- The ARM64EC column is constrained by the ARM64EC calling convention [lead: Microsoft's ARM64EC ABI document]; the source comment says RSP's slot "isn't specified by the ARM64EC ABI", so FEX chose x23. PF/AF are pinned to x9/x24 there because x26/x27 hold guest registers (the source comment says "r11/r12", the code says `r9` and `r24`: the code wins).
- PF and AF are SRA slots 16 and 17 (`CPUState::PF_AS_GREG`, `AF_AS_GREG`) and must be last in `SRA`; they are spilled as a pair to `State.pf_raw`/`af_raw` with one `stp`.
- 32-bit guests (`x32::SRA`) map only EAX…EDI (x4, x7, x5, x6, x8, x9, x10, x11) plus PF/AF, and give the freed x12–x17, x19 and x29 to the allocator: `x32::RA` has 14 registers against 7 for 64-bit guests.

**Vectors:** 64-bit Linux/WOW64 maps XMM0–15 to v16–v31 (`x64::SRAFPR`) and allocates v2–v15 (`RAFPR`); ARM64EC maps XMM0–15 to v0–v15 and allocates v18–v31. 32-bit guests map XMM0–7 to v16–v23. v0/v1 (v16/v17 on ARM64EC) are the vector temporaries `VTMP1`/`VTMP2`.

**Fixed roles** (`FEXCore/Source/Interface/Core/ArchHelpers/Arm64Emitter.h`):

| Name | Linux / WOW64 | ARM64EC | Role |
|---|---|---|---|
| `STATE` | x28 | x28 | `CpuStateFrame*` |
| `TMP1`…`TMP4` | x0–x3 | x10–x13 | Scratch. On Linux they double as ABI argument registers (`TMP_ABIARGS` true) |
| `REG_CALLRET_SP` | x25 | x17 | Shadow call-return stack pointer |
| `PRED_TMP_16B`, `PRED_TMP_32B` | p6, p7 | p6, p7 | SVE predicates for the first 16 / 32 bytes |
| `PRED_X87_SVEOPT` | p2 | p2 | `ptrue VL5` of halfwords for 80-bit x87 loads and stores |
| `EC_CALL_CHECKER_PC_REG`, `EC_ENTRY_CPUAREA_REG` | — | x9, x17 | ARM64EC entry and exit ABI |

The header comment says "Only x3 can be used across spill boundaries" for the temporaries. `ENTRY_FILL_SRA_SINGLE_INST_REG` is `TMP2`: non-zero on entry forces a single-instruction block (used for inline SMC handling).

**The allocator's pool** is whatever is left: `x64::RA` is x20–x24, x30, x18 (7 registers, `RAPairs` 4) on Linux; x6, x7, x14–x16, x30 on ARM64EC. The constructor of `Arm64JITCore` gives the counts to the register-allocation pass (`RAPass->AddRegisters()` for `GPR`, `GPRFixed`, `FPR`, `FPRFixed`, and `SetNumPairRegs()`). `GetReg()` and `GetVReg()` turn a `PhysicalRegister` back into a host register: class `GPRFixed`/`FPRFixed` index the SRA table, `GPR`/`FPR` the pool.

**Spill slots** live on the host stack, `MaxSpillSlotSize` = 32 bytes each (enough for a 256-bit vector), reserved by `EmitEntryPoint()` and released by `ResetStack()` before every exit that does not return (`DEF_OP(SpillRegister)`, `DEF_OP(FillRegister)` in `MemoryOps.cpp`).

**Why SRA:** guest registers never touch memory inside a block, and `LoadRegister`/`StoreRegister` become register moves or nothing. The cost is that every call out of JIT code has to spill the SRA set to `CpuStateFrame::State` first, because Linux maps most guest registers to caller-saved host registers ("All but x19 and x29 are caller saved").

## 5. Calls out of generated code

There are three ways to call C++ from JIT code, chosen per case:

| Kind | What is saved | Used by |
|---|---|---|
| **Leave the block**: `SpillStaticRegs()`, `ResetStack()`, branch to a dispatcher handler that never returns to the block | All SRA GPRs, NZCV (to `State.flags[24]`), PF/AF, all SRA vectors, `REG_CALLRET_SP` | `DEF_OP(Syscall)` → `ThreadDispatchSyscallHandler`; `DEF_OP(CPUID)` → `ThreadDispatchCPUIDHandler`; `DEF_OP(ThreadRemoveCodeEntry)` |
| **Full ABI call in place**: `SpillStaticRegs()` + `PushDynamicRegs()`, `blr`, then the reverse | SRA to the frame, allocated registers on the host stack | `DEF_OP(Thunk)`, `DEF_OP(XGetBV)` |
| **Fallback ABI thunk**: `blr` to a per-signature thunk made by `Dispatcher::GenerateABICall()`; the thunk does `SpillForABICall()`/`FillForABICall()` | With `SupportsPreserveAllABI`, only what preserve_all does not keep (`SpillForPreserveAllABICall()`); otherwise the full spill | x87 soft-float and SSE4.2 string fallbacks via `Op_Unhandled()` (`FABI_*` signatures) |

- **NZCV is always saved** by `SpillStaticRegs()` unless `.NZCV = false` (the thunk path), because "it is always static and almost certainly clobbered by the subsequent code".
- **FPCR**: on hosts with `SupportsAFP`, `SpillStaticRegs()` clears FPCR.NEP, AH and FIZ before calling out, and `FillSpecialRegs()` sets NEP and AH again (and FIZ from MXCSR.DAZ when asked) on the way in. C++ code therefore always runs with the architectural default FP behaviour. See [05](05-flags-x87-and-vectors.md#7-mxcsr-fpcr-nan-and-denormals).
- **preserve_all**: `SupportsPreserveAllABI` is `FEX_HAS_PRESERVE_ALL_ATTR`, a build-time property (`Source/Common/HostFeatures.cpp`), and can be forced off with `HostFeatures=disablepreserveallabi`. The callee-saved set follows from LLVM's preserve_all text quoted at the top of `Arm64Emitter.cpp` (everything except x0–x8 and x16–x18, plus the low 128 bits of v8–v31): x9–x15, x19–x29 and the low 128 bits of v8–v31; x30 is clobbered by the call. On SVE-256 hosts the top halves of all SRA vectors must be spilled as well.
- **The Linux syscall path** sets `CpuStateFrame::InSyscallInfo` to 0xFFFF while in C++ (the signal handler reads it), refills SRA with x1/x2 as temporaries so the result register the frontend chose is not lost, clears `InSyscallInfo`, and probes L1 for the return RIP. That L1 probe was added in `502a1900e` (23 Oct 2026); `26d8ec55f` (9 Nov 2026) made it check TF first, because a hit jumped into a block compiled without the single-step trap [log].
- **`DEF_OP(ProcessorID)`** (RDTSCP/RDPID) reads `TPIDRRO_EL0` when the kernel exposes the CPU index there (`SupportsCPUIndexInTPIDRRO`); otherwise, on Linux, it issues an inline `getcpu` `svc` with only x8 spilled, and dies on Windows.

## 6. The dispatcher, the block caches and block linking

**The dispatcher** (`Dispatcher::EmitDispatcher()` in `FEXCore/Source/Interface/Core/Dispatcher/Dispatcher.cpp`) is emitted once per context into `MAX_DISPATCHER_CODE_SIZE` (four pages). Its addresses go into every thread's `CpuStateFrame::Pointers` through `Dispatcher::InitThreadPointers()`.

1. **Entry** (`DispatchPtr`): push callee-saved registers, `mov STATE, x0`, save the host SP in `ReturningStackLocation` (used to unwind on thread exit), `FillStaticRegs()`, load RIP.
2. **Loop top** (`AbsoluteLoopTopAddress`, `Pointers.DispatcherLoopTop`): load `State.rip`. On ARM64EC, test the PEB's EC code bitmap and leave through `Pointers.ExitFunctionEC` when the target is native ARM64 code. If TF is set, go to `CompileSingleStep`.
3. **L2 lookup**, only when `DisableL2Cache` is false: page index into `Pointers.L2Pointer`, then the 16-byte entry. A hit also fills L1 and `br`s. **`DisableL2Cache` defaults to true** (`FEXCore/Source/Interface/Config/Config.json.in`), so by default the loop top goes straight to the miss path.
4. **Miss** (`NoBlock`): inside `EmitSignalGuardedRegion()` (which bumps `DeferredSignalRefCount` on Linux and sets the in-syscall-callback byte of the thread's CPU area on ARM64EC, `CPU_AREA_IN_SYSCALL_CALLBACK_OFFSET`), spill SRA, call `ContextImpl::CompileBlock(CTX, Frame, RIP, 0)`, fill SRA, `br` to the result.
5. **Stop, pause, signal return**: `ThreadStopHandlerAddressSpillSRA` spills and returns from `DispatchPtr`; the pause handler calls `SleepThread` and ends in `hlt 0`; the two signal-return addresses are `hlt 0` instructions the signal code recognises. `Dispatcher::MakeSignalDelegatorConfig()` hands all of these, plus the SRA mapping, to the frontend's signal delegator.

**The three cache levels** (`FEXCore/Source/Interface/Core/LookupCache.h`):

| Level | Shape | Where probed | Lock | Cost |
|---|---|---|---|---|
| L1 | Direct-mapped array of `{HostCode, GuestCode}` indexed by `RIP & L1PointerMask`, per thread | Inline at every indirect block exit, after syscalls and CPUID, and first in `LookupCache::FindBlock()` | None for reads | 6 instructions inline plus `br` (`DEF_OP(ExitFunction)`) |
| L2 | Page table over the guest VA (`VirtualMemSize >> 12` pointers) to 4096-entry pages, per thread | Dispatcher loop top and `FindBlock()`, **only if `DisableL2Cache` is 0** | Shared read lock in C++ | About a dozen instructions in the dispatcher |
| L3 | `GuestToHostMap::BlockList`, a `robin_map` from RIP to `BlockEntry`, one per `CodeBuffer`, shared by all threads on that buffer | `FindBlock()` | Shared read lock | Hash lookup in C++ after a spill and a call |

- **L1 sizing**: with `DynamicL1Cache` (default true) L1 starts at `MIN_L1_ENTRIES` (8 Ki entries, 128 KiB) and doubles up to `MAX_L1_ENTRIES` (1 Mi entries, 16 MiB) when L2/L3 hits per second reach `DynamicL1CacheIncreaseCountHeuristic` (default 250), and halves below `DynamicL1CacheDecreaseCountHeuristic` (default 50), sampled once per second (`LookupCache::UpdateDynamicL1Stats()`). The mask in `State.L1Mask` is pre-shifted by 4.
- **Why L2 is off:** the option text says it saves memory and "can potentially introduce more stutters" [doc: `Config.json.in`]. With it off, every L1 miss costs a spill, a call and a hash lookup.
- **Invalidation of one block** clears the L1 entry's `GuestCode` but leaves `HostCode`, "so that concurrent lookups won't read a null pointer" (`LookupCache::InvalidateCache()`). The comment calls this a soft guarantee that "hasn't been thoroughly tested".

**Block linking** (comment block in `DEF_OP(ExitFunction)` in `FEXCore/Source/Interface/Core/JIT/BranchOps.cpp`, and `Arm64JITCore::ExitFunctionLink()` in `JIT.cpp`). A block exit with a constant target emits a `b` to its jump thunk (or `bl` for a call with a known return block). The thunk, emitted after the multiblock, is:

```
00: b 0x8              ; becomes "ldr TMP1, 0x10" once linked out of range
04: br TMP1
08: ldr TMP1, <shared exit linker>
0c: blr TMP1           ; LR now points at the ExitFunctionLinkData below
10: HostCode  18: GuestRIP  20: CallerOffset
```

On first execution the exit linker (`ExitFunctionLinkerAddress`) spills SRA and calls `ExitFunctionLink(Frame, Record = LR)`, which:

1. skips linking when TF is set (returns `DispatcherLoopTop`);
2. looks the target up, compiling it if needed, under a shared lock of `CodeInvalidationMutex`; if compilation moved this thread to a new code buffer, returns the address without linking, so old code never links into new code;
3. takes the map's write lock and, if the target is within ±128 MiB (`IsInt26`), overwrites the caller's `b`/`bl` with a direct branch (a call is recognised by the `adr TMP1, 0xC` that precedes it); otherwise stores `HostCode` in the record and rewrites the thunk's first word into an `ldr`;
4. registers a delinker with `AddBlockLink()`. `GuestToHostMap::Erase()` runs every delinker for that destination, restoring the branch to the thunk (`DirectBlockDelinker()`, `IndirectBlockDelinker()`).

Each patch is a single relaxed 32-bit store followed by `ClearICache()`; the out-of-range case writes `HostCode` first, with `dc cvau; dsb ish`, then the `ldr`, so another thread never sees the `ldr` before the address.

**Returns and indirect branches.** A guest `call` with a known return block pushes `{guest return RIP, host return address}` on the shadow stack (`stp …, [REG_CALLRET_SP, -0x10]!`); a call without one pushes zeros. A `ret` pops a pair, compares the guest RIP with the target, and on a match does `ret TMP2` to the host address, which keeps the host return predictor in step. Otherwise it falls through to the L1 probe. On an L1 miss the exit stores RIP and branches to the loop top. The shadow stack is `InternalThreadState::CALLRET_STACK_SIZE` (4 MiB) with a guard page on each side; it starts at a quarter of the way up (`GetCallRetStackInfo()` `DefaultLocation`), and a fault on a guard page resets `x25` to that location (`Source/Tools/LinuxEmulation/LinuxSyscalls/SyscallsSMCTracking.cpp`). It is discarded (`VirtualDontNeed`) on every cache clear, code-buffer switch and invalidation that hit cached code, so it never points at freed code.

## 7. Code buffers

`FEXCore/Source/Interface/Core/SharedCodeBufferManager.cpp`:

- `INITIAL_CODE_SIZE` 16 MiB; `MAX_CODE_SIZE` 128 MiB, because more "means we will have to encode longer jumps" (the `b`/`bl` range used by linking).
- `CodeBuffer::CodeBuffer()` maps the buffer read-write-execute, makes the last page `ProtectOptions::None` (a guard), names it `FEXMemJIT` unless JIT symbol naming is on, and asks for transparent huge pages ("reduce the amount of iTLB misses dramatically"). On Linux, `AllocateNew()` logs an error when MDWE (no write-and-execute mappings, Linux 6.3) is enabled, since FEX's JIT needs RWX.
- Each `CodeBuffer` owns its L3 map (`CodeBuffer::LookupCache`, a `GuestToHostMap`).

**When a buffer fills** (`Arm64JITCore::AllocateCodeBufferInSharedCache()`): `ContextImpl::ClearCodeCache(Thread)` with the default `NewCodeBuffer = true` calls `Arm64JITCore::ClearCache()`, which starts a buffer twice the size (capped) via `AcquireNewSharedCodeBuffer()` and swaps the thread's L1/L2 to the new, empty map. Nothing is copied: every hot block is recompiled. Other threads keep running from the old buffer. At their next compile `CPUBackend::CheckCodeBufferUpdate()` moves them, clears their L1/L2 and shadow stack. The old buffer is a `shared_ptr` and is freed when the last thread lets go; `RegisterForSignalHandler()` keeps it while `SignalHandlerRefCounter` is non-zero, because a signal frame may return into it.

**Why generations instead of clearing in place:** the comment on `SharedCodeBufferManager` calls the scheme a "partially persistent data structure": a lossy change makes a new version in the modifying thread, and old versions "persist as read-only data for use by the other threads". Clearing in place would instead have to stop every thread that may be running the old code [inferred].

**Cost:** a reset is a burst of recompilation on every thread, visible as stutter. `db3817a26` (22 Aug 2026) fixed a bug where each new buffer came out slightly smaller than the last, "catastrophic performance" once a game filled the first buffer [log].

## 8. The emitter (`CodeEmitter/`)

`CodeEmitter/CodeEmitter/Emitter.h` is FEX's own AArch64 assembler, written "to avoid the performance cost of the vixl emitter" (header comment). vixl remains only as the optional disassembler and simulator (`VIXL_DISASSEMBLER`, `VIXL_SIMULATOR`).

- Instructions are inline functions in `.inl` files by class (`ALUOps.inl`, `LoadstoreOps.inl`, `ASIMDOps.inl`, `SVEOps.inl`, `ScalarOps.inl`, `BranchOps.inl`, `SystemOps.inl`), writing 32-bit words into `ARMEmitter::Buffer`. Most take an explicit `ARMEmitter::Size` or `SubRegSize` first, so a handler can select the size without branching.
- Checks are `LOGMAN_THROW_A_FMT` assertions on operands (immediate ranges, register sequences such as `AreVectorsSequential()`). They exist only in assertion builds; a release build encodes whatever it is given.
- **Labels**: `BackwardLabel`, `ForwardLabel`, `BiDirectionalLabel`. `Bind()` patches every recorded forward reference and returns false when one is out of range (`ForwardLabel::InstType::B` ±128 MiB, `BC` and `RELATIVE_LOAD` ±1 MiB, `TEST_BRANCH` ±32 KiB). The JIT wraps every branch in `b_OrRestart()`, `cbz_OrRestart()`, `BindOrRestart()` and so on (`JITClass.h`): on failure the conditional and compare/test forms and `BindOrRestart()` long-jump to the restart point (an unconditional `b`/`bl` beyond ±128 MiB aborts with `ERROR_AND_DIE_FMT` instead), and the second attempt (`RequiresFarARM64Jumps`) emits an inverted short branch around an unconditional `b`, and `LongAddressGen()` for `adr`.
- **Immediates**: `Arm64Emitter::LoadConstant()` picks `movn`, a logical-immediate `orr`, `movn`+`movk`, or `movz`+`movk` per non-zero halfword. With `PadType::AUTOPAD` and code relocations on (`SupportCodeRelocations`, true only while writing a cache, validating, or writing the disk cache: `ContextImpl::RequiresRelocatableConstants()`) it pads with `nop`s to a fixed width (four instructions for a 64-bit constant without `MaxBytes`) so a relocation can rewrite it. `c0c95da79` (15 Jul 2026) fixed this condition, which had padded at run time and not when generating caches [log].
- **Host features are not checked by the emitter.** It will emit SVE or LSE instructions on any host. Every gate is in the op handlers: `HostSupportsSVE128`, `HostSupportsSVE256`, `HostSupportsAVX256`, `HostSupportsAFP`, `HostSupportsRPRES` members of `Arm64JITCore`, and `CTX->HostFeatures.Supports*` elsewhere. A handler that forgets its gate produces SIGILL on hosts without the feature.

## 9. Relocations

`FEXCore/Source/Interface/Core/JIT/Relocations.h` lists what has to be fixed up when code is stored and loaded at another address or for another guest base: `RELOC_NAMED_SYMBOL_LITERAL` (at the pin only `SYMBOL_LITERAL_EXITFUNCTION_LINKER`), `RELOC_NAMED_THUNK_MOVE` (host thunk pointer by SHA-256), `RELOC_GUEST_RIP_LITERAL` and `RELOC_GUEST_RIP_MOVE` (made relative to the binary base in `Arm64JITCore::TakeRelocations()`), and four kinds the disk cache can patch (`RELOC_GUEST_PATCHABLE_DATA_MOVE`, `RELOC_GUEST_PATCHABLE_RIP_LITERAL`, `RELOC_GUEST_PATCHABLE_RIP_MOVE`, `RELOC_GUEST_PATCHABLE_CRC_MOVE`). Moves are emitted at a fixed width so they can be rewritten in place. `CodeCache::ApplyCodeRelocations()` applies them (code caching is F3's file [07](07-code-cache-and-performance.md)). `fc8ef0e72` (1 Mar 2026): a JIT restart must discard the relocations of the abandoned attempt; `EmitJITCode()` now truncates `Relocations` to `PrevNumAllocations` [log].

## 10. Thread state the generated code reads

`FEXCore/include/FEXCore/Core/CoreState.h`. `CpuStateFrame` starts with `CPUState State` (64-byte aligned), then `ReturningStackLocation`, `InSyscallInfo`, `SynchronousFaultData`, `SignalHandlerRefCounter`, `Thread`, `SuspendDoorbell` (Windows only) and `JITPointers Pointers`.

| Field | Read or written by generated code for |
|---|---|
| `State.InlineJITBlockHeader` | Written at every entry point; fault handlers find the block from it |
| `State.DeferredSignalRefCount` | Incremented and decremented around signal-guarded regions ([06](06-memory-model-tso-smc-signals.md)) |
| `State.pf_raw`, `af_raw` | PF/AF spill pair (must be ≤ 252 bytes in, adjacent: `static_assert`s) |
| `State.rip`, `gregs[16]` | Exit RIP; SRA spill target (`gregs[15]` ≤ 504 for `ldp`/`stp`) |
| `State.L1Pointer`, `L1Mask` | Inline L1 probe, loaded with one `ldp` (adjacent, ≤ 504) |
| `State.callret_sp` | Shadow stack pointer across spills |
| `State.xmm`, `avx_high` | XMM/YMM spill target; `avx_high` holds YMM upper halves when not using SVE-256 |
| `State.flags[48]` | Per-flag bytes; `flags[24]` holds NZCV |
| `State.mxcsr`, `FCW`, `AbridgedFTW` | MXCSR, x87 control word (default 0x37F), abridged tag word |
| `InSyscallInfo` | 0 outside C++, non-zero while a syscall or inline `svc` runs |
| `SynchronousFaultData` | Signal, trap number, `si_code`, error and fault address for `DEF_OP(Break)` and the TF check, before jumping to `Pointers.GuestSignal_SynchronousFault` |
| `Pointers.*` | Every C++ entry point, ABI thunk, dispatcher address, named vector constant table and fallback handler (`JITPointers`); the whole struct must end within 32760 bytes of the frame so one `ldr` reaches it |

Two consequences: a field moved past an `ldp`/`stp` or `ldr` reach breaks the build through the `static_assert`s, not at run time; and generated code bakes `CPUState` offsets into its loads and stores, so its layout is part of the disk-cache format [inferred; `065ea01e1` bumped the disk-cache version for a change that touched `CoreState.h` and code generation].

## 11. Exits, multiblock regions, thunks and suspension

- **Multiblock** (`Multiblock`, default true) lets the frontend follow branches into one compilation unit with several entry points; `MaxInst` (default 5000) bounds a block. The option text warns of "long JIT compilation times and stutter". Each entry point is a separate L3 entry pointing into the same host block.
- **Single-step and TF**: with TF set the dispatcher compiles one-instruction blocks (`ContextImpl::CompileSingleStep()`), and `EmitTFCheck()` raises `SIGTRAP` / `X86_TRAPNO_DB` without a host fault. Bit 1 of `flags[RFLAG_TF_RAW_LOC]`, when clear, blocks TF for one instruction after a context switch (`EmitTFCheck()` clears it when it raises the trap, and the next check finds it clear, lets that one instruction run and sets it again), because x86 checks TF after an instruction and FEX checks before.
- **Faults raised by guest code** (`DEF_OP(Break)`, the CPUID-faulting stub in the dispatcher, the TF check) do not fault the host on ARM64EC since `27cfd41bf` (13 Oct 2026, in FEX-2611) and on WOW64 since `5b5ac681f` (22 Nov); on Linux `ff2e21451` (23 Nov) moved the handler to the frontend ("not technically fault free"), and `065ea01e1` (23 Nov) then removed the old in-backend path [log]. The code stores `SynchronousFaultData` and branches to `GuestSignal_SynchronousFault`, which spills and calls the frontend's `SynchronousExceptionHandler`. The comment says "Some games abuse SIGILL/SIGTRAP/SIGSEGV heavily and the fault overhead is visible."
- **Suspension**: `EmitSuspendInterruptCheck()` at every entry point and loop back-edge. With `NeedsPendingInterruptFaultCheck` (gdbserver) it stores to `InternalThreadState::InterruptFaultPage`; the Linux signal delegator `mprotect`s that page `PROT_NONE` to make the store fault and stop the thread (`Source/Tools/LinuxEmulation/LinuxSyscalls/SignalDelegator.cpp`). On Windows it reads `SuspendDoorbell` and executes `brk 0xCAFE` when set.
- **Thunks** (`DEF_OP(Thunk)`): host-library calls by SHA-256 name, through a full ABI call; the pointer is a `RELOC_NAMED_THUNK_MOVE`. Re-entry from a thunk callback uses `CallbackPtr`, which pushes a zero pair on the shadow stack and a return trampoline on the guest stack, and raises `SignalHandlerRefCounter` so no code buffer is freed under it.

## Invariants

- **I1.** `STATE` (x28) holds the current `CpuStateFrame*` in all generated and dispatcher code (`Arm64Emitter.h`). Broken: every state access goes to the wrong thread.
- **I2.** `SRA` index i holds `X86Reg` i, and PF/AF are the last two entries (`Arm64Emitter.cpp`, comment "PF/AF must be last"; `LoadPF`/`LoadAF` read `StaticRegisters[size - 2]` and `[size - 1]`; `MakeSignalDelegatorConfig()` drops the last two). Broken: signal contexts and the frontend's register view disagree with the JIT.
- **I3.** No C++ runs with guest registers only in host registers: every call path spills SRA or uses preserve_all with the documented callee-saved set (`SpillForABICall()`). Broken: guest registers corrupted after a syscall or fallback, often only on one ABI (Linux versus ARM64EC tables differ).
- **I4.** Code never links from an older code buffer into a newer one (`ExitFunctionLink()` returns unlinked when `LookupCache->Shared` changed). Broken: a freed buffer is jumped into after the old generation is released.
- **I5.** Every exit that does not return to the block calls `ResetStack()` first (`dbbda7b2b`, 10 Nov 2026, fixed CPUID and other exits that leaked host stack per execution) [log].
- **I6.** `CodeBuffer` allocations and JIT block sizes are 16-byte aligned (`AtomicAllocateBuffer()` asserts; `EmitJITCode()` asserts `CodeData.Size % 16 == 0`); the jump-thunk records are 8-aligned for their 64-bit atomic store. `dfcbdac34` fixed tail alignment that had left up to 12 bytes unaccounted [log].
- **I7.** Writers to L2, L3, `CodePages` and L1 hold the map's write lock; L1 reads are lock-free and only the owning thread writes L1, except `Erase()` during cross-thread invalidation (comment above `LookupCache::AcquireWriteLock()`).
- **I8.** `CodeInvalidationMutex` is held shared for every compile and link and uniquely for every invalidation (`CompileBlock()`, `ExitFunctionLink()`; asserts in `InvalidateCodeBuffersCodeRange()`), so no block is compiled from code that is being invalidated.

## Pitfalls

- **P1.** Reading the comment block "Our allocation: X0 = ThreadState, X1 = MemBase …" in `EmitJITCode()`: it is stale. `STATE` is x28, there is no memory-base register, and the tables in section 4 are what the code uses. Likewise "lock contention of CodeBufferWriteMutex": no such mutex exists at the pin.
- **P2.** Assuming the dispatcher checks L2 by default. `DisableL2Cache` defaults to true, so an L1 miss is a full C++ lookup; a profile showing `CompileBlock` hot may be lookups, not compiles (it returns early on an L1 or L3 hit).
- **P3.** Emitting a feature-specific instruction without its host-feature gate (`HostSupportsSVE256` and the like). The emitter does not check (section 8). Instruction-count JSON files that disable features (`"DisabledHostFeatures"` in `unittests/InstructionCountCI/Primary.json`) are the guard.
- **P4.** Using `TMP1`–`TMP4` across a `SpillStaticRegs()`/`FillStaticRegs()` pair, or assuming they are argument registers on ARM64EC (`TMP_ABIARGS` is false there; results need an explicit `mov`).
- **P5.** Comparing with `cmp` in a block exit: NZCV may hold live guest flags. The exits use `sub` + `cbz` ("Note: sub+cbnz used over cmp+br to preserve flags").
- **P6.** A JIT restart path that keeps side effects of the abandoned attempt (relocations: `fc8ef0e72`; the claimed temporary buffer is unclaimed on `NeedsLargerJITSpace`).
- **P7.** Setting any `HostFeatures` override silently recomputes `SupportsSVE256` from `ForceSVEWidth` (`OverrideFeatures()` ends with `Features->ProcessFeatures.SupportsSVE256 = ForceSVEWidth && ForceSVEWidth >= 256;`). On an SVE-256 host, `FEX_HOSTFEATURES=disableafp` alone turns off 256-bit SVE [src; inferred consequence]. Irrelevant on hosts without SVE.
- **P8.** Growing `CpuStateFrame` or `JITPointers` past an immediate's reach. `5006e0249` (21 Sep 2026) fixed a range check of `InterruptFaultPage` that was "right at the limit"; the code now falls back to a `str q0` form above 32760 [log].

## How to change it

Changes to FEX's back end are not prepared for upstream from here (FEX rule). For a private patch:

1. A new IR op: define it in `FEXCore/Source/Interface/IR/IR.json`, add `DEF_OP(Name)` in the file of its kind, gate every optional instruction on the matching host-feature member (`HostSupportsSVE128`, `CTX->HostFeatures.SupportsAFP` and so on), and add or update entries in `unittests/InstructionCountCI/` for each feature variant. `fcd1998ef` ("AVX-VNNI-INT(8/16)", 18 Oct 2026) touches `IR.json`, `VectorOps.cpp`, the frontend and the instruction-count JSON files together and is a current shape to read [log].
2. A new call out of JIT code: decide between leaving the block (spill, `ResetStack()`, dispatcher handler) and an in-place ABI call; on ARM64EC remember results arrive in x0/v0, not `TMP1`/`VTMP1`. Read `4b418a81a` and `229151f87` (Sep 2026), which turned invalidation and syscalls into block exits [log].
3. Anything in `CPUState` layout: keep the `static_assert`s, and expect a disk-cache format bump (`065ea01e1` bumped it for a `CoreState.h` change) [log].

## How to check

- **Disassembly**: `FEX_DISASSEMBLE=blocks` (or `dispatcher`, `stats`) prints vixl disassembly of each block, the dispatcher, or guest/host instruction counts and the "Blow-up Amt" ratio (`EmitJITCode()`); it needs a build with `VIXL_DISASSEMBLER`. Read a dump with the register table in section 4: `x28` is state, x4/x7/x5/x6 are RAX/RCX/RDX/RBX on Linux, `x26`/`x27` PF/AF, `mrs`/`msr nzcv` around flag fix-ups, `stp …, [x25, #-16]!` is a call push.
- **Instruction counts**: `unittests/InstructionCountCI/*.json` hold the expected host code per x86 instruction with forced host features; the run and update commands are in [10](10-testing-and-debugging.md#5-instruction-count-ci). Example from `Primary.json`, `add bl, cl` (8 instructions): `eor x27, x6, x7` (AF source), `add w26, w6, w7` (PF source), `bfxil x6, x26, #0, #8` (merge into RBX), and the `mrs`/`eor #0x20000000`/`msr` carry flip of [05](05-flags-x87-and-vectors.md#3-the-carry-inversion).
- **Symbols for perf**: `GlobalJITNaming`, `LibraryJITNaming`, `BlockJITNaming` (each default false) register JIT code with the JIT symbol writer; with any of them on, the buffer is not VMA-named (`a0ba36eb1`).
- **Cache behaviour**: per-thread counters such as `AccumulatedCacheMissCount`, `AccumulatedJITCount` and the cache read/write lock times (`LookupCache::FindBlock()`, `ContextImpl::CompileBlock()`) live in the shared-memory statistics of `FEXCore/include/FEXCore/Utils/SHMStats.h`, which `ProfileStats` (default false) turns on [inferred from the option text]; `FEX_DYNAMICL1CACHE=0` fixes L1 at its maximum for an A/B on lookup stutter, and `FEX_DISABLEL2CACHE=0` turns L2 on.

## In flux at the pin

- The synchronous-fault path is new: ARM64EC `27cfd41bf` (13 Oct 2026), WOW64 `5b5ac681f` (22 Nov), Linux `ff2e21451` (23 Nov), the old path removed in `065ea01e1` (23 Nov) [log].
- Syscall and invalidation exits through the dispatcher are from September 2026 (`229151f87`, `4b418a81a`), and the syscall-return L1 probe from October (`502a1900e`, `26d8ec55f`) [log].
- `EmitJITCode` was called `CompileCode` until `460990876` (2 Nov 2026); older patches and notes use the old name [log].
- SVE and SVE 2.1 code paths for AVX-VNNI and dot products were added in November (`61433d12d`, `6b7063bbf`); they do not run on hosts without SVE.

## Terms

- **SRA** (static register allocation): guest GPRs, XMMs and PF/AF live in fixed host registers in all generated code.
- **Multiblock**: one compiled unit holding several guest blocks, internal branches and entry points.
- **Jump thunk**: the per-exit stub after a multiblock that calls the exit linker until the exit is linked.
- **Block link / delink**: patching an exit to branch straight to its target, and undoing it when the target is erased.
- **Call-ret stack**: FEX's shadow stack of guest-return and host-return pairs, pointed to by `REG_CALLRET_SP`.
- **L1/L2/L3**: per-thread direct-mapped cache, per-thread page table (off by default), and the shared per-code-buffer map.
- **Code buffer generation**: a new, larger `CodeBuffer` with its own L3 map, started when the current one fills.
- **JIT restart**: the long-jump back to the start of `EmitJITCode()` after a branch that will not encode or a full temporary buffer.

## Not covered

- The register allocator itself and the IR passes ([03](03-ir-and-passes.md)); code caching and the disk cache ([07](07-code-cache-and-performance.md)); the ARM64EC entry and exit sequences beyond what the dispatcher shows ([09](09-wine-arm64ec-and-wow64.md)).
- `GenerateABICall()` was read only for its first cases; each `FABI_*` signature was not checked one by one.
- The vixl simulator paths (`VIXL_SIMULATOR`), `BLOCK_DEBUGGING`, and GDB JIT registration were not read.
- The `.inl` instruction encoders were sampled, not read in full; no claim here depends on a specific encoding.
- Whether the Fold 7's kernel and libc give FEX `SupportsCPUIndexInTPIDRRO` or THP on the code buffer was not measured.

<!-- anchors-ignore: IRDefines_Dispatch.inc | generated from IR.json at build time (FEXCore/Source/CMakeLists.txt) -->

# FEX memory model, self-modifying code and signals: TSO, atomics, invalidation, faults, threads

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand, diagnose and configure FEX; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** a multithreaded game hangs, deadlocks or corrupts data under FEX; you are deciding whether to change a TSO option for speed; a game crashes with SIGBUS or "Unhandled JIT SIGBUS"; a JIT, launcher or anti-tamper layer rewrites its own code; a signal arrives at the wrong time or a guest signal handler sees the wrong state; you need to know what is safe under which lock.
> **Read first:** [04](04-arm64-jit-backend.md) for code buffers, block caches and the register mapping; [09](09-wine-arm64ec-and-wow64.md) for the Windows side of TSO, exceptions and SMC.
> **Covers:** the TSO parts of `FEXCore/Source/Interface/Context/Context.h`, `FEXCore/Source/Interface/Core/OpcodeDispatcher.h` and `.cpp`, `FEXCore/Source/Interface/Core/Core.cpp`, `FEXCore/Source/Interface/Core/Frontend.cpp`; `FEXCore/Source/Interface/Core/JIT/MemoryOps.cpp` and `AtomicOps.cpp`; `FEXCore/Source/Utils/ArchHelpers/Arm64.cpp`; `Source/Tools/FEXInterpreter/FEXInterpreter.cpp`; in `Source/Tools/LinuxEmulation/LinuxSyscalls/`: `SignalDelegator.cpp`, `SyscallsSMCTracking.cpp`, `ThreadManager.cpp` and `.h`, `LinuxAllocator.cpp`, `Syscalls.h`; `docs/DeferredSignals.md`; the history of these since January 2026.

## 1. The model in one screen

```
x86 guarantees TSO           ARM64 is weakly ordered
-------------------           -----------------------
every load acquires    -->    GPR loads:  ldapr / ldapur (LRCPC, LRCPC2) or ldar
every store releases   -->    GPR stores: stlr / stlur
LOCK ops are full fences -->  LSE casal / ldaddal / swpal ..., or ldaxr/stlxr loops
vector loads/stores    -->    plain ldr/str unless VectorTSOEnabled (then dmb)
REP MOVS / STOS        -->    plain (or MOPS) unless MemcpySetTSOEnabled
stack (RSP) accesses   -->    always plain
unaligned atomic       -->    SIGBUS -> HandleUnalignedAccess -> back-patch to
                              ldr+dmb ishld / dmb ish+str (half barrier), or emulate CAS
code written by guest  -->    mtrack: page made read-only, write faults, page invalidated
                              in every thread's caches under CodeInvalidationMutex
async signal in a      -->    deferred: siginfo saved, InterruptFaultPage made PROT_NONE,
critical section              the store at the section's end faults and delivers it
```

- x86 programs assume total store order; ARM does not give it. FEX makes every guest memory access that could be shared an acquire load or release store, which costs throughput but keeps lock-free code correct. The options in `Config.json.in` trade correctness for speed, access class by access class.
- Acquire/release instructions on ARM need natural alignment (LSE2 relaxes this to within 16 bytes). x86 code does not care, so unaligned accesses fault, and FEX patches the faulting instruction in place into a plain access plus a barrier.
- Self-modifying code is caught by write-protecting pages that hold translated code. Invalidation clears lookup caches and unlinks blocks; it does not stop other threads.
- FEX defers asynchronous signals that arrive while a thread holds FEX locks, and delivers them when the section ends.

## 2. Map

| Area | File | Entry symbols |
|---|---|---|
| TSO configuration | `FEXCore/Source/Interface/Context/Context.h` | `UpdateAtomicTSOEmulationConfig`, `SetHardwareTSOSupport`, `IsAtomicTSOEnabled`, `IsVectorAtomicTSOEnabled`, `IsMemcpyAtomicTSOEnabled` |
| Per-access decision | `FEXCore/Source/Interface/Core/OpcodeDispatcher.h`, `.cpp` | `IsTSOEnabled`, `IsNonTSOReg`, `DecodeAddress`, `ForceTSOMode`, `SetForceTSO` |
| Forced TSO per instruction | `FEXCore/Source/Interface/Core/Core.cpp`, `FEXCore/Source/Interface/Core/Frontend.cpp` | `AddForceTSOInformation`, `FLAG_FORCE_TSO`, `AreMonoHacksActive` |
| TSO load and store code | `FEXCore/Source/Interface/Core/JIT/MemoryOps.cpp` | `DEF_OP(LoadMemTSO)`, `DEF_OP(StoreMemTSO)`, `DEF_OP(MemCpy)`, `DEF_OP(MemSet)` |
| Atomics | `FEXCore/Source/Interface/Core/JIT/AtomicOps.cpp` | `DEF_OP(CAS)`, `DEF_OP(CASPair)`, `DEF_OP(AtomicSwap)`, `DEF_OP(AtomicFetchAdd)` and siblings |
| Unaligned handler | `FEXCore/Source/Utils/ArchHelpers/Arm64.cpp`, `FEXCore/include/FEXCore/Utils/ArchHelpers/Arm64.h` | `HandleUnalignedAccess`, `UnalignedHandlerType`, `HandleCASPAL`, `DoCAS`, `RunCASAL` |
| Linux set-up | `Source/Tools/FEXInterpreter/FEXInterpreter.cpp` | `SetupTSOEmulation`, `SetupKernelUnalignedAtomics`, `InitMemoryRegions`, `InitAllocator` |
| SMC on Linux | `Source/Tools/LinuxEmulation/LinuxSyscalls/SyscallsSMCTracking.cpp`, `Syscalls.h` | `HandleSegfault`, `MarkGuestExecutableRange`, `InvalidateCodeRangeIfNecessary`, `GuestMprotect` |
| Invalidation | `ThreadManager.h`, `FEXCore/Source/Interface/Core/Core.cpp` | `InvalidateGuestCodeRange`, `InvalidateCodeBuffersCodeRange`, `InvalidateThreadCachedCodeRange` |
| Full SMC checks | `FEXCore/Source/Interface/Core/Core.cpp`, `FEXCore/Source/Interface/Core/JIT/BranchOps.cpp` | `CONFIG_SMC_FULL`, `ForceFullSMCDetection`, `_ValidateCode`, `_ThreadRemoveCodeEntry` |
| Signals | `Source/Tools/LinuxEmulation/LinuxSyscalls/SignalDelegator.cpp`, `docs/DeferredSignals.md` | `HandleGuestSignal`, `HandleDispatcherGuestSignal`, `SpillSRA`, `HandleSIGILL`, `HandleFrontendSIGSEGV`, `IsAsyncSignal` |
| Guest state at a fault | `FEXCore/Source/Interface/Core/Core.cpp` | `RestoreRIPFromHostPC`, `ReconstructCompactedEFLAGS` |
| Threads | `ThreadManager.cpp`, `FEXCore/Source/Interface/Core/Core.cpp` | `ThreadManager::CreateThread`, `ContextImpl::CreateThread`, `Pause`, `Stop`, `SleepThread` |
| 32-bit address space | `LinuxAllocator.cpp`, `FEXInterpreter.cpp` | `MemAllocator32Bit`, `Create32BitAllocator`, `StealMemoryRegion` |

## 3. TSO: the options and what each controls

**From configuration to the per-access decision [src].** `ContextImpl::UpdateAtomicTSOEmulationConfig()` derives three flags:
- with hardware TSO (`SupportsHardwareTSO`), all three are false;
- otherwise `AtomicTSOEmulationEnabled = TSOEnabled`;
- `VectorAtomicTSOEmulationEnabled = TSOEnabled && VectorTSOEnabled`;
- `MemcpyAtomicTSOEmulationEnabled = TSOEnabled && MemcpySetTSOEnabled`.

`OpDispatchBuilder::IsTSOEnabled(Class)` then decides each access. `ForceTSOMode::ForceEnabled` or `ForceDisabled`, if set, wins. Otherwise FPR accesses use the vector flag and GPR accesses the atomic flag. An access is also never TSO when `DecodeAddress` marks it `NonTSO`, which happens for:
- `MemoryAccessType::NONTSO` and `MemoryAccessType::STREAM` (non-temporal moves such as MOVNTDQ);
- a default access whose base or index register is RSP (`IsNonTSOReg`). Stack memory is assumed thread-private.

**The options (`FEXCore/Source/Interface/Config/Config.json.in`, Hacks section) [src].**

| Option | Default | Effect | Cost or risk |
|---|---|---|---|
| `TSOEnabled` | true | GPR loads and stores become acquire/release; LOCK ops are atomics | Off: "Highly likely to break any multithreaded application" |
| `VectorTSOEnabled` | false | vector loads get `dmb ishld` after, vector stores `dmb ish` before | A barrier per SSE/AVX access; slow |
| `MemcpySetTSOEnabled` | false | REP MOVS and REP STOS copy element by element with TSO accesses | Off: they use plain loads and stores, or FEAT_MOPS `cpy`/`set` when the host has MOPS (`DEF_OP(MemCpy)`, `DEF_OP(MemSet)`) |
| `HalfBarrierTSOEnabled` | true | unaligned TSO accesses are back-patched to plain access plus a barrier; the option text warns this "can be dangerous due to aligned loadstores through the same code now become non-atomic" | Off: back-patched to a plain access with no barrier (`UnalignedHandlerType::NonAtomic`) |
| `StrictInProcessSplitLocks` | false | the unaligned-atomic emulation takes a process-wide lock for accesses that cross 16 bytes or a cache line | Serialises every split lock in the process |
| `KernelUnalignedAtomicBackpatching` | true | asks a patched kernel to back-patch unaligned atomics itself | Needs downstream FEX kernel patches (section 5) |
| `VolatileMetadata` | true | PE volatile metadata tells FEX which instructions need TSO | Windows only; see [09](09-wine-arm64ec-and-wow64.md) |
| `MonoHacks` | true | known Unity ring-buffer offsets get forced TSO; smaller blocks for Mono code | Windows detection only (section 7) |

`ExtendedVolatileMetadata` (Misc section) adds metadata by configuration for WoW64 and ARM64EC.

**Hardware TSO [src].** `TSO::SetupTSOEmulation()` in `FEXInterpreter.cpp` calls `prctl(PR_GET_MEM_MODEL)`. If the kernel supports it, `TSOEnabled` is on and the model is the default, it calls `prctl(PR_SET_MEM_MODEL, PR_SET_MEM_MODEL_TSO)`; on success `SetHardwareTSOSupport(true)` turns all emulation off. "This flag gets inherited on thread creation, so FEX only needs to set it at the start." Only kernels with that prctl and hardware with a TSO mode support this. Whether the Fold 7's kernel and cores do is a [lead]: no file in this repository shows it. FEX defines the prctl numbers itself when the system headers lack them (`FEXCore/include/FEXCore/Utils/PrctlUtils.h`), which suggests the prctl is not in standard kernel headers [inferred]. On a Linux host FEXGetConfig's TSO report (since `bb4e81aa1`) shows the answer; under Wine the same prctl is tried through `FEXUnixLib_SetHardwareTSOControlHandler` in `Source/Windows/UnixLib/FEXUnixLib.cpp` ([09](09-wine-arm64ec-and-wow64.md)).

**Forced TSO by instruction [src].** `ContextImpl::AddForceTSOInformation()` stores ranges and instruction addresses. While translating a block that lies in a valid range *and* contains at least one listed instruction, `Core.cpp` sets `ForceTSOMode::ForceEnabled` for listed instructions and `ForceDisabled` for all others; a block in a valid range with no listed instruction keeps `NoOverride`. Otherwise, an instruction with `FLAG_FORCE_TSO` gets `ForceEnabled`. The frontend sets that flag only when `AreMonoHacksActive()`: on MOV loads and stores (opcodes 0x8B and 0x89) through a register plus displacement 0x80, 0x84, 0xC0 or 0xC4, Unity's ring-buffer fields (`Frontend.cpp`).

## 4. TSO: the generated code

**GPR loads (`DEF_OP(LoadMemTSO)`) [src].** In order of preference:
1. `SupportsTSOImm9` (FEAT_LRCPC2): `ldapurb`, `ldapurh`, `ldapur` with a 9-bit offset folded in;
2. `SupportsRCPC` (FEAT_LRCPC): `ldaprb`, `ldaprh`, `ldapr`;
3. neither: `ldarb`, `ldarh`, `ldar`.

For 16, 32 and 64 bits a `nop` follows the load: "Half-barrier once back-patched". 8-bit accesses get no `nop`, since they cannot be misaligned.

**GPR stores (`DEF_OP(StoreMemTSO)`) [src].** `stlur*` with LRCPC2, otherwise `stlr*`, with the `nop` placed *before* the store. LRCPC is a load-side feature only, so there is no store variant for it.

**Vector accesses [src].** Plain `ldr`/`str` (`ld1b`/`st1b` with `PRED_TMP_32B` for 256-bit). With `IsVectorAtomicTSOEnabled()`, a `dmb ishld` follows a load and a `dmb ish` precedes a store.

**Host features and errata [src].** `FetchHostFeatures()` in `Source/Common/HostFeatures.cpp` sets `SupportsRCPC` from LRCPC and `SupportsTSOImm9` from LRCPC2. `HandleErrata()` turns LRCPC2 off on Arm V2, V3, V3AE, X3, X4, X925, C1-Ultra and C1-Premium (erratum 3877900, LDAPUR). Qualcomm Oryon is not on that list, so on the Fold 7 FEX uses `ldapur` if the core reports LRCPC2 [inferred; read the host features on the phone to confirm, [lead]]. Instruction-count tests: `unittests/InstructionCountCI/FlagM/HotBlocks_TSO_32Bit.json`.

## 5. Unaligned atomics: fault and back-patch

**Why it faults [src, inferred].** Acquire/release and exclusive instructions need alignment; with FEAT_LSE2 they may be unaligned within a 16-byte granule. The comment in `DoCAS()` says "ARMv8.4 LSE2 solves all atomic issues except cross-cacheline". Commit `856fb1e63` (19 Apr 2026, for Snapdragon X2 Elite) notes that the "Fault granularity is still 16B which matches LSE2 requirements". So an x86 access that crosses a 16-byte boundary raises an alignment fault.

**Linux path [src].** `SignalDelegator`'s constructor picks `UnalignedHandlerType::HalfBarrier` if `HalfBarrierTSOEnabled`, otherwise `NonAtomic`. The SIGBUS handler then:
1. ignores faults outside JIT code (`IsAddressInCodeBuffer`) or with a code other than `BUS_ADRALN`;
2. counts `AccumulatedSIGBUSCount`;
3. calls `FEXCore::ArchHelpers::Arm64::HandleUnalignedAccess(Thread, Type, PC, GPRs)`;
4. adds the returned offset to PC.

**What `HandleUnalignedAccess` does [src].**
- **Emulated without patching** (the handler returns how many bytes to skip: 4 for one instruction, more for the ARMv8.0 LDAXP sequences of `HandleCASPAL_ARMv8`): CASPAL (CMPXCHG16B and 128-bit pairs), CASAL, the LSE atomic memory ops (`HandleAtomicMemOp`), LDAXP pairs, and LDAXR exclusive sequences (`HandleAtomicLoadstoreExclusive`, which falls through to back-patching when it cannot handle one). These run as CAS loops in C++: `DoCAS16`, `DoCAS32` and `DoCAS64` split an access that crosses 16 bytes into two aligned CASes, which can tear. `StrictInProcessSplitLocks` puts them under `CTX->StrictSplitLockMutex`. A split across a cache line also sets telemetry `TYPE_HAS_SPLIT_LOCKS`.
- **Back-patched** (`LDAR*`, `LDAPR*`, `LDAPUR*`, `STLR*`, `STLUR*`):
  - under the block's `InlineTail->SpinLockFutex`, the handler rewrites the instruction into a plain `ldr`/`ldur` or `str`/`stur`;
  - for loads it writes `dmb ishld` into the `nop` slot after the load; for stores, `dmb ish` into the slot before;
  - it clears the icache and returns 0 for loads and -4 for stores, so the store's new barrier runs.
  
  The writes use `std::atomic_ref` stores in a fixed order, the barrier before the access instruction, because "Due to code buffer sharing between threads, code must be carefully backpatched from last to first".
- **Another thread got there first:** if the instruction is already a plain load or store with the expected barrier, the handler returns 0 or -4 and does nothing.
- **Anything else** logs "Unhandled JIT SIGBUS" and the fault goes to the guest.

**The consequence [src, inferred].** Patching is per instruction, not per access. After one unaligned access, *every* later execution of that translated instruction is a plain access plus a barrier (until the block is invalidated and translated again [inferred]): a "half barrier", ordered like TSO but no longer single-copy atomic. That is what the `HalfBarrierTSOEnabled` description warns about. With `NonAtomic` it is not even ordered.

**Kernel assistance [src].** `UnalignedAtomic::SetupKernelUnalignedAtomics()` calls `prctl(PR_ARM64_SET_UNALIGN_ATOMIC, Flags)` with `PR_ARM64_UNALIGN_ATOMIC_EMULATE` always, `PR_ARM64_UNALIGN_ATOMIC_BACKPATCH` if `KernelUnalignedAtomicBackpatching`, and `PR_ARM64_UNALIGN_ATOMIC_STRICT_SPLIT_LOCKS` if `StrictInProcessSplitLocks`. That prctl "Interfaces with downstream FEX kernel patches"; on a kernel without them the call fails and the SIGBUS path above does all the work [inferred: the code ignores the return value].

**Windows [src].** ARM64EC and WOW64 call the same `HandleUnalignedAccess` on `EXCEPTION_DATATYPE_MISALIGNMENT` (`Source/Windows/ARM64EC/Module.cpp`, `Source/Windows/WOW64/Module.cpp`), with the handler type from `TSOHandlerConfig`. With `IsJIT = false` (ARM64EC native code), only emulation is possible, never patching. `14580c467` (14 Apr 2026) added atomic memory ops to that path because a game used unaligned critical sections. The configuration side is in [09](09-wine-arm64ec-and-wow64.md).

**Fixes [log].**
- `6216f22cb`: byte size in unaligned STLXR emulation.
- `538a9624e`: the zero register as an operand ("Our JIT never generated code like this").
- `856fb1e63`: STLXP checks the monitor before alignment, so the fault-granularity probe uses loads.

## 6. LOCK-prefixed instructions and other atomics

**Choice by host feature [src].** `SupportsAtomics` is FEAT_LSE; `FetchHostFeatures` warns "Expect bad performance" without it.

| x86 | With LSE | Without LSE (ARMv8.0) |
|---|---|---|
| LOCK CMPXCHG (8 to 64 bits) | `casal` (`DEF_OP(CAS)`) | `ldaxr` / compare / `stlxr` loop |
| LOCK CMPXCHG8B in 32-bit mode, CMPXCHG16B | `caspal` on an even/odd register pair, moved into place first if the allocator did not give one (`DEF_OP(CASPair)`) | `ldaxp` / `stlxp` loop |
| LOCK XADD, ADD, SUB, AND, OR, XOR | `ldaddal`, `ldclral`, `ldsetal`, `ldeoral` (`DEF_OP(AtomicFetchAdd)` and siblings) | exclusive loops |
| XCHG with memory (always locked) | `swpal` (`DEF_OP(AtomicSwap)`) | exclusive loop |
| LOCK ADC | `ldaddal` of source plus carry (`IncrementByCarry` then `_AtomicFetchAdd` in `ADCOp`) | exclusive loop |
| LOCK NOT | `ldeoral` with all ones (`_AtomicFetchXor`) | exclusive loop |
| LOCK NEG | a `casal` loop (`DEF_OP(AtomicFetchNeg)`) | `ldaxr` / `neg` / `stlxr` loop |

Tests: `unittests/ASM/Atomics/` (for example `unittests/ASM/Atomics/adc_atomic64.asm`, `unittests/ASM/Atomics/neg_atomic32.asm`), `unittests/InstructionCountCI/Atomics.json`, `unittests/InstructionCountCI/FlagM/Atomics.json`, `unittests/FEXLinuxTests/tests/signal/lock_inst.cpp`.

**Ordering [inferred from the instruction choice].** The `al` forms are acquire and release, which with TSO loads and stores elsewhere gives x86's "locked operations are full barriers" for the cases games depend on. FEX adds no separate `dmb` around them.

**MFENCE, LFENCE, SFENCE**: see [02](02-frontend-and-opcode-dispatcher.md) and [03](03-ir-and-passes.md).

## 7. Self-modifying code

**Modes (`SMCChecks`, default `mtrack`) [src].**

| Mode | Mechanism | Cost |
|---|---|---|
| `none` (`CONFIG_SMC_NONE`) | nothing; even `mmap`, `munmap`, `mprotect` and `shmat` do not invalidate (`InvalidateCodeRangeIfNecessary` checks it) | none; any code change runs stale code |
| `mtrack` (`CONFIG_SMC_MTRACK`) | pages holding translated code are made read-only; a write faults and invalidates the page | one fault and one invalidation per written page, then the page stays writable until code is translated from it again |
| `full` (`CONFIG_SMC_FULL`) | each instruction's bytes are CRC32-checked before it runs (`_ValidateCode`) | very slow: "Validate code before every run" |

**mtrack on Linux [src].**
- `MarkGuestExecutableRange()` (only in mtrack mode) runs when code is first translated from a range. It finds the VMAs and `mprotect`s their pages `PROT_READ`, including every mirror of a shared mapping.
- A write then raises SIGSEGV, and `SyscallHandler::HandleSegfault()` handles it:
  1. holds `VMATracking.Mutex` with signals masked ("Can't use the deferred signal lock in the SIGSEGV handler");
  2. a fault outside every guest VMA goes to `HandleSegfaultForCodeCacheFinalization` if it hits a mapped code-cache page, otherwise returns false; a fault on a non-writable mapping returns false (a real fault);
  3. for a shared mapping, calls `TM.InvalidateGuestCodeRange()` for every mirror of the page, with a callback that makes the page `PROT_READ | PROT_WRITE` while the locks are still held (for the writable mirrors only); otherwise just for the page, with the callback;
  4. counts `AccumulatedSMCCount`.
- Faults in the call-return stack's guard pages are handled in the same function: it resets x25 to `CallRetStackInfo.DefaultLocation`.

**A write to the block that is running [src].** If the faulting PC is in JIT code, the block is not a single-instruction block, and the written page overlaps the current block (`IsAddressInCurrentBlock`), `HandleSegfault` does three things:
1. spills the guest registers (`SpillSRA`);
2. sets PC to `AbsoluteLoopTopAddressFillSRA`;
3. sets x1 to 1 (`ENTRY_FILL_SRA_SINGLE_INST_REG`).

The writing instruction then re-runs as a single-instruction block, "so any SMC it performs is immediately picked up". Tests: `unittests/ASM/SelfModifyingCode/SameBlock.asm`, `DifferentBlock.asm`, `Delinking.asm`.

**How invalidation reaches every thread [src].** `ThreadManager::InvalidateGuestCodeRange()`:
1. takes `ThreadCreationMutex`, then `CodeInvalidationMutex` uniquely (`GuardSignalDeferringSectionWithFallback`);
2. calls `ContextImpl::InvalidateCodeBuffersCodeRange()`, which, under `CodeBufferListLock`, runs `LookupCache->InvalidateRange` on every live code buffer: this erases the guest-to-host entries and runs their delinkers;
3. calls `ContextImpl::InvalidateThreadCachedCodeRange()` for every thread: it resets the thread's decoder executable-range cache, clears its L1 lookup cache range and, if anything was removed, clears its call-return stack (`VirtualDontNeed` on `CallRetStackBase`);
4. runs the optional callback while still holding the locks.

Compilation takes `CodeInvalidationMutex` *shared* (`Core.cpp`, and the linking paths in `FEXCore/Source/Interface/Core/JIT/JIT.cpp`), so an invalidation waits for compiles in flight, and a compile cannot start in the middle of one.

**What invalidation does not do [inferred from the code above].** It does not interrupt other threads. A thread already executing a block from the page keeps running the old translation until the block exits to the dispatcher or to a delinked branch. Code buffers are not freed while a thread might be in them (`SignalHandlerRefCounter`, [04](04-arm64-jit-backend.md)). x86 gives a cross-thread code write no stronger guarantee without serialisation, so this is enough in practice [lead: Intel's cross-modifying-code rules in the SDM, not read for this file].

**Other ways in [src].** `GuestMmap`, `GuestMunmap`, `GuestMremap`, `GuestMprotect`, `GuestShmat` and `GuestShmdt` all call `InvalidateCodeRangeIfNecessary` (or the remap variant) on the affected range. A Mono backpatch write (`DEF_OP(MonoBackpatcherWrite)`, `ContextImpl::MonoBackpatcherWrite`) writes under `CodeInvalidationMutex` and then invalidates. With Mono hacks active, a block that ends in a Mono tail call gets `ForceFullSMCDetection`, so that block uses full checks whatever the mode (`Frontend.cpp`). Mono is detected only by the Windows `InvalidationTracker` (`MarkMonoDetected`).

**Full mode in detail [src].** For each instruction `Core.cpp` computes the CRC32 of its bytes at translation time and emits `_ValidateCode(CRC, address, size)` and a conditional branch. On mismatch it emits `_ThreadRemoveCodeEntry` and exits to the instruction's RIP. `ThreadRemoveCodeEntryFromJit()` then calls `SyscallHandler->InvalidateGuestCodeRange`.

**Cases that still break [src, inferred].**
- `none` with any JIT in the guest.
- A shared mapping written through a mirror FEX does not track (another process, or a file write with `write()`; no fault happens) [inferred].
- Writes through `process_vm_writev` or DMA-like kernel paths [inferred].
- Code that writes and executes in a loop on one page: one fault and one invalidation per iteration, which shows as `AccumulatedSMCCount` climbing and a stutter.

**Windows [src].** The Windows side (`Source/Windows/Common/InvalidationTracker.cpp`) uses the same `CodeInvalidationMutex` and context calls; see [09](09-wine-arm64ec-and-wow64.md).

**Linux tests.** `unittests/FEXLinuxTests/tests/smc/` (`smc-mt-1.cpp`, `smc-mt-2.cpp` for multiple threads, `smc-shared-1.cpp`, `smc-shared-2.cpp` for shared mirrors, `smc-exec-stack.cpp` and others).

## 8. Faults and signals in generated code

**What is exact at a fault [src].**
- *RIP.* `RestoreRIPFromHostPC()` walks the block's RIP entries (in the tail found from `State.InlineJITBlockHeader`, `vl64pair`-encoded host-PC and guest-RIP deltas). It returns the RIP of the guest instruction whose host code contains the PC; if the PC is not in the current block, it returns `State.rip`.
- *GPRs and XMM registers.* They are exact at instruction granularity because of static register allocation: `SpillSRA()` copies the host registers named by `SRAGPRMapping` and `SRAFPRMapping` into `State.gregs` and the XMM array.
- *Flags.* `ReconstructCompactedEFLAGS` rebuilds them from NZCV, PF raw and AF raw ([05](05-flags-x87-and-vectors.md)).
- *Partial results.* An x86 instruction that is several ARM instructions long may have done part of its work. In particular, "FEX doesn't support partial faulting REP instructions" (`OpcodeDispatcher.cpp`).
- *256-bit state.* With SVE256, `SpillSRA` "doesn't save the upper 128-bits of the 256-bit registers" (TODO in the code). Without SVE256 the upper halves live in `State.avx_high`, but they are context values that the frontend's register cache (`RegCache`, `LoadRegCache` in `FEXCore/Source/Interface/Core/OpcodeDispatcher.h`) may hold in a temporary within a block: the flush before each instruction (`FlushRegisterCache(true)` in `Core.cpp`) writes back only the statically allocated GPRs and FPRs, "allowing context load/stores to be optimized within a block". So at a fault in the middle of a block the memory copy can lag the guest's state [inferred; not tested].
- *Inside a syscall.* `InSyscallInfo`'s low 16 bits say which GPRs were already spilled; `SpillSRA` skips them (the mask is not applied to FPRs).
- *Fix.* `762932354` (1 Aug 2026) fixed an XMM bug in `SpillSRA`; the test is `unittests/FEXLinuxTests/tests/signal/signal_sra_state.32.cpp`.

**Delivering a guest signal [src].** `HandleDispatcherGuestSignal()`:
1. saves the host context (`StoreThreadState`);
2. increments `SignalHandlerRefCounter`, which code-buffer clearing checks;
3. spills the guest registers if the PC was in JIT code, and marks the backup `CONTEXT_FLAG_INJIT`;
4. builds the x86 frame (`SetupFrame_x64` or `SetupFrame_ia32`);
5. resumes at the dispatcher with the guest handler as RIP.

The guest handler returns to `SignalHandlerReturnAddress` or `SignalHandlerReturnAddressRT`. Executing there raises SIGILL, and `HandleSIGILL()` restores the saved state (`RestoreThreadState`) and decrements the counter. The pause signal uses the same mechanism (`PauseReturnInstruction`).

**Synchronous versus asynchronous [src].** `IsAsyncSignal()`: any signal with `si_code <= SI_USER` is async, even SIGSEGV sent with `tgkill`. A kernel-raised SIGBUS, SIGFPE, SIGILL, SIGSEGV or SIGTRAP is synchronous and never deferred. Hardware faults of guest code go through `GuestSignal_SynchronousFault`. Tests: `unittests/FEXLinuxTests/tests/signal/test_synchronous_fault.cpp`, `synchronous-signal-block.cpp`.

**Deferred signals (`docs/DeferredSignals.md`) [src, doc].**
- *Why.* FEX takes locks while compiling and allocating; a signal handler that needs to compile could deadlock on them.
- *Entering a section.* A thread increments `DeferredSignalRefCount` (a `NonAtomicRefCounter` in `CPUState`). In generated code, `EmitSignalGuardedRegion()` does this around calls into FEX; in C++, `GuardSignalDeferringSection` does it.
- *An async signal arrives inside a section.* `HandleGuestSignal()` saves the `siginfo_t`, makes the thread's `InterruptFaultPage` (a page inside `InternalThreadState`) `PROT_NONE`, and returns.
- *Leaving the section.* The code decrements the count and stores a byte to `InterruptFaultPage`. With a pending signal this store faults. `HandleGuestSignal` recognises the address, restores `PROT_READ | PROT_WRITE`, and delivers the saved signal.
- *More pending signals.* `HandleSIGILL` sets the page `PROT_NONE` again after the guest handler returns, so the next one is delivered.

Tests: `unittests/FEXLinuxTests/tests/signal/sigtest_defer.cpp`, `sigtest_no_defer.cpp`.

**Guard pages [src].**
- *JIT temporary buffer.* `Arm64JITCore` writes each block into a temporary buffer with a guard page at its end (`ThreadState->JITGuardPage`). Overflowing it raises SEGV_ACCERR, and `HandleFrontendSIGSEGV()` long-jumps to `Thread->RestartJump` with `RestartOptions::Control::NeedsLargerJITSpace`, which retries with a bigger buffer.
- *Call-return stack.* It is mapped with a guard page on each side (`ThreadManager::CreateThread`, named `FEXMem_CallRetStacks`, huge pages disabled). Under- or overflow resets x25 (section 7).
- *Main thread stack.* `HandleFrontendSIGSEGV` grows the main thread's stack (`TryGrowMainThreadStack`).

**Guest signal API [src].** `RegisterGuestSignalHandler`, `RegisterGuestSigAltStack`, `GuestSigProcMask`, `GuestSigPending`, `GuestSigSuspend`, `GuestSigTimedWait` and `GuestSignalFD` emulate the x86 signal syscalls over FEX's own host handlers. `SA_RESETHAND` is supported since `0152660af` (12 Oct 2026). Signal 63 (`SIGNAL_FOR_PAUSE`) is reserved by FEX, so a guest cannot use it.

## 9. Threads

**Creation [src].** `ThreadManager::CreateThread()` (Linux frontend):
1. creates the core thread with `ContextImpl::CreateThread()`, which allocates `InternalThreadState` (named `FEXMem_ThreadState`), copies the parent's `CPUState`, calls `InitializeCompiler` (a JIT per thread) and zeroes `DeferredSignalRefCount`;
2. sets `Pointers.SynchronousExceptionHandler`;
3. maps the call-return stack with its guard pages;
4. sets `callret_sp`;
5. allocates the stats slot if `ProfileStats` is on.

The code buffer and the L2 cache are shared per process; the L1 cache and call-return stack are per thread ([04](04-arm64-jit-backend.md)).

**Stopping and pausing [src].**
- `Pause()` must not be called from an emulated thread (asserted). It signals every thread with SIGNAL_FOR_PAUSE (`NotifyPause`, `SignalThread`) and waits in `WaitForIdle`. Each thread's `HandleSignalPause` saves its state and parks in `SleepThread` until `UnpauseThread`.
- `Stop()` signals every thread, the calling thread last.
- `Run()` releases all threads by setting `SignalReason` to `SignalEvent::Return`.
- The gdb server uses these [inferred from `Step` and `WaitForThreadsToRun`].

**Locks and their order [src].**

| Lock | Kind | Held for | Rule |
|---|---|---|---|
| `ThreadCreationMutex` | `FEXCore::ForkableUniqueMutex` | the thread list | taken first in `InvalidateGuestCodeRange`, `NotifyPause`, `Stop` |
| `CodeInvalidationMutex` | `WritePriorityMutex` | unique: invalidation and Mono writes; shared: compiling and linking | always with signals deferred (`GuardSignalDeferringSection`); taken after `ThreadCreationMutex` |
| `CodeBufferListLock` | `std::mutex` | the list of code buffers | inside `CodeInvalidationMutex` |
| `VMATracking.Mutex` | `FEXCore::ForkableSharedMutex` | guest VMA list | `MaskSignalsAndLockMutex` in the SIGSEGV handler, `GuardSignalDeferringSection` elsewhere |
| `InlineTail->SpinLockFutex` | spin lock | one block during back-patching | taken inside a SIGBUS handler: never block on anything else under it |
| `StrictSplitLockMutex` | spin lock | split-lock emulation | only with `StrictInProcessSplitLocks` |

**Fork [src].** `LockBeforeFork()` takes the locks; in the child, `UnlockAfterFork()` uses `CodeInvalidationMutex.StealAndDropActiveLocks()` (`Core.cpp`), because threads that held it no longer exist.

## 10. 32-bit guests: the address space

**Reservation at start [src].** `InitMemoryRegions(Is64Bit)` in `FEXInterpreter.cpp`:
- for a 32-bit guest, it reserves `[0x1_0000_0000, 0x2_0000_0000)` as a "safety net if 32-bit address calculation overflows in to 64-bit range";
- for a 64-bit guest, it takes the upper half of a 48-bit or larger address space (`Setup48BitAllocatorIfExists`), so the guest sees a 47-bit space as on x86 [inferred from the name and the comment "Destroy the 48th bit if it exists"].

`InitAllocator()` then:
1. steals all of `[0, 4 GiB)`;
2. drains jemalloc's reserves until a `malloc` fails, so that FEX's own allocations do not land below 4 GiB (the code's TODO: "It's unclear how reliably this exhausts those reserves");
3. gives the low 4 GiB back for the guest.

**Guest mappings [src].** `GuestMmap` sends every 32-bit guest mapping, and every 64-bit one with `MAP_32BIT` (0x40, `X86_64_MAP_32BIT`), to `Get32BitAllocator()`, a `MemAllocator32Bit` (`Create32BitAllocator`). It is a bitmap of the 2^20 pages of 4 GiB:
- the first 16 pages and the top page are reserved;
- it searches top-down by default (`SearchDown`);
- `MAP_32BIT` requests start below 2 GiB (`TOP_KEY32BIT` = 0x7FFF_F000);
- it maps with `MAP_FIXED_NOREPLACE`;
- `Syscalls.cpp` refuses to grow `brk` past 4 GiB for 32-bit guests.

**Constraint [inferred].** Everything a 32-bit guest maps, including Wine's and the game's heaps, must fit in under 4 GiB with FEX's code and data outside it. Large-address-aware 32-bit Windows games under WOW64 are F3's ([09](09-wine-arm64ec-and-wow64.md)).

## Invariants

- **I1.** Every GPR load or store a guest thread could share is acquire/release unless it is RSP-based, non-temporal, or forced off (`IsTSOEnabled`, `IsNonTSOReg`). Vector and REP-string accesses are not, unless their option is on.
- **I2.** Every 16-, 32- and 64-bit TSO access has a `nop` slot next to it: after a load, before a store (`DEF_OP(LoadMemTSO)`, `DEF_OP(StoreMemTSO)`). `HandleUnalignedAccess` depends on that layout; changing the emitter without changing the handler breaks back-patching.
- **I3.** Back-patching writes the barrier before replacing the access, with release stores, under the block's spin lock. Another thread can be executing the code at the same time.
- **I4.** Code invalidation holds `CodeInvalidationMutex` uniquely; compilation and linking hold it shared. The `try_lock() == false` asserts in `InvalidateCodeBuffersCodeRange` and `InvalidateThreadCachedCodeRange` check it.
- **I5.** Any FEX section that takes a lock which a signal path might also take must defer signals (`GuardSignalDeferringSection`, or `MaskSignalsAndLockMutex` inside a signal handler).
- **I6.** A guest signal handler's frame is built from spilled state; at the time of the fault, guest state is exact only at x86 instruction granularity (`RestoreRIPFromHostPC`).
- **I7.** For a 32-bit guest, no FEX host allocation is meant to be below 4 GiB (`InitAllocator`; its own TODO doubts that the jemalloc drain is reliable).

## Pitfalls

- **P1.** Turning `TSOEnabled` off for speed. It usually works for single-threaded scenes and then corrupts data or hangs under load. Try narrower options first; a game that runs with it off is luck, not proof.
- **P2.** Expecting `HalfBarrierTSOEnabled` off to be a pure speed win. It turns unaligned TSO accesses into plain accesses with no barrier, and every later execution of that instruction too.
- **P3.** Reading "Unhandled JIT SIGBUS" as a game bug. It means `HandleUnalignedAccess` saw an instruction it does not know, which is a FEX gap (compare `538a9624e`).
- **P4.** Assuming cross-16-byte LOCK operations are atomic: the emulation may tear (`DoCAS64` comments), unless `StrictInProcessSplitLocks` is on, and then only within the process.
- **P5.** Debugging SMC with `SMCChecks=none`: mappings, `mprotect` and unmapping no longer invalidate anything either.
- **P6.** Expecting invalidation to stop a thread that is inside a modified block. It runs the old code until it leaves the block.
- **P7.** Using signal 63 in a guest: FEX owns it.
- **P8.** Expecting the upper YMM halves in a signal frame on SVE256 hosts: not saved by `SpillSRA` at the pin.

## How to change it

The FEX rule in the header applies: changes are for the owner's private builds.
- **Per-game TSO.** Set it per application with a FEX app profile (`TSOEnabled`, `VectorTSOEnabled`, `MemcpySetTSOEnabled`, `HalfBarrierTSOEnabled`; [01](01-tree-build-config.md) for where profiles live). On Windows builds, `TSOHandlerConfig` reads them; see [09](09-wine-arm64ec-and-wow64.md).
- **A new atomic form in the JIT.** Add it to `HandleUnalignedAccess` too, or it will become "Unhandled JIT SIGBUS" the first time it is misaligned.
- **A new lock.** Decide whether a signal can arrive while it is held, use the guarded section types, and put it in the order of section 9.

## How to check

- **Counters.** With `ProfileStats` on, `AccumulatedSIGBUSCount` counts unaligned faults and `AccumulatedSMCCount` counts SMC invalidations (`FEXCore/include/FEXCore/Utils/SHMStats.h`). A climbing SIGBUS count with half barriers on means hot code is being patched; a climbing SMC count means a guest JIT is writing pages FEX has translated.
- **Configuration and host facts.** `Source/Tools/FEXGetConfig/Main.cpp` reports TSO emulation facts (`bb4e81aa1`), the split-lock settings (`886d40ccf`), and LSE and LSE2 details.
- **Tests.**
  - TSO and atomics: `unittests/ASM/Atomics/`, `unittests/InstructionCountCI/Atomics.json`.
  - SMC: `unittests/ASM/SelfModifyingCode/`, `unittests/FEXLinuxTests/tests/smc/`.
  - Signals: `unittests/FEXLinuxTests/tests/signal/` (deferral, synchronous faults, `signal_mxcsr_restore.64.cpp`, `eflags_signal.cpp`, `x87_state.64.cpp`).
- **Reproducing an ordering bug** [inferred]. Run with `VectorTSOEnabled` and `MemcpySetTSOEnabled` on. If the problem disappears, the game shares data through SSE or REP MOVS; keep only the option that fixes it.

## In flux at the pin

- The kernel unaligned-atomic prctl exists only in downstream kernels [src: comment in `SetupKernelUnalignedAtomics`].
- The SVE256 upper halves in `SpillSRA` are a TODO [src].
- Windows-side TSO and volatile metadata changed in 2026; see [09](09-wine-arm64ec-and-wow64.md) [lead: commit list there].

## Terms

- **TSO**: total store order, x86's memory model: loads are not reordered with loads, nor stores with stores, nor a load with an earlier store's later visibility except through the store buffer.
- **Half barrier**: FEX's back-patched form of an unaligned TSO access: a plain access with `dmb ishld` after (load) or `dmb ish` before (store).
- **LRCPC, LRCPC2**: Arm's weaker acquire loads (`ldapr`) and their unscaled-offset forms (`ldapur`, `stlur`).
- **LSE, LSE2**: Arm's atomic instructions, and the relaxation that allows unaligned atomics inside 16 bytes.
- **Split lock**: an atomic access that crosses a cache line (or, on ARM, a 16-byte granule).
- **mtrack**: FEX's page-protection SMC detection.
- **SRA**: static register allocation, the fixed mapping of guest registers to host registers.

## Not covered

- The Windows exception path, `TSOHandlerConfig` and `InvalidationTracker` in detail: [09](09-wine-arm64ec-and-wow64.md).
- The IR ops for fences and memory, and the passes over them: [03](03-ir-and-passes.md).
- Block caches, linking and code-buffer clearing: [04](04-arm64-jit-backend.md).
- Syscalls and VMA tracking beyond SMC: [08](08-linux-usermode.md).

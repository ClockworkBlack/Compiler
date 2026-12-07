# expert/fex, link 13: FEX's IR pitfalls and its ARM64 back end (registers, calls, block caches, code buffers)

> **Slice:** `expert-fex-link13-04` · **Prefix:** `VX` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 11 of 15 data lines (as staged: 27 of 32)

These sections describe FEX's back end at the pin `efe2bb7` (upstream main, FEX-2611 + 149 commits): one JIT per guest thread, guest registers pinned in host registers (with a different table under ARM64EC, which GTA V uses), a direct-mapped L1 lookup with L2 off by default, and code buffers that grow from 16 to 128 MiB and are recompiled from empty when full. The most important finding contradicts L13.17: under Wine (ARM64EC and WOW64), when the kernel does not report the CPU index in `TPIDRRO_EL0`, FEX does not take a slow path for RDTSCP and RDPID; it clears both CPUID bits, so the game is told the instructions do not exist. A second matter for the phone: several back-end fixes the report dates to November 2026 (the CPUID-exit stack leak, the TF check after a syscall, fault-free synchronous signals for WOW64 and Linux) are not in FEX-2611 or FEX-2611.1, the base of GameNative's FEX builds.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Pitfalls | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "Pitfalls" | VXD1, VXD2 | — |
| How to change it | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "How to change it" | VXD3 | — |
| How to check | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "How to check" | VXD4 | — |
| In flux at the pin | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "In flux at the pin" | VXD5 | — |
| Terms | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "Terms" | nothing new: definitions of terms staged in slice `expert-fex-link13-03` (VWD10, VWD20, VWD26) | — |
| Not covered | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "Not covered" | nothing new: pointers to files 04, 05 and 07 | — |
| 1. The model in one screen | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 1 | VXD6 | — |
| 2. Map | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 2 | nothing new: a file map of the back end | — |
| 3. From IR to machine code | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 3 | VXD7, VXD8 | — |
| 4. Registers: the static mapping, temporaries and the allocator's pool | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 4 | VXD9, VXD10, VXD11 | — |
| 5. Calls out of generated code | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 5 | VXD12, VXD13, VXD14, VXD15 | D13.20 (the TPIDRRO commit); contradicts L13.17 |
| 6. The dispatcher, the block caches and block linking | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 6 | VXD16, VXD17, VXD18, VXD19 | — |
| 7. Code buffers | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 7 | VXD20, VXD21, VXD22 | — |
| 8. The emitter (CodeEmitter/) | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 8 | VXD23, VXD24 | — |
| 9. Relocations | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 9 | VXD25 | — |
| 10. Thread state the generated code reads | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 10 | VXD26 | — |
| 11. Exits, multiblock regions, thunks and suspension | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 11 | VXD27, VXD28 | D17.21, D7.7 (Multiblock) |
| Invariants | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "Invariants" | VXD29 | — |
| Pitfalls | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "Pitfalls" | VXD30, VXD31, VXD32 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VXD2 | In FEX's register allocator `TiedSource` is a preference only: if the tied source's register is fixed or busy the RA picks another, and the back end must cope; and `IREmitter::Constant()` pools constants only within the current block, so a constant used in several blocks takes a register in each. | [doc] | report | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "Pitfalls" | link 13; code-quality limits of FEX's IR, no setting changes them |
| VXD3 | FEX's flag pass treats an op it does not classify as flag-neutral (`FlagInfo::Trivial()` in `RedundantFlagCalculationElimination.cpp`), so a new op that reads or writes NZCV, PF or AF must be added to `ClassifyConst()`; FEX's examples for IR changes are `f0a434c16` ("IR: inline as we go") and `92b66dbf1` ("IR: describe immediate inlining in json"), both 6 Aug 2025. | [inferred] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "How to change it" | link 13; for a private FEX build only (FEX takes no AI-written code) |
| VXD4 | FEX's InstructionCountCI folder `unittests/InstructionCountCI/FEXOpt/` holds multi-instruction cases (`MultiInst.json`, `MultiInst_TSO.json`, `MultiInst_AFP.json`, `MultiInst_TSO_32bit.json` and others) that pin the code after all passes, with and without TSO. | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "How to check" | link 13; the place to see what TSO costs in instructions per x86 sequence (adds to D13.57) |
| VXD5 | FEX's x87 pass had a clean-up series on 23 Jul 2026 (`6d4c80adf`, `56dd47052`) before the September tag-word fixes; all are in FEX-2611. | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "In flux at the pin" | link 13; in GameNative's 2611-based FEX (D13.18) |
| VXD7 | FEX's `Arm64JITCore::EmitJITCode()` emits each multiblock into a per-thread temporary buffer sized from `SSANodeMultiplier` (24 bytes, six instructions, per SSA node at the start, `JITClass.h`), with a guard page; overflowing it or a branch that will not encode long-jumps back and retries (larger buffer, or far jumps). The finished code is copied into the shared code buffer with one atomic allocation and an instruction-cache flush. | [doc] | src | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 3 | link 13; compile cost per block, part of first-run stutter |
| VXD8 | FEX's back end at `efe2bb7` has 327 `DEF_OP` handlers: `VectorOps.cpp` 135, `ALUOps.cpp` 74, `MemoryOps.cpp` 47, `ConversionOps.cpp` 17, `EncryptionOps.cpp` 17, `MiscOps.cpp` 14, `AtomicOps.cpp` 11, `BranchOps.cpp` 10, `MoveOps.cpp` 2 (counted with `grep -c 'DEF_OP('`). Each block's tail holds a variable-length table of host-PC and guest-RIP deltas, walked linearly to recover the guest RIP at a fault. | [doc] | src | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 3 | link 13; recovery of RIP at a fault is slow by design and rare |
| VXD11 | FEX spill slots are 32 bytes each (`MaxSpillSlotSize = 32`, `CPUBackend.h`), on the host stack, enough for a 256-bit vector. | [doc] | src | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 4 | link 13; AVX values spill whole |
| VXD16 | FEX's dispatcher is emitted once per process into four pages (`MAX_DISPATCHER_CODE_SIZE = FEX_PAGE_SIZE * 4`, `Dispatcher.cpp`); on ARM64EC its loop top tests the PEB's EC code bitmap and leaves for native ARM64 code; with TF set it compiles one-instruction blocks. | [doc] | src | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 6 | link 13; where each x86-to-ARM64EC transition in GTA V's process goes through |
| VXD23 | FEX's own AArch64 assembler (`CodeEmitter/CodeEmitter/Emitter.h`) checks operands only in assertions builds and never checks host features; every SVE, AFP or RPRES instruction is gated in the op handlers (`HostSupportsSVE128`, `HostSupportsSVE256`, `HostSupportsAFP` and so on), and a missing gate gives SIGILL on a host without the feature. | [doc] | report | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 8 | link 13; with no SVE on the 8 Elite (D2.9, D13.23), an ungated SVE path in a FEX build would crash on the phone |
| VXD24 | FEX commit `c0c95da79` (15 Jul 2026, in FEX-2611) fixed the condition for padding constants with `nop`s, which had padded at run time and not when generating caches. | [doc] | src | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 8 | link 13; code caches made by FEX older than FEX-2611 could not be relocated correctly [inferred] |
| VXD25 | FEX's relocation kinds (`Relocations.h`) cover the exit-linker literal, host thunk pointers by SHA-256, guest RIP literals and moves made relative to the binary base, and four kinds the disk cache can patch (data, RIP literal, RIP move, CRC move); `fc8ef0e72` (1 Mar 2026, in FEX-2611) discards the relocations of an abandoned JIT attempt. | [doc] | src | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 9 | link 13; what makes FEX's cached code reusable at another load address (file 07) |
| VXD28 | FEX checks the x86 trap flag before an instruction, x86 after it; bit 1 of `flags[RFLAG_TF_RAW_LOC]` blocks TF for one instruction after a context switch to match. Host-library thunks are called by SHA-256 name through a full ABI call. | [doc] | report | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), section 11 | link 13; single-step semantics matter to anti-tamper code (D13.17's stepping fixes) |
| VXD30 | FEX's `OverrideFeatures()` (`Source/Common/HostFeatures.cpp`, `efe2bb7`) ends with `SupportsSVE256 = ForceSVEWidth && ForceSVEWidth >= 256`, so setting any `HostFeatures` override on an SVE-256 host turns 256-bit SVE off unless `ForceSVEWidth` is set too. | [doc] | src | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "Pitfalls" | link 13; irrelevant on the Fold 7, whose CPU has no SVE (D13.23) |
| VXD31 | FEX's block exits compare with `sub` + `cbz`, not `cmp`, because NZCV may hold live guest flags; and the comment block "Our allocation: X0 = ThreadState, X1 = MemBase …" in `EmitJITCode()` is stale (state is x28, there is no memory-base register). | [doc] | report | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "Pitfalls" | link 13; reading aids for a disassembly |
| VXD32 | FEX commit `5006e0249` (21 Sep 2026, in FEX-2611) fixed a range check of `InterruptFaultPage` that was at the limit of an immediate; `EmitJITCode` was named `CompileCode` until `460990876` (2 Nov 2026, in FEX-2611). | [doc] | src | [expert/fex/04](../../expert/fex/04-arm64-jit-backend.md), "Pitfalls" | link 13; GameNative's FEX source uses the new name |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- **Chain L13.17** says Android kernels do not fill `TPIDRRO_EL0`, "so on this phone RDTSCP and RDPID keep FEX's slow path". FEX's source at `efe2bb7` and at FEX-2611 says otherwise for the Windows (Wine) build that GameNative uses: without the kernel's CPU index in `TPIDRRO_EL0`, `CPUID.cpp` clears the RDTSCP and RDPID bits, and `DEF_OP(ProcessorID)` would stop with "Unsupported" (VXD14, VXD15, VXL1). The slow path (an inline `getcpu`) exists only in FEX's Linux build.
- expert/fex/04, section 11, says synchronous faults stop faulting the host "since `065ea01e1` (23 Nov 2026)". At the source, ARM64EC got the fault-free path in `27cfd41bf` (13 Oct 2026, in FEX-2611), WOW64 in `5b5ac681f` (22 Nov) and Linux in `ff2e21451` (23 Nov); `065ea01e1` only removed the leftover path (VXD27).

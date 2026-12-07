#!/usr/bin/env python3
"""Writes the decisions of list p2-19 (link 13, slices expert-fex-link13-03 to -06)."""
import json
import re

REPO = "/home/user/Compiler"
OUT = "/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p2-19.jsonl"
SLICES = ["03", "04", "05", "06"]

src = {}
for s in SLICES:
    for line in open(f"{REPO}/chain-inbox/2026-12-04-queue/expert-fex-link13-{s}.md", encoding="utf-8"):
        m = re.match(r"\| (V[WXYZ][DLO]\d+) \|", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells[0][2] == "D":
                src[cells[0]] = cells[4]

P = "efe2bb7"  # FEX main at the pin, FEX-2611 + 149 commits, 2 Dec 2026
T = "FEX tree at the pin `efe2bb7` (expert-src/fex)"

D = []   # data decisions, in order
L = []
O = []
E = []


def fold(sid, fact, label, checked, marks=None):
    d = {"staged": sid, "action": "fold", "link": 13, "kind": "D",
         "cells": {"fact": fact, "label": label, "source": src[sid]}, "checked": checked}
    if marks:
        d["marks"] = marks
    D.append(d)


def hold(sid, reason, lst=None):
    (lst if lst is not None else D).append({"staged": sid, "action": "hold", "reason": reason})


SCOPE = "out of scope: FEX source internals for a private FEX build or for reading FEX's code, no setting, behaviour or version fact for running the games on this phone"

# ---------------------------------------------------------------- slice 03 (VW)
fold("VWD1",
     "At FEX main `efe2bb7` (FEX-2611 + 149 commits, 2 Dec 2026), Multiblock follows a direct branch only to a target at or after the block's entry point and before the smaller of the section end and the branch instruction's end plus `MAX_FORWARD_BRANCH_DIST` (`4 * FEX_PAGE_SIZE`, 16 KiB with 4 KiB pages); in an ARM64EC build a target that is native EC code (`RtlIsEcCode`) is never a member (`Decoder::BranchTargetInMultiblockRange()`, `FEXCore/Source/Interface/Core/Frontend.cpp`).",
     "[doc]", f"src: {T}, FEXCore/Source/Interface/Core/Frontend.cpp lines 1162 and 1216-1225 (the function, the constant, the arm64ec clause); FEX_PAGE_SIZE 4096 in FEXCore/include/FEXCore/Utils/TypeDefines.h line 9. Matches the staged text; 'At FEX main efe2bb7' added so the line names its version")
fold("VWD2",
     "FEX options `Multiblock` (bool, default true, \"Can cause long JIT compilation times and stutter\") and `MaxInst` (int32, default 5000 guest instructions per block) are both marked `AffectsCodeGen` in `FEXCore/Source/Interface/Config/Config.json.in` at FEX main `efe2bb7`; `SingleStep` forces `MaxInst` to 1 (`ReloadMetaLayer()` in `FEXCore/Source/Interface/Config/Config.cpp`).",
     "[doc]", f"src: {T}, Config.json.in lines 4-20 (both options, defaults, AffectsCodeGen, the description); Config.cpp lines 427-430 (SingleStep sets MAXINST to 1)")
hold("VWD3", SCOPE + " (how to add an x86 instruction to FEX's tables and tests; C4.2 and C13.5 already rule out translator work of ours)")
hold("VWD4", SCOPE + " (the names of FEX's CMake test targets)")
fold("VWD5",
     "FEX (main `efe2bb7`) logs \"Invalid or Unknown instruction: <name> 0x<offset>\" and \"Missing LOCK HANDLER at 0x<address>\" from its decode loop (`FEXCore/Source/Interface/Core/Core.cpp`); option `X86Disassemble` (default false, not `AffectsCodeGen`) logs each guest instruction only in a FEX built with `-DENABLE_ZYDIS=TRUE` (off by default in FEX's CMake).",
     "[doc]", f"src: {T}, Core.cpp lines 698 and 715 (both strings); Config.json.in X86Disassemble (Debug section, default false, AffectsCodeGen false, 'Requires FEX to be built with -DENABLE_ZYDIS=TRUE'); CMakeLists.txt line 40 (option ENABLE_ZYDIS ... FALSE, added)")
fold("VWD6",
     "FEX option `UndefinedFlagAcidTest` (default false, `AffectsCodeGen`) sets the flags x86 leaves undefined to zero, so their results are consistent, to test whether a program depends on them; it came in `651b94f43` (19 Oct 2026), an ancestor of both FEX-2611 and FEX-2611.1.",
     "[doc]", f"src: {T}, Config.json.in UndefinedFlagAcidTest (Emulation section); OpcodeDispatcher.h lines 2006-2010 (AcidTestFlags: 'Sets the desired flags to zero when acid test is enabled'); git log 651b94f43 (2026-10-19, 'OpcodeDispatcher: Add undefined flags acid test'); merge-base --is-ancestor against FEX-2611 and FEX-2611.1: both yes. Twin in this list: VYD7's first clause (folded only for its other part)")
fold("VWD7",
     "FEX's decoder fault handling changed three times in 2026: `151b4d4c2` (24 Jul, \"Frontend: Prioritize instruction fetch faults\"), `96d955e7b` (5 Sep, `DecodedMaxAddress` rolled back on error) and `b65c96b75` (29 Oct, partial instruction fault decoding). All three are ancestors of both FEX-2611 and FEX-2611.1 (`git merge-base --is-ancestor`).",
     "[doc]", f"src: {T}: git log of the three commits (dates and subjects as written) and merge-base --is-ancestor against FEX-2611 and FEX-2611.1: all yes. The staged Belongs-to's page-fault inference is left to VWL2")
fold("VWD8",
     "FEX's anonymous-memory disk caching came in `3157685f0` (\"DiskCache: initial anon caching\", 1 Sep 2026), which added the paused decode path; it is an ancestor of both FEX-2611 and FEX-2611.1.",
     "[doc]", f"src: {T}: git log 3157685f0 (2026-09-01, subject as written); merge-base against FEX-2611 and FEX-2611.1: both yes; the paused decode path is the report's (expert/fex/02, 'In flux at the pin')")
hold("VWD9", SCOPE + " (a register-cache flush heuristic in GenerateIR(); also the staged 'after each guest instruction' is 'before every instruction' at the source, Core.cpp lines 626-638)")
hold("VWD10", SCOPE + " (the dispatcher's 64-slot register cache and its carry convention, a reading aid for IR dumps)")
fold("VWD11",
     "In FEX (main `efe2bb7`) ForceTSO is a per-instruction override of the TSO choice: an instruction inside a range given by volatile metadata (from the PE file, read on Wine's ARM64EC and WoW64 side) is forced on if listed and off if not, and outside such ranges the Mono hack's flag forces it on.",
     "[doc]", f"src: {T}, Core.cpp lines 680-691 (ForceEnabled for listed instructions, ForceDisabled for the rest of a valid range, ForceEnabled for FLAG_FORCE_TSO); Frontend.cpp lines 1143-1156 (the Mono hack sets FLAG_FORCE_TSO). Staged as report only; read at the source now and written as the code has it")
hold("VWD12", SCOPE + " (the IR is SSA local to a block; its validation pass)")
hold("VWD13", SCOPE + " (IR.json's size: 445 ops in 14 classes and 28 IR types at efe2bb7, counted again; correct, but no bearing on running a game)")
fold("VWD14",
     "FEX (main `efe2bb7`) runs three passes per compiled unit, in this order (`PassManager::AddDefaultPasses()`, `FEXCore/Source/Interface/IR/PassManager.cpp`): the x87 stack pass, the dead-flag pass (`DeadFlagCalculationEliminination`), then the register allocator (`ConstrainedRAPass`, \"RA\"). Option `O0` (default false, `AffectsCodeGen`) drops the first two; the RA always runs; `IRValidation` is added after them only when `ASSERTIONS_ENABLED`. Each guest thread gets its own `PassManager`.",
     "[doc]", f"src: {T}, PassManager.cpp lines 70-85; RegisterAllocationPass.cpp line 60 (class ConstrainedRAPass); Core.cpp line 404 (the PassManager made in thread setup); Config.json.in O0 (Debug, default false, AffectsCodeGen true)")
hold("VWD15", SCOPE + " (the IR emitter's per-block constant pool of 32 and no common-subexpression elimination)")
hold("VWD16", SCOPE + " (IR.json's rule for named destinations; 43 x87 op definitions, counted again and used in VXD1)")
fold("VWD17",
     "When FEX's Arm64 back end (main `efe2bb7`) has no handler for an IR op, `Arm64JITCore::Op_Unhandled()` (`FEXCore/Source/Interface/Core/JIT/JIT.cpp`) tries `InterpreterOps::GetFallbackHandler()`; failing that it logs \"Unhandled IR Op\" only in an assertions build, and a release build emits no code for the op.",
     "[doc]", f"src: {T}, JIT.cpp lines 91-97 (the fallback lookup, the message only under ASSERTIONS_ENABLED) and line 1001 (default: Op_Unhandled)")
fold("VWD18",
     "FEX's `IREmitter` (main `efe2bb7`) builds IR in a data region and a list region of 8 MiB each (`DualListData {ThreadAllocator, 8 * 1024 * 1024}` in `IREmitter.h`; `Size * 2` claimed from a pooled allocator), so each compiling guest thread holds 16 MiB of IR buffer while it compiles. Constant emission defaults to no padding (`NoPad`) since `217bbf423` (29 Dec 2025).",
     "[doc]", f"src: {T}, IREmitter.h line 23 (8 MiB) and line 255 (Constant(..., ConstPad Pad = NoPad)); IntrusiveIRList.h lines 118-122 (DualIntrusiveAllocatorThreadPool claims Size * 2); git log 217bbf423 (2025-12-29, 'Switch constant emission to default to NoPad'). Node 0 and the disk-cache reason for padding left out (not read at the source)")
fold("VWD19",
     "In FEX (main `efe2bb7`) the IR ops that may end a block are `Jump`, `CondJump` and the exits `ExitFunction`, `Break`, `Syscall`, `CPUID` and `ThreadRemoveCodeEntry` (`IsBlockExit()`, `FEXCore/Source/Interface/IR/IREmitter.cpp`). `Syscall` became an exit that jumps to the dispatcher in `229151f87` and `ThreadRemoveCodeEntry` in `4b418a81a` (both 21 Sep 2026, both ancestors of FEX-2611 and FEX-2611.1), so code stuck in a long system call can be invalidated.",
     "[doc]", f"src: {T}, IREmitter.cpp lines 20-37 (IsFragmentExit, IsBlockExit); git log 229151f87 and 4b418a81a (2026-09-21, 'Have the Syscall IR op jump to the dispatcher', 'Have ThreadRemoveCodeEntry IR op jump to dispatcher'); merge-base: both in FEX-2611 and FEX-2611.1; the invalidation reason is the report's")
hold("VWD20", SCOPE + " (the bit layout of IR node references and PhysicalRegister, a reading aid for IR dumps)")
fold("VWD21",
     "FEX's x87 pass (`x87StackOptimizationPass.cpp`, main `efe2bb7`) is a lowering, not only an optimisation: the dispatcher emits 43 x87 stack-form IR ops (`\"X87\": true` in IR.json) that the Arm64 back end has no handler or fallback for, and the pass rewrites them into F80 or F64 register ops. It works on SSA values while every stack value was pushed in the same block, and once a value comes from an earlier block it falls back for the rest of that block to a slow path that loads and stores the real x87 stack.",
     "[doc]", f"src: {T}: IR.json, 43 op definitions with \"X87\": true (counted with json); json_ir_generator.py lines 268-273 ('X87 implies !JITDispatch'); InterpreterFallbacks.cpp has no fallback for any stack op (grep); the slow-path behaviour is the report's (expert/fex/03, section 6.1)")
fold("VWD22",
     "FEX option `X87ReducedPrecision` (Hacks section of `Config.json.in` at FEX main `efe2bb7`, default false, `AffectsCodeGen`) makes the x87 code use 64-bit (F64) forms; its description: \"reduces emulation accuracy and may result in rendering bugs\".",
     "[doc]", f"src: {T}, Config.json.in X87ReducedPrecision (Hacks, default false, AffectsCodeGen true, 'Emulates X87 floating point using 64-bit precision. This reduces emulation accuracy and may result in rendering bugs.'). Note for the session: GameNative 1.4.1's Intermediate preset sets it to 1 (FEXCorePresetManager.java at 14c5905; staged TUD12, BFD3)")
fold("VWD23",
     "Three x87 tag-word fixes in FEX's x87 pass landed on 2-4 Sep 2026 (`21b8f8e20`, `e4e45bcc5`, `7236c2bf0`), all ancestors of FEX-2611 and FEX-2611.1. The report infers from the pass's per-block `Reset()` that a loop using values pushed before the loop always runs on the slow path.",
     "[doc] (commits, dates, tags); [inferred] (the loop cost, the report's reading of `Reset()`)", f"src: {T}: git log of the three commits (2026-09-02, 09-03, 09-04; x87 tag word subjects); merge-base: all in FEX-2611 and FEX-2611.1. The loop cost is the report's inference, labelled so")
hold("VWD24", SCOPE + " (the dead-flag pass as FEX's only dead-code pass)")
fold("VWD25",
     "FEX commit `4e1ad46b1` (\"IR: keep guest loads whose value is unused\", 29 Oct 2026, an ancestor of FEX-2611 and FEX-2611.1) gave guest load ops side effects after the flag pass had deleted a load that only fed dead flags; before it, a load that should fault could vanish.",
     "[doc]", f"src: {T}: git log 4e1ad46b1 (2026-10-29, subject as written); merge-base: in FEX-2611 and FEX-2611.1; the deleted-load account is the report's (expert/fex/03, section 6.2)")
hold("VWD26", SCOPE + " (the register allocator's design and spill heuristic; note: the staged 'adds 100000 to the next-use distance' reads backwards, as the code counts positions from the block's end and spills the smallest, RegisterAllocationPass.cpp lines 285-312)")
hold("VWD27", SCOPE + " (the peephole merges after register allocation)")
fold("VWD28",
     "FEX's `IRValidation` (main `efe2bb7`) exists only in assertions builds and runs after the register allocator; its use-count check runs only when `PostRA()` is false (\"Use counts are only relevant pre-RA\", `IRValidation.cpp`), so use counts are never checked. A release FEX runs no IR checks at all.",
     "[doc]", f"src: {T}, PassManager.cpp lines 82-84 (added only under ASSERTIONS_ENABLED, after RA); IRValidation.cpp lines 239-240. The staged 'warnings are reset, so only errors print' left out (not read)")
fold("VWD29",
     "FEX option `DumpIR` (default `no`; `stdout`, `stderr`, `server` or a folder) is enough to dump IR: when it is set and not `no` and `PassManagerDumpIR` (default `off`; `beforeopt`, `afteropt`, `beforepass`, `afterpass`) is not set, `ReloadMetaLayer()` (`FEXCore/Source/Interface/Config/Config.cpp`, FEX main `efe2bb7`) sets it to `afteropt`. An explicit `PassManagerDumpIR=off` keeps dumping off.",
     "[doc]", f"src: {T}, Config.cpp lines 418-425; Config.json.in DumpIR (Debug, default 'no') and PassManagerDumpIR (Debug, default OFF, the four enums). Per-function file names left out (not read). Twin outside this list: WDD16 (FEX_DUMPIR's targets and file names)")
hold("VWD30", SCOPE + " (the history of passes FEX removed from 2022 to 2025)")

L.append({"staged": "VWL1", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VWD1, VWD2, D17.21, D7.7",
                    "therefore": "Switching GameNative's FEXCore Preset between Stability (Multiblock off) and any other preset changes a FEX option marked `AffectsCodeGen`, so the two arms of a preset A/B translate GTA V into different code, and their first minutes also differ in compile work (longer units with Multiblock on, which FEX itself says can stutter). An A/B on Multiblock must discard each arm's first minute or compare warm runs [inferred]."},
          "checked": "follows from VWD1, VWD2 (read at the source) and D17.21, D7.7"})
L.append({"staged": "VWL2", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VWD7, VWD19, VWD23, VWD25, D13.17, D13.18",
                    "therefore": "The decoder's fault ordering, the system-call exit, the guest-load fix and the x87 tag-word fixes are all in both FEX-2611 and FEX-2611.1, so GameNative's 2611-gn FEX builds have them whichever of the two they start from; none is a reason to move a container's FEX step [inferred]."},
          "checked": "follows from the four data lines (ancestry checked against both tags); worded so it does not depend on which tag the gn series starts from (staged BFD9 reads FEX-2611.1 for gn-13; WEO2 asks for gn-7 to gn-13). C13.5 left out of From: it is what this supports, not a premise"})
L.append({"staged": "VWL3", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VWD17, VWD28, VWD29",
                    "therefore": "To see what FEX makes of a block on the phone, `DumpIR` with a folder is the one switch (it implies `afteropt`); and a release FEX prints no IR validation or \"Unhandled IR Op\" errors, so a silent miscompile cannot be told from a game bug by FEX's log alone [inferred]. Setting it through a GameNative container variable (`FEX_DUMPIR`) is untested; whether GameNative's FEX is a release build is VWO1."},
          "checked": "follows from VWD17, VWD28, VWD29; VWO1 moved from From into the text (an open item is not a premise)"})
O.append({"staged": "VWO1", "action": "fold", "link": 13, "kind": "O",
          "cells": {"the missing data": "Whether GameNative's FEX packages (2611-gn-6 to gn-13) are built with assertions",
                    "how to get it": "Read the build flags (`ENABLE_ASSERTIONS`, `CMAKE_BUILD_TYPE`) in GameNative's FEX build workflow or a gn tag's CMake cache",
                    "needs": "desk",
                    "we expect": "No: FEX's CMake has `ENABLE_ASSERTIONS` off by default and turns it on only for a Debug build, and a release package would be built as Release [inferred].",
                    "it decides": "VWD17, VWD28"},
          "checked": f"we expect from {T}, CMakeLists.txt line 23 (option ENABLE_ASSERTIONS ... FALSE) and lines 208-215 (Release by default; Debug forces assertions)"})
hold("VWO2", "already answered at the source: GameNative 1.4.1's FEXCorePresetManager.java (14c5905, read now) sets FEX_X87REDUCEDPRECISION=1 in Intermediate, Performance, Extreme and Denuvo and 0 in Stability and Compatibility; the answer is staged as TUD12 (and BFD3), which should be folded instead of this question", O)

# ---------------------------------------------------------------- slice 04 (VX)
fold("VXD1",
     "In FEX (main `efe2bb7`) option `O0` (default false) removes both the x87 pass and the flag pass (`AddDefaultPasses()`, `PassManager.cpp`); the Arm64 back end has no handler or fallback for the 43 x87 stack-form ops, and `Op_Unhandled()` reports \"Unhandled IR Op\" only in assertions builds, so in a release FEX with `O0` any block with x87 stack code is emitted without those operations [inferred from the three source facts].",
     "[inferred]", f"src: {T}, PassManager.cpp lines 75-78; IR.json (43 ops with \"X87\": true); JIT.cpp lines 91-97; InterpreterFallbacks.cpp (no stack-op fallback, grep). The inference is the report's and holds on these facts")
hold("VXD2", SCOPE + " (TiedSource as a preference; per-block constant pooling; report only)")
hold("VXD3", SCOPE + " (how to add an op to the flag pass; FEX's example commits for IR changes)")
hold("VXD4", SCOPE + " (the names of InstructionCountCI's multi-instruction test files)")
hold("VXD5", SCOPE + " (a clean-up series of the x87 pass with no change in behaviour; the tag-word fixes are VWD23)")
fold("VXD6",
     "FEX (main `efe2bb7`) makes one `Arm64JITCore` per guest thread and one `Dispatcher` per process; generated code holds the thread's `CpuStateFrame` in x28 (`STATE`) and the x86 general and XMM registers in fixed host registers; code buffers start at 16 MiB (`INITIAL_CODE_SIZE`) and double up to 128 MiB (`MAX_CODE_SIZE`, `SharedCodeBufferManager.cpp`).",
     "[doc]", f"src: {T}, SharedCodeBufferManager.cpp lines 15-17 (16 and 128 MiB) and 105 (doubling, capped); Arm64Emitter.h line 33 (STATE = x28). Twin outside this list: WAD13 (with code caching FEX starts at the 128 MiB buffer, StartMaximalCodeBuffer, line 110)")
hold("VXD7", SCOPE + " (the per-thread temporary emit buffer and its retry)")
hold("VXD8", SCOPE + " (the count of back-end op handlers, 327, counted again; the RIP table layout)")
fold("VXD9",
     "FEX's static register table differs by build (`FEXCore/Source/Interface/Core/ArchHelpers/Arm64Emitter.cpp`, `namespace x64`, main `efe2bb7`): the Linux and WoW64 builds put RAX, RCX, RDX, RBX in x4, x7, x5, x6 and the 16 XMM registers in v16-v31; the ARM64EC build puts RAX in x8, RCX in x0, RDX in x1, RBX in x27, RSP in x23 (\"SP's register location isn't specified by the ARM64EC ABI, we choose to use r23\") and the 16 XMM registers in v0-v15. PF and AF are the last two entries in both.",
     "[doc]", f"src: {T}, Arm64Emitter.cpp lines 43-63 and 93-97 (non-arm64ec SRA, SRAFPR) and 118-157 (arm64ec SRA ending REG_PF, REG_AF; SRAFPR v0-v15)")
fold("VXD10",
     "FEX's register allocator gets 7 general registers for 64-bit guests in the Linux and WoW64 builds (x20-x24, x30, x18), 6 in the ARM64EC build (x6, x7, x14, x15, x16, x30) and 14 for 32-bit guests (`x32::RA`); for 64-bit guests it gets 14 vector registers (v2-v15, or v18-v31 under ARM64EC) (`Arm64Emitter.cpp`, main `efe2bb7`).",
     "[doc]", f"src: {T}, Arm64Emitter.cpp lines 76-79 (x64 RA, 7), 105-111 (RAFPR v2-v15), the arm64ec RA (6) and RAFPR (v18-v31), and x32 RA (14 entries, line 248). Written 'for 64-bit guests' for the 14 vector registers: x32 has 22 (line 284)")
hold("VXD11", SCOPE + " (spill slots of 32 bytes)")
fold("VXD12",
     "Every call from FEX's generated code into C++ (system calls, CPUID, block linking, compilation, soft-float fallbacks) first spills the static guest registers and NZCV to `CpuStateFrame::State`; the fallback calls spill less when the build has clang's `preserve_all` (`SupportsPreserveAllABI`, a build-time property, forced off with `HostFeatures=disablepreserveallabi`). On hosts with AFP, FPCR's NEP, AH and FIZ are cleared before the call and set again after it.",
     "[doc]", f"report: expert/fex/04, section 5; partly at {T}: HostFeatures.cpp line 590 (SupportsPreserveAllABI = FEX_HAS_PRESERVE_ALL_ATTR) and the PreserveAll_SRA tables in Arm64Emitter.cpp; Config.json.in HostFeatures has disablepreserveallabi. The spill-on-every-call and the AFP toggling are read in the report only")
fold("VXD13",
     "FEX's Linux system-call return probes the L1 lookup cache for the return address (`502a1900e`, 23 Oct 2026, in FEX-2611); the fix that makes that fast path honour the trap flag (`26d8ec55f`, 9 Nov 2026, \"Dispatcher: honour TF on the L1 fast path after SYSCALL and CPUID\") is in neither FEX-2611 nor FEX-2611.1 (`git merge-base --is-ancestor`).",
     "[doc]", f"src: {T}: git log 502a1900e (2026-10-23, 'Dispatcher: Optimize syscall return with L1 lookup'), 26d8ec55f (2026-11-09, subject as written); merge-base: 502a1900e in both tags, 26d8ec55f in neither")
fold("VXD14",
     "FEX's `DEF_OP(ProcessorID)` (the IR op behind RDTSCP's and RDPID's CPU number; `FEXCore/Source/Interface/Core/JIT/MiscOps.cpp`, main `efe2bb7`) reads `TPIDRRO_EL0` when `SupportsCPUIndexInTPIDRRO` is set; otherwise a Linux FEX makes an inline `getcpu` system call, and a Windows (Wine) FEX would stop with \"Unsupported\" (\"If on Windows and TPIDRRO isn't supported (like in wine), then this is a programming error\"); it never gets there, as the opcode dispatcher treats RDTSCP and RDPID as unimplemented instructions on a non-Linux host without the CPU index (`RDTSCPOp()`, `RDPIDOp()` in `OpcodeDispatcher.cpp`). The kernel is asked with `prctl(PR_GET_TPIDRRO_CPU)` (`0x7F1DBB0`, `Source/Windows/UnixLib/FEXUnixLib.cpp`), and only an answer of 1 counts.",
     "[doc]", f"src: {T}, MiscOps.cpp lines 222-252; OpcodeDispatcher.cpp lines 5198-5201 and 5212-5215 (UnimplementedOp on non-Linux hosts without SupportsCPUIndexInTPIDRRO, added so the line says what a game meets); FEXUnixLib.cpp lines 48-49 and 191; Source/Windows/Common/FEXUnixLib.cpp lines 213-218 ('1 means supports'). Twin outside this list: VVD12",
     marks=[{"id": "D13.20", "how": "refined", "note": "the TPIDRRO path in FEX's Wine build: without the kernel's CPU index RDTSCP and RDPID are unimplemented, with no getcpu fallback"}])
fold("VXD15",
     "Under Wine, FEX's Windows side (`Source/Windows/Common/CPUFeatures.cpp`, main `efe2bb7`) sets `SupportsCPUIndexInTPIDRRO` only when `SupportsTPIDRRO_CPU()` (the `prctl`) succeeds (true outside Wine), after any `HostFeatures` override, which therefore cannot force it; `FEXCore/Source/Interface/Core/CPUID.cpp` then reports RDPID (leaf 7, ECX bit 22) and RDTSCP (leaf 8000_0001h, EDX bit 27) only when it is set (the source's comments: both are supported on Windows only if the CPU index is available in `TPIDRRO_EL0`). The same lines are in FEX-2611 and FEX-2611.1.",
     "[doc]", f"src: {T}, CPUFeatures.cpp lines 97-103 (FEX::FetchHostFeatures, which runs HandleErrata and OverrideFeatures, comes first; then SupportsCPUIndexInTPIDRRO = !IsWine || SupportsTPIDRRO_CPU()); CPUID.cpp lines 689-692, 767, 1109-1112, 1178. The note on the override added from the call order. At tags FEX-2611 and FEX-2611.1 (git show): CPUFeatures.cpp line 85 and CPUID.cpp lines 688 and 1076, the same")
hold("VXD16", SCOPE + " (the dispatcher's code size and its ARM64EC loop top)")
fold("VXD17",
     "FEX option `DisableL2Cache` defaults to true (\"Disables FEXCore's JIT L2 cache lookup. Saving memory. Can potentially introduce more stutters.\", `Config.json.in`, FEX main `efe2bb7`), so by default a miss in the per-thread L1 lookup goes to a C++ hash lookup in the shared map after a register spill and a call.",
     "[doc]", f"src: {T}, Config.json.in DisableL2Cache (Emulation, default true, AffectsCodeGen false, the description). The miss path is the report's (expert/fex/04, section 6)")
fold("VXD18",
     "FEX's per-thread L1 lookup cache (main `efe2bb7`) is direct-mapped; with `DynamicL1Cache` (default true) it starts at 8 Ki entries (`MIN_L1_ENTRIES`, 128 KiB) and doubles up to 1 Mi entries (`MAX_L1_ENTRIES`, 16 MiB) when lookups that miss it reach `DynamicL1CacheIncreaseCountHeuristic` (default 250) a second, and halves below `DynamicL1CacheDecreaseCountHeuristic` (default 50) (`LookupCache.h`, `Config.json.in`); with it off the cache is fixed at its maximum. Its description also says \"Can potentially introduce more stutters.\"",
     "[doc]", f"src: {T}, LookupCache.h lines 164-167 (16-byte entry), 465-466 (8 Ki, 1 Mi), LookupCache.cpp lines 66 and 69 (min when dynamic, max otherwise); Config.json.in DynamicL1Cache and the two heuristics (defaults 250 and 50, descriptions)")
fold("VXD19",
     "FEX (main `efe2bb7`) links a block exit with a constant target by patching a branch when the target is within ±128 MiB, otherwise by a literal load in the exit's thunk; a link is undone when the target is erased. Returns use a per-thread shadow call-return stack of 4 MiB (`CALLRET_STACK_SIZE {0x400000}`, `InternalThreadState.h`), with a guard page on each side, emptied on every cache clear or code-buffer switch.",
     "[doc]", f"src: {T}, InternalThreadState.h line 112 (0x400000); Source/Windows/Common/CallRetStack.h lines 23-33 (guard pages, 'FEXMem_CallRetStacks'); JIT.cpp line 835 and Core.cpp line 506 (VirtualDontNeed of the stack). The branch-range linking is the report's")
fold("VXD20",
     "When a FEX code buffer fills (main `efe2bb7`), the thread starts a new buffer twice the size (capped at 128 MiB) with an empty lookup map; nothing is copied, so every hot block is compiled again, and other threads move over at their next compile. The buffer is mapped read-write-execute with a guard page at its end, named `FEXMemJIT`, and asks for transparent huge pages (\"Huge-pages reduce the amount of iTLB misses dramatically when it works\", `SharedCodeBufferManager.cpp`).",
     "[doc]", f"src: {T}, SharedCodeBufferManager.cpp lines 18-41 (VirtualAlloc, last page protected, VirtualName FEXMemJIT, THP enable with the quoted comment, a new GuestToHostMap per buffer) and 98-106 (StartLargerCodeBuffer doubles, capped). 'Every hot block recompiled' and the other threads' move are the report's")
fold("VXD21",
     "FEX commit `db3817a26` (\"FEXCore: Fixes ever shrinking JIT code buffer\", 22 Aug 2026, an ancestor of FEX-2611 and FEX-2611.1) fixed each new code buffer coming out slightly smaller than the last, which the report calls \"catastrophic performance\" once a game filled the first buffer.",
     "[doc]", f"src: {T}: git log db3817a26 (2026-08-22, subject as written); merge-base: in both tags. The quoted effect is the report's")
fold("VXD22",
     "FEX's JIT needs read-write-execute mappings; on Linux it logs an error when MDWE (Memory-Deny-Write-Execute, Linux 6.3, sealed once a process sets it with `prctl`) is on (`SharedCodeBufferManager.cpp`, FEX main `efe2bb7`).",
     "[doc]", f"src: {T}, SharedCodeBufferManager.cpp lines 61-75 (the MDWE comment: Linux 6.3, prohibits RWX mappings, cannot be turned off once set, PR_GET_MDWE)")
hold("VXD23", SCOPE + " (FEX's assembler checks no host features; report only; SVE is off under Wine anyway, VYD12)")
hold("VXD24", SCOPE + " (a constant-padding fix; its cache consequence is an inference)")
hold("VXD25", SCOPE + " (the relocation kinds of FEX's code)")
fold("VXD26",
     "FEX's generated code bakes `CPUState` field offsets into its loads and stores, so the state layout is part of the disk-cache format: `065ea01e1` (23 Nov 2026, not in FEX-2611 or FEX-2611.1) changed `CoreState.h` and raised the DiskCache format from 46 to 47, and `27cfd41bf` (13 Oct 2026, in FEX-2611) raised it from 30 to 31 for an ARM64EC code-generation change (\"the version needs to bump\").",
     "[doc]", f"src: {T}: git show 065ea01e1 (CoreState.h and DiskCache.h changed; FormatVersion 46 -> 47; 'Requires bumping the DiskCache version') and 27cfd41bf (DiskCache.h FormatVersion 30 -> 31; 'Changes the code generation on arm64ec so the version needs to bump'); merge-base for both. Version numbers added from the diffs")
fold("VXD27",
     "FEX hands synchronous guest faults (`Break`, the trap-flag check, CPUID faulting) to the frontend without a host fault. For ARM64EC this came in `27cfd41bf` (13 Oct 2026, in FEX-2611 and FEX-2611.1); for WoW64 in `5b5ac681f` (22 Nov) and for Linux in `ff2e21451` (23 Nov), both in neither FEX-2611 nor FEX-2611.1; `065ea01e1` (23 Nov) removed the old path. The source's reason (`Dispatcher.cpp`, main `efe2bb7`): \"Some games abuse SIGILL/SIGTRAP/SIGSEGV heavily and the fault overhead is visible.\"",
     "[doc]", f"src: {T}: git log of the four commits (dates and subjects: 'Wire up the fault free synchronous fault handling', 'Wow64: Implement fault-free synchronous signals', 'Linux: Move synchronous fault handler to frontend', 'Removes vestigial synchronous fault handling'); merge-base as written; Dispatcher.cpp line 403 (the quote)")
hold("VXD28", SCOPE + " (when FEX checks the trap flag; thunk calls by SHA-256 name; report only)")
fold("VXD29",
     "Every FEX exit that does not return to its block must reset the host stack first; `dbbda7b2b` (\"JIT: Ensure IR ops that jump out of the JIT reset the stack\", 10 Nov 2026) fixed CPUID and other exits that leaked host stack on each run, and it is in neither FEX-2611 nor FEX-2611.1.",
     "[doc]", f"src: {T}: git log dbbda7b2b (2026-11-10, subject as written); merge-base: in neither tag; the leak per execution is the report's")
hold("VXD30", SCOPE + " (an SVE-width override; the staged line itself says it is irrelevant on the Fold 7, whose FEX has SVE off)")
hold("VXD31", SCOPE + " (exit compares and a stale comment, reading aids; report only)")
hold("VXD32", SCOPE + " (a range-check fix and a function rename)")

L.append({"staged": "VXL1", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VXD14, VXD15, D13.20, D13.51",
                    "therefore": "On this phone RDTSCP and RDPID get no slow path under GameNative's FEX: its Wine (ARM64EC and WoW64) side asks the kernel with a `prctl` that Android kernels are not known to answer [inferred], and without it CPUID hides both instructions and FEX treats them as unimplemented, so GTA V and its launcher see a CPU without them and must use their own fallback, such as RDTSC or a system call [inferred]. The `getcpu` slow path exists only in FEX's Linux build, as run by the anti-cheat mode's x86-64 Wine (D13.51). Whether the phone's FEX reports them is unread (VXO2)."},
          "marks": [{"id": "L13.17", "how": "replaced", "note": "FEX's Wine build hides RDTSCP and RDPID without the kernel's CPU index; the slow path is Linux-only"}],
          "checked": "follows from VXD14, VXD15 (read at the source, with the dispatcher's UnimplementedOp) and D13.20, D13.51; L13.17's step ('keep FEX's slow path') is wrong for the Wine build at efe2bb7, FEX-2611 and 2611.1. Twin outside this list: VVL1"})
L.append({"staged": "VXL2", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VXD13, VXD27, VXD29, D13.17, D13.18",
                    "therefore": "Three back-end fixes of November 2026 (the trap flag after a system call, the host-stack leak on CPUID exits, fault-free synchronous signals for WoW64 and Linux) are in neither FEX-2611 nor FEX-2611.1, so GameNative's 2611-gn FEX lacks them unless its patch series carries them (VXO1); a protected launcher that single-steps, calls CPUID in a loop or raises many SIGILL or SIGTRAP is where GameNative's FEX and upstream main differ [inferred]. It is a watch item for FEX-2612, not a reason to build FEX ourselves (C4.2)."},
          "checked": "follows from VXD13, VXD27, VXD29 (ancestry against both tags) and D13.17, D13.18; worded for either base tag"})
L.append({"staged": "VXL3", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VXD6, VXD17, VXD18, VXD20",
                    "therefore": "FEX's defaults favour memory over lookup speed (L2 off, L1 sized by load), and a full code buffer makes every thread compile its hot blocks again; both show as stutter, not as a lower average frame rate. Stutter in GTA V under GameNative after the first minutes is therefore not only shader compilation: `FEX_DYNAMICL1CACHE=0` and `FEX_DISABLEL2CACHE=0` are FEX-side A/B arms, untested on the phone [inferred]."},
          "checked": "follows from VXD6, VXD17, VXD18, VXD20"})
L.append({"staged": "VXL4", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VXD9, VXD10, VXD12, D13.12, D13.16",
                    "therefore": "GTA V's 64-bit code runs on FEX's ARM64EC register table, which leaves the register allocator 6 general registers against 7 in FEX's Linux build and 14 for 32-bit guests, and every call out of generated code spills all guest registers; FEX's cost per instruction for this game is therefore somewhat higher than for the same code in FEX's Linux build, by an amount nobody has measured [inferred]."},
          "checked": "follows from VXD9, VXD10, VXD12; D13.12 added for the probe's x86-64 code run by FEX inside ARM64 Wine"})
O.append({"staged": "VXO1", "action": "fold", "link": 13, "kind": "O",
          "cells": {"the missing data": "Whether GameNative's FEX series (2611-gn-8 to gn-13) carries `26d8ec55f`, `dbbda7b2b`, `5b5ac681f` or `065ea01e1`",
                    "how to get it": "Read the patch list (`series`) of GameNative's FEX fork at each gn tag (report 13's Wine 02, section 2 lists patches 0001-0024) and search it for the four commit subjects",
                    "needs": "desk",
                    "we expect": "No: the series holds GameNative's own fixes on top of an upstream tag (D13.17), and these four landed upstream after FEX-2611.1 [inferred].",
                    "it decides": "VXL2"},
          "checked": "the question as staged; we expect from D13.17 and VXD13, VXD27, VXD29"})
O.append({"staged": "VXO2", "action": "fold", "link": 13, "kind": "O",
          "cells": {"the missing data": "Whether the phone's FEX reports RDTSCP and RDPID in CPUID",
                    "how to get it": "Extend the DirectX 12 probe's CPU section (`kit/wine/results/`) to print CPUID leaf 7 ECX bit 22 (RDPID) and leaf 8000_0001h EDX bit 27 (RDTSCP), and run it once in the GTA V container",
                    "needs": "phone",
                    "we expect": "Both absent, since Android kernels are not known to answer FEX's `PR_GET_TPIDRRO_CPU` `prctl` [inferred].",
                    "it decides": "VXL1"},
          "checked": "the question as staged; bit positions read in CPUID.cpp lines 767 and 1178 at efe2bb7. Twin outside this list: VVO1"})

# ---------------------------------------------------------------- slice 05 (VY)
fold("VYD1",
     "FEX commit `fcd1998ef` (\"AVX-VNNI-INT(8/16)\", authored 18 Oct 2026), FEX's newest end-to-end example of a new vector extension, is not an ancestor of FEX-2611 or FEX-2611.1, so GameNative's 2611-gn FEX lacks those instructions unless its patch series adds them.",
     "[doc]", f"src: {T}: git log fcd1998ef (author date 2026-10-18, subject as written); merge-base: in neither tag")
fold("VYD2",
     "FEX option `Disassemble` (default `off`; `dispatcher`, `blocks`, `stats`) prints a disassembly of the dispatcher or each block, or instruction-count statistics, in a FEX built with `ENABLE_VIXL_DISASSEMBLER` (off by default); `GlobalJITNaming`, `LibraryJITNaming` and `BlockJITNaming` (default false) name JIT code for profilers, and with any of them on the code buffer is not named `FEXMemJIT` (`a0ba36eb1`, 18 Sep 2026). Read at FEX main `efe2bb7`.",
     "[doc]", f"src: {T}, Config.json.in Disassemble, GlobalJITNaming, LibraryJITNaming, BlockJITNaming; CMakeLists.txt line 39 (ENABLE_VIXL_DISASSEMBLER FALSE); SharedCodeBufferManager.cpp lines 49-56 and 82 (no naming when JIT naming is on); git log a0ba36eb1 (2026-09-18)")
fold("VYD3",
     "FEX option `ProfileStats` (default false; \"Requires a supported version of Mangohud to see the results\") turns on per-thread statistics in shared memory (`FEXCore/include/FEXCore/Utils/SHMStats.h`, main `efe2bb7`), among them `AccumulatedCacheMissCount`, `AccumulatedJITCount`, `AccumulatedFloatFallbackCount`, `AccumulatedSIGBUSCount` and `AccumulatedSMCCount`.",
     "[doc]", f"src: {T}, Config.json.in ProfileStats (Logging, default false, the Mangohud sentence, added); SHMStats.h lines 64-72 (the counters; SIGBUS and SMC added from the same struct)")
hold("VYD4", SCOPE + " (how FEX keeps x86 flags in NZCV and pinned registers)")
fold("VYD5",
     "FEX (main `efe2bb7`) keeps the x86 carry inverted at block ends and flips it with the FlagM instruction `cfinv` when the host has FlagM, otherwise with a longer sequence: FEX's instruction-count test of `add bl, cl` is 8 host instructions without FlagM (`unittests/InstructionCountCI/Primary.json`) and 6 with it (`unittests/InstructionCountCI/FlagM/Primary.json`).",
     "[doc]", f"src: {T}: OpcodeDispatcher.h lines 1454-1455 (CFInvertedABI true); the two JSON files read with json (ExpectedInstructionCount 8 and 6). The stale comment and the mrs/msr detail left out")
fold("VYD6",
     "FEX uses three host extensions for x86 flags: FlagM (`cfinv`, `rmif`, `setf8`/`setf16`), FlagM2 (`axflag`, for COMISS, UCOMISS and 64-bit-mode FCOMI) and CSSC (a scalar `cnt` for POPCNT); without them it emits longer sequences.",
     "[doc]", "report only: expert/fex/05, section 4; FEX reads all three as host features (HostFeatures.cpp lines 541-544 at efe2bb7)")
fold("VYD7",
     "Under FEX (main `efe2bb7`), the x86 flags an instruction leaves undefined take whatever value FEX's cheapest ARM sequence leaves, which need not match a real x86 CPU; only `UndefinedFlagAcidTest` (VWD6) makes them consistent.",
     "[doc]", "report: expert/fex/05, section 4; the option read at the source (VWD6). Folded only for this part: the option's own fact is VWD6 (same commit), and the two flag fixes (6646a5cc7, 7f0bdf8d6; both checked, in FEX-2611) are left out as trivia")
fold("VYD8",
     "FEX (main `efe2bb7`) chooses its x87 engine once per decoder, in `Decoder::Decoder()` (`FEXCore/Source/Interface/Core/Frontend.cpp`), from `X87ReducedPrecision` (Hacks section of `Config.json.in`, default false): in practice once per process, set per program through an application profile or the environment.",
     "[doc]", f"src: {T}, Frontend.cpp lines 75-76; Config.json.in X87ReducedPrecision (Hacks). 'Or the environment' added (FEX reads FEX_* variables; GameNative's presets set it that way). Twin outside this list: VVD13")
fold("VYD9",
     "In FEX's default 80-bit x87 mode (main `efe2bb7`) x87 arithmetic calls soft-float handlers (SoftFloat-3e; transcendentals through cephes at quad precision), and each call adds to `AccumulatedFloatFallbackCount`; conversions into 80-bit from 16- and 32-bit integers and from float and double are done in the dispatcher without soft-float since `11a5229f3` (11 Feb 2026, in FEX-2611).",
     "[doc]", f"src: {T}, F80Fallbacks.h lines 72-87 (FEXCORE_PROFILE_INSTANT_INCREMENT of AccumulatedFloatFallbackCount); git log 11a5229f3 (2026-02-11, 'Inline softfloat i16/i32/f32/f64 to extF80 conversions in dispatcher'); merge-base: in FEX-2611. The library names are the report's")
fold("VYD10",
     "FEX's reduced-precision x87 (`X87ReducedPrecision`) computes with host doubles inline and with dispatcher routines for sin, cos, tan, F2XM1, FSCALE, FPATAN, FYL2X, FYL2XP1, FPREM and FPREM1; it ignores the x87 control word's precision control and maps its bit 12 to FPCR.FZ. In both x87 modes the status word's DE, ZE, OE, UE and PE always read 0; only IE is kept.",
     "[doc]", "report only: expert/fex/05, section 5")
hold("VYD11", SCOPE + " (x87 FIP emulation off by default; the five open x87 pull requests were read on the web only)")
fold("VYD12",
     "Under Wine (and Windows), FEX's `CPUFeatures::FetchHostFeatures()` (`Source/Windows/Common/CPUFeatures.cpp`, main `efe2bb7`, also at FEX-2611) sets `SupportsSVE128` and `SupportsSVE256` to false: \"Force-disable SVE until wine/windows gain support for SVE context save/restore\".",
     "[doc]", f"src: {T}, CPUFeatures.cpp lines 99-101; the same comment and lines at FEX-2611 and FEX-2611.1 (git show, line 81)",
     marks=[{"id": "D2.9", "how": "refined", "note": "under GameNative's Wine FEX, SVE is off in FEX's own code whatever the cores have"}])
fold("VYD13",
     "FEX's decoder (main `efe2bb7`) takes the 256-bit SVE AVX table only with AVX and 256-bit SVE, the 128-bit table (`VEXTableOps_AVX128`) with AVX and no 256-bit SVE, and none when AVX is off; FEX's shared `FetchHostFeatures()` (`Source/Common/HostFeatures.cpp`) sets `SupportsAVXInst = true` on every Arm host, and only `HostFeatures=disableavx` clears it. On such a host each YMM register's upper half lives in `State.avx_high[]` and each 256-bit op is two NEON ops (`AVX_128.cpp`).",
     "[doc]", f"src: {T}, HostFeatures.cpp lines 587-588 (Supports3DNow and SupportsAVXInst set true); Config.json.in HostFeatures (disableavx); the table choice and avx_high are the report's (expert/fex/05, section 6), consistent with the AVX_128.cpp file in the tree")
hold("VYD14", SCOPE + " (VZEROUPPER and VEX.128 zeroing rules; report only)")
fold("VYD15",
     "FEX's RCPPS, RCPSS, RSQRTPS and RSQRTSS use the 12-bit `frecpe`/`frsqrte` estimates when the host has RPRES, otherwise an exact `1.0 / x` with `fdiv` (`DEF_OP(VFRecp)` in `FEXCore/Source/Interface/Core/JIT/VectorOps.cpp`, main `efe2bb7`); both differ from x86 in the low bits. `8d7071e54` (29 Apr 2026, in FEX-2611) fixed MAXPS and MAXPD's NaN and signed-zero choice.",
     "[doc]", f"src: {T}, VectorOps.cpp lines 1553-1564 (frecpe with RPRES, else fmov 1.0 and fdiv); git log 8d7071e54 (2026-04-29); merge-base: in FEX-2611")
fold("VYD16",
     "FEX (main `efe2bb7`) keeps no SSE exception state: `RestoreMXCSRState()` and `GetMXCSR()` mask MXCSR with `0xFFC0` (`FEXCore/Source/Interface/Core/OpcodeDispatcher/Vector.cpp`), so the six sticky exception flags always read 0 and exception masks are stored but never unmasked; the default MXCSR is 0x1F80 (`CoreState.h`).",
     "[doc]", f"src: {T}, Vector.cpp lines 3178-3184 (GetMXCSR) and 3313-3316 (RestoreMXCSRState); CoreState.h line 280 (0x1F80)")
fold("VYD17",
     "FEX (main `efe2bb7`) maps MXCSR rounding into FPCR.RMode (reversing the bit order with `rbit`), MXCSR.FZ into FPCR.FZ, and MXCSR.DAZ into FPCR.FIZ only on hosts with AFP (`SetDAZ && HostSupportsAFP` in `DEF_OP(SetRoundingMode)`, `MiscOps.cpp`); on AFP hosts generated code also runs with FPCR.NEP (scalar ops keep the upper lanes, as on x86) and FPCR.AH (x86-like `fmin`/`fmax`), both cleared before any call into host code. Without AFP, DAZ is ignored and FZ flushes inputs as well as outputs.",
     "[doc]", f"src: {T}, MiscOps.cpp DEF_OP(SetRoundingMode): rbit (line 116) and 'if (Op->SetDAZ && HostSupportsAFP)' (line 132); NEP/AH and the non-AFP behaviour are the report's (expert/fex/05, section 7)")
hold("VYD18", "a lead the report itself leaves open (whether ARM's default NaN matches x86's), with no consequence for the phone named; FEX never setting FPCR.DN was not contradicted by a grep at efe2bb7, but the line's point is unsettled")
fold("VYD19",
     "FEX translates AES-NI with `aese`/`aesd`/`aesmc`/`aesimc`, PCLMULQDQ with `pmull`/`pmull2`, SHA with Arm's SHA instructions and the SSE 4.2 CRC instruction with `crc32c*`, and leaves each out of CPUID when the host lacks the matching Arm feature; PDEP and PEXT use SVE BitPerm's `bdep`/`bext` when `SupportsSVEBitPerm`, otherwise a loop over the mask bits (`DEF_OP(PDep)`, `ALUOps.cpp`, main `efe2bb7`).",
     "[doc]", f"report: expert/fex/05, section 8; the PDEP choice read at {T}, ALUOps.cpp line 746 (if SupportsSVEBitPerm); SupportsSVEBitPerm needs the SVE BitPerm feature (HostFeatures.cpp line 547)")
fold("VYD20",
     "FEX's `HandleErrata()` (`Source/Common/HostFeatures.cpp`, main `efe2bb7`) sets `SupportsRAND = false` on Qualcomm (implementer 0x51) parts 0x001 (`PartNum_Oryon1`) and 0x002 (`PartNum_Oryon3`) because \"The RNDRRS register will never read a random number\"; the block is under `#ifdef ARCHITECTURE_arm64`, which an ARM64EC build also defines (`CMakeLists.txt`: \"arm64ec needs to define both arm64 and arm64ec\"). Option `SoftwareRNG` (default false) emulates RDRAND and RDSEED in software instead.",
     "[doc]", f"src: {T}, HostFeatures.cpp lines 454-482; CMakeLists.txt line 137; Config.json.in SoftwareRNG (CPU, default false, 'Emulates RDRAND and RDSEED in software when the host does not implement FEAT_RNG'). HandleErrata also runs on the Wine path (CPUFeatures.cpp line 97 calls FEX::FetchHostFeatures, which calls it)")
fold("VYD21",
     "FEX (main `efe2bb7`) reports 3DNow! by default (`Supports3DNow = true` in `FetchHostFeatures()`, `Source/Common/HostFeatures.cpp`; `HostFeatures=disable3dnow` hides it) and SSE4a only with `HostFeatures=enablesse4a`; the `HostFeatures` option takes enable and disable entries for avx, afp, lrcpc, lrcpc2, flagm, flagm2, rpres, svebitperm, preserveallabi, rng, 3dnow, sse4a and tpidrro, among others.",
     "[doc]", f"src: {T}, HostFeatures.cpp line 587; OverrideFeatures lines 371-420 (ENABLE_DISABLE_OPTION list); Config.json.in HostFeatures enums")
fold("VYD22",
     "FEX's CPUID leaf 0 (main `efe2bb7`) returns \"GenuineIntel\" and maximum leaf 0x16 (\"Let's say we are a Skylake\", `FEXCore/Source/Interface/Core/CPUID.cpp`); the brand string is the host core's name from its product table (Qualcomm part 0x001 \"Oryon-1\", 0x002 \"Oryon-3\").",
     "[doc]", f"src: {T}, CPUID.cpp lines 106-107 (names), 203-204 (Qualcomm MIDR rows), 462-465 (0x16, Intel vendor; the AMD branch only under CPUID_AMD)")
fold("VYD23",
     "FEX option `HideHybrid` (default true, `8bfa6b817`, 1 Feb 2026, in FEX-2611) makes every core report the first core's product name and clears the hybrid flag; option `HideHypervisorBit` (default false, Hacks section) leaves CPUID leaf 1 ECX bit 31 (hypervisor present) set. Read at FEX main `efe2bb7`.",
     "[doc]", f"src: {T}, Config.json.in HideHybrid (CPU, true) and HideHypervisorBit (Hacks, false); CPUID.cpp lines 170-187, 421 and 476 (Hypervisor = HideHypervisorBit() ? 0 : 1); git log 8bfa6b817 (2026-02-01, 'CPUID: Add option for hiding hybrid Big.Little CPUs'), in FEX-2611")
fold("VYD24",
     "In FEX's CPUID (main `efe2bb7`) one test, `SupportsAVX()`, sets `fma`, `xsave`, `osxsave`, `avx` and `f16c` (leaf 1) and `bmi1`, `avx2` and `bmi2` (leaf 7) together; every AVX-512 bit is 0.",
     "[doc]", f"src: {T}, CPUID.cpp lines 499-516 (FMA3, XSAVE, OSXSAVE, AVX, F16C) and 715-717 (BMI1, AVX2); BMI2 and the AVX-512 zeros are the report's (expert/fex/05, section 9)")
fold("VYD25",
     "FEX's CPUID leaf 0x4000_0000 returns \"FEXIFEXIEMU\" and leaf 0x4000_0001 the host architecture and FEX version; the sub-leaves with the host's Arm ID registers came in `505d2502e` (30 Nov 2026), which is in neither FEX-2611 nor FEX-2611.1.",
     "[doc]", f"src: {T}, CPUID.cpp lines 1009-1027 (the hypervisor ID 'FEXIFEXIEMU', Function_4000_0001h); git log 505d2502e (2026-11-30, 'CPUID: Expose ARM identification registers'); merge-base: in neither tag")
fold("VYD26",
     "FEX's `CPUID.cpp` changed in eight commits authored in November 2026, among them `eb7a9f233` (10 Nov, CPU count) and `505d2502e` (30 Nov, Arm ID registers); none is in FEX-2611.",
     "[doc]", f"src: {T}: git log --since=2026-11-01 -- FEXCore/Source/Interface/Core/CPUID.cpp lists nine commits, eight authored in November (2ba64baef, 505d2502e, f00813de7, 65da98d64, eb7a9f233, 9e860a852, b9fc587ac, 36aec0d54) plus fcd1998ef authored 18 Oct; merge-base: none in FEX-2611")
hold("VYD27", SCOPE + " (invariants of the x87 engines and the AVX upper halves for FEX's own code; report only)")
hold("VYD28", SCOPE + " (the diagnosis order for FEX's 64-bit x87 mode, with web-only pull requests)")
fold("VYD29",
     "FEX's `HostFeatures=disableavx` hides `fma`, `f16c`, `bmi1` and `bmi2` as well as `avx` and `avx2`, since one test, `SupportsAVX()`, sets them all; the report adds that some games refuse to start without BMI or FMA.",
     "[doc] (one switch); [inferred] (the report's games)", f"src: {T}, CPUID.cpp lines 499-516 and 715-717 (one SupportsAVX() for all); OverrideFeatures clears SupportsAVXInst with disableavx. The games' behaviour is the report's inference, labelled so")
hold("VYD30", SCOPE + " (FEX's x87 test folders and game-derived test blocks)")
hold("VYD31", "restates VYD26 (CPUID still changing at the pin) and VYD11 (FIP emulation, held)")

L.append({"staged": "VYL1", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VYD12, VYD13, D2.9, D13.12",
                    "therefore": "Under GameNative's Wine FEX the Fold 7 runs every 256-bit AVX instruction as two 128-bit NEON operations, with the upper halves in memory, because FEX turns SVE off under Wine in its own code; whether the cores have SVE (D2.9's open point) cannot change that until FEX's Windows side enables SVE [inferred]."},
          "checked": "follows from VYD12, VYD13 (read at the source) and D2.9, D13.12"})
L.append({"staged": "VYL2", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VYD13, VYD24, VYD29",
                    "therefore": "An A/B that hides AVX from GTA V (`HostFeatures=disableavx`) is not a clean AVX test: it also removes `fma`, `f16c`, `bmi1` and `bmi2`, and GTA V Enhanced may need some of them; it belongs, if ever, after a game runs, as one arm of a cool-start pair [inferred]."},
          "checked": "follows from VYD13, VYD24, VYD29"})
L.append({"staged": "VYL3", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VYD20, VYD21, VYD22, VYD23, VYD24, VXL1, D13.12",
                    "therefore": "What GTA V and its launcher should see in CPUID under GameNative's FEX: GenuineIntel with Skylake-level leaves, brand \"Oryon-1\" (D13.12), identical cores (HideHybrid), the hypervisor bit set, AVX, `avx2`, FMA and BMI on, AVX-512 off, RDRAND and RDSEED off (the Oryon erratum), RDTSCP and RDPID off unless the kernel reports the CPU index (VXL1), 3DNow! on. A game or launcher that refuses this CPU will say so at start, before any graphics [inferred]."},
          "checked": "follows from the five data lines (read at the source) and D13.12 (the probe's own CPUID on the phone); VXL1 added to From for the RDTSCP clause"})
L.append({"staged": "VYL4", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VYD17, D13.23, D13.19, D4.14",
                    "therefore": "If the phone's cores report AFP, as the Snapdragon 8 Elite entries do (D13.23), FEX runs with FPCR.NEP and AH set, honours DAZ through FPCR.FIZ and gets x86-like `fmax`/`fmin` in one instruction; switching these bits around each call into host code is the cost lazy AFP removes (D13.19, D4.14) [inferred]. The phone's own AFP flag is unread (VYO3)."},
          "checked": "follows from VYD17 and D13.23, D13.19, D4.14; 'SM8750' written as 'Snapdragon 8 Elite' (the fold tool reads SM8750 as a staged ID)"})
O.append({"staged": "VYO1", "action": "fold", "link": 13, "kind": "O",
          "cells": {"the missing data": "Whether the phone's kernel answers FEX's `PR_GET_TPIDRRO_CPU` `prctl`, and whether it gives FEX's JIT code buffer transparent huge pages",
                    "how to get it": "A one-line test program run through GameNative's FEX that calls the `prctl` (or VXO2's CPUID bits); `/sys/kernel/mm/transparent_hugepage/enabled` read over adb",
                    "needs": "phone",
                    "we expect": "No answer to the `prctl`, as Android kernels are not known to carry it [inferred]; the huge-page setting unknown.",
                    "it decides": "VXL1, VXD20"},
          "checked": "the question as staged (from the report's 'Not covered'); VXO2's CPUID bits named as the easier route"})
O.append({"staged": "VYO2", "action": "fold", "link": 13, "kind": "O",
          "cells": {"the missing data": "Whether GameNative exposes FEX's `ProfileStats` counters (shared memory) to any tool on Android",
                    "how to get it": "Read GameNative's FEX integration for `FEX_PROFILESTATS` or a statistics reader",
                    "needs": "desk",
                    "we expect": "No: FEX says its statistics need a supported Mangohud to be seen (VYD3), and a search of GameNative's source of 5 Dec 2026 finds no `FEX_PROFILESTATS` [inferred until the integration is read].",
                    "it decides": "VYD3"},
          "checked": "we expect from VYD3 (Config.json.in) and grep of the GameNative clone at 7230fa92a (5 Dec 2026), app/src: no FEX_PROFILESTATS"})
O.append({"staged": "VYO3", "action": "fold", "link": 13, "kind": "O",
          "cells": {"the missing data": "The phone's FlagM, FlagM2, CSSC, RPRES and AFP features as FEX sees them",
                    "how to get it": "Read the `Features` line of `/proc/cpuinfo` over adb (with O10.1), or Wine's processor registry key that `CPUFeatures.cpp` reads",
                    "needs": "phone",
                    "we expect": "AFP present, as the Snapdragon 8 Elite entries list it (D13.23); FlagM and FlagM2 likely, as Armv8.5 features of an Armv8.6 core (D10.20); CSSC, an Armv8.9 feature, absent; RPRES unknown [inferred].",
                    "it decides": "VYD5, VYD6, VYD15, VYD17"},
          "checked": "the question as staged; we expect from D13.23 and D10.20 (general Arm architecture levels, inferred)"})

# ---------------------------------------------------------------- slice 06 (VZ)
fold("VZD1",
     "FEX emulates x86 total store order by making every guest general-register load an acquire and every store a release and LOCK operations Arm atomics, while vector accesses, REP MOVS/STOS and accesses through RSP stay plain unless their own option is on; an unaligned acquire or release faults and is patched in place into a plain access plus a barrier.",
     "[doc]", "report: expert/fex/06, section 1; each part read at the source in VZD3, VZD4, VZD7, VZD11 (FEX main efe2bb7)")
fold("VZD2",
     "FEX's TSO-related options, Hacks section of `Config.json.in` at FEX main `efe2bb7`: `TSOEnabled` true, `VectorTSOEnabled` false, `MemcpySetTSOEnabled` false, `HalfBarrierTSOEnabled` true, `StrictInProcessSplitLocks` false, `KernelUnalignedAtomicBackpatching` true, `VolatileMetadata` true, `MonoHacks` true; `ExtendedVolatileMetadata` (Misc section) empty.",
     "[doc]", f"src: {T}, Config.json.in (each option's section and default read with json; ExtendedVolatileMetadata is in Misc, not Hacks, corrected). Twins outside this list: VUD12, WAD18, WCD13 (FEX defaults); note that VUD12's Belongs-to ('FEX's own default is Stability-like on TSO') is wrong: it is Intermediate-like")
fold("VZD3",
     "FEX derives its TSO flags in `ContextImpl::UpdateAtomicTSOEmulationConfig()` (`FEXCore/Source/Interface/Context/Context.h`, main `efe2bb7`): with hardware TSO all three are off; otherwise general-register TSO = `TSOEnabled`, vector TSO = `TSOEnabled && VectorTSOEnabled`, memcpy TSO = `TSOEnabled && MemcpySetTSOEnabled`.",
     "[doc]", f"src: {T}, Context.h lines 467-476")
fold("VZD4",
     "FEX (main `efe2bb7`) never orders accesses through RSP (`IsNonTSOReg()` is true for a default access through `REG_RSP`) nor non-temporal stores (`MemoryAccessType::NONTSO`, `STREAM`): stack memory is assumed private to its thread.",
     "[doc]", f"src: {T}, OpcodeDispatcher.h lines 1671-1673 (IsNonTSOReg: DEFAULT access through REG_RSP); the NONTSO and STREAM access types are the report's")
fold("VZD5",
     "FEX's hardware-TSO path calls `prctl(PR_GET_MEM_MODEL)` and, if supported, `PR_SET_MEM_MODEL_TSO` (`TSO::SetupTSOEmulation()`, `Source/Tools/FEXInterpreter/FEXInterpreter.cpp`, main `efe2bb7`); FEX defines the numbers itself when the headers lack them (`PR_GET_MEM_MODEL 0x6d4d444c`, `PR_SET_MEM_MODEL 0x4d4d444c` in `FEXCore/include/FEXCore/Utils/PrctlUtils.h`), and under Wine tries the same `prctl` through `FEXUnixLib`.",
     "[doc]", f"src: {T}, PrctlUtils.h lines 16-26; FEXInterpreter.cpp lines 274-291 and 358; Source/Windows/UnixLib/FEXUnixLib.cpp lines 26-37 (the same defines)")
fold("VZD6",
     "FEX's Mono hack (main `efe2bb7`) forces TSO on MOV loads and stores (opcodes 0x8B, 0x89) through a register plus displacement 0x80, 0x84, 0xC0 or 0xC4 (Unity's ring-buffer fields), only when `AreMonoHacksActive()` (`MonoHacks` on and Mono detected; only the Windows side detects Mono). PE volatile metadata, through `AddForceTSOInformation()`, forces TSO on the listed instructions and turns it off for the rest of the range it covers.",
     "[doc]", f"src: {T}, Frontend.cpp lines 1143-1156; Context.h lines 247-248 and 460-461; Source/Windows/Common/InvalidationTracker.cpp line 161 (the only MarkMonoDetected); Core.cpp lines 680-688 ('for the rest of their block' written as 'the rest of the range', as the code has it)")
fold("VZD7",
     "FEX's TSO loads (main `efe2bb7`, `DEF_OP(LoadMemTSO)` in `FEXCore/Source/Interface/Core/JIT/MemoryOps.cpp`) use, in order of preference, `ldapur*` with a folded 9-bit offset (LRCPC2, `SupportsTSOImm9`), `ldapr*` (LRCPC), else `ldar*`; its stores use `stlur*` with LRCPC2, else `stlr*`. Every 16-, 32- and 64-bit TSO access has a `nop` next to it (after a load, before a store): \"Half-barrier once back-patched\".",
     "[doc]", f"src: {T}, MemoryOps.cpp lines 779-831 (LoadMemTSO: ldapur, ldapr, ldar, each with nop 'Half-barrier once back-patched') and 1803-1834 (StoreMemTSO: nop then stlur or stlr). Twins outside this list: BFD6, ED19")
fold("VZD8",
     "FEX's `HandleErrata()` (`Source/Common/HostFeatures.cpp`, main `efe2bb7`) turns LRCPC2's offset loads off (`SupportsTSOImm9 = false`) for Arm erratum 3877900 (\"LDAPUR instructions execute with full Load-Acquire ordering\", a performance issue) when any core is an Arm Ltd V2, V3, V3AE, X3, X4, X925, C1-Ultra or C1-Premium; Qualcomm Oryon is not on the list.",
     "[doc]", f"src: {T}, HostFeatures.cpp lines 444-452 (part numbers) and 484-509 (the erratum comment, the loop over every core's MIDR). Twin outside this list: ED20")
fold("VZD9",
     "An x86 access that crosses a 16-byte boundary faults under FEX's acquire/release or exclusive instructions; FEX's comment in `DoCAS()` says Armv8.4's FEAT_LSE2 solves every atomic issue except an access across a cache line, and `856fb1e63` (19 Apr 2026, \"Snapdragon X2 Elite fixes\") notes a 16-byte fault granularity on that chip.",
     "[doc] (FEX's code); [other] (Snapdragon X2 Elite)", f"report: expert/fex/06, section 5; the comment read at {T}, FEXCore/Source/Utils/ArchHelpers/Arm64.cpp lines 358 and 1306; git log 856fb1e63 (2026-04-19, 'Snapdragon X2 Elite fixes'). The X2 Elite granularity is another chip's, labelled so")
fold("VZD10",
     "FEX's `HandleUnalignedAccess()` (`FEXCore/Source/Utils/ArchHelpers/Arm64.cpp`, main `efe2bb7`) emulates unaligned CASPAL, CASAL, LSE atomic memory ops and exclusive pairs as C++ compare-and-swap loops (an access across 16 bytes becomes two, which can tear unless `StrictInProcessSplitLocks`), and back-patches unaligned `ldar`/`ldapr`/`ldapur`/`stlr`/`stlur` into a plain access with `dmb ishld` after a load or `dmb ish` before a store; an unknown form logs \"Unhandled JIT SIGBUS\".",
     "[doc]", f"report: expert/fex/06, section 5; the 'Unhandled JIT SIGBUS' messages read at {T}, Arm64.cpp lines 1425-1971; StrictInProcessSplitLocks' description ('required to ensure a split-lock doesn't tear inside the process') in Config.json.in")
fold("VZD11",
     "FEX patches per instruction, not per access (main `efe2bb7`): after one unaligned access every later run of that translated instruction is a plain access plus a barrier (ordered, no longer single-copy atomic); with `HalfBarrierTSOEnabled` off it is patched to a plain access with no barrier (`UnalignedHandlerType::NonAtomic`), and the option's text warns: \"Can be dangerous due to aligned loadstores through the same code now become non-atomic.\"",
     "[doc]", f"src: {T}, Arm64.cpp lines 2114-2172 (NonAtomic skips the barrier); Config.json.in HalfBarrierTSOEnabled (quote given in full)")
fold("VZD12",
     "Under Wine, FEX's ARM64EC and WoW64 modules (main `efe2bb7`) call the same `HandleUnalignedAccess()` on `EXCEPTION_DATATYPE_MISALIGNMENT` (each one's `Module.cpp` under `Source/Windows/`); for native ARM64EC code (`IsJIT` false) it can only emulate, never patch. `14580c467` (14 Apr 2026, in FEX-2611) added atomic memory ops to that path. Kernel back-patching (`PR_ARM64_SET_UNALIGN_ATOMIC`, `0x46455849`) needs a kernel with FEX's downstream patches.",
     "[doc]", f"src: {T}, ARM64EC/Module.cpp lines 377-381 and 936-937, WOW64/Module.cpp line 959; FEXUnixLib.cpp lines 38-39 and 66-68; git log 14580c467 (2026-04-14, 'ArchHelpers: Allow atomic memory operations in non-JIT handler'), in FEX-2611. 'After a game used unaligned critical sections' left out (not in the subject); the downstream-kernel point is the report's")
fold("VZD13",
     "With LSE, FEX maps LOCK CMPXCHG to `casal`, CMPXCHG16B to `caspal`, LOCK XADD/ADD/AND/OR/XOR to `ldaddal`/`ldclral`/`ldsetal`/`ldeoral`, XCHG with memory to `swpal` and LOCK NEG to a `casal` loop, with no separate `dmb` around them; without LSE it uses exclusive loops and warns \"Host CPU doesn't support atomics. Expect bad performance\".",
     "[doc]", f"report: expert/fex/06, section 6; the warning read at {T}, Source/Common/HostFeatures.cpp line 601 (quoted in full)")
fold("VZD14",
     "FEX option `SMCChecks` defaults to `mtrack` (`CONFIG_SMC_MTRACK`, `Config.json.in`, FEX main `efe2bb7`): pages holding translated code are made read-only, and a write faults and invalidates that page; `full` checks each instruction's bytes before it runs (\"Validate code before every run (slow)\"); `none` does no checks.",
     "[doc]", f"src: {T}, Config.json.in SMCChecks (Hacks, default CONFIG_SMC_MTRACK, TextDefault mtrack, the three descriptions). The staged 'not even on mmap, munmap or mprotect' and 'CRC32' are the report's and left out. Twin outside this list: WCD31 (mtrack default)")
fold("VZD15",
     "FEX's invalidation of written code (`ThreadManager::InvalidateGuestCodeRange()`) takes `ThreadCreationMutex` then `CodeInvalidationMutex` exclusively, erases the range in every code buffer's map and unlinks its blocks, and clears each thread's L1 range and call-return stack; it does not interrupt other threads, which run the old translation until they leave the block. Compilation holds `CodeInvalidationMutex` shared.",
     "[doc]", f"report: expert/fex/06, section 7; the shared lock in compilation read at {T}, Core.cpp lines 876 and 1039 (shared_lock of CodeInvalidationMutex) and the unique-lock assertions at 1057-1151")
fold("VZD16",
     "Under FEX's `mtrack`, code that writes and runs on one page in a loop costs one fault and one invalidation per iteration, visible as `AccumulatedSMCCount` climbing and as stutter; a write to the running block runs the writing instruction again as a one-instruction block.",
     "[doc]", "report only: expert/fex/06, section 7; AccumulatedSMCCount read in SHMStats.h line 65 at efe2bb7")
hold("VZD17", SCOPE + " (fault exactness at x86-instruction granularity; the gap it names needs 256-bit SVE, off under Wine)")
hold("VZD18", SCOPE + " (deferred signals in FEX's Linux mode; report only)")
hold("VZD19", SCOPE + " (signal 63 reserved in FEX's Linux mode; SA_RESETHAND support)")
fold("VZD20",
     "Each guest thread under FEX gets its own JIT, L1 lookup cache and call-return stack (mapped with a guard page on each side as `FEXMem_CallRetStacks`, huge pages off); the code buffer and the L2 lookup are per process. FEX's lock order: `ThreadCreationMutex`, then `CodeInvalidationMutex`, then `CodeBufferListLock`.",
     "[doc]", f"report: expert/fex/06, section 9; the call-return stack read at {T}, Source/Windows/Common/CallRetStack.h lines 23-33 (guard pages, the name, THPControl::Disable). The back-patch spin lock in a SIGBUS handler left out (not read)")
hold("VZD21", SCOPE + " (the address-space split of FEX's Linux mode for 32-bit guests; report only)")
hold("VZD22", SCOPE + " (the 32-bit guest allocator of FEX's Linux mode)")
hold("VZD23", SCOPE + " (an invariant of FEX's back-patching for FEX's own code)")
fold("VZD24",
     "FEX's own warning for `TSOEnabled` off (`Config.json.in`, FEX main `efe2bb7`): \"Highly likely to break any multithreaded application if disabled.\" The report's advice: try the narrower options first, and treat a game that runs with TSO off as luck, not proof.",
     "[doc]", f"src: {T}, Config.json.in TSOEnabled (quote given in full); the advice is the report's (expert/fex/06, 'Pitfalls'). D13.57 holds the same quote; this line adds the advice")
fold("VZD25",
     "\"Unhandled JIT SIGBUS\" in a FEX log means `HandleUnalignedAccess()` met an instruction form it does not know, a FEX gap (as fixed for the zero register in `538a9624e`, 20 Jun 2026, in FEX-2611), not a game bug; FEX's split-lock emulation may tear unless `StrictInProcessSplitLocks` is on.",
     "[doc]", f"src: {T}, Arm64.cpp (the 'Unhandled JIT SIGBUS' messages); git log 538a9624e (2026-06-20, 'ArchHelpers/Arm64: Fixes zero register usage'), in FEX-2611; Config.json.in StrictInProcessSplitLocks")
fold("VZD26",
     "With FEX's `ProfileStats` on, `AccumulatedSIGBUSCount` counts unaligned-access faults and `AccumulatedSMCCount` code invalidations; `FEXGetConfig` reports TSO emulation facts (`bb4e81aa1`, 2024) and split-lock settings (`886d40ccf`, 2024). The report's test: if turning on `VectorTSOEnabled` and `MemcpySetTSOEnabled` makes a fault go away, the game shares data through SSE or REP MOVS.",
     "[doc] (the counters, the commits); [inferred] (the test)", f"src: {T}, SHMStats.h lines 64-65; git log bb4e81aa1 (2024-06-15) and 886d40ccf (2024-08-18), subjects as written")

L.append({"staged": "VZL1", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VZD2, VZD3, VZD11, D17.21",
                    "therefore": "In memory ordering, GameNative's Intermediate preset is FEX's own default set (TSO and half-barrier on, vector and memcpy off), so a GTA V container on Intermediate orders memory as FEX's developers ship it; Stability and Compatibility add vector and memcpy TSO (a barrier on every SSE and AVX access and element-wise REP MOVS), and Performance drops ordering and, with `HalfBarrierTSOEnabled` off, leaves every patched unaligned access unordered. C13.8's choice is the one with FEX's own defaults behind it [inferred]."},
          "checked": "follows from VZD2, VZD3, VZD11 and D17.21; narrowed to memory ordering, since Intermediate is not FEX's default in x87 (GameNative 1.4.1's FEXCorePresetManager.java at 14c5905 sets FEX_X87REDUCEDPRECISION=1 there, FEX's default is false: staged TUD12). C13.8 moved from From into the text"})
L.append({"staged": "VZL2", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VZD3, VZD7, S13.6, D8.18",
                    "therefore": "Patch 0009 gives the launcher and its service all four TSO settings; under FEX that means a barrier around each vector access and element-wise REP MOVS/STOS in those two programs only, affordable because they are not the game, which keeps Intermediate (S13.6) [inferred]."},
          "checked": "follows from VZD3, VZD7 and S13.6, D8.18"})
L.append({"staged": "VZL3", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VZD14, D8.17",
                    "therefore": "The Denuvo preset's `FEX_SMCCHECKS=full` (D8.17) checks every translated instruction's bytes before it runs, FEX's slowest code-change mode; it should never be the mode for GTA V play unless a protected program fails under `mtrack` [inferred]."},
          "checked": "follows from VZD14 and D8.17"})
L.append({"staged": "VZL4", "action": "fold", "link": 13, "kind": "L",
          "cells": {"from": "VZD7, VZD8, D13.23, D13.25, L13.13",
                    "therefore": "On the phone FEX should use `ldapur`/`stlur` with folded offsets for TSO, since Oryon is not on FEX's LDAPUR erratum list and the Snapdragon 8 Elite entries list LRCPC2 (D13.23; the phone's own flags are unread); the cost per TSO access on Oryon-1 is unmeasured, and D13.25's low cost is the X2 Elite's [inferred]."},
          "marks": [{"id": "L13.13", "how": "refined", "note": "which TSO instructions FEX picks on Oryon, and that no erratum switches LRCPC2 off there"}],
          "checked": "follows from VZD7, VZD8 (read at the source) and D13.23, D13.25, L13.13"})
O.append({"staged": "VZO1", "action": "fold", "link": 13, "kind": "O",
          "cells": {"the missing data": "How often GTA V and its launcher hit FEX's unaligned-access fault and code invalidation on the phone",
                    "how to get it": "A session with `FEX_PROFILESTATS=1` in the container, if GameNative can read FEX's statistics (VYO2), reading `AccumulatedSIGBUSCount` and `AccumulatedSMCCount` a minute",
                    "needs": "phone; a way to read FEX's statistics (VYO2)",
                    "we expect": "Not readable in GameNative as it is (VYO2); if it were, the protected launcher would show many code invalidations and the game few [inferred].",
                    "it decides": "VZD10, VZD16"},
          "checked": "the question as staged; we expect from VYD3 and VYO2's search"})

E.append({"edit": "C13.5", "column": "from", "old": "L13.17", "new": "VXL1",
          "why": "L13.17 is replaced by VXL1 (FEX's Wine build hides RDTSCP and RDPID; no slow path); the conclusion still holds, as neither line gives a reason to change FEX"})

with open(OUT, "w", encoding="utf-8") as f:
    for d in D + L + O + E:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")

# a guard against tokens the fold tool reads as staged IDs
ids = {d.get("staged") for d in D + L + O}
bad = []
for d in D + L + O:
    if d.get("action") != "fold":
        continue
    for v in d["cells"].values():
        for t in re.findall(r"\b[A-Z]{1,3}[A-Z]\d+\b", v):
            if t not in ids:
                bad.append((d["staged"], t))
print("decisions:", len(D + L + O), "edits:", len(E))
print("tokens read as staged IDs:", bad)

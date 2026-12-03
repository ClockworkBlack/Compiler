# FEX: the front end (decoder) and the opcode dispatcher

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand and diagnose how FEX turns x86 bytes into IR; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** a game hits "Invalid or Unknown instruction", "Missing LOCK HANDLER" or an unexpected SIGILL; you need to know why a block ended where it did, how far multiblock follows branches, how a memory access chose TSO ordering, or how a call, return, syscall, CPUID or RDTSC is translated.
> **Read first:** [01](01-tree-build-config.md) for the options named here. Then [03](03-ir-and-passes.md) for what happens to the IR, [05](05-flags-x87-and-vectors.md) for flags, x87 and vectors in depth, [06](06-memory-model-tso-smc-signals.md) for the memory model and SMC.
> **Covers:** `FEXCore/Source/Interface/Core/Frontend.cpp`, `FEXCore/Source/Interface/Core/Frontend.h`, `FEXCore/Source/Interface/Core/X86Tables/`, `FEXCore/Source/Interface/Core/OpcodeDispatcher.cpp`, `FEXCore/Source/Interface/Core/OpcodeDispatcher.h`, `FEXCore/Source/Interface/Core/OpcodeDispatcher/`, `FEXCore/Source/Interface/Core/Addressing.cpp`, and the translation loop `ContextImpl::GenerateIR()` in `FEXCore/Source/Interface/Core/Core.cpp`.

## 1. The model in one screen

Compiling one guest entry point goes through three steps. Every step is in `ContextImpl::GenerateIR()` (`FEXCore/Source/Interface/Core/Core.cpp`):

1. **Decode.** `Frontend::Decoder::DecodeLoop()` (`FEXCore/Source/Interface/Core/Frontend.cpp`) reads guest bytes from the entry RIP and fills a flat buffer of `DecodedInst` records. It groups them into `DecodedBlocks`, and the whole result is a `DecodedBlockInformation`. With `Multiblock` on (default `true`), the decoder follows conditional and direct branches, so one compile unit, a "multiblock", can hold many guest basic blocks. Its limits are an instruction budget (`MaxInst`, default 5000), a 4-page forward-branch window and the entry address as a lower bound.
2. **Dispatch.** For each decoded instruction, the loop calls the handler pointer stored in the instruction's table entry (`X86InstInfo::OpcodeDispatcher`). Every handler is a member of `IR::OpDispatchBuilder`, which is also the `IREmitter`, so handlers write IR directly.
   - Guest registers are cached in a 64-slot register cache inside the builder.
   - Flags are kept lazily: NZCV in host flag form with CF inverted, PF and AF as raw values, DF as 1 or -1.
   - The cache is written back to the guest context at every block boundary and before every exit.
3. **Hand-off.** `OpDispatchBuilder::Finalize()` closes the function. Then `PassManager->Run()` runs, which is also where any IR dump is written (see [03](03-ir-and-passes.md) and section 4.1, step 7), then the back end compiles it (see [04](04-arm64-jit-backend.md)).

The design goal is compile speed. Almost all x86 semantics are settled in the dispatcher, so the IR can stay small and the pass pipeline short [inferred from the size of `FEXCore/Source/Interface/Core/OpcodeDispatcher/` against `FEXCore/Source/Interface/IR/Passes/`].

On the phone (ARM64EC under Wine, Oryon cores, no SVE), the VEX table is always `VEXTableOps_AVX128`. That holds because `Decoder::Decoder()` picks `VEXTableOps` only when `SupportsAVX()` and `SupportsSVE256()` are both true, and File 1 records that SVE is forced off on Windows. So every AVX instruction goes through `FEXCore/Source/Interface/Core/OpcodeDispatcher/AVX_128.cpp`.

## 2. Map

| Path | Size at the pin | What it holds |
|---|---|---|
| `FEXCore/Source/Interface/Core/Frontend.cpp` | 1,836 lines | `Decoder`: prefix, ModRM, SIB and VEX decoding (`DecodeInstructionImpl()`, `NormalOp()`), multiblock discovery (`DecodeLoop()`, `BranchTargetInMultiblockRange()`, `AddBranchTarget()`), byte fetch with executable-range checks (`ReadByte()`, `PeekByte()`, `CheckRangeExecutable()`), disk-cache relocations and data masks |
| `FEXCore/Source/Interface/Core/Frontend.h` | 230 | `DecodedBlockStatus`, `DecodedBlocks`, `DecodedBlockInformation`, decoder state |
| `FEXCore/Source/Interface/Core/X86Tables/X86Tables.h` | | `DecodeFlags`, `InstFlags`, `InstType`, `DecodedOperand`, `DecodedInst`, `X86InstInfo`, table sizes |
| `FEXCore/Source/Interface/Core/X86Tables/*.cpp` | 10 files | The `consteval` tables: `BaseTables.cpp`, `SecondaryTables.cpp`, `SecondaryGroupTables.cpp`, `SecondaryModRMTables.cpp`, `PrimaryGroupTables.cpp`, `H0F38Tables.cpp`, `H0F3ATables.cpp`, `DDDTables.cpp` (3DNow), `X87Tables.cpp`, `VEXTables.cpp` |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher/*Tables.h` | 9 files | The `DispatchTableEntry` arrays that bind handlers to opcodes (`OpDispatch_BaseOpTable`, `OpDispatch_TwoByteOpTable`, `OpDispatch_VEXTable` and the rest) |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher.h` | 2,963 | `OpDispatchBuilder`: the register cache, flag state, operand helpers, TSO choice, block and exit helpers |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher.cpp` | 5,355 | Integer, control-flow, string, system and special-instruction handlers; `DecodeAddress()`; `GetSegment()` |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher/Flags.cpp` | 556 | Flag calculation and the deferred-flag helpers (`CalculateDeferredFlags()`, `LoadPFRaw()`, `LoadAF()`, `IncrementByCarry()`) |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher/Vector.cpp` | 6,363 | SSE to SSE4.2 and MMX |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher/AVX_128.cpp` | 2,490 | AVX, AVX2, FMA, F16C, VNNI on 128-bit host vectors |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher/X87.cpp`, `X87F64.cpp` | 1,018, 451 | x87 in 80-bit (soft-float) and reduced 64-bit precision |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher/Crypto.cpp` | 536 | AES, SHA, CRC32, PCLMUL |
| `FEXCore/Source/Interface/Core/Addressing.cpp`, `Addressing.h` | | `AddressMode`, `LoadEffectiveAddress()`, `SelectAddressMode()` |
| `FEXCore/Source/Interface/Core/Core.cpp` | | `ContextImpl::GenerateIR()`: the decode, dispatch and pass loop |
| `FEXCore/docs/Frontend.md`, `FEXCore/docs/OpDispatcher.md` | 43, 47 | Early overviews. `OpDispatcher.md` still says IR ops are "in the dozens" and mentions an LLVM JIT; both are stale at the pin [src] |

## 3. Decoding

### 3.1 The tables

The tables are plain arrays of `X86InstInfo`, built at compile time. The fields of `X86InstInfo` are `Name`, `Type`, `Flags`, `MoreBytes` and the union `OpcodeDispatcher`. The union holds either `OpDispatch`, a handler pointer, or `Indirect`, a two-entry array chosen by bitness.

Each table file builds its array in a `consteval` lambda from a list of `{opcode, count, X86InstInfo}` rows:
- `GenerateTable()` copies the rows and reports a duplicate with `LOGMAN_MSG_A_FMT`.
- `GenerateTableWithCopy()` resolves `TYPE_COPY_OTHER` rows.
- `GenerateX87Table()` replicates an entry across the ModRM space.
- `IR::InstallToTable()` (`FEXCore/Source/Interface/Core/OpcodeDispatcher.h`) then writes the handler pointers from the matching binding array (`OpDispatch_BaseOpTable`, `OpDispatch_TwoByteOpTable` and so on) into the table.

A few rows carry their handler inline. Examples are `Secondary_ArchSelect_LUT` in `FEXCore/Source/Interface/Core/X86Tables/SecondaryTables.cpp` and the INTO row in `BaseTables.cpp`.

The second-stage binding, in `FEXCore/Source/Interface/Core/OpcodeDispatcher/BaseTables.h`, looks like this:

```cpp src=FEXCore/Source/Interface/Core/OpcodeDispatcher/BaseTables.h
constexpr inline DispatchTableEntry OpDispatch_BaseOpTable[] = {
```

Each row is `{Op, Count, Ptr}`. `Ptr` is usually `&OpDispatchBuilder::Bind<&OpDispatchBuilder::ALUOp, ...>`, which bakes template arguments into a handler. For example, the ALU rows pass both the plain IR op and the atomic one (`OP_ADD` and `OP_ATOMICFETCHADD`), so a single `ALUOp` serves the locked and unlocked forms. With assertions on, `InstallToTable()` dies with "Duplicate Entry" if two binding rows hit one slot. Without assertions, the later row silently wins [src].

Table sizes (`FEXCore/Source/Interface/Core/X86Tables/X86Tables.h`):

| Table | Entries | Index |
|---|---|---|
| `BaseOps`, `SecondBaseOps`, `RepModOps`, `RepNEModOps`, `OpSizeModOps` | 256 | the opcode byte |
| Primary and secondary group tables | 512 | group, prefix and ModRM.reg |
| `X87F80Ops` / `X87F64Ops` | 1<<11 | the escape byte and ModRM |
| `H0F38TableOps`, `H0F3ATableOps` | 1<<11 | prefix bits shifted left by 8, or'd with the byte |
| `VEXTableOps` / `VEXTableOps_AVX128` | 1<<13 | map, pp and opcode |
| `VEXTableGroupOps` / `VEXTableGroupOps_AVX128` | 1<<7 | group, pp and ModRM.reg |

`InstType` (`X86Tables.h`) separates real instructions (`TYPE_INST`; `TYPE_X87` is an alias) from prefixes, escapes and groups (`TYPE_GROUP_1` and onwards, "Must be in order"). It also has `TYPE_INVALID`, `TYPE_UNIMPLEMENTED`, `TYPE_COPY_OTHER`, `TYPE_ARCH_DISPATCHER` and `TYPE_UNDEC`. `TYPE_UNDEC` is an alias of `TYPE_INVALID`: the FMA4 rows in `VEXTables.cpp` use it, so FMA4 decodes as invalid.

`InstFlags` is 64-bit. The bits that steer the decoder and multiblock are:
- `FLAGS_BLOCK_END`, `FLAGS_SETS_RIP` and `FLAGS_CALL`;
- `FLAGS_MODRM`;
- `FLAGS_SUPPORTS_LOCK`, added by `1b5866454`;
- `FLAGS_NO_OVERLAY`, `FLAGS_NO_OVERLAY66` and `FLAGS_NO_PREFIX_ORDER`;
- the VEX and REX.W constraints (`FLAGS_VEX_L_0`, `FLAGS_VEX_L_1`, `FLAGS_VEX_L_IGNORE`, `FLAGS_VEX_DST`, `FLAGS_REX_W_0`, `FLAGS_REX_W_1` and others);
- the size fields used with `GenFlagsSameSize()`, including `SIZE_64BITDEF` (64-bit by default in long mode, as for PUSH).

### 3.2 One instruction: `DecodeInstructionImpl()`

`Decoder::DecodeInstructionImpl()` in `FEXCore/Source/Interface/Core/Frontend.cpp` loops over prefix bytes, then dispatches on the table type.

- **Legacy prefixes.**
  - LOCK, REP and REPNE set `FLAG_LOCK`, `FLAG_REP_PREFIX` and `FLAG_REPNE_PREFIX` in `DecodedInst::Flags`.
  - In 64-bit mode the ES, CS, SS and DS overrides are dropped; FS and GS always apply.
  - 66 pushes `FLAG_OPERAND_SIZE_LAST` onto a two-entry stack kept in the flags word, and REX.W pushes `FLAG_WIDENING_SIZE_LAST` (`PushOpAddr()`). The order of 66 and REX.W can therefore be recovered later. 67 only sets `FLAG_ADDRESS_SIZE`; it pushes nothing.
- **REX.** REX counts only when it is the byte directly before the opcode. `DecodeREXIfValid()` checks the recorded `REXIndex` against the expected offset, so a REX followed by another prefix is ignored, as on hardware.
- **Escapes.**
  - 0F 0F is 3DNow. ModRM and the displacement are read first; the trailing opcode byte then indexes `DDDNowOps`.
  - 0F 38 indexes `H0F38TableOps` by the 66, F2 and F3 bits and the byte. `FLAGS_NO_OVERLAY66` rows ignore a 66.
  - 0F 3A indexes `H0F3ATableOps` by the 66 and REX.W bits.
  - Any other 0F xx picks one of `SecondBaseOps`, `RepModOps`, `RepNEModOps` or `OpSizeModOps` from the last mandatory-prefix byte seen (`LastEscapePrefix`). An entry marked `FLAGS_NO_OVERLAY` always comes from `SecondBaseOps`. `FLAGS_NO_PREFIX_ORDER` makes the choice independent of prefix order. That flag was added by `68f4c5fbc` after 0F Bx ops picked the wrong instruction depending on prefix order.
- **Bitness.** A `TYPE_ARCH_DISPATCHER` row makes `NormalOp()` recurse into `Indirect[Is64BitMode ? 1 : 0]`. That is how SYSCALL is a `NOPOp` in 32-bit mode and `SyscallOp` (with `IsSyscallInst` true) in 64-bit mode (`Secondary_ArchSelect_LUT`).
- **Operands.** `NormalOp()` turns ModRM, SIB, displacement and immediates into `DecodedOperand`. Its kinds are `GPR`, `GPRDirect`, `GPRIndirect`, `RIPRelative`, `Literal` and `SIB`, plus relocation and patchable variants used by the disk cache.
- **Rejections in `NormalOp()`:**
  - `TYPE_UNKNOWN` and `TYPE_INVALID` give `INVALID_INST`.
  - `TYPE_UNIMPLEMENTED` gives `UNIMPLEMENTED_INST`.
  - LOCK on an instruction without `FLAGS_SUPPORTS_LOCK` gives `UNIMPLEMENTED_INST` (from `8bfae631b`).
  - A REX.W, VEX.W or VEX.L that the row forbids gives `INVALID_INST`.

`Decoder::DecodeInstruction()` wraps the above.
- **Errors.** On any error it clears `TableInfo` to `nullptr`. A fetch fault outranks a decode error (`151b4d4c2`): a byte that cannot be read gives `PARTIAL_DECODE_INST`, or `NOEXEC_INST` if it is the first byte. Partial-fault decoding came with `b65c96b75`.
- **Mono hack.** With Mono hacks active (`AreMonoHacksActive()`, which needs `MonoHacks` on, the default, and a detected Mono runtime), a MOV 8B or 89 whose displacement is 0x80, 0x84, 0xC0 or 0xC4 is marked `FLAG_FORCE_TSO`. Those are the offsets of the Unity ring buffer, from `fcba49768`.

What a `DecodedInst` carries: `PC`, `Dest`, `Src[3]`, `TableInfo`, `Flags` (`DecodeFlags`), `OP`, `OPRaw`, `ModRM`, `SIB`, `InstSize` and `REXIndex`. `OP` is the table index, not the raw byte sequence. For a 0F xx instruction it is the second byte, which is why `BranchTargetInMultiblockRange()` can match 0F 80–8F Jcc on the values 0x80 to 0x8F.

Fetching (`ReadByte()`, `PeekByte()`, `ReadData()`):
- Every byte goes through `CheckRangeExecutable()`. It asks the frontend's syscall handler for the executable range (`QueryGuestExecutableRange()`) and caches the range and whether it is writable (`ExecutableRangeWritable`). It also checks the Dr7 instruction breakpoints; their decode statuses are `BREAKPOINT_0` to `BREAKPOINT_3`, from `c2181679c`.
- An unreadable byte reads as 0 and sets `HitNonExecutableRange`.
- When the code cache is being generated, `ReadData()` turns a displacement covered by a relocation into an entry-relative operand. A relocation of the wrong kind sets `HitBadRelocation`, and the decode collapses to that one block.

### 3.3 Blocks and multiblocks: `DecodeLoop()`

`Decoder::SetupDecodeInstructionsAtEntry()` resets the per-compile state:
- `Is64BitMode` is read from the CS descriptor's L bit, and an assertion checks that it never changes at run time.
- `BlocksToDecode` is set to the entry alone, and the code-page set is reset.
- Only when generating a cache (or validating one), the section bounds and relocations are loaded from `LookupExecutableFileSection()`. Otherwise `SectionMaxAddress` is all ones, so the upper bound of the window is only the 4-page limit.

`Decoder::DecodeLoop()` then works as follows.

1. It takes the lowest address from `BlocksToDecode` (a sorted set). It inserts a `DecodedBlocks` entry in address order, so a later backward branch can find and split it. `NextBlockStartAddress` is set to the next pending or existing block.
2. It decodes instructions one by one into the shared buffer. The block stops:
   - when an instruction would run past `NextBlockStartAddress` (an overlapping instruction is not added);
   - when `InstCanContinue()` is false: the instruction has `FLAGS_BLOCK_END` or `FLAGS_SETS_RIP`, except a CALL (E8) to the very next instruction, the position-independent "call next; pop" idiom, or the next instruction starts another block;
   - outside the entry block only, when the next two bytes are zero and in the same page. That is "add [rax], al" garbage, from `643750817`;
   - on any decode error.
3. On a decode error outside the entry block, the whole block is dropped and its counters rolled back. The comment says this is for compile time: such a block is expected never to run. `96d955e7b` fixed this rollback to restore `DecodedMaxAddress` too, which removed a nondeterminism. In the entry block the error stays, and the dispatcher raises it (section 4.6).
4. After a branch, `BranchTargetInMultiblockRange()` adds targets:
   - A **call** adds its return address both as a target and as an entry point. It skips this for writable code under Mono hacks, to avoid one recompile per backpatched call.
   - A **Jcc** (70–7F, 0F 80–8F) adds the fall-through and, if it is in range, the target.
   - A **JMP** (E9, EB) adds the target only.
   - **RET** and indirect branches add nothing.
   - In 32-bit mode the target wraps to 32 bits.
5. A target outside the window goes to `ExternalBranches`, if the caller asked for that set.
6. `AddBranchTarget()` splits an existing block when a target lands on one of its instruction boundaries. A target in the middle of an instruction is not added.
7. The function stops when `FinalInstruction` is set: `DecodedSize >= MaxInst`, `DecodedSize >= DefaultDecodedBufferSize` (0x10000), or `TotalInstructions >= MaxInst`.

The window test:

```cpp src=FEXCore/Source/Interface/Core/Frontend.cpp
  constexpr uint64_t MAX_FORWARD_BRANCH_DIST = FEXCore::Utils::FEX_PAGE_SIZE * 4;
  bool ValidMultiblockMember = TargetRIP >= EntryPoint && TargetRIP < std::min(InstEnd + MAX_FORWARD_BRANCH_DIST, SectionMaxAddress);

#ifdef ARCHITECTURE_arm64ec
  ValidMultiblockMember = ValidMultiblockMember && !RtlIsEcCode(TargetRIP);
#endif
```

What this means:
- **Backward branches.** A branch to before the entry point is never followed, so a loop is inside one multiblock only if compilation started at or before the loop head.
- **Forward branches.** The distance limit is measured from the branch, not from the entry. `c8cecd9f4` set it; the comment says it keeps the cost model close to the guest layout in fragmented or obfuscated code.
- **ARM64EC.** Under ARM64EC a target that `RtlIsEcCode()` reports as native ARM64 code is never pulled in (`fe6dbbfa6`).

Other decoder duties:
- **Mono tail-call sites.** `IsBranchMonoTailcall()` recognises them and sets `ForceFullSMCDetection` on that one block, because their backpatching cannot be caught with signal-based SMC detection [src comment].
- **vsyscall.** `AdjustAddrForSpecialRegion()` serves the vsyscall page at 0xFFFFFFFFFF600000 for 64-bit Linux guests.
- **Paused decoding.** The second argument of `DecodeLoop()` (`GuestSizePause`) lets the disk cache stop decoding after a byte budget and resume later. The caller is `FEXCore/Source/Interface/Core/DiskCache.cpp`, for anonymous-memory caching; this came with `3157685f0`.
- **Data masks.** `DetectDataMasks()` and `PruneInlinedBranchDataMasks()` record which instruction bytes are data for the disk cache's validation ([07](07-code-cache-and-performance.md)).

## 4. The opcode dispatcher

### 4.1 The translation loop

`ContextImpl::GenerateIR()` (`FEXCore/Source/Interface/Core/Core.cpp`) works in this order.

1. **Set-up.**
   - `ResetWorkingList()` runs first.
   - A custom IR handler registered for this RIP replaces decoding entirely (`CustomIRHandlers`).
   - Otherwise `DecodeLoop()` runs, then `BeginFunction()` emits the IR header and creates one IR block per decoded block (`CreateJumpBlocks()`).
2. **Per block.** Each decoded block starts with `StartNewBlock()` (section 4.2). An empty block gets only an `ExitFunction` to its own entry.
3. **Per instruction:**
   1. `FlushRegisterCache(true)` writes out the cached static-register values. The comment says this flush is "not required for correctness": it is a heuristic, because the register allocator "generates bad code in common cases with tied registers otherwise". It also makes exception state more predictable. It dates from `42b5b1f64` (3 Jul 2024); the register cache itself came with `46676ca37`, was reverted by `0d06e3e47` and returned in pieces from `72d41d70b` on (all mid-2024) [log].
   2. A `_GuestOpcode` marker is emitted when extended debug information is wanted or `CanHaveSideEffects()` says the instruction can fault or exit.
   3. With `SMCChecks` set to full, or `ForceFullSMCDetection` on the block, an inline check follows: the CRC32 of the instruction bytes is compared by `_ValidateCode`, and a side block calls `_ThreadRemoveCodeEntry` and exits if the bytes changed. The default is `CONFIG_SMC_MTRACK` (see [06](06-memory-model-tso-smc-signals.md)).
   4. The TSO override is chosen (section 4.4).
   5. The handler runs through `std::invoke(Fn, OpDispatcher, DecodedInfo)`.
   6. Two checks follow:
      - `HadDecodeFailure()` is a dispatch error. A handler sets `DecodeFailure` for forms it does not implement, such as MOVS or STOS with an address-size override.
      - If `HasHandledLock()` differs from the instruction's LOCK prefix, the log says "Missing LOCK HANDLER", and that is also a dispatch error.
4. **Errors.**
   - A dispatch error on the first instruction of the function returns `std::nullopt`, so nothing is compiled.
   - A dispatch error later in the function ends the block with an `ExitFunction` to the failing instruction.
5. **Invalid instructions** (no `TableInfo` or no handler). The exception is raised only when the instruction is the first in its block. The handler is chosen by block status: `BreakpointOp()`, `InvalidOp()` (also for `BAD_RELOCATION`), `UnimplementedOp()` or `NoExecOrPartialOp()`. Otherwise the block just ends before it. The reason, from the comment: earlier instructions in the block might be self-modifying code that patches the invalid bytes into valid ones.
6. **Ending an instruction.** `FinishOp()` closes the instruction. If it was the last in its block and did not set RIP (`BlockSetRIP`), it adds a `Jump` to the next IR block or an `ExitFunction`.
7. **Finishing.** `Finalize()` emits an `ExitFunction` for any jump target that was created but never filled. `GenerateIR()` would dump the IR before and after `PassManager->Run()` when `ShouldDumpIR()` is true, but nothing at the pin sets it, so dumps come only from the pass manager ([03](03-ir-and-passes.md#65-validation-and-dumping)).

### 4.2 The register cache and block boundaries

`OpDispatchBuilder` keeps a cache of guest state in `RegCache` (`FEXCore/Source/Interface/Core/OpcodeDispatcher.h`). Its fields:
- `Cached`, `Written` and `Partial` are 64-bit masks;
- `Value` holds 64 SSA values;
- `LastDef`, `PrevDef` and their index arrays serve peephole helpers such as `LastDefFollowCopy()`.

The slot layout:

| Slots | What |
|---|---|
| 0–15 | GPRs |
| 16 (`PFIndex`), 17 (`AFIndex`) | PF and AF raw values, also `Core::CPUState::PF_AS_GREG` and `AF_AS_GREG` in `FEXCore/include/FEXCore/Core/CoreState.h` |
| 20–27 (`MM0Index`–`MM7Index`) | MMX, valid only in MMX state |
| 31 (`DFIndex`) | DF |
| 32–47 (`FPR0Index`–`FPR15Index`) | XMM, the low 128 bits |
| 48–63 (`AVXHigh0Index`–`AVXHigh15Index`) | YMM upper halves |

`FlushRegisterCache()` takes two arguments, `SRAOnly` and `MMXOnly`. It runs in this order:
1. Unless `SRAOnly`: it calls `RectifyCarryInvert(CFInvertedABI)` and clears `LastDef` and `PrevDef`. So the per-instruction flush (`FlushRegisterCache(true)`, section 4.1) does not rectify the carry.
2. Unless `MMXOnly`: it calls `CalculateDeferredFlags()`.
3. It stores every written slot (with `SRAOnly`, only slots 0–17 and the XMM slots 32–47; with `MMXOnly`, only the MMX slots), walking backwards: GPRs and FPRs to their fixed static registers, PF and AF with `_StorePF` and `_StoreAF`, DF to its context byte, MMX and the AVX high halves to their context offsets (`CacheIndexToContextOffset()`). Neighbouring slots can be combined with `_StoreContextPair`.

The flush runs before every `Jump`, `CondJump`, `ExitFunction`, `Break` and `Thunk` helper in `OpcodeDispatcher.h`. The IR therefore never carries a guest value across a block boundary in SSA form. Everything that crosses a boundary goes through the statically allocated registers or the context ([03](03-ir-and-passes.md)).

`StartNewBlock()` resets the per-block state:
- `CachedNZCV` is cleared and `CFInverted` is set to `CFInvertedABI`;
- the cache is flushed;
- `MMXState` is set to `MMXState_X87`, so every block starts assuming x87 state, which lets blocks be compiled independently;
- the segment read-check mask `SegmentsNeedReadCheck` is reset.

### 4.3 Operands, sizes and addressing

The operand helpers:
- `LoadSourceGPR()`, `LoadSource_WithOpSize()` and `StoreResultGPR()`/`StoreResult_WithOpSize()` hide the operand kind.
- Register operands go through the cache. A partial GPR read is a `Bfe` in `LoadGPRRegister()`; a partial write is a `Bfi` in `StoreGPRRegister()`. A 32-bit write zero-extends to 64 bits, as on x86.
- An MMX operand first switches state (`ChgStateX87_MMX()`).
- Memory operands go through `DecodeAddress()` and then `_LoadMemAutoTSO()` or `_StoreMemAutoTSO()`.
- Sizes come from the table flags and prefixes through `OpSizeFromSrc()` and `OpSizeFromDst()`. `GetGPROpSize()` is 8 bytes in 64-bit mode and 4 bytes in 32-bit mode.

`OpDispatchBuilder::DecodeAddress()` (`FEXCore/Source/Interface/Core/OpcodeDispatcher.cpp`) builds an `AddressMode` (`FEXCore/Source/Interface/Core/Addressing.h`) with the fields `Segment`, `Base`, `Index`, `Offset`, `IndexType`, `IndexScale`, `AddrSize` and `NonTSO`.
- `AddrSize` is half the GPR size when the 67 prefix is present. That means 32-bit addresses in a 64-bit guest and 16-bit addresses in a 32-bit guest.
- A RIP-relative operand becomes an absolute constant (or a patchable one for the disk cache). In 32-bit mode the "RIP-relative" form is an absolute displacement.
- For VSIB (gathers), the index is left to the handler.
- `NonTSO` is set for `MemoryAccessType::NONTSO` and `STREAM` accesses. It is also set when RSP is the base or the index of a `DEFAULT` access (`IsNonTSOReg()`).

`SelectAddressMode()` (`FEXCore/Source/Interface/Core/Addressing.cpp`) then decides whether the offset can be folded into the host instruction:
- An unordered access can use a 9-bit signed offset or a 12-bit scaled one.
- An ordered GPR access can fold a 9-bit offset only with `HostSupportsTSOImm9` (LRCPC2's LDAPUR and STLUR).
- In 32-bit mode an offset of 16K or more in either direction is never folded, for any access: the full address is computed as below.
- Ordered vector accesses never fold, because the LRCPC3 forms are "Unsupported by FEXCore currently".
- When `AddrSize` differs from the GPR size, `LoadEffectiveAddress()` computes the full address and masks it with `Bfe`. No folding happens then.

Segments (`OpDispatchBuilder::GetSegment()`):
- **64-bit mode.** Only FS and GS add a base (`fs_cached`, `gs_cached` in `CPUState`). Any other override returns `nullptr`.
- **32-bit mode.** The ES, CS, SS, DS, FS and GS cached bases are GDT bases stored directly ("segment register optimization"). No prefix and no default returns `nullptr`, so the flat model costs nothing. String instructions pass ES with `Override` set for the destination.
- **Telemetry.** `CheckLegacySegmentRead()` and `CheckLegacySegmentWrite()` record the use of a non-zero legacy segment, at most once per block for reads.

### 4.4 Choosing TSO ordering per access

The front end decides which accesses must be ordered. The back end only emits what the IR op asks for ([06](06-memory-model-tso-smc-signals.md)). The decision:

```cpp src=FEXCore/Source/Interface/Core/OpcodeDispatcher.h
  bool IsTSOEnabled(RegClass Class) const {
    if (ForceTSO == ForceTSOMode::ForceEnabled) {
      return true;
    } else if (ForceTSO == ForceTSOMode::ForceDisabled) {
      return false;
    } else if (Class == RegClass::FPR) {
      return CTX->IsVectorAtomicTSOEnabled();
    } else {
      return CTX->IsAtomicTSOEnabled();
    }
  }
```

`ForceTSO` is set per instruction in `GenerateIR()`.
- **Inside a range registered with `AddForceTSOInformation()`.** These are volatile metadata, `ForceTSOValidRanges`. The override applies per decoded block, and only when the whole block lies inside one valid range **and** at least one instruction listed in `ForceTSOInstructions` falls inside the block (`BlockInForceTSOValidRange` in `GenerateIR()`). Then the listed instructions get `ForceEnabled` and every other instruction of that block gets `ForceDisabled`. A block inside a range that holds no listed instruction, or a block that crosses a range edge, gets `NoOverride`: its accesses follow the global TSO options. Whether that is intended is not stated in the code or in `7a5e08c5a`, which added it [lead: compare the instruction counts of such a block with and without the metadata].
- **Elsewhere.** `FLAG_FORCE_TSO` from the decoder's Mono hack gives `ForceEnabled`.

The load and store helpers then compute `AtomicTSO = IsTSOEnabled(Class) && !A.NonTSO`. So stack accesses through RSP are never ordered, not even under `ForceEnabled`.

String copies are a separate case:
- REP MOVS and REP STOS become `_MemCpy` and `_MemSet`. The front end passes `CTX->IsAtomicTSOEnabled()` as their `IsAtomic` operand.
- The back end ignores that operand. `DEF_OP(MemCpy)` and `DEF_OP(MemSet)` in `FEXCore/Source/Interface/Core/JIT/MemoryOps.cpp` read `CTX->IsMemcpyAtomicTSOEnabled()` instead, and no `Op->IsAtomic` read exists in `FEXCore/Source/` [src, checked with grep].
- The non-REP forms use the AutoTSO helpers only when memcpy TSO is enabled.

### 4.5 Flags, as the dispatcher produces them

The representation (`OpDispatchBuilder` in `OpcodeDispatcher.h`; the `RFLAG_PF_RAW_LOC`-style constants in `FEXCore/include/FEXCore/Core/X86Enums.h`):

| Flag | Where it lives | Form |
|---|---|---|
| SF, ZF, CF, OF | host NZCV, cached in `CachedNZCV` and `NZCVDirty`, stored with `_StoreNZCV` | CF is inverted from the guest's CF whenever `CFInverted` is true |
| PF | slot 16 | the raw result. Parity is computed on read (`LoadPFRaw()` emits `_Parity` and sets `ReadsParity` on the IR header) |
| AF | slot 17 | the XOR of the sources. `LoadAF()` XORs it with the PF raw value and takes bit 4 |
| DF | slot 31 and the context byte `flags[RFLAG_DF_RAW_LOC]` (`CPUState` sets it to 1) | 1 or -1, so string ops add it as a stride directly (`LoadDir()`) |
| TF, IF and others | context | IF reads as always 1 (`POPFOp()` comment) |

The contract the dispatcher keeps:
- **CF at boundaries.** At every block boundary CF is inverted (`CFInvertedABI` is `true`). Subtraction leaves `CFInverted` true and addition clears it, because ARM's carry after a subtraction is the inverse of x86's borrow. `RectifyCarryInvert()` inserts the fix-up when a boundary or a reader needs the other sense.

  The comment above `bool CFInverted` still says the convention is "NOT INVERTED"; the constant below it says INVERTED. The constant is the truth [src]. The InstructionCount tests show the cost of a mismatch: `"add bl, cl"` in `unittests/InstructionCountCI/Primary.json` ends with an MRS, EOR and MSR of NZCV to flip carry.
- **Condition codes.** `DecodeNZCVCondition()` maps a Jcc, SETcc or CMOVcc to an ARM condition, taking `CFInverted` into account. JA and JBE need ZF and CF in a fixed sense, so they rectify first.
- **NZCV clobbers.** Before an IR op that clobbers NZCV, the builder saves the cached flags (`SaveNZCV()` in `OpcodeDispatcher.h`). It skips the save where the host lowering preserves NZCV: `OP_VFMINSCALARINSERT` and `OP_VFMAXSCALARINSERT` on AFP hosts, and the masked and gather vector loads and stores on hosts without SVE.
- **Undefined flags.** `InvalidatePF_AF()` and `InvalidateAF()` emit `_InvalidateFlags` and drop the cached values, so the passes can delete earlier flag work ([03](03-ir-and-passes.md), the flag-elimination pass).
- **The acid test.** `UndefinedFlagAcidTest` (default `false`, `651b94f43`) makes `AcidTestFlags()` zero every flag an instruction leaves undefined, so runs are deterministic. At the pin `AcidTestFlags()` has two bugs [src]:
  - it tests the AF bit twice and never PF;
  - a bit offset of 0 means "unused", and `RFLAG_CF_RAW_LOC` is 0, so the CF argument that `AAMOp()` and `AADOp()` pass is dropped.

### 4.6 Control flow and special instructions

| Instruction | Handler (`OpcodeDispatcher.cpp`) | What it emits |
|---|---|---|
| CALL rel | `CALLOp()` | Pushes the return address, then `ExitRelocatedPC()` with `BranchHint::Call`, the return address and the IR block of the return site if that site is an entry point of this multiblock. A call with displacement 0 only pushes and sets `NeedsBlockEnd` |
| CALL r/m | `CALLAbsoluteOp()` | The same with a computed target and no patch site |
| RET, RET imm16 | `RETOp()` | Pops RIP, adds imm16 to RSP for C2, `ExitFunction(NewRIP, BranchHint::Return)` |
| JMP rel | `JUMPOp()` | A `Jump` to the IR block if the target is a jump target of this multiblock, else `ExitRelocatedPC()` |
| JMP r/m | `JUMPAbsoluteOp()` | `ExitFunction` to the computed target |
| Jcc | `CondJUMPOp()` | `CondJump` between in-function blocks or exits |
| POPF | `POPFOp()` | `ExitFunction` with `BranchHint::CheckTF`, so a set trap flag is noticed |
| SYSCALL (64-bit) | `SyscallOp()` with `IsSyscallInst` true | Calculates flags, stores RIP **at the start** of the instruction, sets RCX to the next RIP and R11 to the packed RFLAGS, flushes, then `_Syscall()`. Since `66cad978c` the syscall handler reads its arguments from the context, and the IR op has no operands |
| INT imm8 | `INTOp()` | On a Linux host, INT 0x80 in a 32-bit guest is a syscall; in a 64-bit guest it is unsupported. On Wow64 and ARM64EC, INT 0x2E is a syscall for both bitnesses, and INT 0x81 returns CNTVCT in RAX (EDX:EAX for 32-bit), which recent Windows uses for `QueryPerformanceCounter` [src comment]. Any other INT and INT3 raise a `Break` |
| CPUID | `CPUIDOp()` | Calculates flags, stores RIP at the start, flushes, `_CPUID(InstSize)`; the back end's call advances RIP [src comment] |
| RDTSC | `RDTSCOp()` | `_CycleCounter`, split into EAX and EDX by `CycleCounter()`. A non-zero `Config.TSCScale` shifts it. That value is set from `SmallTSCScale` |
| RDTSCP, RDPID | `RDTSCPOp()`, `RDPIDOp()` | Use `_ProcessorID`; they are unimplemented on hosts that are not Linux and lack `SupportsCPUIndexInTPIDRRO`. `9d18ecc5c` fixed a multiblock crash in this path |
| 0F 3F (`ALTINST`) | `ThunkOp()` | Host thunk call. The 32-byte SHA-256 of the thunk name follows the opcode (`MoreBytes`); the argument is RDI (64-bit) or ECX (32-bit); then RIP is popped |
| 0F 3E | `CallbackReturnOp()` | Return from a host-to-guest callback |
| UD2, invalid bytes | `INTOp()` / `InvalidOp()` | See below |

The call-return mechanism, from the front end's side:
- A `BranchHint::Call` exit carries `CallReturnAddress` and `CallReturnBlock`. The back end (`FEXCore/Source/Interface/Core/JIT/BranchOps.cpp`) pushes the pair (guest return address, host label) onto a separate stack at `REG_CALLRET_SP`.
- A `BranchHint::Return` exit checks the popped RIP against that stack before it falls back to the dispatcher ([04](04-arm64-jit-backend.md)).
- The prediction can only hit when the return site is in the same multiblock and is an entry point. `BranchTargetInMultiblockRange()` makes it one by adding every call's return address to `EntryPoints`, except under the Mono hack for writable code.

The patch site: `ExitRelocatedPC()` passes `PatchOffset` and `PatchSize` when the branch's literal is patchable. The disk cache can then rewrite the displacement ([07](07-code-cache-and-performance.md)).

The signals for faults (`BreakDefinition` in `OpcodeDispatcher.cpp`):

| Handler | Signal | TrapNumber | si_code |
|---|---|---|---|
| `UnimplementedOp()` | SIGILL | `X86_TRAPNO_UD` | 2 (ILL_ILLOPN) |
| `InvalidOp()` | SIGILL | 0 | 0 |
| `PermissionRestrictedOp()` | SIGSEGV | `X86_TRAPNO_GP` | 0x80 |
| `NoExecOrPartialOp()` | `FAULT_SIGSEGV` | `X86_TRAPNO_PF` | 2 (SEGV_ACCERR), at the first byte that failed |

### 4.7 Strings, locks, x87 and vectors: which file

- **String instructions** (`STOSOp()`, `MOVSOp()`, `LODSOp()`, `CMPSOp()`, `SCASOp()` in `OpcodeDispatcher.cpp`).
  - REP STOS and REP MOVS become single `_MemSet` and `_MemCpy` IR ops. The comment says "FEX doesn't support partial faulting REP instructions": a fault in the middle of a REP does not leave RCX, RSI and RDI at the faulting element.
  - STOS and MOVS with an address-size override set `DecodeFailure`, which is a dispatch error.
  - `ca310cf81` fixed 64-bit LODS with the override.
  - REP CMPS and REP SCAS are loops built in IR.
- **Locked instructions.** A handler that sees `DestIsLockedMem()` sets `HandledLock` and emits an atomic op, such as `_AtomicFetchAdd` or a CAS for CMPXCHG. The second IR-op template argument in `FEXCore/Source/Interface/Core/OpcodeDispatcher/BaseTables.h` (`OP_ATOMICFETCHADD`, `OP_ATOMICFETCHOR`, `OP_ATOMICFETCHAND`, `OP_ATOMICFETCHSUB`, `OP_ATOMICFETCHXOR`) names the atomic for `ALUOp()`. A LOCK without `FLAGS_SUPPORTS_LOCK` never reaches a handler (section 3.2). A table that says it supports LOCK with a handler that forgets `HandledLock` gives "Missing LOCK HANDLER".
- **x87.** `X87.cpp` is the default, 80-bit through soft-float IR ops. `X87F64.cpp` is used with `X87ReducedPrecision` (default `false`). The choice is made once, in `Decoder::Decoder()`, by selecting `X87F64Ops` or `X87F80Ops`. Stack handling is in [05](05-flags-x87-and-vectors.md).
- **Vectors.** `Vector.cpp` handles SSE and MMX. `AVX_128.cpp` handles every VEX instruction on hosts without 256-bit SVE, which includes the phone. The `AVX256::BaseTable` path in `VEXTables.cpp` is for SVE256 hosts. `Crypto.cpp` holds AES, SHA, PCLMUL and CRC32. Lowering details are in [05](05-flags-x87-and-vectors.md).

## Invariants

- **I1.** A decoded instruction that failed has `TableInfo == nullptr` (`Decoder::DecodeInstruction()`), and `GenerateIR()` treats a missing table entry or handler as invalid. Broken: a handler runs on garbage operands.
- **I2.** Guest values never cross an IR block boundary in SSA form. Every `Jump`, `CondJump`, `ExitFunction`, `Break` and `Thunk` helper in `OpcodeDispatcher.h` calls `FlushRegisterCache()`, and `StartNewBlock()` empties the cache. Broken: a register value from one predecessor is used on a path where it was never computed.
- **I3.** At a block boundary CF is inverted (`CFInvertedABI`) and NZCV is stored (`CalculateDeferredFlags()`). A new block starts with `CFInverted = CFInvertedABI`. Broken: every carry-reading instruction after a branch reads the opposite carry.
- **I4.** Every block starts in x87 state (`MMXState_X87` in `StartNewBlock()`). A handler that touches MMX must switch with `ChgStateX87_MMX()` first.
- **I5.** `HasHandledLock()` equals the LOCK prefix bit for every instruction that reached a handler (`GenerateIR()`); otherwise the instruction is a dispatch error.
- **I6.** An invalid-instruction exception is raised only for the first instruction of a block (`GenerateIR()`, the `!BlockInstructionsLength` test); otherwise the block exits before it.
- **I7.** Multiblock never follows a branch to below the entry point, or 4 pages or more past the branch (`BranchTargetInMultiblockRange()`), and never into native code under ARM64EC.
- **I8.** `Is64BitMode` is fixed for the process (the assertion in `SetupDecodeInstructionsAtEntry()`). Code that switches CS between 32-bit and 64-bit segments at run time is not supported.

## Pitfalls

- **P1. Prefix order changes the table.** The 0F xx table is chosen from the last mandatory prefix. A new row that should ignore 66, F2 or F3 needs `FLAGS_NO_OVERLAY` or `FLAGS_NO_PREFIX_ORDER`, or a valid instruction decodes as another one depending on the prefix order. Seen in `68f4c5fbc` (0F Bx, issue 6065) and `059a623b4` (BSF and BSR with a REPNE prefix, used by SecuROM; tests `unittests/ASM/FEX_bugs/repne_bsr_bsf.asm` and its `unittests/32Bit_ASM/` twin).
- **P2. Group rows that cover too much.** The SERIALIZE entry covered the whole group-7 row; `bfad5d692` sends it through the second indirect table instead, with unit tests.
- **P3. Operand size taken from a prefix that does not apply.** With 66, `OpSizeFromSrc()` and `OpSizeFromDst()` report 16 bits, but MOVD moves at least 32. `4d7890142` clamps the sizes in `Vector.cpp` with `std::max(OpSize::i32Bit, ...)`.
- **P4. Hard-coded registers in shared helpers.** `8b469313f` fixed `StoreGPRResultWithZExtSemantics` writing a fixed register instead of the operand's.
- **P5. Sizes in 16-bit forms.** These pass the 64-bit tests and fail on 16-bit operand sizes: `9fa322168` (RSP update of 16-bit LEAVE), `ab1488276` (66 PUSH and POP of FS and GS), `6646a5cc7` (SHLD by 16), `635befb4c` (CF of BLSMSK and BLSR with 32-bit operands).
- **P6. Decoder state after an error.** Anything the decoder advances for a dropped block must be rolled back, or the result depends on the order of exploration. Seen in `96d955e7b` (`DecodedMaxAddress`).
- **P7. Fault priority.** A fetch fault must win over a decode error. Otherwise an instruction that crosses into an unmapped page raises SIGILL instead of a page fault, and guest exception handlers misbehave. Seen in `151b4d4c2`, refined by `b65c96b75`.
- **P8. 32-bit VEX.** In 32-bit mode a VEX.vvvv field that names registers 8–15 (raw value 0b0111 or below, since the field is inverted) must make the decode fail. Otherwise code discovery reaches bytes that only look like AVX and the back end asserts. Seen in `2fc664f12` (a crash in Uplay), with `unittests/FEXLinuxTests/tests/signal/invalid_vex.32.cpp`.
- **P9. Expecting ordering on the stack.** RSP-based accesses are never ordered (`IsNonTSOReg()`). A guest that publishes data through a stack slot read by another thread is not covered, even with ForceTSO metadata.

## How to change it

To support one more instruction (structure only, for private builds):

1. **Table row.** Add or fix the row in the right `FEXCore/Source/Interface/Core/X86Tables/*.cpp` file: name, `TYPE_INST`, size and constraint flags, `FLAGS_MODRM`, `FLAGS_SUPPORTS_LOCK` if it takes LOCK, `FLAGS_BLOCK_END` or `FLAGS_SETS_RIP` if it changes control flow, and the immediate byte count in `MoreBytes`.
2. **Binding.** Bind a handler in the matching `FEXCore/Source/Interface/Core/OpcodeDispatcher/*Tables.h` array. For VEX, bind it in both the AVX128 and the AVX256 tables inside `VEXTables.cpp`.
3. **Handler.** Declare it in `OpcodeDispatcher.h` and write it in the file for its family (section 4.7). Use the operand helpers, so that sizes, segments and TSO come for free. Set `HandledLock` if it takes LOCK.
4. **CPUID.** If it is a new extension, gate the CPUID bit in `FEXCore/Source/Interface/Core/CPUID.cpp` on the host feature it needs.
5. **New IR op.** If it needs one, add it to `FEXCore/Source/Interface/IR/IR.json` and the back end ([03](03-ir-and-passes.md), [04](04-arm64-jit-backend.md)).
6. **Tests.** Add an ASM test under `unittests/ASM/` (and `unittests/32Bit_ASM/` where relevant), then regenerate the InstructionCountCI entries.

The exemplar is `89a13cd5f` (AVX-VNNI). It touches the config template, `CPUID.cpp`, `FEXCore/Source/Interface/Core/JIT/VectorOps.cpp`, `OpcodeDispatcher.h`, `AVX_128.cpp`, `Vector.cpp`, `VEXTables.cpp`, `IR.json`, host features, `unittests/ASM/VEX/` tests and `unittests/InstructionCountCI/` JSON.

To change how far multiblock reaches, the levers are `MAX_FORWARD_BRANCH_DIST` and the entry bound in `BranchTargetInMultiblockRange()`, and the options `Multiblock` and `MaxInst`. Both options are `AffectsCodeGen`, so a change invalidates cached code.

## How to check

- **ASM tests.** `unittests/ASM/` and `unittests/32Bit_ASM/` are run by the CMake targets `asm_tests`, `64bit_asm_tests` and `32bit_asm_tests`. The directories match the tables: Primary, PrimaryGroup, Secondary, SecondaryModRM, TwoByte, H0F38, H0F3A, VEX, 3DNow, X87, X87_F64, REP, REPNE, Atomics, Flags, Multiblock, OpSize, SelfModifyingCode and FEX_bugs (for example `unittests/ASM/Multiblock/`). Each test carries a JSON block under `%ifdef CONFIG` with the expected `RegData`. Known failures are listed in `Known_Failures*` and `Disabled_Tests*`.
- **Code-quality tests.** `unittests/InstructionCountCI/` holds one JSON file per table and host-feature set, for example `Primary.json`, `Secondary_REP.json`, `VEX_map2.json` and the folders `unittests/InstructionCountCI/AVX128/` and `unittests/InstructionCountCI/FlagM/`. They pin the exact ARM64 output. They are run by `instcountci_tests` and regenerated by `instcountci_update_tests`.
- **Logs.**
  - `X86Disassemble` (default `false`, needs a Zydis build) logs every guest instruction as it is translated.
  - "Invalid or Unknown instruction", "Missing LOCK HANDLER" and the "… instruction in entry block" message from `DecodeLoop()` name the failing address.
- **Flags.** Set `UndefinedFlagAcidTest` to compare runs with undefined flags zeroed, but mind the two bugs in section 4.5.

## In flux at the pin

- **Decoder fault handling.** It changed three times between July and October 2026 (`151b4d4c2`, `96d955e7b`, `b65c96b75`). Re-read `DecodeInstruction()` before relying on the status ordering.
- **Prefix handling of the two-byte tables.** `68f4c5fbc` says the tables "could probably" be cleaned up further.
- **Anonymous-memory disk caching** (`3157685f0`, September 2026). It added the paused decode path. It is new, and the [07](07-code-cache-and-performance.md) writer covers its state.
- **Undefined-flag acid test.** It dates from 19 October 2026 (`651b94f43`), and its two bugs are still present at the pin.
- **The comment in `GenerateIR()` on the per-instruction flush.** It calls the flush a temporary heuristic tied to the register allocator. Watch for its removal together with register-allocator changes.

## Terms

- **Multiblock:** one compile unit holding several guest basic blocks found by following direct branches. Each guest block becomes one IR block.
- **Entry point:** an address in the multiblock that the lookup cache may jump to directly (the function entry and the return sites after calls).
- **Register cache:** the 64-slot `RegCache` in `OpDispatchBuilder` that holds guest state as SSA values inside one block.
- **Static registers (SRA):** host registers permanently assigned to guest GPRs and XMMs. A flush writes the cache to them.
- **Deferred flags:** flags kept in host NZCV or as raw values, and computed only when read.
- **CF inverted:** host carry holds NOT guest CF. This is the block-boundary convention (`CFInvertedABI`).
- **Dispatch error:** a handler set `DecodeFailure`, or the LOCK check failed. The block ends before the instruction.
- **ForceTSO:** a per-instruction override of the TSO choice from volatile metadata or the Mono hack.

## Not covered

- The x87 stack model, the SSE and AVX lowering, and the flag-to-NZCV detail: [05](05-flags-x87-and-vectors.md).
- What the back end emits for each IR op, the call-return stack and the dispatcher loop: [04](04-arm64-jit-backend.md).
- SMC detection, the TSO options and signals: [06](06-memory-model-tso-smc-signals.md).
- Code cache, disk cache and relocations: [07](07-code-cache-and-performance.md).
- How Wine's ARM64EC side produces volatile metadata and calls `AddForceTSOInformation()`: [09](09-wine-arm64ec-and-wow64.md).
- The full list of handlers per opcode. Read the binding arrays in `FEXCore/Source/Interface/Core/OpcodeDispatcher/`.

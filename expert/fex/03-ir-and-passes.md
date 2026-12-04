# FEX: the IR, its emitter and the pass pipeline

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand and diagnose FEX's intermediate representation and its passes; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** you read an IR dump, add or change an IR op in a private build, chase an "Unhandled IR Op" or IR validation error, wonder why a value was spilled or a flag computation survived, or need to know what `O0`, `DumpIR` and `PassManagerDumpIR` really do.
> **Read first:** [02](02-frontend-and-opcode-dispatcher.md), which produces the IR. Then [04](04-arm64-jit-backend.md) for what consumes it.
> **Covers:** `FEXCore/Source/Interface/IR/IR.json`, `FEXCore/Scripts/json_ir_generator.py`, `FEXCore/Source/Interface/IR/IREmitter.h`, `FEXCore/Source/Interface/IR/IREmitter.cpp`, `FEXCore/Source/Interface/IR/IR.h`, `FEXCore/Source/Interface/IR/IntrusiveIRList.h`, `FEXCore/Source/Interface/IR/RegisterAllocationData.h`, `FEXCore/Source/Interface/IR/PassManager.cpp`, `FEXCore/Source/Interface/IR/Passes/`, `FEXCore/Source/Interface/IR/IRDumper.cpp`.

## 1. The model in one screen

FEX's IR is a list of fixed-layout op structs, generated from one JSON file. Its properties:

- **SSA, local to one block.** Every op that has a destination is an SSA value. No value is live across a block boundary.
  - Guest state crosses boundaries only through statically allocated host registers (`LoadRegister`, `StoreRegister`) or the context (`LoadContext`, `StoreContext`).
  - There are no phi nodes. They were removed in `e6db2d0b9`, 2023.
  - `IRValidation` checks this property by clearing its live set at every block (`NodeIsLive.MemClear()` in `FEXCore/Source/Interface/IR/Passes/IRValidation.cpp`). The register allocator depends on it.
- **Defined in one file.** `FEXCore/Source/Interface/IR/IR.json` declares about 440 ops in 14 classes: Misc, Branch, Moves, StaticRA, Memory, Atomic, ALU, VectorScalar, Vector, Conv, Crypto, F64, F80 and Backend.
  - `FEXCore/Scripts/json_ir_generator.py` turns them into C++ at build time: op structs, size, name and property tables, one `_Op()` emitter per op, and the back end's dispatch list.
- **Emitted directly by the dispatcher.** `OpDispatchBuilder` derives from `IREmitter`. At emission time there is:
  - a 32-entry constant pool per block;
  - immediate inlining, driven by the JSON's `Inline` field;
  - negation of add and subtract constants;
  - nothing else. There is no CSE.
- **Three passes, in this order** (`PassManager::AddDefaultPasses()` in `FEXCore/Source/Interface/IR/PassManager.cpp`):
  1. `X87StackOptimization`;
  2. `DeadFlagCalculationEliminination`, which is also the only general dead-code pass;
  3. the register allocator `ConstrainedRAPass`.

  With assertions on, `IRValidation` runs after all three. The IR dumper is spliced in only on request.

The IR is small by design. Since 2024, ConstProp, the context load-store elimination, dead-store elimination, IR compaction, RA validation and the separate DCE pass were all removed (section 7). The work they did moved into the dispatcher, the emitter, the flag pass and the post-RA peepholes. Some commit messages give compile time as the reason (`24cb02f4f`, `384882744`); others give redundancy or RA complexity (`cb00d9171`, `10a02449b`).

## 2. Map

| Path | Lines at the pin | What it holds |
|---|---|---|
| `FEXCore/Source/Interface/IR/IR.json` | 3,467 | `Docs`, `Enums` (`CondClass`, `RegClass`, `RoundMode` and others), `Defines`, `IRTypes`, `Ops` |
| `FEXCore/Scripts/json_ir_generator.py` | 894 | The generator. It is run by `FEXCore/Source/CMakeLists.txt` with IR.json and two output paths |
| `FEXCore/Source/Interface/IR/IR.h` | 695 | `NodeWrapperBase`, `OrderedNode`, `OrderedNodeHeader`, `NodeID`, `BranchHint`, `OpSize` helpers, `IsBlockExit()` |
| `FEXCore/Source/Interface/IR/IntrusiveIRList.h` | 373 | `DualIntrusiveAllocator` (two linear regions), `IRListView`, block and code iterators |
| `FEXCore/Source/Interface/IR/IREmitter.h`, `IREmitter.cpp` | 553, 196 | `IREmitter`: allocation, the write cursor, constants, the inlining helpers, use counts, `ReplaceAllUsesWithRange()`, `Remove()`, code-block creation |
| `FEXCore/Source/Interface/IR/RegisterAllocationData.h` | 48 | `PhysicalRegister`: 5-bit register and 3-bit class in one byte |
| `FEXCore/Source/Interface/IR/PassManager.cpp`, `PassManager.h` | 130, 96 | `Pass`, `PassManager`: default passes, dumper splicing, run loop |
| `FEXCore/Source/Interface/IR/Passes/x87StackOptimizationPass.cpp` | 1,240 | Lowers the x87 stack ops |
| `FEXCore/Source/Interface/IR/Passes/RedundantFlagCalculationElimination.cpp` | 755 | Global dead-flag elimination, DCE, branch folding, parity elimination |
| `FEXCore/Source/Interface/IR/Passes/RegisterAllocationPass.cpp`, `RegisterAllocationPass.h` | 774, 29 | The block-local two-pass register allocator, spilling, post-RA merges |
| `FEXCore/Source/Interface/IR/Passes/IRValidation.cpp` | 275 | Structural checks, compiled with assertions only |
| `FEXCore/Source/Interface/IR/Passes/IRDumperPass.cpp`, `FEXCore/Source/Interface/IR/IRDumper.cpp` | 74, 459 | The dump pass and the printer (`FEXCore::IR::Dump()`) |
| `FEXCore/docs/IR.md` | 232 | An older description of the in-memory form. Its node and iterator sections still match; it predates the removal of phis and the RA rewrite [src] |

## 3. The IR definition and its generator

### 3.1 An op definition

Each key under `Ops.<Class>` is a signature: `<Dest> = <Name> <Type>:<Prefix><Name>, ...`. `parse_ops()` in `FEXCore/Scripts/json_ir_generator.py` reads it.

- **The destination.** The `<Dest> =` part is optional. It must be `SSA` (class decided per op, `RegClass::Complex`), `GPR`, `GPRPair` or `FPR`.
- **Named destinations.** A form such as `GPR:$EAX, GPR:$EDX = XGetBV GPR:$Function` gives named destinations. These become extra sources named `Out<Name>`, or `Inout<Name>` if the name also appears on the right. They require `HasSideEffects`, because "they break SSA hard" (the generator asserts this).
- **Argument types.** Every type must be a key of `IRTypes` (28 at the pin, for example `GPR`, `FPR`, `SSA`, `OpSize`, `CondClass`, `BranchHint`, `SHA256Sum`).
- **The `$` prefix.** The value is stored in the op struct. If its type is `SSA`, `GPR`, `GPRPair` or `FPR`, it is an SSA source.
- **The `#` prefix.** The value is an emitter-only temporary, not stored. An example is `OpSize:#Size`, which feeds `DestSize`.
- **Defaults.** `Name{default}` gives the emitter parameter a default.
- **Automatic class checks.** Every `GPR` or `FPR` source gets a generated register-class check in the emitter: `WalkFindRegClass(...) == RegClass::GPR`.

The fields an op can carry, read from `parse_ops()`. The counts are the number of op definitions using each field at the pin:

| Field | Default | Effect | Used by |
|---|---|---|---|
| `Desc` | none | Doc comment on the generated emitter | 323 |
| `DestSize` | none | Expression stored in `Header.Size`; required when there is a destination | 377 |
| `ElementSize` | `Header.Size` | Stored in `Header.ElementSize` | 169 |
| `HasSideEffects` | false | The flag pass's DCE never removes the op (`IR::HasSideEffects()`) | 142 |
| `EmitValidation` | none | Extra `LOGMAN_THROW_A_FMT` checks in the emitter, assertions builds only (`print_validation()`) | 107 |
| `TiedSource` | -1 | The index of the source the destination prefers to share a register with (`IR::TiedSource()`) | 63 |
| `X87` | false | The op is lowered by the x87 pass. It implies `JITDispatch` false, and the emitter calls `RecordX87Use()` and leaves MMX state | 43 |
| `JITDispatch` | true | The op gets `REGISTER_OP` in the dispatch file | 42 (32 of them false; the 43 `X87` ops are false implicitly) |
| `Inline` | none | Per-source inlining rule: `Any`, `Zero`, `AddSub`, `LargeAddSub`, `Logical`, `SubtractZero`, `Mem`, `Memtso` | 33 |
| `ImplicitFlagClobber` | false | The emitter calls `SaveNZCV(OP_...)` before the op | 10 |
| `RAOverride` | -1 | The number of leading SSA sources the RA sees (`GetRAArgs()`); the rest are block references | 8 |
| `JITDispatchOverride` | none | Dispatch to another handler name, such as `NoOp` | 6 |
| `SwitchGen` | true | Emit a `DEF_OP` declaration | 5 set to false |
| `DynamicDispatch` | false | Use `REGISTER_OP_RT` instead of `REGISTER_OP` | 0 |
| `ArgPrinter` | true | Generate the dumper's argument printer | |
| `Ignore` | | Skip the entry (used once, for a placeholder "Float to GPR") | 1 |

One key in IR.json, `HasDest` on `ValidateCode`, is not read by the generator [src].

Examples of `RAOverride`:
- `CondJump` has 2: `Cmp1` and `Cmp2` are allocated, while `TrueBlock` and `FalseBlock` are block references.
- `ExitFunction` has 2: `NewRIP` and `CallReturnAddress` are allocated, `CallReturnBlock` is not.
- `CodeBlock`, `BeginBlock`, `EndBlock`, `Jump`, `InlineConstant` and `InlineEntrypointOffset` have 0.

### 3.2 What the generator writes

The script takes three arguments: IR.json, the `IRDefines.inc` output and the `IRDefines_Dispatch.inc` output. The main file is split into sections, each guarded by its own `#ifdef`:

| Section | Content |
|---|---|
| `IROP_ENUM` | `enum IROps : uint16_t` (`OP_ADD` and so on) and every enum from `Enums` |
| `IROP_STRUCTS` | `IROp_Header` (32 bits: `Op`, `Size`, `ElementSize`, then `Args[0]` overlaying the SSA sources) and one packed `IROp_<Name>` per op. SSA sources come first, then the stored non-SSA values, then `OPCODE` and the `<Arg>_Index` constants |
| `IROP_SIZES` | `IRSizes`, `GetSize()` and the property getter declarations |
| `IROP_REG_CLASSES_IMPL` | `GetRegClass()` |
| `IROP_GETNAME_IMPL` | `GetName()` |
| `IROP_GETRAARGS_IMPL` | `GetRAArgs()`, which honours `RAOverride`, and `GetArgs()` |
| `IROP_HASSIDEEFFECTS_IMPL` | `HasSideEffects()`, `ImplicitFlagClobber()`, `LoweredX87()`, `TiedSource()` |
| `IROP_GETHASDEST_IMPL`, `IROP_ARGPRINTER_HELPER` | `GetHasDest()`, the dump printer |
| `IROP_ALLOCATE_HELPERS` | `AllocateOp()`, `GetOpSize()`, `GetOpRegClass()` and the emitters, included inside `IREmitter` |

The dispatch file holds `IROP_DISPATCH_DEFS` (a `DEF_OP(Name)` for each op with `SwitchGen`, with `JITDispatch` and without an override) and `IROP_DISPATCH_DISPATCH` (a `REGISTER_OP(NAME, Handler)` for each op with `JITDispatch`). `FEXCore/Source/Interface/Core/JIT/JIT.cpp` includes the second file inside a `switch`. An op that is not listed falls to `Op_Unhandled()`. That function looks for a soft-float or library fallback (`InterpreterOps::GetFallbackHandler()`) and otherwise reports "Unhandled IR Op", in assertions builds only; a release build emits no code for the op.

Each op gets two emitters, `_Name()`:
1. **The `OrderedNodeWrapper` form** allocates the op and stores the fields. It sets `Header.Size` from `DestSize` and `ElementSize` (or copies the size). It calls `SaveNZCV()` first for `ImplicitFlagClobber` ops. For ops without SSA sources, it also runs the validations.
2. **The `OrderedNode *` form** is what the dispatcher calls. For each SSA source it first applies the `Inline` rule, then increments the source's use count (`AddUse()`), runs the validations, and forwards to the first form.

## 4. The emitter

`IREmitter` (`FEXCore/Source/Interface/IR/IREmitter.h`) owns a `DualIntrusiveAllocatorThreadPool` called `DualListData`.
- It has two linear regions of 8 MiB each (the constructor's `8 * 1024 * 1024`). They are claimed from a per-thread pool and retired after a timeout (`PoolBufferWithTimedRetirement`).
- The **list** region holds `OrderedNode` records, 20 bytes each. The **data** region holds the op structs, which vary in size.
- `ResetWorkingList()` empties both. It then allocates node 0 as `InvalidNode`, an all-zero node used as "null", which is why `%0` is never a real value.

**The cursor.** `CreateNode()` links each new node after `CurrentWriteCursor` and moves the cursor to it.
- A pass that inserts code calls `SetWriteCursor()` or `SetWriteCursorBefore()` first.
- `CreateCodeNode()` clears the cursor so a new `CodeBlock` is not linked into the current block.
- `SetCurrentCodeBlock()` moves the cursor to the block's `BeginBlock` and resets the constant pool.
- `CreateNewCodeBlockAfter()` links a block into the block list and restores the cursor.

**Constants** (`IREmitter::Constant()`).
- A pool of 32 `(Value, ConstPad, MaxBytes)` entries is searched linearly. A miss emits `_Constant` and overwrites a pool slot round-robin. The comment on the reset says "Constants are pooled only within a single block".
- `ConstPad` and `MaxBytes` exist for the disk cache, which may patch constants. The default became `NoPad` in `217bbf423`.

**Inlining** (`InlineZero()`, `InlineSubtractZero()`, `InlineMem()`, and the InlineAny, InlineAddSub, InlineLargeAddSub and InlineLogical helpers that the `DEF_INLINE` macro generates).
- When a source is a `Constant` that the ARM encoding can take, the emitter replaces it with a fresh `_InlineConstant` node. The test is `ARMEmitter::IsImmAddSub()`, or `IsImmLogical()` for the logical rule.
- `InlineMem()` folds a constant offset when it is a signed 9-bit value (only with `SupportsTSOImm9` for TSO accesses) or a scaled 12-bit value (non-TSO only). It sets the scale to 1.
- `InlineConstant` and `InlineEntrypointOffset` have `HasSideEffects` and `RAOverride` 0. DCE never removes them, the RA ignores them (`IsValidArg()`), and IRValidation does not check where they sit, which "lets us pool inline constants globally".
- The original `Constant` may be left without uses; the flag pass's DCE removes it.

**Folding.** The only folding is in `Addsub()`.
- A 32-bit constant is sign-extended.
- A negative constant whose negation is an add/sub immediate turns `Add` into `Sub`, and `AddWithFlags` into `SubWithFlags`, and back.
- `DEF_ADDSUB` routes a constant second source to that path.
- Other peepholes live in the dispatcher (for example `LastDefFollowCopy()` in `OpcodeDispatcher.h`) or after RA (section 6.4).

**Editing.** These helpers keep use counts right:
- `ReplaceAllUsesWithRange()` and `ReplaceUsesWithAfter()`;
- `ReplaceNodeArgument()` and `RemoveArgUses()`;
- `Remove()`, which drops the uses and unlinks the node;
- `RemovePostRA()`, which only unlinks it.

`IsBlockExit()` (`FEXCore/Source/Interface/IR/IREmitter.cpp`) lists the ops that may end a block: `Jump`, `CondJump`, and the "fragment exits" `ExitFunction`, `Break`, `Syscall`, `CPUID` and `ThreadRemoveCodeEntry`. `Syscall` became a terminator that jumps to the dispatcher in `229151f87` (September 2026), so that code stuck in a long syscall can be invalidated.

## 5. The in-memory form

`FEXCore/Source/Interface/IR/IR.h`:
- **`NodeWrapperBase`** is a 32-bit offset into a region.
  - Bit 31 marks an immediate. After RA this is the raw `PhysicalRegister` (`SetImmediate()`, `GetImmediate()`).
  - Bit 30 is the RA's kill flag (`SetKill()`, `HasKill()`).
  - Offset 0 is invalid.
  - `ID()` is the offset divided by `sizeof(OrderedNode)`, so a node's SSA number is its allocation index. Nothing compacts the list: IR compaction was removed in `24cb02f4f`.
- **`OrderedNode`** holds:
  - `Header`, an `OrderedNodeHeader` with `Value` (the op), `Next` and `Previous`;
  - `NumUses`;
  - `Reg`, the `PhysicalRegister` byte assigned by the RA. Fixed registers can be preset by the dispatcher, as `FlushRegisterCache()` does for `StoreRegister`, from `059d980c3`.

The layout of one function:
1. `%1` is `IRHeader`, which holds `Blocks`, `OriginalRIP`, `BlockCount`, `NumHostInstructions`, `SpillSlots`, `PostRA`, `HasX87` and `ReadsParity`.
2. It is followed by a linked list of `CodeBlock` ops. Each `CodeBlock` holds `Begin`, `Last`, `ID`, `EntryPoint` and `GuestEntryOffset`.
3. The code of a block runs from its `BeginBlock` to its `EndBlock`. The op before `EndBlock` must be a block exit, and IRValidation checks this.

`IRListView` (`FEXCore/Source/Interface/IR/IntrusiveIRList.h`) gives `GetBlocks()`, `GetCode(Block)`, `GetHeader()`, `GetSSACount()`, `GetID()` and `PostRA()`. Reverse iteration is done by hand with `at(BlockIROp->Last)`, which is why the RA and the flag pass have the "Reverse iteration is not yet working with the iterators" comment.

The register classes come from `RegClass` in IR.json:

| Class | Value | Meaning |
|---|---|---|
| `Invalid` | 0 | No destination |
| `GPR` | 1 | Allocatable general registers |
| `GPRFixed` | 2 | Static guest GPRs. The last two indices hold PF and AF (`DecodeSRAReg()`) |
| `FPR` | 3 | Allocatable vector registers |
| `FPRFixed` | 4 | Static guest XMM registers |
| `Complex` | 5 | `SSA` destination; the class is read from the op (`LoadRegister`, `LoadContext`, `LoadContextIndexed`, `LoadMem`, `LoadMemTSO`, `FillRegister`) |

`PhysicalRegister` packs a class into 3 bits and a register into 5 bits. The register counts per class are set by the back end: the `Arm64JITCore` constructor calls `AddRegisters()` and `SetNumPairRegs()` with the sizes of its register spans, up to 31 per class ([04](04-arm64-jit-backend.md)).

## 6. The passes, in run order

The `PassManager` is created once per thread (`FEXCore/Source/Interface/Core/Core.cpp`, `fextl::make_unique<FEXCore::IR::PassManager>(this)`). Its constructor calls `AddDefaultPasses()`, and `Finalize()` splices in the dumpers. `ContextImpl::GenerateIR()` calls `Run()` once per compiled function.

```cpp src=FEXCore/Source/Interface/IR/PassManager.cpp
  if (!DisablePasses()) {
    InsertPass(CreateX87StackOptimizationPass(ctx->HostFeatures, ctx->Config.Is64BitMode ? IR::OpSize::i64Bit : IR::OpSize::i32Bit));
    InsertPass(CreateDeadFlagCalculationEliminination());
  }

  InsertPass(IR::CreateRegisterAllocationPass(&ctx->CPUID), "RA");

#if defined(ASSERTIONS_ENABLED) && ASSERTIONS_ENABLED
  InsertValidationPass(Validation::CreateIRValidation(), "IRValidation");
#endif
```

| # | Pass | Runs when | Skips its work when |
|---|---|---|---|
| 1 | `X87StackOptimization` | `O0` is false | the header's `HasX87` is false |
| 2 | `DeadFlagCalculationEliminination` | `O0` is false | never; the parity step runs only with `ReadsParity` |
| 3 | `ConstrainedRAPass` ("RA") | always | never |
| 4 | `IRValidation` | assertions builds | never |
| — | `IRDumper` | `PassManagerDumpIR` is not off | `DumpIR` is `no` |

### 6.1 x87 stack lowering

`FEXCore/Source/Interface/IR/Passes/x87StackOptimizationPass.cpp`, `X87StackOptimization::Run()`.

**Purpose.** The dispatcher emits x87 ops in stack form, such as `F80AddStack`. They are marked `"X87": true` in IR.json, and the back end has no handler for them. This pass rewrites them into register-form F80 or F64 ops with explicit loads and stores of the stack slots, the top pointer and the tag word. So it is a lowering pass, not only an optimisation.

**The algorithm.** Per block, it keeps a virtual stack (`StackData`, a `FixedSizeStack`) and a top offset.
- **Fast path.** While every value it needs was pushed in this block, it works on SSA values and writes the state back once, at the end of the block.
- **Slow path.** A value from a previous block moves it to the slow path (`MigrateToSlowPathIf()`). The slow path loads and stores real stack registers and stays on until the next block.
- **Precision.** `X87ReducedPrecision` (read through `FEX_CONFIG_OPT` in the pass) selects the F64 forms.

**Limits.** It works block by block, so a loop body that uses values pushed before the loop always takes the slow path [inferred from the per-block `Reset()`].

**Recent fixes.** Fixes to the tag word landed in September 2026: `21b8f8e20`, `e4e45bcc5` and `7236c2bf0`.

### 6.2 Dead flags, dead code, branch folding and parity

`FEXCore/Source/Interface/IR/Passes/RedundantFlagCalculationElimination.cpp`, `DeadFlagCalculationEliminination::Run()`. The class name is spelled that way in the source.

**Data.**
- Six flag bits: `FLAG_N`, `FLAG_Z`, `FLAG_C`, `FLAG_V`, `FLAG_P` and `FLAG_A`.
- Per op, a packed `FlagInfo` with:
  - `Read` and `Write` masks;
  - `CanEliminate`;
  - `Replacement`, the op to use when the flags are dead (for example `AddWithFlags` becomes `Add`);
  - `ReplacementNoWrite`, the op to use when the register result is dead (for example `AddWithFlags` becomes `AddNZCV`).
- `Special` ops are classified by `Classify()`. `InvalidateFlags` counts as writing undefined values, so a later invalidate kills an earlier computation.

**The algorithm.** `ProcessBlock()` walks one block backwards, starting from the union of the flags its successors read. Exits other than `Jump` and `CondJump` read everything (`FLAG_ALL`).
1. An op with no uses and no side effects is removed (`EliminateDeadCode()`). This is the only general DCE in FEX, merged in by `cb00d9171`.
2. For a flag writer whose flags are not read later, the op is removed if allowed, or rewritten to `Replacement`.
3. A `TestNZ` narrower than 32 bits becomes `TestZ` when N and C are dead.
4. Writes are subtracted from the live set before reads are added, so read-modify-write ops such as ADC are handled correctly.

The pass converges locally in one walk. Globally, a worklist over the predecessors (`ControlFlowGraph`) re-runs a block only when its live-in flags changed, which happens only on loop back edges.

Then two more steps run:
- `FoldBranch()` folds a compare into a `CondJump` whose NZCV result is dead after the jump.
- If the header's `ReadsParity` is set, `OptimizeParity()` drops the `Parity` computation when every reaching `StorePF` wrote only 0 or 1 (an `NZCVSelect` of two inline constants with no upper bits).

**Limits.**
- A load whose result is unused is still observable, because it can fault. `4e1ad46b1` (29 October 2026) added `HasSideEffects` to the guest load ops after the pass deleted a load that only fed dead flags.
- Flags read after the multiblock exits are assumed live (`FLAG_ALL`).
- `StorePF` and `StoreAF` are `CanEliminate` writers, so dead PF and AF stores go too. That is what made the separate dead-store pass redundant.

### 6.3 Register allocation

`FEXCore/Source/Interface/IR/Passes/RegisterAllocationPass.cpp`, `ConstrainedRAPass::Run()`. It was written in `725d0e187` (May 2024). Its commit message says it "exploits a key IR invariant unique to FEX: no values are live across block boundaries", so "all RA is block local".

For each block, all registers start free (`Class.Available = (1u << Class.Count) - 1`).

**1. Backward pass.**
- **Kill bits.** It sets the kill bit on the last use of each source. The `Seen` array is global, but values never leave a block, so the first time a value is seen walking backwards is its last use.
- **Static-register preferences.** It records them in `PreferredReg`.
  - The value stored by a `StoreRegister`, `StorePF` or `StoreAF`, and the result of a `LoadRegister`, `LoadPF` or `LoadAF`, prefer the fixed register of that guest register (`DecodeSRANode()`, `DecodeSRAReg()`).
  - A preference is dropped if another access to the same fixed register lies in between. The comment explains that coalescing a store is the same as hoisting it.

**2. Forward pass,** for each op except `GuestOpcode` and `InlineConstant`:
1. **Eviction.** Before a static-register access, a different value living in that fixed register is moved out with `_Copy` or `_VMov`.
2. **Fills.** If anything has been spilled in this block, sources not in the register file are filled with `_FillRegister`, or rematerialised if they are a `Constant`. The next-use distances are updated.
3. **Sources.** Each source is rewritten to its register as an immediate. Killed sources free their registers before the destination is assigned, so a destination can reuse a dying source's register.
4. **The destination** (`AssignReg()`), in this order:
   1. the preferred static register, if free;
   2. the register of `TiedSource`, if free and not a fixed register. Otherwise the tie is not honoured and "the JIT will insert moves";
   3. for `AllocateGPR` with `ForPair`, an even-aligned free pair inside the first `PairRegs` registers; for `AllocateGPRAfter`, the register after its argument;
   4. otherwise the lowest free register in the op's class (`std::countr_zero`), after spilling if the class is full.
5. **Spilling** (`SpillReg()`) uses furthest-first: it evicts the value whose next use is farthest away, adding a 100,000 penalty to anything that is not a rematerialisable constant.
   - Sources of the current op are never spilled.
   - The first spill in a block computes next-use distances for the whole block (`CalculateNextUses()`).
   - Slots are numbered upwards in `IRHeader::SpillSlots`, with no colouring (the comment says "TODO: we should colour spill slots").
6. **Clean-up.**
   - Ops that exist only for RA are deleted (`IsTrivial()`): `AllocateGPR`, `AllocateFPR`, `AllocateGPRAfter`, and an `RMWHandle`, `LoadRegister` or `StoreRegister` whose source and destination registers match.
   - Otherwise `TryPostRAMerge()` is attempted with the previous op.

At the end, `PostRA` is set in the header. Dumps then say "post", and IRValidation checks the assigned registers.

### 6.4 Post-RA merges (`TryPostRAMerge()`)

These are the peepholes that need register knowledge:
- Two adjacent `Push` ops of at least 32 bits on the same stack register become `PushTwo`; two adjacent `Pop` ops become `PopTwo` (`6ad7392cd`).
- A `Div` or `UDiv` whose upper half came from a sign extension (or a zero constant) of the lower half drops `Upper`, so a 64-bit divide is enough.
- `XGetBV` with a constant function folds to two constants when `CPUIDEmu::DoesXCRFunctionReportConstantData()` allows it. That is why the RA takes a `CPUIDEmu` (`d4eb4ef59`).
- A 32-bit `Bfe` move or a `StoreRegister` that is consumed at once by the next op is removed (`KillMove()`). The consumer reads the original register instead. A following `And` is narrowed to 32 bits. The comment says these moves exist only to work around x86's two-address form.

### 6.5 Validation and dumping

`IRValidation` (`FEXCore/Source/Interface/IR/Passes/IRValidation.cpp`) exists only when `ASSERTIONS_ENABLED`. It runs after the RA. It reports:
- a destination without a size;
- a destination without a register or class (post-RA);
- an argument that is not defined earlier in the same block;
- a `Jump` or `CondJump` whose target is not the start of a block;
- more than two successors;
- a block that does not end with `EndBlock` after a block exit;
- use counts that do not match. This check runs only when `PostRA` is false, so at the pin, where validation runs after the RA, it never runs.

Warnings are collected for destinations without uses and class mismatches, but `HadWarning` is reset before the report, so only errors are printed (with an IR dump) and assert.

Because it runs after the RA, which rewrites most sources into register immediates, the "defined earlier in this block" check skips those sources (`if (Arg.IsImmediate()) continue;`). After RA it effectively checks only the sources the RA left alone [inferred].

Dumping takes two options together:
- **`PassManagerDumpIR`** (`off`, `beforeopt`, `afteropt`, `beforepass`, `afterpass`, combinable) decides where `PassManager::Finalize()` inserts `IRDumper` passes.
- **`DumpIR`** (default `no`; `stdout`, `stderr`, `server` for the log, or a folder) decides where they write. With a folder, each function goes to `<folder>/<RIP>-pre.ir` or `-post.ir`.

`DumpIR` alone is enough: when it is not `no` and `PassManagerDumpIR` is unset, `ReloadMetaLayer()` in `FEXCore/Source/Interface/Config/Config.cpp` sets `PassManagerDumpIR` to `afteropt`. Only an explicit `PassManagerDumpIR=off` disables dumping. The second dump path in `ContextImpl::GenerateIR()` (the static `IRDumper()` printing "IR-ShouldDump") depends on `OpDispatchBuilder::ShouldDumpIR()`. Nothing at the pin calls `SetDumpIR()`, so that path is dead [src, checked with grep].

The printer (`FEXCore/Source/Interface/IR/IRDumper.cpp`) writes SSA values as `%ID` and, after RA, registers as `r` (GPR), `R` (GPRFixed), `v` (FPR), `V` (FPRFixed) or `c` (Complex) followed by the number.

## 7. Why the IR is this small

Removed passes, from `git log --diff-filter=D -- FEXCore/Source/Interface/IR/Passes/` and the messages of the commits named:

| Commit | Date | Removed | Reason given |
|---|---|---|---|
| `441d7205e` | 2022-11-21 | StaticRegisterAllocation pass | No reason in the message; static registers are now handled by the RA's preferences [inferred] |
| `e6db2d0b9` | 2023-09-05 | Phi nodes and PhiValidation | |
| `725d0e187` | 2024-05-17 | The old RA (rewritten) | The old RA was a Chaitin-style spill loop with no live-range splitting; the new one is a linear two-pass, block-local allocator |
| `24cb02f4f` | 2024-05-18 | IRCompaction | "New RA does not need it for correctness"; about 6% faster node.js start |
| `cb00d9171` | 2024-05-19 | DeadCodeElimination | Flag DCE already does general DCE to converge in one pass |
| `4448f84f2` | 2024-05-21 | ValueDominanceValidation | Merged into IRValidation |
| `a5b24bfe4`, `3a334c458` | 2024-06-25, 2024-07-03 | DeadContextStoreElimination (RCLSE) | Dropped, reverted, dropped again |
| `6b9293979`, `19a7b06b9` | 2024-06-03 | InlineCallOptimization, LongDivideRemovalPass | Folded into ConstProp |
| `384882744` | 2024-08-27 | DeadStoreElimination | "only really load bearing for pf/af, which is handled as a global flag opt now" |
| `10a02449b` | 2025-05-16 | RAValidation | "no reasonable way to keep this around without adding significant complexity to RA" |
| `40beef061`, `1edacf05e` | 2025-08-06, 2025-09-02 | ConstProp | Its jobs moved to the emitter (`92b66dbf1`, "describe immediate inlining in json"). The series measured about -4% (the message's confidence interval) |

The pattern: each removal moved the work to a cheaper place. Immediates moved to the generated emitters, address folding to `SelectAddressMode()` and `InlineMem()`, flag work to the dispatcher's deferred flags plus one global flag pass, and moves to the RA's preferences and post-RA merges. Nothing in the tree states a compile-time budget as a number [lead: none found].

## Invariants

- **I1.** No SSA value is used outside the block that defines it, except inline constants (`IRValidation`, `NodeIsLive.MemClear()` per block). The RA's per-block reset of `Available` depends on it. Broken: a register is read after another value was assigned to it.
- **I2.** `%0` is the invalid node and `%1` is the `IRHeader` (`ResetWorkingList()`, `IRListView::GetHeader()`).
- **I3.** The op before `EndBlock` is a block exit (`IsBlockExit()`), and a block has at most two successors.
- **I4.** SSA sources come first in an op struct, and `RAOverride` counts only the leading sources. A block reference placed before an allocated source would be handed to the RA as a value.
- **I5.** An op with `"X87": true` must be lowered by the x87 pass. The back end has no handler for it (`JITDispatch` false), and `Op_Unhandled()` has no fallback for the stack forms.
- **I6.** Any op with an observable effect (memory access that can fault, context store, exit) has `HasSideEffects`, or the flag pass's DCE may delete it when its result is unused (`EliminateDeadCode()`).
- **I7.** Every source edit goes through the emitter helpers, so `NumUses` stays exact. DCE trusts `GetUses() == 0`. IRValidation's count comparison runs only before RA, so at the pin nothing checks the counts.

## Pitfalls

- **P1. `O0` breaks x87 code.** `O0` disables the x87 pass along with the flag pass (`AddDefaultPasses()`). Any block with x87 stack ops then reaches the JIT with ops that only the pass lowers. They fall to `Op_Unhandled()`, which has no fallback for them: an assertions build reports "Unhandled IR Op", a release build silently emits nothing for them [inferred from `PassManager.cpp`, the generator's `X87` rule and `InterpreterOps::GetFallbackHandler()`]. Use `O0` only on code without x87.
- **P2. A new load or store without `HasSideEffects`.** The flag pass deletes it when its value or flags die. Seen in `4e1ad46b1`.
- **P3. Setting `PassManagerDumpIR=off` in a config and expecting `DumpIR` to dump.** `DumpIR` alone dumps after the passes, because `ReloadMetaLayer()` sets `PassManagerDumpIR` to `afteropt` only when it is unset; an explicit `off` disables dumping (section 6.5).
- **P4. Expecting validation in a release build.** Neither `IRValidation` nor the `EmitValidation` checks exist without assertions (`print_validation()`). A private build that changes IR should be tested with assertions on.
- **P5. Expecting a tie to be honoured.** `TiedSource` is a preference. If the tied register is fixed or busy, the RA picks another, and the back end must cope with a destination that differs from the source ([04](04-arm64-jit-backend.md)).
- **P6. Constant pooling across blocks.** `Constant()` returns a pooled node only within the current block. A pass that creates constants after `SetCurrentCodeBlock()` gets fresh nodes, which is correct but costs registers.
- **P7. Named destinations without side effects.** The generator asserts on them. Copying an existing multi-destination op and dropping `HasSideEffects` fails the build.

## How to change it

To add an IR op (private builds only):
1. **Define it.** Add the signature to the right class in `FEXCore/Source/Interface/IR/IR.json`, with `DestSize`, `Desc`, and `HasSideEffects` if it touches memory, the context or control flow. Add `Inline` rules for sources that can be immediates, `TiedSource` if the ARM instruction is destructive, and `ImplicitFlagClobber` if the lowering clobbers NZCV.
2. **Lower it.** Add `DEF_OP(Name)` to the back end ([04](04-arm64-jit-backend.md)). The generated dispatch list makes it reachable.
3. **Teach the flag pass.** If it reads or writes NZCV, PF or AF, add it to `ClassifyConst()` in `RedundantFlagCalculationElimination.cpp`. An op the pass does not know is treated as flag-neutral, so its flag reads and writes are ignored [inferred from `FlagInfo::Trivial()`].
4. **Emit it** from the dispatcher ([02](02-frontend-and-opcode-dispatcher.md)).
5. **Test it.** Add an InstructionCountCI entry that shows the code.

Exemplars:
- `89a13cd5f` (AVX-VNNI) for a new vector op end to end;
- `4e1ad46b1` for a change of op properties with InstructionCountCI updates;
- `f0a434c16` ("IR: inline as we go") for a generator change, with `92b66dbf1` for the IR.json side.

To add a pass: create it under `FEXCore/Source/Interface/IR/Passes/`, add it to `FEXCore/Source/CMakeLists.txt`, and insert it in `AddDefaultPasses()`. Before RA it may assume SSA with use counts; after RA it must preserve the register immediates.

## How to check

- With assertions on, `IRValidation` runs on every compile.
- Dump with `PassManagerDumpIR=beforeopt,afteropt` (or `afterpass`) and `DumpIR=<folder>` (section 6.5).
- The InstructionCountCI JSON files under `unittests/InstructionCountCI/` pin the code after all passes. The `FEXOpt` folder holds multi-instruction cases (for example `unittests/InstructionCountCI/FEXOpt/MultiInst_TSO.json`) that exercise the flag pass and the RA merges.
- `unittests/ASM/` and `unittests/32Bit_ASM/` check behaviour. `unittests/ASM/X87/` and `unittests/ASM/X87_F64/` guard the x87 pass.
- The CMake target `instcountci_tests` runs the code-size checks.

## In flux at the pin

- **The x87 pass.** It had a cleanup series in July 2026 (`6d4c80adf`, `56dd47052` and others) and the tag-word fixes in September 2026.
- **Guest loads.** They have been `HasSideEffects` only since `4e1ad46b1` (29 October 2026). Older private patches that add load ops need the same flag.
- **Block terminators.** `Syscall` and `ThreadRemoveCodeEntry` became dispatcher-jumping terminators in September 2026 (`229151f87`, `4b418a81a`).
- **The per-instruction register-cache flush** in `GenerateIR()` ([02](02-frontend-and-opcode-dispatcher.md)) is described as a workaround for RA code quality with tied registers. Expect RA and dispatcher changes to move together.

## Terms

- **SRA (static register allocation):** guest GPRs, XMMs, PF and AF live in fixed host registers (`GPRFixed`, `FPRFixed`). They are reached with `LoadRegister` and `StoreRegister`.
- **Block-local SSA:** every value is defined and used inside one IR block.
- **Inline constant:** an `InlineConstant` node the back end encodes as an immediate. It takes no register.
- **Kill bit:** bit 30 of a source reference, set on a value's last use by the RA's backward pass.
- **Furthest-first:** spill the value whose next use is farthest away.
- **Rematerialise:** re-emit a `Constant` instead of filling it from a spill slot.
- **Fragment exit:** an op that leaves the compiled function (`ExitFunction`, `Break`, `Syscall`, `CPUID`, `ThreadRemoveCodeEntry`).

## Not covered

- How each op is lowered to ARM64, the register spans per class and the call-return stack: [04](04-arm64-jit-backend.md).
- The meaning of the F80 and F64 ops and the flag ops in x86 terms: [05](05-flags-x87-and-vectors.md).
- How the disk cache patches `ConstPad` constants and relocations: [07](07-code-cache-and-performance.md).
- The full list of ops. Read `FEXCore/Source/Interface/IR/IR.json`.

<!-- anchors-ignore: IRDefines.inc IRDefines_Dispatch.inc | build outputs, written into the build directory by FEXCore/Source/CMakeLists.txt -->

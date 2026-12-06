# expert/fex, link 13: FEX's decoder tail, its IR, the emitter and the pass pipeline

> **Slice:** `expert-fex-link13-03` · **Prefix:** `VW` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 13 of 13 data lines (as staged: 29 of 30)

These sections describe how FEX (upstream main at the pin `efe2bb7`, FEX-2611 + 149 commits) turns decoded x86 into a block-local SSA IR and runs only three passes over it; the chain so far holds none of this, only the presets that switch Multiblock and TSO (D17.21) and Multiblock's measured cost on another phone (D7.7). The facts that matter for the Fold 7: Multiblock and MaxInst are code-generation options (a preset switch changes the code FEX makes), every dated correctness fix named here (decoder fault order, the syscall terminator, guest loads kept by DCE, the x87 tag word) is already in FEX-2611 and so in GameNative's 2611-gn builds, and IR dumping needs only `DumpIR`. One small correction: the report's "about 440 ops" is 445 at the pin.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How to change it | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "How to change it" | VWD1, VWD2, VWD3 | D17.21 (Multiblock per preset) |
| How to check | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "How to check" | VWD4, VWD5, VWD6 | — |
| In flux at the pin | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "In flux at the pin" | VWD7, VWD8, VWD9 | — |
| Terms | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "Terms" | VWD10, VWD11 | — |
| Not covered | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "Not covered" | nothing new: pointers to files 04–07 and 09 | — |
| 1. The model in one screen | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 1 | VWD12, VWD13, VWD14, VWD15 | — |
| 2. Map | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 2 | VWD13 (IR.json's size); the rest is nothing new: a file map with line counts | — |
| 3.1 An op definition | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 3.1 | VWD16 | — |
| 3.2 What the generator writes | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 3.2 | VWD17 | — |
| 4. The emitter | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 4 | VWD18, VWD19 | — |
| 5. The in-memory form | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 5 | VWD20 | — |
| 6. The passes, in run order | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6 | VWD14 (the order and when each runs) | — |
| 6.1 x87 stack lowering | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6.1 | VWD21, VWD22, VWD23 | — |
| 6.2 Dead flags, dead code, branch folding and parity | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6.2 | VWD24, VWD25 | — |
| 6.3 Register allocation | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6.3 | VWD26 | — |
| 6.4 Post-RA merges (TryPostRAMerge()) | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6.4 | VWD27 | — |
| 6.5 Validation and dumping | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6.5 | VWD28, VWD29 | — |
| 7. Why the IR is this small | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 7 | VWD30 | — |
| Invariants | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), "Invariants" | nothing new: I1–I7 restate VWD12, VWD15, VWD17, VWD21, VWD25 and VWD28 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VWD3 | Adding an x86 instruction to FEX takes a row in `FEXCore/Source/Interface/Core/X86Tables/`, a handler bound in `OpcodeDispatcher/*Tables.h` (for VEX in both the AVX128 and AVX256 tables of `VEXTables.cpp`), a CPUID gate in `CPUID.cpp` for a new extension, and ASM plus InstructionCountCI tests; FEX's end-to-end example is commit `89a13cd5f` ("AVX-VNNI"). FEX accepts no AI-written code, so such a change is for private builds only. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "How to change it" | link 13; fits C4.2 and C13.5 (no translator work of ours): the path exists only for a private diagnostic build |
| VWD4 | FEX's tests are CMake targets: `asm_tests` and `64bit_asm_tests` (`unittests/ASM/`), `32bit_asm_tests` (`unittests/32Bit_ASM/`), `instcountci_tests` and `instcountci_update_tests` (`unittests/InstructionCountCI/`, which pin the exact ARM64 output per table and host-feature set). Read in those folders' `CMakeLists.txt` at `efe2bb7`. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "How to check" | link 13; how a private FEX build for the phone would be checked before a run |
| VWD9 | FEX's `ContextImpl::GenerateIR()` (`FEXCore/Source/Interface/Core/Core.cpp`, `efe2bb7`) flushes the register cache after each guest instruction; its comment calls this a heuristic to make the register cache less aggressive for the current register allocator. | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "In flux at the pin" | link 13; a known code-quality limit of the FEX the phone runs; expect it to change with RA work after FEX-2611 |
| VWD10 | FEX's `OpDispatchBuilder` keeps guest state inside one block in a register cache of 64 slots (`Ref Value[64]`, `Ref LastDef[64]` in `OpcodeDispatcher.h`), and at block boundaries the host carry holds the inverse of x86 CF (`const bool CFInvertedABI {true}`). | [doc] | src | [expert/fex/02](../../expert/fex/02-frontend-and-opcode-dispatcher.md), "Terms" | link 13; context for reading FEX IR dumps from the phone |
| VWD12 | FEX's IR is SSA local to one block: no value is live across a block boundary, guest state crosses only through static host registers (`LoadRegister`/`StoreRegister`) or the context, and phi nodes were removed in `e6db2d0b9` (5 Sep 2023). `IRValidation` checks it by clearing its live set per block (`NodeIsLive.MemClear()`). | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 1 | link 13; the property the register allocator rests on (VWD26) |
| VWD13 | FEX's `FEXCore/Source/Interface/IR/IR.json` (3,467 lines at `efe2bb7`) defines 445 IR ops in 14 classes (Misc, Branch, Moves, StaticRA, Memory, Atomic, ALU, VectorScalar, Vector, Conv, Crypto, F64, F80, Backend) and 28 `IRTypes`; `FEXCore/Scripts/json_ir_generator.py` turns it into C++ at build time. The report says "about 440". | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 1 | link 13; size of the IR an IR dump from the phone would show |
| VWD15 | FEX's IR emitter keeps a pool of 32 constants per block (`ConstantData Constants[32]` in `IREmitter.h`, `efe2bb7`), inlines immediates by the per-source `Inline` rule of IR.json, and does no common-subexpression elimination. | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 1 | link 13; constants are not shared across blocks |
| VWD16 | In FEX's IR.json an op with named destinations (for example `XGetBV`'s `$EAX, $EDX`) must have `HasSideEffects`, which `json_ir_generator.py` asserts ("SSA hard"); 43 op definitions carry `"X87": true`, which implies no back-end dispatch. Counted and read at `efe2bb7`. | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 3.1 | link 13; the x87 ops exist only until the x87 pass lowers them (VWD21) |
| VWD20 | In FEX's IR (`IR.h`, `RegisterAllocationData.h`, `efe2bb7`) a node reference is a 32-bit offset whose bit 31 marks an immediate (after RA, the raw register) and bit 30 the RA's kill flag; `PhysicalRegister` packs a 5-bit register and a 3-bit class into one byte. An SSA number is the node's allocation index, never compacted since `24cb02f4f` removed IR compaction. | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 5 | link 13; how to read `%ID` and register names in a FEX IR dump |
| VWD24 | FEX's flag pass (`DeadFlagCalculationEliminination::Run()`, `RedundantFlagCalculationElimination.cpp`) is FEX's only general dead-code pass since `cb00d9171` (19 May 2024): it walks each block backwards, removes ops with no uses and no side effects, rewrites flag writers whose flags are dead (for example `AddWithFlags` to `Add`), treats exits other than `Jump` and `CondJump` as reading every flag, and iterates over predecessors only when a block's live-in flags change. | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6.2 | link 13; where x86 flag cost goes away under FEX |
| VWD26 | FEX's register allocator (`ConstrainedRAPass`, rewritten in `725d0e187`, 17 May 2024) is block-local and two-pass: a backward pass sets kill bits and static-register preferences, a forward pass assigns registers and spills furthest-first, adding 100000 to the next-use distance of anything that is not a rematerialisable constant (`RegisterAllocationPass.cpp`, `efe2bb7`); spill slots are not coloured. | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6.3 | link 13; register pressure inside one block shows as spills in FEX's code |
| VWD27 | After allocation FEX merges adjacent `Push` ops into `PushTwo` and `Pop` into `PopTwo` (`6ad7392cd`, May 2025), drops the upper half of a divide that is only a sign or zero extension, folds `XGetBV` with a constant function to constants when `CPUIDEmu` reports constant data (`d4eb4ef59`), and removes 32-bit moves consumed at once by the next op (`TryPostRAMerge()`). | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 6.4 | link 13; the only peepholes after RA |
| VWD30 | FEX removed passes from 2022 to 2025, by `git log` at `efe2bb7`: static RA (`441d7205e`, 21 Nov 2022), phis (`e6db2d0b9`, 5 Sep 2023), the old RA (`725d0e187`, 17 May 2024), IR compaction (`24cb02f4f`, 18 May 2024, "speeds up node.js start time by ~6%"), general DCE merged into flag DCE (`cb00d9171`, 19 May 2024), dead-store elimination (`384882744`, 27 Aug 2024), RA validation (`10a02449b`, 16 May 2025) and ConstProp (`40beef061`, 6 Aug 2025: "-3.97603% +/- 0.254656%" at 95% confidence for the series, the message not naming the measure; file removed `1edacf05e`, 2 Sep 2025). | [doc] | src | [expert/fex/03](../../expert/fex/03-ir-and-passes.md), section 7 | link 13; FEX trades IR optimisation for compile time, which is stutter on first run (VWD2) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VWO2 | Whether any GameNative FEXCore preset sets `X87ReducedPrecision` | Read GameNative's preset table at `14c5905` (v1.4.1) for `FEX_X87REDUCEDPRECISION` | desk | Whether x87 code in the game runs at reduced precision by default (VWD22) |

## Corrections found

- expert/fex/03, section 1, says IR.json "declares about 440 ops"; at `efe2bb7` it holds 445 op definitions (VWD13). A rounding, not an error of substance.

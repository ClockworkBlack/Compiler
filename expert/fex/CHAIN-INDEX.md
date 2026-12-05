# Chain index: expert/fex

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 13; cited by the chain: 0; not cited: 13.
- Sections: 255; in the chain: 0; not cited yet: 255.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/fex`): 247 ready to fold in, 0 need a label first, 8 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-tree-build-config.md`: FEX: the source tree, the build and the configuration system
- `02-frontend-and-opcode-dispatcher.md`: FEX: the front end (decoder) and the opcode dispatcher
- `03-ir-and-passes.md`: FEX: the IR, its emitter and the pass pipeline
- `04-arm64-jit-backend.md`: FEX's ARM64 back end: from IR to host code, the dispatcher and the block caches
- `05-flags-x87-and-vectors.md`: FEX flags, x87 and vectors: EFLAGS on NZCV, the two x87 engines, SSE to AVX2, and what CPUID tells the guest
- `06-memory-model-tso-smc-signals.md`: FEX memory model, self-modifying code and signals: TSO, atomics, invalidation, faults, threads
- `07-code-cache-and-performance.md`: FEX code caches and performance: what is cached, what it costs, how to measure
- `08-linux-usermode.md`: FEX on Linux: the loader, the server, system calls, files, threads and thunks
- `09-wine-arm64ec-and-wow64.md`: FEX under Wine: the ARM64EC and WOW64 modules
- `10-testing-and-debugging.md`: FEX testing and debugging: the suites, the switches, and how to corner a bug
- `11-bleeding-edge-2026.md`: FEX in 2026: what landed, what is open, and what a FEX-2611 build lacks
- `12-recipes-and-pitfalls.md`: How FEX's developers make changes, and the bugs they fix
- `README.md`: FEX: index

## Files

### 01-tree-build-config.md

- **Title:** FEX: the source tree, the build and the configuration system
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| · External code (.gitmodules and vendored) | **not cited yet** |
| · The documentation, and what each file gives you | **not cited yet** |
| 3. The build | **not cited yet** |
| · 3.1 Requirements (CMakeLists.txt) | **not cited yet** |
| · 3.2 Every option() and cache variable at the pin | **not cited yet** |
| · 3.3 Windows modules (ARM64EC and WOW64) | **not cited yet** |
| · 3.4 What is generated at build time | **not cited yet** |
| 4. Memory allocation rules | **not cited yet** |
| 5. The configuration system | **not cited yet** |
| · 5.1 Declaring an option | **not cited yet** |
| · 5.2 Layers and precedence | **not cited yet** |
| · 5.3 Where the files live | **not cited yet** |
| · 5.4 How values are parsed | **not cited yet** |
| · 5.5 Every option at the pin | **not cited yet** |
| 6. Host feature detection | **not cited yet** |
| 7. The core's public interface | **not cited yet** |
| 8. Releases and versions | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 02-frontend-and-opcode-dispatcher.md

- **Title:** FEX: the front end (decoder) and the opcode dispatcher
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. Decoding | **not cited yet** |
| · 3.1 The tables | **not cited yet** |
| · 3.2 One instruction: DecodeInstructionImpl() | **not cited yet** |
| · 3.3 Blocks and multiblocks: DecodeLoop() | **not cited yet** |
| 4. The opcode dispatcher | **not cited yet** |
| · 4.1 The translation loop | **not cited yet** |
| · 4.2 The register cache and block boundaries | **not cited yet** |
| · 4.3 Operands, sizes and addressing | **not cited yet** |
| · 4.4 Choosing TSO ordering per access | **not cited yet** |
| · 4.5 Flags, as the dispatcher produces them | **not cited yet** |
| · 4.6 Control flow and special instructions | **not cited yet** |
| · 4.7 Strings, locks, x87 and vectors: which file | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 03-ir-and-passes.md

- **Title:** FEX: the IR, its emitter and the pass pipeline
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The IR definition and its generator | **not cited yet** |
| · 3.1 An op definition | **not cited yet** |
| · 3.2 What the generator writes | **not cited yet** |
| 4. The emitter | **not cited yet** |
| 5. The in-memory form | **not cited yet** |
| 6. The passes, in run order | **not cited yet** |
| · 6.1 x87 stack lowering | **not cited yet** |
| · 6.2 Dead flags, dead code, branch folding and parity | **not cited yet** |
| · 6.3 Register allocation | **not cited yet** |
| · 6.4 Post-RA merges (TryPostRAMerge()) | **not cited yet** |
| · 6.5 Validation and dumping | **not cited yet** |
| 7. Why the IR is this small | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 04-arm64-jit-backend.md

- **Title:** FEX's ARM64 back end: from IR to host code, the dispatcher and the block caches
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. From IR to machine code | **not cited yet** |
| 4. Registers: the static mapping, temporaries and the allocator's pool | **not cited yet** |
| 5. Calls out of generated code | **not cited yet** |
| 6. The dispatcher, the block caches and block linking | **not cited yet** |
| 7. Code buffers | **not cited yet** |
| 8. The emitter (CodeEmitter/) | **not cited yet** |
| 9. Relocations | **not cited yet** |
| 10. Thread state the generated code reads | **not cited yet** |
| 11. Exits, multiblock regions, thunks and suspension | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 05-flags-x87-and-vectors.md

- **Title:** FEX flags, x87 and vectors: EFLAGS on NZCV, the two x87 engines, SSE to AVX2, and what CPUID tells the guest
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The carry inversion | **not cited yet** |
| 4. Parity, auxiliary carry and the flag extensions | **not cited yet** |
| 5. x87: two engines, chosen at decode time | **not cited yet** |
| 6. SSE, AVX and AVX2: NEON, SVE256 or 128-bit pairs | **not cited yet** |
| 7. MXCSR, FPCR, NaN and denormals | **not cited yet** |
| 8. Crypto, bit manipulation and other extensions | **not cited yet** |
| 9. What CPUID tells the guest | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 06-memory-model-tso-smc-signals.md

- **Title:** FEX memory model, self-modifying code and signals: TSO, atomics, invalidation, faults, threads
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. TSO: the options and what each controls | **not cited yet** |
| 4. TSO: the generated code | **not cited yet** |
| 5. Unaligned atomics: fault and back-patch | **not cited yet** |
| 6. LOCK-prefixed instructions and other atomics | **not cited yet** |
| 7. Self-modifying code | **not cited yet** |
| 8. Faults and signals in generated code | **not cited yet** |
| 9. Threads | **not cited yet** |
| 10. 32-bit guests: the address space | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 07-code-cache-and-performance.md

- **Title:** FEX code caches and performance: what is cached, what it costs, how to measure
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The compile path and where the caches sit | **not cited yet** |
| 4. The disk cache | **not cited yet** |
| · 4.1 Buckets: what invalidates everything at once | **not cited yet** |
| · 4.2 Keys: what identifies one block | **not cited yet** |
| · 4.3 Hits: relocation and patching | **not cited yet** |
| · 4.4 Stores: what is not cached | **not cited yet** |
| · 4.5 Memory, mapping and Wine | **not cited yet** |
| 5. The AOT code cache and code maps | **not cited yet** |
| 6. Lookup, linking and indirect branches | **not cited yet** |
| 7. Other costs the code makes visible | **not cited yet** |
| 8. Profiling facilities | **not cited yet** |
| 9. Options that trade accuracy for speed | **not cited yet** |
| 10. Judging a code-generation change | **not cited yet** |
| 11. What is specific to the phone's CPU family | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 08-linux-usermode.md

- **Title:** FEX on Linux: the loader, the server, system calls, files, threads and thunks
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. How a guest program starts | **not cited yet** |
| 4. FEXServer and the client | **not cited yet** |
| 5. The root filesystem and emulated files | **not cited yet** |
| 6. The system-call layer | **not cited yet** |
| 7. Memory: the 32-bit address space, VMA tracking and self-modifying code | **not cited yet** |
| 8. Threads, fork, clone and exec | **not cited yet** |
| 9. Signals and seccomp at the Linux level | **not cited yet** |
| 10. Thunks: forwarding a guest library to the host | **not cited yet** |
| 11. The vDSO and the gdb stub | **not cited yet** |
| 12. The helper tools | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 09-wine-arm64ec-and-wow64.md

- **Title:** FEX under Wine: the ARM64EC and WOW64 modules
- **Labels used:** [F7] [other] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. ARM64EC: one process, two instruction sets | **not cited yet** |
| 4. The translator interface: every export | **not cited yet** |
| 5. WOW64: running 32-bit threads | **not cited yet** |
| 6. Configuration under Wine | **not cited yet** |
| 7. TSO on Windows | **not cited yet** |
| 8. Exceptions, contexts, suspension | **not cited yet** |
| 9. Self-modifying code and image tracking | **not cited yet** |
| 10. Memory | **not cited yet** |
| 11. CPU features, statistics and logging | **not cited yet** |
| 12. The unix-side library and wine_builtin.bin | **not cited yet** |
| 13. Build, install, and how a launcher picks FEX | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 10-testing-and-debugging.md

- **Title:** FEX testing and debugging: the suites, the switches, and how to corner a bug
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. The assembly tests: format and harness | **not cited yet** |
| 4. What the assembly runs vary, and what they cannot catch | **not cited yet** |
| 5. Instruction-count CI | **not cited yet** |
| 6. Whole-program and external suites | **not cited yet** |
| 7. The runners: known failures, disabled tests, flakes | **not cited yet** |
| 8. CI: workflows and hosts | **not cited yet** |
| 9. The debugging switches | **not cited yet** |
| 10. Locating a bug by layer | **not cited yet** |
| 11. Debugging under Wine on the phone | **not cited yet** |
| 12. Bisecting between monthly releases | **not cited yet** |
| 13. A bug report FEX can act on, and a reproducer in FEX's format | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 11-bleeding-edge-2026.md

- **Title:** FEX in 2026: what landed, what is open, and what a FEX-2611 build lacks
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map | **not cited yet** |
| 3. What landed in 2026, by theme | **not cited yet** |
| · 3.1 The AOT code cache and image tracking (December 2025 to August 2026) | **not cited yet** |
| · 3.2 The disk cache (August to November 2026) | **not cited yet** |
| · 3.3 ARM64EC and WOW64 | **not cited yet** |
| · 3.4 TSO and volatile metadata | **not cited yet** |
| · 3.5 x87 | **not cited yet** |
| · 3.6 Vectors, SVE and new x86 extensions | **not cited yet** |
| · 3.7 Memory use | **not cited yet** |
| · 3.8 Threads and locks | **not cited yet** |
| · 3.9 CPU-specific work, Oryon included | **not cited yet** |
| · 3.10 Debugging features in the core | **not cited yet** |
| · 3.11 Removals | **not cited yet** |
| 4. The monthly releases | **not cited yet** |
| 5. From FEX-2611 to the pin | **not cited yet** |
| 6. The launcher's own build of FEX-2611 | **not cited yet** |
| 7. Open at the pin | **not cited yet** |
| 8. Who works on what | **not cited yet** |
| 9. What to watch on the phone's path | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### 12-recipes-and-pitfalls.md

- **Title:** How FEX's developers make changes, and the bugs they fix
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet** |
| 2. Map: kind of change → files → tests → exemplar | **not cited yet** |
| 3. Walk-throughs | **not cited yet** |
| · 3.1 Supporting a new instruction: SERIALIZE (f256d97dd, 19 Oct 2026, and bfad5d692, 9 Nov) | **not cited yet** |
| · 3.2 Fixing a decode: repne bsf and repne bsr (059a623b4, 11 Nov 2026) | **not cited yet** |
| · 3.3 Fixing a flags bug: SHLD by the operand size (6646a5cc7, 25 Aug 2026) | **not cited yet** |
| · 3.4 Adding a configuration option: HideHybrid (8bfa6b817, 1 Feb 2026; merge 217d039bb, #5277) | **not cited yet** |
| · 3.5 Adding an IR op: VXar (9d3c38866, 12 Jul 2026) | **not cited yet** |
| · 3.6 Changing an IR op's properties: guest loads kept (4e1ad46b1, 29 Oct 2026; merge 46acbde3c, #6074) | **not cited yet** |
| · 3.7 Changing code generation: SHUFPS with one source (604f0188f and 257703d10, 25 Nov 2026; merge 2498816b3, #6169) | **not cited yet** |
| · 3.8 Adding an assembly test: single-source SHUFPS (b5a4954f2, 26 Nov 2026) | **not cited yet** |
| · 3.9 A Windows-module fix: WOW64 syscall results (07a51e7f6, 20 Nov 2026) | **not cited yet** |
| · 3.10 A syscall fix: 32-bit ftruncate (c7b6231cd, 26 Feb 2026) | **not cited yet** |
| 4. A taxonomy of real fixes, 2025–2026 | **not cited yet** |
| 5. Checklist: a private FEX patch for the owner's build | **not cited yet** |
| 6. Checklist: the facts for an upstream bug report the owner writes | **not cited yet** |
| Invariants | **not cited yet** |
| Pitfalls | **not cited yet** |
| How to change it | **not cited yet** |
| How to check | **not cited yet** |
| In flux at the pin | **not cited yet** |
| Terms | **not cited yet** |
| Not covered | **not cited yet** |

### README.md

- **Title:** FEX: index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The files | **not cited yet** |
| By symptom on the phone | **not cited yet** |
| Facts that hold across the folder | **not cited yet** |
| How these files were checked | **not cited yet** |

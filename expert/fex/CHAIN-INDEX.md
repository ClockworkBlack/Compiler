# Chain index: expert/fex

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 13; cited by the chain: 0; not cited: 13.
- Sections: 255; in the chain: 0; not cited yet: 255.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/fex`): 0 ready to fold in, 0 need a label first, 255 staged in `chain-inbox/` (read, waiting to be folded in), 0 hold nothing to fold in.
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
| 1. The model in one screen | **not cited yet**; staged as VUD1 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-01 |
| · External code (.gitmodules and vendored) | **not cited yet**; staged as expert-fex-link13-01 |
| · The documentation, and what each file gives you | **not cited yet**; staged as expert-fex-link13-01 |
| 3. The build | **not cited yet**; staged as VUD2, VUD3, VUD4 |
| · 3.1 Requirements (CMakeLists.txt) | **not cited yet**; staged as VUD2 |
| · 3.2 Every option() and cache variable at the pin | **not cited yet**; staged as VUD2 |
| · 3.3 Windows modules (ARM64EC and WOW64) | **not cited yet**; staged as VUD3 |
| · 3.4 What is generated at build time | **not cited yet**; staged as VUD4 |
| 4. Memory allocation rules | **not cited yet**; staged as expert-fex-link13-01 |
| 5. The configuration system | **not cited yet**; staged as VUD10, VUD11, VUD12, VUD5 … |
| · 5.1 Declaring an option | **not cited yet**; staged as VUD5 |
| · 5.2 Layers and precedence | **not cited yet**; staged as VUD6, VUD7 |
| · 5.3 Where the files live | **not cited yet**; staged as VUD8, VUD9 |
| · 5.4 How values are parsed | **not cited yet**; staged as VUD10, VUD11 |
| · 5.5 Every option at the pin | **not cited yet**; staged as VUD12 |
| 6. Host feature detection | **not cited yet**; staged as VUD13, VUD14 |
| 7. The core's public interface | **not cited yet**; staged as expert-fex-link13-01 |
| 8. Releases and versions | **not cited yet**; staged as VUD15, VUD16 |
| Invariants | **not cited yet**; staged as VUD6 |
| Pitfalls | **not cited yet**; staged as VUD7 |
| How to change it | **not cited yet**; staged as expert-fex-link13-02 |
| How to check | **not cited yet**; staged as expert-fex-link13-02 |
| In flux at the pin | **not cited yet**; staged as VVD1 |
| Terms | **not cited yet**; staged as expert-fex-link13-02 |
| Not covered | **not cited yet**; staged as expert-fex-link13-02 |

### 02-frontend-and-opcode-dispatcher.md

- **Title:** FEX: the front end (decoder) and the opcode dispatcher
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VVD2 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-02 |
| 3. Decoding | **not cited yet**; staged as VVD3, VVD4, VVD5, expert-fex-link13-02 |
| · 3.1 The tables | **not cited yet**; staged as expert-fex-link13-02 |
| · 3.2 One instruction: DecodeInstructionImpl() | **not cited yet**; staged as VVD3 |
| · 3.3 Blocks and multiblocks: DecodeLoop() | **not cited yet**; staged as VVD4, VVD5 |
| 4. The opcode dispatcher | **not cited yet**; staged as VVD10, VVD11, VVD12, VVD13 … |
| · 4.1 The translation loop | **not cited yet**; staged as VVD6 |
| · 4.2 The register cache and block boundaries | **not cited yet**; staged as expert-fex-link13-02 |
| · 4.3 Operands, sizes and addressing | **not cited yet**; staged as VVD8 |
| · 4.4 Choosing TSO ordering per access | **not cited yet**; staged as VVD7, VVD8, VVD9 |
| · 4.5 Flags, as the dispatcher produces them | **not cited yet**; staged as expert-fex-link13-02 |
| · 4.6 Control flow and special instructions | **not cited yet**; staged as VVD10, VVD11, VVD12 |
| · 4.7 Strings, locks, x87 and vectors: which file | **not cited yet**; staged as VVD13, VVD14 |
| Invariants | **not cited yet**; staged as VVD15, VVD4 |
| Pitfalls | **not cited yet**; staged as VVD8 |
| How to change it | **not cited yet**; staged as VWD1, VWD2, VWD3 |
| How to check | **not cited yet**; staged as VWD4, VWD5, VWD6 |
| In flux at the pin | **not cited yet**; staged as VWD7, VWD8, VWD9 |
| Terms | **not cited yet**; staged as VWD10, VWD11 |
| Not covered | **not cited yet**; staged as expert-fex-link13-03 |

### 03-ir-and-passes.md

- **Title:** FEX: the IR, its emitter and the pass pipeline
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VWD12, VWD13, VWD14, VWD15 |
| 2. Map | **not cited yet**; staged as VWD13 |
| 3. The IR definition and its generator | **not cited yet**; staged as VWD16, VWD17 |
| · 3.1 An op definition | **not cited yet**; staged as VWD16 |
| · 3.2 What the generator writes | **not cited yet**; staged as VWD17 |
| 4. The emitter | **not cited yet**; staged as VWD18, VWD19 |
| 5. The in-memory form | **not cited yet**; staged as VWD20 |
| 6. The passes, in run order | **not cited yet**; staged as VWD14, VWD21, VWD22, VWD23 … |
| · 6.1 x87 stack lowering | **not cited yet**; staged as VWD14, VWD21, VWD22, VWD23 |
| · 6.2 Dead flags, dead code, branch folding and parity | **not cited yet**; staged as VWD14, VWD24, VWD25 |
| · 6.3 Register allocation | **not cited yet**; staged as VWD14, VWD26 |
| · 6.4 Post-RA merges (TryPostRAMerge()) | **not cited yet**; staged as VWD14, VWD27 |
| · 6.5 Validation and dumping | **not cited yet**; staged as VWD14, VWD28, VWD29 |
| 7. Why the IR is this small | **not cited yet**; staged as VWD30 |
| Invariants | **not cited yet**; staged as VWD12 |
| Pitfalls | **not cited yet**; staged as VXD1, VXD2 |
| How to change it | **not cited yet**; staged as VXD3 |
| How to check | **not cited yet**; staged as VXD4 |
| In flux at the pin | **not cited yet**; staged as VXD5 |
| Terms | **not cited yet**; staged as VWD10 |
| Not covered | **not cited yet**; staged as expert-fex-link13-04 |

### 04-arm64-jit-backend.md

- **Title:** FEX's ARM64 back end: from IR to host code, the dispatcher and the block caches
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VXD6 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-04 |
| 3. From IR to machine code | **not cited yet**; staged as VXD7, VXD8 |
| 4. Registers: the static mapping, temporaries and the allocator's pool | **not cited yet**; staged as VXD10, VXD11, VXD9 |
| 5. Calls out of generated code | **not cited yet**; staged as VXD12, VXD13, VXD14, VXD15 |
| 6. The dispatcher, the block caches and block linking | **not cited yet**; staged as VXD16, VXD17, VXD18, VXD19 |
| 7. Code buffers | **not cited yet**; staged as VXD20, VXD21, VXD22 |
| 8. The emitter (CodeEmitter/) | **not cited yet**; staged as VXD23, VXD24 |
| 9. Relocations | **not cited yet**; staged as VXD25 |
| 10. Thread state the generated code reads | **not cited yet**; staged as VXD26 |
| 11. Exits, multiblock regions, thunks and suspension | **not cited yet**; staged as VXD27, VXD28 |
| Invariants | **not cited yet**; staged as VXD29 |
| Pitfalls | **not cited yet**; staged as VXD30, VXD31, VXD32 |
| How to change it | **not cited yet**; staged as VYD1 |
| How to check | **not cited yet**; staged as VYD2, VYD3 |
| In flux at the pin | **not cited yet**; staged as VXD13 |
| Terms | **not cited yet**; staged as expert-fex-link13-05 |
| Not covered | **not cited yet**; staged as VYO1 |

### 05-flags-x87-and-vectors.md

- **Title:** FEX flags, x87 and vectors: EFLAGS on NZCV, the two x87 engines, SSE to AVX2, and what CPUID tells the guest
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VYD4 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-05 |
| 3. The carry inversion | **not cited yet**; staged as VYD5 |
| 4. Parity, auxiliary carry and the flag extensions | **not cited yet**; staged as VYD6, VYD7 |
| 5. x87: two engines, chosen at decode time | **not cited yet**; staged as VYD10, VYD11, VYD8, VYD9 |
| 6. SSE, AVX and AVX2: NEON, SVE256 or 128-bit pairs | **not cited yet**; staged as VYD12, VYD13, VYD14, VYD15 |
| 7. MXCSR, FPCR, NaN and denormals | **not cited yet**; staged as VYD16, VYD17, VYD18 |
| 8. Crypto, bit manipulation and other extensions | **not cited yet**; staged as VYD19, VYD20, VYD21 |
| 9. What CPUID tells the guest | **not cited yet**; staged as VYD22, VYD23, VYD24, VYD25 … |
| Invariants | **not cited yet**; staged as VYD27 |
| Pitfalls | **not cited yet**; staged as VYD28, VYD29 |
| How to change it | **not cited yet**; staged as VYD8 |
| How to check | **not cited yet**; staged as VYD30 |
| In flux at the pin | **not cited yet**; staged as VYD31 |
| Terms | **not cited yet**; staged as expert-fex-link13-06 |
| Not covered | **not cited yet**; staged as expert-fex-link13-06 |

### 06-memory-model-tso-smc-signals.md

- **Title:** FEX memory model, self-modifying code and signals: TSO, atomics, invalidation, faults, threads
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as VZD1 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-06 |
| 3. TSO: the options and what each controls | **not cited yet**; staged as VZD2, VZD3, VZD4, VZD5 … |
| 4. TSO: the generated code | **not cited yet**; staged as VZD7, VZD8 |
| 5. Unaligned atomics: fault and back-patch | **not cited yet**; staged as VZD10, VZD11, VZD12, VZD9 |
| 6. LOCK-prefixed instructions and other atomics | **not cited yet**; staged as VZD13 |
| 7. Self-modifying code | **not cited yet**; staged as VZD14, VZD15, VZD16 |
| 8. Faults and signals in generated code | **not cited yet**; staged as VZD17, VZD18, VZD19 |
| 9. Threads | **not cited yet**; staged as VZD20 |
| 10. 32-bit guests: the address space | **not cited yet**; staged as VZD21, VZD22 |
| Invariants | **not cited yet**; staged as VZD23 |
| Pitfalls | **not cited yet**; staged as VZD24, VZD25 |
| How to change it | **not cited yet**; staged as VZD2 |
| How to check | **not cited yet**; staged as VZD26 |
| In flux at the pin | **not cited yet**; staged as VZD11 |
| Terms | **not cited yet**; staged as VZD1 |
| Not covered | **not cited yet**; staged as expert-fex-link13-06 |

### 07-code-cache-and-performance.md

- **Title:** FEX code caches and performance: what is cached, what it costs, how to measure
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WAD1, WAD2 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-07 |
| 3. The compile path and where the caches sit | **not cited yet**; staged as WAD3 |
| 4. The disk cache | **not cited yet**; staged as WAD10, WAD4, WAD5, WAD6 … |
| · 4.1 Buckets: what invalidates everything at once | **not cited yet**; staged as WAD4, WAD5, WAD6 |
| · 4.2 Keys: what identifies one block | **not cited yet**; staged as WAD7 |
| · 4.3 Hits: relocation and patching | **not cited yet**; staged as WAD8 |
| · 4.4 Stores: what is not cached | **not cited yet**; staged as WAD9 |
| · 4.5 Memory, mapping and Wine | **not cited yet**; staged as WAD10 |
| 5. The AOT code cache and code maps | **not cited yet**; staged as WAD11, WAD12, WAD13, WAD14 |
| 6. Lookup, linking and indirect branches | **not cited yet**; staged as VXD17 |
| 7. Other costs the code makes visible | **not cited yet**; staged as WAD15 |
| 8. Profiling facilities | **not cited yet**; staged as WAD16, WAD17 |
| 9. Options that trade accuracy for speed | **not cited yet**; staged as WAD18 |
| 10. Judging a code-generation change | **not cited yet**; staged as WAD19, WAD20 |
| 11. What is specific to the phone's CPU family | **not cited yet**; staged as WAD21, WAD22 |
| Invariants | **not cited yet**; staged as WAD23 |
| Pitfalls | **not cited yet**; staged as WAD24, WAD25, WAD26 |
| How to change it | **not cited yet**; staged as WAD27 |
| How to check | **not cited yet**; staged as WAD28, WAD29 |
| In flux at the pin | **not cited yet**; staged as WBD1 |
| Terms | **not cited yet**; staged as expert-fex-link13-08 |
| Not covered | **not cited yet**; staged as WBO2 |

### 08-linux-usermode.md

- **Title:** FEX on Linux: the loader, the server, system calls, files, threads and thunks
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WBD2, WBD3 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-08 |
| 3. How a guest program starts | **not cited yet**; staged as WBD4, WBD5, WBD6, WBD7 |
| 4. FEXServer and the client | **not cited yet**; staged as WBD8 |
| 5. The root filesystem and emulated files | **not cited yet**; staged as WBD10, WBD11, WBD9 |
| 6. The system-call layer | **not cited yet**; staged as WBD12, WBD13, WBD14 |
| 7. Memory: the 32-bit address space, VMA tracking and self-modifying code | **not cited yet**; staged as WBD15, WBD16, WBD17 |
| 8. Threads, fork, clone and exec | **not cited yet**; staged as WBD18 |
| 9. Signals and seccomp at the Linux level | **not cited yet**; staged as WBD19, WBD20 |
| 10. Thunks: forwarding a guest library to the host | **not cited yet**; staged as WBD21, WBD22 |
| 11. The vDSO and the gdb stub | **not cited yet**; staged as VSD1, VSD2 |
| 12. The helper tools | **not cited yet**; staged as WBD23 |
| Invariants | **not cited yet**; staged as WBD12 |
| Pitfalls | **not cited yet**; staged as WBD24, WBD25 |
| How to change it | **not cited yet**; staged as expert-fex-link13-08 |
| How to check | **not cited yet**; staged as WBD26 |
| In flux at the pin | **not cited yet**; staged as WBD18 |
| Terms | **not cited yet**; staged as WCD31 |
| Not covered | **not cited yet**; staged as expert-fex-link13-09 |

### 09-wine-arm64ec-and-wow64.md

- **Title:** FEX under Wine: the ARM64EC and WOW64 modules
- **Labels used:** [F7] [other] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WCD1, WCD2 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-09 |
| 3. ARM64EC: one process, two instruction sets | **not cited yet**; staged as WCD3, WCD4 |
| 4. The translator interface: every export | **not cited yet**; staged as WCD5, WCD6 |
| 5. WOW64: running 32-bit threads | **not cited yet**; staged as WCD7, WCD8 |
| 6. Configuration under Wine | **not cited yet**; staged as WCD10, WCD11, WCD12, WCD13 … |
| 7. TSO on Windows | **not cited yet**; staged as ED21, WCD17, WCD18, WCD19 … |
| 8. Exceptions, contexts, suspension | **not cited yet**; staged as WCD24, WCD25, WCD26, WCD27 |
| 9. Self-modifying code and image tracking | **not cited yet**; staged as WCD28, WCD29, WCD30, WCD31 |
| 10. Memory | **not cited yet**; staged as WCD32, WCD33 |
| 11. CPU features, statistics and logging | **not cited yet**; staged as WCD34, WCD35, WCD36, WCD37 … |
| 12. The unix-side library and wine_builtin.bin | **not cited yet**; staged as WCD39, WCD40 |
| 13. Build, install, and how a launcher picks FEX | **not cited yet**; staged as WCD41 |
| Invariants | **not cited yet**; staged as WCD42, WCD43 |
| Pitfalls | **not cited yet**; staged as WCD44, WCD45, WCD46 |
| How to change it | **not cited yet**; staged as WCD47 |
| How to check | **not cited yet**; staged as WCD48 |
| In flux at the pin | **not cited yet**; staged as WCD8 |
| Terms | **not cited yet**; staged as expert-fex-link13-10 |
| Not covered | **not cited yet**; staged as WDO1 |

### 10-testing-and-debugging.md

- **Title:** FEX testing and debugging: the suites, the switches, and how to corner a bug
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WDD1, WDD2 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-10 |
| 3. The assembly tests: format and harness | **not cited yet**; staged as WDD3 |
| 4. What the assembly runs vary, and what they cannot catch | **not cited yet**; staged as WDD4, WDD5 |
| 5. Instruction-count CI | **not cited yet**; staged as WDD6, WDD7 |
| 6. Whole-program and external suites | **not cited yet**; staged as WDD8 |
| 7. The runners: known failures, disabled tests, flakes | **not cited yet**; staged as VRD1, VRD2, VRD3 |
| 8. CI: workflows and hosts | **not cited yet**; staged as WDD10, WDD9 |
| 9. The debugging switches | **not cited yet**; staged as WDD11, WDD12, WDD13, WDD14 … |
| 10. Locating a bug by layer | **not cited yet**; staged as WDD17 |
| 11. Debugging under Wine on the phone | **not cited yet**; staged as WDD18, WDD19 |
| 12. Bisecting between monthly releases | **not cited yet**; staged as WDD20, WDD21, WDD22 |
| 13. A bug report FEX can act on, and a reproducer in FEX's format | **not cited yet**; staged as WDD23, WDD24 |
| Invariants | **not cited yet**; staged as WDD25 |
| Pitfalls | **not cited yet**; staged as WDD26 |
| How to change it | **not cited yet**; staged as WDD27 |
| How to check | **not cited yet**; staged as expert-fex-link13-10 |
| In flux at the pin | **not cited yet**; staged as WCD26 |
| Terms | **not cited yet**; staged as VRD1 |
| Not covered | **not cited yet**; staged as WDO1 |

### 11-bleeding-edge-2026.md

- **Title:** FEX in 2026: what landed, what is open, and what a FEX-2611 build lacks
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WED1, WED2 |
| 2. Map | **not cited yet**; staged as WED3 |
| 3. What landed in 2026, by theme | **not cited yet**; staged as VTD1, VTD2, VTD3, VTD4 … |
| · 3.1 The AOT code cache and image tracking (December 2025 to August 2026) | **not cited yet**; staged as WED4 |
| · 3.2 The disk cache (August to November 2026) | **not cited yet**; staged as WED5 |
| · 3.3 ARM64EC and WOW64 | **not cited yet**; staged as WED6 |
| · 3.4 TSO and volatile metadata | **not cited yet**; staged as WED7 |
| · 3.5 x87 | **not cited yet**; staged as WED8 |
| · 3.6 Vectors, SVE and new x86 extensions | **not cited yet**; staged as VTD1, VTD2, VTD3, VTD4 |
| · 3.7 Memory use | **not cited yet**; staged as WED10, WED9 |
| · 3.8 Threads and locks | **not cited yet**; staged as WED11 |
| · 3.9 CPU-specific work, Oryon included | **not cited yet**; staged as WED12, WED13, WED14 |
| · 3.10 Debugging features in the core | **not cited yet**; staged as expert-fex-link13-11 |
| · 3.11 Removals | **not cited yet**; staged as WED15, WED16 |
| 4. The monthly releases | **not cited yet**; staged as WED17, WED18 |
| 5. From FEX-2611 to the pin | **not cited yet**; staged as WED19, WED20, WED21, WED22 |
| 6. The launcher's own build of FEX-2611 | **not cited yet**; staged as WED23, WED24, WED25 |
| 7. Open at the pin | **not cited yet**; staged as WED26, WED27, WED28, WED29 |
| 8. Who works on what | **not cited yet**; staged as WED30 |
| 9. What to watch on the phone's path | **not cited yet**; staged as ED21, WFD1, WFD2 |
| Invariants | **not cited yet**; staged as WFD3 |
| Pitfalls | **not cited yet**; staged as WFD4 |
| How to change it | **not cited yet**; staged as expert-fex-link13-12 |
| How to check | **not cited yet**; staged as expert-fex-link13-12 |
| In flux at the pin | **not cited yet**; staged as WED20 |
| Terms | **not cited yet**; staged as expert-fex-link13-12 |
| Not covered | **not cited yet**; staged as WEO2 |

### 12-recipes-and-pitfalls.md

- **Title:** How FEX's developers make changes, and the bugs they fix
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as WFD5 |
| 2. Map: kind of change → files → tests → exemplar | **not cited yet**; staged as expert-fex-link13-12 |
| 3. Walk-throughs | **not cited yet**; staged as WFD10, WFD11, WFD12, WFD13 … |
| · 3.1 Supporting a new instruction: SERIALIZE (f256d97dd, 19 Oct 2026, and bfad5d692, 9 Nov) | **not cited yet**; staged as WFD6, WFD7 |
| · 3.2 Fixing a decode: repne bsf and repne bsr (059a623b4, 11 Nov 2026) | **not cited yet**; staged as WFD8 |
| · 3.3 Fixing a flags bug: SHLD by the operand size (6646a5cc7, 25 Aug 2026) | **not cited yet**; staged as WFD9 |
| · 3.4 Adding a configuration option: HideHybrid (8bfa6b817, 1 Feb 2026; merge 217d039bb, #5277) | **not cited yet**; staged as WFD10, WFD11 |
| · 3.5 Adding an IR op: VXar (9d3c38866, 12 Jul 2026) | **not cited yet**; staged as WFD12 |
| · 3.6 Changing an IR op's properties: guest loads kept (4e1ad46b1, 29 Oct 2026; merge 46acbde3c, #6074) | **not cited yet**; staged as WFD13 |
| · 3.7 Changing code generation: SHUFPS with one source (604f0188f and 257703d10, 25 Nov 2026; merge 2498816b3, #6169) | **not cited yet**; staged as WFD14, WFD15, WFD16 |
| · 3.8 Adding an assembly test: single-source SHUFPS (b5a4954f2, 26 Nov 2026) | **not cited yet**; staged as WFD17, WFD18 |
| · 3.9 A Windows-module fix: WOW64 syscall results (07a51e7f6, 20 Nov 2026) | **not cited yet**; staged as WFD19, WFD20 |
| · 3.10 A syscall fix: 32-bit ftruncate (c7b6231cd, 26 Feb 2026) | **not cited yet**; staged as WGD3 |
| 4. A taxonomy of real fixes, 2025–2026 | **not cited yet**; staged as WGD1, WGD2, WGD3 |
| 5. Checklist: a private FEX patch for the owner's build | **not cited yet**; staged as WGD4 |
| 6. Checklist: the facts for an upstream bug report the owner writes | **not cited yet**; staged as WGD5 |
| Invariants | **not cited yet**; staged as WFD11 |
| Pitfalls | **not cited yet**; staged as WGD6 |
| How to change it | **not cited yet**; staged as expert-fex-link13-13 |
| How to check | **not cited yet**; staged as expert-fex-link13-13 |
| In flux at the pin | **not cited yet**; staged as WCD26 |
| Terms | **not cited yet**; staged as expert-fex-link13-13 |
| Not covered | **not cited yet**; staged as expert-fex-link13-13 |

### README.md

- **Title:** FEX: index
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The files | **not cited yet**; staged as WGD7 |
| By symptom on the phone | **not cited yet**; staged as WGD8 |
| Facts that hold across the folder | **not cited yet**; staged as WGD10, WGD11, WGD9 |
| How these files were checked | **not cited yet**; staged as WGD12, WGD13 |

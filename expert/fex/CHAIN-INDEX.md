# Chain index: expert/fex

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 13; cited by the chain: 9; not cited: 4.
- Sections: 255; in the chain: 99; not cited yet: 156.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert/fex`): 0 ready to fold in, 0 need a label first, 156 staged in `chain-inbox/` (read, waiting to be folded in), 0 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-tree-build-config.md`: FEX: the source tree, the build and the configuration system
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
| How to change it | D13.179, D13.180 |
| How to check | D13.181, D13.182 |
| In flux at the pin | D13.183, D13.184 |
| Terms | D13.185 |
| Not covered | **not cited yet**; staged as expert-fex-link13-03 |

### 03-ir-and-passes.md

- **Title:** FEX: the IR, its emitter and the pass pipeline
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D13.186 |
| 2. Map | **not cited yet**; staged as VWD13 |
| 3. The IR definition and its generator | (inside it) |
| · 3.1 An op definition | **not cited yet**; staged as VWD16 |
| · 3.2 What the generator writes | D13.187 |
| 4. The emitter | D13.188, D13.189 |
| 5. The in-memory form | **not cited yet**; staged as VWD20 |
| 6. The passes, in run order | (inside it) |
| · 6.1 x87 stack lowering | D13.190, D13.191, D13.192 |
| · 6.2 Dead flags, dead code, branch folding and parity | D13.193 |
| · 6.3 Register allocation | **not cited yet**; staged as VWD14, VWD26 |
| · 6.4 Post-RA merges (TryPostRAMerge()) | **not cited yet**; staged as VWD14, VWD27 |
| · 6.5 Validation and dumping | D13.194, D13.195 |
| 7. Why the IR is this small | **not cited yet**; staged as VWD30 |
| Invariants | **not cited yet**; staged as VWD12 |
| Pitfalls | D13.196 |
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
| 1. The model in one screen | D13.197 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-04 |
| 3. From IR to machine code | **not cited yet**; staged as VXD7, VXD8 |
| 4. Registers: the static mapping, temporaries and the allocator's pool | D13.198, D13.199 |
| 5. Calls out of generated code | D13.200, D13.201, D13.202, D13.203 |
| 6. The dispatcher, the block caches and block linking | D13.204, D13.205, D13.206 |
| 7. Code buffers | D13.207, D13.208, D13.209 |
| 8. The emitter (CodeEmitter/) | **not cited yet**; staged as VXD23, VXD24 |
| 9. Relocations | **not cited yet**; staged as VXD25 |
| 10. Thread state the generated code reads | D13.210 |
| 11. Exits, multiblock regions, thunks and suspension | D13.211 |
| Invariants | D13.212 |
| Pitfalls | **not cited yet**; staged as VXD30, VXD31, VXD32 |
| How to change it | D13.213 |
| How to check | D13.214, D13.215 |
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
| 3. The carry inversion | D13.216 |
| 4. Parity, auxiliary carry and the flag extensions | D13.217, D13.218 |
| 5. x87: two engines, chosen at decode time | D13.219, D13.220, D13.221 |
| 6. SSE, AVX and AVX2: NEON, SVE256 or 128-bit pairs | D13.222, D13.223, D13.224 |
| 7. MXCSR, FPCR, NaN and denormals | D13.225, D13.226 |
| 8. Crypto, bit manipulation and other extensions | D13.227, D13.228, D13.229 |
| 9. What CPUID tells the guest | D13.230, D13.231, D13.232, D13.233, D13.234 |
| Invariants | **not cited yet**; staged as VYD27 |
| Pitfalls | D13.235 |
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
| 1. The model in one screen | D13.236 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-06 |
| 3. TSO: the options and what each controls | D13.237, D13.238, D13.239, D13.240, D13.241 |
| 4. TSO: the generated code | D13.242, D13.243 |
| 5. Unaligned atomics: fault and back-patch | D13.244, D13.245, D13.246, D13.247 |
| 6. LOCK-prefixed instructions and other atomics | D13.248 |
| 7. Self-modifying code | D13.249, D13.250, D13.251 |
| 8. Faults and signals in generated code | **not cited yet**; staged as VZD17, VZD18, VZD19 |
| 9. Threads | D13.252 |
| 10. 32-bit guests: the address space | **not cited yet**; staged as VZD21, VZD22 |
| Invariants | **not cited yet**; staged as VZD23 |
| Pitfalls | D13.253, D13.254 |
| How to change it | **not cited yet**; staged as VZD2 |
| How to check | D13.255 |
| In flux at the pin | **not cited yet**; staged as VZD11 |
| Terms | **not cited yet**; staged as VZD1 |
| Not covered | **not cited yet**; staged as expert-fex-link13-06 |

### 07-code-cache-and-performance.md

- **Title:** FEX code caches and performance: what is cached, what it costs, how to measure
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D13.59, D13.60 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-07 |
| 3. The compile path and where the caches sit | D13.61 |
| 4. The disk cache | (inside it) |
| · 4.1 Buckets: what invalidates everything at once | D13.62, D13.63, D13.64 |
| · 4.2 Keys: what identifies one block | D13.65 |
| · 4.3 Hits: relocation and patching | D13.66 |
| · 4.4 Stores: what is not cached | D13.67 |
| · 4.5 Memory, mapping and Wine | D13.68 |
| 5. The AOT code cache and code maps | D13.69, D13.70, D13.71 |
| 6. Lookup, linking and indirect branches | **not cited yet**; staged as VXD17 |
| 7. Other costs the code makes visible | D13.72 |
| 8. Profiling facilities | D13.73, D13.74 |
| 9. Options that trade accuracy for speed | D13.75 |
| 10. Judging a code-generation change | D13.76, D13.77 |
| 11. What is specific to the phone's CPU family | D13.78, D13.79 |
| Invariants | D13.80 |
| Pitfalls | D13.81, D13.82, D13.83 |
| How to change it | D13.84 |
| How to check | D13.85, D13.86 |
| In flux at the pin | D13.87 |
| Terms | **not cited yet**; staged as expert-fex-link13-08 |
| Not covered | **not cited yet**; staged as WBO2 |

### 08-linux-usermode.md

- **Title:** FEX on Linux: the loader, the server, system calls, files, threads and thunks
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D13.88, D13.89 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-08 |
| 3. How a guest program starts | D13.90, D13.91, D13.92, D13.93 |
| 4. FEXServer and the client | D13.94 |
| 5. The root filesystem and emulated files | D13.95, D13.96, D13.97 |
| 6. The system-call layer | D13.98, D13.99, D13.100 |
| 7. Memory: the 32-bit address space, VMA tracking and self-modifying code | D13.101, D13.102 |
| 8. Threads, fork, clone and exec | D13.103 |
| 9. Signals and seccomp at the Linux level | D13.104, D13.105 |
| 10. Thunks: forwarding a guest library to the host | D13.106, D13.107 |
| 11. The vDSO and the gdb stub | **not cited yet**; staged as VSD1, VSD2 |
| 12. The helper tools | D13.108 |
| Invariants | **not cited yet**; staged as WBD12 |
| Pitfalls | D13.109 |
| How to change it | **not cited yet**; staged as expert-fex-link13-08 |
| How to check | D13.110 |
| In flux at the pin | **not cited yet**; staged as WBD18 |
| Terms | **not cited yet**; staged as WCD31 |
| Not covered | **not cited yet**; staged as expert-fex-link13-09 |

### 09-wine-arm64ec-and-wow64.md

- **Title:** FEX under Wine: the ARM64EC and WOW64 modules
- **Labels used:** [F7] [other] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D13.111, D13.112 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-09 |
| 3. ARM64EC: one process, two instruction sets | D13.113, D13.114 |
| 4. The translator interface: every export | D13.115, D13.116 |
| 5. WOW64: running 32-bit threads | D13.117, D13.118 |
| 6. Configuration under Wine | D13.119, D13.120, D13.121, D13.122, D13.123, D13.124, D13.125 |
| 7. TSO on Windows | D13.126, D13.127, D13.128, D13.129, D13.130, D13.131 |
| 8. Exceptions, contexts, suspension | D13.132, D13.133, D13.134, D13.135 |
| 9. Self-modifying code and image tracking | D13.136, D13.137, D13.138, D13.139 |
| 10. Memory | D13.140, D13.141 |
| 11. CPU features, statistics and logging | D13.142, D13.143, D13.144, D13.145, D13.146 |
| 12. The unix-side library and wine_builtin.bin | D13.147, D13.148 |
| 13. Build, install, and how a launcher picks FEX | D13.149 |
| Invariants | D13.150 |
| Pitfalls | D13.151, D13.152, D13.153 |
| How to change it | D13.154 |
| How to check | D13.155 |
| In flux at the pin | **not cited yet**; staged as WCD8 |
| Terms | **not cited yet**; staged as expert-fex-link13-10 |
| Not covered | **not cited yet**; staged as WDO1 |

### 10-testing-and-debugging.md

- **Title:** FEX testing and debugging: the suites, the switches, and how to corner a bug
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | D13.156, D13.157 |
| 2. Map | **not cited yet**; staged as expert-fex-link13-10 |
| 3. The assembly tests: format and harness | D13.158 |
| 4. What the assembly runs vary, and what they cannot catch | D13.159, D13.160 |
| 5. Instruction-count CI | D13.161 |
| 6. Whole-program and external suites | D13.162 |
| 7. The runners: known failures, disabled tests, flakes | **not cited yet**; staged as VRD1, VRD2, VRD3 |
| 8. CI: workflows and hosts | D13.163, D13.164 |
| 9. The debugging switches | D13.165, D13.166, D13.167, D13.168, D13.169, D13.170 |
| 10. Locating a bug by layer | D13.171 |
| 11. Debugging under Wine on the phone | D13.172, D13.173 |
| 12. Bisecting between monthly releases | D13.174, D13.175 |
| 13. A bug report FEX can act on, and a reproducer in FEX's format | D13.176, D13.177 |
| Invariants | **not cited yet**; staged as WDD25 |
| Pitfalls | D13.178 |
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

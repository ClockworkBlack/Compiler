# FEX: index

> **Project:** FEX · **Pin:** `efe2bb7c6373` (FEX-2611 + 149, 2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. Everything in this folder is for understanding, configuring and diagnosing FEX, and for patches to the owner's private builds only. Nothing written from it goes upstream, and any bug report is written by the owner.

FEX translates x86 and x86-64 code to ARM64. On the owner's phone it runs inside GameNative's Wine as two Windows modules: `libarm64ecfex.dll` for 64-bit code (ARM64EC) and `libwow64fex.dll` for 32-bit code (WOW64). The Linux user-mode side (FEXInterpreter, FEXServer, thunks) is not on the phone's path, but it shares the core.

The path of one x86 block: the front end decodes it and the opcode dispatcher turns it into IR ([02](02-frontend-and-opcode-dispatcher.md)); passes optimise the IR and allocate registers ([03](03-ir-and-passes.md)); the ARM64 back end emits host code and links blocks ([04](04-arm64-jit-backend.md)). Flags, x87 and vectors cut across all three ([05](05-flags-x87-and-vectors.md)); the memory model, self-modifying code and signals cut across all three too ([06](06-memory-model-tso-smc-signals.md)).

## The files

| File | Read it when |
|---|---|
| [01 Tree, build, configuration](01-tree-build-config.md) | finding where something lives; building; an option that did not take effect; host feature detection and the Oryon errata |
| [02 Front end and opcode dispatcher](02-frontend-and-opcode-dispatcher.md) | "Invalid or Unknown instruction", SIGILL; where a block ends; how a memory access chose TSO ordering; CPUID, RDTSC, syscalls |
| [03 IR and passes](03-ir-and-passes.md) | reading an IR dump; "Unhandled IR Op"; what `O0`, `DumpIR` and `PassManagerDumpIR` really do |
| [04 ARM64 back end](04-arm64-jit-backend.md) | a crash or hang in JIT code or the dispatcher; register mapping; block linking; code-buffer resets |
| [05 Flags, x87, vectors](05-flags-x87-and-vectors.md) | wrong numbers or comparisons; `X87ReducedPrecision`; AVX on 128-bit Neon; what CPUID reports |
| [06 Memory model, SMC, signals](06-memory-model-tso-smc-signals.md) | hangs or corruption in threaded games; whether to relax TSO; "Unhandled JIT SIGBUS"; self-modifying code |
| [07 Code caches and performance](07-code-cache-and-performance.md) | whether to turn a cache on; a slow first launch or stutter; per-thread statistics |
| [08 Linux user mode](08-linux-usermode.md) | an x86 Linux program under FEX on an ARM64 Linux host; FEXServer, root filesystems, thunks |
| [09 Wine ARM64EC and WOW64](09-wine-arm64ec-and-wow64.md) | anything under GameNative's Wine: settings reaching one process and not another, services, the two DLLs' exports |
| [10 Testing and debugging](10-testing-and-debugging.md) | what the tests prove; which switch isolates which layer; bisecting monthly releases; what a good report holds |
| [11 FEX in 2026](11-bleeding-edge-2026.md) | whether a fix is in the build the phone runs; release-by-release changes; open pull requests and issues |
| [12 Recipes and pitfalls](12-recipes-and-pitfalls.md) | writing or judging a change in the project's own pattern; the classes of real bugs |

## By symptom on the phone

| Symptom | Start with |
|---|---|
| A launcher or service works with one FEX preset and not another | [09](09-wine-arm64ec-and-wow64.md), then [06](06-memory-model-tso-smc-signals.md) |
| A setting seems ignored | [01](01-tree-build-config.md) (layers, and `true` is read as false: use `1`), [09](09-wine-arm64ec-and-wow64.md) (settings are read once per process) |
| Random crashes or hangs in a threaded game | [06](06-memory-model-tso-smc-signals.md) (TSO options), [04](04-arm64-jit-backend.md) |
| Wrong physics or maths | [05](05-flags-x87-and-vectors.md) |
| Stutter on new areas, slow first start | [07](07-code-cache-and-performance.md) |
| A fix may or may not be in the launcher's FEX build | [11](11-bleeding-edge-2026.md) |

## Facts that hold across the folder

- Under Wine, FEX turns SVE off, so AVX always runs on 128-bit Neon (`Source/Windows/Common/CPUFeatures.cpp`; [05](05-flags-x87-and-vectors.md)).
- A disk code cache is tied to its format version: one built by FEX-2611 is not reused by a later build ([11](11-bleeding-edge-2026.md)).
- Extended volatile-metadata entries that give only a range or only a module add to an image's own metadata; they change nothing in an image without it ([09](09-wine-arm64ec-and-wow64.md)).

## How these files were checked

Each file was written from the pinned tree and then checked claim by claim by an independent second reader; [05](05-flags-x87-and-vectors.md) had a second full pass. Statements not read in the source carry a label: [inferred], [lead], [web], [doc] or [F7] (from this repository's phone logs). See [CONVENTIONS](../CONVENTIONS.md).

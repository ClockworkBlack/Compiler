# FEX testing and debugging: the suites, the switches, and how to corner a bug

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code, and its issue form asks the reporter to confirm the report is in their own words. This file exists to understand, test and diagnose FEX; a patch or test written from it is for the owner's private builds only, and a bug report is written by the owner.
> **Read this when:** you need to know what FEX's tests prove and what they do not, which switch isolates which layer of the translator, how to bisect between monthly releases, or what a report FEX's developers can act on contains.
> **Read first:** [09](09-wine-arm64ec-and-wow64.md) for how settings and logs reach FEX under Wine; [07](07-code-cache-and-performance.md) for the caches a bisect must switch off.
> **Covers:** `unittests/`, `FEXCore/unittests/`, `Scripts/` (the test runners and instruction-count scripts), `Source/Tools/TestHarnessRunner/`, `Source/Tools/CodeSizeValidation/`, `Source/Tools/CommonTools/HarnessHelpers.h`, `.github/workflows/`, `.github/ISSUE_TEMPLATE/`, and the Debug and Logging options of `FEXCore/Source/Interface/Config/Config.json.in` with the code that reads them.

## 1. The model in one screen

<!-- anchors-ignore: FEX_O0 | the environment form of the O0 option in Config.json.in -->

FEX tests at three levels, all driven by CTest through small Python runners:

1. **Instruction semantics.** About 2,550 hand-written x86 assembly files (`unittests/ASM/`, `unittests/32Bit_ASM/`). Each states its expected registers in a JSON header. `TestHarnessRunner` executes the code until `hlt` and compares state. Every file runs three times: one instruction per block, 500 per block, and 500 with multiblock, all with TSO off.
2. **Exact code generation.** Instruction-count CI (`unittests/InstructionCountCI/`, 112 JSON files, 8,533 entries) compiles single x86 instructions with a fixed set of host features and compares the ARM64 output with the checked-in listing. It also forces a disk-cache format bump when code generation changes.
3. **Whole programs.** x86 Linux programs built from `unittests/FEXLinuxTests/`, external binaries (POSIX test suite, gVisor, GCC target tests), Windows programs from `unittests/FEXMingwTests/` (built in CI, never run there), and the thunk tests.

```
asm file --nasm--> .bin ─┐
  JSON header --python--> .config.bin ─┤--> testharness_runner.py --> TestHarnessRunner --> pass/fail
                                       └── Known_Failures (inverted), Disabled_Tests (skip, 125)
x86 instruction --nasm--> CodeSizeValidation (MaxInst 1, TSO off*) --> count + listing --> diff vs JSON
```

\* Unless the file's `EnabledHostFeatures` lists `TSO` (section 5).

Debugging has no interpreter to fall back on. You isolate a fault by changing what the JIT does:
- shrink blocks (`FEX_MAXINST=1`, `FEX_MULTIBLOCK=0`);
- drop the optional passes (`FEX_O0=1`);
- hide host features (`FEX_HOSTFEATURES`);
- tighten emulation (TSO, SMC, x87, flags);
- dump IR and ARM code (the code dump needs a disassembler build).

Under Wine, only logging, the start-up sleep, the statistics file and the environment switches are available. The GDB server, GDB JIT symbols and telemetry belong to the Linux frontend.

## 2. Map

| Path | What lives there | Start at |
|---|---|---|
| `unittests/Readme.md` | Overview of the suites. Stale: it still names an IR folder and `IRLoader`, removed in `1977747fc` (Dec 2023) [log] | — |
| `unittests/ASM/`, `unittests/32Bit_ASM/` | Assembly tests, their lists (`Known_Failures*`, `Disabled_Tests*`) and `CMakeLists.txt` that registers three runs per file | `unittests/ASM/FEX_bugs/` (129 regression tests) |
| `Scripts/json_asm_config_parse.py`, `Scripts/json_config_parse.py` | Turn the `%ifdef CONFIG` header into a binary `.config.bin` | `parse_json()` |
| `Scripts/testharness_runner.py` | Applies the failure and disabled lists to one assembly test | the end of the file |
| `Source/Tools/TestHarnessRunner/TestHarnessRunner.cpp` | Runs one test under FEXCore (or natively on x86) and compares | `main()`, `SynchronousExceptionHandler()` |
| `Source/Tools/CommonTools/HarnessHelpers.h` | Test memory map, config reader, register comparison | `HarnessCodeLoader`, `CompareStates()` |
| `unittests/InstructionCountCI/` | Expected ARM64 per x86 instruction, per host-feature set | `Atomics.json` |
| `Scripts/InstructionCountParser.py`, `Source/Tools/CodeSizeValidation/Main.cpp` | Assemble the entries; compile and count | `TestInstructions()` |
| `Scripts/UpdateInstructionCountJson.py`, `Scripts/update_instcountci.sh` | Write new numbers back into the JSON | — |
| `unittests/FEXLinuxTests/tests/` | Catch2 x86 Linux programs (cpu, fd, fs, signal, smc, syscalls, thunks, vdso) | `CMakeLists.txt` |
| `unittests/FEXMingwTests/tests/` | Catch2 x86 Windows programs run with `wine` (cpu, signal) | `unittests/FEXMingwTests/tests/signal/test_synchronous_fault.cpp` |
| `Scripts/guest_test_runner.py` | Runner for whole-program suites: expected exit codes, flakes, skips | — |
| `unittests/POSIX/`, `unittests/gvisor-tests/`, `unittests/gcc-target-tests-32/`, `unittests/gcc-target-tests-64/` | Lists for external binaries kept in `External/fex-posixtest-bins/`, `External/fex-gvisor-tests-bins/`, `External/fex-gcc-target-tests-bins/` | `Known_Failures` |
| `unittests/APITests/`, `FEXCore/unittests/APITests/`, `FEXCore/unittests/Emitter/` | Catch2 tests of host-side helpers, FEXCore utilities and the ARM64 emitter | — |
| `unittests/ThunkLibs/`, `unittests/ThunkFunctionalTests/` | Thunk generator tests; GL with and without thunks | — |
| `unittests/Utilities/DeleteOldSHMRegions.cpp` | Removes shared-memory segments left by test runs | — |
| `Scripts/ClassifyCPU.py` | Names the host class (ARMv8.0 … ARMv8.4, x64) that picks a `Disabled_Tests_<class>` list | `GetCPUFeaturesVersion()` |
| `.github/workflows/` | CI: which suites run on which self-hosted machine | `ccpp.yml` |
| `.github/ISSUE_TEMPLATE/` | The issue forms | `potential-game-bug.yml` |

## 3. The assembly tests: format and harness

**The header.** A test is a NASM file with a JSON object between `%ifdef CONFIG` and `%endif` (`Scripts/json_asm_config_parse.py`). Top-level keys are upper-cased before use, so case does not matter (`parse_json()` in `Scripts/json_config_parse.py`). The keys:

| Key | Meaning | Default |
|---|---|---|
| `RegData` | Expected value per register: RAX…R15, RIP, XMM0…XMM15 (a list of 64-bit words; four for YMM), MM0…MM7, FS, GS | none |
| `Match`, `Ignore` | Register masks for a comparison of two CPU states. `TestHarnessRunner` passes one state (`CompareStates()` with a null second state), so at the pin they have no effect and only `RegData` is compared | match none extra, ignore none |
| `Mode` | `32BIT` or `64BIT` | 64-bit |
| `HostFeatures` | Features the test needs, for example `AVX`, `SSE4.1`, `BMI2`, `RAND`, `LINUX` | any |
| `MemoryRegions` | Address → size to map | none |
| `MemoryData` | Address → space-separated hex groups. Each group is stored least-significant byte first (`parse_hexstring()`) | none |
| `Env` | Environment for this test only, such as `{"FEX_X87REDUCEDPRECISION": "1"}` | none |
| `StackSize`, `EntryPoint`, `ABI` | Rarely used; `ABI` is `SYSTEMV`, `WIN64` or `NONE` | 4096, 1, `SYSTEMV` |

Each `RegData` entry must name exactly one register (an `assert` in `HarnessHelpers.h`). Values go through Python `int(x, 0)`, so `0xFFFF_0003` is accepted.

**The build.** `unittests/ASM/CMakeLists.txt` copies each file, prepends `BITS 64` and appends `ret`, assembles it with `nasm`, and writes the `.config.bin` beside it. The 32-bit copy (`unittests/32Bit_ASM/CMakeLists.txt`) prepends `BITS 32`, `org 10000h` and loads DS and ES with selector 0x17.

**The memory map** (`HarnessCodeLoader::MapMemory()`):
- the code at 0x10000 (`Code_start_page`);
- ten scratch pages at 0xe000_0000;
- two pages around 0xe800_0000 for 8-bit displacement tests;
- the test's own `MemoryRegions`;
- then, for 32-bit tests, a stack at 0xc000_0000 (`STACK_OFFSET`).

On Windows builds the whole range 1–0x110000 is mapped, which is why the CTest entry sets `WINEPRELOADRESERVE=10000-110000`.

**How a test ends.** The test runs until `hlt`. Under FEX that raises a synchronous fault. `SynchronousExceptionHandler()` in `TestHarnessRunner.cpp` counts the test as faulted unless the signal is SIGSEGV and the instruction at RIP is 0xF4 (`hlt`), then long-jumps out. The harness then reconstructs XMM/YMM state and calls `CompareStates()`. It logs "Faulted? No" and "Passed? Yes" for a pass, and returns 0 or -1.
- `853ed068d` (23 Nov 2026) moved the harness to this handler; before, a "return on HLT" helper did the job [log].
- `0e5ce3e07` (Jan 2026) made the harness start with x86 reset flags [log].

**Host mode.** On an x86-64 build host, the same binaries also run natively (`RunAsHost()`, test type `host`). That checks the expected values against real hardware.

## 4. What the assembly runs vary, and what they cannot catch

`unittests/ASM/CMakeLists.txt` registers each file under these names (64-bit names add `Test_64Bit_`):

| Test name prefix | Environment | Catches |
|---|---|---|
| jit_1/ | `FEX_MAXINST=1 FEX_MULTIBLOCK=0 FEX_TSOENABLED=0` | Errors inside one instruction's translation, and state that must survive a block exit |
| jit_500/ | `FEX_MAXINST=500 FEX_MULTIBLOCK=0 FEX_TSOENABLED=0` | Errors that need neighbouring instructions: flag elimination, x87 stack optimisation, register allocation across instructions |
| jit_500_m/ | `FEX_MAXINST=500 FEX_MULTIBLOCK=1 FEX_TSOENABLED=0` | Errors with branches inside a block |
| host/ (x86-64 hosts only) | native | Wrong expectations in the test itself |

All runs set `FEX_SILENTLOG=0 FEX_DUMPGPRS=1`. Files under `SelfModifyingCode` also get `FEX_SMCCHECKS=full`.

**Limits.**
- All JIT runs disable TSO, so memory-ordering faults never appear in this suite [src: the `TEST_ARGS` list]. A header's `Env` cannot turn it back on: `TestHarnessRunner.cpp` loads it as `LAYER_LOCAL_APP`, below the environment layer that holds CTest's `FEX_TSOENABLED=0`, `FEX_MAXINST` and `FEX_MULTIBLOCK` (`LoadOrder` in `FEXCore/Source/Interface/Config/Config.cpp`). `unittests/ASM/FEX_bugs/UnalignedLoadStoreSIGBUS.asm` asks for `"FEX_TSOENABLED": "1"` and still runs with TSO off. The Linux guest tests run with defaults (TSO on), so they are where ordering is exercised.
- A test whose `HostFeatures` the machine lacks returns 0 from `TestHarnessRunner` (`TestUnsupported`). It counts as a pass, not a skip.
- A test listed in a `Disabled_Tests*` file exits 125, which CTest reports as skipped.
- `unittests/ASM/Disabled_Tests_Simulator` holds 91 tests (101 lines, 10 of them comments) that the VIXL simulator cannot run. A simulator pass says nothing about them.

## 5. Instruction-count CI

**The file.** Each JSON file has two parts:
- `"Features"`: `Bitness`, `EnabledHostFeatures`, `DisabledHostFeatures` (names such as `SVE128`, `SVE256`, `AFP`, `FLAGM`, `FLAGM2`, `RPRES`, `FCMA`, `CRYPTO`, `TSO`, `LRCPC`, `LRCPC2`, `FRINTTS`, `MOPS`, `I8MM`, `DOTPROD`, `BF16`, `TPIDRRO`, `SVE2_1`), an optional `Env`, and `BinaryCacheVersion`;
- `"Instructions"`: keyed by the x86 instruction text, each with `ExpectedInstructionCount`, `ExpectedArm64ASM` and optionally `Comment`, `Skip`, or `x86Insts` (several instructions compiled as one block).

**The run** (`Source/Tools/CodeSizeValidation/Main.cpp`):
1. The tool sets `MaxInst` to 1, block disassembly with statistics on, the bitness, telemetry off, VIXL indirect runtime calls off and `TSOEnabled` 0.
   A file whose `EnabledHostFeatures` lists `TSO` turns `TSOEnabled`, `VectorTSOEnabled` and `MemcpySetTSOEnabled` back on (three files at the pin, such as `unittests/InstructionCountCI/FEXOpt/MultiInst_TSO.json`). LSE atomics and the preserve-all ABI are always enabled.
2. It applies the file's host-feature overrides.
3. It compiles a `nop` first, to measure the block header and tail it must subtract.
4. It compiles each entry and counts the host instructions between "Disassemble Begin" and "Disassemble End" (`JIT.cpp`).
5. The test fails if any count differs.
6. With a second argument it writes the new counts and listings, and `UpdateInstructionCountJson.py` merges them into the source JSON.

**The disk-cache guard.** `f5935b400` (Aug 2026) added two failures [log]:
- `BinaryCacheVersion` must equal `FEXCore::DiskCache::GetFormatVersion()` (`FormatVersion` in `FEXCore/Source/Interface/Core/DiskCache.h`; 52 at the pin, 42 at FEX-2611 and 43 at FEX-2611.1 [log: the header at each tag]);
- a count change while the versions match prints "InstcountCI results have changed but the FEXCore::DiskCache::FormatVersion hasn't been updated!" and deletes the new-numbers file. So a code-generation change must bump the cache version, which invalidates every user's cached code ([07](07-code-cache-and-performance.md)).

**In CI** (`.github/workflows/instcountci.yml`):
- the suite runs on an x64 machine through the VIXL simulator and on an ARM64 machine;
- it then regenerates the numbers and fails on `git --no-pager diff --exit-code HEAD`;
- so a change in the listing alone, with the same count, also fails CI.

The ARM64 run forces only the features a file lists, through `HostFeatureControl`; every other feature comes from the machine (`FEX::FetchHostFeatures()` in `Source/Tools/CodeSizeValidation/Main.cpp`), which is why P5 exists [src].

**What it does not judge.** Speed, multi-block code, TSO barriers (off except in the files that enable `TSO`), and any feature combination not listed in a file. A lower count is a signal, not proof: the count includes no dispatcher or runtime work.

## 6. Whole-program and external suites

| Suite | Target | How it runs |
|---|---|---|
| FEX Linux tests | `fex_linux_tests_all` | Needs `BUILD_FEX_LINUX_TESTS` and an x86 toolchain. Each program is built 32- and 64-bit (the suffixes .32.cpp and .64.cpp restrict it) and run as `<name>.<bits>.jit.flt` with `FEX_OUTPUTLOG=stderr`, `FEX_SILENTLOG=0` and `FEX_MAXINST=500`. On x86-64 hosts it also runs natively (`.host.flt`). `rdrand` also runs with `FEX_HOSTFEATURES=disablerng` and `FEX_SOFTWARERNG=1` |
| MinGW tests | none in CI | `BUILD_FEX_MINGW_TESTS` builds 32- and 64-bit x86 Windows programs with llvm-mingw. Each is registered as `<name>.<bits>.mingw.tst`, run by `wine` in `host` mode. `68af18a41` (Nov 2026): "We currently have no way to ensure these are working correctly in CI" [log]. `25d91355f` made them runnable by hand [log] |
| POSIX | `posix_tests` | the `*.test` files under `External/fex-posixtest-bins/`, `MAXINST=500` |
| gVisor | `gvisor_tests` | the `*_test` files under `External/fex-gvisor-tests-bins/`; the `gvisor_tests` target runs `rm $FEX_ROOTFS/tmp` once before CTest (`RM_DIR_COMMAND`, with `FEX_ROOTFS` read when CMake configures) |
| GCC target tests | `gcc_target_tests_64`, `gcc_target_tests_32` | Each binary at `MAXINST=500` and at `MAXINST=1` (`.n500`, `.n1`) |
| API tests | `api_tests`, `fexcore_apitests` | Catch2 tests of helpers, including `unittests/APITests/ExtendedVolatileMetadata.cpp` for the Windows metadata parser |
| Emitter | `emitter_tests` | Encodings checked through the VIXL disassembler |
| Thunks | `thunkgen_tests`; `thunk_functional_tests_thunks`, `thunk_functional_tests_nothunks` | Generator tests; GL functional tests |
| Struct layouts | `struct_verifier` | `Scripts/StructPackVerifier.py` across x86-64 and AArch64 (`Source/Tools/LinuxEmulation/CMakeLists.txt`) |

The external binaries live in submodules. A checkout without them has nothing to run.

`Scripts/Threaded_Lockstep_Runner.py` and `Scripts/json_ir_config_parse.py` are referenced by no build file or workflow at the pin [src: grep].

## 7. The runners: known failures, disabled tests, flakes

**`Scripts/testharness_runner.py`** (assembly tests) reads five lists: `Known_Failures`, `Known_Failures_<type>`, `Disabled_Tests`, `Disabled_Tests_<type>` and `Disabled_Tests_<CPU class>`.
- A disabled test exits 125.
- A known failure is inverted: it passes when the harness fails, and **fails when the harness passes**, so a fix must also delete the entry.
- It runs the harness under `catchsegv` when that exists.

**`Scripts/guest_test_runner.py`** (whole programs):
- `Expected_Output` gives a non-zero expected exit code per test (default 0);
- `Flake_Tests` allows up to 5 tries;
- disabled tests exit 125;
- in `guest` mode a test that needs AVX exits 0 when FEX lacks AVX. `8f0f22cfb` (Nov 2026) wired that check up; "This was never wired up" [log].

**CPU class.** `Scripts/ClassifyCPU.py` reads `/proc/cpuinfo` and stops at ARMv8.4 ("We don't care beyond 8.4 right now"). So the ARMv9.0 runner, and a Snapdragon 8 Elite, take the ARMv8.4 lists [inferred from the feature checks].

## 8. CI: workflows and hosts

All runners are self-hosted.

| Workflow | Hosts | What it proves |
|---|---|---|
| `ccpp.yml` "Build + Test" | ARMv8.0, ARMv8.2, ARMv8.4, ARMv9.0 (the last added by `ca202400f`, 28 Nov 2026) | With assertions on: GCC 64/32, API, FEXCore API, emitter, Linux tests, thunk generator, assembly tests, POSIX, gVisor, struct verifier. Two GL thunk steps are gated on an `x64` label that this matrix does not contain [inferred] |
| `hostrunner.yml` | x64 | Assembly tests and Linux tests natively, to validate the tests (`08f35b333` re-enabled the Linux part, Nov 2026) [log] |
| `vixl_simulator.yml` | x64, ARMv8.4, ARMv9.0 | Assembly tests in the simulator three times: SVE256, `FEX_FORCESVEWIDTH=128`, and `FEX_HOSTFEATURES=disablesve` (ASIMD) |
| `instcountci.yml` | x64 (simulator), ARM64 | Section 5 |
| `glibc_fault.yml` | ARM64 | The main suites with `ENABLE_GLIBC_ALLOCATOR_HOOK_FAULT`, which makes stray glibc allocations fault |
| `mingw_build.yml` | ARM64 and ARM64EC MinGW machines | Builds both triples and the MinGW tests with `BUILD_TESTING=False`; runs nothing |
| `wine_dll_artifacts.yml` | ARM64 MinGW, on every push to main | Release builds of both DLLs and unix libraries, uploaded as `wine_dll_artifacts`, kept 60 days |
| `steamrt4.yml` | ARM64 distrobox | Builds inside the Steam runtime 4 container |
| `pr-code-format.yml` | X64 | Formatting of the change |

So the Windows modules have no run-time test in FEX's CI at the pin. Only `FEXCore` behaviour shared with Linux is exercised by execution.

## 9. The debugging switches

All are `FEX_<NAME>` environment variables or JSON options (`FEXCore/Source/Interface/Config/Config.json.in`). Checked against the code that reads them.

| Option (default) | What it does | Needs | Under Wine |
|---|---|---|---|
| `MaxInst` (5000) | Instructions per block; 1 makes every instruction its own block | — | yes |
| `Multiblock` (true) | Blocks that follow branches inside the same compile | — | yes |
| `SingleStep` (false) | Forces `MaxInst` to 1 in `ReloadMetaLayer()` (`FEXCore/Source/Interface/Config/Config.cpp`); nothing else reads it | — | yes |
| `O0` (false) | Leaves out the x87 stack optimisation and dead flag elimination passes; register allocation, and IR validation in assertion builds, still run (`PassManager::AddDefaultPasses()`) | — | yes |
| `DumpIR` ("no") | Where IR goes: `stdout`, `stderr`, `server` (the log), or a folder that receives `<rip>-pre.ir` (dumps before register allocation) or `<rip>-post.ir` (after) per block; each dump truncates the file, so a later dump of the same block replaces the earlier one (`IRDumperPass.cpp`) | — | yes [inferred: not frontend-specific] |
| `PassManagerDumpIR` (off) | When to dump: `beforeopt`, `afteropt`, `beforepass`, `afterpass`, comma-separated; `afteropt` is chosen when only `DumpIR` is set (`ReloadMetaLayer()`) | — | yes |
| `Disassemble` (off) | `dispatcher`, `blocks`, `stats` (guest and host instruction counts, "Blow-up Amt") through the log (`JIT.cpp`, `Dispatcher.cpp`) | `ENABLE_VIXL_DISASSEMBLER` (default off) | yes, if built |
| `X86Disassemble` (false) | Guest disassembly of compiled blocks (`Core.cpp`) | `ENABLE_ZYDIS` (default off) | yes, if built |
| `HostFeatures` (off) | `enable`/`disable` + `sve`, `sve2p1`, `avx`, `afp`, `lrcpc`, `lrcpc2`, `cssc`, `pmull128`, `rng`, `clzero`, `atomics`, `fcma`, `flagm`, `flagm2`, `frintts`, `crypto`, `rpres`, `svebitperm`, `preserveallabi`, `wfxt`, `3dnow`, `sse4a`, `mops`, `i8mm`, `dotprod`, `bf16`, `tpidrro`; applied in `OverrideFeatures()` (`Source/Common/HostFeatures.cpp`) | — | yes; SVE is forced off afterwards ([09](09-wine-arm64ec-and-wow64.md)) |
| `CPUFeatureRegisters` ("") | Replaces the ID registers the Linux frontend reads (`FetchCPUFeatures()`) | — | no: Windows reads the registry |
| `UndefinedFlagAcidTest` (false) | Zeroes flags that x86 leaves undefined (`AcidTestFlags()` in `OpcodeDispatcher.h`) | — | yes |
| `DumpGPRs` (false) | The harness prints registers at the end | test harness | — |
| `SilentLog` (true), `OutputLog` ("server") | Logging off by default. On Linux, `server` sends lines to FEXServer, `stderr` to stderr, a path to a file | — | `SilentLog` yes; output goes to Wine's debug output ([09](09-wine-arm64ec-and-wow64.md)) |
| `GlobalJITNaming`, `LibraryJITNaming`, `BlockJITNaming` (false) | Write `/tmp/perf-<pid>.map` with one `FEXJIT` region, per-library regions, or `JIT_0x<guest>_<host>` per block (`FEXCore/Source/Common/JitSymbols.cpp`) | — | written, but through FEX's Windows CRT (`_wsopen`), so the path resolves on a Windows drive [inferred]; the pid is the Unix one when the unix library is loaded, otherwise the Windows process id (`GetPID()` in `Source/Windows/Common/FEXUnixLib.cpp`) |
| `GDBSymbols` (false) | Registers blocks with GDB's JIT interface (`GDBJITRegister()`); load `libFEXGDBReader.so` with `jit-reader-load`; "Can be very slow" | `ENABLE_GDB_SYMBOLS` (on when the header gdb/jit-reader.h is found); otherwise the process dies with "GDBSymbols support not compiled in" | no [inferred: a GDB on the host cannot attach this way to Wine] |
| `GdbServer` (false) | Linux only: a gdb remote server on a Unix socket under the FEX temp folder, `FEX_gdbserver/<pid>-gdb`, which logs the `gdb-multiarch` line to use (`Source/Tools/LinuxEmulation/LinuxSyscalls/GdbServer.cpp`) | — | no |
| `StartupSleep` (0), `StartupSleepProcName` ("") | Sleep N seconds at start, optionally only in one program | — | yes, both modules |
| `StallProcess` (false) | Linux: the process stops forever at start (`FEXInterpreter.cpp`) | — | no |
| `InjectLibSegFault` (false) | Linux: `LD_PRELOAD=libSegFault.so` for the guest (`Source/Tools/FEXInterpreter/ELFCodeLoader.h`) | — | no |
| `ProfileStats` (false) | Shared-memory counters per thread ([07](07-code-cache-and-performance.md)) | — | yes, with the unix library |
| `DisableTelemetry` (false), `TelemetryDirectory` ("") | Writes `<app>.telem` at exit with split-lock, CAS-tearing, EVEX, segment and non-canonical-address counters, keeping one `.bck` (`FEXCore/Source/Utils/Telemetry.cpp`) | `ENABLE_OFFLINE_TELEMETRY` (on) | no: only the Linux frontend calls `Telemetry::Shutdown()` |

There is **no interpreter** at the pin: `31564354b` (2023) removed it [log]. The fallbacks that remain are software handlers called from JIT code for 80-bit x87 operations, some F64 operations and the SSE4.2 string compares (`FEXCore/Source/Interface/Core/Interpreter/Fallbacks/InterpreterFallbacks.cpp`).

**FEX's version from inside a guest.** CPUID leaf 0x40000000 returns the signature "FEXIFEXIEMU". Leaf 0x40000001 sub-leaves 1 and 2 return the `git describe` string (under 32 bytes), and sub-leaves 3–10 the host's ID registers (`CPUIDEmu::Function_4000_0001h()` in `FEXCore/Source/Interface/Core/CPUID.cpp`). This is the one way to read the exact FEX build from a Windows program [inferred: the Windows modules log no version].

## 10. Locating a bug by layer

Change one switch at a time, on a cool, repeatable run. Each row says what to change and what the result means.

| Layer | Switch | If the fault disappears | If it stays |
|---|---|---|---|
| Caches | `FEX_DISKCACHE=0`, `FEX_ENABLECODECACHINGWIP=0` | Stale or wrong cached code ([07](07-code-cache-and-performance.md)) | Keep caches off for every later step |
| Memory ordering | `FEX_TSOENABLED=1` and `FEX_VECTORTSOENABLED=1`, `FEX_MEMCPYSETTSOENABLED=1`, `FEX_HALFBARRIERTSOENABLED=1`; on Windows also `FEX_VOLATILEMETADATA=0` (works from FEX-2611.1, [09](09-wine-arm64ec-and-wow64.md)) | A race or ordering dependency; narrow by removing one at a time | Not ordering |
| Self-modifying code | `FEX_SMCCHECKS=full`; `FEX_MONOHACKS=0` for Mono programs | Code is modified without FEX noticing | — |
| x87 | `FEX_X87REDUCEDPRECISION=0` (if it was on) | Precision | — |
| Undefined flags | `FEX_UNDEFINEDFLAGACIDTEST=1` | The program reads flags x86 leaves undefined. FEX's choice differs from the hardware's; a test on real x86 decides | — |
| Multiblock | `FEX_MULTIBLOCK=0` | Branch handling inside a block | Next row |
| Block-level optimisation | `FEX_MAXINST=1` | Something that spans instructions: passes, register allocation, flag elision | One instruction's translation, or the runtime |
| IR passes | `FEX_O0=1`; then `FEX_DUMPIR=stderr` (or `server`) with `FEX_PASSMANAGERDUMPIR=beforepass,afterpass`. A folder keeps only the last pre-allocation and the post-allocation dump of each block | One of the two optional passes; the dumps show which changed the block | Front end or back end |
| Back end and host features | `FEX_HOSTFEATURES=disable<feature>` (atomics, lrcpc, lrcpc2, afp, flagm, sve, …) | The code path for that host feature | — |
| Decode and dispatch | A minimal assembly test of the suspect instruction (section 13) at `jit_1`. Compare with real x86 (`host` mode) and with the decoded block (`FEX_X86DISASSEMBLE=1`, Zydis build) | — | If the test fails at `jit_1`, it is in that instruction's decode, IR or code |
| Windows glue | Compare the 32-bit (WOW64) and 64-bit (ARM64EC) build of the same program; read `FEX_SILENTLOG=0` output | Differences point to the module, not the core ([09](09-wine-arm64ec-and-wow64.md)) | — |

On a Linux ARM64 machine, running x86-64 Wine entirely under FEX takes the Windows modules out of the picture [inferred]. If the fault disappears, it is in the ARM64EC or WOW64 glue.

## 11. Debugging under Wine on the phone

What the phone's setup allows, from this repository's files:
- GameNative's FEX builds are selected per container with "FEXCore Version" (for example "2611-gn-9") and a preset (this repository's `kit/manifests/gtav-legacy.json`, `kit/manifests/templates/gamenative-x64.json` and `research/fps/notes/gtav-translation-stack.md`; setup notes, not measurements). The DLLs are GameNative's, not FEX's artifacts [inferred from the "gn" version name].
- GameNative runs Wine with `WINEDEBUG=-all` (this repository's `kit/wine/README.md`, the patch 0002 row). FEX's messages go through `__wine_dbg_output`, not through a debug channel, so they may still appear; whether GameNative's capture of Wine output (`adb logcat -s ProcessOutput` in that README) includes them is a [lead].
- Container variables reach the processes GameNative starts. A service started by `services.exe` needs the kit's Wine patches ([09](09-wine-arm64ec-and-wow64.md)).

So, in practice:
- layer isolation uses the environment switches of section 10;
- logs use `FEX_SILENTLOG=0`;
- a crash that is too fast to see uses `FEX_STARTUPSLEEP` with `FEX_STARTUPSLEEPPROCNAME`;
- the counters use `FEX_PROFILESTATS=1`.

`FEX_DISASSEMBLE` prints nothing unless GameNative built FEX with the VIXL disassembler. FEX's own artifact build does not (`.github/workflows/wine_build/action.yml`), and GameNative's flags are a [lead].

## 12. Bisecting between monthly releases

**The tags** [log: `git tag`]:
- 2026: FEX-2601, FEX-2603, FEX-2604, FEX-2605, FEX-2607, FEX-2608, FEX-2609, FEX-2610 (7 Oct) and FEX-2611 (5 Nov). There is no FEX-2602 or FEX-2606.
- The release script names a tag after the current year and month (`Scripts/generate_release.sh`).
- Point releases FEX-2609.1 and FEX-2611.1 are **not** ancestors of main. They are cherry-picks on a side branch: FEX-2611..FEX-2611.1 is 7 commits, including `0ec72ac1a`.

**The method.**
1. Confirm the fault on two releases: the good one and the first bad one.
2. On main, FEX-2610..FEX-2611 is 176 commits, about eight builds.
3. For the Windows modules, each step builds both DLLs with llvm-mingw (`Data/CMake/toolchain_mingw.cmake`, `-DMINGW_TRIPLE=arm64ec-w64-mingw32` and `aarch64-w64-mingw32`). Alternatively, download that main commit's `wine_dll_artifacts` while it is younger than 60 days.
4. Keep disk and code caches off at every step: the cache format moved from 30 (FEX-2610) to 42 (FEX-2611) to 52 (pin), and an old cache can mask or cause the fault [log; inferred].
5. Re-read option names at each end. `FEX_VOLATILEMETADATA=0` did nothing in FEX-2611 [log: `feee41a76`], so a bisect that relies on a switch must check that the switch existed and worked.

**On the phone**, a bisect is coarse: only the FEX builds GameNative offers can be swapped in (this repository's `kit/manifests/gtav-legacy.json`, a setup note). Whether the app accepts other DLLs is a [lead].

## 13. A bug report FEX can act on, and a reproducer in FEX's format

**The report.** The owner writes it. Both issue forms require a ticked box: "I did not copy and paste the output of an LLM and fire it over the fence. I realize my issue might be closed without a response if I have done so." Blank issues are disabled (`.github/ISSUE_TEMPLATE/config.yml`).

The game form (`potential-game-bug.yml`) asks for:
- the game and a store link;
- a concise description, steps and expected behaviour;
- screenshots or video;
- OS, CPU or SoC, video driver, RootFS, FEX version (`FEXGetConfig --version`) and whether thunks are on;
- whether the game is x86 or x86-64, whether it reproduces on AArch64 with a desktop GPU, and whether it uses Vulkan, with which driver.

For the phone, facts the report can carry [inferred from sections 9–11]:
- the FEX build GameNative names, and the upstream `git describe` read through CPUID leaf 0x40000001;
- that the build has downstream patches;
- the switch from section 10 that changes the result;
- `FEX_SILENTLOG=0` output.

FEX's developers will want to know whether upstream FEX reproduces it [inferred].

**A reproducer** is an assembly test in `unittests/ASM/FEX_bugs/` (and the 32-bit twin in `unittests/32Bit_ASM/FEX_bugs/` when both modes apply):
1. the JSON header with the expected registers;
2. a comment saying what FEX did wrong;
3. set-up `mov`s that give each register a distinct pattern;
4. the instruction under test;
5. a flag-to-register step such as `setz al`, so that the flags are checked;
6. `hlt`.

The exemplar is `059a623b4` (Nov 2026): a decoder-table fix for `repne bsf`/`repne bsr`, with a test in each folder [log]:

```nasm src=unittests/ASM/FEX_bugs/repne_bsr_bsf.asm
%ifdef CONFIG
{
  "RegData": {
    "RAX": "0",
...
    "RDI": "3",
    "RBP": "0x1e"
  }
}
%endif
...
repne bsr ebp, edx
repne bsf edi, edx
...
setz al
hlt
```

**Other kinds of reproducer.**
- A fault that needs threads, signals or system calls is a Catch2 program in `unittests/FEXLinuxTests/tests/<area>/`. `762932354` (Aug 2026) is a fix shipped with `signal_sra_state.32.cpp` [log].
- A fault in the Windows modules is a Catch2 program in `unittests/FEXMingwTests/tests/<area>/`, with the suffix .32.cpp or .64.cpp to restrict the bitness (`unittests/FEXMingwTests/CMakeLists.txt`).

## Invariants

- **I1.** An assembly test ends at `hlt`. Any other synchronous fault, or any signal other than SIGSEGV, marks it failed (`SynchronousExceptionHandler()` in `TestHarnessRunner.cpp`). If broken: a test that falls off its end passes or fails by accident.
- **I2.** Every instruction-count JSON carries `BinaryCacheVersion` equal to `FormatVersion` (`FEXCore/Source/Interface/Core/DiskCache.h`, checked in `Source/Tools/CodeSizeValidation/Main.cpp`). If broken: CI fails before any count is compared.
- **I3.** A known failure must fail (`Scripts/testharness_runner.py`). If broken: the fixed test turns CI red until its list entry goes.
- **I4.** Instruction counts are only comparable at `MaxInst` 1 (or the entry's `x86Insts` count), TSO off unless the file enables it, telemetry off and the file's feature set (`CodeSizeValidation`). If broken: counts from a normal run are not comparable with the JSON.
- **I5.** The listing must be identical on the simulator and on ARM64 hardware, because both CI runs end with the same diff check (`instcountci.yml`). If broken: a code path that reads a live host feature, rather than the forced set, fails on one host only.
- **I6.** One register per `RegData` key (`assert` in `HarnessHelpers.h`). If broken: the header is rejected by the assert rather than tested.

## Pitfalls

- **P1.** "All tests passed" can mean "skipped". `TestHarnessRunner` returns 0 for missing host features (`TestUnsupported`), and `guest_test_runner.py` exits 0 for AVX tests when FEX lacks AVX.
- **P2.** The assembly suite never runs with TSO. An ordering fault needs a multi-threaded Linux test or a real program.
- **P3.** A Windows-only regression can pass FEX's CI: the MinGW tests are built but not run (`68af18a41`) [log].
- **P4.** A change in code generation that keeps every count passes `CodeSizeValidation` and prints no cache-version warning. Only the CI diff step catches it, and nothing forces `FormatVersion` up, so users' caches keep the old code [inferred from the `TestsPassed` condition in `Main.cpp`].
- **P5.** Host features leak into code generation. `b7b039c24` had to disable `TPIDRRO` in the rdpid/rdtsc files [log], and every feature that changes output must be pinned in `DisabledHostFeatures` or `EnabledHostFeatures`.
- **P6.** `FEX_GDBSYMBOLS=1` in a build without GDB support kills the process at the first compiled block that lies in an image the frontend tracks (`LookupExecutableFileSection()`; `GDBJITRegister()` stub in `FEXCore/Source/Interface/GDBJIT/GDBJIT.cpp`).
- **P7.** `FEX_DUMPIR=<folder>` writes one file per block (`<rip>-post.ir`) with `afteropt` timing, which is a large amount of output on a real program; on Windows the folder is a Windows path [inferred: `FEXCore::File::File` goes through FEX's CRT].
- **P8.** `unittests/Readme.md` sends a reader to IR tests and `IRLoader` that no longer exist (`1977747fc`) [log].
- **P9.** The `gvisor_tests` target runs `rm $FEX_ROOTFS/tmp` once before CTest (`RM_DIR_COMMAND` in `unittests/gvisor-tests/CMakeLists.txt`), with the `FEX_ROOTFS` CMake saw at configure time. Without `-r` it only removes a file or link of that name, so a stale `tmp` directory in the root filesystem is left as it is [inferred]. Point `FEX_ROOTFS` at a disposable root filesystem.
- **P10.** A test name under `SelfModifyingCode` silently gets `FEX_SMCCHECKS=full` (`unittests/ASM/CMakeLists.txt`). An SMC test outside that folder runs with page tracking only.

## How to change it

For the owner's private builds only (FEX's rule above).

1. **Add an assembly test.** Write the file under `unittests/ASM/FEX_bugs/` with its header. The glob uses `CONFIGURE_DEPENDS`, so a new file is seen at the next build, but the comment at the top of `unittests/ASM/CMakeLists.txt` warns that changes to a file's contents (its header) need a fresh clean build. Run `ctest -R <name>` to run all three JIT variants. Exemplar: `059a623b4`.
2. **Mark a failure.** Add `Test_<path>` (or the full name with its prefix, such as `jit_1/Test_64Bit_<path>`) to `Known_Failures` or `unittests/ASM/Known_Failures_jit`, or add it to `Disabled_Tests_<class>` if it cannot run on a host class.
3. **Change code generation.**
   - Bump `FormatVersion` in `FEXCore/Source/Interface/Core/DiskCache.h`.
   - Run `ninja instcountci_tests`, then `ninja instcountci_update_tests` (or `Scripts/update_instcountci.sh`, which also commits "InstCountCI: Update").
   - Review the JSON diff: it is the record of what changed.
4. **Add an instruction-count entry.** Add the instruction text as a key, with `ExpectedInstructionCount` 0 and an empty `ExpectedArm64ASM`, then regenerate. A file with a new feature set needs new `EnabledHostFeatures` and `DisabledHostFeatures` lists.

## How to check

- **Build the test inputs:** `cmake --build build --target asm_files 32bit_asm_files`, as CI does.
- **Run the suites:** `asm_tests`, `fex_linux_tests_all` and `instcountci_tests` as build targets, or `ctest -R` with a test name. A pass logs "Faulted? No" and "Passed? Yes" from the harness.
- **Instruction counts:** `CodeSizeValidation <file>.instcountci` fails with "Fail: Test took N instructions but we expected M instructions!" and prints the listing.
- **Which lists apply here:** `python3 Scripts/ClassifyCPU.py` prints the class.
- **After a test run on a shared machine:** `remove_old_shm_regions`.

## In flux at the pin

- Synchronous faults were reworked in late November: `853ed068d` (harness), `5b5ac681f` (WOW64), `065ea01e1` (core, which bumps the cache version) [log]. Tests that end at `hlt` depend on the new path.
- The MinGW tests became runnable by hand (`25d91355f`, 3 Nov 2026) and grew quickly (AVX fault, breakpoints, synchronous faults: `7e95d9a14`, `5c45366cd`, `afee4dcc9`), but CI still only builds them [log].
- The ARMv9.0 runner (`ca202400f`, 28 Nov) and the SVE2.1 tests (`27d56b901`, 27 Nov) are days old [log].
- The issue forms were converted to YAML on 21–22 Nov 2026 (`b3122bf31`, `1689f14ba`) [log].

## Terms

- **Assembly test:** a NASM file with a JSON header, run by `TestHarnessRunner`.
- **Config header:** the JSON between `%ifdef CONFIG` and `%endif`.
- **CPU class:** the label `ClassifyCPU.py` prints (ARMv8.0 to ARMv8.4, or x64), replaced by Simulator in `unittests/ASM/CMakeLists.txt` under the VIXL simulator. Lists exist for ARMv8.0, ARMv8.2, ARMv8.4, x64 and Simulator.
- **Known failure:** a test expected to fail; the runner inverts its result.
- **Disabled test:** a test skipped with exit code 125.
- **Flake:** a whole-program test allowed five tries.
- **InstCountCI:** the instruction-count suite and its CI job.
- **FormatVersion:** the disk-cache format number that instruction-count CI ties to code generation.
- **Host runner:** CI on real x86-64 hardware that runs the tests natively.

## Not covered

- The individual entries of the failure and disabled lists, and why each is there.
- `Scripts/StructPackVerifier.py`, the thunk generator tests, and the GL functional tests: not read beyond their CMake rules.
- FEXServer's log handling (`Source/Tools/FEXServer/Logger.cpp`) beyond its existence.
- Whether GameNative forwards FEX's `__wine_dbg_output` lines to logcat, and which build options its FEX uses: [lead], read GameNative's FEX build scripts and its process-output handling.
- How Wine's `__wine_dbg_output` treats `WINEDEBUG=-all`: Wine's source was not read [lead].

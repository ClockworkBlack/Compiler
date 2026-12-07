# FEX under Wine: the ARM64EC and WOW64 modules

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand, diagnose and configure FEX; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** a Windows program under GameNative's Wine misbehaves in a way that may be FEX's: settings that reach one process and not another, a launcher or service that only works with some FEX preset, a crash or hang inside the translator, self-modifying-code stalls, or a question about how the two FEX DLLs talk to Wine.
> **Read first:** [06](06-memory-model-tso-smc-signals.md) for TSO and SMC inside the core; [01](01-tree-build-config.md) for the configuration layers in general.
> **Covers:** `Source/Windows/` (ARM64EC, WOW64, Common, UnixLib, Defs, include), `Source/Common/Config.cpp`, `Source/Common/VolatileMetadata.h`, the ARM64EC paths of `FEXCore/Source/Interface/Core/Dispatcher/Dispatcher.cpp` and `FEXCore/Source/Interface/Core/Core.cpp`; this repository's `kit/wine/`.

## 1. The model in one screen

FEX ships two Windows DLLs that Wine loads as its CPU emulator. Both are FEXCore plus a Windows "frontend":

```
x86-64 process (ARM64EC)                           32-bit x86 process (WOW64)
libarm64ecfex.dll, exports in libarm64ecfex.def    libwow64fex.dll, exports in libwow64fex.def
native ARM64EC code (Wine's DLLs, DXVK ...)        wow64.dll calls BTCpuSimulate per thread
  │ exit thunk → ExitToX64 / DispatchJump /          └→ CTX->ExecuteThread: the thread stays guest
  │ RetToEntryThunk → EcCodeBitMap test                 syscalls: INT 2E bridge below 2 GB
  ▼                                                     → Wow64SystemServiceEx
JIT dispatcher (EnterEC) ←→ translated x64 code
  │ target page has its EC bit set → ExitFunctionEC → entry thunk, or back to the exit thunk
  │ guest syscall → ECSyscallHandler → STATUS_EMULATION_SYSCALL → KiUserExceptionDispatcher
```

- **Which code is which.** A page is native when its bit in the PEB's `EcCodeBitMap` is set. FEX tests that bit on every dispatch (`Dispatcher.cpp`) and at compile time for constant branch targets (`BranchOps.cpp`, `RtlIsEcCode`).
- **Per-thread state.** It lives in the CHPE v2 CPU area that the TEB points at (`CHPE_V2_CPU_AREA_INFO`, `TEB_CPU_AREA_OFFSET` 0x1788). Its fields are `InSimulation`, `InSyscallCallback`, the emulator stack, `ContextAmd64`, `SuspendDoorbell` and four `EmulatorData` slots.
- **Settings are read once per process,** in `ProcessInit` or `BTCpuProcessInit`. They come from Config.json, from a JSON file named after the executable in the `AppConfig` folder, and from the `FEX_*` entries of the Windows environment block, which is copied when the process starts (`InitEnv`). Nothing is inherited from a parent except through that environment block, and the registry holds no FEX option. A process started with a different environment gets different settings: that is why this repository's Wine patches 0006, 0008 and 0009 exist (section 6).
- **Memory, SMC and faults.**
  - Wine reports every allocation, protection change, mapping, free and file read through the `Notify*` exports.
  - `InvalidationTracker` write-protects executable and writable pages, and turns the write faults into code invalidation.
  - Every host exception goes first to `ResetToConsistentState` or `BTCpuResetToConsistentState`. FEX either handles it there (overcommit, call-return stack, JIT guard page, SMC, unaligned atomics, suspension) or rebuilds the guest context and raises it to the guest.

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `Source/Windows/ARM64EC/Module.cpp` | The x86-64 frontend: process and thread init, exception reset, notifications, syscalls | `ProcessInit()`, `ResetToConsistentStateImpl()`, `ThreadInit()` |
| `Source/Windows/ARM64EC/Module.S` | Entry and exit stubs, direct syscall wrappers, the replacement call checker | `DispatchJump`, `ExitToX64`, `BeginSimulation`, `ExitFunctionEC`, `CheckCall` |
| `Source/Windows/ARM64EC/libarm64ecfex.def`, `Source/Windows/ARM64EC/BTInterface.h` | The 20 exports and their signatures | |
| `Source/Windows/WOW64/Module.cpp` | The 32-bit frontend | `BTCpuProcessInit()`, `BTCpuSimulate()`, `BTCpuResetToConsistentStateImpl()` |
| `Source/Windows/WOW64/libwow64fex.def`, `Source/Windows/WOW64/BTInterface.h` | The 23 exports | |
| `Source/Windows/Common/InvalidationTracker.cpp` | Executable and RWX interval tracking, SMC faults, DEP promotion, the mono backpatcher hook | `HandleMemoryProtectionNotification()`, `HandleRWXAccessViolation()` |
| `Source/Windows/Common/ImageTracker.cpp` | PE images: volatile metadata, code-map and AOT cache hooks | `HandleImageMap()` |
| `Source/Windows/Common/TSOHandlerConfig.h` | Unaligned-atomic handler choice, hardware TSO, kernel unaligned atomics | `TSOHandlerConfig` |
| `Source/Windows/Common/CRT/Misc.cpp`, `Source/Windows/Common/CRT/CRT.cpp` | FEX's own C runtime: the environment snapshot, `getenv`, start-up order | `InitEnv()`, `InitCRTProcess()` |
| `Source/Windows/Common/FEXUnixLib.cpp`, `Source/Windows/UnixLib/FEXUnixLib.cpp` | The Windows and Linux halves of the unix-side library | `Init()`, `FEXUnixLibFunctions` |
| `Source/Windows/Common/CPUFeatures.cpp` | Host features from the registry, the feature bits shown to Windows | `FetchHostFeatures()`, `IsFeaturePresent()` |
| `Source/Windows/Common/OvercommitTracker.h`, `Source/Windows/Common/CallRetStack.h`, `Source/Windows/Common/JITGuardPage.h` | Fault handlers for FEX's own memory | `HandleAccessViolation()`, `HandleJITGuardPage()` |
| `Source/Windows/Common/Exception.h` | Synchronous faults to Windows exception codes | `HandleGuestException()` |
| `Source/Windows/Common/Logging.cpp`, `Source/Windows/Common/SHMStats.cpp`, `Source/Windows/Common/EnvironmentVariablesHandling.cpp` | Logging, overlay statistics, the Turnip variable | `Init()`, `StatAlloc`, `SetupEnvironmentVariableValues()` |
| `Source/Windows/Common/WinAPI/`, `Source/Windows/Defs/`, `Source/Windows/include/` | Kernel32-style functions FEX implements over ntdll, import definitions, NT structures | `winternl.h` |
| `Source/Common/Config.cpp` | Configuration layers and Windows directories (shared with Linux) | `LoadConfig()`, `GetHomeDirectory()` |

## 3. ARM64EC: one process, two instruction sets

In an ARM64EC process, native ARM64EC code and x86-64 code share one address space, one stack and one set of threads. Wine's own DLLs are native. The game's x86-64 code is translated by FEX. The stubs in `Source/Windows/ARM64EC/Module.S` and the ARM64EC dispatcher in `FEXCore/Source/Interface/Core/Dispatcher/Dispatcher.cpp` move a thread between the two worlds.

**Native to x86-64.**
- `ExitToX64` is the `__os_arm64x_dispatch_call_no_redirect` pointer. An exit thunk calls it with `blr x16`, with the target in x9.
- `DispatchJump` (`__os_arm64x_x64_jump`, target in x9) takes tail jumps. It and `ExitToX64` push lr, which the x86 `ret` pops later. `RetToEntryThunk` (`__os_arm64x_dispatch_ret`) takes a return and reads its target from lr.
- `check_target_ec` reads TEB→PEB (`TEB_PEB_OFFSET` 0x60) → `EcCodeBitMap` (`PEB_EC_CODE_BITMAP_OFFSET` 0x368). A set bit means the target is native, and the stub goes back to it through `ExitFunctionEC`.
- Otherwise `enter_jit` sets `InSimulation` to 1 and branches to `EmulatorData[2]`, which holds `AbsoluteLoopTopAddressEnterEC`. That code stores x9 as RIP and moves to the emulator stack (the native sp becomes the guest RSP). Then it tries the call-return stack: if the top entry is the target, it pops the entry and returns straight into translated code without a lookup (`Dispatcher.cpp`, the comment "opportunistically try to return using the call-ret stack").

**x86-64 to native.**
- `ExitFunctionEC` (`Module.S`) clears FPCR's NEP and AH bits (`and #~6`), because native code does not expect them. It then clears `InSimulation` and checks the suspend doorbell.
- After that, `ExitFunctionSuspendResumePoint` decides between two cases. If the 4 bytes before the target are `blr x16` (0xd63f0200), it returns to an exit thunk. Otherwise the target is a native function: it adds the 4-byte entry-thunk offset stored before the function's first instruction and calls the entry thunk.
- When the x64 caller left sp only 8-byte aligned, the return address stays on the stack. The callee then returns to `X64ReturnInstr`, a page holding one `ret` (0xC3) byte that `ProcessInit()` allocates.

**Starting from a context.** `BeginSimulation` is called by `KiUserEmulationDispatcher` after an `NtContinue` to x86 code. It loads `ContextAmd64`, runs `SyncThreadContext()` and enters at `EmulatorData[3]` (`AbsoluteLoopTopAddressEnterECFillSRA`) with x11 = 0.

**Registers that cross the boundary.**
- On ARM64EC the JIT keeps the call-return stack pointer in x17, not x25, and PF/AF in r9/r24, because r26/r27 carry guest registers (`FEXCore/Source/Interface/Core/ArchHelpers/Arm64Emitter.h`, `REG_CALLRET_SP`, `REG_PF`).
- `EC_CALL_CHECKER_PC_REG` is x9 and `EC_ENTRY_CPUAREA_REG` is x17. `ENTRY_FILL_SRA_SINGLE_INST_REG` is `TMP2`, which is x11 on ARM64EC and x1 otherwise. A non-zero value there forces a one-instruction block on entry; inline SMC uses this.
- `StoreStateToPackedECContext()` (`Module.cpp`) packs the x64 state into the ARM64EC context layout: RAX→X8, RCX→X0, RDX→X1, RBX→X27, RSP→Sp, RBP→Fp, RSI→X25, RDI→X26, R8–R11→X2–X5, R12–R15→X19–X22.

**Why FEX has its own call checker.** Syscall thunks may already be patched by the time FEX loads (the comment on `InitSyscalls()`), and the default call checker would then call into a JIT that does not exist yet. So:
- `InitSyscalls()` finds the four syscalls FEX needs: `NtContinue`, `NtAllocateVirtualMemory`, `NtProtectVirtualMemory` and `NtRaiseException`. Under Wine it uses `__wine_syscall_dispatcher` (`ParseWineSyscallNumbers()` sorts the `Nt*` exports by address). Otherwise it uses `__arm64ec_syscall_ffs` (`GetNTSyscallNo()`).
- FEX calls these through `DIRECT_SYSCALL_WRAPPER` stubs (`NtContinueNative` and the others). Under Wine a stub calls `__wine_syscall_dispatcher` with the syscall number; otherwise it indexes a table of 512 `svc #n` entries (`SyscallTable` in `Module.S`).
- `PatchCallChecker()` points FEX's own `__os_arm64x_dispatch_call`, `__os_arm64x_dispatch_icall` and `__os_arm64x_dispatch_icall_cfg` at `CheckCall`. `CheckCall` maps an ntdll fast-forward-sequence address to its native implementation through `NtDllRedirectionLUT`, built from ntdll's redirection metadata by `FillNtDllLUTs()`.
- `aad2c969b` (Sep 2026) stopped hard-coding the NT syscall numbers [log].

**When it does not hold.**
- Code that a guest writes into a page later marked EC is a corner case. The compile-time EC test is baked into the block (`BranchOps.cpp`); only invalidating the block would refresh it [inferred: the test runs once, at compile time].
- The unix-call dispatcher is reached through `TrampolineCall`, a naked stub in `Source/Windows/Common/FEXUnixLib.cpp`. A normal indirect call would go through FEX's own call checker.

## 4. The translator interface: every export

Wine's loader calls these by name. The `.def` files are the source of truth for the names, and `BTInterface.h` in each module gives the signatures. The allocation, protection, free, unmap and read-file notifications each have a "before" and an "after" call (`BOOL After`); the map-view and memory-dirty ones, and WOW64's process-execute-flags one, take no `BOOL After`. FEX takes `ThreadCreationMutex` before the system call and releases it after.

**ARM64EC (`Source/Windows/ARM64EC/libarm64ecfex.def`, 20 exports).**

| Export | What FEX does |
|---|---|
| `ProcessInit` | Whole-process set-up (order in section 6). Returns `STATUS_NOT_SUPPORTED` if `InitSyscalls()` fails |
| `ProcessTerm` | Before termination: `SuspendAllThreads()`, so that no FEX lock is held by a thread Wine is about to kill |
| `ThreadInit` / `ThreadTerm` | Create or destroy FEX thread state (details below) |
| `ResetToConsistentState` | The first stop for every exception (section 8) |
| `NotifyMemoryAlloc`, `NotifyMemoryProtect`, `NotifyMemoryFree` | Feed `InvalidationTracker` (section 9) |
| `NotifyMapViewOfSection`, `NotifyUnmapViewOfSection` | Image map and unmap: SMC intervals, volatile metadata, code-cache hooks |
| `BTCpu64FlushInstructionCache`, `FlushInstructionCacheHeavy`, `BTCpu64NotifyMemoryDirty` | Invalidate translated code in the range |
| `BTCpu64NotifyReadFile` | Invalidate after a successful `NtReadFile` into memory (section 9) |
| `BTCpu64IsProcessorFeaturePresent`, `UpdateProcessorInformation` | The CPU that Windows code sees (section 11) |
| `DispatchJump`, `RetToEntryThunk`, `ExitToX64`, `BeginSimulation` | Data exports: addresses of the stubs in section 3 |

- `ThreadInit()` allocates a 0x40000-byte emulator stack, a 32-entry GDT and the call-return stack. It fills the `EmulatorData` slots and points `SuspendDoorbell` at the thread's frame.
- It sets the default x64 context: EFlags 0x202, MxCsr 0x1f80, x87 control word 0x27f, FS 0x53, DS, ES, GS and SS 0x2b, and CS from `DEFAULT_USER_CS`.
- `ThreadTerm()` first suspends a thread that is not the caller, so that no JIT lock is held while its state is freed.

**WOW64 (`Source/Windows/WOW64/libwow64fex.def`, 23 exports).**

| Export | What FEX does |
|---|---|
| `BTCpuProcessInit`, `BTCpuProcessTerm` | As above, for a 32-bit guest |
| `BTCpuThreadInit`, `BTCpuThreadTerm` | Thread state; the code segment uses GDT index 4 |
| `BTCpuSimulate` | Runs the thread's guest code until it returns (section 5) |
| `BTCpuGetContext`, `BTCpuSetContext` | Forward to `RtlWow64GetThreadContext` and `RtlWow64SetThreadContext`; FEX keeps the `WOW64_CONTEXT` in step when it enters and leaves the JIT |
| `BTCpuSuspendLocalThread` | `NtSuspendThread` |
| `BTCpuResetToConsistentState` | Exception entry (section 8) |
| `BTCpuGetBopCode`, `__wine_get_unix_opcode` | The bridge addresses for syscalls and Wine unix calls |
| `BTCpuNotifyMemoryAlloc`, `BTCpuNotifyMemoryProtect`, `BTCpuNotifyMemoryFree`, `BTCpuNotifyMapViewOfSection`, `BTCpuNotifyUnmapViewOfSection`, `BTCpuNotifyMemoryDirty`, `BTCpuNotifyReadFile` | As in ARM64EC |
| `BTCpuNotifyProcessExecuteFlagsChange` | DEP on or off for the process (WOW64 only; section 9) |
| `BTCpuFlushInstructionCache2`, `BTCpuFlushInstructionCacheHeavy` | Invalidate a range |
| `BTCpuIsProcessorFeaturePresent`, `BTCpuUpdateProcessorInformation` | CPU features |

- `Source/Windows/Common/Priv.h` `UNIMPLEMENTED()` terminates the process. `dd63548cb` (Sep 2026) made it log first [log].
- Which Wine version first called which export was not read: the Wine side is not in FEX's tree [lead: Wine's dlls/ntdll/signal_arm64ec.c and dlls/wow64/ at the Proton tag].

## 5. WOW64: running 32-bit threads

A WOW64 thread stays inside FEX for its whole life. `wow64.dll` calls `BTCpuSimulate`. That is a naked function: it reserves 0x390 bytes, captures the native context with `RtlCaptureContext` and calls `BTCpuSimulateImpl`, which locks the JIT context and calls `CTX->ExecuteThread()` (`Source/Windows/WOW64/Module.cpp`).

The comment explains the wrapper: `.seh_pushframe` does not restore the frame pointer, so unwinding from `RtlCaptureContext` would compute a wrong sp.

**Differences from ARM64EC.**
- **No native code inside the guest.** All of a 32-bit process's DLLs are x86. Wine's work happens behind system calls and unix calls, so there is no EC bitmap and no thunk.
- **Bridge instructions.** `BTCpuProcessInit()` allocates 4 bytes below 2 GB (zero-bits mask `(1U << 31) - 1`) and writes 0x2ecd2ecd there: two `int 0x2e` instructions. The first is the syscall bridge (`BTCpuGetBopCode`), the second the unix-call bridge (`__wine_get_unix_opcode`).
- **The syscall path.** `WowSyscallHandler::HandleSyscallImpl()` compares RIP with the two addresses:
  - for a syscall, it calls `Wow64ProcessPendingCrossProcessItems()` and then `Wow64SystemServiceEx()`;
  - for a unix call, it calls Wine's `__wine_unix_call_dispatcher` with the handle, ID and arguments taken from the guest stack;
  - either way it unlocks the JIT context around the call, and the result is truncated to 32 bits.
- **The cross-process queue.** `BTCpuProcessInit()` sets `WOW64_CPUFLAGS_SOFTWARE` in `Wow64Info().CpuFlags`, because "wow64.dll will only initialise the cross-process queue if this is set".
- **TLS slots.** The guest's entry context, a 32-bit atomic word named `CONTROL_WORD` (its accessor `ControlWord()` has no caller at the pin), FEX's thread state and a cached call-return sp sit in the last four TLS slots (`WOW64_TLS_MAX_NUMBER` − 1 to − 4). The cached sp is there because user callbacks return through a syscall that FEX cannot intercept (the comment on `CachedCallRetSp()`).
- **The CHPE area.** WOW64 threads get a `CHPE_V2_CPU_AREA_INFO` of their own (`FrontendThreadData`). `LockJITContext()` sets `InSimulation` to −1 and loads the state from the `WOW64_CONTEXT`. `UnlockJITContext()` clears it. If the doorbell rang, it captures its own context and calls `NtContinue` on it, which gives Wine a system call in which to suspend the thread [inferred from the code's shape].
  - This works only because Wine reads the TEB's `ChpeV2CpuAreaInfo` without checking who set it. `af0494046` (Sep 2026) says so; it fixed 32-bit debug events and cut wineserver round-trips for suspension [log].
- **Configuration.** Done as in section 6, with `IS64BIT_MODE` 0 and `INTERPRETER_INSTALLED` 0. The x86 ntdll comes from `LdrSystemDllInitBlock`.

## 6. Configuration under Wine

**Where options come from.** Both modules call `FEX::Config::LoadConfig()` (`Source/Common/Config.cpp`) with the executable's base name. `GetExecutableFilePath()` and `BaseName()` in `Source/Windows/Common/Module.h` take it from `LdrGetDllFullName`, so it is a name such as `P5R.exe` with its case kept. The layers, in the order `LoadConfig()` adds them:

1. **Global main** (`GLOBAL_DATA_DIRECTORY`, compiled in from `DATA_DIRECTORY`), unless portable. Whether that path means anything inside a Wine prefix was not checked.
2. **Main:** Config.json in the config directory. An `AppOverrides` object in it can hold blocks keyed by wildcard patterns; the first pattern that matches the program name applies (`LoadJSonConfig()`).
3. **Application:** the executable's name plus .json, in the `AppConfig` folder (`GetApplicationConfig()`), global then local.
4. **Steam application:** `Steam_<SteamAppId>_<exe name>.json`, when `SteamAppId` is set.
5. **User override:** the file named by `FEX_APP_CONFIG`.
6. **Environment:** every `FEX_<OPTION>` variable, with the option name in capitals (`EnvLoader::Load()`).

Later layers win.
- JSON values go under a `"Config"` object, keyed by the option names in `FEXCore/Source/Interface/Config/Config.json.in` (for example `TSOEnabled`).
- An unknown key is logged and skipped (`MapNameToOption()`).
- A file that is not valid JSON ends the process: `ERROR_AND_DIE_FMT` in `LoadJSonConfig()`.

**Which directories on Windows.**
- `GetHomeDirectory()` takes `WINEHOMEDIR` and skips its first four characters (the `\??\` prefix). If that is unset it takes `LOCALAPPDATA`, and if that is unset too, ".".
- The local config directory is `FEX_APP_CONFIG_LOCATION` when that is set. Otherwise it is `<home>/.fex-emu/` if that exists, else `XDG_CONFIG_HOME` (or `<home>/.config`) followed by `/fex-emu/` (`GetConfigDirectory()`).
- The cache directory is `FEX_APP_CACHE_LOCATION`, else `%LOCALAPPDATA%\fex-emu\`, else `.\` (`GetCacheDirectory()`).
- `FEX_PORTABLE` set to non-zero makes `LOCALAPPDATA` the "interpreter path" and drops the global main and global application layers (`Source/Windows/Common/PortabilityInfo.h`, `ReadPortabilityInformation()`).

**When options are read.** Exactly once, early in `ProcessInit()` (ARM64EC) or `BTCpuProcessInit()` (WOW64):
1. `InitSyscalls()` (ARM64EC only);
2. `InitCRTProcess()`, which runs `InitEnv()` from the `.CRT$FEXB` section;
3. `LoadConfig()`, `ReloadMetaLayer()`, `Logging::Init()`;
4. then the context, the trackers and the image hooks.

The environment is a copy of the PEB's `ProcessParameters->Environment`, taken by `InitEnv()` in `Source/Windows/Common/CRT/Misc.cpp`. FEX's own `getenv` searches that copy, case-sensitively.

**Options that behave differently on Windows.**
- `SilentLog` defaults to true, so there is no log at all unless `FEX_SILENTLOG=0` (section 11).
- `OutputLog` is not used by the Windows logger.
- `SMCChecks`: page tracking is on for everything except `none` (section 9).
- `ExtendedVolatileMetadata` is "Only implemented for WoW64/arm64ec" (`Config.json.in`).
- `StartupSleep` and `StartupSleepProcName` pause a chosen executable at start, so a debugger can attach.
- `ProfileStats` works only when `wine_get_version` exists (`IsWine`).
- SVE is always off (section 11).

**Why a child process or a service may not see its parent's settings.** From the code:
1. FEX's only per-process input is the Windows environment block that the new process received, plus files chosen by its own executable name. There is no other channel from parent to child [src: `LoadConfig()` reads only files, `FEX_APP_CONFIG` and the environment].
2. A process whose creator passes it a new environment block therefore starts on whatever `FEX_*` variables that block holds, and on the files it finds, then FEX's defaults, for the rest.
3. Wine's `services.exe` builds a fresh environment for each service. This repository's `kit/wine/patches/0006-services-Pass-the-FEX_-emulator-settings-on-to-the-s.patch` says it "kept only a few FEX variables": the three that locate FEX's configuration files (`FEX_APP_DATA_LOCATION`, `FEX_APP_CONFIG_LOCATION`, `FEX_APP_CONFIG`) [doc: `kit/wine/README.md`, patch 0006, read in Wine's services.c]. So a service loses the parent's other `FEX_*` variables but still finds Config.json and its own per-program file; it does not fall back to FEX's defaults where those files set a value. GameNative 1.4.1 writes such a file for RockstarService.exe with Stability's values [doc: `kit/wine/README.md`, read in GameNative's code, not measured]. What it did lose was the Denuvo preset's `FEX_SMCCHECKS=full`, so it checked for SMC by memory tracking alone (`full` keeps that tracking and adds a per-instruction check, P4).
4. The same environment also carries `WINEHOMEDIR`, `LOCALAPPDATA` and `FEX_APP_CONFIG_LOCATION`. A process that lacks them looks for its JSON files somewhere else, ending at "." [inferred from `GetHomeDirectory()`; not seen on the phone].

**What this repository's Wine patches do about it** [F7] (`kit/wine/README.md`, `kit/wine/patches/`):

| Patch | What it changes | Result on the Fold 7 |
|---|---|---|
| 0006 | `services.exe` copies every `FEX_*` variable of its own environment into each service's | In the working build, need untested. Before it the Rockstar service lacked the container's `FEX_*` variables but most likely had Stability's values from GameNative's per-program file; it spent about 450 ms per message (traced) against the launcher's roughly 500 ms limit, yet with 0006 in (7011) the Denuvo preset still failed: the blocker was the launcher's own memory ordering (0009) |
| 0008 (`kit/wine/patches/0008-services-Run-services-under-the-emulator-s-most-exac.patch`) | Services get `FEX_TSOENABLED`, `FEX_VECTORTSOENABLED`, `FEX_MEMCPYSETTSOENABLED` and `FEX_HALFBARRIERTSOENABLED` = 1, `FEX_X87REDUCEDPRECISION=0` and `FEX_MULTIBLOCK=0`. It removes `FEX_SMALLTSCSCALE`, `FEX_VOLATILEMETADATA`, `FEX_SMCCHECKS` and `FEX_HIDEHYPERVISORBIT`. `WINE_F7_SERVICE_FEX=inherit` turns it off | The reason for it, 7011: the Stability preset made the service answer; Denuvo, and Performance plus `FEX_MULTIBLOCK=0`, did not. 7012: Performance plus the four TSO variables made it answer |
| 0009 (`kit/wine/patches/0009-kernelbase-Give-chosen-programs-the-emulator-s-exact.patch`) | When kernelbase builds a new process's parameters, programs named in `WINE_F7_FEX_EXACT` get the four TSO variables, and their children get them removed again (marker `WINE_F7_FEX_EXACT_SET`). From 7014, `prog.exe:tso` gives only `FEX_TSOENABLED=1` | 7013: the Rockstar launcher worked with the container on Performance |

- The variables that 0008 removes fall back to FEX's defaults from `Config.json.in`: `SmallTSCScale` true, `VolatileMetadata` true, `SMCChecks` mtrack, `HideHypervisorBit` false.
- Patch 0009 works because FEX takes a process's settings from the environment block it is created with [inferred from `InitEnv()`].

**An alternative that needs no Wine patch** [inferred, not tried on the phone]: a file RockstarService.exe.json in the `AppConfig` folder of the config directory. It applies to that executable whoever starts it, provided the process finds the same config directory (item 4 above).

**Per-application TSO at the variable level.** `UpdateAtomicTSOEmulationConfig()` in `FEXCore/Source/Interface/Context/Context.h` enables vector TSO only when both `TSOEnabled` and `VectorTSOEnabled` are set, and memcpy TSO only with `TSOEnabled` and `MemcpySetTSOEnabled`. `FEX_VECTORTSOENABLED=1` does nothing while `TSOEnabled` (default true) is off or hardware TSO is in use.

## 7. TSO on Windows

**The handler configuration.** `Source/Windows/Common/TSOHandlerConfig.h` `TSOHandlerConfig` is built once after `InitCore()`.
- It picks the unaligned-atomic handler: `UnalignedHandlerType::HalfBarrier` when `HalfBarrierTSOEnabled` is set (default true), `NonAtomic` otherwise.
- If `TSOEnabled` is set and `UnixLib::TryEnableHardwareTSO()` succeeds, it calls `SetHardwareTSOSupport(true)`. `UpdateAtomicTSOEmulationConfig()` then turns all three software TSO emulations off.
- It asks the kernel for unaligned-atomic emulation with `FEX_UNALIGN_ATOMIC_EMULATE`, plus `FEX_UNALIGN_ATOMIC_STRICT_SPLIT_LOCKS` (from `StrictInProcessSplitLocks`, default false) and `FEX_UNALIGN_ATOMIC_BACKPATCH` (from `KernelUnalignedAtomicBackpatching`, default true).

Both kernel requests are FEX-specific prctls (`Source/Windows/UnixLib/FEXUnixLib.cpp`): `PR_SET_MEM_MODEL` 0x4d4d444c with `PR_SET_MEM_MODEL_TSO`, and `PR_ARM64_SET_UNALIGN_ATOMIC` 0x46455849. On a kernel without them each call fails and FEX keeps software TSO and its own unaligned handler [inferred from the return paths].
- Nothing in this repository shows the Fold 7's kernel accepting either prctl.
- `research/fps/notes/gtav-translation-stack.md` (claim translation-stack-35) found no source for a hardware TSO mode on Oryon.

**Volatile metadata.** Some PE images list the instructions that need ordering. `ImageTracker::HandleImageMap()` in `Source/Windows/Common/ImageTracker.cpp`, gated by `VOLATILEMETADATA` (default true):
1. reads the load config's `VolatileMetadataPointer`;
2. adds each `VolatileAccessTable` RVA to an instruction set and each `VolatileInfoRangeTable` entry to a valid-range list;
3. merges the user's extended metadata for the module (looked up by code-map ID and by module name);
4. calls `AddForceTSOInformation()`.

`HandleImageUnmap()` removes the information again (`RemoveForceTSOInformation()`).

**How the core uses it.** `GenerateIR()` in `FEXCore/Source/Interface/Core/Core.cpp` decides per block:

| Block | TSO for each instruction |
|---|---|
| Lies wholly inside `ForceTSOValidRanges` **and** contains at least one address from `ForceTSOInstructions` | Listed instructions `ForceTSOMode::ForceEnabled`, all others `ForceDisabled` |
| Anything else | `NoOverride` (the global options), except instructions the decoder marked `FLAG_FORCE_TSO`, which are `ForceEnabled` |

`IsTSOEnabled()` in `OpcodeDispatcher.h` returns true for `ForceEnabled` whatever the global setting. So with `FEX_TSOENABLED=0` (GameNative's Performance preset), listed instructions inside a valid range keep their ordering.

**Extended volatile metadata** (`ExtendedVolatileMetadata`, `Source/Common/VolatileMetadata.h`).
- The syntax is `<module>;<begin>-<end>,...;<instruction offset>,...`, with `:` between modules. A module name alone sets `ModuleTSODisabled`, which makes the whole image one valid range (`ApplyFEXExtendedVolatileMetadata()`).
- **At the pin a range or a module-only entry adds no instructions of its own.** Its ranges are merged into the same lists as the image's PE metadata (`ImageTracker::HandleImageMap()`), so a block inside it changes only if it also contains an instruction listed by the image's own `VolatileAccessTable` or by the entry; in an image without PE volatile metadata the entry changes nothing, and its blocks keep the global setting [src: `GenerateIR()`, `ApplyFEXExtendedVolatileMetadata()`].
- Before `852e93aa7` (first released in FEX-2608) such entries sometimes took effect through a dereference of `end()` [web: the PR below].

**In flight** [web] https://github.com/FEX-Emu/FEX/pull/6150, opened 22 Nov 2026, open when read on 3 Dec 2026:
- It would put option ranges in a separate `TSODisabledRanges` list and translate blocks wholly inside one with a new `ForceTSOMode::ForceDisabledGPR`: integer accesses unordered, vector accesses following the global vector setting, `FLAG_FORCE_TSO` instructions kept.
- Its author reports a Unity game on an AYN Odin 3 (Snapdragon 8 Elite, ARM64EC) [other]: job-worker CPU from about 280% to about 52% of a core, and about 45 to 58 fps for the first minute before the device throttled.
- Those numbers came from GameNative's FEX-2611-based build. The PR says that build "also carries a downstream patch that fences plain loads before metadata-forced TSO loads", which upstream does not have. So GameNative's FEX is not upstream FEX in this area.

**The volatile-metadata switch was dead in FEX-2611.** `feee41a76` on main and its cherry-pick `0ec72ac1a` in FEX-2611.1 "Actually wire up config option for Volatile Metadata": before them "you couldn't turn off an application's volatile metadata for testing" [log]. GameNative's Extreme and Denuvo presets set `FEX_VOLATILEMETADATA=1`, which is the default anyway (`research/fps/notes/gtav-translation-stack.md`, claim translation-stack-04).

## 8. Exceptions, contexts, suspension

**The order of handling on ARM64EC** (`ResetToConsistentState()` and `ResetToConsistentStateImpl()`, `Source/Windows/ARM64EC/Module.cpp`):
1. An access violation inside an overcommitted range: commit and `NtContinueNative`. This runs before the thread-state check, so it works on any thread.
2. No FEX thread state: return and let Wine dispatch.
3. The PC is at `ExitFunctionSuspendPoint`: resume at `ExitFunctionSuspendResumePoint`.
4. Access violations: the call-return stack guard (reset x17 to the default location), then the JIT guard page, then RWX self-modifying code. Inline SMC (a write into the block that is running) re-enters the dispatcher at `DispatcherLoopTopEnterECFillSRA()` with x11 = 1, so that the writing instruction runs as its own block.
5. `EXCEPTION_DATATYPE_MISALIGNMENT`: `HandleUnalignedAccess()` with the handler type from section 7.
6. The PC is `ForcedAssert`: `NtTerminateProcess` with exit code 0x42.
7. Not in JIT code or the dispatcher: pass through.
8. Illegal instruction 0xD4395FC0 (`brk #0xCAFE`, the suspend trap that every block start can execute): rebuild the context, clear `InSimulation` and the doorbell, and let Wine suspend.
9. Otherwise, if on the emulator stack: `RethrowGuestException()`. It rebuilds the guest state, packs it as an ARM64EC context and calls `RaiseException()`, which raises it through `NtRaiseExceptionNative`. For a breakpoint it first steps Pc back by 1.

The whole of steps 3–9 runs inside `ScopedCallbackDisable`, which sets `InSyscallCallback`. The dispatcher sets the same flag around compiling and linking (`EmitSignalGuardedRegion` in `Dispatcher.cpp`). `d25ed4b0b` gives the reason: the system-call callbacks "are used for code invalidation and setting the right emulated CPU features, neither of which are necessary for syscalls made from within FEX", and calling them caused "deadlocks caused by nested locks during compilation" [log].

**WOW64** (`BTCpuResetToConsistentStateImpl()`) checks the same cases in a slightly different order: for access violations the call-return stack (x25), overcommit, the JIT guard page, then SMC (inline SMC re-enters at `AbsoluteLoopTopAddressFillSRA` with x1 = 1); then the forced assert; then, for JIT code only, suspension, misalignment and the raise. Suspension is handled by `HandleSuspendInterrupt()`, and the guest sees a `WOW64_CONTEXT` built by `ReconstructWowContext()`.

**Guest exceptions without a host fault.** A guest `int3`, `int n`, `ud2`, `into` and similar run the JIT's synchronous-fault path: `SynchronousExceptionHandler()` on ARM64EC, and `5b5ac681f` "Wow64: Implement fault-free synchronous signals" on WOW64 (22 Nov 2026) [log]. `Source/Windows/Common/Exception.h` `HandleGuestException()` maps them:

| Guest event | Windows exception |
|---|---|
| `int3` (0xCC), or `int 3` (0xCD 0x03, RIP advanced by 2) | `EXCEPTION_BREAKPOINT` |
| `ud2` and other undefined opcodes | `EXCEPTION_ILLEGAL_INSTRUCTION` |
| Trap flag single step | `EXCEPTION_SINGLE_STEP` |
| `int 0x29` (fast fail) | `STATUS_STACK_BUFFER_OVERRUN`, non-continuable, not first-chance, with RCX as the parameter |
| `int 0x2c` | `STATUS_ASSERTION_FAILURE` |
| `int 0x2d` | `EXCEPTION_BREAKPOINT` with RAX as the parameter; the exception address differs from the context RIP on purpose, because "not having it can trigger anti-debug logic" |
| Privileged instruction | `EXCEPTION_PRIV_INSTRUCTION` |
| INTO | `EXCEPTION_INT_OVERFLOW` |
| Execute fault | Access violation with `EXCEPTION_EXECUTE_FAULT` |

**Guest system calls on ARM64EC.** `ECSyscallHandler::HandleSyscall()` builds a `STATUS_EMULATION_SYSCALL` exception record on the stack in the `KiUserExceptionDispatcherStackLayout` shape. It advances Pc by 2 past the `syscall` or `int 0x2e` and jumps to the native `KiUserExceptionDispatcher` with `JumpSetStack`; Wine's ARM64EC exception code does the rest. Before compiling a block, `PreCompile()` runs `ProcessPendingCrossProcessEmulatorWork()`, so that invalidations requested by other processes are applied first.

**Context conversion.**
- `SyncThreadContext()` keeps FEX's EFlags bits that the ARM64EC context cannot carry (only OF, CF, ZF, SF and TF are valid, `ECValidEFlagsMask`). The others would be lost on every suspend and resume.
- The debug-register code on ARM64EC is behind `if constexpr (false)`, with the comment "These are super incorrect for debug registers". WOW64 has working hardware breakpoints (`18cc74cae`, Oct 2026) [log].

**Suspension.**
- Wine rings the doorbell (`SuspendDoorbell`). Translated code tests it at the start of every block and executes `brk #0xCAFE` when it is set.
- `db4867839` moved that test out of the hot path after it caused "a surprisingly high amount of branch mispredicts" [log].
- On termination, `SuspendAllThreads()` suspends every other thread, polling every 50 ms. Its comment admits a gap: another process that terminates this one sends SIGQUIT without warning, and "We need WINE patches to capture this properly".

**Asynchronous procedure calls.** The modules contain no APC handling of their own. The only cross-thread work they run is the cross-process queue (`ProcessPendingCrossProcessEmulatorWork()`, `Wow64ProcessPendingCrossProcessItems()`), and APCs reach guest code through Wine's dispatchers [inferred: `KiUserApcDispatcher` appears only in `Source/Windows/Defs/ntdll.def` and `Source/Windows/include/winternl.h`].

## 9. Self-modifying code and image tracking

**The tracker.** `Source/Windows/Common/InvalidationTracker.cpp` `InvalidationTracker` keeps three interval lists: `XIntervals` (executable), `RWXIntervals` (executable and writable) and `DEPPromotedIntervals`.
- The constructor walks the whole address space with `VirtualQuery`.
- After that, every successful allocation, protection change or image map updates the lists (`HandleMemoryProtectionNotification()`, `HandleImageMap()`), and every free removes ranges after invalidating them.
- Reserve-only allocations are skipped (`ba800514b`, 16 Nov 2026) [log].

**Write faults.**
1. When FEX compiles code in an RWX interval, `MarkGuestExecutableRange()` → `ReprotectRWXIntervals()` makes those pages read-and-execute.
2. A later guest write faults. `HandleRWXAccessViolation()` takes `CodeInvalidationMutex`, invalidates that page's translations in the code buffers and in every thread's cache, and only then restores write access.
3. `e97b18e24` fixed the order: reprotecting first let another thread run stale code [log]. On ARM64EC each such fault adds 1 to `AccumulatedSMCCount`; WOW64 counts more widely (P13).

**The `SMCChecks` option on Windows.**
- The constructor disables page tracking only for `CONFIG_SMC_NONE`. `mtrack` (the default) and `full` both write-protect.
- `full` adds, in `GenerateIR()`, a CRC32 check of each instruction's bytes before it runs (`_ValidateCode`).
- So under FEX's code at the pin, `FEX_SMCCHECKS=full` does not remove the write faults; it adds checks on top of them.
- `kit/wine/README.md` once said the Denuvo preset's `full` "avoids those faults"; it now says `full` keeps them (5 Dec 2026; chain D13.136, L13.33). In the 7011 run [F7] the Denuvo preset did not make the service answer either [inferred; whether GameNative's 2611-gn build differs is a lead: read its `InvalidationTracker.cpp`, chain O13.16].
- On Linux, `SyscallsSMCTracking.cpp` `MarkGuestExecutableRange()` returns unless the mode is mtrack, so `full` there means checks without faults. The two frontends differ.

**Mono.**
- With `MonoHacks` (default true), `Multiblock` on and `MaxInst` at least 500, mapping `mono-2.0-bdwgc.dll` or `mono.dll` arms a detector.
- The first SMC fault from inside that DLL at an instruction whose first or second byte is 0x87 (`xchg`, `DetectMonoBackpatcherBlock()`) turns page tracking off for the whole process (`DisableSMCDetection()` makes every RWX interval writable again) and marks the block (`MarkMonoBackpatcherBlock()`).
- From then on, the `xchg` in that block is not an atomic swap: `OpDispatchBuilder::XCHGOpImpl()` emits a call to `ContextImpl::MonoBackpatcherWrite()`, which stores under `CodeInvalidationMutex` and invalidates the written range.
- Any other self-modifying code in that process is no longer seen, because `ProtectRWXIntervalsInternal()` returns early once `SMCDetectionDisabled` is set [inferred from that early return].

**DEP off.**
- `BTCpuNotifyProcessExecuteFlagsChange` (WOW64 only, `9a1d06c6a`, for "older 32-bit games that assumes the execute bit is implicit from read") promotes every readable page to executable.
- Promoted pages are trapped as `PAGE_READONLY` and untrapped as `PAGE_READWRITE` (`GetTrapProt()`), and all cached code is invalidated.

**File reads.**
- Wine's unix side writes `NtReadFile` data into memory directly, and FEX cannot catch a fault taken on the unix side (`8e9f593c3`) [log].
- So `BTCpu64NotifyReadFile` (and WOW64's `BTCpuNotifyReadFile`, which has no special cases) invalidates the range after a successful read.
- Only for `P5R.exe` does it lock out compilation and unprotect the range for the duration of the read (`BeginUntrackedWriteLocked()`). `179b4423a` narrowed this to that one game, because blocking reads that never return hung a PhysX installer [log].
- The comment states what remains: asynchronous reads are untracked, and a read into a page FEX has write-protected can still fault in Wine.

**What Wine must provide.** The before and after notifications for allocation, protection, free, map, unmap and read; the cross-process queue; the CHPE area and doorbell; `__wine_unix_call_dispatcher`; `__wine_syscall_dispatcher` or the ARM64EC syscall table [src: each is looked up by name in `InitSyscalls()`, `UnixLib::Init()` and `BTCpuProcessInit()`]. Missing names make FEX fall back (unix library) or refuse to start (`InitSyscalls()`).

**Images.**
- `ImageTracker` keeps every mapped PE image. Each gets a code-map ID: XXH3 of the lower-cased file name, XORed with `SizeOfImage << 32 | TimeDateStamp` (`ComputeCodeMapId()`).
- With `EnableCodeCachingWIP` it writes a code map for the main image and loads AOT caches ([07](07-code-cache-and-performance.md)).

## 10. Memory

- **Allocator hooks.** `Source/Windows/Common/Allocator.cpp` `SetupHooks()` gives FEXCore the page size and two unix-library hooks: `VirtualName` (names a region, like Linux's `PR_SET_VMA`) and `VirtualTHPControl` (`madvise`). The JIT code buffer allocator is a `PooledAllocatorVirtualWithGuard` named "FEXMem_CPUBackend" (`Context.h`, `CPUBackendAllocator`).
  - MinGW builds force `ENABLE_FEX_ALLOCATOR` on (`CMakeLists.txt`).
  - `154ff43d7` added `MEM_TOP_DOWN` to FEX allocations that had filled the low 4 GB on ARM64EC, which made a game's Lua JIT run out of memory [log].
- **Overcommit.** `Source/Windows/Common/OvercommitTracker.h` `OvercommitTracker` emulates Linux-style overcommit for ranges the core marks (`MarkOvercommitRange()`). A fault inside such a range commits memory and continues. Under Wine it commits from the start of the allocation to the end of the region that holds the fault; on Windows it commits at most 64 KiB from the faulting page (`MaxFaultCommitSize`).
- **JIT guard page.** `Source/Windows/Common/JITGuardPage.h` `HandleJITGuardPage()`: a fault in the thread's one-page `JITGuardPage` long-jumps to `RestartJump` with `JITGuardOverflowArgument`. `35518a5fa` (Jul 2026) ignores inactive guard ranges [log].
- **Call-return stack.** `Source/Windows/Common/CallRetStack.h` reserves `CALLRET_STACK_SIZE` (0x400000 bytes, `InternalThreadState.h`) with a guard page on each side, named "FEXMem_CallRetStacks", huge pages off.
  - The pointer starts a quarter of the way in, so a few underflows fault rarely.
  - Any fault in that range resets the pointer to that default (`HandleAccessViolation()`) and logs "Call-ret stack inbalance". The pointer is a prediction aid, so a reset costs speed, not correctness [inferred from the reset].

## 11. CPU features, statistics and logging

**What the host is.**
- `Source/Windows/Common/CPUFeatures.cpp` reads the host's ID registers from the registry key `Hardware\Description\System\CentralProcessor\<n>` (values such as "CP 4030" for ISAR0 and "CP 4000" for MIDR). It collects every core's MIDR into `CPUMIDRs`, the list that the errata code in `Source/Common/HostFeatures.cpp` `HandleErrata()` reads.
- `FetchHostFeatures()` then:
  - forces `SupportsSVE128` and `SupportsSVE256` off "until wine/windows gain support for SVE context save/restore";
  - under Wine, allows the TPIDRRO CPU index only when the unix library's `PR_GET_TPIDRRO_CPU` prctl returns 1 (`SupportsTPIDRRO_CPU()`);
  - passes `IsWine` as `SupportsCacheMaintenanceOps`. `7d0cf9b16` fixed this check being inverted [log].

**What Windows code sees.**
- The constructor reports `PROCESSOR_ARCHITECTURE_AMD64` on ARM64EC and `PROCESSOR_ARCHITECTURE_INTEL` on WOW64. It sets a fixed baseline of feature bits (up to SSSE3 and SSE4.1, with CMPXCHG16B, NX and 3DNow!), adds SSE4.2, XSAVE, AVX and AVX2 only when FEX's own CPUID reports them, and takes `MaximumProcessors` from CPUID leaf 1 (EBX bits 16–23, plus 1).
- `IsFeaturePresent()` answers the `PF_*` queries from those bits.
- WOW64 gained AVX in `5009290f7` (13 Nov 2026), which is in no release tag at the pin [log].
- [F7] `kit/wine/results/2026-12-02-d3d12-probe-1.txt`, on F7 Wine 7014: 8 processors; the CPU presented as GenuineIntel "Oryon-1"; AVX and AVX2 yes, AVX-512F no.
  - "Oryon-1" is FEX's name for Qualcomm part 0x001 (`FEXCore/Source/Interface/Core/CPUID.cpp`, `ARM_ORYON_1`).
  - So `HandleErrata()` takes its Oryon branch on this phone and sets `SupportsRAND` false [inferred].

**Statistics for overlays.**
- With `ProfileStats` and only under Wine, `StatAlloc` asks the unix library for a shared-memory file `fex-<pid>-stats` (Unix pid, `shm_open`).
- Each thread gets a slot (`AllocateSlot()` in `ThreadInit()`), and the file is deleted when the `StatAlloc` object is destroyed (`~StatAlloc()`, `Source/Windows/Common/SHMStats.cpp`); after a forced termination that may never run [inferred].
- The counters are read in [07](07-code-cache-and-performance.md).

**Logging** (`Source/Windows/Common/Logging.cpp` `Init()`).
- Nothing is logged while `SilentLog` is true, the default.
- With `FEX_SILENTLOG=0`, messages go to `__wine_dbg_output`, so they appear wherever Wine's debug output goes. Without Wine they go to `%LOCALAPPDATA%\fex-<pid>.log`.
- Each line carries the level letter and the thread ID.

**The Turnip variable.**
- `SetupEnvironmentVariableValues()` sets `tu_override_uncached_as_cache_coherent=true` in the unix environment through `__wine_set_unix_env`, unless the Windows environment already has it.
- The reason given: uncached memory is slow under the atomic-heavy code that x86 emulation produces. It is set from inside FEX so that native ARM64 programs do not get it (`b7bfbc3fc`) [log].
- The comment warns that the interface "may also not be long-term viable". Mesa's Turnip reads the name as a driconf option (tu_drirc_gen.py in the pinned Mesa tree).

## 12. The unix-side library and wine_builtin.bin

**The unix-side library.**
- `Source/Windows/UnixLib/` builds `libarm64ecfex.so` and `libwow64fex.so` from one source file, linked against `rt`.
- It exists because some host facilities have no NT equivalent. Its calls (`FEXUnixLibFunctions`) are: hardware TSO, kernel unaligned atomics, `madvise`, VMA names, the statistics file (create, grow, delete), mapping a file for the disk cache, the Unix pid, and the TPIDRRO check.
- The argument structures must match between the two Windows modules and Linux; each has a `static_assert` on its size.

**Loading** (`Source/Windows/Common/FEXUnixLib.cpp` `Init()`).
1. It needs `__wine_unix_call_dispatcher`.
2. It first tries `MemoryWineLoadUnixLibByName`, with the comment "Not supported in Proton at all, but supported in upstream WINE".
3. Then it tries `MemoryWineUnixFuncs` on its own `__ImageBase`, with the comment "Supported in Proton 11 and Experimental (2026-06-26)".
4. If neither works, every helper returns failure, and FEX runs without hardware TSO, VMA names, statistics or the disk-cache file mapper [src: each helper checks `Available()`].

`84e127a63` (9 Jul 2026) and `6c58fef22` (30 Jun 2026) fixed TSO through the Proton path and loading through the new mechanism [log].

**`Source/Windows/wine_builtin.bin`** is 32 bytes: "Wine builtin DLL" and zeros. `patch_library_wine` in `Source/Windows/CMakeLists.txt` writes it at byte offset 64 of each DLL (`dd bs=32 count=1 seek=2`). That is the gap after the DOS header where Wine looks for its builtin-DLL marker [inferred from the offset; Wine's check was not read].

## 13. Build, install, and how a launcher picks FEX

**Build.**
- Clang only: GCC and MSVC are refused (`CMakeLists.txt`). The toolchain file calls `<triple>-clang`, as llvm-mingw provides.
- `Data/CMake/toolchain_mingw.cmake` takes `MINGW_TRIPLE`. `arm64ec-w64-mingw32` builds `Source/Windows/ARM64EC/`, and `aarch64-w64-mingw32` builds `Source/Windows/WOW64/`. Each also builds `FEXOfflineCompiler`.
- The DLLs link statically with `-nostdlib` (plus static libc++, libc++abi and libunwind) against FEX's own CRT and import libraries generated by `build_implib` from `Source/Windows/Defs/ntdll.def` and, for WOW64, `Source/Windows/Defs/wow64.def`. So they import from ntdll (and wow64) only.
- On MinGW, `clang::preserve_all` is used only from clang 22.1, and then with `-fno-asynchronous-unwind-tables`. The Tracy profiler backend is refused.

**Install.** `.github/workflows/wine_build/action.yml` configures the DLLs with `-DTUNE_ARCH=generic -DTUNE_CPU=none -DENABLE_JEMALLOC_GLIBC_ALLOC=False` and installs them to `/usr/lib/wine/aarch64-windows`. It builds the unix library natively as a separate CMake project (`Source/Windows/UnixLib/`) into `/usr/lib/wine/aarch64-unix`.

**Selection.**
- FEX's tree does not say how Wine chooses which emulator DLL to load [lead: Wine's loader and `wow64.dll` source at the Proton tag].
- `Source/Tools/pidof/pidof.cpp` finds FEX processes by the mapped names `libarm64ecfex.dll` and `libwow64fex.dll`.
- GameNative, from this repository's files only:
  - its FEX builds are named like "2611-gn-9" and chosen per container with "FEXCore Version"; the presets are "FEXCore Preset" (`kit/manifests/gtav-legacy.json`, `research/fps/notes/gtav-translation-stack.md`);
  - its launcher gives RockstarService.exe, RockstarSteamHelper.exe and SocialClubHelper.exe the safe memory-ordering settings under every preset (`kit/gamenative/README.md`);
  - its build carries at least one downstream patch (section 7, [web]).

## Invariants

- **I1.** FEX's own system calls never go through ntdll thunks before its call checker is installed (`InitSyscalls()`, the `*Native` wrappers in `Module.S`). If broken: an already patched thunk calls into a JIT that does not exist yet, and the process dies in `ProcessInit`.
- **I2.** `InSimulation` is set only while translated code runs, and cleared on every exit (`ExitFunctionEC`, `ResetToConsistentStateImpl()`). `0ab864da1` clears it before exception handling because "An exception in JIT code acts as a transition to ARM64EC code" [log]. If broken: Wine suspends or reports a context at the wrong place.
- **I3.** `InSyscallCallback` is set whenever FEX itself makes system calls while compiling, linking or handling an exception (`EmitSignalGuardedRegion`, `ScopedCallbackDisable`). If broken: notification callbacks re-enter FEX and deadlock on nested locks (`d25ed4b0b`).
- **I4.** Invalidate, then unprotect, with `CodeInvalidationMutex` held, and never hold `IntervalsLock` during invalidation (`HandleRWXAccessViolation()`, the comments in `InvalidationTracker.cpp`). If broken: another thread runs stale translations of freshly written code (`e97b18e24`).
- **I5.** Notifications on a thread without FEX state are ignored (`GetCPUArea().ThreadState()` checks in each ARM64EC `Notify*`). If broken: a crash on the threads Wine creates before `ThreadInit`.
- **I6.** An exported ARM64EC function has its entry-thunk offset in the 4 bytes before it, and only exit thunks use `blr x16` (the comment at `ExitFunctionSuspendResumePoint`). If broken: FEX "returns" into a function, or calls a garbage thunk address.
- **I7.** Settings are fixed at process start. Setting a `FEX_*` variable from inside a running process changes nothing in that process (`InitEnv()` copies the environment once).
- **I8.** The WOW64 bridge lies below 2 GB ("in the lower 2GB of the address space", `BTCpuProcessInit()`), because a 32-bit guest must reach it [inferred: the dispatcher compares the 32-bit RIP with its address].
- **I9.** SVE stays off on Windows hosts (`FetchHostFeatures()`). If broken: vector state is lost on every context switch, because Wine and Windows do not save SVE context.
- **I10.** WOW64 suspension and exceptions depend on Wine honouring a `ChpeV2CpuAreaInfo` that FEX installs in the TEB (`af0494046`). If broken: suspension falls back to slower paths, and 32-bit debug events fail.

## Pitfalls

- **P1.** A malformed JSON file in the `AppConfig` folder, or a malformed Config.json, kills every process that reads it (`ERROR_AND_DIE_FMT` in `LoadJSonConfig()`), and with `SilentLog` on there is no message.
- **P2.** `FEX_VOLATILEMETADATA=0` did nothing in FEX-2611; it is wired up from `feee41a76` on main and `0ec72ac1a` in FEX-2611.1 [log].
- **P3.** Extended-volatile-metadata ranges without listed instructions relax nothing at the pin in an image that has no PE volatile metadata (section 7); a test that expects them to relax TSO will see no change. In an image that does have PE metadata they widen its valid ranges, which can turn TSO off for unlisted instructions in blocks that hold a listed one.
- **P4.** `FEX_SMCCHECKS=full` on Windows keeps the write faults and adds per-instruction checks (section 9); it is the slowest SMC mode, not a fault-free one.
- **P5.** A service started by `services.exe` gets none of its parent's `FEX_*` variables except the three that locate the config files, so it runs on Config.json and its per-program file, not on the container's variables (not on FEX's bare defaults either, where those files set a value): [F7] `kit/wine/README.md`, patch 0006.
- **P6.** Holding locks across a blocking `NtReadFile` hung a PhysX installer; the locking variant is now reserved for `P5R.exe` (`179b4423a`) [log].
- **P7.** Invalidation in the "before" free callback fails for cross-process frees, because the memory is already gone. It is done after the free (`2faf2eb5b`) [log].
- **P8.** `NtTerminateProcess` under Wine sends SIGQUIT to every thread, and a thread that dies while holding a FEX mutex hangs the rest. `71444c94b` suspends them first; termination by another process is still unhandled [log].
- **P9.** FEX allocations without `MEM_TOP_DOWN` take low address space from 32-bit-pointer users on ARM64EC (`154ff43d7`) [log].
- **P10.** A pending suspend doorbell jumped through a wrong function pointer and crashed "many games with SDL+Dualsense" (`015f3cffb`) [log].
- **P11.** `CheckCall` read one entry past `NtDllRedirectionLUT` (a `b.hi` bounds test, `3a2b1c0b4`) [log].
- **P12.** WOW64 unix calls can return garbage in the upper 32 bits; the result is truncated now (`07a51e7f6`) [log].
- **P13.** On WOW64, `AccumulatedSMCCount` goes up for every access violation on a FEX thread that passes the guard checks, and `AccumulatedSIGBUSCount` for every exception in JIT code that is not a suspend. On ARM64EC they count only handled SMC faults and misalignment faults (`BTCpuResetToConsistentStateImpl()`, `ResetToConsistentStateImpl()`, `HandleUnalignedAccess()`). Compare the counters between the modules with care.
- **P14.** Once the Mono detector fires, page tracking is off for the whole process (section 9). A program that loads Mono and also patches other code relies on nothing else needing invalidation [inferred].

## How to change it

For the owner's private builds only (FEX's rule above).
1. **A new unix-library call.** Add it to `FEXUnixLibFunctions` and give it an argument structure with a `static_assert` in `Source/Windows/UnixLib/FEXUnixLib.h`. Add the handler to the table in `Source/Windows/UnixLib/FEXUnixLib.cpp`, and the caller (returning failure when `!Available()`) to `Source/Windows/Common/FEXUnixLib.cpp` and `.h`. Exemplar: `2d4f40bf7` (the TPIDRRO check touches all four files).
2. **A new translator export.** Add the name to the module's `.def` file, the signature to its `BTInterface.h`, and the body in its `Module.cpp`. Check the caller's signature in Wine's source first [lead].
3. **A per-program setting without Wine patches.** Add a file named after the executable plus .json to the `AppConfig` folder of the prefix's FEX config directory, containing `{"Config": {"TSOEnabled": "1"}}` (section 6).
4. **Test.** Run the MinGW tests (`unittests/FEXMingwTests/`, `BUILD_FEX_MINGW_TESTS`). CI builds both triples on self-hosted ARM64 MinGW runners (`.github/workflows/mingw_build.yml`). See [10](10-testing-and-debugging.md).

## How to check

- **See what FEX read.** Set `FEX_SILENTLOG=0` in the container's environment. The log then appears in Wine's debug output, with "FEX: Loaded FEXUnixLib" when the unix library loaded and "FEX: Kernel unaligned atomics enabled!" when the kernel accepted that prctl. A misspelt JSON key is *not* reported: the JSON files are parsed inside `LoadConfig()`, before `Logging::Init()` installs the message handler, and `LogMan` drops messages while no handler is installed (`FEXCore/Source/Utils/LogManager.cpp`), so the "Unknown configuration option" line is lost [inferred from the call order in `ProcessInit()` and `BTCpuProcessInit()`].
- **Prove that one process got a setting.** Patch 0009's event log does this on the F7 Wine: `fex_tso` is 1 for each process that started with the TSO variables ([F7] `kit/wine/README.md`, run 7013).
- **Attach a debugger to one program.** `FEX_STARTUPSLEEP=<seconds>` with `FEX_STARTUPSLEEPPROCNAME=<exe name>`.
- **Count SMC faults and unaligned atomics per thread.** `FEX_PROFILESTATS=1`, then read the shared-memory file `fex-<pid>-stats` ([07](07-code-cache-and-performance.md)).
- **Find FEX processes.** The `pidof` tool in `Source/Tools/pidof/`.

## In flux at the pin

- WOW64 AVX (`5009290f7`), fault-free synchronous signals on WOW64 (`5b5ac681f`) and the removal of the old synchronous-fault path (`065ea01e1`, which bumps the disk-cache version) are on main only, in no release tag [log]. GameNative's FEX-2611-based builds lack them [inferred from the tag].
- https://github.com/FEX-Emu/FEX/pull/6150 (extended volatile ranges) is open [web, read 3 Dec 2026].
- Unix-library loading has two paths. The Proton one is marked with a date (2026-06-26), so expect the newer Wine method to take over.
- ARM64EC debug registers are disabled code; `0c59ad2e2` "Arm64EC: Try to control debug registers" (Oct 2026) is a partial step [log].
- `__wine_set_unix_env` for the Turnip variable is flagged in its own comment as possibly temporary.

## Terms

- **ARM64EC:** the Windows ABI in which native ARM64 code and emulated x86-64 code share one process.
- **EC bitmap:** `EcCodeBitMap` in the PEB, one bit per 4 KiB page; set means native.
- **CPU area:** `CHPE_V2_CPU_AREA_INFO`, the per-thread block the TEB points to at 0x1788.
- **Doorbell:** `SuspendDoorbell`, the flag Wine sets to ask a thread in translated code to stop at the next block start.
- **Entry or exit thunk:** a compiler-made adapter for calls between the ARM64EC and x64 conventions.
- **FFS:** fast-forward sequence, an x64 stub in front of a native ntdll export that FEX's `CheckCall` skips.
- **Bridge:** the two `int 0x2e` instructions through which WOW64 guests call system services and unix calls.
- **RWX interval:** a range that is executable and writable, which FEX write-protects after compiling from it.
- **Volatile metadata:** PE load-config tables listing instructions and ranges that need x86 ordering.

## Not covered

- Wine's side of every interface: which Wine or Proton version calls which export, `services.exe`, kernelbase process creation, and Wine's builtin-DLL check. None of it is in FEX's tree.
- The JIT's suspend-check code, the call-return stack code generation and the TSO code generation themselves: [04](04-arm64-jit-backend.md) and [06](06-memory-model-tso-smc-signals.md).
- `Source/Windows/Common/CRT/IO.cpp`, `Source/Windows/Common/CRT/String.cpp` and most of `Source/Windows/Common/WinAPI/` were not read beyond their exports.
- GameNative's FEX fork: only this repository's notes about it were used.

<!-- anchors-ignore: WINE_F7_FEX_EXACT WINE_F7_SERVICE_FEX WINE_F7_FEX_EXACT_SET fex_tso TSODisabledRanges ForceDisabledGPR | Wine patch variables and the event-log field of this repository's kit/wine/patches/, and names proposed in FEX PR 6150 that are not at the pin -->

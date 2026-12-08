# FEX on Linux: the loader, the server, system calls, files, threads and thunks

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand, diagnose and configure FEX's Linux user mode; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** an x86 or x86-64 Linux program misbehaves under FEX on an ARM64 Linux host: it will not start ("Invalid or Unsupported elf file"), a path or `/proc` file looks wrong, a system call returns something odd, a fork or exec loses state, a seccomp-using program fails, a thunked GL or Vulkan library crashes, or you need FEXServer, the root filesystem or the gdb stub.
> **Read first:** [01](01-tree-build-config.md) for the configuration layers; [06](06-memory-model-tso-smc-signals.md) for the core's half of signals and self-modifying code; [10](10-testing-and-debugging.md) for the Linux test suites.
> **Covers:** `Source/Tools/FEXInterpreter/`, `Source/Tools/FEXServer/`, `Source/Common/FEXServerClient.cpp`, `Source/Tools/LinuxEmulation/` (all of `Source/Tools/LinuxEmulation/LinuxSyscalls/` except a full read of `Source/Tools/LinuxEmulation/LinuxSyscalls/SignalDelegator/GuestFramesManagement.cpp`), `ThunkLibs/` (README, generator interface, loader, the Vulkan interface head), `Data/binfmts/`, `Data/ThunksDB.json`, `Data/AppConfig/`, and the option entries of `FEXCore/Source/Interface/Config/Config.json.in` that this code reads.

**Not on the phone's usual path.** The owner's games run FEX as two Wine DLLs (ARM64EC and WOW64), described in [09](09-wine-arm64ec-and-wow64.md). In a normal GameNative container, GTA V's included, none of the loader, FEXServer, the Linux system-call layer or the thunks below runs [inferred: `Source/Windows/` builds its own frontends and the Linux tools are built only `if (NOT MINGW)` in `Source/Tools/CMakeLists.txt`]. The exception is GameNative's anti-cheat mode (1.4.2 prerelease, Edit container › General › Enable Anti-Cheat): it starts the programs in the game's folder as x86-64 glibc Wine under FEX's Linux mode, with FEX and FEXServer built for Android's libc, so this file's layer is then on the phone's path [doc: `research/gamenative/05-anti-cheat-mode.md`, section 1; not run on the phone]. Read this file to understand FEX as a whole, for that mode, or when a desktop ARM64 Linux host is in play.

## 1. The model in one screen

```
 binfmt_misc (magic for ELFCLASS32/64 + e_machine 3 or 0x3e, flags POCF)
   or a direct call:  FEX /path/to/x86-program args
        │
        ▼
 FEX  (Source/Tools/FEXInterpreter/FEXInterpreter.cpp, main())
   1. config: LoadConfig(program name)          ── FEX_PORTABLE changes where it looks
   2. FEXServerClient::SetupClient()  ──connect or fork──▶  FEXServer (one per user)
        ◀── rootfs mount path, log fd, code-map fds ──     mounts squashfs/EroFS root filesystem
   3. ELFCodeLoader: read main ELF + its PT_INTERP from the root filesystem
   4. CreateNewContext → SignalDelegator → x64 or x32 SyscallHandler → ThunkHandler
   5. map stack (128 MiB reserve, 8 MiB usable), vDSO thunk, interpreter, main ELF, brk
   6. build argv/envp/auxv on the guest stack; ExecuteThread(parent)
        │
        ▼
 guest `syscall` / `int 0x80` → SyscallHandler::HandleSyscall → seccomp filter (if any)
   → Definitions[nr] (passthrough svc, or a handler that translates structs, paths, memory)
```

- **One process per guest process.** FEX runs inside the guest's own Linux process. `fork` forks FEX; `execve` of an x86 program re-enters FEX through binfmt_misc or by re-executing `/proc/self/exe`.
- **The host kernel does the work.** Most system calls go straight to the ARM64 kernel with `svc #0`. FEX intervenes only where x86 and ARM64 Linux differ (32-bit layouts, `ioctl` structures, signals, `clone`), where FEX must keep its own books (memory map, executable pages, threads), or where it must lie (paths into the root filesystem, `/proc/cpuinfo`, the kernel version).
- **The root filesystem is an overlay by path, not a mount.** Absolute guest paths are looked up under `RootFS` first and on the host second.
- **Thunks** replace chosen x86 libraries (GL, Vulkan, libdrm, Wayland, ALSA, CUDA, and the vDSO) with stubs that call the matching ARM64 host library.

## 2. Map

| Path | What lives there | Start reading at |
|---|---|---|
| `Source/Tools/FEXInterpreter/FEXInterpreter.cpp` | The `FEX` executable's `main()`: config, server, allocator, context, kernel prctls, launch | `main()`, `FEX::Kernel::Init()`, `InterpreterHandler()` |
| `Source/Tools/FEXInterpreter/ELFCodeLoader.h` | ELF loading, stack, auxiliary vector, brk, personality | `class ELFCodeLoader`, `MapMemory()`, `SetupPointers()` |
| `Data/binfmts/` | binfmt_misc registrations (systemd `binfmt.d` or `update-binfmts`) | `FEX-x86_64.conf.in` |
| `Source/Tools/FEXServer/` | Per-user server: root filesystem mount, log sink, code-map aggregation | `Main.cpp` `main()`, `ProcessPipe.cpp` `WaitForRequests()` |
| `Source/Common/FEXServerClient.cpp` | Client side: socket names, start-on-demand | `SetupClient()`, `StartServer()`, `GetServerSocketPath()` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls.cpp`, `Syscalls.h` | `SyscallHandler`: dispatch, `execve`, `clone`, brk, fork locking | `HandleSyscallImpl()`, `ExecveHandler()`, `CloneHandler()` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls/` | Handlers shared by both bitnesses | `Passthrough.cpp` `RegisterCommon()`, `Thread.cpp` `ForkGuest()` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/x64/`, `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/` | Bitness-specific handlers, 32-bit types and `ioctl` translation | `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Syscalls.cpp`, `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Types.h`, `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/IoctlEmulation.cpp` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/FileManagement.cpp` | Root-filesystem redirection, thunk overlays, `/proc/self/exe` | `GetEmulatedFDPath()`, `FileManager::Open()` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/EmulatedFiles/EmulatedFiles.cpp` | Synthesised `/proc` and `/sys` files | `EmulatedFDManager::EmulatedFDManager()`, `GenerateCPUInfo()` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/SyscallsVMATracking.h`, `.cpp` | The guest memory map FEX keeps | `struct VMATracking`, `MappedResource` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/SyscallsSMCTracking.cpp` | `mmap`/`mprotect` wrappers, write-protect of code, SIGSEGV for SMC | `GuestMmap()`, `HandleSegfault()`, `MarkGuestExecutableRange()` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/LinuxAllocator.cpp` | 32-bit address-space allocator (`MAP_32BIT`) | `MemAllocator32Bit` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/SignalDelegator.cpp` | Host handler chain, guest sigaction table, masks | `HandleSignal()`, `GuestSigProcMask()` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/ThreadManager.cpp` | Thread list, pause/step, fork clean-up, cross-thread invalidation | `UnlockAfterFork()`, `InvalidateGuestCodeRange()` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/Seccomp/` | Seccomp emulation: BPF compiled to ARM64 | `SeccompEmulator.cpp`, `BPFEmitter.cpp` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/FaultSafeUserMemAccess.cpp` | Copy to and from guest memory that turns a fault into `EFAULT` | `CopyFromUser()`, `TryHandleSafeFault()` |
| `Source/Tools/LinuxEmulation/VDSO_Emulation.cpp` | Guest vDSO thunk, host vDSO lookup, signal-return code | `LoadVDSOThunks()`, `LoadFEXGeneratedCode()` |
| `Source/Tools/LinuxEmulation/Thunks.cpp` | Thunk dispatch table and host-library loader | `ThunkHandler_impl::LoadLib()` |
| `ThunkLibs/` | Generator (`ThunkLibs/Generator/`), per-library interfaces, guest and host build | `README.md`, `ThunkLibs/include/common/GeneratorInterface.h` |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/GdbServer.cpp` | gdb remote stub over a Unix socket | `OpenListenSocket()`, `ProcessPacket()` |
| `Source/Tools/FEXRootFSFetcher/`, `Source/Tools/FEXGetConfig/`, `Source/Tools/FEXBash/`, `Source/Tools/pidof/`, `Source/Tools/FEXOfflineCompiler/`, `Source/Tools/FEXConfig/` | Helper tools (section 12) | each `Main.cpp` |

## 3. How a guest program starts

**The executable is `FEX`.** The target in `Source/Tools/FEXInterpreter/CMakeLists.txt` is `add_executable(FEX ...)`. The old names are gone: `FEXLoader` was folded in by `727304131` (Sep 2025), the binary was renamed by `85e67f92c` (Sep 2025, which kept an installed copy called `FEXInterpreter`), and that copy was removed by `523bbef03` (9 Jul 2026, first in FEX-2608) [log]. A script or launcher that still calls `FEXInterpreter` or `FEXLoader` fails on a build from FEX-2608 on.

**binfmt_misc.** `Data/binfmts/FEX-x86.conf.in` and `FEX-x86_64.conf.in` register `@CMAKE_INSTALL_PREFIX@/bin/FEX` for ELF headers with class 1 or 2 and `e_machine` 3 or 0x3e, with flags `POCF` (preserve argv[0], open the binary and pass its fd, use the interpreter's credentials, fix the binary at registration). The `.in` files without `.conf` are the `update-binfmts` form (`USE_LEGACY_BINFMTMISC`). `QueryInterpreterInstalled()` treats FEX as installed when it was started with `AT_EXECFD`, or when both `/proc/sys/fs/binfmt_misc/FEX-x86` and `FEX-x86_64` exist, and never in portable mode. The answer is stored in `CONFIG_INTERPRETER_INSTALLED` and later decides how `execve` behaves (section 8).

**`main()` in order** (`FEXInterpreter.cpp`):
1. `DisableSBRKAllocations()` and a `GLIBCScopedFault` scope, so FEX's own heap never uses the guest's brk or glibc's allocator by accident.
2. Read `FEX_EXECVEFD`, `FEX_SECCOMPFD` and `FEX_EXECVEFD_PATH` from the environment and unset them (`StealFEXFDFromEnv()`). These carry state across an emulated `execve`.
3. `GCS::CheckForGCS()`: if the kernel has enabled an ARM64 guarded control stack (shadow stack) for the process, FEX dies with "Shadow stack is enabled which FEX is incompatible with!"; otherwise it locks the shadow-stack state so the guest cannot turn it on.
4. `FEX::Config::LoadConfig()` for the program name, then the meta layer.
5. `FEXServerClient::SetupClient()` connects to or starts FEXServer and sets `CONFIG_ROOTFS` to the path the server reports (section 4). This happens before anything reads `ROOTFS`, because a squashfs root filesystem only has a path once the server has mounted it.
6. Logging (`FEX::Logging::Init()`): `OutputLog` defaults to `server`, which sends log lines to FEXServer; `SilentLog` defaults to true [src: `Config.json.in`]. So a default run prints nothing.
7. A kernel older than 5.15 gets the warning "FEX requires kernel 5.15 minimum. Expect problems."
8. `ELFCodeLoader` reads the program and its `PT_INTERP` from the root filesystem first, then from the host path (`ResolveRootfsFile()` also follows absolute symlinks inside the root filesystem). Failure prints "Invalid or Unsupported elf file." and, on ARM64, the root filesystem path with "Use FEXRootFSFetcher to download a RootFS".
9. Allocators (`InitMemoryRegions()`, `InitAllocator()`, section 7), the context, `FEX::Kernel::Init()`, the signal delegator, the thunk handler, the x64 or x32 `SyscallHandler`, the optional gdb server.
10. Load the vDSO thunk, then `Loader.MapMemory()`, then the brk, then run the parent thread at `Loader.DefaultRIP()` with `RSP` from `GetStackPointer()`.

**`FEX::Kernel::Init()`** talks to optional kernel features through `prctl`: `PR_SET_MEM_MODEL` to `PR_SET_MEM_MODEL_TSO` when the kernel supports a hardware TSO mode and `TSOEnabled` is on, after which `SetHardwareTSOSupport(true)` turns off TSO emulation through atomics; `PR_ARM64_SET_UNALIGN_ATOMIC` (value `0x46455849`) for "downstream FEX kernel patches" that emulate unaligned atomics, driven by `StrictInProcessSplitLocks` and `KernelUnalignedAtomicBackpatching`; and `PR_SET_COMPAT_INPUT`, enabled for 32-bit guests and disabled for 64-bit ones because the parent may have been a 32-bit guest. Each is skipped silently when the `PR_GET_MEM_MODEL`-style query fails, so a stock kernel shows no error.

**The stack** (`ELFCodeLoader::MapMemory()`): FEX reserves `FULL_STACK_SIZE` (128 MiB) `PROT_NONE` at the top of the guest address space, scanning down a page at a time with `MAP_FIXED_NOREPLACE`, and makes the top `STACK_SIZE` (8 MiB) readable and writable with `MAP_GROWSDOWN`. The reservation is first tried at `1 << 47` minus 128 MiB for 64-bit guests (fewer bits on a host with a smaller VA) and at 4 GiB minus 128 MiB for 32-bit guests, so when that range is free it ends, and the stack tops out, at the top of that space: `1 << 47` (less on a smaller host) or 4 GiB. **Why:** wine-preloader maps `[0x7FFFFE000000, 0x7FFFFFFF0000)` with `MAP_FIXED` and expects the stack to own it; without the reservation FEX's later allocations (typically a JIT code buffer) land there and get overwritten (the comment above `StackPointerBase`). `MAP_GROWSDOWN` is there because glibc's `dlopen` of a library with an executable `PT_GNU_STACK` calls `mprotect` with `PROT_GROWSDOWN`, which fails with `EINVAL` on a mapping that lacks it. A 32-bit ELF without `PT_GNU_STACK` gets an executable stack and `READ_IMPLIES_EXEC`, as on x86.

**Load addresses.** The interpreter is loaded first, top-down, as the kernel does. A dynamic main ELF with an interpreter is hinted at two thirds of the task size (`TASK_SIZE_64` is `1 << 47`, `TASK_SIZE_32` is `1 << 32`), plus a random page offset unless the personality has `ADDR_NO_RANDOMIZE`. The brk is `BRK_SIZE` (8 MiB) placed directly after the ELF when it fits.

**The auxiliary vector** is built in `MapMemory()`. Values copied from the host: `AT_UID`, `AT_EUID`, `AT_GID`, `AT_EGID`, `AT_CLKTCK`, `AT_SECURE`. Values FEX sets: `AT_PAGESIZE` = `FEX_PAGE_SIZE`, `AT_FLAGS` = 0, `AT_HWCAP` and `AT_HWCAP2` from the emulated CPUID (`CalculateHWCaps()`: leaf 1 EDX and leaf 7), `AT_MINSIGSTKSZ` from the size of an x86 signal frame (`CalculateSignalStackSize()`, larger with AVX), `AT_PLATFORM` = `x86_64` or `i686`, `AT_RANDOM`, `AT_EXECFN`, `AT_PHENT` (0x38 or 0x20), AT_PHDR (key 3), `AT_BASE`, `AT_ENTRY`, and `AT_SYSINFO_EHDR` when the vDSO thunk loaded. 64-bit guests get the legacy vsyscall page at 0xFFFFFFFFFF600000 recorded with `AddVirtualPage()` only (nothing is mapped there). 32-bit guests get `AT_SYSINFO`, which points to the vDSO thunk's entry, or to a page FEX writes with `int 0x80; ret` when there is no vDSO thunk, because newer glibc requires one. `RemapArgumentData()` points the kernel's `arg_start`/`arg_end` at the guest's argv with `PR_SET_MM_MAP`, so `/proc/<pid>/cmdline` shows the guest command line.

## 4. FEXServer and the client

**What it is.** One long-lived process per user (per socket name) that every FEX process connects to. It provides, by request type (`enum class PacketType` in `Source/Common/FEXServerClient.h`): `TYPE_GET_ROOTFS_PATH` (the mount point), `TYPE_GET_LOG_FD` (a pipe whose reader thread prints log lines with PID, TID and a relative time stamp), `TYPE_GET_PID_FD`, `TYPE_KILL`, and the code-cache requests `TYPE_QUERY_CODE_MAP` and `TYPE_POPULATE_CODE_CACHE` with `TYPE_POPULATE_CODE_CACHE_NO_MULTIBLOCK`-style variants. The code-cache side (aggregating code maps and running `FEXOfflineCompiler` through `RunOfflineCompiler()`) is described in [07](07-code-cache-and-performance.md#5-the-aot-code-cache-and-code-maps).

**Start on demand.** `FEXServerClient::StartServer()` forks and executes `FEXServer` from the directory of the running `FEX` if a file of that name is there, else `FEXServer` from `PATH`. The child waits on a pipe that the server closes when ready (`PipeScanner::ClosePipes()`). The server then deparents itself with a fork unless `INVOCATION_ID` is set (systemd would otherwise kill it), calls `setsid()`, and becomes a child subreaper so the squashfuse or erofsfuse helper cannot escape.

**Sockets.** The server listens on an abstract Unix socket named `<uid>.FEXServer.Socket` (or `ServerSocketPath`) and on a path socket in the first of `XDG_RUNTIME_DIR`, `TMPDIR`, `TMP`, `TEMP`, `TEMPDIR`, else `/tmp` (`GetTempFolder()`, `GetServerSocketPath()`). The client tries the abstract name first, then the path, because abstract sockets fail across a network namespace. A Steam-support build (`FEX_STEAM_SUPPORT`) skips the global socket and keeps one per game directory.

**Logging.** In builds without `FEX_STEAM_SUPPORT` the log-reader thread always runs; the `#ifndef` around `EnableLoggingThread = true` in `Main.cpp` says the opposite of the comment above it, so trust the code.

**Lifetime.** `ProcessPipe::WaitForRequests()` waits forever while it has clients or runs in the foreground; with none it exits after `RequestTimeout`, which `SetConfiguration()` sets from `-p/--persistent` or 1 second. Options: `-k` kill, `-f` foreground, `-p [n]` persistent, `-w` wait for the running server to exit (`ArgumentLoader.cpp`).

**Root filesystem images.** `SquashFS::InitializeSquashFS()` mounts the configured `RootFS` with `erofsfuse` or `squashfuse` when `FEX::FormatCheck::IsEroFS()` or `IsSquashFS()` recognises it, under the folder from `GetServerMountFolder()`. Inside pressure-vessel that folder is prefixed with `/run/host/`, and the client does not ask for the root filesystem path at all (`SetupClient()`), because pressure-vessel provides `FEX_ROOTFS` itself.

## 5. The root filesystem and emulated files

**The lookup rule** (`FileManager::GetEmulatedFDPath()`): a path is redirected only when it is absolute, is not `/`, and is resolved against `AT_FDCWD` (an absolute path ignores `dirfd`, as in the kernel). Relative paths and `*at()` calls with a real directory fd are not redirected: they resolve wherever the guest's directory fd points. Otherwise the order is:
1. A thunk overlay for exactly that path (section 10) wins.
2. Else the path is opened relative to `RootFSFD` (an `O_PATH` fd of `RootFS` opened once in the `FileManager` constructor) with `openat2(..., RESOLVE_IN_ROOT)`, so `..` and absolute symlinks cannot climb out. If that fails with `EXDEV` (a magic `/proc` link was involved), FEX retries with plain `openat`.
3. If the root filesystem has no such file, the host path is opened.

Symlinks are followed by hand when the call follows them (`FollowSymlink`): an absolute link target is re-resolved inside the root filesystem, after stripping a `RootFS` prefix that a `/proc` link may have exposed (`StripRootFSPrefix()`).

**Writes go to the host.** `ShouldSkipOpenInEmu()` skips the root filesystem for `O_CREAT`, `O_WRONLY` and `O_APPEND`, so `open(path, O_WRONLY)` writes the host file even when the root filesystem has one of that name. `O_RDWR` without those flags still prefers the root filesystem copy. An x86 program that edits a file under `/etc` in place therefore edits the root filesystem copy, while one that rewrites it with `O_CREAT|O_TRUNC` writes the host's [inferred from `ShouldSkipOpenInEmu()`].

**`/proc/self/exe`.** `GetSelf()` replaces `/proc/self/exe`, `/proc/thread-self/exe` and `/proc/<pid>/exe` with the guest program's path (`APP_FILENAME`), because the real link points at `FEX`. `IsSelfNoFollow()` handles the `AT_SYMLINK_NOFOLLOW` forms of `stat`. `execve` does the same substitution (section 8).

**Emulated files** (`EmulatedFDManager`). After a successful read-only open, `ReplaceEmuFd()` reads the opened fd's real path and, if it is one of these, `dup2`s a sealed temporary file over it:

| Path | Content | Why |
|---|---|---|
| `/proc/cpuinfo` | One block per host CPU built from the emulated CPUID (vendor, family, model, model name, flags, `cpu MHz` and `bogomips` from leaf 0x15); fixed `cache size: 512 KB`, `address sizes: 40 bits physical, 48 bits virtual`, empty `bugs` | Programs parse it for features |
| `/proc/sys/kernel/osrelease`, `/proc/version` | The guest kernel version (below), "Linux version X.Y.Z (FEX@FEX) (clang) #<git describe> SMP <build date>" | Version checks |
| `/sys/devices/system/clocksource/clocksource0/current_clocksource` | `tsc` | Wine trusts the TSC only if this says so; without it Horizon Zero Dawn ran its physics in slow motion (the comment there) |
| `/sys/devices/system/cpu/online`, `present` | `0-<n-1>` | CPU count |
| `/proc/self/auxv`, `/proc/<pid>/auxv` | The guest auxiliary vector | The host one is ARM64's |

Because the match is on the opened file's path, the emulation applies whether the guest named `/proc/self/auxv` or `/proc/<pid>/auxv`, but only for the PID FEX had when it built the table (`getpid()` in the constructor).

**The guest kernel version** is the host version clamped to [5.15, 6.11]:

```cpp src=Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls.cpp
uint32_t SyscallHandler::CalculateGuestKernelVersion() {
  // We currently only emulate a kernel between the ranges of Kernel 5.15.0 and 6.11.0
  return std::max(LinuxVersion::KernelVersion(5, 15), std::min(LinuxVersion::KernelVersion(6, 11), GetHostKernelVersion()));
}
```

Some newer system calls are registered only when the *host* is new enough (for example `mseal` needs host 6.10, `RegisterCommon()` in `Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls/Passthrough.cpp`), so the reported version and the available calls are decided separately.

**FEX's own files.** `FileManager::TrackFEXFD()` records the fds FEX owns (log, server socket, root filesystem fd) so that, in builds with assertions, a guest `close` of one is logged. `IsProtectedFile()` recognises FEX's internal files by inode, for Chromium/CEF, which closes every fd it finds in `/proc/self/fd/`.

## 6. The system-call layer

**Dispatch** (`SyscallHandler::HandleSyscallImpl()`):
1. If the thread has seccomp filters, run them first (section 9); an early result is returned without calling the handler.
2. Read the number from `RAX`. A number at or past `Definitions.size()` returns `-ENOSYS`.
3. Call `Definitions[nr]` with the arguments read from the guest registers by `GetArg()`: `RDI, RSI, RDX, R10, R8, R9` for 64-bit, `EBX, ECX, EDX, ESI, EDI, EBP` for 32-bit, masked to 32 bits for 32-bit guests.
4. Write the result to `RAX` (masked to 32 bits for 32-bit guests).
5. `HandleSyscall()` then adds 2 to `RIP` to step over `syscall` or `int 0x80`.

Step 5 exists since `91bbce5a9` (Sep 2026, first in FEX-2610): on Linux `syscall` now ends the translated block and the frontend advances `RIP`, as ARM64EC and WOW64 already did; the same commit bumped the disk-cache version [log]. A slot nobody registered calls `UnimplementedSyscall()`, which dies with "Unhandled system call: N"; `UnimplementedSyscallSafe()` returns `-ENOSYS` and is what deliberately unsupported calls use.

**Registration.** `REGISTER_SYSCALL_IMPL(name, fn)` registers for both bitnesses; `REGISTER_SYSCALL_IMPL_X64` and `REGISTER_SYSCALL_IMPL_X32` for one. Both handlers inherit `RegisterSyscall_64()` and `RegisterSyscall_32()` as no-ops from the base class, and each of `x64SyscallHandler` and `x32SyscallHandler` overrides only its own, so a shared registration lands in the handler of the running bitness only. The argument count is deduced from the function type. `SyscallPassthrough3<SYSCALL_DEF(read)>` and its siblings issues `svc #0` with the host number of the same-named ARM64 call (`Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls/Passthrough.cpp`).

**No inline system calls any more.** The JIT used to emit some system calls directly. `f1f81f9de` and `673e826e4` (8 Oct 2025, first in FEX-2511) removed that and its flags [log]: every guest system call now goes through `HandleSyscall()`. The `NeedsSeccomp` option's description still says it "Disables inline syscalls"; that description is stale, and the option now only gates seccomp (section 9).

**32-bit guests.** `x32SyscallHandler` registers the shared handlers, then the `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/` ones that translate. Guest structures are declared in `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Types.h` with `compat_ptr<T>` (a 4-byte pointer) and annotations such as `FEX_ANNOTATE("alias-x86_32-timespec")` and `FEX_ANNOTATE("fex-match")`. The `struct_verifier` test target runs `Scripts/StructPackVerifier.py` (libclang) over `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Types.h`, the `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Ioctl/` headers listed in `HEADERS_TO_VERIFY`, and `Source/Tools/LinuxEmulation/LinuxSyscalls/x64/Types.h`, compiled for x86-64 and for AArch64 (`Source/Tools/LinuxEmulation/CMakeLists.txt`). An `alias-x86_32-<name>` annotation asks that FEX's structure have the same layout as the system's `<name>` compiled for 32-bit x86 (`CompareAliases()`); `fex-match` asks that FEX's structure come out the same on both architectures it is compiled for (`CompareCrossArch()`). A new 32-bit structure without its annotations is not checked.

**`ioctl`.** 64-bit guests pass `ioctl` straight through (`REGISTER_SYSCALL_IMPL_X64(ioctl, SyscallPassthrough3<...>)`), since x86-64 and AArch64 Linux share their layouts. 32-bit guests go through `ioctl32()`, which indexes a 256-entry table by `_IOC_TYPE(request)`. Every type defaults to `BasicHandler`, which passes the call through unchanged; V4L2 and DRM types get translating handlers. For DRM, FEX learns the driver of each fd from `DRM_IOCTL_VERSION` (querying it itself when the guest did not) and keeps a per-thread LRU cache (`DRMLRUCacheFDCache`). Known names get their own handler (`amdgpu`, `radeon`, `msm`, `nouveau`, `i915`, `panfrost`, `lima`, `vc4`, `v3d`, `virtio_gpu`); `asahi`, `panthor` and `xe` are passed through quietly; any other name is passed through with the log line "Unknown DRM device". If the version query fails, the call returns `-EPERM`. `CheckAndAddFDDuplication()` carries the driver over to fds made by `dup`. **Consequence:** a 32-bit `ioctl` whose type is not in the table and whose structure contains pointers or 64-bit fields reaches the kernel with the wrong layout [inferred from `BasicHandler`].

**Guest memory access.** Handlers that read or write guest memory through a pointer use `FaultSafeUserMemAccess::CopyFromUser()` and `CopyToUser()` (`FaultSafeUserMemAccess.cpp`): byte loops in naked ARM64 assembly whose single load or store is a global label. A SIGSEGV whose PC is that label is turned into a return of `EFAULT` by `TryHandleSafeFault()`, called first in `HandleFrontendSIGSEGV()`. The `VerifyIsReadable()` family exists only to check arguments: with assertions on it probes the memory and asserts; in a release build it only tests for `nullptr` and calls `ERROR_AND_DIE_FMT` (`Syscalls.h`). So in a release build a guest that passes a NULL pointer to such a call kills the process instead of getting `EFAULT`.

## 7. Memory: the 32-bit address space, VMA tracking and self-modifying code

**64-bit guests.** `InitMemoryRegions(true)` calls `Setup48BitAllocatorIfExists()`. On a host with at least 48 bits of VA it steals `[0x8000'0000'0000, 0x1'0000'0000'0000)`, the half of a 48-bit space that x86-64 user code cannot address, and makes it the space FEX's own allocator uses (`FEXCore/Source/Utils/Allocator.cpp`), so FEX's allocations do not take addresses the guest could use. `InitAllocator(true)` returns nothing: guest `mmap` goes to the kernel (`GuestMmap()`), except `MAP_32BIT` (`X86_64_MAP_32BIT`, 0x40), which is served by `MemAllocator32Bit`.

**32-bit guests.** `InitMemoryRegions(false)` reserves `[4 GiB, 8 GiB)` as a safety net for 32-bit address arithmetic that overflows. `InitAllocator(false)` installs `FEXCore::Allocator::SetupHooks()`, whose 64-bit allocator manages everything from `0x1'0000'0000` up (`LOWER_BOUND` in `FEXCore/Source/Utils/Allocator/64BitAllocator.cpp`), so FEX's own allocations stay above 4 GiB. It then temporarily steals `[0, 4 GiB)`, calls `malloc(1)` for as long as the result lands above 4 GiB, which exhausts jemalloc's pre-reserved arenas until `malloc` fails (asserted), and gives the low range back (the form since `503968891`, 1 Dec 2026). The guest's `mmap` then goes through a pass-through allocator to the kernel [src: `CreatePassthroughAllocator()`]. **Why:** jemalloc would otherwise take an 8 MiB arena out of the 32-bit space (the comment in `InitAllocator()`).

**`MemAllocator32Bit`** (`LinuxAllocator.cpp`) is a bitmap of the 4 GiB space in pages, searching top-down (`SearchDown` is true) from `TOP_KEY` (`0xFFFF'F000`), with the first 16 pages and the top page marked taken. `MAP_32BIT` requests start below `TOP_KEY32BIT` (`0x7FFF'F000`), the 2 GiB limit x86-64 defines for that flag.

**VMA tracking** (`SyscallsVMATracking.h`). FEX keeps its own map of guest mappings: `VMAs`, a `fextl::map` from page-aligned base to `VMAEntry` (offset, length, `VMAFlags` with `Shared`, `VMAProt` with `Readable`/`Writable`/`Executable`), each pointing to a `MappedResource` that identifies the backing object by `MRID` (`dev`, `id`; anonymous shared memory and SysV SHM use the special `dev` values `SpecialDev::Anon` and `SpecialDev::SHM`). All mappings of one resource are linked through `ResourcePrevVMA`/`ResourceNextVMA` from `FirstVMA`, so FEX can find every *mirror* of a shared page. It is used for three things: self-modifying-code protection, the code cache's file lookup (`LookupExecutableFileSection()`), and `mremap`.

**Locking.** `VMATracking.Mutex` is held **across the real system call**, not only while updating the map: `GuestMmap()`, `GuestMunmap()`, `GuestMremap()` and `GuestMprotect()` call the kernel inside the lock. This is the fix of `ad132267e` (May 2025): two threads doing `munmap` and `mmap` could complete in the kernel in one order and update FEX's map in the other, leaving FEX's map wrong; it caused consistent crashes during Steam game downloads [log]. Code invalidation happens after the lock is released (`InvalidateCodeRangeIfNecessary()`), because invalidation takes other locks.

**Self-modifying code** with the default `SMCChecks` of `CONFIG_SMC_MTRACK` (`Config.json.in`):
1. When the JIT compiles from guest pages, the core calls `MarkGuestExecutableRange()`, which `mprotect`s those pages to `PROT_READ` if the guest mapping is writable. For a shared mapping it protects every writable mirror found through the resource's VMA list.
2. A guest write then faults. `SyscallHandler::HandleSegfault()` finds the VMA, refuses if the guest mapping was not writable (a real guest fault), invalidates the translated code for that page in every thread (`ThreadManager::InvalidateGuestCodeRange()`), and restores `PROT_READ | PROT_WRITE` from the callback while the invalidation locks are still held. A write that spans two pages faults twice.
3. If the faulting write is inside the block being executed (not a single-instruction block), FEX spills the static registers and restarts at the dispatcher in single-instruction mode (`ENTRY_FILL_SRA_SINGLE_INST_REG`), so the write and its effect on the following instructions are both seen.

`HandleSegfault()` also serves two other faults: overflow or underflow of the call-return stack (it resets register x25 to the default location) and lazy finalisation of pages of a mapped code cache. `GuestMmap()`, `GuestMunmap()` and `GuestMremap()` invalidate the affected range too, so code from a library that is unmapped and remapped at the same address is not reused. The core's side of SMC, and the `CONFIG_SMC_FULL` mode, are in [06](06-memory-model-tso-smc-signals.md).

**The code cache hooks here** (only with `EnableCodeCachingWIP`, default off): `TrackMmap()` records executable file mappings; `GuestMprotect()` triggers a "delayed cache load" on the first `mprotect` to executable and non-writable of a resource marked `RequiresDelayedCacheLoad`, "a reliable heuristic that matches behavior of ld (for ELF) and Wine (for PE)" (the comment there), because relocations are written before that call. See [07](07-code-cache-and-performance.md).

## 8. Threads, fork, clone and exec

**Thread creation** (`CloneHandler()` in `Syscalls.cpp`, `HandleNewClone()` in `Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls/Thread.cpp`). A `clone` with `CLONE_THREAD` and `CLONE_SYSVSEM | CLONE_FS | CLONE_FILES | CLONE_SIGHAND` creates a new FEX thread object on a new host thread with its own stack, copies the parent's CPU state, sets `RAX` to 0, applies the new stack and `CLONE_SETTLS`, steps `RIP` past the system call, and runs it with `ExecuteThread()`. `CLONE_CLEAR_SIGHAND` returns `-EINVAL` on purpose: glibc 2.38 and later use it in `posix_spawn` and fall back when it fails (the comment there). A TLS pointer at or above `1 << 48` returns `-EPERM`.

**Fork** (`ForkGuest()`): FEX blocks all signals, takes every lock that must be consistent in the child (`SyscallHandler::LockBeforeFork()`: the thread manager's, the core's through `CTX->LockBeforeFork()`, then `CodeCachePatchingMutex` and `VMATracking.Mutex` with `std::try_lock`, backing off and retrying every 10 ms when another thread holds one), forks with a plain `clone` of `CLONE_FS | CLONE_FILES` plus the exit signal, and releases the locks on both sides (`UnlockAfterFork()`). In the child, `ThreadManager::UnlockAfterFork()` destroys the state of every other thread, keeps only the live one and resets the idle count; the PID and TID are refreshed and `FileManager::UpdatePID()` updates the `/proc/<pid>/exe` match. Clone flags FEX cannot reproduce in a thread or fork (namespaces, `CLONE_VM` without `CLONE_THREAD`, `CLONE_IO`, `set_tid`) go to `Clone2Handler()` or `Clone3Handler()` with a pre-allocated host stack.

**vfork is a fork that waits.** "We don't currently support a real `vfork` as it causes problems" (the comment in `ForkGuest()`): FEX forks, and the parent blocks in `ppoll` with all signals masked until a `O_CLOEXEC` pipe closes, which happens when the child `exec`s or exits. A child that writes to the parent's memory before `exec`, which a real `vfork` would allow, writes its own copy [inferred].

**Exec** (`ExecveHandler()` in `Syscalls.cpp`):
1. Flush and close the code map.
2. Resolve the path: absolute paths through the root filesystem first (`GetEmulatedPath(pathname, true)`); `/proc/self/exe` and its variants become the guest program's own path (Java and shapez.io re-execute themselves, the comment there); `execveat` with `AT_EMPTY_PATH` and an empty path reads the type from the fd.
3. Classify: x86-32 or x86-64 ELF, another architecture's ELF, a script (`GetShebangInterpFilename()`), or nothing (`-ENOEXEC`).
4. If FEX is registered with binfmt_misc and the target is an x86 ELF, call the real `execveat` and let the kernel start a new FEX. A foreign ELF or a script whose interpreter is a host binary also goes to the real `execveat`, with the root filesystem prefix stripped from the path when the file is the same as the host's (`GetHostPath(..., true)` compares size, inode and mode).
5. Otherwise re-execute `/proc/self/exe` (FEX itself) with the guest path prepended to the arguments.

State crosses the exec in environment variables, which the new FEX reads and unsets: `FEX_SECCOMPFD` (a sealed memfd with the serialised seccomp filters), `FEX_EXECVEFD` (the program fd for an fd exec, or since `1644d185c` (Oct 2026, first in FEX-2610) also the already-resolved file when binfmt_misc is not visible), and `FEX_EXECVEFD_PATH` (marks that fd as a real path, so `/proc/self/exe` shows the path, not `<Anonymous>`) [log]. `102e6dd2f` (Jan 2026) duplicates an fd passed to `execveat` when it has `FD_CLOEXEC`, because binfmt_misc fails with `ENOENT` on an anonymous fd with that flag [log]; the version check that would end the workaround is set to the placeholder `IsHostKernelVersionAtLeast(999, 0, 0)`.

## 9. Signals and seccomp at the Linux level

**Order of handling** (`SignalDelegator::HandleSignal()`): the host handler finds its thread from a pointer stored just below the alternate signal stack (`GetThreadFromAltStack()`), runs each registered host handler until one claims the signal, then the frontend handler, and only then delivers it to the guest (`HandleGuestSignal()`). Host handlers registered as *required*: SIGILL, SIGSEGV (twice: `HandleFrontendSIGSEGV()` for fault-safe copies, and `SyscallHandler::HandleSegfault()` for SMC), SIGBUS (unaligned atomics in JIT code, `BUS_ADRALN` only, fixed up by `HandleUnalignedAccess()`) and `SIGNAL_FOR_PAUSE` (63, used to stop threads for the gdb stub and `ThreadManager::Pause()`).

**Masks.** The guest's mask is kept in `SignalInfo.CurrentSignalMask`. `GuestSigProcMask()` applies the guest's request to that copy, then sets the host mask to it **minus** every required host signal, so FEX can still catch faults inside a guest that masks SIGSEGV. A signal that arrives while the guest has it masked is recorded as pending and re-raised with `tgkill` when the guest unmasks it (`CheckForPendingSignals()`). SIGKILL and SIGSTOP are never masked and cannot get a guest action (`RegisterGuestSignalHandler()` returns `-EINVAL`).

**glibc's setxid signal.** glibc installs its own handler for signal 33 (`SIGNAL_SETXID`) when a program calls `setuid` and friends. glibc does that the first time a program creates a thread, so `CreateNewThread()` (`Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls/Thread.cpp`) calls `CheckXIDHandler()` once, after the first guest thread starts, to reinstall FEX's handler; `SyscallHandler::NeedXIDCheck()` and `DisableXIDCheck()` make it one-shot.

**Frames.** Building and unwinding the x86 signal frame (`GuestFramesManagement.cpp`) and the spill and fill of statically allocated registers (`SpillSRA()`) are covered in [06](06-memory-model-tso-smc-signals.md). Fix commits there show how fragile it is: `762932354` (Aug 2026, an XMM register bug in `SpillSRA`) and `6d8effbcc` (23 Nov 2026, "Fixes bugs in guest management", after FEX-2611) [log].

**Seccomp.** Off unless `NeedsSeccomp` is set (default false): with it off, `seccomp()` and `prctl(PR_GET_SECCOMP)` return `-EINVAL` (`SeccompEmulator::Handle()`, `GetSeccomp()`). FEX sets it to 1 itself when it inherits filters through `FEX_SECCOMPFD`. With it on, each BPF filter is compiled to ARM64 by `BPFEmitter::JITFilter()` and run on every system call before dispatch (`ExecuteFilter()`). Results follow the kernel's priority order. `SECCOMP_RET_ERRNO` clamps the errno to 4095; `SECCOMP_RET_TRACE` behaves as if no tracer is attached (`-ENOSYS`), since FEX has no ptrace tracer support; `SECCOMP_RET_USER_NOTIF` is allowed through. Filters are inherited by threads and serialised across `execve`. `80caa9ec9` (24 Nov 2026) fixed `TSYNC` for sibling threads that had not set `PR_SET_NO_NEW_PRIVS`, and `e62883e80` (21 Nov 2026) fixed other seccomp issues; both came after FEX-2611 [log].

## 10. Thunks: forwarding a guest library to the host

**What it does.** A thunked library is an x86 shared object, built by FEX, that has the real library's exported symbols but forwards each call to an ARM64 host library. GL, Vulkan, EGL, libdrm, Wayland client, ALSA, CUDA and the vDSO are built (`ThunkLibs/GuestLibs/CMakeLists.txt`, `generate()` and `add_guest_lib()`); SDL2 and `fex_malloc` have directories but their targets are commented out at the pin; `ThunkLibs/libX11/` only builds a placeholder `libX11.so.6` (`PlaceholderX11`) that the GL guest library links against, not a thunk. `Data/ThunksDB.json` has no X11 or SDL2 entry.

**The transition.** The guest stub executes the FEX-only opcode `0F 3F` followed by a 32-byte SHA-256 of `library:function`; the core looks the hash up in `ThunkHandler_impl::Thunks` and calls the host function with a pointer to a packed argument structure on the guest stack (`ThunkLibs/README.md`, "Implementation outline"). Built-in entries are `fex:loadlib`, `fex:is_lib_loaded`, `fex:is_host_heap_allocation`, `fex:link_address_to_function` and `fex:allocate_host_trampoline_for_guest_function` (`Thunks.cpp`). Callbacks from host to guest go through `MakeHostTrampolineForGuestFunction()` and end with `0F 3E` (`CALLBACKRET`), which `LoadFEXGeneratedCode()` places in a guest page.

**Loading.** The guest library's constructor calls `fex:loadlib`. `ThunkHandler_impl::LoadLib()` `dlopen`s `<ThunkHostLibs>[_32]/<name>-host.so` (default `ThunkHostLibs`: `@CMAKE_INSTALL_FULL_LIBDIR@/fex-emu/HostThunks`) and calls its `fexthunks_exports_<name>` (dashes become underscores) to get the hash-to-function table. Any failure is fatal ("LoadLib: Failed to dlopen thunk library", "Failed to initialize thunk library ... Check if the corresponding host library is installed or disable thunking of this library."). The host library in turn `dlopen`s the real host library (`ldr.inl`, generated).

**The generator.** `thunkgen` (`ThunkLibs/Generator/`, libclang) reads a `lib<name>_interface.cpp` that specialises `fex_gen_config<function>` for each function and `fex_gen_type<type>` for types, pulls the signatures from the library's real headers, and emits `thunks.inl`, `function_packs.inl`, `function_packs_public.inl`, `function_unpacks.inl`, `ldr.inl`, `ldr_ptrs.inl` and `tab_function_unpacks.inl` (README). Behaviour is tuned with the tag types in `ThunkLibs/include/common/GeneratorInterface.h`: `custom_host_impl`, `custom_guest_entrypoint`, `returns_guest_pointer`, `callback_stub`, `custom_repack`, `opaque_type`, `ptr_passthrough`, `assume_compatible_data_layout`, `emit_layout_wrappers`. For 32-bit guests the generator repacks structures between layouts; where it cannot prove two layouts equal, an interface must say so explicitly (`assume_compatible_data_layout`) or the build fails [inferred from the annotations' comments]. The Vulkan interface, for example, sets `VK_USE_64_BIT_PTR_DEFINES 0` so non-dispatchable handles are `uint64_t` on both sides, marks the dispatchable handles `opaque_type`, and implements `vkGetDeviceProcAddr` and `vkGetInstanceProcAddr` by hand (`ThunkLibs/libvulkan/libvulkan_interface.cpp`).

**Enabling a library** (`FileManager::FileManager()`, `LoadThunkDatabase()`):
1. `ThunksDB.json` (global, then user config directory) names each library, its guest file (`"Library"`), its `"Depends"`, and the guest paths it replaces (`"Overlay"`). `@PREFIX_LIB@` expands to each library directory of the root filesystem's layout (multiarch `/usr/lib/x86_64-linux-gnu` and friends, or `lib64`/`lib`), and `@HOME@` to the home directory.
2. A `"ThunksDB": { "<name>": 1 }` object enables a library. It is read from, in order: the global config, the user config, the `ThunkConfig` file, then the app configs (`Steam_<SteamAppId>_<app>` and `<app>`, global then local), then `FEX_APP_CONFIG`. A later file overrides an earlier one, so an app config can turn a library off: the shipped `Data/AppConfig/steamwebhelper.json` sets `"GL": 0`.
3. For each enabled library and its dependencies, every overlay path maps to `<ThunkGuestLibs>[_32]/<Library>`. Those paths win over the root filesystem in the lookup of section 5, so the guest dynamic loader opens FEX's stub when it asks for `libvulkan.so.1`. A missing 64-bit guest library is fatal ("Requested thunking via guest library ... that does not exist"); a missing 32-bit one is skipped.

**Limits.** Only the exported functions the interface lists are forwarded. Structures with pointers need generator help on 32-bit. Window-system objects cross over through helpers (`X11Manager.h`). Two thunked libraries in one process must not share host symbol names: `b89ebd931` (Nov 2025) fixed a crash in UE5 games that load both GL and Vulkan, where the Vulkan library's initialiser called the GL library's host function by name [log]. `d96e48e24` (Sep 2026) fixed a Vulkan proc-address bug seen with XeSS and added `unittests/FEXLinuxTests/tests/thunks/vulkan_procaddr.cpp` [log].

## 11. The vDSO and the gdb stub

**vDSO** (`VDSO_Emulation.cpp`). `LoadVDSOThunks()` maps `<ThunkGuestLibs>[_32]/libVDSO-guest.so` at the top of the guest space (scanning down, as for the stack), then `LoadHostVDSO()` finds the host vDSO from `AT_SYSINFO_EHDR` and resolves `__kernel_*` or `__vdso_*` versions of `time`, `gettimeofday`, `clock_gettime`, `clock_getres`, `getcpu` and `getrandom`. A guest `clock_gettime` then runs as a thunk into the host vDSO, without a system call. Without the guest library there is no vDSO thunk (`AT_SYSINFO_EHDR` is absent) and glibc falls back to system calls [inferred]. `LoadFEXGeneratedCode()` also writes, into a guest page, `__kernel_sigreturn` and `__kernel_rt_sigreturn` for 32-bit guests when the vDSO thunk did not provide them, byte-for-byte as the kernel's ("GDB and unwinding libraries key off of these instructions", the comment there), and the `CALLBACKRET` stub. `8afda92a6` (May 2026) fixed a crash with the code cache when the guest library wrappers are not installed [log].

**gdb stub** (`GdbServer.cpp`, `GdbServer` option, default off). It listens on a Unix socket `<temp>/FEX_gdbserver/<pid>-gdb` and logs the command to use: `gdb-multiarch -ex "target extended-remote <path>"`. It supports `qXfer` reads of auxv, exec-file, features, libraries, threads and osdata (siginfo is announced in the `qSupported` reply but has no handler in `handleXfer()`), and `vFile` for reading files. **Breakpoints are accepted and ignored:** `CommandBreakpoint()` parses `Z`/`z`, pauses all threads and answers `OK` without setting anything. Use it to inspect a stopped or crashed process, not to break at an address.

## 12. The helper tools

| Tool | What it does | Notes from the source |
|---|---|---|
| `FEXRootFSFetcher` | Downloads a root filesystem image chosen from `https://rootfs.fex-emu.gg/RootFS_links.json`, verifies it with xxhash, optionally extracts it, and writes `RootFS` to the config | Options `-y`, `-x`, `-a`, `--distro-name`, `--distro-version`, `--distro-list-first`, `--force-ui` (`default`, `tty`, `zenity`). Not built with `BUILD_STEAM_SUPPORT` |
| `FEXGetConfig` | Prints configuration and host facts | `--current-rootfs` (the mounted path), `--tso-emulation-info`, `--test-fault-granularity`, `--identification-reg-info`, `-e/--all-emu-info`, `--app`, `--install-prefix`, `--version` |
| `FEXBash` | Runs the root filesystem's x86 bash under FEX | |
| `FEXpidof` (`Source/Tools/pidof/`) | `pidof` that matches the guest program inside FEX processes | Options `-s`, `-q`, `-z`, `-d`, `-o` |
| `FEXOfflineCompiler` | Compiles a code map into a code cache file; FEXServer runs it | `--outdir` (default `<cache dir>cache`), `--fileid`; see [07](07-code-cache-and-performance.md) |
| `FEXConfig` | Qt GUI editor for the config | Built with `BUILD_FEXCONFIG` |
| `FEXGDBReader` | GDB JIT-symbol reader | Built with `ENABLE_GDB_SYMBOLS` |
| `CodeSizeValidation`, `TestHarnessRunner` | Test tools | [10](10-testing-and-debugging.md) |

**Portable mode.** With `FEX_PORTABLE` set to a non-zero number, the config, data and app-config directories are taken relative to the directory of the running `FEX` (`ReadPortabilityInformation()` in `Source/Tools/CommonTools/PortabilityInfo.h`, `Source/Common/Config.cpp`), and binfmt_misc is ignored even when registered.

## Invariants

- **I1.** A guest system call that changes the memory map holds `VMATracking.Mutex` from before the kernel call until FEX's map is updated (`GuestMmap()`, `GuestMunmap()`, `GuestMremap()`, `GuestMprotect()`). Broken: FEX's map disagrees with the kernel's under thread races; SMC faults are mishandled or the code cache finds the wrong file (`ad132267e`).
- **I2.** Code invalidation (`ThreadManager::InvalidateGuestCodeRange()`) runs without the VMA lock held, except the SIGSEGV path, which takes it shared with signals masked (`MaskSignalsAndLockMutex`). Broken: deadlock between a thread compiling and a thread unmapping.
- **I3.** FEX's own allocations never come from the guest's address range. 32-bit guests rely on the 64-bit allocator hooks owning everything above 4 GiB; FEX code must allocate through `FEXCore::Allocator` or `fextl`, not the system `mmap` or the glibc allocator. Broken: 32-bit guests lose address space or collide with FEX (`2cab87fbd` gave back about 8 MiB used by statistics and the call-return stack; `14a01eff7` fixed `fmt::format` calls that went to glibc's allocator) [log].
- **I4.** Host signals FEX needs (SIGILL, SIGSEGV, SIGBUS, 63) are never masked on the host, whatever the guest asks (`GuestSigProcMask()`). Broken: a guest that blocks SIGSEGV hangs or dies on its first SMC write.
- **I5.** Every state that a child of `fork` inherits locked must be in `LockBeforeFork()`/`UnlockAfterFork()`. Broken: the child deadlocks on a mutex held by a thread that no longer exists.
- **I6.** Every new 32-bit structure in `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Types.h` or `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Ioctl/` carries its `alias-x86_32-*` and `fex-match` annotations so `struct_verifier` checks it. Broken silently: a field at the wrong offset.
- **I7.** Paths are redirected only when absolute and resolved against `AT_FDCWD` (`GetEmulatedFDPath()`). A handler that resolves paths another way bypasses the root filesystem and the thunk overlays.
- **I8.** After `HandleSyscall()`, `RIP` points past the 2-byte system-call instruction. Since `91bbce5a9` the frontend does this, not the JIT.

## Pitfalls

- **P1.** Calling `FEXInterpreter` or `FEXLoader`. Both names are gone (`523bbef03`, `727304131`) [log]; the binary is `FEX`.
- **P2.** Expecting log output. `SilentLog` defaults to true and `OutputLog` to `server`; set `FEX_SILENTLOG=0` and `FEX_OUTPUTLOG=stderr` (or a file) to see FEX's messages [src: `Config.json.in`; the `FEX_` environment form is described in [01](01-tree-build-config.md)].
- **P3.** Assuming writes land in the root filesystem. `O_CREAT`, `O_WRONLY` and `O_APPEND` opens bypass it (`ShouldSkipOpenInEmu()`).
- **P4.** Assuming seccomp works. It returns `-EINVAL` unless `NeedsSeccomp` is set; sandboxes that treat that as fatal fail at start.
- **P5.** Passing an fd with `FD_CLOEXEC` to `execveat` on a binfmt_misc host. Kernels fail with `ENOENT`; FEX duplicates the fd since `102e6dd2f`, first in FEX-2603 [log]; older releases have the bug.
- **P6.** Erasing the personality. `ELFCodeLoader` must OR into `personality(~0U)`'s result, not replace it: `f76170eab` fixed User-Mode Linux looping while trying to disable ASLR [log]. And keep the query 32-bit: Docker's seccomp filter compares `personality`'s argument as 64 bits, so 64-bit `-1` is refused (`f30816233`) [log].
- **P7.** Passing a 32-bit signed argument to a 64-bit host call without sign extension: `c7b6231cd` (`ftruncate`) [log]. 32-bit argument values arrive zero-extended from `GetArg()`.
- **P8.** Pointing a host structure at an `alloca` buffer that a loop reuses: `06b9e1390` fixed a use-after-free in the 32-bit `recvmmsg` [log].
- **P9.** Leaking per-thread stacks on thread exit: `86c492da1` fixed the pivot stack of threads that exit with the `exit` system call; a game that created 720 threads a second ran out of memory [log].
- **P10.** Using `UnimplementedSyscall()` for a call that programs probe: it kills the process. Use `UnimplementedSyscallSafe()` (`-ENOSYS`).
- **P11.** Off-by-one in the 32-bit TLS slots: only entries 12, 13 and 14 are valid (`37b143251`) [log].
- **P12.** Expecting gdb breakpoints to stop the program (section 11).
- **P13.** In a release build a NULL user pointer passed to a call that uses `VerifyIsReadable()` or `VerifyIsWritable()` kills the process; only `CopyFromUser()`/`CopyToUser()` return `EFAULT`.

## How to change it

The project's own pattern for a Linux system-call fix, from `c7b6231cd`, `37b143251` and `1644d185c` [log]:
1. Find the registration: `grep -rn 'REGISTER_SYSCALL_IMPL.*\b<name>\b' Source/Tools/LinuxEmulation/LinuxSyscalls/`. A pass-through in `Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls/Passthrough.cpp` that needs translation for one bitness moves to `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/` or `Source/Tools/LinuxEmulation/LinuxSyscalls/x64/` with `REGISTER_SYSCALL_IMPL_X32` or `_X64`.
2. For 32-bit structures, add or fix the type in `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Types.h` with its annotations; the struct verifier checks it.
3. Copy guest memory with `FaultSafeUserMemAccess` where a fault must become `EFAULT`.
4. Add a Catch2 program under `unittests/FEXLinuxTests/tests/` (`1644d185c` added `exec_fd_chain.c`; `d96e48e24` added a thunk test) and register it in that directory's `CMakeLists.txt`.

A new emulated file is one more `FDReadCreators[...]` entry in the `EmulatedFDManager` constructor. A new thunked library follows "Adding a new library" in `ThunkLibs/README.md`: an interface file, guest and host sources, a `generate()`/`add_guest_lib()` pair and its host counterpart, and a `ThunksDB.json` entry. For any of these in this repository: write it as a local patch for the owner's builds, marked as AI-written and not for upstream ([00](../00-ai-rules.md#fex)).

## How to check

- `FEXGetConfig -e` prints the emulation facts; `FEXGetConfig --current-rootfs` the mounted root filesystem.
- `FEXServer -k`, then `FEXServer -f` in a terminal, runs the server in the foreground (a second server refuses to start while one owns the socket, `InitializeServerPipe()`); with `OutputLog` at `server`, every FEX process's log appears there with PID and TID.
- `FEX_SILENTLOG=0 FEX_OUTPUTLOG=stderr FEX <program>` for one process.
- For a system-call trace from the handlers' own format strings (`SyscallHandler::Strace()`), uncomment `// #define DEBUG_STRACE` in `Syscalls.h` (`Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls.h`) in a private build; it is a source define, not a CMake option.
- `ninja struct_verifier` (or `ctest -R Test_verify`) after touching 32-bit types.
- The Linux test suites (`FEXLinuxTests`, POSIX, gVisor) are run as described in [10](10-testing-and-debugging.md#6-whole-program-and-external-suites).
- For a thunk: set `"ThunksDB": {"Vulkan": 1}` in an app config, run with logging on, and look for the debug-level line "LoadLib: <name> -> <path of the -host.so>" from `ThunkHandler_impl::LoadLib()`.

## In flux at the pin

- Seccomp and guest signal-frame fixes landed after FEX-2611: `80caa9ec9`, `e62883e80`, `6d8effbcc` [log]. A launcher's build based on FEX-2611 does not have them.
- `NeedsSeccomp`'s description still mentions inline system calls that no longer exist (section 6).
- The `execve` fd workaround waits on a kernel version that is still the placeholder 999 (section 8).
- The vfork emulation is marked as not correct in its own comment.

## Terms

- **Root filesystem (RootFS):** an x86 Linux userland FEX overlays by path; a directory or a squashfs/EroFS image mounted by FEXServer.
- **Overlay:** FEX's path redirection (section 5), not an overlayfs mount.
- **Thunk:** a guest stub that forwards a library call to a host library through opcode `0F 3F`.
- **Emulated file:** a `/proc` or `/sys` file FEX replaces with generated content.
- **VMA tracking:** FEX's own copy of the guest memory map.
- **Mirror:** another mapping of the same shared backing object.
- **MTRACK:** the default SMC mode: write-protect translated pages and invalidate on the write fault.
- **Required host signal:** a signal FEX keeps unmasked on the host whatever the guest's mask says.

## Not covered

- `Source/Tools/LinuxEmulation/LinuxSyscalls/SignalDelegator/GuestFramesManagement.cpp` (guest signal frames), `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Socket.cpp`, `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Semaphore.cpp`, `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/Signals.cpp` and most of `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/FD.cpp` were not read in full.
- The thunk generator's analysis and data-layout code (`ThunkLibs/Generator/analysis.cpp`, `data_layout.cpp`) and the per-library host code beyond the Vulkan interface's head.
- `ptrace`: `7ed9bea16` (Jun 2025) implemented "enough of ptrace to allow Ubisoft launcher" [log]; its extent was not read.
- FEXConfig's GUI, FEXRootFSFetcher's image list format, and the SquashFS mount details.
- How FEX's Linux user mode behaves under GameNative's anti-cheat mode, the one Android launcher known here to run it (the banner above): its Android-libc build of FEX and FEXServer was not read, and the phone's recorded runs used only the Wine DLLs.

<!-- anchors-ignore: FEX-x86 FEX-x86_64 POCF fexthunks_exports_ CALLBACKRET thunkgen thunks.inl function_packs.inl function_packs_public.inl function_unpacks.inl ldr.inl ldr_ptrs.inl tab_function_unpacks.inl FEX_SILENTLOG FEX_OUTPUTLOG struct_verifier | binfmt names, generated file and target names, and environment forms of config options built at compile time -->

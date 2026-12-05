# FEX: the source tree, the build and the configuration system

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand, build and configure FEX; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** you need to find where something lives in FEX, build it (Linux, ARM64EC or WOW64), choose or debug a configuration option, explain why an option did not take effect, or read host feature detection (including the Oryon errata).
> **Read first:** nothing. Then [09](09-wine-arm64ec-and-wow64.md) for how Wine loads the Windows modules, [07](07-code-cache-and-performance.md) for the cache options.
> **Covers:** `CMakeLists.txt`, `.gitmodules`, `Data/CMake/`, `Data/AppConfig/`, `FEXCore/Source/CMakeLists.txt`, `FEXCore/Scripts/`, `FEXCore/Source/Interface/Config/Config.json.in`, `FEXCore/Source/Interface/Config/Config.cpp`, `FEXCore/include/FEXCore/Config/Config.h`, `Source/Common/Config.cpp`, `Source/Common/HostFeatures.cpp`, `FEXCore/include/FEXCore/Core/HostFeatures.h`, `Source/Windows/Common/CPUFeatures.cpp`, `FEXCore/include/FEXCore/Core/Context.h`, `docs/`.

## 1. The model in one screen

FEX is one CMake project with three layers:

```
 FEXCore/            the translator: x86 decoder -> IR -> passes -> ARM64 JIT, plus config and allocator
   ^  (C++ API: FEXCore/include/FEXCore/)
 Source/Common/      shared front-end code: config loading, host feature detection
 Source/Tools/       Linux front end (FEXInterpreter + LinuxEmulation syscalls), FEXServer, FEXConfig, tools
 Source/Windows/     Windows front ends: ARM64EC module (arm64ecfex) and WOW64 module (wow64fex)
```

- **Build:** Clang only (GCC and MSVC are rejected by `CMakeLists.txt`), C++20, 64-bit host only, Linux or Windows (MinGW) only. Python 3.9 or newer generates the IR and configuration headers at build time.
- **Configuration:** every option is declared once in `Config.json.in`. A generator turns it into C++ enums, defaults, environment-variable names and a man page. At run time a stack of layers (global file, user file, application files, environment) is merged into one "meta" layer; later layers win.
- **Host features:** `Source/Common/HostFeatures.cpp` reads the ARM ID registers (on Windows, from the registry), applies CPU errata (two for Qualcomm Oryon), then applies the user's `HostFeatures` overrides. The result, a `FEXCore::HostFeatures`, is passed to `CreateNewContext()` and steers code generation.
- **Memory:** FEXCore must not allocate through glibc, so it uses `fextl::` containers backed by its own allocator. This matters for 32-bit guests, whose 4 GiB must stay free for the game.
- **Releases:** a tag `FEX-YYMM` near the start of each month; point releases (`.1`) are branches off main.

The phone runs FEX inside Wine as the ARM64EC module; the Linux front end is not used there. Everything in this file except the Linux-only paths applies to both.

## 2. Map

| Path | What lives there | Start at |
|---|---|---|
| `FEXCore/Source/Interface/Core/` | Frontend decoder, opcode dispatcher, CPUID, caches, JIT, dispatcher loop | `Core.cpp` (`ContextImpl::CompileBlock()`) |
| `FEXCore/Source/Interface/Core/X86Tables/` | Decode tables, one file per opcode map | [02](02-frontend-and-opcode-dispatcher.md) |
| `FEXCore/Source/Interface/Core/OpcodeDispatcher/` | x86-to-IR handlers for flags, vectors, AVX, x87, crypto | [02](02-frontend-and-opcode-dispatcher.md) |
| `FEXCore/Source/Interface/Core/JIT/` | ARM64 back end | [04](04-arm64-jit-backend.md) |
| `FEXCore/Source/Interface/IR/` | `IR.json`, emitter, pass manager, passes | [03](03-ir-and-passes.md) |
| `FEXCore/Source/Interface/Config/` | `Config.json.in` (every option) and `Config.cpp` (layers, merge, serialisation) | `MetaLayer::Load()` |
| `FEXCore/Source/Interface/Context/` | `ContextImpl`, the per-process state and its `ConfigOptions` cache | `Context.h` |
| `FEXCore/Source/Utils/` | Allocator, logging, threads, profiler, telemetry | `Allocator.cpp` |
| `FEXCore/include/FEXCore/` | The public API used by every front end | `FEXCore/include/FEXCore/Core/Context.h`, `FEXCore/include/FEXCore/Config/Config.h`, `FEXCore/include/FEXCore/Core/HostFeatures.h` |
| `FEXCore/include/FEXCore/fextl/` | `fextl::` containers that allocate through FEX's allocator | `allocator.h` |
| `FEXCore/Scripts/` | Build-time generators | `config_generator.py`, `json_ir_generator.py` |
| `CodeEmitter/CodeEmitter/` | FEX's own ARM64 instruction encoder (header-only, `.inl` per instruction class) | `Emitter.h` |
| `FEXHeaderUtils/FEXHeaderUtils/` | Header-only helpers: raw syscalls, filesystem without allocation, bit utilities | `Filesystem.h`, `Syscalls.h` |
| `Source/Common/` | Front-end shared code: config file loading, paths, host features | `Config.cpp` (`LoadConfig()`), `HostFeatures.cpp` |
| `Source/Tools/FEXInterpreter/` | The Linux ELF front end | `FEXInterpreter.cpp` |
| `Source/Tools/LinuxEmulation/` | Linux syscall emulation, signals, thunks, VDSO, gdb server | [08](08-linux-usermode.md) |
| `Source/Tools/` (others) | `FEXServer`, `FEXConfig` (Qt GUI), `FEXGetConfig`, `FEXRootFSFetcher`, `FEXOfflineCompiler`, `FEXBash`, `CodeSizeValidation`, `TestHarnessRunner` | `Source/Tools/CMakeLists.txt` |
| `Source/Windows/` | `Source/Windows/ARM64EC/` and `Source/Windows/WOW64/` modules, `Source/Windows/Common/` (CPU features from the registry, image and invalidation tracking), `Source/Windows/UnixLib/` | [09](09-wine-arm64ec-and-wow64.md) |
| `Source/Steam/` | Steam compatibility-tool integration (`BUILD_STEAM_SUPPORT`) and its own `Source/Steam/AppConfig/` | `CompatTool.cpp` |
| `ThunkLibs/` | Thunk generator and per-library thunks (GL, Vulkan, X11, SDL2, drm, wayland, asound, cuda, VDSO) | `ThunkLibs/README.md` |
| `unittests/` | ASM tests, InstructionCountCI, API tests, POSIX, gvisor, gcc target tests, thunk tests, MinGW tests | [10](10-testing-and-debugging.md) |
| `Data/` | `Data/AppConfig/` (installed application profiles), `Data/CMake/` (toolchains, find modules), `Data/binfmts/`, `Data/CI/`, `Data/ThunksDB.json` | below |
| `Scripts/` | Release, changelog, test runners, instruction-count tools, `aarch64_fit_native.py` | `generate_release.sh` |
| `docs/`, `FEXCore/docs/` | Design notes (below) | `docs/ProgrammingConcerns.md` |

### External code (`.gitmodules` and vendored)

| Directory | Kind | Used for |
|---|---|---|
| `External/vixl/` | submodule (FEX fork) | ARM64 disassembler and simulator; built only with `BUILD_TESTING`, `ENABLE_VIXL_DISASSEMBLER` or `ENABLE_VIXL_SIMULATOR` |
| `Source/Common/cpp-optparse/` | submodule | command-line parsing in tools |
| `External/fmt/` | submodule | formatting (`fextl::fmt` wraps it) |
| `External/xxhash/` | submodule | hashing (caches, rootfs); a system copy is preferred when not cross-compiling |
| `External/rpmalloc/` | submodule (FEX fork) | FEX's own heap (`ENABLE_FEX_ALLOCATOR`) |
| `External/jemalloc_glibc/` | submodule (FEX fork) | replaces glibc's allocator for host libraries and thunks (`ENABLE_JEMALLOC_GLIBC_ALLOC`) |
| `External/unordered_dense/` | submodule | hash maps; a system copy is preferred unless building for Steam |
| `External/range-v3/` | submodule | ranges in `Source/Common/` |
| `External/Catch2/` | submodule | C++ unit tests |
| `External/Vulkan-Headers/`, `External/drm-headers/` | submodules | thunk generation |
| `External/zydis/` | submodule | x86 disassembly of guest blocks (`ENABLE_ZYDIS`, option `X86Disassemble`) |
| `External/tracy/` | submodule | profiler backend `tracy` |
| `External/fex-posixtest-bins/`, `External/fex-gvisor-tests-bins/`, `External/fex-gcc-target-tests-bins/` | submodules | prebuilt test binaries |
| `External/SoftFloat-3e/`, `External/cephes/` | vendored | 80-bit x87 software float and transcendental functions (`cephes_128bit`) |
| `External/tiny-json/` | vendored | JSON parsing of configuration files |
| `External/code-format-helper/` | vendored | the format check in CI |

### The documentation, and what each file gives you

| File | Gives you |
|---|---|
| `docs/SourceOutline.md` | A generated list of source files with one-line descriptions, regenerated by `Scripts/generate_release.sh` at each tag; at the pin its heading reads FEX-2611 |
| `docs/ProgrammingConcerns.md` | Why FEX avoids the system allocator, and a long list of standard APIs that allocate behind your back (`std::function`, `std::filesystem`, `FILE`, `std::to_string`, `fmt::format`, `getpwuid`) |
| `docs/allocator_usage.md` | The two allocators: rpmalloc for FEX, `jemalloc_glibc` for host libraries and thunks, and `is_known_allocation` |
| `docs/CPUID.md` | FEX's own hypervisor CPUID leaves 4000_0000h and 4000_0001h (sub-leaves 0 to 10) |
| `docs/DeferredSignals.md` | Cooperative signal deferral: the reference counter and the fault page used to delay signals inside FEX's own code |
| `docs/ReleaseProcess.md` | The monthly tag, the release script, the PPA, the rootfs images |
| `FEXCore/docs/IR.md`, `Frontend.md`, `OpDispatcher.md`, `CPUBackends.md`, `MemoryModelEmulation.md` | Older design notes. `MemoryModelEmulation.md` (how each TSO access is lowered per ARM feature) is the most useful; `CPUBackends.md` still describes an IR interpreter that the build no longer contains (only `FEXCore/Source/Interface/Core/Interpreter/Fallbacks/` remains in `FEXCore/Source/CMakeLists.txt`) |

## 3. The build

### 3.1 Requirements (`CMakeLists.txt`)

| Check | Rule | Where |
|---|---|---|
| Compiler | Clang. GCC: fatal error "FEX doesn't support GCC". MSVC: fatal error | `CMakeLists.txt`, "Compiler Checks" |
| Clang version (Linux) | at least 13.0 (`CLANG_MINIMUM_VERSION`) | same |
| `preserve_all` attribute | probed; on MinGW it is used only with Clang 22.1 or newer, and then asynchronous unwind tables are turned off | `HAS_CLANG_PRESERVE_ALL` |
| Pointer size | 8 bytes only | "Platform Checks" |
| System | Linux or Windows only | same |
| Host CPU | AArch64 (and `arm64ec`); an x86-64 host only with `ENABLE_X86_HOST_DEBUG`, "/only/ a supported configuration for FEX CI" | "Architecture Handling" |
| Language | `CMAKE_CXX_STANDARD 20` | |
| Python | `find_package(Python 3.9 REQUIRED ...)` | "Externals" |
| Build type | `Release` when none is given; `Debug` forces `ENABLE_ASSERTIONS` | |

All C++ under `Source/` is compiled with `-fno-strict-aliasing` (`Source/CMakeLists.txt`). FEXCore targets add `-Werror=cast-qual`, `-Werror=ignored-qualifiers`, `-Werror=implicit-fallthrough`, `-fwrapv` and hidden visibility (`AddDefaultOptionsToTarget()` in `FEXCore/Source/CMakeLists.txt`).

### 3.2 Every `option()` and cache variable at the pin

| Option | Default | Effect |
|---|---|---|
| `BUILD_FEX_LINUX_TESTS` | FALSE | Build FEXLinuxTests (needs an x86 cross compiler, toolchains `toolchain_x86_32.cmake`, `toolchain_x86_64.cmake`) |
| `BUILD_FEX_MINGW_TESTS` | FALSE | Build FEXMingwTests (needs llvm-mingw, `LLVM_MINGW`, toolchains `toolchain_mingw_x86_32.cmake`, `toolchain_mingw_x86_64.cmake`) |
| `BUILD_THUNKS` | FALSE | Build the thunk libraries |
| `ENABLE_CLANG_THUNKS` | TRUE | Build thunks with Clang |
| `BUILD_FEXCONFIG` | TRUE | Build the Qt FEXConfig GUI (Qt6, else Qt5 REQUIRED); not on MinGW |
| `ENABLE_IWYU` | FALSE | include-what-you-use |
| `ENABLE_LTO` | TRUE | `CMAKE_INTERPROCEDURAL_OPTIMIZATION` |
| `ENABLE_COVERAGE` | FALSE | `-fprofile-instr-generate -fcoverage-mapping` |
| `USE_LINKER` | "" | `-fuse-ld=<value>` |
| `ENABLE_XRAY`, `ENABLE_UBSAN`, `ENABLE_ASAN`, `ENABLE_TSAN` | FALSE | Instrumentation and sanitizers |
| `ENABLE_ASSERTIONS` | FALSE (TRUE in Debug) | Defines `ASSERTIONS_ENABLED`; turns on the `LOGMAN_THROW_A_FMT` checks |
| `ENABLE_GDB_SYMBOLS` | TRUE if gdb's `jit-reader.h` header exists | `GDB_SYMBOLS_ENABLED`, builds FEXGDBReader |
| `ENABLE_STRICT_WERROR`, `ENABLE_WERROR` | FALSE | `-Werror` variants |
| `ENABLE_FEX_ALLOCATOR` | TRUE (forced TRUE on MinGW) | Builds rpmalloc; off "will very explicitly break 32-bit application execution" |
| `ENABLE_JEMALLOC_GLIBC_ALLOC` | TRUE (forced FALSE on MinGW) | Builds `jemalloc_glibc`; off breaks thunks |
| `ENABLE_GLIBC_ALLOCATOR_HOOK_FAULT` | unset (off) | Faults on any glibc allocation (`GLIBC_ALLOCATOR_FAULT`); a fatal error together with `ENABLE_JEMALLOC_GLIBC_ALLOC` |
| `ENABLE_OFFLINE_TELEMETRY` | TRUE | Telemetry files on shutdown |
| `ENABLE_COMPILE_TIME_TRACE` | FALSE | `-ftime-trace` |
| `ENABLE_LIBCXX` | FALSE | libc++ instead of libstdc++ |
| `ENABLE_CCACHE` | TRUE | ccache, if found |
| `ENABLE_VIXL_SIMULATOR` | FALSE | Run generated code in the vixl simulator (CI) |
| `ENABLE_VIXL_DISASSEMBLER` | FALSE | Needed for the `Disassemble` option |
| `ENABLE_ZYDIS` | FALSE | Needed for the `X86Disassemble` option |
| `USE_LEGACY_BINFMTMISC` | FALSE | Old binfmt_misc registration |
| `ENABLE_FEXCORE_PROFILER` | FALSE | Timeline profiler; `FEXCORE_PROFILER_BACKEND` is `gpuvis` (default) or `tracy` (not on MinGW) |
| `USE_PDB_DEBUGINFO` | FALSE | CodeView/PDB debug info |
| `BUILD_STEAM_SUPPORT` | FALSE | `FEX_STEAM_SUPPORT`: Steam paths, portable config, no FEXRootFSFetcher |
| `ENABLE_X86_HOST_DEBUG` | FALSE | Declared only on an x86 host; allows that host for CI |
| `TUNE_CPU` | `native` | `-mcpu`; on AArch64 `native` runs `Scripts/aarch64_fit_native.py` on `/proc/cpuinfo`, and falls back to `cortex-a78` when `Scripts/NeedDisabledSVE.py` reports bugged SVE; `none` adds nothing |
| `TUNE_ARCH` | `generic` | `-march`; on AArch64 `generic` means `armv8-a+crc` |
| `OVERRIDE_VERSION`, `OVERRIDE_HASH` | `detect` | Version string and commit hash; `detect` runs `git describe --abbrev=7` and `git rev-parse HEAD` |
| `DATA_DIRECTORY` | `${CMAKE_INSTALL_PREFIX}/share/fex-emu` | Becomes `GLOBAL_DATA_DIRECTORY`, the global config and AppConfig directory |
| `HOSTLIBS_DATA_DIRECTORY` | `${CMAKE_INSTALL_FULL_LIBDIR}/fex-emu` | Host thunk libraries |
| `X86_DEV_ROOTFS` | `/` | Sysroot for the x86 cross compilers |
| `TEST_JOB_COUNT` | "" | ctest parallelism |

`TUNE_CPU` matters for anyone packaging FEX: a build tuned with `native` on one machine bakes that CPU into FEXCore's object code (`FEX_TUNE_COMPILE_FLAGS` is applied to `FEXCore_object`, the `FEX` interpreter binary and the API tests, not to `FEXCore_Base`). Commit `ef51c7b0d` (16 Nov 2026) skips the tuning when `-march`, `-mcpu` or `-mtune` is already in the flags [log].

### 3.3 Windows modules (ARM64EC and WOW64)

There is one toolchain file for both, `Data/CMake/toolchain_mingw.cmake`. It takes `MINGW_TRIPLE` and uses `${MINGW_TRIPLE}-clang`, `-clang++`, `-windres`, `-dlltool` and `-ar` (so llvm-mingw's tools must be on `PATH`), links everything static, and forces 4096-byte file alignment and `-align-loops=1` (an LLVM bug workaround named in the file).

| Triple | CMake sees | Builds | Target |
|---|---|---|---|
| `arm64ec-w64-mingw32` | `ARCHITECTURE_arm64` and `ARCHITECTURE_arm64ec` | `Source/Windows/ARM64EC/` | `arm64ecfex` (exports in `libarm64ecfex.def`) |
| `aarch64-w64-mingw32` | `ARCHITECTURE_arm64` | `Source/Windows/WOW64/` | `wow64fex` (exports in `libwow64fex.def`) |

Both link `$<TARGET_OBJECTS:FEXCore_object>` directly, with `-static -nostdlib ... -lc++ -lc++abi -lunwind` and the compiler's libgcc file. Import libraries for `ntdll` and `wow64` are made at build time from `Source/Windows/Defs/` by `build_implib()`. After linking, `patch_library_wine()` writes the 32 bytes of `Source/Windows/wine_builtin.bin` ("Wine builtin DLL") at offset 64 of the DLL, so that Wine treats it as one of its own built-in modules (`Source/Windows/CMakeLists.txt`). The ARM64EC build also links `mincore`. FEX's CI builds both triples with `-DENABLE_LTO=False -DENABLE_ASSERTIONS=True -DBUILD_TESTING=False` (`.github/workflows/mingw_build.yml`). Which module Wine loads, and how, is in [09](09-wine-arm64ec-and-wow64.md).

### 3.4 What is generated at build time

| Output (under the build directory) | From | By | Contents |
|---|---|---|---|
| `generated/Config/Config.json` | `Config.json.in` | `configure_file()` | `@CMAKE_INSTALL_FULL_LIBDIR@` and `@CMAKE_INSTALL_PREFIX@` filled into the thunk path defaults |
| `include/FEXCore/Config/ConfigValues.inl` | that `Config.json` | `FEXCore/Scripts/config_generator.py` | one `OPT_BOOL(GROUP, ENUM, json, default)` (and the other `OPT_` types) line per option |
| `include/FEXCore/Config/ConfigOptions.inl` | same | same | the environment and JSON loaders, enum tables (`ENUMDEFINES`) and `Config_AffectsCodeGen`; FEXConfig builds its option table from `include/FEXCore/Config/ConfigValues.inl` (`Source/Tools/FEXConfig/Main.cpp`) |
| `generated/FEX.1`, `FEX.1.gz` | same | same, then `gzip -kf9n` | the man page, installed under `MAN_DIR` |
| `include/FEXCore/IR/IRDefines.inc`, `IRDefines_Dispatch.inc` | `FEXCore/Source/Interface/IR/IR.json` | `FEXCore/Scripts/json_ir_generator.py` | IR op structs, emitter functions, back-end dispatch ([03](03-ir-and-passes.md)) |
| `IR.md` | `IR.json` | `FEXCore/Scripts/json_ir_doc_generator.py` | IR documentation |
| `Data/AppConfig/<name>` | any file ending in .json.in in `Data/AppConfig/` | `configure_file()` | none exist at the pin; the two `.json` files are installed as they are |

The custom targets `CONFIG_INC` and `IR_INC` carry these; every FEXCore target depends on both (`AddDefaultOptionsToTarget()`). The commit hash is turned into a byte array (`GIT_HASH_ARRAY` in `CMakeLists.txt`) and written into `generated/git_version.h` from `FEXCore/include/git_version.h.in` (`FEXCore/CMakeLists.txt`); the AOT code cache stores it and refuses a cache whose hash differs (`FEXVersion` in `CodeCache.cpp`, [07](07-code-cache-and-performance.md)).

## 4. Memory allocation rules

**The rule:** code in FEXCore and FEXInterpreter does not allocate through glibc. It uses the `fextl::` containers (`fextl::string`, `fextl::vector`, `fextl::unordered_map`, `fextl::unique_ptr` via `fextl::make_unique`, `fextl::fmt::format`), whose allocator `fextl::FEXAlloc` calls `FEXCore::Allocator::aligned_alloc()` (`FEXCore/include/FEXCore/fextl/allocator.h`).

**Why** (`docs/ProgrammingConcerns.md`, `docs/allocator_usage.md`): FEX runs in the same address space as the guest. For a 32-bit guest, FEX reserves everything above 4 GiB and puts its own allocations there, so the game's 4 GiB is left alone; games "would quickly run out of virtual address space otherwise". Replacing the system allocator globally is not possible, because 32-bit thunks and their host libraries must allocate *below* 4 GiB to return guest-usable pointers. So there are two heaps:

- **rpmalloc** (`External/rpmalloc/`): FEX's heap. Its `mmap` and `munmap` go to FEXCore's VMA region allocator, which for a 32-bit guest hands out memory above 4 GiB and for a 64-bit guest passes through to the kernel (`docs/allocator_usage.md`). Built from `FEXCore/Source/Utils/Allocator/64BitAllocator.cpp` on Linux only.
- **jemalloc_glibc** (`External/jemalloc_glibc/`): replaces glibc's `malloc` by weak-symbol override, for every native library and the host side of thunks. Its `is_known_allocation` lets FEXCore tell which heap a thunk's pointer came from.

On MinGW the build forces `ENABLE_FEX_ALLOCATOR` on and `ENABLE_JEMALLOC_GLIBC_ALLOC` off (`CMakeLists.txt`), and `FEX::Windows::Allocator::SetupHooks()` routes FEX's allocator through the Unix library (`Source/Windows/Common/Allocator.cpp`).

**What new code must do:**
1. Use `fextl::` types, never `std::string`, `std::vector` with the default allocator, `std::make_unique`, `std::to_string`, `fmt::format` or `std::filesystem`. `FHU::Filesystem` (`FEXHeaderUtils/FEXHeaderUtils/Filesystem.h`) replaces the filesystem calls.
2. Treat `std::function` and capturing lambdas as allocating unless proven otherwise: the document says the only real check is the faulting build.
3. Where glibc allocation is unavoidable (Qt, a system API), scope it with `FEXCore::Allocator::YesIKnowImNotSupposedToUseTheGlibcAllocator` (`FEXCore/include/FEXCore/Utils/Allocator.h`), as `FEXInterpreter.cpp` does around early set-up.
4. Check with `-DENABLE_GLIBC_ALLOCATOR_HOOK_FAULT=TRUE -DENABLE_JEMALLOC_GLIBC_ALLOC=FALSE`: any glibc allocation faults. FEX's CI runs the suite that way (`.github/workflows/glibc_fault.yml`); thunks must be off for it.

Example of a non-obvious allocator: `Source/Common/Config.cpp` reads `/etc/passwd` by hand in `FindUserHomeThroughUID()` because `getpwuid` allocates.

## 5. The configuration system

### 5.1 Declaring an option

Each option is an entry under a group (`CPU`, `Emulation`, `Debug`, `Logging`, `Hacks`, `Misc`) in `FEXCore/Source/Interface/Config/Config.json.in`:

| Field | Meaning |
|---|---|
| `Type` | `bool`, `uint8`, `int32`, `uint32`, `uint64`, `str`, `strarray` (repeatable, appended), `strenum` (comma-separated names OR'd into a bit mask) |
| `Default` | A C++ expression as text (`"true"`, `"5000"`, `"FEXCore::Config::CONFIG_SMC_MTRACK"`) |
| `AffectsCodeGen` | `"true"` puts the option into `SerializeForCache()`, the configuration part of the disk-cache key ([07](07-code-cache-and-performance.md)); changing such an option means a different cache bucket. **Except** `strenum` and `strarray` options: `SerializeForCache()` defines `OPT_STRENUM` and `OPT_STRARRAY` as "Unsupported" and skips them whatever the flag says (`34ffd2d6e`: "A couple host feature options aren't serialized as they get explained elsewhere") [log]. The field must be present: the generator asserts on a missing one |
| `Desc` | Lines for the man page (`print_man_environment()`); FEXConfig does not read it |
| `Enums` | For `strenum`: name to text, for example `"ENABLESVE": "enablesve"` |
| `TextDefault` | The default as the man page shows it |
| `ArgumentHandler` | A conversion function in `FEXCore::Config::Handler` applied to the environment variable (only `SMCCheckHandler` at the pin) |
| `Comment` | Not used by the generator |

`UnnamedOptions` holds options with no JSON name that front ends set themselves: `INTERPRETER_INSTALLED`, `APP_FILENAME`, `APP_CONFIG_NAME`, `IS64BIT_MODE`, `DISABLE_VIXL_INDIRECT_RUNTIME_CALLS`, and `CONFIG_VERSION` (bump it to invalidate every cache).

From one entry the generator produces: the enum `CONFIG_<UPPERCASE>` (`FEXCore::Config::ConfigOption`), the JSON key (the entry's name as spelled), the environment variable `FEX_<UPPERCASE>`, the man page entry, and a typed getter. Code reads an option with `FEX_CONFIG_OPT(Name, ENUM)` (a member that reads the merged value) or `FEXCore::Config::Get_<ENUM>()` (`FEXCore/include/FEXCore/Config/Config.h`). Hot code does not call these per instruction: `ContextImpl` caches what it needs in its `ConfigOptions` struct (`FEXCore/Source/Interface/Context/Context.h`).

### 5.2 Layers and precedence

`FEXCore::Config::LayerType` lists the layers; the merge order is the separate array `LoadOrder` in `FEXCore/Source/Interface/Config/Config.cpp`, and **the two orders differ** (`LAYER_ARGUMENTS` is third in the enum and seventh in `LoadOrder`). `MetaLayer::Load()` walks `LoadOrder` and overlays each layer on the last, so a later layer wins:

| # | Layer | Source (`FEX::Config::LoadConfig()` in `Source/Common/Config.cpp`) |
|---|---|---|
| 1 | `LAYER_GLOBAL_MAIN` | `<global dir>/Config.json`; skipped for a portable install |
| 2 | `LAYER_MAIN` | `<user config dir>/Config.json`, plus its first matching `AppOverrides` block |
| 3 | `LAYER_GLOBAL_STEAM_APP` | `<global dir>/AppConfig/Steam_<SteamAppId>_<program>.json`, when `SteamAppId` is set; skipped for a portable install unless built with Steam support |
| 4 | `LAYER_GLOBAL_APP` | `<global dir>/AppConfig/<program>.json`; skipped for a portable install unless built with Steam support |
| 5 | `LAYER_LOCAL_STEAM_APP` | `<user config dir>/AppConfig/Steam_<SteamAppId>_<program>.json` |
| 6 | `LAYER_LOCAL_APP` | `<user config dir>/AppConfig/<program>.json` |
| 7 | `LAYER_ARGUMENTS` | `FEX::ArgLoader::ArgLoader` (`Source/Common/ArgumentLoader.h`); at the pin it parses no options, it only splits the program's arguments |
| 8 | `LAYER_USER_OVERRIDE` | the file named by `FEX_APP_CONFIG`, if it exists |
| 9 | `LAYER_ENVIRONMENT` | every `FEX_*` environment variable (`EnvLoader::Load()`) |
| 10 | `LAYER_TOP` | the meta layer itself (not merged into itself) |

Two exceptions to "later wins": `Env` and `HostEnv` are merged key by key (`MetaLayer::MergeEnvironmentVariables()`), so a later layer replaces one variable, not the list. And inside one file, the `Config` block is applied first and then the first `AppOverrides` entry whose wildcard matches the program name (`JSON::LoadJSonConfig()`, `FEXCore::Utils::Wildcard::Matches`); later matching entries are ignored.

**The program name** used for application files comes from `GetApplicationNames()` in `Source/Common/Config.cpp`: it skips `wine`, `wine64`, `wine-preloader` and `wine64-preloader` and takes the base name of the next argument, cutting at the last `\`. On Windows the ARM64EC and WOW64 modules pass the executable's base name instead (`ProcessInit()` in `Source/Windows/ARM64EC/Module.cpp`). After loading, `FEXCore::Config::ReloadMetaLayer()` expands paths (`RootFS`, `ThunkHostLibs`, `ThunkGuestLibs`, `ThunkConfig`, `OutputLog`), including named rootfs and thunk configs under the data directory. It also sets `PassManagerDumpIR` to `afteropt` when `DumpIR` is set to anything but `no` and `PassManagerDumpIR` is not set, and forces `MaxInst` to 1 when `SingleStep` is on.

### 5.3 Where the files live

| Directory | Chosen by (`Source/Common/Config.cpp`) |
|---|---|
| User config dir | `FEX_APP_CONFIG_LOCATION`; else `$HOME/.fex-emu/` if it exists (legacy); else `$XDG_CONFIG_HOME/fex-emu/`, defaulting to `~/.config/fex-emu/` (`GetConfigDirectory()`). With Steam support, `$STEAM_COMPAT_DATA_PATH/fex-emu/` |
| User data dir (rootfs, thunk configs, telemetry) | With Steam support, `$STEAM_COMPAT_DATA_PATH/fex-emu/`; else the legacy `~/.fex-emu/` if it exists, **which wins even over** `FEX_APP_DATA_LOCATION` (the override is read only after the legacy check); else `FEX_APP_DATA_LOCATION`; else `$XDG_DATA_HOME/fex-emu/`, defaulting to `~/.local/share/fex-emu/` (`GetDataDirectory()`) |
| Cache dir | `FEX_APP_CACHE_LOCATION`; else `$XDG_CACHE_HOME/fex-emu/` or `~/.cache/fex-emu/`; on Windows `%LOCALAPPDATA%\fex-emu\` (`GetCacheDirectory()`) |
| Global dir | `GLOBAL_DATA_DIRECTORY`, from `DATA_DIRECTORY` at build time; for a portable install, relative to the interpreter |
| Home on Windows | `WINEHOMEDIR` (its `\??\` prefix skipped), else `LOCALAPPDATA`, else `.` (`GetHomeDirectory()`) |

Installed application profiles live in `Data/AppConfig/` and are copied to `<global dir>/AppConfig/` (`Data/AppConfig/CMakeLists.txt`). At the pin there are two: `client.json` sets `HideHypervisorBit` to `1`; `steamwebhelper.json` sets only `ThunksDB` (`"GL": 0`). Steam builds carry their own profiles in `Source/Steam/AppConfig/`: the support came in `353f54f44` and the two profiles (Assassin's Creed Dx9 and Dx10 executables, both setting `X87ReducedPrecision` to `0`) in `37530900c`, both 26 Nov 2026 [log].

### 5.4 How values are parsed

- JSON values are strings: `{"Config": {"TSOEnabled": "1"}}`. Unknown keys are logged and skipped (`OptionMapper::MapNameToOption()`).
- **Booleans and integers go through `strtoull`/`strtoll` with base 0** (`FEXCore::StrConv::Conv()` in `FEXCore/Source/Common/StringConv.h`). So `"1"`, `"0"` and `"0x10"` work; **`"true"` reads as 0, which is false**. FEXConfig writes `"1"`/`"0"` (`ConfigModel::setBool()`).
- `strenum` values are comma-separated names, OR'd together; an unknown name is logged and skipped (`EnumParser()`). Every enum table starts with `off` = 0, which the generator always adds (`print_parse_enum_options()` in `config_generator.py`). A plain decimal number is passed through as the mask **only in an environment variable**: `EnumParser()` returns no value for a number, the environment loader then keeps the raw text, but the JSON loader calls the `Set()` overload that ignores an empty value, so a number in a JSON file leaves the option unset. Write names in JSON.
- `SMCChecks` is a `uint8`. Its environment variable accepts `none`, `mtrack` or `full` through `SMCCheckHandler()`, **which returns 0 (none) for anything else**. The JSON loader does not call the handler, so a JSON file needs the number (`0`, `1`, `2`), as FEXConfig writes it.

### 5.5 Every option at the pin

Defaults are from `Config.json.in`. "CG" marks `AffectsCodeGen`. **Bold** marks the options that matter most for games on the phone.

**CPU**

| Option | Type, default | CG | Meaning |
|---|---|---|---|
| **`Multiblock`** | bool, true | yes | Compile several blocks of a function together; the description warns of long compiles and stutter |
| `MaxInst` | int32, 5000 | yes | Maximum instructions in one block |
| `EnableCodeCachingWIP`, `EnableLazyCodeCachingWIP`, `EnableCodeCacheValidation` | bool, false | yes, no, no | The AOT code cache ([07](07-code-cache-and-performance.md)) |
| `JITFeatures` | strenum, off | marked yes, but not serialised (strenum, see 5.1) | `enablex87fip`: emulate the x87 FIP register (added `983aa475c`, 24 Oct 2026 [log]) |
| **`HostFeatures`** | strenum, off | marked yes, but not serialised (strenum); the resulting feature bits are hashed by `HashForCaching()` | `enable…`/`disable…` overrides, section 6 |
| `SmallTSCScale` | bool, true | yes | Scale the cycle counter up when its frequency is below 1 GHz (`TSC_SCALE_MAXIMUM`); shifts left until it reaches it (`ContextImpl` constructor in `Core.cpp`) |
| `HideHybrid` | bool, true | no | Report all cores as one type in CPUID (`CPUIDEmu::SetupHostHybridFlag()`); the commit's message asks "Required for Denuvo?" (`8bfa6b817`) [log] |
| `SoftwareRNG` | bool, false | yes | Emulate RDRAND/RDSEED in software without FEAT_RNG; default false since `9243efc24` |
| `CPUFeatureRegisters` | str, "" | no | Replace the ID registers: `isar0=…,pfr0=…,midr=…` in hex (`CPUFeaturesFromConfig`) |
| `DiskCache` … `DiskCachePruneStaleEntries` | see [07](07-code-cache-and-performance.md) | no | The per-block disk cache: `DiskCache` false, `DiskCacheFileMapping` true, `DiskCacheValidation` false, `DiskCacheRelocationFilter` true, `DiskCacheAnonCaching` true, `DiskCacheMemorySize` 0, `DiskCachePath` "", `DiskCacheRODBNames` "", `DiskCacheMaxFileSize` 1073741824 (1 GiB, index not included), `DiskCachePruneStaleEntries` true |

**Emulation**

| Option | Type, default | CG | Meaning |
|---|---|---|---|
| `RootFS` | str, "" | no | Path or name of an x86 rootfs (Linux front end) |
| `ThunkHostLibs`, `ThunkGuestLibs`, `ThunkConfig` | str | no | Thunk library folders and overlay config |
| `Env`, `HostEnv` | strarray | no | Add variables to the guest or host environment |
| `AdditionalArguments` | strarray | no | Extra arguments for the program |
| `DisableL2Cache` | bool, true | no | No L2 lookup cache (saves memory) |
| `DynamicL1Cache` | bool, true | no | L1 lookup cache sized by load; thresholds `DynamicL1CacheIncreaseCountHeuristic` 250 and `DynamicL1CacheDecreaseCountHeuristic` 50 lookups per second. Both defaults changed in `86acfb35a` (10 Mar 2026), whose message names memory as the reason [log] |
| `UndefinedFlagAcidTest` | bool, false | yes | Give undefined flags deliberately odd values, to find code that depends on them ([02](02-frontend-and-opcode-dispatcher.md)) |

**Debug**

| Option | Type, default | CG | Meaning |
|---|---|---|---|
| `SingleStep` | bool, false | yes | One instruction per block |
| `GdbServer` | bool, false | yes | GDB server (Linux) |
| `DumpIR` | str, `no` | no | Where IR dumps go: `no`, `stdout`, `stderr`, `server` or a folder |
| `PassManagerDumpIR` | strenum, off | no | `beforeopt`, `afteropt`, `beforepass`, `afterpass` ([03](03-ir-and-passes.md)) |
| `DumpGPRs` | bool, false | no | Print GPRs when the test harness ends |
| `O0` | bool, false | yes | Skip the optimisation passes |
| `GlobalJITNaming`, `LibraryJITNaming`, `BlockJITNaming` | bool, false | no | perf-map symbols for JIT code |
| `GDBSymbols` | bool, false | no | GDB JIT interface |
| `InjectLibSegFault` | bool, false | no | `LD_PRELOAD=libSegFault.so` |
| `Disassemble` | strenum, off | no | `dispatcher`, `blocks`, `stats`: vixl disassembly of host code |
| `X86Disassemble` | bool, false | no | Zydis disassembly of guest code (`ENABLE_ZYDIS` build) |
| `ForceSVEWidth` | uint32, 0 | yes | SVE width in the vixl simulator; also gates SVE256 (section 6) |
| `DisableTelemetry` | bool, false | yes | No telemetry (instruction-count CI) |

**Logging**

| Option | Type, default | Meaning |
|---|---|---|
| **`SilentLog`** | bool, **true** | Logging is off by default; set to 0 to see FEX's messages |
| **`OutputLog`** | str, `server` | `stderr`, `server` (FEXServer) or a file name; `stdout` was removed in `96033fd22` |
| `TelemetryDirectory` | str, "" | Telemetry folder override |
| `ProfileStats` | bool, false | Low-overhead per-thread statistics (shown by a supported MangoHud) |
| `EnableGpuvisProfiling` | bool, false | gpuvis profiler backend at run time |

**Hacks**

| Option | Type, default | CG | Meaning |
|---|---|---|---|
| **`SMCChecks`** | uint8, mtrack (1) | yes | Self-modifying code detection: `none` 0, `mtrack` 1 (page tracking), `full` 2 (validate before every run, slow) ([06](06-memory-model-tso-smc-signals.md)) |
| **`TSOEnabled`** | bool, true | yes | x86 memory ordering for GPR loads and stores; "Highly likely to break any multithreaded application if disabled" |
| **`VectorTSOEnabled`** | bool, false | yes | Also order vector loads and stores |
| **`MemcpySetTSOEnabled`** | bool, false | yes | Also make `REP MOVS` / `REP STOS` ordered |
| **`HalfBarrierTSOEnabled`** | bool, true | yes | Backpatch unaligned accesses to half-barrier sequences; the description warns that aligned accesses through the same code then lose atomicity |
| `StrictInProcessSplitLocks` | bool, false | no | Global lock for unaligned atomics that cross 16 bytes or a cache line |
| `KernelUnalignedAtomicBackpatching` | bool, true | no | Backpatch to avoid kernel round trips when the kernel's unaligned-atomic handler is on |
| **`VolatileMetadata`** | bool, true | yes | Use PE volatile metadata to relax TSO where the binary says it is safe (Windows modules) |
| **`X87ReducedPrecision`** | bool, false | yes | x87 in 64-bit doubles instead of 80-bit; faster, less exact, "may result in rendering bugs" |
| `StallProcess` | bool, false | no | Stall a process at start-up |
| `HideHypervisorBit` | bool, false | no | Clear the hypervisor CPUID bit (`client.json` sets it) |
| `StartupSleep`, `StartupSleepProcName` | uint32 0 (seconds), str | no | Sleep at start to attach a debugger |
| `MonoHacks` | bool, true | yes | Hook-based SMC handling and smaller blocks when Mono is detected |

**Misc**

| Option | Type, default | CG | Meaning |
|---|---|---|---|
| `ServerSocketPath` | str, "" | no | FEXServer socket override |
| `NeedsSeccomp` | bool, false | no | No inline syscalls, so seccomp filters work |
| **`ExtendedVolatileMetadata`** | str, "" | yes | WOW64/ARM64EC only: disable TSO for named modules or offset ranges, with per-instruction exceptions. Format `<module>;<begin>-<end>,…;<insn offset>,…`, modules separated by `:` |

For the phone, the options a game profile is most likely to touch are the TSO group, `Multiblock`, `SMCChecks`, `X87ReducedPrecision` and the `HostFeatures` overrides; what each costs is in [06](06-memory-model-tso-smc-signals.md) and [07](07-code-cache-and-performance.md), and how a Wine container passes them is in [09](09-wine-arm64ec-and-wow64.md).

## 6. Host feature detection

**Flow** (`Source/Common/HostFeatures.cpp`):

1. `FetchCPUFeatures()`: read the ID registers (`ID_AA64ISAR0_EL1` to ISAR3, `ID_AA64MMFR0_EL1` to MMFR3, `ID_AA64PFR0_EL1` to PFR2, ZFR0, SMFR0, `DCZID_EL0`, `MIDR_EL1`) with `mrs`, or parse `CPUFeatureRegisters` if it is set, then `FillFeatureFlags()`. On Windows, `FEX::Windows::FetchCPUFeatures()` reads them from the registry keys `CP 40xx` under `Hardware\Description\System\CentralProcessor\<n>` instead (`Source/Windows/Common/CPUFeatures.cpp`).
2. `FetchHostFeatures(Features, HostFeatures, …, CTR, MIDR)`: map ID fields to `FEXCore::HostFeatures` bits (`SupportsAtomics` from LSE, `SupportsRCPC` from LRCPC, `SupportsTSOImm9` from LRCPC2, `SupportsAFP`, `SupportsFlagM`, `SupportsMOPS`, …). Some are set unconditionally: `Supports3DNow` and `SupportsAVXInst` are true (AVX is emulated with 128-bit halves when SVE256 is absent, [05](05-flags-x87-and-vectors.md)). `SupportsCLZERO` needs `DC ZVA` with a 64-byte block. `DCacheLineLog2` comes from `CTR_EL0`. Float exception trapping is probed by writing FPCR and reading it back.
3. `HandleErrata(&HostFeatures, MIDR)`: CPU-specific workarounds (below).
4. `OverrideFeatures(&HostFeatures, ForceSVEWidth())`: apply the `HostFeatures` option. Enabling and disabling the same feature is an assertion. `enablecrypto`/`disablecrypto` set AES, CRC, SHA, PMULL-128 and AES-256 together. It returns at once when the option is 0. When any override is set, it then **resets SVE256 to `ForceSVEWidth >= 256`**, so any `HostFeatures` override turns SVE256 off unless `ForceSVEWidth` is 256 or more. With no override, SVE256 stays as detected (SVE2 with a vector length of at least 256 bits).

**SVE needs SVE2.** `ProcessFeatures.SupportsSVE128` is set from the SVE2 feature, not SVE (`FetchHostFeatures()`). On Windows (ARM64EC and WOW64) both SVE flags are forced off, "until wine/windows gain support for SVE context save/restore" (`CPUFeatures::FetchHostFeatures()` in `Source/Windows/Common/CPUFeatures.cpp`, `f44a7c95f`) [log]. So on the phone FEX never emits SVE, whatever the CPU has [inferred: the phone runs the ARM64EC module].

**CPU-specific code** (`HandleErrata()`):

| CPU | MIDR test | Workaround | Why | Commit |
|---|---|---|---|---|
| Qualcomm Oryon | implementer `0x51`, part `0x001` (`PartNum_Oryon1`) or `0x002` (`PartNum_Oryon3`) of the one MIDR passed in (Linux: `mrs midr_el1` on the calling core; Windows: processor 0's `CP 4000` registry value) | `SupportsRAND = false` | RNDRRS never returns a random number; x86 RDSEED must eventually succeed, and a guest looped forever | `b34c23fe3` (2024), extended to part 2 in `856fb1e63` (19 Apr 2026, "Snapdragon X2 Elite fixes") [log] |
| Arm Neoverse V2, V3, V3AE, Cortex-X3, X4, X925, C1-Ultra, C1-Premium | implementer `0x41`, any core in `CPUMIDRs` | `SupportsTSOImm9 = false` (no LDAPUR) | Arm erratum 3877900: LDAPUR runs with full acquire ordering, a large slowdown | `8cc967fa2` [log] |
| Ampere | implementer `0xc0` | `PreferZVAForVZero = SupportsCLZERO` | `DC ZVA` is faster there; the comment says that on Oryon `DC ZVA` "has dramatic stalls around barriers", so only Ampere uses it | `a6c9df1a6` [log] |

`856fb1e63` also says that Oryon-1 and Oryon-2 both report part 1 and Oryon-3 reports part 2, and that the X2 Elite still has a 19.2 MHz cycle counter. Which part number the Fold 7's Snapdragon 8 Elite reports is not in the tree; the phone's `/proc/cpuinfo` gives it (below), and the phone's DirectX 12 probe shows FEX presenting the CPU as "Oryon-1" [F7: `kit/wine/results/2026-12-02-d3d12-probe-1.txt`, GameNative's FEX-2611-based build], a name FEX gives only to implementer `0x51`, part `0x001` (`CPUMIDRs` in `FEXCore/Source/Interface/Core/CPUID.cpp`, the same at `FEX-2611`). So the MIDR FEX saw there has part 1, and the phone's own `/proc/cpuinfo` agrees: implementer `0x51`, part `0x001` [F7: `research/12-fold7-heat-fix/logs/2026-12-05-1447-cpu.txt`], so the Oryon RNG erratum above applies; the `midr_el1` register itself was not read. CPUID's product names for both parts are in `CPUIDEmu::SetupHostHybridFlag()` (`FEXCore/Source/Interface/Core/CPUID.cpp`).

**Per-core data:** `HostFeatures.CPUMIDRs` holds one MIDR per core, from `/sys/devices/system/cpu/cpu<n>/regs/identification/midr_el1` on Linux (`FillMIDRInformationViaLinux()`) or the registry on Windows. CPUID uses it to report a hybrid CPU unless `HideHybrid` is set.

**Hashing:** the first 64 bits of `FEXCore::HostFeatures` are a packed bit field (bits 0–37 used) that the disk cache hashes; SVE (128 and 256), the host type and the 64-bit mode live in the separate `ProcessFeaturesHash` (`HashForCaching()` in `FEXCore/include/FEXCore/Core/HostFeatures.h`). `36aec0d54` moved SVE and AVX there; `834c97656` (23 Nov 2026) moved AVX back into the bit field (`SupportsAVXInst`, bit 35) [log]. A new feature bit therefore changes the cache key.

## 7. The core's public interface

A front end does this (the Linux one, `Source/Tools/FEXInterpreter/FEXInterpreter.cpp`; the Windows modules follow the same order):

1. Load configuration: `FEX::Config::LoadConfig(ProgramName, envp, PortableInfo)`, then `FEXCore::Config::ReloadMetaLayer()`.
2. Set up memory: `FEXCore::Allocator::SetupHooks()`, and for a 32-bit guest reserve the space above 4 GiB (`InitMemoryRegions()` with `StealMemoryRegion()`).
3. Detect the host: `FEX::FetchHostFeatures(Is64BitMode)`.
4. `FEXCore::Context::Context::CreateNewContext(HostFeatures)` (`FEXCore/include/FEXCore/Core/Context.h`).
5. Install handlers: `SetSignalDelegator()`, `SetSyscallHandler()`, `SetThunkHandler()`.
6. `InitCore()`.
7. Create a thread: `CreateThread()` returns a `FEXCore::Core::InternalThreadState`.
8. `ExecuteThread(Thread)` runs guest code until the thread exits. `ContextImpl::ExecuteThread()` is in `FEXCore/Source/Interface/Core/Core.cpp`.

`InternalThreadState` (`FEXCore/include/FEXCore/Debug/InternalThreadState.h`) owns one of each per-thread compiler object: `OpDispatcher` (x86 to IR), `FrontendDecoder`, `PassManager`, `CPUBackend` (IR to ARM64), `LookupCache`. Compilation is per thread and synchronous. The guest register file is `CurrentFrame`, a `CpuStateFrame` placed directly before a page that can be made read-only to interrupt JIT code at block entry (`InterruptFaultPage`); a `static_assert` keeps it within 65,520 bytes so a single store with an immediate offset reaches it.

Other entry points a front end uses: `CompileRIP()`, `InvalidateCodeBuffersCodeRange()` (self-modifying code), `ReconstructCompactedEFLAGS()` (signal frames), `AddForceTSOInformation()` (volatile metadata), `MarkMonoDetected()`, `RunCPUIDFunction()`.

## 8. Releases and versions

- A tag `FEX-<YYMM>` "near the start of each month" (`docs/ReleaseProcess.md`). `Scripts/generate_release.sh` tags, regenerates `docs/SourceOutline.md`, commits it, and writes the changelog into the tag message.
- Tags in 2026 [log, `git tag`]: FEX-2601 (7 Jan), 2603 (4 Mar), 2604 (9 Apr), 2605 (8 May), 2607 (2 Jul), 2608 (4 Aug), 2609 (7 Sep), 2610 (7 Oct), 2611 (5 Nov). There is no FEX-2602 or FEX-2606. Point releases FEX-2609.1 (21 Sep) and FEX-2611.1 (11 Nov) are **not ancestors of main**: they are side branches, so `git describe` on main never shows them.
- The version a build reports is `git describe --abbrev=7` (at the pin `FEX-2611-149-gefe2bb7`) unless `OVERRIDE_VERSION` is set. A build from a tarball without git reports `FEX-Unknown`.

## Invariants

- **I1.** FEXCore and FEXInterpreter never allocate through glibc (`docs/ProgrammingConcerns.md`). Enforced by the `ENABLE_GLIBC_ALLOCATOR_HOOK_FAULT` CI job. Broken: 32-bit games run out of address space, or a thunk frees memory on the wrong heap.
- **I2.** An option that changes generated code has `AffectsCodeGen: "true"` (`SerializeForCache()` in `Config.cpp`), or, for a `strenum`, has its effect hashed elsewhere (`HostFeatures` through `HashForCaching()`). Broken: the disk cache serves code compiled under different settings. `JITFeatures` is marked but not serialised and has no other hash [inferred: no other reference to it in `DiskCache.cpp`].
- **I3.** `MetaLayer::Load()` merges in `LoadOrder`, not in `LayerType` order. Code that assumes the enum order gets the argument layer's precedence wrong.
- **I4.** `HandleErrata()` runs before `OverrideFeatures()` (`FetchHostFeatures()`), so a user `enable…` override can turn back on a feature an erratum disabled, for example `enablerng` on Oryon.
- **I5.** The `FEXCore::HostFeatures` bit field stays within 64 bits; `HashForCaching()` copies exactly `sizeof(uint64_t)` from its start.
- **I6.** `InternalThreadState` is standard layout and its fault page is within 65,520 bytes of `BaseFrameState` (`static_assert`s in `InternalThreadState.h`).

## Pitfalls

- **P1.** `"true"` in a FEX JSON file or environment variable is **false**. Values go through `strtoull` (`FEXCore::StrConv::Conv()`). Use `1` and `0`.
- **P2.** `FEX_SMCCHECKS=MTrack` (any spelling but lower-case `none`, `mtrack`, `full`) silently means *no* SMC detection (`SMCCheckHandler()` returns `"0"`). In JSON, write the number.
- **P3.** An option in a per-application file does nothing if the program name does not match the file name. Under Wine the name is the `.exe`'s base name, not `wine`; check what `GetApplicationNames()` or the Windows `ProcessInit()` computes.
- **P4.** Setting `enablesve` or `ForceSVEWidth` has no effect in the Windows modules: SVE is forced off afterwards in `Source/Windows/Common/CPUFeatures.cpp`.
- **P5.** Logging is off by default (`SilentLog` true). A "FEX printed nothing" report usually means this, not a silent success.
- **P6.** Marking an option that affects code `AffectsCodeGen: "false"` is caught by nothing at build time (leaving the field out stops the generator with an assertion). And a `strenum` or `strarray` option is never in the cache key even when marked `"true"`, so a new code-changing `strenum` needs its effect hashed some other way. `34ffd2d6e` (27 Aug 2026) introduced the per-option annotation in place of serialising every option [log].
- **P7.** An unknown `HostFeatures` name is logged and skipped (`EnumParser()`), so a typo leaves detection unchanged with only a log line, which `SilentLog` hides.

## How to change it

**Add a configuration option** (for a private build; exemplars `8bfa6b817`, `e7554e98f` [log]):
1. Add the entry to `FEXCore/Source/Interface/Config/Config.json.in` with `Type`, `Default`, `AffectsCodeGen` and `Desc`.
2. Read it where needed with `FEX_CONFIG_OPT(Name, ENUM)`; if it is read on a hot path, add it to `ContextImpl::ConfigOptions` (`FEXCore/Source/Interface/Context/Context.h`).
3. For a `HostFeatures` toggle: add the `ENABLE…`/`DISABLE…` pair to `Enums` and its `Desc` line, and one `ENABLE_DISABLE_OPTION` line in `OverrideFeatures()`.
4. Rebuild: the generator reruns because `CONFIG_INC` depends on the JSON.

**Add a CPU erratum:** add the part number and the test in `HandleErrata()`; if the flag changes generated code it already lives in the hashed bit field. Exemplar `856fb1e63` [log].

## How to check

- The merged configuration and host information on Linux: `FEXGetConfig -e` (`--all-emu-info`), `--tso-emulation-info`, `--identification-reg-info`, `--app <name>` to load an application profile (`Source/Tools/FEXGetConfig/Main.cpp`).
- Options and their defaults: `man FEX` after install, generated from the same JSON.
- A build with only the needed parts for the phone's Wine: configure with `toolchain_mingw.cmake` and `-DMINGW_TRIPLE=arm64ec-w64-mingw32`, as `.github/workflows/mingw_build.yml` does; the build ends with the `arm64ecfex` target.
- Allocation rule: configure with `-DENABLE_GLIBC_ALLOCATOR_HOOK_FAULT=TRUE -DENABLE_JEMALLOC_GLIBC_ALLOC=FALSE` and run the tests; a glibc allocation crashes.

## In flux at the pin

- `505d2502e` (30 Nov 2026): ARM identification registers exposed through FEX's hypervisor CPUID leaves, for host-conditional tests [log].
- `834c97656` (23 Nov), `cbcb00342` (21 Oct), `36aec0d54` (5 Nov): `HostFeatures` split into CPU features and process features, and the hash moved; expect more changes to the struct [log].
- `2d4f40bf7` (2 Nov): `SupportsCPUIndexInTPIDRRO` on Linux; on Windows it is set from the Unix library (`UnixLib::SupportsTPIDRRO_CPU()`) [log].
- `068571eeb`, `3021b4119` (Nov 2026): CMake toolchains and options reorganised [log].
- `353f54f44` (26 Nov): Steam application profiles [log].

## Terms

- **Layer:** one source of option values (a file, the environment); the **meta layer** is their merge.
- **AppConfig:** a per-program JSON file named after the executable.
- **AffectsCodeGen:** the option is part of the disk-cache configuration key.
- **HostFeatures:** FEX's summary of what the ARM host can do, after errata and overrides.
- **Erratum:** a CPU bug FEX works around by turning a feature off.
- **fextl:** FEX's container namespace whose allocator avoids glibc.
- **Portable install:** FEX found relative to its interpreter path, with no global configuration.

## Not covered

- The thunk generator and `ThunksDB.json` in detail; `ThunkLibs/README.md` is the start.
- `Source/Steam/` beyond its effect on paths.
- FEXServer and how `OutputLog=server` reaches it ([08](08-linux-usermode.md)).
- The full list of ID-register fields `FillFeatureFlags()` decodes; only the ones that feed `HostFeatures` are named here.
- How the Windows modules map the registry and the Unix library: [09](09-wine-arm64ec-and-wow64.md).
- Which MIDR features the Fold 7 reports: its part number, 0x001, is read from `/proc/cpuinfo` (section 6) [F7]; the `midr_el1` register itself was not read.

<!-- anchors-ignore: generated/git_version.h generated/Config/Config.json Config.json include/FEXCore/Config/ConfigValues.inl include/FEXCore/Config/ConfigOptions.inl generated/FEX.1 include/FEXCore/IR/IRDefines.inc IRDefines_Dispatch.inc jit-reader.h UPPERCASE | build outputs, written into the build directory by FEXCore/Source/CMakeLists.txt, and a placeholder word -->

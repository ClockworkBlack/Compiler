# FEX code caches and performance: what is cached, what it costs, how to measure

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. This file exists to understand, configure and measure FEX's caches and costs; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** you are deciding whether to turn a FEX cache on, explaining a stutter or a slow first launch, reading FEX's per-thread statistics, choosing accuracy-for-speed options, or judging a code-generation change.
> **Read first:** [09](09-wine-arm64ec-and-wow64.md) for how options reach FEX under Wine; [06](06-memory-model-tso-smc-signals.md) for TSO and self-modifying code; [10](10-testing-and-debugging.md) section 5 for instruction-count CI.
> **Covers:** `FEXCore/Source/Interface/Core/DiskCache.cpp`, `FEXCore/Source/Interface/Core/DiskCache.h`, `FEXCore/Source/Interface/Core/CodeCache.cpp`, `FEXCore/include/FEXCore/Core/CodeCache.h`, `Source/Tools/FEXOfflineCompiler/Main.cpp`, `Source/Windows/Common/ImageTracker.cpp`, `FEXCore/Source/Interface/Core/LookupCache.h`, `FEXCore/Source/Interface/Core/JIT/BranchOps.cpp`, `FEXCore/Source/Interface/Core/SharedCodeBufferManager.cpp`, `FEXCore/include/FEXCore/Utils/SHMStats.h`, `FEXCore/Source/Utils/Profiler.cpp`, `FEXCore/Source/Common/JitSymbols.cpp`, `Source/Common/HostFeatures.cpp` (errata).

## 1. The model in one screen

FEX translates a block the first time the guest jumps to it, on the guest's own thread: there is no background compiler. Everything below exists to avoid that compile, or to make finding compiled code cheap.

| Layer | Lives | Key | Default |
|---|---|---|---|
| L1 lookup cache | per thread, direct-mapped table probed inline by JIT code | guest RIP | on, 8,192 entries growing to 1,048,576 |
| L2 / L3 | per thread page table / shared guest-to-host map | guest RIP | L2 off (`DisableL2Cache` true) |
| Block links | patched branches between blocks | guest target | always |
| Call-return stack | shadow stack of (guest return, host return) pairs | — | always |
| Code buffer | 16 MiB, doubling to 128 MiB; full means "clear and recompile everything" | — | always |
| **Disk cache** (`DiskCache`) | per block, written while running, Fossilize-format files | file id + offset (or a hash of the code), the machine and process buckets, flags, then a 128-bit hash of the guest bytes | **off** |
| **AOT code cache** (`EnableCodeCachingWIP`) | per executable file, built offline from code maps by `FEXOfflineCompiler` | file id + the FEX commit hash | **off**, "WIP" |

The two persistent caches are separate systems with separate options, files and validity rules. The disk cache landed in FEX-2609 (`561c32b45`, 9 Aug 2026) and its `FormatVersion` went from 19 at FEX-2609 to 52 at the pin [log: the header at each tag]. The AOT cache is older and still marked work in progress.

Where run time goes, roughly in order of cost [inferred: the code counts each one but holds no measured ranking]:
- compiles (synchronous on the guest thread; counted in `AccumulatedJITTime`);
- the C++ lookup behind an L1 miss (`AccumulatedCacheMissCount`);
- TSO barriers and atomics ([06](06-memory-model-tso-smc-signals.md));
- the x87 80-bit software paths (`AccumulatedFloatFallbackCount`);
- SMC faults and invalidation (`AccumulatedSMCCount`);
- unaligned-atomic faults (`AccumulatedSIGBUSCount`).

## 2. Map

| Path | What lives there | Start at |
|---|---|---|
| `FEXCore/Source/Interface/Core/Core.cpp` | `ContextImpl::CompileBlock()`: L1–L3 lookup, disk-cache lookup, compile, disk-cache store, code-map append | the disk-cache block in `CompileBlock()` |
| `FEXCore/Source/Interface/Core/DiskCache.h`, `DiskCache.cpp` | The disk cache: buckets, keys, index, Fossilize files, writer thread, memory LRU | `DiskCache::Init()`, `DiskCache::Lookup()`, `DiskCache::Store()` |
| `FEXCore/include/FEXCore/Core/DiskCacheFileMapper.h` | Hook a frontend uses to memory-map cache files | `SetFileMapper()` |
| `FEXCore/include/FEXCore/Core/CodeCache.h`, `FEXCore/Source/Interface/Core/CodeCache.cpp` | AOT cache: code maps, `CodeCacheHeader`, load, relocation, validation | `CodeCache::LoadCache()` |
| `Source/Tools/FEXOfflineCompiler/Main.cpp` | Turns code maps into AOT cache files | `ProcessAll()`, `GenerateSingleCache()` |
| `Source/Tools/FEXServer/ProcessPipe.cpp` | Linux: aggregates code maps written by running processes | — |
| `Source/Tools/LinuxEmulation/LinuxSyscalls/SyscallsSMCTracking.cpp` | Linux: file ids, AOT cache loading on `mmap`, lazy page finalisation | `ComputeCodeMapId()`, `LoadCodeCache()` |
| `Source/Windows/Common/ImageTracker.cpp` | Windows: file ids, code-map writing, AOT loading per mapped image | `ImageTracker::LoadAOTImages()` |
| `FEXCore/Source/Interface/Core/LookupCache.h`, `LookupCache.cpp` | L1/L2/L3, block-link table, dynamic L1 sizing | `LookupCache::FindBlock()` |
| `FEXCore/Source/Interface/Core/JIT/BranchOps.cpp`, `JIT.cpp` | Block exits: inline L1 probe, linker thunks, call-return stack; `Arm64JITCore::ExitFunctionLink()` | the long comment above `EmitLinkedBranch` |
| `FEXCore/Source/Interface/Core/SharedCodeBufferManager.cpp` | Code buffer sizes and growth | `StartLargerCodeBuffer()` |
| `FEXCore/include/FEXCore/Utils/SHMStats.h`, `Source/Common/SHMStats.cpp`, `Source/Windows/Common/SHMStats.cpp` | Per-thread counters in shared memory | `ThreadStats` |
| `FEXCore/include/FEXCore/Utils/Profiler.h`, `FEXCore/Source/Utils/Profiler.cpp` | Timeline profiler (gpuvis or Tracy), build-time only | `FEXCORE_PROFILE_SCOPED` |
| `FEXCore/Source/Common/JitSymbols.cpp` | perf map writer | `JITSymbols::Register()` |
| `Source/Common/HostFeatures.cpp` | CPU errata, including Oryon | `HandleErrata()` |

## 3. The compile path and where the caches sit

`ContextImpl::CompileBlock()` in `FEXCore/Source/Interface/Core/Core.cpp`, in order:
1. Takes `CodeInvalidationMutex` shared, so no invalidation runs while it compiles.
2. `LookupCache::FindBlock()`: another thread may have compiled the block meanwhile.
3. `SetupDecodeInstructionsAtEntry()`, then `LookupExecutableFileSection()` to learn whether the RIP is inside a mapped file.
4. `DiskCache::Lookup()`, timed into `AccumulatedDiskCacheLookupTime` (the timed scope also covers loading a hit). On a hit, `LoadCachedCode()` copies the code into the code buffer, the guest pages are registered for SMC tracking, every entry point is added to the lookup cache, and `AccumulatedDiskCacheHitCount` goes up. Otherwise `AccumulatedDiskCacheMissCount`.
5. On a miss, `CompileCode()` (decode, IR, passes, ARM64 emission), counted in `AccumulatedJITCount`. `AccumulatedJITTime` times the whole of `CompileBlock()`, so it includes the disk-cache lookup and the time spent loading hits, not only compiles.
6. In validation mode, the fresh code is compared with the hit (`DiskCache::Validate()`).
7. perf-map and GDB symbol registration if enabled.
8. Guest code pages are marked for SMC tracking.
9. Unless an AOT cache is being generated: `DiskCache::Store()`, then `CodeMapWriter::AppendBlock()` if a code map is open and the block is file-backed.

So a disk-cache hit still pays for the lookup hash and a copy, but not for decode, IR or emission. A miss pays for the hash and the compile.

## 4. The disk cache

### 4.1 Buckets: what invalidates everything at once

`DiskCache::Init()` builds two hashes (`XXH3_64bits`):
- **Machine bucket**: `FormatVersion` plus `HostFeaturesHash`, the first 64 bits of `FEXCore::HostFeatures`. These are bits 0–36 (from the 4-bit `DCacheLineLog2` to `SupportsSVE2_1`, including `SupportsAVXInst`) plus `IsInstCountCI` at bit 37 (`HostFeatures::HashForCaching()` in `FEXCore/include/FEXCore/Core/HostFeatures.h`).
- **Process bucket**: the one-byte `ProcessFeaturesHash` (host type Linux, ARM64EC or WOW64; 64-bit start mode; SVE128; SVE256) plus `FEXCore::Config::SerializeForCache()`.

`SerializeForCache()` (`FEXCore/Source/Interface/Config/Config.cpp`) writes name, number and value of every option whose `AffectsCodeGen` is true in `FEXCore/Source/Interface/Config/Config.json.in`. It skips string-enum and string-array options.

The options marked as affecting code generation:
- Multiblock, MaxInst, EnableCodeCachingWIP, SmallTSCScale, SoftwareRNG;
- UndefinedFlagAcidTest, SingleStep, GdbServer, O0, ForceSVEWidth, DisableTelemetry;
- SMCChecks, TSOEnabled, VectorTSOEnabled, MemcpySetTSOEnabled, HalfBarrierTSOEnabled, VolatileMetadata, X87ReducedPrecision, MonoHacks, ExtendedVolatileMetadata;
- the string enums JITFeatures and HostFeatures are marked too, but skipped by the serialiser.

`CPUFeatureRegisters` is marked false, with the comment "Technically affects codegen, but this is serialized in to HostFeatures": it overrides the feature registers that `HostFeatures` bits are derived from (`Source/Common/HostFeatures.cpp`), so it reaches the machine bucket.

The files are laid out as `<cache dir>DiskCache/<machine bucket>/RWCacheDB_<process bucket>.foz` plus `_idx.foz`. The cache directory is chosen in this order (`FEX::Config::GetCacheDirectory()` in `Source/Common/Config.cpp`):
1. `FEX_APP_CACHE_LOCATION`;
2. in builds with `BUILD_STEAM_SUPPORT`, the folder fex-emu under `STEAM_COMPAT_SHADER_PATH`;
3. on Linux `$XDG_CACHE_HOME/fex-emu/` or `~/.cache/fex-emu/`;
4. on Windows `%LOCALAPPDATA%\fex-emu\`, or `.\` if that is unset.

`DiskCachePath` overrides the base.

`b37aae728` (Sep 2026) explains the split: the machine bucket is "everything that affects codegen that you can ask FEX about offline", and the process bucket is "everything else … 32-bitness and config"; both are folded into every lookup key, "so we still won't load mismatching code because a file is in the wrong spot" [log]. `36aec0d54` (5 Nov, cherry-picked to FEX-2611.1 as `6c0dcff0c`) moved SVE and AVX into the process byte so that Linux, ARM64EC and WOW64 share a machine bucket. `834c97656` (23 Nov, not in any release) moved AVX back to a plain host feature: "Only feature bit remaining now is the SVE one" [log].

**Pruning.** At start, `PruneStaleEntries()` deletes every directory under the DiskCache folder whose name is not the current machine bucket, unless `DiskCachePruneStaleEntries` is false (`47557a618`, Sep 2026) [log]. So a FEX update that bumps `FormatVersion` deletes the whole cache on its first start. Old process buckets in the current machine directory are never pruned [inferred: the walk compares directory names only].

### 4.2 Keys: what identifies one block

`DiskCache::Lookup()`:
- **File-backed code** (the region has a `FileStartVA`): `GuestCodeKey = XXH3_64bits({RIP - FileStartVA, FileId})`.
- **Anonymous code** (JIT output of the guest, unpacked code): only with `DiskCacheAnonCaching` (default true). The block is decoded up to `AnonPrefixGuestBytes` (64 bytes), and the bytes are hashed while skipping the decoder's data masks (immediates and displacements that may differ). Any decode failure means no lookup.

Then `MakeLookupKey()` hashes `{GuestCodeKey, BucketHash, Flags}`. The flag bits are:
- 0: the page is writable;
- 1: Mono hacks are active;
- 2: the trap flag is set;
- 3: the block is the Mono back-patcher block.

The index maps a lookup key to one main entry plus a multimap of further entries sorted by "guest footprint" (`IndexCacheHead`; `049c93267` allowed several entries per key) [log]. A candidate is accepted only if `XXH3_128bits` over its recorded guest extents of live memory equals the stored `GuestHash`. So a changed DLL with the same name, timestamp and size gets the same key but fails the hash and is compiled again.

**The file id.**
- Windows: `ComputeCodeMapId()` in `Source/Windows/Common/ImageTracker.cpp` is `XXH3_64bits(lower-case base name) ^ (SizeOfImage << 32 | TimeDateStamp)`.
- Linux (`SyscallsSMCTracking.cpp`): a hash of the file name combined with the GNU build-id when there is one (`e3f402a38`, Oct 2026) [log].

### 4.3 Hits: relocation and patching

A blob (`BlobFixedHeader`) holds:
- the host code;
- entry points, as guest offsets and host offsets;
- "small" relocations (`BlobSmallRelocation`: named symbol, guest RIP literal, guest RIP move, patchable data);
- thunk relocations, which carry a 32-byte symbol hash;
- the guest code.

On a hit, the blob is read from the memory LRU, from a mapped file or by `ReadCacheBlob()`. Relocations are then applied for the current addresses (`CodeCache::ApplyPackedCodeRelocations()`), including values patched in from live guest memory where the decoder masked data (`ApplyPatchableDataRelocation()`). This is why the cache works for code loaded at a different address, and for anonymous code whose immediates differ.

### 4.4 Stores: what is not cached

`DiskCache::Store()` returns without storing when:
- the cache is not writable, or there is no decoded-block information;
- `DiskCacheRelocationFilter` (default true) finds a guest-RIP relocation pointing outside the block's section and outside the same image, unless the target is in a section of the same file. The code comment calls this "outside of our jurisdiction";
- the main file would pass `DiskCacheMaxFileSize` (1 GiB, `83d8317da`). After that `IndexedDB::Full()` stays true and nothing more is written to disk in this process;
- a decoded sub-block did not decode successfully, or the lookup key already holds `LOOKUP_KEY_MAX_BUCKET_DEPTH` (500) further entries (`DiskCache.h`).

Writes go to a low-priority internal thread named "FEX:DiskCache" (`WorkQueueThread`; `e3f208f61`, `c3fb6ccaa`). On Linux that thread blocks signals (`c0b24b2f2`) [log].

Each store takes file locks on both Fossilize files with a 1 s timeout (`STORE_LOCK_TIMEOUT_MS`). A contended store is dropped, not retried. Several processes of one game share the same RW database through these locks.

### 4.5 Memory, mapping and Wine

- **File mapping.** `DiskCacheFileMapping` (true) maps the RW cache file with an 8 GiB reservation (`BIG_MAPPING_SIZE`), and maps read-only databases at their size. A frontend must provide the mapper: `FEXInterpreter.cpp` on Linux, and on Windows both modules pass `FEX::Windows::UnixLib::MapFile`. That turns the Windows handle into a Unix fd with `wine_server_handle_to_fd` and maps it on the Unix side (`Source/Windows/Common/FEXUnixLib.cpp`). Without the unix library the mapper returns null and reads fall back to file I/O [src].
- **Memory LRU.** `DiskCacheMemorySize` (0, off) keeps recently used blobs in memory. Pruning starts when the total passes the limit plus 4 % (`MemoryLRUEvictThreshold = MemoryLRUMaxSize / 25`) (`7a82b07bf`) [log].
- **Read-only databases.** `DiskCacheRODBNames` (comma-separated) opens extra read-only databases from the same machine directory, a way to ship a pre-built cache [inferred from `OpenCacheDB()`].
- **The index** of every opened database is read whole at start (`IndexedDB::PopulateIndex()`), so start-up time and memory grow with the cache [inferred].
- **Validation.** `DiskCacheValidation` looks up, compiles anyway, and logs "DiskCache: validate host code mismatch" on a difference. It is a debugging mode, slower than no cache.

## 5. The AOT code cache and code maps

**Flow.**
1. With `EnableCodeCachingWIP`, a running process writes a **code map**: every file-backed block entry it compiled, plus library-load and main-executable records (`CodeMapWriter`, `CodeMap::Entry`).
   - On Windows, `ImageTracker` opens it at the main image's load as `<cache dir>codemap\new\<name>-<file id>.<time>.bin`.
   - On Linux, the frontend asks FEXServer for the fd (`SyscallHandler::OpenCodeMapFile()`), and FEXServer aggregates the maps (`Source/Tools/FEXServer/ProcessPipe.cpp`).
   - Files under `/run/pressure-vessel` are skipped (`CodeMapWriter::IsWriteEnabled()`).
2. `FEXOfflineCompiler` (`ProcessAll()`) merges `codemap/new` into `codemap/ready`. For each main executable it compiles the listed blocks of the executable and its libraries, and writes `<cache dir>cache/<name>-<file id>-<config id>`.
   - On Windows it is `FEXOfflineCompiler64.exe` (ARM64EC) or `FEXOfflineCompiler32.exe` (WOW64), and it runs each executable in a subprocess of the right bitness (`8b8000b98`, `66455b708`, Jul 2026) [log].
3. When the file is mapped again, the frontend loads the cache (`CodeCache::LoadCache()`) and registers its blocks (`EnableLoadedSection()`).

**Validity.** `CodeCacheHeader` holds the magic "FXCC", `FormatVersion` 2 and `FEXVersion`, the 20-byte commit hash (`GIT_HASH` from `git rev-parse HEAD` at configure time, or `OVERRIDE_HASH`; top-level `CMakeLists.txt`). `LoadCache()` rejects a wrong magic ("Invalid cache file header"), a different hash ("Cache generated from old FEX version") and an empty cache. **Nothing else is checked**, not even `FormatVersion`.
- The config id in the file name is the constant 0 everywhere (`CodeCacheConfigId`, with "// TODO: Make unique to active configuration" in `Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls.h`, a bare "// TODO" in `Source/Windows/Common/ImageTracker.cpp`, and "TODO: Compute the cache config id from the active FEX configuration" in `Source/Tools/FEXOfflineCompiler/Main.cpp`).
- So a cache built with one set of TSO, SMC, multiblock or host-feature options is loaded under another [inferred from the code, see P2].

**Loading differs by platform** (`CodeCache::LoadCache()`, `EnableLoadedSection()`):
- Linux reserves the code `PROT_NONE` and, with `EnableLazyCodeCachingWIP`, relocates each page on its first execution from a fault handler (`SyscallsSMCTracking.cpp`).
- ARM64EC copies the whole cache into memory allocated as EC code. The executed code must be marked `MEM_EXTENDED_PARAMETER_EC_CODE`, so the mapped file cannot be used directly (`0ac6b3e8f`).
- WOW64 uses the mapped file view itself as the code buffer.
- On both Windows paths "TODO: Implement lazy mapping on Windows": every page is relocated at load.

`EnableCodeCacheValidation` recompiles every cached block in a second context and dies on the first difference ("Cache validation failed at offset").

**Open work** [web: github.com/FEX-Emu/FEX/pulls, read 3 Dec 2026]:
- #6072 "Code cache wow64 fixes" (opened 28 Oct 2026). Its commits include "CodeCache: Copy cached code to a writable buffer on WoW64", "CodeCache: Rebase relocation offsets to the code buffer when serializing" and "WOW64: Handle exceptions raised before the first thread is set up". So at the pin the WOW64 path above (relocating in a read-execute file view) is known to need fixing [inferred from the titles].
- #5500 "CodeCache: Accept multiple threads in SaveData" (May 2026).
- #5177 "FEX: Switch serialization to use mmap instead of write" (Dec 2025).
- #6040 "LookupCache: Commit backing memory on demand for RLIMIT_DATA" (Oct 2026), on the lookup cache rather than the code cache.

**GameNative** (from this repository's patch and manifest, not a measurement on the phone):
- GameNative's "Upload FEX code data" setting "sends the FEX code maps of every session and, once per build, pages of the game's own executable code and a list of its program files". Turning it on "makes the experimental FEX code caches available again" (`kit/gamenative/patches/0003-Turn-FEX-code-data-upload-off-by-default.patch`). So GameNative's caches are this AOT system fed by uploaded code maps [inferred]. Supporting it: #6072 (the WOW64 AOT fixes above) comes from the same account as FEX PR #6150, whose description says its author created GameNative [web: github.com/FEX-Emu/FEX/pull/6150, read 3 Dec 2026].
- "GameNative's own FEX code caches were about 8 fps slower on a Xiaomi 17T Pro" [other: `kit/manifests/gtav-legacy.json`, the disk-cache test's note]. The kit's disk-cache A/B test sets `FEX_DISKCACHE=1` with those caches off. It is not run yet.

## 6. Lookup, linking and indirect branches

**Direct branches** (`BranchOps.cpp`, the long comment):
- Each exit to a known RIP is first a branch to a jump thunk that calls the shared exit linker.
- `Arm64JITCore::ExitFunctionLink()` finds or compiles the target. It then patches the call site with a direct `b`/`bl` when the target is within ±128 MiB (`IsInt26`), or rewrites the thunk to load the target address.
- The link is recorded in the `BlockLinks` table so that invalidating the target undoes the patch (`GuestToHostMap::AddBlockLink()`).
- With the trap flag set, linking is skipped and the exit goes to the dispatcher.

**Calls and returns.**
- A guest `call` pushes (guest return RIP, host return address) on the call-return stack (`REG_CALLRET_SP`).
- A `ret` pops and compares. A match returns straight to host code without any lookup; a mismatch falls back to the L1 probe.
- The stack is cleared on invalidation and code-buffer switches (`ContextImpl::ClearCodeCache()`). The frontend's handler resets it on overflow ([09](09-wine-arm64ec-and-wow64.md) for Windows).

**Indirect branches.** These emit an inline probe:
1. load `L1Pointer` and the pre-shifted `L1Mask`;
2. index the 16-byte entries by `RIP & mask`;
3. compare;
4. on a miss, store RIP and jump to `DispatcherLoopTop`, which enters `LookupCache::FindBlock()` in C++.

There, the L2 page table (off by default) and the L3 guest-to-host map are searched under a read lock (`AccumulatedCacheReadLockTime`), and every miss of the inline probe that reaches C++ counts in `AccumulatedCacheMissCount`. The probe uses `sub`+`cbz` rather than `cmp`, to keep the guest flags.

**Dynamic L1** (`LookupCache::UpdateDynamicL1Stats()`, `f44cd9c54`, Oct 2025) [log]:
- Once a second (checked on the next L2/L3 hit), if the C++ path found at least `DynamicL1CacheIncreaseCountHeuristic` (250) blocks per second in L2 or L3, L1 doubles, up to `MAX_L1_ENTRIES` (1,048,576, 16 MiB).
- Below `DynamicL1CacheDecreaseCountHeuristic` (50) it halves, down to `MIN_L1_ENTRIES` (8,192), and gives the memory back.
- With `DynamicL1Cache` false, L1 starts at the maximum.
- The option texts call both L1 sizing and disabling L2 "Saving memory. Can potentially introduce more stutters." (`FEXCore/Source/Interface/Config/Config.json.in`).

**The code buffer** (`SharedCodeBufferManager.cpp`) starts at 16 MiB (`INITIAL_CODE_SIZE`) and doubles up to 128 MiB (`MAX_CODE_SIZE`). When an allocation does not fit, `Arm64JITCore` calls `ContextImpl::ClearCodeCache()`. That drops L1, L2 and the L3 map for the buffer, and every block is compiled again on its next use. With the disk cache on, those recompiles become hits [inferred].

## 7. Other costs the code makes visible

| Cost | Where in the code | Counter | Notes |
|---|---|---|---|
| Compile | `ContextImpl::CompileBlock()` | `AccumulatedJITTime`, `AccumulatedJITCount` | Synchronous; a burst of new code is a stutter |
| Disk-cache lookup | `DiskCache::Lookup()` | `AccumulatedDiskCacheLookupTime`, hit and miss counts | Paid on every compile attempt while the cache is on, hit or miss |
| L1 miss | `LookupCache::FindBlock()` | `AccumulatedCacheMissCount`, read- and write-lock times | High rates grow L1 |
| SMC | Linux `SyscallsSMCTracking.cpp`; Windows modules | `AccumulatedSMCCount` | Each write to a tracked code page faults, then invalidates ([06](06-memory-model-tso-smc-signals.md)) |
| Unaligned atomics | signal handlers | `AccumulatedSIGBUSCount` | Back-patching reduces repeats (`KernelUnalignedAtomicBackpatching`) |
| Signals | `SignalDelegator.cpp`, Windows modules | `AccumulatedSignalTime` | — |
| x87 80-bit | `FEXCore/Source/Interface/Core/Interpreter/Fallbacks/F80Fallbacks.h` | `AccumulatedFloatFallbackCount` | Software 80-bit maths; `X87ReducedPrecision` avoids it ([05](05-flags-x87-and-vectors.md)) |
| TSO | back end, [06](06-memory-model-tso-smc-signals.md) | none | Barriers or acquire/release forms on every guest memory access that needs them |

## 8. Profiling facilities

**Per-thread statistics** (`ProfileStats`, default false; "Requires a supported version of Mangohud to see the results").
- The frontend creates a shared-memory object named `fex-<pid>-stats`: `ThreadManager.cpp` on Linux; `FEXUnixLib.cpp` under Wine, which is created on the Unix side with `shm_open`.
- It holds a `ThreadStatsHeader` (version 2, app type, FEX version) followed by one `ThreadStats` slot per thread, grown by doubling.
- Times are raw cycle-counter ticks (`CNTVCT_EL0` after an `isb`), not nanoseconds ("In unscaled CPU cycles!").
- New fields are only appended. There is no reader in FEX's tree; the reader is an external overlay.
- `304b0e0e8` (Dec 2025) removed the `isb` cost when stats are off [log].
- On Android, whether `shm_open` works for the Wine process, and whether any overlay can read the object, is a [lead]: check GameNative's runtime for a `/dev/shm`.

**Timeline profiler.**
- Compiled in only with `ENABLE_FEXCORE_PROFILER` (default off), with `FEXCORE_PROFILER_BACKEND` gpuvis (default) or tracy (top-level `CMakeLists.txt`).
- The gpuvis backend writes markers to `trace_marker` under `/sys/kernel/tracing` or `/sys/kernel/debug/tracing`, and only with `EnableGpuvisProfiling` (`FEXCore::Profiler::Init()`). An unrooted phone cannot open those [inferred].
- `FEX_PROFILE_TARGET_NAME`, `FEX_PROFILE_TARGET_PATH` and `FEX_PROFILE_WAIT_FOR_FORK` choose which process is profiled (`Profiler.cpp`).
- Scopes in the code include "CompileBlock", "GenerateIR", "LoadCache" and "DiskCache::PruneStaleEntries"; "ClearCodeCache" is an instant marker (`FEXCORE_PROFILE_INSTANT`).

**perf maps.** `BlockJITNaming`, `LibraryJITNaming` and `GlobalJITNaming` write `/tmp/perf-<pid>.map` (`JITSymbols::InitFile()`). Per-block names are `JIT_0x<guest>_<host>`; library names are the file name, with offsets. The pid comes from the frontend (under Wine the Unix pid, `UnixLib::GetPID()`), and the same commit dropped the Android `/data/local/tmp` path, so Android builds also write to `/tmp` (`69a3da4f3`, Sep 2026) [log]. This is for `perf` on a Linux host ([10](10-testing-and-debugging.md) for Wine).

**Block statistics.** `Disassemble=stats`, in a build with the VIXL disassembler, logs guest and host instruction counts per block ("Blow-up Amt") ([10](10-testing-and-debugging.md)).

## 9. Options that trade accuracy for speed

Defaults from `FEXCore/Source/Interface/Config/Config.json.in`. "Faster" means less work in generated code, not a measured gain on this phone.

| Option (default) | Faster setting | What it risks |
|---|---|---|
| `TSOEnabled` (true) | false | Any multi-threaded program that relies on x86 ordering can corrupt data or hang. The repository keeps it on ([F7] `research/STATE.md`, "leave ntsync, Multiblock and TSO on") |
| `VectorTSOEnabled` (false) | already off | Vector loads and stores are not ordered; turning it on costs speed |
| `MemcpySetTSOEnabled` (false) | already off | `rep movs`/`rep stos` are not ordered |
| `HalfBarrierTSOEnabled` (true) | already on | Option text: "Can be dangerous due to aligned loadstores through the same code now become non-atomic" |
| `VolatileMetadata` (true), `ExtendedVolatileMetadata` ("") | on, with per-module rules | TSO only where the image's metadata says it is needed; wrong metadata means missing barriers ([09](09-wine-arm64ec-and-wow64.md)) |
| `X87ReducedPrecision` (false) | true | "may result in rendering bugs": 64-bit instead of 80-bit x87 |
| `SMCChecks` (mtrack) | none | Self-modifying or regenerated code runs stale translations; `full` is the slow, exact choice |
| `MonoHacks` (true) | on | Hook-based SMC and smaller blocks for Mono; on Windows it turns off page tracking for the process ([09](09-wine-arm64ec-and-wow64.md), P14) |
| `Multiblock` (true) | on | Larger blocks: more optimisation, larger compiles, more code to invalidate |
| `MaxInst` (5000) | — | Smaller values cost speed; used to isolate bugs |
| `StrictInProcessSplitLocks` (false) | off | Split-lock atomics may tear inside the process |
| `KernelUnalignedAtomicBackpatching` (true) | on | Fewer kernel round-trips for unaligned atomics |
| `DisableL2Cache` (true), `DynamicL1Cache` (true) | — | These save memory; the option text warns of "more stutters" |
| `DiskCache` (false) | true | Disk space up to 1 GiB per process bucket, start-up index loading, and stale-code risk only where the key misses an option (P1) |
| `EnableCodeCachingWIP` (false) | true | Work in progress: the config is not in the key (P2), and the Windows paths are eager and have open fixes (section 5) |

`SmallTSCScale` (true) shifts a cycle-counter frequency below 1 GHz (`TSC_SCALE_MAXIMUM`) up to at least 1 GHz in `ContextImpl` set-up (`Core.cpp`). It affects code generation and is part of the process bucket.

## 10. Judging a code-generation change

Instruction-count CI is the gate ([10](10-testing-and-debugging.md) section 5).
- A change that alters any listed instruction's ARM64 output must update the JSON listings and bump `FormatVersion` in `FEXCore/Source/Interface/Core/DiskCache.h` ("This must be changed any time codegen changes occur! Be aware of the impact of changing this frequently!").
- `CodeSizeValidation` refuses a count change without the bump (`f5935b400`) [log].
- The bump renames the machine bucket, so every user's disk cache is deleted at the next start (section 4.1).
- From FEX-2610 to the pin the version went from 30 to 52 [log].

What the counts do not show:
- multi-block code;
- TSO, for most tests: CI sets `TSOEnabled` off unless a test file lists TSO in its `EnabledHostFeatures`, as three files do (for example `unittests/InstructionCountCI/FEXOpt/MultiInst_TSO.json`; `Source/Tools/CodeSizeValidation/Main.cpp`);
- the dispatcher, linking and lookup costs;
- the cost of a sequence on a particular core.

A shorter listing is evidence, not proof, of a faster game [inferred]. Speed on the phone needs a measured run ([F7] `research/STATE.md`, "Start cool, every session").

## 11. What is specific to the phone's CPU family

The phone reports "Oryon-1" in the repository's probe ([F7] noted in [09](09-wine-arm64ec-and-wow64.md)). In `HandleErrata()` (`Source/Common/HostFeatures.cpp`):
- **RNG.** For Qualcomm (implementer 0x51) parts 0x001 (Oryon 1) and 0x002 (Oryon 3), `SupportsRAND` is cleared, because "The RNDRRS register will never read a random number". CPUID then reports no RDRAND or RDSEED unless `SoftwareRNG` is on (`CPUID.cpp`), and the JIT's RDRAND op takes its software fallback (`FEXCore/Source/Interface/Core/JIT/MiscOps.cpp`).
- **`dc zva`.** `PreferZVAForVZero` is set only on Ampere. The comment says that "For Oryon CPUs, it is dramatically faster to avoid `dc zva` as it has dramatic stalls around barriers".
- **LDAPUR.** The LDAPUR erratum list (which clears `SupportsTSOImm9`) names only Arm Ltd cores (Neoverse V2/V3, Cortex-X3, X4, X925, C1). Oryon keeps the immediate-offset acquire forms. That matters for TSO cost [inferred].

Under Wine the MIDR comes from the registry value "CP 4000" of each `CentralProcessor` key (`CPUFeatures::FetchHostFeatures()` in `Source/Windows/Common/CPUFeatures.cpp`). So these errata apply only if the Wine build fills it in [inferred].

**Big and small cores.**
- `CPUIDEmu::SetupHostHybridFlag()` sees different MIDRs across cores, and `HideHybrid` (true) hides that from the guest.
- No code in FEX pins threads to big cores. Core placement is the launcher's and Android's business; the kit's `cores` test in `kit/manifests/gtav-legacy.json` is about it [F7].
- The disk cache's machine bucket uses the host features, not the MIDR (`CPUMIDRs` lies outside the hashed first 64 bits, `HashForCaching()`). The ID registers enter the key only through the host-feature bits derived from them, which `CPUFeatureRegisters` can override.

## Invariants

- **I1.** A disk-cache entry is used only if its lookup key matches (file id and offset, or the anonymous code hash; machine and process buckets; the four flags) **and** the 128-bit hash of the live guest bytes over its recorded extents matches (`DiskCache::Lookup()`). If broken: stale code runs after a DLL update.
- **I2.** Every code-generation change bumps `FormatVersion` (`DiskCache.h`, enforced for listed instructions by `CodeSizeValidation`). If broken: old caches are loaded and run code the current FEX would not generate.
- **I3.** An option that changes generated code must be marked `"AffectsCodeGen": "true"` and be serialisable (`FEXCore/Scripts/config_generator.py` asserts the field exists; `SerializeForCache()` skips string enums). If broken: two configurations share cache entries.
- **I4.** An AOT cache is loaded only by a FEX built from the same commit (`CodeCacheHeader::FEXVersion` compared with `GIT_HASH`). Downstream builds from the same commit with different patches pass this check.
- **I5.** `CompileBlock()` holds `CodeInvalidationMutex` shared from lookup to registration, and invalidation takes it exclusively. If broken: a block compiled from code being rewritten is registered after its invalidation.
- **I6.** Host code reached through L1, block links or the call-return stack must belong to the current code buffer. `ClearCodeCache()` clears all three together.

## Pitfalls

- **P1.** `FEX_JITFEATURES=enablex87fip` changes generated code (`OpcodeDispatcher.h`, `CPUID.cpp`) but is a string enum, which `SerializeForCache()` skips. Disk-cache entries made with and without it share a key [inferred from the `OPT_STRENUM` "Unsupported" line]. Clear the cache, or set `DiskCachePath`, when switching it.
- **P2.** The AOT code cache ignores the configuration (`CodeCacheConfigId` = 0). A cache generated with TSO off, or with different host features, loads into a process configured otherwise [inferred].
- **P3.** A FEX update that bumps `FormatVersion` deletes the previous disk cache at the first start (`PruneStaleEntries()`). Measure "warm" runs only after a launch on the same FEX build. The kit's test already says "Launch each arm once to warm it" ([F7] `kit/manifests/gtav-legacy.json`).
- **P4.** Changing any code-generation option starts a new, empty process database next to the old ones, and the old ones are not pruned. Disk use can reach 1 GiB per configuration [inferred].
- **P5.** When the 1 GiB file is full, the cache silently stops growing for that process (`IndexedDB::Full()`). Nothing logs it; the miss count stops falling.
- **P6.** A store that cannot take the file lock within 1 s is dropped. Many processes starting at once (launchers, services) lose entries [inferred].
- **P7.** `DiskCacheValidation` and `EnableCodeCacheValidation` look like safety switches but compile everything, the second one twice. Never measure speed with them.
- **P8.** `ProfileStats` times are cycle-counter ticks, not time. Divide by the counter frequency, and remember `SmallTSCScale` only changes what the guest sees, not these counters [inferred].
- **P9.** A full code buffer clears every translation for that buffer (`ClearCodeCache()`), and each block is compiled again on use. A periodic burst of compiles in a long session can be this, not new content [inferred].
- **P10.** The disk-cache base path comes from `GetCacheDirectory()`, which prefers `STEAM_COMPAT_SHADER_PATH` in Steam-support builds. Under Wine without `LOCALAPPDATA` it is `.\`, the current directory [src].
- **P11.** `DiskCacheRelocationFilter` false allows caching blocks whose relocations point outside known regions. The code's own comment says "we don't know how to encode the offset". Leave it on.

## How to change it

For the owner's private builds only (FEX's rule above).

1. **Try the disk cache on the phone.** Set the container variable `FEX_DISKCACHE=1` (the kit's test in `kit/manifests/gtav-legacy.json`).
   - Launch once to warm the cache, then measure the second launch, cool and unplugged ([F7] `research/STATE.md`).
   - With `FEX_PROFILESTATS=1`, compare hit and miss counts if a reader is available.
   - Keep GameNative's own code caches off in both arms.
2. **Move or share a cache.** Set `FEX_DISKCACHEPATH` for a private location. Copy a warmed `RWCacheDB_<hash>` pair into the machine directory under another name, and list it in `FEX_DISKCACHERODBNAMES` to use it read-only [inferred from `OpenCacheDB()`].
3. **Add a code-generation option.** Mark it `"AffectsCodeGen": "true"`. Prefer a boolean or integer, which `SerializeForCache()` includes.
4. **Change code generation.** Update the instruction-count JSON and bump `FormatVersion`. The commit "Bump disk cache version" (`a5de9ccab`) is the pattern.

## How to check

- **Disk cache active:** with `FEX_SILENTLOG=0` the start-up log shows "Disk Cache features:", "HostFeatures Hash: 0x…" and "ProcessFeaturesHash: 0x…" (`DiskCache::Init()`). The machine bucket directory appears under the cache path.
- **Hits:** `AccumulatedDiskCacheHitCount` and `AccumulatedJITCount` in the stats object. A warm second run should show hits and fewer compiles.
- **AOT cache:** the log shows "Loaded cache: <id>" (Windows) or "Cache load: N blocks" (`EnableLoadedSection()`). "Cache generated from old FEX version" means a commit mismatch.
- **Correctness:** set `FEX_DISKCACHEVALIDATION=1` once and look for "validate host code mismatch".

## In flux at the pin

- The disk cache moved fast. 10 commits touched `DiskCache.h` after FEX-2611 [log], and its keying was reworked from September to November (`b37aae728` Sep, `cbcb00342` Oct, `36aec0d54` Nov) [log].
- A race on the store blob, visible only at `-O0`, was fixed in October (`b49837f0c`) [log].
- The AOT cache's WOW64 fixes are an open pull request (#6072) [web].
- `CodeCacheConfigId` is a TODO in all three frontends.
- Lazy loading on Windows is a TODO.

## Terms

- **Disk cache:** FEX's per-block persistent cache, `FEX_DISKCACHE`.
- **AOT code cache:** per-file caches built by `FEXOfflineCompiler` from code maps.
- **Code map:** a record of compiled block entries per file, written by a running process.
- **Machine bucket / process bucket:** the two hashes that name the disk-cache directory and database file.
- **Guest footprint, extents:** the exact guest byte ranges a block was compiled from.
- **L1/L2/L3:** the three lookup levels.
- **Block link:** a patched direct branch between translated blocks.
- **Call-return stack:** the shadow stack that makes guest returns cheap.

## Not covered

- The Fossilize file format beyond the header structs in `DiskCache.h`.
- FEXServer's code-map aggregation in detail (`Source/Tools/FEXServer/ProcessPipe.cpp`).
- How GameNative generates and distributes caches from uploaded code maps: [lead], read GameNative's source and its server documentation.
- A measured cost of TSO, x87 or SMC on Oryon: none in this repository; [lead], a cool A/B run with the kit.

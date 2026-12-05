# The CPU cores and the JIT's shared machinery

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** you need to know which CPU core is running and why; a game stutters when new code runs or after a save state; the log says "flushing code caches" or "BLR cache disabled"; you want to turn fastmem or the large entry-points map off to diagnose a crash; you want JIT block profiles or perf symbols; before you read [04](04-jitarm64.md).
> **Read first:** [02](02-core-threads-timing-state.md) for the CPU thread, `CoreTiming` and the run loop.
> **Covers:** `Source/Core/Core/PowerPC/CPUCoreBase.h`, `JitInterface.*`, `PowerPC.cpp` (core selection), `PPCAnalyst.*` (as data structures), `Source/Core/Core/PowerPC/JitCommon/` (`JitBase.*`, `JitCache.*`, `ConstantPropagation.h`, `JitAsmCommon.h`), `Source/Core/Core/PowerPC/CachedInterpreter/`, `Source/Core/Core/MemTools.cpp`, `Source/Core/Core/HW/Memmap.cpp` (`InitFastmemArena()` only), `Source/Core/Common/` (`CodeBlock.h`, `MemoryUtil.cpp`, `MemArena.h`, `MemArenaAndroid.cpp`, `LazyMemoryRegionBitSet.h`, `JitRegister.cpp`), the JIT settings in `Source/Core/Core/Config/MainSettings.cpp`, the Android Debug menu, `Tools/perf-disassemble.sh`, and `git log` of these paths from January 2025 to the pin.

## 1. The model in one screen

Zone: **mostly host-side, with emulated behaviour inside it.** The JIT translates guest instructions, and how each instruction is translated is emulated behaviour: an AI reads that code to diagnose and writes no change to it ([00-ai-rules](../00-ai-rules.md#dolphin)). This file describes the machinery around the translation: core selection, the block cache, code memory, the fault handler, profiling. Where the code implements instruction or hardware behaviour, the file names the place and stops.

```
CPU thread ─ PowerPCManager::RunLoop() ─ CPUCoreBase::Run()
   │                                        │
   │   one of: Interpreter | CachedInterpreter | JitArm64 (Jit64 on x86-64)
   │                                        │
   │   JitArm64::Run() → enter_code (generated) → dispatcher
   │        dispatcher: look up {pc, feature_flags} in the block cache
   │           hit  → jump into the block's host code
   │           miss → JitTrampoline → JitArm64::Jit(pc)
   │                    PPCAnalyzer::Analyze() → CodeBlock + CodeBuffer (CodeOp records)
   │                    DoJit(): one handler per CodeOp, register cache, far code
   │                    JitBaseBlockCache::FinalizeBlock(): fast map, ranges, links
   │        block exit: downcount > 0 ? linked jump to next block : do_timing → CoreTiming
   │
   ├─ host SIGSEGV in generated code → EMM handler → JitInterface::HandleFault()
   │        → back-patch the fast memory access into a call to the slow path
   └─ code changed / settings changed / save state loaded → invalidate blocks or clear all
```

Three things decide host performance here: whether the JIT core is running at all (it falls back to the interpreter in several cases, §3), whether fastmem is on (§9), and how often the code cache is cleared (§7).

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `Source/Core/Core/PowerPC/CPUCoreBase.h` | The six-method interface every core implements | `class CPUCoreBase` |
| `Source/Core/Core/PowerPC/PowerPC.cpp` | Which cores exist, the default, the fallback, interpreter/JIT mode switching | `AvailableCPUCores()`, `DefaultCPUCore()`, `PowerPCManager::InitializeCPUCore()`, `PowerPCManager::SetMode()` |
| `Source/Core/Core/PowerPC/JitInterface.cpp` | The façade the rest of Dolphin calls: create the JIT, clear, invalidate, fault entry, block dump | `JitInterface::InitJitCore()`, `JitInterface::JitBlockLogDump()` |
| `Source/Core/Core/PowerPC/JitCommon/JitBase.h` | Base class of every JIT: options, per-block state, debug toggles, stack guard | `struct JitOptions`, `struct JitState`, `JIT_SETTINGS` |
| `Source/Core/Core/PowerPC/JitCommon/JitBase.cpp` | Settings refresh, BLR stack guard, `FALLBACK_IF` helpers | `JitBase::RefreshConfig()`, `JitBase::ProtectStack()` |
| `Source/Core/Core/PowerPC/JitCommon/JitCache.h` | `JitBlock`, `JitBaseBlockCache` | `JitBaseBlockCache::Dispatch()` |
| `Source/Core/Core/PowerPC/JitCommon/JitCache.cpp` | Lookup, linking, invalidation | `JitBaseBlockCache::FinalizeBlock()`, `JitBaseBlockCache::InvalidateICacheInternal()` |
| `Source/Core/Core/PowerPC/PPCAnalyst.h` | `CodeOp`, `CodeBlock`, `PPCAnalyzer` options | `PPCAnalyzer::Analyze()` |
| `Source/Core/Core/PowerPC/JitCommon/ConstantPropagation.h` | Known-constant GPR tracking shared by both JITs | `class ConstantPropagation` |
| `Source/Core/Core/PowerPC/CachedInterpreter/` | The portable "JIT" that emits a list of callbacks | `CachedInterpreter::ExecuteOneBlock()` |
| `Source/Core/Core/MemTools.cpp` | The process-wide SIGSEGV / VEH / Mach handler | `EMM::InstallExceptionHandler()` |
| `Source/Core/Common/CodeBlock.h` | Code region ownership, child regions, poisoning | `class CodeBlock` |
| `Source/Core/Common/MemoryUtil.cpp` | Executable memory, W^X toggling | `AllocateExecutableMemory()`, `JITPageWriteEnableExecuteDisable()` |
| `Source/Core/Common/MemArenaAndroid.cpp` | Shared-memory segment and fastmem reservation on Android | `MemArena::ReserveMemoryRegion()` |
| `Source/Core/Common/JitRegister.cpp` | perf map and VTune registration | `Common::JitRegister::Init()` |

## 3. The CPU cores, and how one is chosen

Zone: host-side.

`CPUCoreBase` (`Source/Core/Core/PowerPC/CPUCoreBase.h`) has six methods: `Init()`, `Shutdown()`, `ClearCache()`, `Run()`, `SingleStep()`, `GetName()`. The enum `PowerPC::CPUCore` (`Source/Core/Core/PowerPC/PowerPC.h`) numbers the cores `Interpreter = 0`, `JIT64 = 1`, `JITARM64 = 4`, `CachedInterpreter = 5`. These numbers are what Dolphin.ini stores under `[Core] CPUCore`, and what the Android list values are (`emuCoresValuesARM64` in `Source/Android/app/src/main/res/values/arrays.xml`: 4, 5, 0).

Selection, in order:

1. `Config::MAIN_CPU_CORE` (`Source/Core/Core/Config/MainSettings.cpp`) defaults to `PowerPC::DefaultCPUCore()`, which is `JITARM64` on an ARM64 build, `JIT64` on x86-64 and `CachedInterpreter` otherwise (`Source/Core/Core/PowerPC/PowerPC.cpp`). `AvailableCPUCores()` lists the host JIT, then `CachedInterpreter`, then `Interpreter`.
2. `CPUManager::Init()` (`Source/Core/Core/HW/CPU.cpp`) calls `PowerPCManager::Init()`, which calls `InitializeCPUCore()`. That always calls `Interpreter::Init()` first, because the interpreter is used during boot and by the code window. For any core but `Interpreter` it calls `JitInterface::InitJitCore()`.
3. `JitInterface::InitJitCore()` (`Source/Core/Core/PowerPC/JitInterface.cpp`) constructs `JitArm64` or `CachedInterpreter` (`Jit64` only under `_M_X86_64`). If the core is not built for this host, or its `Init()` fails, it returns `nullptr`, and `InitializeCPUCore()` logs `CPU core {} not available. Falling back to default.` and initialises `DefaultCPUCore()` instead.
4. `EmuThread()` (`Source/Core/Core/Core.cpp`) boots with `SetMode(PowerPC::CoreMode::Interpreter)`, then after boot sets `CoreMode::JIT` unless `MAIN_CPU_CORE` is `Interpreter`.

**Mode, not core.** `PowerPCManager::SetMode()` switches between the interpreter and whatever JIT was created, without destroying the JIT. `ApplyMode()` falls back to the interpreter if `JitInterface::GetCore()` is null. Callers that force interpreter mode: `CPUManager::Run()` (`Source/Core/Core/HW/CPU.cpp`) single-steps one instruction in interpreter mode when the PC is on a breakpoint or any memory watchpoint exists; `Source/Core/Core/IOS/MIOS.cpp`; `CodeTrace` (`Source/Core/Core/Debugger/CodeTrace.cpp`); the desktop code widget. `GetMode()` reports `Interpreter` whenever an external core is injected, which the FIFO player does through `InjectExternalCPUCore()`.

**Why the interpreter is always built:** the JIT falls back to it per instruction (`FallBackToInterpreter()`, [04](04-jitarm64.md#4-the-instruction-table-and-the-interpreter-fallback)), and boot, stepping and tracing use it directly.

Where a user sets the core:

| Front end | Path | Setting |
|---|---|---|
| Android | Config › Advanced › CPU Options › CPU Core: "JIT Recompiler for ARM64 (recommended)", "Cached Interpreter (slower)", "Interpreter (slowest)" (`addAdvancedSettings()` in `SettingsFragmentPresenter.kt`; labels `jit_recompiler_arm64`, `cached_interpreter_slower`, `interpreter_slowest` in `strings.xml`) | `MAIN_CPU_CORE` |
| Desktop | JIT menu › Interpreter Core (`Source/Core/DolphinQt/MenuBar.cpp`) | does not change `MAIN_CPU_CORE`; it calls `SetMode()` for the running session |

Movies and NetPlay overwrite `MAIN_CPU_CORE` in their config layers (`MovieConfigLoader.cpp`, `NetPlayConfigLoader.cpp`).

## 4. `JitBase`: options, state and the settings it watches

Zone: host-side.

`JitBase` (`Source/Core/Core/PowerPC/JitCommon/JitBase.h`) derives from `CPUCoreBase` and holds:

- `JitOptions jo`: `enableBlocklink`, `optimizeGatherPipe`, `accurateSinglePrecision`, `fastmem`, `fastmem_arena`, `memcheck`, `fp_exceptions`, `div_by_zero_exceptions`. These are the derived switches code generation reads.
- `JitState js`: per-block compile state (`compilerPC`, `blockStart`, `downcountAmount`, `curBlock`, `op`, carry location, and so on), plus three `Common::LazyMemoryRegionBitSet` sets indexed by instruction address: `fifoWriteAddresses`, `pairedQuantizeAddresses`, `noSpeculativeConstantsAddresses` (§8).
- `PPCAnalyst::CodeBlock code_block`, `PPCAnalyst::CodeBuffer m_code_buffer` (sized `code_buffer_size`, 32000 entries) and `PPCAnalyst::PPCAnalyzer analyzer`.
- the debug booleans listed in `JIT_SETTINGS`.

`JIT_SETTINGS` (`Source/Core/Core/PowerPC/JitCommon/JitBase.cpp`) is an array of 25 pairs of a member pointer and a `Config::Info`. The constructor registers a `CPUThreadConfigCallback`; whenever any of the 25 values differs from the copy, `DoesConfigNeedRefresh()` is true and the callback calls `ClearCache()`, which calls `RefreshConfig()`. **Changing any of these settings while a game runs throws away all compiled code** (one stutter while it recompiles).

| Member | Setting (`MainSettings.cpp`) | INI key | Default |
|---|---|---|---|
| `bJITOff` | `MAIN_DEBUG_JIT_OFF` | `[Debug] JitOff` | false |
| `bJITLoadStoreOff` | `MAIN_DEBUG_JIT_LOAD_STORE_OFF` | `JitLoadStoreOff` | false |
| `bJITLoadStorelXzOff` | `MAIN_DEBUG_JIT_LOAD_STORE_LXZ_OFF` | `JitLoadStorelXzOff` | false |
| `bJITLoadStorelwzOff` | `MAIN_DEBUG_JIT_LOAD_STORE_LWZ_OFF` | `JitLoadStorelwzOff` | false |
| `bJITLoadStorelbzxOff` | `MAIN_DEBUG_JIT_LOAD_STORE_LBZX_OFF` | `JitLoadStorelbzxOff` | false |
| `bJITLoadStoreFloatingOff` | `MAIN_DEBUG_JIT_LOAD_STORE_FLOATING_OFF` | `JitLoadStoreFloatingOff` | false |
| `bJITLoadStorePairedOff` | `MAIN_DEBUG_JIT_LOAD_STORE_PAIRED_OFF` | `JitLoadStorePairedOff` | false |
| `bJITFloatingPointOff` | `MAIN_DEBUG_JIT_FLOATING_POINT_OFF` | `JitFloatingPointOff` | false |
| `bJITIntegerOff` | `MAIN_DEBUG_JIT_INTEGER_OFF` | `JitIntegerOff` | false |
| `bJITPairedOff` | `MAIN_DEBUG_JIT_PAIRED_OFF` | `JitPairedOff` | false |
| `bJITSystemRegistersOff` | `MAIN_DEBUG_JIT_SYSTEM_REGISTERS_OFF` | `JitSystemRegistersOff` | false |
| `bJITBranchOff` | `MAIN_DEBUG_JIT_BRANCH_OFF` | `JitBranchOff` | false |
| `bJITRegisterCacheOff` | `MAIN_DEBUG_JIT_REGISTER_CACHE_OFF` | `JitRegisterCacheOff` | false |
| `m_enable_profiling` | `MAIN_DEBUG_JIT_ENABLE_PROFILING` | `JitEnableProfiling` | false |
| `m_enable_debugging` | `MAIN_ENABLE_DEBUGGING` | `[Interface] DebugModeEnabled` | false |
| `m_enable_branch_following` | `MAIN_JIT_FOLLOW_BRANCH` | `[Core] JITFollowBranch` | true |
| `m_enable_float_exceptions` | `MAIN_FLOAT_EXCEPTIONS` | `[Core] FloatExceptions` | false |
| `m_enable_div_by_zero_exceptions` | `MAIN_DIVIDE_BY_ZERO_EXCEPTIONS` | `[Core] DivByZeroExceptions` | false |
| `m_low_dcbz_hack` | `MAIN_LOW_DCBZ_HACK` | `[Core] LowDCBZHack` | false |
| `m_fprf` | `MAIN_FPRF` | `[Core] FPRF` | false |
| `m_accurate_nans` | `MAIN_ACCURATE_NANS` | `[Core] AccurateNaNs` | false |
| `m_accurate_fmadds` | `MAIN_ACCURATE_FMADDS` | `[Core] AccurateFmadds` | true |
| `m_fastmem_enabled` | `MAIN_FASTMEM` | `[Core] Fastmem` | true |
| `m_page_table_fastmem_enabled` | `MAIN_PAGE_TABLE_FASTMEM` | `[Core] PageTableFastmem` | true |
| `m_accurate_cpu_cache_enabled` | `MAIN_ACCURATE_CPU_CACHE` | `[Core] AccurateCPUCache` | false |

The `[Debug]` keys are in the `Debug` section of Dolphin.ini. The thirteen bJIT…Off members are the per-category disable switches; each JIT handler checks its category with `JITDISABLE(setting)`, which is `FALLBACK_IF(bJITOff || setting)`, so the instruction is run by the interpreter instead ([04](04-jitarm64.md#4-the-instruction-table-and-the-interpreter-fallback)). **JitArm64 ignores three of them:** `bJITLoadStorelXzOff`, `bJITLoadStorelwzOff` and `bJITLoadStorelbzxOff` are read only in `Source/Core/Core/PowerPC/Jit64/Jit_LoadStore.cpp`. The Android Debug menu does not offer those three.

What `RefreshConfig()` derives, in this order:

1. copies the 25 settings;
2. if `m_accurate_cpu_cache_enabled`, forces `m_fastmem_enabled` and `m_low_dcbz_hack` off;
3. passes debugging, branch following and the two exception settings to `analyzer`;
4. `jo.fastmem = m_fastmem_enabled && jo.fastmem_arena && (m_ppc_state.msr.DR || !any_watchpoints) && EMM::IsExceptionHandlerSupported()`;
5. `jo.memcheck = m_system.IsMMUMode() || m_system.IsPauseOnPanicMode() || any_watchpoints`;
6. if `WantsPageTableMappings()` (`jo.fastmem && m_page_table_fastmem_enabled`) changed and the core is running, calls `MMU::PageTableUpdated()`.

Settings that are **not** in `JIT_SETTINGS` and are read once at `Init()`: `MAIN_FASTMEM_ARENA` (in `InitFastmemArena()`) and `MAIN_LARGE_ENTRY_POINTS_MAP` (in `JitBaseBlockCache::Init()`). They need a restart of emulation; Android lists both in `NOT_RUNTIME_EDITABLE_ARRAY` (`BooleanSetting.kt`). Two more switches live in `SConfig` only, are not saved, and exist only in the desktop JIT menu: `bJITNoBlockCache` ("Disable JIT Cache": `JitArm64::Jit()` clears the whole cache before every compile) and `bJITNoBlockLinking` ("JIT Block Linking Off": `SetBlockLinkingEnabled()` keeps `jo.enableBlocklink` false) (`Source/Core/Core/ConfigManager.h`).

Two compile-time switches are commented out in `JitBase.h`: `JIT_LOG_GENERATED_CODE` (calls `LogGeneratedCode()` after each block) and `JIT_LOG_GPR` / `JIT_LOG_FPR` (register dumps in `Trace()`).

## 5. The analyser as a producer of data

Zone: the data structures are host-side; the per-instruction facts they hold encode emulated behaviour. Read, do not change.

`PPCAnalyzer::Analyze(address, block, buffer, block_size)` (`Source/Core/Core/PowerPC/PPCAnalyst.cpp`) fills a `CodeBlock` and the first `m_num_instructions` entries of a `CodeBuffer` (`std::vector<CodeOp>`), and returns the guest address after the block.

- It reads instructions through `MMU::TryReadInstruction()`. If the very first read fails it sets `m_memory_exception`; the JIT then raises the exception and compiles nothing (`JitArm64::Jit()`).
- It stops at `block_size` instructions, or at an instruction that can end the block. `block_size` is `m_code_buffer.size()` (32000), or 1 while single-stepping with debugging on. A block that reached the limit without an exit is `m_broken`; the JIT then appends a plain exit to `nextPC`.
- With `OPTION_BRANCH_FOLLOW` and `m_enable_branch_following` it continues through unconditional branches into their targets, at most `BRANCH_FOLLOWING_THRESHOLD` (2) follows per block (the same counter also limits following a return), and marks each followed op `BranchAction::Follow`. It marks idle loops `BranchAction::IdleLoop` (`IsBusyWaitLoop()`).
- It records every guest physical address the block occupies in `CodeBlock::m_physical_addresses`, a `Common::RangeSet<u32>`; the block cache uses this for invalidation (§7).
- After the forward scan it runs `ReorderInstructions()` and then a backward pass that fills the liveness masks.

Per-op fields the JIT consumes (`struct CodeOp`, `PPCAnalyst.h`): `regsIn`, `regsOut`, `fregsIn`, `fregOut`, `crIn`, `crOut`; the liveness masks `gprWillBeRead`, `gprWillBeWritten`, `fprWillBeRead`, `fprWillBeWritten`, `crWillBeRead`, `crWillBeWritten`; the discard masks `gprDiscardable`, `fprDiscardable`, `crDiscardable`; `canEndBlock`, `canCauseException`, `skip`, `skipLRStack`; and the floating-point facts `fprIsSingle`, `fprIsDuplicated`, `fprIsStoreSafeBeforeInst`, `fprIsStoreSafeAfterInst`. Block-level: `m_gqr_used`, `m_gqr_modified`, `m_gpr_inputs`, `m_stats->numCycles`.

The options are bits of `PPCAnalyzer::AnalystOption`. JitArm64 sets `OPTION_CONDITIONAL_CONTINUE`, `OPTION_CARRY_MERGE` and `OPTION_BRANCH_FOLLOW` in `SetOptimizationEnabled(true)` and clears them while single-stepping. It never sets `OPTION_BRANCH_MERGE` or `OPTION_CROR_MERGE` (Jit64 does). `OPTION_COMPLEX_BLOCK` and `OPTION_FORWARD_JUMP` are marked "NOT COMPLETE" in the header.

**Why the liveness masks matter for speed:** after each instruction `DoJit()` flushes or discards registers using them, so a wrong mask is a correctness bug, not a slowdown. That is why they are not a place for experiments.

## 6. The block cache as a data structure

Zone: host-side.

A `JitBlock` (`Source/Core/Core/PowerPC/JitCommon/JitCache.h`) is identified by three things: its `effectiveAddress`, its `feature_flags` (the MSR DR and IR bits and the performance-monitor bit: `CPUEmuFeatureFlags`) and its `physicalAddress`. The plain part, `JitBlockData`, must stay standard-layout because the ARM64 dispatcher reads `feature_flags`, `effectiveAddress` and `normalEntry` by `offsetof` (`static_assert` in `JitAsm.cpp`). It also stores `near_begin`, `near_end`, `far_begin`, `far_end`, `originalSize` and `fast_block_map_index`. The rest: `linkData` (one `LinkData` per exit: `exitPtrs`, `exitAddress`, `linkStatus`, `call`, and on ARM64 `exitFarcode`), `physical_addresses`, `original_buffer` (only with debugging on) and `profile_data` (only with profiling on).

The containers in `JitBaseBlockCache`:

| Container | Keyed by | Used for |
|---|---|---|
| `block_map` (`std::multimap<u32, JitBlock>`) | physical start address | owns the blocks; slow lookup in `GetBlockFromStartAddress()` |
| `m_entry_points_ptr` in `m_entry_points_arena` | `(feature_flags << 30) \| (address >> 2)` | the fast map: one host entry pointer per guest word per flag combination |
| `m_fast_block_map_fallback` (65536 `JitBlock*`) | `(address >> 2) & 0xFFFF` | the fast map when the large one is off or failed |
| `block_range_map` | physical address masked to 0x100 bytes | which blocks touch a 256-byte range, for invalidation |
| `valid_block` (`LazyMemoryRegionBitSet`, one bit per 32 bytes of the 4 GiB space) | physical address / 32 | quick "no block here" test |
| `links_to` | exit destination address | which blocks have an exit to an address, for linking and unlinking |

**The large entry-points map.** `FAST_BLOCK_MAP_SIZE` is `0x10'0000'0000` bytes (64 GiB of address space: 4 GiB / 4 bytes × 8-byte pointers × 8 flag combinations). It is a `LazyMemoryRegion`: on Linux and Android, `LazyMemoryRegion::Create()` maps it anonymous and private, so pages are only backed when written. `Clear()` maps fresh zero pages over it with `MAP_FIXED` to give memory back. On Windows the region is committed in 1 MiB blocks through `EnsureMemoryPageWritable()`. It is created only when `MAIN_LARGE_ENTRY_POINTS_MAP` is true (default) and the build is 64-bit; if `Create()` fails the pointer stays null and the fallback map is used. **Why:** with the large map the assembly dispatcher needs no tag comparison, since an entry can only belong to one `{pc, flags}`. With the fallback map it must compare `effectiveAddress` and `feature_flags` and call the C++ `Dispatch()` on a miss.

**Lookup.** `Dispatch()` reads the fast map; on a miss `MoveBlockIntoFastCache()` finds the block in `block_map` (translating the address when `FEATURE_FLAG_MSR_IR` is set) and writes it into the fast map. A miss there returns null and the caller compiles. Each block has only one fast-map slot (`fast_block_map_index`).

**Finalising** (`FinalizeBlock()`): writes the fast-map slot, copies `physical_addresses`, sets `valid_block` bits and `block_range_map` entries, if linking is on, records each exit in `links_to` and calls `LinkBlock()`, and registers the block with `JitRegister` (§11).

**Linking.** `LinkBlockExits()` patches every not-yet-linked exit whose destination block exists with the same `feature_flags`; `LinkBlock()` does that for the new block and for every block in `links_to[new.effectiveAddress]`. `UnlinkBlock()` rewrites the block's own exits and every exit pointing at it back to "go to the dispatcher". The patch itself is the back end's `WriteLinkBlock()` ([04](04-jitarm64.md#9-block-exits-and-linking)).

**Destroying** (`DestroyBlock()`): clears the fast-map slot only if it still points at this block, unlinks, removes the block from `links_to`, then calls `WriteDestroyBlock()`. On ARM64 that overwrites the block's first instruction with `BRK #0x123` ("Only clear the entry point as we might still be within this block") and queues the host ranges for reuse (`JitArm64BlockCache::DestroyBlock()`).

## 7. Invalidation and full clears: which event clears what

Zone: host-side mechanism; the events that trigger it come from emulated behaviour.

**Partial invalidation** goes through `InvalidateICache(address, length, forced)`, which splits the range at translation-page or BAT boundaries (`JitCache_TranslateAddress()`), then `InvalidateICacheInternal()`:

1. for a single aligned 32-byte line, if its `valid_block` bit is clear, nothing is destroyed (the fast path for cache-line instructions);
2. otherwise `ErasePhysicalRange()` walks `block_range_map` and destroys every block whose `physical_addresses` overlap the range;
3. if not `forced`, it also clears the range's bits in the three `js.*Addresses` sets, so a block recompiled after a real code change does not keep the extra checks.

`JitInterface::InvalidateICacheLines()` turns a count of lines into one call; a count of 0 or one that covers the whole space invalidates everything from the start address.

Callers, by source:

| Event | Call | File |
|---|---|---|
| Guest cache-line instructions in JIT code | `InvalidateICacheLineFromJIT()`, `InvalidateICacheLinesFromJIT()` | `JitArm64_LoadStore.cpp` (`dcbx`) |
| The emulated instruction cache invalidating a line | `InstructionCache::Invalidate()` → `InvalidateICacheLine()` | `Source/Core/Core/PowerPC/PPCCache.cpp` |
| HLE hooks patched or removed, Gecko code installer | `iCache.Invalidate()` | `Source/Core/Core/HLE/HLE.cpp`, `Source/Core/Core/GeckoCode.cpp` |
| Debugger memory writes | `ScheduleInvalidateCacheThreadSafe()` (queued as a CoreTiming event when not on the CPU thread) | `Source/Core/Core/Debugger/PPCDebugInterface.cpp` |
| Breakpoint added or removed | `InvalidateICache(address, 4, true)` | `Source/Core/Core/PowerPC/BreakPoints.cpp` |
| A JIT block assumption failed (§8) | `CompileExceptionCheck()` → `InvalidateICache(pc, 4, true)` | `JitInterface.cpp` |

**Clearing the block cache but keeping the code memory** (`ClearSafe()` → `JitBaseBlockCache::Clear()`): BAT updates (`MMU::DBATUpdated()`, `MMU::IBATUpdated()`) and `InstructionCache::Reset()`. "Safe" means it can run from inside a JIT block.

**Full clears** (`ClearCache()`, which on ARM64 also empties the four code regions, rewrites them with `BRK #0`, re-reads the settings and regenerates the dispatcher):

| Trigger | Where |
|---|---|
| Any `JIT_SETTINGS` value changed | the callback in `JitBase::JitBase()` |
| Loading a save state | `JitInterface::DoState()` in read mode |
| Code space exhausted | `JitArm64::Jit()`, after `SetEmitterStateToFreeCodeRegion()` or `DoJit()` failed: log `flushing code caches, please report if this happens a lot` |
| BLR stack overflow | `HandleStackFault()` defers it to `CleanUpAfterStackFault()` at the next compile |
| First memory watchpoint added or last one removed, or the registers used by watchpoint conditions changed | `MemChecks` in `BreakPoints.cpp` |
| Determinism changed (NetPlay, movies) | `Core::UpdateWantDeterminism()` in `Core.cpp` |
| Branch Watch recording toggled | `Source/Core/Core/Debugger/BranchWatch.h` (since `c9457cf9`, Feb 2026, Branch Watch code is only emitted while recording) |
| "Clear Cache" in the desktop JIT menu or the JIT widget | `Source/Core/DolphinQt/MenuBar.cpp`, `JITWidget.cpp` |

**Cost on a phone.** `ARM64CodeBlock::PoisonMemory()` writes `BRK #0` over each code region on every full clear, and the four regions are 64 MiB each (`NEAR_CODE_SIZE`, `FAR_CODE_SIZE` in `Source/Core/Core/PowerPC/JitArm64/Jit.cpp`). So after the first full clear (for example the first save-state load) all 256 MiB of code memory are resident, and each clear writes 256 MiB [inferred: from `ClearCodeSpace()` calling `PoisonMemory()` over `region_size`; not measured on the Fold 7].

## 8. Assumptions that are checked at run time

Zone: host-side mechanism around emulated behaviour.

The JIT compiles some blocks on a guess and adds a cheap check at block entry. When the check fails, generated code calls `JitInterface::CompileExceptionCheckFromJIT()` with an `ExceptionType` (`FIFOWrite`, `PairedQuantize`, `SpeculativeConstants`). `CompileExceptionCheck()` sets the current PC's bit in the matching `js.*Addresses` set and invalidates the 4-byte range with `forced = true`, so the block is recompiled without the guess and the bit survives the recompile. For `FIFOWrite` it first re-reads the instruction and only proceeds if it is a store.

| Set | Guess it disables | Where the guess is made |
|---|---|---|
| `fifoWriteAddresses` | "this store does not need a gather-pipe check after it" | `DoJit()` gather-pipe check (`Source/Core/Core/PowerPC/JitArm64/Jit.cpp`) |
| `pairedQuantizeAddresses` | "the one GQR this block uses is zero" | `DoJit()` start, sets `js.assumeNoPairedQuantize` |
| `noSpeculativeConstantsAddresses` | "this input register holds the gather-pipe or MMIO constant it held at compile time" | `IntializeSpeculativeConstants()` |

The sets were `std::unordered_set`s until `94070473` (Aug 2026) made them `LazyMemoryRegionBitSet`s of `INSTRUCTION_BIT_SET_SIZE` bits. `JitBase::CheckValidity()` fails `Init()` if any of them could not be allocated, which is one way `InitJitCore()` can return null.

## 9. Fastmem as a host mechanism

Zone: host-side (the arena, the handler, the patching); the address layout inside the views is emulated behaviour.

**The arena.** `JitBase::InitFastmemArena()` sets `jo.fastmem_arena = Config::Get(MAIN_FASTMEM_ARENA) && memory.InitFastmemArena()`. `MemoryManager::InitFastmemArena()` (`Source/Core/Core/HW/Memmap.cpp`) reserves one region of `ppc_view_size * 2 + guard_size * 3` = 4 GiB × 2 + 2 GiB × 3 = 14 GiB of address space, with `PROT_NONE`. It places a "physical" 4 GiB view and a "logical" 4 GiB view, each between 2 GiB guards (the comment explains the guards: Jit64 can over- or undershoot by up to 2 GiB; JitArm64 does not). The emulated memory itself is one shared segment from `MemArena::GrabSHMSegment()`, and each memory region is mapped into the views with `MapInMemoryRegion()` (`MAP_SHARED | MAP_FIXED`), so the same pages appear at several host addresses. On Android the segment comes from `ASharedMemory_create` (looked up with `dlsym`, API 26 and later) or `/dev/ashmem` (`MemArenaAndroid.cpp`), and the reservation is `MAP_ANON | MAP_SHARED` because of an Android 4.3 `munmap` behaviour noted in the code.

**The idea.** Generated code computes `MEM_REG + u32(guest address)` and does a plain load or store. If that host page is mapped, it works. If not, the host faults and the handler patches the access into a call to the slow C++ path ([04](04-jitarm64.md#10-fast-memory-code-paths-and-back-patching)).

**The handler.** `EMM::InstallExceptionHandler()` (`Source/Core/Core/MemTools.cpp`) is called from `CpuThread()` in `Core.cpp` when `EMM::IsExceptionHandlerSupported()`. On Linux and Android it installs a `SIGSEGV` handler with `sigaction` (`SA_SIGINFO`; on Apple also `SIGBUS`) and sets a `sigaltstack`. The flags do not include `SA_ONSTACK`, so the handler runs on the faulting thread's own stack, not on that alternate stack [inferred: POSIX `sigaction` semantics]. `sigsegv_handler()` accepts only `SEGV_MAPERR` and `SEGV_ACCERR`, calls `JitInterface::HandleFault(si_addr, &uc_mcontext)`, and if that returns false restores the previous handler and re-raises the signal, so a real crash still reaches the system crash reporter. Windows uses a vectored handler, macOS a Mach exception thread (unless `USE_SIGACTION_ON_APPLE`). `_M_GENERIC` builds have no handler, so `jo.fastmem` and the BLR optimisation are both off there.

`JitArm64::HandleFault()` (`Source/Core/Core/PowerPC/JitArm64/Jit.cpp`):

1. rejects faults not on the CPU thread (except on Apple ARM, where the handler is a separate thread);
2. if the address is inside the BLR stack guard, calls `HandleStackFault()` (§10);
3. if the faulting PC is in JIT code space and the address is in the fastmem area, checks the address is within 4 GiB of the current base (else logs `JitArm64 address calculation overflowed. This should never happen!`) and calls `HandleFastmemFault()`;
4. otherwise logs `Exception handler - Unhandled fault` with a register dump (`DoBacktrace()`) and returns false.

**What turns it off.**

| Setting | Effect |
|---|---|
| `MAIN_FASTMEM` false (Android: Config › Debug › "Disable Fastmem") | `jo.fastmem` false; every access uses the table lookup path |
| `MAIN_FASTMEM_ARENA` false ("Disable Fastmem Arena") | no 14 GiB reservation; implies no fastmem |
| `MAIN_PAGE_TABLE_FASTMEM` false ("Disable Page Table Fastmem") | the logical view gets mappings only for BAT translation, not for page-table translation (`WantsPageTableMappings()`) |
| `MAIN_ACCURATE_CPU_CACHE` true | forces `m_fastmem_enabled` false |
| Any memory watchpoint while `MSR.DR` is clear | `jo.fastmem` false (step 4 of §4) |

When `jo.fastmem` is false, ARM64 code points `MEM_REG` at a table of host pointers, one per BAT-sized page (`GetLogicalPageMappingsBase()` or `GetPhysicalPageMappingsBase()`), even when the arena exists: `JitInterface::UpdateMembase()` says "JitArm64 is currently using the no fastmem arena code path even when only fastmem is off."

**Page-table fastmem** is new: `083f3a7e` (Jun 2025) added host mappings for page-address translation, `b0e2a28e` (Dec 2025) combined guest pages into larger host pages, `989a95a1` (Mar 2026) added the setting and `4aaecbb1` (Apr 2026) put it in the Android Debug menu. `MemoryManager` classifies the host page size as `HostPageType::SmallPages` (4 KiB or less), `LargePages` or `Unsupported` (not a power of two, or the APIs are missing), so a 16 KiB-page Android kernel takes the combining path (`TryAddLargePageTableMapping()`). The Android build passes `-DANDROID_SUPPORT_FLEXIBLE_PAGE_SIZES=ON` (`Source/Android/app/build.gradle.kts`). The Fold 7's kernel uses 4,096-byte pages (`f7 doctor` on the phone, 3 Dec 2026, kernel name ending `-4k`) [F7: `chain-inbox/2026-12-04-fold7-runs/data.md`, RD4], so on this phone Dolphin takes the small-page path (`AddHostPageTableMapping()` with `PowerPC::HW_PAGE_SIZE`), not the combining one [inferred from `MemoryManager::GetHostPageTypeForPageSize()` in `Source/Core/Core/HW/Memmap.cpp`].

## 10. Code memory, W^X and the BLR stack guard

Zone: host-side.

**Allocation.** `Common::CodeBlock<T, executable>` (`Source/Core/Common/CodeBlock.h`) owns one region from `Common::AllocateExecutableMemory()` and can hand out child regions with `AddChildCodeSpace()`, which takes space from the end of the parent. `IsInSpace()` tests the parent's remaining part; `IsInSpaceOrChildSpace()` tests the whole allocation. `ClearCodeSpace()` poisons and resets the pointer; `IsAlmostFull()` means less than 0x10000 bytes left. JitArm64's layout is in [04](04-jitarm64.md#8-code-regions-and-how-space-is-reused).

**W^X.** On Linux and Android, `AllocateExecutableMemory()` maps the region `PROT_READ | PROT_WRITE | PROT_EXEC` once (`Source/Core/Common/MemoryUtil.cpp`). `ScopedJITPageWriteAndNoExecute` calls `JITPageWriteEnableExecuteDisable()` / `JITPageWriteDisableExecuteEnable()`, which only toggle `pthread_jit_write_protect_np()` on macOS ARM (`MAP_JIT`); elsewhere they only count nesting per thread and panic on underflow (`JITPageWriteNestCounter() underflowed`). Code still wraps every write in the scope so that Apple builds work: `JitArm64::Jit()`, `ClearCache()`, `GenerateAsm()`, `WriteLinkBlock()`, `WriteDestroyBlock()` and `HandleFastmemFault()` all do.

**Instruction-cache flushing.** `ARM64XEmitter::FlushIcache()` flushes from the last flush point to the current pointer (`FlushIcacheSection()`): `dc civac` per data-cache line, `dsb ish`, `ic ivau` per instruction-cache line, `dsb ish`, `isb`. It reads line sizes from `ctr_el0` on every call and keeps the smallest it has seen, because "icache/dcache cache line sizes … can vary between cores on big.LITTLE architectures", which is why it does not use the compiler's `__clear_cache`.

**The BLR optimisation and its stack guard.** With block linking on, debugging off and a fault handler available, `InitBLROptimization()` sets `m_enable_blr_optimization`: guest calls push a host return address on the host stack so that a guest return can `RET` straight back ([04](04-jitarm64.md#9-block-exits-and-linking)). A runaway guest call chain would overflow the host stack, so `ProtectStack()` (on `Run()`) read-protects a `GUARD_SIZE` (64 KiB) page range at `GUARD_OFFSET` above the stack base, leaving `SAFE_STACK_SIZE - GUARD_SIZE` below it for the handler [inferred: the handler runs on this stack, §9]. It needs at least `MIN_UNSAFE_STACK_SIZE` (192 KiB) between the guard and the current stack pointer, or it disables the optimisation with the alert `Stack is too small for BLR optimization`. On a fault in the guard, `HandleStackFault()` logs `BLR cache disabled due to excessive BL in the emulated program.`, unprotects, disables the optimisation, invalidates everything, forces an exception check, and the next `Jit()` call clears the whole cache (`CleanUpAfterStackFault()`).

## 11. Profiling and debugging hooks

Zone: host-side.

**Block profiling.** `IsProfilingEnabled()` is `m_enable_profiling && m_enable_debugging`: block profiling needs **both** `JitEnableProfiling` and `DebugModeEnabled`. (The debugging half was added by `31ba2af9`, Sep 2025, because profiling with the debugging UI off crashed at game start.) When on, `AllocateBlock()` gives each block a `ProfileData`, and the JIT emits calls to `JitBlock::ProfileData::BeginProfiling()` at block entry and `EndProfiling()` at each exit, which add `run_count`, `cycles_spent` (the block's downcount) and `time_spent` (`std::chrono::steady_clock`). The two calls per block execution make profiled runs slower.

`JitInterface::JitBlockLogDump()` writes a tab-separated table with this header:

```cpp src=Source/Core/Core/PowerPC/JitInterface.cpp
  std::fputs(
      "ppcFeatureFlags\tppcAddress\tppcSize\thostNearSize\thostFarSize\trunCount\tcyclesSpent"
      "\tcyclesAverage\tcyclesPercent\ttimeSpent(ns)\ttimeAverage(ns)\ttimePercent\tsymbol\n",
      file);
```

The ppcSize column is in bytes (`originalSize * sizeof(UGeckoInstruction)`), the host sizes are bytes of near and far code, the cycle columns count the downcount the block charged. Without profiling the run columns are `-`. On Android, Config › Debug › Jit Profiling has "Enable Jit Block Profiling", "Wipe Jit Block Profiling Data" and "Write Jit Block Log Dump"; the dump goes to `D_DUMPDEBUG_JITBLOCKS_IDX` (the Dump/Debug/JitBlocks folder of the user directory) as `<game ID>.txt`, and a toast shows the path (`Java_org_dolphinemu_dolphinemu_NativeLibrary_WriteJitBlockLogDump` in `Source/Android/jni/MainAndroid.cpp`). The Android settings code does not expose `DebugModeEnabled` [src: no match in `Source/Android/app/src/main/java`], so on the phone the dump has no run counts unless `[Interface] DebugModeEnabled = True` is set in Dolphin.ini by other means [inferred].

**Code-memory statistics.** `JitInterface::GetMemoryStats()` returns, per region (`near_0`, `near_1`, `far_0`, `far_1` on ARM64), the free bytes and a fragmentation ratio, `1 - largest free range / total free` (`RangeSizeSet::get_stats()`). The desktop JIT widget shows them; Android has no view of them.

**perf and VTune.** `Common::JitRegister::Init()` (called from `JitBaseBlockCache::Init()`) opens `<dir>/perf-<pid>.map` if `MAIN_PERF_MAP_DIR` (`[Core] PerfMapDir`, default empty) is set or the environment has `PERF_BUILDID_DIR` (then `<dir>` is `/tmp`). It disables buffering "to avoid missing some mappings" (its comment). Every finalised block is registered as `JIT_PPC_<symbol>_<physical address>` when a symbol map has a name for it, else `JIT_PPC_<physical address>`; the dispatcher and asm routines as `JIT_Dispatcher`, `JIT_fres`, `JIT_QuantizedLoad` and so on. Entries are never removed when a block is destroyed and its memory reused, so a long session's map has stale overlapping entries [inferred]. OProfile support was removed by `713dfb41` (Oct 2025). `Tools/perf-disassemble.sh` is an `objdump` stand-in for `perf top --objdump` that disassembles JIT code through `gdb` attached to `dolphin-emu`; `Tools/symbolicate-ppc.py` rewrites `JIT_PPC_<address>` names from a `.map` file. Both are desktop Linux tools. On Android `/tmp` does not exist, so `PerfMapDir` must point at a writable app directory [inferred].

**Host disassembly.** `HostDisassembler::Factory()` (`Source/Core/Common/HostDisassembler.cpp`) uses LLVM when the build found it (`HAVE_LLVM`), else a base class that prints raw hex. Whether the Android build finds LLVM was not checked [lead: the CMake configure log prints `LLVM found, enabling LLVM support in disassembler`].

**Logs.** JIT messages, the fault handler's included, use the `DYNA_REC` log type, shown as "JIT" (`Source/Core/Common/Logging/LogManager.cpp`); the BLR message uses `POWERPC` (`HandleStackFault()`), and the arena's messages use `MEMMAP` (`Memmap.cpp`, `MemArenaAndroid.cpp`). Release builds compile out `DEBUG_LOG_FMT` (the maximum level is `LINFO` unless `_DEBUG` or `DEBUGFAST` is defined, `Source/Core/Common/Logging/Log.h`), so `Trace()` and `LogGeneratedCode()` print nothing in a normal Android build. `DEBUG_ASSERT` is compiled out the same way; `ASSERT` and `ASSERT_MSG` stay and show a panic dialog that can be ignored (`Source/Core/Common/Assert.h`).

## 12. The cached interpreter

Zone: host-side as a design; the callbacks run emulated behaviour.

`CachedInterpreter` (`Source/Core/Core/PowerPC/CachedInterpreter/CachedInterpreter.h`) is a `JitBase` that emits no machine code. `DoJit()` writes into a non-executable region (`CodeBlock<CachedInterpreterEmitter, false>`, 128 MiB: `CODE_SIZE` from `Source/Core/Core/PowerPC/Jit64Common/Jit64Constants.h`) a sequence of records, each a callback pointer followed by its operands struct. A callback returns the distance to the next record, or 0 to leave the block. `ExecuteOneBlock()` walks the records; it calls `Interpret<false>` and `Interpret<true>` directly instead of through the pointer, because they are the most common (`0cde7ae7`, Sep 2025, "Speculative devirtualization"). `Run()` is the same loop shape as the JIT's dispatcher, in C++: `CoreTiming::Advance()`, then blocks while `downcount > 0`.

It shares the analyser, the block cache and the invalidation machinery, so it pays the compile cost once per block and skips the per-instruction decode of the plain interpreter. It does **not** use fastmem (`HandleFault()` returns false; it never calls `InitFastmemArena()`), and block linking is off (`jo.enableBlocklink = false`; `WriteLinkBlock()` is empty). A destroyed block's first record becomes `PoisonCallback`. It is the default only on builds with no JIT (`DefaultCPUCore()`), and on ARM64 it is the "slower" choice in the Android list. Use it to tell a JIT bug from an emulation bug: if a fault goes away on the cached interpreter but stays on the interpreter, the JIT is not the cause [inferred].

## Invariants

- **I1.** A block is found only with the same `effectiveAddress` and `feature_flags` (`GetBlockFromStartAddress()`, the ARM64 dispatcher's comparisons). Code that changes MSR DR or IR must also update `ppc_state.feature_flags` and the memory base, or the next dispatch runs a block compiled for the other mode. Symptom: wrong memory accesses after a mode switch.
- **I2.** `JitBlockData` is standard-layout and `feature_flags` sits right before `effectiveAddress` (`static_assert`s in `JitCache.h` and `JitAsm.cpp`). The ARM64 dispatcher's fallback-map path loads both with one `LDP` (the large map needs no comparison).
- **I3.** Every write to code memory is inside `ScopedJITPageWriteAndNoExecute`, and every write of code that will run is followed by `FlushIcache()` before it runs (the `BRK #0` poisoning in `ClearCodeSpace()` is not flushed). Missing the scope breaks only Apple ARM builds; missing the flush breaks ARM64 intermittently (stale instructions).
- **I4.** `DestroyBlock()` does not free host memory at once: ARM64 queues the ranges and `FreeRanges()` returns them at the next `Jit()`, and only the first instruction is overwritten, because the CPU may still be executing inside the block (`JitArm64BlockCache::WriteDestroyBlock()`). Symptom of reusing memory early: a crash inside a block that just invalidated itself.
- **I5.** `FastmemArena` and `LargeEntryPointsMap` are read only at JIT `Init()`; all `JIT_SETTINGS` changes clear the whole cache. A new setting that changes code generation must be added to `JIT_SETTINGS`, or blocks compiled under the old value stay.
- **I6.** `HandleFault()` only handles faults on the CPU thread, in JIT code, inside the fastmem area or the stack guard; everything else must return false so `sigsegv_handler()` re-raises the signal. A handler that swallows foreign faults hides real crashes.
- **I7.** The three `js.*Addresses` sets are cleared on a full `Clear()` and, for the changed range, on a non-forced invalidation. `CompileExceptionCheck()` uses `forced = true` so its own bit survives the recompile it triggers.

## Pitfalls

- **P1. "Enable Jit Block Profiling" does nothing on its own.** Profiling needs `DebugModeEnabled` as well (`IsProfilingEnabled()`). Before `31ba2af9` the mismatch crashed at game start [log]. On Android the dump without debugging shows `-` in every run column.
- **P2. Turning a debug setting on mid-game recompiles everything.** Every `JIT_SETTINGS` entry clears the cache through the config callback; a stutter right after a settings change is expected, not a regression.
- **P3. Disabling one JIT category on ARM64 may change nothing.** `JitLoadStorelXzOff`, `JitLoadStorelwzOff` and `JitLoadStorelbzxOff` only affect Jit64.
- **P4. An instruction that falls back to the interpreter and changes the MSR leaves the JIT with a stale memory base** unless `FallBackToInterpreter()` reloads it: `87498556` (Dec 2024) made `PowerPC::MSRUpdated()` call `JitInterface::UpdateMembase()` and the fallback re-read `mem_ptr`, fixing JitArm64 crashes when `mtmsr` was set to fall back [log].
- **P5. "flushing code caches, please report if this happens a lot" in the log** means code space ran out: each occurrence is a full recompile and, on ARM64, a 256 MiB poison write (§7). If it repeats, look for a game that rewrites code constantly or for blocks that are never freed.
- **P6. `Fastmem` off does not mean "arena off".** On ARM64 the no-arena lookup path is used whenever `jo.fastmem` is false (`UpdateMembase()`), while the 14 GiB reservation still exists until `FastmemArena` is also off.
- **P7. A perf map left on keeps growing.** It is unbuffered and append-only (`JitRegister::Register()`), one line per block compile, for the whole session.

## How to change it

Host-side changes only, made by a human who discloses AI help ([00-ai-rules](../00-ai-rules.md#dolphin)). Changes to how an instruction is translated are out of bounds for an AI.

- **A new JIT debug or tuning setting:** declare it in `Source/Core/Core/Config/MainSettings.h`, define it in `MainSettings.cpp`, add a member to `JitBase.h`, add the pair to `JIT_SETTINGS` and raise the array size in both `JitBase.h` and `JitBase.cpp`. Expose it in `Source/Core/DolphinQt/MenuBar.cpp` and, for Android, in `BooleanSetting.kt` and `addDebugSettings()` of `SettingsFragmentPresenter.kt` with a string in `strings.xml`. Exemplars: `989a95a1` (core setting), `97a9c46a` (desktop menu), `4aaecbb1` (Android).
- **A block-cache data-structure change:** `JitCache.h` / `JitCache.cpp`, then each back end's `WriteLinkBlock()` / `WriteDestroyBlock()` / `DestroyBlock()`. Exemplars: `c1a26808` (`RangeSet` for `physical_addresses`) and `94070473` (lazy bit sets).
- **Test:** `PageFaultTest` (`Source/UnitTests/Core/PageFaultTest.cpp`) installs the real handler with a `StubJit` and times a fault; `LazyMemoryRegionBitSetTest`; `PageTableHostMappingTest` (`Source/UnitTests/Core/PowerPC/PageTableHostMappingTest.cpp`). Then a game run with profiling and a block dump before and after.

## How to check

- Which core is active: the log at start-up (`CPU core {} not available` means a fallback) and `PowerPCManager::GetCPUName()`, which returns `JITARM64`, `Cached Interpreter` or `Interpreter64` (`Interpreter::GetName()`); JitArm64 also logs `Dispatcher is <address>` at warning level from `GenerateAsm()`.
- Whether fastmem is doing work: a session with `Fastmem` off that runs much slower shows it was on [inferred]. Unhandled faults print `Exception handler - Unhandled fault` and a register dump in the JIT log.
- Block profile on the phone: set `DebugModeEnabled` and `JitEnableProfiling`, play, then Config › Debug › Write Jit Block Log Dump, and pull Dump/Debug/JitBlocks/<game ID>.txt from the user directory. Sort by the timePercent column.
- Unit tests on the device: build them, then `Tools/run-unit-tests-android.sh` from the test binaries folder pushes each to `/data/local/tmp/dolphin-emu-tests` and runs it over adb. A pass is gtest's `[  PASSED  ]` line with no `[  FAILED  ]` line; the script's closing "Total failed tests: N" is a sum of every entry's exit status, the pushed Sys/ folder included, so it is probably not 0 even when every case passes ([09, section 5](09-testing-debugging-tools.md#5-running-the-tests)).

## In flux at the pin

- Page-table fastmem (`083f3a7e`, `9462e9d8`, `b0e2a28e`, `a3b37c04`, `989a95a1`): new in the last eighteen months, with its own off switch. Re-check `MemoryManager::AddPageTableMapping()` before relying on its behaviour with large host pages.
- `94070473` (lazy bit sets), `4c9019d6` (per-block vectors in `m_fault_to_handler`, Sep 2026) and `c1a26808` (`RangeSet`) reshaped the block cache's data during 2026.
- `ffc28790` (Oct 2026) changed which guest cache instruction invalidates JIT blocks. That is emulated behaviour; read it to diagnose only.

## Terms

- **Block:** the host code compiled for one guest entry address, one `feature_flags` value and one physical address.
- **Fast map:** `m_entry_points_ptr` (large) or `m_fast_block_map_fallback` (small): the table the dispatcher reads.
- **Linking:** patching a block's exit to jump straight to the next block instead of the dispatcher.
- **Full clear:** `ClearCache()`: all blocks and all code memory.
- **Safe clear:** `ClearSafe()`: all blocks, code memory kept.
- **Fastmem:** guest loads and stores done as host loads and stores into the arena, with faults patched into slow calls.
- **Arena:** the 14 GiB reservation holding the physical and logical views.
- **BLR optimisation:** host call/return used for guest call/return, protected by the stack guard.
- **Fallback:** running one guest instruction through the interpreter from inside JIT code.

## Not covered

- How each guest instruction is translated, the meaning of the analyser's per-instruction facts, the MMU's translation rules and the contents of the memory views: emulated behaviour, deliberately left out.
- Jit64 and its x86-64 back-patching, beyond the comparisons named.
- `MemArenaWin.cpp`, `MemArenaDarwin.cpp`, `MemArenaUnix.cpp` in detail; the Mach exception thread.
- The desktop JIT widget (`Source/Core/DolphinQt/Debugger/JITWidget.cpp`) beyond the calls named.
- `PPCSymbolDB` and symbol-map loading.
- The Android CPU thread's actual stack size, so whether the BLR stack guard fits on the phone. The CPU thread is `s_emu_thread`, a `std::thread` started in `Core::Init()` (`Source/Core/Core/Core.cpp`) with no stack size set, so it gets the platform default [inferred]; the size itself was not read [lead: look for `Stack is too small for BLR optimization` in a logcat].
- Nothing here was measured on the Fold 7.

<!-- anchors-ignore: SA_ONSTACK | a POSIX sigaction flag that Dolphin does not use, named because its absence matters -->

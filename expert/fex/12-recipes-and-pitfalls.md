# How FEX's developers make changes, and the bugs they fix

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code. The walk-throughs below show how the project's own developers work. An AI session uses them to understand FEX, and to write patches **only for the owner's private builds**. Such a patch is never offered upstream, in whole or in part, tests included.
> **Read this when:**
> - you need to read or judge a FEX change;
> - you are writing a private patch for the owner's FEX build and want it to follow the project's own patterns, so that it is correct and easy to rebase;
> - you are classifying a bug before you look for its cause;
> - you are collecting the facts for an upstream bug report that the owner will write.
>
> **Read first:**
> - [02](02-frontend-and-opcode-dispatcher.md) (tables and dispatcher) and [03](03-ir-and-passes.md) (IR);
> - [04](04-arm64-jit-backend.md) (back end) and [10](10-testing-and-debugging.md) (test formats and how to run them);
> - [11](11-bleeding-edge-2026.md) for which build has which commit.
>
> **Covers:**
> - eleven commits from 2026, each read in full with `git show`;
> - 176 fix commits from January 2025 to the pin, sorted into classes;
> - two checklists.

## 1. The model in one screen

What the commits read for this file have in common [log]:
- **One concern per commit, several commits per pull request.** A behaviour change and its regenerated expectations are separate commits. The second is titled "InstcountCI: Update" (`257703d10` follows `604f0188f`; `7cc50a399` follows `4e1ad46b1`; `47de7e352` sits inside the SERIALIZE pull request).
- **The commit message carries the x86 semantics.** Examples:
  - `6646a5cc7`: "the specification actually changes a `ge` comparison to `gt`";
  - `c7b6231cd`: "We were passing through 32-bit signed values to the 64-bit handler";
  - `4e1ad46b1` explains how HotSpot turns a faulting load into a NullPointerException.

  The diff alone rarely explains why.
- **A bug fix usually comes with a test that fails without it** (`07a51e7f6`, 3.9, has none). It usually goes in `unittests/ASM/FEX_bugs/` (with a 32-bit twin in `unittests/32Bit_ASM/FEX_bugs/` when both modes apply), with a comment saying "FEX-Emu had a bug where …". Signal and fault behaviour goes in `unittests/FEXLinuxTests/tests/signal/` instead.
- **Generated code is pinned twice.** The InstructionCountCI JSON pins the exact ARM64 output. `FormatVersion` in `FEXCore/Source/Interface/Core/DiskCache.h` must move whenever that output moves. `CodeSizeValidation` refuses a listing change without a version bump (`Source/Tools/CodeSizeValidation/Main.cpp`) [src].
- **Host features decide the code path.** A new fast path is guarded by `CTX->HostFeatures.Supports…` in the dispatcher and asserted in the JIT, and it is tested by an InstructionCountCI file whose `EnabledHostFeatures` names that feature (`9d3c38866`).
- **Upstream contribution is closed to AI.** The same patterns make a private patch readable and rebasable. They do not make it submittable.

## 2. Map: kind of change → files → tests → exemplar

| Change | Files touched, in order | Tests | Exemplar (section) |
|---|---|---|---|
| New instruction | `CPUID.cpp` bit, `FEXCore/Source/Interface/Core/X86Tables/*.cpp` row, `FEXCore/Source/Interface/Core/OpcodeDispatcher/*Tables.h` binding, `OpcodeDispatcher.h` declaration, handler, `DiskCache.h` version | `unittests/ASM/<table>/` | `f256d97dd`, then `bfad5d692` (3.1) |
| Decode fix | `FEXCore/Source/Interface/Core/X86Tables/*.cpp`, `FEXCore/Source/Interface/Core/OpcodeDispatcher/*Tables.h` | `unittests/ASM/FEX_bugs/` test in both bitnesses | `059a623b4` (3.2) |
| Flags fix | `FEXCore/Source/Interface/Core/OpcodeDispatcher/Flags.cpp`, its caller, `OpcodeDispatcher.h` | `unittests/ASM/FEX_bugs/` test that turns each flag into a register | `6646a5cc7` (3.3) |
| Config option | `Config.json.in`, `FEX_CONFIG_OPT` at the use | none required | `8bfa6b817` (3.4) |
| New IR op | `IR.json`, `DEF_OP` in `FEXCore/Source/Interface/Core/JIT/*Ops.cpp`, dispatcher use | InstructionCountCI file with the host feature | `9d3c38866` (3.5) |
| IR op property | `IR.json` | Linux signal test plus InstructionCountCI | `4e1ad46b1` (3.6) |
| Code-generation change | `FEXCore/Source/Interface/Core/OpcodeDispatcher/*.cpp`; then all JSON listings and `DiskCache.h` | InstructionCountCI, regenerated | `604f0188f` + `257703d10` (3.7) |
| Assembly test | `unittests/ASM/FEX_bugs/*.asm` | itself | `b5a4954f2` (3.8) |
| Windows module | `Source/Windows/WOW64/Module.cpp` or `Source/Windows/ARM64EC/Module.cpp` | MinGW tests where they exist | `07a51e7f6` (3.9) |
| Syscall | `Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls/Passthrough.cpp`, `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/*.cpp` | FEXLinuxTests | `c7b6231cd` (3.10) |

## 3. Walk-throughs

### 3.1 Supporting a new instruction: SERIALIZE (`f256d97dd`, 19 Oct 2026, and `bfad5d692`, 9 Nov)

The message is two words: "Trivial instruction." The pull request (merge `d7b8e1497`, #6043) has three commits: this one, "InstcountCI: Update" (`47de7e352`), and `25eb85f80`. The last teaches the host test runner to check for SERIALIZE (`Scripts/json_config_parse.py`, `Source/Common/X86Features.h`) [log].

Files of `f256d97dd`, in the order a reader should take them:
1. `FEXCore/Source/Interface/Core/CPUID.cpp`: leaf 7's bit 14 goes from `(0 << 14)` to `(1 << 14)`, so the guest is told the instruction exists.
2. `FEXCore/Source/Interface/Core/X86Tables/SecondaryGroupTables.cpp`: the decoder row for group 7, `/5`, gets the name "SERIALIZE" and `TYPE_INST`.
3. `FEXCore/Source/Interface/Core/OpcodeDispatcher/SecondaryGroupTables.h`: the same slot is bound to `OpDispatchBuilder::SerializeOp`.
4. `FEXCore/Source/Interface/Core/OpcodeDispatcher.h` and `FEXCore/Source/Interface/Core/OpcodeDispatcher.cpp`: the handler emits an instruction fence and a store fence.
5. `FEXCore/Source/Interface/Core/DiskCache.h`: `FormatVersion` 31 to 32.
6. `unittests/ASM/Secondary/07_XX_05.asm`: "Just ensures the instruction executes". The file name follows the table position.

**The follow-up shows the trap.** Group 7 `/5` is a row of encodings told apart by the rest of the ModRM byte. `f256d97dd` bound the whole row. `bfad5d692` ("Ensure serialize isn't covering too much of the instruction space … Supercedes #6113") fixes this in three places:
- it turns the row into `TYPE_SECOND_GROUP_MODRM` (before `f256d97dd` it was `TYPE_INVALID`);
- it adds a slot in the second-level ModRM tables, so the binding now sits in `FEXCore/Source/Interface/Core/OpcodeDispatcher/SecondaryModRMTables.h` and `FEXCore/Source/Interface/Core/X86Tables/SecondaryModRMTables.cpp`;
- it makes the frontend return `UNIMPLEMENTED_INST` for the reserved encodings.

Its test is a Linux signal test, `unittests/FEXLinuxTests/tests/signal/invalid_group_7_row5.cpp`, which installs a SIGILL handler and checks the reported RIP and trap number for the reserved encodings [log; src].

Lesson: a decoder row that is too wide makes FEX run reserved encodings silently. Only a test for the encodings **next to** the new one catches it. [02](02-frontend-and-opcode-dispatcher.md) "How to change it" has the general steps; `89a13cd5f` (AVX-VNNI) is the large-extension version.

### 3.2 Fixing a decode: `repne bsf` and `repne bsr` (`059a623b4`, 11 Nov 2026)

The message explains the trigger: "Turns out this is used in the wild by SecuROM. Helps get #6124 further, but doesn't quite fix the game."

The diff has three parts:
- two binding lines in `FEXCore/Source/Interface/Core/OpcodeDispatcher/SecondaryTables.h` (the REPNE table);
- the matching rows in `FEXCore/Source/Interface/Core/X86Tables/SecondaryTables.cpp`. Two rows are split so that 0xBC and 0xBD get their own entries with `FLAGS_NO_PREFIX_ORDER | FLAGS_NO_OVERLAY66`;
- a test in each bitness, whose comment states the x86 rule: "With `rep` prefix these change instructions, but with `repne` they still behave like BSF/BSR."

[10](10-testing-and-debugging.md) section 13 quotes this test as the model reproducer, so it is not repeated here.

Lesson: a prefix that x86 ignores still needs a table entry in FEX. A missing row decodes as invalid, and the guest gets an invalid-instruction fault [inferred].

### 3.3 Fixing a flags bug: SHLD by the operand size (`6646a5cc7`, 25 Aug 2026)

The message: "We were assuming that SHLD undefined behaviour matches SHL, but the specification actually changes a `ge` comparison to `gt`, which means a shift of 16 isn't UB!" It credits the reporter of #5842, whose test was extended [log].

The changes:
1. `CalculateFlags_ShiftLeftImmediate` gains a `DoubleWide` parameter, defaulted to false, in `OpcodeDispatcher.h`.
2. `SHLDImmediateOp` passes `true`.
3. `FEXCore/Source/Interface/Core/OpcodeDispatcher/Flags.cpp` chooses the CF rule:

```cpp src=FEXCore/Source/Interface/Core/OpcodeDispatcher/Flags.cpp
    // Extract the last bit shifted in to CF. Shift is already masked, but for
    // 8/16-bit it might be >= SrcSizeBits, in which case CF is cleared. There's
    // nothing to do in that case since we already cleared CF above.
    //
    // - Double-wide shift has UB when shift is GREATER-THAN operand.
    // - Single-wide shift has UB when shift is GREATER-THAN-EQUAL operand.
    const auto SrcSizeBits = IR::OpSizeAsBits(SrcSize);
    const bool ShouldSetCF = DoubleWide ? (Shift <= SrcSizeBits) : (Shift < SrcSizeBits);
    if (ShouldSetCF) {
      SetCFDirect(Src1, SrcSizeBits - Shift, true);
    }
```

The test `unittests/ASM/FEX_bugs/SHLD_CF.asm` collects each case's flag into its own register (`RAX`, `R12` to `R15` all expected to be 1).

Lessons:
- Flag helpers are shared between instruction families. A fix for one family goes in as a parameter with a default, so the others are untouched.
- "Undefined" cases differ between families. They are where FEX's flag code is most often wrong (section 4).
- How flags are stored and reconstructed is in [05](05-flags-x87-and-vectors.md).

### 3.4 Adding a configuration option: `HideHybrid` (`8bfa6b817`, 1 Feb 2026; merge `217d039bb`, #5277)

The message is "Required for Denuvo?" [log]. The diff has two parts:
1. A new entry in `FEXCore/Source/Interface/Config/Config.json.in` with `Type`, `Default` and `Desc`.
2. In `CPUIDEmu::SetupHostHybridFlag()`, `FEX_CONFIG_OPT(HideHybrid, HIDEHYBRID)` reads the option. When it is set, the function clears `Hybrid` and gives every core the product name of core 0's MIDR (each core keeps its own MIDR in `PerCPUData`).

Nothing else was needed: the generator makes the loaders, the environment-variable form and the FEXConfig entry ([01](01-tree-build-config.md) section 5).

**Since August 2026 one more field is required.** `8ccc8dab4` (#5865) annotated every option, and `FEXCore/Scripts/config_generator.py` now asserts "All config options must be marked if they affect codegen." At the pin, `HideHybrid` carries `"AffectsCodeGen": "false"` [src]. An option whose value changes generated code must say `"true"`, so that it enters the disk-cache key ([01](01-tree-build-config.md) I2). An option copied from a 2025 patch fails the build without this field.

### 3.5 Adding an IR op: `VXar` (`9d3c38866`, 12 Jul 2026)

"Lets us shave an instruction off on hardware that supports XAR. Closes #5730" [log]. Four files:
1. **`FEXCore/Source/Interface/IR/IR.json`** declares the op:
   - the signature line `"FPR = VXar OpSize:#RegisterSize, OpSize:#ElementSize, FPR:$LHS, FPR:$RHS, u8:$Rotate"`;
   - `Desc`, `DestSize`, `ElementSize`;
   - an `EmitValidation` that allows only 128- and 256-bit registers.

   The emitter `_VXar(...)` is generated from this ([03](03-ir-and-passes.md)).
2. **`FEXCore/Source/Interface/Core/JIT/VectorOps.cpp`** adds `DEF_OP(VXar)`:
   - it asserts SVE ("Host must support SVE to use {}") and checks the rotate range;
   - it handles three register cases: destination equal to the left source; destination equal to the right source, through `VTMP1` and a `movprfx`; or neither.
3. **`FEXCore/Source/Interface/Core/OpcodeDispatcher/Crypto.cpp`** uses the op only `if (CTX->HostFeatures.SupportsSVE128)`. The old path stays as the `else`.
4. **`unittests/InstructionCountCI/Crypto/H0F38_SVE128.json`** is a new listing whose `EnabledHostFeatures` are `CRYPTO` and `SVE128`, so the fast path's output is pinned on its own.

Lessons:
- An IR op that only some hosts can run is legal if every producer checks the feature and the JIT asserts it.
- Register aliasing between destination and sources is the JIT author's job. SVE's destructive forms make it visible here.

### 3.6 Changing an IR op's properties: guest loads kept (`4e1ad46b1`, 29 Oct 2026; merge `46acbde3c`, #6074)

The message explains the bug class completely [log]:
- the dead-flag pass removes nodes that have no uses and no side effects;
- a load that fed only a dead flag calculation went with it;
- "A load with an unused result is still observable because it can fault";
- HotSpot's C1 null checks rely on that fault.

The fix adds `"HasSideEffects": true` to the guest load ops in `IR.json` (`LoadMem`, `LoadMemTSO`, `VLoadVectorMasked`, `VLoadVectorGatherMasked`, `VLoadVectorElement`, `VLoadNonTemporal` and others), "as LoadMemPair already is". It adds a test that takes the fault through such a compare (`unittests/FEXLinuxTests/tests/signal/dead_flags_load_fault.cpp`). It also adds InstructionCountCI entries in `unittests/InstructionCountCI/FEXOpt/MultiInst.json` and its 32-bit and TSO variants, which "pin the surviving load". The companion `7cc50a399` regenerates the listings and the cache version.

Lesson: in a translator, "unused" is not "dead". Any op that can fault, or that is ordered with respect to other threads, must be marked so that passes keep it.

### 3.7 Changing code generation: SHUFPS with one source (`604f0188f` and `257703d10`, 25 Nov 2026; merge `2498816b3`, #6169)

`604f0188f` (author K1r0h) changes one lambda in `SHUFOpImpl` (`FEXCore/Source/Interface/Core/OpcodeDispatcher/Vector.cpp`). When both sources are the same register and the elements are 32-bit, it returns `Single128Bit4ByteVectorShuffle(LHS, LaneShuffle)`, as PSHUFD does, and it removes a TODO. The message gives the evidence that justified the change: counts of same-register SHUFPS in a real executable and the hot block they formed "under FEX on Android" [log].

`257703d10` is the mechanical half (109 files):
- `FormatVersion` goes up by one, and every JSON's `BinaryCacheVersion` follows, 47 to 48;
- the SHUFPS listings change, and new entries are added with comments such as "Broadcast element 2 … Matching sources make this PSHUFD" and `"ExpectedInstructionCount": 1`.

Then `b5a4954f2` (3.8) adds a behaviour test. A count test only proves the code is short, not that it is right.

**The procedure the tool enforces** (`Source/Tools/CodeSizeValidation/Main.cpp`) [src]:
- If listings change while the version stays, it prints: "InstcountCI results have changed but the FEXCore::DiskCache::FormatVersion hasn't been updated!" It then unlinks the update file, so that `instcountci_update_tests` cannot write it.
- If the version changes but a JSON was not regenerated, it says to "run `ninja instcountci_tests ; ninja instcountci_update_tests` and commit with `git commit -m "InstcountCI: Update"`".

How to read a listing and choose host features is in [10](10-testing-and-debugging.md) section 5. How to judge whether a change is worth making is in [07](07-code-cache-and-performance.md) section 10.

### 3.8 Adding an assembly test: single-source SHUFPS (`b5a4954f2`, 26 Nov 2026)

"For #6169, since we optimize this path it's good to have a test exercising it. Just throw a bunch of random data at the various shuffles and ensure the output is correct." [log] The test is `unittests/ASM/FEX_bugs/shufps_single_source.asm`, 336 lines:
- **The JSON header** gives `RegData` for `XMM0` to `XMM15` as four 64-bit words each (the YMM width) and `"HostFeatures": ["AVX"]`.
- **The body** loads sixteen YMM registers from a `.random_data` table, runs the shuffles, and stops at `hlt`.

Rules this shows, with the format in [10](10-testing-and-debugging.md) section 3:
- **Distinct data in every register,** so that a wrong lane or element is visible.
- **Expected values from real hardware.** The header's numbers are the output of the instruction on x86, not of FEX. A test generated by running FEX proves nothing [inferred: the harness compares against the header].
- **`HostFeatures` can hide the test.** A test whose features the machine lacks counts as a pass ([10](10-testing-and-debugging.md) section 4). An AVX test on a runner without AVX emulation proves nothing either.

### 3.9 A Windows-module fix: WOW64 syscall results (`07a51e7f6`, 20 Nov 2026)

"Supposedly these are supposed to only return NTSTATUS but I guess in some cases it can return garbage in the upper-bits. In particular the UnixCalls are a bit weird. Fixes #6145" [log].

The fix is in `WowSyscallHandler::HandleSyscallImpl` in `Source/Windows/WOW64/Module.cpp`:
- `ReturnRIP`, `ReturnRSP` and `ReturnRAX` change from `uint64_t` to `uint32_t`;
- the bridge-address comparisons become `static_cast<uint32_t>(reinterpret_cast<uintptr_t>(…))`;
- the results of `WineUnixCall` and `Wow64SystemServiceEx` are cast to `uint32_t` before they are written to the guest's `RAX`.

No test was added. The MinGW tests that would cover it are only built in CI, not run ([10](10-testing-and-debugging.md)).

Lessons:
- At the 32-bit boundary every value the host produces must be truncated or zero-extended **on purpose**. "Supposedly" in a message about a Windows API is a warning that the API's contract is weaker than its documentation.
- The fix is on main only, not in FEX-2611 ([11](11-bleeding-edge-2026.md) section 5).

### 3.10 A syscall fix: 32-bit `ftruncate` (`c7b6231cd`, 26 Feb 2026)

The problem, in the message: "We were passing through 32-bit signed values to the 64-bit handler, which isn't valid and we need to make sure to sign extend." The author also states the impact honestly: "I don't think this fixes anything because negative values aren't valid, but a negative could have been interpreted as a large positive" [log].

The changes:
- `ftruncate` moves out of `RegisterCommon` in `Source/Tools/LinuxEmulation/LinuxSyscalls/Syscalls/Passthrough.cpp`. It becomes a 64-bit-only passthrough (`REGISTER_SYSCALL_IMPL_X64`).
- A 32-bit handler in `Source/Tools/LinuxEmulation/LinuxSyscalls/x32/FD.cpp` takes `compat_off_t length` and calls the host with `static_cast<int64_t>(length)`.

Lesson: a passthrough shared by both bitnesses is correct only if every argument has the same width and signedness in both ABIs. The 2026 audit of 32-bit syscalls found many such cases (section 4, "Linux syscalls"; layer described in [08](08-linux-usermode.md) section 6).

## 4. A taxonomy of real fixes, 2025–2026

**Method.**
1. Take every non-merge commit from 1 Jan 2025 to the pin whose title contains "fix": 356.
2. Remove build, format, CI, typo, warning and test-only titles: 264 remain.
3. Sort 176 of those into the classes below, from their titles and, for the examples, their messages and diffs. The other 88 are tools, configuration, documentation and code-quality fixes outside these classes [log; classification by this file's author].

Counts are therefore a floor: fixes titled without "fix" are not counted, for example `059a623b4`, `4e1ad46b1`, `bfad5d692` and `2a76d3b15`.

| Class | Count | Examples | Lesson |
|---|---|---|---|
| Windows modules (context, syscalls, allocation, unix library) | 21 | `07a51e7f6` WOW64 results not truncated; `154ff43d7` ARM64EC allocations without TOP_DOWN put FEX's memory in the low 4 GB, and a game's LuaJIT ran out of memory; `a69539e58` wrong `RtlWaitOnAddress` signature caused "loops of segfaults that wine handled behind the scenes"; `71444c94b` threads killed holding FEX mutexes at `NtTerminateProcess` | Wine hides FEX's mistakes inside its own handlers, so a Windows bug often looks like slowness, not a crash |
| Operand size, prefixes, zero extension | 20 | `d0ec069dc` 32-bit cmpxchg zero-extension on success; `ca310cf81` LODS with address-size override ("careful with address size wraparound as usual"); `9fa322168` 16-bit LEAVE; `96d955e7b` decoder state not rolled back on error | Every operand-size and address-size combination is its own instruction; test the 16-bit and 32-bit forms, not only 64-bit |
| Linux syscalls and structures | 20 | `c7b6231cd` ftruncate sign extension; `37b143251` off-by-one in `get_thread_area` ("12, 13, and 14 are the only valid TLS areas"); `06b9e1390` alloca use-after-free in `RecvMMsg`; `86c492da1` thread stack never freed after `exit` | A passthrough is only right when both ABIs agree on width, sign and lifetime |
| Vector and SIMD semantics | 18 | `4564325bc` upper 128 bits not zeroed by VCVTPS2PH; `9f584c801` wrong source registers in the SVE256 scalar round; `6ebcf6545` f64→i32 precision loss on the non-SVE path; `b27506856` VEX float-compare predicates | Each host-feature path is a separate implementation with separate bugs; test with the features on and off |
| x87 | 15 | `58b5620f9` 80-bit loads read 128 bits in reduced precision; `93def4206` MMX registers not rotated by TOP; `3d92c1fb3` unordered comparisons; `e7a47a647` NaN propagation (reverted by `bc6295a78`) | x87 state is stack-relative; any code that saves, restores or aliases it must apply TOP |
| Caches and code buffers | 14 | `5cedbf9d3` invalidated iterators in LookupCache; `547135dc2` delinker branch distance "in insts not bytes"; `b49837f0c` disk-cache data race | Units and iterator lifetime in cache code fail only under load |
| JIT internals and register allocation | 13 | `734ab4429` SRA spilling corner case; `655102fc7` PDEP with overlapping operands; `7c42c7798` x18 not spilled under preserve_all, and ARM64EC definitions wrong; `9d18ecc5c` ProcessorID op met during multiblock discovery | Check every register-aliasing case and every ABI variant (ARM64EC differs) |
| Address space and allocators | 11 | `8da4e72d8` MAP_FIXED over-allocation corrupting a neighbour; `2cab87fbd` SHM stats and CallRet stack took 32-bit guest VA; `14a01eff7` wrong `fmt::format` meant glibc allocation | FEX's own allocations must never come from the guest's space, or through the guest's allocator |
| CPUID and host features | 11 | `00f8181c3` CPUID must act as an instruction fence ("common practice for games"); `849d60253` MIDR walk in `SetupHostHybridFlag()`; `65da98d64` ApicIdSize "was supposed to be ilog2" | What CPUID reports is behaviour, not information: games act on it |
| TSO, atomics and unaligned access | 8 | `6216f22cb` byte size in unaligned STLXR emulation; `0ccd38f59` LRCPC2 offset hidden in an assert; `84e127a63` TSO not enabled through the legacy Proton path | The fault-handler emulation of atomics is a second implementation of each atomic; test it with misaligned addresses |
| Self-modifying code and invalidation | 7 | `ad132267e` mmap syscalls from several threads raced SMC tracking; `573d0858a` ARM64EC inline SMC missed when two blocks share a page; `e97b18e24` reprotect before invalidate let a thread run stale code | Invalidate first, reprotect second, under the lock |
| Signals and thread state | 6 | `1fe17d55d` FP_XSTATE_MAGIC set without AVX could crash Wine's context saving in ntdll; `2edee2855` lost read-waiter wake in `WritePriorityMutex` (the message gives a five-step race); `6d8effbcc` guest frame management | Signal frames are read by other software (Wine, libc); every magic and size field must match what the kernel would write |
| Flag materialisation | 6 | `6646a5cc7` SHLD CF at the operand size; `eb6c050cf` initial PF; `635befb4c` BLSMSK and BLSR CF for 32-bit; `819dcee3a` wrong shift extracting NZCV | Flags fail at the edges: zero counts, counts equal to the width, 32-bit forms |
| Thunks | 6 | `b89ebd931` GL and Vulkan thunks shared a symbol and called each other's init; `d96e48e24` Vulkan proc-address lookup for XeSS | Two thunk libraries loaded in one process must not share symbols |

What the counts say about where to look first [inferred]:
- About 30 per cent of the classified fixes (52 of 176) are at the guest–host boundary: Windows modules, Linux syscalls, allocators.
- About a third (59) are in instruction semantics: operand size, vectors, x87, flags.
- On the phone's path the Windows class matters most. Its fixes are recent; 14 of its 21 are from May 2026 or later.

## 5. Checklist: a private FEX patch for the owner's build

**Not for upstream.** A patch made from this checklist stays in the owner's build. It is never sent to FEX, quoted in an issue as a proposed fix, or offered to the launcher's developers for upstreaming ([00-ai-rules](../00-ai-rules.md#fex)).

**Marking:**
- [ ] The patch header and commit message start with a line saying it is AI-written, private, and not for upstream, as [00-ai-rules](../00-ai-rules.md#fex) requires.
- [ ] The file name and the build's version string carry a private suffix, so that a log line from the phone shows which build ran. FEX's version comes from `git describe` unless `OVERRIDE_VERSION` is set ([01](01-tree-build-config.md) section 8).
- [ ] The base is named: the upstream tag or hash, and whether it is FEX-2611, FEX-2611.1 or main ([11](11-bleeding-edge-2026.md) section 5).

**Correctness:**
- [ ] The x86 rule is written in the message, with its source (the vendor manual section, or a measured result from real hardware). The model is 3.3's message.
- [ ] Every operand size, address size and prefix form the change touches is listed. Section 4's largest classes are exactly these.
- [ ] If the change adds a fast path, the producer checks the host feature, the JIT asserts it, and the old path stays as the fallback (3.5).
- [ ] If an op can fault or must stay ordered, its IR properties say so (3.6).
- [ ] Register aliasing between destination and sources is handled in each `DEF_OP` (3.5; section 4, JIT).
- [ ] At a 32-bit boundary (WOW64 or the x32 syscalls), widths are set on purpose (3.9, 3.10).
- [ ] If generated code changes, `FormatVersion` is bumped and the listings are regenerated (3.7). Otherwise the build's disk cache serves code from before the patch ([07](07-code-cache-and-performance.md) I2).
- [ ] A new option has `AffectsCodeGen` set correctly (3.4).

**Tests to run** (targets in [10](10-testing-and-debugging.md) "How to check"):
- [ ] `asm_tests` for the 64-bit and 32-bit forms touched, including a new `unittests/ASM/FEX_bugs/` test that fails without the patch;
- [ ] `instcountci_tests`, which must pass after regeneration and show only the intended listing changes in the diff;
- [ ] `fex_linux_tests_all` when the patch touches signals, faults or syscalls;
- [ ] for the Windows modules: both DLLs build with llvm-mingw (ARM64EC and WOW64) ([10](10-testing-and-debugging.md) section 12), the MinGW tests where they cover the area, then one run on the phone from a cool start, as this repository's working rules require.

**Upkeep:**
- [ ] The patch is rebased on every launcher update to a new FEX base. Before carrying it on, check whether upstream fixed the same thing differently (search `git log -S` for the symbol).

## 6. Checklist: the facts for an upstream bug report the owner writes

The owner writes the report. A session collects the facts and may confirm them with its own private test, but the report's text and any reproducer in it are the owner's ([00-ai-rules](../00-ai-rules.md#fex)). FEX's issue forms require a box saying the issue is not pasted LLM output ([10](10-testing-and-debugging.md) section 13, which also lists the form's fields).

**Facts to have ready:**
- [ ] **Which FEX.** Two facts:
  - the launcher's build name;
  - the upstream version it reports (`git describe` form, readable through CPUID leaf 0x40000001; [10](10-testing-and-debugging.md) section 13).

  Also whether the build carries downstream patches. The launcher's own build of FEX-2611 does ([11](11-bleeding-edge-2026.md) section 6), so first check whether upstream FEX-2611, FEX-2611.1 or main reproduces the fault.
- [ ] **Whether it is already fixed.** Check [11](11-bleeding-edge-2026.md) section 5 and the open issues of section 7 there. Several Windows fixes after FEX-2611 are not in the phone's build.
- [ ] **Which path.** ARM64EC (64-bit guest) or WOW64 (32-bit guest); Proton and Wine version; the GPU driver.
- [ ] **The switch that changes the result,** one at a time, with everything else fixed:
  - TSO (on or off) and multiblock;
  - x87 reduced precision;
  - disk cache and code cache off;
  - `VolatileMetadata`, which can only be switched off from FEX-2611.1 on.

  For each, state what changed.
- [ ] **The class** from section 4 that fits, with the evidence (a log line, a fault address, the instruction bytes at it).
- [ ] **The hardware.** SoC and CPU part as FEX names it ("Oryon-1" for Qualcomm part 0x001, `FEXCore/Source/Interface/Core/CPUID.cpp`), the Android version, and whether the phone was cool. A run that started at thermal status 2 or more is void under this repository's rules, so the report's run must start cool.
- [ ] **Logs with personal details removed,** as this repository's rules require: no account names, paths with user names, serials or time zones.
- [ ] **Nothing from the game in the report:** no binaries, dumps or code bytes beyond the few instruction bytes needed.

## Invariants

- **I1.** A code-generation change and its listing regeneration travel together, with a `FormatVersion` bump; `CodeSizeValidation` refuses one without the other (3.7) [src].
- **I2.** Every option in `Config.json.in` declares `AffectsCodeGen`; the generator asserts it (3.4) [src].
- **I3.** A JIT op that needs a host feature asserts it, and its producers check it (3.5) [log].
- **I4.** A guest memory access that can fault has side effects in the IR (3.6) [log].
- **I5.** No AI-written change goes to FEX upstream; the checklists in sections 5 and 6 keep private patches and upstream reports apart [src: `AGENTS.md`].

## Pitfalls

- **P1.** Binding a whole decoder row when the instruction occupies one ModRM encoding. Reserved neighbours then execute silently (`f256d97dd`, fixed by `bfad5d692`) [log].
- **P2.** Reusing a single-width flag helper for a double-width shift. The undefined range differs (`6646a5cc7`) [log].
- **P3.** Treating a load with no uses as dead. It can fault, and runtimes rely on that (`4e1ad46b1`) [log].
- **P4.** Regenerating instruction counts without reading the diff of the listings. `instcountci_update_tests` accepts any output once the version is bumped [inferred from 3.7].
- **P5.** Writing a test's expected values by running FEX. The harness then checks FEX against itself [inferred].
- **P6.** A `HostFeatures` line that the test machine lacks makes the test pass without running ([10](10-testing-and-debugging.md) section 4).
- **P7.** Passing 64-bit host results straight into 32-bit guest registers (`07a51e7f6`) or 32-bit guest arguments straight to 64-bit host calls (`c7b6231cd`) [log].
- **P8.** Reprotecting code memory before invalidating it (`e97b18e24`) [log].
- **P9.** Porting a 2025 private patch to the pin without the `AffectsCodeGen` field or the post-November synchronous-fault path ([11](11-bleeding-edge-2026.md) section 5). It may build and still be wrong [inferred].

## How to change it

To add a walk-through:
1. Pick a recent commit whose pull request contains the change, its test and its listing update.
2. Read all of it with `git show`.
3. Write the files in reading order, the rule from the message, and the lesson.

To refresh section 4:
1. `git log --since=<date> --no-merges --format='%h %ad %an | %s' | grep -i fix`.
2. Remove noise with the same filter, then re-sort and count.
3. Keep the method paragraph honest about what is not counted.

## How to check

- Every hash here was printed by `git show` in the pinned tree: `git show -s --format='%h %ad %s' <hash>`.
- The excerpt in 3.3 matches `FEXCore/Source/Interface/Core/OpcodeDispatcher/Flags.cpp` at the pin; the messages quoted in 3.7 are in `Source/Tools/CodeSizeValidation/Main.cpp`.
- The test files named in section 3 exist at the pin: `unittests/ASM/FEX_bugs/SHLD_CF.asm`, `unittests/ASM/FEX_bugs/shufps_single_source.asm`, `unittests/FEXLinuxTests/tests/signal/dead_flags_load_fault.cpp`, `unittests/FEXLinuxTests/tests/signal/invalid_group_7_row5.cpp`, `unittests/ASM/Secondary/07_XX_05.asm`.

## In flux at the pin

- The synchronous-fault path (November 2026) changes how fault tests end ([10](10-testing-and-debugging.md)).
- MinGW tests for the Windows modules are new and only build-tested in CI, so section 3.9's "no test" may change.
- The x87 classes in section 4 have open pull requests ([11](11-bleeding-edge-2026.md) section 7).

## Terms

- **InstructionCountCI (instcount):** JSON listings of the exact ARM64 code per x86 instruction and host-feature set.
- **`FormatVersion` / `BinaryCacheVersion`:** the disk-cache format number, and its copy in each listing.
- **`unittests/ASM/FEX_bugs/`:** the folder of regression tests named after the bug.
- **Private patch:** a change for the owner's build only, marked as AI-written and not for upstream.
- **SRA:** static register allocation, the fixed mapping of x86 registers to ARM64 registers ([04](04-arm64-jit-backend.md)).

## Not covered

- Review culture (who reviews what, typical requests). Pull-request discussions were not read.
- Fix commits before 2025, and fixes in ThunkLibs' generator beyond the examples.
- A walk-through of a thunk or a new library forwarding; [08](08-linux-usermode.md) section 10 covers the mechanism.

<!-- anchors-ignore: HIDEHYBRID UNIMPLEMENTED_INST HostFeatures.Supports XMM0 XMM15 FP_XSTATE_MAGIC TOP_DOWN RAX R12 R15 | config macro names built at compile time, enum values, register names in test headers, and Windows and kernel names quoted from commit messages -->

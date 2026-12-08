# FEX in 2026: what landed, what is open, and what a FEX-2611 build lacks

> **Project:** FEX · **Pin:** `efe2bb7c6373` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#fex)
> **FEX's rule:** FEX accepts no AI-written code (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, added in May 2026). This file exists to understand where FEX is heading and which statements in this folder hold for which build; a patch written from it is for the owner's private builds only and never goes upstream.
> **Read this when:** you need to know whether a fix or a behaviour is in the FEX build the phone runs; you are about to read a 2026 commit and want its context; you want to know whose commits to study for an area; or you are judging an open pull request or issue that touches Wine ARM64EC on a Snapdragon 8 Elite.
> **Read first:** [01](01-tree-build-config.md) section 8 for how releases are made and versioned; [10](10-testing-and-debugging.md) section 12 for bisecting between releases. Themes here link to the file that explains the mechanism: [07](07-code-cache-and-performance.md) (caches), [09](09-wine-arm64ec-and-wow64.md) (Wine modules), [05](05-flags-x87-and-vectors.md) (x87 and vectors), [04](04-arm64-jit-backend.md) (back end), [08](08-linux-usermode.md) (Linux user mode).
> **Covers:** the pinned tree's history from FEX-2512 (5 Dec 2025) to the pin, read with `git log`, `git show` and the release tags' own messages; the open pull requests and issues on GitHub as read on 3 Dec 2026; public pages about the launcher's FEX build.

## 1. The model in one screen

- **FEX releases monthly, from main.** A tag `FEX-YYMM` marks a main commit; `Scripts/generate_release.sh` writes the change list into the tag message, one line per merged pull request, grouped by the prefix of its title [src]. Reading `git cat-file -p FEX-2611` gives the official notes, with merge hashes. FEX-2605 is a **lightweight** tag (`git cat-file -t FEX-2605` prints `commit`), so its notes are not in git [log].
- **2026 had nine monthly tags and two point releases.** There is no FEX-2602 or FEX-2606. FEX-2609.1 and FEX-2611.1 sit on side branches, not on main (detail in [01](01-tree-build-config.md) section 8).
- **The pin is FEX-2611 plus 149 commits** (`git rev-list --count FEX-2611..HEAD`): 96 ordinary commits and 53 merges [log]. Section 5 lists what they changed. The phone's launcher ships its own build of FEX-2611 (section 6), so anything in section 5 may be missing on the phone.
- **The year's five big movements:**
  1. Caching compiled code to disk. First the AOT code cache with image tracking (December to July), then the disk cache (August to November, on by default under Steam since September).
  2. Rebuilding the Windows side around Wine's unix-library mechanism.
  3. x87 accuracy work, alongside faster reduced-precision paths.
  4. SVE256 and AVX work, plus the newest x86 extensions (AVX-VNNI, AVX-NE-CONVERT, AVX-IFMA).
  5. Synchronous faults reworked in November, so that the core no longer takes a host fault for them.
- **The pace.** Commits dated 2026: 1191 ordinary commits and 727 merges, by 48 authors [log: `git log --since=2026-01-01 --no-merges`]. Two people wrote 743 of the 1191, counting LC's two names as one (section 8).
- **The AI rule is from May 2026.** `8c85096f9` (22 May) added `AGENTS.md`, `CLAUDE.md` and `CONTRIBUTING.md` with one line each; merge `83f325de0` (#5519). The wording is in [00-ai-rules](../00-ai-rules.md#fex) [log].

## 2. Map

| What | Where | How to read it |
|---|---|---|
| Release notes | Tag messages | `git cat-file -p FEX-2611` (annotated tags only) |
| Release process | `docs/ReleaseProcess.md`, `Scripts/generate_release.sh` | [01](01-tree-build-config.md) section 8 |
| Merged pull requests per release | Merge commits on main | `git log --merges --first-parent --format='%h %ad %s' FEX-2610..FEX-2611` |
| Commits per area | Paths | `git log --since=2026-01-01 --no-merges --format=%an -- <path> \| sort \| uniq -c` |
| Point-release contents | Side branches | `git log FEX-2611..FEX-2611.1` |
| Open work | GitHub pull requests and issues | [web] pages in section 7 |
| Disk-cache format version | `FEXCore/Source/Interface/Core/DiskCache.h` (`FormatVersion`) | 52 at the pin [src] |

Commit counts per release range (ordinary commits, then merged pull requests; `git rev-list --count --no-merges A..B` and `git rev-list --count --merges A..B`) [log]:

| Range | Commits | PR merges | Tag date |
|---|---|---|---|
| FEX-2512..FEX-2601 | 150 | 76 | 7 Jan 2026 |
| FEX-2601..FEX-2603 | 144 | 100 | 4 Mar |
| FEX-2603..FEX-2604 | 81 | 48 | 9 Apr |
| FEX-2604..FEX-2605 | 59 | 38 | 8 May |
| FEX-2605..FEX-2607 | 198 | 123 | 2 Jul |
| FEX-2607..FEX-2608 | 190 | 141 | 4 Aug |
| FEX-2608..FEX-2609 | 160 | 97 | 7 Sep |
| FEX-2609..FEX-2610 | 113 | 55 | 7 Oct |
| FEX-2610..FEX-2611 | 122 | 54 | 5 Nov |
| FEX-2611..pin | 96 | 53 | (2 Dec) |

## 3. What landed in 2026, by theme

Each theme names the commits to read first. Merge hashes are the ones the release notes print; the mechanisms are explained in the linked files, not here.

### 3.1 The AOT code cache and image tracking (December 2025 to August 2026)

What it means today: a Windows image's code can be compiled ahead of time by `FEXOfflineCompiler`, keyed and relocated per loaded image, and loaded lazily ([07](07-code-cache-and-performance.md) section 5).
- Loading, generation and validation: `ec6767060` (#5111, cache loading), `eb425fe64` (#5127, automatic generation), `93f6a8cb4` (#5130, runtime validation), `fef1993dd` (#5123, guest relocations) [log].
- Windows image tracking: `dc764db35` (#5129, ImageTracker), `c54dfd9ed` (#5176, code maps), `a3779be9e` (#5185, load AOT images) [log].
- Relocations for ELF and lazy loading: `83601055d` (#5368), `bb0d142a6` (#5441) [log].
- Targeting the Wine modules: `08ed4fb98` (#5546, WOW64 and ARM64EC in `FEXOfflineCompiler`), `4a091df8c` (#5672, mixed WoW64/ARM64EC), `aff3fcf76` (#5658, mark executable memory as EC code), `57ca49dc5` (#5501), `db9414a75` (#5655) [log].
- Code-buffer sizing: `ca2bdbca1` (#5319, a larger buffer when caching), `0467d523c` (#5759) [log].
- The WOW64 part is still open upstream: #6072 (section 7).

### 3.2 The disk cache (August to November 2026)

What it means today: compiled blocks, including code in anonymous memory (not backed by a file), are stored on disk by a low-priority writer thread and found again by a content key ([07](07-code-cache-and-performance.md) section 4). The disk cache is off by default in `Config.json.in` (`DiskCache` false) but **on in the Steam template** (`Source/Steam/ConfigTemplate.json`, from `0df84d384`, #5995, 28 Sep) [src].
- Start: `f50279a2e` (#5832, 20 Aug), `b2b6b263b` (#5835, store on a work-queue thread), `fd180a16d` (#5861, memory-mapped reads) [log].
- Anonymous code: `e010e8adf` (#5897), `566a5e266` (#5934, several entries per key) [log].
- Upkeep: `d3dcc740b` (#5989, pruning), `72b2ff88a` (#5987, key strategy), `06b7f3b23` (#5970, memory buffer), `d2b6e371e` (#6008, file identity from GNU build-id) [log].
- Fixes: `eef303f69` (#6033, a race on the data blob), `e67bbd3ec` (#6105, SVE and AVX moved from the host-feature hash to the process hash) [log].
- 27 of the 35 2026 commits to `FEXCore/Source/Interface/Core/DiskCache.cpp` are by one author (section 8).

### 3.3 ARM64EC and WOW64

What it means today: the two Wine DLLs now talk to Wine's Unix side through a FEX unix library. Suspension, exceptions and synchronous faults were rebuilt. WOW64 gained AVX after FEX-2611 ([09](09-wine-arm64ec-and-wow64.md)).
- **Locking and suspension:**
  - `a25d90de8` (#5199, lock the JIT context and block suspend during context operations);
  - `0695249fc` (#5413, suspend doorbell inverted and moved out of the hot path);
  - `71d4e2c32` (#5660, spin on an atomic with WFE);
  - `f18599d09` (#5943, CHPEv2 for suspend and exceptions) [log].
- **Memory:**
  - `d592e2afb` (#5197, RWX memory), `cb7de45b4` (#5190, invalidate freed code after the free syscall);
  - `7ff2069e6` (#5539, allocations missing TOP_DOWN);
  - `f5efdac2e` (#5423, WOW64 with DEP disabled);
  - `be66e03d6` (#6139, after FEX-2611: reserve-only allocations no longer tracked) [log].
- **The unix library:**
  - `fe4d2bc6c` (#5611), `78832cc0d` (#5612), `24da43f82` (#5613, hardware TSO through it), `32b96c259` (#5623), `44e24c9e6` (#5637);
  - `51c241d1f` (#5881, the old non-unixlib path removed, 30 Aug);
  - `ebe7342d1` (#5677, TSO through the legacy Proton path) [log].
- **Syscalls and exceptions:**
  - `063af711a` (#5869, frame ESP and EIP updated before unlocking for a syscall);
  - `310c2504f` (#5930, guest exceptions raised with NtRaiseException);
  - `c1e9d1980` (#5836) and `f42dc7197` (#5831): interrupts 3 and 0x2c;
  - `47be6ad72` (#5997, NT syscall numbers no longer hard-coded for ARM64EC);
  - `741e146fd` (#6039, synchronous faults skip the fault overhead on ARM64EC);
  - `94ff2b0c6` (#6021, a bounds check in `CheckCall`) [log].
- **Games and devices:**
  - `feae76fc4` (#5451, "Fixes crash in many games with SDL+Dualsense");
  - `1bfb3aefc` (#5485): the DLLs themselves set Turnip's `tu_override_uncached_as_cache_coherent`, so the variable does not leak into native ARM64 Wine games;
  - `4db2a98d7` (#5481, DCZID_EL0 queried so `clzero` works) [log].
- **Self-modifying code under Wine:** `ec63be402` (#5925, behaviour around SMC and NtReadFile) [log]. Issue #6185 (section 7) is a newer case of the same interaction.

### 3.4 TSO and volatile metadata

What it means today: per-image TSO relaxation comes from the PE's volatile metadata and from the `ExtendedVolatileMetadata` option ([06](06-memory-model-tso-smc-signals.md), [09](09-wine-arm64ec-and-wow64.md) section 7).
- `ed724a61a` (#5498): image IDs as an extended-volatile-metadata key [log].
- `852e93aa7` (1 Jun, in FEX-2608): an invalid-iterator dereference in `GenerateIR`'s TSO check fixed [log]. The check at the pin relaxes a block only if the block lies in `ForceTSOValidRanges` **and** an entry of `ForceTSOInstructions` falls inside the block (`FEXCore/Source/Interface/Core/Core.cpp`) [src]. So the ranges of an option entry, which are merged into the same lists as the image's own PE metadata (`ImageTracker::HandleImageMap()`), relax only blocks that also contain a listed instruction: in an image without PE volatile metadata a range-only or module-only entry changes nothing [src]. Open PR #6150 makes the same point; it is section 9's first watch item [web].
- `feee41a76` (5 Nov): the `VolatileMetadata` switch was wired up. Before it "you couldn't turn off an application's volatile metadata for testing" (`Source/Windows/Common/ImageTracker.cpp`). It is in FEX-2611.1 as `0ec72ac1a`, not in FEX-2611 [log].
- `788959a98` (27 Apr): FIST operations avoid TSO on general registers [log].
- `38cbd2aeb` (15 Jul) and `8a4982383` (12 May): `FEXGetConfig` gained options that print the host's TSO-relevant facts [log].
- `201bb7398` (26 Jun): hardware TSO through the unix library, with a fallback path [log].

### 3.5 x87

What it means today: two engines. The default 80-bit soft-float engine became more exact; the reduced-precision (64-bit) engine got inline JIT versions of the transcendental helpers ([05](05-flags-x87-and-vectors.md) section 5).
- **Reduced precision, inlined** (Paulo Matos): `42291540a` (#5343, sin, cos, tan), `d41d52b88` (#5419, FSCALE, F2XM1), `deed99e7a` (#5425, ATAN, FYL2X), `0d7289048` (#5432, FPREM, FPREM1), `3d593ce87` (#5626, FYL2X re-optimised) [log].
- **Soft-float conversions:** `36ec090ee` (#5300) inlines integer and float to extF80 conversions [log].
- **Decoding of undocumented aliases:** `8230b5faf` (#5289), `4c49036b8` (#5332), `1cec20063` (#5333), `3c4de5967` (#5334) [log].
- **Exactness fixes:**
  - FXTRACT, FSCALE and FIST: `8ab00758b` (#5448), `e91bda776` (#5447), `9db211ac9` (#5446);
  - flags and tag word: `2a76d3b15` (#5809, FCOMI clears OF, SF, AF), `a454845ff` (#5909), `7052f9149` (#5919), `cfef3d2cb` (#5892), `511c45c4c` (#5886);
  - `7325cb09b` (#6002, full FXAM) [log].
- **FIP**, the x87 last-instruction pointer: `710195aed` (#6061) and `1c4f04b71` (#6062), off by default ([05](05-flags-x87-and-vectors.md)) [log].
- **Still open:** five x87 pull requests and several x87 issues (section 7).

### 3.6 Vectors, SVE and new x86 extensions

- **SVE256 correctness for SSE.** A series in June 2026 makes SSE instructions keep the upper half of 256-bit registers when SVE256 is in use (titles "[SVE256] Handle SSE insertions for …", #5555 to #5587; for example `9d5494d9f`, #5555). It is followed by `5f2455c50` (#5665, 256-bit blends) and `17e563766` (#5650, 256-bit AES) [log]. This path runs only on hosts with 256-bit SVE vectors. Whether the phone's cores report SVE at all was not read: the `Features` line of `/proc/cpuinfo` or `FEXGetConfig`'s output would show it [lead].
- **AVX on 128-bit pairs.** VPERMQ special cases such as `ec1b24d05` (#5603), and many move reductions [log].
- **New extensions:**
  - `4b652eb91` (#5947, AVX-VNNI), `3b7daa5e8` (#6048, AVX-NE-CONVERT);
  - after FEX-2611: `fa9dac95e` (#6058, AVX-VNNI-INT8/16, with SVE dot-product paths `61433d12d` and `6b7063bbf`) and `f243eeece` (#6190, AVX-IFMA) [log].
- **Peepholes and inlining:**
  - `e2f973fe9` (#5981, PCMPxSTRx inline), `524a37c7a` (#6077, SHA256), `cfc74fe80` (#6140, SHA1);
  - `2498816b3` (#6169): SHUFPS with matching sources lowered as PSHUFD, by K1r0h (the author of the out-of-tree "lazy AFP" build that this repository's research reports mention);
  - `24987bed7` (#6047, 128-bit division inline) [log].
- **Host features:** FEAT_MOPS detection and use, `a17d7ce6b` (#5351) and `68480f6e4` (#5356). `c0724d904` (#5317) lets the JIT avoid spilling the flags [log].

### 3.7 Memory use

- **The allocator.**
  - `57504f235` (#5236, February): FEX's own allocator switched from jemalloc to rpmalloc. `External/jemalloc_glibc` stays, for the Linux glibc allocator replacement (`ENABLE_JEMALLOC_GLIBC_ALLOC` in `CMakeLists.txt`) [log; src].
  - `5285020de` (#6037, October): rpmalloc memory committed on demand because of RLIMIT_DATA [log].
- **The block caches.** `957c1fc42` (#5357, March) made `DynamicL1Cache` and `DisableL2Cache` default to true. Both option texts say "Saving memory" and "Can potentially introduce more stutters" [log; src].
- **Huge pages and dumps.** `afc724891` (#5347): transparent huge pages on JIT buffers. `53702f989` (#5362): THP disabled on other key allocations. `670fd19d3` (#5486): large unmapped regions marked DONTDUMP [log].
- **The shared code-buffer manager:**
  - `f3ab82a73` (#5823), `bc69693b6` (#5834);
  - lock-free bitset and segmented bitmap allocators: `adea3e410` (#5793), `f386c62db` (#5815);
  - `fa9bbf081` (#5843, "ever shrinking JIT code buffer") [log].
- **Address space.** `aabddede8` (#5279, February): the 48-bit VA optimisation disabled. `2418bc1d0` (#6194, 1 Dec): 32-bit Linux guests no longer lose 8 MB of their low 4 GB to a jemalloc arena forced there (`503968891`; the 32-bit allocator is in [08](08-linux-usermode.md)) [log].

### 3.8 Threads and locks

- `ce9824a47` (#5161) fixed a rare dropped wake of a waiting reader in `WritePriorityMutex`. `51144c99a` (#5408) made the code-invalidation mutex a `WritePriorityMutex` [log]. Issue #6073 (open) reports an ARM64EC hang with that mutex stuck at "1 waiting writer" (section 7).
- `1b18f85e4` (#5211): the DRM file-descriptor cache became per thread (Linux) [log].
- `7469fdb0d` (#5781): multiblock error state isolated per block. `9377bac5e` (#5825): a deadlock when branching to the maximum 64-bit address prevented [log].
- `71444c94b` (13 Nov, after FEX-2611): a race on `NtTerminateProcess`. Wine sends SIGQUIT to every thread, threads die holding FEX mutexes, and survivors hang for ever [log].

### 3.9 CPU-specific work, Oryon included

- **`856fb1e63`**, "Snapdragon X2 Elite fixes" (19 Apr; merge `59755ec11`, #5426) [log]:
  - RNDRRS still broken on that CPU;
  - fault-granularity checks done with loads;
  - the "Oryon-3" product name added to CPUID ("Oryon-1", part 0x001, has been there since `5f0427c25`, 3 May 2024). Its message says "Oryon-3 being CPU PartID 2 isn't a mistake" and "No distinction between Oryon-1 and Oryon-2, both are partid 1".

  So FEX names any Qualcomm (implementer 0x51) part 0x001 core "Oryon-1" (`FEXCore/Source/Interface/Core/CPUID.cpp`) [src]. The errata and the `dc zva` choice that follow from this are in [07](07-code-cache-and-performance.md) section 11.
- **Random numbers.** `1405755a3` (#5968, Sep): a software fallback for RDRAND and RDSEED. `184c9522e` (#5935): 3DNow! re-enabled after its fixes [log]. Open PR #6195 would use the software fallback on Oryon for RDSEED only (section 7) [web].
- **Other CPUs:**
  - `c98cef0da` (#5506): `dc zva` used only on Ampere;
  - `217d039bb` (#5277): an option hides big.LITTLE from the guest (`HideHybrid`);
  - `6438a838c` (#5224, AmpereOneC), `805f44b8d` (#6050, Apple names);
  - `2f663db52`: `Scripts/aarch64_fit_native.py` classifies Oryon-1 and, since the compiler lacks Oryon-3, treats Oryon-3 as Oryon-1 [log].
- **Thread state on the host.** `eae8d219a` (#6087): TPIDRRO used as the CPU core index on Linux [log].

### 3.10 Debugging features in the core

- `d4c80d909` (#5422): developer single-stepping and read and write watching. `1bd3945dd` (#5577): single-step RIP ranges [log].
- `2b1082060` (#6045): debug-register instruction breakpoints. `c985199ed` (#6104, after FEX-2611): CPUID faulting [log].
- `28c486dad` (#5128): the Zydis disassembler for guest code [log].
- Use of these is in [10](10-testing-and-debugging.md).

### 3.11 Removals

What was removed, so that old notes and patches are read correctly:

| Removed | Commit | When |
|---|---|---|
| `CompileService` | `1efed7169` (#5479) | May |
| Legacy NOREPLACE handling in the allocators | `b77ddcf1a` (#5398) | Mar |
| Unused X11 libraries | `4618ca7b6` (#5325) | Feb |
| The `FEXInterpreter` binary (one `FEX` binary remains; [08](08-linux-usermode.md)) | `37265b109` (#5676) | Jul |
| The JIT detection string | `246463343` (#5776) | Jul |
| The old non-unixlib path on Windows | `51c241d1f` (#5881) | Aug |
| The syscall optimisation | `a6e74cdbe` (#5889) | Aug |
| Decoder subflags DST_RAX, SRC_RCX, SRC_RAX, DST_RDX | `2790f8994`, `f2e8f580a`, `82510eb45`, `3af19acdd` | Sep |
| `CONTEXT_ARM64_FEX_YMMSTATE` (Wine now has Windows-compatible flags) | `15f30601b` | Nov, after FEX-2611; released in FEX-2612 (4 Dec) |
| `ExitOnHLT` | `7f8486851` | Nov, after FEX-2611 |
| Backend-aware fault-based synchronous faults | `065ea01e1` (merge `0e911b1a7`, #6156) | Nov, after FEX-2611 |

## 4. The monthly releases

Notable merges per release, chosen from the tag notes and the merge log. "Linux" marks changes that do not reach the Wine DLLs.

**FEX-2601** (7 Jan):

| Area | Change | Merge |
|---|---|---|
| Code cache | Loading, automatic generation, runtime validation, guest relocations | `ec6767060`, `eb425fe64`, `93f6a8cb4`, `fef1993dd` |
| Windows | ImageTracker; AOT images loaded; code maps | `dc764db35`, `a3779be9e`, `c54dfd9ed` |
| WOW64 | JIT context locked during context operations | `a25d90de8` |
| Windows | RWX memory; freed code invalidated | `d592e2afb`, `cb7de45b4` |
| Windows | Cache directory under LOCALAPPDATA | `499970db6` |
| Decoder | REX decoded only at the right position | `c8d72eabe` |
| Locks | `WritePriorityMutex` dropped wake | `ce9824a47` |

**FEX-2603** (4 Mar):

| Area | Change | Merge |
|---|---|---|
| Memory | rpmalloc replaces jemalloc | `57504f235` |
| Memory | 48-bit VA optimisation disabled | `aabddede8` |
| Code cache | Larger code buffer when caching; validation of large binaries | `ca2bdbca1`, `8dfdfdf6e` |
| JIT | Avoid spilling CPU flags | `c0724d904` |
| Debug | Zydis disassembler | `28c486dad` |
| CPUID | Option to hide big.LITTLE | `217d039bb` |
| x87 | Undocumented alias decodings; inline soft-float conversions | `8230b5faf`, `4c49036b8`, `1cec20063`, `3c4de5967`, `36ec090ee` |
| AVX | VEX float compares fixed | `27dea3bc5` |
| Linux | binfmt_misc bug work-around; seccomp inheritance; personality inheritance | `bd72eb569`, `710ab4ae3`, `251a3baba` |

**FEX-2604** (9 Apr):

| Area | Change | Merge |
|---|---|---|
| Code cache | ELF relocations | `83601055d` |
| Memory | Dynamic L1 and disabled L2 by default; THP on JIT buffers, off elsewhere | `957c1fc42`, `afc724891`, `53702f989` |
| Host features | FEAT_MOPS | `a17d7ce6b`, `68480f6e4` |
| x87 | Inline sin, cos, tan for reduced precision | `42291540a` |
| ARM64EC | Suspend doorbell out of the hot path | `0695249fc` |
| Locks | Invalidation mutex becomes `WritePriorityMutex` | `51144c99a` |
| Windows | Virtual memory naming and THP control; regex app overrides finished | `5c34c574c`, `c6d2ce043` |
| Linux | MXCSR saved and restored on signals | `5b4a5969c` |

**FEX-2605** (8 May; lightweight tag, no notes in git):

| Area | Change | Merge |
|---|---|---|
| CPU | Snapdragon X2 Elite fixes, Oryon names | `59755ec11` |
| ARM64EC | SDL and DualSense crash | `feae76fc4` |
| Windows | Turnip variable set by the DLLs; DCZID_EL0 queried | `1bfb3aefc`, `4db2a98d7` |
| Code cache | Thunk wrapper loading order; FEXServer runs the offline compiler by absolute path | `7506cb4ea`, `e517f3259`, `e5f6a7d85` |
| x87 and SSE | FXTRACT, FSCALE, FIST fixes; MAXPS and MAXPD NaN and zero ties | `8ab00758b`, `e91bda776`, `9db211ac9`, `b1381fd3b` |
| Core | `CompileService` dropped | `1efed7169` |

**FEX-2607** (2 Jul):

| Area | Change | Merge |
|---|---|---|
| Project | The AI rule (22 May) | `83f325de0` |
| Code cache | Lazy loading; `FEXOfflineCompiler` targets WOW64 and ARM64EC; "process-all" | `bb0d142a6`, `08ed4fb98`, `cb018257c` |
| Windows | Unix library added, then hardware TSO and helpers through it | `fe4d2bc6c`, `78832cc0d`, `24da43f82`, `32b96c259`, `44e24c9e6` |
| WOW64 | DEP can be disabled; TOP_DOWN allocations; EC map lookup | `f5efdac2e`, `7ff2069e6`, `65b05fa8c` |
| Vectors | SVE256 SSE-insertion series; VPERMQ cases | `9d5494d9f` and the rest of #5555–#5587; `ec1b24d05` |
| Thunks (Linux) | CUDA forwarding | `e12bd2710` |
| Debug | Single-stepping and watchpoints | `d4c80d909` |
| Frontend | LOCK prefix handling; vsyscall page tracking | `d848cbbc0`, `e02953dc1` |
| CPU | `dc zva` only on Ampere | `c98cef0da` |
| TSO | Image IDs as extended volatile metadata key | `ed724a61a` |
| Linux | FEXServer socket path over 108 bytes | `1db45e2a7` |

**FEX-2608** (4 Aug):

| Area | Change | Merge |
|---|---|---|
| Linux | `FEXInterpreter` binary removed | `37265b109` |
| Code cache | Mixed WoW64 and ARM64EC; EC code marking; ImageTracker loading | `4a091df8c`, `aff3fcf76`, `57ca49dc5`, `db9414a75` |
| Windows | TSO through the legacy Proton path; WFE spin loop | `ebe7342d1`, `71d4e2c32` |
| Core | Multiblock error state per block; inactive JIT guard ranges; instruction-fetch faults first | `7469fdb0d`, `464ec9d0b`, `27315e33a` |
| Instructions | cmpxchg zero extension; PDEP operand overlap; 0x66-prefixed MOVD and CVTTSS2SI | `8a8827c98`, `21a968b84`, `3370d9af1`, `9306de79a` |
| Linux | A 32-bit syscall audit (examples: get_thread_area off by one, sendfile offset, select word count, msgrcv type) | `2af7c24e7`, `94ccfefa8`, `617a51871`, `9ff322eee` |
| JIT | JIT detection string removed | `246463343` |

**FEX-2609** (7 Sep; FEX-2609.1 on 21 Sep adds the Linux syscall-instruction fix `536722f59` off main):

| Area | Change | Merge |
|---|---|---|
| Disk cache | First implementation, work-queue store, mmap reads, anonymous code, several entries per key | `f50279a2e`, `b2b6b263b`, `fd180a16d`, `e010e8adf`, `566a5e266` |
| Code buffers | Shared buffer manager, lock-free allocators, the shrinking-buffer fix | `f3ab82a73`, `bc69693b6`, `adea3e410`, `f386c62db`, `fa9bbf081` |
| Config | Options annotated with whether they affect code generation; host-feature hashing | `8ccc8dab4`, `7614e4832` |
| Windows | Frame state before syscall unlock; NtRaiseException; interrupts 3 and 0x2c; SMC and NtReadFile | `063af711a`, `310c2504f`, `c1e9d1980`, `f42dc7197`, `ec63be402` |
| Removals | Syscall optimisation; old non-unixlib path | `a6e74cdbe`, `51c241d1f` |
| x87 and 3DNow! | FCOMI flags; tag-word fixes; C1; IE preserved; PF2ID, PFACC, PF2IW | `2a76d3b15`, `a454845ff`, `7052f9149`, `cfef3d2cb`, `511c45c4c`, `62c9c130c`, `fca23d88c`, `3a179a3a4` |

**FEX-2610** (7 Oct):

| Area | Change | Merge |
|---|---|---|
| Disk cache | On by default for Steam; pruning; key strategy; memory buffer; build-id | `0df84d384`, `d3dcc740b`, `72b2ff88a`, `06b7f3b23`, `d2b6e371e` |
| WOW64 and ARM64EC | CHPEv2 for suspend and exceptions; right CPU area at thread end; NT syscall numbers not hard-coded | `f18599d09`, `e320e1de7`, `47be6ad72` |
| JIT | Syscall and code-removal IR ops jump to the dispatcher | `64a6da9ae`, `37d83d937` |
| CPU | Software RDRAND/RDSEED; 3DNow! back | `1405755a3`, `184c9522e` |
| Instructions | AVX-VNNI; PCMPxSTRx inline; full FXAM | `4b652eb91`, `e2f973fe9`, `7325cb09b` |
| Decoder | Four subflags removed | `2790f8994`, `f2e8f580a`, `82510eb45`, `3af19acdd` |
| Linux | Syscall instruction fix (main twin of 2609.1's) | `794a11833` |

**FEX-2611** (5 Nov; FEX-2611.1 on 11 Nov, section 5):

| Area | Change | Merge |
|---|---|---|
| ARM64EC | Synchronous faults skip fault overhead; `CheckCall` bounds | `741e146fd`, `94ff2b0c6` |
| Frontend | Partial instruction-fault decoding; two-byte 0xBX decode | `1e463b040`, `8a3764ee1` |
| Host features | CPU features separated from process features | `4e2b509a4` |
| Dispatcher | Syscall return through the L1 lookup | `9eb5d92c0` |
| x87 | FIP | `710195aed`, `1c4f04b71` |
| Instructions | AVX-NE-CONVERT; SHA256 peephole; 128-bit division inline; SERIALIZE | `3b7daa5e8`, `524a37c7a`, `24987bed7`, `d7b8e1497` |
| IR | Guest loads with unused results kept (by the launcher's author) | `46acbde3c` |
| Debug | Debug-register instruction breakpoints | `2b1082060` |
| Memory | rpmalloc on demand for RLIMIT_DATA | `5285020de` |
| Linux | VmData tracking; SA_RESETHAND; EFAULT for stat of NULL; stale FEXServer sockets | `dab12ae78`, `fb925d6fc`, `e3c1c1e42`, `eff9f459d` |
| Disk cache | Data-blob race | `eef303f69` |

## 5. From FEX-2611 to the pin

**What a FEX-2611.1 build already has.** FEX-2611.1 (`4f9c1f1e3`, 11 Nov) cherry-picks six commits that main also has [log]:

| On 2611.1 | On main |
|---|---|
| `6c0dcff0c` | `36aec0d54` |
| `8f8c19f00` | (InstcountCI update) |
| `01bcd23c8` | `b9fc587ac` |
| `16233b3b6` | `cf2f831ad` |
| `0ec72ac1a` | `feee41a76` |
| `5e18ae0dd` | `9cf556baa` |

What they fix:
- the disk-cache hash (SVE and AVX moved to the process hash);
- a CPUID crash and a forced assert on Windows;
- the volatile-metadata switch;
- a FEXRootFSFetcher config fix.

Everything below is **missing from a build of FEX-2611 or FEX-2611.1**, by area [log].

**Windows modules (the phone's path):**
- `5009290f7` (13 Nov, Jacek Caban): WOW64 AVX support. 32-bit processes only.
- `5b5ac681f` (22 Nov): fault-free synchronous signals on WOW64, "just like arm64ec".
- `07a51e7f6`: incorrect zero extension of WOW64 syscall results ("Fixes #6145").
- `63ff922e7`: `int 0x81` for WOW64.
- `ba800514b`: reserve-only allocations no longer tracked, on both WOW64 and ARM64EC.
- `71444c94b`: the `NtTerminateProcess` race (section 3.8).
- `15f30601b`: the FEX-private YMM context flag removed. It relies on Wine's Windows-compatible context flags, so pairing a new FEX with an old Wine is a [lead] to check. It shipped in FEX-2612 (4 Dec 2026); GameNative's Wine still keys YMM state on the removed flag (`dlls/ntdll/unwind.h` of proton-11.0-3-20261203).

**Synchronous faults, core and Linux:**
- `42412a75d`: fault address set;
- `ff2e21451`: handler moved to the Linux frontend;
- `853ed068d`: test harness handler;
- `729e6b0d4`: a Linux test that "Does not currently pass on FEX";
- `7f8486851`: `ExitOnHLT` removed;
- `065ea01e1`: backend path removed, disk-cache version bumped.

Tests that stop at `hlt` depend on the new path ([10](10-testing-and-debugging.md)).

**Disk cache:**
- the format went to 52 [src: `DiskCache.h`] through `a5de9ccab` and `065ea01e1`, among others;
- a cache written by a 2611-based build is not reused by a pin build, and the reverse: `FormatVersion` is hashed into the machine-bucket name of the cache folder (`DiskCache::Init()` in `FEXCore/Source/Interface/Core/DiskCache.cpp`), and it is 42 at FEX-2611, 43 at FEX-2611.1 and 52 at the pin (`git show FEX-2611:FEXCore/Source/Interface/Core/DiskCache.h`) [src; log]. So FEX-2611 and FEX-2611.1 caches are not shared either.

**CPUID and host features:**
- `05293166c`: CPUID faulting;
- `9e860a852`: claims FRED;
- CPU-count and APIC-ID fixes: `eb7a9f233`, `65da98d64`;
- `f00813de7`: leaf 4 hidden when emulating AMD;
- `834c97656`: AVX flag moved;
- `505d2502e`: ARM ID registers exposed;
- `f56605b0f`: LSE2 size in `FEXGetConfig`.

What a guest reads from CPUID differs between a 2611 build and the pin.

**Instructions and code generation:**
- `059a623b4`: BSF and BSR with a REPNE prefix;
- `bfad5d692`: SERIALIZE decoding narrowed;
- `604f0188f`: SHUFPS as PSHUFD;
- `5f8b5d670`: SHA1 peepholes;
- `c87ff7d02`: MMX PUNPCKL memory operands;
- SVE changes: `2260710d9`, `13a712b09`, `a586bfdc2`;
- AVX-VNNI-INT: `fcd1998ef`, `61433d12d`, `6b7063bbf`, `e81fb8f2d`;
- AVX-IFMA: `491085737`, `2ba64baef`.

**JIT and dispatcher:**
- `dbbda7b2b`: IR ops that leave the JIT reset the stack, because the stack "was growing";
- `26d8ec55f`: single-step honoured on the L1 fast path after SYSCALL and CPUID;
- `df4cf6851`: the profiler uses the cycle counter directly.

**Linux user mode** (not on the phone's path):
- seccomp fixes `e62883e80` and `80caa9ec9`;
- guest frame management `6d8effbcc`;
- the 32-bit address-space fix `503968891`;
- `14a01eff7`: three files used the wrong `fmt::format`, so they allocated through glibc;
- `95b7bf0f5`: `select` removed from the loader.

**Steam and configuration:**
- `353f54f44` and `37530900c`: Steam application profiles;
- `130a6c0e7`: global config re-enabled under Steam;
- `e760431de`: config internals.

**Build, CI and tests:**
- `ca202400f`: an ARMv9.0 runner;
- `27d56b901`: SVE2.1 tests;
- `b3122bf31` and `1689f14ba`: YAML issue forms;
- `561384548`: a Nix flake;
- CMake changes `e1ae133dd` and `ef51c7b0d`;
- `55b5d9280`: the root-filesystem fetch script reads os-release.

Which statements in this folder this affects:
- [09](09-wine-arm64ec-and-wow64.md) on WOW64 AVX and synchronous signals;
- [04](04-arm64-jit-backend.md) on the synchronous-fault path;
- [07](07-code-cache-and-performance.md) on the cache format;
- [05](05-flags-x87-and-vectors.md) on CPUID;
- [10](10-testing-and-debugging.md) on the MinGW tests.

Each of those files marks the commit it depends on.

## 6. The launcher's own build of FEX-2611

The owner's launcher ships its own build of FEX-2611. This repository's research files name its build number differently. The newest are [`research/fps/04-gta-v-in-gamenative.md`](../../research/fps/04-gta-v-in-gamenative.md) and [`research/fps/notes/gtav-translation-stack.md`](../../research/fps/notes/gtav-translation-stack.md) (both 2 Dec 2026): read the number there, not here.

What public pages say (all read 3 Dec 2026):
- **The launcher's change of default** [web: https://github.com/utkarshdalal/GameNative/commit/c199d70, 2 Dec 2026]:
  - its pull request #2552 changes `DefaultVersion.java`'s FEXCORE string and adds a manifest entry;
  - the entry downloads a `.wcp` package from `downloads.gamenative.app`;
  - the manifest names no source repository.
- **A public fork exists** at https://github.com/utkarshdalal/FEX, marked "Forked from FEX-Emu/FEX". Its owner's profile says "Creator of GameNative" [web: https://github.com/utkarshdalal, read 3 Dec 2026]. The branch list shows:
  - `main` and `code-cache-wow64-fixes` (the head of open PR #6072);
  - `ir-keep-unused-guest-loads` (merged upstream as #6074, `46acbde3c`, in FEX-2611);
  - branches per old release, such as `FEX-2609_1` and `FEX-2605_skyline`.

  The list was last updated 28 and 29 Oct and has no 2611 branch [web: https://github.com/utkarshdalal/FEX/branches/all]. **Whether the shipped packages are built from this fork is a [lead]**: the package or its build log would show it.
- **How the build differs from upstream, in its author's words** [web: https://github.com/FEX-Emu/FEX/pull/6150, opened 22 Nov 2026]:
  - the numbers in that PR come "from our FEX-2611 based build carrying this same logic", meaning the `ExtendedVolatileMetadata` range change (section 9);
  - "that build also carries a downstream patch that fences plain loads before metadata-forced TSO loads; upstream doesn't have that";
  - `ImageTracker.cpp` "is only covered by our downstream CI on FEX-2611/2611.1".

  The PR speaks of "our" build used for device testing; that this is the build the launcher ships (FEX-2611 or FEX-2611.1 plus at least these two patches) is [inferred] from the author being the launcher's creator. Which base, and what else it carries, is a [lead].
- **The same author's upstream work:**
  - #6074, merged (`46acbde3c`): keeps guest loads whose only use was a dead flag calculation, because the load can fault and HotSpot relies on that fault for null checks (`4e1ad46b1`);
  - #6072 (code cache WOW64 fixes) and #6150, both open [log; web].

## 7. Open at the pin

Read on 3 Dec 2026. GitHub showed 16 open pull requests and 272 open issues [web: https://github.com/FEX-Emu/FEX/pulls, https://github.com/FEX-Emu/FEX/issues]. "Opened" is GitHub's date; the state is "open" for every row.

**All 16 open pull requests:**

| PR | Title | Opened | Why it matters |
|---|---|---|---|
| #6195 | Misc: Use software fallback on Oryon only for RDSEED | 1 Dec 2026 | Changes what an Oryon host reports for RDRAND |
| #6182 | OpcodeDispatcher: raise #DE (SIGFPE / X86_TRAPNO_DE) on DIV and IDIV zero/overflow | 28 Nov | Pairs with issue #6181 |
| #6150 | Windows: Make ExtendedVolatileMetadata ranges take effect without listed instructions | 22 Nov | Section 9, item 1 |
| #6083 | Fix X87 FIST overflow/nan check in reduced precision mode | 2 Nov | x87 |
| #6081 | FEXCore: compile a guest entry once when threads miss on it together | 1 Nov | Compile stalls with many threads |
| #6072 | Code cache wow64 fixes | 28 Oct | AOT cache for 32-bit Wine |
| #6040 | LookupCache: Commit backing memory on demand for RLIMIT_DATA | 16 Oct | Memory |
| #5873 | Try to honor mmap(address_hint, ..., MAP_32BIT) | 28 Aug | Linux |
| #5867 | Clear C1 for fcomi | 28 Aug | x87 |
| #5812 | POPF and PUSHF fail to preserve and clear specific flag bits | 7 Aug | Flags |
| #5532 | Steam Parse graphics provider root | 25 May | Steam |
| #5500 | CodeCache: Accept multiple threads in SaveData | 17 May | Code cache |
| #5177 | FEX: Switch serialization to use mmap instead of write | 29 Dec 2025 | Code cache |
| #5025 | Reimplementation of quiet and signalling nan propagation on x87 | 5 Nov 2025 | x87 |
| #4905 | x87: optimize fild/fist memcpy | 25 Sep 2025 | x87 |
| #4729 | Implement x87 invalid operation bit on F64 mode | 28 Jul 2025 | x87 reduced precision |

**Open issues that touch the phone's path, or show where the project is heading** (a selection of the 272):

| Issue | Title (shortened where long) | Opened |
|---|---|---|
| #6197 | [SMC checks] execute access violation at the entry of a called block when several threads execute code in executable pages (libwow64fex, ARM64) | 2 Dec 2026 |
| #6185 | [DIRT 5]: crash at startup, NtReadFile into a page write-protected for SMC tracking | 29 Nov |
| #6181 | div/idiv quotient overflow does not raise SIGFPE | 28 Nov |
| #6174 | FEX process killed by SIGTRAP … after POPF sets TF, when preceded by an SHLD m32 | 26 Nov |
| #6173 | RSQRTSS/VRSQRTSS of a negative value returns +NaN … instead of the x86 default NaN | 26 Nov |
| #6172 | VEX memory operand with SIB base=101, mod=00 and VEX.B=1 decoded as [r13+...] | 26 Nov |
| #6164 | ARM64EC: x64 debug-register (hardware execute breakpoint) support is disabled | 24 Nov |
| #6161 | Signal state: ExitFunctionLink leaves State.rip stale … | 24 Nov |
| #6141 | [Overwatch]: hang … partial instruction fetch fault …; disk cache store can fault on unreadable guest bytes | 19 Nov |
| #6135 | WOW64: guest write to a reserved, uncommitted page is retried for ever when DEP is disabled | 16 Nov |
| #6129 | Counter-Strike 1.6 (HLDS): FEXMem_BlockLinks memory continuously grows | 13 Nov |
| #6118 | [gta v]: [scripthockvdotnet] (ScriptHookVDotNet crashes on CLR start under Proton 11 ARM64EC, reported on a Snapdragon 7+ Gen 2 with a 2610 build) | 10 Nov |
| #6107 | Dark Souls II: … stutter from code invalidation on VirtualProtect of unchanged code (ARM64EC) | 7 Nov |
| #6098 | [PGA TOUR 2K25]: ARM64EC: access violation … or hang at course load (FEX-2607) | 4 Nov |
| #6078 | nested exception on signal stack with Wine/Proton on aarch64 (FEX 2610) | 1 Nov |
| #6073 | ARM64EC: thread churn hangs a process — `WritePriorityMutex` stays at "1 waiting writer" … | 28 Oct |
| #6071 | [DJMAX RESPECT V]: Black screen during startup; FEX_MAXINST=32 avoids failure | 28 Oct |
| #6041 | [Planet Zoo 2]: stack overflow from a recursive access violation in ntdll during exception dispatch (ARM64EC) | 18 Oct |
| #6023 | ARM64EC: the SMC write trap is visible to the guest through NtQueryVirtualMemory | 8 Oct |
| #6022 | Windows: per-instruction stepping through a rewritten RWX buffer costs a write fault and a recompile per step | 8 Oct |
| #6015 | [AION 2]: ARM64EC: misaligned x86 calls pass stack arguments one slot too early | 6 Oct |
| #6014 | .NET 6 (x64) CoreCLR JIT code hits "Invalid instruction in entry block" under ARM64EC FEX | 6 Oct |
| #5996 | DiskCache=1 causes steamwebhelper zygote crash loop when Steam is launched through FEXBash | 29 Sep |
| #5972 | Memory Model Issues with Unaligned Loads and Stores Implementation | 19 Sep |
| #5946 | Wine leaks non-canonical pointers to x86-64 processes | 10 Sep |
| #5920, #5908, #6167, #6168 | x87: empty-tag reads, FPREM C0/C1/C3, FSIN with large inputs, FPREM quotient bits | Sep–Nov |

The direction these show:
- the SMC and exception paths under ARM64EC (#6197, #6185, #6107, #6023, #6022, #6041);
- x87 exactness (the five x87 pull requests and four of the issues above);
- signal-state fidelity (#6160, #6161).

Several new reports are written very precisely, as root-cause analyses with a function name in the title, rather than as game reports.

## 8. Who works on what

Ordinary commits dated 2026 [log]. "LC" and "Lioncache" commit with the same address and are counted together. This is only a guide to whose commits to read.

| Author | 2026 commits | Read their commits for |
|---|---|---|
| Ryan Houdek | 481 | Everything; most of Windows, CPUID, X86Tables, Linux, synchronous faults, releases |
| LC (with Lioncache) | 262 | OpcodeDispatcher vectors, IR, x87 stack pass, SVE256, 32-bit syscall audits, assembly tests |
| Tony Wasserka | 74 | The AOT code cache, Linux emulation, thunks |
| Justin Becker | 60 | Instructions (AVX-VNNI, FXAM, RDRAND fallback), ARM64EC syscall stubs, peepholes |
| Simon Scherer | 57 | x87 and flag exactness, tests |
| Pierre-Loup A. Griffais | 44 | The disk cache |
| crueter | 31 | CI (`.github/`) |
| Billy Laws | 27 | ImageTracker, Windows code caching, x87 fixes |
| Jacek Caban | 26 | WOW64 and ARM64EC against Wine's interfaces |
| Paulo Matos | 19 | Reduced-precision x87 |
| Laine Taffin Altman | 10 | SVE2.1, AVX-VNNI-INT, AVX-IFMA |

By area, the top authors of 2026 commits (`git log --since=2026-01-01 --no-merges -- <path>`) [log]:

| Path | Commits | Top authors |
|---|---|---|
| `FEXCore/Source/Interface/Core/OpcodeDispatcher` | 158 | LC 90, Houdek 29, Scherer 11, Becker 11 |
| `FEXCore/Source/Interface/Core/JIT` | 109 | Houdek 37, LC 34, Becker 8 |
| `FEXCore/Source/Interface/IR` | 81 | LC 39, Houdek 16 |
| `FEXCore/Source/Interface/Core/X86Tables` | 70 | Houdek 42, LC 13 |
| `Source/Windows` | 116 | Houdek 51, Caban 19, Laws 12, Wasserka 8 |
| `Source/Tools/LinuxEmulation` | 108 | Houdek 41, LC 30, Wasserka 18 |
| `FEXCore/Source/Interface/Core/DiskCache.cpp` | 35 | Griffais 27, Houdek 8 |
| `FEXCore/Source/Interface/Core/CodeCache.cpp` | 32 | Wasserka 13, Houdek 11, Griffais 6 |
| `unittests/InstructionCountCI` | 164 | LC 53, Houdek 51, Becker 22 |
| `unittests/ASM` | 140 | LC 63, Houdek 25, Scherer 20 |
| `ThunkLibs` | 17 | Wasserka 6 |

Merges are mostly by two maintainers (429 and 272 of 727) [log]. Authors with only a few commits land real fixes too; examples:
- the TF single-step fix `26d8ec55f`;
- the seccomp fixes `80caa9ec9` and `e62883e80`;
- the SHUFPS lowering `604f0188f`;
- the IR load fix `4e1ad46b1`.

## 9. What to watch on the phone's path

Wine ARM64EC (64-bit games) and WOW64 (32-bit) on a Snapdragon 8 Elite.

1. **Per-module TSO exemptions may do nothing.** This repository's GTA V notes list `ExtendedVolatileMetadata` with module ranges as a narrower alternative to TSO off.
   - At the pin, `GenerateIR` relaxes a block only if a listed instruction falls inside it [src: `FEXCore/Source/Interface/Core/Core.cpp`]. An entry's ranges are merged with the image's own PE metadata, so in a module without PE volatile metadata a range-only or module-only entry changes nothing; in one with it, the entry can relax unlisted instructions only in blocks that hold a listed one [src: `ImageTracker::HandleImageMap()`, `ApplyFEXExtendedVolatileMetadata()`].
   - PR #6150 says that range-only entries are therefore "parsed and then silently ignored" since FEX-2608 [web, read 3 Dec 2026].
   - The PR's author says their FEX-2611-based build carries a fix for this; that the launcher ships it is [inferred] (section 6). Upstream FEX-2611 does not.

   So a result with this option depends on which build ran it.
2. **The volatile-metadata switch.** `VolatileMetadata` cannot be turned off on FEX-2611; it can on FEX-2611.1 (`0ec72ac1a`) [log]. An A/B of "metadata off" on a 2611 build measures nothing.
3. **Synchronous faults and the cache version.** The November rework (`5b5ac681f`, `065ea01e1`) is on main only and changes the disk-cache format. A launcher build based on a later FEX starts with an empty disk cache, because pruning deletes the old format's folder at the first start ([07](07-code-cache-and-performance.md) P3) [inferred].
4. **SMC under Wine.** The open issues #6197, #6185, #6107, #6023 and #6022 are about how the Windows side traps writes to code. Games that patch their own code (DRM, anti-cheat, .NET JITs: #6014, #6118) are where FEX under Wine fails most visibly at the pin [inferred from the issue list].
5. **Lock hangs.** #6073 (`WritePriorityMutex`) and the `NtTerminateProcess` race (`71444c94b`, not in 2611) both show up as hangs at exit or under thread churn.
6. **Random numbers on Oryon.** At the pin, Qualcomm part 0x001 and 0x002 hosts report no RDRAND or RDSEED unless `SoftwareRNG` is on (`Source/Common/HostFeatures.cpp`; [07](07-code-cache-and-performance.md) section 11). That the phone's cores report part 0x001 was not read from the phone (`856fb1e63` says Oryon-2 also reports part 1) [lead: the `CPU part` line of the phone's `/proc/cpuinfo`]. #6195 would change that for RDSEED. A game that requires RDRAND behaves differently with this option.
7. **Memory.** The rpmalloc on-demand commit (`5285020de`, in 2611) and the open #6040 both concern RLIMIT_DATA. The L1 and L2 cache defaults trade memory for stutter (`957c1fc42`). Both matter on a 16 GB phone that also runs the GPU driver and Wine [inferred].
8. **New FEX releases.** No FEX-2612 tag existed at the pin, and none was in the release feed on 2 Dec (per `research/fps/notes/gtav-translation-stack.md`). When it appears, sections 5 and 6 decide what the launcher gains by moving to it.

## Invariants

- **I1.** A monthly tag is a main commit; a point release is not. `git describe` on main never shows `.1` releases, and a fix in a `.1` has a different hash on main (section 5's table) [log].
- **I2.** A change to generated code bumps `FormatVersion` in `FEXCore/Source/Interface/Core/DiskCache.h`, and every InstCountCI JSON records it as `BinaryCacheVersion` (since merge `e17fdf9e9`, #5882). `CodeSizeValidation` fails when the listings change, and in update mode refuses to write new listings while the number is unchanged (`Source/Tools/CodeSizeValidation/Main.cpp`). Examples: `065ea01e1`, `a5de9ccab`, `7cc50a399` [log; src]. So cache compatibility between two builds can be read from that one number, as far as the listed instructions catch the change ([07](07-code-cache-and-performance.md) I2).
- **I3.** The release notes list merges by title prefix. A change appears under the area its title names, not the area it touches (FEX-2611's notes, section 2) [log].
- **I4.** FEX accepts no AI-written code (`AGENTS.md`, `CONTRIBUTING.md`, since `8c85096f9`). Nothing in this folder changes that [src].

## Pitfalls

- **P1.** Assuming a fix in a FEX-2611.1 changelog is in FEX-2611. The `.1` notes are just "FEX Release FEX-2611.1"; the content is only visible with `git log FEX-2611..FEX-2611.1` [log].
- **P2.** Reading FEX-2605's notes with `git cat-file`. The tag is lightweight, so the command prints a commit. Use the merge log [log].
- **P3.** Citing a commit by its non-merge hash when the release notes give the merge hash, or the reverse. Both are valid. Search for both (`git log --ancestry-path --merges --reverse --format='%h %s' <commit>..HEAD | head -1` printed the right merge for `4e1ad46b1` and `856fb1e63`) [log].
- **P4.** Trusting an option's existence as proof that it works. `VolatileMetadata` was not wired on Windows until `feee41a76`. Range-only `ExtendedVolatileMetadata` entries pass through parsing and, in an image without PE volatile metadata, change nothing at the pin (section 3.4) [log; src; web].
- **P5.** Comparing timings across builds with caches on. The disk-cache format changed at least twice after FEX-2611 [log].
- **P6.** Treating the SVE256 work as relevant to a host without 256-bit SVE. Those paths are chosen only when the host's SVE vectors are 256 bits wide [inferred from the name and section 3.6].

## How to change it

To refresh this file for a new pin:
1. Run `git tag --sort=creatordate | tail`, then `git cat-file -t` on each new tag (annotated or lightweight).
2. For each new range, run `git rev-list --count --no-merges A..B` and `git log --merges --first-parent --format='%h %ad %s' A..B`.
3. Check point releases with `git log TAG..TAG.1`.
4. Re-run the author counts.
5. Re-read the pull-request and issue lists on GitHub and date them.
6. Re-check section 6 against the launcher's newest default and the fork's branch list.

## How to check

- Every hash here was printed by `git show` in the pinned tree. Recheck one with `git show -s --format='%h %ad %s' <hash>`.
- Counts: the commands in section 2.
- Web rows: open the address. GitHub states change; the date of reading is part of each claim.

## In flux at the pin

- The synchronous-fault rework, WOW64 AVX, and CPUID changes from November (section 5).
- The disk cache's keying and format (version 52) [src].
- The open TSO-range PR #6150 and code-cache WOW64 PR #6072, both from the launcher's author [web].
- x87: five open PRs and many open issues.
- MinGW tests for the Windows side, new since November ([10](10-testing-and-debugging.md)).

## Terms

- **Monthly tag:** `FEX-YYMM` on main. **Point release:** `FEX-YYMM.N` on a side branch.
- **Merge hash:** the hash the release notes cite. **Non-merge hash:** the commit inside a pull request.
- **AOT code cache:** code compiled ahead of time by `FEXOfflineCompiler` per image. **Disk cache:** blocks saved at run time and keyed by content ([07](07-code-cache-and-performance.md)).
- **Volatile metadata:** a PE image's list of memory accesses that need ordering, and of the code ranges the list covers. Inside those ranges unlisted accesses can run without TSO (at the pin, only in blocks that contain a listed access).
- **SVE256:** the code paths for hosts whose SVE vectors are 256 bits wide.
- **Synchronous fault:** a fault raised by the guest instruction itself (for example `int3` or `ud2`), delivered without the host fault since November 2026.

## Not covered

- GitHub release pages and FEX's blog posts for each release: the tag messages were used instead. Whether the blog posts say more about the phone's CPU is a [lead].
- Closed pull requests that were rejected, and the discussion inside open ones (only #6150's description was read in full).
- The launcher's build scripts and the contents of its `.wcp` packages: [lead].
- Commits of 2025 before FEX-2512.

<!-- anchors-ignore: CompileService CONTEXT_ARM64_FEX_YMMSTATE ExitOnHLT YYMM FEX-YYMM FEX_MAXINST X86_TRAPNO_DE FEXMem_BlockLinks DST_RAX SRC_RCX SRC_RAX DST_RDX TOP_DOWN DCZID_EL0 tu_override_uncached_as_cache_coherent DefaultVersion.java FEXCORE ExitFunctionLink State.rip clzero | names removed in 2026, release names, decoder flag names that no longer exist, Windows and launcher names quoted from commit titles, issue titles and the launcher's code -->

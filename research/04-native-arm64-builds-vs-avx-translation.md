# Report 04: Getting past AVX-to-NEON translation for recompiled ports on the Galaxy Z Fold 7

> **Status on 2 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins.

> Research report compiled on November 30, 2026, as a follow-up to [report 01](01-windows-pc-games-on-galaxy-z-fold-7.md), [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md) and [report 03](03-running-recompiled-ports-and-open-questions.md). It corrects report 03 on two points: Zelda 64: Recompiled no longer requires AVX, and AVX-to-NEON translation is a small cost for these ports, not a large one. Lightly edited for this repository: long quotations were shortened or paraphrased, and the source list was appended at the end. Third-party download pages and low-quality secondary sites were left out of that list. General information, not legal advice.

> **Corrections applied on November 30, 2026.** Later research ([report 05](05-day-one-system-for-new-recompilations.md)) showed that this report's verdict on Windows ARM64 builds in Wine was out of date. The crash was fixed in GameNative's Proton 11 on November 9, 2026, and a self-built Windows ARM64 binary is now the second-choice path. The affected passages are fixed in place below and marked "Corrected".

**Bottom line: stop treating AVX translation as a problem to optimise. Ship native ARM64 builds instead.** The sources read for this report show that these ports barely use 256-bit AVX. In the current upstream build files, Zelda64Recomp targets `-march=nehalem` (SSE4.2), and its README now asks only for SSE4.1. ReXGlue's x86_64 baseline is `-msse4.1`. XenonRecomp's guest vector register is 128 bits wide, and none of the files read contain any `_mm256` intrinsics. Unleashed Recompiled is the exception: it builds everything with `-march=sandybridge`, which lets the compiler emit VEX encodings, mostly 128-bit ones. Every one of these toolchains already compiles for ARM64: SIMD Everywhere (SIMDe) in XenonRecomp and ReXGlue, an official Linux ARM64 release of Zelda64Recomp, and ReXGlue ARM64 support since v0.7.0. Native Android APKs therefore remove x86 translation completely.

## TL;DR

- **Ranked ladder.**
  1. Use native Android APKs first: the Zelda64Recomp-Android fork, the UnleashedRecomp-Android fork and ReXGlue Android ports.
  2. Build your own APKs from source next, on a pinned toolchain.
  3. Fall back to the Windows x64 build in GameNative with FEX only for ports that have no ARM64 build.

  *Corrected per report 05:* an earlier version of this list said Windows ARM64 executables in GameNative's Wine were not viable, because a native ARM64 program crashed in both GameNative (Wine 11.0) and Winlator-Ludashi (Wine 9.0). That crash was fixed in GameNative's Proton 11 on November 9, 2026. A self-built Windows ARM64 binary now ranks between native APKs and the Windows x64 fallback.
- **The AVX-to-NEON cost is small for these ports.** Report 03 called it a large cost, and that was wrong. Their x86 builds are mostly SSE-level code, and VEX-128 maps one-to-one onto NEON. The real costs under FEX and Box64 are general x86 translation (memory ordering under the x86 TSO model, flag handling, block dispatch) and the GPU driver, not split 256-bit operations. No on-device measurement exists yet. Experiment E-A4 below will settle it.
- **Custom translator work is low priority.** Box64 already tracks which YMM upper halves are zero. FEX keeps working on its AVX128 path. *Corrected 7 Dec 2026 (FEX's git at `efe2bb7`; chain D13.345):* an earlier version said FEX-2611 converts `vzeroupper` zeroing to `dc zva`; that came with PR #5321 (merged 22 Feb 2026, first in FEX-2603), and since `a6c9df1a6` (19 May 2026, first in FEX-2607) FEX uses it only on Ampere CPUs, as on Oryon cores `dc zva` is dramatically slower around memory barriers and overlapping stores. An offline ahead-of-time (AOT) translator for ports that already have ARM64 source is wasted effort. Spend engineering time on native APK builds, driver selection and the measurement harness.

## Key Findings

### 1. How big is the problem? (characterisation)

| Port / toolchain | x86_64 ISA flags (primary source) | 256-bit code found | ARM64 SIMD path | Verdict |
|---|---|---|---|---|
| Zelda64Recomp (dev branch) | `-march=nehalem -fno-strict-aliasing -fms-extensions`, applied only when the target is x86_64. The README now asks for a CPU with SSE4.1 on x86-64 and says ARM64 builds work on any ARM64 CPU | None in the CMake files. Generated C and RT64 sources were not grepped | Plain C/C++; an official `Zelda64Recompiled-v1.2.2-Linux-ARM64.zip` exists (v1.2.2, 27 Aug 2025) | The "AVX required" claim in report 03 comes from the 2024 README and is out of date. A 2024 snapshot and issue #128 cite AVX; the current README cites SSE4.1 |
| XenonRecomp (`XenonUtils/ppc_context.h`, `recompiler.cpp`) | No `-m` flags in its own CMake files | **0** `_mm256`/`simde_mm256` in both files, read in full. `PPCVRegister` is 16 bytes. One AVX-only 128-bit intrinsic (`simde_mm_permute_ps` in `VRLIMI128`); no FMA (vmaddfp is emitted as mul + add) | SIMDe ("Support for ARM64 is implemented using SIMD Everywhere"), plus FPCR handling for flush-to-zero | The emitted code is SSE4.1/SSSE3-class at heart |
| Unleashed Recompiled (`CMakeLists.txt`) | `add_compile_options(-march=sandybridge)` for all projects on x86_64 | The compiler may auto-vectorise to YMM and VEX-encodes everything. The amount has not been measured | ARM64 works through XenonRecomp + SIMDe. Upstream PR #1812, "Arm64 (CI test)" (Windows and Linux ARM64 CI, ARM64 XenosRecomp), was opened 22 Nov 2026 and closed on 28 Nov 2026 without merging | This is the one port where AVX is a hard requirement. It is a compiler-baseline choice, not hand-written 256-bit code |
| ReXGlue SDK (v0.12.0, `cmake/rexglue_target.cmake`) | `-msse4.1` (plus `-mcmodel=large` on Linux). `-maes` only for `excrypt_aes.c` | Not verified in the codegen emitter. With only `-msse4.1`, raw AVX intrinsics would fail to compile | `-march=armv8-a`, SIMDe; ARM64 support since v0.7.0 | AVX is not required by the SDK. Individual game ports may add flags (untested) |
| Ship of Harkinian, 2 Ship 2 Harkinian, sm64coopdx | Baseline x86-64 (report 03) | n/a | Native Android builds exist | No AVX issue |

**What this means.** VEX-encoded 128-bit instructions map to single NEON instructions, plus the obligation to zero the upper half of the YMM register. Translators handle that zeroing cheaply. Box64 tracks known-zero upper halves, and FEX handles upper-half zeroing in its AVX128 front end. PowerPC VMX128 vectors and N64 RSP vectors are both 128 bits wide, so the recompiled game code has no natural 256-bit work. Any YMM code would come from compiler auto-vectorisation (Unleashed's `-march=sandybridge`) or from libraries that dispatch at run time, such as hlslpp when `__AVX__` is defined. Bun's AVX2 SIGILL case is a counter-example worth remembering: a binary can contain thousands of `%ymm` operands behind run-time dispatch and still not require AVX. So a static opcode count is not proof of hot-path use. Measure it (see E-A4).

**Hot paths.** Recompiled game code (SSE-class SIMDe calls compiled for x86), the CPU side of RT64 (RSP vertex processing and TMEM hashing are scalar or SSE2, according to the RoadRash64Recompiled proposal #40) and audio. All of them are 128-bit or scalar by design.

### 2. How the translators implement AVX on a NEON-only host

**FEX (current release FEX-2611 / FEX-2611.1, 11 Nov 2026).**

- **Design.** FEX-2407 (3 Jul 2024) brought up AVX, AVX2, FMA3, F16C, BMI1/2, VAES and VPCLMULQDQ on 128-bit hardware: "we decompose it into two 128-bit instructions operating on each half." FEX normally maps each x86 register to a fixed Arm register. That fails for YMM, because it would need twice as many Arm vector registers as exist, so some state has to stay in memory. The upper halves therefore live in context memory and are loaded and stored on demand. That is where the register-allocation pressure comes from.
- **Optimisations.** Optimiser passes were merged in 2024, cutting translation time by 10%. FEX-2611 inlined 128-bit unsigned division (PR #6047) and added AVX-NE-CONVERT (PR #6048), both merged on 20–21 Oct 2026; FEX-2610 added a peephole for unmasked AVX gathers (PR #6011). *Corrected 7 Dec 2026 (FEX's git at `efe2bb7`; chain D13.345, D13.346):* an earlier version also credited FEX-2611 with the gather peephole and with `dc zva` zeroing for `vzeroupper`/`vzeroall`, and put the division under PR #6048; that zeroing came with PR #5321 (FEX-2603) and has been used only on Ampere CPUs since FEX-2607. FEX-2610 continues to optimise the 256-bit SVE2 path, which FEX now considers faster than AVX128 in most cases, for hardware that does not exist yet.
- **Position.** FEX's stated view is that efficient AVX emulation needs 256-bit SVE.
- **Per-game settings.** The FEX-2611 option table: `FEX_MULTIBLOCK` (default 1), `FEX_TSOENABLED` (1), `FEX_VECTORTSOENABLED` (0), `FEX_MEMCPYSETTSOENABLED` (0), `FEX_HALFBARRIERTSOENABLED` (1), `FEX_X87REDUCEDPRECISION` (0), `FEX_VOLATILEMETADATA` (1), `FEX_MAXINST` (5000) and `FEX_DISKCACHE=1` (off by default). FEX-2611.1 moved SVE/AVX detection into a separate process hash, and the disk-cache format went from 42 to 43.

**Box64.**

- **Design.** Box64 has implemented AVX/AVX2 "using only NEON" since v0.3 (July 2024). `BOX64_AVX` defaults to 2 on ARM64:
  - `1` = AVX, BMI1, F16C, VAES;
  - `2` adds AVX2, BMI2, FMA, ADX, VPCLMULQDQ and RDRAND;
  - `0` hides AVX.
- **Upper-half handling.** Box64 keeps YMM upper halves in NEON registers only when needed. A per-instruction fixpoint dataflow pass (`updateYmm0s` in `dynarec_native.c`) tracks which upper halves are known zero, so no register is wasted holding zeros. This is effectively the "lazy upper-half" optimisation, already shipped.
- **Recent work.** It continues in 2026: PR #4632 (30 Oct 2026) fixed an upper half lost in the VPCLMULQDQ fallback, and the release notes mention no longer purging XMM/YMM registers on loops inside a block.

**Measured cost (other NEON-only platforms; nothing published for these ports or this phone):**

| Platform | Measurement | Source quality |
|---|---|---|
| Prism, Windows 11 on Arm (AVX/AVX2 since the 24H2 update rolled out in late 2025, KB5066835) | AVX2 code ran at about two-thirds the speed of equivalent SSE2–SSE4.x code under emulation. Double-precision, 256-bit-wide code, run on an Apple M2 VM | Single developer benchmark (RemObjects blog, 17 Feb 2026), with methodology |
| Rosetta 2 on macOS 15 (M2) | Synthetic integer-sum test: AVX2 about 13% slower than SSE2. The author's own x86 Windows run showed AVX2 about 30% faster | GitHub `carsongoodwin32/rosetta2_avx_dive`, small synthetic test |
| Rosetta 2 (Stockfish issue #5707) | AVX2 build faster than the SSE2 build in a user benchmark | Mixed results; workload-dependent |
| Prism, WoW x86 vs native ARM64 (X Elite) | Emulated build close to native except in a CPU-bound combat test | rkblog.dev, hands-on |

**Interpretation.** Split 256-bit operations lose their width advantage. Expect roughly 0.7–1.0× the speed of the equivalent SSE code path when translated, not a disaster. For ports whose x86 builds are mostly SSE- or VEX-128-level, the AVX-specific penalty should be a small part of total translation overhead. **This is an estimate, not a measurement.**

**Would SVE help?** No, not on current phones. Snapdragon 8 Elite Gen 5 (SM8850) adds SVE2 and SME1, but mobile SVE implementations are 128-bit (simdjson issue #2683; Chips and Cheese measured 128-bit SVE on Oryon). FEX's SVE path for AVX needs a 256-bit vector length, so a newer phone does not change this problem.

### 3. Avoiding translation: the forms native ARM64 builds can take

| Form | Status on Fold 7 | Evidence |
|---|---|---|
| **Native Android APK (NDK + SDL + Vulkan)** | **Works today**, best integration (touch, gyro, storage, Turnip driver loading) | Several Android forks exist (see the options table). The Wind Waker HD recomp reports about 59 fps on a Galaxy S25 Ultra (Adreno 830) |
| Windows ARM64 PE in GameNative / Winlator ARM64EC Wine | **Workable since November 2026** (*corrected per report 05:* the crash described in the next column was fixed by GameNative/proton-wine PR #122, merged 9 Nov 2026; ports still need ARM64 or ARM64X graphics DLLs) | Winlator-Ludashi issue #632 (15 Sep 2026): Blizzard's native ARM64 WoW crashes with a NULL indirect call inside Wine on GameNative Bionic Wine 11.0.0 and on Ludashi Wine 9.0.0. Small native ARM64 D3D11 and Vulkan test programs *did* present frames, so simple native ARM64 programs load. The auto-provisioned arm64ec DXVK was the wrong machine type (0x8664) |
| Linux ARM64 build in Termux + Termux:X11 + Turnip | Experimental (report 03: artefacts on Adreno 830) | Official Zelda64Recomp Linux ARM64 zip |
| Linux ARM64 inside GameNative's container without Wine | Unverified; GameNative launches Wine, not arbitrary Linux programs | GameNative PR #2248 shows glibc containers always invoke Wine through Box64 |

**Compile-time versus run-time mapping.** SIMDe turns SSE intrinsics into NEON at compile time, and Clang then optimises across intrinsics: register allocation, constant folding, removing redundant shuffles. A just-in-time translator can't do that and must also keep the x86 flags and TSO memory ordering. The known weak spots are the same in both approaches: `movemask`, `blendv`, `shuffle_epi8` with odd masks, `dp_ps`, and rounding and denormal modes. SIMDe does not handle denormal flags, which is why XenonRecomp writes FPCR itself.

**Android-specific correctness traps found in the SansNope fork (PR #160, Sep 2026):**

- PowerPC `sync`/`lwsync` barriers must become `dmb` on ARM.
- The FPSCR rounding-mode table was swapped on ARM.
- `memcpy` on overlapping copies caused the "ring crash" (PR #158).

Expect to backport those fixes into any build you make from the upstream sources.

## Options compared

| # | Option | Expected perf | Evidence quality | Effort | Recompiler run locally? | Maintainability | Legal risk |
|---|---|---|---|---|---|---|---|
| A | Install existing native APKs (linkzenic Zelda64Recomp-Android v0.6.10; SansNope UnleashedRecomp-Android v0.6.1, whose app builds the patched executable from your files on the device; ReXGlue Android ports) | Best (no translation) | Medium: project claims, few frame-time logs | Very low | Zelda: the APK asks for your ROM. Unleashed: the app installs from your own dump on the device | Depends on the fork authors | Low if game files are your own dumps |
| B | Build the APK yourself from the fork's source | Same as A | Medium | Medium | Yes for static recomps (N64Recomp on your ROM; XenonRecomp/ReXGlue codegen on your XEX); No for decomp ports (compile source + extract assets) | Good if pinned and scripted | Low; keep outputs private |
| C | Port upstream to Android yourself (NDK + SDL + RT64 Vulkan / ReXGlue) | Best | Low (new work) | High | Yes | Best long-term | Low |
| D | Windows x64 build in GameNative 1.4.1 + FEX 2611 | Medium; AVX share probably small | None for these ports | Low | No | Easy | Low |
| E | Same with Box64 (`wowbox64`) | Similar to D, varies by game | None | Low | No | Easy | Low |
| F | x64 rebuild without AVX (e.g. Unleashed with `-march=nehalem`) under FEX | Slightly better than D (estimate) | None | Medium | Yes | Poor (fork drift) | Low |
| G | Hide AVX (`BOX64_AVX=0`, FEX CPUID options) | Unleashed will probably crash with SIGILL, because it was compiled for Sandy Bridge with no fallback path; Zelda current builds don't need AVX anyway | Inference | Trivial | No | n/a | Low |
| H | Windows ARM64 build in GameNative's Proton 11 ARM64 Wine | Near-native CPU, with presentation through the container's X server (*corrected per report 05:* workable since the 9 Nov 2026 fix) | Low: one native ARM64 game measured, on a Fold 8; no recompiled port tested | Medium | Yes | Low to medium upkeep | Low |
| I | Linux ARM64 build in Termux:X11 + Turnip | Near native CPU; GPU risk | Low (artefacts reported) | Medium | No for Zelda (official zip) | Fragile | Low |
| J | Original game in an emulator (N64 emulators; Xbox 360 via aX360e / Xendroid+) | Lower; Xendroid+ reports 50–52 fps for Sonic Unleashed gameplay | Project-published, unverified | Low | No | Good | Low with your own dumps |
| K | Stream from your PC (Moonlight + Sunshine) | PC-native, plus network latency | Well established | Low | No | Good | Low |
| L | Custom FEX/Box64 AVX optimisations / AOT | Small gain for these ports | Inference | Very high | No | Upstream-dependent | Low |

## The recommended build (native Android APK)

**Toolchain pins.** These come from the projects' own docs. **Verified** means stated in a primary source; **unverified** means an inference.

- **XenonRecomp:** CMake ≥ 3.20, Clang ≥ 18 (verified).
- **ReXGlue SDK 0.12.0:** Clang ≥ 20, C++23 (verified).
- **ReXGlue Android ports:** Android NDK 27.2.12479018 at API 33 (verified in the RE5-Android-Recomp README).
- **UnleashedRecomp:** vcpkg (`VCPKG_ROOT` required, verified).

**Zelda 64: Recompiled (static recompilation: you run N64Recomp on your own ROM).**

1. Dump your own Majora's Mask (US) cartridge. Upstream `BUILDING.md` says: decompress the ROM, run the recompiler, then build.
2. Clone `linkzenic/Zelda64Recomp-Android` at tag v0.6.10 recursively. Its upstream is `Zelda64Recomp/Zelda64Recomp` (v1.2.2).
3. On the PC: run N64Recomp on the decompressed ROM. This generates `RecompiledFuncs`, which stays private and must not be committed.
4. Build the APK with Gradle, the NDK, clang/lld and SDL (unverified: follow the fork's build files). On ARM64 no `-march` flag is applied.
5. Install it, select a Turnip driver (the fork recommends Mr Purple Turnip), and point it at your *standard* ROM.

**Unleashed Recompiled (static recompilation: XenonRecomp runs on your own XEX).**

1. Dump your own Xbox 360 disc and title update.
2. Either use SansNope's APK, whose app builds the patched executable from your files on the device, or build from the fork's source. Upstream ARM64 is not merged: PR #1812 was closed on 28 Nov 2026.
3. Before shipping your own build, check that the fork includes the `dmb` barrier, FPSCR and `memmove` fixes.
4. On the Adreno 830 the fork automatically selects a bundled Mesa 26.3 driver (`TU_DEBUG=sysmem,nobin`).

**ReXGlue ports (codegen runs on your XEX).** Apply the port's `rexglue-android.patch` to the pinned SDK. Then:

```bash
cmake -S rexglue-sdk -B out/android-arm64 -G Ninja \
  -DCMAKE_TOOLCHAIN_FILE=$ANDROID_NDK/build/cmake/android.toolchain.cmake \
  -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-33 -DANDROID_STL=c++_shared
cmake --build out/android-arm64 --target rexruntime
./gradlew -PrexglueSdkDir=/path/to/rexglue-sdk assembleDebug
```

(This follows the RE5-Android-Recomp README; it is verified for that project only.)

**Decompilation ports (Ship of Harkinian, 2 Ship 2 Harkinian, sm64coopdx):** you compile published source only, and your ROM is used for asset extraction. No recompiler is involved.

## Translator work

**Settings today, for the fallback path.**

- Keep FEX defaults (multiblock on, TSO on, volatile metadata on).
- Try `FEX_DISKCACHE=1` for repeat launches.
- Treat `FEX_TSOENABLED=0` and `FEX_X87REDUCEDPRECISION=1` as **unsafe**, A/B-only options.
- Box64: keep `BOX64_AVX=2`. Don't set `BOX64_AVX=0` for Unleashed, because it will probably crash with SIGILL.

**Custom optimisations, ranked by value for *these* ports (all low):**

1. **Cross-block demanded-lanes analysis in FEX AVX128.** Box64 already has known-zero tracking, so this would port that idea to FEX's IR. Prior art: LLVM's demanded-elements analysis and Box64's `updateYmm0s`. Gain: only on YMM-heavy code. Upstream prospects: plausible, since FEX accepts AVX128 optimisations.
2. **Idiom fusion** (paired `LDP`/`STP` for 256-bit loads and stores; SHUFPS with matching sources lowered as PSHUFD). The K1r0h FEX fork already sends patches like this upstream and measured that lazy FPCR writes in FFXIV on an 8 Elite dropped from 7.3% to 0.75% of process CPU.
3. **Profile-guided AOT feeding the FEX disk cache.** Not worth it for ports that have ARM64 source: native compilation already beats any lifter.

## Measurement plan (experiment E-A4, Fold 7)

- **Harness.** Extend the adb CLI (`probe`, `deploy`, `run`, `sample`, `collect`, `report`).
  - `probe` dumps `/proc/cpuinfo` features, which replaces report 03's table-based feature list.
  - `sample` polls `dumpsys SurfaceFlinger --latency` or the app's own frame log, plus `/sys/devices/system/cpu/*/cpufreq`, the thermal zones, `kgsl` GPU busy and frequency, and battery current.
- **Variants.**
  - Zelda: native APK; Windows x64 build under FEX; the same under Box64.
  - Unleashed: native APK; Windows x64 build under FEX, with AVX (stock) and with a `-march=nehalem` rebuild; under Box64.
- **Static analysis.** Run `objdump -d` (or a Capstone script) on each x64 build to count opcodes by class: SSE, VEX-128, VEX-256 (`%ymm` operands) and AVX2 integer. Pair that with FEX/Box64 perf maps to find which hot blocks contain YMM.
- **Workload.** A fixed save state and a scripted 120-second route.
  - Zelda: Clock Town loop.
  - Unleashed: the opening daytime stage.
  - Input is replayed via `adb shell input` or a controller macro.
  - The device is cooled to 35 °C before each run; screen brightness and the refresh-rate mode are fixed.
- **Metrics and runs.** Average FPS, 1% lows, p99 frame time, CPU and GPU frequency, temperature and power. Five runs per variant, with the order randomised.
- **Decision rule.**
  - If native is at least 15% faster at p99 than the best translated variant, use native.
  - If a no-AVX x64 rebuild beats stock AVX by less than 5%, close the AVX question.
  - Only if VEX-256 blocks exceed 10% of hot-block samples, consider FEX AVX128 patches.

## Roadmap, hygiene and legal notes

- **Roadmap.**
  - Replace "profile-guided AOT translator on FEX" with "reproducible native APK builds (CI recipes) + E-A4".
  - Watch hedge-dev ARM64 CI (PR #1812 or its successor) and ReXGlue Android upstreaming. *Corrected per report 05:* the native ARM64 PE bug (#632) is fixed in GameNative's Wine fork. Whether the fix reaches upstream Wine is not yet verified.
- **What may live in this public repository:** build scripts, patches against GPL source, CI recipes that use no secrets and no game input, manifests and measurement data.
- **What must never live here:** ROMs or XEX files, recompiled C output (`RecompiledFuncs`, `ppc/`), built APKs or binaries containing translated game code, FEX/Box64 caches, shader caches, keys, and proprietary Adreno drivers.
- **Licences.**
  - Zelda64Recomp and GameNative are GPL-3.0. A modified build you distribute must include the corresponding source.
  - The ReXGlue SDK is Xenia-derived (one port's README describes the SDK as BSD-3).
  - FEX is MIT.
  - Check XenonRecomp, UnleashedRecomp and each fork's licence file before redistributing.
- **Enforcement.** No takedown of Zelda64Recomp, Unleashed Recompiled, Ship of Harkinian or 2 Ship 2 Harkinian was found through November 2026. Take-Two's earlier actions targeted projects that distributed game code. This is general information, not legal advice.
- **Open questions.**
  - The `_mm256` count in N64Recomp's generated C, RT64 and the ReXGlue emitter (not grepped).
  - How much YMM code Unleashed's `-march=sandybridge` build actually contains.
  - Measured FPS of any of these ports on the Fold 7.
  - Whether GameNative can launch Linux ARM64 programs without Wine.

## Caveats

- AVX translation costs come from other platforms (Prism, Rosetta 2), not from FEX or Box64 on the Fold 7.
- Zelda64Recomp's AVX history comes from older README snapshots and an issue-thread search snippet.
- Several community fork claims (frame rates, driver behaviour) are self-reported.
- Ratings from aggregator and SEO sites (for example, claims that aX360e runs Sonic Unleashed at 45–60 FPS) have no methodology and are treated as unreliable.

---

## Sources

**Recompilation toolchains and ports**
- [hedge-dev/XenonRecomp](https://github.com/hedge-dev/XenonRecomp)
- [Zelda64Recomp: BUILDING.md (dev branch)](https://github.com/Zelda64Recomp/Zelda64Recomp/blob/dev/BUILDING.md)
- [Zelda64Recomp issue #128](https://github.com/Zelda64Recomp/Zelda64Recomp/issues/128)
- [ReXGlue SDK v0.7.0 release notes (newreleases.io)](https://newreleases.io/project/github/rexglue/rexglue-sdk/release/v0.7.0)
- [RoadRash64Recompiled issue #40 (RT64 CPU-side notes)](https://github.com/linkssy2/RoadRash64Recompiled/issues/40)
- [SansNope/UnleashedRecomp-Android PR #160](https://github.com/SansNope/UnleashedRecomp-Android/pull/160)
- [RE5-Android-Recomp (ReXGlue Android build notes)](https://github.com/Rinto02/RE5-Android-Recomp)
- [ZeldaWWHDRecomp: Android notes](https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp/blob/main/docs/android.md)
- [NeoGAF thread on N64Recomp](https://www.neogaf.com/threads/n64recomp-the-future-of-game-preservation.1670628/)
- [Hacker News discussion](https://news.ycombinator.com/item?id=47061062)

**FEX**
- [FEX-2407 release post (AVX support)](https://fex-emu.com/FEX-2407/)
- [FEX releases](https://github.com/FEX-Emu/FEX/releases)
- [FEX-2611.1 release](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1)
- [FEX PR #6048](https://github.com/FEX-Emu/FEX/pull/6048)
- [FEX-2611 release coverage](https://www.linuxcompatible.org/story/fex2611-release-valvefunded-x86onarm64-emulator-gains-avxneconvert-necesse-fix)
- [FEX-2611.1 release coverage](https://www.linuxcompatible.org/story/fex26111-stable-patch-ships-with-codecache-rework-and-steam-frame-crash-fix)
- [FEX-2407 release coverage](https://www.linuxcompatible.org/story/fex2407-released)
- [The412Banner/Nightlies: FEXCore-2611](https://github.com/The412Banner/Nightlies/releases/tag/FEXCore-2611)
- [K1r0h/FEX release FEX-2611.1-xla](https://github.com/K1r0h/FEX/releases/tag/FEX-2611.1-xla)

**Box64**
- [Box64: optimizing AVX2 (blog, July 2024)](https://box86.org/2024/07/optimizing-avx2/)
- [Box64 releases](https://github.com/ptitSeb/box64/releases)
- [Box64 PR #4632](https://github.com/ptitSeb/box64/pull/4632)
- [Box64 manual page (Debian)](https://manpages.debian.org/testing/box64-rk3588/box64.1.en.html)
- [Phoronix: Box64 0.3 released](https://www.phoronix.com/news/Box64-0.3-Released)

**AVX on other NEON-only platforms (Prism, Rosetta 2)**
- [RemObjects blog: Windows Arm emulation performance (17 Feb 2026)](https://blogs.remobjects.com/2026/02/17/nerdsniped-windows-arm-emulation-performance/)
- [carsongoodwin32/rosetta2_avx_dive](https://github.com/carsongoodwin32/rosetta2_avx_dive)
- [Stockfish issue #5707](https://github.com/official-stockfish/Stockfish/issues/5707)

**SVE on phones**
- [simdjson issue #2683](https://github.com/simdjson/simdjson/issues/2683)
- [Chips and Cheese: Oryon performance](https://chipsandcheese.com/p/performance-oryon-qualcomms-little)
- [Tecnobits: Snapdragon 8 Elite Gen 5](https://tecnobits.com/en/Snapdragon-8-Elite-Gen-5:-This-is-the-new-high-end-brain./)
- [Android Ayuda: Snapdragon 8 Elite Gen 5](https://en.androidayuda.com/news/Mobile/Snapdragon-8-Elite-Gen-5:-Qualcomm's-ambition-to-lead-the-high-end/)

**Run-time dispatch and AVX examples**
- [MethaneKit PR #164](https://github.com/MethanePowered/MethaneKit/pull/164)
- [freebuff issue #1675 (AVX2 SIGILL case)](https://github.com/CodebuffAI/freebuff/issues/1675)

**GameNative and emulators**
- [GameNative PR #2248](https://github.com/utkarshdalal/GameNative/pull/2248)
- [Xendroid+ project page](https://phforner0.github.io/Xendroid-Plus/)

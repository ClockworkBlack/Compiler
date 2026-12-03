# Link 2: recompiled ports, the faster route where it exists

**Question.** Some games exist as recompiled or decompiled ports with public source. How should those run, and how do we handle each new one on the day it ships?

**Rests on:** C1.4. **Leads to:** [link 3](03-ocarina-runner.md), [link 4](04-what-to-build.md).

**Read in full:** [report 03](../research/03-running-recompiled-ports-and-open-questions.md), [report 04](../research/04-native-arm64-builds-vs-avx-translation.md), [report 05](../research/05-day-one-system-for-new-recompilations.md).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D2.1 | The recompiled ports' x86 builds are mostly SSE-level code; only Unleashed Recompiled requires AVX | [doc] | 04, TL;DR |
| D2.2 | Native Android builds of several ports already exist (Zelda64Recomp-Android, UnleashedRecomp-Android, ReXGlue ports) | [doc] | 04, TL;DR |
| D2.3 | A Windows ARM64 program used to crash in Wine; GameNative's Proton 11 fixed it on 9 Nov 2026 (proton-wine PR #122) | [doc] | 05, TL;DR |
| D2.4 | Almost every recompile ships a Windows x64 build; almost none ships Windows ARM64 | [doc] | 05, TL;DR |
| D2.5 | The "Ocarina of Time recompile" is not part of Zelda 64: Recompiled. OoT: Recompiled is a Windows-only N64 project; separate projects recompile the Switch 2 remake | [doc] | 05 |
| D2.6 | Ship of Harkinian on Android is the proven native way to play the N64 Ocarina | [other] | 05, TL;DR |
| D2.7 | Nobody has measured the AVX translation cost on the phone | — | 04 (experiment E-A4, not run) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L2.1 | D2.1 | AVX-to-NEON translation is a small cost for these ports; the real costs are general x86 translation and the GPU driver. Report 03 said the opposite and was corrected |
| L2.2 | L2.1 | A custom ahead-of-time translator would buy little; the effort belongs in native builds |
| L2.3 | D2.2, D2.3, D2.4 | A ladder: native Android app first, a self-built Windows ARM64 build second, the shipped Windows x64 build in GameNative as the day-one fallback |
| L2.4 | L2.3 | The route differs per game, so the tool should classify a release and then route it, with one manifest per game, instead of forcing one runtime |
| L2.5 | D2.5 | The Switch 2 Ocarina is a different problem from N64 recompiles and needs its own study |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C2.1 | The runtime ladder: native app, then Windows ARM64, then Windows x64 under FEX | Holds |
| C2.2 | Do not build an ahead-of-time translator | Holds; a standing decision |
| C2.3 | "Classify, then route", one manifest per game | Holds; built as `kit/` in [link 4](04-what-to-build.md) |
| C2.4 | The Switch 2 Ocarina gets its own runner study | Done in [link 3](03-ocarina-runner.md) |

## Changed by later links

- Report 03's core masks came from a chip with small cores; the 8 Elite has none, and pinning is unavailable on Samsung phones (FPS 04).

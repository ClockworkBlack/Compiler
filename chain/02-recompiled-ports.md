# Link 2: recompiled ports, the faster route where it exists

**Question.** Some games exist as recompiled or decompiled ports with public source. How should those run, and how do we handle each new one on the day it ships?

**Rests on:** C1.4. **Leads to:** [link 3](03-ocarina-runner.md), [link 4](04-what-to-build.md).

**Read in full:** [report 03](../research/03-running-recompiled-ports-and-open-questions.md), [report 04](../research/04-native-arm64-builds-vs-avx-translation.md), [report 05](../research/05-day-one-system-for-new-recompilations.md).

All three reports are dated 30 November 2026, before any log from the phone, and nothing in them was measured on a Fold 7. On 3 December 2026 the web sources of D2.6 and D2.14 were read again, and D2.9 and D2.19 gained readings from the owner's phone (its Banana log and the DirectX 12 probe).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D2.1 | The recompiled ports' x86 builds are mostly SSE-level code. Unleashed Recompiled is the one port where AVX is a hard requirement, and that is a compiler setting, not hand-written 256-bit code | [doc] | 04, TL;DR and Key Findings 1 (table) |
| D2.2 | Native Android builds of several ports exist, as unofficial community forks: linkzenic Zelda64Recomp-Android v0.6.10 (29 Jul 2026, early beta), SansNope UnleashedRecomp-Android v0.6.1 (10 Oct 2026, AI-assisted), ReXGlue Android ports | [doc] | 04, TL;DR; 03, section 2.1; 05, section 4c |
| D2.3 | A native Windows ARM64 program (World of Warcraft's client) crashed in Wine 9.0 and 11.0 on an AYN Odin 3. The cause was Wine's ARM64 syscall thunks. GameNative's Proton 11 fixed it on 9 Nov 2026 (proton-wine PR #122) | [doc] | 05, TL;DR and section 4a; 04, Key Findings 3 |
| D2.4 | Report 05's estimate for a recompile's first day: a Windows x64 build about 95–100%, Linux ARM64 about 25–40%, Windows ARM64 about 5–15%, an official Android app about 3–8% (N64 and Xbox 360 ports), buildable source about 85–95%. From a sample of trackers and READMEs, not a census | [inferred] | 05, sections 3.1 and 3.3 |
| D2.5 | The "Ocarina of Time recompile" is not part of Zelda 64: Recompiled, which has shipped only Majora's Mask. OoT: Recompiled (v0.6.2, 22 Nov 2026) is a separate N64 project: Windows x64 only, Direct3D 12, no Android build. Separate projects (Hookshot and others) recompile the Switch 2 remake | [doc] | 05, bottom line and sections 2.1–2.3 |
| D2.6 | Report 05 calls Ship of Harkinian on Android "the proven native way" to play the N64 Ocarina. The fork exists: linkzenic/Shipwright-Ports (formerly Shipwright-Android) ports Harbour Masters' Ship of Harkinian to Android, iOS and tvOS; Android 7 or newer with OpenGL ES 3.0, and the player supplies the ROM. Its latest release, v9.3.1-ports.2 ("Touch Controls Hotfix", 30 Oct 2026), fixes touch and ocarina controls, after three Android releases since 6 Oct. Neither the fork nor report 05 gives a device, a frame rate or any measurement: "proven" means only that the port exists and is kept up | [doc] | 05, TL;DR and section 1; 03, section 2.1; the fork's releases page on GitHub, read 3 Dec 2026 |
| D2.7 | Nobody has measured the AVX translation cost of these ports, on this phone or under FEX or Box64 anywhere. Experiment E-A4 is designed and not run | — | 04, TL;DR, "Measurement plan" and Caveats |
| D2.8 | The build files: Zelda64Recomp `-march=nehalem` (its README now asks for SSE4.1); ReXGlue SDK v0.12.0 `-msse4.1`; XenonRecomp's guest vector register is 128 bits, with no `_mm256` in the two files read; Unleashed `-march=sandybridge`. Not checked: the generated C, RT64, and how much 256-bit code Unleashed's build holds | [doc] | 04, Key Findings 1; open questions |
| D2.9 | The Snapdragon 8 Elite's CPU has no SVE (from a public feature table; the SVE flag has not been read from the phone), so FEX and Box64 split each 256-bit operation into two 128-bit NEON ones. A 128-bit AVX instruction maps to one NEON instruction. No hardware mode for x86 memory ordering (TSO) was found. On the owner's phone, the DirectX 12 probe ran as x86-64 code under FEX, which presented the CPU as GenuineIntel "Oryon-1" with AVX, AVX2, FMA, BMI1 and BMI2 but no AVX-512, so a program that checks for AVX2 finds it | [doc]; [F7] (the owner's phone, 2 Dec 2026) for what FEX presents | 03, section 2.3 and B5; 04, Key Findings 1 and 2; [the probe's result](../kit/wine/results/2026-12-02-d3d12-probe-1.txt), lines 6–11 |
| D2.10 | The only measured AVX costs come from other translators on an Apple M2: under Prism, AVX2 code ran at about two-thirds the speed of SSE code; under Rosetta 2, about 13% slower in a small test | [other] (Apple M2) | 04, Key Findings 2, "Measured cost" |
| D2.11 | Every one of these toolchains already compiles for ARM64: XenonRecomp and ReXGlue through SIMDe (ReXGlue since v0.7.0), and Zelda64Recomp ships an official Linux ARM64 build (v1.2.2, 27 Aug 2025) | [doc] | 04, bottom line and Key Findings 1 |
| D2.12 | No public report shows any recompiled port running under GameNative or Winlator on a Snapdragon phone with its settings and frame rate | — | 03, section 2.3; 05, section 4e |
| D2.13 | The PR #122 fix was tested on one device, a Galaxy Z Fold 8 (Adreno 840, Turnip V38): native ARM64 World of Warcraft at 60 fps. No recompiled port was tested. A pure ARM64 program cannot load x64 or ARM64EC graphics DLLs; it needs ARM64 or ARM64X ones | [other] (Galaxy Z Fold 8) | 05, section 4a; 04, options table row H |
| D2.14 | Jet Force Gemini's Android pull request (#35, "Android (arm64) build, experimental", opened 31 Oct 2026; still open on 3 Dec, the maintainer asked for changes on 3 Nov) gives its size as 6,900 lines: 5,700 are SDL 2.32.10's unchanged Java code and "about 560" are the game's own code and asset changes. That leaves about 640 lines it does not break down (it is stacked on a build-fix pull request, #34), so report 05's "leaving about 560 lines" does not add up. It was tested on one handheld, a Retroid Pocket 6 (Snapdragon 8 Gen 2, Adreno 740), where start-up spends 11–28 s compiling RT64's pipelines | [doc]; [other] (Retroid Pocket 6) for the test | 05, TL;DR and section 4b; the pull request on GitHub, read 3 Dec 2026 |
| D2.15 | The PC recompiles of the Switch 2 remake turn its ARM64 code into x86-64 programs. Hookshot's README asks for Vulkan 1.3 with mesh shaders, AVX2 (Linux build), 16 GB of RAM and about 60 GB of build space | [doc] | 05, section 2.3 |
| D2.16 | Android runners for the remake, as report 05 found them: Anka Native 0.3.0 at 12.7–16.2 fps on a POCO F8 Pro (Snapdragon 8 Elite, 12 GB), its author's figure; OoT Native about 15 fps on an AYN Thor (Adreno 740) | [8E]; [other] (AYN Thor) | 05, section 2.3 |
| D2.17 | Public data could not answer: no controlled GTA V run on a Fold 7 or S25 Ultra (B3), no documented FEX against Box64 comparison on this chip (B4), why other phones score better in GameNative's data (B7), whether Samsung throttles sideloaded apps (B8) | — | 03, section 1 (short answers) and section 3 |
| D2.18 | For the Steam copy of GTA V, the Steam download and the Rockstar launcher's sign-in and activation are separate steps, and the second can fail. Report 03 rates this medium-low confidence | [inferred] | 03, B9 |
| D2.19 | The 8 Elite for Galaxy has 2 prime cores (4.47 GHz) and 6 performance cores (3.53 GHz), eight in all. The owner's phone agrees where it has been read: its Banana log shows two CPU groups whose top clocks are 3,532 and 4,473 MHz, and the DirectX 12 probe counts 8 processors. How many cores sit in each group, and which core numbers belong to which, has not been read; the 2 + 6 split is the reviews' | [report] (Android Authority, GSMArena) for the split; [F7] (the owner's phone) for the two top clocks and the count of 8; numbering not read | 03, B10; [the 23:30 log of 1 Dec](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), line 123; [the probe's result](../kit/wine/results/2026-12-02-d3d12-probe-1.txt), line 8 |
| D2.20 | The readings a benchmark needs come without root: `dumpsys SurfaceFlinger`, `gfxinfo`, `thermalservice`, the CPU clocks, logcat. The GPU clock files are "usually readable"; check per firmware | [doc] | 03, section 4.2 |
| D2.21 | November 2026 takedowns: Nintendo notices of 6 Nov; four recompile and decompile projects removed around 12–13 Nov; Hookshot left GitHub on 13 Nov; Take-Two's notice of 24 Nov removed a GTA VI recompile. The major ports ship no game assets and take them from the user's own ROM or disc | [report] | 05, section 8; 03, section 2.7 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L2.1 | D2.1, D2.8, D2.9, D2.10, D2.7 | AVX-to-NEON translation is a small cost for these ports: they do little 256-bit work, and where it was measured elsewhere the loss was about a third at worst. Report 04 expects 0.7–1.0 times the SSE speed. The real costs are general x86 translation (memory ordering, flags, block dispatch) and the GPU driver. This is an estimate, not a measurement. Report 03 said the opposite and was corrected |
| L2.2 | L2.1, D2.11 | The ports already compile for ARM64, and a native build removes translation altogether. A custom ahead-of-time translator, or AVX tuning in FEX, would buy little; the effort belongs in native builds, driver choice and measuring |
| L2.3 | D2.2, D2.3, D2.4, D2.13 | A ladder: (1) a native Android app, from a fork or self-built; (2) a self-built Windows ARM64 build in GameNative; (3) the shipped Windows x64 build in GameNative under FEX, the day-one fallback; (4) a Linux ARM64 build; (5) streaming from a PC |
| L2.4 | L2.3 | The route differs per game, so the tool should classify a release by reading its files' headers and then route it, with one manifest per game, instead of forcing one runtime |
| L2.5 | D2.5, D2.15, D2.16 | The Switch 2 Ocarina is a different problem from N64 recompiles. Its PC recompiles would be translated from ARM64 to x86 and back, and need mesh shaders: not a sensible FEX target. On the phone it runs only through an Android runner that uses the game's own ARM64 code. Which runner is link 3's question |
| L2.6 | D2.3, D2.4, D2.13 | Windows ARM64 pays off only if we build it ourselves, because almost no release ships it. A recompile was held back by the launcher handing it x64 graphics DLLs, not by the crash. Rank it second and invest moderately; its speed is unmeasured |
| L2.7 | D2.2, D2.14 | Most of an Android port of an N64Recomp game is shared work, so one shared Android host could serve many games. Report 05 guesses 60–80% of a new release would build automatically, extrapolated from one pull request that is still open and was tested on one handheld |
| L2.8 | D2.4, D2.12 | Plan for "a Windows x64 build plus buildable source" on day one. The x64 route covers nearly everything, yet no one has published a result for it: it is the first gap a measurement must fill |
| L2.9 | D2.7, D2.12, D2.17, D2.20 | The open questions need the phone, not more reading: a no-root benchmark with fixed runs, repeats and a decision rule, whose results go back into each game's manifest |
| L2.10 | D2.21 | Keep everything derived from a game on the user's device. Builds run the recompiler locally on the user's own ROM; our CI builds only the non-game parts. Release addresses move, so the watcher must read other hosts than GitHub |
| L2.11 | D2.18 | For GTA V the step to test is the Rockstar activation, not the Steam download. Link 8 did |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C2.1 | The runtime ladder: native app, then self-built Windows ARM64, then Windows x64 under FEX; Linux ARM64 and PC streaming below those (report 05, section 1) | Holds as a plan. No recompiled port has run on the phone: the Ship of Harkinian manifest reads "untested-on-fold7" with no results, no other manifest holds one, and `kit/wine/results/` holds only the DirectX 12 probe (searched 3 Dec 2026) |
| C2.2 | Do not build an ahead-of-time translator or AVX optimisations for these ports (report 04, TL;DR and roadmap) | Holds; a standing decision |
| C2.3 | "Classify, then route", one manifest per game. Build the release watcher and classifier first, then GameNative import (report 05, sections 1 and 6) | Holds; built as `kit/` (`f7 watch`, `f7 classify`) in [link 4](04-what-to-build.md) |
| C2.4 | The Switch 2 Ocarina gets its own runner study | Done in [link 3](03-ocarina-runner.md) |
| C2.5 | One manifest format per game (report 03's `compiler/manifest@1`, extended to `@2` in report 05, section 6.2) and a no-root benchmark with the steps probe, deploy, run, sample, collect, report (03, section 4.2) | Built in `kit/` (C4.3). Report 03's pass rule was replaced: D7.9, C7.6 |
| C2.6 | Two engineering lanes: a shared Android host for N64Recomp and RT64 ports, and a CI lane that builds Windows ARM64 programs for GameNative (05, TL;DR and section 6.4, phases P2 and P3) | Not built (searched 3 Dec 2026). There is no shared Android host and no N64Recomp or RT64 code in `kit/` or the workflows. The one llvm-mingw build in CI makes F7 Wine's own parts and the x86-64 DirectX 12 probe, not Windows ARM64 games. The kit only recognises a Windows ARM64 build (`f7 classify`), ranks that route as experimental and has a template manifest for it. Report 11 (row D21): native first, no host template until a second port needs one |
| C2.7 | Ocarina today: the N64 game through Ship of Harkinian's Android app; OoT: Recompiled only as an unverified Windows x64 import; the Switch 2 remake through an Android runner or streaming, never under FEX (05, section 1) | Ship of Harkinian has not run on the phone (O9.9). The remake: [link 3](03-ocarina-runner.md) |
| C2.8 | No game material in the repository: no ROMs, generated code, built apps with translated code, caches or Qualcomm drivers (04, "Roadmap, hygiene and legal notes"; 05, section 8) | Holds; a ground rule |
| C2.9 | Measure before tuning. Experiment E-A4: native is chosen if it is at least 15% faster at the 99th-percentile frame time; the AVX question closes if a no-AVX rebuild gains less than 5% (04, "Measurement plan") | Not run: no E-A4 result and no measurement of a recompiled port anywhere in the repository (searched 3 Dec 2026) |

## Changed by later links

Inside this link (the later report wins):

- Report 03 first said the ports were AVX-heavy and that Zelda 64: Recompiled needs AVX. Report 04 replaced both (D2.1, D2.8, L2.1).
- Reports 03 and 04 first called Windows ARM64 builds in Wine unproven or not viable. Report 05 replaced that (D2.3, L2.6).
- Report 03's decision tree and roadmap (sections 4.1 and 4.3) were replaced by report 05's ladder and phases (C2.1). Its "profile-guided translator" item was dropped by report 04 (C2.2).

By later links:

- **Core pinning.** Report 03 (B10) replaced report 02's mask, which assumed small cores, with its own masks and advised pinning inside the container. FPS 04 found pinning and per-cluster tuning unavailable on Samsung phones. The core numbering is still not read on the phone.
- **Heat figures.** Report 03 (B7) gave the Fold 7's stress stability from two reviews, 45.4% and 64.3%. Replaced by D5.8.
- **The pass rule.** Report 03's rule (median at or above target, 1% low at least half the median, no crash or kill in 30 minutes) cannot prove a floor: D7.9, C7.6.
- **Report 03's sample GTA V manifest** had a 60 cap, a core mask and "VSync Half locks 30 FPS". Replaced by C7.3 and D7.8.
- **Samsung throttling (B8)** was "not settled". FPS 02 named the service and found a measured clamp on another Galaxy device: D7.12.
- **GTA V activation (B9, D2.18).** Tested on the phone: the launcher works and asks for a code, and Steam has no key for this copy (D8.9, D8.10).
- **The driver (B1).** Report 03 found one public version for the Fold 7, 0800.64.8. The phone's own log gives its driver: D5.1.
- **The cache switch (B14).** `FEX_DISKCACHE` was "unverified"; report 11 confirmed it exists (corrections log).
- **Presentation.** Reports 03 and 05 assume GameNative presents through its X server. Report 08: Gamescope is its default on Adreno since v1.4.0 (corrections log).
- **The phone.** Report 05 wrote of a 12 GB Fold 7 that might be on Android 17. The owner's phone has 16 GB and runs Android 16 (D1.1, D5.1).
- **Banana Native's press figure** of 25–30 fps in report 05 was frame-generated from about 15 (D3.3). Its own figures and its driver advice are D3.1; its version and key change are D3.6.
- **Hookshot** as the main Switch 2 project, and its version in report 05: report 06 gave v3.0.1 (21 Nov 2026), and report 08 found Triforce taking over, with no project shipping an Android build (D3.5).
- **Report 05's sources (D2.6, D2.14).** Report 11 (row D21) could not verify "Shipwright-Ports v9.3.1" or Jet Force Gemini's pull request #35. Both were read at their sources on 3 December 2026 and exist as report 05 says. But "proven" has no measurement behind it; the pull request is still open and was tested on one handheld; and its line count leaves about 640 lines that report 05's "leaving about 560" missed.

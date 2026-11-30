# Compiler

Research notes on running Windows PC games, recompiled console ports and emulated games on Android, specifically on a Samsung Galaxy Z Fold 7 (Snapdragon 8 Elite for Galaxy, Adreno 830), and on what could be built to make that work better.

## Research

| # | Report | Date | Covers |
|---|---|---|---|
| 01 | [Running Windows PC games on a Galaxy Z Fold 7](research/01-windows-pc-games-on-galaxy-z-fold-7.md) | 2026-11-30 | Feasibility of GTA V, GTA VI and NFL Street; recompilation vs. compatibility layers vs. console emulation vs. streaming; GameNative setup guide |
| 02 | [Cutting-edge fixes, build-vs-use verdict and roadmap](research/02-cutting-edge-fixes-build-vs-use-roadmap.md) | 2026-11-30 | Adreno 830 driver state and driver order; reliability playbook; FEX/Box64/ARM64EC translation speed; NFL Street Reborn on Android Dolphin; whether to build a recompiler; ranked build roadmap |
| 03 | [Running recompiled PC ports, and closing the open questions](research/03-running-recompiled-ports-and-open-questions.md) | 2026-11-30 | Runtime paths for recompiled and decompiled ports (native Android first, GameNative as fallback); answers and on-device experiment designs for open questions B1–B14; runtime-selection manifest schema; extended benchmark harness; updated roadmap |
| 04 | [Getting past AVX-to-NEON translation: native ARM64 builds for recompiled ports](research/04-native-arm64-builds-vs-avx-translation.md) | 2026-11-30 | Why AVX translation is a small cost for these ports; how FEX and Box64 handle AVX on NEON; native Android builds as the answer; options table; build outlines; measurement plan E-A4 |
| 05 | [A long-term, day-one system for running new recompilations](research/05-day-one-system-for-new-recompilations.md) | 2026-11-30 | What the "Ocarina of Time recompile" actually is (the N64 OoT: Recompiled, and the Switch 2 remake recompiles); what new recompiles ship; a ranked runtime ladder; Windows ARM64 builds in Wine; tool architecture, manifest v2 and phased roadmap |

## Corrections log

Later reports overturned some assumptions in earlier ones. The earlier reports have been fixed in place, with each fix marked "Corrected" or "superseded", and each has a summary of its corrections at the top. This table records what changed.

| Earlier assumption | Made in | Corrected by | Current position |
|---|---|---|---|
| GTA V is held near 30 FPS by x86-to-ARM translation of its simulation | 01 | 02 | Mostly a configuration artefact: the game's default "VSync Half" setting locks 30 FPS. Plan for 40–50 FPS bursts and a 30–40 FPS sustained cap (an estimate; no controlled Fold 7 run exists yet) |
| Use a Box64 or FEX speed preset, and cap frames with the game's own VSync | 01 | 02 | A bionic container with ARM64EC Proton 11 and FEX; the game's VSync off; the frame cap set in the launcher; the GPU clock floor raised |
| Mature Turnip builds don't cover the Adreno 830, so use the Vortek wrapper | 01 | 02 | A830 support has been upstream since Mesa 26.1.0 and community A8xx builds carry fixes. Vortek is a last resort. A8xx Turnip is still experimental |
| NFL Street Reborn on Android is an unverified idea | 01 | 02, 03 | The pre-3.0 release has been shown running in official Dolphin for Android. Version 3.0 is unconfirmed, and online play is PC-only |
| A clip-on cooler helps a lot | 01 | 02, 03 | Plausible, but no Fold 7 measurements were found |
| Pin GTA V to the "big cores" (mask `f8`) and park launchers on small cores | 02 | 03 | The 8 Elite has 2 prime + 6 performance cores and no small cores. Use report 03's masks and pin from inside the container. The gain is unverified on this chip |
| Mesa merge request 46551 may not have landed | 02 | 03 | Merged on November 20, 2026 |
| A ReXGlue Gears of War 2 port ships an Android APK | 02 | 03 | Could not be verified |
| Recompiled ports are AVX-heavy, and AVX-to-NEON translation is a large cost | 03 | 04 | They are mostly SSE-level code. Only Unleashed Recompiled requires AVX. The cost is small |
| Windows ARM64 builds in Wine are unproven or not viable | 03, 04 | 05 | Workable since a November 9, 2026 fix in GameNative's Proton 11. A self-built Windows ARM64 binary is the second-choice path |
| A profile-guided ahead-of-time translator on FEX is worth building | 02, 03 | 04, 05 | Dropped for recompiled ports. Native ARM64 builds are the better investment |
| The "Ocarina of Time recompile" is part of Zelda 64: Recompiled | request for 05 | 05 | It isn't. OoT: Recompiled is a separate, Windows-only N64 project, and a separate group of projects recompiles the Switch 2 remake |

## Ground rules

This repository holds original documentation, configs and scripts only. No game binaries, game assets, decompiled game code, or packages that bundle them.

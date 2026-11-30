# Compiler

Research notes on running Windows PC games on Android, specifically on a Samsung Galaxy Z Fold 7 (Snapdragon 8 Elite for Galaxy, Adreno 830), and on what could be built to make that work better.

## Research

| # | Report | Date | Covers |
|---|---|---|---|
| 01 | [Running Windows PC games on a Galaxy Z Fold 7](research/01-windows-pc-games-on-galaxy-z-fold-7.md) | 2026-11-30 | Feasibility of GTA V, GTA VI and NFL Street; recompilation vs. compatibility layers vs. console emulation vs. streaming; GameNative setup guide |
| 02 | [Cutting-edge fixes, build-vs-use verdict and roadmap](research/02-cutting-edge-fixes-build-vs-use-roadmap.md) | 2026-11-30 | Adreno 830 driver state and driver order; reliability playbook; FEX/Box64/ARM64EC translation speed; NFL Street Reborn on Android Dolphin; whether to build a recompiler; ranked build roadmap |
| 03 | [Running recompiled PC ports, and closing the open questions](research/03-running-recompiled-ports-and-open-questions.md) | 2026-11-30 | Runtime paths for recompiled and decompiled ports (native Android first, GameNative as fallback); answers and on-device experiment designs for open questions B1–B14; runtime-selection manifest schema; extended benchmark harness; updated roadmap |
| 04 | [Getting past AVX-to-NEON translation: native ARM64 builds for recompiled ports](research/04-native-arm64-builds-vs-avx-translation.md) | 2026-11-30 | Why AVX translation is a small cost for these ports (corrects report 03); how FEX and Box64 handle AVX on NEON; native Android builds as the answer; options table; build outlines; measurement plan E-A4 |

## Ground rules

This repository holds original documentation, configs and scripts only. No game binaries, game assets, decompiled game code, or packages that bundle them.

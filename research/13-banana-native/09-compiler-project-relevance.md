# 13.9 What the Compiler project can take from Banana Native

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins. Section 9.4's architecture is the decision [report 11](../11-claude-fact-check-of-gemini-f7rk-unified.md) already made: a thin shell over separately updated apps, and no new Wine, Proton, JIT or translator.

## 9. Relevance to the Compiler Project

### 9.1 Can you fork it? Yes, but note the licence split.

> **Corrected later on 2 December** by the [design-patterns study, section 06](design-patterns-and-engines/06-licensing-and-legal.md). Upstream Ryujinx's translator is MIT. The GPL-3.0-or-later parts are one translator file ported from Eglantine (`InstEmitAmpereMesh.cs`) and the frame generation ported from Eden. Banana Native's `android/NOTICE.md` says every APK that carries the on-device packer is a GPL-3.0-or-later work, so the official app, and this repository's Banana Native F7 build, are GPL-3.0-or-later as a whole. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/NOTICE.md` lines 22–24, read 3 Dec 2026; [banana/README.md](../../banana/README.md), "Your prepared game keeps working"; chain D4.23):* a third route also applies. The mesh drawing through compute, after Hokkaido's (`vka_memu*`, `memu/`), makes every `libnxhost.so` GPL-3.0-or-later. The F7 build copies the official packer libraries byte for byte, so every F7 APK is GPL-3.0-or-later even without frame generation. The text below is the original research.

- **Mixed licence.** Banana Native's own code is MIT: the README says "nxnative's own files keep their MIT licence", so you can fork and modify them as long as you keep the copyright notices (seedds, Swap2-Native contributors, EddizEge). The README is equally clear that "the shader translator built from it is GPL-3.0-or-later (dm/third_party/ryujinx)". If your Compiler distribution includes that translator, the GPL-3.0 copyleft applies to that component and its derivatives, so keep it as a separable tool or plan for GPL compliance. Mesa Turnip and dav1d carry their own licences; check each one when you vendor code.
- **Do not redistribute extracted Qualcomm driver blobs** (891.x). Banana Native itself avoids hosting them ("We do not host driver files"); copy that approach. This repository's rules already forbid GPU driver blobs.
- **Build stack:** Python 3 tooling (`pyproject.toml`) for packing; C host (`libnxhost.so`) via CMake/NDK; Java launcher via Gradle; Forgejo Actions CI; clang-tidy "ratchet" lint. Hokkaido shows a clean integration pattern: upstream sources vendored under `src/android/banana/upstream/` with local changes kept as patch files, plus a `build_bananative_native.sh`.

### 9.2 What to reuse for a unified, high-FPS launcher

| Banana Native feature | How it maps to Compiler |
|---|---|
| AOT "pack" (code rewrite + shader pre-translation, incremental re-prepare) | Same idea for PC titles: pre-build DXVK/VKD3D pipeline caches and Box64/FEX translation caches per game, ship them as importable packs (on the owner's phone only: caches never go in this repository) |
| Per-game profiles plus a one-tap "Recommended for this phone" keyed on the driver version. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/games/0400486024DEC000/game.tsv` lines 98–106, read 3 Dec 2026; F7 patch 0002; chain D18.12):* only its driver pick, and in the F7 build Keep cave walls, is keyed on the driver: Qualcomm's own driver (ID 8) from 0x80320000. The Performance preset and Full vegetation off apply on every phone, to settings the player has not set | A per-game, per-driver config database with Fold 7 presets (cover vs inner screen) |
| AdrenoTools-zip driver manager with per-game selection | Already standard in Winlator/GameNative; unify it into one manager across all engines |
| LSFG frame generation with your own `Lossless.dll` | Can be shared across engines at the Vulkan present layer |
| Frame cap tied to GPU clock floor and power hints; heat pause; overlay thermal dot | Key to "consistent FPS" on a phone that kept only 45.4% of its starting score in HotHardware's stress test |
| Log digest bot, readiness check, device-report tables | Copy outright for triage |
| Dual update sources plus an export/import path for signing-key changes | Plan for key rotation from day one |

### 9.3 Gaps you would have to build yourself

1. **x86/x86-64 execution.** Banana Native has none. You need Box64 or FEX (ARM64EC in Wine) as in GameNative/Winlator.
2. **The D3D path.** You need DXVK/VKD3D-Proton plus Turnip tuning for Adreno 830 (including mesh-shader-free paths).
3. **Day-one support.** Banana Native supports specific game *versions* through hand-made profiles. A new release or update needs a new profile and re-prepare. A true day-one system needs generic HLE coverage, not per-title patches. nxnative's "survey + provisional profile" mechanism is the closest starting point, and it may still fail to boot a game.
4. **Store, DRM and anti-cheat.** Banana Native has none of this. GTA Online's BattlEye will remain blocked under any translation layer.
5. **Fold-aware rendering.** Issue #74 is still open upstream. Contributing a proper fold/unfold-continuity path would help both projects.

### 9.4 Recommended architecture (the researcher's position)

Build **Compiler** as a launcher/orchestrator with pluggable engines:

- **(a)** a Banana Native-derived engine for Switch 2/Switch titles;
- **(b)** a GameNative/Winlator-derived Wine + FEX/Box64 + DXVK/VKD3D engine for Windows games and Windows-only recompiles;
- **(c)** native ARM64 builds wherever source exists (N64Recomp ports, Ship of Harkinian, Dolphin for NFL Street Reborn).

Share the driver manager, LSFG, thermal governor, per-game profile database and logging across all three. This is the only path that satisfies "high, consistent FPS" and "one unified solution" at the same time. Adopting Banana Native wholesale does not.

*Repository note:* in this repository the "engines" are separately updated apps (GameNative with the F7 Wine patches, the Banana Native F7 build, Dolphin, native ports) under a thin shell, the `f7` kit and its manifests (report 11, STATE.md). Shared pieces such as a frame cap that steps down on heat are patched into each app (GameNative F7 patch 0001, Banana Native F7 patches 0005 and 0015), because one Android app cannot drive another app's renderer. *Corrected 3 Dec 2026 (the headers of GameNative F7 patch 0001 in `kit/gamenative/patches/` and Banana Native F7 patches 0005 and 0015 in `banana/patches/`, read 3 Dec 2026; chain D4.19):* the heat steps are GameNative F7 0001 and Banana Native F7 0015 (**Automatic settings**, off by default: 20 fps while the phone is warm or in open areas). Banana Native F7 0005 makes the GPU clock floor follow the frame; it is not a heat step.

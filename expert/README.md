# Expert notes on Mesa, FEX, DXVK and Dolphin

**What this is.** A reference that a Claude session reads before it works on the four programs under your games:

- **Mesa**, for Turnip, the open driver for the phone's Adreno 830 GPU;
- **FEX**, which runs the games' x86 code on the phone's ARM cores;
- **DXVK**, which turns Direct3D 8 to 11 into Vulkan;
- **Dolphin**, the GameCube and Wii emulator.

Every statement was read in the exact source code of 2 and 3 December 2026. A checker proves that every file, function, commit and quote named here exists in that code.

**What it changes for you.** Nothing on the phone. It helps later sessions when a problem sits in a driver, the translator or an emulator: they open the right part of the code instead of guessing from memory.

**How to use it.** Begin a session with "Read `expert/README.md`, then the files for this problem", and describe the problem. For example:

- "GTA V flickers on Turnip but not on Qualcomm's driver. Use `expert/` to find the likely cause."
- "Dolphin stutters the first time an effect appears. Which settings and which code are involved?"

## What Claude may do in each project

Each project set its own rules for AI tools in 2026. In short:

| Project | Code from Claude | Sending anything to the project |
|---|---|---|
| Mesa | Allowed, marked in the commit ("Assisted-by: LLM" or "Generated-by: LLM"), except in nine folders Mesa lists | Never by Claude. You send it, in your own words |
| FEX | Not for the project: FEX accepts no AI-written code. Changes only for your own builds | Never by Claude |
| DXVK | Allowed if you can explain every line. No AI line in the commit: you say in the pull request that AI helped | Never by Claude. DXVK wants only people to write to it |
| Dolphin | Only for Dolphin's own machinery, such as the Android app or the Vulkan back end, and only to help you: you say so, and each commit carries 🤖. Never anything about how the console behaves | Never by Claude. Pull requests from AI agents are closed |

The full rules, quoted from each project, are in [00-ai-rules.md](00-ai-rules.md). Whatever you send, you answer for it.

## How it stays correct

- Each file names the exact upstream version it was checked against ([pins.json](pins.json)).
- When the projects move on, [REFRESH.md](REFRESH.md) says how a session updates the files. Corrections are listed in [CHANGELOG.md](CHANGELOG.md).
- Nothing from a game is in this folder, and nothing about you.

The four projects' licences: Mesa is mostly MIT, with each file's terms in its SPDX line (`docs/license.rst`). FEX is MIT (`LICENSE`). DXVK uses the zlib/libpng licence (`LICENSE`). Dolphin is mostly GPL 2.0 or later (`COPYING`). The files here quote only short excerpts.

---

## For an AI session: start here

1. Read [00-ai-rules.md](00-ai-rules.md) for the project you will touch. It decides what you may write at all.
2. Read [01-stack-on-the-fold7.md](01-stack-on-the-fold7.md) when the problem is on the owner's phone or could sit in more than one project. It shows how the four connect and which file to open for a symptom.
3. Open the project's index:

   | Project | Index | What it covers |
   |---|---|---|
   | Mesa | [mesa/README.md](mesa/README.md) | Tree and build, NIR, the Vulkan runtime, Turnip, ir3, Adreno generations, debugging, Android |
   | FEX | [fex/README.md](fex/README.md) | Front end and IR, the ARM64 back end, flags and x87, memory ordering, the code cache, Linux mode, Wine's ARM64EC and WOW64 |
   | DXVK | [dxvk/README.md](dxvk/README.md) | The device and CS thread, memory, pipelines, the dxbc-spirv compiler, D3D11, D3D9, D3D8, presentation, driver requirements |
   | Dolphin | [dolphin/README.md](dolphin/README.md) | Its software only: the core, the JIT, the video code, the Vulkan back end, the Android app, configuration, tools |

4. Before you trust a statement for a newer version than the pin, run the checker on the file:

   ```text
   expert/tools/fetch_sources.sh ~/expert-src --pinned        # or --latest
   EXPERT_SRC=~/expert-src python3 -I expert/tools/check_anchors.py --notes expert/<project>/<file>.md
   ```

5. To add to or correct a file, follow [CONVENTIONS.md](CONVENTIONS.md): read the code at the pin, anchor every statement, label what was not read in the source, and record the correction in [CHANGELOG.md](CHANGELOG.md).

The files are written for an AI reader: the model of each subsystem first, then the map, the mechanisms with their reasons, invariants (`I1`, `I2`, …), pitfalls taken from real fixes (`P1`, `P2`, …), how to change and check it, what was moving at the pin, and what was not read.

# Link 19, continued: Dolphin and the native ports

The rest of [link 19](19-dolphin-and-native-ports.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 19 and number on from that file's (`python3 kit/f7.py chain next 19`); the two files are one link, read in order. `f7 chain link 19` shows both.

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M19.1 | NFL Street in Dolphin | [Adreno 830 report](../research/adreno-830/README.md), section 4.4 | Why 2609b, the settings, the GPU Driver item, Turnip, rotation, the handheld figures, Reborn. |
| M19.2 | Ship of Harkinian and ANGLE | [Adreno 830 report](../research/adreno-830/README.md), section 4.5 | The ports' OpenGL ES line, the black-screen fix, the ANGLE commands. |
| M19.3 | The rotation read and the Dolphin A/Bs | [Adreno 830 report](../research/adreno-830/README.md), section 9.1 | Test 5 (falsePrerotation); test 15, the three Dolphin A/Bs, is in 9.3. |
| M19.4 | Every emulator on the Adreno 830 | [emulator note](../research/adreno-830/notes/emulator-ecosystem.md), "Per-emulator table" | Driver, settings and known bugs per emulator. |
| M19.5 | Same-chip handheld figures | [emulator note](../research/adreno-830/notes/emulator-ecosystem.md), "Same-chip handhelds" | The Odin 3 Portal's benchmarks, sustained and peak ratios, Monster Hunter Tri. |
| M19.6 | Dolphin's source, line by line | [emulator check](../research/adreno-830/notes/verification/emulator-ecosystem.verify.md), "Verdicts" | Driver-bug table, tags, GPU Driver condition, GN7.ini, defaults, ATN's figures. |
| M19.7 | Menus and the per-game backend | [emulator check](../research/adreno-830/notes/verification/emulator-ecosystem.verify.md), "2. Dolphin for Android's exact menu names" | Each menu name, and the code that honours a game's backend. |
| M19.8 | What the emulator note missed | [emulator check](../research/adreno-830/notes/verification/emulator-ecosystem.verify.md), "Further findings" | 2609a's blind version check, Reborn's Xbox build, ATN's contradictions, framebuffer fetch. |
| M19.9 | Rotation, Game Booster+ and the ANGLE switch | [platform check](../research/adreno-830/notes/verification/platform-vendor-features.verify.md), "Further findings" | Dolphin ignoring SUBOPTIMAL, the ANGLE switch that cannot be forced, Game Booster+'s history. |
| M19.10 | Dolphin's config and launch; the native ports | [design study 02](../research/13-banana-native/design-patterns-and-engines/02-engines.md), "Dolphin for Android" | User folder, per-game INI, ES-DE's launch rule; the ports table follows. |
| M19.11 | The kit's NFL Street helper | [nfl.py](../kit/f7kit/nfl.py) | The image check, the INI text and the steps file. |

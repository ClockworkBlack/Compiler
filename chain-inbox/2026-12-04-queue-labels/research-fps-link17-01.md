# research/fps, link 17: Banana Native's frame-rate settings table and GTA V's in-game settings

> **Slice:** `research-fps-link17-01` · **Prefix:** `UC` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 6 data lines (marked `src` or `repo`)

The most useful finding, read in Banana Native v0.3.54's own files: **Full game speed** (Banana's frame-rate decoupling) acts only for games whose profile opts in, and Ocarina's profile has no such row, so below its frame step Ocarina still slows with the frame rate. Also re-read in the game's note (Adreno 840, system driver, 12 Nov 2026): Full vegetation off saves 1.7 ms (41.0 against 42.7 ms), a hidden "Max performance" resolution level measured 37.2 ms, and Unlocked frame rate does not raise fps. Most of the settings table is already held in links 3, 6, 7 and 18 (D3.8, D3.23, D6.9, D7.3, D18.20, D18.22, D18.25) or staged (YAD20, TPD2, TPD4, TFD3, YED7, TSD7). GTA V's in-game settings are held or staged (D1.9, D1.12, D1.20, YED1–YED4, YFD13); only the `-frameLimit` warning had no source.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Every frame-rate or pacing setting (exact names) | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Every frame-rate or pacing setting (exact names)" | UCD1, UCD2, UCD3, UCD4; the Upscaler row is staged as YAD20, Shadow range as TPD2, Instanced draws, Classic render passes and Background pipelines as TPD4, Use fast cores as TFD3, RAM saver and Soft textures as YED7, the texture cache's reserve as TSD7 | D3.8, D3.23, D3.1, D6.9, D7.3, D7.33, D18.20, D18.22, D18.25, D18.23, D6.29, D3.22 |
| 8. In-game settings | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 8 | UCD5, UCD6; the rest held or staged (YED1 `-ignoreDifferentVideoCard`, YED2 borderless 1280x720, YED3 `-benchmark`, YED4 the Normal level, YFD13 Enhanced's 8 GB) | D1.9, D1.12, D1.20, D8.12, S17.33 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UCD1 | Banana Native's **Full game speed** (frame-rate decoupling, `DM_FPS_DECOUPLE`, default 1) works only in games whose profile opts in with an `fps_decouple` row (`docs/env_switches.tsv` line 74 at v0.3.54, `41b24b42ee`, public mirror Kaoz625/BananaNative, read 4 Dec 2026); Ocarina's profile (`dm/games/0400486024DEC000/game.tsv`, same tag) has no `fps_decouple` row, so the switch does nothing for it. | [doc] | src | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Every frame-rate or pacing setting (exact names)" | link 18; adds to XXL4 (staged: Ocarina's speed follows its frame rate) and D7.33 |
| UCD2 | Ocarina's **Full vegetation** off measured 41.0 ms of GPU a frame against 42.7 ms on, at the Kokiri Forest path, Quality, on an Adreno 840 phone with Qualcomm 842.44 (12 Nov 2026, Banana Native's game note at v0.3.54, `dm/games/0400486024DEC000/README.md` lines 46 and 67, read 4 Dec 2026). | [other] (Adreno 840 phone) | src | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Every frame-rate or pacing setting (exact names)" | link 3; adds to D3.8 and D6.9; staged again as TYD1 |
| UCD3 | Banana Native has a fourth resolution level, "Max performance", not offered to players: 37.2 ms of GPU a frame (25.6 fps) against Performance 39.0 ms (24.4 fps) and Quality 42.7 ms (22 fps), same spot and phone as UCD2 (game note at v0.3.54, lines 46 and 67, read 4 Dec 2026). | [other] (Adreno 840 phone) | src | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Every frame-rate or pacing setting (exact names)" | link 3; adds to D3.8 and YAD19 (staged: the resolution presets) |
| UCD4 | Ocarina's **Unlocked frame rate** (Game options, off) "does not raise fps", so the profile keeps it off (game note at v0.3.54, line 46, read 4 Dec 2026). | [doc] | src | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Every frame-rate or pacing setting (exact names)" | link 18; adds to D18.22 |
| UCD5 | GTA V's `-frameLimit` start option, with VSync on, caps the frame rate at a fraction of the refresh rate (the 30 fps lock kind), so report 01 took `-frameLimit 2` out of its `commandline.txt`; no source for the option's behaviour is given in report 01 or the ledger: it needs a game-side reference or a test. | [lead] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 8 | link 17; adds to S17.33 (the game's VSync off) and D7.8 |
| UCD6 | GTA V Enhanced's stated PC minimum includes a 4 GB GPU (GTX 1630 or RX 6400 class), beside 8 GB of RAM and 105 GB on an SSD (system requirements as report 01 read them, Nov 2026, via a third-party requirements page). | [vendor] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 8 | link 8; adds to D1.12 and YFD13 (staged: the 8 GB RAM minimum) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UCL1 | On the Fold 7 Ocarina has no switch that keeps game speed at low frame rates: where a scene runs under the 20 fps step (the porch at 11–12 fps in the runs of 3–4 Dec), the game itself runs slow, so a floor test there measures slow motion as well as low fps. | UCD1, XXL4, HD44 | link 7 (C7.1) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The note's table says Full game speed is "on" for "games that follow their measured rate"; for Ocarina it is not available at all, as its profile does not opt in (UCD1).

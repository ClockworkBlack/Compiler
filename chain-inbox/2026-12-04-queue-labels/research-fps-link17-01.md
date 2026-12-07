# research/fps, link 17: Banana Native's frame-rate settings table and GTA V's in-game settings

> **Slice:** `research-fps-link17-01` · **Prefix:** `UC` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 4 of 6) (marked `src` or `repo`)

The most useful finding, read in Banana Native v0.3.54's own files: **Full game speed** (Banana's frame-rate decoupling) acts only for games whose profile opts in, and Ocarina's profile has no such row, so below its frame step Ocarina still slows with the frame rate. Also re-read in the game's note (Adreno 840, system driver, 12 Nov 2026): Full vegetation off saves 1.7 ms (41.0 against 42.7 ms), a hidden "Max performance" resolution level measured 37.2 ms, and Unlocked frame rate does not raise fps. Most of the settings table is already held in links 3, 6, 7 and 18 (D3.8, D3.23, D6.9, D7.3, D18.20, D18.22, D18.25) or staged (YAD20, TPD2, TPD4, TFD3, YED7, TSD7). GTA V's in-game settings are held or staged (D1.9, D1.12, D1.20, YED1–YED4, YFD13); only the `-frameLimit` warning had no source.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Every frame-rate or pacing setting (exact names) | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Every frame-rate or pacing setting (exact names)" | UCD1, UCD2, UCD3, UCD4; the Upscaler row is staged as YAD20, Shadow range as TPD2, Instanced draws, Classic render passes and Background pipelines as TPD4, Use fast cores as TFD3, RAM saver and Soft textures as YED7, the texture cache's reserve as TSD7 | D3.8, D3.23, D3.1, D6.9, D7.3, D7.33, D18.20, D18.22, D18.25, D18.23, D6.29, D3.22 |
| 8. In-game settings | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 8 | UCD5, UCD6; the rest held or staged (YED1 `-ignoreDifferentVideoCard`, YED2 borderless 1280x720, YED3 `-benchmark`, YED4 the Normal level, YFD13 Enhanced's 8 GB) | D1.9, D1.12, D1.20, D8.12, S17.33 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UCD5 | GTA V's `-frameLimit` start option, with VSync on, caps the frame rate at a fraction of the refresh rate (the 30 fps lock kind), so report 01 took `-frameLimit 2` out of its `commandline.txt`; no source for the option's behaviour is given in report 01 or the ledger: it needs a game-side reference or a test. | [lead] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 8 | link 17; adds to S17.33 (the game's VSync off) and D7.8 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The note's table says Full game speed is "on" for "games that follow their measured rate"; for Ocarina it is not available at all, as its profile does not opt in (UCD1).

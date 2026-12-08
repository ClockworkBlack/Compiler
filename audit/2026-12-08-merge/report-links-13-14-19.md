# Links 13, 14 and 19: our lines ported onto the base lineage (8 Dec)

**Result:** our 164 changed lines in links 13 (Wine, Proton, FEX), 14 (DXVK) and 19 (Dolphin and ports) are on the base lineage's pages. 108 were already there and are mapped, not copied; 19 new lines and 27 edits were ported; 8 conflicts were settled (5 ours, 3 base); 2 were dropped. Mapping: [map-links-13-14-19.tsv](map-links-13-14-19.tsv). (Written by the orchestrator from the agent's report; the agent could not write files other than the table.)

| Link | Our new IDs | Our edited lines |
|---|---|---|
| 13 | 27 | 19 |
| 14 | 33 | 29 |
| 19 | 42 | 14 |

## New lines on the base's last pages
- Link 13 (page 5): D13.385 (DroidDeck-Proton 11-14.3 and 11-14.4; the `xlulx` copy report 08 cites now answers 404), D13.386 (GameNative 1.4.1's seven per-program FEX files and the values it writes; refines D8.52), O13.32 (the FEX preset for play through Rockstar's launcher), O13.33 (a `Launcher.exe.json` FEX file in place of patch 0009).
- Link 14 (page 6): L14.80 (the DXVK ladder, one change a step), L14.81 (what the step to gplasync 2.7.1-1 carries; the bisect order), L14.82 (import the hub's gplasync 3.1.1-1 with `DXVK_ASYNC=1` typed), L14.83 (keep 2.4.1-gplasync on Qualcomm's driver), C14.12 (the ladder as a conclusion).
- Link 19 (page 5): D19.392 (Dolphin's emulated CPU on one thread), D19.393 (no performance-hint session, no pinned threads), L19.69–L19.73 (CPU thread under Samsung's cap is the risk to 60; the 2x/3x arm doubles as the CPU-or-GPU test; `f7 bench` sees the game's own rate; the picture's direction is Dolphin's setting; a fold voids a run), C19.10 (checks before an arm counts), S19.14 (Statistics overlays, render_times.txt), S19.15 (Host GPU log), O19.28 (NFL Street 2's own frame rate), M19.12 (the Dolphin expert notes).

## Conflicts
- **Patch 0001 to WineHQ: the base wins.** It withdrew that route (D13.256–D13.258: Wine's rule against AI-written code). Our L13.10, C13.3 and B13.5 were not ported; our STATE line "0001 can go in during the code freeze" is not carried over.
- **The one-change DXVK order and bisect: ours wins** (after the 3 Dec audit's finding): C14.12 and L14.80; C14.4 and L14.15 marked partly replaced.
- **Dolphin's Screen Orientation, not the grip, sets the picture's direction: ours wins** (the base's D19.328 holds the same fact): L19.72; L19.7, C19.4 and S19.9 marked partly replaced.
- Three more settled for the base, five for ours in all: see the table's `conflict-*` rows.

## Dropped
- B13.1's addition ("a blank version_code builds 7015"): it describes our change to the Wine workflow, which the base's `f7-proton-wine.yml` lacks. Port it only if that workflow change is merged.
- B14.4's addition: covered by the base's S14.3 and D14.445; no room on page 1 (61,363 of 61,440 bytes).

## Check fixes
- Pages tables' Holds cells edited by hand (`chain page --write` would rewrite other links' first pages).
- Two loops broken: C14.3 → L14.83 → L14.74 → C14.3 (L14.74 out of L14.83's From cell); S14.2 ↔ L14.69 (L14.69 out of S14.2's From cell).

## The base's staged lines
- Covered by these ports: pool PD22, PD162, PD163 (DroidDeck) → D13.385. Already in mapped lines: PD90 (FEX-2612) = D13.18; PD110 (wine-12.0-rc1) = D13.58; PD30 (GameNative's proton-wine 11.0-3) = D13.268.
- Related, not folded (`chain-inbox/2026-12-08-code-reads/link14-dxvk.md`): CD4, gplasync's 2.4 patch turns async on unless `DXVK_ASYNC=0`, so L14.82's typed `DXVK_ASYNC=1` may be unneeded; CD13, DXVK v3.2.1 tagged 8 Dec, so the ladder's "3.2" arm may become 3.2.1.

Room left: page 13.5 about 28 KB, 14.6 about 21 KB, 19.5 about 23 KB.

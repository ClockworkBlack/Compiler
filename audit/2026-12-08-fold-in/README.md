# Step 5 fold-in: where each staged line went

8 December 2026. Eight folders staged that day in `chain-inbox/` were folded into the chain by five groups working in parallel (links 11–12; 14–15; 8, 13 and 17; 19; 5, 7 and 18), then a final pass applied the edits each group left for other links, `research/STATE.md`, [STALE-FIXED.md](../../research/STALE-FIXED.md) (the table "the research folded in (step 5)") and the corrections log in the [README](../../README.md). The staged folders were then deleted: their facts live in the chain, and their long form is the research each was staged from (below).

| Folder | Staged from | Staged lines | Went into |
|---|---|---|---|
| `2026-12-08-expert-mesa` | [Mesa expert notes](../../expert/mesa/) | 29 | links 12, 15 (and D14.3) |
| `2026-12-08-adreno-830` | [the Adreno 830 report and its notes](../../research/adreno-830/) | 26 | links 11, 12, 17 (and L10.16) |
| `2026-12-08-vulkan` | [the Vulkan track](../../research/vulkan/) | 14 | links 11, 15, 17 (and B10.6, C14.6) |
| `2026-12-08-expert-dxvk` | [DXVK expert notes](../../expert/dxvk/) | 29 | link 14 (and L7.21, D17.17, L17.12) |
| `2026-12-08-upstream-dxvk` | [the upstream DXVK track](../../research/upstream-dxvk/) | 15 | link 14 (and L17.12) |
| `2026-12-08-expert-fex` | [FEX expert notes](../../expert/fex/) | 32 | links 13, 8, 17, 7 (and D2.9, O9.10) |
| `2026-12-08-expert-dolphin` | [Dolphin expert notes](../../expert/dolphin/) | 37 | link 19 (and O11.5, C7.4, O9.9) |
| `2026-12-08-fps` | [the FPS study](../../research/fps/) | 28 | links 7, 5, 18 (and L3.6, O9.4, O9.6, O9.16) |
| All eight | | 210 | 7 dropped (XMD8, ADL3, ADL6, XDD6, XDD9, UDO1, FPD19: each already in the chain or deciding nothing), 2 merged (ADL10, ADL11); the rest are chain lines |

A staged ID (`XMD4`, `ADL1`, …) was the folder's own; the chain ID beside it is where the fact stands now. "Final pass" marks an edit made after the five groups, by the orchestrating session. `python3 kit/f7.py chain show ID` prints any chain line.

## chain-inbox/2026-12-08-expert-mesa

| Staged | Chain |
|---|---|
| XMD1 | D12.80 |
| XMD2 | D12.81 |
| XMD3 | D12.82 |
| XMD4 | D15.47 |
| XMD5 | D12.83 |
| XMD6 | D12.84 |
| XMD7 | D12.85 (with ADD14) |
| XMD8 | dropped: already in D17.15 (Invalid feature, exit(1)); its V30 parser part is a lead with no use yet |
| XMD9 | D12.86 |
| XMD10 | D12.87 |
| XMD11 | D15.48 |
| XMD12 | D12.88 |
| XMD13 | D12.89 (the `preempt_optimize` remark dropped: no use on this phone) |
| XMD14 | D12.90 |
| XMD15 | D12.91 |
| XMD16 | D12.92 |
| XML1 | L12.25 (L12.4 partly replaced) |
| XML2 | L12.26 (D12.55, L12.23 partly replaced; C11.9 narrowed) |
| XML3 | L12.27 |
| XML4 | L12.28 (with ADL11) |
| XML5 | L12.29 |
| XML6 | L15.21 |
| XML7 | L12.30 (L12.10 partly replaced) |
| XML8 | L12.31 (D14.3 names D12.92; L12.31 and O12.14 name D14.46 and L14.22) |
| XML9 | L12.32 |
| XML10 | L15.22 |
| XMO1 | O12.12 |
| XMO2 | O12.13 |
| XMO3 | O12.14 |
| Change D12.55 | marked partly replaced by D12.83, D12.95 |
| Change C11.9 | status narrowed, From adds L12.26 |
| Change L12.4 | marked partly replaced by L12.25 |
| Change D12.20 | dated by D12.80 (appended) |
| Change L12.10 | marked partly replaced by L12.30 |
| Change D15.22 | done in D15.22 (link 15) |
| Change D14.3 | done in D14.3 (link 14), naming D12.92 (final pass) |
| Change O12.1 | How to get it appended (L12.28, L12.29) |
| Change O12.5 | How to get it appended (D12.89) |
| change STATE (V30, present timing) | done (final pass) |

## chain-inbox/2026-12-08-adreno-830

| Staged | Chain |
|---|---|
| ADD1 | D11.55 |
| ADD2 | D11.56 |
| ADD3 | D11.57 |
| ADD4 | D11.58 (with ADD5) |
| ADD5 | D11.58 (its gpu_frequency part already in D11.54; kept: the AOSP labels and Samsung's compiled-out trace) |
| ADD6 | D11.59 |
| ADD7 | D11.60 |
| ADD8 | D11.61 |
| ADD9 | D11.62 |
| ADD10 | D12.94 |
| ADD11 | D11.63 |
| ADD12 | D11.64 (checked in the log, lines 172 and 177) |
| ADD13 | D12.93 |
| ADD14 | D12.85 (with XMD7; the pick-list claim not repeated: not read in GameNative's list) |
| ADL1 | L11.30 (D11.12 partly replaced; C11.5 rewritten; L10.16 rewritten in the final pass) |
| ADL2 | L11.31 (O11.2 expectation corrected) |
| ADL3 | dropped: already D11.54 and O11.3's "Added 8 Dec" expectation |
| ADL4 | L11.32 |
| ADL5 | L11.33 (C11.11 status sharpened) |
| ADL6 | dropped: L11.28 (8 Dec) already sets the memory vote against the core clock from measured runs (3.1× against 2.7×) |
| ADL7 | L11.34 |
| ADL8 | L12.33 (C12.5 status) |
| ADL9 | L11.35 |
| ADL10 | merged into L12.26 |
| ADL11 | merged into L12.28 |
| ADO1 | O11.15 |
| Change D11.12 | marked partly replaced by D10.57 |
| Change L10.16 | done (final pass): names D10.57, L11.30, L11.31 |
| Change C11.5 | rewritten (conclusion and status) |
| Change O11.2 | partly answered by D10.57; We expect corrected; How to get it updated |
| Change O11.3 | dropped: already holds (D11.54, "Added 8 Dec") |
| Change O11.12 | We expect: "Added 8 Dec, before the test" (D11.64) |
| Change C11.11 | status sharpened (L11.33) |
| Change C12.5 | status: mechanism (L12.33), From adds L12.33 |
| Change L12.23 | marked partly replaced by L12.26, L12.34 |
| ADL11 (link-17 half) | L17.18 (D17.44's nocb routes checkable with `startup`, on D17.9) |
| change STATE (doctor bullet, waves) | done (final pass) |

## chain-inbox/2026-12-08-vulkan

| Staged | Chain |
|---|---|
| VKD1 | D11.65 |
| VKD2 | D11.66 |
| VKD3 | D11.67 |
| VKD4 | D11.68 (D11.27 gets a pointer) |
| VKD6 | D17.51 |
| VKD7 | D11.69 |
| VKD8 | D11.70 |
| VKL1 | L11.36 |
| VKL2 | L11.37 (C11.8 extended) |
| VKL4 | L17.19 |
| VKL5 | L11.38 (O11.13 how-to; B10.6 names D11.70 in the final pass) |
| VKO1 | O11.16 |
| Change D11.27 | pointer appended to D11.68 |
| Change C11.8 | extended, From adds L11.37 |
| Change S17.5 (and D17.1) | done in S17.5 (link 17) |
| Change L12.23 (and D12.55) | D12.95 (the wrapper's present wait) and L12.34; L12.23 and D12.55 marked partly replaced |
| Change O11.1 | How to get it appended (L11.36, O11.16, L11.38) |
| VKD5 | D15.49 |
| VKL3 | L15.23 (C14.6 widened) |
| change C14.6 | done in C14.6 (link 14) |
| change B10.6 (VKL5) | done (final pass): its Proof names D11.70 |
| change STATE (Vulkan bullet) | done (final pass) |

## chain-inbox/2026-12-08-expert-dxvk

| Staged | Chain |
|---|---|
| XDD1 | D14.46 |
| XDD2 | D14.47 (with XDD16) |
| XDD3 | D14.48 (the FEX remark went into L14.22) |
| XDD4 | D14.49 |
| XDD5 | D14.50 (with UDD3) |
| XDD6 | dropped: the split of the 8 workers is arithmetic on the formula, and no decision rests on it (D14.18, L14.8 stand) |
| XDD7 | D14.51 |
| XDD8 | D14.52 (with XDD10); D14.26 marked partly replaced |
| XDD9 | dropped: 3.2's limiter internals; DXVK's limiter is a fallback (C14.5) and no arm runs it on 3.2 before O14.3; the Wine-timer part is a [lead] |
| XDD10 | D14.52 |
| XDD11 | D14.53; D14.27 marked partly replaced; L7.21 names it (final pass) |
| XDD12 | D14.54 (with XDD13, UDD5) |
| XDD13 | D14.54 |
| XDD14 | D14.55; S14.3 edited; D17.17 names it (final pass) |
| XDD15 | D14.56; O14.2 edited |
| XDD16 | D14.47; O14.2 edited |
| XDD17 | D14.57 |
| XDD18 | D14.58; S14.4 edited |
| XDD19 | D14.59 |
| XDD20 | D14.60 (with UDD6) |
| XDD21 | D14.61; S14.5, C14.3 edited |
| XDD22 | D14.62 |
| XDL1 | L14.22 (with UDL1); L14.21 marked partly replaced |
| XDL2 | L14.24 (with UDL4); C14.3 edited; L17.12 names it (final pass) |
| XDL3 | L14.25; O14.4, S14.2 edited |
| XDL4 | L14.26; S14.4 edited |
| XDL5 | L14.27; O14.6 edited (D14.19 left as is: L14.27 refines its rule) |
| change D14.26, S14.3, S14.4, S14.5, O14.2, O14.4, L14.16, C14.3 | done (L14.16 marked partly replaced by L14.29) |
| change D14.19 | folded as L14.27 and O14.6's "How to get it", not into D14.19's text |
| change L7.21 | done (final pass) |
| XDO1 | O14.11 |
| XDO2 | O14.12 |
| "Not staged" note (frame-rate field in expert 08 s13, 11 s10) | added to 14b's "Where the sources disagree" bullet |
| XDD11 / change to L7.21 | L7.21 names D14.53 (final pass) |
| XDD14 (link-17 half) | D17.17 names D14.55 (final pass) |

## chain-inbox/2026-12-08-upstream-dxvk

| Staged | Chain |
|---|---|
| UDD1 | D14.63 |
| UDD2 | D14.64 |
| UDD3 | D14.50 |
| UDD4 | D14.65; S14.6 edited |
| UDD5 | D14.54; S14.2 edited |
| UDD6 | D14.60 |
| UDD7 | D14.66 (with UDD8) |
| UDD8 | D14.66 |
| UDL1 | L14.22 |
| UDL2 | L14.23; L14.15 marked partly replaced. Its "double change" critique was already answered by step 4's L14.15 (plain 2.7.1 as the async-only step); folded only the import details and the missing gplasync 3.2 |
| UDL3 | L14.28; O14.5, O14.6 edited |
| UDL4 | L14.24; L17.12 names it (final pass) |
| UDL5 | L14.29 |
| change D14.25 | dropped: D14.25 records file 20's own words; L14.22 gives the three releases the step carries |
| change L14.15, L14.21, C14.4, B14.3, O14.5, O14.6, O14.7, S14.2, S14.6 | done |
| UDO1 | dropped: GameNative 03 (line 91) already lists gplasync 2.7.1-1, 2.6.2-1, 2.5.3-1, 2.4.1-1 and 2.3.1-1, which L14.21 cites through the audit; whether the bundled 2.6.1-gplasync shows in the list decides nothing |
| UDO2 | O14.13 |
| UDL4 (link-17 half) | L17.12 names L14.24 (final pass) |
| change STATE (open item 3, the DXVK bullet) | done (final pass) |

## chain-inbox/2026-12-08-expert-fex

| Staged | Chain |
|---|---|
| XFD1 | D13.62; L13.13 now names it |
| XFD2 | D13.63 |
| XFD3 | D13.64; L13.13 now names it |
| XFD4 | D13.65 |
| XFD5 | D13.66 |
| XFD6 | D13.67 |
| XFD7 | D13.68; D8.40 marked "Partly replaced by D13.68" |
| XFD8 | D17.47 |
| XFD9 | D13.69 |
| XFD10 | D13.71; L13.15 now names it |
| XFD11 | D17.49 |
| XFD12 | D7.53 (with XFD13, XFD14) |
| XFD13 | D7.53 |
| XFD14 | D7.53 |
| XFD15 | D13.72 |
| XFD16 | D17.48 |
| XFD17 | D13.73 (also S17.35) |
| XFD18 | D13.74 |
| XFD19 | D7.54 |
| XFD20 | D13.76 (final pass); D8.15 points to it |
| XFD21 | D13.75 |
| XFL1 | L13.25; C13.8's From now names it |
| XFL2 | L13.26 |
| XFL3 | L8.22; L8.9 marked "Partly replaced by L8.22" |
| XFL4 | L13.27 (rewritten on the new code read D13.70); B13.2's Proof now names O13.13 |
| XFL5 | L17.15 |
| XFL6 | L7.42 (names D17.49, D13.72 in the final pass) |
| XFL7 | L17.16, on new data D17.50 (GameNative's presets re-read at v1.4.1, 8 Dec); D17.21 now names D17.50 |
| change D8.40 | done (marked partly replaced) |
| change L8.9 | done (marked partly replaced by L8.22) |
| change kit/wine/README.md | done: dated notes in the seventh run and patch 0006's row (final pass) |
| change D17.21 | done (adds x87, names D17.50) |
| change L13.15 | done (mechanism, names D13.71) |
| change L13.13 | done (names D13.62, D13.64) |
| change O17.5 | done: its fex-cache arm split out as O17.11 (with S17.36); O17.5's "We expect" points to it |
| change O13.5 | done: names O13.12 as the second way |
| XFO1 | O13.13 |
| XFO2 | answered by a desk read of GameNative v1.4.1, now D13.70 (values "1"/"0"; seven per-program files; container Config.json per launch); L17.17 records that D8.16's file reads as meant |
| XFO3 | O13.12 |
| XFO4 | O17.12, with the setting S17.35 |
| change O9.10 | done (final pass): It decides names O13.13 |
| change D2.9 | done (final pass): points to D13.64, D13.73 |
| change STATE (F7 Wine, FEXCore preset, open items 5 and 6) | done (final pass) |

## chain-inbox/2026-12-08-expert-dolphin

| Staged | Chain |
|---|---|
| XPD1–XPD26 | D19.59–D19.84, in order (XPD1 → D19.59 … XPD26 → D19.84) |
| XPL1 | L19.21 (reworded: rests on C5.17, the cap that falls with the skin, not the replaced C5.13's "near 2.0 GHz"; the "staged XO10 of 5 Dec" is not a chain line, so the read it named is written into O19.3's How instead) |
| XPL2 | L19.22 |
| XPL3 | L19.23 |
| XPL4 | L19.24 (names O19.9 for XPO2) |
| XPL5 | L19.25 |
| XPL6 | L19.26 |
| XPL7 | L19.27 (O11.5 changed in the final pass) |
| XPL8 | L19.28 |
| XPL9 | L19.29 (C19.1 left out of its grounds, as C19.1 now rests on it) |
| XPO1 | O19.8 |
| XPO2 | O19.9 |
| change O11.5 | done (final pass) |
| change C7.4 | done (final pass): names L19.23, O19.8 |
| change C19.4, S19.9, O19.2, O19.3, C19.6, B19.5, L19.6, S19.3, C19.1, L19.16 | done in link 19 |
| (new, from XPL2/3/5/6/8) | C19.10 (the rules before an NFL Street arm counts) |
| (new, from XPD4/6, XPD15/18) | S19.14 (Statistics overlays and render_times.txt), S19.15 (Host GPU log for one start) |
| (new) | M19.12 (the expert notes) |
| XPD21 | D19.79, also cited in C19.2's status (the in-game menu opens the global settings) |
| dropped | nothing |
| change O9.9 | done (final pass): names O19.8, L19.25; It decides adds C19.10 |
| change STATE (NFL Street row, targets) | done (final pass) |

## chain-inbox/2026-12-08-fps

| Staged | Chain |
|---|---|
| FPD1 | D7.46 |
| FPD2 | D18.57 (with FPD3) |
| FPD3 | D18.57 |
| FPD4 | D7.47; D7.10 marked "Partly replaced by D7.47" |
| FPD5 | D18.58 |
| FPD6 | D7.48 |
| FPD7 | D7.49 (with the kit's 1 s poll, overrun count and `f7 report FILE`, read in the kit's code) |
| FPD8 | D7.50 (with FPD9) |
| FPD9 | D7.50 |
| FPD10 | D5.89 |
| FPD11 | D5.90 (with FPD12) |
| FPD12 | D5.90 |
| FPD13 | D5.91 |
| FPD14 | D7.51 (with FPD15) |
| FPD15 | D7.51 |
| FPD16 | D7.52 |
| FPD17 | D5.92 |
| FPD18 | D5.93 |
| FPD19 | dropped: its `[page size compat]` count is D10.68 and the map table D18.53; "a count near 50,000 points at prewarm" is moot on this install, whose warm-up has finished (D18.51, L18.19) |
| FPL1 | L7.36; L7.16 marked "Partly replaced by L7.36" |
| FPL2 | L7.37; C7.5 gains it (From and status) |
| FPL3 | L7.38; C7.7 gains it (From and status) |
| FPL4 | L7.39; C7.7's status names it. L7.15 itself not edited (a logic line naming L7.39 would make a cycle) |
| FPL5 | L7.40 |
| FPL6 | L5.44 |
| FPL7 | L5.45 |
| FPL8 | L5.46. L5.4 not edited (naming L5.46 there would make a cycle) |
| FPO1 | O7.2 |
| The three contradictions with the 4 Dec runs (README's top) | L7.41 and C7.12 (Kokiri village forecast of 20 against 12 at status 0; the study's GPU-only reading against host CPU 33–44 ms); Link's house agreement in L7.40 |
| Change L3.6 | done (final pass): names D18.57 |
| change O9.4, O9.6, O9.16 | done (final pass): name L7.38, O7.2, D7.54, L7.42, L5.45 |
| change STATE (GTA V cap, open item 5) | done (final pass) |

# Step 5 fold-in: where each staged line went

> **Merge note (8 Dec):** this fold ran on a line of work that was merged onto this repository's main line the same day ([the merge's record](../2026-12-08-merge/files-and-kit.md)). The eight staged folders named here never existed on the main line. Its chain IDs new on that line were rewritten by the merge to the IDs the lines took here (the mapping: `../2026-12-08-merge/map-*.tsv`; a line the base already held points to the base's line); an ID without the mark existed before 7 Dec and means the same on both lines.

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
| `2026-12-08-fps` | [the FPS study](../../research/fps/) | 28 | links 7, 5, 18 (and L3.6, O9.4, O9.6, O9.17) |
| All eight | | 210 | 7 dropped (XMD8, ADL3, ADL6, XDD6, XDD9, UDO1, FPD19: each already in the chain or deciding nothing), 2 merged (ADL10, ADL11); the rest are chain lines |

A staged ID (`XMD4`, `ADL1`, …) was the folder's own; the chain ID beside it is where the fact stands now. "Final pass" marks an edit made after the five groups, by the orchestrating session. `python3 kit/f7.py chain show ID` prints any chain line.

## chain-inbox/2026-12-08-expert-mesa

| Staged | Chain |
|---|---|
| XMD1 | D12.111 |
| XMD2 | D12.403 |
| XMD3 | D12.201 |
| XMD4 | D12.132 |
| XMD5 | D12.107 |
| XMD6 | D12.300 |
| XMD7 | D12.146 (with ADD14) |
| XMD8 | dropped: already in D17.15 (Invalid feature, exit(1)); its V30 parser part is a lead with no use yet |
| XMD9 | D12.198 |
| XMD10 | D12.189 |
| XMD11 | D12.197 |
| XMD12 | D12.514 |
| XMD13 | D12.515 (the `preempt_optimize` remark dropped: no use on this phone) |
| XMD14 | D12.235 |
| XMD15 | D12.99 |
| XMD16 | D12.136 |
| XML1 | L12.46 (L12.4 partly replaced) |
| XML2 | L12.26 (D12.55, L12.23 partly replaced; C11.9 narrowed) |
| XML3 | L12.59 |
| XML4 | L12.33 (with ADL11) |
| XML5 | L12.45 |
| XML6 | L15.33 |
| XML7 | L12.86 (L12.10 partly replaced) |
| XML8 | L12.32 (D14.3 names D12.136; L12.32 and O12.13 name D14.311 and L14.81) |
| XML9 | L12.44 |
| XML10 | L15.34 |
| XMO1 | O12.25 |
| XMO2 | L12.45 |
| XMO3 | O12.13 |
| Change D12.55 | marked partly replaced by D12.107, D16.94 |
| Change C11.9 | status narrowed, From adds L12.26 |
| Change L12.4 | marked partly replaced by L12.46 |
| Change D12.20 | dated by D12.111 (appended) |
| Change L12.10 | marked partly replaced by L12.86 |
| Change D15.22 | done in D15.22 (link 15) |
| Change D14.3 | done in D14.3 (link 14), naming D12.136 (final pass) |
| Change O12.1 | How to get it appended (L12.33, L12.45) |
| Change O12.5 | How to get it appended (D12.515) |
| change STATE (V30, present timing) | done (final pass) |

## chain-inbox/2026-12-08-adreno-830

| Staged | Chain |
|---|---|
| ADD1 | D11.91 |
| ADD2 | D11.91 |
| ADD3 | D11.103 |
| ADD4 | D10.227 (with ADD5) |
| ADD5 | D10.227 (its gpu_frequency part already in D10.32; kept: the AOSP labels and Samsung's compiled-out trace) |
| ADD6 | D11.282 |
| ADD7 | D16.82 |
| ADD8 | D11.275 |
| ADD9 | D11.114 |
| ADD10 | D12.446 |
| ADD11 | D11.205 |
| ADD12 | D10.191 (checked in the log, lines 172 and 177) |
| ADD13 | D14.441 |
| ADD14 | D12.146 (with XMD7; the pick-list claim not repeated: not read in GameNative's list) |
| ADL1 | L11.30 (D11.12 partly replaced; C11.5 rewritten; L10.16 rewritten in the final pass) |
| ADL2 | L11.44 (O11.2 expectation corrected) |
| ADL3 | dropped: already D10.32 and O11.3's "Added 8 Dec" expectation |
| ADL4 | L11.68 |
| ADL5 | L11.38 (C11.11 status sharpened) |
| ADL6 | dropped: C11.14 (8 Dec) already sets the memory vote against the core clock from measured runs (3.1× against 2.7×) |
| ADL7 | L11.69 |
| ADL8 | L12.84 (C12.5 status) |
| ADL9 | L11.49 |
| ADL10 | merged into L12.26 |
| ADL11 | merged into L12.33 |
| ADO1 | O11.43 |
| Change D11.12 | marked partly replaced by D10.57 |
| Change L10.16 | done (final pass): names D10.57, L11.30, L11.44 |
| Change C11.5 | rewritten (conclusion and status) |
| Change O11.2 | partly answered by D10.57; We expect corrected; How to get it updated |
| Change O11.3 | dropped: already holds (D10.32, "Added 8 Dec") |
| Change O11.12 | We expect: "Added 8 Dec, before the test" (D10.191) |
| Change C11.11 | status sharpened (L11.38) |
| Change C12.5 | status: mechanism (L12.84), From adds L12.84 |
| Change L12.23 | marked partly replaced by L12.26, L12.87 |
| ADL11 (link-17 half) | L17.22 (D17.44's nocb routes checkable with `startup`, on D17.9) |
| change STATE (doctor bullet, waves) | done (final pass) |

## chain-inbox/2026-12-08-vulkan

| Staged | Chain |
|---|---|
| VKD1 | D11.283 |
| VKD2 | D11.284 |
| VKD3 | D11.99 |
| VKD4 | D11.285 (D11.27 gets a pointer) |
| VKD6 | D17.46 |
| VKD7 | D11.98 |
| VKD8 | D11.286 |
| VKL1 | L11.70 |
| VKL2 | L11.71 (C11.8 extended) |
| VKL4 | L17.17 |
| VKL5 | L11.72 (O11.13 how-to; B10.6 names D11.286 in the final pass) |
| VKO1 | O11.26 |
| Change D11.27 | pointer appended to D11.285 |
| Change C11.8 | extended, From adds L11.71 |
| Change S17.5 (and D17.1) | done in S17.5 (link 17) |
| Change L12.23 (and D12.55) | D16.94 (the wrapper's present wait) and L12.87; L12.23 and D12.55 marked partly replaced |
| Change O11.1 | How to get it appended (L11.70, O11.26, L11.72) |
| VKD5 | D15.57 |
| VKL3 | L15.35 (C14.6 widened) |
| change C14.6 | done in C14.6 (link 14) |
| change B10.6 (VKL5) | done (final pass): its Proof names D11.286 |
| change STATE (Vulkan bullet) | done (final pass) |

## chain-inbox/2026-12-08-expert-dxvk

| Staged | Chain |
|---|---|
| XDD1 | D14.311 |
| XDD2 | D14.179, D14.180, D14.92 (with XDD16) |
| XDD3 | D14.321, D14.6, D14.112 (the FEX remark went into L14.81) |
| XDD4 | D14.427 |
| XDD5 | D14.431, D14.234, D14.239 (with UDD3) |
| XDD6 | dropped: the split of the 8 workers is arithmetic on the formula, and no decision rests on it (D14.18, L14.8 stand) |
| XDD7 | D14.275, D14.19 |
| XDD8 | D14.62 (with XDD10); D14.26 marked partly replaced |
| XDD9 | dropped: 3.2's limiter internals; DXVK's limiter is a fallback (C14.5) and no arm runs it on 3.2 before O14.3; the Wine-timer part is a [lead] |
| XDD10 | D14.62 |
| XDD11 | D14.307; D14.27 marked partly replaced; L7.21 names it (final pass) |
| XDD12 | D14.305, D14.304 (with XDD13, UDD5) |
| XDD13 | D14.305, D14.304 |
| XDD14 | D14.327, D14.329, D14.326; S14.3 edited; D17.17 names it (final pass) |
| XDD15 | D14.337, D14.338; O14.2 edited |
| XDD16 | D14.179, D14.180, D14.92; O14.2 edited |
| XDD17 | D14.220, D14.257 |
| XDD18 | D14.63, D14.71; S14.4 edited |
| XDD19 | D14.49, D14.219 |
| XDD20 | D14.404, D14.127, L14.38 (with UDD6) |
| XDD21 | D14.93; S14.5, C14.3 edited |
| XDD22 | D14.134, D14.72 |
| XDL1 | L14.81 (with UDL1); L14.21 marked partly replaced |
| XDL2 | L14.83 (with UDL4); C14.3 edited; L17.12 names it (final pass) |
| XDL3 | L14.69; O14.4, S14.2 edited |
| XDL4 | L14.47; S14.4 edited |
| XDL5 | L14.55; O14.6 edited (D14.19 left as is: L14.55 refines its rule) |
| change D14.26, S14.3, S14.4, S14.5, O14.2, O14.4, L14.16, C14.3 | done (L14.16 marked partly replaced by L14.38, L14.16) |
| change D14.19 | folded as L14.55 and O14.6's "How to get it", not into D14.19's text |
| change L7.21 | done (final pass) |
| XDO1 | O14.19 |
| XDO2 | O14.36 |
| "Not staged" note (frame-rate field in expert 08 s13, 11 s10) | added to 14b's "Where the sources disagree" bullet |
| XDD11 / change to L7.21 | L7.21 names D14.307 (final pass) |
| XDD14 (link-17 half) | D17.17 names D14.327, D14.329, D14.326 (final pass) |

## chain-inbox/2026-12-08-upstream-dxvk

| Staged | Chain |
|---|---|
| UDD1 | D14.419, D14.153, D14.152 |
| UDD2 | D14.147 |
| UDD3 | D14.431, D14.234, D14.239 |
| UDD4 | D14.85; S14.6 edited |
| UDD5 | D14.305, D14.304; S14.2 edited |
| UDD6 | D14.404, D14.127, L14.38 |
| UDD7 | D14.400, D14.394 (with UDD8) |
| UDD8 | D14.400, D14.394 |
| UDL1 | L14.81 |
| UDL2 | L14.82; L14.15 marked partly replaced. Its "double change" critique was already answered by step 4's L14.15 (plain 2.7.1 as the async-only step); folded only the import details and the missing gplasync 3.2 |
| UDL3 | L14.42, L14.15; O14.5, O14.6 edited |
| UDL4 | L14.83; L17.12 names it (final pass) |
| UDL5 | L14.38, L14.16 |
| change D14.25 | dropped: D14.25 records file 20's own words; L14.81 gives the three releases the step carries |
| change L14.15, L14.21, C14.4, B14.3, O14.5, O14.6, O14.7, S14.2, S14.6 | done |
| UDO1 | dropped: GameNative 03 (line 91) already lists gplasync 2.7.1-1, 2.6.2-1, 2.5.3-1, 2.4.1-1 and 2.3.1-1, which L14.21 cites through the audit; whether the bundled 2.6.1-gplasync shows in the list decides nothing |
| UDO2 | O14.5 |
| UDL4 (link-17 half) | L17.12 names L14.83 (final pass) |
| change STATE (open item 3, the DXVK bullet) | done (final pass) |

## chain-inbox/2026-12-08-expert-fex

| Staged | Chain |
|---|---|
| XFD1 | D13.127; L13.13 now names it |
| XFD2 | D13.242 |
| XFD3 | D13.243, D13.228, D13.78; L13.13 now names it |
| XFD4 | D13.246 |
| XFD5 | D13.129, D13.131 |
| XFD6 | D13.130 |
| XFD7 | D13.136; D8.40 marked "Partly replaced by D13.136" |
| XFD8 | D13.283 |
| XFD9 | D13.282, D13.125, D13.151 |
| XFD10 | D13.69, D13.70, D13.306; L13.15 now names it |
| XFD11 | D13.62 |
| XFD12 | D13.61 (with XFD13, XFD14) |
| XFD13 | D13.61 |
| XFD14 | D13.61 |
| XFD15 | L13.34, D13.60, D13.320 |
| XFD16 | D13.191 |
| XFD17 | D13.223, D13.235 (also S17.34) |
| XFD18 | D13.168 |
| XFD19 | D13.215 |
| XFD20 | D13.251 (final pass); D8.15 points to it |
| XFD21 | D13.325, D13.326, D13.314 |
| XFL1 | L13.57; C13.8's From now names it |
| XFL2 | L13.56, L13.32 |
| XFL3 | L13.33; L8.9 marked "Partly replaced by L13.33" |
| XFL4 | L13.68 (rewritten on the new code read D13.386); B13.2's Proof now names O13.33 |
| XFL5 | L17.20 |
| XFL6 | L7.72 (names D13.62, L13.34, D13.60, D13.320 in the final pass) |
| XFL7 | L13.77, on new data D17.50 (GameNative's presets re-read at v1.4.1, 8 Dec); D17.21 now names D17.50 |
| change D8.40 | done (marked partly replaced) |
| change L8.9 | done (marked partly replaced by L13.33) |
| change kit/wine/README.md | done: dated notes in the seventh run and patch 0006's row (final pass) |
| change D17.21 | done (adds x87, names D17.50) |
| change L13.15 | done (mechanism, names D13.69, D13.70, D13.306) |
| change L13.13 | done (names D13.127, D13.243, D13.228, D13.78) |
| change O17.5 | done: its fex-cache arm split out as O17.16 (with S17.35); O17.5's "We expect" points to it |
| change O13.5 | done: names O13.29 as the second way |
| XFO1 | O13.33 |
| XFO2 | answered by a desk read of GameNative v1.4.1, now D13.386 (values "1"/"0"; seven per-program files; container Config.json per launch); L17.21 records that D8.16's file reads as meant |
| XFO3 | O13.29 |
| XFO4 | O17.17, with the setting S17.34 |
| change O9.10 | done (final pass): It decides names O13.33 |
| change D2.9 | done (final pass): points to D13.243, D13.228, D13.78, D13.223, D13.235 |
| change STATE (F7 Wine, FEXCore preset, open items 5 and 6) | done (final pass) |

## chain-inbox/2026-12-08-expert-dolphin

| Staged | Chain |
|---|---|
| XPD1–XPD26 | D19.90, D19.92, D19.164–D19.353, in order (XPD1 → D19.90, D19.92, D19.164 … XPD26 → D19.353) |
| XPL1 | L19.69 (reworded: rests on C5.28, C5.23, L5.37, the cap that falls with the skin, not the replaced C5.13's "near 2.0 GHz"; the "staged XO10 of 5 Dec" is not a chain line, so the read it named is written into O19.3's How instead) |
| XPL2 | L19.70 |
| XPL3 | L19.71 |
| XPL4 | L19.23 (names O19.21 for XPO2) |
| XPL5 | L19.55 |
| XPL6 | L19.50, L19.35 |
| XPL7 | L19.72 (O11.5 changed in the final pass) |
| XPL8 | L19.73 |
| XPL9 | L19.61 (C19.1 left out of its grounds, as C19.1 now rests on it) |
| XPO1 | O19.28 |
| XPO2 | O19.21 |
| change O11.5 | done (final pass) |
| change C7.4 | done (final pass): names L19.71, O19.28 |
| change C19.4, S19.9, O19.2, O19.3, C19.6, B19.5, L19.6, S19.3, C19.1, L19.16 | done in link 19 |
| (new, from XPL2/3/5/6/8) | C19.10 (the rules before an NFL Street arm counts) |
| (new, from XPD4/6, XPD15/18) | S19.14 (Statistics overlays and render_times.txt), S19.15 (Host GPU log for one start) |
| (new) | M19.12 (the expert notes) |
| XPD21 | D19.262, D19.226, also cited in C19.2's status (the in-game menu opens the global settings) |
| dropped | nothing |
| change O9.9 | done (final pass): names O19.28, L19.55; It decides adds C19.10 |
| change STATE (NFL Street row, targets) | done (final pass) |

## chain-inbox/2026-12-08-fps

| Staged | Chain |
|---|---|
| FPD1 | D7.201 |
| FPD2 | D18.141 (with FPD3) |
| FPD3 | D18.141 |
| FPD4 | D18.138; D7.10 marked "Partly replaced by D18.138" |
| FPD5 | D7.79 |
| FPD6 | D7.80 |
| FPD7 | D7.202 (with the kit's 1 s poll, overrun count and `f7 report FILE`, read in the kit's code) |
| FPD8 | D7.70 (with FPD9) |
| FPD9 | D7.70 |
| FPD10 | D5.204 |
| FPD11 | D5.207, D5.208, D5.209 (with FPD12) |
| FPD12 | D5.207, D5.208, D5.209 |
| FPD13 | D5.210 |
| FPD14 | D7.203 (with FPD15) |
| FPD15 | D7.203 |
| FPD16 | D3.30 |
| FPD17 | D5.208, D5.234 |
| FPD18 | D5.240 |
| FPD19 | dropped: its `[page size compat]` count is D10.135 and the map table D18.99; "a count near 50,000 points at prewarm" is moot on this install, whose warm-up has finished (D18.52, L18.19) |
| FPL1 | L7.67; L7.16 marked "Partly replaced by L7.67" |
| FPL2 | L7.45; C7.5 gains it (From and status) |
| FPL3 | L7.68; C7.7 gains it (From and status) |
| FPL4 | L7.69; C7.7's status names it. L7.15 itself not edited (a logic line naming L7.69 would make a cycle) |
| FPL5 | L7.70 |
| FPL6 | D5.240, D5.208 |
| FPL7 | D5.204, O9.17 |
| FPL8 | D5.210, L5.68. L5.4 not edited (naming D5.210, L5.68 there would make a cycle) |
| FPO1 | O7.10 |
| The three contradictions with the 4 Dec runs (README's top) | L7.71 and C7.10 (Kokiri village forecast of 20 against 12 at status 0; the study's GPU-only reading against host CPU 33–44 ms); Link's house agreement in L7.70 |
| Change L3.6 | done (final pass): names D18.141 |
| change O9.4, O9.6, O9.17 | done (final pass): name L7.68, O7.10, D13.215, L7.72, D5.204, O9.17 |
| change STATE (GTA V cap, open item 5) | done (final pass) |

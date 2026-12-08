# Step 5 fold-in: where each staged line went

> **Merge note (8 Dec):** this fold ran on a line of work that was merged onto this repository's main line the same day ([the merge's record](../2026-12-08-merge/files-and-kit.md)). The eight staged folders named here never existed on the main line. A chain ID new on that line is written `{{ours:ID}}` until the merge replaces it by the ID the line took here; an ID without the mark existed before 7 Dec and means the same on both lines.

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
| `2026-12-08-fps` | [the FPS study](../../research/fps/) | 28 | links 7, 5, 18 (and L3.6, O9.4, O9.6, {{ours:O9.16}}) |
| All eight | | 210 | 7 dropped (XMD8, ADL3, ADL6, XDD6, XDD9, UDO1, FPD19: each already in the chain or deciding nothing), 2 merged (ADL10, ADL11); the rest are chain lines |

A staged ID (`XMD4`, `ADL1`, …) was the folder's own; the chain ID beside it is where the fact stands now. "Final pass" marks an edit made after the five groups, by the orchestrating session. `python3 kit/f7.py chain show ID` prints any chain line.

## chain-inbox/2026-12-08-expert-mesa

| Staged | Chain |
|---|---|
| XMD1 | {{ours:D12.80}} |
| XMD2 | {{ours:D12.81}} |
| XMD3 | {{ours:D12.82}} |
| XMD4 | {{ours:D15.47}} |
| XMD5 | {{ours:D12.83}} |
| XMD6 | {{ours:D12.84}} |
| XMD7 | {{ours:D12.85}} (with ADD14) |
| XMD8 | dropped: already in D17.15 (Invalid feature, exit(1)); its V30 parser part is a lead with no use yet |
| XMD9 | {{ours:D12.86}} |
| XMD10 | {{ours:D12.87}} |
| XMD11 | {{ours:D15.48}} |
| XMD12 | {{ours:D12.88}} |
| XMD13 | {{ours:D12.89}} (the `preempt_optimize` remark dropped: no use on this phone) |
| XMD14 | {{ours:D12.90}} |
| XMD15 | {{ours:D12.91}} |
| XMD16 | {{ours:D12.92}} |
| XML1 | {{ours:L12.25}} (L12.4 partly replaced) |
| XML2 | {{ours:L12.26}} (D12.55, L12.23 partly replaced; C11.9 narrowed) |
| XML3 | {{ours:L12.27}} |
| XML4 | {{ours:L12.28}} (with ADL11) |
| XML5 | {{ours:L12.29}} |
| XML6 | {{ours:L15.21}} |
| XML7 | {{ours:L12.30}} (L12.10 partly replaced) |
| XML8 | {{ours:L12.31}} (D14.3 names {{ours:D12.92}}; {{ours:L12.31}} and {{ours:O12.14}} name {{ours:D14.46}} and {{ours:L14.22}}) |
| XML9 | {{ours:L12.32}} |
| XML10 | {{ours:L15.22}} |
| XMO1 | {{ours:O12.12}} |
| XMO2 | {{ours:O12.13}} |
| XMO3 | {{ours:O12.14}} |
| Change D12.55 | marked partly replaced by {{ours:D12.83}}, {{ours:D12.95}} |
| Change C11.9 | status narrowed, From adds {{ours:L12.26}} |
| Change L12.4 | marked partly replaced by {{ours:L12.25}} |
| Change D12.20 | dated by {{ours:D12.80}} (appended) |
| Change L12.10 | marked partly replaced by {{ours:L12.30}} |
| Change D15.22 | done in D15.22 (link 15) |
| Change D14.3 | done in D14.3 (link 14), naming {{ours:D12.92}} (final pass) |
| Change O12.1 | How to get it appended ({{ours:L12.28}}, {{ours:L12.29}}) |
| Change O12.5 | How to get it appended ({{ours:D12.89}}) |
| change STATE (V30, present timing) | done (final pass) |

## chain-inbox/2026-12-08-adreno-830

| Staged | Chain |
|---|---|
| ADD1 | {{ours:D11.55}} |
| ADD2 | {{ours:D11.56}} |
| ADD3 | {{ours:D11.57}} |
| ADD4 | {{ours:D11.58}} (with ADD5) |
| ADD5 | {{ours:D11.58}} (its gpu_frequency part already in {{ours:D11.54}}; kept: the AOSP labels and Samsung's compiled-out trace) |
| ADD6 | {{ours:D11.59}} |
| ADD7 | {{ours:D11.60}} |
| ADD8 | {{ours:D11.61}} |
| ADD9 | {{ours:D11.62}} |
| ADD10 | {{ours:D12.94}} |
| ADD11 | {{ours:D11.63}} |
| ADD12 | {{ours:D11.64}} (checked in the log, lines 172 and 177) |
| ADD13 | {{ours:D12.93}} |
| ADD14 | {{ours:D12.85}} (with XMD7; the pick-list claim not repeated: not read in GameNative's list) |
| ADL1 | {{ours:L11.30}} (D11.12 partly replaced; C11.5 rewritten; L10.16 rewritten in the final pass) |
| ADL2 | {{ours:L11.31}} (O11.2 expectation corrected) |
| ADL3 | dropped: already {{ours:D11.54}} and O11.3's "Added 8 Dec" expectation |
| ADL4 | {{ours:L11.32}} |
| ADL5 | {{ours:L11.33}} (C11.11 status sharpened) |
| ADL6 | dropped: {{ours:L11.28}} (8 Dec) already sets the memory vote against the core clock from measured runs (3.1× against 2.7×) |
| ADL7 | {{ours:L11.34}} |
| ADL8 | {{ours:L12.33}} (C12.5 status) |
| ADL9 | {{ours:L11.35}} |
| ADL10 | merged into {{ours:L12.26}} |
| ADL11 | merged into {{ours:L12.28}} |
| ADO1 | {{ours:O11.15}} |
| Change D11.12 | marked partly replaced by {{ours:D10.57}} |
| Change L10.16 | done (final pass): names {{ours:D10.57}}, {{ours:L11.30}}, {{ours:L11.31}} |
| Change C11.5 | rewritten (conclusion and status) |
| Change O11.2 | partly answered by {{ours:D10.57}}; We expect corrected; How to get it updated |
| Change O11.3 | dropped: already holds ({{ours:D11.54}}, "Added 8 Dec") |
| Change O11.12 | We expect: "Added 8 Dec, before the test" ({{ours:D11.64}}) |
| Change C11.11 | status sharpened ({{ours:L11.33}}) |
| Change C12.5 | status: mechanism ({{ours:L12.33}}), From adds {{ours:L12.33}} |
| Change L12.23 | marked partly replaced by {{ours:L12.26}}, {{ours:L12.34}} |
| ADL11 (link-17 half) | {{ours:L17.18}} (D17.44's nocb routes checkable with `startup`, on D17.9) |
| change STATE (doctor bullet, waves) | done (final pass) |

## chain-inbox/2026-12-08-vulkan

| Staged | Chain |
|---|---|
| VKD1 | {{ours:D11.65}} |
| VKD2 | {{ours:D11.66}} |
| VKD3 | {{ours:D11.67}} |
| VKD4 | {{ours:D11.68}} (D11.27 gets a pointer) |
| VKD6 | {{ours:D17.51}} |
| VKD7 | {{ours:D11.69}} |
| VKD8 | {{ours:D11.70}} |
| VKL1 | {{ours:L11.36}} |
| VKL2 | {{ours:L11.37}} (C11.8 extended) |
| VKL4 | {{ours:L17.19}} |
| VKL5 | {{ours:L11.38}} (O11.13 how-to; B10.6 names {{ours:D11.70}} in the final pass) |
| VKO1 | {{ours:O11.16}} |
| Change D11.27 | pointer appended to {{ours:D11.68}} |
| Change C11.8 | extended, From adds {{ours:L11.37}} |
| Change S17.5 (and D17.1) | done in S17.5 (link 17) |
| Change L12.23 (and D12.55) | {{ours:D12.95}} (the wrapper's present wait) and {{ours:L12.34}}; L12.23 and D12.55 marked partly replaced |
| Change O11.1 | How to get it appended ({{ours:L11.36}}, {{ours:O11.16}}, {{ours:L11.38}}) |
| VKD5 | {{ours:D15.49}} |
| VKL3 | {{ours:L15.23}} (C14.6 widened) |
| change C14.6 | done in C14.6 (link 14) |
| change B10.6 (VKL5) | done (final pass): its Proof names {{ours:D11.70}} |
| change STATE (Vulkan bullet) | done (final pass) |

## chain-inbox/2026-12-08-expert-dxvk

| Staged | Chain |
|---|---|
| XDD1 | {{ours:D14.46}} |
| XDD2 | {{ours:D14.47}} (with XDD16) |
| XDD3 | {{ours:D14.48}} (the FEX remark went into {{ours:L14.22}}) |
| XDD4 | {{ours:D14.49}} |
| XDD5 | {{ours:D14.50}} (with UDD3) |
| XDD6 | dropped: the split of the 8 workers is arithmetic on the formula, and no decision rests on it (D14.18, L14.8 stand) |
| XDD7 | {{ours:D14.51}} |
| XDD8 | {{ours:D14.52}} (with XDD10); D14.26 marked partly replaced |
| XDD9 | dropped: 3.2's limiter internals; DXVK's limiter is a fallback (C14.5) and no arm runs it on 3.2 before O14.3; the Wine-timer part is a [lead] |
| XDD10 | {{ours:D14.52}} |
| XDD11 | {{ours:D14.53}}; D14.27 marked partly replaced; L7.21 names it (final pass) |
| XDD12 | {{ours:D14.54}} (with XDD13, UDD5) |
| XDD13 | {{ours:D14.54}} |
| XDD14 | {{ours:D14.55}}; S14.3 edited; D17.17 names it (final pass) |
| XDD15 | {{ours:D14.56}}; O14.2 edited |
| XDD16 | {{ours:D14.47}}; O14.2 edited |
| XDD17 | {{ours:D14.57}} |
| XDD18 | {{ours:D14.58}}; S14.4 edited |
| XDD19 | {{ours:D14.59}} |
| XDD20 | {{ours:D14.60}} (with UDD6) |
| XDD21 | {{ours:D14.61}}; S14.5, C14.3 edited |
| XDD22 | {{ours:D14.62}} |
| XDL1 | {{ours:L14.22}} (with UDL1); L14.21 marked partly replaced |
| XDL2 | {{ours:L14.24}} (with UDL4); C14.3 edited; L17.12 names it (final pass) |
| XDL3 | {{ours:L14.25}}; O14.4, S14.2 edited |
| XDL4 | {{ours:L14.26}}; S14.4 edited |
| XDL5 | {{ours:L14.27}}; O14.6 edited (D14.19 left as is: {{ours:L14.27}} refines its rule) |
| change D14.26, S14.3, S14.4, S14.5, O14.2, O14.4, L14.16, C14.3 | done (L14.16 marked partly replaced by {{ours:L14.29}}) |
| change D14.19 | folded as {{ours:L14.27}} and O14.6's "How to get it", not into D14.19's text |
| change L7.21 | done (final pass) |
| XDO1 | {{ours:O14.11}} |
| XDO2 | {{ours:O14.12}} |
| "Not staged" note (frame-rate field in expert 08 s13, 11 s10) | added to 14b's "Where the sources disagree" bullet |
| XDD11 / change to L7.21 | L7.21 names {{ours:D14.53}} (final pass) |
| XDD14 (link-17 half) | D17.17 names {{ours:D14.55}} (final pass) |

## chain-inbox/2026-12-08-upstream-dxvk

| Staged | Chain |
|---|---|
| UDD1 | {{ours:D14.63}} |
| UDD2 | {{ours:D14.64}} |
| UDD3 | {{ours:D14.50}} |
| UDD4 | {{ours:D14.65}}; S14.6 edited |
| UDD5 | {{ours:D14.54}}; S14.2 edited |
| UDD6 | {{ours:D14.60}} |
| UDD7 | {{ours:D14.66}} (with UDD8) |
| UDD8 | {{ours:D14.66}} |
| UDL1 | {{ours:L14.22}} |
| UDL2 | {{ours:L14.23}}; L14.15 marked partly replaced. Its "double change" critique was already answered by step 4's L14.15 (plain 2.7.1 as the async-only step); folded only the import details and the missing gplasync 3.2 |
| UDL3 | {{ours:L14.28}}; O14.5, O14.6 edited |
| UDL4 | {{ours:L14.24}}; L17.12 names it (final pass) |
| UDL5 | {{ours:L14.29}} |
| change D14.25 | dropped: D14.25 records file 20's own words; {{ours:L14.22}} gives the three releases the step carries |
| change L14.15, L14.21, C14.4, B14.3, O14.5, O14.6, O14.7, S14.2, S14.6 | done |
| UDO1 | dropped: GameNative 03 (line 91) already lists gplasync 2.7.1-1, 2.6.2-1, 2.5.3-1, 2.4.1-1 and 2.3.1-1, which L14.21 cites through the audit; whether the bundled 2.6.1-gplasync shows in the list decides nothing |
| UDO2 | {{ours:O14.13}} |
| UDL4 (link-17 half) | L17.12 names {{ours:L14.24}} (final pass) |
| change STATE (open item 3, the DXVK bullet) | done (final pass) |

## chain-inbox/2026-12-08-expert-fex

| Staged | Chain |
|---|---|
| XFD1 | {{ours:D13.62}}; L13.13 now names it |
| XFD2 | {{ours:D13.63}} |
| XFD3 | {{ours:D13.64}}; L13.13 now names it |
| XFD4 | {{ours:D13.65}} |
| XFD5 | {{ours:D13.66}} |
| XFD6 | {{ours:D13.67}} |
| XFD7 | {{ours:D13.68}}; D8.40 marked "Partly replaced by {{ours:D13.68}}" |
| XFD8 | {{ours:D17.47}} |
| XFD9 | {{ours:D13.69}} |
| XFD10 | {{ours:D13.71}}; L13.15 now names it |
| XFD11 | {{ours:D17.49}} |
| XFD12 | {{ours:D7.53}} (with XFD13, XFD14) |
| XFD13 | {{ours:D7.53}} |
| XFD14 | {{ours:D7.53}} |
| XFD15 | {{ours:D13.72}} |
| XFD16 | {{ours:D17.48}} |
| XFD17 | {{ours:D13.73}} (also {{ours:S17.35}}) |
| XFD18 | {{ours:D13.74}} |
| XFD19 | {{ours:D7.54}} |
| XFD20 | {{ours:D13.76}} (final pass); D8.15 points to it |
| XFD21 | {{ours:D13.75}} |
| XFL1 | {{ours:L13.25}}; C13.8's From now names it |
| XFL2 | {{ours:L13.26}} |
| XFL3 | {{ours:L8.22}}; L8.9 marked "Partly replaced by {{ours:L8.22}}" |
| XFL4 | {{ours:L13.27}} (rewritten on the new code read {{ours:D13.70}}); B13.2's Proof now names {{ours:O13.13}} |
| XFL5 | {{ours:L17.15}} |
| XFL6 | {{ours:L7.42}} (names {{ours:D17.49}}, {{ours:D13.72}} in the final pass) |
| XFL7 | {{ours:L17.16}}, on new data {{ours:D17.50}} (GameNative's presets re-read at v1.4.1, 8 Dec); D17.21 now names {{ours:D17.50}} |
| change D8.40 | done (marked partly replaced) |
| change L8.9 | done (marked partly replaced by {{ours:L8.22}}) |
| change kit/wine/README.md | done: dated notes in the seventh run and patch 0006's row (final pass) |
| change D17.21 | done (adds x87, names {{ours:D17.50}}) |
| change L13.15 | done (mechanism, names {{ours:D13.71}}) |
| change L13.13 | done (names {{ours:D13.62}}, {{ours:D13.64}}) |
| change O17.5 | done: its fex-cache arm split out as {{ours:O17.11}} (with {{ours:S17.36}}); O17.5's "We expect" points to it |
| change O13.5 | done: names {{ours:O13.12}} as the second way |
| XFO1 | {{ours:O13.13}} |
| XFO2 | answered by a desk read of GameNative v1.4.1, now {{ours:D13.70}} (values "1"/"0"; seven per-program files; container Config.json per launch); {{ours:L17.17}} records that D8.16's file reads as meant |
| XFO3 | {{ours:O13.12}} |
| XFO4 | {{ours:O17.12}}, with the setting {{ours:S17.35}} |
| change O9.10 | done (final pass): It decides names {{ours:O13.13}} |
| change D2.9 | done (final pass): points to {{ours:D13.64}}, {{ours:D13.73}} |
| change STATE (F7 Wine, FEXCore preset, open items 5 and 6) | done (final pass) |

## chain-inbox/2026-12-08-expert-dolphin

| Staged | Chain |
|---|---|
| XPD1–XPD26 | {{ours:D19.59}}–{{ours:D19.84}}, in order (XPD1 → {{ours:D19.59}} … XPD26 → {{ours:D19.84}}) |
| XPL1 | {{ours:L19.21}} (reworded: rests on {{ours:C5.17}}, the cap that falls with the skin, not the replaced C5.13's "near 2.0 GHz"; the "staged XO10 of 5 Dec" is not a chain line, so the read it named is written into O19.3's How instead) |
| XPL2 | {{ours:L19.22}} |
| XPL3 | {{ours:L19.23}} |
| XPL4 | {{ours:L19.24}} (names {{ours:O19.9}} for XPO2) |
| XPL5 | {{ours:L19.25}} |
| XPL6 | {{ours:L19.26}} |
| XPL7 | {{ours:L19.27}} (O11.5 changed in the final pass) |
| XPL8 | {{ours:L19.28}} |
| XPL9 | {{ours:L19.29}} (C19.1 left out of its grounds, as C19.1 now rests on it) |
| XPO1 | {{ours:O19.8}} |
| XPO2 | {{ours:O19.9}} |
| change O11.5 | done (final pass) |
| change C7.4 | done (final pass): names {{ours:L19.23}}, {{ours:O19.8}} |
| change C19.4, S19.9, O19.2, O19.3, C19.6, B19.5, L19.6, S19.3, C19.1, L19.16 | done in link 19 |
| (new, from XPL2/3/5/6/8) | {{ours:C19.10}} (the rules before an NFL Street arm counts) |
| (new, from XPD4/6, XPD15/18) | {{ours:S19.14}} (Statistics overlays and render_times.txt), {{ours:S19.15}} (Host GPU log for one start) |
| (new) | {{ours:M19.12}} (the expert notes) |
| XPD21 | {{ours:D19.79}}, also cited in C19.2's status (the in-game menu opens the global settings) |
| dropped | nothing |
| change O9.9 | done (final pass): names {{ours:O19.8}}, {{ours:L19.25}}; It decides adds {{ours:C19.10}} |
| change STATE (NFL Street row, targets) | done (final pass) |

## chain-inbox/2026-12-08-fps

| Staged | Chain |
|---|---|
| FPD1 | {{ours:D7.46}} |
| FPD2 | {{ours:D18.57}} (with FPD3) |
| FPD3 | {{ours:D18.57}} |
| FPD4 | {{ours:D7.47}}; D7.10 marked "Partly replaced by {{ours:D7.47}}" |
| FPD5 | {{ours:D18.58}} |
| FPD6 | {{ours:D7.48}} |
| FPD7 | {{ours:D7.49}} (with the kit's 1 s poll, overrun count and `f7 report FILE`, read in the kit's code) |
| FPD8 | {{ours:D7.50}} (with FPD9) |
| FPD9 | {{ours:D7.50}} |
| FPD10 | {{ours:D5.89}} |
| FPD11 | {{ours:D5.90}} (with FPD12) |
| FPD12 | {{ours:D5.90}} |
| FPD13 | {{ours:D5.91}} |
| FPD14 | {{ours:D7.51}} (with FPD15) |
| FPD15 | {{ours:D7.51}} |
| FPD16 | {{ours:D7.52}} |
| FPD17 | {{ours:D5.92}} |
| FPD18 | {{ours:D5.93}} |
| FPD19 | dropped: its `[page size compat]` count is {{ours:D10.68}} and the map table {{ours:D18.53}}; "a count near 50,000 points at prewarm" is moot on this install, whose warm-up has finished ({{ours:D18.51}}, {{ours:L18.19}}) |
| FPL1 | {{ours:L7.36}}; L7.16 marked "Partly replaced by {{ours:L7.36}}" |
| FPL2 | {{ours:L7.37}}; C7.5 gains it (From and status) |
| FPL3 | {{ours:L7.38}}; C7.7 gains it (From and status) |
| FPL4 | {{ours:L7.39}}; C7.7's status names it. L7.15 itself not edited (a logic line naming {{ours:L7.39}} would make a cycle) |
| FPL5 | {{ours:L7.40}} |
| FPL6 | {{ours:L5.44}} |
| FPL7 | {{ours:L5.45}} |
| FPL8 | {{ours:L5.46}}. L5.4 not edited (naming {{ours:L5.46}} there would make a cycle) |
| FPO1 | {{ours:O7.2}} |
| The three contradictions with the 4 Dec runs (README's top) | {{ours:L7.41}} and {{ours:C7.12}} (Kokiri village forecast of 20 against 12 at status 0; the study's GPU-only reading against host CPU 33–44 ms); Link's house agreement in {{ours:L7.40}} |
| Change L3.6 | done (final pass): names {{ours:D18.57}} |
| change O9.4, O9.6, {{ours:O9.16}} | done (final pass): name {{ours:L7.38}}, {{ours:O7.2}}, {{ours:D7.54}}, {{ours:L7.42}}, {{ours:L5.45}} |
| change STATE (GTA V cap, open item 5) | done (final pass) |

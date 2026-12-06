# research/fps, link 5: the start-cool routine, the reviewers' throttling data and the watt budget

> **Slice:** `research-fps-link5-01` · **Prefix:** `XU` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 4 of 15)
>
> **Folded into the chain on 5 Dec 2026:** XUD1 is chain D5.202, XUD2 D5.203, XUD3 D5.204, XUD4 D5.205, XUD5 and XUD11 together D5.206 (the fact is in section 1.6 and the manifest, not in 1.3), XUD6 D5.207, XUD7 D5.208, XUD8 D5.209, XUD10 D7.55, XUD12 D5.210, XUD13 D5.211, XUD14 D5.212 (with one added [inferred] reading, about 8 W for run E) and XUD15 D7.56; XUL3 is L5.68 and XUO1 is O20.23. Not folded: XUD9 (already D5.251), XUL1 (already L10.38) and XUL2 (already L5.65 and C5.28). Sections 1.3, "Bottom line" and "2.4 When outdoor scenes miss" staged nothing new and are cited from M22.4.

Link 5 already holds the core of these sections: the four hot sessions of 1 December, the GPU cap by thermal status, the 52 % median of the reviewers' stress runs, the 3–4 W budget, the break-even rule and the Samsung clamp. What these sections add is the reviewers' evidence behind those figures (the time course, the surface temperatures, the CPU share, MyDrivers' two measured watt points) and the start routine's smaller steps. The most important finding is a contradiction: report FPS 02 and chain C5.13 read the app's 1,996 / 1,958 MHz CPU pair at thermal status 0 as Samsung's policy, but the phone's own runs of 3–4 December (staged in `chain-inbox/2026-12-04-fold7-runs`, RD8) show the caps rising to the top clocks as headroom falls below about 0.73, still at status 0; the pair follows skin temperature inside status 0, so "policy, not heat" is not supported. The same runs read the phone's own thresholds (RD1: light 40, moderate 42, severe 45, critical 47 °C), so the borrowed Galaxy S25 Ultra table in section 1.5 is now the phone's own.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Words used here | [fps/01-action-plan](../../research/fps/01-action-plan.md), "Words used here" | XUD1 | D5.18, D5.19, D7.15, D5.31, C5.2 |
| 1.1 Every session: start cool | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 1.1 | XUD2, XUD3, XUL1 | C5.1, C5.7, D5.43, L5.11, D5.44, D5.24, D5.51, D10.15, L5.17, C5.12 |
| 2.4 When outdoor scenes miss | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 2.4 | nothing new: the steps are C5.4's targets, D5.28's cool profile, D6.5's split spacing, D7.4's render scale, D3.20's Swap2-Native figures and L3.15; the frame-step correction is D7.33 | C5.4, D5.28, D6.5, D7.3, D7.4, D3.20, L3.15, D7.33, L7.16 |
| 5. Not worth the time | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 5 | XUD4 | D5.37, L5.19, C5.11, D7.12, D4.13, D5.53, D7.33, L7.5 |
| Bottom line | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), "Bottom line" | XUL2 | D5.2, D5.3, D5.8, L7.2, D5.9, D7.12, D5.42, C5.13, D5.47, D5.51 |
| 1.3 What the owner's phone allowed on 1 December | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 1.3 | XUD5 | D5.2, D5.3, D5.4, L5.1, D5.40 |
| 1.4 The time course | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 1.4 | XUD6, XUD7 | D5.6, D5.33, D5.8 |
| 1.5 The temperature ceiling | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 1.5 | XUD8, XUD9 | D5.14, D5.38 |
| 1.6 CPU: the data conflict | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 1.6 | XUD10, XUD11 | D5.16, D5.48, L7.15 |
| 1.7 The watt budget | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 1.7 | XUD12, XUD13, XUD14, XUL3 | D5.9, D5.10, D7.21, D5.52, D7.37 |
| 2. The headroom rule | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 2 | XUD15 | L7.2, D5.8, D7.21, L7.13, L7.15, D7.2, L5.2, D5.10, L5.4 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XUD9 | — The phone's own skin thresholds, which FPS 02 section 1.5 calls unread, were read on 3 Dec 2026 (`dumpsys thermalservice`, staged as RD1): 38, 40, 42, 45, 47 °C, headroom = (skin − 15) / 30, the Galaxy S25 Ultra's table. | [F7] | repo | [fps/02-fold-7-heat-power-and-samsung-limits](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 1.5 | link 5: answers O9.1's thresholds; replaces D5.14's borrowed table (the section is older) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XUL1 | The start check's restart step does not do what C5.12 says: a fresh restart left 4,706 MiB in compressed swap (RD7, staged), and a heat check that passes at idle can fail at the title screen (RD17, staged). So the start check is read at the title screen, as FPS 01 section 1.1 says, and "8 GB available" is the memory test, not the restart. | XUD2, C5.12, C5.7, D10.15 | link 5: contradicts C5.12 ("it empties the swap"; the chain line is older) |
| XUL2 | The CPU pair FPS 02 and C5.13 read as Samsung's fixed ceiling at status 0 moved with temperature: 2,227 MHz at status 2 on 1 Dec (XUD5), and on 3–4 Dec the top clocks 3,532 / 4,473 MHz at headroom 0.73 and under, all at status 0 (RD8, staged). Samsung's CPU cut follows the skin inside status 0, from about headroom 0.75 (about 37.5 °C); a truly cool start gives back CPU clock too, not only GPU clock. | XUD5, XUD11, C5.13, L5.25, L5.26 | link 5: contradicts C5.13 and L5.25 (the chain lines are older); refines L5.26 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- FPS 02, sections "Bottom line" and 3.1, and chain C5.13: the 1,996 / 1,958 MHz CPU pair at thermal status 0 is read as Samsung's policy ceiling. The phone's own runs of 3–4 December show the caps at the top clocks (3,532 / 4,473 MHz) at headroom 0.73 and under, still at status 0, and rising as headroom falls (`chain-inbox/2026-12-04-fold7-runs/data.md`, RD8). The pair is a temperature cut inside status 0, not a fixed ceiling. Staged as XUL2.
- FPS 01, section 1.1, and chain C5.12: a restart is expected to empty the swap; a fresh restart left 4,706 MiB in compressed swap (RD7). Staged as XUL1.

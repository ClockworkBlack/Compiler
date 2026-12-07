# research/12-fold7-heat-fix, link 18: the one-off warm-up and what the re-check found

> **Slice:** `research-12-fold7-heat-fix-link18` · **Prefix:** `TK` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 14 of 14) (marked `src` or `repo`)

The chain holds the warm-up as a plan and says no log shows it done (D18.32, D5.29); the phone's stored logs say more. The list first finished in the second session of 2 Dec, in 65.3 s at thermal status 2, a day before the title warm-up already staged as QAD11, and the pause at half the memory-map limit that the section expected never fired during a warm-up. Also staged: the exact memory steps of the compile gate with the phone's own line for each, where the log overlay switch is, the gate's rule and upstream's reasons for it, what a render-pass call cost the encoder thread on 1 Dec against run E, and the render-pass counts (909 a frame in run E's village view, 87 % of them made by Keep cave walls). Every data line was re-read at its origin; the Odin 3 pass counts only through evidence L5's quoting notes, because upstream's table is not in the public mirror's v0.3.54 tree.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. The one-off warm-up | [research/12-fold7-heat-fix/03-runner-cool-profile](../../research/12-fold7-heat-fix/03-runner-cool-profile.md), section 5 | TKD1, TKD2, TKD3, TKD4, TKD5, TKL1, TKO1 | D3.21, L3.25, D5.11, D5.28, D5.29, C5.8, D6.10, D18.32, D18.44, S18.12, O18.2; staged elsewhere: QAD11 (the lists of 3 and 4 Dec), QAD36, YFD5, HAD1 |
| Found by the re-check | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check" | TKD6, TKD7, TKD8, TKD9, TKD10, TKD11, TKD12, TKD13, TKD14, TKL2, TKL3, TKL4 | D5.11, D5.13, D5.29, D6.5, D6.8, D6.33, D7.2, D7.23, D18.47; staged elsewhere: YRD5 (the 31,694 maps), YRD6, XGD16, GMD12, YFD15, GD45, GD46 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TKO1 | Whether a warm-up from an empty cache finishes in one start on this phone, how long it takes, and whether the pause at half the map limit (TKD6) then holds it | At the next clean install of the F7 build, or the first start after a new build of the phone's GPU driver: phone cool, at the title screen, **Show the log over the game** on (TKD2); share the log of each start and read the `prewarm:` end line, the number of `took … ms (prewarm)` lines, the highest `memory maps: N of 65530` and any `speculative pipeline compiles … wait` line | the phone with an empty cache (not worth forcing: it comes with the next reinstall or firmware update); a computer to read the log | Whether S18.12 and O18.2 keep "several starts"; how much of the first session after a firmware update goes to compiles (D3.21, C10.1) |

## Corrections found

- Section 5 says "Expect to need several starts: the build pauses these compiles once the app holds half of the system's memory-map limit, and the log then says they are waiting for memory maps", and evidence L4 says "the one-off warm-up will need several restarts". The phone's stored logs show otherwise: the list finished in one start on 2 Dec with the count at 43 % of the limit, no stored log has the wait line, and the list was slowed by memory, not by maps (TKD3, TKD8). The section's own correction of 3 Dec fixed the end line's form but kept this forecast.
- Evidence L4 says to use the `replay up to frame` line at log line 1419 when comparing with upstream's pass counts. That line averages frames 1,501–1,800, which begin in the menus and the save load, so its 333 render passes understate the heavy scene; half the "passes" calls gives about 685–910 (TKD13, TKL4). Its "about twice the render passes" is exact on this phone (TKD14).
- Evidence L4 says the encoder thread used 48–75 ms a frame, "over the 50 ms a 20 fps frame allows". One of the ten windows is under it (48.2 ms, line 1465); the other nine are over (TKD9).

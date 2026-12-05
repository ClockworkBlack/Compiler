# Queue slice: research/12-fold7-heat-fix, link 5 (the phone's own runs)

The first slice of the queue, staged by hand on 4 December to prove the stager's prompts and to seed its golden set (`kit/judge/golden/stager.json`). It takes the 17 sections of the phone's own runs that the queue marked "needs a label": the reading of the 1 December log ([01-log-analysis.md](../../research/12-fold7-heat-fix/01-log-analysis.md), 8 sections) and the owner's notes of runs A and E ([run A](../../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md), 4; [run E](../../research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md), 5).

Every section was read. Most of what they hold is already in the chain (link 5) or staged in [2026-12-04-fold7-runs](../2026-12-04-fold7-runs/data.md) (RD lines); the table at the end says which line holds each section's facts. The lines below are the facts neither holds. Nothing here is in the chain or `research/STATE.md` yet: folding in is the owner's step.

**Checked** says how a line was checked: "checked at the source" means the figure was read again in the stored log ([logs/2026-12-01-233021-fold7-oot-banana-f7.log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log)) at the line named; "read in the report only" means the figure is the report's or the owner's note's and was not found again in a log.

## Data

| ID | Data | Label | Source | Belongs to | Checked |
|---|---|---|---|---|---|
| HAD1 | At the start of the 1 December 23:30 session Banana Native read a pipeline cache of 66,505,497 bytes (66.5 MB) whose stamp listed 2,106 shaders | [F7] | [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 361 | link 5 (D5.11); link 18 | checked at the source |
| HAD2 | By frame 300 of the 23:30 session the runner had made 1,670 pipelines (1,271 graphics and 399 compute) in 3,571 ms of creation time | [F7] | [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 581 | link 5 (D5.11); link 18 | checked at the source |
| HAD3 | The game's opening movie was decoded by the phone's hardware AV1 decoder, `c2.qti.av1.decoder`, at 1920x1080 | [F7] | [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 529 | link 5; link 18 | checked at the source |
| HAD4 | The phone's gyroscope fed the game 233 samples a second | [F7] | [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 439 | link 5 (section 6's heat sources); link 18 | checked at the source |
| HAD5 | MemAvailable at the start of the 23:30 session was 4,502 MiB | [F7] | [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 368 | link 5 (D5.11); link 10 | checked at the source |
| HAD6 | About 131 s into the 23:30 session 4,421 MiB of the game's own memory was in compressed swap and 1,145 MiB resident | [F7] | [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 1487 | link 5; link 10 | checked at the source |
| HAD7 | After the phone was unfolded in the 23:30 session the game's swapchain was 2184x1968 at 120.05 Hz | [F7] | [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 1478 | link 5 (D5.7, the unfolding); link 18 | checked at the source |
| HAD8 | At thermal status 4 and a 160 MHz GPU cap, the boot screens, opening movie and menus of the 23:30 session ran 27.7 to 30.2 fps on 0.4 to 7.9 ms of GPU time a frame | [F7] | [01-log-analysis.md](../../research/12-fold7-heat-fix/01-log-analysis.md), section 3 | link 5 (D5.21) | read in the report only |
| HAD9 | Run A started from a phone charged to 57 %, then unplugged and restarted | [F7] | [run A's notes](../../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md), "Set-up" | link 5 (RD18) | read in the report only (the owner's note) |
| HAD10 | In run A the Fold's taskbar came up briefly over the game once, about 23 minutes after the start | [F7] | [run A's notes](../../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md), "Times (local)" | link 18 | read in the report only (the owner's note) |
| HAD11 | Scaled by clock to 1,200 MHz, run A's porch view needed about 46 ms of GPU a frame and the inside of Link's house about 20 ms | [inferred] | [run A's notes](../../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md), "Read from the log" | link 7 (RD21, RD22) | read in the report only; the arithmetic holds (76.0 ms × 734 / 1,200 = 46.5; 36.0 × 660 / 1,200 = 19.8) |
| HAD12 | — The 1 December 23:30 log holds no temperature in degrees, battery level, charging state, case, room temperature, screen brightness or power in watts | — | [01-log-analysis.md](../../research/12-fold7-heat-fix/01-log-analysis.md), section 9 | link 5 (D5.25) | checked at the source: no such line in the log |

## The sections of this slice and where their facts are

| Section | Its facts are in |
|---|---|
| 01-log-analysis.md, 1. What the log says, in short | D5.2, D5.5, D5.7, D5.48 (chain); HAD8 |
| 01-log-analysis.md, 3. Every five-second summary | D5.5, D5.7, D5.48 (chain); HAD8 |
| 01-log-analysis.md, 4. Timeline | D5.7, D5.11 (chain); HAD1–HAD3, HAD5–HAD7 |
| 01-log-analysis.md, 5. Why 3 to 5 fps | D5.5, D5.21, D5.36 (chain) |
| 01-log-analysis.md, 6. What was making heat during the session | D5.11, D5.13 (chain); HAD2, HAD4, HAD5 |
| 01-log-analysis.md, 7. Headroom in degrees | D5.15, D5.18 (chain) |
| 01-log-analysis.md, 9. What this log cannot tell | HAD12; D5.25 (chain) |
| 01-log-analysis.md, 10. What a passing log looks like | D5.30, D5.43 (chain) |
| run A's notes, Set-up | RD7, RD18 (staged); HAD9 |
| run A's notes, Times (local) | RD17, RD19, RD27 (staged); HAD10 |
| run A's notes, Read from the log | RD19–RD24 (staged); HAD11 |
| run A's notes, After | RD25, RD26 (staged) |
| run E's notes, Set-up | RD12, RD15, RD28, RD30 (staged) |
| run E's notes, Times (local) | RD29, RD30, RD33, RD36 (staged) |
| run E's notes, Read from the log | RD9, RD31, RD32, RD37 (staged) |
| run E's notes, After | RD34, RD35 (staged) |
| run E's notes, Also stored | RD38 (staged) |

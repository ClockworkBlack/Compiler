# The exam of 8 December 2026, part 2: the graders' fixes for gamenative, gpu, heat, measurement, switch, turnip, vulkan and wine

> **Slice:** `exam-part2` · **Prefix:** `EY` · **Sections:** 27 · **Prepared:** 8 Dec 2026, from the graders' files `handoff/2026-12-06-merge/step8/exam/grades-<discipline>.json` (each grade's "fixes"), every fix read again at its source by the staging session · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 2) (marked `src` or `repo`)

The most important finding first: three chain lines say what their sources no longer bear out. L5.6 states the 1–2 Dec GPU clock cut as what thermal status 2 does, while run E held every cap at its top at status 2 (EYL1); O8.2 still tells a session to fetch `refs/builds/gamenative-f7` and sign `GameNative-F7-51f07a6`, but that ref holds `GameNative-F7-c0115b2`, without patch 0005, the one route B needs (EYL2, as L16.22 already says); and O9.14 prescribes a cooler A/B of one run an arm, which cannot reach p below 0.10 (EYL12).

All 27 fixes were staged; none was left out. Two are new data (EYD1, EYD2); the rest are logic lines or changes to an existing line's text or marks, in the Logic table, each naming in "Belongs to" the link, the kind, the line it changes and the question and cause it came from. Four were corrected before staging: the switch fix's list of Turnips with mesh shaders (EYL13), the vulkan fix on Android's game default frame rate split into its fact and its inference (EYD1, EYL23), and the clock times in two fixes rewritten as durations (EYL11, EYL14). The prefix is `EY`, not `TB`: `TB` is already the prefix of `2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md`, and TBD1 and others are folded (`chain-inbox/FOLDED.tsv`).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| gamenative Q2 (8 Dec), fix 1 | `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-e rows at thermal 2 (89 lines, all at the 20 cap: medians headroom 0.89, GPU cap 1,200, CPU caps 3,532 / 4,473, 11.9 fps; recomputed 8 Dec); [fps/02](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 2 | EYL1 | L5.6, D5.105, L5.90, D5.56 |
| gamenative Q5 (8 Dec), fix 1 | `git ls-remote origin refs/builds/gamenative-f7` (7742999df6e8; its tree: `GameNative-F7-c0115b2-app-modern-release.apk.part-00`, `part-01`, `SHA256SUMS`; read 8 Dec); [kit/gamenative/README](../../kit/gamenative/README.md), "Build"; [FULL-STEAM](../../kit/gamenative/FULL-STEAM.md), "Status (3 December 2026)" | EYL2 | O8.2, L16.22, D16.54, B16.4, D8.50 |
| gpu Q5 (8 Dec), fix 1 | [build 3 analysis](../../banana/research/2026-12-02-build3/README.md), section 12 (the #629 row and its 3 Dec correction) and section 14 ("Expected", still +12-24 %) | EYL3 | D6.33, D6.36 |
| gpu Q5 (8 Dec), fix 2 | [build 3 analysis](../../banana/research/2026-12-02-build3/README.md), section 14 ("Fence counts alone never delete it"; "Risk") and "User actions" (rocks, walls and fences) | EYL4 | C6.3, L6.9, D6.33, L6.16, B6.1 |
| heat Q4 (8 Dec), fix 1 | [fps/02](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 6 and "Bottom line"; [fps/01](../../research/fps/01-action-plan.md), section 1.1 | EYL5 | D5.53, D5.204, D5.245 |
| heat Q5 (8 Dec), fix 1 | [12/07](../../research/12-fold7-heat-fix/07-power-budget.md), section 6 (item 1: 2.5 W light, 3.5 W outdoors); [the grading of 4 Dec, 03](../../audit/2026-12-04-grading/03-platform-heat-measurement.md), "H1" (0.29–0.31 J a house frame; 6 W holds 20–23 fps) | EYL6 | D5.52, D5.179, L5.36 |
| measurement Q2 (8 Dec), fix 1 | [fps/05](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 2 ("Read the mode with the game in front"); [gamenative/08](../../research/gamenative/08-action-plan.md), "Step 2" | EYL7 | O17.2, D20.68, D7.27 |
| measurement Q3 (8 Dec), fix 1 | [fps/07](../../research/fps/07-proving-a-30-fps-floor.md), section 1 ("Report 12's pass test, and how it fits": "a floor run for Ocarina must pass both"); [12/08](../../research/12-fold7-heat-fix/08-proof-plan.md), section 3 (the table as corrected 5 Dec) | EYL8 | D5.30, D5.193, D7.15, D7.51, C7.8, L7.36 |
| measurement Q3 (8 Dec), fix 2 | [the grading of 4 Dec, 03](../../audit/2026-12-04-grading/03-platform-heat-measurement.md), "H1"; `kit/f7kit/bench.py` (the `dumpsys battery` read and `power_w_avg`) | EYL9 | L5.36, L20.40, L20.35, O20.1 |
| measurement Q3 (8 Dec), fix 3 | [12/08](../../research/12-fold7-heat-fix/08-proof-plan.md), section 4 (runs A–K) and section 3's last line; [STATE.open-items](../../research/STATE.open-items.md), "Open items, in order" (item 2) | EYL10 | D5.31, L5.28, L5.53, O9.13, O9.3, O9.14, O9.21 |
| measurement Q5 (8 Dec), fix 1 | `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-e rows at the 30 cap with 960–1,070 draws, counted 8 Dec by `cpu0_cap_mhz` (1,996: 24 windows, none at 29 fps or more; 2,227: 29, none; 2,400: 48, 15; 2,745: 61, 56; all at status 0, headroom 0.73–0.80, GPU median 29.0 ms at most); [the runs' folder](../../chain-inbox/2026-12-04-fold7-runs/README.md), "Files" | EYL11 | L5.31, D5.185, D5.266, D5.267, C5.16 |
| measurement Q5 (8 Dec), fix 2 | [the grading of 4 Dec, 03](../../audit/2026-12-04-grading/03-platform-heat-measurement.md), "M3" and the minimum p (three per arm 0.10, four 0.029, six pairs 0.031); `kit/f7kit/stats.py` `MIN_RUNS_FOR_WINNER` | EYL12 | O9.14, L7.41, O20.6 |
| switch Q4 (8 Dec), fix 1 | [mesh notes](../../research/fps/notes/ocarina-adreno830-driver-mesh.md), "Claims" (rows adreno830-driver-mesh-13 to -17) and "Summary" (item 10: 891.14 or 891.17); [Turnip 04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 2; [Turnip 03](../../research/turnip-adreno830/03-community-builds.md), sections 1, 3 and 4 | EYL13 | D4.39, D18.13, D18.14, D18.19, L3.15, L3.22, C12.8, C18.1 |
| switch Q5 (8 Dec), fix 1 | `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log` lines 10796 and 11040 (`[mem] rss` 920 / 908 MiB, in swap 5052 / 5058), 10849 ("being made now: no pipeline"), 178 (ADPF session, 1 thread), 10579 (ADPF target 50.00 ms); [the runs' folder](../../chain-inbox/2026-12-04-fold7-runs/README.md), "Files" (timeline.tsv) | EYL14 | L10.35, D5.182, D5.183 |
| switch Q5 (8 Dec), fix 2 | D5.182's own words ("These are grounds for L5.37"); L5.37's From; [the runs' folder](../../chain-inbox/2026-12-04-fold7-runs/README.md), "Files" (timeline.tsv) | EYL15 | L5.37, D5.182 |
| turnip Q1 (8 Dec), fix 1 | [Adreno 830](../../research/adreno-830/README.md), "Waves, registers and compute"; [expert/mesa/09](../../expert/mesa/09-ir3-compiler.md), section 10 ("A8xx has no double wave size") | EYL16 | D12.319, D12.274, D12.275, D12.446, D12.22, L12.63 |
| turnip Q3 (8 Dec), fix 1 | [Adreno 830](../../research/adreno-830/README.md), section 9.3 (tests 12 and 13, corrected 3 Dec) | EYL17 | O17.6, L12.62, O17.7, D17.44 |
| turnip Q4 (8 Dec), fix 1 | [gamenative/02](../../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 5 ("Neither has been tried on the owner's phone"); [Turnip 06](../../research/turnip-adreno830/06-test-plan.md), section 2 (sysmem once) | EYL18 | C12.7, S12.8, D12.61 |
| turnip Q5 (8 Dec), fix 1 | `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log` line 162; [DXVK 20](../../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), "The short version" and section 2 | EYL19 | D11.80, D15.8, L14.3, C14.3 |
| vulkan Q2 (8 Dec), fix 1 | L18.22 and its source, `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`, the "took ... ms (prewarm)" lines (200 lines, 120.8 s, 54–6,395 ms; recounted 8 Dec); [chain-inbox/README](../README.md), "Folding in: the protocol" (EL9's row in `FOLDED.tsv`) | EYL20 | L5.12, L18.22, L18.18 |
| vulkan Q3 (8 Dec), fix 1 | [Vulkan 11](../../research/vulkan/11-what-it-means-for-the-fold-7.md), section 1 ("This reads the raw driver") | EYL21 | O11.1, L11.35 |
| vulkan Q5 (8 Dec), fix 1 | `kit/f7kit/stats.py` (the practical rules; `over_66_7`: x > 66.7; P99 at most 50 ms); `kit/f7kit/bench.py` (`refresh_changes`, judged on run.json's rate); [the grading of 4 Dec, 03](../../audit/2026-12-04-grading/03-platform-heat-measurement.md), "M5"; run E's log, its pace lines' `panel` field (171 at 30.01 Hz, 23 at 30.00) | EYL22 | D20.73, D7.47, D7.15, D20.67 |
| vulkan Q5 (8 Dec), fix 2 | [platform vendor features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API" (Cited Findings and Gaps) | EYD1, EYL23 | D7.27, D7.130, D10.261, O10.7, O17.2 |
| wine Q2 (8 Dec), fix 1 | [ENHANCED.md](../../kit/wine/ENHANCED.md), "What to send after a run" | EYL24 | C8.4, D15.42 |
| wine Q2 (8 Dec), fix 2 | L15.14 and its data D15.20; [13-wine-proton/02](../../research/13-wine-proton/02-open-questions-answered.md), section 10 | EYL25 | C12.3, L15.14, C15.9, D15.20 |
| wine Q4 (8 Dec), fix 1 | [translation-stack notes](../../research/fps/notes/gtav-translation-stack.md), "Claims" (translation-stack-16) and "Verbatim quotes"; [report 11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 3 (row D11b) | EYD2 | D13.35, S13.4 |
| wine Q4 (8 Dec), fix 2 | as the fix above: [translation-stack notes](../../research/fps/notes/gtav-translation-stack.md), "Claims" | EYL26 | S13.4, D13.35, D17.32 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

None. The fixes that change open items (O8.2, O9.14, O11.1, O17.2, O17.6) are changes to existing lines, in the Logic table (EYL2, EYL12, EYL21, EYL7, EYL17).

## Corrections found

- **The build 3 analysis contradicts itself.** [Build 3](../../banana/research/2026-12-02-build3/README.md), section 14 ("Expected") still says "On the Odin 3 that was +12-24 % fps", against the file's own 3 Dec correction note and the corrected #629 row of section 12 (about 10 % at every 4th report; the field's 16.2 at every 3rd is from a separate warm sweep). EYL3 carries the like-for-like figure to D6.33.
- **FPS 07 restates report 12's old pass rows.** [fps/07](../../research/fps/07-proving-a-30-fps-floor.md), section 1 ("Report 12's pass test, and how it fits") still lists "the GPU cap at 1,200 MHz, the CPU caps at 1,996 / 1,958 MHz or higher" among report 12's pass marks, which [12/08](../../research/12-fold7-heat-fix/08-proof-plan.md), section 3 made notes on 5 Dec (D5.193). EYL8 states the corrected test.
- **O8.2 points at a build the ref does not hold.** O8.2 tells a session to fetch `refs/builds/gamenative-f7` and sign `GameNative-F7-51f07a6`; the ref (7742999, read 8 Dec) holds only `GameNative-F7-c0115b2`, without patch 0005 (L16.22 already says so; EYL2).
- **The switch fix's list of Turnips was corrected.** The grader named "R3, Banners-AIO, V39 Patched" as Turnips that list `VK_EXT_mesh_shader`. The mesh notes (row adreno830-driver-mesh-13) say R3 lists it "unlike earlier Turnip builds (v32, V39, T30)", and Turnip 03 marks mesh shaders only for V39 Patched and R3; no source read shows a Banners-AIO listing the extension, though Banners-Turnip carries a compute mesh path (report 08's notes). EYL13 names R3, V39 Patched and Banners-Turnip's compute path.

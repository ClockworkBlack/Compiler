# Audit of the session branches, 5 December 2026

Eight session branches of 4–5 December had not been merged into the default branch `claude/fold7-research`, at `4bb63ca`. They were merged on `ccr-ecf8ad58-30ngeg`, and the merged tree was audited to the project's rules before anything goes to the default branch:
- primary sources first;
- the phone's own logs over everything;
- a label on every figure;
- no personal details;
- every chain ID defined once.

The other branches were only read, never changed.

## The result first

- **Every branch is in, and the merged tree holds.** 349 kit tests and 28 source-pool tests pass. `chain check` holds. `chain verify --refs` passes all 23 checks: 20 against the evidence and 3 against the build refs. All 5,413 staged lines pass the inbox audit.
  - Before the fixes below, the merge broke 13 tests, 100 staged lines and two size budgets. Each branch had passed alone; together they did not.
- **Five figures in the phone-run lines were wrong.** These lines are about run E of 4 Dec, recounted from the logs' timeline:
  - **RD9:** the house had 146 status-0 lines, not 147.
  - **RD32:** status 2 held 89 lines, not 87.
  - **RD21, RD22, RD31:** they now carry the host-frame split.
  - **RL5:** said GPU time scales with the clock. It does not, quite: at 660 MHz a village frame took 81.4 ms of GPU time, at 900 MHz 64.5 ms, at 1,200 MHz 48.6 ms. That is less than in proportion, because the cycles a frame rise 4–8 % from the lowest GPU step to the highest (SD2).
- **One branch's advice was overruled by the phone's logs.** Build 5's branch moved the kit's swap mark to 6,000 MiB and said "or restart the phone". The logs show a restart kept 4,706 MiB of swap (RD7), and closing the other apps brought it to 3,610 MiB (RD24). The mark stays at 4,000 MiB, and the advice is to close the other apps.
- **Banana Native F7 build 5's premise holds at its source.** Upstream PR #710 was read on Banana Native's own server:
  - merged 30 Nov 2026, closing issue #683;
  - its head is `024b2509`, as pinned in `banana/picks.tsv`;
  - on a host-DCVS kernel it turns the GPU clock floor off by default, and Keep GPU clock up turns it back on.

  The Fold 7's logs show such a kernel ("host DCVS: highest clock only").
  - **But** `refs/builds/banana-f7` holds no build 5: at this merge it held build 4 (`5b589ae`, with patch 0005, without #710), and since 15:46 UTC it holds `6be19c7`, build 4 plus patch 0016, built from `fc32452`, a later push of `ccr-026eea70`, the last of the eight branches, merged here a second time. These merges are pushed with `[skip ci]`, so they rebuild nothing.
- **The fact-check of what the branches added:** eleven reviewers read 471 data lines again at their sources. 388 match (86 of them only against the repository, their primary sources being out of reach), 50 drift, 16 were wrong, 11 stale, and 6 could not be checked.
  - Every finding was read again at its source and acted on, but for one code item left on purpose: 102 rows in STALE-FIXED.md, four new chain data lines, and 12 code faults fixed.
  - The most important: GameNative's 1.4.2 prerelease carries a wrapper that Samsung phones cannot load (#2562); the kernel's `socd` zone is the battery's charge, not SoC overcurrent; the "render passes" were pass calls.
  - "The fact-check" below has the rest.

## What the merge had to settle

| What | Where | Settled as |
|---|---|---|
| Two branches taught the kit to read the GPU cap's level (`thermal_pwrlevel`, `max_pwrlevel`) | `kit/f7kit/thermal.py`, `heat.py`, `bench.py` | One reader (`thermal.parse_sysfs_values`, which `f7 doctor` uses too), with the richer judging: the level named in MHz on the Fold 7, a user cap noted. Build 5's branch's tests were rewritten onto it. The automatic merge had put two `@@GPULEVEL` sections in `heat check`'s script; one is left. |
| The swap mark and its advice | `kit/f7kit/heat.py`, `kit/tests/test_heat.py`, STALE-FIXED | 4,000 MiB; close the other apps (RD7, RD24). Build 5's branch's row in STALE-FIXED says so. |
| Two timeline generators for the 3–4 Dec runs | `chain-inbox/2026-12-04-fold7-runs/make_timeline.py` | Both were run on the logs and agree on every shared column of all 976 rows; the fuller one is kept. |
| RD8 and RD9 twice in `data.md` | the same folder | One row each, recomputed from `timeline.tsv`. |
| RL5, corrected on two branches | `logic-and-conclusions.md` | The host-frame text, with SD2 as the reason GPU time does not fall in step with the clock. `village_analysis.py` was run: its table 7 matches the per-clock medians above. |
| L11.3 | the same file | "Close, not confirmed" (b427cbc5's reading of SD2). |
| Staged IDs used by two sessions | four folders | The later folder's IDs were renamed, with every reference its own branch wrote (next table). |
| Patch 0005 moved to `banana/withdrawn/` | 9 files that named its old path | Each points at `banana/withdrawn/`. |
| A semantic clash: one branch added a true/false "defines" flag to staged rows, the other a search that reads every cell as text | `kit/f7kit/chain.py` | The flag stays out of the search's cells. 10 search tests crashed on it. |
| The privacy check flagged a range of two clock times ("02:39:28-02:43:47") as a time-zone offset | `kit/f7kit/prep.py`, `kit/tests/test_prep.py` | A range no longer fires; a real offset still does (tested). 6 lines had been flagged. |
| `chain verify` V22 still expected patches 0001–0015 in `banana/patches/` | `kit/f7kit/verify.py` | V22 now checks build 5: 0005 in `banana/withdrawn/`, the rest in place, PR #710 in `picks.tsv`. |
| Link 12 and STATE.md over their budgets (57,347 of 57,344 and 33,496 of 32,768 bytes) | `chain/12-…md`, `research/STATE.md` | Link 12: four bytes of wording. STATE.md: 32,756 bytes. Build 5's note joined build 4's paragraph, and detail already held by the chain lines it cites was left to them. The test count was set from the run: 331, 52 of which check the chain. |
| Generated files | indexes, queues, `AUDIT.md`, `audit.json`, `STAGED.json`, `PLAN.md`, the judge's line files, `rejected-data/` | Rebuilt with no AI: the four steps of `.github/workflows/chain-prep.yml`, then `python3 kit/judge/run.py lines`. |

### The renamed staged IDs

Each pair of folders below used the same IDs for different lines. The judge's verdicts are kept per folder and none was for a renamed line, so every verdict still names the line it judged.

| Folder that keeps its IDs | Folder renamed | Old | New |
|---|---|---|---|
| `2026-12-04-gemini-research` (GD1–GD116, GL1–GL17, GO1–GO19) | `2026-12-04-grading` | GD1–12, GL1–6, GO1–3 | GRD, GRL, GRO, same numbers |
| `2026-12-05-predictive-models` (KD1–KD18, KC1–KC8) | `2026-12-05-kit-caps` | KD1, KC1 | CPD1, CPC1 |
| `2026-12-04-queue` (ZKD1, ZKD2, ZKL1) | `2026-12-05-fold7-kernel-source` | ZKD1–22, ZKL1–9, ZKO1–8 | FKD, FKL, FKO, same numbers |
| `2026-12-04-queue` (VB, VF, VG, VT and VX lines of the DXVK and FEX slices) | `2026-12-05-gemini-b-c-checked` | VXD, VTD, VFD, VBD, VGD and their L and O lines | BXD, BTD, BFD, BBD, BGD and their L and O lines, same numbers |

How a reference outside a renamed folder was decided:
- It was renamed only when the text around it is in its own branch's copy of that file, and in neither the other branch's nor the default branch's.
- Six references were decided by reading them: the kit-caps note in three heat-fix pages.
- The rest, in raw Gemini reports and the build-3 dossiers, are other things that happen to share the letters, and were left.

Totals: 603 IDs renamed in 51 files. 293 are inside the four folders and 310 are references outside them, 20 of those in `kit/f7kit/verify.py`'s checks.

## Privacy

The repository is public. Nothing personal was found in any line the merge adds:
- no account name, serial, signer hash, dump path or e-mail address;
- the clock times are those the inbox audit allows.

The default branch's two newest commits, `03b8c31` and `4bb63ca` (5 Dec), carry a local UTC offset in their dates. STATE.md had said new commits read UTC since 3 Dec.

The full list of commit dates with a local offset:
- on the default branch: 15 commits of 30 November, 21 of 1 December and the two of 5 December;
- on the old research branches: the seven of 2 December (`58fd6ce`, `a0699bb`, `cbb6557`, `98bd5c1`, `7a93032`, `094f5cd`, `dc62082`);
- the `Date:` lines of 16 patch files, in history only.

Removing them takes a rewrite and force-push of history: the owner's call. Every commit of this merge reads UTC.

## The fact-check

Eleven reviewers, one per discipline, read what the branches added again at its primary sources: the phone's logs, Samsung's kernel package, upstream git (Mesa, Wine, FEX, DXVK, VKD3D-Proton, GameNative, Banana Native, Perfetto, AOSP's mirror) and the projects' own servers. Each wrote a report and changed nothing: files 01–11 here. This session read every finding again at its source before changing anything. Every finding was acted on but one, the code review's P3, and one was acted on differently from the reviewer's proposal (both below).

### What was checked

| File | What | Data lines | Match at the source | Match in the repository only | Drift | Wrong | Stale | Not checkable |
|---|---|---|---|---|---|---|---|---|
| [01](01-fold7-runs.md) | The Fold 7 runs of 3–4 Dec (RD lines) and the village-encoder analysis (SD) | 53 | 30 | 11 | 2 | 6 | 0 | 4 |
| [02](02-predictive-models.md) | The predictive models (KD) and their record of 52 predictions (KP) | 18 | 14 | 0 | 3 | 1 | 0 | 0 |
| [03](03-kernel-source.md) | The Fold 7's kernel source (FKD) | 22 | 14 | 0 | 5 | 3 | 0 | 0 |
| [04](04-gemini-b-c.md) | Gemini's reports B and C, as checked (BXD to BGD) | 58 | 51 | 0 | 6 | 0 | 1 | 0 |
| [05](05-grading-exam.md) | The grading of 4 Dec, the exam's second sitting, the kit's caps, the probe's tiles | 69 of 86 | 53 | 5 | 6 | 0 | 5 | 0 |
| [06](06-upstream-build5-chain.md) | The upstream check of 4 Dec, the merged branches' page, build 5, and the 45 chain data rows the branches changed | 72 | 23 | 36 | 9 | 2 | 1 | 1 |
| [07](07-queue-sample.md) | The 4 Dec queue: one line from each of 70 slices, of its 2,342 lines | 70 | 56 | 5 | 5 | 2 | 2 | 0 |
| [08](08-labels-sample.md) | The label queue: 55 of its 1,345 lines, drawn with a seed | 55 | 29 | 20 | 5 | 0 | 1 | 0 |
| [09](09-gemini-pool-sample.md) | The Gemini, expert and pool lines: 54 of 265, drawn with a seed | 54 | 32 | 9 | 9 | 2 | 1 | 1 |
| | **All** | **471** | **302** | **86** | **50** | **16** | **11** | **6** |

- [10](10-docs.md): the pages the branches added or changed, in 11 groups of findings.
- [11](11-code.md): the kit's code and the three workflows: 10 confirmed faults and 3 plausible ones.

The verdicts:
- **Drift:** a small difference from the source, such as a lost qualifier, a label or a rounded count.
- **Wrong:** the source says otherwise.
- **Stale:** true when written, overtaken since.
- **Match in the repository only:** the primary source was out of reach from here (Samsung's sites, github.com's pages and many press sites refused this session), and the line matches the repository's copy of it.

**What the samples say about the lines not drawn** (wrong or stale, with the 95 % interval; then with drift):
- the 4 Dec queue: 4 of 70, 5.7 % (2.2–13.8 %), about 135 of its 2,342 lines; with drift, 12.9 %;
- the label queue: 1 of 55, 1.8 % (0.3–9.6 %), about 24 of 1,345; with drift, 10.9 %;
- the Gemini, expert and pool lines: 3 of 54, 6 % (1–15 %), about 15 of 265; with drift, 22 %.

Taken together, about 1 staged line in 20 is wrong or stale (8 of the 179 drawn), and about 1 in 10 more drifts (19). That is why staged folders wait outside the chain, and why the judge and the fold-in protocol read each line at its source.

The commonest faults:
- a state word that ages in days ("main only", "newest", "still");
- a qualifier of the source's that was lost: a version, a device, "for beta testers";
- a count rounded, or taken over another window;
- a figure that its own report later withdrew.

Lines read at a pinned commit held best: 2 of 38 had a fault in the 4 Dec queue's sample, none in the label queue's. In the summaries of the phone's runs (01), five of the six wrong lines were right in every figure but one clause.

### What it found that matters most

1. **GameNative's wrapper on Samsung phones (#2562).**
   - From #2520 on, the two libraries of GameNative's bundled Adreno wrapper need `libandroid.so`, which a game process cannot load on Samsung and Xiaomi devices.
   - #2562 (4 Dec, on master, in no tag yet) rebuilds them without it.
   - The 1.4.2 prerelease (`f674209`) and the F7 app's base (`c1dc119`) carry the broken archives; 1.4.1 does not.
   - STATE now says: skip that prerelease, and build the F7 app on master (`41de9fd`), where patches 0001–0006 apply (chain D16.51).
2. **The kernel source (03).**
   - The `socd` zone is the battery's state of charge (100 minus the capacity), not SoC overcurrent. Its GPU limit acts at 10 % battery left, so FKL7 is withdrawn.
   - The CPU limiter's files are in `/sys/devices/system/cpu/cpufreq_limit/`, not `/sys/power/`.
   - `sys-therm-0` is the PMK8550 XO thermistor, and its 78 °C trip also pauses cpu2–7.
3. **The phone's runs (01).**
   - The "render passes" on Banana Native's cost lines are pass calls, about twice the render passes the logs count.
   - Thermal status 1 came at 40 °C rising in both runs, not at 38 °C.
   - "Every clock at its top" in the village was every *cap*: the prime cores ran 1,017 MHz on 43 of the 78 porch lines.
   - Under the cooler the cell read 15–24 °C, and run E's lowest MemAvailable was 922 MiB.
4. **The predictive models (02).**
   - The CPU-chain model holds only with the game's threads on cpu0–5. Run E's first porch minute, with cpu6–7 at their cap, ran 26–53 % faster than the model predicts.
   - Banana Native 0.3.54 already has *Use fast cores*, which neither run used. Staged KO2 is the test.
   - In the record of predictions, KP27 was written after its outcome (now a hindcast), and KP28's condition never came (now open). On the phone: 7 held, 2 partly, 5 failed, of 14.
   - Out of sample, the thermal forecast was 15 to 41 times late, not 7 to 15.
5. **Upstream (04, 06, 07).**
   - FEX main had 149 commits after FEX-2611 on 2 Dec, not 349 (chain D13.18).
   - `refs/builds/banana-f7` holds neither build 4 nor build 5, but `6be19c7`: build 4 plus patch 0016.
   - New chain line D15.45: VKD3D-Proton 3.2 (4 Dec) makes descriptor heaps the default only where the driver reports them, and no Adreno driver does.
   - New chain line D14.45: DXVK `6554d58d` (3 Dec, master) stops linking pre-raster-only pipelines on Turnip.
   - Banana Native #820's comments of 4 Dec blame `DM_VK_RD_GW`, which F7 patch 0008 brings in, on by default, also on an Adreno 830 tablet. The Fold 7's logs show no such rise (UD5).
6. **The grading and the exam (05).**
   - Wine's note on LLM-written code dates from 14 April 2026 (its wiki's commit `245e599`).
   - The DirectX 12 probe has mapped tiles since `f5319b4` (5 Dec); the 2 Dec run mapped none.
   - Run E's and run A's status-0 medians mixed two frame caps. Verify's V1 now checks each cap on its own.
7. **The samples (07–09).**
   - v886.6 and v891.17 are Qualcomm driver packages, not Turnips with concurrent binning off (YJD2).
   - The Thor's +22 % at the top GPU clock came from a run that kept TSO off by mistake (KMD5).
   - Banana Native's library holds 42,848 of 42,848 shaders, not 42,766 of 42,852 (TXD11).
   - Perfetto's proto since v41 calls negative current a drain, as its battery page does (XD24).
   - SM-S9010 is a Galaxy S22, not an S23 (HD3).
   - The 2 Dec `f7 doctor` did read `max_map_count`, and found it not readable (HD57).
8. **The pages (10).**
   - The judge could spend 45 credits a run, not 30: the stager's half, then the judge's full 30. Every push that changes the judge's code also runs its test on that push's branch.
   - The renamed staged IDs' old prefixes were still printed in the folders' headers.
   - The Gemini hand-over told the next session to use prefixes that are taken.
   - The rejected-data counts took in 21 rows that only cite an ID.
9. **The code (11).** 10 faults confirmed and 3 likely; 12 are fixed, the kit's each with a test. Among them:
   - rows that only name a staged line were graded, and counted in the rejected data, as staged lines;
   - one run could spend 1.5 times `JUDGE_CREDITS`;
   - once on the default branch, the judge would have run, and spent, on every session branch a push touched (P1);
   - after a stager run the judge left `PLAN.md`, `STAGED.json` and the indexes stale, so two kit tests failed on its branch;
   - the judge's log scrub turned a HIDL name, a driver string and `/data/local/tmp` into "[address]" and "[path]";
   - `f7 heat log` judged Samsung's load caps as heat when only the overlay line carried the thermal status.

   Left: P3, ID patterns that miss the staged kinds X, B and S. Allowing them would also match DX12, USB3 and SM8750.

### Freshness, read 5 Dec

- Wine 12.0-rc1 was tagged on Friday 4 Dec, as Wine's schedule said: chain D13.58, and O13.10 is answered.
- Mesa 26.3.2 is still untagged. Since the expert notes' pin, `00b0242200` (4 Dec, main) changed which pipeline flags the shader hash takes (`expert/mesa/04`).
- The pool registry's known releases now match the chain: GameNative v1.4.2-prerelease, Proton 11.0-3 of 1 Dec and FEX-2612. PD29 and PD30 ("newer than the research knows") change at the pool's next run.

### Done differently, or left

- **The build-3 page's house headroom (10, item 6).** The reviewer's 0.76–0.80 counts from 03:14:34. The page's 0.76–0.79 and median 29.5 fps are those of 03:15–03:24, so the page now names that window.
- **11 chain lines that `chain verify` shows wrong as written:** C5.7, C5.13, C11.6, C15.1, D5.9, D5.38, D5.43, L7.22, L11.3, L14.18 and O9.1. Their corrections are staged. By [the inbox's protocol](../../chain-inbox/README.md) they change at the fold-in, not here.
- **The 3 Dec fix queue:** items 2, 5 and 16 are done in this pass. Items 6 (`f7 bench`'s 10-minute default) and 7 (the DXVK ladder) stay open (STATE, open items 5 and 3).

### What could not be checked from here

- Lines resting on files kept only on the owner's Chromebook:
  - RD4's `f7 doctor` bundle of 3 Dec;
  - RD39–RD41's terminal outputs and photos;
  - the 3 Dec log behind RD36's 24 %;
  - the raw output behind HD57.
- Whether the archive.org copy of Samsung's kernel package is Samsung's own file: its md5 matches archive.org's listing only. FKO3 asks whether the phone's F966U1UES5AYJ3 build equals that release.
- Pages refused here: Samsung's, github.com's issue pages, AOSP's own server, and many press and vendor sites.

Each report's "Could not verify" section lists its lines, and what would settle each.

## For the owner

1. **Merging into the default branch** is your word: a fast-forward of `claude/fold7-research` to this branch. After it, the Chain prep, Chain judge and Source pool workflows run from the default branch as before. The judge spends AI credits: up to 30 a run, four runs a day (the stager and the judge now share that cap: before 5 Dec a run could spend 45), and a test run (mode `measure`, up to 30 credits) for each push that changes the judge's code, on that push's branch.
2. **Build 5** is not built: run the Banana Native F7 workflow on the default branch after the merge, then read `build-info.txt` on `refs/builds/banana-f7` before signing.
3. **GameNative:** skip the 1.4.2 prerelease (`f674209`). Its wrapper libraries need `libandroid.so`, which game processes on Samsung phones cannot load (#2562, chain D16.51); 1.4.1 is not affected. For route B, the F7 app is to be built on master `41de9fd`, where patches 0001–0006 apply (not built yet).
4. **A new lead for Ocarina, staged, not yet in the plan:** the village view is held by the CPU work of the game's graphics threads, not by heat (staged RD32), and where those threads run may matter. Run E's first porch minute, with the prime cores at their cap, ran 26–53 % faster than the frame model predicts. Neither run used **Use fast cores**: Ocarina's page (tap its tile) › Performance › Advanced (tap its "Show" button to unfold it), off by default. Staged KO2 is the test, with what it expects.
5. **History:** whether to rewrite it for the commit dates above.
6. **Not merged, on purpose:** nine older branches.
   - Which: the research branches of 2–3 Dec (`claude/banana-native-research`, `fold7-firmware-android`, `gamenative-research`, `turnip-adreno830-research`, `upstream-dxvk-research`, `vulkan-research`, `wine-proton-research`), `ccr-61bde192` and `ccr-d669c01f`.
   - Why: their content is in the default branch in a later form, checked line by line. Of the lines each added, 82–99 % are there word for word (`ccr-61bde192`: 12 of 21). The rest, as sampled, are earlier wordings that later corrections replaced, such as old "Last updated" lines and the labels before 5 Dec.
   - Merging them would bring those wordings back.

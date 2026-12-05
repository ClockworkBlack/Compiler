# Audit of the session branches, 5 December 2026

Eight session branches of 4–5 December had not been merged into the default branch `claude/fold7-research`, at `4bb63ca`. They were merged on `ccr-ecf8ad58-30ngeg`, and the merged tree was audited to the project's rules before anything goes to the default branch:
- primary sources first;
- the phone's own logs over everything;
- a label on every figure;
- no personal details;
- every chain ID defined once.

The other branches were only read, never changed.

## The result first

- **Every branch is in, and the merged tree holds.** 331 kit tests and 28 source-pool tests pass. `chain check` holds. `chain verify` passes all 20 offline checks against the evidence, and the 3 network checks were skipped. All 5,406 staged lines pass the inbox audit.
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
  - **But** `refs/builds/banana-f7` holds no build 5: at this merge it held build 4 (`5b589ae`, with patch 0005, without #710), and since 15:46 UTC it holds `6be19c7`, build 4 plus patch 0016, built from the ninth branch's `fc32452`. These merges are pushed with `[skip ci]`, so they rebuild nothing.
- **Fact-check of the branches' new content:** at primary sources, by reviewers per discipline, each finding read again before any change. Results: "The fact-check" below.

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

Running: reviewers per discipline over what the eight branches added, each finding read again at its source before any change. This section is written when they finish.

## For the owner

1. **Merging into the default branch** is your word: a fast-forward of `claude/fold7-research` to this branch. After it, the Chain prep, Chain judge and Source pool workflows run from the default branch as before. The judge spends AI credits on each run (4 a day, 30 credits each).
2. **Build 5** is not built: run the Banana Native F7 workflow on the default branch after the merge, then read `build-info.txt` on `refs/builds/banana-f7` before signing.
3. **History:** whether to rewrite it for the commit dates above.
4. **Not merged, on purpose:** nine older branches.
   - Which: the research branches of 2–3 Dec (`claude/banana-native-research`, `fold7-firmware-android`, `gamenative-research`, `turnip-adreno830-research`, `upstream-dxvk-research`, `vulkan-research`, `wine-proton-research`), `ccr-61bde192` and `ccr-d669c01f`.
   - Why: their content is in the default branch in a later form, checked line by line. Of the lines each added, 82–99 % are there word for word (`ccr-61bde192`: 12 of 21). The rest, as sampled, are earlier wordings that later corrections replaced, such as old "Last updated" lines and the labels before 5 Dec.
   - Merging them would bring those wordings back.

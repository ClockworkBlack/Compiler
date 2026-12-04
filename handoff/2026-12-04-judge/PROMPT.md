# The plan and workflow for growing the chain: pending data, the pool, the agents, and folding in

This page is the operating plan for everything that waits outside the chain and for how it gets in. A session that works on any of it reads this page first, then `CLAUDE.md`, `chain-inbox/README.md` (the brief and the fold-in protocol), `chain-inbox/AUDIT.md` (every staged line checked), `chain-inbox/PLAN.md` (per link: what waits, the room, what it contests) and `chain-inbox/judge/REPORT.md` (the AI judge's state). The hand-over for the session that completes and checks the work of 4 December is [../2026-12-04-chain-expansion/HANDOFF.md](../2026-12-04-chain-expansion/HANDOFF.md).

**The goal.** Accurate data signals: every line in the chain traceable to evidence read at its source, labelled for where it came from, with the newest evidence winning and the phone's own logs winning over everything. The research is synthesised into the chain so a session reasons from it and reaches the detail in one step. Nothing is folded in by hand-waving: each step below has a gate.

## Part 0: where things stand (4 December 2026)

| Piece | State | Where |
|---|---|---|
| The chain | 19 links, 1,915 lines, every page checked at its sources on 3 Dec; **14 of its 19 link pages are full (under 5 % of their 56 KB budget free, 13 of them within 100 bytes)**, so new lines need continuation pages (built, below) | `chain/`, `f7 chain check`, `f7 chain plan` |
| Staged, waiting | **3,161 lines in `chain-inbox/`**, 0 failing the audit: the phone's runs of 3–4 Dec (66), the merged branches (17), every queued section of 4 Dec (2,650 in 146 slice files, 1,282 data lines re-read in the pinned upstream source, 156 in the repository, 757 only in their report), the first hand slice (12), Gemini's two heat reports fact-checked (263, plus 123 rejected claims kept as GX/HX lines), the pool (30) | `chain-inbox/README.md`, `AUDIT.md`, `PLAN.md`, `STAGED.json` |
| What the staged evidence contests | About 30 chain lines, C5.13 most (the 2.0 GHz CPU pair is a warm-skin step, not a ceiling: the phone's own runs), C5.4 and C7.1 (Ocarina did not hold 30 on the bare phone; run E with the cooler did), C5.12 (a restart does not empty the swap), D6.23 (build 4's Automatic settings would hold 20 where 29–30 was possible), C11.5 (`thermal_pwrlevel` and `max_pwrlevel` are readable over adb), and 17 lines that read older than their source | `chain-inbox/2026-12-04-queue/README.md` "What changes"; `PLAN.md` last table |
| The source pool | Runs daily from the default branch (09:41 UTC) once the repository variable `POOL_ENABLED` is true (the owner set it on 4 Dec; the first scheduled run shows whether it took); each run writes `research/pool/`, and Chain prep stages its findings as PD lines | `.github/workflows/source-pool.yml`, `kit/pool/` |
| Chain prep (no AI) | On every push of research, after each pool run, daily 11:17 UTC: stages the pool, rewrites every index and queue, audits every staged line, rewrites `STAGED.json` and `PLAN.md`, commits only those | `.github/workflows/chain-prep.yml`, `kit/f7kit/prep.py`, `plan.py` |
| The judge (AI) | Built; **its gate has not passed**: on 4 Dec the test split scored label 87 %, one fact 100 %, faithful 100 %, chain 87 % (90 % needed on each); the batch-15 variant passed once at 20:10 and failed at 19:58. GitHub Models was retired on 30 Jul 2026; the judge reaches a model through Copilot CLI with the workflow's token, billed in AI credits (about 2–3 credits a measure run) | `.github/workflows/chain-judge.yml`, `kit/f7kit/judge.py`, `kit/judge/`, `chain-inbox/judge/REPORT.md` |
| The stager (AI) | Built, gated on 10 golden sections; has staged nothing yet beyond the hand slice; takes ready sections first, then the 897 that need a label, 2 slices a run ramping to 12 while the judge passes | `kit/f7kit/stager.py`, `chain-inbox/judge/stager.json` |
| Pages, plan, traces | Built 4 Dec: a link continues on `NN-slug.2.md`; `f7 chain plan` and `chain-inbox/PLAN.md`; the spine's trace table moved to `chain/TRACES.md` (1.3 KB free in the spine) | `kit/f7kit/chain.py`, `plan.py`, `chain/README.md` "Growing The Chain" |
| `research/STATE.md` | **At its budget to the byte** (32,768) and still says "No cool-start result yet" and that the heat table is unread, which the staged runs overturn; it changes only at fold-in | `research/STATE.md` |

## Part 1: the AI judge (built; make its gate pass)

A judge grades staged lines and its verdicts count only after it passes a golden set.

**Hosting.** `.github/workflows/chain-judge.yml` on `ubuntu-latest`, four runs a day (05:47, 11:47, 17:47, 23:47 UTC; 11:47 follows Chain prep) and after each Chain prep run, from the default branch; `workflow_dispatch` is a spare (`gh api -X POST repos/OWNER/REPO/actions/workflows/chain-judge.yml/dispatches -f ref=BRANCH -f mode=run`). The model is one setting, the repository variable `JUDGE_MODEL` (empty = the service's choice, the only one Copilot Free allows); `JUDGE_CREDITS` caps a run (default 30). It commits only `chain-inbox/judge/`, `AUDIT.md`, `audit.json` and staged folders. No other secret; nothing private in a log.

**Four verdicts per staged data line**, each pass, fail or cannot tell with one sentence: **label** right for where the figure came from; **one fact** with figure and unit; **faithful** to the cited section (the judge gets `chainindex.cited_line`'s text, not the file); **against the chain** (at most 8 candidate lines from `chain find`). Strict JSON against `kit/judge/reply.schema.json`; a bad reply is retried once, then "cannot tell". A timeout is "cannot tell", never a pass.

**The golden set: 75 items** in `kit/judge/golden/golden.json`: 24 good lines (chain data lines the audit of 3 Dec confirmed, over 10 or more links and all eight labels), 36 bad (one deliberate fault each, 9 per verdict), 15 "cannot tell" (what the verdict needs taken away, never a fault added; none for one fact). 15 held back as the test split (5 good, 7 bad, 3 cannot tell) that the prompt is never tuned on. Every item checked by hand at its source, with how recorded in the item.

**The gate.** 90 % or more on each verdict of the test split, else the run writes no verdicts. A "cannot tell" where pass or fail was right is a miss, and so is the reverse; the "cannot tell" items' own agreement is reported beside the totals. Every run's score is kept so a drift shows.

**Where it stands and what to do.** The misses of 4 Dec (REPORT.md, "Golden items the last run missed") are mostly the judge marking **label** "fail" where the right answer is "cannot tell" (U01–U05: it reads an unlabelled Fold 7 figure as wrongly labelled instead of unverifiable) and **chain** "pass" where a candidate line contradicts (B31, B33, B34). Fix the prompt for those two cases (j3), measure both batch variants again, and keep the cheaper one that passes. Do not tune on the test split. Record token counts per line and per verdict (the 4 Dec runs read 0 tokens: the service's usage event was not parsed; fix that first so efficiency is measured), calls, retries, minutes and credits.

**Timeouts, budget, resume, observability** as built: a timeout per call, a budget per run, back-off on the service's retry headers, a clean stop that saves and resumes; `decisions.jsonl`, `calls.jsonl`, `errors.jsonl`, `runs.json`, `latest.json`, `REPORT.md`, the step summary; verdicts beside the script checks in `AUDIT.md`. Offline tests with a fake model in `kit/tests/test_judge.py`.

## Part 2: the stager (built; start it once the judge passes)

The second role of the same workflow: each run takes the next slices of the queue, has the model write staged lines for their sections, and the judge grades them in the same run. It passes its own gate first (10 golden sections in `kit/judge/golden/stager.json`: 80 % of the expected lines found on label and figure). A slice the judge fails (over 20 % of its graded lines fail) is kept, marked, staged once more the next day, then left for the owner.

**Order and pace.** Ready sections first, the phone's own runs (`research/12-fold7-heat-fix`) among them first, then the folders with the most ready sections; the 897 sections that need a label after all ready ones. One folder and one link per slice, at most 20 sections, in `chain-inbox/YYYY-MM-DD-queue-FOLDER-linkN/README.md` with its own ID prefix. 2 slices a run, doubling after a run whose slices all passed, halving after a failed one, at most 12 a run (240 sections): the 897 take about 45 slices, so between 4 and 23 runs (1 to 6 days at four runs a day) once the gate passes. `REPORT.md` says how many days the backlog needs at the measured pace.

**The 897 that need a label.** For each section the stager (or a Claude session on a claimed slice: `chain-inbox/README.md`, "Slices for Claude sessions") finds where each fact came from (the file's own source list, the log it quotes, the page it links) and stages it with one label, the source as a link to file and section, the link it belongs to, the chain lines it touches, and "checked at the source" or "read in the report only". Where no source can be found the line is [lead] and says what is missing. Reports are not edited for labels unless the label is certain from the file's own text.

**Every pending item's source.** The 1,542 ready sections are staged (1,282 data lines re-read in the pinned upstream trees, 156 in this repository, 757 only in their report: those 757 are what the judge's **faithful** verdict and a folding session's check still owe). The pool's PD lines get their source opened and the release, merge or page date recorded before fold-in.

## Part 3: folding in, and the chain's growth

The protocol is in `chain-inbox/README.md`, "Folding in: the protocol"; this part says what it must achieve and in which order the owner should start it.

1. **The phone's own runs first** (`2026-12-04-fold7-runs`; then the [F7] lines of the Gemini folders and the hand slice). They move C5.13, C5.4, C7.1, C5.12, D5.30, D6.23, C11.5, O9.2 and `research/STATE.md`'s Ocarina row, heat-table line, cooler line and open items 1, 2 and 8. Link 5 has 13 bytes free: this fold-in opens `05-heat.2.md`. STATE.md is at its budget: the fold-in moves "Fixes, and whether they work" detail (the F7 Wine patch list) into `kit/wine/README.md` and the Privacy paragraph's history into `research/STALE-FIXED.md`, keeping one line each.
2. **The 17 chain lines that read older than their source** (`2026-12-04-queue/README.md`, second table): each compared, then marked and succeeded on the same line of text.
3. **The queue link by link** in PLAN.md's order, largest contest first (links 12, 13, 14 and 19 each need 4–5 continuation pages; 5, 7, 8, 10, 11, 15, 16, 17, 18 one each). A continuation page holds the same tables as its head page; a line never moves between pages.
4. **New links** for topics that are none of the nineteen (candidates seen in the staged material: the cooler and thermal mass; measurement and repeat-run design; the source pool and its sources). A new link is the next number, one spine row, its words in `LINK_WORDS`, and the tests that fail until both are done.
5. **The pool's lines** last, each with its date recorded, and the pool's registry (`research/pool/registry/`) extended when a staged line names a source the pool does not watch.
6. **After each link:** `f7 chain index --write`, `chain prep`, `chain inbox --write`, `chain plan --write`, `chain check`, the tests, a row in `chain-inbox/FOLDED.tsv` per line, and a STATE.md change in the same commit when a fact moved. After a large fold-in, the exam for that discipline.

**Accuracy and precision gates that bind every fold-in:** a line is folded in only when it was checked at its source (or is checked now and says so), carries the weakest label of its parts, has been compared with the chain line it touches with the newer evidence winning, and has no audit fail; a judge verdict of fail or cannot tell is read and answered in the commit. A figure not from this phone names its device. No ID is renumbered or reused. No game material or personal detail enters.

## Part 4: the standing workflow once all of this is folded in

- **Daily, by itself:** the pool runs and Chain prep stages its findings, re-audits, rewrites the indexes, `STAGED.json` and `PLAN.md`; the judge grades what is new; the stager takes the next slices while any section is left in the queue.
- **When research is written** (a new report or expert note, a new log on the phone): the push runs Chain prep; the new sections show in the folder's `CHAIN-QUEUE.json` and in PLAN.md; the stager or a Claude session stages them; the judge grades them; the owner starts a fold-in by link.
- **When the phone measures something:** its log is read first (`f7 heat log`, `f7 bench`), staged as [F7] lines in a dated inbox folder, and folded in before anything else: the phone's own logs win.
- **When a chain page fills:** the next numbered page; when a topic is new: the next link. `f7 chain plan` shows both needs before they block.
- **What never happens by itself:** no workflow edits `chain/`, `research/STATE.md` or a report; no pull request is opened; nothing is pushed to the default branch without the owner's word.

## Rules that bind every part

The working rules in `CLAUDE.md`. No model name in a commit, a file or a pull request. Push only to the session's branch; no pull request unless the owner asks. Do not touch `banana/` (any push there starts a full build) or any build input for wording. Write for the owner: plain words, the result first. Never report a section as checked that was not read.

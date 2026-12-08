# Hand-over: complete and check the chain's readiness for expansion (4 December 2026)

**Carried out on 4–5 December 2026** on branch `ccr-8daea183-5ma1pb`: what each check found, what was repaired and what is still open is in [RESULTS.md](RESULTS.md).

Paste everything below the line into a new session on this repository, on branch `ccr-6bbf6e39-nm2dsy` (or the branch the owner names).

---

Read `CLAUDE.md`, then [handoff/2026-12-04-judge/PROMPT.md](../2026-12-04-judge/PROMPT.md) (the plan and workflow for everything outside the chain), `chain-inbox/README.md` (the brief and the fold-in protocol), `chain-inbox/PLAN.md` and `chain-inbox/AUDIT.md`. Nothing in this hand-over folds a staged line into `chain/` or `research/STATE.md`: that is the owner's step, and the owner has said the pending data is not to be merged into the chain yet. Your job is to **check the work of 4 December and finish what it left open**, with accuracy and precision first.

## What was done on 4 December (check each)

| Done | How to check it | Expect |
|---|---|---|
| Three session branches merged into this one: the staging of every queued section (`ccr-5756739d-dxf694`), the judge and stager (`ccr-213a70d8-h0mrum`), Gemini's two heat reports fact-checked (`ccr-8e486208-ohvg1t`) | `git log --oneline -12`; `git branch -r --no-merged HEAD` | No session branch of 4 Dec left unmerged except ones made after this hand-over |
| One audit over every staged folder: 3,202 staged rows (3,161 lines, 41 reference rows), 0 fail | `python3 kit/f7.py chain audit` | `0 fail`; AUDIT.md's "Touches the chain" table lists the lines that name chain IDs |
| The audit's private-detail checks no longer fire on HIDL names (`thermal@1.0`), `/data/local/tmp`, words such as Reproducible, or a parameter called PST; they still catch a serial, an e-mail, a home path, a clock time with a zone | `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest test_prep` | OK; then read `kit/f7kit/prep.py` `PRIVATE` and judge whether any pattern is now too loose: grep the inbox for `@`, `/home/`, `UTC` yourself |
| A table whose first column is not `ID` (`Line`, `Row`) is read as references to lines defined elsewhere, not as definitions | the Gemini folders' `logic-and-conclusions.md` "Staged run data" tables name RD lines; the audit must not call them duplicates | AUDIT.md shows no "ID also at" fail |
| Two slice rows escaped a pipe inside backticks (`expert-dolphin-link12.md` QLD6, `research-upstream-dxvk-link14-05.md` ZED11) | `python3 kit/f7.py chain inbox --check` | every slice in form; both lines now carry their label in the Label column |
| Continuation pages for links (`05-heat.2.md`, heading `# Link 5, page 2: ...`, opened from a `## Pages` table on the head page; same IDs; own budget) | `python3 kit/f7.py chain check`; `cd kit/tests && python3 -m unittest test_chain` | The chain holds; the paging test passes. **No real page 2 exists yet**: make one in a scratch copy of `chain/` and run `f7 chain check` on it (`Chain(folder)`) before the first fold-in relies on it |
| `f7 chain plan` and `chain-inbox/PLAN.md`: per link what waits, room left, contested lines | `python3 kit/f7.py chain plan 5`; compare its "Own lines contested" with `chain-inbox/2026-12-04-queue/README.md` "What changes" | The lines named there (C5.13, C5.4, C7.1, C5.12, D6.23, C11.5, O9.2, D5.30 …) appear in PLAN.md's last table |
| The spine's trace table moved to `chain/TRACES.md`; the spine gained "Growing The Chain" (1,307 bytes free) | `wc -c chain/README.md`; read the new section | Under 14,336 bytes; the section's rules match `kit/f7kit/chain.py` (`PAGE`, `check`) |
| Chain prep also rewrites `STAGED.json` and `PLAN.md` | `.github/workflows/chain-prep.yml`; its next run on the default branch | The run commits `chain-inbox/PLAN.md` when a staged line changed |
| `LINK_WORDS` is tested against the chain's links | `kit/tests/test_chainindex.py` `LinkWordsTest` | Fails the day a link 20 is added without words: that is the intent |

## What is still open, in order

1. **The judge's gate has not passed** (`chain-inbox/judge/REPORT.md`: test split label 87 %, chain 87 %, 90 % needed). Its misses are named in the report and in PROMPT.md Part 1. Fix the prompt for "label: cannot tell" and "chain: contradiction present", parse the service's usage event so tokens are counted (the 4 Dec runs read 0 tokens), measure both batch variants (`mode=measure`), keep the cheaper passing one, and start the first real run with `workflow_dispatch` on the branch. Never tune on the test split. The service: Copilot CLI with the workflow's own token (GitHub Models was retired 30 Jul 2026); check the repository has the credits and that `JUDGE_MODEL` is set or empty by the owner's choice.
2. **The stager has staged nothing yet.** Once the gate passes, `mode=stage` once by hand to watch the first slice, then leave the schedule on. Check that its slices are recognised by `chain inbox` (they must carry the meta block `**Slice:** ... **Prefix:** ...`; the hand slice `2026-12-04-queue-12-fold7-heat-fix-link5` does not, so `STAGED.json` lacks its 12 HAD lines while `audit.json` has them). Decide one of: add the meta block to the stager's template and the hand slice, or teach `kit/f7kit/inbox.py` the stager's folder form. One checker's data file (`audit.json`) already covers every folder; the gap is `STAGED.json`'s richer fields.
3. **757 data lines of the queue were read only in their report** (`STAGED.json`: `checked: report`). They are what the judge's "faithful" verdict and a folding session's own check still owe. Do not mark them checked without opening the source.
4. **The pool's 30 PD lines** need their source opened and the release, merge or page date recorded (`chain-inbox/pool/README.md`).
5. **549 staged lines name no link** (PLAN.md's first line). Most are Gemini GX/HX rejected claims and open items; the data lines among them need a "link N" in their Belongs to cell. List them: `python3 -c "import json; [print(l['id'], l['where']) for l in json.load(open('chain-inbox/audit.json'))['staged'] if not l['links'] and l['kind']=='D']"`.
6. **Overlap check.** The hand slice (HAD lines) and the queue's `research-12-fold7-heat-fix-link5.md` (XC lines) staged different sections of the same folder; the Gemini folders restate RD lines of `2026-12-04-fold7-runs`. Before fold-in, confirm no fact is staged twice under two IDs with different figures (`grep -n` the figure in both).
7. **`research/STATE.md` is at its budget to the byte** and still says "No cool-start result yet" and that the heat table is unread; the staged runs overturn both. It changes only at fold-in (PROMPT.md Part 3, step 1 says what moves out to make room). Do not edit it for this.
8. **The default branch** `claude/fold7-research` is behind this branch (everything from `c0b0ee9` on). Schedules and `workflow_run` fire only there. Add it only on the owner's word; tell the owner the first pool run under `POOL_ENABLED` and the first Chain prep run after it show whether the daily flow works.
9. **The exam** (`chain/exam/`) has not been sat since the links were checked on 3 Dec. Sit it after the first large fold-in, not before.

## How to finish a check

Every check ends with: `python3 kit/f7.py chain index --write`, `python3 kit/f7.py chain prep`, `python3 kit/f7.py chain inbox --write`, `python3 kit/f7.py chain plan --write`, `python3 kit/f7.py chain check`, `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` (all green), a commit that says what was checked and what was found, pushed to the session's branch only. Report to the owner in plain words, the result first: what holds, what was wrong, what is still open.

## Rules

The working rules in `CLAUDE.md`. No model name in a commit, a file or a pull request. No pull request unless the owner asks. Do not touch `banana/` or any build input for wording. No game material and no personal details (account names, serials, signer hashes, dump paths, time zones, local clock times beside public CI times) anywhere in the repository. Never report a line as checked that was not read at its source.

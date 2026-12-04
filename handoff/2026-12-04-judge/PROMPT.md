# Prompt for the next session: the AI judge, the golden set, and the 897 unlabelled sections

Paste everything below the line into a new session on this repository.

---

Read `CLAUDE.md`, `chain-inbox/README.md`, `chain-inbox/AUDIT.md`, `kit/f7kit/prep.py` and `kit/f7kit/chainindex.py` first. Nothing in this task edits `chain/`, `research/STATE.md` or a report's facts: everything you produce is staged in `chain-inbox/` or is tooling. Folding in stays the owner's step.

## Part 1: an AI judge on GitHub's runners, through GitHub Models

Build a judge that grades staged lines, and prove it on a golden set before its verdicts count.

**Note of 4 Dec (read before Hosting):** GitHub's documentation says GitHub Models was fully retired on 30 July 2026 (playground, catalogue, inference API and bring-your-own-key); `models.github.ai` now answers a plain "OK". Its documented successor on GitHub's runners is Copilot CLI with the workflow's own token (`permissions: copilot-requests: write`, no secret), billed in AI credits to the owner's Copilot plan (Copilot Free: auto model selection only). Read "Hosting" below with that service in place of GitHub Models.

**Hosting.** A workflow, `.github/workflows/chain-judge.yml`, on `ubuntu-latest`. It calls GitHub Models with the repository's own token (`permissions: models: read`; the inference endpoint and the model catalogue are in GitHub's documentation: read the current pages before writing code, do not work from memory). No other secret. The model's name is one setting (a repository variable `JUDGE_MODEL` with a default in the code), so a later switch is one line. Find the free tier's request and token limits for the chosen model, write them into the code's notes, and size each run to stay under them.

**It runs by itself, like the source pool.** No step is done by hand once it is built:
- once a day on a schedule (after Chain prep's 11:17 UTC run), and after every Chain prep run that finished (`workflow_run`), from the default branch;
- it commits its own results (`chain-inbox/judge/`, `chain-inbox/AUDIT.md`, staged folders) to the branch it ran on, the way `source-pool.yml` does, and never anything else;
- it resumes where the last run stopped, so the daily budget works through the backlog without anyone starting it;
- **start it at once when it is built:** as soon as the gate passes in a test run, start the first real run yourself (`gh api -X POST repos/OWNER/REPO/actions/workflows/chain-judge.yml/dispatches -f ref=BRANCH`), check its logs, fix what it shows, and leave the schedule on. Ask the owner to add the finished work to the default branch, since GitHub starts schedules only from there; `workflow_dispatch` stays as a spare, not as the way it runs.

**What the judge decides, per staged line.** Four verdicts, each pass, fail or cannot tell, with one sentence of reason:
1. **Label:** is the label the right one for where the figure came from ([F7], [8E], [other], [doc], [vendor], [report], [inferred], [lead])? A figure not from this phone must name its device.
2. **One fact:** one fact with its figure and unit, not a paragraph and not two facts joined.
3. **Faithful:** does the line say what its cited source section says? The judge is given the section's text (`chainindex.cited_line` finds it), not the whole file.
4. **Against the chain:** does it contradict, repeat or extend a chain line? Give the judge only the candidate chain lines (`python3 kit/f7.py chain find` on the line's key words, at most 8 lines).
The judge never edits a line. Its output is strict JSON checked against a schema; anything else is an error, retried once, then recorded as "cannot tell".

**The golden set: 75 items**, in `kit/judge/golden/golden.json`, each with the staged line, its source text, its candidate chain lines and the expected four verdicts with a reason: the 60 below plus 15 that **teach the judge to say it cannot verify**, so one item in five (15 of 75) has "cannot tell" as its right answer on one verdict, and a judge that guesses pass or fail where the material does not decide it loses agreement.
- 24 good lines, rewritten into staged form from chain data lines that the audit of 3 December (`audit/2026-12-03/`) confirmed at their sources. Spread them over at least 10 links and all eight labels.
- 36 bad lines, made from good ones by one deliberate fault each, 9 per verdict: wrong label (for example [F7] on an Odin 3 figure); two facts merged or a missing unit; a figure or condition changed against the source; a line that contradicts a named chain line.
- 15 "cannot tell" lines, added to the 60, made from good ones by taking away what the verdict needs, never by adding a fault: 5 for **Label** (the source text gives the figure but not the device or how it was got); 5 for **Faithful** (the cited section is silent on the figure, is cut off before it, or only links on to a page that is not given: silence is not a contradiction); 5 for **Against the chain** (the candidate lines touch the topic but neither confirm nor contradict the figure, for example another device, date or setting). **One fact** is decided from the line alone, so it has no "cannot tell" item; the other verdicts of these 15 items keep their real answers. Each reason says what is missing.
- Check every item by hand against its source before it goes in, and record how in the item. Keep no game material and no personal details in it.
- Hold 15 of the 75 back as a test split the prompt is never tuned on, in the same shares (5 good, 7 bad, 3 "cannot tell"); report both scores.

**The gate.** Every run grades the golden set first. If agreement on the test split is under 90 % on any of the four verdicts, the run fails and writes no verdicts on new lines. A "cannot tell" where the expected answer is pass or fail counts as a miss, and so does a pass or fail where the expected answer is "cannot tell"; report the "cannot tell" items' own agreement beside the totals. Record the score of every run so a drift shows.

**Token efficiency, measured per task.** For every call record prompt tokens, completion tokens, latency and the model; report per run: tokens per line, tokens per verdict, calls, retries, and cost in requests against the free tier. Keep the prompt short and fixed (so it can be cached where the service allows), batch several lines into one call where accuracy on the golden set does not fall, send only the cited section, and cap output tokens. Show the measured numbers for at least two prompt or batch variants and keep the cheaper one that still passes the gate.

**Timeouts and limits.** A timeout per call, a budget per run (minutes, calls and tokens), back-off on rate limits with the service's own retry headers, and a clean stop that saves what is done and resumes next run. A line that timed out is "cannot tell", never a pass.

**Observability.** Everything a later evaluation needs, in `chain-inbox/judge/`:
- `decisions.jsonl`: one record per verdict: line ID, the verdict, the reason, the model, the prompt version, tokens, latency, the run ID;
- `calls.jsonl`: every request and reply (the prompt version and hashes rather than full text where large), status, retries, rate-limit headers;
- `errors.jsonl`: every failure with its kind (timeout, rate limit, bad JSON, schema, HTTP) and what was done;
- `runs.json`: per run: golden scores per verdict and split, totals, the budget used, the model;
- a human page, `chain-inbox/judge/REPORT.md`, written for the owner: the result first, plain words; and the run's GitHub step summary.
The judge's verdicts also appear beside the script checks in `chain-inbox/AUDIT.md`. Nothing private goes into a log.

**Tests.** Offline unit tests with a fake model (schema, retry, timeout, budget, resume, the gate); they run in the kit's test job. The live run is its own job.

## Part 2: the 897 sections that need a label, and a documented source for every pending item

**This part is automatic too.** Build it as a second role of the same daily workflow, a *stager*: each run takes the next slice of the queue, reads the sections, writes the staged lines, and the judge then grades them in the same run. The steps below are what the stager does, not hand work; do the first slices in the session only to prove the prompts and to seed the golden set. The stager passes its own gate first: on 10 golden sections whose correct staged lines are known, its lines must match on label and figure. A slice the judge fails is kept, marked failed, and tried once more the next day. Size the daily slice to the free tier's limits and write into `REPORT.md` how many days the backlog needs at that pace.

`python3 kit/f7.py chain queue` lists 2,659 sections no chain line cites: 1,542 ready, 897 that hold facts with no label, 220 with nothing to fold in. `chain-inbox/` holds 113 staged lines.

1. **The 897.** For each (`python3 kit/f7.py chain queue FOLDER --status needs`), read the section and its file, find where each fact came from (the file's own source list, the log it quotes, the page it links), and stage each fact as a line in the form `chain-inbox/README.md` gives: one fact, one label, the source as a link to the file and section, the link it belongs to, the chain lines it touches. Where the outside source can be opened, open it and say so in the line ("checked at the source" or "read in the report only"). Where no source can be found, stage it as [lead] and say what is missing. Do not add labels to the reports themselves unless the label is certain from the file's own text; a report edit follows the "Keep the indexes current" rule.
2. **Every pending item.** The same source documentation for the 1,542 ready sections and the 113 staged lines: each ends as staged lines whose source was read, with the checked-or-not note. The pool's lines (`chain-inbox/pool/`, PD IDs) get their source opened and the release, merge or page date recorded.
3. **Order:** the phone's own runs first, then by folder, largest "needs a label" count first. One folder and one link per staged folder (`YYYY-MM-DD-queue-FOLDER-linkN/`), at most 20 sections each. After each, run `python3 kit/f7.py chain prep`, `python3 kit/f7.py chain index --write` and the tests; the audit must show no fail. Commit per slice.
4. **Vetting.** Once Part 1's gate passes, run the judge over what Part 2 staged and fix or mark every fail.
5. This is large: plan it as many small slices, say in the hand-over how many are done, and never report a section as vetted that was not read.

## Rules that bind both parts

The working rules in `CLAUDE.md`. No model name in a commit, a file or a pull request. Push only to the session's branch; no pull request unless the owner asks. Do not touch `banana/` (any push there starts a full build). Write for the owner: plain words, the result first.

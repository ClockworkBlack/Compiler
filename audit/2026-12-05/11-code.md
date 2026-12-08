# 11: code review of the merged tree (kit/, .github/): branch clashes and other correctness bugs

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*

Scope: `git diff 4bb63ca 7cdab40 -- kit/ .github/`. Baseline on 7cdab40: the kit tests pass (331); `chain verify` offline gives 20 pass and 3 skip (network).

Scratch scripts, not kept, are called `work/` below. Nothing in the repository was changed.

Status marks: **CONFIRMED** means I reproduced the failure; "by reading" says where I did not. **PLAUSIBLE** means the mechanism is shown but the failure has not happened yet.

## Confirmed

### F1. Reference rows are graded as staged data lines, and the ID-only resume regrades them on every run: CONFIRMED

**Where:**
- `kit/f7kit/judge.py:1141-1151` (`staged_items_bare`) and `:1154-1175` (`staged_items`)
- `kit/f7kit/judge.py:1187-1206` (`done_lines`, keyed by ID only) and `:1353-1358` (the todo filter)
- `kit/f7kit/staged_lines.py:64-95` (`collect`), which also feeds `kit/f7kit/rejected.py:73` (`build`)

**Bug:**
- `prep.staged_rows` (prep.py:142-159) sets `defines=False` on rows of tables whose first column is not `ID`. Examples are the "Line | Change | From" tables and the "Line | What the pool read on 4 Dec 2026 | ..." table in `chain-inbox/pool/DATES.md`.
- `prep.audit` treats those rows as references (prep.py:195).
- The judge, `collect` and the rejected-data builder do not check the flag. They take every row whose first cell matches `^[A-Z]{1,3}D\d+$` as a staged data line, with `data = row["data"] or row["fact"]`, which is `""` for these tables.

**Failure scenario (real tree):** there are 4,242 judge items but only 4,216 distinct IDs. 25 IDs appear twice (RD3 three times), and 26 items have empty data:

| IDs | Where the empty reference rows are |
|---|---|
| RD9, QAD20, RD31 | `chain-inbox/2026-12-04-fold7-runs/README.md:40-42` |
| RD1, RD3, RD6, RD14, RD32 | `chain-inbox/2026-12-04-gemini-research/logic-and-conclusions.md:66-72` |
| RD3, RD19 | `chain-inbox/2026-12-04-gemini-research-2/logic-and-conclusions.md:51-52` |
| 16 PD lines | `chain-inbox/pool/DATES.md:13-33` |

What follows:
- **(a) Paid regrading on every run.** `done_lines` keeps one record per ID, so the other item's digest never matches. Those 25 lines are "todo" on every run and paid for every time. The empty rows are sent to the model as lines to grade.
- **(b) Mixed verdicts within a run (by reading `done_lines`).** Both items log under one ID. The record keeps the first item's `where` and `digest` but takes the per-question verdicts of whichever item is logged last. A real line can therefore carry an empty row's verdicts, or the reverse.
- **(c) The real verdict drops out of AUDIT.md every other run.** `latest.json` alternates between the two places, and `prep.audit` attaches a verdict only where the file matches.

**Already in the committed files:**
- `chain-inbox/judge/lines/*.json` holds 26 empty-data records.
- `chain-inbox/rejected-data/lines.json` has 151 entries; 20 IDs appear twice and 21 entries are empty.
- `rejected-data/failed.md:9-15` shows a phantom `### RD9` with an empty quote, "Staged at fold7-runs/README.md:40". Beside it is the real RD9's "faithful: fail" reason (the 832 MHz cap). The real RD9 appears again at `:99`.

**How confirmed:**
- `work/repro_refrows.py` builds a slice that defines ZD1, plus a "Line | Change | From" table naming ZD1, and runs FakeBackend four times. Run 1: todo_at_start 4. Runs 2, 3 and 4: todo_at_start 1 and graded 1 each. `latest` ZD1 alternates between `queue-test-link7/README.md:5` and `zz-notes/README.md:5`. `staged_lines.collect` yields two ZD1 records, one with data `''`.
- `work/dups.py` gives the real-tree counts.

**Smallest fix:**
- Skip `row.get("defines") is False` in `judge.staged_items`, `judge.staged_items_bare` and `staged_lines.collect`, through one shared helper in prep.
- Key `done_lines` and `latest` by (id, file), or reject duplicate IDs when collecting.

### F2. `Chain.staged()` reads the judge's report, and reference rows, as staged lines: CONFIRMED

**Where:** `kit/f7kit/chain.py:482-497`. It skips only `CHAIN-INDEX.md`, `AUDIT.md` and `chain-inbox/README.md`.

**Bug:**
- `prep.audit` and `judge.staged_files` (judge.py:1129) skip `chain-inbox/judge/` and `chain-inbox/rejected-data/`. `Chain.staged()` does not.
- The verdict tables in `chain-inbox/judge/REPORT.md` start with an ID column, so 113 of their rows become "staged lines".
- The earlier fix for the `defines` clash only removed the key. It kept the `defines=False` rows, so F1's reference rows also show as staged lines with no data.

**Failure scenario:**
- `f7 chain show MD10` prints the real MD10. It then prints two more rows, `MD10 staged chain-inbox/judge/REPORT.md:19` and `:20`, each "(in chain-inbox/, not in the chain yet ...)", carrying "Verdict: one fact / Reason: It combines separate questions about adb access, ...".
- `f7 chain read MD10` prints the model's reasons as MD10's text, for example "MD10 staged chain-inbox/judge/REPORT.md:20 (not in the chain yet): C11.5 says shell GPU-clock access is refused, ...".
- The same holds for every ID that REPORT.md names. `chain find` searches these rows.
- The unknown-ID checks in `cli.py:714` and `:723` accept an ID that only the report names.

**How confirmed:** `work/staged_from.py` (5,519 rows, 113 of them from `judge/REPORT.md`) and the two CLI runs.

**Smallest fix:** in `Chain.staged()`, skip paths under `chain-inbox/judge/` and `chain-inbox/rejected-data/` (as `prep.audit` does) and skip rows whose `defines` is False.

**Same class, latent:** `kit/f7kit/inbox.py:317-322` (`known_ids`) reads every page, including `AUDIT.md` and `judge/REPORT.md`. An ID deleted from its slice therefore still counts as defined until those files are rebuilt. No such ID exists today.

### F3. The commit-and-push loops exit 0 after dropping their own commit: CONFIRMED

**Where:**
- `.github/workflows/chain-judge.yml:222-226`
- `.github/workflows/chain-prep.yml:60-64`
- `.github/workflows/source-pool.yml:152-157`

**Bug:** the loop is `git push origin HEAD:$BRANCH && exit 0; sleep; git pull --rebase -q origin $BRANCH`. When the rebase hits a conflict:
1. git stops mid-rebase with HEAD detached at the remote tip;
2. the loop ignores the pull's failure;
3. the next push sends the remote tip, and git answers "Everything up-to-date";
4. the loop exits 0.

**Failure scenario:**
- Chain judge runs for up to 150 min, in concurrency group `chain-judge-<branch>`.
- Chain prep runs in a different group, `chain-prep-<ref>`. Any push of `research/**`, `chain-inbox/**` or `kit/f7kit/**` starts it.
- Both rewrite `chain-inbox/AUDIT.md` and `audit.json` in full, so they conflict whenever prep commits during a judge run.
- The judge's commit is then lost under a green run: its verdicts, its logs and its `runs.json` record. The next run pays for the same grading again. Because `runs.json` lost the record, the five-hour gate does not hold back the next start.
- In chain-prep and source-pool the lost commit is cheap, as it is regenerated, but the branch keeps an out-of-date audit or pool state until the next run.

**How confirmed:** `work/pushloop2/repro.sh` runs the loop verbatim, minus the sleep, against a local bare remote. It prints "CONFLICT (content): Merge conflict in AUDIT.md", then "Everything up-to-date" and "LOOP EXIT 0 on attempt 2". The remote's log holds only "Chain prep" and "init", and the judge's `verdicts.json` is absent.

**Smallest fix:** `git pull --rebase -q origin "$BRANCH" || { git rebase --abort; exit 1; }`. Alternatively, on a conflict: abort, `git reset --hard origin/$BRANCH`, rerun the regeneration and commit again.

### F4. After a stager run, the judge commits slices without the generated files they make stale, so two kit tests fail on the branch: CONFIRMED

**Where:** `.github/workflows/chain-judge.yml:180-185` (the audit step: `chain prep`, `chain index --write`) and `:211-217` (the commit step).

**Bug:** this is a clash between branches.
- The merged chainindex gives a section the status "staged" once a staged line cites it (chainindex.py:371).
- The merged tests require two kinds of file to be current:
  - every `research/*/CHAIN-INDEX.md` and `CHAIN-QUEUE.json` (`test_chainindex.test_every_index_is_current`);
  - `chain-inbox/PLAN.md` (`test_prep.PrepTest.test_the_plan_is_current_and_names_every_link`).
- The judge workflow rewrites the research indexes but does not `git add` them, and it never runs `chain plan --write`. Its commit step adds only `chain-inbox/judge`, `rejected-data`, `AUDIT.md`, `audit.json` and `chain-inbox/*-queue-*`. Chain prep, by contrast, does both and adds them.
- The judge pushes with GITHUB_TOKEN, so its push starts neither Chain prep nor Kit tests.

**Failure scenario:**
- The stager writes a slice citing `research/14-expert-measurement-gaps/README.md:19`.
- The pushed tree then holds the new slice with that folder's old CHAIN-INDEX.md and CHAIN-QUEUE.json, and an old PLAN.md ("5,135 staged lines" where it should be 5,136; link 5's row 802 where it should be 803).
- Both tests fail for every session on that branch until the next Chain prep run (daily at 11:17 UTC on the default branch, or a session's push).

**How confirmed:** `work/regen/run.sh` builds three trees:
- A = `git archive HEAD`;
- B = A plus one slice in the stager's format, followed by the workflow's audit step;
- C = A plus only the paths the commit step adds.

`current.py` reports A as all current, and C as "PLAN.md current: False; stale indexes: 1 ['research/14-expert-measurement-gaps']". Running the two tests in C's `kit/tests` gives "FAILED (failures=2)".

**Smallest fix:**
- Make the audit step also run `python3 kit/f7.py chain inbox --write || true` and `python3 kit/f7.py chain plan --write`.
- Make the commit step `git add chain-inbox '*CHAIN-INDEX.md' '*CHAIN-QUEUE.json'`, as `chain-prep.yml:53` does. These are generated files, not reports.

### F5. One run can spend 1.5 times JUDGE_CREDITS: CONFIRMED by reading (not run, as it needs the paid service)

**Where:**
- `.github/workflows/chain-judge.yml:166`: the stager gets `--budget-credits $(( ${CREDITS%.*} / 2 ))`.
- `.github/workflows/chain-judge.yml:176`: the judge gets `--budget-credits $CREDITS`.
- `kit/judge/run.py:182-183` builds a fresh `judge.Budget`, with `used_credits` at 0, in each process.

**Bug:** the workflow's header (line 19) and the dispatch input both define CREDITS as what "one run may spend". The judge's Budget never sees what the stager spent.

**Failure scenario:** with CREDITS=30 the stager can spend 15 and the judge 30, so 45 in one run. Each process can also overshoot by one batch, because `Budget.left()` is checked before a request.

**Smallest fix:** give the judge `CREDITS` minus the stager's logged spend. The cruder option is to give each half.

### F6. `judge.scrub` rewrites facts as "[address]" and "[path]": CONFIRMED (the mechanism; no staged line hit yet)

**Where:** `kit/f7kit/judge.py:255-264`.
- `_MAIL = [\w.+-]+@[\w-]+\.[\w.]+`; `_PATH` takes any `/tmp/...`.
- It is applied to every line the stager writes (`kit/f7kit/stager.py:143`) and to every fetched source excerpt (`judge.py:1032`).

**Bug:** another branch refined `prep.PRIVATE` so that HIDL names, driver strings and `/data/local/tmp` stay facts. `judge.scrub` was not refined.

**Failure scenario:**

| Input | Output of `judge.scrub` |
|---|---|
| `vendor.samsung.hardware.thermal@1.0-service` | `[address]-service` |
| `android.hardware.thermal@2.0::IThermal` | `[address]::IThermal` |
| `V@0800.72` | `[address]` |
| `/data/local/tmp/f7probe` | `/data/local[path]/f7probe` |

- 78 lines in 33 research and chain pages would change. For example, V@0800.39, .64.7, .64.8 and .72 appear in `research/adreno-830/notes/stock-driver.md` and in other pages.
- One queued section the stager will read, `research/STALE-FIXED.md:22`, holds `V@0800.39`.
- A line staged from that section would say "[address]", and the judge, comparing it with its source, fails it as unfaithful.
- A fetched GitHub page loses its driver strings before the judge reads it.

**How confirmed:** direct calls of `judge.scrub` give the outputs above. A scan of the queued sections found the one hit.

**Smallest fix:** reuse prep's refined patterns:
- an address only when it is not `@<digit>.<digit>`, as prep's `@(?!\d+\.\d)` does;
- paths only for home directories and `/tmp/claude...`.

Alternatively, scrub only model replies and error text, never staged data or source excerpts.

### F7. heatlog judges the CPU and GPU caps as heat when only the overlay line carries the thermal status: CONFIRMED (on a synthetic log)

**Where:** `kit/f7kit/heatlog.py:440`, where `readings` holds only pace lines with thermal 0 or more, and `:565` and `:604`, where `if readings:` decides whether the caps are reported or judged.

**Bug:**
- The module's own rule (docstring lines 5-7, and `CAPS_NOT_HEAT` at `:72-79`) says caps are "not counted as heat when the log has a thermal status".
- The code looks only at the pace lines. A log whose overlay line has the status, but whose pace lines print `-1`, is therefore judged by its caps.

**Failure scenario:**
- Input: an overlay line "thermal status 0, headroom 0.60, CPU caps 3532/3532 4473/4473", plus 40 pace lines "thermal -1, headroom nan; CPU MHz 1996/1996 1958/1958".
- Result: verdict **hot**, with "fail: CPU clocks capped below 85 % ... in 39 of 39 windows".
- So run E's load caps are counted as heat on a cool start, and the session is voided.
- Whether real logs take this shape (a status the overlay can read but the pace line cannot) is unproven.

**How confirmed:** `work/heatlog_overlay.py`.

**Smallest fix:** set `has_status = bool(readings) or any(o["thermal"] >= 0 for o in overlay)` and test `has_status` at `:565` and `:604`.

### F8. AUDIT.md's queue table leaves out the "staged" status: CONFIRMED, low

**Where:** `kit/f7kit/prep.py:240-242` and `:335-337` count only READY, NEEDS_LABEL and NOTHING. The merge added STAGED (`chainindex.py:52-53`).

**Failure scenario:** `chain-inbox/AUDIT.md:2705` reads "| all | 12 | 20 | 356 |", while the CHAIN-QUEUE.json files hold 2,595 "staged" sections (2,983 in all).

**Smallest fix:** count over `chainindex.STATUSES` and add a Staged column.

### F9. `f7 chain plan N` crashes for a link with no row: CONFIRMED, low

**Where:** `kit/f7kit/plan.py:246`, `next(x for x in p["links"] if x["link"] == only)`.

**Failure scenario:** `f7 chain plan 99` gives "ERROR unexpected error: StopIteration()".

**Smallest fix:** use `next(..., None)` and print "no link N".

### F10. Two verify checks pass while their claim is false: CONFIRMED, low

**V42** (`kit/f7kit/verify.py:601-619`):
- **Claim:** refs/builds/banana-f7 was "rebuilt on 5 Dec from ... (da23822)" and holds build 4's tree.
- **What it tests:** only build-info.txt: patch 0005 present, patch 0015 present, no "pick 024b2509".
- **Failure:** origin's ref is now `6be19c7`, "Banana Native F7 build of fc32452..." (5 Dec, 15:46 UTC). It carries a patch build 4 lacks ("the battery on the five-second pace line"). All three tests pass on it, so V42 passes. Confirmed by evaluating V42's logic on the fetched ref, `work/refs.git`.
- **Also PLAUSIBLE, until the merge is pushed:**
  - the merged tree deletes `banana/patches/0005`;
  - `banana-native-f7.yml` force-pushes refs/builds/banana-f7 on any branch's push under `banana/**`;
  - so the first push of 7cdab40 turns the ref into build 5. V42 then fails, and STATE's "holds build 4's tree" is false.
- **Smallest fix:** check the build's source commit against the one the claim names, or claim only what is checked.

**V10** (`verify.py:354-381`):
- **What it tests:** `heat.judge` only with `gpu_cap_mhz` set, which is the max_gpuclk branch.
- **Why that misses the phone:** on the Fold 7, adb cannot read max_gpuclk. The real branches are thermal_pwrlevel (`heat.py:246-257`) and "not readable" (`heat.py:258`).
- **Failure:** with no GPU reading at all, `heat.judge` returns ready=True. That contradicts the claim "ready only at ... the GPU cap at its top".
- **How confirmed:** direct `heat.judge` calls. Level 3 gives not ready and level 0 gives ready, which is correct; no GPU reading gives ready.
- **Smallest fix:** add level-0, level-3 and no-reading cases, or reword the claim.

## Plausible

### P1. The AI judge will run, and spend, on every session branch: PLAUSIBLE

This follows GitHub's documented `workflow_run` behaviour. It has not been seen yet, because `chain-judge.yml` is not on the default branch.

**Where:**
- `chain-judge.yml:35-37`: `workflow_run: workflows: ["Chain prep"]`, with no `branches:`.
- `chain-judge.yml:75`, `:99` and `:103`: the concurrency group, BRANCH and the checkout all follow `head_branch`.
- `chain-prep.yml:10-13`: its push trigger runs on any branch and now also covers `kit/f7kit/**` and `kit/tests/**`.

**Bug:** `workflow_run` fires for runs on any branch unless filtered. The comment at `chain-judge.yml:30` and STATE ("the pool, Chain prep and the judge run only from it") assume the default branch only.

**Failure scenario:** once the merge reaches the default branch, a session's push of research or kit code starts Chain prep on that branch, and Chain prep then starts Chain judge there.
- The stager and the judge spend credits on that branch.
- Each branch has its own `runs.json` five-hour window, so N active branches cost about N times the daily spend.
- Bot commits land on the session's branch, so the session's next push is rejected until it pulls.

**Smallest fix:** add `branches: [claude/fold7-research]` under `workflow_run`.

### P2. The stager will hand out a prefix a hand-prepared slice already uses: PLAUSIBLE, low

**Where:** `kit/f7kit/stager.py:361-369`. `new_prefix` looks only at the prefixes of data lines and at its own state.

**Failure scenario:**
- YS is used by `chain-inbox/2026-12-04-queue/research-objects-link6.md` (YSO1-YSO4, no data lines).
- YS is the 25th free prefix; the next one handed out is SC. At up to 12 slices a run, YS comes within a few runs.
- Two folders would then share YS, against `chain-inbox/README.md:56` (a prefix "of the slice's own ... so they cannot collide").
- YSD lines added later to the hand-prepared slice would collide with the stager's.

**Smallest fix:** collect prefixes from every staged ID (`prep.STAGED_ID`), not only from data lines.

### P3. The inbox and plan ID regexes miss the staged kinds X, B and S: PLAUSIBLE, low

**Where:** `kit/f7kit/inbox.py:34`, `:42` and `:320`, and `kit/f7kit/plan.py:38`, accept only D, L, C and O. `prep.STAGED_ID` accepts any kind; there are 127 such IDs (EB1-3, ES1, GX1 and others).

**Failure scenario:** a "Staged as EB1" reference is never checked, and PLAN.md neither counts nor places these lines.

**Smallest fix:** use one shared ID regex in all three modules.

## Checked, no bug found

- **Renamed IDs.** Every regex that recognises a staged ID accepts the renamed GRD/GRL/GRO, CPD/CPC, FKD/FKL/FKO and BXD...BGO. `prep.STAGED_ID` and `judge.STAGED_ID` agree on data lines (`work/idforms.py`).
- **Verify's staged IDs** resolve to the intended lines, for example GRD4 to `2026-12-04-grading/README.md:14`, CPD1 to `2026-12-05-kit-caps/README.md:11` and TD1 to `2026-12-05-probe-tiles/README.md:11` (`work/verify_ids.py`). The golden sets and the code hold no old IDs.
- **Heat and bench units:**
  - meminfo kB to MiB and sysfs Hz to MHz are correct;
  - KGSL levels count from 0 at the top clock, through `heatlog.gpu_level_mhz` over the 15 Adreno 830 steps;
  - doctor's cat order matches its parse names;
  - the 4,000 MiB swap mark is as reconciled in 4cf3262;
  - nothing still uses the removed `SAMSUNG_APP_CEILING_MHZ`.
- **Tokens.** The workflow token is sent only to api.github.com (`judge.py:992-994`, `observe.py:905-914`). The tests step blanks it.

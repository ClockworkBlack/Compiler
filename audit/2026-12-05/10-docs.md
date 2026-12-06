# 10: the documentation the eight merged branches added or changed

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*

Checked at HEAD `7cdab40` (a scratch clone), default branch `4bb63ca`, on 5 Dec 2026. Read-only: nothing in the repository was changed.
Commands run in the clone: `chain check` (19 links, 1,915 lines, holds), `chain verify` (20 pass, 0 fail, 3 skipped),
`chain plan` (byte-identical to `chain-inbox/PLAN.md`), `chain queue`, `chain recall` (50 of 52), `chain inbox --check`
(269 slices in form), `chain audit` (5,406 rows, 0 fail), `chain page`, `chain show` on every staged ID named in STATE.md
and in the new corrections-log rows, `kit/judge/run.py --help`, the kit suite (331 tests, OK), a link and anchor check over
58 in-scope pages (0 broken; one hit is an example inside a code span, chain-inbox/README.md:77). One network read:
`git ls-remote origin 'refs/builds/*'` and a blob-filtered fetch of `refs/builds/banana-f7` into my clone.

**Counts:** 61 claims checked (table rows): 19 ok, 11 wrong, 29 stale, 2 unclear. Most important first.

## 1. Renamed staged IDs: the old prefixes are still printed where readers look them up (stale; high)

The merge renamed four folders' IDs (research/STALE-FIXED.md:20; audit/2026-12-05/README.md:55-58): grading GD/GL/GO to
GRD/GRL/GRO, kit-caps KD1/KC1 to CPD1/CPC1, kernel-source ZK to FK, Gemini B-C VX/VT/VF/VB/VG to BX/BT/BF/BB/BG. The
folders' own headers and the index rows still give the old prefixes, and every old name now resolves to another folder's
line: `chain show ZKD4` gives "ERROR ZKD4: not staged"; `VXD2` gives `2026-12-04-queue/expert-fex-link13-04.md:36`; `VGD3`
gives `2026-12-04-queue/expert-dxvk-link14-03.md:38`; `KD1` gives `2026-12-05-predictive-models/data.md:11`; `GD5` and
`GL3` give the Gemini heat lines (`2026-12-04-gemini-research/data.md:28`, `logic-and-conclusions.md:11`).

| Page | Claim | Verdict | Evidence | Fix `old → new` |
|---|---|---|---|---|
| research/STALE-FIXED.md:20 | renamed in "every page that cites their lines" | wrong | the eight lines below still name the old prefixes | fix the eight lines below (then the row is true) |
| chain-inbox/2026-12-05-fold7-kernel-source/README.md:3 | "Prefix **ZK** (ZKD data, ZKL logic, ZKO open items)" | stale | body lines are FKD1-22, FKL1-9, FKO1-8 (same file, :23-70) | `**ZK** (ZKD data, ZKL logic, ZKO` → `**FK** (FKD data, FKL logic, FKO` |
| chain-inbox/2026-12-05-gemini-b-c-checked/README.md:3 | "Prefixes: **VX** DXVK, **VT** ..., **VF** ..., **VB** ..., **VG** ..." | stale | body uses BXD/BTD/BFD/BBD/BGD (`chain show BXD1` resolves there) | `**VX**`, `**VT**`, `**VF**`, `**VB**`, `**VG**` → `**BX**`, `**BT**`, `**BF**`, `**BB**`, `**BG**` |
| chain-inbox/2026-12-04-grading/README.md:5 | "IDs use a G prefix (GD data, GL logic, GO open items)" | stale | rows are GRD1-12, GRL1-6, GRO1-3 (:11-41) | `a G prefix (GD data, GL logic, GO` → `a GR prefix (GRD data, GRL logic, GRO` |
| chain-inbox/2026-12-05-kit-caps/README.md:5 | "IDs use a K prefix (KD data; KC a conclusion ...)" | stale | rows are CPD1 (:11), CPC1 (:17) | `a K prefix (KD data; KC` → `a CP prefix (CPD data; CPC` |
| chain-inbox/README.md:28, :29 | "(ZK IDs)"; "(VX, VT, VF, VB, VG IDs)" | stale | as above | `(ZK IDs)` → `(FK IDs)`; `(VX, VT, VF, VB, VG IDs)` → `(BX, BT, BF, BB, BG IDs)` |
| handoff/2026-12-05-gemini-primary-sources/README.md:15-17 | "facts staged as ZK lines"; "Staged as VX, VT, VF and VB lines"; "Staged as VG lines" | stale | as above | `ZK lines` → `FK lines`; `VX, VT, VF and VB` → `BX, BT, BF and BB`; `VG lines` → `BG lines` |
| handoff/.../results/P1-fold7-kernel-and-firmware/checked-against-real-source.md:3, :5 | "(ZK lines)"; "Use the ZK lines" | stale | as above | `ZK` → `FK` (twice) |

## 2. The hand-over tells the next session to reuse taken prefixes (wrong; high)

| Page | Claim | Verdict | Evidence | Fix |
|---|---|---|---|---|
| handoff/2026-12-05-gemini-primary-sources/README.md:32 | "Stage only lines that passed, in the chain's form (`KD`, `UD`, `GD` IDs)" | wrong | all three are taken: `chain show KD1` → predictive-models/data.md:11, `UD1` → upstream-check-and-fixes/README.md:13, `GD1` → gemini-research/data.md:24. Nothing catches a cross-folder collision: `chain inbox --check` reads form only ("269 slice file(s); every one is in form"), and no test in kit/tests checks staged-ID uniqueness (grep `def test_.*(unique\|duplicate)` finds only test_import.py:78). The three prompts say the same ("for example KD1, KL1, KO1", PROMPT-A/B/C:116) | `(`KD`, `UD`, `GD` IDs)` → `(a prefix no staged folder uses: `chain show` it first)`; prompts :116 `KD1, KL1, KO1` → `XYD1, XYL1, XYO1` with a free prefix |

## 3. The judge's cost limits are understated (wrong; high: the owner's AI credits)

| Page | Claim | Verdict | Evidence | Fix |
|---|---|---|---|---|
| handoff/2026-12-04-judge/PROMPT.md:27; workflow comment chain-judge.yml:19 | "`JUDGE_CREDITS` caps a run (default 30)"; "sets the credits one run may spend" | wrong | in mode run/stage the stager step gets `--budget-credits $((CREDITS/2))` and then the Judge step `--budget-credits "$CREDITS"` (chain-judge.yml, steps "Stage the next queue slice" and "Judge"); each process builds its own `judge.Budget` (kit/judge/run.py:182-183; kit/f7kit/judge.py:503-545, no shared ledger), so a scheduled run may spend 15 + 30 = 45 | `caps a run (default 30)` → `caps the judge step (default 30; the stager step half that again)`; or share one Budget across the steps |
| handoff/2026-12-04-chain-expansion/RESULTS.md:66 | "four runs a day, up to 30 AI credits each" | wrong | as above; also every push touching `kit/f7kit/judge.py`, `stager.py`, `linechecks.py`, `observe.py`, `kit/judge/**` or the workflow runs mode `measure` on any branch (no branch filter; MODE `push → measure`), outside the five-hour guard (which applies only to `run`); measure runs cost 17.8 credits on 4 Dec 22:40 (b5 10.68 + b15 7.08, REPORT.md:149-150) | `up to 30 AI credits each` → `up to 45 AI credits each (stager 15, judge 30), plus a measure run per push to the judge's code` |
| research/STATE.md:111 | default branch "(the pool, Chain prep and the judge run only from it)" | wrong | only schedule and workflow_run start only there (chain-judge.yml:30 comment); `push:` triggers in chain-prep.yml and chain-judge.yml have no `branches:` filter, so pushes run Chain prep (it commits) and the judge's measure (it spends credits) on any branch; runs.json holds ten measure runs of 4-5 Dec (push or dispatch; which branch is not recorded there) | `(the pool, Chain prep and the judge run only from it)` → `(their schedules run only from it; pushes run anywhere)` (+2 bytes; STATE.md is 32,756) |
| chain-inbox/README.md:106 | "runs four times a day (every six hours, one of them after Chain prep)" | ok | cron `47 5,11,17,23 * * *`; Chain prep `17 11 * * *`; plus workflow_run after Chain prep behind the five-hour guard | - |

## 4. "The queue lists no section" is no longer true (stale; medium)

`chain queue` at HEAD: `all 12 20 2595 356` (ready, needs a label, staged, nothing). The 32: research/14-expert-measurement-gaps/README.md
(18 sections: "A1. Framework" ... "Caveats"), research/STALE-FIXED.md (12 "Stale statements fixed on ..." sections),
research/adreno-830/notes/verification/silicon-architecture.verify.md (2), from the committed CHAIN-QUEUE.json files.
`chain-inbox/2026-12-05-expert-measurement-gaps` does not cite report 14's sections (queue row: 0 0 0 6).

| Page | Claim | Verdict | Fix |
|---|---|---|---|
| chain-inbox/README.md:17 | "the queue now lists no section as ready or as needing a label" | stale | `the queue now lists no section` → `on 4 Dec the queue then listed no section` + `(5 Dec: 12 ready, 20 need a label)` |
| handoff/2026-12-04-judge/PROMPT.md:9 | "`f7 chain queue` lists no section ...; The stager has nothing left in the queue" | stale | `lists no section as ready or as needing a label` → `listed none then (5 Dec: 12 ready, 20 need a label)` |
| handoff/2026-12-04-chain-expansion/RESULTS.md:7 | "The queue now lists no section as ready or as needing a label" | stale | `now lists` → `then listed` + `(32 came later)` |
| chain-inbox/judge/REPORT.md:202 (generated) | stager "Backlog: 2387 sections ... about 15 days" | stale | counted on the default branch on 4 Dec (PROMPT.md:9 says so); today 32. Regenerated by the next stager run; no hand edit |

## 5. Rejected data: counts include 21 rows that are not lines, and a stale "cannot be listed" (wrong; medium)

| Page | Claim | Verdict | Evidence | Fix |
|---|---|---|---|---|
| chain-inbox/rejected-data/README.md:7 (generated) | "112 lines failed, 39 need a person" | wrong | lines.json has 151 entries; 21 have empty `data` and point at rows that only mention an ID: the fold7-runs correction table (`README.md:40`, `:42`: RD9, RD31), `pool/DATES.md` (12), the Gemini `logic-and-conclusions.md` tables (7). Without them: 100 and 30, the same as REPORT.md:8 ("100 have a fail, 30 have a 'cannot tell'") | in kit/f7kit/rejected.py `_entry` (:51) skip a record with empty `data`, or keep table rows that are not staged lines out of the lines index; `chain show RD31` also lists the correction row first (lead, the same cause) |
| chain-inbox/rejected-data/README.md:31 (template kit/f7kit/rejected.py:161) | "the stager does not say which it left out, so they cannot be listed" | stale | stager s4 lists them (kit/f7kit/stager.py:55, :132); kit/f7kit/leftout.py writes chain-inbox/judge/log/left-out/ (CLAUDE.md and chain-inbox/README.md point there) | `the stager does not say which it left out, so they cannot be listed.` → `[judge/log/left-out/](../judge/log/left-out/README.md).` |

## 6. Cap readings the 4-5 Dec corrections already overturned (stale; medium)

Recounted from `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`: at status 0 (500 lines) the top pair 3,532 / 4,473 held on
234, at headroom 0.55-0.77; of the 273 status-0 lines at headroom 0.73 or less, 45 had a lower pair; GPU caps at status 0:
1,200 on 355, 900 on 93, 967 on 21, 1,100 on 15, 832 on 12, 1,050 on 4. The kit dropped the CPU pass mark on 5 Dec
(kit/f7kit/heat.py:220; staged CPD1).

| Page | Claim | Verdict | Fix |
|---|---|---|---|
| chain-inbox/2026-12-04-queue/README.md:43 | "at status 0 with headroom 0.73 or less the top clocks were 3,532 / 4,473 MHz" | wrong | → `at status 0 the top pair, 3,532 / 4,473 MHz, held on 234 of 500 lines, at headroom 0.55-0.77 (RD8)` |
| chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:31 (GML2) | "the caps followed headroom, top clocks at 0.73 and under" | stale | → `the top pair held on 234 of 500 status-0 lines (RD8); GRL3: they follow load too` |
| chain-inbox/2026-12-04-queue/README.md:45 | "caps the GPU at 900-967 MHz already at status 0" | stale | `900–967` → `832–967` |
| chain-inbox/2026-12-04-queue-labels/README.md:7 | "the start check's CPU mark, "1,996 / 1,958 MHz or higher", passes windows that cannot hold 29 fps" | stale | `CPU mark, "1,996 / 1,958 MHz or higher", passes` → `CPU mark of 4 Dec, "1,996 / 1,958 MHz or higher" (gone 5 Dec: CPD1), passed`; the medians hold (24.6 / 26.8 / 28.75 / 30.0 fps at 1,996 / 2,227 / 2,400 / 2,745 MHz, recounted) |
| banana/research/2026-12-02-build3/README.md:984 | "in Link's house, at thermal status 0 (headroom 0.76-0.79), the GPU cap sat at 832-967 MHz ... a median 29.5 fps" | wrong (minor) | window 03:14:34-03:24:54 (caps 832/900/967): headroom 0.76-0.80 (0.80 at 03:14:49 and 03:14:54), median 29.5 ok; `0.76–0.79` → `0.76–0.80` |

## 7. The kernel source against STATE.md and itself (stale; medium)

| Page | Claim | Verdict | Evidence | Fix |
|---|---|---|---|---|
| chain-inbox/2026-12-05-fold7-kernel-source/README.md:7 | "each of the seven cap pairs the phone has logged is a row (FKD4, FKD5)" | stale | its own FKD19 (:40): the 976 windows of 3-4 Dec used 17 rows; STATE.md:21 "(17 by 4 Dec)" | `each of the seven cap pairs the phone has logged is a row (FKD4, FKD5)` → `every cap pair the phone has logged, 17 by 4 Dec, is a row (FKD4, FKD5, FKD19)` |
| research/STATE.md:21, :29 | "the Fold 7's own table is unread (chain D10.51, L5.26)"; "the Fold 7's own package is unread, chain O10.9" | stale | the staged folder read a mirror of the SM-F966U release: 23-row table (FKD4), "It closes the question chain D10.51 and L5.26 left open"; mirror not yet matched to Samsung's page (FKO3) | :21 `the Fold 7's own table is unread (chain D10.51, L5.26)` → `the Fold 7's own, from a mirror: inbox FKD4`; :29 `the Fold 7's own package is unread, chain O10.9` → `the Fold 7's own: a mirror, staged (FKD4)` (both shorter) |
| chain-inbox/README.md:28 | "the 23-row CPU limiter table" | ok | FKD4 (`limit,max_table` of 23 rows) | - |

## 8. The Banana Native build ref (wrong / stale; medium)

`git ls-remote origin`: `refs/builds/banana-f7` = `6be19c7`, "Banana Native F7 build of fc32452ca2..." (15:46 UTC 5 Dec);
`fc32452` is not in the merged tree. Its build-info.txt still applies "the GPU clock floor follows the frame on host DCVS"
(patch 0005) and has no #710 pick, and adds "the battery on the five-second pace line" (diff against the local `5b589ae`).

| Page | Claim | Verdict | Fix |
|---|---|---|---|
| chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:41 (UO1) | "build 5 from `refs/builds/banana-f7`" | wrong | the ref holds build 4's content (STATE.md build 4 paragraph says so too): `build 5 from `refs/builds/banana-f7`` → `build 5, once `refs/builds/banana-f7` holds it` |
| research/STATE.md, "Banana Native F7 build 4" | "Since 5 Dec it holds build 4's tree (`5b589ae`: 0001-0015, no PR #710)" | stale (hash; substance holds) | `(`5b589ae`: 0001–0015, no PR #710)` → `(`6be19c7`: 0001–0015+, no PR #710)`; the "+" is a patch from an unmerged branch: read build-info.txt before signing |

## 9. handoff/2026-12-04-judge/PROMPT.md: the plan's figures of 4 Dec (stale; medium)

| Line | Claim | Verdict | Evidence | Fix |
|---|---|---|---|---|
| :37 | "The golden set: 75 items ... 15 held back as the test split (5 good, 7 bad, 3 cannot tell)" | stale | kit/judge/golden/golden.json: 170 items; test 92 (24 good, 36 bad, 32 cannot tell); train 78 | prefix `(4 Dec; 5 Dec: 170, test split 92)` |
| :41 | "Fix the prompt for those two cases (j3)" | stale | `PROMPT_VERSION = "j8"` (kit/f7kit/judge.py:46) | `(j3)` → `(j3; now j8)` |
| :59 | "Link 5 has 13 bytes free: this fold-in opens `05-heat.2.md`" | stale | PLAN.md: 05-heat.md 57,328 bytes, 16 free; 05-heat.2.md exists (840 bytes, no lines) | → `Link 5's first page is full: its lines go on 05-heat.2.md, open since 5 Dec` |
| :61 | "links 12, 13, 14 and 19 each need 4-5 continuation pages; 5, 7, 8, 10, 11, 15, 16, 17, 18 one each" | stale | PLAN.md "Pages to add": 5: 6; 12, 14: 5; 7, 13, 18: 4; 10, 11, 19: 3; 6: 2; 2, 3, 8, 9, 15, 17: 1; 16: none | → `(pages per link: PLAN.md, "Pages to add"; most: link 5 six, 12 and 14 five)` |
| :9 | "Staged, waiting: 4,964 lines ... (4,693 once second stagings and rejected claims are left out)" | stale | PLAN.md: 5,135 waiting, 79 second stagings, 123 rejected (5,337 rows) | `4,964 lines ... (4,693` → `5,337 lines ... (5,135` |
| :9 | "The judge's gate passed on 4 December (test split of 83 lines: 99, 98, 100, 94 %)" | ok | REPORT.md gate history, 4 Dec 22:59 b5: 99 · 98 · 100 · 94 | - |
| :27 | cron 05:47, 11:47, 17:47, 23:47 UTC; commits judge/, AUDIT.md, audit.json, staged folders | ok (it also commits rejected-data/) | chain-judge.yml cron and "Commit the results" | add `rejected-data/` |

## 10. handoff/2026-12-04-chain-expansion/RESULTS.md (stale; low-medium)

| Line | Claim | Verdict | Evidence | Fix |
|---|---|---|---|---|
| :58 | "**Its run of 5 Dec failed the gate** (run 47471217136: label 91 %, chain 84 %)" | stale | REPORT.md:153-158: 03:05 failed, 03:44 b15 passed, 04:21 b15 (j8) passed (96 · 99 · 99 · 92) | → `Its first run of 5 Dec failed (03:05: label 91 %, chain 84 %); the 03:44 and 04:21 runs passed` |
| :58 | "3,745 of the 4,003 staged data lines have no verdict yet" | stale | audit.json: 4,216 staged data rows; 233 graded | `3,745 of the 4,003` → `about 3,980 of the 4,216` (audit.json data rows less 233 graded) |
| :11, :63 | "Lines without a link fell from 549 to 49"; "49 remain" | stale | PLAN.md: 63 name no link | `49` → `63 (5 Dec)` |
| :65 | "the suite has 286 tests on this branch" | stale | 331 (ran here; STATE.md:60 and `chain verify` V30 agree) | `286` → `331` |
| :3 | "the chain still holds its 1,915 lines" | ok | `chain check`: 830+373+176+148+115+105+168 = 1,915 | - |

## 11. Smaller page faults

| Page | Claim | Verdict | Evidence | Fix |
|---|---|---|---|---|
| README.md:5-6 | two "**Start here:**" lines | wrong | line 5 (added) and line 6 (old) repeat the first two sentences; no blank line between, so they render as one paragraph | line 6 → `What changed in the sources since: [research/pool/DIGEST.md](research/pool/DIGEST.md).` |
| chain/TRACES.md row "Why 2.0 GHz on a cool phone?" | the premise of a fixed 2.0 GHz | stale | STATE.md:21 "Samsung's CPU caps for Banana Native are no fixed ceiling"; staged GRD5, GRL3 | `Why 2.0 GHz on a cool phone?` → `Why 2.0 GHz on a cool phone (staged GRL3 contests it)?` |
| banana/README.md:19 | "Game settings › **Keep GPU clock up**" | unclear | chain S18.7 (chain/18-banana-native.md:123): "Game page › Performance › Speed › Keep GPU clock up (next start)"; CLAUDE.md asks for exact menu paths | `Game settings ›` → `the game's page › Performance › Speed ›` (check in the app) |
| chain-inbox/2026-12-05-exam/README.md:139 (EB2) | `[[kit/tests/](../../kit/tests/)test_measure.py](../../kit/tests/test_measure.py)` | wrong (markup) | a link inside a link text | → `[kit/tests/test_measure.py](../../kit/tests/test_measure.py)` |
| chain-inbox/judge/REPORT.md:61-62, :132 (generated) | RD31 at `data.md:61`; "92 of the golden set's 168 items" | stale | RD31 is at data.md:63; golden.json has 170 since `c33ad6c` (04:39, after the 04:21 run) | regenerated by the next run; note the gate key includes the golden set's hash (judge.py:1214), so verdicts wait until the gate passes again on 170 items |
| CLAUDE.md, exam line | "3 Dec: 16 correct, 35 partly, none wrong" | unclear | 16 + 35 = 51 of 52; the 52nd was "reference wrong" (chain/exam/README.md:5, :35) | `none wrong` → `none wrong, 1 reference wrong` (if room) |

## Verified ok (no change)

| Claim | Evidence |
|---|---|
| Every relative link and anchor in 58 in-scope pages opens | link check script (0 broken) |
| Every staged ID named in STATE.md (28) and in the 19 new corrections-log rows of README.md resolves to the intended line | `chain show` each (STATE: GRD1/3/4/5/7, GRL3, GRO1, CPD1, TD1, RD1/4/7/23/24/26/28/30/31/32/37, RO1/2/9, MD1/2/3, ED45, EL17) |
| chain-inbox/PLAN.md header and tables (5,135; 63; 79; 123; 76; 174; room per page) | `chain plan` output identical to the file |
| chain-inbox/README.md: golden set 170, test split 92, three in ten "cannot tell" (51 of 170), gate 90 % and 95 % of passes right, stager 2 slices of 20 up to 12 (240), `run.py claim/lines/find/leftout/validate`, FOLDED.tsv | golden.json counts; chain-judge.yml comments; `run.py --help`; file exists |
| Chain prep "after each source pool run, on every push of research and daily", commits only inbox, indexes, queues; `verify --refs` after the commit | chain-prep.yml triggers, `git add`, last step |
| CLAUDE.md: 146 and 123 slice files; `chain verify` 23 claims; recall and verify in the unit tests | `ls` counts; verify.py; kit/tests run |
| kit/README.md: `chain recall` 52 cases, `chain verify` 23 claims, `heat check` drops the fixed pair, thermal_pwrlevel readable on the Fold 7 | `chain recall`: 50 of 52 in the first 10; heat.py:220; RD4 |
| STATE.md "331 tests pass (52 check the chain)" | kit suite: "Ran 331 tests ... OK"; V30 |
| chain/README.md "Growing The Chain": `chain page N --write`, `## Pages`, `LINK_WORDS`; 16 links have an empty page 2 | `chain page`; 05-heat.md:11; chainindex.py:59; 16 `*.2.md` |
| chain/TRACES.md: 24 questions; its 170 IDs exist (6 partly replaced, traced as history) | row count; `chain show` each |
| chain/exam/README.md second sitting: 23 / 29 / 0; fresh 0 / 15; 126 staged exam lines | README tables; staged folder |
| research/README.md maps every research folder, 14-expert and 14-gemini included | folder loop: none missing |
| banana/withdrawn/README.md: 0005's floor at 100 % in every play window | RD23, RD37 |
| Gemini B-C counts: 80 claims (26/29/2/23); hand-over P2 46 (18/23/1/4), P3 34 (8/6/1/19) | B-C README claims table; handoff README:16-17 |

## Leads (not confirmed)

- A test for staged-ID uniqueness across folders would have caught finding 1's collisions and would catch finding 2's; it
  must skip correction-table rows that repeat an ID (fold7-runs/README.md:40-42), which today also show up first in
  `chain show RD31` and as phantom rows in rejected-data (finding 5).
- config.json "chosen" note says b15 passed "with prompt j7"; the last pass (04:21) ran j8/c6. Not checked further.

## Not reached

The facts behind each new corrections-log row (only their IDs were checked); banana/README.md's other new rows (#710
details, the four bounded-wait commits); kit/wine/ENHANCED.md and kit/wine/README.md beyond the diff lines read;
chain/exam per-discipline rows against grading/*.md; chain-inbox/judge/log/README.md; handoff HANDOFF.md's 4 Dec figures
(historical); whether the 56 KB budget really leaves out the `## Pages` table (chain check passes).

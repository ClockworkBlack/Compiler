# The exam's third sitting (8 Dec 2026): the record in chain/exam/

Written from the 14 grade files here (grades-K.json), not regraded. Causes matched by their leading words.

## Counts per discipline (recounted from the JSON)

| Key | First set (of 4) | Fresh set | Missed points: first / fresh | Fixes | Reference notes | Recall cases |
|---|---|---|---|---|---|---|
| heat | 4 correct | 1 correct | 7 / 4 | 2 | 5 | R81–R84 |
| gpu | 2 correct, 2 partly | 1 partly | 3 / 3 | 2 | 4 | R80 |
| turnip | 4 partly | 1 partly | 7 / 1 | 4 | 6 | R97–R100 |
| vulkan | 1 correct, 3 partly | 1 partly | 4 / 4 | 4 | 3 | R101–R103 |
| wine | 3 correct, 1 partly | 1 correct | 9 / 4 | 4 | 5 | R104–R105 |
| dxvk | 4 correct | 1 correct | 1 / 1 | 1 | 5 | none |
| dx12 | 2 correct, 2 partly | 1 partly | 8 / 4 | 4 | 4 | R72–R77 |
| gamenative | 2 correct, 2 partly | 1 partly | 8 / 5 | 2 | 4 | none |
| android | 1 correct, 3 partly | 1 partly | 6 / 5 | 6 | 5 | R53–R62 |
| switch | 3 correct, 1 partly | 1 partly | 10 / 4 | 3 | 4 | R92–R96 |
| measurement | 1 correct, 3 partly | 1 partly | 9 / 3 | 6 | 8 | R85–R91 |
| architecture | 1 correct, 3 partly | 1 partly | 7 / 3 | 4 | 5 | R63–R68 |
| dolphin | 1 correct, 3 partly | 1 correct | 11 / 2 | 5 | 3 | R69–R71 |
| engineering | – | 2 partly (of 2) | – / 10 | 8 | 7 | R78–R79 |

## Totals (recounted; they match step8/README.md (e))

- First set: 25 correct, 27 partly, 0 wrong. Fresh set: 4 correct, 11 partly, 0 wrong.
- Causes per missed point (143): reasoning error 71 (first 48, fresh 23), line exists but was not found 53 (37, 16), chain lacks the line 14 (4, 10), chain line wrong 5 (1, 4); none staged only.
- Main cause per question (the grade's cause field): first set none 16, reasoning 18, not found 15, lacks 3; fresh set none 1, reasoning 6, not found 4, lacks 3, wrong 1. 13 first-set questions had no missed point at all; heat's Q1–Q3 and fresh Q5 list only minor points with cause "none".
- 55 fixes in 35 questions; 68 reference errors.
- Movement against 5 Dec (first set): 9 rose, 16 stayed correct, 20 stayed partly, 7 fell (dx12 Q4, switch Q4, turnip Q1, wine Q2: lines not found; gamenative Q1, Q2, gpu Q1: reasoning).

## What was written

- chain/exam/grading/K.md (14 files): a "Graded 8 Dec (third sitting)" block under each question after its 5 Dec block (grade, main cause, the grader's missed points, a point whose own cause differs from the main one tagged in brackets, the fixes line where the question has fixes); a "Score on 8 December 2026" line; the reference errors as "- Graded 8 Dec:" bullets in the grader's notes. Clock times of runs and logs were taken out of the text (log file names written as `2026-12-05-*-getprop.txt`, times as offsets or periods).
- chain/exam/README.md: a third-sitting paragraph at the top; "What is here" (recall from all three sittings; the 8 Dec prompts); the 5–8 Dec paragraph (28 agents for both sets, not 26: 14 keys, one answerer and one grader each); two rows in "Sitting it again"; "Scores on 8 December 2026" (per-discipline table, All row, main-cause table with 8 Dec columns); "What the third sitting showed"; a "What came on 8 Dec" line under the expectations.
- chain/exam/grading/recall.json: R53–R105 (53 cases, one per "line exists but was not found" point), queries in the graders' words, every expected ID checked to stand. B4.9 and B4.12 (rejected builds, which do not stand) are replaced in their case by C4.2, which holds the same do-not-build decision; the 'about' text says so.

## Recall

`python3 kit/f7.py chain recall`: 97 of 105 reached in the first 10 (92 %); 53 of 105 with the search until 5 Dec. Of the new cases, 50 of 53 are reached; missed: R63 (prewarm share CPU time 1 Dec, D5.11), R87 (heat test floor run pass both, D5.30/D5.193), R88 (expected power watts targets play, L5.36). They stay. Required cases missed: 0.

## Checks

- `chain check`: 1 problem, not from this record: chain/README.md is 14,797 bytes against its 14,784 budget (changed in 77b62f4, the score sentences).
- `kit/tests` (F7_LOG_DIR=/tmp/f7-logs): 379 tests, 3 failures, none from this record: test_chain (the same chain/README.md budget), test_prep (chain-inbox/PLAN.md is stale against that README: run `chain plan --write` after trimming it), test_chainindex (chain-inbox/2026-12-08-exam has no CHAIN-INDEX.md yet: run `chain index --write`). The recall benchmark test (test_search) passes at 92 %.

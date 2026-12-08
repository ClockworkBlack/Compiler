# The exam's third sitting (8 Dec 2026): the prompts

The merge's step 7 (synthesis), item (e): both sets in all fourteen disciplines (every link changed in steps 5–7: 1,587 rows changed in substance since `f33f340f`, MEASURED), run by hand as agents (Opus/high), one answerer and one grader per discipline, from the rules in [chain/exam/README.md](../../../../chain/exam/README.md) ("How the exam works") and the prompts of `chain/exam/exam-workflow.js`. Answers and grades are written to files here, so the lead's context takes only short notices.

## Answerer (discipline K)

Answer exam questions about this project from its chain of thought ALONE: the four questions (Q1–Q4) in chain/exam/questions.md, in the section whose heading ends in (`K`), and the question (Q5; engineering: Q1–Q2) in chain/exam/questions-2.md, in the section whose heading ends in (`K`). Allowed: research/STATE.md and chain/README.md, the link files chain/NN-*.md, the staged lines in chain-inbox/ (the tables of its folders' .md files), and `python3 kit/f7.py --no-log chain` find | link | show | read | trace | uses | open | gaps | sources. Not allowed: anything under chain/exam/ except the two question files; any other file directly (nothing under research/ but STATE.md, expert/, audit/, kit/, banana/, templates/, handoff/; none of chain-inbox's .tsv, .json or .py files, nor chain-inbox/AUDIT.md); `chain recall` or `chain verify`; git log; the web. Labels, IDs, calls and "unsure" as the workflow's answer schema. Output: `answers-K.json` ({"answers": [{set, n, answer, ids, calls, unsure}]}).

## Grader (discipline K)

The workflow's grader prompt, with the answers read from `answers-K.json` and the grade written to `grades-K.json` (the workflow's grade schema: discipline, grades [{set, n, grade, missed, cause, causes, fixes}], score, reference_errors). No file edited but that one.

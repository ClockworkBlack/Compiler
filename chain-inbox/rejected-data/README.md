# Rejected data: staged lines that did not pass

Every staged line in `chain-inbox/` that did not pass is collected here for a second look, so a good fact is not
lost to a wrong verdict and a wrong verdict shows us what to fix. Written by `kit/f7kit/rejected.py` after every
judge run (and by `python3 kit/judge/run.py lines`); do not edit the pages by hand.

**Now:** 100 lines failed, 30 need a person, 0 left the inbox without a pass.

- [failed.md](failed.md): at least one of the judge's four questions failed, or the inbox audit found a problem.
- [unsure.md](unsure.md): the judge could not tell on at least one question and failed none.
- [lines.json](lines.json): the same as data, one entry per line.

## How to review a line

Each entry gives the line, its label and source, where it is staged, and each question that did not pass with
the judge's reason. Open the source and decide which is wrong:

1. **The line is wrong** (wrong figure, wrong label, two facts in one, says what the source does not): fix it in
   its staged file. The next judge run grades it again; once it passes it drops out of here.
2. **The judge is wrong** (the source does say it): note the line ID and the reason, and add the case to the
   golden set (`kit/judge/golden/build_golden.py`) with the right answer, so the rule is fixed and tested. Leave
   the line as it is; it is folded in by hand after a person checks it at the source.
3. **The fact is not needed:** delete it from its staged file. It stays here under "left the inbox" with the date,
   so nothing goes missing unseen; delete its entry from `lines.json` once you have decided.

A "cannot tell" is not a fail: most often the excerpt the judge was given does not show the label's origin. Read
the source before deciding.

## What is not here yet

- Facts the stager left out of a section, each with its reason (from its prompt s4 on):
  [judge/log/left-out/](../judge/log/left-out/README.md).
- Lines the judge has not graded yet (no answer, or the run stopped first): `chain-inbox/judge/REPORT.md`.

# Results: the hand-over's checks and the plan's steps, done without folding anything in

Written on 4–5 December 2026 by the session on branch `ccr-8daea183-5ma1pb`. It answers [HANDOFF.md](HANDOFF.md) ("check each", "What is still open") and carries out the steps of [`chain-inbox/PLAN.md`](../../chain-inbox/PLAN.md) and [the plan and workflow](../2026-12-04-judge/PROMPT.md) that come before folding in. **No staged line was moved into `chain/` or `research/STATE.md`:** the chain still holds its 1,915 lines, and this session wrote no fact into either. What did change there came with the judge's branch on 5 December: the label [F7-other] on 36 chain lines and one ground-rule line of `research/STATE.md` (below, "The device labels").

## The result first

- **Everything the queue listed is read and staged.** The 913 sections left after the first batch (870 of them "needs a label") are staged by hand in [`chain-inbox/2026-12-04-queue-labels/`](../../chain-inbox/2026-12-04-queue-labels/README.md): 1,345 data lines, 147 logic lines, 83 open items. The queue now lists no section as ready or as needing a label; 4,693 staged lines wait for the fold-in, none failing the audit.
- **Two readings of the phone's own logs change what the chain says**, both counted again in the stored logs: in a light scene the frame rate followed the CPU cap, not the GPU cap or the thermal status (TAD29, TAL1, against D5.30's CPU mark and C5.13); and at the 20 fps cap the village view ran Ocarina at about 0.6 of normal speed, cooled or not (TDD6, TDL1, against C7.1's "20 outdoors"). The batch's README lists the rest under "What changes".
- **The checks hold, with four repairs.** A full link page could not open its second page; the plan did not show the chain lines the phone's runs overturn; the audit missed personal details outside tables; and the queue offered the inbox's own files for staging again. All four are repaired and tested (below).
- **The chain is ready to take pages.** Sixteen links have an empty page 2, opened by the new `f7 chain page N --write`. To undo, revert commit `c6ae99d`.
- **The plan counts what really waits.** Rejected claims and second stagings of a fact are left out, every Gemini data line names its link, and logic lines and open items take the link of the lines they follow from or name. Lines without a link fell from 549 to 49.
- **The device labels follow the rule of 5 December.** [F7] is the owner's phone only; another person's Fold 7 is [F7-other], saying whose; [8E] is another 8 Elite device that is not a Fold 7. The rule was given in the judge's session and came here with its branch. Every staged data line with an [F7] label was read again (321): 263 are the owner's phone, and 70 rows of the two hand batches were relabelled (below).
- **The judge's branch is merged in** (`5e816aa`, again at `e4d3bfb`, and at `0e64828` with the label rule, all on 5 December): its gate passed on 4 December, and its stager is built. Its backlog figure was counted before it held this branch's staging; with both merged there is nothing left for the stager to stage (below, "What is still open").
- **Still open:** 1,390 data lines read only in their report, 244 corrections of reports found but not applied, the pool's sources, `research/STATE.md`, the default branch (the owner's word) and the exam. Details in the last table.

## The hand-over's checks

| Check (HANDOFF.md, "check each") | What was found | What was done |
|---|---|---|
| The session branches of 4 Dec are merged | Two were not: the judge branch had moved on, and report 14's branch was unmerged | Both merged (`7918d62`, `ba4824f`); the judge branch three more times on 5 Dec, at `5e816aa`, `e4d3bfb` (prompt j6, 157 golden lines, usage alerts, judge trials; the gate passed on prompt j5) and `0e64828` (the three device labels, prompt j7, script checks c5, 168 golden lines), keeping this branch's one judge run in the logs. Report 14's 24 staged lines used the first Gemini folder's IDs (GD, GL, GO); they are GMD1–14, GML1–8 and GMO1–2 now |
| One audit over every staged folder, 0 fail | Holds. But the audit read only table rows: seven verification notes in the Gemini folders named a session's scratch folder (13 paths) outside any table, and passed | `chain prep` and `chain audit` now scan every text file under `chain-inbox/`; the seven notes are cleaned; a test covers it (`185b808`). Not covered, for the owner: the same generic container path stands in `chain/exam/grading/` (75 lines) and `banana/research/` |
| The audit's private-detail checks | Hold; two more cases added: a web address that holds `/home/` no longer fires, a tz database name (`America/Chicago`) now does | In `185b808` |
| A table whose first column is not `ID` is read as references | Holds | — |
| The two slice rows with a pipe inside backticks | Hold: every slice is in form | — |
| Continuation pages for links | The mechanism worked only on paper: thirteen of the nineteen first pages had under 100 bytes left, and the `## Pages` table a first page needs is about 90 bytes, so the first fold-in into any of them would have failed `chain check` | The Pages table has its own 2 KB budget and is not counted against the page's 56 KB; `f7 chain page [LINK]` lists pages and room, `--write` opens the next page (`46f58a3`). Page 2 is open, empty, for links 1, 3, 4, 5, 7, 8 and 10–19 (`c6ae99d`) |
| `f7 chain plan` shows the contested lines | It did not: the lines the phone's runs overturn (C5.4, C5.12, C11.5, O9.2, D5.30 …) were in the plan's data but not on the page | PLAN.md has a second table, read from the words of each `Belongs to` cell: the chain lines some staged line contradicts, corrects, updates or answers (`845d32a`). A contradiction worded another way is not found this way; the table says so |
| The spine and "Growing The Chain" | Hold; the section now names `f7 chain page` | In `46f58a3` |
| Chain prep rewrites `STAGED.json` and `PLAN.md` | Holds: its runs on this branch committed both (`1badf87`) | — |
| `LINK_WORDS` is tested against the chain's links | Holds | — |

## The plan's steps before fold-in

| Step | Result |
|---|---|
| **The phone's runs of 3–4 Dec** (43 RD lines) | They named no link, and 41 were staged a second time as QA lines with a few differing figures. Each RD line has its link and the chain lines it adds to, contradicts or answers; every differing figure was recomputed by script from `timeline.tsv` (976 five-second rows) and both texts set to it (`9873288`) |
| **The queue** | It offered sections of `chain-inbox/` files as "ready" (58) or "needs a label" (80): that is how the phone-run lines came to stand under two IDs. A section of an inbox file is now "nothing to fold in" unless a staged line cites it (`d1227c5`) |
| **Lines without a link** (open item 5) | All 190 data lines of Gemini's two heat reports name their link and say what they do to the chain lines they touch. The plan no longer counts 123 rejected claims (X lines) as waiting, counts a fact staged twice once, gives 57 logic and conclusion lines the link of the staged lines they follow from (`f053636`), and places 149 open items by the lines they name or the slice they stand in (`c46eb5c`) |
| **Overlap check** (open item 6) | The stager's two slices restate what is staged or held elsewhere (130 SBD lines against WKD1–WKD24 and WLD1–WLD2; SAD1 restates D5.5; SAD3 is answered by QAD26), and two of their lines do not stand alone (SBD111, SBD75). The inbox page says so: fold in from the hand slices. The hand slice (HAD) and the queue's XC lines share no source and no figure |
| **The pool's 30 PD lines** (open item 4) | [`chain-inbox/pool/DATES.md`](../../chain-inbox/pool/DATES.md): each line's own date from the pool's data, what the chain already has, and what it would change. None overturns a chain line; five add to one (PD11 to D12.60, PD12–PD14 to D4.34, PD30 to D13.10). **No source was opened again:** project pages outside this repository answered HTTP 403 from this session (`dcd6ab7`) |
| **The sections that needed a label** (plan Part 2) | All staged by hand, in 49 packages, in [`chain-inbox/2026-12-04-queue-labels/`](../../chain-inbox/2026-12-04-queue-labels/README.md): 913 sections in 123 slices; 405 data lines read again at their origin, 307 in this repository, 633 only in their report. After each wave the new lines were compared with every staged line (38 stand back, 68 carry an overlap note), and 23 lines were read again at their origin by the session itself: all held. Done outside the stager's claim protocol; the judge session has been told |
| **Citations of repeated sub-headings** | Five notes repeat "Takeaway", "Cited Findings" and "Gaps" under every chapter, so a citation by those words opened the first chapter's. 106 rows and 109 data lines in 21 slices now cite the chapter and name the sub-heading after it (`3c907db`). A stager must do the same |
| **The device labels** (the rule of 5 Dec) | The rule reached this branch with the judge's branch (`0e64828`): that session relabelled 36 chain lines in ten links and 309 places in the reports, and changed one ground-rule line of `research/STATE.md`. Two edits were needed to merge: MD6 keeps this branch's figures with the judge side's label, and D13.30's new label was shortened ("an SM-F966U's dump") because both sides' edits together put link 13's page one byte over its budget. Then every staged data line with an [F7] label was read (321 in nine folders): 263 are the owner's phone. 70 rows of the two hand batches changed: 58 from [F7] to [F7-other]; 11 where another person's Fold 7 stood under an [8E] or [other] label alone; and NND3, split, which also said this phone's GLES string was V@0800.39 when it is not recorded (D19.4). Rows that speak of another Fold 7 in words the search did not use are not found this way: the judge's label verdict is the net for those. GD13 keeps [report] for an SM-F966B owner's issue: its [F7] is this phone's kernel line |
| **The kit and the new label** | `chain inbox --write` stopped on the first [F7-other] line and the audit ranked such a line as its weakest: neither firmness order knew the label. Both do now ([F7-other] above [8E], below [doc] and [F7]), with a test. **The judge's branch needs this fix before its stager writes an [F7-other] line** |
| **Folding in** (plan Part 3) | Not done, by the owner's instruction |

## New and changed tools

- `python3 kit/f7.py chain page [LINK] [--write]`: a link's pages, their room and IDs; `--write` opens the next page.
- `chain plan`: the contests table; rejected claims and second stagings not counted; inherited links for logic lines and for open items.
- `chain prep` / `chain audit`: the whole-file scan for personal details.
- `chain queue`: inbox files are not offered for staging.
- `chain inbox`: lists every batch folder (`2026-12-04-queue`, `2026-12-04-queue-labels`), and `STAGED.json` covers both.

## What is still open

| Open item (HANDOFF.md) | State |
|---|---|
| 1. The judge's gate | Passed on 4 Dec on the judge's branch (run 47441489890: label 99 %, one fact 98 %, faithful 100 %, chain 94 %), merged here at `5e816aa`. **Its run of 5 Dec failed the gate** (run 47471217136: label 91 %, chain 84 % agreement on the test split). Its report still counts 233 staged lines graded: 103 pass on all four questions and 100 have a fail. 3,745 of the 4,003 staged data lines have no verdict yet; none of the 70 relabelled rows had one |
| 2. The stager | Built, on the judge's branch. Its backlog (2,387 sections) was counted on a branch without this one's staging; here the queue has nothing left for it. **It must not run from a branch that lacks `chain-inbox/2026-12-04-queue/` and `2026-12-04-queue-labels/`**, or it pays to stage what is staged |
| 3. Lines read only in their report | 757 in the first batch and 633 in the new one: owed by the judge's "faithful" verdict and the folding session. Outside pages could not be opened from this session |
| 3b. Corrections of reports | 82 slices of the new batch list 244 places where a report says what its source contradicts. None is applied: each needs its source read again, then a row in `research/STALE-FIXED.md` |
| 4. The pool's sources | Dated from the pool's own data; opening each source is still owed |
| 5. Lines without a link | 49 remain: pool lines, references, and lines that say why they have none |
| 6. Overlap | Done for every staged folder, the new batch included |
| 7. `research/STATE.md` | No fact written by this session; one ground-rule line came with the judge's branch (the [F7-other] rule). Besides what the hand-over lists, its kit test count (239) is stale: the suite has 286 tests on this branch |
| 8. The default branch | `claude/fold7-research` is behind this branch; adding it needs the owner's word. **Once the judge's workflow is on the default branch its schedule starts**: four runs a day, up to 30 AI credits each, over about 4,000 data lines |
| 9. The exam | Not sat: after the first large fold-in |

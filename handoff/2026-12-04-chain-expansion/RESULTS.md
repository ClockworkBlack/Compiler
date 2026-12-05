# Results: the hand-over's checks and the plan's steps, done without folding anything in

Written on 4–5 December 2026 by the session on branch `ccr-8daea183-5ma1pb`. It answers [HANDOFF.md](HANDOFF.md) ("check each", "What is still open") and carries out the steps of [`chain-inbox/PLAN.md`](../../chain-inbox/PLAN.md) and [the plan and workflow](../2026-12-04-judge/PROMPT.md) that come before folding in. **No staged line was moved into `chain/` or `research/STATE.md`:** the chain still holds its 1,915 lines, and `research/STATE.md` is untouched.

## The result first

- **The checks hold, with four repairs.** Three things the hand-over expected were not so, and one gap was found on the way: a full link page could not open its second page; the plan did not show the chain lines the phone's runs overturn; the audit missed personal details outside tables; and the queue offered the inbox's own files for staging again. All four are repaired and tested (below).
- **The chain is ready to take pages.** Sixteen links have an empty page 2, opened by the new `f7 chain page N --write`. To undo, revert commit `c6ae99d`.
- **The plan now counts what really waits.** Rejected claims and second stagings of a fact are left out, every Gemini data line names its link, and logic lines take the link of the data they follow from. Open items that name no link are counted under the link of the staged lines they name, or else of their slice. Lines without a link fell from 549 to a few dozen (the plan's first paragraph has today's count), most of them pool lines and lines that say why they have none.
- **The sections that needed a label are being staged by hand** in [`chain-inbox/2026-12-04-queue-labels/`](../../chain-inbox/2026-12-04-queue-labels/), because the stager is held back by the judge's gate. Its README gives the count and what the new lines change.
- **Still open:** the judge's gate and the stager (another session's work), the 757 lines read only in their report, the pool's sources (not reachable from this session), `research/STATE.md`, the default branch (the owner's word) and the exam. Details in the last table.

## The hand-over's checks

| Check (HANDOFF.md, "check each") | What was found | What was done |
|---|---|---|
| The session branches of 4 Dec are merged | Two were not: the judge branch had moved on (prompt j4, 125 golden lines, line checks, schemas, the stager's first slice), and report 14's branch was unmerged | Both merged (`7918d62`, `ba4824f`). Report 14's 24 staged lines used the first Gemini folder's IDs (GD, GL, GO); they are GMD1–14, GML1–8 and GMO1–2 now |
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
| **Lines without a link** (open item 5) | All 190 data lines of Gemini's two heat reports name their link and say what they do to the chain lines they touch. The plan no longer counts 123 rejected claims (X lines) as waiting, counts a fact staged twice once, and gives 57 logic and conclusion lines the link of the staged lines they follow from (`f053636`) |
| **Overlap check** (open item 6) | The stager's two slices restate what is staged or held elsewhere (130 SBD lines against WKD1–WKD24 and WLD1–WLD2; SAD1 restates D5.5; SAD3 is answered by QAD26), and two of their lines do not stand alone (SBD111, SBD75). The inbox page says so: fold in from the hand slices. The hand slice (HAD) and the queue's XC lines share no source and no figure |
| **The pool's 30 PD lines** (open item 4) | [`chain-inbox/pool/DATES.md`](../../chain-inbox/pool/DATES.md): each line's own date from the pool's data, what the chain already has, and what it would change. None overturns a chain line; five add to one (PD11 to D12.60, PD12–PD14 to D4.34, PD30 to D13.10). **No source was opened again:** project pages outside this repository answered HTTP 403 from this session (`dcd6ab7`) |
| **The 870 sections that needed a label** (plan Part 2) | Staged by hand, package by package, in [`chain-inbox/2026-12-04-queue-labels/`](../../chain-inbox/2026-12-04-queue-labels/): its README has the count, the checks and "What changes". Done outside the stager's claim protocol; the judge session has been told which sections are taken |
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
| 1. The judge's gate | Not this session's work. The judge session measured again on 4 Dec (gate failed), then moved to prompt j5 and 143 golden lines on its own branch |
| 2. The stager | Held back by the gate. The label sections it would have taken are staged by hand; it must not stage them again |
| 3. The 757 lines read only in their report | Not done: owed by the judge's "faithful" verdict and the folding session, as the plan says. The new batch adds its own `report` lines (its README counts them): outside pages could not be opened from this session |
| 4. The pool's sources | Dated from the pool's own data; opening each source is still owed |
| 5. Lines without a link | Done for data lines, and the plan now places logic lines and open items by the lines they name; what remains are pool lines, references and the lines that say why they have none |
| 6. Overlap | Done for what was staged by 4 Dec; inside the new batch each wave was compared with every staged line |
| 7. `research/STATE.md` | Untouched. Besides what the hand-over lists, its kit test count (239) is stale: the suite has 256 tests on this branch |
| 8. The default branch | `claude/fold7-research` is behind this branch; adding it needs the owner's word |
| 9. The exam | Not sat: after the first large fold-in |

# Review F: the knowledge base and how it is searched (the chain, the indexes, the inbox, the exam)

Written by the grading session itself, not a sub-reviewer. Everything below was measured with the repository's own tools on 4 Dec 2026 (`f7 chain check | depth | weak | find | trace | uses | queue | index`), plus small scripts over the files. Scores use the scale in [00-brief.md](00-brief.md).

## Scores

| Area | Score | In one line |
|---|---|---|
| Knowledge-base engineering | **66** | A provenance graph better than most professional teams keep, filled to its byte limits, a fifth of the research folded in, and the newest data not in the page every session loads |
| Retrieval (the chain, its tools, what is loaded, how it is tested) | **62** | Graph queries (`trace`, `uses`, `weak`, `open --impact`) are excellent; finding a line by words is the weak link, and the exam shows it |

Sub-scores, knowledge base: provenance and traceability 90; epistemic hygiene 82; structure and schema 52; coverage 45; freshness and consistency 48; room to grow 38; readability for the owner 45.
Sub-scores, retrieval: graph queries 85; word search 40; what each session loads 65; evaluation 58.

## What was measured

- **Size and pace.** 259 commits from 30 Nov to 4 Dec; about 1.83 million words of Markdown in 906 files. Every commit is by an AI session or a bot.
- **The chain.** 19 links: 830 data, 373 logic, 176 conclusion, 148 setting, 115 build, 105 open-item and 168 map lines. `chain check` passes; 204 kit tests pass (STATE.md still says 183).
- **Where the data come from.** 154 data lines [F7] (19 %), 87 [8E], 60 [other], 550 [doc] (66 %), 22 [vendor], 65 [report], 136 [inferred], 25 [lead]. `chain weak` lists 128 standing conclusions, settings and builds with nothing measured on a Fold 7 under them.
- **Coverage.** The chain cites 767 of the 3,426 research sections that `chain queue` knows (22 %). 2,659 are uncited: 1,542 marked ready, 897 needing a label. The expert notes alone hold 1,065 ready sections, almost none cited.
- **Byte limits.** Each link may hold 56 KiB (`chain.py`, `LINK_BUDGET`). Eight links are within 13 bytes of it and link 18 is exactly at it. STATE.md is 32,715 of its 32,768 bytes.
- **What every session loads.** CLAUDE.md, STATE.md and chain/README.md: 51.9 KB, about 13,000 tokens.
- **Freshness.** The first run started near a cool mark (run A), the cooler run (run E) and the phone's full heat table (3–4 Dec) are staged in `chain-inbox/`, not in STATE.md or the chain. STATE.md still says "No cool-start result yet" for Ocarina and lists run A as open item 2. C5.13's own conclusion text still reads "policy, not heat" (its status cell hedges).
- **Copies of one fact.** The value "1,996 / 1,958" appears in 33 files. `chain uses C5.13` finds the 12 that cite the line by ID; the other 21 restate the number without the ID.
- **Word search.** `chain find` keeps lines that contain every word as written: no ranking, no word stems, no synonyms. Examples:
  - "flickering": 0 lines; "flicker cause": 3.
  - "vapor chamber" (US spelling): 0; "vapour chamber": 1.
  - "wave64": 0; the chain writes "64-wide" (11).
  - "dew point": 0 (it is only in the inbox).
  - Broad words return 33 to 68 lines unranked; the first line for "which dxvk" is a replaced line (D1.13). `--standing` leaves replaced lines out but is not the default.
- **Trace sizes.** `trace C8.4` prints 38 KB, `trace C12.3` 29 KB, `trace C5.13` 9.5 KB: large for a context window.
- **The exam (3 Dec).** 52 questions: 16 correct (31 %, 95 % interval 20–44 %), 35 partly, none wrong. Of the 39 questions with a miss, 23 were "the chain lacks the line" (coverage) and 7 "the line exists but was not found" (word search). The fixes were written for those questions; no fresh set has been sat.
- **The form of a line.** Data lines hold several facts each, with their history inline ("Partly replaced by … Was: …"). D5.3, D5.8 and D5.9 each hold three to eight figures, devices and conditions.
- **Readability.** STATE.md holds 134 chain IDs and 248 parentheses in 5,332 words; the open items of link 9 run to 150–300 words a cell.

## Strengths

1. **A provenance graph that most professional research teams do not keep.** IDs never renumbered; a label on every data line; From cells on every inference; `trace` (down to the data), `uses` (everything that rests on a line, and the pages that restate it), `weak`, `gaps`, `depth`, `open --impact`. A conclusion can be followed to its evidence in one command.
2. **Honest epistemics.**
   - Every open item says what is expected before the data come in, and link 9 keeps a record of predictions, regraded by the audit.
   - A hot start voids a run.
   - Overturned lines stay, marked, beside STALE-FIXED.md and the corrections log.
3. **The project tests its own memory.** A closed-book exam graded at the sources, and a line-by-line audit of 829 data lines.
4. **Currency.** A daily source pool over 281 projects and 1,361 cited pages, with link-rot detection (it found five deleted repositories on 4 Dec) that respects robots.txt. The expert notes are pinned to upstream commits, with an anchor checker.
5. **Privacy discipline.** Rules for scrubbing, and an automatic check for clock times, serials, e-mail addresses and home paths on staged lines.

## Gaps

| # | Gap | Severity | What a top knowledge engineer would do |
|---|---|---|---|
| F1 | **The newest data are not in the memory every session loads.** Run A, run E and the heat table sit in the inbox, and the merge rule ("STATE.md kept; its facts go to the chain inbox") made that the normal path. A session that reasons from STATE.md and the chain today plans run A, which is done, and keeps C5.13, C11.6 and the 3–4 W heat budget, which the phone's own logs overturn (see the README). | critical | Fold the phone's own runs within a day, before any desk research; have the inbox audit flag any staged [F7] line that contradicts a standing line, and put a one-line warning in STATE.md until it is folded |
| F2 | **The byte limits are full.** Eight links within 13 bytes of 56 KiB, STATE.md 53 bytes from 32 KiB. Writing is compressed to fit bytes, not meaning; run A's data have nowhere to go (audit of 3 Dec, finding 1, still open). | high | Split links by topic (5a heat model, 5b runs), or keep the limit on what is loaded (STATE, README) and lift it on links, which are read on demand |
| F3 | **No structured store for measurements.** Numbers, units and conditions (thermal status, headroom, build, driver, settings, cap, scene, room, posture) live inside prose cells. Nothing can answer "every Ocarina fps reading at status 0 and a 30 cap" without reading. `timeline.tsv` in the inbox is the first step the right way. | high | One tidy table of observations (one row per reading; columns for each condition, the value, its unit, its uncertainty and its source line), with chain lines generated from or checked against it |
| F4 | **Word search is the weak link** (7 of 39 exam misses). | high | BM25 or embedding search over standing lines by default, a small synonym table (US/UK spelling, wave64/64-wide, throttle/cap/limit, fps/frame rate), ranking by kind and date, and a recall test: for each exam question, is the needed line in the top 10? |
| F5 | **Copies drift.** One figure lives in up to 33 files; `uses` follows IDs only. The STATE/chain disagreement on the hand-over APK (README, error 1) is this failure. | medium-high | Fewer copies: STATE.md cites IDs and states the decision; reports link to the chain; a check that flags a number in a top page that no longer matches its cited line |
| F6 | **The chain holds a fifth of the research.** The rule "reason from the chain" therefore reasons from 22 % of what was compiled; the expert notes (the deepest material) are outside it. | high | Either fold the decision-relevant sections first (ranked by how many open items they would move), or state plainly that the chain is the decision layer and route mechanism questions to the expert notes through `chain find` |
| F7 | **Labels mix where a fact came from with how sure it is.** No line carries an uncertainty, a sample size, the date it was last checked at its source, or a valid-until date. | medium | Add three fields: n (readings behind it), uncertainty (range or "point"), checked (date). The audit's 48 "drift" lines would then be visible as a class |
| F8 | **The checks check text against text.** The 3 Dec audit's "accurate" means a line matches its cited report or log (829 lines); only six facts were checked live on the web. The reports were written by AI sessions from web and code reads, so a faithful line can carry a report's error. The same model family writes, audits, examines and (in the planned judge) grades: errors are correlated. No human expert or upstream maintainer has read any claim. | high | A different model family for the judge; a human or maintainer read of the twenty claims that carry the most decisions; checks that run code (the kit against synthetic logs, the patches against what they control), not only text |
| F9 | **The planned judge's gate cannot tell a good judge from a poor one.** It passes at 90 % agreement on a 12-item held-out split ([handoff](../../handoff/2026-12-04-judge/PROMPT.md)). 11 of 12 has a 95 % interval of 65–99 %; 12 of 12, 76–100 %. Its 36 bad items each carry one deliberate fault, easier than natural errors. It would also give a model fed by crawled web text a path to commit to the repository (review 05). | high | A few hundred golden items, natural errors drawn from the audit's 48 drift lines, per-verdict confusion matrices with intervals; output to a pull request or an artifact, never a direct push |
| F10 | **The exam measures too little, once.** n = 52, one sitting, fixes written for its questions, no fresh set, no engineering questions, no recall metric for search. Several grading keys are now wrong against the 4 Dec runs (reviews 01 and 03). | medium | Mark the overturned keys; a fresh examiner's set; report recall@10 for `find` beside the grades |
| F11 | **Hard to read for the owner, who reads on the phone.** STATE.md is dense with IDs and asides; "plain words, the result first" holds for sentences but not for pages. | medium | Generate a one-screen "next on the phone" page from the open items (`chain open --needs phone`), in plain words, with no IDs |
| F12 | **Upkeep is overtaking measurement.** About 60 of 259 commits maintain the knowledge base (chain, indexes, queue, inbox, audit, exam); the judge and stager will add more machinery. Six phone sessions are logged in five days. | medium | Spend the next sessions on the phone's data and its folding, not on new machinery |
| F13 | **No time model.** Dates live in prose; a "valid until" (a prerelease tag that moves, a firmware not yet installed, Wine's freeze) is not a field. The audit's calendar of future-dated claims is a good manual stand-in. | low-medium | A `valid_until` or `recheck` date on lines that depend on a moving upstream; `chain check` warns when one passes |
| F14 | **SKIN is a virtual sensor, and the knowledge base never says so.** In the 4 Dec dump SKIN reads 42.0 °C against the chip's 43.0 now, and it moves about 4 °C in 10 s: a surface cannot. So "headroom 0.70 at the start" measures recent load more than the heat stored in the body (the battery rule partly makes up for it). Listed here because it is the kind of fact a structured sensor table would have surfaced. | medium | A data line, and a start check that also asks for time since the last load |

## Since then (5 December 2026)

What the session of 5 Dec did about three of these findings; the rest stand. The detail is in the [README](README.md#since-then-5-december-2026).

- **F4, word search: done.** `chain find` matches word forms, US and UK spelling, parts (wave64 finds "64-wide") and a synonym table, ranks the best first, lists standing lines before replaced ones and staged lines apart ([kit/f7kit/search.py](../../kit/f7kit/search.py)). `chain recall` scores it on the cases in [chain/exam/grading/recall.json](../../chain/exam/grading/recall.json), against the search as it was until 5 Dec.
- **F8, text against text: in part.** `chain verify` ([kit/f7kit/verify.py](../../kit/f7kit/verify.py)) recomputes 23 claims from the evidence itself (the run logs and thermal dumps, the probe's result, the kit's code run on made-up inputs, the patch folders, the build refs) and names the lines the evidence shows wrong as written. A second model family and a human or maintainer read are still open.
- **F10, the exam: done in part.** The keys' overturned points are marked in each key's last section; a fresh set of 15 questions by new examiners, two of them on engineering; both sets sat again, with `find`'s recall reported beside the grades ([chain/exam/README.md](../../chain/exam/README.md)): the first set 23 correct, 29 partly; the fresh set none correct, 15 partly. Its fixes are staged, not folded: F2 still holds, and so does F1, which the fresh set shows at work, as many of its missed points are the 3–4 Dec runs' (run E's power and costs, the panel's rate). On 5 Dec STATE.md's lines that the graders found stale were corrected and point at the inbox (run A done, the next runs, the heat table, the CPU caps, route C, Show CD key, the hand-over ref), so a session no longer plans run A; the fold-in itself is still open.

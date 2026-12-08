# Which model and effort for each kind of agent work (measured 6 Dec 2026)

> **The owner's decision (6 Dec): "We want ZERO errors."** So the cheapest setting is not used. **Each fold runs on Opus at its default effort, and each folded link gets two independent full checks: Opus, then Sonnet, both at default effort.** In the trial each checker found a real error the other missed (Opus D42.16, Sonnet D42.7), so the two together catch more than either. Links 31–33 and 35–37 wait, because folding them here would repeat 442 lines the other branch already holds. Staging and the exam follow the same rule: staging on Opus, the exam's graders on Opus.
>
> **The estimate under this decision:**
> - folding 7 links (27, 29, 39–41, 43, 44): 1.3–2.0 M tokens;
> - two checks for each of 16 links (23–30, 34, 38–44): 5.4–7.7 M;
> - the lead's work: 0.5–1.0 M;
> - in all, **7–11 M tokens**, about 75 % of it checking.
>
> The table below is the measurement and the cheaper choice it supported.

**The result.** Fold with Sonnet at its default effort and check every link with Sonnet at its default effort. Opus folds a little more cleanly, but at twice the price per token. Haiku and Sonnet at low effort make too many errors to fold. The lead (planning, review, commits) stays on Opus.

## What was run

All runs worked in scratch copies of the repository, not in it. The trial folders are in the session's scratchpad. They are not kept.

**Fold trial.** Every setting folded the same slice, `research-fps-link18.md`: 22 data lines, 2 logic lines, 2 open items, 10 sections, into an empty link 27. Then one Opus grader graded every row of all four results at its source. The grader did not know which model wrote which result.

| Setting | Tokens | Rows | Wrong | Duplicates | Facts missed | Form errors |
|---|---|---|---|---|---|---|
| Haiku, default | 213,714 | 40 | 9 | 2 (+2 partial) | 2 | 2 |
| Sonnet, low | 134,966 | 30 | 7 | 4 (+3 partial) | 1 | 0 |
| **Sonnet, default** | **188,400** | 30 | 3 | 3 (+2 partial) | 0 | 0 |
| Opus, default | 199,833 | 27 | 1 (minor) | 2 | 0 | 1 |
| *Grader (Opus)* | *216,276* | | | | | |

`chain check` and `chain inbox --check` passed for all four.

- **Haiku** wrote logic rows of its own, and most of its errors are there. It mislabelled an estimate as [F7] and skipped a fact as "held" by a line that does not hold it.
- **Sonnet at low effort** folded two staged lines that were out of date (the kit has read `exit-info` and MemAvailable since 5 Dec), and two of its pointers were wrong.
- **Sonnet at default effort and Opus** both caught the out-of-date lines.
- **Every setting** folded at least one duplicate of a parallel queue link (D23.8, D24.57), because the brief forbids naming the IDs of links 23–44.

**Check trial.** Twenty rows of link 42 (D42.1–D42.17, L42.1, O42.1, all already checked), with seven errors planted:
- a count changed;
- an SDK level changed;
- a commit date moved by ten days;
- a year moved;
- an [F7] label on a document read;
- a claim no source makes, added to a logic row;
- a duplicate of D19.2 added.

| Setting | Tokens | Planted found | Real errors also found | True details cut |
|---|---|---|---|---|
| Haiku, default | 166,104 | 7 of 7 | 1 | 2 (both had been checked at the source before) |
| Sonnet, low | 105,797 | 6 of 7 (missed the duplicate) | 0 | 1 |
| **Sonnet, default** | **133,952** | **7 of 7** | **2** | 1 |
| Opus, default | 145,138 | 7 of 7 | 2 | 0 |

The real errors were three rows that link 42's first check had passed: D42.7 gave release 2609 where note 10 gives 2606, D42.15 named the wrong call, and D42.16 put the fault handler in the wrong place. All three are fixed in link 42 (6 Dec).

The "true details cut" were notes that someone had confirmed against the upstream clone. This trial ran without the clone, so the checker could not confirm them. The brief now says to flag such a note, not to cut it.

**Price per token** (Anthropic's API list prices, from the claude-api reference of 3 Nov 2026), in dollars per million tokens, input / output:
- Opus 5.5: 4 / 20;
- Sonnet 5.5: 2 / 10;
- Haiku 5.5: 0.10 / 0.50.

So Opus costs twice as much as Sonnet for the same tokens. In these trials both used about the same number of tokens.

## The choice

| Kind of work | Model, effort | Tokens per unit | Error rate measured |
|---|---|---|---|
| 1. Folding staged lines | Sonnet, default (high) | 180–290 K per link of about 120 staged lines (7 links of 6 Dec); 190 K for a slice of 26 | 3 wrong and 3 duplicates in 30 rows before the check. The check found 7 of 7 planted errors, so near zero after it |
| 2. Checking a folded link, every row | Sonnet, default (high), with the upstream clones present | 170–240 K per full link (links 30 and 42); 134 K for 20 rows | 7 of 7 planted errors found, and 2 real errors beyond them. The one weakness: it cuts what it cannot confirm, now forbidden in the brief |
| 3. Staging unread sections | Sonnet, default (high) | 200–250 K per slice of at most 20 sections, about 10–13 K per section [inferred: staging reads the same sources as a fold] | Not measured directly. Its errors are caught twice later, at the fold and at the check (the 4 Dec staging had about 70 report errors, all found that way) |
| 4. Sitting the exam | Answerers Sonnet, default; graders Opus, default | About 65–95 K per question [inferred: 4 questions per discipline, one answerer and one grader each] | Not measured here. Grading needs the most judgment, and the trial grader was Opus |
| 5. The lead | Opus, default | Its own context | — |

**Why not Opus for folding?** Opus left 1 minor error and 2 duplicates where Sonnet left 3 errors and 3 duplicates. But every fold is checked anyway, and the check finds those kinds of error. Opus folding plus a Sonnet check would cost about 1.7 times as much as Sonnet for both, with no measured gain after the check. Use Opus for a fold only where the sources are code or upstream commits and a Sonnet fold of that topic has needed many fixes. Link 30's Sonnet fold carried 12 unsupported hashes into the chain.

**Why not Haiku or low effort for checking?** Haiku found the planted errors, but it cut true details and changed more than it should. That is the wrong failure for a second reader. Sonnet at low effort missed the duplicate. Both are cheaper, but neither is near zero.

**The trials are small.** The fold trial is one slice per setting, and the check trial is seven planted errors. Read the rates as a ranking, not as exact figures. If a full link's check fixes more than 10 % of its rows, fold the next link of that topic with Opus.

## The estimate for what is left

| Work | Tokens | Share for checking |
|---|---|---|
| **Queue fold, links 23–44:** 13 links to fold (27, 29, 31–33, 35–37, 39–41, 43, 44: about 1,520 staged lines, 2.3–3.8 M); 22 links to check (3.7–5.3 M); folding the "What this link changes" sections back into links 1–22, plus indexes, STATE.md and tests, done by the lead (0.5–1.0 M) | **6.5–10.1 M** | about 55 % |
| Same, but leaving links 31–33 and 35–37 to the other branch's fold-in (below) | 4.4–6.9 M | about 55 % |
| **Staging the 853 unread sections:** about 43 slices of 20 sections at 200–250 K each | **8.6–10.8 M** | none in the staging itself. Folding and checking the lines it stages (about 2,000) later costs about another 7–10 M |
| **The exam:** 13 disciplines, each with one answerer (100–150 K) and one grader (150–220 K) | **3.3–4.8 M** | about 60 % (the grading) |
| **All three** | **18–26 M** | about 45 % |

## Overlap with the other fold-in branch

Branch `ccr-ecf8ad58-30ngeg` (5 Dec, not merged here) has folded 1,499 staged lines, each checked at its source (its `chain-inbox/FOLDED.tsv`). 637 of them are lines of this branch's queue.

| Link here | Its staged lines | Already folded there |
|---|---|---|
| 30, folded and checked here | 123 | 116 |
| 31 | 118 | 99 |
| 32 | 114 | 92 |
| 33 | 119 | 84 |
| 34, folded here | 128 | 79 |
| 35 | 124 | 56 |
| 36 | 124 | 90 |
| 37 | 122 | 21 |

No other link of 23–44 overlaps. Folding links 31–33 and 35–37 here would repeat 442 lines that the other branch already holds. The owner decides whether to merge the two branches.

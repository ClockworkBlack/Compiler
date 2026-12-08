# Step 7: the second full check (Sonnet), its fixes and the second look

Step 7 of the step 6 task (the merge plan's step 6, its second check): every chain line added or changed since the audit of 3 Dec, read again by Sonnet/medium checkers, then fixed by Opus/high fixers and read again by Opus/high verifiers. Done 7–8 Dec 2026 (resumes 18–23). Every figure is MEASURED from the files named, unless it says ESTIMATED.

## The check

- **Lines:** 4,924 new or changed since `ffb36b84` ([lines-since-audit-S.json](lines-since-audit-S.json)), in 142 batches: S1-01..23 (the C, S, B and L lines) and S2-01..119 (the D, O and M lines), two planted errors each ([BRIEF-S.md](BRIEF-S.md), [tools/build_batches_s.py](tools/build_batches_s.py)).
- **Checkers:** 142 Sonnet/medium agents (`out-S1-*`, `out-S2-*`). Plants caught: 30 of 30 in S1-01..15, then 42 of 48 in S1-16..23 and S2-01..16, then 180 of 206 in S2-17..119. The keys: [plants-S1.json](plants-S1.json), [plants-S2-01-16.json](plants-S2-01-16.json), [plants-S2-17-119.json](plants-S2-17-119.json).
- **Flagged:** 384 real lines ([flagged-S.tsv](flagged-S.tsv): 247 partly, 102 unsure, 19 unreadable, 13 wrong, 3 stale).

## The fixes, groups K01–K20

- 20 Opus/high fixers, one a group of 19–20 lines in link order ([FIX-BRIEF-K.md](FIX-BRIEF-K.md); `fixout-K01..20/`): 241 edit, 121 none, 27 hold, every dry run clean.
- 10 Opus/high verifiers, two groups each ([VERIFY-BRIEF-K.md](VERIFY-BRIEF-K.md); `verify-W01..10/`): of the edits, 258 accept, 28 amend, 1 reject (merged by [tools/merge_verdicts.py](tools/merge_verdicts.py) into [W7-K-verified.jsonl](W7-K-verified.jsonl)), plus `add` rows that settle holds and nones and rows for outside changes.

## The lead's write

Written 8 Dec by the lead (resume 23), [W7-lead.jsonl](W7-lead.jsonl) with the verified edits:
- **286 verified edits** from K01–K20, six of them with a stray table pipe taken off their `old` text.
- **The verifiers' `add` rows** by hand: D6.65, D6.66, D6.85, D6.86 (Banana Native's game note and `env_switches.tsv` at `df65868a`, kept in `refs/builds/banana-f7-review`), D10.302 (one Qualcomm sender, not engineers), D16.57 (`git log f674209..41de9fd`), D18.91 (build 5's CI run 47438234682 passes the host tests).
- **Two new lines** (staged in [chain-inbox/2026-12-08-step7](../../../chain-inbox/2026-12-08-step7/research-step7.md), then folded): D19.389 (Dolphin 2609b's own commits: no `0436c9f6`, no JIT commit, the restored-FIFO-pointer check; answers O19.16 and O19.18, partly replaces D19.362; L19.40 and L19.60 rest on it) and D20.94 (run A's seven 30-cap porch windows at cpu6–7 caps of 2,841–3,072 MHz ran a CPU chain of 85.6–94.2 ms where the throttled fit gives 58.4–62.2; refines L20.20 and C20.7).
- **Stray digits** a wave-4 fold left in nine lines (D11.278 and D12.498 by K10; D12.476, D12.477, D12.482, D12.493, D12.497, D12.503, D12.507, D12.508 by the lead): each the number of a "Refined by" mark cut out of a cell. `chain check` now names such digits (`STRAY_DIGITS` in `kit/f7kit/chain.py`, with a test), so a fold that leaves them is refused.
- **D5.255:** its swap figures (3,106 to 9,092 MiB) are run A2's first and last readings; the log's lowest is 3,072 MiB and its peak 9,498 (read by the lead).
- **D17.103 and D17.104:** D17.103's sentence on #2313's LSFG figures moved to D17.104, which now names D17.61 as the line it refines; D17.26 and D17.61 name one line each.
- **Page room:** three full pages took the edits by shorter wording of four new cells and by merging repeated "Refined by X. Refined by Y." marks into one list on link 12's page 2 (same IDs, same meaning).
- **Outside the chain** (verify-W03, W06, W10 `outside.tsv`): FOLDED.tsv KPD6, step 5's TRANCHE-2.md and the objects slice (research/objects/01 section 1.3 was right: issue #183's driver was the phone's own 512.800.64), expert/01 (`PROP_NAME_MAX` is 128 at API level 26 or more), expert/mesa/07 (`85ac866f5e`, not the reverted `97391328a38`), expert/fex/11 section 3.9 (Oryon-1 since `5f0427c25`), STALE-FIXED.md line 247 and gap-error-bars.md (eleven passing sessions, not ten); 6 STALE-FIXED rows and 3 expert CHANGELOG rows.

## Groups K21–K23

The second look ([BRIEF-S3.md](BRIEF-S3.md)): 26 Opus/high checkers read again the 796 rows the first check had passed in the 26 batches where it missed a plant: 747 ok, 45 partly, 4 wrong, all citation-level ([flagged-S3.tsv](flagged-S3.tsv), 49 lines).
- 3 Opus/high fixers (`fixout-K21..23/`): 49 edit, 0 none, 0 hold; 64 edits (K21 also corrected D12.477, which repeats D12.112's staging sentence).
- 1 Opus/high verifier (`verify-W11/`): 60 accept, 4 amend (D11.271: 19 header imports, not 15; D13.285's marks; D15.15's citation), 0 reject, 1 add (O11.2 marks L11.6 replaced and C11.5 partly replaced).
- Written 8 Dec ([W7-K21-23-verified.jsonl](W7-K21-23-verified.jsonl)): 62 edits in place; the corrections of D12.286 (no other *Turnip* code reads the property; Freedreno's GL driver does) and D12.292 (the KGSL failure of computerator and fdperf is inferred) as the new line D12.510 on link 12's last page, as link 12's page 3 has no room ([W7-lead-2.jsonl](W7-lead-2.jsonl)); O11.2's marks ([W7-lead-3.jsonl](W7-lead-3.jsonl)); outside: expert/fex/12 section 3.4 (each core keeps its own MIDR) and research/gamenative/04 (the Quick Menu's Immersive tab), with 2 STALE-FIXED rows and 1 CHANGELOG row.
- **Score:** every one of the 49 flagged lines needed a correction, so in the rows the first (Sonnet) check passed, about 6.2 % held an error it missed (49 of 796; 95 % interval 4.7–8.0 %, Wilson), all at the level of a citation or a wording, none a wrong conclusion. ESTIMATED for all 142 batches: the batches with a missed plant may be the weaker ones, so this is an upper estimate for the rest.

## Checks

After the write: `chain check` holds (4,244 data lines); `chain verify --refs` 23 of 23 after STATE.fixes.md's test count (379, 59 on the chain); the 379 tests pass; every CHAIN-INDEX.md, STAGED.json and PLAN.md regenerated.

## Token allocation

Rows 6–13 of [TOKEN-ALLOCATION.md](../tbr-step6/TOKEN-ALLOCATION.md).

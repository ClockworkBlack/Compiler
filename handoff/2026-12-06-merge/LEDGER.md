# Ledger: the merge of 6 Dec, step by step

| Step | State | Tokens | Artifacts |
|---|---|---|---|
| 2: merge E and the default branch | done | not measured | commits 32400c2, 43d23e4 |
| 2: rename the reads folder's staged IDs E to FR | done | not measured | a2ad929; `chain-inbox/RENUMBERED.tsv` |
| 2: L42.8 replaced by D26.19 | done | not measured | 2f0df72 |
| 2b: the kit's lines, checker D2 (probe and docs, links 15-18, 30; 75 rows) | done: 2 pointer, 5 stale | MEASURED 247,299 (completion notice) | scratch `kitlines/out-D2-probe-docs.json` |
| 2b: the kit's lines, checker C (bench and doctor; 39 rows) | done: 3 pointer, 9 stale, 1 unsure | MEASURED 257,023 (completion notice) | scratch `kitlines/out-C-bench-doctor.json` |
| 2b: the kit's lines, checker D1 (probe and docs, links 1-14, 21-28; 71 rows) | done: 2 pointer, 4 stale | MEASURED 294,452 (completion notice) | scratch `kitlines/out-D1-probe-docs.json` |
| 2b: the kit's lines, checker A (the measuring and chain lines) | done | MEASURED 182,811 (completion notice) | scratch `kitlines/out-A-measure-chain.json` |
| 2b: the kit's lines, checker B1 (heat, part 1) | done | MEASURED 238,807 (completion notice) | scratch `kitlines/out-B1-heat.json` |
| 2b: the kit's lines, checker B2 (heat, part 2; 73 rows) | done: 31 holds, 22 stale, 15 not-kit, 4 pointer, 1 past | MEASURED 350,248 (completion notice) | scratch `kitlines/out-B2-heat.json` |
| 2b: lead review and fold of checkers A, B1, C, D1 and D2: 18 new lines (MK) with their marks, 48 edits; STATE, STALE-FIXED, the inbox row; 375 tests pass, `chain verify` 20 pass, 3 skipped | done | ESTIMATED 150k-250k (the lead's reading and writing; not measurable here) | `chain-inbox/2026-12-06-merged-kit/kit-lines.md`, `handoff/2026-12-06-merge/kit-lines-decisions.jsonl`, `chain-inbox/FOLDED.tsv` |
| 2b: lead review and fold of checker B2: 11 new lines (MK) with their marks, 26 edits; the kit README's A/B example, the port manifest's placeholder; STALE-FIXED | done | ESTIMATED 80k-140k (the lead's reading and writing) | `handoff/2026-12-06-merge/kit-lines-decisions-2.jsonl`, `chain-inbox/FOLDED.tsv` |
| 2b: independent check of the 29 new lines and 74 edits (Sonnet; four planted errors) | done: 96 ok, 5 errors (the 4 plants, all found; 1 real: L11.37), 2 unsure (B15.1, O15.1) | MEASURED 296,029 (completion notice) | scratch `kitlines/check/out-check.json` |
| 2b: part 3, 27 edits: the check's findings and the queued (a)–(c); D16.58's `git am` claim tried again (all six apply); STALE-FIXED; 375 tests pass, `chain verify` 20 pass, 3 skipped | done | ESTIMATED 40k-70k (the lead's reading and writing) | `handoff/2026-12-06-merge/kit-lines-decisions-3.jsonl` |
| 2b: second independent check (Opus, two agents: the 74 edits, then the 29 new lines; two planted errors each) | done: all four plants found; findings read again at the code by the lead | MEASURED 167,045 (edits) and 357,459 (new lines) (completion notices) | scratch `kitlines/check2/out-edits.json`, `out-new.json` |
| 2b: part 4, 57 edits, and 4b, 5 edits: the second check's corrections, the marks it found too weak ("Replaced" for a line restated in full, builds and settings included), and every standing line that still said adb cannot read the GPU clock; `chain check` reads a build's or setting's state inside a mark; FOLDING.md, kit README, STATE.fixes, STALE-FIXED; 375 tests pass, `chain verify` 20 pass, 3 skipped | done | ESTIMATED 90k-150k (the lead's reading and writing) | `handoff/2026-12-06-merge/kit-lines-decisions-4.jsonl`, `kit-lines-decisions-4b.jsonl` |

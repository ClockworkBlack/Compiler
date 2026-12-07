# Brief: step 6, the second reading of the fixers' edits

Repository `/home/user/Compiler`, branch `ccr-5756739d-dxf694`: a public research repository about running games on the owner's Galaxy Z Fold 7. Wave 1 of step 6 flagged 116 chain lines; nine fixers proposed 167 `chain fold` edits (`fixout-F*/edits.jsonl`, with each fixer's reasons in `fixout-F*/notes.tsv`). **Nothing is written yet.** You read a set of those edits again, independently, at their sources, before the lead writes them. The owner's rule is zero errors: an edit that is not shown true at its source is rejected or amended.

## Read first

- `chain/README.md`: "How to read it" (IDs, labels, marks).
- `chain-inbox/FOLDING.md`: "When a chain line is marked" and "Where a mark's words go".
- `CLAUDE.md`, "Working rules": the labels and "newer evidence wins".
- Before computing from data or configuration, read the documentation beside it and use its definitions.

## Per edit

Each edit is `{"edit": ID, "column", "old", "new", "why"}`: in line ID's cell `column`, the text `old` becomes `new`.
1. Read the line as it stands (`python3 kit/f7.py chain show ID`) and the cell after the edit.
2. Read the sources of every figure, date, name, ID, line number and claim the edit adds or changes: the report section, log, manifest, kit code or patch it rests on, and each chain line it names (`chain show`). Upstream code is read-only at the pins in `expert/pins.json`, in `~/.cache/expert-src/{mesa,dxvk,fex,dolphin}` (`git show`, `grep`; never fetch or check out).
3. Check that a mark is in the right form and place (FOLDING.md), that a line marked "partly replaced" is cited as "ID (partly replaced)" and a replaced one as "ID (replaced)", that the label still fits, and that the edited cell stays consistent with the line's other cells and with the other edits on the same line.
4. Verdict:
   - `accept`: every added or changed claim checks out at its source;
   - `amend`: right in substance, but a detail is wrong or overstated; give the full corrected `new` text;
   - `reject`: not shown at its source, or makes the line worse; say why, quoting the source.

## Output

In your output folder `handoff/2026-12-06-merge/step6/verify-<name>/`, write **`verdicts.tsv`** with the header `file	n	id	column	verdict	sources_read	why	new` (`file` is the edits file, `n` the edit's line number in it from 1, `new` the full amended text for `amend`, else empty). One row an edit, in order. **Write as you go:** append each row the moment you decide it; if the file exists when you start, carry on after its last row.

## Rules

- Never run anything with `--write`, never edit a file outside your output folder, never commit or push. If a command is refused by the permission check, say so in your reply and do not find another route.
- Keep any script you write in `tmp/` inside your own output folder: other agents run at the same time.
- The repository is public: no personal details, time zones or game material. No model names.
- **Reply in 5 lines at most:** your file's path; the counts of accept, amend and reject; the IDs amended or rejected.

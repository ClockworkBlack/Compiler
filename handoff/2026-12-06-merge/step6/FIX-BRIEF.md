# Brief: step 6, settling the lines wave 1 flagged

Repository `/home/user/Compiler`, branch `ccr-5756739d-dxf694`: a public research repository about running games on the owner's Galaxy Z Fold 7. Step 6 of [the merge plan](../PLAN.md) checks every chain line added or changed since the audit of 3 Dec at its sources. Wave 1's checkers flagged 116 lines ([WAVE-1.md](WAVE-1.md)); you settle one group of them and write the corrections as `chain fold` edits. **You write only in your output folder; the lead reads your edits and writes them into the chain.** The owner's rule is zero errors: a wrong fix is worse than none, so say "hold" rather than guess.

## Read first

- `chain/README.md`: "How to read it" (IDs, labels, marks) and "Keeping it true".
- `chain-inbox/FOLDING.md`: "When a chain line is marked", "Where a mark's words go" and "The decision file" (the `edit` decision).
- `CLAUDE.md`, "Working rules": the labels and "newer evidence wins".
- Before computing from data or configuration, read the documentation beside it and use its definitions.

## Your group

`fix-<name>.tsv` in this folder: one row a flagged line, with the checker's `verdict`, `sources_read`, `finding` and proposed `fix`. **The checker's finding and fix are a lead, not a fact:** checkers were right most of the time and wrong some of the time. The line's text as it stands is `python3 kit/f7.py chain show ID`.

## Per line

1. Read the line (`chain show ID`), then its sources again yourself: the cited report section, log, manifest, kit code or patch, and every line in its From or Rests on (`chain show`). Upstream code is read-only at the pins in `expert/pins.json`, in `~/.cache/expert-src/{mesa,dxvk,fex,dolphin}` (`git show`, `grep`; never fetch or check out).
2. Search for newer evidence: `python3 kit/f7.py chain find WORDS` (two or three phrasings with its figures), `chain uses ID`.
3. Decide one of:
   - **edit**: the finding holds. Write the smallest edits that make the line true, in the chain's own style (plain words, the labels, IDs as the chain writes them). A mark goes where FOLDING.md says ("**Replaced by X.** Was: \"...\"" in the state cell, "Refined by X." at the end of the text; the note "Replaces Y: why." on the new line). When you mark a line replaced, answered or withdrawn, read `chain uses ID` and edit each line that rests on the part that moved, as FOLDING.md says.
   - **none**: the finding is wrong, or the line is already right; say why, quoting the source.
   - **hold**: you cannot settle it here (a source not in this container, a figure that needs the phone, a judgment only the owner can make); say exactly what would settle it.
4. Pages outside the chain that restate the line (`chain uses ID` lists them; `research/STATE.md` and its topic pages above all): if one is now wrong, write its exact old and new text in your notes (column `outside`); the lead edits those files.

## Output

In your output folder, `handoff/2026-12-06-merge/step6/fixout-<name>/`:
- **`edits.jsonl`**: one edit a line, `{"edit": "ID", "column": "<column>", "old": "<exact text now in that cell>", "new": "<replacement>", "why": "<short reason, with the source>"}`. The column is the table's column name in lower case (`fact`, `label`, `source`, `from`, `therefore`, `conclusion`, `status`, ...: see the page's header). `old` must be text that occurs in that cell now, long enough to be unique.
- **`notes.tsv`**, header `id	decision	sources_read	why	outside`: one row for every line in your group, in its order (`decision` is edit, none or hold), plus a row for any other line you edit.
- Check your edits with the dry run, **never `--write`**: `python3 kit/f7.py chain fold handoff/2026-12-06-merge/step6/fixout-<name>/edits.jsonl`. It must report no error for your edits; fix any it names. Other agents' groups are checked separately, so an edit of a line outside your group is allowed but must also appear in your notes.

**A full page.** A link's first pages keep only a 4 KB reserve for marks and edits (`chain plan` shows the room; the dry run names a page past "its budget and reserve"). If your edits do not fit, edit the full page's line only where a few words suffice (a wrong figure, a missing "(partly replaced)"), and write the longer correction as a new line in **`newlines.tsv`** (header `link	kind	cells	marks	why`, `cells` as JSON in the page's columns, `marks` the lines it refines or replaces), for the lead to stage and fold onto the link's last page; the lead then marks the old line "Refined by" or "Partly replaced by" the new one.

**Write as you go:** append each row and its edits the moment you decide, so a stop loses nothing. If the files exist when you start, carry on after the last row.

## Rules

- Never run anything with `--write`, never edit a file outside your output folder, never commit or push. If a command is refused by the permission check, say so in your reply and do not find another route.
- Never renumber, move or delete a chain line; never change an ID.
- Keep any script you write in `tmp/` inside your own output folder: other agents run at the same time.
- The repository is public: no personal details, time zones or game material. No model names.
- **Reply in 5 lines at most:** your folder's path; the counts of edit, none and hold; the IDs held, and any `outside` change.

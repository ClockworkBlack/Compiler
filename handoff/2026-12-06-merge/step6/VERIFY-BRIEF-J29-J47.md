# Brief addendum: verifiers Y15–Y24, groups J29–J47

Read [VERIFY-BRIEF.md](VERIFY-BRIEF.md) first; this page changes only what it names.

- **Your edits** are those of the fixer groups your prompt names: `fixout-J<nn>/edits.jsonl` (one edit a line), each fixer's reasons in `fixout-J<nn>/notes.tsv`. Ignore VERIFY-BRIEF's mention of wave 1 and `fixout-F*`.
- **New lines.** Where a group has `fixout-J<nn>/newlines.tsv` (J31: D14.60's correction; J45: D19.199 and D19.263), read each row like an edit and give it one row in `verdicts.tsv` with `file` = that newlines file, `n` = its row number counted from 1 after the header, `id` = the line it refines, `column` = `newline`.
- **Outside changes.** Each non-empty `outside` cell of a group's `notes.tsv` proposes a change to a file outside the chain. Read it at its sources and the target file, and write one row each to `outside.tsv` in your folder, header `source_notes	id	target_file	target_line	verdict	sources_read	why	old	new` (as `verify-Y14/outside.tsv`): `old` the exact text now in the file (check it occurs once), `new` the full replacement. Where the change corrects a statement that was wrong, add a second row with `target_file` = `research/STALE-FIXED.md` and the row text to add, in that file's column form. Do not edit those files.
- **Watch for** (WAVE-4.md, "third part"): two edits of one cell (D19.114: J44 and J46) cannot both be written: say which text should stand, in `why`. Edits that rest on reads this container cannot repeat (GameNative or Banana Native code, mirrors, web pages the proxy refuses) are accepted only where the repository itself, or the pinned trees, show the claim; else amend to what is shown, or reject. Page room is the lead's job: do not shorten an edit for room.
- **The trees** are at the pins in `~/.cache/expert-src/{mesa,dxvk,fex,dolphin}`; `expert/pins.json` names the commits. Read-only.
- Your folder: `handoff/2026-12-06-merge/step6/verify-Y<nn>/`. Keep scratch in its `tmp/`.

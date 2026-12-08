# Brief: twin pairs, two renderings of one staged line

Two lines of work (4–6 Dec 2026) each folded the same staged line from the queue in `chain-inbox/` into the research "chain" (markdown tables): `ours` in links 21–45, which retire, and `theirs` in links 1–20, which stays. Ours will not be copied: its ID will point to theirs. Your job is to find what would be lost: anything ours states that theirs lacks or gets wrong. Accuracy is the only goal: the owner wants zero errors. **Read-only: do not edit, create or delete any file in `/home/user/Compiler`.** Write only your output file in `/tmp/claude-0/s/333219825567/scratchpad/step3/`.

Tools, from `/home/user/Compiler`: `python3 kit/f7.py --no-log chain show ID` (a line with its page and state), `chain find WORDS`. Row layouts: D `| ID | Fact | Label | Source |`; L `| ID | From | Therefore |`; O `| ID | The missing data | How to get it | Needs | We expect | It decides |`. The staged line itself was taken out of the inbox when theirs was folded; its source is in either row's Source cell (files under `research/`, `expert/`, `chain-inbox/`, `kit/`, `audit/`).

## Per pair

Compare every figure, date, device, version, name and qualifier of ours with theirs (and, where theirs is replaced or partly replaced, with the line that replaced it: `chain show`). Then:

- `same`: theirs (or its replacing line) states everything ours states; it may state more.
- `ours-adds`: ours states something theirs lacks. Read the source and check it there (`path:line`). If it is true, propose either an `edit` to theirs, `{"column": "<lower-case column name>", "old": "<exact substring of theirs' cell, occurring once in it>", "new": "<the same with the addition>"}`, written in theirs' style and adding only what is missing, or, when the addition is a separate fact or longer than about 250 characters, a `new_line` (`{"kind": "D", "cells": {...}}` for theirs' link, its text ending "Refines <theirs' ID>: <what>."). If it is not true at the source, say so: nothing is added.
- `conflict`: ours and theirs disagree. Read the source; say which is right (`path:line`), and if theirs is wrong propose the `edit`.

A difference only in wording, order or detail theirs already gives elsewhere in the same cell is `same`. Ours' trailing "(QND1)"-style staged-ID marker is not content.

## Output

A JSON list in your output file, one object per pair, in input order:

```json
{"ours": "D22.11", "theirs": "D13.202", "verdict": "same", "why": "..."}
{"ours": "D30.4", "theirs": "D12.140", "verdict": "ours-adds", "adds": "...", "evidence": "research/...:88 ...", "edit": {"column": "fact", "old": "...", "new": "..."}}
```

Check the file parses. Your final message: counts by verdict, then each `ours-adds` and `conflict` in one line. Under 400 words.

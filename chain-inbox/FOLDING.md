# Folding in: how a decision is made and written

The protocol in [README.md](README.md) ("Folding in: the protocol") says when a staged line may enter the chain. This page says how a session, or an agent working for it, decides each line, and how `python3 kit/f7.py chain fold` writes the decisions. The judgement and the writing are kept apart: whoever decides edits no file of the chain, and the tool writes exactly what was decided, or nothing.

## The decision, per staged line

Read the staged row in its slice file, then its cited source section (the link resolves from the slice file's folder). Then decide one of three:

- **fold**: it goes in. Its gates hold (below).
- **held**: the chain already holds the same fact (`same_as` names that chain line, or a staged twin that is folded in the same run). Nothing is written; the staged line leaves the inbox.
- **hold**: it stays staged, with the reason (`chain-inbox/HELD.tsv` keeps it): wrong at its source and not correctable from it, unreadable, not about this project's games, or resting on a line that is held.

### The gates for a fold

1. **Faithful to its source, read now.** The fact is in the cited section, with the same figures and units. Where the staged text differs from the source, fold the source's version and say so in `checked`.
2. **Checked at its origin where that can be reached.** `src` lines: the pinned upstream tree (`expert/pins.json`) or the newer clone the session names, at the file and line; `repo` lines: the repository file (a log, a manifest, the kit's code, a patch); `report` lines: the report section, and where the report names its own evidence that can be reached (a log here, a commit in a local tree), that too. A line read only in its report says so in `checked` ("report only").
3. **The weakest label of its parts**, from the project's set; a figure not from this phone names the device it came from. [F7] is the owner's phone only.
4. **Compared with the chain.** `python3 kit/f7.py chain find WORDS` and the lines its Belongs to cell names. The newer evidence wins, and the phone's own logs win over everything. Same fact: **held**. A newer or corrected fact: **fold** with a mark on the chain line ("replaced", "partly replaced", "answered" for an open item it answers, "withdrawn", or "refined" for a line that stands and should point to the detail).
5. **The judge's verdict**, where `chain-inbox/audit.json` has one: a fail or "cannot tell" is read, and `checked` says why the line folds anyway, or it holds.
6. **No game material and no personal details:** no account names, serials, signer hashes, dump paths or time zones.

### Writing the cells

The cells use the link's own column names, lower case (`chain check` reads them):

| Kind | Cells |
|---|---|
| D | `fact`, `label`, `source` |
| L | `from`, `therefore` |
| C | `from`, `conclusion`, `status` |
| O | `the missing data`, `how to get it`, `needs`, `we expect`, `it decides` |
| S | `setting`, `where`, `effect`, `state`, `from` |
| B | `build`, `rests on`, `proof`, `status` |

- **One fact a data line**, with its figure and unit, standing alone: a reader who sees only this line must know which phone, run, build or version it is about. A staged line that joins facts may be written as several (`parts`).
- **Source:** the staged citation as it is (its links resolve from the slice file; the tool rebases them to `chain/`), so the section leaves the queue. A link to another file may be written from the repository's root (`research/12-fold7-heat-fix/logs/...`).
- **From / Rests on / It decides** name chain IDs or staged IDs; the tool writes the chain ID each staged one became. A line that names a staged line which is not folded is held back by the tool.
- **An open item** says what we expect and why, before the data comes ([inferred] when it is a guess), and what it decides (chain or staged IDs).
- **A conclusion's status** starts with what holds now ("Holds", "Holds as a desk read", "Open").

### When a chain line is marked

A mark of "replaced", "answered" or "withdrawn" leaves the lines that rest on it pointing at a line that no longer stands, and `chain check` names each; a partly replaced line still stands, so `chain check` names none of the lines on it, but read them all the same, as one may rest on the part replaced. For each of them (`python3 kit/f7.py chain uses ID`), add an **edit**: re-ground it on the new line when it still holds with the new evidence, write the old ID as `ID (replaced)` when the step is about the old line, or change its own text or status when the new evidence moves it, saying why in the edit's `why`.

### Where a mark's words go

The marked line is often on a full page, and lines never move between pages, so it takes only the short mark: "**Replaced by D5.70.** Was: \"...\"" in its state cell (its Status for a conclusion or a build, its State for a setting, its missing data for an open item; `chain check` reads a build's or setting's state words, such as "idea" or "untested", inside the Was quote), or "Refined by D5.70." at the end of its text. Mark "Replaced" when the new line restates the whole of the old one, and "Partly replaced" only when a part of the old line still stands on its own; the new line's note names the part. The note goes on the new line, at the end of its text: "Replaces D5.3: the second day's reading is newer.", likewise "Partly replaces", "Answers", "Withdraws" and "Refines". A full page's marks and edits use its 4 KB reserve (`LINK_RESERVE` in `kit/f7kit/chain.py`); new rows never do, as the tool writes them only on a link's last page, up to its budget less 1 KB.

### What counts as a staged ID

A word shaped like a staged ID (a prefix, the kind D, L, C, O, S or B, a number: `RD1`, `WKD15`) counts as one only if it is a staged or folded line's ID, so names such as CRC32 or ARM64 are left alone and need no rewording. In From, Rests on and It decides every such ID becomes its chain ID; in other cells, notes and edits only one this run's decisions name (a decision's staged line or same_as, or an ID in one of those three cells), so an earlier fold's ID used as a word (an MD5, a check named SL6) stays as written.

## The decision file

JSON Lines, one decision a line, data lines first, then logic, conclusions and open items:

```json
{"staged": "RD1", "action": "fold", "link": 5, "kind": "D", "cells": {"fact": "...", "label": "[F7]", "source": "..."}, "marks": [{"id": "O9.1", "how": "answered", "note": "the full table read on 3 Dec"}], "checked": "repo: logs/2026-12-03-thermalservice.txt lines 33-35, read again"}
{"staged": "RL2", "action": "fold", "link": 5, "kind": "L", "cells": {"from": "RD1, D5.38", "therefore": "..."}, "checked": "follows from RD1 and D5.38"}
{"staged": "QAD1", "action": "held", "same_as": "RD1", "checked": "the same table, staged twice"}
{"staged": "RD9", "action": "hold", "reason": "the log it cites does not hold the figure"}
{"staged": "ED3", "action": "fold", "link": 5, "parts": [{"kind": "D", "cells": {...}}, {"kind": "D", "cells": {...}}], "checked": "..."}
{"edit": "L5.9", "column": "from", "old": "D5.38", "new": "D5.38, RD1", "why": "the full table refines the severe line"}
```

`python3 kit/f7.py chain fold FILES` checks every decision and says what it would write; `--write` writes, all or nothing (if any mark, edit or page budget fails, every file is put back): the rows on each link's last page (the next page opens when one is full), the marks, the edits, `FOLDED.tsv` (staged ID, chain ID, date, how checked), `HELD.tsv`, and the folded lines taken out of their slice files. Then `chain check`, `chain index --write`, `chain prep`, `chain inbox --write`, `chain plan --write` and the tests, all green, before the commit.

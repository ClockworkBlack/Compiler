"""Folding staged lines into the chain: the writing half of chain-inbox/README.md's protocol.

A session (or an agent working for it) reads each staged line at its source and writes one decision for it. This module
checks the decisions and writes them, so the judgement and the writing stay apart and the writing is exact:

- **fold**: the line goes in. The decision gives its kind, its link and its cells under the link's own column names.
  The module allocates the next free ID of that kind in that link, writes the row on the link's last page (opening
  the next page when the row would pass the budget), rewrites the staged IDs the decisions name to the chain IDs
  they became (ID_COLUMNS says which), rebases every file link from the staged file's folder (or the repository's root) to chain/, and marks the chain
  lines the decision contests ("Replaced by", "Partly replaced by", "Answered by", "Withdrawn by", "Refined by").
- **held**: the fact is already a chain line (same_as): nothing is written, the staged line leaves the inbox.
- **hold**: the line stays staged; its reason goes to chain-inbox/HELD.tsv, so the next session sees why.

Folded and held lines leave their slice files and are recorded in chain-inbox/FOLDED.tsv (staged ID, chain ID, date,
how checked), so a page that names a staged ID still resolves. A fold that names a staged line which is not folded,
held or already recorded becomes a hold: a line never rests on something outside the chain.

Edits change one cell of a chain line by exact replacement (the old text must occur once in that cell): re-grounding a
line whose ground was replaced, a conclusion's new status. They run after the folds, and may name staged IDs too.

`python3 kit/f7.py chain fold FILE.jsonl ...` checks and shows; `--write` writes. Each line of a decision file is one
JSON object: {"staged": "RD1", "action": "fold", "link": 5, "kind": "D", "cells": {"fact": ..., "label": ...,
"source": ...}, "marks": [{"id": "D5.38", "how": "refined", "note": "..."}], "checked": "src: ..."} or
{"staged": ..., "action": "held", "same_as": "D19.7", "checked": ...} or {"staged": ..., "action": "hold", "reason":
...} or {"edit": "L5.9", "column": "from", "old": "D5.38", "new": "D5.38 (refined), D5.60"}.
"""

import csv
import io
import json
import os
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from . import chain as chainmod
from .chain import (HEADER, ID, INBOX, LABELS, Chain, counted_bytes, split_cells)

FOLDED = f"{INBOX}/FOLDED.tsv"
HELD = f"{INBOX}/HELD.tsv"
FOLDED_COLUMNS = ["staged_id", "chain_id", "date", "how_checked"]
HELD_COLUMNS = ["staged_id", "date", "reason"]
# A staged ID: a prefix, its kind and a number (RD1, QAD12, SBD130; never the chain's D5.3 form). A word of this
# shape counts only if it is a staged or folded line's ID, so names like CRC32 or ARM64 are never read as one.
STAGED_REF = re.compile(r"\b[A-Z]{1,3}[DLCOSB]\d+\b")
# The cells that hold IDs and nothing else (chain-inbox/FOLDING.md: "From / Rests on / It decides name chain IDs or
# staged IDs"): every staged or folded ID in them becomes its chain ID. Elsewhere (a fact, a source, a note, an
# edit's text) a word of that shape may be a name that happens to be some earlier fold's ID: "an MD5" (MD5 became
# D18.85 on 5 Dec), a check named SL6. There it is rewritten only if the run's decisions name it: as a decision's
# staged line or same_as, or in one of these cells (a fold's, or an edit's of that column).
ID_COLUMNS = chainmod.GROUND_COLUMNS + ("it decides",)
# A Markdown code span: a run of backticks, its text, the same run again. Its text is quoted as written (two spaces
# in a gtest banner, DXVK's `Driver   :` log label), so a cell keeps its spaces there.
CODE_SPAN = re.compile(r"(?<![`\\])(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.S)
KIND_OF_SECTION = (("## Data", "D"), ("## Logic", "L"), ("## Conclusions", "C"), ("## Settings", "S"),
                   ("## Builds", "B"), ("## Open items", "O"), ("## Where the detail is", "M"))
MARKS = {"replaced": "Replaced by", "partly replaced": "Partly replaced by", "answered": "Answered by",
         "withdrawn": "Withdrawn by", "refined": "Refined by"}
# The new line says what it does to the line it marks, with the mark's note: the note is written there, on a page
# with room, and the marked line (often on a full page) takes only the short mark.
MARKING = {"replaced": "Replaces", "partly replaced": "Partly replaces", "answered": "Answers",
           "withdrawn": "Withdraws", "refined": "Refines"}
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
# Room kept free on the page new rows go to, so a later edit (a mark, a longer status) still fits. A full page's
# own marks and edits use its reserve (chain.LINK_RESERVE).
MARGIN = 1024


def read_tsv(path: Path, columns: List[str]) -> List[Dict[str, str]]:
    if not path.is_file():
        return []
    rows = list(csv.DictReader(io.StringIO(path.read_text(encoding="utf-8")), delimiter="\t"))
    return [{c: r.get(c, "") or "" for c in columns} for r in rows]


def write_tsv(path: Path, columns: List[str], rows: List[Dict[str, str]]) -> None:
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=columns, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    w.writeheader()
    for r in rows:
        w.writerow({c: " ".join(str(r.get(c, "")).split()) for c in columns})
    path.write_text(out.getvalue(), encoding="utf-8", newline="\n")


def folded_map(root: Path) -> Dict[str, str]:
    """Staged ID -> the chain ID it became (or already was), from FOLDED.tsv."""
    return {r["staged_id"]: r["chain_id"] for r in read_tsv(root / FOLDED, FOLDED_COLUMNS) if r["staged_id"]}


def kind_of_section(heading: str) -> str:
    return next((k for prefix, k in KIND_OF_SECTION if heading.startswith(prefix)), "")


def tables(text: str) -> Dict[str, Tuple[int, List[str]]]:
    """Each kind's table on a page: (index of its header line, its column names)."""
    out: Dict[str, Tuple[int, List[str]]] = {}
    section = ""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("## "):
            section = line
        elif HEADER.match(line) and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
            kind = kind_of_section(section)
            if kind and kind not in out:
                out[kind] = (i, [c.lower() for c in split_cells(line)])
    return out


def insert_row(text: str, kind: str, row: str) -> str:
    """The page with the row appended to the end of its kind's table."""
    at, _ = tables(text)[kind]
    lines = text.split("\n")
    end = at + 2
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    lines.insert(end, row)
    return "\n".join(lines)


def cell_text(value: str) -> str:
    """One cell: one line, pipes escaped. A table row cannot hold a line break, and a decision's wrapped or padded
    text should make one tidy row, so runs of white space become one space; inside a code span the text is quoted as
    written and keeps its spaces, and only a line break there becomes a space, as Markdown reads it."""
    value, out, at = str(value), [], 0
    for m in CODE_SPAN.finditer(value):
        out.append(re.sub(r"\s+", " ", value[at:m.start()]))
        out.append(re.sub(r"\r\n|\r|\n", " ", m.group(0)))
        at = m.end()
    out.append(re.sub(r"\s+", " ", value[at:]))
    return re.sub(r"(?<!\\)\|", r"\\|", "".join(out).strip())


@dataclass
class Staged:
    id: str
    path: Path               # the slice file
    line: int


@dataclass
class Result:
    folded: List[Tuple[str, str]] = field(default_factory=list)       # (staged, chain ID)
    held: List[Tuple[str, str]] = field(default_factory=list)         # (staged, chain ID it already is)
    holds: List[Tuple[str, str]] = field(default_factory=list)        # (staged, reason)
    edits: List[str] = field(default_factory=list)
    problems: List[str] = field(default_factory=list)                 # decisions that could not be read at all
    pages: List[str] = field(default_factory=list)                    # pages opened

    def summary(self) -> str:
        by_link = Counter(ID.fullmatch(c.split(",")[0].strip()).group(2) for _, c in self.folded)
        return (f"{len(self.folded)} folded in ({', '.join(f'link {k}: {v}' for k, v in sorted(by_link.items(), key=lambda kv: int(kv[0])))}), "
                f"{len(self.held)} already in the chain, {len(self.holds)} held back, {len(self.edits)} edits, "
                f"{len(self.pages)} pages opened, {len(self.problems)} problems")


def staged_locations(root: Path) -> Dict[str, Staged]:
    from .prep import JUDGE, defining_rows
    folder = root / INBOX
    out: Dict[str, Staged] = {}
    for path in sorted(folder.rglob("*.md"), key=lambda p: p.parts):
        if path.name in ("CHAIN-INDEX.md", "AUDIT.md") or path == folder / "README.md" \
                or path.relative_to(folder).parts[0] in (JUDGE, "rejected-data"):
            continue
        for n, row in defining_rows(path):
            out.setdefault(row["id"], Staged(row["id"], path, n))
    return out


def parts(d: Dict) -> List[Dict]:
    """A fold's chain lines: its parts (one staged line written as several), or itself."""
    return d.get("parts") or [{"kind": d.get("kind", ""), "cells": d.get("cells", {})}]


def read_decisions(paths: Iterable[Path]) -> List[Dict]:
    out = []
    for p in paths:
        for n, line in enumerate(Path(p).read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            d["_where"] = f"{p}:{n}"
            out.append(d)
    return out


class Folder:
    def __init__(self, root: Path, date: str):
        self.root = Path(root)
        self.date = date
        self.chain_dir = self.root / "chain"
        self.chain = Chain(self.chain_dir, root=self.root)
        self.staged = staged_locations(self.root)
        self.known = folded_map(self.root)

    def is_staged_id(self, word: str) -> bool:
        return word in self.staged or word in self.known

    def refs(self, text: str) -> List[str]:
        """The staged lines a text names: words of a staged ID's shape that are staged or folded lines."""
        return [w for w in STAGED_REF.findall(text) if self.is_staged_id(w)]

    # ── links in cells ──────────────────────────────────────────────────────

    def rebase(self, text: str, base: Path) -> Tuple[str, List[str]]:
        """Every file link rebased from base (a staged file's folder) or the root to chain/; problems."""
        problems = []

        def one(m):
            target = m.group(1)
            if "://" in target or target.startswith(("#", "mailto:")):
                return m.group(0)
            path, _, anchor = target.partition("#")
            found = next((c for c in ((base / path), (self.root / path), (self.chain_dir / path)) if c.exists()), None)
            if found is None:
                problems.append(f"the link {target} opens from neither the staged file, the root nor chain/")
                return m.group(0)
            rel = os.path.relpath(found.resolve(), self.chain_dir.resolve()).replace(os.sep, "/")
            return f"]({rel}{'#' + anchor if anchor else ''})"
        return MD_LINK.sub(one, text), problems

    # ── the run ─────────────────────────────────────────────────────────────

    def run(self, decisions: List[Dict], write: bool) -> Result:
        res = Result()
        folds = [d for d in decisions if d.get("action") == "fold"]
        helds = [d for d in decisions if d.get("action") == "held"]
        holds = [d for d in decisions if d.get("action") == "hold"]
        edits = [d for d in decisions if "edit" in d]
        seen: Dict[str, str] = {}
        for d in decisions:
            if "edit" in d:
                continue
            sid = d.get("staged", "")
            if d.get("action") not in ("fold", "held", "hold"):
                res.problems.append(f"{d['_where']}: action must be fold, held or hold")
            elif sid in seen:
                res.problems.append(f"{d['_where']}: {sid} has a decision already ({seen[sid]})")
            elif sid not in self.staged:
                res.problems.append(f"{d['_where']}: {sid} is not a staged line"
                                    + (f" (folded already as {self.known[sid]})" if sid in self.known else ""))
            seen.setdefault(sid, d["_where"])
        if res.problems:
            return res
        # the form of each fold: its link, kind and cells against the link's own tables
        heads = {}
        demoted: Dict[str, str] = {}
        for d in folds:
            why = self.form_problem(d, heads)
            if why:
                demoted[d["staged"]] = why
        fold_ids = {d["staged"] for d in folds}
        for d in helds:
            same = d.get("same_as", "")
            if same not in self.chain.rows and same not in self.staged and same not in self.known:
                res.problems.append(f"{d['_where']}: same_as {same!r} is neither a chain line nor a staged line")
        if res.problems:
            return res
        # a fold may only name staged lines that end up in the chain
        mapped = dict(self.known)
        mapped.update({d["staged"]: d["same_as"] for d in helds if d["same_as"] in self.chain.rows})
        mapped.update({d["staged"]: self.known[d["same_as"]] for d in helds if d["same_as"] in self.known})
        twins = {d["staged"]: d["same_as"] for d in helds
                 if d["same_as"] not in self.chain.rows and d["same_as"] not in self.known}
        hold_reasons = {d["staged"]: d.get("reason", "") for d in holds}
        while True:
            going = {d["staged"] for d in folds if d["staged"] not in demoted}
            changed = False
            for d in folds:
                if d["staged"] in demoted:
                    continue
                named = {x for part in parts(d) for v in part["cells"].values() for x in self.refs(str(v))} - {d["staged"]}
                for m in d.get("marks", []):
                    named |= set(self.refs(m.get("note", "")))
                lost = sorted(x for x in named if x not in going and x not in mapped
                              and not (x in twins and twins[x] in going))
                if lost:
                    demoted[d["staged"]] = "names staged lines that are not folded in: " + ", ".join(lost)
                    changed = True
            if not changed:
                break
        # allocate IDs in the order given
        top: Dict[Tuple[int, str], int] = {}
        alloc: Dict[str, List[str]] = {}
        for d in folds:
            if d["staged"] in demoted:
                continue
            alloc[d["staged"]] = []
            for part in parts(d):
                key = (int(d["link"]), part["kind"])
                if key not in top:
                    top[key] = int(self.chain.next_free(key[0])[key[1]].split(".")[1])
                alloc[d["staged"]].append(f"{part['kind']}{key[0]}.{top[key]}")
                top[key] += 1
        mapped.update({sid: ", ".join(ids) for sid, ids in alloc.items()})
        twin_holds = []
        for sid, twin in twins.items():
            if twin in alloc:
                mapped[sid] = ", ".join(alloc[twin])
            else:
                why = demoted.get(twin) or hold_reasons.get(twin) or "it has no decision to fold it"
                twin_holds.append((sid, f"held as the same fact as {twin}, which is held back: {why}"))

        # the staged and folded lines this run's decisions name: only these are rewritten outside ID_COLUMNS
        named_here = {d.get("staged", "") for d in decisions if "staged" in d}
        named_here |= {d.get("same_as", "") for d in helds}
        for d in folds:
            for part in parts(d):
                for c, v in part["cells"].items():
                    if c in ID_COLUMNS:
                        named_here |= set(self.refs(str(v)))
        for e in edits:
            if e.get("column") in ID_COLUMNS:
                named_here |= set(self.refs(str(e.get("new", ""))))

        def resolve(text: str, column: Optional[str] = None) -> str:
            def one(m):
                w = m.group(0)
                if not self.is_staged_id(w) or (column not in ID_COLUMNS and w not in named_here):
                    return w
                return mapped.get(w, w)
            return STAGED_REF.sub(one, text)

        # rows
        rows: Dict[int, List[Tuple[str, str, str]]] = defaultdict(list)     # link -> (kind, row text, staged)
        for d in folds:
            sid = d["staged"]
            if sid in demoted:
                continue
            base = self.staged[sid].path.parent
            made, problems = [], []
            notes = " ".join(f"{MARKING[m['how']]} {m['id']}" + (f": {resolve(m['note']).rstrip('.')}." if m.get("note")
                             else ".") for m in d.get("marks", []))
            for n, (part, cid) in enumerate(zip(parts(d), alloc[sid])):
                cols = heads[(int(d["link"]), part["kind"])]
                text_col = chainmod.TEXT_COLUMN[part["kind"]]
                cells = []
                for c in cols[1:]:
                    value = str(part["cells"][c])
                    if n == 0 and c == text_col and notes:
                        value = value.rstrip()
                        if not re.search(r"[.!?][\"')\]`*]*$", value):
                            value += "."          # the note starts a sentence of its own
                        value += " " + notes
                    text, bad = self.rebase(resolve(value, c), base)
                    problems += bad
                    cells.append(cell_text(text))
                made.append((part["kind"], "| " + " | ".join([cid] + cells) + " |", sid))
            if problems:
                demoted[sid] = "; ".join(problems)
                continue
            rows[int(d["link"])] += made
        # a demotion after allocation leaves a gap in the IDs: never write a set with one
        late = [sid for sid in alloc if sid in demoted]
        if late:
            res.problems += [f"{sid}: {demoted[sid]} (found after its ID was given; fix the decision)" for sid in late]
            return res
        for d in folds:
            if d["staged"] in demoted:
                res.holds.append((d["staged"], demoted[d["staged"]]))
            else:
                res.folded.append((d["staged"], ", ".join(alloc[d["staged"]])))
        lost_twins = {s for s, _ in twin_holds}
        res.held = [(d["staged"], mapped[d["staged"]]) for d in helds if d["staged"] not in lost_twins]
        res.holds += twin_holds + [(d["staged"], d.get("reason", "")) for d in holds]
        if not write:
            res.edits = [d["edit"] for d in edits]
            return res
        # all or nothing: every file the write may touch is kept, and put back if anything fails
        kept = {p: p.read_bytes() for p in self.chain_dir.glob("*.md")}
        for p in {self.staged[s].path for s in self.staged} | {self.root / FOLDED, self.root / HELD}:
            if p.is_file():
                kept[p] = p.read_bytes()
        try:
            self.write(res, decisions, folds, edits, rows, alloc, demoted, resolve)
        except Exception as e:                                     # put the tree back, then say why
            res.problems.append(f"the write failed: {e}")
        if res.problems:
            for p in set(self.chain_dir.glob("*.md")) - set(kept):
                p.unlink()
            for p, data in kept.items():
                p.write_bytes(data)
            for p in (self.root / FOLDED, self.root / HELD):
                if p not in kept and p.exists():
                    p.unlink()
            self.chain = Chain(self.chain_dir, root=self.root)
            res.problems.append("nothing was written")
            res.edits, res.pages = [], []
        return res

    def write(self, res, decisions, folds, edits, rows, alloc, demoted, resolve) -> None:
        before = set(self.chain.check())
        for link, items in sorted(rows.items()):
            res.pages += self.write_rows(link, items)
        self.chain = Chain(self.chain_dir, root=self.root)
        for d in folds:
            if d["staged"] in demoted:
                continue
            for m in d.get("marks", []):
                err = self.mark(m["id"], m["how"], ", ".join(alloc[d["staged"]]))
                if err:
                    res.problems.append(f"{d['_where']}: {err}")
        for e in edits:
            err = self.edit(e["edit"], e["column"], resolve(e["old"], e["column"]), resolve(e["new"], e["column"]))
            if err:
                res.problems.append(f"{e['_where']}: {err}")
            else:
                res.edits.append(e["edit"])
        if res.problems:
            return
        self.chain.sync_pages()
        self.chain = Chain(self.chain_dir, root=self.root)
        for r in self.chain.room():
            if r["link"] is not None and r["bytes"] > r["budget"] + chainmod.LINK_RESERVE:
                res.problems.append(f"{r['file']} would be {r['bytes']:,} bytes, past its budget and reserve "
                                    f"({r['budget'] + chainmod.LINK_RESERVE:,}): its marks and edits do not fit")
        # the chain must hold after the write as it did before: a cycle, a line left resting on a replaced one
        res.problems += [f"chain check: {q}" for q in sorted(set(self.chain.check()) - before)]
        if res.problems:
            return
        self.record(res, decisions)

    def form_problem(self, d: Dict, heads: Dict) -> str:
        link = d.get("link")
        if link in chainmod.RETIRED_LINKS:
            return f"link {link} is retired (its lines move into links 1-20): fold into a topic link"
        if not isinstance(link, int) or link not in self.chain.links:
            return f"link {link!r} is not a link of the chain"
        if not str(d.get("checked", "")).strip():
            return "no 'checked': say how the line was checked at its source"
        for part in parts(d):
            why = self.part_problem(link, part.get("kind", ""), part.get("cells", {}), heads)
            if why:
                return why
        for m in d.get("marks", []):
            if m.get("how") not in MARKS:
                return f"mark how {m.get('how')!r} is none of {', '.join(MARKS)}"
            if m.get("id") not in self.chain.rows:
                return f"mark {m.get('id')!r} is not a chain line"
        return ""

    def part_problem(self, link: int, kind: str, cells: Dict, heads: Dict) -> str:
        if not kind or kind not in "DLCOSB" or len(kind) != 1:
            return f"kind {kind!r} is not one of D, L, C, O, S, B"
        key = (link, kind)
        if key not in heads:
            t = tables(self.chain.texts[self.chain.links[link].file])
            if kind not in t:
                return f"link {link}'s first page has no table for kind {kind}"
            heads[key] = t[kind][1]
        want = heads[key][1:]
        missing = [c for c in want if not str(cells.get(c, "")).strip()]
        extra = [c for c in cells if c not in want]
        if missing or extra:
            return f"cells must be {want}: missing {missing}, not columns {extra}"
        if kind == "D" and cells["label"].strip() != "—" and not any(l in cells["label"] for l in LABELS):
            return f"label {cells['label']!r} is none of {', '.join(LABELS)}, nor — (a line that records missing data)"
        return ""

    def write_rows(self, link: int, items: List[Tuple[str, str, str]]) -> List[str]:
        opened = []
        chain = self.chain
        page = chain.links[link].pages[-1]
        text = chain.texts[page]
        for kind, row, _ in items:
            if kind not in tables(text):
                raise ValueError(f"{page} has no table for kind {kind}")
            if counted_bytes(page, text) + len(row.encode("utf-8")) + 1 > chainmod.LINK_BUDGET - MARGIN:
                (self.chain_dir / page).write_text(text, encoding="utf-8", newline="\n")
                chain = Chain(self.chain_dir, root=self.root)
                page = chain.write_page(link)
                opened.append(page)
                chain = Chain(self.chain_dir, root=self.root)
                text = chain.texts[page]
            text = insert_row(text, kind, row)
        (self.chain_dir / page).write_text(text, encoding="utf-8", newline="\n")
        self.chain = Chain(self.chain_dir, root=self.root)
        return opened

    def row_place(self, cid: str):
        r = self.chain.rows.get(cid)
        if r is None:
            return None
        path = self.chain_dir / r.file
        lines = path.read_text(encoding="utf-8").split("\n")
        i = r.line - 1
        if not lines[i].startswith(f"| {cid} |"):
            i = next(n for n, l in enumerate(lines) if l.startswith(f"| {cid} |"))
        return r, path, lines, i

    def set_cell(self, cid: str, column: str, change) -> str:
        place = self.row_place(cid)
        if place is None:
            return f"{cid} is not a chain line"
        r, path, lines, i = place
        cells = split_cells(lines[i])
        if column not in r.columns:
            return f"{cid} has no column {column!r} (it has {r.columns})"
        k = r.columns.index(column)
        new = change(cells[k])
        if isinstance(new, tuple):
            return new[1]
        cells[k] = cell_text(new)
        lines[i] = "| " + " | ".join(cells) + " |"
        path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        self.chain = Chain(self.chain_dir, root=self.root)
        return ""

    def mark(self, cid: str, how: str, new: str) -> str:
        r = self.chain.rows.get(cid)
        if r is None:
            return f"mark: {cid} is not a chain line"
        words = MARKS[how]
        if how == "refined":
            from .chain import TEXT_COLUMN
            column = TEXT_COLUMN[r.kind]
            def refine(old: str):
                head = re.search(r" Refined by ([^.]+)\.$", old)
                if head:
                    return old[:head.start()] + f" Refined by {head.group(1)}, {new}."
                return f"{old} Refined by {new}."
            return self.set_cell(cid, column, refine)
        from .chain import STATE_COLUMN
        column = STATE_COLUMN[r.kind]

        def change(old: str):
            head = re.match(r"^\*\*(Replaced by|Partly replaced by|Answered by|Withdrawn by) ([^*]+?)\.\*\*", old)
            if head:
                if head.group(1) != words and not (head.group(1) == "Partly replaced by" and how == "replaced"):
                    return (None, f"mark: {cid} is already '{head.group(1)}'; it cannot also be '{words}'")
                ids = head.group(2).rstrip(".") + f", {new}"
                rest = old[head.end():]
                return f"**{words} {ids}.**{rest}"
            return f"**{words} {new}.** Was: \"{old}\""
        return self.set_cell(cid, column, change)

    def edit(self, cid: str, column: str, old: str, new: str) -> str:
        def change(cell: str):
            if cell.count(old) != 1:
                return (None, f"edit {cid}: {old!r} occurs {cell.count(old)} times in its {column} cell")
            return cell.replace(old, new, 1)
        return self.set_cell(cid, column, change)

    def record(self, res: Result, decisions: List[Dict]) -> None:
        how = {d["staged"]: d.get("checked", "") for d in decisions if "staged" in d}
        folded = read_tsv(self.root / FOLDED, FOLDED_COLUMNS)
        folded += [{"staged_id": s, "chain_id": c, "date": self.date, "how_checked": how.get(s, "")}
                   for s, c in res.folded]
        folded += [{"staged_id": s, "chain_id": c, "date": self.date,
                    "how_checked": "already in the chain: " + how.get(s, "")} for s, c in res.held]
        write_tsv(self.root / FOLDED, FOLDED_COLUMNS, folded)
        gone = {s for s, _ in res.folded} | {s for s, _ in res.held}
        held = [r for r in read_tsv(self.root / HELD, HELD_COLUMNS) if r["staged_id"] not in gone
                and r["staged_id"] not in {s for s, _ in res.holds}]
        held += [{"staged_id": s, "date": self.date, "reason": why} for s, why in res.holds]
        write_tsv(self.root / HELD, HELD_COLUMNS, sorted(held, key=lambda r: r["staged_id"]))
        # the folded lines leave their slice files
        by_file: Dict[Path, List[int]] = defaultdict(list)
        for s in gone:
            by_file[self.staged[s].path].append(self.staged[s].line)
        for path, numbers in by_file.items():
            lines = path.read_text(encoding="utf-8").split("\n")
            for n in sorted(numbers, reverse=True):
                del lines[n - 1]
            path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
            recount(path, self.root)


def recount(path: Path, root: Path) -> None:
    """A slice's meta block counts its data lines checked at the source; once lines leave for the chain it counts
    those that stay, and keeps the count as staged: "3 of 8 data lines (as staged: 20 of 29)"."""
    from .inbox import META_CHECKED, Slice
    text = path.read_text(encoding="utf-8")
    m = META_CHECKED.search(text)
    if not m:
        return
    data = [r for r in Slice(path, root).rows if r["kind"] == "D"]
    k = sum(1 for r in data if r["cells"].get("checked", "").strip("` ").lower() in ("src", "repo"))
    rest = text[m.end():]
    staged = re.match(r" data lines \(as staged: [^)]*\)", rest)
    was = staged.group(0)[len(" data lines "):] if staged else f"(as staged: {m.group(1)} of {m.group(2)})"
    tail = rest[staged.end():] if staged else (rest[len(" data lines"):] if rest.startswith(" data lines") else rest)
    new = text[:m.start()] + f"**Checked at the source:** {k} of {len(data)} data lines {was}" + tail
    path.write_text(new, encoding="utf-8", newline="\n")


def fold(root: Path, files: List[Path], date: str, write: bool = False) -> Result:
    return Folder(root, date).run(read_decisions(files), write)

"""The chain of thought in chain/ as a graph.

Look a line up, trace a conclusion back to its evidence, see what rests on a line, search the lines, list what can be
changed or built, and check that the structure holds. Nothing is generated or cached: every call reads the Markdown,
so an answer is always what the files say now.

The files are tables. A row starts with its ID: a letter for the kind of line, the link's number, a running number
(D5.3 is the third data line of link 5). The column names of each table come from its header row, so a link can add
a table without this module changing.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

CHAIN_DIR = Path(__file__).resolve().parents[2] / "chain"

# The kinds of line, in the order a link holds them.
KINDS = {
    "D": "data",        # what was measured or read, and where
    "L": "logic",       # what follows from which lines
    "C": "conclusion",  # what the link concludes, and whether it still holds
    "S": "setting",     # something that can be changed without building anything
    "B": "build",       # something that could be built, with what it rests on and what would prove it
    "O": "open item",   # data that is still missing, and what it would decide
    "M": "map",         # where the long form is: a topic, the file and section to read, what is there
}
LETTERS = "".join(KINDS)
ID = re.compile(rf"\b([{LETTERS}])(\d+)\.(\d+)\b")
RANGE = re.compile(rf"\b([{LETTERS}])(\d+)\.(\d+)–[{LETTERS}]\2\.(\d+)\b")
ROW = re.compile(rf"^\| ([{LETTERS}]\d+\.\d+) \|")
HEADER = re.compile(r"^\| ID \|")
FILE_LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")
LABELS = ("[F7]", "[8E]", "[other]", "[doc]", "[vendor]", "[report]", "[inferred]", "[lead]")

# The cell that says what a line follows from, by column name.
GROUND_COLUMNS = ("from", "rests on")
# The cell whose first words say whether a line still stands, by kind.
STATE_COLUMN = {"D": "fact", "L": "therefore", "C": "status", "S": "state", "B": "status", "O": "the missing data",
                "M": "topic"}
TEXT_COLUMN = {"D": "fact", "L": "therefore", "C": "conclusion", "S": "setting", "B": "build",
               "O": "the missing data", "M": "topic"}
# A citation: a link to a file, then the section by number ("section 3.2") or by its heading in quotes.
CITATION = re.compile(r"\]\(([^)#]+\.md)\)(?:,? (?:sections? ([0-9][0-9.]*)|\"([^\"]+)\"))?")
GONE = re.compile(r"^\W*(partly replaced|replaced|withdrawn|answered|rejected)\b", re.I)
SETTING_STATES = ("in use", "untested", "ruled out", "unknown", "not available")
BUILD_STATES = ("idea", "specified", "built", "run", "proven", "rejected")


def split_cells(line: str) -> List[str]:
    """The cells of one table row; a pipe written as \\| stays inside its cell."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]


def ids_in(text: str) -> List[str]:
    """Every line ID named in a text, in order, each once; a range like D8.3–D8.6 counts as all four."""
    spans: List[Tuple[int, str]] = []
    for m in RANGE.finditer(text):
        kind, link, first, last = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
        spans += [(m.start(), f"{kind}{link}.{n}") for n in range(first, last + 1)]
    spans += [(m.start(), m.group(0)) for m in ID.finditer(text)]
    seen, out = set(), []
    for _, i in sorted(spans, key=lambda s: s[0]):
        if i not in seen:
            seen.add(i)
            out.append(i)
    return out


def id_key(i: str) -> Tuple[int, int, int]:
    m = ID.fullmatch(i)
    return (int(m.group(2)), LETTERS.index(m.group(1)), int(m.group(3))) if m else (10 ** 6, 0, 0)


@dataclass
class Row:
    id: str
    file: str
    line: int
    columns: List[str]
    cells: Dict[str, str]
    section: str = ""

    @property
    def kind(self) -> str:
        return self.id[0]

    @property
    def link(self) -> int:
        return int(ID.fullmatch(self.id).group(2))

    @property
    def text(self) -> str:
        return self.cells.get(TEXT_COLUMN[self.kind], "") or (list(self.cells.values())[1] if len(self.cells) > 1 else "")

    @property
    def ground_cell(self) -> str:
        return next((self.cells[c] for c in GROUND_COLUMNS if c in self.cells), "")

    @property
    def grounds(self) -> List[str]:
        """The lines this one says it follows from."""
        return [i for i in ids_in(self.ground_cell) if i != self.id]

    @property
    def knowing(self) -> List[str]:
        """Grounds named together with what became of them, as in 'D8.11 (withdrawn)': the step is about the old
        line, and says so."""
        return re.findall(rf"\b([{LETTERS}]\d+\.\d+) \((?:withdrawn|replaced|partly replaced|answered|rejected)\)",
                          self.ground_cell)

    @property
    def mentions(self) -> List[str]:
        """Lines named anywhere else in the row."""
        own = set(self.grounds) | {self.id}
        rest = " ".join(v for k, v in self.cells.items() if k not in GROUND_COLUMNS and k != "id")
        return [i for i in ids_in(rest) if i not in own]

    @property
    def label(self) -> str:
        return self.cells.get("label", "")

    @property
    def tags(self) -> List[str]:
        return [t for t in LABELS if t in self.label]

    @property
    def state_cell(self) -> str:
        return self.cells.get(STATE_COLUMN[self.kind], "")

    @property
    def state(self) -> str:
        """live, or what the line's own first words say happened to it: replaced, partly replaced, withdrawn,
        answered (an open item), rejected (a build)."""
        m = GONE.match(self.state_cell)
        return m.group(1).lower() if m else "live"

    @property
    def stands(self) -> bool:
        return self.state in ("live", "partly replaced")

    @property
    def replaced_by(self) -> List[str]:
        if self.state == "live":
            return []
        head = re.split(r"\*\*|\. ", self.state_cell.lstrip("* "), maxsplit=1)[0]
        return [i for i in ids_in(head) if i != self.id]

    def as_dict(self) -> Dict:
        return {"id": self.id, "kind": KINDS[self.kind], "link": self.link, "file": self.file, "line": self.line,
                "state": self.state, "replaced_by": self.replaced_by, "grounds": self.grounds,
                "mentions": self.mentions, "cells": {k: v for k, v in self.cells.items() if k != "id"}}


@dataclass
class Link:
    number: int
    file: str
    title: str = ""
    question: str = ""
    rests_on: str = ""
    counts: Dict[str, int] = field(default_factory=dict)


class Chain:
    def __init__(self, folder: Optional[Path] = None):
        self.folder = Path(folder) if folder else CHAIN_DIR
        self.rows: Dict[str, Row] = {}
        self.links: Dict[int, Link] = {}
        self.texts: Dict[str, str] = {}
        self.parse_problems: List[str] = []
        self._users: Optional[Dict[str, List[str]]] = None
        self._read()

    # ── reading ──────────────────────────────────────────────────────────────

    def _read(self) -> None:
        for path in sorted(self.folder.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            self.texts[path.name] = text
            number = int(path.name[:2]) if path.name[:2].isdigit() else None
            link = Link(number, path.name) if number is not None else None
            columns: List[str] = []
            section = ""
            for n, line in enumerate(text.splitlines(), 1):
                if link and line.startswith("# ") and not link.title:
                    link.title = line[2:].strip()
                elif link and line.startswith("**Question.**"):
                    link.question = line[len("**Question.**"):].strip()
                elif link and line.startswith("**Rests on:**"):
                    link.rests_on = line.strip()
                if line.startswith("## "):
                    section = line[3:].strip()
                elif HEADER.match(line):
                    columns = [c.lower() for c in split_cells(line)]
                m = ROW.match(line)
                if not m:
                    continue
                cells = split_cells(line)
                if len(cells) != len(columns):
                    self.parse_problems.append(f"{path.name}:{n}: {m.group(1)} has {len(cells)} cells, its table "
                                               f"has {len(columns)} columns")
                row = Row(m.group(1), path.name, n, list(columns), dict(zip(columns, cells)), section)
                if row.id in self.rows:
                    self.parse_problems.append(f"{path.name}:{n}: {row.id} is defined twice (also "
                                               f"{self.rows[row.id].file}:{self.rows[row.id].line})")
                    continue
                self.rows[row.id] = row
                if link:
                    link.counts[row.kind] = link.counts.get(row.kind, 0) + 1
            if link:
                self.links[number] = link

    # ── the graph ────────────────────────────────────────────────────────────

    def get(self, i: str) -> Row:
        if i not in self.rows:
            raise KeyError(f"{i} is not a line of the chain (try: f7 chain find <words>)")
        return self.rows[i]

    def ordered(self, ids: Iterable[str]) -> List[str]:
        return sorted(set(ids), key=id_key)

    def users(self, i: str) -> List[str]:
        """The lines that name this one as grounds."""
        if self._users is None:
            self._users = {}
            for r in self.rows.values():
                for g in r.grounds:
                    self._users.setdefault(g, []).append(r.id)
        return self.ordered(self._users.get(i, []))

    def all_users(self, i: str) -> List[str]:
        """Everything that rests on this line, at any distance."""
        seen: Set[str] = set()
        todo = [i]
        while todo:
            for u in self.users(todo.pop()):
                if u not in seen:
                    seen.add(u)
                    todo.append(u)
        return self.ordered(seen)

    def deciders(self, i: str) -> List[str]:
        """The open items whose answer would move this line."""
        return self.ordered(r.id for r in self.rows.values()
                            if r.kind == "O" and r.stands and i in ids_in(r.cells.get("it decides", "")))

    def below(self, i: str, known_gone: bool = True) -> List[str]:
        """Every line this one rests on, at any depth. With known_gone=False, a line that a step names together
        with what became of it ('D8.11 (withdrawn)') is left out, and so is everything under it."""
        seen: Set[str] = set()
        todo = [i]
        while todo:
            r = self.rows.get(todo.pop())
            for g in (r.grounds if r else []):
                if g not in seen and (known_gone or g not in r.knowing):
                    seen.add(g)
                    todo.append(g)
        return self.ordered(seen)

    def evidence(self, i: str) -> List[Row]:
        """The data lines under a line."""
        return [self.rows[g] for g in self.below(i) if g in self.rows and g[0] == "D"]

    def firmness(self, i: str) -> Dict:
        """What a line rests on in the end: how many data lines by label, and which lines under it no longer stand."""
        data = [d for d in self.evidence(i) if d.stands]
        by = Counter(t for d in data for t in (d.tags or ["—"]))
        gone = [g for g in self.below(i, known_gone=False) if g in self.rows and not self.rows[g].stands]
        return {"data": len(data), "by_label": dict(by), "gone": gone,
                "undefined": [g for g in self.below(i) if g not in self.rows]}

    def find(self, words: List[str], kinds: str = "", link: Optional[int] = None, label: str = "",
             standing: bool = False) -> List[Row]:
        want = [w.lower() for w in words]
        out = []
        for r in self.rows.values():
            if kinds and r.kind not in kinds.upper():
                continue
            if link is not None and r.link != link:
                continue
            if label and f"[{label.strip('[]')}]".lower() not in r.label.lower():
                continue
            if standing and not r.stands:
                continue
            hay = (r.id + " " + " ".join(r.cells.values())).lower()
            if all(w in hay for w in want):
                out.append(r)
        return sorted(out, key=lambda r: id_key(r.id))

    def next_free(self, link: int) -> Dict[str, str]:
        """The next unused ID of each kind in a link."""
        top = Counter()
        for r in self.rows.values():
            if r.link == link:
                top[r.kind] = max(top[r.kind], int(ID.fullmatch(r.id).group(3)))
        return {k: f"{k}{link}.{top[k] + 1}" for k in LETTERS}

    def _headings(self, target: Path) -> List[str]:
        cache = self.__dict__.setdefault("_heading_cache", {})
        if target not in cache:
            try:
                # headings, and the bold words that open a paragraph or a list item ("**How it was checked.** ...")
                lines = target.read_text(encoding="utf-8").splitlines()
                cache[target] = ([re.sub(r"[*`]", "", l.lstrip("#").strip()) for l in lines if l.startswith("#")]
                                 + [m.group(1) for l in lines for m in [re.match(r"(?:[-*] |\d+\. )?\*\*([^*]+)\*\*", l)]
                                    if m])
            except OSError:
                cache[target] = []
        return cache[target]

    def missing_sections(self, r: Row) -> List[str]:
        """Citations in a row whose file opens and whose section is not a heading of that file."""
        out = []
        for cell in (r.cells.get("source", ""), r.cells.get("read", "")):
            for path, number, heading in CITATION.findall(cell):
                heads = self._headings(self.folder / path)
                if not heads:
                    continue
                if number and not any(re.match(rf"(\d+\.)?{re.escape(number.rstrip('.'))}(\D|$)", h) for h in heads):
                    out.append(f"{path} has no section {number}")
                if heading and not any(heading.lower() in h.lower() for h in heads):
                    out.append(f'{path} has no heading "{heading}"')
        return out

    # ── checks (the kit's tests run these too) ───────────────────────────────

    def check(self) -> List[str]:
        """Every way the structure is broken; an empty list means it holds."""
        p = list(self.parse_problems)
        names = set(self.texts)
        if "README.md" not in names:
            p.append("chain/README.md (the spine) is missing")
        numbers = sorted(self.links)
        if numbers != list(range(1, len(numbers) + 1)):
            p.append(f"link files are not numbered 1 to {len(numbers)} without a gap: {numbers}")
        spine = self.texts.get("README.md", "")
        for n, link in self.links.items():
            if not link.title.startswith(f"Link {n}:"):
                p.append(f"{link.file}: its first heading is not '# Link {n}: ...'")
            if not link.question:
                p.append(f"{link.file}: no '**Question.**' line")
            if f"]({link.file})" not in spine:
                p.append(f"README.md: the spine has no row that opens {link.file}")
        for r in self.rows.values():
            if self.links.get(r.link) is None or self.links[r.link].file != r.file:
                p.append(f"{r.file}:{r.line}: {r.id} is not in link {r.link}'s own file")
        defined = set(self.rows)
        for name, text in self.texts.items():
            for i in ids_in(text):
                if i not in defined:
                    p.append(f"{name}: {i} is named and not defined")
            for target in FILE_LINK.findall(text):
                if "://" not in target and not (self.folder / target).exists():
                    p.append(f"{name}: the link to {target} does not open")
        for r in sorted(self.rows.values(), key=lambda r: id_key(r.id)):
            where = f"{r.file}:{r.line}: {r.id}"
            if any(not v for v in r.cells.values()):
                p.append(f"{where} has an empty cell")
            if r.kind == "D":
                if not (r.label == "—" or r.tags):
                    p.append(f"{where} carries no label ({', '.join(LABELS)} or — for missing data)")
                if "source" not in r.cells:
                    p.append(f"{where} has no Source cell")
            if r.kind in "LCSB":
                if not any(c in r.cells for c in GROUND_COLUMNS):
                    if r.kind != "C":        # a Conclusions table may still be without its From column
                        p.append(f"{where} is in a table with no From or Rests on column")
                elif not r.grounds and r.ground_cell != "—":
                    p.append(f"{where} names no line it follows from (write — only where there is none, and say why "
                             f"in the row)")
            if r.kind == "S" and not any(r.cells.get("state", "").lower().startswith(s) for s in SETTING_STATES):
                p.append(f"{where}: its State does not start with one of: {', '.join(SETTING_STATES)}")
            if r.kind == "B" and not any(r.cells.get("status", "").lower().lstrip("* ").startswith(s)
                                         for s in BUILD_STATES):
                p.append(f"{where}: its Status does not start with one of: {', '.join(BUILD_STATES)}")
            if r.kind == "M" and not FILE_LINK.search(r.cells.get("read", "")):
                p.append(f"{where}: its Read cell links to no file")
            for miss in self.missing_sections(r):
                p.append(f"{where}: {miss}")
            if r.kind == "O" and r.stands and not ids_in(r.cells.get("it decides", "")):
                p.append(f"{where}: 'It decides' names no line")
            if r.state in ("replaced", "answered") and not r.replaced_by:
                p.append(f"{where} says it is {r.state} and does not say by which line")
            if r.stands:
                for g in r.grounds:
                    below = self.rows.get(g)
                    if below is not None and not below.stands and g not in r.knowing:
                        by = ", ".join(below.replaced_by) or "nothing"
                        p.append(f"{where} still rests on {g}, which is {below.state} (replaced by: {by}); name "
                                 f"the line that replaced it, or write '{g} ({below.state})' if the step is about "
                                 f"the old line")
            if r.id in self.below(r.id):
                p.append(f"{where} rests on itself")
        return p


# ── text for the command line ────────────────────────────────────────────────

def shorten(text: str, width: int) -> str:
    text = " ".join(text.split())
    return text if width <= 0 or len(text) <= width else text[:width - 1].rstrip() + "…"


def one_line(r: Row, width: int = 170) -> str:
    """ID, label or state, grounds, text: one line."""
    bits = [r.id]
    if r.kind == "D" and r.label:
        bits.append(r.label)
    if r.kind in "CSB" and r.state == "live":
        bits.append("[" + shorten(re.split(r"[:.;(]", r.state_cell.replace("**", ""), maxsplit=1)[0], 28) + "]")
    if not r.stands:
        bits.append("[" + r.state.upper() + (" by " + ", ".join(r.replaced_by) if r.replaced_by else "") + "]")
    if r.grounds:
        bits.append("from " + ", ".join(r.grounds) + ":")
    return " ".join(bits) + " " + shorten(r.text, width)


def render_show(chain: Chain, ids: List[str]) -> str:
    out = []
    for i in ids:
        r = chain.get(i)
        out.append(f"{r.id}  {KINDS[r.kind]}  chain/{r.file}:{r.line}  ({r.state}"
                   + (": see " + ", ".join(r.replaced_by) if r.replaced_by else "") + ")")
        for col in r.columns[1:]:
            out.append(f"  {col.capitalize()}: {r.cells.get(col, '')}")
        users = chain.users(i)
        if users:
            out.append(f"  Named as grounds by: {', '.join(users)}")
        every = chain.all_users(i)
        if len(every) > len(users):
            out.append(f"  Rests on it in all: {len(every)} lines (f7 chain uses {i})")
        dec = chain.deciders(i)
        if dec:
            out.append(f"  Open items that would move it: {', '.join(dec)}")
        out.append("")
    return "\n".join(out).rstrip()


def render_trace(chain: Chain, i: str, depth: int = 0, width: int = 170) -> str:
    """A line and, indented under it, everything it rests on, down to the data."""
    out: List[str] = []
    seen: Set[str] = set()

    def walk(j: str, level: int) -> None:
        pad = "  " * level
        r = chain.rows.get(j)
        if r is None:
            out.append(f"{pad}{j} (not defined)")
            return
        if j in seen:
            out.append(f"{pad}{j} (shown above)")
            return
        seen.add(j)
        out.append(pad + one_line(r, width))
        if depth and level + 1 >= depth:
            return
        for g in r.grounds:
            walk(g, level + 1)

    chain.get(i)
    walk(i, 0)
    f = chain.firmness(i)
    order = [t for t in LABELS if t in f["by_label"]] + (["—"] if "—" in f["by_label"] else [])
    summary = ", ".join(f"{f['by_label'][t]} {t}" for t in order) or "no data line"
    out.append("")
    out.append(f"Rests on {f['data']} data lines: {summary}.")
    if f["gone"]:
        out.append("Lines under it that no longer stand: " + ", ".join(f["gone"]) + ".")
    dec = chain.deciders(i)
    if dec:
        out.append("Open items that would move it: " + ", ".join(dec) + ".")
    return "\n".join(out)


def render_uses(chain: Chain, i: str, direct: bool = False, width: int = 150) -> str:
    r = chain.get(i)
    out = [one_line(r, width), ""]
    users = chain.users(i)
    every = users if direct else chain.all_users(i)
    if not every:
        out.append("No line names it as grounds.")
    else:
        out.append(("Lines that name it as grounds:" if direct else
                    "Everything that rests on it (if this line changes, redo these in this order):"))
        for u in every:
            mark = "" if direct or u in users else "  "
            out.append("  " + mark + one_line(chain.rows[u], width))
    named = [x.id for x in chain.rows.values() if i in x.mentions]
    if named:
        out.append("")
        out.append("Also named, not as grounds, in: " + ", ".join(chain.ordered(named)))
    moved = chain.ordered(d for u in [i] + every for d in chain.deciders(u))
    if moved:
        out.append("Open items that would move it or what rests on it: " + ", ".join(moved))
    return "\n".join(out)


def render_list(chain: Chain) -> str:
    out = []
    for n in sorted(chain.links):
        link = chain.links[n]
        counts = " ".join(f"{k}{link.counts[k]}" for k in LETTERS if link.counts.get(k))
        out.append(f"{link.title}  [{counts}]  chain/{link.file}")
        if link.question:
            out.append("    " + shorten(link.question, 200))
    total = Counter(r.kind for r in chain.rows.values())
    out.append("")
    out.append("Lines: " + ", ".join(f"{total[k]} {KINDS[k]}" for k in LETTERS if total[k]) + ".")
    return "\n".join(out)


def render_rows(rows: List[Row], width: int = 170) -> str:
    return "\n".join(one_line(r, width) for r in rows) or "Nothing matches."


def render_open(chain: Chain, width: int = 170) -> str:
    out = []
    for r in sorted((r for r in chain.rows.values() if r.kind == "O"), key=lambda r: id_key(r.id)):
        if not r.stands:
            continue
        out.append(f"{r.id} {shorten(r.text, width)}")
        out.append(f"    how: {shorten(r.cells.get('how to get it', ''), width)}")
        out.append(f"    decides: {shorten(r.cells.get('it decides', ''), width)}")
    return "\n".join(out) or "No open item."


def weak(chain: Chain) -> List[Tuple[Row, str]]:
    """Standing conclusions, settings and builds that rest on nothing measured on a Fold 7, on a line that no
    longer stands, or on no data line at all."""
    out = []
    for r in sorted(chain.rows.values(), key=lambda r: id_key(r.id)):
        if r.kind not in "CSB" or not r.stands:
            continue
        f = chain.firmness(r.id)
        if f["gone"]:
            out.append((r, "rests on lines that no longer stand: " + ", ".join(f["gone"])))
        elif not f["data"]:
            out.append((r, "no data line under it"))
        elif "[F7]" not in f["by_label"]:
            out.append((r, "nothing under it was measured on a Fold 7 ("
                        + ", ".join(f"{v} {k}" for k, v in f["by_label"].items()) + ")"))
    return out


def export(chain: Chain) -> str:
    return json.dumps({
        "links": [{"number": l.number, "file": "chain/" + l.file, "title": l.title, "question": l.question,
                   "counts": l.counts} for _, l in sorted(chain.links.items())],
        "lines": [chain.rows[i].as_dict() for i in sorted(chain.rows, key=id_key)],
    }, ensure_ascii=False, indent=1)

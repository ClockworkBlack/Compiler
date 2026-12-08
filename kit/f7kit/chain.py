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
import math
import os
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

from . import search as wordsearch

REPO_DIR = Path(__file__).resolve().parents[2]
CHAIN_DIR = REPO_DIR / "chain"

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
# A link's pages: 05-heat.md is link 5's first page, 05-heat.2.md its second. IDs stay D5.n on every page; the
# head page opens each continuation page and the spine opens the head page.
PAGE = re.compile(r"^(\d\d)-([^.]+?)(?:\.(\d+))?\.md$")
FILE_LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")
LABELS = ("[F7]", "[F7-other]", "[8E]", "[other]", "[doc]", "[vendor]", "[report]", "[inferred]", "[lead]")
# [F7] the owner's phone only; [F7-other] another person's Fold 7, named; [8E] another 8 Elite device, not a Fold 7
# (the owner's rule, 5 Dec 2026). Only [F7] counts as measured on this phone.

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
# A later line's mark goes at the head of a row's state cell, as `chain fold` writes it ("**Replaced by B5.4.** Was:
# "idea: ..."): a setting's State and a build's Status are checked on the words the row was written with.
MARK_HEAD = re.compile(r'^\*\*(?:Replaced by|Partly replaced by|Answered by|Withdrawn by) [^*]+\*\*\s*(?:Was:\s*")?')
SETTING_STATES = ("in use", "untested", "ruled out", "unknown", "not available")
BUILD_STATES = ("idea", "specified", "built", "run", "proven", "rejected")
# A "no" keeps its way back: these rows must say "reopen if ..." somewhere.
NO_STATES = {"S": ("ruled out", "not available"), "B": ("rejected",)}
# Labels that mean the line was measured on this phone or read in source code; anything else is an assumption
# when a conclusion about this phone rests on it.
FIRM_LABELS = ("[F7]", "[doc]")

# Pages outside chain/ that restate its lines. An ID they name must be a line of the chain, and a line that no
# longer stands must be named with its successor, or with what became of it, on the same line of text.
OUTSIDE_STRICT = ("CLAUDE.md", "README.md", "research/STATE.md", "research/README.md")
# STATE.md continues on topic pages beside it (research/STATE.fixes.md, research/STATE.open-items.md, ...): STATE.md is
# loaded into every session and keeps a summary of each, the topic page is read on demand and holds the detail. They
# restate lines as STATE.md does, so the same checks hold, and STATE.md must open each.
STATE_FILE = "research/STATE.md"
STATE_PAGES = "STATE.*.md"
STATE_PAGE_BUDGET = 56 * 1024
# Where `uses` also looks for a line's ID: every page or file that may restate a line (not the tests' fixtures).
OUTSIDE_GLOBS = ("*.md", "research/**/*.md", "kit/**/*.md", "kit/**/*.json", "kit/**/*.py", "banana/**/*.md",
                 "templates/**/*.json")
# Bytes. A link page longer than this continues on its next page. 56 KB of link text is about 18,000 tokens, so a
# whole page still fits in one read (raised from 48 KB on 3 Dec 2026, when the source check and the desk reads filled
# the links).
LINK_BUDGET = 56 * 1024
# A page's lines are marked and re-grounded after the page is full ("Replaced by", "Refined by", a ground that changes),
# and a line never moves to another page, so each link page keeps a reserve above its budget for those marks and edits
# alone. New rows and new prose stay inside the budget: `chain fold` writes rows only up to the budget less its margin,
# and `chain plan` shows a page past its budget as using its reserve. `chain check` fails a page past both.
LINK_RESERVE = 4 * 1024
# The spine is loaded into every session, and it grows only when a link is added: its budget is a base for its prose
# plus an allowance a link, so each new link brings its own room, and no row of the spine's table may pass
# SPINE_ROW_MAX (a row says the thought, because and therefore in short; the link's page says the rest). At 19 links
# this is 14,352 bytes, the 14 KB the spine had before 5 Dec 2026.
SPINE = "README.md"
SPINE_BASE = 6 * 1024
SPINE_PER_LINK = 432
SPINE_ROW_MAX = 640
SPINE_ROW = re.compile(r"^\| \[\d+\. ")
# Links 21-45 held a second line of work of 4-6 Dec 2026, merged on 6 Dec. Their lines moved into the topic links
# 1-20 that day (handoff/2026-12-06-merge/PLAN.md, step 3; the pages are in handoff/2026-12-06-merge/retired-links/),
# and no new line goes into them: `chain fold` refuses them, and the queue guesses no section into them, so they
# have no LINK_WORDS. Their numbers are never used again: the next new link is 46.
RETIRED_LINKS = frozenset(range(21, 46))
# Where the lines of retired links (and renamed staged IDs) went: old ID, new ID(s), date, where, why.
RENUMBERED = "chain-inbox/RENUMBERED.tsv"


def unmarked(cell: str) -> str:
    """A state cell without the mark a later line put at its head (MARK_HEAD)."""
    m = MARK_HEAD.match(cell)
    return cell[m.end():] if m else cell


def spine_budget(links: int) -> int:
    """Bytes the spine may take when the chain has this many links."""
    return SPINE_BASE + SPINE_PER_LINK * links
# A link's first page opens its other pages in a '## Pages' table. That table is not counted against the page's
# budget: a page is full when its lines fill it, and a full page must still be able to open its second page
# (on 4 Dec 2026 thirteen first pages had under 100 bytes left). The table has a small budget of its own, which
# grows with the link: a heading, then one row a page (its link and its Holds cell), so a link may take any number of
# pages. Each row's Holds cell is written by the kit (Chain.holds), never by hand: `chain page --write` rewrites them.
PAGES_HEADING = "## Pages"
PAGES_BASE = 256
PAGES_ROW = 224
PAGE_ROW = re.compile(r"^\| \[(\d+)\]\(([^)]+)\) \| (.*) \|$")
NO_LINES = "no lines yet"


def pages_budget(pages: int) -> int:
    """Bytes a first page's Pages table may take when its link has this many pages (the first page included)."""
    return PAGES_BASE + PAGES_ROW * max(0, pages - 1)
# STATE.md is loaded into every session as well; its history tables live in research/STALE-FIXED.md.
OUTSIDE_BUDGETS: Dict[str, int] = {"research/STATE.md": 32 * 1024}
# How much a word counts in each cell when `find` ranks lines: a line's own text most, the cells that say where it
# comes from least. Its own ID counts most of all, so `find D5.3` puts D5.3 first.
SEARCH_MAIN = {"M": ("topic", "what is there"), "O": ("the missing data", "it decides")}
SEARCH_WHERE = ("label", "source", "from", "rests on", "read")
SEARCH_WEIGHTS = {"id": 3.0, "main": 1.0, "other": 0.6, "where": 0.3}
# A line's search score is raised by this share of log(1 + the lines that name it as grounds), so that between
# near-equal matches the line other reasoning rests on comes first. Set on 7 Dec 2026 against the recall benchmark
# (chain/exam/grading/recall.json): 0.05 to 0.08 reached 47 of 52 cases and every required one; 0 and 0.04 missed
# R23 ('flickering'), 0.1 lost R27.
SEARCH_RESTING = 0.06
INBOX = "chain-inbox"
STAGED_MAIN = ("data", "fact", "what follows", "logic", "therefore", "conclusion", "the missing data", "setting",
               "build", "topic")


def page_of(name: str) -> Tuple[Optional[int], int]:
    """(link number, page number) of a chain file name; (None, 1) for a page that is not a link's."""
    m = PAGE.match(name)
    if not m:
        return None, 1
    return int(m.group(1)), int(m.group(3) or 1)


def page_key(name: str):
    """Sort order of the chain's files: the spine and other pages first, then each link's pages in order."""
    number, page = page_of(name)
    return (0, 0, name) if number is None else (1, number, page)


def next_page_name(name: str) -> str:
    """The file name of the page after this one: 05-heat.md -> 05-heat.2.md, 05-heat.2.md -> 05-heat.3.md."""
    m = PAGE.match(name)
    if not m:
        return name
    return f"{m.group(1)}-{m.group(2)}.{int(m.group(3) or 1) + 1}.md"


def pages_section(text: str) -> str:
    """A page's '## Pages' section, from its heading to the next '## ' heading (or the end); '' when it has none."""
    lines = text.splitlines(keepends=True)
    start = next((i for i, l in enumerate(lines) if l.rstrip() == PAGES_HEADING), None)
    if start is None:
        return ""
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "".join(lines[start:end])


def counted_bytes(name: str, text: str) -> int:
    """The bytes of a chain page that count against its budget: all of it, less a first page's Pages table."""
    size = len(text.encode("utf-8"))
    number, page = page_of(name)
    if number is not None and page == 1:
        size -= len(pages_section(text).encode("utf-8"))
    return size


def split_cells(line: str) -> List[str]:
    """The cells of one table row; a pipe written as \\| stays inside its cell."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]


def moved_lines(root: Optional[Path]) -> Dict[str, Dict[str, object]]:
    """Chain lines that live on under another ID, read from chain-inbox/RENUMBERED.tsv (the merge of 6 Dec 2026 moved
    the lines of links 21-45 into links 1-20): old ID -> {"new": the line or lines it became, "date", "why"}. The
    staged IDs the file also renames are left out."""
    path = Path(root or REPO_DIR) / RENUMBERED
    out: Dict[str, Dict[str, object]] = {}
    if not path.is_file():
        return out
    lines = path.read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t") if lines else []
    for line in lines[1:]:
        cells = dict(zip(head, line.split("\t")))
        old = cells.get("old_id", "")
        if ID.fullmatch(old):
            out[old] = {"new": [x.strip() for x in cells.get("new_id", "").split(",") if x.strip()],
                        "date": cells.get("date", ""), "why": cells.get("why", "")}
    return out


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


# Digits a fold leaves behind when it cuts a mark out of a cell ("stand.344. Refines", "granularity 2.348.362.371."):
# a word or a closing mark followed by .NN(N) groups and a full stop, or a single digit followed by
# three or more .NNN groups. A version (1.3.284, 0.800.39), a decimal (0.75) or a patch number after a space
# (" .64") does not match.
STRAY_DIGITS = re.compile(r"(?<=[A-Za-z)`'\"])\.\d{2,3}(?:\.\d{2,3})*\.(?=\s|$)|(?<![\w.])\d\.\d{2,3}(?:\.\d{2,3}){2,}\.(?=\s|$)")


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

    def search_fields(self) -> List[Tuple[str, float]]:
        """The row's cells as (text, weight) for the word search."""
        main = SEARCH_MAIN.get(self.kind, ()) + (TEXT_COLUMN[self.kind],)
        out = [(self.id, SEARCH_WEIGHTS["id"])]
        for col in self.columns[1:]:
            part = "main" if col in main else "where" if col in SEARCH_WHERE else "other"
            out.append((self.cells.get(col, ""), SEARCH_WEIGHTS[part]))
        return out

    def as_dict(self) -> Dict:
        return {"id": self.id, "kind": KINDS[self.kind], "link": self.link, "file": self.file, "line": self.line,
                "state": self.state, "replaced_by": self.replaced_by, "grounds": self.grounds,
                "mentions": self.mentions, "cells": {k: v for k, v in self.cells.items() if k != "id"}}


@dataclass
class Link:
    number: int
    file: str                                   # the head page
    title: str = ""
    question: str = ""
    rests_on: str = ""
    counts: Dict[str, int] = field(default_factory=dict)
    pages: List[str] = field(default_factory=list)      # every page, the head page first


@dataclass
class Staged:
    """A line staged in chain-inbox/ for the chain: not part of it until it is read at its source and folded in."""
    id: str
    file: str          # relative to the repository
    line: int
    cells: Dict[str, str]

    @property
    def main(self) -> str:
        """The column that says what the line says: by its name where the inbox's tables use one of the usual
        names, else the longest cell."""
        cols = [k for k in self.cells if k != "id"]
        named = [k for k in STAGED_MAIN if k in self.cells]
        return named[0] if named else max(cols, key=lambda k: len(self.cells[k]), default="")

    @property
    def text(self) -> str:
        return self.cells.get(self.main, "")

    def search_fields(self) -> List[Tuple[str, float]]:
        out = [(self.id, SEARCH_WEIGHTS["id"])]
        main = self.main
        for col, cell in self.cells.items():
            if col != "id":
                part = "main" if col == main else "where" if col in SEARCH_WHERE + ("belongs to",) else "other"
                out.append((cell, SEARCH_WEIGHTS[part]))
        return out

    def as_dict(self) -> Dict:
        return {"id": self.id, "staged": True, "file": self.file, "line": self.line,
                "cells": {k: v for k, v in self.cells.items() if k != "id"}}


@dataclass
class Found:
    """What a search found. rows: the chain's lines, best first: those that hold every word, standing lines before
    the lines that no longer stand, then those that miss one word; or, when no line holds every word, the closest.
    every_word: whether the first rows hold every word. held: how many of the words each row holds. units: the words
    as searched, with their forms. staged: inbox lines that hold every word, best first."""
    rows: List[Row]
    every_word: bool = True
    scores: Dict[str, float] = field(default_factory=dict)
    held: Dict[str, int] = field(default_factory=dict)
    units: List[wordsearch.Unit] = field(default_factory=list)
    staged: List[Staged] = field(default_factory=list)

    def notes(self) -> List[str]:
        return [n for n in (u.note() for u in self.units) if n]


class Chain:
    def __init__(self, folder: Optional[Path] = None, root: Optional[Path] = None):
        """folder: the chain's Markdown (default: the repository's chain/). root: the tree whose other pages may
        restate its lines (default: the repository, when folder is the repository's chain/; otherwise none)."""
        self.folder = Path(folder) if folder else CHAIN_DIR
        self.root = Path(root) if root else (REPO_DIR if folder is None else None)
        self.rows: Dict[str, Row] = {}
        self.links: Dict[int, Link] = {}
        self.texts: Dict[str, str] = {}
        self.parse_problems: List[str] = []
        self._users: Optional[Dict[str, List[str]]] = None
        self._outside: Optional[Dict[str, List[Tuple[str, int]]]] = None
        self._index: Optional[wordsearch.Index] = None
        self._staged: Optional[List[Staged]] = None
        self._staged_index: Optional[wordsearch.Index] = None
        self._read()

    # ── reading ──────────────────────────────────────────────────────────────

    def _read(self) -> None:
        for path in sorted(self.folder.glob("*.md"), key=lambda p: page_key(p.name)):
            text = path.read_text(encoding="utf-8")
            self.texts[path.name] = text
            number, page = page_of(path.name)
            link = None
            if number is not None:
                if page == 1 or number not in self.links:
                    link = Link(number, path.name)
                    if page != 1:
                        self.parse_problems.append(f"{path.name}: page {page} of link {number}, whose first page "
                                                   f"is missing")
                else:
                    link = self.links[number]
                link.pages.append(path.name)
            columns: List[str] = []
            section = ""
            for n, line in enumerate(text.splitlines(), 1):
                if link and line.startswith("# ") and not link.title and page == 1:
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

    def _pool(self, kinds: str = "", link: Optional[int] = None, label: str = "", standing: bool = False) -> List[Row]:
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
            out.append(r)
        return out

    def search(self, words: Sequence[str], kinds: str = "", link: Optional[int] = None, label: str = "",
               standing: bool = False, exact: bool = False, inbox: bool = True) -> Found:
        """The lines that hold every word, best first, standing lines before the rest (f7kit/search.py says how a word
        matches; a line that other lines name as grounds is raised a little, SEARCH_RESTING); then the lines that miss
        one word. When none holds every word, the lines that hold the most words
        first. exact: the search until 5 Dec 2026, every word as written, in ID order. inbox: also the staged lines
        of chain-inbox/ that hold every word."""
        pool = self._pool(kinds, link, label, standing)
        if exact or not any(wordsearch.words(w) for w in words):
            rows = [r for r in pool if wordsearch.substring_match(r.id + " " + " ".join(r.cells.values()), words)]
            return Found(sorted(rows, key=lambda r: id_key(r.id)))
        units = wordsearch.parse(list(words))
        if self._index is None:
            self._index = wordsearch.Index((r.id, r.search_fields()) for r in self.rows.values())
        hits = self._index.search(units, (r.id for r in pool))
        self.users("")                      # builds the map of lines that name each line as grounds
        for h in hits:
            h.score *= 1 + SEARCH_RESTING * math.log1p(len(self._users.get(h.key, ())))
        full = [h for h in hits if h.matched == h.units]
        # With lines that hold every word, the lines that miss one word follow them (a line can say 'fault' where the
        # reader typed 'bug'); with none, every line that holds any word, those that hold the most first.
        chosen = [h for h in hits if h.matched >= len(units) - 1] if full else hits
        chosen.sort(key=lambda h: (-h.matched, 0 if self.rows[h.key].stands else 1, -h.score, id_key(h.key)))
        found = Found([self.rows[h.key] for h in chosen], bool(full) or not hits,
                      {h.key: h.score for h in chosen}, {h.key: h.matched for h in chosen}, units)
        if inbox and not (kinds or link is not None or label):
            found.staged = self.search_staged(units)
        return found

    def find(self, words: List[str], kinds: str = "", link: Optional[int] = None, label: str = "",
             standing: bool = False, exact: bool = False) -> List[Row]:
        """The rows of search(), without the staged lines."""
        return self.search(words, kinds, link, label, standing, exact, inbox=False).rows

    def staged(self) -> List[Staged]:
        """Every line staged in chain-inbox/ (the files chain audit checks); none for a chain outside a repository.
        The judge's pages and the rejected lines' pages quote staged IDs in their tables, and a row that only names a
        line defined elsewhere defines none: neither is a staged line."""
        if self._staged is None:
            self._staged = []
            folder = (self.root / INBOX) if self.root else None
            if folder is not None and folder.is_dir():
                from .prep import JUDGE, defining_rows  # prep reads this module: import it only when it is needed
                for path in sorted(folder.rglob("*.md"), key=lambda p: p.parts):
                    if path.name in ("CHAIN-INDEX.md", "AUDIT.md") or path == folder / "README.md" \
                            or path.relative_to(folder).parts[0] in (JUDGE, "rejected-data"):
                        continue
                    rel = path.relative_to(self.root).as_posix()
                    # prep's "defines" flag (does the row define its ID, or name one defined elsewhere) is not a cell
                    self._staged += [Staged(cells.get("id", ""), rel, n,
                                            {k: v for k, v in cells.items() if k != "defines"})
                                     for n, cells in defining_rows(path)]
        return self._staged

    def search_staged(self, units: List[wordsearch.Unit]) -> List[Staged]:
        lines = {s.id + "@" + s.file: s for s in self.staged()}
        if not lines:
            return []
        if self._staged_index is None:
            self._staged_index = wordsearch.Index((k, s.search_fields()) for k, s in lines.items())
        hits = [h for h in self._staged_index.search(units) if h.matched == h.units]
        hits.sort(key=lambda h: (-h.score, h.key))
        return [lines[h.key] for h in hits]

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

    def citations(self, r: Row) -> List[Tuple[str, str, str]]:
        """Every file a row's Source or Read cell links to, as (path from chain/, section number, heading)."""
        out: List[Tuple[str, str, str]] = []
        for cell in (r.cells.get("source", ""), r.cells.get("read", "")):
            cited = CITATION.findall(cell)
            out += cited
            out += [(t, "", "") for t in FILE_LINK.findall(cell)
                     if "://" not in t and t not in {c[0] for c in cited}]
        return out

    def shown_path(self, path: str) -> str:
        """A path from chain/, as the repository names it (with forward slashes on every system)."""
        full = os.path.normpath(str(self.folder / path))
        base = str(self.root) if self.root else str(self.folder)
        shown = os.path.relpath(full, base) if full.startswith(base.rstrip(os.sep) + os.sep) else full
        return shown.replace(os.sep, "/")

    def citing(self, path: str, section: str = "") -> List[Row]:
        """The lines whose Source or Read cell links to a file whose path ends with (or holds) `path`; with a
        section, only those that cite that section."""
        want = path.strip("/").replace("\\", "/")
        out = []
        for r in self.rows.values():
            for target, number, heading in self.citations(r):
                shown = self.shown_path(target).replace("\\", "/")
                if not (shown.endswith(want) or want in shown):
                    continue
                if section and not (number.rstrip(".") == section.rstrip(".")
                                    or number.startswith(section.rstrip(".") + ".")
                                    or (heading and section.lower() in heading.lower())):
                    continue
                out.append(r)
                break
        return sorted(out, key=lambda r: id_key(r.id))

    # ── pages outside the chain that restate its lines ───────────────────────

    def outside_files(self) -> List[Path]:
        if not self.root:
            return []
        found: Set[Path] = set()
        for pattern in OUTSIDE_GLOBS:
            for p in self.root.glob(pattern):
                parts = p.relative_to(self.root).parts
                if (p.is_file() and p.name not in ("CHAIN-INDEX.md", "CHAIN-QUEUE.json") and not (len(parts) > 1 and parts[0] == "kit" and parts[1] == "tests")
                        and p.resolve() != Path(__file__).resolve() and self.folder.resolve() not in p.resolve().parents
                        and ".git" not in parts):
                    found.add(p)
        return sorted(found)

    def outside_mentions(self) -> Dict[str, List[Tuple[str, int]]]:
        """For each line ID named outside chain/: the files and line numbers that name it."""
        if self._outside is None:
            self._outside = {}
            for p in self.outside_files():
                try:
                    text = p.read_text(encoding="utf-8")
                except (OSError, UnicodeDecodeError):
                    continue
                if not ID.search(text):
                    continue
                name = p.relative_to(self.root).as_posix()
                for n, line in enumerate(text.splitlines(), 1):
                    for i in ids_in(line):
                        if i in self.rows:
                            self._outside.setdefault(i, []).append((name, n))
        return self._outside

    def outside_problems(self) -> List[str]:
        """The pages that restate lines (OUTSIDE_STRICT): every ID they name is a line of the chain, and a line that
        no longer stands is named with its successor, or with what became of it, on the same line of text."""
        p: List[str] = []
        if not self.root:
            return p
        for name in OUTSIDE_STRICT + tuple(self.state_pages()):
            path = self.root / name
            if not path.is_file():
                continue
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                named = ids_in(line)
                for i in named:
                    r = self.rows.get(i)
                    if r is None:
                        p.append(f"{name}:{n}: names {i}, which is not a line of the chain")
                    elif (not r.stands and not set(r.replaced_by) & set(named)
                          and not re.search(r"\b(replaced|withdrawn|answered|rejected|overturned)\b", line, re.I)):
                        p.append(f"{name}:{n}: names {i}, which is {r.state}"
                                 + (f" (by {', '.join(r.replaced_by)})" if r.replaced_by else "")
                                 + "; name the line that stands now, or say what became of it")
        # The text as a session reads it, as for the links: a Windows checkout's CR LF line ends do not count.
        for r in self.outside_room():
            if r["free"] >= 0:
                continue
            if r["file"] in OUTSIDE_BUDGETS:
                p.append(f"{r['file']} is {r['bytes']:,} bytes; its budget is {r['budget']:,} (it is loaded into every "
                         f"session: move detail to one of its topic pages, research/{STATE_PAGES}, or a report)")
            else:
                p.append(f"{r['file']} is {r['bytes']:,} bytes; its budget is {r['budget']:,} (move detail to a report, "
                         f"or a topic to a new page research/STATE.<topic>.md that STATE.md opens)")
        state = self.root / STATE_FILE
        if state.is_file():
            opens = state.read_text(encoding="utf-8")
            for name in self.state_pages():
                if f"]({name.split('/', 1)[1]})" not in opens:
                    p.append(f"{STATE_FILE}: does not open its topic page {name}; link it beside the summary it details")
        return p

    def unmapped_folders(self) -> List[str]:
        """Folders of research/ that no line of the chain links into."""
        if not self.root or not (self.root / "research").is_dir():
            return []
        linked: Set[str] = set()
        for text in self.texts.values():
            for target in FILE_LINK.findall(text):
                if "://" not in target:
                    linked.add(self.shown_path(target).replace("\\", "/"))
        out = []
        for d in sorted(p for p in (self.root / "research").iterdir() if p.is_dir()):
            rel = str(d.relative_to(self.root)).replace("\\", "/")
            if not any(t == rel or t.startswith(rel + "/") for t in linked):
                out.append(rel)
        return out

    def room(self) -> List[Dict]:
        """Each budgeted page of the chain: its bytes, its budget and what is left (the spine, every link page)."""
        out = []
        for name in sorted(self.texts, key=page_key):
            limit = self.budget(name)
            if not limit:
                continue
            size = counted_bytes(name, self.texts[name])
            number, page = page_of(name)
            out.append({"file": name, "link": number, "page": page, "bytes": size, "budget": limit,
                        "free": limit - size})
        return out

    def budget(self, name: str) -> int:
        """A chain page's budget in bytes: the spine's grows with the links, every link page has LINK_BUDGET; 0 for
        a page with none."""
        if name == SPINE:
            return spine_budget(len(self.links))
        return LINK_BUDGET if page_of(name)[0] is not None else 0

    def state_pages(self) -> List[str]:
        """STATE.md's topic pages, as paths from the repository's root."""
        if not self.root or not (self.root / "research").is_dir():
            return []
        return sorted(f"research/{p.name}" for p in (self.root / "research").glob(STATE_PAGES))

    def outside_room(self) -> List[Dict]:
        """STATE.md and its topic pages: their bytes, their budget and what is left."""
        out = []
        for name, limit in list(OUTSIDE_BUDGETS.items()) + [(n, STATE_PAGE_BUDGET) for n in self.state_pages()]:
            path = self.root / name if self.root else None
            if path and path.is_file():
                size = len(path.read_text(encoding="utf-8").encode("utf-8"))
                out.append({"file": name, "bytes": size, "budget": limit, "free": limit - size})
        return out

    # ── pages ────────────────────────────────────────────────────────────────

    def page_rows(self, name: str) -> List[Row]:
        """The lines written on one page, in ID order."""
        return sorted((r for r in self.rows.values() if r.file == name), key=lambda r: id_key(r.id))

    def holds(self, name: str) -> str:
        """What a page holds, in short: 'D5.1–D5.55 · L5.1–L5.28' (first and last ID of each kind; 'no lines')."""
        spans = []
        for kind in LETTERS:
            ids = [r.id for r in self.page_rows(name) if r.kind == kind]
            if ids:
                spans.append(ids[0] if len(ids) == 1 else f"{ids[0]}–{ids[-1]}")
        return " · ".join(spans) or "no lines"

    def holds_cell(self, name: str) -> str:
        """The Holds cell of a page's row in its link's Pages table."""
        return self.holds(name) if self.page_rows(name) else NO_LINES

    def stale_holds(self, link: int) -> List[Tuple[str, str, str]]:
        """Rows of a link's Pages table whose Holds cell is not what the page holds: (page, cell, what it holds)."""
        out = []
        for line in pages_section(self.texts.get(self.links[link].file, "")).splitlines():
            m = PAGE_ROW.match(line)
            if m and m.group(2) in self.texts and m.group(3) != self.holds_cell(m.group(2)):
                out.append((m.group(2), m.group(3), self.holds_cell(m.group(2))))
        return out

    def synced_head(self, link: int, head: Optional[str] = None) -> str:
        """A link's first page with every Holds cell of its Pages table rewritten from its pages."""
        head = self.texts[self.links[link].file] if head is None else head
        old = pages_section(head)
        if not old:
            return head
        rows = [(lambda m: f"| [{m.group(1)}]({m.group(2)}) | {self.holds_cell(m.group(2))} |"
                 if m and m.group(2) in self.texts else line)(PAGE_ROW.match(line)) for line in old.split("\n")]
        return head.replace(old, "\n".join(rows), 1)

    def sync_pages(self) -> List[str]:
        """Rewrite every Pages table's Holds cells on disk; the first pages it changed."""
        changed = []
        for n, l in sorted(self.links.items()):
            text = self.synced_head(n)
            if text != self.texts[l.file]:
                (self.folder / l.file).write_text(text, encoding="utf-8", newline="\n")
                self.texts[l.file] = text
                changed.append(l.file)
        return changed

    def new_page(self, link: int) -> Dict[str, str]:
        """The next page of a link, not written: its file name and text, and the first page's text with the new
        page in its Pages table. The new page carries the first page's ID tables with no lines in them, so a
        line can be added under the columns its kind has in this link. Raises ValueError when the link's last
        page has no line yet (use that page first)."""
        l = self.links[link]
        last = l.pages[-1]
        if len(l.pages) > 1 and not self.page_rows(last):
            raise ValueError(f"link {link}'s last page ({last}) has no line yet: use it before opening another")
        name = next_page_name(last)
        number = page_of(name)[1]
        head = self.synced_head(link)
        title = l.title.split(":", 1)[1].strip() if ":" in l.title else l.title
        out = [f"# Link {link}, page {number}: {title}, continued", "",
               f"Page {number} of [link {link}]({l.file}), whose first page holds the question, what the link "
               f"rests on and the earlier lines. Lines here continue link {link}'s numbering (`python3 kit/f7.py "
               f"chain next {link}` gives the next free IDs) and are never moved to another page.", ""]
        lines = head.splitlines()
        section = ""
        for i, line in enumerate(lines):
            if line.startswith("## "):
                section = line
            elif HEADER.match(line) and section and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
                out += [section, "", line, lines[i + 1], ""]
                section = ""
        row = f"| [{number}]({name}) | {NO_LINES} |"
        if pages_section(head):
            old = pages_section(head)
            kept = old.rstrip("\n").split("\n")
            at = max(i for i, x in enumerate(kept) if x.startswith("|"))
            new = "\n".join(kept[:at + 1] + [row] + kept[at + 1:]) + old[len(old.rstrip("\n")):]
            head_text = head.replace(old, new, 1)
        else:
            table = "\n".join([PAGES_HEADING, "", "| Page | Holds |", "|---|---|", row, "", ""])
            at = head.find("\n## ")
            head_text = head.rstrip("\n") + "\n\n" + table.rstrip("\n") + "\n" if at < 0 \
                else head[:at + 1] + table + head[at + 1:]
        return {"file": name, "text": "\n".join(out), "head": l.file, "head_text": head_text}

    def write_page(self, link: int) -> str:
        """Open a link's next page on disk and add it to the first page's Pages table; its file name."""
        page = self.new_page(link)
        (self.folder / page["file"]).write_text(page["text"], encoding="utf-8", newline="\n")
        (self.folder / page["head"]).write_text(page["head_text"], encoding="utf-8", newline="\n")
        return page["file"]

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
            head = self.texts.get(link.file, "")
            for page in link.pages[1:]:
                number = page_of(page)[1]
                first = next((l for l in self.texts[page].splitlines() if l.startswith("# ")), "")
                if not first.startswith(f"# Link {n}, page {number}:"):
                    p.append(f"{page}: its first heading is not '# Link {n}, page {number}: ...'")
                if f"]({page})" not in head:
                    p.append(f"{link.file}: does not open its page {number} ({page}); add it to the Pages table")
            table = pages_section(head)
            if len(link.pages) > 1 and not table:
                p.append(f"{link.file}: has {len(link.pages)} pages and no '## Pages' table")
            if len(table.encode("utf-8")) > pages_budget(len(link.pages)):
                p.append(f"{link.file}: its Pages table is {len(table.encode('utf-8')):,} bytes; it only opens the "
                         f"other pages and may take {pages_budget(len(link.pages)):,}")
            for page, cell, real in self.stale_holds(n):
                p.append(f"{link.file}: its Pages table says {page} holds '{cell}', and it holds '{real}' "
                         f"(run: chain page --write)")
            if any(ROW.match(x) for x in table.splitlines()):
                p.append(f"{link.file}: its Pages table holds a chain line; lines go in the link's own tables")
        for r in self.rows.values():
            if self.links.get(r.link) is None or r.file not in self.links[r.link].pages:
                p.append(f"{r.file}:{r.line}: {r.id} is not in link {r.link}'s own "
                         f"{'file' if len(self.links.get(r.link, Link(0, '')).pages) < 2 else 'pages'}")
        defined = set(self.rows)
        for name, text in self.texts.items():
            for i in ids_in(text):
                if i not in defined:
                    p.append(f"{name}: {i} is named and not defined")
            for target in FILE_LINK.findall(text):
                if "://" not in target and not (self.folder / target).exists():
                    p.append(f"{name}: the link to {target} does not open")
        for name, text in sorted(self.texts.items()):
            size = counted_bytes(name, text)
            limit = self.budget(name)
            if limit and size > limit + (LINK_RESERVE if page_of(name)[0] is not None else 0):
                last = self.links[page_of(name)[0]].pages[-1] if page_of(name)[0] in self.links else name
                p.append(f"{name} is {size:,} bytes; its budget is {limit:,} (move detail to a report, or continue the "
                         f"link on a new page: {next_page_name(last)})")
        for n, line in enumerate(spine.splitlines(), 1):
            if SPINE_ROW.match(line) and len(line.encode("utf-8")) > SPINE_ROW_MAX:
                p.append(f"README.md:{n}: the spine's row is {len(line.encode('utf-8')):,} bytes; a row may take "
                         f"{SPINE_ROW_MAX:,} (say the rest on the link's own page)")
        for r in sorted(self.rows.values(), key=lambda r: id_key(r.id)):
            where = f"{r.file}:{r.line}: {r.id}"
            if any(not v for v in r.cells.values()):
                p.append(f"{where} has an empty cell")
            for v in r.cells.values():
                m = STRAY_DIGITS.search(v)
                if m:
                    p.append(f"{where}: '{m.group(0).strip()}' looks like digits a fold left behind (a cut-out mark's "
                             f"number after a word); remove them, or write the ID in full")
                    break
            no = NO_STATES.get(r.kind, ())
            if any(r.state_cell.lower().lstrip("* ").startswith(s) for s in no) \
                    and "reopen if" not in " ".join(r.cells.values()).lower():
                p.append(f"{where}: a 'no' keeps its way back: say in the row 'reopen if ...' (what new evidence "
                         f"would make it worth trying)")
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
            if r.kind == "S" and not any(unmarked(r.cells.get("state", "")).lower().startswith(s) for s in SETTING_STATES):
                p.append(f"{where}: its State does not start with one of: {', '.join(SETTING_STATES)}")
            if r.kind == "B" and not any(unmarked(r.cells.get("status", "")).lower().lstrip("* ").startswith(s)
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
        return p + self.outside_problems()

    # ── where to look next ───────────────────────────────────────────────────

    def assumptions(self, i: str) -> List[Row]:
        """The standing data lines under a line that were neither measured on this phone nor read in source code:
        what a conclusion about this phone assumes."""
        return [d for d in self.evidence(i) if d.stands and (not d.tags or any(t not in FIRM_LABELS for t in d.tags))]

    def impact(self, o: Row) -> int:
        """How many standing lines an open item's answer could move: what it decides, and everything resting on
        that."""
        moved: Set[str] = set()
        for i in ids_in(o.cells.get("it decides", "")):
            if i in self.rows:
                moved.add(i)
                moved.update(self.all_users(i))
        return sum(1 for m in moved if self.rows[m].stands)

    def gaps(self) -> List[Tuple[str, List[Tuple[str, str]]]]:
        """Where new work pays: what nothing tests, proves or uses yet. Not faults; a list to pick from."""
        standing = [r for r in sorted(self.rows.values(), key=lambda r: id_key(r.id)) if r.stands]
        decided: Set[str] = {i for o in standing if o.kind == "O" for i in ids_in(o.cells.get("it decides", ""))}

        def moved_by_open(i: str) -> bool:
            return i in decided or any(g in decided for g in self.below(i))

        named_anywhere: Set[str] = {i for r in self.rows.values() for i in r.grounds + r.mentions}
        spine = self.texts.get("README.md", "")
        out = [
            ("Settings nobody has tried, that no open item would settle",
             [(r.id, shorten(r.text, 120)) for r in standing if r.kind == "S"
              and unmarked(r.state_cell).lower().startswith(("untested", "unknown")) and not moved_by_open(r.id)]),
            ("Conclusions with nothing measured on this phone under them, that no open item would move",
             [(r.id, why) for r, why in weak(self) if r.kind == "C" and not moved_by_open(r.id)]),
            ("Builds whose proof names no open item",
             [(r.id, shorten(r.text, 120)) for r in standing if r.kind == "B"
              and unmarked(r.state_cell).lower().lstrip("* ").startswith(("idea", "specified", "built"))
              and not any(i.startswith("O") for i in ids_in(r.cells.get("proof", "")))]),
            ("Data nothing rests on or names",
             [(r.id, shorten(r.text, 120)) for r in standing if r.kind == "D" and r.id not in named_anywhere
              and r.id not in spine]),
            ("Open items that decide no standing line",
             [(r.id, shorten(r.text, 120)) for r in standing if r.kind == "O" and self.impact(r) == 0]),
            ("Research folders no line of the chain links into",
             [(f, "add a map (M) line, or a Source that cites it") for f in self.unmapped_folders()]),
        ]
        return out

    def depth(self) -> List[Dict]:
        """For each link: its standing data by where it came from, its open items, and how many of its standing
        conclusions have a measurement from this phone under them."""
        out = []
        for n, link in sorted(self.links.items()):
            rows = [r for r in self.rows.values() if r.link == n and r.stands]
            by = Counter(t for r in rows if r.kind == "D" for t in (r.tags or ["—"]))
            concl = [r for r in rows if r.kind == "C"]
            on_f7 = sum(1 for r in concl if "[F7]" in self.firmness(r.id)["by_label"])
            out.append({"link": n, "title": link.title, "data": sum(1 for r in rows if r.kind == "D"),
                        "by_label": dict(by), "open": sum(1 for r in rows if r.kind == "O"),
                        "conclusions": len(concl), "conclusions_on_f7": on_f7})
        return out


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


def render_show_staged(chain: Chain, ids: List[str]) -> str:
    """Staged lines in full: every cell, where each is staged, and what folding it in would touch."""
    out = []
    for i in ids:
        for s in [s for s in chain.staged() if s.id == i]:
            out.append(f"{s.id}  staged  {s.file}:{s.line}  (in chain-inbox/, not in the chain yet: read "
                       f"chain-inbox/README.md, and the line's source, before relying on it)")
            out += [f"  {col.capitalize()}: {cell}" for col, cell in s.cells.items() if col != "id"]
    return "\n".join(out)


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


def render_trace(chain: Chain, i: str, depth: int = 0, width: int = 170, assumed: bool = False) -> str:
    """A line and, indented under it, everything it rests on, down to the data. With assumed, only the data under it
    that was neither measured on this phone nor read in source code."""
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
    if assumed:
        rows = chain.assumptions(i)
        out.append(one_line(chain.rows[i], width))
        out.append("")
        if not chain.evidence(i):
            out.append("No data line under it: it names no grounds, or they reach no data.")
        elif not rows:
            out.append("Every standing data line under it was measured on this phone or read in source code.")
        else:
            out.append(f"It assumes {len(rows)} data line(s) not measured on this phone nor read in source code:")
            out += ["  " + one_line(r, width) for r in rows]
        return "\n".join(out)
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
    outside = chain.outside_mentions()
    pages = [(u, where) for u in [i] + every for where in outside.get(u, [])]
    if pages:
        out.append("")
        out.append("Outside the chain, these restate it or what rests on it (check them too):")
        for u, (name, n) in pages:
            out.append(f"  {name}:{n}  ({u})")
    return "\n".join(out)


def render_list(chain: Chain) -> str:
    out = []
    for n in sorted(chain.links):
        link = chain.links[n]
        counts = " ".join(f"{k}{link.counts[k]}" for k in LETTERS if link.counts.get(k))
        pages = f" (+{len(link.pages) - 1} page{'s' if len(link.pages) > 2 else ''})" if len(link.pages) > 1 else ""
        out.append(f"{link.title}  [{counts}]  chain/{link.file}{pages}")
        if link.question:
            out.append("    " + shorten(link.question, 200))
    total = Counter(r.kind for r in chain.rows.values())
    out.append("")
    out.append("Lines: " + ", ".join(f"{total[k]} {KINDS[k]}" for k in LETTERS if total[k]) + ".")
    return "\n".join(out)


def render_rows(rows: List[Row], width: int = 170) -> str:
    return "\n".join(one_line(r, width) for r in rows) or "Nothing matches."


def render_found(found: Found, width: int = 170, limit: int = 25, staged_limit: int = 5) -> str:
    """A search's result for the command line: how the words were widened, the lines, the staged lines."""
    out = []
    notes = found.notes()
    if notes:
        out.append("Searched for " + "; ".join(notes) + ".")
    n = len(found.units)
    rows = found.rows if limit <= 0 else found.rows[:limit]
    if found.rows and not found.every_word:
        out.append(f"No line holds every word; the closest, by how many of the {n} words each holds:")
    last = None
    for r in rows:
        held = found.held.get(r.id, n)
        if found.every_word and n and held < n and last == n:
            out.append(f"Missing one of the {n} words:")
        tag = f"({held}/{n}) " if not found.every_word and n else ""
        out.append(tag + one_line(r, width))
        last = held
    if not found.rows:
        out.append("No line of the chain matches.")
    whole = sum(1 for r in found.rows if found.held.get(r.id, n) == n) if n else len(found.rows)
    out.append("")
    count = (f"{whole} line(s) hold every word" + (f", {len(found.rows) - whole} miss one"
                                                    if len(found.rows) > whole else "")
             if found.every_word else f"{len(found.rows)} line(s) hold some of the words")
    if len(found.rows) > len(rows):
        count += f"; the best {len(rows)} shown (--limit 0 shows all)"
    out.append(count + ". Read one in full with: chain show <ID>; its evidence with: chain trace <ID>")
    if found.staged:
        shown = found.staged if staged_limit <= 0 else found.staged[:staged_limit]
        out.append("")
        out.append(f"Staged in chain-inbox/, not in the chain yet ({len(found.staged)}; read one in full with "
                   f"chain show <ID>, and chain-inbox/README.md, before relying on it):")
        out += [f"{s.id} {s.file}:{s.line}  {shorten(s.text, width)}" for s in shown]
    return "\n".join(out)


def render_open(chain: Chain, width: int = 170, needs: str = "", by_impact: bool = False) -> str:
    """The standing open items: how to get each, what it needs, what we expect, what it decides. With needs, only
    those whose Needs (or, without that column, How) holds the word; with by_impact, the ones that could move the
    most standing lines first."""
    rows = [r for r in chain.rows.values() if r.kind == "O" and r.stands]
    if needs:
        rows = [r for r in rows if wordsearch.holds(r.cells.get("needs", r.cells.get("how to get it", "")), [needs])]
    rows.sort(key=lambda r: (-chain.impact(r), id_key(r.id)) if by_impact else id_key(r.id))
    out = []
    for r in rows:
        out.append(f"{r.id} {shorten(r.text, width)}  (could move {chain.impact(r)} standing lines)")
        for col, name in (("how to get it", "how"), ("needs", "needs"), ("we expect", "we expect"),
                          ("it decides", "decides")):
            if r.cells.get(col):
                out.append(f"    {name}: {shorten(r.cells[col], width)}")
    return "\n".join(out) or "No open item."


def section_lines(path: Path, number: str = "", heading: str = "") -> List[str]:
    """The lines of one section of a Markdown file: from its heading to the next heading of the same or a higher
    level; a bold paragraph opener ("**How it was checked.**") runs to the next blank line. With neither number nor
    heading, the file's opening, up to its first second-level heading."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not number and not heading:
        end = next((n for n, l in enumerate(lines) if n and l.startswith("## ")), len(lines))
        return lines[:end]
    num = re.escape(number.rstrip(".")) if number else ""

    def hit(text: str, exact: bool) -> bool:
        # Exact first: "section 7" is the heading numbered 7 ("7. Title", "7 Title"), not "2.7" nor "7.1". Only when no
        # heading is numbered so does a looser match take a subsection or a prefixed number ("6.7" for a cited "7").
        pattern = rf"{num}(?!\d)(?!\.\d)" if exact else rf"(\d+\.)?{num}(\D|$)"
        return bool((num and re.match(pattern, text)) or (heading and heading.lower() in text.lower()))

    for exact in (True, False):
        for n, l in enumerate(lines):
            if l.startswith("#"):
                if hit(re.sub(r"[*`]", "", l.lstrip("#").strip()), exact):
                    level = len(l) - len(l.lstrip("#"))
                    end = next((m for m in range(n + 1, len(lines)) if lines[m].startswith("#")
                                and len(lines[m]) - len(lines[m].lstrip("#")) <= level), len(lines))
                    return lines[n:end]
        for n, l in enumerate(lines):
            m = re.match(r"(?:[-*] |\d+\. )?\*\*([^*]+)\*\*", l)
            if m and hit(m.group(1), exact):
                end = next((k for k in range(n + 1, len(lines)) if not lines[k].strip() or lines[k].startswith("#")),
                           len(lines))
                return lines[n:end]
    return []


def _render_cited(out: List[str], cites: List[Tuple[Path, str, str, str]], limit: int) -> None:
    """Each cited file's section (or, for a file that is not Markdown, its text), as (file, shown path, section
    number, heading), after a rule naming it."""
    for target, shown, number, heading in cites:
        where = f", section {number}" if number else (f', "{heading}"' if heading else "")
        out.append("")
        if not target.is_file():
            out.append(f"── {shown}{where}: the file does not open")
            continue
        try:
            body = (section_lines(target, number, heading) if target.suffix == ".md"
                    else target.read_text(encoding="utf-8").splitlines())
        except (OSError, UnicodeDecodeError):
            out.append(f"── {shown}: cannot be read as text")
            continue
        if not body:
            out.append(f"── {shown}{where}: no such section (f7 chain check names it)")
            continue
        part = "" if number or heading or target.suffix != ".md" else " (its opening)"
        out.append(f"── {shown}{where}{part}: {len(body)} lines")
        out += body[:limit] if limit > 0 else body
        if 0 < limit < len(body):
            out.append(f"… {len(body) - limit} more lines (--lines {len(body)} shows them)")


def render_read(chain: Chain, i: str, limit: int = 80) -> str:
    """A line, then only the sections its Source or Read cell cites: the evidence without opening whole reports."""
    r = chain.get(i)
    out = [one_line(r, 0)]
    cites = chain.citations(r)
    if not cites:
        out.append("")
        out.append("Its Source names no file that opens from here: "
                   + (r.cells.get("source") or r.cells.get("read") or "(it has no Source cell)"))
        return "\n".join(out)
    _render_cited(out, [(chain.folder / path, chain.shown_path(path), number, heading)
                        for path, number, heading in cites], limit)
    return "\n".join(out)


def render_read_staged(chain: Chain, ids: List[str], limit: int = 80) -> str:
    """A staged line, then the sections its cells link to (links are read from its own file in chain-inbox/)."""
    out: List[str] = []
    for i in ids:
        for s in [s for s in chain.staged() if s.id == i]:
            if out:
                out.append("")
            out.append(f"{s.id}  staged  {s.file}:{s.line}  (not in the chain yet): {s.text}")
            base = (chain.root / s.file).parent if chain.root else chain.folder
            cites: List[Tuple[str, str, str]] = []
            for col, cell in s.cells.items():
                if col == "id":
                    continue
                cited = CITATION.findall(cell)
                cites += [c for c in cited if c not in cites]
                cites += [(t, "", "") for t in FILE_LINK.findall(cell)
                          if "://" not in t and t not in {c[0] for c in cites}]
            if not cites:
                out.append("")
                out.append("Its cells link to no file that opens from here: "
                           + (s.cells.get("source") or s.cells.get("from") or "(it has no Source cell)"))
                try:        # a folder that names its sources by letter says what each letter is near its top
                    legend = [l for l in (base / Path(s.file).name).read_text(encoding="utf-8").splitlines()
                              if l.startswith("Short source names")]
                except OSError:
                    legend = []
                out += legend[:1]
                continue
            root = chain.root or chain.folder.parent
            _render_cited(out, [(base / path, os.path.relpath(os.path.normpath(str(base / path)), str(root))
                                 .replace(os.sep, "/"), number, heading) for path, number, heading in cites], limit)
    return "\n".join(out)


def render_link(chain: Chain, n: int, width: int = 170) -> str:
    """One link: its question, what it rests on, and every line in file order, one line each."""
    if n not in chain.links:
        raise KeyError(f"there is no link {n}")
    link = chain.links[n]
    out = [f"{link.title}  (chain/{', chain/'.join(link.pages)})", f"Question: {link.question}"]
    if link.rests_on:
        out.append(link.rests_on.replace("**", ""))
    section = None
    for r in sorted((r for r in chain.rows.values() if r.link == n), key=lambda r: (link.pages.index(r.file), r.line)):
        if r.section != section:
            section = r.section
            out += ["", f"## {section}"]
        out.append(one_line(r, width))
    return "\n".join(out)


def render_sources(chain: Chain, path: str, section: str = "", width: int = 170) -> str:
    rows = chain.citing(path, section)
    if not rows:
        return f"No line of the chain cites {path}" + (f", section {section}" if section else "") + "."
    out = [render_rows(rows, width), ""]
    out.append(f"{len(rows)} line(s) cite it. If it changed, see what rests on them: f7 chain uses "
               + " ".join(r.id for r in rows[:12]) + (" …" if len(rows) > 12 else ""))
    return "\n".join(out)


def render_gaps(chain: Chain, width: int = 170) -> str:
    out = []
    for title, items in chain.gaps():
        out.append(f"{title}: {len(items)}")
        out += [f"  {i}  {shorten(why, width)}" for i, why in items]
        out.append("")
    return "\n".join(out).rstrip()


def render_depth(chain: Chain) -> str:
    """How deep each link goes: where its standing data comes from, and how many of its conclusions rest on a
    measurement from this phone."""
    out = ["Standing data by where it came from: F7 this phone, F7-other another person's Fold 7, 8E same chip "
           "(not a Fold 7), other hardware, doc source or documentation, vendor, report, inferred, lead, — missing.",
           ""]
    total: Counter = Counter()
    for d in chain.depth():
        by = d["by_label"]
        total.update(by)
        cells = ", ".join(f"{by[t]} {t.strip('[]')}" for t in list(LABELS) + ["—"] if by.get(t))
        out.append(f"{d['title']}")
        out.append(f"    data {d['data']}: {cells or 'none'}; open items {d['open']}; conclusions on a measurement "
                   f"from this phone {d['conclusions_on_f7']} of {d['conclusions']}")
    out.append("")
    out.append("All links: " + ", ".join(f"{total[t]} {t.strip('[]')}" for t in list(LABELS) + ["—"] if total[t]))
    return "\n".join(out)


def weak(chain: Chain) -> List[Tuple[Row, str]]:
    """Standing conclusions, settings and builds that rest on nothing measured on this phone, on a line that no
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
            out.append((r, "nothing under it was measured on this phone ("
                        + ", ".join(f"{v} {k}" for k, v in f["by_label"].items()) + ")"))
    return out


def export(chain: Chain) -> str:
    return json.dumps({
        "links": [{"number": l.number, "file": "chain/" + l.file, "pages": ["chain/" + p for p in l.pages],
                   "title": l.title, "question": l.question, "counts": l.counts}
                  for _, l in sorted(chain.links.items())],
        "lines": [chain.rows[i].as_dict() for i in sorted(chain.rows, key=id_key)],
    }, ensure_ascii=False, indent=1)

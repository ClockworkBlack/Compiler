"""The chain inbox: research staged for the chain, read as data.

A preparing session stages the facts of a queued report section (`CHAIN-QUEUE.json`) as lines in a slice file under
`chain-inbox/` (the form is in `chain-inbox/README.md`). This module reads those files so that

- `f7 chain inbox --check` can say whether a slice is in the form a folding session (or a program) relies on:
  every ID unique and with its slice's prefix, one label per data line, every Source a citation that opens at its
  section, every chain ID it names a real line;
- the chain index can tell a section that waits unread ("ready") from one already staged ("staged");
- `f7 chain inbox --write` can write `chain-inbox/STAGED.json`: every staged line with its source resolved, for a
  program or an agent that folds lines in or reasons over them without parsing Markdown.

    python3 kit/f7.py chain inbox                 # totals by slice folder, and whether STAGED.json is current
    python3 kit/f7.py chain inbox --check [FILE]  # the form of one slice file, or of all
    python3 kit/f7.py chain inbox --write         # write chain-inbox/STAGED.json again
    python3 kit/f7.py chain inbox --coverage      # queued sections that are ready and not staged yet
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

from .chain import CITATION, FILE_LINK, ID as CHAIN_ID, LABELS, Chain

INBOX = "chain-inbox"
STAGED_NAME = "STAGED.json"
META = re.compile(r"\*\*Slice:\*\*\s*`([^`]+)`.*?\*\*Prefix:\*\*\s*`([A-Z]{2})`", re.S)
META_SECTIONS = re.compile(r"\*\*Sections:\*\*\s*(\d+)")
META_CHECKED = re.compile(r"\*\*Checked at the source:\*\*\s*(\d+)\s+of\s+(\d+)")
# A staged line's ID: a prefix of one or two capitals, the kind, a number (MD1, RL3, QAD12).
STAGED_ID = re.compile(r"\b([A-Z]{1,2})([DLCO])(\d+)\b")
LINK_NO = re.compile(r"\blinks? (\d+)")
NO_LINK = re.compile(r"\bno link\b", re.I)
CHECKED = ("src", "repo", "report")
KIND_OF_TABLE = {"data": "D", "what follows": "L", "the missing data": "O", "conclusion": "C"}
CLOCK = re.compile(r"(?<![\d.:])([01]?\d|2[0-3]):[0-5]\d(?![\d:])")


STAGED_RANGE = re.compile(r"\b([A-Z]{1,2})([DLCO])(\d+)\s*[–-]\s*(?:\1\2)?(\d+)\b")


def staged_in(cell: str) -> List[str]:
    """Every staged ID a cell names, a range such as QAD1–QAD7 (or QAD1–7) counted in full."""
    out = {"".join(m) for m in STAGED_ID.findall(cell)}
    for pre, kind, a, b in STAGED_RANGE.findall(cell):
        if int(b) - int(a) < 500:
            out |= {f"{pre}{kind}{n}" for n in range(int(a), int(b) + 1)}
    return sorted(out, key=lambda x: (re.sub(r"\d+$", "", x), int(re.search(r"\d+$", x).group())))


def posix(path) -> str:
    return str(path).replace("\\", "/")


def tables(lines: List[str]) -> List[Tuple[int, List[str], List[Tuple[int, List[str]]]]]:
    """Every Markdown table outside code fences: (line index of its header, column names, [(line index, cells)])."""
    out, fenced, i = [], False, 0
    while i < len(lines):
        l = lines[i]
        if l.lstrip().startswith("```"):
            fenced = not fenced
        if not fenced and l.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = cells(l)
            rows, j = [], i + 2
            while j < len(lines) and lines[j].startswith("|"):
                rows.append((j, cells(lines[j])))
                j += 1
            out.append((i, head, rows))
            i = j
            continue
        i += 1
    return out


def cells(line: str) -> List[str]:
    # a "|" inside a code span, or written "\\|", is part of the cell
    parts, cur, code, prev = [], "", False, ""
    for ch in line.strip().strip("|"):
        if ch == "`":
            code = not code
        if ch == "|" and prev == "\\":
            cur = cur[:-1] + ch
        elif ch == "|" and not code:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
        prev = ch
    parts.append(cur.strip())
    return parts


def label_of(cell: str) -> List[str]:
    return [lab for lab in LABELS if lab in cell]


# From the weakest footing to the firmest: a line that joins facts of several origins stands on its weakest.
FIRMNESS = ("[lead]", "[inferred]", "[report]", "[vendor]", "[other]", "[8E]", "[F7-other]", "[doc]", "[F7]")


def weakest(labels: List[str]) -> str:
    return min(labels, key=FIRMNESS.index) if labels else ""


class Slice:
    """One staged file: its meta block, the sections it read, and its lines."""

    def __init__(self, path: Path, root: Path):
        self.path, self.root = path, root
        self.rel = posix(path.relative_to(root))
        self.text = path.read_text(encoding="utf-8")
        self.lines = self.text.splitlines()
        m = META.search(self.text)
        self.name, self.prefix = (m.group(1), m.group(2)) if m else ("", "")
        n = META_SECTIONS.search(self.text)
        self.declared_sections = int(n.group(1)) if n else None
        c = META_CHECKED.search(self.text)
        self.declared_checked = (int(c.group(1)), int(c.group(2))) if c else None
        self.title = next((l.lstrip("# ").strip() for l in self.lines if l.startswith("# ")), "")
        self.sections: List[Dict] = []
        self.rows: List[Dict] = []
        for start, head, rows in tables(self.lines):
            names = [h.lower() for h in head]
            if names[:2] == ["section", "source"]:
                for n_, c_ in rows:
                    self.sections.append({"line": n_ + 1, "cells": dict(zip(names, c_)), "raw": c_})
            elif names and names[0] == "id" and len(names) > 1:
                kind = KIND_OF_TABLE.get(names[1])
                for n_, c_ in rows:
                    self.rows.append({"line": n_ + 1, "kind": kind, "cells": dict(zip(names, c_)), "raw": c_,
                                      "columns": len(head)})

    @staticmethod
    def is_slice(path: Path) -> bool:
        try:
            head = path.read_text(encoding="utf-8")[:2000]
        except (OSError, UnicodeDecodeError):
            return False
        return bool(META.search(head))

    def citations(self, cell: str) -> List[Tuple[str, str, str]]:
        """(path from the repository root, section number, heading) for every Markdown file the cell links to."""
        out = []
        cited = CITATION.findall(cell)
        for target, number, heading in cited + [(t, "", "") for t in FILE_LINK.findall(cell)
                                               if "://" not in t and t not in {c[0] for c in cited}]:
            full = os.path.normpath(str(self.path.parent / target))
            out.append((posix(os.path.relpath(full, self.root)), number, heading))
        return out

    def ids(self) -> List[str]:
        return [r["raw"][0] for r in self.rows if r["raw"]]

    # ── as data ──────────────────────────────────────────────────────────────

    def as_dict(self, chain: Optional[Chain] = None) -> Dict:
        from .chainindex import cited_line  # one way of finding a cited section for the index and here

        def where(cell: str) -> List[Dict]:
            out = []
            for path, number, heading in self.citations(cell):
                entry = {"file": path, "section": number, "heading": heading}
                target = self.root / path
                if target.is_file() and (number or heading):
                    n = cited_line(target.read_text(encoding="utf-8").splitlines(), number, heading)
                    entry["found_at_line"] = n + 1 if n is not None else None
                out.append(entry)
            return out

        def chain_ids(cell: str) -> List[str]:
            return sorted({f"{k}{a}.{b}" for k, a, b in CHAIN_ID.findall(cell)})

        staged_ids = staged_in

        lines = []
        for r in self.rows:
            c, raw = r["cells"], r["raw"]
            d = {"id": raw[0], "kind": r["kind"], "line": r["line"]}
            if r["kind"] == "D":
                belongs = c.get("belongs to", "")
                labs = label_of(c.get("label", ""))
                d.update({"text": c.get("data", ""), "label": weakest(labs), "labels": labs,
                          "checked": c.get("checked", "").strip("` ").lower(), "source": where(c.get("source", "")),
                          "source_text": c.get("source", ""), "belongs_to": belongs,
                          "links": sorted({int(x) for x in LINK_NO.findall(belongs)}),
                          "chain_ids": chain_ids(belongs),
                          "contradicts": chain_ids(" ".join(re.findall(r"contradict\w*[^;]*", belongs, re.I)))})
            elif r["kind"] == "L":
                d.update({"text": c.get("what follows", ""), "from_chain": chain_ids(c.get("from", "")),
                          "from_staged": staged_ids(c.get("from", "")), "belongs_to": c.get("belongs to", ""),
                          "links": sorted({int(x) for x in LINK_NO.findall(c.get("belongs to", ""))})})
            elif r["kind"] == "O":
                d.update({"text": c.get("the missing data", ""), "how": c.get("how to get it", ""),
                          "needs": c.get("needs", ""), "decides": c.get("it decides", "")})
            else:
                d.update({"cells": c})
            lines.append(d)
        sections = []
        for s in self.sections:
            c = s["cells"]
            staged = c.get("staged as", "")
            sections.append({"section": c.get("section", ""), "source": where(c.get("source", "")),
                             "staged_as": staged_ids(staged),
                             "nothing_new": staged.lower().startswith("nothing new"),
                             "already_in_chain": chain_ids(c.get("already in the chain", ""))})
        return {"file": self.rel, "slice": self.name, "prefix": self.prefix, "title": self.title,
                "sections": sections, "lines": lines}

    # ── the form ─────────────────────────────────────────────────────────────

    def check(self, chain: Optional[Chain] = None, known: Optional[set] = None) -> List[str]:
        """What is wrong with this file's form: an empty list when a folding session can rely on it."""
        from .chainindex import cited_line
        p: List[str] = []
        chain_rows = chain.rows if chain else {}
        here = set(self.ids())
        known = (known or set()) | here
        if not self.name:
            return ["no meta block (> **Slice:** `name` · **Prefix:** `PP` · ...)"]
        if self.name != self.path.stem:
            p.append(f"the slice is named {self.name!r}, the file {self.path.stem!r}")
        if self.declared_sections is not None and self.declared_sections != len(self.sections):
            p.append(f"the meta block says {self.declared_sections} sections; 'Sections read' has {len(self.sections)}")
        if not self.sections:
            p.append("no 'Sections read' table")
        seen = set()
        for r in self.rows:
            raw, c = r["raw"], r["cells"]
            rid = raw[0] if raw else ""
            at = f"line {r['line']} ({rid or 'no ID'})"
            m = re.fullmatch(rf"{self.prefix}([DLCO])(\d+)", rid)
            if not m:
                p.append(f"{at}: the ID is not {self.prefix} + D, L or O + a number")
            elif r["kind"] and m.group(1) != r["kind"]:
                p.append(f"{at}: a {m.group(1)} ID in the table of {r['kind']} lines")
            if rid in seen:
                p.append(f"{at}: the ID is used twice")
            seen.add(rid)
            if len(raw) != r["columns"]:
                p.append(f"{at}: {len(raw)} cells for {r['columns']} columns (a '|' in the text?)")
            if r["kind"] == "D":
                if not label_of(c.get("label", "")):
                    p.append(f"{at}: the Label cell holds no label of the project's set")
                if c.get("checked", "").strip("` ").lower() not in CHECKED:
                    p.append(f"{at}: Checked must be one of {', '.join(CHECKED)}")
                cites = self.citations(c.get("source", ""))
                if not cites:
                    p.append(f"{at}: the Source cites no file")
                if not LINK_NO.search(c.get("belongs to", "")) and not NO_LINK.search(c.get("belongs to", "")):
                    p.append(f"{at}: Belongs to names no link (write 'link N', or 'no link: why')")
                if not c.get("data", "").strip():
                    p.append(f"{at}: no data")
            if r["kind"] == "L":
                for sid in staged_in(c.get("from", "")):
                    if sid not in known:
                        p.append(f"{at}: From names {sid}, which no staged file defines")
            for path, number, heading in (self.citations(c.get("source", "")) if r["kind"] == "D" else []):
                p += self._cite_problem(at, path, number, heading, cited_line)
            for k, a, b in CHAIN_ID.findall(" ".join(raw[1:])):
                cid = f"{k}{a}.{b}"
                if chain is not None and cid not in chain_rows:
                    p.append(f"{at}: {cid} is not a line of the chain")
        for s in self.sections:
            c = s["cells"]
            at = f"line {s['line']} (section {c.get('section', '?')!r})"
            cites = self.citations(c.get("source", ""))
            if not cites:
                p.append(f"{at}: the Source cites no file")
            for path, number, heading in cites:
                p += self._cite_problem(at, path, number, heading, cited_line)
                if not number and not heading:
                    p.append(f"{at}: the Source names no section (add ', section N' or ', \"Heading\"')")
            staged = c.get("staged as", "")
            ids = set(staged_in(staged))
            if not ids and not staged.lower().startswith("nothing new"):
                p.append(f"{at}: 'Staged as' holds no ID and does not say 'nothing new: why'")
            for sid in ids - known:
                p.append(f"{at}: 'Staged as' names {sid}, which no staged file defines")
            for k, a, b in CHAIN_ID.findall(c.get("already in the chain", "")):
                if chain is not None and f"{k}{a}.{b}" not in chain_rows:
                    p.append(f"{at}: {k}{a}.{b} is not a line of the chain")
        data = [r for r in self.rows if r["kind"] == "D"]
        if self.declared_checked:
            # "checked at the source": re-read somewhere other than the report (src or repo)
            k = sum(1 for r in data if r["cells"].get("checked", "").strip("` ").lower() in ("src", "repo"))
            if self.declared_checked != (k, len(data)):
                p.append(f"the meta block says {self.declared_checked[0]} of {self.declared_checked[1]} checked at "
                         f"the source; the table has {k} of {len(data)} marked src or repo")
        for n, l in enumerate(self.lines):
            if CLOCK.search(re.sub(r"`[^`]*`", "", l)):
                p.append(f"line {n + 1}: a clock time (no local times in staged lines; a duration is written "
                         f"'2 min 30 s')")
        return p

    def _cite_problem(self, at, path, number, heading, cited_line) -> List[str]:
        target = self.root / path
        if not target.is_file():
            return [f"{at}: {path} does not open"]
        if (number or heading) and cited_line(target.read_text(encoding="utf-8").splitlines(), number,
                                              heading) is None:
            return [f"{at}: {path} has no section " + (number or repr(heading))]
        return []


class Inbox:
    def __init__(self, root: Optional[Path] = None, chain: Optional[Chain] = None):
        self.chain = chain
        self.root = root or (chain.root if chain and chain.root else Path(__file__).resolve().parents[2])
        base = self.root / INBOX
        files = sorted(base.rglob("*.md"), key=lambda p: p.relative_to(base).parts) if base.is_dir() else []
        self.slices = [Slice(p, self.root) for p in files if Slice.is_slice(p)]
        self.pages = [p for p in files if p.name not in ("CHAIN-INDEX.md",)]

    def known_ids(self) -> set:
        """Every staged ID a page defines, and every one folded into the chain or held as a chain line
        (chain-inbox/FOLDED.tsv): a slice's 'Sections read' and From cells keep naming lines that left it."""
        from .fold import folded_map
        out = set()
        for p in self.pages:
            for m in re.finditer(r"^\| ([A-Z]{1,2}[DLCO]\d+) \|", p.read_text(encoding="utf-8"), re.M):
                out.add(m.group(1))
        if self.root is not None:
            out |= set(folded_map(self.root))
        return out

    def staged_citations(self) -> Dict[str, List[Tuple[str, str, str]]]:
        """For each cited file (path from the root): (staged ID, section number, heading), from every table row of
        every page in the inbox whose Source cell cites it. A slice's 'Sections read' rows count under their
        first staged ID."""
        out: Dict[str, List[Tuple[str, str, str]]] = {}
        slice_paths = {s.path for s in self.slices}
        for page in self.pages:
            s = next((x for x in self.slices if x.path == page), None) or Slice(page, self.root)
            for _, head, rows in tables(s.lines):
                names = [h.lower() for h in head]
                if "source" not in names:
                    continue
                at = names.index("source")
                for _, c in rows:
                    if len(c) <= at:
                        continue
                    if names[0] == "id":
                        sid = c[0]
                    else:
                        ids = staged_in(c[names.index("staged as")]) if "staged as" in names and \
                            len(c) > names.index("staged as") else []
                        sid = ids[0] if ids else (s.name or page.stem)
                    if page in slice_paths or names[0] == "id":
                        for path, number, heading in s.citations(c[at]):
                            out.setdefault(path, []).append((sid, number, heading))
        return out

    def problems(self, only: Iterable[Path] = ()) -> Dict[str, List[str]]:
        known = self.known_ids()
        want = {Path(p).resolve() for p in only}
        out: Dict[str, List[str]] = {}
        prefixes: Dict[str, str] = {}
        for s in self.slices:
            p = []
            if s.prefix in prefixes and prefixes[s.prefix] != s.rel:
                p.append(f"the prefix {s.prefix} is also {prefixes[s.prefix]}'s")
            prefixes.setdefault(s.prefix, s.rel)
            if want and s.path.resolve() not in want:
                continue
            p += s.check(self.chain, known)
            out[s.rel] = p
        return out

    def export(self) -> Dict:
        slices = [s.as_dict(self.chain) for s in self.slices]
        lines = [l for s in slices for l in s["lines"]]
        return {
            "what": "Every line staged for the chain in chain-inbox/, from the slice files' tables. Nothing here is "
                    "in the chain yet. labels: the project's labels on a data line, each beside the part it labels in the "
                    "text; label: the weakest of them, the footing of the line as a whole; checked: src = re-read "
                    "in the pinned upstream source by the session that staged it, repo = in another file of this "
                    "repository, report = only in the report. source: the cited file and section, found_at_line "
                    "where the section is today. links and chain_ids: where it belongs; contradicts: the chain lines "
                    "it disagrees with (read both). Fold a line in by citing its source from a chain line.",
            "written_by": "python3 kit/f7.py chain inbox --write",
            "totals": {"slices": len(slices), "sections": sum(len(s["sections"]) for s in slices),
                       "data": sum(1 for l in lines if l["kind"] == "D"),
                       "logic": sum(1 for l in lines if l["kind"] == "L"),
                       "open": sum(1 for l in lines if l["kind"] == "O"),
                       "checked_src": sum(1 for l in lines if l.get("checked") == "src"),
                       "checked_repo": sum(1 for l in lines if l.get("checked") == "repo"),
                       "contradictions": sum(1 for l in lines if l.get("contradicts"))},
            "slices": slices,
        }

    def render_export(self) -> str:
        return json.dumps(self.export(), ensure_ascii=False, indent=1, sort_keys=False) + "\n"

    @property
    def export_path(self) -> Path:
        return self.root / INBOX / STAGED_NAME

    def stale(self) -> bool:
        p = self.export_path
        if not self.slices:
            return p.exists()
        return not p.is_file() or p.read_text(encoding="utf-8") != self.render_export()

    def write(self) -> bool:
        if self.stale():
            if not self.slices:
                self.export_path.unlink()
            else:
                with open(self.export_path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(self.render_export())
            return True
        return False


def render_totals(inbox: Inbox, problems: Dict[str, List[str]]) -> str:
    by: Dict[str, List[int]] = {}
    for s in inbox.slices:
        d = s.as_dict()
        folder = posix(Path(s.rel).parent)
        t = by.setdefault(folder, [0] * 7)
        kinds = [l["kind"] for l in d["lines"]]
        t[0] += 1
        t[1] += len(d["sections"])
        t[2] += kinds.count("D")
        t[3] += kinds.count("L")
        t[4] += kinds.count("O")
        t[5] += sum(1 for l in d["lines"] if l.get("checked") == "src")
        t[6] += len(problems.get(s.rel, []))
    out = [f"{'folder':<36}{'slices':>7}{'sections':>9}{'data':>7}{'logic':>7}{'open':>6}{'src':>6}{'problems':>9}"]
    out += [f"{k:<36}" + "".join(f"{v:>{w}}" for v, w in zip(t, (7, 9, 7, 7, 6, 6, 9))) for k, t in by.items()]
    if len(by) > 1:
        tot = [sum(t[i] for t in by.values()) for i in range(7)]
        out.append(f"{'all':<36}" + "".join(f"{v:>{w}}" for v, w in zip(tot, (7, 9, 7, 7, 6, 6, 9))))
    return "\n".join(out)

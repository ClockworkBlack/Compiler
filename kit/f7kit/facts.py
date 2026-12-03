"""The chain of thought in chain/ as facts you can look up: f7 facts.

chain/ holds the project's reasoning as table rows with IDs: D is data, L a logic step, C a
conclusion, O an open item (chain/README.md explains them). This module reads those rows as they
are, every time it runs. It keeps no copy and adds no data, so it cannot go stale or disagree
with chain/: to change a fact, change its row in chain/.

For each row it gives the link it belongs to, its cells by column name, the research labels of a
data line, the IDs it names (ranges such as D5.14–D5.16 included), the rows that name it, what it
rests on, and a rough state:

  data and logic  replaced or withdrawn when the row says so ("Replaced by D6.11. Was: ..."),
                  otherwise empty;
  conclusions     from the start of the Status cell: holds, partly replaced, replaced, weakened,
                  withdrawn, built, open or other. The Status text itself is always kept.

What a row rests on: a logic step's From cell; the data, logic and conclusions of the same or
earlier links that a conclusion names (an ID from a later link is what replaced it, not its
ground); and the arrows of chain/README.md's "Tracing one question" table (D5.2, D5.3 → L5.1 → C5.1).
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

CHAIN = Path(__file__).resolve().parents[2] / "chain"

KINDS = {"D": "data", "L": "logic", "C": "conclusion", "O": "open item"}
KIND_ORDER = "DLCO"
LABELS = ("F7", "8E", "other", "doc", "vendor", "report", "inferred", "lead")

ID = re.compile(r"\b([DLCO])(\d+)\.(\d+)\b")
RANGE = re.compile(r"\b([DLCO])(\d+)\.(\d+)–[DLCO]\2\.(\d+)\b")  # as kit/tests/test_chain.py reads them
ROW = re.compile(r"^\|\s*([DLCO]\d+\.\d+)\s*\|")
HEADER = re.compile(r"^\|\s*ID\s*\|")
LABEL = re.compile(r"\[(" + "|".join(LABELS) + r")\]")

# Conclusion states, tried in order against the start of the Status cell (lower case, no bold).
STATES = (
    ("partly replaced", "partly replaced"),
    ("replaced", "replaced"),
    ("withdrawn", "withdrawn"),
    ("weakened", "weakened"),
    ("holds", "holds"),
    ("the route holds", "holds"),
    ("the default holds", "holds"),
    ("a standing decision", "holds"),
    ("built", "built"),
    ("done", "built"),
    ("open", "open"),
    ("provisional", "open"),
    ("unproven", "open"),
    ("unmeasured", "open"),
    ("not run", "open"),
    ("not built", "open"),
    ("proposed", "open"),
)
STATE_NAMES = ("holds", "partly replaced", "replaced", "weakened", "withdrawn", "built", "open", "other")
GONE = ("replaced", "withdrawn")


class ChainError(FileNotFoundError):
    """chain/ is missing or holds no link files."""


def split_cells(line: str) -> List[str]:
    """A table row's cells. A | inside `code` or written as \\| stays in its cell."""
    cells, cur, code, i = [], [], False, 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and line[i + 1:i + 2] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "`":
            code = not code
        if ch == "|" and not code:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    if cells and cells[0] == "":
        cells = cells[1:]
    if cells and cells[-1] == "":
        cells = cells[:-1]
    return cells


def ids_in(text: str) -> List[str]:
    """Every ID a text names, in order of first mention, once each; a range names each ID in it."""
    found: List[Tuple[int, str]] = []
    for m in RANGE.finditer(text):
        kind, link, first, last = m.groups()
        if 0 <= int(last) - int(first) <= 200:
            found += [(m.start(), f"{kind}{link}.{n}") for n in range(int(first), int(last) + 1)]
    found += [(m.start(), "{}{}.{}".format(*m.groups())) for m in ID.finditer(text)]
    seen, ordered = set(), []
    for _, fid in sorted(found, key=lambda x: x[0]):
        if fid not in seen:
            seen.add(fid)
            ordered.append(fid)
    return ordered


def sort_key(fid: str) -> Tuple[int, int, int]:
    m = ID.fullmatch(fid)
    if not m:
        return (999, 9, 999)
    return (int(m.group(2)), KIND_ORDER.index(m.group(1)), int(m.group(3)))


def link_of(fid: str) -> int:
    return sort_key(fid)[0]


def plain(text: str) -> str:
    return text.replace("**", "").strip()


def conclusion_state(status: str) -> str:
    s = plain(status).lower()
    for start, state in STATES:
        if s.startswith(start):
            return state
    if "not run" in s.split(".")[0]:
        return "open"
    return "other"


def line_state(text: str) -> str:
    s = plain(text).lower()
    if s.startswith("replaced by"):
        return "replaced"
    if s.startswith("withdrawn"):
        return "withdrawn"
    return ""


def _text_column(kind: str, columns: Sequence[str]) -> str:
    """The column that holds a row's statement: Therefore for logic, the one after ID otherwise."""
    if kind == "L" and "Therefore" in columns:
        return "Therefore"
    if kind == "L" and columns:
        return columns[-1]
    return columns[1] if len(columns) > 1 else ""


def parse_file(path: Path) -> Dict:
    """One link file: its number, title and rows, each row's cells named by its table's header."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"(\d+)", path.name)
    number = int(m.group(1)) if m else None
    title, section, columns, rows = "", "", [], []
    for line in text.splitlines():
        if line.startswith("# ") and not title:
            title = line[2:].strip()
        elif line.startswith("## "):
            section, columns = line[3:].strip(), []
        elif HEADER.match(line):
            columns = split_cells(line)
        else:
            rm = ROW.match(line)
            if not rm:
                continue
            fid, kind = rm.group(1), rm.group(1)[0]
            cells = split_cells(line)
            names = list(columns) if columns else ["ID", "Text"]
            if len(cells) > len(names):  # extra cells join the last column rather than being lost
                cells = cells[:len(names) - 1] + [" | ".join(cells[len(names) - 1:])]
            cells += [""] * (len(names) - len(cells))
            named = dict(zip(names[1:], cells[1:]))
            column = _text_column(kind, names)
            row = {
                "id": fid,
                "kind": KINDS[kind],
                "link": number,
                "link_title": "",
                "file": "",
                "section": section,
                "text": named.get(column, ""),
                "text_column": column,
                "cells": named,
                "labels": LABEL.findall(named.get("Label", "")) if kind == "D" else [],
                "status": named.get("Status", "") if kind == "C" else "",
                "state": "",
                "refs": [],
                "rests_on": [],
                "cited_by": [],
            }
            if kind == "C":
                row["state"] = conclusion_state(row["status"])
            elif kind in "DL":
                row["state"] = line_state(row["text"])
            rows.append(row)
    title = title or path.stem
    for row in rows:
        row["link_title"] = title
    return {"number": number, "title": title, "rows": rows}


def readme_paths(text: str) -> Dict[str, List[str]]:
    """Arrows such as 'D5.2, D5.3 → L5.1 → C5.1': each step after an arrow rests on the IDs before it.

    A data line rests on nothing: an arrow into data ('L8.3 → D8.10') says where the reasoning
    looked next, so it is not read as a ground.
    """
    grounds: Dict[str, List[str]] = {}
    for line in text.splitlines():
        if "→" not in line:
            continue
        for cell in split_cells(line) if line.startswith("|") else [line]:
            parts = [ids_in(p) for p in cell.split("→")]
            for before, after in zip(parts, parts[1:]):
                for child in after:
                    if child[0] == "D":
                        continue
                    for parent in before:
                        if parent != child and parent not in grounds.setdefault(child, []):
                            grounds[child].append(parent)
    return grounds


def _rests_on(row: Dict, paths: Dict[str, List[str]]) -> List[str]:
    fid = row["id"]
    if row["kind"] == "logic":
        own = ids_in(row["cells"].get("From", ""))
    elif row["kind"] == "conclusion":
        own = [r for r in row["refs"] if r[0] in "DLC" and link_of(r) <= link_of(fid)]
    else:
        own = []
    return own + [p for p in paths.get(fid, []) if p not in own and p != fid]


def load(chain_dir: Optional[Path] = None) -> Dict:
    """Read every numbered link file in chain/. Raises ChainError if there are none."""
    root = Path(chain_dir) if chain_dir else CHAIN
    files = sorted(p for p in root.glob("*.md") if re.match(r"\d", p.name)) if root.is_dir() else []
    if not files:
        raise ChainError(f"no chain of thought at {root} (it needs numbered link files such as 01-routes.md)")
    base = root.resolve().parent
    links, facts, duplicates = [], {}, []
    for path in files:
        link = parse_file(path)
        try:
            rel = path.resolve().relative_to(base).as_posix()
        except ValueError:
            rel = str(path)
        for row in link["rows"]:
            row["file"] = rel
            if row["id"] in facts:  # test_chain.py forbids this; keep the first and report it
                duplicates.append(row["id"])
                continue
            facts[row["id"]] = row
        links.append({
            "number": link["number"],
            "title": link["title"],
            "file": rel,
            "counts": {KINDS[k]: sum(1 for r in link["rows"] if r["id"][0] == k) for k in KIND_ORDER},
        })
    readme = root / "README.md"
    paths = readme_paths(readme.read_text(encoding="utf-8")) if readme.is_file() else {}
    for fid, row in facts.items():
        row["refs"] = [i for i in ids_in(" ".join(row["cells"].values())) if i != fid]
    for fid, row in facts.items():
        row["rests_on"] = _rests_on(row, paths)
        for ref in row["refs"]:
            if ref in facts:
                facts[ref]["cited_by"].append(fid)
    for row in facts.values():
        row["cited_by"].sort(key=sort_key)
    return {"chain": str(root), "links": links, "facts": facts, "duplicates": duplicates}


def missing_refs(chain: Dict) -> Dict[str, List[str]]:
    """IDs a row names that no row defines (test_chain.py keeps this empty)."""
    out: Dict[str, List[str]] = {}
    for fid, row in chain["facts"].items():
        gone = [r for r in row["refs"] if r not in chain["facts"]]
        if gone:
            out[fid] = gone
    return out


def normalise_id(text: str) -> Optional[str]:
    m = re.fullmatch(r"\s*([dlcoDLCO])(\d+)\.(\d+)\s*", text)
    return f"{m.group(1).upper()}{int(m.group(2))}.{int(m.group(3))}" if m else None


def select(chain: Dict, words: Iterable[str] = (), kinds: Iterable[str] = (), links: Iterable[int] = (),
           labels: Iterable[str] = (), states: Iterable[str] = (), current: bool = False) -> List[Dict]:
    """Rows matching every word (any cell, case-insensitive) and every filter given."""
    words = [w.lower() for w in words if w.strip()]
    kinds = {k[0].upper() for k in kinds if k}
    links = set(links)
    labels = {l.strip("[]").lower() for l in labels}
    states = {s.lower() for s in states}
    out = []
    for fid, row in chain["facts"].items():
        if kinds and fid[0] not in kinds:
            continue
        if links and row["link"] not in links:
            continue
        if labels and not labels & {l.lower() for l in row["labels"]}:
            continue
        if states and row["state"] not in states:
            continue
        if current and row["state"] in GONE:
            continue
        if words:
            hay = " ".join([fid, row["link_title"]] + list(row["cells"].values())).lower()
            if not all(w in hay for w in words):
                continue
        out.append(row)
    return sorted(out, key=lambda r: sort_key(r["id"]))


def trace(chain: Dict, fid: str, depth: int = 8) -> List[Tuple[int, str]]:
    """What a row rests on, and what that rests on, each ID once: [(level, id)], level 1 first."""
    out, seen = [], {fid}

    def walk(cur: str, level: int) -> None:
        if level > depth:
            return
        for ref in chain["facts"].get(cur, {}).get("rests_on", []):
            if ref in seen:
                continue
            seen.add(ref)
            out.append((level, ref))
            walk(ref, level + 1)

    walk(fid, 1)
    return out


# ── text output ──────────────────────────────────────────────────────────────

def _flag(row: Dict) -> str:
    return f" [{row['state']}]" if row["state"] else ""


def head(row: Dict) -> str:
    labels = " ".join(f"[{l}]" for l in row["labels"])
    return (f"{row['id']}{_flag(row)}  {row['kind']}{' ' + labels if labels else ''} · "
            f"{row['link_title']} · {row['file']}")


def brief(row: Dict, width: int = 110) -> str:
    text = plain(row["text"])
    labels = "".join(f"[{l}]" for l in row["labels"])
    lead = f"{row['id']}{_flag(row)}{' ' + labels if labels else ''}  "
    room = max(20, width - len(lead))
    return lead + (text if len(text) <= room else text[:room - 1].rstrip() + "…")


def full(row: Dict) -> str:
    lines = [head(row), f"  {row['text']}"]
    for name, value in row["cells"].items():
        if name in (row["text_column"], "Label") or not value:
            continue
        lines.append(f"  {name}: {value}")
    if row["rests_on"]:
        lines.append(f"  Rests on: {', '.join(row['rests_on'])}")
    if row["cited_by"]:
        lines.append(f"  Named by: {', '.join(row['cited_by'])}")
    return "\n".join(lines)


def _n(count: int, noun: str) -> str:
    return f"{count} {noun}{'' if count == 1 else 's'}"


def summary(chain: Dict) -> str:
    facts = chain["facts"]
    by_kind = {k: sum(1 for f in facts if f[0] == k) for k in KIND_ORDER}
    lines = [f"Chain of thought: {chain['chain']}",
             f"{len(chain['links'])} links: {_n(by_kind['D'], 'data line')}, {_n(by_kind['L'], 'logic step')}, "
             f"{_n(by_kind['C'], 'conclusion')}, {_n(by_kind['O'], 'open item')}", "",
             "Link  D    L    C    O   Title"]
    for link in chain["links"]:
        c = link["counts"]
        lines.append(f"{str(link['number']):>4}  {c['data']:<4} {c['logic']:<4} {c['conclusion']:<4} "
                     f"{c['open item']:<3} {link['title']}")
    labels: Dict[str, int] = {}
    for row in facts.values():
        for l in row["labels"]:
            labels[l] = labels.get(l, 0) + 1
    if labels:
        lines += ["", "Data by label: " + ", ".join(f"[{l}] {labels[l]}" for l in LABELS if l in labels)]
    gone = sorted((r for r in facts.values() if r["kind"] in ("data", "logic") and r["state"] in GONE),
                  key=lambda r: sort_key(r["id"]))
    if gone:
        lines.append(f"Data and logic lines kept but replaced or withdrawn: {len(gone)} "
                     f"({', '.join(r['id'] for r in gone)})")
    states: Dict[str, List[Dict]] = {}
    for row in facts.values():
        if row["kind"] == "conclusion":
            states.setdefault(row["state"], []).append(row)
    if states:
        lines += ["", "Conclusions by state: " + ", ".join(f"{s} {len(states[s])}" for s in STATE_NAMES if s in states),
                  "No longer simply holding:"]
        for s in ("replaced", "partly replaced", "weakened", "withdrawn"):
            for row in sorted(states.get(s, []), key=lambda r: sort_key(r["id"])):
                lines.append("  " + brief(row))
    opens = sorted((r for r in facts.values() if r["kind"] == "open item"), key=lambda r: sort_key(r["id"]))
    if opens:
        lines += ["", "Open items:"] + ["  " + brief(r) for r in opens]
    missing = missing_refs(chain)
    if missing or chain["duplicates"]:
        lines += ["", "Problems in chain/ (kit/tests/test_chain.py should catch these):"]
        lines += [f"  {fid} names {', '.join(refs)}, which no row defines" for fid, refs in sorted(missing.items())]
        lines += [f"  {d} is defined more than once" for d in chain["duplicates"]]
    lines += ["", "Look things up:  f7 facts WORDS        f7 facts C8.3 --trace    f7 facts --label F7",
              "                 f7 facts --current WORDS (leaves out replaced lines)    f7 facts --state open",
              "                 f7 facts --json (every row, for scripts)"]
    return "\n".join(lines)


def as_json(chain: Dict, rows: Optional[List[Dict]] = None) -> Dict:
    rows = list(chain["facts"].values()) if rows is None else rows
    return {
        "about": "Rows of the chain of thought in chain/, read as they are by kit/f7kit/facts.py. "
                 "chain/ is the source; this is a view of it, made when asked",
        "chain": chain["chain"],
        "links": chain["links"],
        "count": len(rows),
        "facts": sorted(rows, key=lambda r: sort_key(r["id"])),
    }

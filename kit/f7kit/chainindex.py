"""The chain index: one CHAIN-INDEX.md in each folder of researched data.

The research stays in its folders. This module writes, into each of them, a page in one fixed form that says for
every file what it is, which labels it uses, its sections, and which lines of the chain already cite each section.
A section that no line cites is marked "not in the chain yet": that is the list of what is left to check and fold in (a fact may still be in the chain through another section or file).

    python3 kit/f7.py chain index            # which indexes are out of date, and the totals
    python3 kit/f7.py chain index --write    # write them again (after editing a report or a link)
    python3 kit/f7.py chain index FOLDER     # print one folder's index
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .chain import LABELS, Chain, id_key

INDEX_NAME = "CHAIN-INDEX.md"
# One index per folder: (folder from the repository root, also its subfolders?).
FIXED_FOLDERS: Tuple[Tuple[str, bool], ...] = (
    ("research", False),  # reports 01-11 and the pages at the top; each subfolder has its own index
    ("kit/wine", True), ("kit/gamenative", True), ("kit/manifests", True), ("research/pool", False), ("expert", False),
)
# Not banana/: any pushed file under it starts a full Banana Native build, and an index changes with the chain.
# Machine-written folders: their top level is indexed (FIXED_FOLDERS), not every generated file.
GENERATED = (("research", "pool"), ("expert", "tools"))
SUFFIXES = (".md", ".json", ".txt", ".tsv", ".log")
SKIP_NAMES = (INDEX_NAME,)
SKIP_PARTS = ("patches", "__pycache__", "tests", "node_modules")
NOT_YET = "not cited yet"
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
BOLD_OPENER = re.compile(r"(?:[-*] |\d+\. )?\*\*([^*]+)\*\*")


def folders(root: Path) -> List[Tuple[Path, bool]]:
    out: List[Tuple[Path, bool]] = []
    for name, deep in FIXED_FOLDERS:
        if (root / name).is_dir():
            out.append((root / name, deep))
    for base in ("research", "expert", "chain-inbox"):
        if (root / base).is_dir():
            out += [(d, True) for d in sorted((root / base).iterdir())
                    if d.is_dir() and (base, d.name) not in GENERATED]
    return out


def files_of(folder: Path, deep: bool) -> List[Path]:
    found = folder.rglob("*") if deep else folder.glob("*")
    return sorted(p for p in found if p.is_file() and p.suffix in SUFFIXES and p.name not in SKIP_NAMES
                  and not set(p.relative_to(folder).parts[:-1]) & set(SKIP_PARTS))


def clean(text: str) -> str:
    return re.sub(r"[*`]", "", text).strip()


def headings(lines: List[str]) -> List[Tuple[int, int, str]]:
    """(line index, level, text) of every heading outside code fences."""
    out, fenced = [], False
    for n, l in enumerate(lines):
        if l.lstrip().startswith("```"):
            fenced = not fenced
        m = None if fenced else HEADING.match(l)
        if m:
            out.append((n, len(m.group(1)), clean(m.group(2))))
    return out


def cited_line(lines: List[str], number: str, heading: str) -> Optional[int]:
    """The line a citation points at, found as `chain read` finds it: the heading numbered so, else a looser
    match; a quoted heading may also be the bold words that open a paragraph. None: the file as a whole."""
    if not number and not heading:
        return None
    num = re.escape(number.rstrip(".")) if number else ""
    for exact in (True, False):
        pattern = rf"{num}(?!\d)(?!\.\d)" if exact else rf"(\d+\.)?{num}(\D|$)"

        def hit(text: str) -> bool:
            return bool((num and re.match(pattern, text)) or (heading and heading.lower() in text.lower()))
        for n, l in enumerate(lines):
            if l.startswith("#") and hit(clean(l.lstrip("#"))):
                return n
        for n, l in enumerate(lines):
            m = BOLD_OPENER.match(l)
            if m and hit(m.group(1)):
                return n
    return None


class Index:
    def __init__(self, chain: Optional[Chain] = None):
        self.chain = chain or Chain()
        self.root: Path = self.chain.root or self.chain.folder.parent
        # file (from the root) -> [(row, section number, heading)]
        self.cites: Dict[str, List[Tuple[object, str, str]]] = {}
        for r in self.chain.rows.values():
            for target, number, heading in self.chain.citations(r):
                self.cites.setdefault(self.chain.shown_path(target).replace("\\", "/"), []).append(
                    (r, number, heading))

    # ── one file ─────────────────────────────────────────────────────────────

    def file_entry(self, path: Path) -> Dict:
        rel = str(path.relative_to(self.root)).replace("\\", "/")
        cites = self.cites.get(rel, [])
        entry: Dict = {"path": rel, "title": "", "labels": [], "whole": [], "sections": [], "lost": []}
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            entry["title"] = "(not text)"
            return entry
        lines = text.splitlines()
        entry["labels"] = [lab for lab in LABELS if lab in text]
        if path.suffix != ".md":
            entry["title"] = self._describe(path, text)
            entry["whole"] = self._ids(r for r, _, _ in cites)
            return entry
        heads = headings(lines)
        entry["title"] = heads[0][2] if heads else "(no heading)"
        by_section: Dict[int, List] = {}
        for r, number, heading in cites:
            n = cited_line(lines, number, heading)
            if n is None:
                if number or heading:
                    entry["lost"].append(f"{r.id} cites " + (f"section {number}" if number else f'"{heading}"'))
                else:
                    entry["whole"].append(r)
                continue
            owner = max((i for i, (start, _, _) in enumerate(heads) if start <= n), default=None)
            if owner is None:
                entry["whole"].append(r)
            else:
                by_section.setdefault(owner, []).append(r)
        entry["whole"] = self._ids(entry["whole"])
        covered = bool(entry["whole"])
        # a section counts as in the chain when a line cites it, a section above it, or one inside it
        for i, (start, level, text_) in enumerate(heads):
            if i == 0 and level == 1:
                continue
            own = self._ids(by_section.get(i, []))
            above = any(by_section.get(j) for j in self._ancestors(heads, i))
            below = any(by_section.get(j) for j in self._descendants(heads, i))
            entry["sections"].append({"level": level, "heading": text_, "ids": own,
                                      "covered": bool(own) or above or below or covered,
                                      "how": "" if own else ("by its parent section" if above else
                                                             "inside it" if below else
                                                             "the file as a whole" if covered else "")})
        return entry

    @staticmethod
    def _ancestors(heads, i: int) -> List[int]:
        out, level = [], heads[i][1]
        for j in range(i - 1, -1, -1):
            if heads[j][1] < level:
                out.append(j)
                level = heads[j][1]
        return out

    @staticmethod
    def _descendants(heads, i: int) -> List[int]:
        out = []
        for j in range(i + 1, len(heads)):
            if heads[j][1] <= heads[i][1]:
                break
            out.append(j)
        return out

    @staticmethod
    def _ids(rows) -> List[str]:
        return sorted({r.id for r in rows}, key=id_key)

    @staticmethod
    def _describe(path: Path, text: str) -> str:
        if path.suffix == ".json":
            try:
                data = json.loads(text)
            except ValueError:
                return "JSON (does not parse)"
            if isinstance(data, dict):
                keys = list(data)
                return "JSON object: " + ", ".join(f"`{k}`" for k in keys[:12]) + (" …" if len(keys) > 12 else "")
            if isinstance(data, list):
                inner = data[0] if data else None
                keys = ", ".join(f"`{k}`" for k in list(inner)[:10]) if isinstance(inner, dict) else ""
                return f"JSON list of {len(data)}" + (f", each with {keys}" if keys else "")
            return "JSON value"
        first = next((l.strip() for l in text.splitlines() if l.strip()), "")
        kind = {".tsv": "Table (tab-separated)", ".log": "Log", ".txt": "Text"}.get(path.suffix, "Text")
        return f"{kind}, {len(text.splitlines())} lines; first: {first[:90]}"

    # ── one folder ───────────────────────────────────────────────────────────

    def render(self, folder: Path, deep: bool) -> str:
        entries = [self.file_entry(p) for p in files_of(folder, deep)]
        rel = str(folder.relative_to(self.root)).replace("\\", "/")
        sections = [s for e in entries for s in e["sections"]]
        open_sections = [s for s in sections if not s["covered"]]
        uncited = [e for e in entries if not e["whole"] and not any(s["ids"] for s in e["sections"])]
        out = [f"# Chain index: {rel}", "",
               "Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's "
               "research onto the chain of thought (`chain/`): for each file its sections and the chain lines "
               f"that cite them. \"{NOT_YET}\" marks a section no line cites, itself, above it or inside it: "
               "what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited "
               "section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.", "",
               f"- Files: {len(entries)}; cited by the chain: {len(entries) - len(uncited)}; not cited: {len(uncited)}.",
               f"- Sections: {len(sections)}; in the chain: {len(sections) - len(open_sections)}; "
               f"{NOT_YET}: {len(open_sections)}.",
               "- Labels: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other] other "
               "hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead]."]
        if not deep:
            out.append("- This index covers the files directly in this folder; each subfolder has its own.")
        if uncited:
            out += ["", "## Files no chain line cites", ""]
            out += [f"- `{os.path.relpath(e['path'], rel)}`: {e['title']}" for e in uncited]
        out += ["", "## Files", ""]
        for e in entries:
            name = os.path.relpath(e["path"], rel).replace("\\", "/")
            out += [f"### {name}", "", f"- **Title:** {e['title']}",
                    f"- **Labels used:** {' '.join(e['labels']) or 'none'}",
                    f"- **Cited as a whole by:** {', '.join(e['whole']) or 'no line'}"]
            if e["lost"]:
                out.append(f"- **Citations whose section was not found:** {'; '.join(sorted(e['lost']))}")
            if e["sections"]:
                out += ["", "| Section | Chain lines |", "|---|---|"]
                for s in e["sections"]:
                    cell = ", ".join(s["ids"]) or (f"({s['how']})" if s["covered"] else f"**{NOT_YET}**")
                    indent = "· " * max(0, s["level"] - 2)
                    out.append(f"| {indent}{s['heading'].replace('|', '/')} | {cell} |")
            out.append("")
        return "\n".join(out).rstrip() + "\n"

    def stale(self) -> List[str]:
        """Folders whose index is missing or no longer what `--write` would write."""
        out = []
        for folder, deep in folders(self.root):
            page = folder / INDEX_NAME
            if not page.is_file() or page.read_text(encoding="utf-8") != self.render(folder, deep):
                out.append(str(folder.relative_to(self.root)).replace("\\", "/"))
        return out

    def write(self) -> List[str]:
        done = []
        for folder, deep in folders(self.root):
            page, text = folder / INDEX_NAME, self.render(folder, deep)
            if not page.is_file() or page.read_text(encoding="utf-8") != text:
                page.write_text(text, encoding="utf-8")
                done.append(str(page.relative_to(self.root)).replace("\\", "/"))
        return done

    def totals(self) -> List[Tuple[str, int, int, int, int]]:
        """(folder, files, files not cited, sections, sections not in the chain yet)."""
        out = []
        for folder, deep in folders(self.root):
            entries = [self.file_entry(p) for p in files_of(folder, deep)]
            sections = [s for e in entries for s in e["sections"]]
            out.append((str(folder.relative_to(self.root)).replace("\\", "/"), len(entries),
                        sum(1 for e in entries if not e["whole"] and not any(s["ids"] for s in e["sections"])),
                        len(sections), sum(1 for s in sections if not s["covered"])))
        return out


def render_totals(index: Index) -> str:
    rows = index.totals()
    out = [f"{'folder':<52}{'files':>6}{'uncited':>9}{'sections':>10}{"uncited":>9}"]
    out += [f"{name:<52}{f:>6}{u:>9}{s:>10}{n:>9}" for name, f, u, s, n in rows]
    out.append(f"{'all':<52}{sum(r[1] for r in rows):>6}{sum(r[2] for r in rows):>9}"
               f"{sum(r[3] for r in rows):>10}{sum(r[4] for r in rows):>9}")
    return "\n".join(out)

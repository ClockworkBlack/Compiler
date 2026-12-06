"""The chain index: one CHAIN-INDEX.md in each folder of researched data.

The research stays in its folders. This module writes, into each of them, a page in one fixed form that says for
every file what it is, which labels it uses, its sections, and which lines of the chain already cite each section.
A section that no line cites is marked "not cited yet": that is the list of what is left to check and fold in (a
fact may still be in the chain through another section or file).

Beside each index it writes CHAIN-QUEUE.json, the same list for a program or an agent: every section not cited yet,
with where it starts, how much it holds, the labels in it, the links it most likely belongs to and whether it is
ready to fold in (it holds facts and they carry labels), needs a label first, or holds nothing to fold in.

    python3 kit/f7.py chain index            # which indexes are out of date, and the totals
    python3 kit/f7.py chain index --write    # write them again (after editing a report or a link)
    python3 kit/f7.py chain index FOLDER     # print one folder's index
    python3 kit/f7.py chain queue            # the queue's totals, by folder and by link
    python3 kit/f7.py chain queue FOLDER     # one folder's queue (--link N, --status ready)
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .chain import LABELS, Chain, id_key
from .inbox import Inbox

INDEX_NAME = "CHAIN-INDEX.md"
# One index per folder: (folder from the repository root, also its subfolders?).
FIXED_FOLDERS: Tuple[Tuple[str, bool], ...] = (
    ("research", False),  # reports 01-11 and the pages at the top; each subfolder has its own index
    ("kit/wine", True), ("kit/gamenative", True), ("kit/manifests", True), ("research/pool", False), ("expert", False),
)
# Not banana/: any pushed file under it starts a full Banana Native build, and an index changes with the chain.
# Machine-written folders: their top level is indexed (FIXED_FOLDERS), not every generated file.
GENERATED = (("research", "pool"), ("expert", "tools"), ("chain-inbox", "judge"),
             ("chain-inbox", "rejected-data"))
SUFFIXES = (".md", ".json", ".txt", ".tsv", ".log")
QUEUE_NAME = "CHAIN-QUEUE.json"
# DIGEST.md: the source pool rewrites it every day; an index of it would be out of date after every run
SKIP_NAMES = (INDEX_NAME, QUEUE_NAME, "DIGEST.md")
SKIP_PARTS = ("patches", "__pycache__", "tests", "node_modules")
NOT_YET = "not cited yet"
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
BOLD_OPENER = re.compile(r"(?:[-*] |\d+\. )?\*\*([^*]+)\*\*")

# The queue. A section's status: ready (facts with labels), label (facts, but no label on them yet), none (a
# heading over its subsections, a list of contents or sources, a few words: nothing to fold in).
READY, NEEDS_LABEL, NOTHING = "ready", "needs a label", "nothing to fold in"
# staged: a line in chain-inbox/ cites the section (read and staged, not folded into the chain yet)
STAGED = "staged"
STATUSES = (READY, NEEDS_LABEL, STAGED, NOTHING)
NAVIGATION = re.compile(r"^(\d+[.)]?\s*)?(contents|sources?|references|see also|reading order|how to read( it| this)?|"
                        r"files|what is (here|in this folder)|index|links|glossary|labels)\b", re.I)
FACT = re.compile(r"\d")
URL = re.compile(r"https?://|\]\(")
# Words that point at a link of the chain (lower case; counted in the heading, the file's path and the text).
LINK_WORDS: Dict[int, Tuple[str, ...]] = {
    1: ("gta vi", "route", "recompil"),
    2: ("recomp", "static recompilation", "native port", "arm64 build"),
    3: ("eden", "emulator", "runner", "yuzu"),
    4: ("gpl", "licence", "license", "thin shell", "do not build", "one app"),
    5: ("heat", "thermal", "throttl", "headroom", "skin", "cooler", "temperature", "cool start"),
    6: ("flicker", "pop-in", "cave wall", "draw loss", "gold", "culling"),
    7: ("floor", "late frame", "frame pacing", "frame time", "cap ", "limiter", "30 fps"),
    8: ("activation", "launcher", "rockstar", "cd key", "steam client", "social club", "enhanced"),
    9: ("prediction", "we expect"),
    10: ("firmware", "one ui", "bootloader", "kernel", "android 16", "android 17", "zram", "ram plus", "knox",
         "samsung", "memory map", "max_map_count"),
    11: ("adreno", "qualcomm", "kgsl", "gpu clock", "512.800", "vulkan 1.", "extension"),
    12: ("turnip", "mesa", "freedreno", "adrenotools", "lrz", "tu_debug"),
    13: ("wine", "proton", "fex", "tso", "arm64ec", "ntsync"),
    14: ("dxvk", "d3d11", "direct3d 11", "dxgi"),
    15: ("vkd3d", "d3d12", "directx 12", "feature level", "shader model"),
    16: ("gamenative", "apk", "prerelease", "wrapper archive", "pull request #"),
    17: ("edit container", "environment variable", "preset", "setting", "menu"),
    18: ("banana native", "bananative", "pipeline cache", "prewarm", "ocarina", "frame generation"),
    19: ("dolphin", "nfl street", "harkinian", "gamecube", "efb"),
    20: ("error bar", "repeat run", "repeat-run", "confidence", "variance", "predictive model", "frame-time model",
         "thermal model", "prediction", "sample size", "measurement"),
}
# Where a folder's research mostly belongs when the words do not say.
FOLDER_LINKS: Dict[str, Tuple[int, ...]] = {
    "research/12-fold7-heat-fix": (5, 6), "research/13-banana-native": (18,),
    "research/13-fold7-firmware-and-android": (10,), "research/13-measurement-gaps": (9,),
    "research/13-wine-proton": (13,), "research/adreno-830": (11,), "research/fps": (7,),
    "research/gamenative": (16, 17), "research/memory-maps": (10,), "research/objects": (6,),
    "research/turnip-adreno830": (12,), "research/upstream-dxvk": (14,), "research/vulkan": (11,),
    "expert/dolphin": (19,), "expert/dxvk": (14,), "expert/fex": (13,), "expert/mesa": (12,),
    "kit/wine": (8, 13), "kit/gamenative": (16,), "chain-inbox/2026-12-04-fold7-runs": (5,),
}


# Folders whose every statement has one source, said at the top of the folder: a section there without a label
# of its own takes this one.
FOLDER_LABEL: Dict[str, Tuple[str, str]] = {
    name: ("[doc]", "expert/README.md: every statement was read in the project's source at the pin each file names")
    for name in ("expert/dolphin", "expert/dxvk", "expert/fex", "expert/mesa")
}


def posix(path) -> str:
    return str(path).replace("\\", "/")


def likely_links(folder: str, path: str, heading: str, body: str) -> List[int]:
    """The two links whose words a section uses most, else the folder's own."""
    head, where, text = heading.lower(), path.lower(), body.lower()
    score = {n: sum(3 * head.count(w) + 2 * where.count(w.strip()) + text.count(w) for w in words)
             for n, words in LINK_WORDS.items()}
    best = sorted((n for n in score if score[n] >= 3), key=lambda n: (-score[n], n))[:2]
    return best or list(FOLDER_LINKS.get(folder, ()))


def folders(root: Path) -> List[Tuple[Path, bool]]:
    out: List[Tuple[Path, bool]] = []
    for name, deep in FIXED_FOLDERS:
        if (root / name).is_dir():
            out.append((root / name, deep))
    for base in ("research", "expert", "chain-inbox"):
        if (root / base).is_dir():
            out += [(d, True) for d in sorted((root / base).iterdir(), key=lambda d: d.name)
                    if d.is_dir() and (base, d.name) not in GENERATED]
    return out


def files_of(folder: Path, deep: bool) -> List[Path]:
    found = folder.rglob("*") if deep else folder.glob("*")
    # sorted by the parts as written: Windows would otherwise order paths without regard to case
    return sorted((p for p in found if p.is_file() and p.suffix in SUFFIXES and p.name not in SKIP_NAMES
                   and not set(p.relative_to(folder).parts[:-1]) & set(SKIP_PARTS)),
                  key=lambda p: p.relative_to(folder).parts)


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
        # file -> [(staged ID, section number, heading)] from chain-inbox/; slice files are staging, not research
        self.inbox = Inbox(self.root, self.chain)
        self.staged = self.inbox.staged_citations()
        self.slice_files = {s.rel: s for s in self.inbox.slices}
        # the README of a folder of slices summarises them: staging too, not research to queue
        self.slice_summaries = {posix(Path(rel).parent / "README.md") for rel in self.slice_files}

    # ── one file ─────────────────────────────────────────────────────────────

    def file_entry(self, path: Path) -> Dict:
        rel = posix(path.relative_to(self.root))
        cites = self.cites.get(rel, [])
        entry: Dict = {"path": rel, "title": "", "labels": [], "whole": [], "sections": [], "lost": []}
        if rel in self.slice_files:
            sl = self.slice_files[rel]
            kinds = [r["kind"] for r in sl.rows]
            entry.update({"title": sl.title, "labels": [lab for lab in LABELS if lab in sl.text],
                          "staging": f"{len(sl.sections)} sections read; staged {kinds.count('D')} data, "
                                     f"{kinds.count('L')} logic, {kinds.count('O')} open items (not in the chain yet)"})
            return entry
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            entry["title"] = "(not text)"
            return entry
        if rel in self.slice_summaries:
            heads0 = headings(text.splitlines())
            entry.update({"title": heads0[0][2] if heads0 else "(no heading)",
                          "labels": [lab for lab in LABELS if lab in text],
                          "staging": "the summary of this folder's slice files (not in the chain yet)"})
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
        staged_by: Dict[int, List[str]] = {}
        for sid, number, heading in self.staged.get(rel, []):
            n = cited_line(lines, number, heading)
            owner = None if n is None else max((i for i, (start, _, _) in enumerate(heads) if start <= n),
                                               default=None)
            if owner is not None:
                staged_by.setdefault(owner, []).append(sid)
        # a section counts as in the chain when a line cites it, a section above it, or one inside it
        for i, (start, level, text_) in enumerate(heads):
            if i == 0 and level == 1:
                continue
            own = self._ids(by_section.get(i, []))
            above = any(by_section.get(j) for j in self._ancestors(heads, i))
            below = any(by_section.get(j) for j in self._descendants(heads, i))
            end = heads[i + 1][0] if i + 1 < len(heads) else len(lines)
            staged = sorted(set(staged_by.get(i, []) + [x for j in self._ancestors(heads, i) + self._descendants(heads, i)
                                                         for x in staged_by.get(j, [])]))
            entry["sections"].append({"level": level, "heading": text_, "ids": own, "line": start + 1,
                                      "body": "\n".join(lines[start + 1:end]),
                                      "parent": bool(self._descendants(heads, i)), "staged": staged,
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
        rel = posix(folder.relative_to(self.root))
        queue = self.queue(folder, deep, entries)
        count = {k: sum(1 for q in queue if q["status"] == k) for k in STATUSES}
        where = (f"`{QUEUE_NAME}` (`python3 kit/f7.py chain queue {rel}`)" if queue else "none here")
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
               f"- The same list for a program, {where}: "
               f"{count[READY]} ready to fold in, {count[NEEDS_LABEL]} need a label first, "
               f"{count[STAGED]} staged in `chain-inbox/` (read, waiting to be folded in), "
               f"{count[NOTHING]} hold nothing to fold in.",
               "- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] "
               "another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or "
               "documentation, [vendor], [report], [inferred], [lead]."]
        if not deep:
            out.append("- This index covers the files directly in this folder; each subfolder has its own.")
        if uncited:
            out += ["", "## Files no chain line cites", ""]
            out += [f"- `{posix(os.path.relpath(e['path'], rel))}`: {e['title']}" for e in uncited]
        out += ["", "## Files", ""]
        for e in entries:
            name = posix(os.path.relpath(e["path"], rel))
            out += [f"### {name}", "", f"- **Title:** {e['title']}",
                    f"- **Labels used:** {' '.join(e['labels']) or 'none'}",
                    f"- **Cited as a whole by:** {', '.join(e['whole']) or 'no line'}"]
            if e.get("staging"):
                out.append(f"- **Staging for the chain:** {e['staging']}")
            if e["lost"]:
                out.append(f"- **Citations whose section was not found:** {'; '.join(sorted(e['lost']))}")
            if e["sections"]:
                out += ["", "| Section | Chain lines |", "|---|---|"]
                for s in e["sections"]:
                    cell = ", ".join(s["ids"]) or (f"({s['how']})" if s["covered"] else f"**{NOT_YET}**" + (
                        f"; staged as {', '.join(s['staged'][:4])}" + (" …" if len(s["staged"]) > 4 else "")
                        if s["staged"] else ""))
                    indent = "· " * max(0, s["level"] - 2)
                    out.append(f"| {indent}{s['heading'].replace('|', '/')} | {cell} |")
            out.append("")
        return "\n".join(out).rstrip() + "\n"

    # ── the queue ────────────────────────────────────────────────────────────

    def queue(self, folder: Path, deep: bool, entries: Optional[List[Dict]] = None) -> List[Dict]:
        """Every section of the folder that no chain line cites, in the order of the files."""
        rel = posix(folder.relative_to(self.root))
        out: List[Dict] = []
        for e in entries if entries is not None else [self.file_entry(p) for p in files_of(folder, deep)]:
            for s in e["sections"]:
                if s["covered"]:
                    continue
                body = s["body"]
                words = len(body.split())
                labels = {lab: body.count(lab) for lab in LABELS if lab in body}
                facts = sum(1 for l in body.splitlines() if FACT.search(l))
                if s["staged"]:
                    status = STAGED
                elif rel.startswith("chain-inbox/"):
                    # the inbox's own files are staging, not research: their lines are staged where they stand.
                    # Queued, they were staged a second time (the QA lines of 4 Dec restate the RD lines).
                    status = NOTHING
                elif NAVIGATION.match(s["heading"]) or words < 25 or (s["parent"] and facts < 2):
                    status = NOTHING
                elif labels or rel in FOLDER_LABEL:
                    status = READY
                else:
                    status = NEEDS_LABEL
                out.append({"file": e["path"], "line": s["line"], "section": s["heading"], "level": s["level"],
                            "words": words, "lines_with_figures": facts,
                            "sources": sum(1 for l in body.splitlines() if URL.search(l)),
                            "labels": labels, "file_labels": e["labels"],
                            "folder_label": FOLDER_LABEL.get(rel, ("", ""))[0], "links": likely_links(rel, e["path"], s["heading"], body),
                            "status": status, **({"staged_as": s["staged"]} if s["staged"] else {})})
        return out

    def render_queue(self, folder: Path, deep: bool) -> str:
        """One entry a line, so a change to a report changes only its own lines."""
        rel = posix(folder.relative_to(self.root))
        head = {"folder": rel, "written_by": "python3 kit/f7.py chain index --write",
                "what": "Sections of this folder that no chain line cites yet. status: ready = facts with labels; "
                        "staged = read, and its facts staged in chain-inbox/ (staged_as: the staged IDs; "
                        "chain-inbox/STAGED.json holds them as data), waiting to be folded in; "
                        "needs a label = facts whose source is not labelled in the section (file_labels: the labels the rest of the file uses); folder_label = the one label every statement of the folder carries, where its README says so; nothing to fold in = a heading "
                        "over its subsections, contents, sources or a few words. links = the chain links the "
                        "section most likely belongs to (by its words; a guess to start from). Read a section "
                        "at file:line; cite it from a chain line and it leaves this list."}
        rows = [json.dumps(q, ensure_ascii=False, sort_keys=True) for q in self.queue(folder, deep)]
        return ("{\n" + ",\n".join(f' {json.dumps(k)}: {json.dumps(v)}' for k, v in head.items())
                + ',\n "sections": [' + ("\n  " + ",\n  ".join(rows) + "\n " if rows else "") + "]\n}\n")

    def pages(self):
        for folder, deep in folders(self.root):
            yield folder / INDEX_NAME, self.render(folder, deep)
            # no queue file where nothing waits (kit/manifests holds only JSON, and reads every .json as a manifest)
            yield folder / QUEUE_NAME, self.render_queue(folder, deep) if self.queue(folder, deep) else None

    @staticmethod
    def _same(page: Path, text: Optional[str]) -> bool:
        if text is None:
            return not page.exists()
        return page.is_file() and page.read_text(encoding="utf-8") == text

    def stale(self) -> List[str]:
        """Folders whose index or queue is missing or no longer what `--write` would write."""
        out = []
        for page, text in self.pages():
            name = posix(page.parent.relative_to(self.root))
            if not self._same(page, text) and name not in out:
                out.append(name)
        return out

    def write(self) -> List[str]:
        done = []
        for page, text in self.pages():
            if self._same(page, text):
                continue
            if text is None:
                page.unlink()
            else:
                with open(page, "w", encoding="utf-8", newline="\n") as f:
                    f.write(text)
            done.append(posix(page.relative_to(self.root)))
        return done

    def totals(self) -> List[Tuple[str, int, int, int, int]]:
        """(folder, files, files not cited, sections, sections not in the chain yet)."""
        out = []
        for folder, deep in folders(self.root):
            entries = [self.file_entry(p) for p in files_of(folder, deep)]
            sections = [s for e in entries for s in e["sections"]]
            out.append((posix(folder.relative_to(self.root)), len(entries),
                        sum(1 for e in entries if not e["whole"] and not any(s["ids"] for s in e["sections"])),
                        len(sections), sum(1 for s in sections if not s["covered"])))
        return out


def render_totals(index: Index) -> str:
    rows = index.totals()
    out = [f"{'folder':<52}{'files':>6}{'uncited':>9}{'sections':>10}{'uncited':>9}"]
    out += [f"{name:<52}{f:>6}{u:>9}{s:>10}{n:>9}" for name, f, u, s, n in rows]
    out.append(f"{'all':<52}{sum(r[1] for r in rows):>6}{sum(r[2] for r in rows):>9}"
               f"{sum(r[3] for r in rows):>10}{sum(r[4] for r in rows):>9}")
    return "\n".join(out)


def render_queue_totals(index: Index) -> str:
    """The queue by folder and by likely link: how much is ready, needs a label, or holds nothing."""
    by_folder, by_link = [], {}
    for folder, deep in folders(index.root):
        q = index.queue(folder, deep)
        by_folder.append((posix(folder.relative_to(index.root)),
                          *(sum(1 for x in q if x["status"] == k) for k in (READY, NEEDS_LABEL, STAGED, NOTHING))))
        for x in q:
            if x["status"] in (READY, NEEDS_LABEL, STAGED):
                for n in x["links"] or [0]:
                    by_link.setdefault(n, [0, 0, 0])[(READY, NEEDS_LABEL, STAGED).index(x["status"])] += 1
    out = [f"{'folder':<52}{'ready':>7}{'label':>7}{'staged':>8}{'nothing':>9}"]
    out += [f"{name:<52}{a:>7}{b:>7}{s:>8}{c:>9}" for name, a, b, s, c in by_folder]
    out.append(f"{'all':<52}" + "".join(f"{sum(r[i] for r in by_folder):>{w}}" for i, w in ((1, 7), (2, 7), (3, 8), (4, 9))))
    out += ["", f"{'likely link (a section can count for two)':<52}{'ready':>7}{'label':>7}{'staged':>8}"]
    out += [f"{('link ' + str(n)) if n else 'no link found':<52}{a:>7}{b:>7}{s:>8}"
            for n, (a, b, s) in sorted(by_link.items())]
    return "\n".join(out)

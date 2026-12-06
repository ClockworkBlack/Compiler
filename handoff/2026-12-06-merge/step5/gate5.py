"""Step 5, the scripted gate on an agent's decisions, before the lead reads them. Per fold it checks:
 - the cells its kind needs, and a label from the project's set;
 - the fact's length (over 350 bytes: a flag) and no staged-ID marker left at its end;
 - every figure, version and hash the fold adds beyond its staged line occurs in a file its source cell links
   (else: a flag for the lead), and every hash it names in the pinned clones or the repository where it cannot be
   found in its source;
 - no range across links ("D10.1-D11.2", "D10.1 to D11.2"), no ID of a retired link (21-45);
 - no model name, e-mail address, UTC offset, time-zone name or device serial;
 - its marks name standing lines and their notes no IDs; each edit's old text occurs once in its line;
 - its link exists and is not retired.
Usage: gate5.py OUTDIR. Prints one line per problem; the lead reads every flag at its source."""
import os, json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler')
SRC = Path(os.environ.get('EXPERT_SRC') or Path.home() / '.cache' / 'expert-src')  # expert/tools/fetch_sources.sh
CLONES = [SRC / p for p in ('mesa', 'dxvk', 'fex', 'dolphin', 'gn')]
out = Path(sys.argv[1])
ch = Chain(R / 'chain', root=R)
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
staged = {l['id']: dict(l, file=sl['file']) for sl in st['slices'] for l in sl['lines']}
LABELS = re.compile(r"\[(F7|F7-other|8E|other|doc|vendor|report|inferred|lead)\]")
NEED = {"D": ["fact", "label", "source"], "L": ["from", "therefore"], "C": ["from", "conclusion", "status"],
        "O": ["the missing data", "how to get it", "needs", "we expect", "it decides"],
        "S": ["setting", "where", "effect", "state", "from"], "B": ["build", "rests on", "proof", "status"]}
TEXT = {"D": "fact", "L": "therefore", "C": "conclusion", "O": "the missing data", "S": "setting", "B": "build"}
NUM = re.compile(r"(?<![\w.])\d[\d,.]*\d(?![\w])|(?<![\w.])\d(?![\w.])")
HASH = re.compile(r"\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b")
CROSS = re.compile(r"\b([DLCOSBM])(\d+)\.(\d+)\s*(?:-|–|to)\s*([DLCOSBM])(\d+)\.(\d+)\b")
OLD = re.compile(r"\b[DLCOSBM](2[1-9]|3\d|4[0-5])\.\d+\b")
BAD = [(re.compile(r"\b(Opus|Sonnet|Haiku|claude-[a-z0-9-]+)\b"), "a model name"),
       (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "an e-mail address"),
       (re.compile(r"(UTC|GMT)\s*[+−-]\s*\d|[+−-](0\d|1[0-4]):?[0-5]\d\b(?!\s*(°|%|MHz|mV|mA|ms|s\b))"), "a UTC offset"),
       (re.compile(r"\b(CET|CEST|EST|EDT|PST|PDT|CST|CDT|MST|MDT|BST|IST|JST|AEST)\b|\b(Europe|America|Asia|Australia)/[A-Z]"), "a time-zone name"),
       (re.compile(r"\bR[0-9A-Z]{10}\b|\bserialno\b|ro\.serialno"), "a device serial")]
STAGED_MARK = re.compile(r"\(\s*[A-Z]{1,3}[DLCOSB]\d+\s*\)\s*\.?\s*$")
LINK = re.compile(r"\]\(([^)\s]+)\)")

def files_of(cell, base):
    fs = []
    for t in LINK.findall(cell):
        if "://" in t or t.startswith("#"):
            continue
        p = (base / t.split("#")[0]).resolve()
        if p.is_file():
            fs.append(p)
    for m in re.finditer(r"`((?:research|kit|chain|expert|chain-inbox|handoff|banana)/[^`\s]+)`", cell):
        p = R / m.group(1)
        if p.is_file():
            fs.append(p)
    return fs

def in_clones(h):
    for c in CLONES:
        if c.is_dir() and subprocess.run(["git", "-C", str(c), "cat-file", "-e", h + "^{commit}"],
                                         capture_output=True).returncode == 0:
            return True
    return False

probs = []
def flag(sid, msg):
    probs.append(f"{sid}: {msg}")

decs = [json.loads(l) for l in open(out / 'decisions.jsonl', encoding='utf-8') if l.strip()]
seen = set()
for d in decs:
    if 'edit' in d:
        r = ch.rows.get(d['edit'])
        if r is None:
            flag(d['edit'], "edit of a line that does not exist"); continue
        cur = r.cells.get(d['column'], '')
        if cur.count(d['old']) != 1:
            flag(d['edit'], f"edit: old text occurs {cur.count(d['old'])} times in its {d['column']}")
        for rx, what in BAD:
            if rx.search(d['new']):
                flag(d['edit'], f"edit names {what}")
        continue
    sid = d.get('staged')
    if sid in seen:
        flag(sid, "decided twice")
    seen.add(sid)
    s = staged.get(sid)
    if s is None:
        flag(sid, "not a live staged line"); continue
    if d['action'] == 'held':
        t = d.get('same_as', '')
        if t not in ch.rows and t not in staged:
            flag(sid, f"held as {t}, which is no line")
        elif t in ch.rows and not ch.rows[t].stands:
            flag(sid, f"held as {t}, which no longer stands")
        continue
    if d['action'] == 'hold':
        if not d.get('reason'):
            flag(sid, "hold without a reason")
        continue
    link = int(d.get('link', 0))
    if not 1 <= link <= 20:
        flag(sid, f"link {link} is not one of links 1-20")
    base = (R / s['file']).parent
    src_files = files_of(s.get('source_text') or '', base)
    src_text = "\n".join(p.read_text(encoding='utf-8', errors='replace') for p in src_files)
    parts = d.get('parts') or [{"kind": d.get('kind'), "cells": d.get('cells', {})}]
    for i, p in enumerate(parts):
        k, c = p.get('kind'), p.get('cells', {})
        tag = sid + (f" part {i}" if len(parts) > 1 else "")
        for col in NEED.get(k, []):
            if not c.get(col, '').strip():
                flag(tag, f"empty {col}")
        t = c.get(TEXT.get(k, 'fact'), '')
        if k == 'D':
            if not LABELS.search(c.get('label', '')):
                flag(tag, f"label {c.get('label')!r} is not from the set")
            if len(t.encode()) > 350:
                flag(tag, f"fact is {len(t.encode())} bytes")
            more = files_of(c.get('source', ''), base)
            extra = "\n".join(x.read_text(encoding='utf-8', errors='replace') for x in more if x not in src_files)
            hay = s['text'] + "\n" + src_text + "\n" + extra
            new_nums = [n for n in set(NUM.findall(t)) if n not in s['text']]
            miss = [n for n in new_nums if n not in hay and n.replace(",", "") not in hay]
            if miss:
                flag(tag, f"figures not in its staged text or its source files: {', '.join(sorted(miss))}")
            for h in set(HASH.findall(t + " " + c.get('source', ''))):
                if h not in hay and not in_clones(h):
                    flag(tag, f"hash {h} is in neither its sources nor the clones")
        for col, v in c.items():
            for m in CROSS.finditer(v):
                if m.group(2) != m.group(5):
                    flag(tag, f"a range across links in {col}: {m.group(0)}")
            for m in OLD.finditer(v):
                flag(tag, f"an ID of a retired link in {col}: {m.group(0)}")
            for rx, what in BAD:
                mm = rx.search(v)
                if mm and not (what == "a time-zone name" and mm.group(0) in s['text'] + src_text):
                    flag(tag, f"{col} names {what}: {mm.group(0)!r}")
            if STAGED_MARK.search(v):
                flag(tag, f"{col} ends with a staged-ID marker")
    for m in d.get('marks', []):
        r = ch.rows.get(m.get('id'))
        if r is None:
            flag(sid, f"mark on {m.get('id')}, which is no line")
        elif not r.stands:
            flag(sid, f"mark on {m['id']}, which no longer stands")
        if re.search(r"\b[DLCOSBM]\d+\.\d+\b|\b[A-Z]{1,3}[DLCOSB]\d+\b", m.get('note', '')):
            flag(sid, f"mark note names an ID: {m.get('note')!r}")
        if m.get('how') not in ("replaced", "partly replaced", "answered", "withdrawn", "refined"):
            flag(sid, f"mark how {m.get('how')!r}")
    if not d.get('checked'):
        flag(sid, "no checked")
print("\n".join(probs) if probs else "no problems")
print(f"{len(decs)} decisions read; {len(probs)} flags")

"""Step 5, the lead's check of an agent's decisions: per decision, what it changes against the staged line (a word
diff of the text, the label, the source), its link against the one the line names, its marks and edits, and the
agent's notes row. Usage: review.py OUTDIR [--all] (without --all, folds whose text, label and source are unchanged
and that carry no mark are only counted)."""
import csv, difflib, json, re, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler')
out = Path(sys.argv[1])
ALL = '--all' in sys.argv
ch = Chain(R / 'chain', root=R)
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
staged = {l['id']: dict(l, file=sl['file']) for sl in st['slices'] for l in sl['lines']}
notes = {}
if (out / 'notes.tsv').exists():
    for r in csv.DictReader(open(out / 'notes.tsv', encoding='utf-8'), delimiter='\t'):
        notes[r.get('staged', '')] = r
decs = [json.loads(l) for l in open(out / 'decisions.jsonl', encoding='utf-8') if l.strip()]

def wdiff(a, b):
    a, b = a.split(), b.split()
    o = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        o.append(f"[-{' '.join(a[i1:i2])}-]" if i2 > i1 else "")
        o[-1] += f"{{+{' '.join(b[j1:j2])}+}}" if j2 > j1 else ""
    return " ".join(x for x in o if x)

TEXT = {"D": "fact", "L": "therefore", "C": "conclusion", "O": "the missing data"}
plain = 0
counts = {}
for d in decs:
    if 'edit' in d:
        print(f"EDIT {d['edit']} [{d['column']}]: {wdiff(d['old'], d['new'])}\n   why: {d.get('why', '')}")
        cur = ch.rows[d['edit']].cells.get(d['column'], '') if d['edit'] in ch.rows else None
        if cur is None or cur.count(d['old']) != 1:
            print("   !! old text is not once in the line as it stands")
        continue
    sid, act = d['staged'], d['action']
    counts[act] = counts.get(act, 0) + 1
    s = staged.get(sid)
    if s is None:
        print(f"!! {sid}: not a live staged line"); continue
    n = notes.get(sid, {})
    if act == 'held':
        tgt = d['same_as']
        tt = ch.rows[tgt].cells.get(TEXT.get(ch.rows[tgt].kind, 'fact'), '') if tgt in ch.rows else '(staged)'
        print(f"HELD {sid} = {tgt}\n   staged: {s['text']}\n   chain:  {tt[:600]}\n   checked: {d.get('checked', '')[:300]}")
        continue
    if act == 'hold':
        print(f"HOLD {sid}: {d.get('reason', '')}\n   staged: {s['text'][:300]}")
        continue
    parts = d.get('parts') or [{"kind": d['kind'], "cells": d['cells']}]
    link_named = (s.get('links') or [None])[0]
    flags = []
    if int(d['link']) != (link_named or -1):
        flags.append(f"link {d['link']} (named {link_named})")
    if d.get('marks'):
        flags.append("marks " + "; ".join(f"{m['how']} {m['id']}: {m.get('note', '')}" for m in d['marks']))
    if n.get('sure', 'yes').strip().lower() not in ('yes', ''):
        flags.append("UNSURE " + n['sure'])
    if n.get('discrepancy', 'none').strip().lower() not in ('none', ''):
        flags.append("discrepancy: " + n['discrepancy'])
    body = []
    for p in parts:
        k, c = p['kind'], p['cells']
        t = c.get(TEXT[k], '')
        if k == 'D':
            if c.get('label', '').strip() != (s.get('label') or '').strip():
                body.append(f"   label: {s.get('label')} -> {c.get('label')}")
            if c.get('source', '').strip() != (s.get('source_text') or '').strip():
                body.append(f"   source: {wdiff(s.get('source_text') or '', c.get('source', ''))}")
        else:
            for col in c:
                if col != TEXT[k]:
                    body.append(f"   {col}: {c[col]}")
        dd = wdiff(s['text'], t) if len(parts) == 1 else t
        if dd:
            body.append(f"   {k} text: {dd}" if len(parts) == 1 else f"   part {k}: {t}")
    if not ALL and not flags and not body:
        plain += 1; continue
    print(f"FOLD {sid} -> link {d['link']} {d.get('kind', 'parts')}" + (" | " + " | ".join(flags) if flags else ""))
    print("\n".join(body))
    print(f"   checked: {d.get('checked', '')[:400]}")
print(f"\n{counts}; {plain} folds unchanged from their staged line and unmarked (not shown)")

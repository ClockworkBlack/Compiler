"""Step 3: what becomes of each twin, a row of links 21-45 that folded the same staged line as a line of links 1-20
(`theirs`). From the twin reviews (review-out-T1/T2.json), the verifier's ruling on each proposed edit or new line
(verify-out.json: apply, fix or reject) and the lead's words (twin-lead.json: "OURS>THEIRS:why" for an addition not
carried, "OURS:to" to override the map). Rows the lead moved as rows (lead.json, e.g. D45.16) are left out.
Writes twin-final.json (ours -> chain or staged IDs, with why), twin-edits.jsonl (edit decisions on standing lines)
and twin-new.json (new lines, staged under the prefix MT by stage.py). Read-only on the repository."""
import json, collections
from pathlib import Path
S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
lead = json.load(open(S / 'lead.json'))
tl = json.load(open(S / 'twin-lead.json')) if (S / 'twin-lead.json').exists() else {}
ver = {(x['ours'], x['theirs']): x for x in json.load(open(S / 'verify-out.json'))}
rev_new = {}
pairs = []
for f in ('review-out-T1.json', 'review-out-T2.json'):
    for x in json.load(open(S / f)):
        pairs.append(x)
        if x.get('new_line'):
            rev_new[(x['ours'], x['theirs'])] = x['new_line']
by = collections.OrderedDict()
for x in pairs:
    by.setdefault(x['ours'], []).append(x)
final, edits, new, problems = {}, [], [], []
mt = collections.Counter()
seen = set()
for ours, xs in by.items():
    if ours in lead:
        continue
    to, notes = [], []
    for x in xs:
        th, k = x['theirs'], (x['ours'], x['theirs'])
        if k in seen:
            continue                                    # the same pair listed twice
        seen.add(k)
        to.append(th) if th not in to else None
        d = ver.get(k)
        if x['verdict'] == 'same':
            notes.append(f"{th} holds it")
        elif d is None and x['verdict'] == 'conflict' and x.get('right') == 'theirs':
            notes.append(f"where they differ, {th} is right at the source")
        elif d is None or d['decision'] == 'reject':
            r = tl.get(f"{ours}>{th}:why")
            if not r:
                problems.append(f"{ours}>{th}: {x['verdict']}, {'rejected: ' + d['why'][:400] if d else 'no ruling'}")
                continue
            notes.append(f"{th} holds it; what {ours} adds is not carried: {r}")
        else:
            for e in d.get('edits') or []:
                edits.append({"edit": e.get('id') or th, "column": e['column'], "old": e['old'], "new": e['new'],
                              "why": f"what the twin {ours} adds, checked at the source in step 3 of the merge of 6 Dec 2026: {d['why']}"})
            nl = d.get('new_line')
            if nl:
                base = rev_new.get(k) or {}
                cells = nl.get('cells', nl) if isinstance(nl, dict) else None
                kind = nl.get('kind') or base.get('kind'); link = nl.get('link') or base.get('link')
                if not (cells and kind and link):
                    problems.append(f"{ours}>{th}: the new line lacks its cells, kind or link"); continue
                mt[kind] += 1
                sid = f"MT{kind}{mt[kind]}"
                new.append({"staged": sid, "ours": ours, "theirs": th, "kind": kind, "link": int(link),
                            "cells": {c: v for c, v in cells.items() if c not in ('kind', 'link')}, "why": d['why']})
                to.append(sid)
            notes.append(f"{th} holds it" + (", with what it adds" if d.get('edits') else "")
                         + (f"; what it adds is the new line {sid}" if nl else ""))
    if f"{ours}:to" in tl:
        to = tl[f"{ours}:to"]
    if f"{ours}:notes" in tl:
        notes = [tl[f"{ours}:notes"]]
    final[ours] = {"to": to, "why": "folded the same staged line as a line of links 1-20 (step 3's twin review): "
                                    + "; ".join(notes)}
json.dump(final, open(S / 'twin-final.json', 'w'), indent=1, ensure_ascii=False)
with open(S / 'twin-edits.jsonl', 'w', encoding='utf-8') as w:
    for e in edits:
        w.write(json.dumps(e, ensure_ascii=False) + "\n")
json.dump(new, open(S / 'twin-new.json', 'w'), indent=1, ensure_ascii=False)
print(len(final), "twins;", len(edits), "edits;", len(new), "new lines", dict(mt), ";", len(problems), "problems")
for p in problems:
    print("  ", p)

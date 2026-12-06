"""Step 5: the decisions `chain fold` runs for one batch, from the agent's decisions (out-<B>/decisions.jsonl) and the
lead's overrides (lead-<B>.jsonl, optional), each read again at its sources:
  {"staged": ID, "replace": {decision}}            the lead's own decision for the line
  {"staged": ID, "fix": [[column, old, new]], "why": ...}   a cell corrected (old must occur once; part N: "N:column")
  {"staged": ID, "label": [old, new], "why": ...}  its label changed
  {"staged": ID, "drop_marks": true, "why": ...}   its marks removed (the lead found them wrong)
  {"staged": ID, "marks": [...], "why": ...}       its marks set by the lead
  {"edit_drop": "ID|column|old"}                   an agent's edit removed
  {"edit": ...}                                    an edit added by the lead
Decisions whose From/Rests on/It decides name a staged line that is neither folded already (FOLDED.tsv) nor folded
or held in this file are moved to deferred-<B>.jsonl, to run after the batch that folds what they name.
Writes final-<B>.jsonl; prints what it changed."""
import csv, json, re, sys
from pathlib import Path
R = Path('/home/user/Compiler'); S = R / 'handoff/2026-12-06-merge/step5'   # the batch's records are kept in the repository
B = sys.argv[1]
decs = [json.loads(l) for l in open(S / f'out-{B}' / 'decisions.jsonl', encoding='utf-8') if l.strip()]
extra = [Path(x) for x in sys.argv[2:]]                     # deferred files of earlier batches to run with this one
for x in extra:
    decs += [json.loads(l) for l in open(x, encoding='utf-8') if l.strip()]
lead = [json.loads(l) for l in open(S / f'lead-{B}.jsonl', encoding='utf-8') if l.strip()] if (S / f'lead-{B}.jsonl').exists() else []
folded = {r['staged_id'] for r in csv.DictReader(open(R / 'chain-inbox/FOLDED.tsv', encoding='utf-8'), delimiter='\t')}
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
live = {l['id'] for sl in st['slices'] for l in sl['lines']}
REF = re.compile(r"\b[A-Z]{1,3}[DLCOSB]\d+\b")
by = {d['staged']: d for d in decs if 'staged' in d}
edits = [d for d in decs if 'edit' in d]
for o in lead:
    if 'edit' in o:
        edits.append(o); print("lead edit", o['edit']); continue
    if 'edit_drop' in o:
        cid, col, old = o['edit_drop'].split('|', 2)
        n = len(edits)
        edits = [e for e in edits if not (e['edit'] == cid and e['column'] == col and e['old'] == old)]
        assert len(edits) == n - 1, o
        print("dropped edit", cid); continue
    sid = o['staged']
    if 'replace' in o:
        by[sid] = o['replace']; print("replaced", sid); continue
    d = by[sid]
    for col, old, new in o.get('fix', []):
        part, _, c = col.rpartition(':')
        cells = d['parts'][int(part)]['cells'] if part else d['cells']
        assert cells[c].count(old) == 1, (sid, col, old)
        cells[c] = cells[c].replace(old, new, 1)
        print("fixed", sid, col)
    if 'label' in o:
        assert d['cells']['label'] == o['label'][0], (sid, d['cells']['label'])
        d['cells']['label'] = o['label'][1]; print("label", sid)
    if o.get('drop_marks'):
        d.pop('marks', None); print("marks dropped", sid)
    if 'marks' in o:
        d['marks'] = o['marks']; print("marks set", sid)
    if o.get('why'):
        d['checked'] = d.get('checked', '') + "; the lead: " + o['why']
here = {s for s, d in by.items() if d['action'] in ('fold', 'held')}
NAMES = ('from', 'rests on', 'it decides')
deferred, keep = [], []
for s, d in by.items():
    named = set()
    for p in (d.get('parts') or [d]):
        for c in NAMES:
            named |= set(REF.findall(p.get('cells', {}).get(c, '')))
    named &= live | folded
    lost = sorted(n for n in named if n not in folded and n not in here)
    if lost and d['action'] == 'fold':
        deferred.append(d); print("deferred", s, "names", lost)
    else:
        keep.append(d)
order = {"D": 0, "L": 1, "C": 2, "S": 3, "B": 4, "O": 5}
def key(d):
    a = {"fold": 0, "held": 1, "hold": 2}[d['action']]
    return (a, order.get(d.get('kind') or d.get('parts', [{}])[0].get('kind', 'D'), 0))
keep.sort(key=key)
with open(S / f'final-{B}.jsonl', 'w', encoding='utf-8') as w:
    for d in keep + edits:
        w.write(json.dumps(d, ensure_ascii=False) + "\n")
with open(S / f'deferred-{B}.jsonl', 'w', encoding='utf-8') as w:
    for d in deferred:
        w.write(json.dumps(d, ensure_ascii=False) + "\n")
print(f"final-{B}: {len(keep)} decisions, {len(edits)} edits; deferred {len(deferred)}")

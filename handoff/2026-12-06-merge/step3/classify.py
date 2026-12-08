"""Classify every row of links 21-45: twin (its staged line folded by the other lineage), held, staged (still in a
slice), map row, or own (no staged line). Read-only."""
import sys, re, csv, json, collections
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
def tsv(p):
    with open(p, encoding='utf-8') as f:
        rows = list(csv.reader(f, delimiter='\t'))
    return [dict(zip(rows[0], r)) for r in rows[1:]]
folded = {d['staged_id']: d for d in tsv(R / 'chain-inbox/FOLDED.tsv')}
held = {}
for d in tsv(R / 'chain-inbox/HELD.tsv'):
    held[d.get('staged_id') or list(d.values())[0]] = d
staged = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
# STAGED.json: find the staged IDs still in slices
live = set()
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('id', 'staged_id') and isinstance(v, str): live.add(v)
            walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(staged)
SID = re.compile(r'\(([A-Z][A-Z0-9]*[A-Z]\d+[a-z]?)(?:[,;] ?([A-Z][A-Z0-9]*[A-Z]\d+[a-z]?))*\)\s*$')
out = []
for cid, r in ch.rows.items():
    m = re.match(r'([A-Z])(\d+)\.(\d+)$', cid)
    if not m or not (21 <= int(m.group(2)) <= 45): continue
    last = r.cells[r.columns[-1]] if r.kind != 'D' else r.cells['fact']
    txt = r.cells[r.columns[1]] if r.kind in 'OB' else r.text
    ids = []
    for c in r.columns[1:]:
        mm = re.search(r'\(((?:[A-Z][A-Z0-9]*[A-Z]\d+[a-z]?)(?:(?:, |; |,)(?:[A-Z][A-Z0-9]*[A-Z]\d+[a-z]?))*)\)\s*$', r.cells[c])
        if mm:
            cand = re.split(r', |; |,', mm.group(1))
            cand = [x for x in cand if not re.match(r'^[DLCSBOM]\d+$', x) and not re.match(r'^[DLCSBOM]\d+\.\d+$', x)]
            if cand: ids += [(c, x) for x in cand]
    cls = 'map' if r.kind == 'M' else None
    tw = [(c, x, folded[x]['chain_id']) for c, x in ids if x in folded]
    hd = [x for c, x in ids if x in held]
    lv = [x for c, x in ids if x in live and x not in folded]
    if not cls:
        cls = 'twin' if tw else 'held' if hd else 'staged' if lv else ('marker?' if ids else 'own')
    out.append({"id": cid, "kind": r.kind, "file": r.file, "class": cls, "markers": [x for c, x in ids],
                "twin_of": [t[2] for t in tw]})
json.dump(out, open(S / 'classes.json', 'w', encoding='utf-8'), indent=1)
c = collections.Counter(o['class'] for o in out); print(dict(c), 'total', len(out))
per = collections.Counter((o['file'].split('-')[0], o['class']) for o in out)
print(sorted(per.items()))
print([o for o in out if o['class'] == 'marker?'][:5])

"""For each staged row of links 21-45: the staged line's own links (STAGED.json) beside the row's current link.
Read-only; writes targets.json."""
import json, collections
from pathlib import Path
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
lines = {l['id']: dict(l, slice=sl['slice']) for sl in st['slices'] for l in sl['lines']}
cls = json.load(open(S / 'classes.json', encoding='utf-8'))
DISC = {21: None, 22: None, 23: 'routes', 24: 5, 25: 10, 26: 18, 27: 18, 28: 11, 29: 11, 30: 12, 31: 12, 32: 12, 33: 12,
        34: 13, 35: 13, 36: 13, 37: 13, 38: 14, 39: 14, 40: 14, 41: 14, 42: 19, 43: 19, 44: 19, 45: None}
out, pairs, multi, missing = [], collections.Counter(), 0, []
for o in cls:
    if o['class'] not in ('staged', 'held'): continue
    cur = int(o['id'].split('.')[0][1:])
    ls = [lines[m] for m in o['markers'] if m in lines]
    if not ls:
        missing.append(o['id']); continue
    links = sorted({k for l in ls for k in l.get('links', [])})
    if len(links) != 1: multi += 1
    pairs[(cur, tuple(links))] += 1
    out.append({"id": o['id'], "class": o['class'], "markers": o['markers'], "cur": cur, "links": links,
                "slices": sorted({l['slice'] for l in ls})})
json.dump(out, open(S / 'targets.json', 'w', encoding='utf-8'), indent=1)
print('rows', len(out), 'multi/zero-link', multi, 'missing', missing[:10], len(missing))
for (cur, links), n in sorted(pairs.items()):
    print(cur, links, n)

"""Step 3, part 1: each row of links 21-45 (not twins, not maps) gets its primary decision ID: a live staged line of the
same kind it came from (its trailing marker, or a fold note with text similarity 0.5 or more), else a new MW staged
line. A row's other same-kind markers are held as the same fact only when every figure and name of the staged line is
in the row; else they stay in the inbox for step 5. Writes origin.json. Read-only on the repository."""
import json, re, sys, collections
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain, TEXT_COLUMN
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
live = {l['id']: l for sl in st['slices'] for l in sl['lines']}
cls = {o['id']: o for o in json.load(open(S / 'classes.json'))}
rec = json.load(open(S / 'reconcile.json'))

def kind_of(sid):
    return re.match(r'^[A-Z]{1,3}?([DLCOSB])\d+$', sid).group(1)

TOK = re.compile(r"`[^`]+`|\d[\d,.]*\d|\d|[A-Z][A-Za-z0-9_]*[A-Z0-9_][A-Za-z0-9_]*")
def tokens(t):
    t = re.sub(r'\([A-Z]{1,3}[DLCOSB]\d+(?:[,;] ?[A-Z]{1,3}[DLCOSB]\d+)*\)', '', t)
    return {x.strip('`').replace(',', '') for x in TOK.findall(t)}

def row_text(cid):
    r = ch.rows[cid]
    return " ".join(r.cells.get(c, '') for c in r.columns[1:])

out = {}
used = collections.defaultdict(list)          # primary staged ID -> rows
for cid, o in cls.items():
    if o['class'] in ('twin', 'map'):
        continue
    kind = ch.rows[cid].kind
    same = [m for m in o['markers'] if m in live and kind_of(m) == kind]
    other_kind = [m for m in o['markers'] if m not in same]
    origin, how = None, None
    if same:
        origin, how = same[0], 'marker'
    else:
        best = [c for c in rec[cid]['cands'] if c['src'] == 'live' and c['noted'] and c['sim'] is not None
                and c['sim'] >= 0.5 and kind_of(c['sid']) == kind]
        best.sort(key=lambda c: -c['sim'])
        if best:
            origin, how = best[0]['sid'], f"note (similarity {best[0]['sim']})"
    secondaries = []
    if origin:
        rt = tokens(row_text(cid))
        for m in same[1:]:
            need = tokens(live[m]['text'])
            missing = sorted(need - rt)
            secondaries.append({"sid": m, "missing": missing[:12], "covered": not missing})
    out[cid] = {"kind": kind, "class": o['class'], "origin": origin, "how": how, "secondaries": secondaries,
                "provenance_only": other_kind}
    if origin:
        used[origin].append(cid)
# a staged ID that is the primary of two rows: the first row (chain order) keeps it, the second is staged under MW
order = list(cls)
def sim(cid, sid):
    return next((c['sim'] or 0) for c in rec[cid]['cands'] if c['sid'] == sid) if any(
        c['sid'] == sid for c in rec[cid]['cands']) else 0
for sid, rows in used.items():
    if len(rows) > 1:
        rows.sort(key=lambda r: (-sim(r, sid), -order.index(r)))   # the row closest to the staged text keeps it
        for cid in rows[1:]:
            out[cid]["shared_with"] = rows[0]
            out[cid]["origin"], out[cid]["how"] = None, f"shares {sid} with {rows[0]}: staged under MW"
json.dump(out, open(S / 'origin.json', 'w'), indent=1, ensure_ascii=False)
c = collections.Counter('MW' if v['origin'] is None else 'staged' for v in out.values())
sec = [s for v in out.values() for s in v['secondaries']]
print(dict(c), "| secondaries:", len(sec), "covered", sum(s['covered'] for s in sec))
print("shared:", {k: v['shared_with'] for k, v in out.items() if v.get('shared_with')})
print("own rows given an origin by note:", [(k, v['origin']) for k, v in out.items() if v['class'] == 'own' and v['origin']])

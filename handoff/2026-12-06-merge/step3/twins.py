"""Compare each twin (our row in links 21-45 whose staged line the other lineage folded) with that lineage's line.
Read-only: writes twins.json with both texts, a similarity and the figures only one side has."""
import sys, re, json, difflib, collections
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
cls = json.load(open(S / 'classes.json'))
NUM = re.compile(r'\d[\d,.]*')
def body(r):
    return ' | '.join(r.cells[c] for c in r.columns[1:])
out = []
for o in cls:
    if o['class'] != 'twin': continue
    ours = ch.rows[o['id']]; tw = o['twin_of']
    for t in tw:
        theirs = ch.rows.get(t)
        a = re.sub(r'\s*\((?:[A-Z][A-Z0-9]*[A-Z]\d+[a-z]?)(?:(?:, |; |,)[A-Z][A-Z0-9]*[A-Z]\d+[a-z]?)*\)\s*(?=\||$)', '', body(ours))
        b = body(theirs) if theirs else ''
        sim = difflib.SequenceMatcher(None, a, b).ratio()
        na, nb = collections.Counter(NUM.findall(a)), collections.Counter(NUM.findall(b))
        out.append({"ours": o['id'], "theirs": t, "kinds": ours.kind + (theirs.kind if theirs else '?'), "sim": round(sim, 3),
                    "only_ours": sorted((na - nb).keys()), "only_theirs": sorted((nb - na).keys()),
                    "theirs_state": (theirs.cells[theirs.columns[1]][:60] if theirs else None),
                    "ours_text": a, "theirs_text": b})
json.dump(out, open(S / 'twins.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(out), 'pairs;', 'multi-twin rows:', sum(1 for o in cls if o['class'] == 'twin' and len(o['twin_of']) > 1))
b = collections.Counter('>=0.95' if x['sim'] >= .95 else '0.8-0.95' if x['sim'] >= .8 else '0.5-0.8' if x['sim'] >= .5 else '<0.5' for x in out)
print(dict(b)); print('kind pairs', collections.Counter(x['kinds'] for x in out))
print('with figures only ours has:', sum(1 for x in out if x['only_ours']))

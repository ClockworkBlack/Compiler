"""For each row of links 21-45 that will be folded (staged, own, held), find the most similar standing lines of links
1-20 by tf-idf cosine over word and number tokens. Read-only; writes dups.json (top 3 per row with score)."""
import sys, re, json, math, collections
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
cls = {o['id']: o for o in json.load(open(S / 'classes.json'))}
MARK = re.compile(r'\s*\((?:[A-Z][A-Z0-9]*[A-Z]\d+[a-z]?)(?:(?:, |; |,)[A-Z][A-Z0-9]*[A-Z]\d+[a-z]?)*\)\s*$')
IDS = re.compile(r'\b[DLCSBOM]\d+\.\d+\b')
STOP = set("the a an of and or to in on for is are was were be by with as at from it its this that not no but than so only "
           "each one two all any per has have had which who what when where while into over under up down out off".split())
def tokens(r):
    txt = ' '.join(MARK.sub('', r.cells[c]) for c in r.columns[1:] if c not in ('source', 'from', 'rests on', 'label', 'read'))
    txt = IDS.sub(' ', txt)
    toks = re.findall(r"[A-Za-z_][A-Za-z0-9_.\-]*[A-Za-z0-9]|\d[\d,.]*\d|\d", txt.lower())
    return [t for t in toks if t not in STOP]
GROUP = {'D': 'D', 'L': 'LC', 'C': 'LC', 'O': 'O', 'S': 'SB', 'B': 'SB', 'M': 'M'}
cand = [r for cid, r in ch.rows.items() if 21 <= r.link <= 45 and cls.get(cid, {}).get('class') in ('staged', 'own', 'held')]
pool = [r for r in ch.rows.values() if 1 <= r.link <= 20 and r.stands]
docs = {r.id: collections.Counter(tokens(r)) for r in cand + pool}
df = collections.Counter(t for d in docs.values() for t in d)
N = len(docs)
def vec(cid):
    v = {t: (1 + math.log(n)) * math.log(N / df[t]) for t, n in docs[cid].items()}
    norm = math.sqrt(sum(x * x for x in v.values())) or 1
    return {t: x / norm for t, x in v.items()}
pv = {r.id: vec(r.id) for r in pool}
inv = collections.defaultdict(list)
for cid, v in pv.items():
    for t, x in v.items():
        inv[t].append((cid, x))
out = []
for r in cand:
    v = vec(r.id); score = collections.Counter()
    for t, x in v.items():
        for cid, y in inv.get(t, ()):
            if GROUP[ch.rows[cid].kind] == GROUP[r.kind]:
                score[cid] += x * y
    top = score.most_common(3)
    out.append({"id": r.id, "class": cls[r.id]['class'], "top": [[c, round(s, 3)] for c, s in top]})
json.dump(out, open(S / 'dups.json', 'w'), indent=1)
b = collections.Counter('>=0.6' if o['top'] and o['top'][0][1] >= .6 else '0.45-0.6' if o['top'] and o['top'][0][1] >= .45 else '0.3-0.45' if o['top'] and o['top'][0][1] >= .3 else '<0.3' for o in out)
print(len(out), dict(b))

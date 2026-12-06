"""Reconcile which staged lines each row of links 21-45 came from: candidates are the staged IDs a row names anywhere and
those the fold notes map to it; each candidate (live, so its text is known) is scored by text similarity with the row.
Read-only; writes reconcile.json."""
import re, json, csv, difflib, collections, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain, TEXT_COLUMN
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
live = {l['id']: l for sl in st['slices'] for l in sl['lines']}
folded = {r['staged_id']: r['chain_id'] for r in csv.DictReader(open(R / 'chain-inbox/FOLDED.tsv', encoding='utf-8'), delimiter='\t')}
m2 = json.load(open(S / 'markers2.json'))
hn = json.load(open(S / 'held_notes.json'))
cls = {o['id']: o for o in json.load(open(S / 'classes.json'))}
by_note = collections.defaultdict(set)
for s, cs in m2['note_of'].items():
    for c in cs:
        by_note[c].add(s)
def norm(t):
    t = re.sub(r'\([A-Z]{1,3}[DLCOSB]\d+(?:[,;] ?[A-Z]{1,3}[DLCOSB]\d+)*\)', '', t)
    t = re.sub(r'\*\*[^*]+\*\*\s*(Was:\s*")?', '', t)
    return re.sub(r'\s+', ' ', t).strip().lower()
out = {}
for cid, named in m2['rows'].items():
    r = ch.rows[cid]
    text = norm(r.cells[TEXT_COLUMN[r.kind]])
    cands = sorted(set(named) | by_note.get(cid, set()))
    scored = []
    for s in cands:
        src = 'live' if s in live else 'folded' if s in folded else 'held-tsv'
        sim = None
        if s in live:
            sim = round(difflib.SequenceMatcher(None, text, norm(live[s]['text'])).ratio(), 3)
        scored.append({"sid": s, "src": src, "sim": sim, "named": s in named, "noted": s in by_note.get(cid, set()),
                       "kind": s[-1] if False else re.match(r'[A-Z]{1,3}?([DLCOSB])\d+$', s).group(1),
                       "held_note": s in hn['held']})
    out[cid] = {"class": cls[cid]['class'], "kind": r.kind, "cands": scored}
json.dump(out, open(S / 'reconcile.json', 'w'), indent=1)
# summary
c = collections.Counter()
for cid, v in out.items():
    good = [x for x in v['cands'] if x['src'] == 'live' and (x['sim'] or 0) >= 0.5 and x['kind'] == v['kind']]
    tw = [x for x in v['cands'] if x['src'] == 'folded']
    c[(v['class'], 'live>=.5' if good else 'folded' if tw else 'live<.5' if any(x['src'] == 'live' for x in v['cands']) else 'none')] += 1
for k, n in sorted(c.items()): print(k, n)

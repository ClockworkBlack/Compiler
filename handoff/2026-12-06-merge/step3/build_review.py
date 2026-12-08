"""Build the review agents' inputs: per batch, the rows of links 21-45 to fold (staged, own, held) with their closest
standing lines in links 1-20, and the twin pairs. Read-only on the repository."""
import sys, re, json, csv, collections
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain, TEXT_COLUMN, STATE_COLUMN
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
cls = {o['id']: o for o in json.load(open(S / 'classes.json'))}
dups = {o['id']: o for o in json.load(open(S / 'dups.json'))}
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
staged = {l['id']: l for sl in st['slices'] for l in sl['lines']}
with open(R / 'chain-inbox/HELD.tsv', encoding='utf-8') as f:
    rows = list(csv.reader(f, delimiter='\t'))
held = {r[0]: dict(zip(rows[0], r)) for r in rows[1:]}
def brief(cid):
    r = ch.rows[cid]
    main = r.cells[TEXT_COLUMN[r.kind]]
    st_cell = r.cells.get(STATE_COLUMN[r.kind], '')
    d = {"id": cid, "page": r.file, "state": r.state, "text": main}
    if st_cell and st_cell != main:
        d["state_cell"] = st_cell
    if r.kind == 'O':
        d["we_expect"] = r.cells.get('we expect', '')
    return d
def row(cid):
    r = ch.rows[cid]
    return {c: r.cells[c] for c in r.columns}
BATCH = {'A': [21, 22, 45], 'B': [23, 27], 'C': [24, 26], 'D': [25], 'E': [28], 'F': [30, 34, 38], 'G': [42]}
for name, links in BATCH.items():
    out = []
    for cid, o in cls.items():
        if int(cid.split('.')[0][1:]) not in links or o['class'] not in ('staged', 'own', 'held'):
            continue
        x = {"id": cid, "class": o['class'], "row": row(cid), "staged_ids": o['markers']}
        if o['markers']:
            x["staged_links"] = sorted({k for m in o['markers'] if m in staged for k in staged[m].get('links', [])})
        if o['class'] == 'held':
            x["held_reason"] = {m: held[m]['reason'] for m in o['markers'] if m in held}
        x["closest"] = [dict(brief(c), score=s) for c, s in dups[cid]['top'] if s >= 0.12]
        out.append(x)
    json.dump(out, open(S / f'review-in-{name}.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(name, len(out), 'rows', round(Path(S / f'review-in-{name}.json').stat().st_size / 1024), 'KB')
tw = json.load(open(S / 'twins.json'))
pairs = []
for x in tw:
    pairs.append({"ours": x['ours'], "ours_row": row(x['ours']), "ours_staged_ids": cls[x['ours']]['markers'],
                  "theirs": dict(brief(x['theirs']), row=row(x['theirs'])), "similarity": x['sim']})
half = (len(pairs) + 1) // 2
for name, part in (('T1', pairs[:half]), ('T2', pairs[half:])):
    json.dump(part, open(S / f'review-in-{name}.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(name, len(part), 'pairs', round(Path(S / f'review-in-{name}.json').stat().st_size / 1024), 'KB')

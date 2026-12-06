"""Every staged ID each row of links 21-45 names anywhere in its cells (not only at a cell's end), against the fold notes'
'X is (chain) Y' clauses. Read-only; writes markers2.json and prints disagreements."""
import re, json, csv, collections, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
live = {l['id'] for sl in st['slices'] for l in sl['lines']}
folded = {r['staged_id']: r['chain_id'] for r in csv.DictReader(open(R / 'chain-inbox/FOLDED.tsv', encoding='utf-8'), delimiter='\t')}
held_tsv = {r[0] for r in list(csv.reader(open(R / 'chain-inbox/HELD.tsv', encoding='utf-8'), delimiter='\t'))[1:]}
known = live | set(folded) | held_tsv
SID = re.compile(r'\b[A-Z]{1,3}[DLCOSB]\d+\b')
rows = {}
for cid, r in ch.rows.items():
    if not 21 <= r.link <= 45 or r.kind == 'M':
        continue
    found = []
    for c in r.columns[1:]:
        for m in SID.finditer(r.cells[c]):
            if m.group(0) in known and m.group(0) not in found:
                found.append(m.group(0))
    rows[cid] = found
# the notes: "X is (chain) Y" / "X and Z are (chain) Y and W" (pairwise or shared)
note_of = collections.defaultdict(set)
CID = r'[DLCSBOM]\d+\.\d+'
for f in sorted(R.glob('chain-inbox/**/*.md')):
    for line in f.read_text(encoding='utf-8').splitlines():
        if not re.match(r'> \*\*Folded into the chain on \d Dec 2026:\*\*', line):
            continue
        for m in re.finditer(rf'((?:[A-Z]{{1,3}}[DLCOSB]\d+)(?:(?:, |,? and )[A-Z]{{1,3}}[DLCOSB]\d+)*) (?:is|are) (?:chain )?((?:{CID})(?:(?:, |,? and )(?:{CID}))*)', line):
            for s in re.findall(r'[A-Z]{1,3}[DLCOSB]\d+', m.group(1)):
                for c in re.findall(CID, m.group(2)):
                    note_of[s].add(c)
mention = collections.defaultdict(set)
for cid, ss in rows.items():
    for s in ss:
        mention[s].add(cid)
dis = []
for s, cs in note_of.items():
    cs21 = {c for c in cs if 21 <= int(c.split('.')[0][1:]) <= 45}
    if cs21 and not cs21 <= mention.get(s, set()):
        dis.append((s, sorted(cs21), sorted(mention.get(s, set()))))
json.dump({"rows": rows, "note_of": {k: sorted(v) for k, v in note_of.items()}}, open(S / 'markers2.json', 'w'), indent=1)
n_any = sum(1 for v in rows.values() if v)
print('rows naming a staged ID anywhere:', n_any, 'of', len(rows))
print('note says X is a row of 21-45 that does not name X:', len(dis)); [print(' ', d) for d in dis[:25]]

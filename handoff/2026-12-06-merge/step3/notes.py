"""Parse this branch's "Folded into the chain on 5/6 Dec 2026" notes in the queue slices: per staged ID, the chain
line it became or the lines that hold it. Read-only; writes notes.json and prints a summary."""
import re, json, csv, collections, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
live = {l['id']: sl['file'] for sl in st['slices'] for l in sl['lines']}
folded = {r['staged_id']: r['chain_id'] for r in csv.DictReader(open(R / 'chain-inbox/FOLDED.tsv', encoding='utf-8'), delimiter='\t')}
SID = r'[A-Z]{1,3}[DLCOSB]\d+'
CID = r'[DLCSBOM]\d+\.\d+'
out = {}
for f in sorted(R.glob('chain-inbox/**/*.md')):
    for line in f.read_text(encoding='utf-8').splitlines():
        m = re.match(r'> \*\*Folded into the chain on (\d) Dec 2026:\*\*\s*(.*)', line)
        if not m:
            continue
        day, body = m.group(1), m.group(2)
        # split into clauses at '; ' and '. ' boundaries
        for clause in re.split(r'(?<=[;.])\s+(?=[A-Z])', body):
            sids = re.findall(rf'\b{SID}\b', clause.split(' is ')[0].split(' are ')[0])
            sids = [s for s in sids if s in live or s in folded]
            if not sids:
                continue
            rest = clause[len(clause.split(' is ')[0]):] if ' is ' in clause else clause[len(clause.split(' are ')[0]):]
            held = bool(re.search(r'\bheld by\b', rest))
            cids = re.findall(rf'\b{CID}\b', rest.split('(')[0] if held else rest)
            for s in sids:
                out.setdefault(s, []).append({"file": str(f.relative_to(R)), "day": day, "held": held, "chain": cids,
                                              "clause": clause[:300]})
json.dump(out, open(S / 'notes.json', 'w'), indent=1)
c = collections.Counter()
for s, v in out.items():
    for e in v:
        c[('held' if e['held'] else 'chain', 'live' if s in live else 'folded-by-E' if s in folded else '?',
           'has 21-45' if any(21 <= int(x.split('.')[0][1:]) <= 45 for x in e['chain']) else 'only 1-20' if e['chain'] else 'no id')] += 1
print(len(out), 'staged IDs in notes'); [print(k, n) for k, n in sorted(c.items())]

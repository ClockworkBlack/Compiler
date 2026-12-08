"""The held-line re-check of 8 Dec: print the staged IDs of one group (L12, L13, L14, L19 or REST), with each one's
slice file and its 7 Dec reason. A group is the first link a staged line names (STAGED.json 'links'); REST is all others."""
import csv, json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]
g = sys.argv[1].upper()
held = {r['staged_id']: r['reason'] for r in csv.DictReader(open(R / 'chain-inbox/HELD.tsv', encoding='utf-8'), delimiter='\t')}
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
n = 0
for sl in st['slices']:
    for l in sl['lines']:
        k = (l.get('links') or [None])[0]
        grp = f'L{k}' if k in (12, 13, 14, 19) else 'REST'
        if grp == g:
            n += 1
            print(f"{l['id']}\t{sl['file']}\t{held.get(l['id'], '(no reason recorded)')}")
print(f"# {n} lines in group {g}", file=sys.stderr)

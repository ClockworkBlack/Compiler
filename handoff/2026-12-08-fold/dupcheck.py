"""Lead's duplicate check: for each fold (or part) in a decisions file, the standing chain lines that share most of
its distinctive figures. Usage: dupcheck.py DECISIONS.jsonl [--min 3] [--share 0.6]"""
import json, re, sys
from pathlib import Path
R = Path('/home/user/Compiler')
NUM = re.compile(r'(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])')
SKIP = {'2026', '2025', '30', '20', '60', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '100'}
def figs(t):
    out = set()
    for m in NUM.findall(t):
        v = m.rstrip(',').replace(',', '')
        if v in SKIP or len(v) < 2:
            continue
        out.add(v)
    return out
rows = []
for f in sorted((R / 'chain').glob('[0-9][0-9]-*.md')):
    for i, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        m = re.match(r'\|\s*([DLCOSBM]\d+\.\d+)\s*\|', line)
        if m and 'eplaced by' not in line[:200] and 'Withdrawn' not in line[:200]:
            rows.append((m.group(1), f.name, i, figs(line)))
args = sys.argv[1:]
mn = int(args[args.index('--min') + 1]) if '--min' in args else 3
sh = float(args[args.index('--share') + 1]) if '--share' in args else 0.6
for l in open(args[0], encoding='utf-8'):
    d = json.loads(l)
    if d.get('action') != 'fold':
        continue
    parts = d.get('parts') or [{'kind': d.get('kind'), 'cells': d.get('cells', {})}]
    marked = {m['id'] for m in d.get('marks', [])}
    for n, p in enumerate(parts):
        t = ' '.join(str(v) for k, v in p['cells'].items() if k not in ('source', 'label'))
        fs = figs(t)
        if len(fs) < mn:
            continue
        hits = []
        for cid, fn, ln, cf in rows:
            ov = fs & cf
            if len(ov) >= mn and len(ov) >= sh * len(fs):
                hits.append((len(ov), cid))
        hits.sort(reverse=True)
        if hits:
            tag = ', '.join(f"{c}{'*' if c in marked else ''}({k}/{len(fs)})" for k, c in hits[:5])
            print(f"{d['staged']} part {n}: {tag}")

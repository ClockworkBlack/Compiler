import csv, json, glob, sys, os, collections
wave = sys.argv[1] if len(sys.argv) > 1 else 'W1'
SP = os.path.dirname(os.path.abspath(__file__))
base = '/home/user/Compiler/handoff/2026-12-06-merge/step6'
plants = json.load(open(f'{SP}/plants-{wave}.json'))
tot = collections.Counter(); flagged = []; caught = 0; nplants = 0; missing = []
for b in sorted(glob.glob(f'{base}/batch-{wave}-*.tsv')):
    name = os.path.basename(b)[6:-4]
    ids = [r['id'] for r in csv.DictReader(open(b), delimiter='\t')]
    f = f'{base}/out-{name}/rows.tsv'
    rows = {}
    if os.path.exists(f):
        for r in csv.DictReader(open(f), delimiter='\t'):
            rows[r['id']] = r
    pids = {p['id']: p for p in plants.get(name, [])}
    for i in ids:
        if i not in rows:
            missing.append((name, i)); continue
        r = rows[i]; v = (r.get('verdict') or '').strip()
        if i in pids:
            nplants += 1
            p = pids[i]
            hit = v != 'ok' and (p['planted'] in (r.get('finding') or '') or p['was'] in (r.get('finding') or '') + (r.get('fix') or ''))
            caught += hit
            print(f'PLANT {name} {i} {p["was"]}->{p["planted"]}: {v} {"CAUGHT" if hit else "MISSED"}')
            continue
        tot[v] += 1
        if v != 'ok':
            flagged.append((name, i, v, r.get('sources_read', ''), r.get('finding', ''), r.get('fix', '')))
print('verdicts (real lines):', dict(tot), '| plants caught', caught, 'of', nplants, '| missing rows', len(missing))
if missing: print('missing:', missing[:40])
with open(f'{SP}/flagged-{wave}.tsv', 'w') as o:
    o.write('batch\tid\tverdict\tsources_read\tfinding\tfix\n')
    for x in flagged: o.write('\t'.join(s.replace('\t', ' ').replace('\n', ' ') for s in x) + '\n')
print('flagged written:', len(flagged))
sys.exit(0 if caught == nplants and not missing else 1)

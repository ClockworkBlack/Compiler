"""Merge fixers' edits with the verifiers' verdicts: accept keeps, amend replaces `new`, reject drops.
Usage: python3 merge_verdicts.py OUT.jsonl FIXOUT_GLOB VERIFY_GLOB"""
import csv, glob, json, os, sys
out, fglob, vglob = sys.argv[1:4]
csv.field_size_limit(10**7)
verd = {}
for vf in glob.glob(vglob):
    for r in csv.DictReader(open(vf), delimiter="\t", quoting=csv.QUOTE_NONE):
        if not r['file'].endswith('edits.jsonl'): continue   # rows for proposed new lines are read by the lead
        f = os.path.basename(os.path.dirname(r['file'])) if '/' in r['file'] else r['file']
        verd[(f, int(r['n']))] = r
keep = drop = amend = 0; missing = []
with open(out, 'w') as o:
    for ef in sorted(glob.glob(fglob)):
        folder = os.path.basename(os.path.dirname(ef))
        n = 0
        for line in open(ef):
            if not line.strip(): continue
            n += 1; e = json.loads(line)
            v = verd.get((folder, n))
            if not v: missing.append((folder, n, e['edit'])); continue
            if v['id'] != e['edit'] or v['column'].lower() != e['column'].lower():
                missing.append((folder, n, e['edit'], 'id/column mismatch', v['id'], v['column'])); continue
            k = v['verdict'].strip()
            if k == 'reject': drop += 1; continue
            if k == 'amend':
                e['new'] = v['new']; e['why'] += ' (amended at the second reading: ' + v['why'][:300] + ')'; amend += 1
            else: keep += 1
            o.write(json.dumps(e, ensure_ascii=False) + '\n')
print(f'accept {keep}, amend {amend}, reject {drop}, unmatched {len(missing)}')
for m in missing: print('UNMATCHED', m)

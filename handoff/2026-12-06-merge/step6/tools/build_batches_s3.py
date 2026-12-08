"""Step 7's second look: the ok rows of the 26 S2 batches whose planted row the checker missed,
less every planted ID, one S3 batch per S2 batch. Usage: python3 tools/build_batches_s3.py"""
import csv, json
csv.field_size_limit(10**7)
missed = "S2-20 S2-30 S2-33 S2-34 S2-41 S2-44 S2-47 S2-50 S2-55 S2-70 S2-76 S2-78 S2-79 S2-81 S2-87 S2-91 S2-92 S2-96 S2-105 S2-106 S2-107 S2-109 S2-110 S2-111 S2-112 S2-114".split()
plants = set()
for f in ('plants-S2-01-16.json', 'plants-S2-17-119.json'):
    for v in json.load(open(f)).values(): plants |= {p['id'] for p in v}
total = 0
for i, b in enumerate(missed, 1):
    ok = {r['id'] for r in csv.DictReader(open(f'out-{b}/rows.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['verdict'].strip() == 'ok'}
    src = open(f'batch-{b}.tsv').read().split('\n')
    hdr, body = src[0], [l for l in src[1:] if l]
    keep = [l for l in body if l.split('\t')[0] in ok and l.split('\t')[0] not in plants]
    open(f'batch-S3-{i:02d}.tsv', 'w').write(hdr + '\n' + '\n'.join(keep) + '\n')
    total += len(keep); print(f'S3-{i:02d} from {b}: {len(keep)}')
print('total', total)

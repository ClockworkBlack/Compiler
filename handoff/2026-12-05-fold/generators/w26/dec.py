import json,sys,glob
ids=set(sys.argv[1:])
for f in sorted(glob.glob('/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/*.jsonl')):
    if f.endswith('p2-26.jsonl'): continue
    for l in open(f):
        try: d=json.loads(l)
        except: continue
        if d.get('staged') in ids:
            print('##', d['staged'], f.split('/')[-1], d['action'], d.get('link'), d.get('same_as') or '', d.get('reason') or '')
            if 'cells' in d: print('   ', json.dumps(d['cells'],ensure_ascii=False)[:700])
            for p in d.get('parts',[]): print('   P', json.dumps(p['cells'],ensure_ascii=False)[:500])
            print('   chk:', (d.get('checked') or '')[:250])

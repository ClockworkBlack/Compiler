"""Step 7 (the Sonnet pass): build a wave's check batches from lines-since-audit-S.json (every chain line new or changed since
the audit commit ffb36b84, recomputed on 7 Dec after step 6), leaving out every line already in a batch-S file, with two
planted errors a batch. Rows are read from the chain pages as they stand now.
Usage: python3 build_batches_s.py WAVE KINDS SIZE KEY_OUT   e.g. S1 CSBL 35 <scratchpad>/plants-S1.json
The key (KEY_OUT) must stay outside the repository until the wave is scored; score.py reads plants-WAVE.json from its own folder."""
import json, re, csv, glob, random, sys, os
R='/home/user/Compiler'; S=R+'/handoff/2026-12-06-merge/step6'
wave, kinds, size, keyout = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
lines=json.load(open(S+'/lines-since-audit-S.json'))
done=set()
for f in glob.glob(S+'/batch-S*.tsv'):
    for r in csv.DictReader(open(f),delimiter='\t'): done.add(r['id'])
sel=[x for x in lines if x['id'][0] in kinds and x['id'] not in done]
def key(x):
    k,rest=x['id'][0],x['id'][1:]; a,b=rest.split('.'); return (int(a),k,int(b))
sel.sort(key=key)
# rows from pages
rowof={}
for p in glob.glob(R+'/chain/*.md'):
    hdr=None
    for ln in open(p):
        if ln.startswith('| ID |'): hdr=ln.rstrip('\n'); continue
        m=re.match(r'\| ([A-Z]\d+\.\d+) \|',ln)
        if m and hdr: rowof[m.group(1)]=(hdr,ln.rstrip('\n'))
miss=[x['id'] for x in sel if x['id'] not in rowof]
if miss: print('MISSING ROWS',miss); sys.exit(1)
n=(len(sel)+size-1)//size; per=len(sel)/n
batches=[sel[round(i*per):round((i+1)*per)] for i in range(n)]
rng=random.Random(wave+'-7dec'); plants={}
IDPAT=re.compile(r'[A-Z]+\d+\.\d+')
for i,b in enumerate(batches,1):
    name=f'{wave}-{i:02d}'; out=[]
    cand=[x for x in b if x['id'][0]!='M']
    rng.shuffle(cand); pl=[]
    for x in cand:
        if len(pl)==2: break
        hdr,row=rowof[x['id']]
        cells=row.split(' | ')
        body=' | '.join(cells[1:])
        spans=[m for m in re.finditer(r'(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w.%]*\d)',body)
               if not any(t.start()<=m.start()<t.end() for t in IDPAT.finditer(body))]
        spans=[m for m in spans if len(m.group().replace(',',''))>=2 and body.count(m.group())==1]
        if not spans: continue
        m=rng.choice(spans); was=m.group()
        digits=[j for j,c in enumerate(was) if c.isdigit()]
        j=digits[-1] if len(digits)<3 else rng.choice(digits[1:])
        nd=str((int(was[j])+rng.choice([2,3,4,5,6,7]))%10)
        planted=was[:j]+nd+was[j+1:]
        newrow=cells[0]+' | '+body[:m.start()]+planted+body[m.end():]
        rowof_p=(hdr,newrow); pl.append({'id':x['id'],'was':was,'planted':planted,'row':newrow})
    plants[name]=[{k:v for k,v in p.items() if k!='row'} for p in pl]
    pr={p['id']:p['row'] for p in pl}
    with open(f'{S}/batch-{name}.tsv','w') as o:
        w=csv.writer(o,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE,escapechar='\\')
        o.write('id\tpage\tkind\theader\trow\n')
        for x in b:
            hdr,row=rowof[x['id']]
            o.write('\t'.join([x['id'],x['page'],x['kind'],hdr,pr.get(x['id'],row)])+'\n')
    print(name,len(b),b[0]['id'],'..',b[-1]['id'],'plants',[(p['id'],p['was'],p['planted']) for p in pl])
json.dump(plants,open(keyout,'w'),indent=1)

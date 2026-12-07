"""For batch B: decisions in final-B.jsonl whose marks land on a full page become one-way: the mark is dropped and
the tool's own sentence ('Refines ID: note.') is written at the end of the new line. Appends 'replace' rows to lead-B.jsonl."""
import json,re,sys
B=sys.argv[1]; pages=sys.argv[2:]
S='/home/user/Compiler/handoff/2026-12-06-merge/step5'
full=set()
for p in pages: full|=set(re.findall(r'^\| ([DLCOSBM]\d+\.\d+) \|',open('/home/user/Compiler/chain/'+p).read(),re.M))
VERB={"replaced":"Replaces","partly replaced":"Partly replaces","answered":"Answers","withdrawn":"Withdraws","refined":"Refines"}
out=[]
for l in open(f'{S}/final-{B}.jsonl'):
    d=json.loads(l)
    if 'staged' not in d or d.get('action')!='fold': continue
    hit=[]
    for holder in [d]+(d.get('parts') or []):
        ms=holder.get('marks') or []
        keep=[m for m in ms if m['id'] not in full]; drop=[m for m in ms if m['id'] in full]
        if drop:
            assert all(m['how']=='refined' for m in drop), (d['staged'],drop)
            hit+=drop; holder['marks']=keep
            if not keep: holder.pop('marks')
    if not hit: continue
    tgt=(d.get('parts') or [d])[0]['cells']
    col='fact' if 'fact' in tgt else ('therefore' if 'therefore' in tgt else 'conclusion')
    tgt[col]=tgt[col].rstrip()+''.join(f" {VERB[m['how']]} {m['id']}: {m['note']}." for m in hit)
    d['checked']=d.get('checked','')+f"; the lead: {', '.join(m['id'] for m in hit)} on a full page (its reserve used), so the mark is written one way, on this line only"
    out.append({'staged':d['staged'],'replace':d}); print(d['staged'],[m['id'] for m in hit],'->',tgt[col][-160:])
with open(f'{S}/lead-{B}.jsonl','a') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')

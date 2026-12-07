import json,re
L='/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-29.tsv'
out={}
for line in open(L):
    sid,kind,loc,links=line.rstrip('\n').split('\t')
    f,n=loc.rsplit(':',1)
    row=open('/home/user/Compiler/'+f).read().split('\n')[int(n)-1]
    cells=[c.strip() for c in re.split(r'(?<!\\)\|',row)[1:-1]]
    out[sid]=cells
json.dump(out,open('/tmp/claude-0/s/413540291416/scratchpad/p2-29work/rows.json','w'),indent=0)
for k in ['QRD2','YRD5','KGD5','UPD2','ZPD1','YRO1','QRL1']:
    print(k, out[k][0], len(out[k]), out[k][4] if len(out[k])>4 else out[k])

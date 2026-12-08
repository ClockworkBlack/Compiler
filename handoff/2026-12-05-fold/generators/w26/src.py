import re
def cells(line):
    # split a markdown row on | not inside backticks
    out=[];cur='';tick=False
    s=line.strip()
    i=0
    while i<len(s):
        c=s[i]
        if c=='`': tick=not tick
        if c=='\\' and i+1<len(s) and s[i+1]=='|': cur+='\\|'; i+=2; continue
        if c=='|' and not tick: out.append(cur.strip()); cur=''
        else: cur+=c
        i+=1
    out.append(cur.strip())
    return out[1:-1]
rows={}
for l in open('/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-26.tsv'):
    sid,k,fl,links=l.rstrip('\n').split('\t')
    f,n=fl.rsplit(':',1)
    line=open('/home/user/Compiler/'+f).read().split('\n')[int(n)-1]
    rows[sid]=(k,cells(line))

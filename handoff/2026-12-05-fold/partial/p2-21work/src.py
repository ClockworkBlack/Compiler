import re
def cells_of(line):
    # split a markdown table row on ' | ' respecting backticks minimal
    parts=[]; cur=''; tick=False
    s=line.strip()
    assert s.startswith('|') and s.endswith('|')
    s=s[1:-1]
    i=0
    while i<len(s):
        c=s[i]
        if c=='`': tick=not tick
        if c=='|' and not tick:
            parts.append(cur.strip()); cur=''
        else: cur+=c
        i+=1
    parts.append(cur.strip())
    return parts
def staged_rows():
    rows={}
    for l in open('/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-21.tsv'):
        sid,kind,loc,_=l.rstrip('\n').split('\t')
        f,n=loc.rsplit(':',1)
        line=open('/home/user/Compiler/'+f).read().split('\n')[int(n)-1]
        c=cells_of(line)
        assert c[0]==sid,(sid,c[0])
        rows[sid]=c
    return rows
if __name__=='__main__':
    r=staged_rows()
    for k in ['WED4','XLD7','QED2']: print(k, r[k][4] if len(r[k])>4 else r[k])

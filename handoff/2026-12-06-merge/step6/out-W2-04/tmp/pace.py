import re,sys,statistics as st
fn,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
mindraw=int(sys.argv[4]) if len(sys.argv)>4 else 3000
lines=open(fn,errors='replace').read().split('\n')
rows=[];cur=None
for i in range(a-1,b):
    l=lines[i]
    m=re.search(r'pace up to frame (\d+).*?([\d.]+) fps;.*?, (\d+) draws;.*?thermal (-?\d+), headroom ([\d.]+); CPU MHz (\d+)/(\d+) (\d+)/(\d+); GPU MHz (\d+)/(\d+)',l)
    if m and 'pace cost' not in l:
        cur=dict(line=i+1,fps=float(m[2]),draws=int(m[3]),th=int(m[4]),hd=float(m[5]),c0=int(m[6]),c0cap=int(m[7]),c6=int(m[8]),c6cap=int(m[9]),g=int(m[10]),gcap=int(m[11]))
        continue
    m=re.search(r'pace cost up to frame.*encoder drain ([\d.]+).*encoder on a core ([\d.]+) ms.*passes ([\d.]+) \((\d+)\)',l)
    if m and cur:
        cur.update(drain=float(m[1]),enc=float(m[2]),pms=float(m[3]),pn=int(m[4]));rows.append(cur);cur=None
sel=[r for r in rows if r['draws']>mindraw and r['gcap']==1200] if mindraw>0 else rows
print(len(rows),'pace rows;',len(sel),'selected')
def rng(k): v=[r[k] for r in sel]; return min(v),max(v),st.median(v)
for k in ['draws','c0','c0cap','c6cap','gcap','drain','enc','pms','pn','th','hd','fps']: print(k,rng(k))
us=[r['pms']/r['pn']*1000 for r in sel]; print('us/call',min(us),max(us),st.median(us))
from collections import Counter; print('c0cap',Counter(r['c0cap'] for r in sel))

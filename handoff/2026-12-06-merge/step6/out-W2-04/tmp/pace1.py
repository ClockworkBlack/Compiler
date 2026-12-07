import re,sys,statistics as st
fn,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
lines=open(fn,errors='replace').read().split('\n')
rows=[];cur=None
for i in range(a-1,b):
    l=lines[i]
    m=re.search(r'pace up to frame.*?([\d.]+) fps;.*?, (\d+) draws;.*?thermal (-?\d+), headroom ([\d.]+); CPU MHz (\d+)/(\d+) (\d+)/(\d+); GPU MHz (\d+)/(\d+)',l)
    if m and 'pace cost' not in l:
        cur=dict(line=i+1,draws=int(m[2]),th=int(m[3]),c0cap=int(m[6]),c6cap=int(m[8]),gcap=int(m[10]));continue
    m=re.search(r'pace cost up to frame.*encoder on a core ([\d.]+) ms.*passes ([\d.]+) \((\d+)\)',l)
    m2=re.search(r'replay thread on a core ([\d.]+)',l)
    if m and cur:
        cur.update(enc=float(m[1]),pms=float(m[2]),pn=int(m[3]),rep=float(m2[1]) if m2 else None);rows.append(cur);cur=None
for r in rows: print(r, round(r['pms']/r['pn']*1000,2), round(r['pms']/r['enc']*100,1))

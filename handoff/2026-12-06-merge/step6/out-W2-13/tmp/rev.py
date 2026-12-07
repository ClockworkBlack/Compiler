import re,glob
text={}
for f in glob.glob('chain/*.md'):
    for line in open(f):
        m=re.match(r'\| ([DLCSBOM]\d+\.\d+) \|',line)
        if m: text[m.group(1)]=line
tot=miss=0; misses=[]
for i,t in text.items():
    for r in re.findall(r'Refines ([DLCSBO]\d+\.\d+)',t):
        if r in text:
            tot+=1
            if not re.search(r'Refined by[^|]*\b'+re.escape(i)+r'\b',text[r]):
                miss+=1; misses.append((i,r))
print(tot,miss)
print([m for m in misses if m[0].startswith(('L14','L15','L16'))])

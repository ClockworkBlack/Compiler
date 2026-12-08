import sys,re,glob
ids=set(sys.argv[1:])
for f in sorted(glob.glob('/home/user/Compiler/chain/[0-9]*.md')):
    for line in open(f):
        m=re.match(r'\| ([A-Z]\d+\.\d+) \|',line)
        if m and m.group(1) in ids: print(line.rstrip()[:1500]); print()

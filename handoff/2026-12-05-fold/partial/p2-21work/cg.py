import sys,re,glob
# usage: cg.py term [term...]  -> chain rows containing ALL terms (case-insens)
terms=[t.lower() for t in sys.argv[1:]]
for f in sorted(glob.glob('/home/user/Compiler/chain/[0-9]*.md')):
    for line in open(f):
        if not line.startswith('| '): continue
        l=line.lower()
        if all(t in l for t in terms):
            m=re.match(r'\| ([A-Z]\d+\.\d+) ',line)
            if m:
                print(m.group(1), line[len(m.group(0)):][:400].rstrip())

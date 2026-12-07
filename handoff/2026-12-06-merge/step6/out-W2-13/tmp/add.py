import sys
# usage: add.py OUT < row-file with 5 lines: id, verdict, sources, finding, fix
p=sys.argv[1]
vals=[l.rstrip('\n') for l in sys.stdin.read().split('\n@@\n')]
assert len(vals)==5, len(vals)
vals=[v.replace('\t',' ').replace('\n',' ').strip() for v in vals]
open(p,'a').write('\t'.join(vals)+'\n')

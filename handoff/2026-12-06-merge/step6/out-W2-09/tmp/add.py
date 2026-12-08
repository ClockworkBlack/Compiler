import sys
# usage: add.py id verdict sources finding fix  (each arg one cell)
cells=[c.replace('\t',' ').replace('\n',' ') for c in sys.argv[1:6]]
assert len(cells)==5
with open('/home/user/Compiler/handoff/2026-12-06-merge/step6/out-W2-09/rows.tsv','a') as f:
    f.write('\t'.join(cells)+'\n')

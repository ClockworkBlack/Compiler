import sys
# usage: add.py id verdict sources finding fix
f=open('/home/user/Compiler/handoff/2026-12-06-merge/step6/out-W2-04/rows.tsv','a')
vals=[a.replace('\t',' ').replace('\n',' ') for a in sys.argv[1:6]]
assert len(vals)==5
f.write('\t'.join(vals)+'\n')

# W1-12's own row writer: append one row (5 args) to out-W1-12/rows.tsv only.
import sys,os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','rows.tsv')
if not os.path.exists(p):
    open(p,'w').write('id\tverdict\tsources_read\tfinding\tfix\n')
f=[a.replace('\t',' ').replace('\n',' ') for a in sys.argv[1:6]]
assert len(f)==5, len(f)
ids=[l.split('\t')[0] for l in open(p)]
assert f[0] not in ids, 'already: '+f[0]
open(p,'a').write('\t'.join(f)+'\n')
print('ok',f[0])

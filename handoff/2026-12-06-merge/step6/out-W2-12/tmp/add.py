import sys,os
f='rows.tsv'
new=not os.path.exists(f)
with open(f,'a') as o:
    if new: o.write('id\tverdict\tsources_read\tfinding\tfix\n')
    for line in sys.stdin.read().strip('\n').split('\n'):
        parts=line.split(' ||| ')
        assert len(parts)==5, line
        o.write('\t'.join(p.strip() for p in parts)+'\n')

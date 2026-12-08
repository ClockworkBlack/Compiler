import sys
row=[a.replace('\t',' ').replace('\n',' ') for a in sys.argv[1:]]
assert len(row)==5
open('rows.tsv','a').write('\t'.join(row)+'\n')

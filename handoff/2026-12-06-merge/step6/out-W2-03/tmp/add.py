import sys
f=sys.argv[1]
fields=[a.replace('\t',' ').replace('\n',' ') for a in sys.argv[2:7]]
open(f,'a').write('\t'.join(fields)+'\n')

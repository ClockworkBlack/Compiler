import sys,os
p=os.path.join(os.path.dirname(__file__),'..','verdicts.tsv')
if not os.path.exists(p):
    open(p,'w').write('file\tn\tid\tcolumn\tverdict\tsources_read\twhy\tnew\n')
f,n,i,c,v,s,w=sys.argv[1:8]
new=sys.argv[8] if len(sys.argv)>8 else ''
for x in (s,w,new): assert '\t' not in x and '\n' not in x
open(p,'a').write('\t'.join([f,n,i,c,v,s,w,new])+'\n')

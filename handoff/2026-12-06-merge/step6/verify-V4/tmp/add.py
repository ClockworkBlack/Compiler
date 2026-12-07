import sys
f,n,i,c,v,s,w=sys.argv[1:8]
new=sys.argv[8] if len(sys.argv)>8 else ''
row=[f,n,i,c,v,s,w,new]
row=[x.replace('\t',' ').replace('\n',' ') for x in row]
open('/home/user/Compiler/handoff/2026-12-06-merge/step6/verify-V4/verdicts.tsv','a').write('\t'.join(row)+'\n')

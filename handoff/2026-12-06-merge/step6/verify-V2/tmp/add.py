import sys,csv,os
p='verdicts.tsv'
new=not os.path.exists(p)
with open(p,'a',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE,escapechar='\\')
    if new: w.writerow(['file','n','id','column','verdict','sources_read','why','new'])
    row=sys.argv[1:]
    assert len(row)==8
    for c in row: assert '\t' not in c and '\n' not in c
    f.write('\t'.join(row)+'\n')

import json,sys
# usage: add.py edits.json-file  (list of edits) ; or note row via args
mode=sys.argv[1]
if mode=='e':
    for e in json.load(open(sys.argv[2])):
        open('edits.jsonl','a').write(json.dumps(e,ensure_ascii=False)+'\n')
else:
    row=json.load(open(sys.argv[2]))
    open('notes.tsv','a').write('\t'.join(x.replace('\t',' ').replace('\n',' ') for x in row)+'\n')

import json,sys
# usage: add.py edits.json (list of dicts) appended to edits.jsonl
for e in json.load(open(sys.argv[1])):
    open('edits.jsonl','a').write(json.dumps(e,ensure_ascii=False)+'\n')

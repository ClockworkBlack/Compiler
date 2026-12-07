import json,sys
# usage: add.py  (reads JSON list from stdin, appends to edits.jsonl)
for e in json.load(sys.stdin):
    open("edits.jsonl","a").write(json.dumps(e,ensure_ascii=False)+"\n")

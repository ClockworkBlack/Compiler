import json, sys
# usage: add.py edits '<json obj>' | add.py notes id decision sources why outside
kind = sys.argv[1]
if kind == "edit":
    obj = json.loads(sys.stdin.read())
    with open("edits.jsonl", "a") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")
else:
    row = json.loads(sys.stdin.read())
    for v in row:
        assert "\t" not in v and "\n" not in v, v
    import os
    new = not os.path.exists("notes.tsv")
    with open("notes.tsv", "a") as f:
        if new:
            f.write("id\tdecision\tsources_read\twhy\toutside\n")
        f.write("\t".join(row) + "\n")

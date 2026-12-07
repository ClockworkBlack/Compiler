import json, sys
# usage: add.py edit ID column old new why   |  add.py note id decision sources why outside
kind = sys.argv[1]
if kind == "edit":
    _, _, i, col, old, new, why = sys.argv
    with open("edits.jsonl", "a") as f:
        f.write(json.dumps({"edit": i, "column": col, "old": old, "new": new, "why": why}, ensure_ascii=False) + "\n")
else:
    _, _, i, dec, src, why, out = sys.argv
    for s in (i, dec, src, why, out):
        assert "\t" not in s and "\n" not in s
    import os
    new = not os.path.exists("notes.tsv")
    with open("notes.tsv", "a") as f:
        if new:
            f.write("id\tdecision\tsources_read\twhy\toutside\n")
        f.write("\t".join([i, dec, src, why, out]) + "\n")

"""Append one edit (json args) or one note row. Usage: add.py edit ID COLUMN OLD NEW WHY | add.py note ID DECISION SOURCES WHY OUTSIDE"""
import json, sys, pathlib
out = pathlib.Path(__file__).resolve().parent.parent
kind = sys.argv[1]
if kind == "edit":
    _, _, i, col, old, new, why = sys.argv
    with open(out / "edits.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"edit": i, "column": col, "old": old, "new": new, "why": why}, ensure_ascii=False) + "\n")
else:
    _, _, i, dec, src, why, outside = sys.argv
    p = out / "notes.tsv"
    if not p.exists():
        p.write_text("id\tdecision\tsources_read\twhy\toutside\n", encoding="utf-8")
    for v in (src, why, outside):
        assert "\t" not in v and "\n" not in v
    with open(p, "a", encoding="utf-8") as f:
        f.write("\t".join([i, dec, src, why, outside]) + "\n")

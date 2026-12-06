import json
G = "/tmp/claude-0/s/413540291416/scratchpad/fold/gen16/"
ns = {}
for f in ["part1.py", "s06.py", "s07.py", "s08.py", "s09.py", "s10.py", "s06b.py", "s07b.py", "s08b.py", "s09b.py", "s10b.py", "edits.py"]:
    exec(open(G + f).read(), ns)
D = ns["D"]
def kind(d):
    if "edit" in d: return 9
    if d.get("action") != "fold": 
        k = ns["A"][d["staged"]]["kind"]
    else:
        k = d.get("kind") or d["parts"][0]["kind"]
    return {"D": 0, "L": 1, "C": 2, "O": 3}[k]
D.sort(key=kind)
ids = [l.split("\t")[0] for l in open("/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-16.tsv") if l.strip()]
got = [d["staged"] for d in D if "staged" in d]
assert len(got) == len(set(got)), [x for x in got if got.count(x) > 1]
print("missing", [i for i in ids if i not in got]); print("extra", [i for i in got if i not in ids])
with open("/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p2-16.jsonl", "w") as f:
    for d in D: f.write(json.dumps(d, ensure_ascii=False) + "\n")
from collections import Counter
print(Counter(d.get("action", "edit") for d in D))

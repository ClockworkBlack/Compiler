"""Session overrides on an agent's decisions: python3 patch.py FILE drop-mark SID CID | drop-edit CID OLD | held SID SAME | hold SID REASON"""
import json, sys
from pathlib import Path
path = Path(sys.argv[1]); op = sys.argv[2]; args = sys.argv[3:]
rows = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
out, hit = [], 0
for d in rows:
    if op == "drop-mark" and d.get("staged") == args[0]:
        before = len(d.get("marks", []))
        d["marks"] = [m for m in d.get("marks", []) if m["id"] != args[1]]
        hit += before - len(d["marks"])
    if op == "drop-edit" and d.get("edit") == args[0] and d.get("old") == args[1]:
        hit += 1; continue
    if op == "held" and d.get("staged") == args[0]:
        d = {"staged": args[0], "action": "held", "same_as": args[1], "checked": "session: " + d.get("checked", "")[:300]}; hit += 1
    if op == "hold" and d.get("staged") == args[0]:
        d = {"staged": args[0], "action": "hold", "reason": args[1]}; hit += 1
    out.append(d)
assert hit, f"nothing matched {op} {args}"
path.write_text("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in out))
print(f"{op} {args}: {hit}")

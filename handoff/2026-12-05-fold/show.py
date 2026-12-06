import json, sys
from pathlib import Path
D = {}
for f in Path("decisions").glob("*.jsonl"):
    for l in f.read_text().splitlines():
        if l.strip():
            d = json.loads(l)
            if "staged" in d: D[d["staged"]] = (f.stem, d)
for sid in sys.argv[1:]:
    f, d = D.get(sid, ("?", {}))
    if d.get("action") != "fold":
        print(f"{sid} ({f}) {d.get('action')} {d.get('same_as', d.get('reason',''))[:150]}"); continue
    for p in d.get("parts") or [{"kind": d["kind"], "cells": d["cells"]}]:
        c = p["cells"]; t = c.get("fact") or c.get("therefore") or c.get("conclusion") or c.get("the missing data")
        print(f"{sid} ({f}) L{d['link']} {p['kind']} {c.get('label','')} :: {t[:330]}")
    if d.get("marks"): print("    marks:", [(m['id'], m['how']) for m in d['marks']])
    print()

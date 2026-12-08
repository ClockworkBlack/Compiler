"""Before writing: coverage of every list, facts folded twice, chain lines marked or edited by more than one decision."""
import collections, json, re, sys
from pathlib import Path

F = Path("/tmp/claude-0/s/413540291416/scratchpad/fold")
names = sys.argv[1:]          # e.g. p1-phone p2-14
decisions = {}
for n in names:
    rows = [json.loads(l) for l in (F / "decisions" / f"{n}.jsonl").read_text().splitlines() if l.strip()]
    decisions[n] = rows
    want = [l.split("\t")[0] for l in (F / "lists" / f"{n}.tsv").read_text().splitlines() if l.strip()]
    got = [d["staged"] for d in rows if "staged" in d]
    missing = [w for w in want if w not in got]
    extra = [g for g in got if g not in want]
    dup = [k for k, v in collections.Counter(got).items() if v > 1]
    acts = collections.Counter(d.get("action", "edit") for d in rows)
    print(f"{n}: {len(want)} listed; {dict(acts)}; missing {missing[:10]}{'…' if len(missing) > 10 else ''} "
          f"({len(missing)}); not in the list {extra[:10]} ({len(extra)}); twice {dup}")

WORD = re.compile(r"[a-z0-9][a-z0-9._%-]*")
def words(t):
    return {w for w in WORD.findall(t.lower()) if len(w) > 2}

folds = []
for n, rows in decisions.items():
    for d in rows:
        if d.get("action") == "fold":
            for part in d.get("parts") or [{"kind": d.get("kind"), "cells": d.get("cells", {})}]:
                if part["kind"] == "D":
                    folds.append((n, d["staged"], d["link"], part["cells"].get("fact", "")))
pairs = []
by_link = collections.defaultdict(list)
for f in folds:
    by_link[f[2]].append(f)
for link, fs in by_link.items():
    for i in range(len(fs)):
        wi = words(fs[i][3])
        for j in range(i + 1, len(fs)):
            if fs[i][1] == fs[j][1]:
                continue
            wj = words(fs[j][3])
            if not wi or not wj:
                continue
            jac = len(wi & wj) / len(wi | wj)
            if jac >= 0.55:
                pairs.append((round(jac, 2), fs[i], fs[j]))
pairs.sort(reverse=True)
print(f"\n{len(pairs)} pairs of folded facts that may be one fact (same link, word overlap >= 0.55):")
for jac, a, b in pairs:
    print(f"  {jac}  {a[1]} ({a[0]}) | {b[1]} ({b[0]})\n      A: {a[3][:220]}\n      B: {b[3][:220]}")

marks = collections.defaultdict(list)
edits = collections.defaultdict(list)
for n, rows in decisions.items():
    for d in rows:
        for m in d.get("marks", []):
            marks[m["id"]].append((n, d["staged"], m["how"]))
        if "edit" in d:
            edits[(d["edit"], d["column"])].append((n, d["old"][:60], d["new"][:60]))
print("\nChain lines marked by more than one decision:")
for cid, ms in sorted(marks.items()):
    if len(ms) > 1:
        print(f"  {cid}: {ms}")
print("\nCells edited by more than one decision:")
for key, es in sorted(edits.items()):
    if len(es) > 1:
        print(f"  {key}: {es}")

# folded facts against the chain's standing data lines of the same link (a twin folded in an earlier batch)
sys.path.insert(0, "/home/user/Compiler/kit")
from f7kit import chain as chainmod
ch = chainmod.Chain(Path("/home/user/Compiler/chain"), root=Path("/home/user/Compiler"))
print("\nFolded facts close to a chain data line of the same link (>= 0.5):")
for n, sid, link, fact in folds:
    wf = words(fact)
    best = []
    for r in ch.rows.values():
        if r.kind == "D" and r.link == int(link) and r.stands:
            wr = words(r.cells.get("fact", ""))
            if wf and wr:
                j = len(wf & wr) / len(wf | wr)
                if j >= 0.5:
                    best.append((round(j, 2), r.id))
    if best:
        print(f"  {sid} ({n}) ~ {sorted(best, reverse=True)[:3]}: {fact[:160]}")

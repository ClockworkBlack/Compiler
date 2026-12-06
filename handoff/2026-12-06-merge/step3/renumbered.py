"""Step 3, after the fold: one RENUMBERED.tsv row per line of links 21-45 (old_id, new_id, date, where, why), from
renumber-plan.json (build.py), FOLDED.tsv (staged -> chain), the twin reviews and the lead's twin decisions
(twin-final.json: ours -> [chain IDs or staged IDs]). Appends to chain-inbox/RENUMBERED.tsv; --write to write."""
import csv, json, re, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
cls = json.load(open(S / 'classes.json'))
plan = json.load(open(S / 'renumber-plan.json'))
twin_final = json.load(open(S / 'twin-final.json'))
folded = {}
with open(R / 'chain-inbox/FOLDED.tsv', encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        folded[r['staged_id']] = r['chain_id']
def page_of(cid):
    r = ch.rows.get(cid)
    return f"chain/{r.file}" if r is not None else ""
def to_chain(x):
    x = x.strip()
    if re.fullmatch(r"[DLCOSBM]\d+\.\d+", x):
        return x
    return folded.get(x, "")
rows, problems = [], []
for o in cls:
    cid = o['id']; link = cid[1:].split('.')[0]
    retired = f"handoff/2026-12-06-merge/retired-links/{o['file']}"
    if cid in twin_final:
        t = twin_final[cid]
        new = [to_chain(x) for x in t['to']]
        why = re.sub(r"\bMT[DLCO]\d+\b", lambda m: folded.get(m.group(0), m.group(0)), t['why'])   # the new lines' chain IDs
    elif o['class'] == 'map':
        new, why = [], "a map row of a retired link: its pointer to the reports stays on the retired page"
    elif cid in plan:
        p = plan[cid]
        if p['how'] == 'fold':
            new = [to_chain(p['to'])]; why = "moved into a topic link in the merge of 6 Dec 2026 (step 3)"
        elif p['how'] == 'same':
            new = [to_chain(x) for x in p['to'].split(',')]; why = "the same fact as the standing line, which holds it (step 3)"
        else:
            new, why = [], "not moved: " + p.get('why', '')
    else:
        problems.append(f"{cid}: no decision"); continue
    if any(not x for x in new):
        problems.append(f"{cid}: a target did not resolve: {new}"); continue
    for x in new:
        if x not in ch.rows:
            problems.append(f"{cid}: {x} is not a chain line")
    where = page_of(new[0]) if new else retired
    rows.append([cid, ", ".join(new), "2026-12-06", where, why])
print(len(rows), "rows;", len(problems), "problems")
for p in problems[:40]:
    print("  ", p)
if '--write' in sys.argv and not problems:
    with open(R / 'chain-inbox/RENUMBERED.tsv', 'a', encoding='utf-8', newline='') as f:
        for r in rows:
            f.write("\t".join(r) + "\n")
    print("appended")

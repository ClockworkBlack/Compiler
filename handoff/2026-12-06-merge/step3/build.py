"""Step 3, part 2: decisions for `chain fold` from the reviews (review-out-*.json), the origins (origin.json) and the
classes. Writes step3-decisions.jsonl (folds and helds), mw-rows.json (this branch's own rows to stage under MW) and
renumber-plan.json (old ID -> how it maps). Rows without a review yet are skipped and listed. Read-only on the repo.
Verdicts: new -> fold; adds -> fold, refining the standing line; same -> held as that line (an own row: mapped, not
staged); contests and answered -> listed for the lead (decisions in lead.json override any row)."""
import json, re, sys, glob, collections
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain, STATE_COLUMN, TEXT_COLUMN
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
live = {l['id'] for sl in st['slices'] for l in sl['lines']}
cls = {o['id']: o for o in json.load(open(S / 'classes.json'))}
origin = json.load(open(S / 'origin.json'))
lead = json.load(open(S / 'lead.json')) if (S / 'lead.json').exists() else {}
held_ids = {l.split("\t")[0] for l in open(R / 'chain-inbox/HELD.tsv', encoding='utf-8').read().splitlines()[1:]}
reviews, batch = {}, {}
for f in sorted(glob.glob(str(S / 'review-out-[A-G].json'))):
    for e in json.load(open(f, encoding='utf-8')):
        reviews[e['id']] = e; batch[e['id']] = Path(f).stem[-1]
problems = []
order = list(cls)
TOPIC_KINDS = {}
for cid, r in ch.rows.items():
    n = int(cid[1:].split('.')[0])
    if n <= 20:
        TOPIC_KINDS.setdefault(n, set()).add(r.kind)

def strip_marker(cid, text):
    ms = cls[cid]['markers']
    if not ms:
        return text
    m = re.search(r'\s*\(((?:[A-Z]{1,3}[DLCOSB]\d+(?:[,;] ?)?)+)\)\s*$', text)
    if m and [x.strip() for x in re.split(r'[,;]', m.group(1))] == ms:
        return text[:m.start()].rstrip()
    return text

import os
SLICE = {l['id']: Path(sl['file']).parent for sl in st['slices'] for l in sl['lines']}
MW_DIR = Path('chain-inbox/2026-12-06-merge-rows')
LINK = re.compile(r"\]\(([^)\s]+)\)")
def relink(text, base):
    """Every file link of a chain cell (relative to chain/) rewritten relative to base, the staged file's folder,
    where `chain fold` looks first."""
    def one(m):
        t = m.group(1)
        if "://" in t or t.startswith(("#", "mailto:")):
            return m.group(0)
        path, _, anchor = t.partition("#")
        target = (R / 'chain' / path).resolve()
        if not target.exists():
            problems.append(f"a link that does not open from chain/: {t}")
            return m.group(0)
        rel = os.path.relpath(target, (R / base).resolve()).replace(os.sep, "/")
        return f"]({rel}{'#' + anchor if anchor else ''})"
    return LINK.sub(one, text)

def cells(cid, base):
    r = ch.rows[cid]
    return {c: relink(strip_marker(cid, r.cells.get(c, '')), base) for c in r.columns[1:]}

mw_n = collections.Counter()
mw_id, mw_rows, decisions, plan, pending, edits = {}, [], [], {}, [], []
for cid in order:
    o = cls[cid]
    if cid.startswith('_'):
        continue
    if o['class'] == 'map' or (o['class'] == 'twin' and cid not in lead):
        continue                            # a twin the lead decided on (its pairing was wrong) is moved like a row
    rv = lead.get(cid) or reviews.get(cid)
    if rv is None:
        pending.append(cid); continue
    kind = ch.rows[cid].kind
    link = int(rv.get('link') or reviews.get(cid, {}).get('link') or 0)
    if kind == 'O' and link <= 6:
        link = 9
    if rv['verdict'] != 'same' and kind not in TOPIC_KINDS.get(link, set()):
        problems.append(f"{cid}: link {link} has no {kind} table"); continue
    v = rv['verdict']
    og = origin.get(cid, {}).get('origin')
    r0 = reviews.get(cid, rv)                 # the review's own verdict goes in the record; the lead's note follows
    why = (f"moved from {cid} (link {cid[1:].split('.')[0]}) in the merge of 6 Dec 2026 (step 3); compared with links "
           f"1-20 by review batch {batch.get(cid, 'lead')}: {r0['verdict']}" + (f" {r0['other']}" if r0.get('other') else ""))
    for e in (lead.get(cid) or {}).get('edits', []):
        edits.append(dict(e))
    if v in ('contests', 'answered') and cid not in lead:
        problems.append(f"{cid}: {v} {rv.get('other')}: needs the lead"); continue
    if v == 'drop':                          # not moved into links 1-20; its staged line is held with the same reason
        plan[cid] = {"to": "", "how": "not moved", "why": rv['why']}
        if og and og not in held_ids:
            decisions.append({"staged": og, "action": "hold", "reason": rv['why']})
        continue
    if v == 'same':
        other = re.split(r'[,;]', rv['other'])[0].strip()   # held as the first; the map names every line it is in
        if og:
            decisions.append({"staged": og, "action": "held", "same_as": other,
                              "checked": why + ("; " + rv['lead_note'] if rv.get('lead_note') else "")})
        plan[cid] = {"to": ", ".join(rv.get('to') or [x.strip() for x in re.split(r'[,;]', rv['other'])]), "how": "same", "staged": og}
        continue
    if og is None:
        mw_n[kind] += 1
        og = f"MW{kind}{mw_n[kind]}"
        mw_id[cid] = og
        mw_rows.append({"staged": og, "row": cid, "kind": kind, "link": link, "cells": cells(cid, MW_DIR)})
    base = MW_DIR if og.startswith("MW") else SLICE[og]
    d = {"staged": og, "action": "fold", "link": link, "kind": kind, "cells": cells(cid, base), "checked": why}
    if v == 'adds':
        d["marks"] = [{"id": x, "how": "refined"} for x in re.findall(r"[DLCOSB]\d+\.\d+", rv['other'])]
    if rv.get('marks'):
        d["marks"] = rv['marks']
    L = lead.get(cid, {})
    if L.get('wrap'):                       # the moved line is itself overtaken: it moves marked, its cell quoted whole
        col = STATE_COLUMN[kind]
        d["cells"][col] = f'{L["wrap"]} Was: "{d["cells"][col]}"'
    for col, old_t, new_t in L.get('fix', []):          # a slip fixed on the way, recorded in the line's trail
        if d["cells"].get(col, "").count(old_t) != 1:
            problems.append(f"{cid}: fix: {old_t!r} is not once in its {col}"); continue
        d["cells"][col] = d["cells"][col].replace(old_t, relink(new_t, base), 1)    # its links written from chain/
    for col, text in L.get('append', []):
        v = d["cells"][col].rstrip()
        d["cells"][col] = v + ("" if re.search(r"[.!?][\"')\]`*]*$", v) else ".") + " " + text
    if L.get('label'):
        old_l, new_l = L['label']
        if d["cells"].get("label") != old_l:
            problems.append(f"{cid}: its label is not {old_l!r}"); continue
        d["cells"]["label"] = new_l
    if L.get('lead_note'):
        d["checked"] += "; " + L['lead_note']
    decisions.append(d)
    plan[cid] = {"to": og, "how": "fold", "link": link}
# the merged rows' other staged lines: held as the same fact only where the row holds all of them
prim = {}
for cid, p in plan.items():
    prim[cid] = p
for cid in order:
    if cid not in plan:
        continue
    for s in origin.get(cid, {}).get('secondaries', []):
        if not s['covered'] or s['sid'] not in live:
            continue
        p = plan[cid]
        if p['how'] not in ('same', 'fold'):
            continue
        same_as = p['to'].split(',')[0].strip()
        decisions.append({"staged": s['sid'], "action": "held", "same_as": same_as,
                          "checked": f"merged into {cid} by this branch's fold; every figure and name of the staged line "
                                     f"is in the row (6 Dec 2026, step 3)"})
decisions += [dict(x) for x in lead.get('_extra', [])]
# the twins' additions (twinfinal.py): new lines staged under MT, edits on the standing lines
mt_rows = []
if (S / 'twin-new.json').exists():
    for t in json.load(open(S / 'twin-new.json', encoding='utf-8')):
        kind, link = t['kind'], int(t['link'])
        if kind not in TOPIC_KINDS.get(link, set()):
            problems.append(f"{t['staged']}: link {link} has no {kind} table"); continue
        cl = {c: relink(str(v), MW_DIR) for c, v in t['cells'].items()}
        mt_rows.append({"staged": t['staged'], "row": t['ours'], "theirs": t['theirs'], "kind": kind, "link": link, "cells": cl})
        fc, marks = dict(cl), []
        tc = TEXT_COLUMN[kind]
        m = re.search(r"\s*Refines ([DLCOSB]\d+\.\d+): (.+?)\.?\s*$", fc[tc])
        if m and not t.get('nomark'):          # its closing 'Refines X: ...' becomes the mark, so X says 'Refined by' it
            if re.search(r"\b[DLCOSB]\d+\.\d+\b", m.group(2)):
                problems.append(f"{t['staged']}: its Refines note names an ID")
            fc[tc] = fc[tc][:m.start()].rstrip()
            marks.append({"id": m.group(1), "how": "refined", "note": m.group(2)})
        dd = {"staged": t['staged'], "action": "fold", "link": link, "kind": kind, "cells": fc,
              "checked": f"repo: what the twin {t['ours']} (link {t['ours'][1:].split('.')[0]}) adds to "
                         f"{t['theirs']}, checked at the source in step 3 of the merge of 6 Dec 2026: {t['why']}"}
        if marks:
            dd["marks"] = marks
        decisions.append(dd)
if (S / 'twin-edits.jsonl').exists():
    edits += [json.loads(l) for l in open(S / 'twin-edits.jsonl', encoding='utf-8') if l.strip()]
json.dump(mt_rows, open(S / 'mt-rows.json', 'w'), indent=1, ensure_ascii=False)
json.dump(mw_rows, open(S / 'mw-rows.json', 'w'), indent=1, ensure_ascii=False)
json.dump(plan, open(S / 'renumber-plan.json', 'w'), indent=1, ensure_ascii=False)
order_k = {"D": 0, "L": 1, "C": 2, "S": 3, "B": 4, "O": 5}
folds = [d for d in decisions if d['action'] == 'fold']
folds.sort(key=lambda d: order_k[d['kind']])          # data first, then logic, conclusions, open items
rest = [d for d in decisions if d['action'] != 'fold']
with open(S / 'step3-decisions.jsonl', 'w', encoding='utf-8') as w:
    for d in folds + rest + edits:
        w.write(json.dumps(d, ensure_ascii=False) + "\n")
print("folds", len(folds), "helds", len(rest), "edits", len(edits), "| MW rows", len(mw_rows), dict(mw_n), "| MT rows", len(mt_rows), "| pending", len(pending),
      "| problems", len(problems))
for p in problems:
    print("  ", p)

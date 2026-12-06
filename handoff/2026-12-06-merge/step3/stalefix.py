"""Step 3, after the fold: the STALE-FIXED rows for what the step corrected: slips fixed in moved rows (lead.json fix and
label), moved rows that are themselves overtaken (wrap), standing lines that moved rows partly replace (marks), and
standing lines edited (edits, twin edits that correct). New IDs from FOLDED.tsv. Prints the section; --write inserts it
into research/STALE-FIXED.md above the newest table."""
import csv, json, re, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
lead = json.load(open(S / 'lead.json'))
plan = json.load(open(S / 'renumber-plan.json'))
cls = {o['id']: o for o in json.load(open(S / 'classes.json'))}
folded = {r['staged_id']: r['chain_id'] for r in csv.DictReader(open(R / 'chain-inbox/FOLDED.tsv', encoding='utf-8'), delimiter='\t')}
SKIP_FIX = {"D24.8", "D24.3", "L27.1", "D45.16"}          # staged-ID markers and a citation the resolver would blur: trail only
corrects = json.load(open(S / 'twin-corrects.json')) if (S / 'twin-corrects.json').exists() else []
def new(old):
    p = plan.get(old) or {}
    if p.get('how') == 'same':                 # held as the standing line(s) it repeats
        return p.get('to') or '?'
    return folded.get(p.get('to', ''), '?')
MARKER = re.compile(r"\s*\((?:staged )?[A-Z]{1,3}[DLCOSB]\d+(?:[,;] ?[A-Z]{1,3}[DLCOSB]\d+)*(?:, folded 5 Dec)?\)\s*"
                    r"|,\s*[A-Z]{1,3}[DLCOSB]\d+")      # a staged line's marker dropped on the way: trail only
sys.path.insert(0, str(S))
from rewrite import load_map, rewrite as _rw
RMAP = load_map()                              # run after renumbered.py --write: each old ID of links 21-45 -> its new line
def mt(t):
    """A 'Now' cell as the chain reads after the step: staged MT/MW IDs and old IDs of links 21-45 written as new."""
    t = re.sub(r"\bM[TW][DLCOSB]\d+\b", lambda m: folded.get(m.group(0), m.group(0)), t)
    missing = set()
    t = _rw(t, RMAP, missing)
    if missing:
        unmapped.update(missing)
    return t
unmapped = set()
def page(cid):
    return f"chain/{ch.rows[cid].file}" if cid in ch.rows else "?"
def q(t):
    return '"' + t.replace("|", "\\|") + '"'
def reason(note):
    return note[0].upper() + note[1:] if note else ""
rows, wraps = [], []
for old, v in lead.items():
    if old.startswith('_') or v.get('verdict') == 'drop':
        continue
    f = f"`chain/{cls[old]['file']}` ({old}, now {new(old)})"
    if old not in SKIP_FIX:
        for col, a, b in v.get('fix', []):
            if MARKER.fullmatch(a) and not b:
                continue
            rows.append(f"| {f} | {q(a.strip(' ;,'))} | " + (f"{q(mt(b))}: " if b else "Dropped: ") + f"{reason(mt(v.get('lead_note', '')))} |")
    if v.get('stale'):
        rows.append(f"| {f} | {q(v['stale'][0])} | {mt(v['stale'][1])} |")
    if v.get('label'):
        rows.append(f"| {f}, its label | {q(v['label'][0])} | {q(v['label'][1])}: {reason(mt(v.get('lead_note', '')))} |")
    if v.get('wrap'):
        wraps.append(f"{old} (now {new(old)}): {re.sub(r'[*]', '', v['wrap']).rstrip('.')}")
    for m in v.get('marks', []):
        if m['how'] in ('partly replaced', 'replaced'):
            rows.append(f"| `{page(m['id'])}` ({m['id']}) | As it stood | {m['how'].capitalize()} by {new(old)}: {m['note']} |")
    for e in v.get('edits', []):
        if e['column'] == 'source':
            continue
        rows.append(f"| `{page(e['edit'])}` ({e['edit']}), {e['column']} | {q(e['old'])} | {q(mt(e['new']))} |")
for e in corrects:
    rows.append(f"| `{page(e['edit'])}` ({e['edit']}), {e['column']} | {q(e['old'])} | {q(mt(e['new']))}: {e['why']} |")
if wraps:
    rows.insert(0, "| Links 21–45, rows moved into links 1–20 in step 3 (their pages retired) | Each row as it stood | Each moved "
                   "marked by the standing line that overturns it, its cell quoted whole: " + "; ".join(wraps) + " |")
out = ["## Stale statements fixed on 6 December 2026: links 21–45 moved into links 1–20", "",
       "Step 3 of [the merge plan](../handoff/2026-12-06-merge/PLAN.md) moved every row of links 21–45 into links 1–20 "
       "through `chain fold`; where a row was overtaken, slipped, or overturned a standing line, the lead read it again "
       "at its sources first. Each line's trail is in `chain-inbox/FOLDED.tsv`; each old ID's new one in "
       "`chain-inbox/RENUMBERED.tsv`.", "", "| File | Said | Now |", "|---|---|---|", *rows, ""]
text = "\n".join(out)
print(text)
print(len(rows), "rows;", sum(1 for r in rows if '?' in r.split('|')[1]), "unresolved;", "unmapped old IDs:", sorted(unmapped))
if '--write' in sys.argv:
    p = R / 'research/STALE-FIXED.md'
    s = p.read_text(encoding='utf-8')
    i = s.index("\n## Stale statements fixed on ") + 1
    p.write_text(s[:i] + text + "\n" + s[i:], encoding='utf-8')
    print("inserted")

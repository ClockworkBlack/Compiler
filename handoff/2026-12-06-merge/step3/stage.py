"""Step 3, part 3: stage this branch's own rows (mw-rows.json) in chain-inbox/2026-12-06-merge-rows/rows.md, cell for
cell, so `chain fold` can move them like any staged line."""
import json, re, collections, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
ch = Chain(R / 'chain', root=R)
rows = json.load(open(S / 'mw-rows.json', encoding='utf-8'))
reviews = {}
for f in sorted(S.glob('review-out-[A-G].json')):
    for e in json.load(open(f, encoding='utf-8')):
        reviews[e['id']] = e
FILES = {int(p.name.split('-')[0]): p.name for p in (R / 'chain').glob('[2-4][0-9]-*.md')}

def c(x):
    return " ".join(str(x).split()).replace("|", "\\|").replace("\\\\|", "\\|")

KEYS = {"D": ["fact", "label", None, "source"], "L": ["therefore", "from"],
        "C": ["from", "conclusion", "status"],
        "O": ["the missing data", "how to get it", "needs", "we expect", "it decides"]}
HEADS = {"D": ("## Data", "| ID | Data | Label | Checked | Source | Belongs to |\n|---|---|---|---|---|---|\n"),
         "L": ("## Logic", "| ID | What follows | From | Belongs to |\n|---|---|---|---|\n"),
         "C": ("## Conclusions", "| ID | From | Conclusion | Status | Belongs to |\n|---|---|---|---|---|\n"),
         "O": ("## Open items", "| ID | The missing data | How to get it | Needs | We expect | It decides | Belongs to |\n"
                                "|---|---|---|---|---|---|---|\n")}
by_link = collections.defaultdict(list)
for r in rows:
    by_link[int(r['row'][1:].split('.')[0])].append(r)
sections = []
for n in sorted(by_link):
    ids = ", ".join(r['staged'] for r in by_link[n])
    others = sorted({reviews[r['row']]['other'] for r in by_link[n] if reviews.get(r['row'], {}).get('other')})
    page = (R / 'chain' / FILES[n]).read_text(encoding='utf-8').splitlines()
    heads = []
    for kk in "DLCO":
        if any(r['kind'] == kk for r in by_link[n]):
            h = next(l[3:].strip() for l in page if l.startswith("## " + HEADS[kk][0][3:]))
            heads.append(f'[chain/{FILES[n]}](../../chain/{FILES[n]}), "{h}"')
    sections.append(f"| link {n}, its own rows ({', '.join(r['row'] for r in by_link[n])}) | {'; '.join(heads)} | {ids} | "
                    f"{', '.join(others) if others else 'none'} |")
n_data = sum(1 for r in rows if r['kind'] == 'D')
out = [
    "# This line of work's own rows of links 21–45, moved into links 1–20 (6 December 2026)",
    "",
    "> **Slice:** `rows` (the rows of links 21–45 that no staged line holds: the facts of the branches merged on 4 "
    "Dec, the queue's findings, this line of work's own logic, conclusions and open items, and the phone's runs and "
    "reads of 3–5 Dec, moved into the topic links in the merge of 6 Dec 2026, step 3 of "
    "handoff/2026-12-06-merge/PLAN.md) · "
    f"**Prefix:** `MW` · **Sections:** {len(sections)} · **Prepared:** 6 Dec 2026, by the lead, cell for cell from the "
    f"rows as they stood · **Checked at the source:** 0 of {n_data} data lines",
    "",
    "Each line below is a chain line of a link that retires (21–45), copied cell for cell without its trailing "
    "staged-ID marker, with its links written from this folder. `chain fold` moves it to the topic link its review "
    "chose; `chain-inbox/RENUMBERED.tsv` maps its old ID to the new one. None was read again at its source here: step 6 "
    "of the merge reads every moved line at its sources.",
    "",
    "## Sections read",
    "",
    "| Section | Source | Staged as | Already in the chain |",
    "|---|---|---|---|",
    *sections,
    "",
]
for k in "DLCO":
    head, table = HEADS[k]
    out += [head, "", table.rstrip("\n")]
    for r in rows:
        if r['kind'] != k:
            continue
        cells = [("report" if key is None else c(r['cells'][key])) for key in KEYS[k]]
        out.append("| " + r['staged'] + " | " + " | ".join(cells) + f" | link {r['link']} |")
    out.append("")
d = R / 'chain-inbox/2026-12-06-merge-rows'
d.mkdir(exist_ok=True)
(d / 'rows.md').write_text("\n".join(out), encoding='utf-8')
print("staged", len(rows), "rows in", d / 'rows.md')

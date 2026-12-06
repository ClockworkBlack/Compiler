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
def write_slice(rows, fname, slug, prefix, title, blurb, intro, others_of):
    by_link = collections.defaultdict(list)
    for r in rows:
        by_link[int(r['row'][1:].split('.')[0])].append(r)
    sections = []
    for n in sorted(by_link):
        ids = ", ".join(r['staged'] for r in by_link[n])
        others = sorted({o for r in by_link[n] for o in others_of(r)})
        page = (R / 'chain' / FILES[n]).read_text(encoding='utf-8').splitlines()
        heads = []
        for kk in "DLCO":
            if any(ch.rows[r['row']].kind == kk for r in by_link[n]):
                h = next(l[3:].strip() for l in page if l.startswith("## " + HEADS[kk][0][3:]))
                heads.append(f'[chain/{FILES[n]}](../../chain/{FILES[n]}), "{h}"')
        sections.append(f"| link {n}, {blurb} ({', '.join(r['row'] for r in by_link[n])}) | {'; '.join(heads)} | {ids} | "
                        f"{', '.join(others) if others else 'none'} |")
    n_data = sum(1 for r in rows if r['kind'] == 'D')
    n_checked = sum(1 for r in rows if r['kind'] == 'D' and r.get('checked'))
    out = [f"# {title}", "", f"> **Slice:** `{slug}` ({intro[0]}) · **Prefix:** `{prefix}` · **Sections:** {len(sections)} · "
           f"**Prepared:** 6 Dec 2026, by the lead, {intro[1]} · **Checked at the source:** {n_checked} of {n_data} data lines",
           "", intro[2], "", "## Sections read", "", "| Section | Source | Staged as | Already in the chain |", "|---|---|---|---|",
           *sections, ""]
    for k in "DLCO":
        if not any(r['kind'] == k for r in rows):
            continue
        head, table = HEADS[k]
        out += [head, "", table.rstrip("\n")]
        for r in rows:
            if r['kind'] != k:
                continue
            cells = [((r.get('checked') or "report") if key is None else c(r['cells'][key])) for key in KEYS[k]]
            out.append("| " + r['staged'] + " | " + " | ".join(cells) + f" | link {r['link']} |")
        out.append("")
    d = R / 'chain-inbox/2026-12-06-merge-rows'
    d.mkdir(exist_ok=True)
    (d / fname).write_text("\n".join(out), encoding='utf-8')
    print("staged", len(rows), "rows in", d / fname)

write_slice(rows, 'rows.md', 'rows', 'MW',
    "This line of work's own rows of links 21–45, moved into links 1–20 (6 December 2026)",
    "its own rows",
    ["the rows of links 21–45 that no staged line holds: the facts of the branches merged on 4 Dec, the queue's findings, "
     "this line of work's own logic, conclusions and open items, and the phone's runs and reads of 3–5 Dec, moved into the "
     "topic links in the merge of 6 Dec 2026, step 3 of handoff/2026-12-06-merge/PLAN.md",
     "cell for cell from the rows as they stood",
     "Each line below is a chain line of a link that retires (21–45), copied cell for cell without its trailing "
     "staged-ID marker, with its links written from this folder. `chain fold` moves it to the topic link its review "
     "chose; `chain-inbox/RENUMBERED.tsv` maps its old ID to the new one. None was read again at its source here: step 6 "
     "of the merge reads every moved line at its sources."],
    lambda r: [reviews[r['row']]['other']] if reviews.get(r['row'], {}).get('other') else [])
mt = json.load(open(S / 'mt-rows.json', encoding='utf-8')) if (S / 'mt-rows.json').exists() else []
for r in mt:
    r['checked'] = 'repo'
if mt:
    write_slice(mt, 'twins.md', 'twins', 'MT',
        "What the twins of links 21–45 add to the lines of links 1–20 that hold them (6 December 2026)",
        "what its twins add",
        ["where a row of links 21–45 and a line of links 1–20 folded the same staged line, and the row stated something "
         "true that the line lacks, as a line of its own, in the merge of 6 Dec 2026, step 3 of handoff/2026-12-06-merge/PLAN.md",
         "from the twin reviews, each line checked at its source by a second reader",
         "Each line below holds only what a retiring row (its twin) stated beyond the standing line that folded the same "
         "staged line; additions that fit the standing line's own cell are edits, made in the same fold. Every line was "
         "read at the sources it cites by a reader who had not proposed it. `chain-inbox/RENUMBERED.tsv` maps the twin's "
         "old ID to the standing line and this one."],
        lambda r: [r['theirs']])


"""The staged lines this branch's fold notes call held ("X is held by A and B"), and staged IDs the notes name that are
neither held there nor a marker of a row of links 21-45. Read-only; writes held_notes.json."""
import re, json, csv, collections, sys
from pathlib import Path
R = Path('/home/user/Compiler'); S = Path('/tmp/claude-0/s/333219825567/scratchpad/step3')
st = json.load(open(R / 'chain-inbox/STAGED.json', encoding='utf-8'))
live = {l['id']: sl['file'] for sl in st['slices'] for l in sl['lines']}
folded = {r['staged_id']: r['chain_id'] for r in csv.DictReader(open(R / 'chain-inbox/FOLDED.tsv', encoding='utf-8'), delimiter='\t')}
cls = json.load(open(S / 'classes.json'))
marker_of = {m: o['id'] for o in cls for m in o['markers']}
SID = r'[A-Z]{1,3}[DLCOSB]\d+'
CID = r'[DLCSBOM]\d+\.\d+'
HELD = re.compile(rf'((?:{SID})(?:(?:, |,? and ){SID})*) (?:is|are) held by ((?:chain )?{CID}(?:(?:, |,? and )(?:chain )?{CID})*)')
held, named = {}, collections.defaultdict(set)
for f in sorted(R.glob('chain-inbox/**/*.md')):
    for line in f.read_text(encoding='utf-8').splitlines():
        if not re.match(r'> \*\*Folded into the chain on \d Dec 2026:\*\*', line):
            continue
        for s in re.findall(rf'\b{SID}\b', line):
            if s in live or s in folded:
                named[s].add(str(f.relative_to(R)))
        for m in HELD.finditer(line):
            for s in re.findall(SID, m.group(1)):
                held.setdefault(s, {"by": re.findall(CID, m.group(2)), "file": str(f.relative_to(R)), "text": m.group(0)})
odd = sorted(s for s in named if s in live and s not in held and s not in marker_of)
both = sorted(s for s in held if s in marker_of)
json.dump({"held": held, "odd": odd, "held_and_marker": both}, open(S / 'held_notes.json', 'w'), indent=1)
print('held', len(held), '| live', sum(1 for s in held if s in live), '| folded by E', sum(1 for s in held if s in folded))
print('held and also a row marker', both)
print('named, live, neither held nor a marker:', len(odd), odd[:40])

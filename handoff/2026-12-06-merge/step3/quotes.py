"""Check a twin review's evidence mechanically: every quoted snippet ('...' or `...`) after a file:line reference must
occur in that file within 4 lines of the cited range; every edit's old text must occur once in its cell."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, '/home/user/Compiler/kit')
from f7kit.chain import Chain
R = Path('/home/user/Compiler')
ch = Chain(R / 'chain', root=R)
REF = re.compile(r"((?:[\w.-]+/)*[\w.-]+\.(?:md|py|tsv|txt|json|cpp|h))?:(\d+)(?:[-–](\d+))?")
def norm(s): return re.sub(r"\s+", " ", s.replace("`", "").replace("’", "'")).strip().lower()
def check(e):
    out = []
    ev = e.get('evidence', '')
    last = None
    for m in REF.finditer(ev):
        f = m.group(1) or last
        if not f: continue
        last = f
        p = R / f
        if not p.is_file():
            cands = list(R.glob('**/' + Path(f).name))
            p = cands[0] if len(cands) == 1 else p
        if not p.is_file():
            out.append(f"no file {f}"); continue
        lines = p.read_text(encoding='utf-8', errors='replace').splitlines()
        a, b = int(m.group(2)), int(m.group(3) or m.group(2))
        window = norm(" ".join(lines[max(0, a - 5):b + 4]))
        # quotes up to the next reference
        nxt = REF.search(ev, m.end())
        seg = ev[m.end(): nxt.start() if nxt else len(ev)]
        for q in re.findall(r"'([^']{6,})'", seg):
            for part in [x for x in re.split(r"\s*(?:…|\.\.\.)\s*", q) if len(x) >= 6]:
                if norm(part) not in window:
                    out.append(f"{p.relative_to(R)}:{a}: quote not found: {part[:70]!r}")
    for k in ('edit', 'edit2', 'edit3'):
        ed = e.get(k)
        if not ed: continue
        tgt = ed.get('id') or e['theirs']
        cell = ch.rows[tgt].cells.get(ed['column'], None) if tgt in ch.rows else None
        if cell is None:
            out.append(f"{k}: {tgt} has no column {ed['column']!r}")
        elif cell.count(ed['old']) != 1:
            out.append(f"{k}: old text occurs {cell.count(ed['old'])} times in {tgt}'s {ed['column']}")
    return out
if __name__ == '__main__':
    for f in sys.argv[1:]:
        bad = 0
        for e in json.load(open(f, encoding='utf-8')):
            if e['verdict'] != 'ours-adds': continue
            pr = check(e)
            if pr:
                bad += 1; print(e['ours'], '->', e['theirs'], '|', '; '.join(pr))
        print(f, 'items with problems:', bad)

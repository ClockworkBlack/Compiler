"""Step 3: rewrite every citation of a retired line (links 21-45) to the line it became, from chain-inbox/RENUMBERED.tsv.
Ranges ("D45.8–D45.13", "L34.8 to L34.11") are expanded through the old numbering, mapped one by one, and runs that
are still consecutive in one link are written as a range again. Usage: rewrite.py [--write] FILE... ; without --write
it prints what would change. Unmapped IDs are reported, never guessed."""
import csv, re, sys
from pathlib import Path

ROOT = Path('/home/user/Compiler')
RET = r'(?:2[1-9]|3[0-9]|4[0-5])'
ONE = re.compile(r'\b([DLCOSBM])(' + RET + r')\.(\d+)\b')
RANGE = re.compile(r'\b([DLCOSBM])(' + RET + r')\.(\d+)( ?(?:–|-|to) ?)(?:\1\2\.)?(\d+)\b')

def load_map(path=ROOT / 'chain-inbox/RENUMBERED.tsv'):
    m = {}
    with open(path, encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            m[r['old_id']] = [x.strip() for x in r['new_id'].split(',') if x.strip()]
    return m

def compress(ids):
    """['D5.1', 'D5.2', 'D5.3', 'D5.7'] -> 'D5.1–D5.3, D5.7' (runs of three or more in one link and kind)."""
    out, i = [], 0
    def key(x):
        k, rest = x[0], x[1:]
        a, b = rest.split('.')
        return k, int(a), int(b)
    while i < len(ids):
        j = i
        while (j + 1 < len(ids) and key(ids[j + 1])[:2] == key(ids[j])[:2]
               and key(ids[j + 1])[2] == key(ids[j])[2] + 1):
            j += 1
        if j - i >= 2:
            out.append(f"{ids[i]}–{ids[j]}")
        else:
            out += ids[i:j + 1]
        i = j + 1
    return ", ".join(out)

def rewrite(text, m, missing):
    def one_list(old):
        if old not in m or not m[old]:
            missing.add(old)
            return None
        return m[old]

    def rng(mt):
        k, link, a, sep, b = mt.group(1), mt.group(2), int(mt.group(3)), mt.group(4), int(mt.group(5))
        if b <= a or b - a > 60:
            return mt.group(0)
        new, bad = [], False
        for n in range(a, b + 1):
            got = one_list(f"{k}{link}.{n}")
            if got is None:
                bad = True
                continue
            for g in got:
                if g not in new:
                    new.append(g)
        if bad:
            return mt.group(0)
        return compress(new)

    kept = []                                   # a range that cannot be mapped whole stays as written, both ends old

    def rng_or_keep(mt):
        out = rng(mt)
        if out == mt.group(0):
            kept.append(out)
            return f"\x00{len(kept) - 1}\x00"
        return out
    text = RANGE.sub(rng_or_keep, text)

    def single(mt):
        got = one_list(mt.group(0))
        return mt.group(0) if got is None else ", ".join(got)
    text = ONE.sub(single, text)
    return re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], text)

if __name__ == '__main__':
    write = '--write' in sys.argv
    files = [a for a in sys.argv[1:] if a != '--write']
    m = load_map()
    total_missing = set()
    for f in files:
        p = Path(f)
        t = p.read_text(encoding='utf-8')
        missing = set()
        n = rewrite(t, m, missing)
        total_missing |= missing
        if n != t:
            changed = sum(1 for a, b in zip(t.splitlines(), n.splitlines()) if a != b)
            print(f"{f}: {changed} lines change" + (f"; unmapped {sorted(missing)}" if missing else ""))
            if write:
                p.write_text(n, encoding='utf-8')
        elif missing:
            print(f"{f}: unmapped {sorted(missing)}")
    if total_missing:
        print("UNMAPPED:", len(total_missing), sorted(total_missing)[:50])

"""Step 3, last part: git mv the pages of links 21-45 to handoff/2026-12-06-merge/retired-links/ and rewrite their own
relative links for the new depth (a move, not an edit of their words); then rewrite every link to a retired page in
the live documents. --write to do it."""
import os, re, subprocess, sys
from pathlib import Path
R = Path('/home/user/Compiler')
DEST = R / 'handoff/2026-12-06-merge/retired-links'
pages = sorted(p for p in (R / 'chain').glob('*.md') if re.match(r'(2[1-9]|3\d|4[0-5])-', p.name))
LINK = re.compile(r"\]\(([^)\s]+)\)")
write = '--write' in sys.argv
def relink(text, old_dir, new_dir):
    def one(m):
        t = m.group(1)
        if "://" in t or t.startswith(("#", "mailto:")):
            return m.group(0)
        path, _, anchor = t.partition("#")
        target = (old_dir / path).resolve()
        if target.parent == (R / 'chain').resolve() and target.name in {p.name for p in pages}:
            target = (DEST / target.name).resolve()        # a retired page links to another: both move
        rel = os.path.relpath(target, new_dir.resolve()).replace(os.sep, "/")
        return f"]({rel}{'#' + anchor if anchor else ''})"
    return LINK.sub(one, text)
print(len(pages), "pages")
if write:
    DEST.mkdir(parents=True, exist_ok=True)
    for p in pages:
        subprocess.run(["git", "mv", str(p), str(DEST / p.name)], cwd=R, check=True)
        q = DEST / p.name
        q.write_text(relink(q.read_text(encoding='utf-8'), R / 'chain', DEST), encoding='utf-8')
# links to retired pages in live documents
names = {p.name for p in pages}
hits = []
for f in subprocess.run(["git", "ls-files", "*.md"], cwd=R, capture_output=True, text=True).stdout.split():
    fp = R / f
    if f.startswith("handoff/2026-12-06-merge/retired-links/") or not fp.is_file():   # the moved pages are relinked above;
        continue                                  # records elsewhere keep their words, and their links follow the move
    if False:
        continue
    t = fp.read_text(encoding='utf-8')
    def one(m):
        tt = m.group(1)
        path, _, anchor = tt.partition("#")
        if "://" in tt or Path(path).name not in names:
            return m.group(0)
        target = (fp.parent / path).resolve()
        if target.parent != (R / 'chain').resolve():
            return m.group(0)
        rel = os.path.relpath((DEST / target.name).resolve(), fp.parent.resolve()).replace(os.sep, "/")
        hits.append(f)
        return f"]({rel}{'#' + anchor if anchor else ''})"
    n = LINK.sub(one, t)
    if n != t and write:
        fp.write_text(n, encoding='utf-8')
import collections
print("links to retired pages:", dict(collections.Counter(hits)))

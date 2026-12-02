#!/usr/bin/env python3
"""Filters a 'keep both sides' merge of a row table down to what the pick itself changes.

git merge-file --union keeps every line of both sides of a conflict, and the pick's side is the file as it
was upstream when the pick was made, so rows that came upstream after our base (and that the pick did not
add) would come along. This keeps a merged line only when it was in our file before the pick or when the
pick's own diff adds it, and drops lines the pick's diff deletes. Order is the merge's.

Usage: union_rows.py <merged file, rewritten in place> <our file before the pick> <pick diff> <path in the diff>
Standard library only.
"""
import sys


def pick_lines(diff_path, path):
    added, deleted, inside = set(), set(), False
    with open(diff_path, encoding="utf-8", errors="surrogateescape") as fh:
        for line in fh:
            if line.startswith("diff --git "):
                inside = line.rstrip("\n").endswith(f" b/{path}")
                continue
            if not inside or line.startswith(("+++ ", "--- ")):
                continue
            if line.startswith("+"):
                added.add(line[1:].rstrip("\n"))
            elif line.startswith("-"):
                deleted.add(line[1:].rstrip("\n"))
    return added, deleted


def main():
    merged, ours, diff, path = sys.argv[1:5]
    with open(ours, encoding="utf-8", errors="surrogateescape") as fh:
        before = {l.rstrip("\n") for l in fh}
    added, deleted = pick_lines(diff, path)
    with open(merged, encoding="utf-8", errors="surrogateescape") as fh:
        lines = fh.readlines()
    kept, dropped = [], []
    for l in lines:
        s = l.rstrip("\n")
        if s in deleted and s not in added:
            dropped.append(s)
        elif s in before or s in added:
            kept.append(l)
        else:
            dropped.append(s)
    with open(merged, "w", encoding="utf-8", errors="surrogateescape") as fh:
        fh.writelines(kept)
    for s in dropped:
        print(f"  left out (not ours and not the pick's): {s[:120]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

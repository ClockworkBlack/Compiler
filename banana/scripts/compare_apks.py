#!/usr/bin/env python3
"""Compares two APKs entry by entry (CRC-32 and size), looking inside .zip entries too.

Usage: compare_apks.py <official.apk> <f7.apk> [--games <title ID>,...] [--out report.txt]

The F7 build carries fewer games than the official APK, so the other games' host libraries
(lib/arm64-v8a/libnxhost_<id>.so, libnxlaunch_<id>.so) are listed as expected, not as differences.
Prints, for each archive level: entries only in the official APK, only in the F7 APK, and entries whose
contents differ. Signature files (META-INF/) are left out. Standard library only.
"""
import argparse
import io
import re
import sys
import zipfile

PER_GAME = re.compile(r"^lib/arm64-v8a/lib(nxhost|nxlaunch)_([0-9A-F]{16})\.so$")


def entries(zf):
    return {i.filename: (i.CRC, i.file_size) for i in zf.infolist()
            if not i.filename.endswith("/") and not i.filename.startswith("META-INF/")}


def compare(a_zf, b_zf, where, games, lines, depth=0):
    a, b = entries(a_zf), entries(b_zf)
    only_a = sorted(set(a) - set(b))
    only_b = sorted(set(b) - set(a))
    expected = [n for n in only_a if depth == 0 and (m := PER_GAME.match(n)) and m.group(2) not in games]
    only_a = [n for n in only_a if n not in expected]
    changed = sorted(n for n in set(a) & set(b) if a[n] != b[n])
    same = len(set(a) & set(b)) - len(changed)
    lines.append(f"== {where}: {same} entries the same, {len(changed)} differ, "
                 f"{len(only_a)} only in official, {len(only_b)} only in F7"
                 + (f", {len(expected)} other games' libraries left out as expected" if expected else ""))
    for n in only_a:
        lines.append(f"  only in official: {n}")
    for n in only_b:
        lines.append(f"  only in F7:       {n}")
    for n in changed:
        lines.append(f"  differs:          {n}  ({a[n][1]} -> {b[n][1]} bytes)")
        if n.endswith(".zip") and depth < 2:
            try:
                ia = zipfile.ZipFile(io.BytesIO(a_zf.read(n)))
                ib = zipfile.ZipFile(io.BytesIO(b_zf.read(n)))
            except zipfile.BadZipFile:
                continue
            compare(ia, ib, f"{where} > {n}", games, lines, depth + 1)
    return len(changed) + len(only_a) + len(only_b)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("official")
    ap.add_argument("f7")
    ap.add_argument("--games", default="")
    ap.add_argument("--out")
    a = ap.parse_args()
    games = {g for g in a.games.split(",") if g}
    lines = []
    compare(zipfile.ZipFile(a.official), zipfile.ZipFile(a.f7), "APK", games, lines)
    text = "\n".join(lines) + "\n"
    sys.stdout.write(text)
    if a.out:
        with open(a.out, "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()

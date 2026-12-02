#!/usr/bin/env python3
"""Checks that a pack prepared by the official app still fits the F7 build (no new Prepare).

Banana Native decides whether a pack is current with two keys, both computed from the packer tools that
ship inside the APK (assets/pack/tools.zip):

  code     <module>.android.key (scripts/pack_android.py rewrite_keys): the REWRITER files in dm/tools (and
           their known equivalent earlier bytes in dm/tools/rewriter_equiv), the module, the profile's
           patches.py, and only the build and fps_decouple rows of the profile's game.tsv
  shaders  the library version v-<DMSH_VK_CHAIN> (dm/gfx/nvn/dmsh_chain_vk.h) and its stamp inputs.tsv
           (dm/gfx/tools/dmsh_chain.py inputs): the profile's shader tables and its nvn_* / shader_* rows

This compares every one of those inputs between the two APKs, for one game, and exits 1 on any difference.
The REWRITER and INPUT_TABLES lists are read from each APK's own tools, so a change to those lists counts too.

Usage: check_pack_fit.py <official.apk> <f7.apk> [--game 0400486024DEC000]
Standard library only.
"""
import argparse
import ast
import hashlib
import io
import re
import sys
import zipfile


def tools(apk_path):
    apk = zipfile.ZipFile(apk_path)
    return zipfile.ZipFile(io.BytesIO(apk.read("assets/pack/tools.zip"))), apk


def read(z, name):
    try:
        return z.read(name)
    except KeyError:
        return None


def tuple_constant(src, name):
    """The value of NAME = (...) or [...] at the top level of a Python file, without running it."""
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return list(ast.literal_eval(node.value))
    raise ValueError(f"no {name} in the file")


def rows(game_tsv, keep):
    """game.tsv rows whose first cell passes keep(), normalised as pack_android.py's build_rows does."""
    out = []
    for row in game_tsv.split(b"\n"):
        c = [x.strip(b" \r\x0b\x0c") for x in row.split(b"\t")]
        if c and c[0] and not c[0].startswith(b"#") and keep(c[0]):
            out.append(b"\t".join(c))
    return b"\n".join(out)


def h(b):
    return "missing" if b is None else hashlib.sha256(b).hexdigest()[:16]


def inputs(z, game):
    """{label: bytes or None} of every input to the two keys, from one APK's tools."""
    pack = read(z, "scripts/pack_android.py")
    chain = read(z, "dm/gfx/tools/dmsh_chain.py")
    rewriter = tuple_constant(pack.decode(), "REWRITER")
    tables = tuple_constant(chain.decode(), "INPUT_TABLES")
    gt = read(z, f"dm/games/{game}/game.tsv") or b""
    out = {"pack_android.py REWRITER list": "\n".join(rewriter).encode(),
           "dmsh_chain.py INPUT_TABLES list": "\n".join(tables).encode()}
    for f in rewriter:
        out[f"code: dm/tools/{f}"] = read(z, f"dm/tools/{f}")
    for n in sorted(n for n in z.namelist() if n.startswith("dm/tools/rewriter_equiv/") and not n.endswith("/")):
        out[f"code: {n}"] = read(z, n)
    out[f"code: dm/games/{game}/patches.py"] = read(z, f"dm/games/{game}/patches.py")
    out["code: game.tsv build and fps_decouple rows"] = rows(gt, lambda k: k in (b"build", b"fps_decouple"))
    for f in tables:
        out[f"shaders: dm/games/{game}/{f}"] = read(z, f"dm/games/{game}/{f}")
    out["shaders: game.tsv nvn_* and shader_* rows"] = rows(gt, lambda k: k.startswith((b"nvn_", b"shader_")))
    hdr = read(z, "dm/gfx/nvn/dmsh_chain_vk.h")
    if hdr is not None:
        m = re.search(rb"DMSH_VK_CHAIN\s+\"?([0-9a-fA-F]+)", hdr)
        out["shaders: DMSH_VK_CHAIN"] = m.group(1) if m else hdr
    else:
        out["shaders: dm/gfx/nvn/dmsh_chain_vk.h"] = None
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("official")
    ap.add_argument("f7")
    ap.add_argument("--game", default="0400486024DEC000")
    a = ap.parse_args()
    (zo, ao), (zf, af) = tools(a.official), tools(a.f7)
    io_, if_ = inputs(zo, a.game), inputs(zf, a.game)
    bad = 0
    for label in sorted(set(io_) | set(if_)):
        x, y = io_.get(label), if_.get(label)
        same = x == y
        bad += not same
        print(f"{'same     ' if same else 'DIFFERENT'}  {label}  ({h(x)}{'' if same else ' -> ' + h(y)})")
    for name in ("assets/pack/version.txt",):
        x, y = read(ao, name), read(af, name)
        print(f"{'same     ' if x == y else 'differs  '}  {name}  ({(x or b'').decode().strip()} / {(y or b'').decode().strip()})  (informational)")
    print(f"\n{'PASS' if not bad else 'FAIL'}: {len(if_) - bad} of {len(if_)} key inputs the same for {a.game}"
          + ("" if not bad else ": a pack prepared by the official app would need a new code rewrite or shader build"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

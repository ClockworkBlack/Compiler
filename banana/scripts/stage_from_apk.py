#!/usr/bin/env python3
"""Rebuilds Banana Native's packer stage (android/ondevice/build.sh's <work dir>/stage) from an official APK.

build.sh only runs on a Mac (zsh, NativeAOT, Homebrew paths) and its output changes only when dm_pack.c,
the translator or the pinned sources change. When the F7 build changes none of those, the official APK of
the same release already carries the stage's files, so they are copied out of it:

  stage/lib/<the stage's .so files>                    from lib/arm64-v8a/
  stage/python/lib/python3.14/...                      the Python home, wherever the APK keeps it
                                                       (a folder or an archive under assets/)
  stage/bin/dm_pack_cli                                when the APK has it (only the adb test runner uses it)

Usage: stage_from_apk.py <official.apk> <stage dir> [--report <file>]
Standard library only. Exits 1, saying what is missing, when the APK does not hold a full stage.
"""
import argparse
import io
import os
import shutil
import sys
import tarfile
import zipfile

STAGE_LIBS = ["libpython3.14.so", "libnxpack.so", "libzbicdec.so", "libcra.so",
              "libdmsh_xlate.so", "libSPIRV-Tools-shared.so"]
PYHOME = "lib/python3.14/"   # the Python home's own layout, under python/ in the stage
MARKER = PYHOME + "os.py"


def find_home_in_names(names):
    """The prefix p such that p + 'lib/python3.14/os.py' is one of the names, or None."""
    for n in names:
        if n.endswith(MARKER):
            return n[: -len(MARKER)]
    return None


def copy_tree_from_zip(zf, prefix, dest):
    n = 0
    for info in zf.infolist():
        name = info.filename
        if not name.startswith(prefix + PYHOME) or name.endswith("/"):
            continue
        rel = name[len(prefix):]
        out = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with zf.open(info) as src, open(out, "wb") as dst:
            shutil.copyfileobj(src, dst)
        n += 1
    return n


def copy_tree_from_tar(tf, prefix, dest):
    n = 0
    for m in tf.getmembers():
        if not m.isfile() or not m.name.startswith(prefix + PYHOME):
            continue
        rel = m.name[len(prefix):]
        out = os.path.join(dest, rel)
        if os.path.commonpath([os.path.abspath(out), os.path.abspath(dest)]) != os.path.abspath(dest):
            continue  # no paths outside the stage
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with tf.extractfile(m) as src, open(out, "wb") as dst:
            shutil.copyfileobj(src, dst)
        n += 1
    return n


def python_home(apk, dest, report):
    """Copies the Python home into dest (stage/python). Returns a description of where it came from."""
    names = apk.namelist()
    prefix = find_home_in_names(names)
    if prefix is not None:
        n = copy_tree_from_zip(apk, prefix, dest)
        return f"folder {prefix or '/'} in the APK ({n} files)"
    # An archive inside the APK (assets/*.zip, *.tar, *.tar.gz, *.tgz, *.tar.xz)
    for name in names:
        low = name.lower()
        data = None
        if low.endswith(".zip"):
            data = apk.read(name)
            try:
                inner = zipfile.ZipFile(io.BytesIO(data))
            except zipfile.BadZipFile:
                continue
            p = find_home_in_names(inner.namelist())
            if p is not None:
                n = copy_tree_from_zip(inner, p, dest)
                return f"archive {name}, folder {p or '/'} ({n} files)"
        elif low.endswith((".tar", ".tar.gz", ".tgz", ".tar.xz", ".txz", ".tar.zst")):
            if low.endswith(".tar.zst"):
                report.append(f"skipped {name}: zstd tar (no zstd in the standard library)")
                continue
            data = apk.read(name)
            try:
                tf = tarfile.open(fileobj=io.BytesIO(data))
            except tarfile.TarError:
                continue
            p = find_home_in_names(tf.getnames())
            if p is not None:
                n = copy_tree_from_tar(tf, p, dest)
                return f"archive {name}, folder {p or '/'} ({n} files)"
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("apk")
    ap.add_argument("stage")
    ap.add_argument("--report")
    a = ap.parse_args()

    report = []
    apk = zipfile.ZipFile(a.apk)
    names = set(apk.namelist())
    if os.path.exists(a.stage):
        shutil.rmtree(a.stage)
    lib = os.path.join(a.stage, "lib")
    os.makedirs(lib)

    missing = []
    for so in STAGE_LIBS:
        src = "lib/arm64-v8a/" + so
        if src not in names:
            missing.append(src)
            continue
        with apk.open(src) as s, open(os.path.join(lib, so), "wb") as d:
            shutil.copyfileobj(s, d)
        report.append(f"lib/{so}: {apk.getinfo(src).file_size} bytes")

    where = python_home(apk, os.path.join(a.stage, "python"), report)
    if where is None:
        missing.append("the Python home (no lib/python3.14/os.py in the APK or in an archive inside it)")
    else:
        report.append(f"python/: from {where}")
        sp = os.path.join(a.stage, "python", PYHOME, "site-packages")
        for pkg in ("capstone", "lz4"):
            if not os.path.isdir(os.path.join(sp, pkg)):
                missing.append(f"python/{PYHOME}site-packages/{pkg}")

    cli = [n for n in names if n.endswith("/dm_pack_cli") or n == "dm_pack_cli"]
    if cli:
        os.makedirs(os.path.join(a.stage, "bin"))
        out = os.path.join(a.stage, "bin", "dm_pack_cli")
        with apk.open(cli[0]) as s, open(out, "wb") as d:
            shutil.copyfileobj(s, d)
        os.chmod(out, 0o755)
        report.append(f"bin/dm_pack_cli: from {cli[0]}")
    else:
        report.append("bin/dm_pack_cli: not in the APK (only the adb test runner uses it)")

    # What else the APK carries beside the stage, for the log: the native libraries and top-level assets
    report.append("APK native libraries: " + ", ".join(sorted(n.split("/")[-1] for n in names if n.startswith("lib/arm64-v8a/"))))
    report.append("APK assets (top level): " + ", ".join(sorted({n.split("/")[1] for n in names if n.startswith("assets/") and n.count("/") >= 1})))

    for m in missing:
        report.append(f"[RED] missing: {m}")
    text = "\n".join(report) + "\n"
    sys.stdout.write(text)
    if a.report:
        with open(a.report, "w") as fh:
            fh.write(text)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())

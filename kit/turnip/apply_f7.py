#!/usr/bin/env python3
"""Apply the F7 kit's Mesa patches inside a Banners-Turnip build.

build_turnip.sh runs each EXTRA_SCRIPT as `python3 ../../SCRIPT` from inside the Mesa tree, after Banners'
own patches. The workflow copies this file and kit/turnip/patches/ to patches/f7/ of the Banners-Turnip
checkout and appends patches/f7/apply_f7.py to the AIO leg's script list. A patch that does not apply cleanly
stops the build (no fuzz).
"""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
patches = sorted((here / "patches").glob("*.patch"))
if not patches:
    sys.exit("apply_f7: no patches in " + str(here / "patches"))
for p in patches:
    print("apply_f7: applying", p.name, flush=True)
    subprocess.run(["git", "apply", "--check", str(p)], check=True)
    subprocess.run(["git", "apply", str(p)], check=True)
print("apply_f7: applied", len(patches), "patch(es)")

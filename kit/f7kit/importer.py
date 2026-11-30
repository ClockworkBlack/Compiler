"""f7 import: brings any game you own onto the phone, by the route that fits it.

  PC game folder (DRM-free, GOG, or a copied install)  -> staged in Download/F7Import, then
      GameNative's own "Add custom game" import moves it into its storage. A .gamenative file with
      a fixed id goes in first, so 'f7 launch' can start it by id afterwards.
  Copied Steam install (steamapps/common/<folder>)     -> same, and GameNative's "Import custom
      games as Steam games" setting registers it as your Steam copy instead of a re-download.
  Store-locked folders (Ubisoft, EA, Amazon, Epic)     -> refused unless --force: install those
      from GameNative's store library, where you sign in.
  APK or split-APK bundle                              -> checked (arm64, 16 KB alignment), adb install.
  Your disc images and ROMs                            -> Games/<platform>/ for Dolphin or the port.
  Your Switch dumps or a runner's prepared folder      -> Games/Switch/ for the runner.

Every push is resumable (adb push --sync), shows progress, checks free space first, and is
verified on the phone (file count and size; SHA-256 for single files and with --verify full).
Everything is logged to the session, and the game is recorded in your local library.
"""

from __future__ import annotations

import datetime as _dt
import hashlib
import os
import posixpath
import re
import shutil
import tarfile
import tempfile
import threading
import time
import zipfile
from typing import Dict, List, Optional

from . import classify, library, log, sources
from .adb import Adb, AdbError, quote

STAGING = "/sdcard/Download/F7Import"
GAMES = "/sdcard/Games"
DUMP_DIRS = {"gc-disc": "GameCube", "wii-disc": "Wii", "disc-compressed": "GameCube-Wii", "n64-rom": "N64",
             "x360": "Xbox360", "switch-package": "Switch"}
STORE_LOCKED = ("ubisoft", "ea", "amazon", "epic")


class ImportError_(ValueError):
    pass


def safe_name(name: str) -> str:
    n = re.sub(r"[^A-Za-z0-9 ._()+&'-]+", "_", name).strip(" ._")
    return n[:120] or "game"


def _sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _largest_files(folder: str, n: int) -> List[str]:
    sizes = []
    for root, _d, files in os.walk(folder):
        for f in files:
            p = os.path.join(root, f)
            try:
                sizes.append((os.path.getsize(p), p))
            except OSError:
                pass
    return [p for _, p in sorted(sizes, reverse=True)[:n]]


def extract(archive: str, dest_root: Optional[str] = None) -> str:
    """Extracts a zip or tar archive on the PC (never on the phone); returns the folder."""
    s = log.get()
    dest_root = dest_root or os.path.join(library.home(), "tmp")
    name = safe_name(re.sub(r"\.(zip|tar(\.(gz|xz|bz2|zst))?|tgz|txz)$", "", os.path.basename(archive), flags=re.I))
    dest = os.path.join(dest_root, name)
    if zipfile.is_zipfile(archive):
        with zipfile.ZipFile(archive) as zf:
            need = sum(i.file_size for i in zf.infolist())
            _check_pc_space(dest_root, need)
            with s.action("import.extract", archive=archive, dest=dest, bytes=need):
                for info in zf.infolist():  # refuse paths that escape the destination
                    target = os.path.realpath(os.path.join(dest, info.filename))
                    if not target.startswith(os.path.realpath(dest) + os.sep) and target != os.path.realpath(dest):
                        raise ImportError_(f"archive entry escapes the folder: {info.filename}")
                zf.extractall(dest)
    elif tarfile.is_tarfile(archive):
        with tarfile.open(archive) as tf:
            members = tf.getmembers()
            need = sum(m.size for m in members)
            _check_pc_space(dest_root, need)
            with s.action("import.extract", archive=archive, dest=dest, bytes=need):
                root = os.path.realpath(dest)
                for m in members:
                    target = os.path.realpath(os.path.join(dest, m.name))
                    if not (target == root or target.startswith(root + os.sep)) or m.issym() or m.islnk():
                        raise ImportError_(f"archive entry not allowed: {m.name}")
                tf.extractall(dest)
    else:
        raise ImportError_(f"{archive}: only zip and tar archives can be extracted here; extract it yourself first")
    entries = [e for e in os.listdir(dest) if not e.startswith(".")]
    if len(entries) == 1 and os.path.isdir(os.path.join(dest, entries[0])):
        return os.path.join(dest, entries[0])  # the archive held one top folder
    return dest


def _check_pc_space(folder: str, need: int) -> None:
    os.makedirs(folder, exist_ok=True)
    free = shutil.disk_usage(folder).free
    if free < need * 1.05:
        raise ImportError_(f"not enough space on the PC to extract: need {need / 1e9:.1f} GB, have {free / 1e9:.1f} GB")


def plan(path: str, name: Optional[str] = None, game_id: Optional[str] = None, manifest_id: Optional[str] = None,
         force: bool = False) -> Dict:
    """Decides how a file or folder goes onto the phone. Reads only; changes nothing."""
    s = log.get()
    if not os.path.exists(path):
        raise ImportError_(f"{path}: no such file or folder")
    path = os.path.abspath(path)
    base = os.path.basename(path.rstrip(os.sep))
    p: Dict = {"local": path, "warnings": [], "steps": [], "launch": {}}
    sw = sources.switch_dump_layout(path) if os.path.isdir(path) else None
    if sw is not None:
        files, total = sources.folder_stats(path)
        p.update(kind="dump-folder", dump_kind="switch-package", name=name or base, backend="banana-native",
                 source="switch", files=files, bytes=total, switch=sw,
                 remote=f"{GAMES}/Switch/{safe_name(name or base)}")
        p["warnings"] += sw["problems"]
        if sw["problems"]:
            p["blocked"] = "this dump folder is not in the layout Banana Native reads: " + "; ".join(sw["problems"])
        if manifest_id == "oot-switch2" and not any(u["version"] == "131072" for u in sw["updates"]):
            p["warnings"].append("Banana Native has tested Ocarina of Time only at version 2.0 (update 131072); "
                                 "the app tells you if yours differs")
        if sw.get("pack"):
            p["pack"] = sw["pack"]
            p["pack_remote"] = f"{GAMES}/Switch/{os.path.basename(os.path.dirname(sw['pack']))}/android-pack"
    elif os.path.isdir(path):
        det = sources.detect_pc_folder(path)
        c = classify.classify_path(path)
        files, total = sources.folder_stats(path)
        p.update(files=files, bytes=total, detect=det, platforms=c.get("platforms"))
        kinds = {i.get("kind") for i in c.get("items", [])}
        win = [m for m in c.get("main_programs", []) if m.get("kind") == "pe"]
        if win or det["markers"]:
            p["kind"] = "pc-folder"
            if det["source"] == "unsupported":
                p["blocked"] = "; ".join(det["warnings"])
            elif det["source"] in STORE_LOCKED and not force:
                p["blocked"] = (det["advice"][0] if det["advice"] else f"needs {det['source']}") + \
                               " (pass --force to copy it anyway)"
            src = "steam" if det["source"] == "steam" else ("pc-folder" if det["source"] in ("pc-folder", "gog") else det["source"])
            p["source"] = src
            sm = det.get("steam_manifest") or {}
            if src == "steam":
                # The folder must keep its Steam install-folder name for GameNative to match it.
                p["name"] = sm.get("installdir") or base
                appid = sm.get("appid") or det.get("steam_appid")
                if appid:
                    p["launch"] = {"game_source": "STEAM", "app_id": appid}
                p["steam_appid"] = appid
                if name and name != p["name"]:
                    p["warnings"].append(f"kept the folder name '{p['name']}': GameNative matches Steam games by it")
            else:
                p["name"] = name or base
            p["gamenative_id"] = sources.stable_id(game_id or p["name"])
            if "launch" not in p or not p["launch"]:
                p["launch"] = {"game_source": "CUSTOM_GAME", "app_id": p["gamenative_id"]}
            p["exe_unique"] = sources.find_unique_exe(path)
            p["exe_candidates"] = sources.rank_exes(path)
            p["remote"] = f"{STAGING}/{safe_name(p['name'])}"
            p["backend"] = "gamenative"
            p["warnings"] += det["warnings"]
            p["advice"] = det["advice"]
        elif kinds & {"gc-disc", "wii-disc", "disc-compressed", "n64-rom", "switch-package", "x360"} or \
                re.search(r"switch|nsp|xci|pack", base, re.I):
            k = next((i["kind"] for i in c.get("items", []) if i.get("kind") in DUMP_DIRS), "switch-package")
            p.update(kind="dump-folder", dump_kind=k, name=name or base, backend=_dump_backend(k),
                     remote=f"{GAMES}/{DUMP_DIRS[k]}/{safe_name(name or base)}", source=_dump_source(k))
        else:
            p.update(kind="folder", name=name or base, backend="android", source="xbox360",
                     remote=f"{GAMES}/Other/{safe_name(name or base)}")
            p["warnings"].append("no Windows program or console image found: it will be copied as plain files")
    else:
        size = os.path.getsize(path)
        p.update(files=1, bytes=size)
        c = classify.classify_path(path)
        if path.lower().endswith(".nup"):
            c = {"kind": "switch-package", "format": "NUP"}
        k = c.get("kind")
        if k in ("apk", "apk-bundle"):
            p.update(kind=k, name=name or os.path.splitext(base)[0], backend="android", source="apk", classify=c)
            if k == "apk" and "arm64-v8a" not in (c.get("abis") or ["arm64-v8a"]):
                p["blocked"] = "this APK has no arm64-v8a code, and the 8 Elite cannot run 32-bit apps"
            if c.get("page_16k_ready") is False:
                p["warnings"].append("its native libraries are not 16 KB aligned: fine on 4 KB pages today")
        elif k == "switch-package" and (c.get("format") == "XCI" or c.get("encrypted")):
            p.update(kind="dump", dump_kind=k, name=name or base, backend="banana-native", source="switch")
            p["blocked"] = (f"{base} is an {'XCI' if c.get('format') == 'XCI' else 'encrypted retail NSP'} file, which "
                            "Banana Native cannot read: it needs your dump as a folder (base/, updates/, dlc/ with exefs/ "
                            "and romfs/) or a .nup file")
        elif k in DUMP_DIRS:
            p.update(kind="dump", dump_kind=k, name=name or base, backend=_dump_backend(k), source=_dump_source(k),
                     remote=f"{GAMES}/{DUMP_DIRS[k]}/{safe_name(base)}", classify=c)
            p["launch"] = {"file": f"{GAMES}/{DUMP_DIRS[k]}/{safe_name(base)}"} if k in ("gc-disc", "wii-disc") else {}
        elif k == "pe":
            inst = sources.installer_kind(path)
            if inst:
                p.update(kind="installer", installer=inst, name=name or os.path.splitext(base)[0], backend="gamenative",
                         source="installer")
                p["blocked"] = (f"{base} is an installer ({inst}). Install it on your PC and import the installed "
                                "folder, or import the folder that holds the installer")
            else:
                p["blocked"] = f"{base} is a single program: import the folder that holds it and its files"
        elif k == "archive":
            p.update(kind="archive", name=name or base)
            p["blocked"] = "an archive: pass --extract to unpack it on the PC first (zip and tar), or extract it yourself"
        else:
            p.update(kind="unknown", name=name or base)
            p["blocked"] = "not a game folder, APK, disc image or ROM the kit recognises"
    p["id"] = game_id or manifest_id or library.slug(p.get("name", base))
    p["manifest"] = manifest_id
    s.record("import.plan", plan={k: v for k, v in p.items() if k not in ("detect",)})
    return p


def _dump_backend(k: str) -> str:
    return {"gc-disc": "dolphin", "wii-disc": "dolphin", "disc-compressed": "dolphin", "n64-rom": "android",
            "x360": "android", "switch-package": "banana-native"}[k]


def _dump_source(k: str) -> str:
    return {"gc-disc": "gamecube", "wii-disc": "gamecube", "disc-compressed": "gamecube", "n64-rom": "n64",
            "x360": "xbox360", "switch-package": "switch"}[k]


def steps_for(p: Dict) -> List[str]:
    k = p["kind"]
    st = []
    if k == "pc-folder":
        if p.get("source") == "steam":
            st.append("In GameNative: Settings > Interface > turn on 'Import custom games as Steam games' "
                      "(you must be signed in to Steam and own the game).")
        st.append(f"In GameNative: Library > Add custom game > pick Download/F7Import/{safe_name(p['name'])} > "
                  "tick 'Remove original after import' > wait for 'Game imported'.")
        exe = p.get("exe_unique")
        if exe:
            st.append(f"GameNative will find its program on its own: {exe}.")
        elif p.get("exe_candidates"):
            st.append("If GameNative asks 'Executable Selection Required', open Custom Game Settings and pick "
                      f"{p['exe_candidates'][0]['exe']} (the kit's best guess).")
        st.append(f"Then start it from here: python3 kit/f7.py launch {p['id']}")
        if p.get("source") == "steam" and p.get("steam_appid"):
            st.append("If the setting was off, GameNative lists it as a custom game instead; then run "
                      f"'python3 kit/f7.py library set {p['id']} --game-source CUSTOM_GAME --app-id {p['gamenative_id']}'.")
    elif k in ("dump", "dump-folder"):
        dk = p["dump_kind"]
        folder = DUMP_DIRS[dk]
        if dk in ("gc-disc", "wii-disc", "disc-compressed"):
            st.append(f"In Dolphin (first time only): add the folder Games/{folder} to its game list.")
            if (p.get("classify") or {}).get("game_id") == "GN7E69":
                st.append("NFL Street Reborn: then run 'python3 kit/f7.py nfl prepare' and 'nfl push' for its settings and textures.")
        elif dk == "n64-rom":
            st.append(f"Open the port (Ship of Harkinian for Ocarina, Zelda64Recomp for Majora's Mask) and pick "
                      f"Games/{folder}/{safe_name(os.path.basename(p['local']))} when it asks for the ROM.")
        elif dk == "switch-package":
            st.append("Banana Native needs 'All files access' (it asks on first start).")
            st.append(f"In Banana Native: Add game > pick Games/{folder}/{safe_name(p['name'])}."
                      + (" It finds the prepared pack next to it." if p.get("pack") else
                         " Then Prepare (about 20-45 minutes the first time; keep the phone on the charger)."))
            st.append("Settings > Readiness check fixes most missing items. The first starts are slow until the GPU "
                      "driver's pipeline cache fills: measure after that.")
        elif dk == "x360":
            st.append(f"Point the port's app at Games/{folder}/{safe_name(p['name'])} as its own instructions say.")
    elif k in ("apk", "apk-bundle"):
        st.append("Installed. Open it from the app drawer.")
    return st


def _df_available_kb(adb: Adb, remote_dir: str) -> Optional[int]:
    out = adb.shell(f"df -k {quote(remote_dir)} 2>/dev/null | tail -n 1", label="import.df")
    nums = [int(x) for x in out.split() if x.isdigit()]
    return nums[2] if len(nums) >= 3 else None  # 1K-blocks, Used, Available


def _remote_kb(adb: Adb, remote: str) -> int:
    out = adb.shell(f"du -sk {quote(remote)} 2>/dev/null", label="import.du")
    m = re.match(r"\s*(\d+)", out)
    return int(m.group(1)) if m else 0


def push_with_progress(adb: Adb, local: str, remote: str, total_bytes: int, interval: float = 10.0) -> str:
    """adb push --sync (re-running resumes: files already on the phone are skipped), with progress."""
    s = log.get()
    src = local + os.sep + "." if os.path.isdir(local) else local
    proc = adb.popen(["push", "--sync", src, remote])
    stop = threading.Event()
    t0 = time.time()
    start_kb = _remote_kb(adb, remote) if os.path.isdir(local) else 0

    def monitor():
        last_kb, last_t = start_kb, time.time()
        while not stop.wait(interval):
            try:
                kb = _remote_kb(adb, remote)
            except AdbError:
                continue
            now = time.time()
            rate = (kb - last_kb) / 1024 / max(now - last_t, 0.001)
            done = kb * 1024
            pct = 100.0 * done / total_bytes if total_bytes else 0
            left = (total_bytes - done) / (rate * 1024 * 1024) / 60 if rate > 0.1 else None
            s.info(f"pushed {done / 1e9:.2f} of {total_bytes / 1e9:.2f} GB ({min(pct, 100):.0f}%) at {rate:.0f} MB/s"
                   + (f", about {left:.0f} min left" if left else ""))
            s.record("import.progress", bytes=done, total=total_bytes, mb_s=round(rate, 1))
            last_kb, last_t = kb, now

    th = threading.Thread(target=monitor, name="push-progress", daemon=True)
    if os.path.isdir(local) or total_bytes > 200 * 1024 * 1024:
        th.start()
    out_lines = []
    for line in proc.stdout:
        out_lines.append(line.rstrip())
        if len(out_lines) > 400:
            out_lines = out_lines[-200:]
    rc = proc.wait()
    stop.set()
    tail = "\n".join(out_lines[-20:])
    s.record("action.end", action="adb.popen", args="push --sync", rc=rc, seconds=round(time.time() - t0, 1),
             status="ok" if rc == 0 else "error", tail=tail[-600:])
    if rc != 0:
        s.raw("push-failed", tail)
        raise AdbError(f"adb push failed (exit {rc}): {tail[-300:]}")
    return tail


def verify(adb: Adb, p: Dict, level: str = "quick") -> Dict:
    s = log.get()
    res: Dict = {"level": level}
    remote, local = p["remote"], p["local"]
    if os.path.isdir(local):
        out = adb.shell(f"find {quote(remote)} -type f | wc -l", label="import.count")
        n = int(out.strip() or 0) if out.strip().isdigit() else -1
        kb = _remote_kb(adb, remote)
        res.update(files_phone=n, files_pc=p["files"], kb_phone=kb, bytes_pc=p["bytes"])
        res["ok"] = n >= p["files"] and kb * 1024 >= p["bytes"] * 0.98
        if level == "full":
            checked = []
            for f in _largest_files(local, 5):
                rel = os.path.relpath(f, local).replace(os.sep, "/")
                with s.action("import.sha256", file=rel):
                    phone = adb.shell(f"sha256sum {quote(remote + '/' + rel)}", timeout=900, label="import.sha256").split()
                    pc = _sha256(f)
                checked.append({"file": rel, "match": bool(phone) and phone[0] == pc})
            res["sha256"] = checked
            res["ok"] = res["ok"] and all(c["match"] for c in checked)
    else:
        target = remote
        out = adb.shell(f"stat -c %s {quote(target)}", label="import.stat").strip()
        res["size_phone"] = int(out) if out.isdigit() else None
        res["size_pc"] = p["bytes"]
        res["ok"] = res["size_phone"] == p["bytes"]
        if level != "none":
            phone = adb.shell(f"sha256sum {quote(target)}", timeout=1800, label="import.sha256").split()
            res["sha256_pc"] = _sha256(local)
            res["sha256_match"] = bool(phone) and phone[0] == res["sha256_pc"]
            res["ok"] = res["ok"] and res["sha256_match"]
    s.record("import.verify", **res)
    return res


def execute(adb: Adb, p: Dict, verify_level: str = "quick") -> Dict:
    s = log.get()
    if p.get("blocked"):
        raise ImportError_(p["blocked"])
    adb.ensure_device()
    result: Dict = {"id": p["id"], "kind": p["kind"]}
    if p["kind"] in ("apk", "apk-bundle"):
        before = set(adb.shell("pm list packages", label="import.packages").split())
        if p["kind"] == "apk":
            adb.install(p["local"])
        else:
            tmp = tempfile.mkdtemp(prefix="f7-apks-")
            with zipfile.ZipFile(p["local"]) as zf:
                apks = [n for n in zf.namelist() if n.endswith(".apk")]
                for n in apks:
                    zf.extract(n, tmp)
            adb.run(["install-multiple", "-r"] + [os.path.join(tmp, n) for n in apks], timeout=900,
                    label="adb.install-multiple")
            shutil.rmtree(tmp, ignore_errors=True)
        after = set(adb.shell("pm list packages", label="import.packages").split())
        new = sorted(x.split(":", 1)[1] for x in after - before if x.startswith("package:"))
        pkg = new[0] if len(new) == 1 else None
        if pkg:
            p["launch"] = {"package": pkg}
        else:
            s.warn("could not tell which package was installed (an update of an installed app?): "
                   f"set it with 'f7 library set {p['id']} --package <name>'")
        result["package"] = pkg
    else:
        remote = p["remote"]
        parent = remote if os.path.isdir(p["local"]) else posixpath.dirname(remote)
        adb.shell(f"mkdir -p {quote(parent)}", check=True, label="import.mkdir")
        avail = _df_available_kb(adb, parent)
        need = p["bytes"] * (1.10 if p["kind"] == "pc-folder" else 1.02) + 512 * 1024 * 1024
        if avail is not None:
            already = _remote_kb(adb, remote) * 1024
            if avail * 1024 + already < need:
                raise ImportError_(f"not enough space on the phone: need {need / 1e9:.1f} GB, "
                                   f"have {avail * 1024 / 1e9:.1f} GB free")
            s.info(f"phone has {avail * 1024 / 1e9:.1f} GB free; this needs about {need / 1e9:.1f} GB")
        s.info(f"pushing {p['bytes'] / 1e9:.2f} GB ({p.get('files', 1)} files) to {remote}")
        result["push"] = push_with_progress(adb, p["local"], remote, p["bytes"])
        result["verify"] = verify(adb, p, verify_level)
        if not result["verify"].get("ok"):
            raise ImportError_(f"the copy on the phone does not match: {result['verify']} "
                               "(run the same import again: it resumes and fills the gaps)")
        if p.get("pack"):
            s.info(f"also copying the prepared pack to {p['pack_remote']}")
            adb.shell(f"mkdir -p {quote(p['pack_remote'])}", check=True, label="import.mkdir")
            pf, pb = sources.folder_stats(p["pack"])
            push_with_progress(adb, p["pack"], p["pack_remote"], pb)
            result["pack"] = p["pack_remote"]
        if p["kind"] == "pc-folder":
            meta = '{"appId": %d}' % p["gamenative_id"]
            adb.shell(f"printf %s {quote(meta)} > {quote(remote + '/.gamenative')}", check=True, label="import.gamenative-id")
            result["gamenative_id"] = p["gamenative_id"]
    entry = {
        "title": p.get("name"), "source": p.get("source"), "kind": p["kind"], "backend": p.get("backend"),
        "manifest": p.get("manifest"), "launch": p.get("launch") or None,
        "import": {"phone_path": p.get("remote"), "bytes": p.get("bytes"), "files": p.get("files"),
                   "local_name": os.path.basename(p["local"]), "verify": (result.get("verify") or {}).get("level"),
                   "pushed": _dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                   "gamenative_id": p.get("gamenative_id"), "exe_guess": p.get("exe_unique") or
                   ((p.get("exe_candidates") or [{}])[0].get("exe"))},
    }
    library.put(p["id"], entry)
    result["library"] = library.path()
    result["steps"] = steps_for(p)
    s.record("import.done", result={k: v for k, v in result.items() if k != "push"})
    return result

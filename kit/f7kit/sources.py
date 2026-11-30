"""Where a game you own can come from, and how each kind gets onto the phone.

Store libraries are GameNative's own integrations (it signs in to each store and installs from
it: utils/LibraryItem.kt GameSource and ui/screen/auth/*OAuthActivity.kt, master c1dc119).
Folders and installers you already have go in as GameNative custom games: GameNative copies a
picked folder into its own storage ("Add custom game", utils/CustomGameImporter.kt) and keeps
the game's numeric id in a .gamenative file in the folder (utils/GameMetadataManager.kt), which
is how the kit launches imported games by id. Console dumps you made from your own games go to
the matching runner or port. Making dumps, keys and firmware are out of scope.
"""

from __future__ import annotations

import json
import os
import re
import zlib
from typing import Dict, List, Optional

SOURCES: List[Dict] = [
    {"id": "steam", "kind": "store", "title": "Steam", "backend": "gamenative", "game_source": "STEAM",
     "install": "GameNative > sign in to Steam > install from the library. Or copy your PC's Steam folder with 'f7 import' "
                "(keeps the install-folder name) and turn on Settings > Interface > 'Import custom games as Steam games', so "
                "GameNative registers it as the Steam game you own instead of downloading it again",
     "launch": "by Steam app id (public, e.g. 271590 for GTA V Legacy)"},
    {"id": "epic", "kind": "store", "title": "Epic Games Store", "backend": "gamenative", "game_source": "EPIC",
     "install": "GameNative > sign in to Epic > install from the Epic library", "launch": "by GameNative's id: 'f7 library shortcuts'"},
    {"id": "gog", "kind": "store", "title": "GOG", "backend": "gamenative", "game_source": "GOG",
     "install": "GameNative > sign in to GOG > install. GOG games are usually DRM-free, so a copied install or an installed "
                "offline installer also works as a custom game ('f7 import')", "launch": "by GameNative's id, or as a custom game"},
    {"id": "amazon", "kind": "store", "title": "Amazon Games", "backend": "gamenative", "game_source": "AMAZON",
     "install": "GameNative > sign in to Amazon > install", "launch": "by GameNative's id: 'f7 library shortcuts'"},
    {"id": "ea", "kind": "store", "title": "EA app", "backend": "gamenative", "game_source": "EA",
     "install": "GameNative > sign in to EA > install (EA titles need the EA app's licence check)", "launch": "by GameNative's id"},
    {"id": "ubisoft", "kind": "store", "title": "Ubisoft Connect", "backend": "gamenative", "game_source": "UBISOFT",
     "install": "GameNative > sign in to Ubisoft > install (Ubisoft titles need Ubisoft Connect)", "launch": "by GameNative's id"},
    {"id": "rockstar", "kind": "store", "title": "Rockstar Games Launcher titles", "backend": "gamenative", "game_source": None,
     "install": "Install the game from the store you bought it on (Steam, Epic or Rockstar), and sign in to your Rockstar "
                "account in GameNative when it asks; it handles the Rockstar launcher's sign-in for those titles",
     "launch": "as the store copy it is"},
    {"id": "pc-folder", "kind": "folder", "title": "A game folder you already have (DRM-free, or installed on your PC)",
     "backend": "gamenative", "game_source": "CUSTOM_GAME",
     "install": "f7 import <folder>: pushes it to the phone, then GameNative > Add custom game > pick it > 'Remove original "
                "after import'", "launch": "by the id the kit writes into the folder's .gamenative file"},
    {"id": "installer", "kind": "installer", "title": "An offline installer (GOG offline installers and similar)",
     "backend": "gamenative", "game_source": "CUSTOM_GAME",
     "install": "Install it on your PC and import the installed folder (quickest), or import the installer's folder and run "
                "the installer inside GameNative first", "launch": "as a custom game"},
    {"id": "apk", "kind": "apk", "title": "A native Android port (APK or split-APK bundle)", "backend": "android",
     "install": "f7 import <file.apk>: checks arm64 code and 16 KB alignment, then installs with adb", "launch": "by package name"},
    {"id": "gamecube", "kind": "dump", "title": "Your GameCube or Wii disc images", "backend": "dolphin",
     "install": "f7 import <image>: checks the disc header, pushes it to Games/GameCube or Games/Wii; add that folder in Dolphin",
     "launch": "from Dolphin's list"},
    {"id": "n64", "kind": "dump", "title": "Your N64 ROMs, for native ports", "backend": "android",
     "install": "f7 import <rom>: reads the game code and checksums, pushes it to Games/N64; pick it in the port "
                "(Ship of Harkinian for Ocarina, Zelda64Recomp for Majora's Mask)", "launch": "the port's app"},
    {"id": "switch", "kind": "dump", "title": "Your Switch or Switch 2 game dumps", "backend": "banana-native",
     "install": "Your dump as a folder (base/, updates/<version>/, dlc/, each with exefs/ and romfs/) or a .nup file; "
                "XCI and encrypted retail NSP files do not work. 'f7 import <folder>' copies it (and a <title ID>-work/"
                "android-pack next to it, if you prepared one on a computer) to Games/Switch; then Banana Native > Add "
                "game > Prepare (about 20-45 minutes on the phone, on the charger)",
     "launch": "the runner's app"},
    {"id": "xbox360", "kind": "dump", "title": "Your Xbox 360 game files, for recompiled ports", "backend": "android",
     "install": "f7 import <folder>: pushes it to Games/Xbox360; point the port's app at it as its own instructions say",
     "launch": "the port's app"},
]

# Markers that tie a PC game folder to a store or launcher (file names, matched case-insensitively).
MARKERS = [
    ("steam", re.compile(r"^steam_api(64)?\.dll$|^steam_appid\.txt$|^steamclient(64)?\.dll$", re.I)),
    ("epic", re.compile(r"^\.egstore$|^EOSSDK-Win(32|64)-Shipping\.dll$", re.I)),
    ("gog", re.compile(r"^goggame-\d+\.(info|hashdb|ico)$|^galaxy(64)?\.dll$", re.I)),
    ("ubisoft", re.compile(r"^(uplay_r[12]_loader(64)?|upc_r2_loader64|uplay_r164)\.dll$", re.I)),
    ("ea", re.compile(r"^Activation(64|x86)?\.dll$|^__Installer$|^installerdata\.xml$", re.I)),
    ("amazon", re.compile(r"^fuel\.json$|^FuelSDK.*\.dll$", re.I)),
    ("rockstar", re.compile(r"^PlayGTAV\.exe$|^title\.rgl$|^socialclub.*\.dll$|^Rockstar-?Games-?Launcher.*\.exe$", re.I)),
    ("battlenet", re.compile(r"^\.build\.info$|^\.product\.db$", re.I)),
    ("msstore", re.compile(r"^appxmanifest\.xml$|^MicrosoftGame\.config$", re.I)),
]
NOT_MAIN = re.compile(r"^(unins|setup|install|crash|report|redist|vc_?redist|dxsetup|directx|ue4prereq|uninstall|"
                      r"easyanticheat|eac|battleye|be_|launcher|updater|dotnet|oalinst|physx|cefsharp|"
                      r"rockstar.?service|subprocess|socialclub)", re.I)
INSTALLER_MARKS = [(b"Inno Setup", "Inno Setup"), (b"Nullsoft", "NSIS"), (b"InstallShield", "InstallShield"),
                   (b"GOG.com", "GOG installer"), (b"WixBurn", "WiX"), (b"7-Zip SFX", "7-Zip self-extractor")]


def switch_dump_layout(folder: str) -> Optional[Dict]:
    """Banana Native reads a dump folder: base/, and updates/<version>/ and dlc/ if present, each with
    exefs/ and romfs/ (its README). Returns what the folder holds, or None if it is not one."""
    def has(d):
        names = {x.lower() for x in os.listdir(d)} if os.path.isdir(d) else set()
        return "exefs" in names and "romfs" in names
    entries = {x.lower(): x for x in os.listdir(folder)}
    if "base" not in entries:
        return None
    base = os.path.join(folder, entries["base"])
    info: Dict = {"base_ok": has(base), "updates": [], "dlc": 0, "problems": []}
    if not info["base_ok"]:
        info["problems"].append("base/ needs both exefs/ and romfs/")
    if "updates" in entries:
        ud = os.path.join(folder, entries["updates"])
        for v in sorted(os.listdir(ud)):
            vd = os.path.join(ud, v)
            if os.path.isdir(vd):
                info["updates"].append({"version": v, "ok": has(vd)})
                if not has(vd):
                    info["problems"].append(f"updates/{v}/ needs both exefs/ and romfs/")
    if "dlc" in entries:
        info["dlc"] = len([x for x in os.listdir(os.path.join(folder, entries["dlc"])) if not x.startswith(".")])
    parent = os.path.dirname(os.path.abspath(folder))
    packs = [x for x in os.listdir(parent) if x.endswith("-work") and os.path.isdir(os.path.join(parent, x, "android-pack"))]
    if packs:
        info["pack"] = os.path.join(parent, packs[0], "android-pack")
    return info


def by_id(source_id: str) -> Dict:
    for s in SOURCES:
        if s["id"] == source_id:
            return s
    raise KeyError(source_id)


def stable_id(name: str) -> int:
    """A positive 31-bit id for a .gamenative file, the same for the same name every time."""
    v = zlib.crc32(("f7kit:" + name.strip().lower()).encode("utf-8")) & 0x7FFFFFFF
    return v or 1


def _walk(folder: str, max_depth: int = 4, max_entries: int = 200000):
    base = folder.rstrip(os.sep).count(os.sep)
    n = 0
    for root, dirs, files in os.walk(folder):
        depth = root.count(os.sep) - base
        if depth >= max_depth:
            dirs[:] = []
        n += len(files) + len(dirs)
        if n > max_entries:
            break
        yield root, dirs, files


def folder_stats(folder: str):
    files, total = 0, 0
    for root, _dirs, fs in os.walk(folder):
        for f in fs:
            try:
                total += os.path.getsize(os.path.join(root, f))
                files += 1
            except OSError:
                pass
    return files, total


def find_unique_exe(folder: str) -> Optional[str]:
    """GameNative's rule (CustomGameScanner.findUniqueExeRelativeToFolder): exactly one .exe in the
    folder root, or exactly one across its immediate subfolders; names starting with 'unins' ignored."""
    def exes(d):
        try:
            return [f for f in os.listdir(d) if f.lower().endswith(".exe") and not f.lower().startswith("unins")
                    and os.path.isfile(os.path.join(d, f))]
        except OSError:
            return []
    root = exes(folder)
    if len(root) == 1:
        return root[0]
    if root:
        return None
    sub = []
    for d in sorted(os.listdir(folder)):
        p = os.path.join(folder, d)
        if os.path.isdir(p):
            sub += [f"{d}/{e}" for e in exes(p)]
    return sub[0] if len(sub) == 1 else None


def rank_exes(folder: str, limit: int = 8) -> List[Dict]:
    """Likely main programs, best first: GUI executables that are not launchers, setups or helpers."""
    out = []
    for root, _dirs, files in _walk(folder, max_depth=5):
        for f in files:
            if not f.lower().endswith(".exe"):
                continue
            p = os.path.join(root, f)
            rel = os.path.relpath(p, folder).replace(os.sep, "/")
            try:
                size = os.path.getsize(p)
            except OSError:
                continue
            score = size / 1e6
            if NOT_MAIN.search(f):
                score -= 1000
            if "binaries/win64" in rel.lower() or "/x64/" in rel.lower():
                score += 50
            score -= rel.count("/") * 5
            out.append({"exe": rel, "size": size, "score": round(score, 1)})
    out.sort(key=lambda x: -x["score"])
    return out[:limit]


def steam_manifest_for(folder: str) -> Optional[Dict]:
    """If the folder sits in a Steam library (steamapps/common/<installdir>), reads its appmanifest."""
    folder = os.path.abspath(folder)
    common = os.path.dirname(folder)
    steamapps = os.path.dirname(common)
    if os.path.basename(common).lower() != "common" or not os.path.isdir(steamapps):
        return None
    installdir = os.path.basename(folder)
    for f in os.listdir(steamapps):
        if re.match(r"appmanifest_\d+\.acf$", f):
            try:
                with open(os.path.join(steamapps, f), encoding="utf-8", errors="replace") as fh:
                    text = fh.read()
            except OSError:
                continue
            kv = dict(re.findall(r'"(appid|name|installdir|SizeOnDisk|buildid)"\s+"([^"]*)"', text))
            if kv.get("installdir", "").lower() == installdir.lower():
                return {"appid": int(kv["appid"]) if kv.get("appid", "").isdigit() else None, "name": kv.get("name"),
                        "installdir": kv.get("installdir"), "buildid": kv.get("buildid")}
    return None


def detect_pc_folder(folder: str) -> Dict:
    """Which store or launcher a game folder depends on, and how to bring it to the phone."""
    found: Dict[str, List[str]] = {}
    info: Dict = {}
    for root, dirs, files in _walk(folder):
        for name in files + dirs:
            for store, rx in MARKERS:
                if rx.search(name):
                    found.setdefault(store, []).append(os.path.relpath(os.path.join(root, name), folder).replace(os.sep, "/"))
            if name.lower() == "steam_appid.txt":
                try:
                    with open(os.path.join(root, name), encoding="utf-8", errors="replace") as fh:
                        v = fh.read().strip()
                    if v.isdigit():
                        info["steam_appid"] = int(v)
                except OSError:
                    pass
            m = re.match(r"goggame-(\d+)\.info$", name, re.I)
            if m:
                info["gog_id"] = int(m.group(1))
                try:
                    with open(os.path.join(root, name), encoding="utf-8", errors="replace") as fh:
                        info["gog_name"] = json.load(fh).get("name")
                except (OSError, ValueError):
                    pass
    sm = steam_manifest_for(folder)
    if sm:
        info["steam_manifest"] = sm
        found.setdefault("steam", []).append("../../appmanifest (Steam library)")
    warnings, advice = [], []
    source = "pc-folder"
    if "msstore" in found:
        warnings.append("Microsoft Store / Xbox app install: these files are protected and do not run outside Windows; "
                        "use another store's copy or stream it")
        source = "unsupported"
    if "battlenet" in found:
        warnings.append("Battle.net install: it needs the Battle.net app, which GameNative does not integrate; stream it")
        source = "unsupported"
    for store, label in (("ubisoft", "Ubisoft Connect"), ("ea", "the EA app"), ("amazon", "Amazon Games"),
                         ("epic", "Epic"), ("steam", "Steam")):
        if store in found and source == "pc-folder":
            if store == "steam":
                source = "steam"
                advice.append("Steam game: keep the folder's name (its Steam install folder) and turn on GameNative's "
                              "Settings > Interface > 'Import custom games as Steam games' before adding it, so it is "
                              "registered as your Steam copy; or install it from GameNative's Steam library")
            elif store == "epic" and not any(".egstore" in x.lower() for x in found["epic"]):
                advice.append("uses Epic Online Services (online features); that alone is not a store lock")
                continue
            else:
                source = store
                advice.append(f"needs {label} to start: install it from GameNative's {label} library instead "
                              "(sign in there); a copied folder will usually stop at the licence check")
            break
    if "gog" in found and source == "pc-folder":
        source = "pc-folder"
        advice.append("GOG game: usually DRM-free, so it runs as a custom game")
    if "rockstar" in found:
        advice.append("Rockstar launcher title: GameNative asks for your Rockstar account sign-in when it starts")
    return {"markers": found, "source": source, "advice": advice, "warnings": warnings, **info}


def installer_kind(path: str, scan_bytes: int = 4 * 1024 * 1024) -> Optional[str]:
    """Names the installer technology if a Windows .exe looks like an installer."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(scan_bytes)
            size = os.path.getsize(path)
            if size > scan_bytes:
                fh.seek(max(0, size - scan_bytes))
                head += fh.read(scan_bytes)
    except OSError:
        return None
    for needle, label in INSTALLER_MARKS:
        if needle in head:
            return label
    if re.match(r"(setup|install).*\.exe$", os.path.basename(path), re.I):
        return "installer (by name)"
    return None

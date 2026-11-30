"""Your own game library: where each game you own came from and how to launch it.

It lives on your PC only (default ~/.f7kit/library.json, or $F7_HOME/library.json), never in
the repository, because it holds your store ids, file names and phone paths. Manifests in the
repository stay generic; the library fills in the parts that are yours (which store copy, the
custom-game id, a runner's package name, a disc image's path).
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import re
from typing import Dict, List, Optional

from . import log


def home() -> str:
    return os.environ.get("F7_HOME") or os.path.join(os.path.expanduser("~"), ".f7kit")


def path() -> str:
    return os.path.join(home(), "library.json")


def load() -> Dict:
    p = path()
    if not os.path.isfile(p):
        return {"schema": "compiler/library@1", "games": {}}
    with open(p, encoding="utf-8") as fh:
        data = json.load(fh)
    data.setdefault("games", {})
    return data


def save(data: Dict) -> str:
    p = path()
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, sort_keys=True)
    os.replace(tmp, p)  # atomic: a crash never leaves half a library
    log.get().record("library.save", path=p, games=len(data.get("games", {})))
    return p


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "game"


def get(game_id: str) -> Optional[Dict]:
    return load()["games"].get(game_id)


def put(game_id: str, entry: Dict) -> Dict:
    data = load()
    old = data["games"].get(game_id, {})
    merged = dict(old)
    for k, v in entry.items():
        if isinstance(v, dict) and isinstance(merged.get(k), dict):
            merged[k] = {**merged[k], **{kk: vv for kk, vv in v.items() if vv is not None}}
        elif v is not None:
            merged[k] = v
    merged["updated"] = _dt.datetime.now().astimezone().isoformat(timespec="seconds")
    data["games"][game_id] = merged
    save(data)
    return merged


def remove(game_id: str) -> bool:
    data = load()
    if game_id in data["games"]:
        del data["games"][game_id]
        save(data)
        return True
    return False


def entries() -> List[Dict]:
    return [dict(v, id=k) for k, v in sorted(load()["games"].items())]


def for_manifest(manifest_id: str) -> Optional[Dict]:
    """The library entry that plays a manifest's game: same id, or one that names the manifest."""
    games = load()["games"]
    if manifest_id in games:
        return games[manifest_id]
    for e in games.values():
        if e.get("manifest") == manifest_id:
            return e
    return None


def resolve_launch(path_launch: Dict, entry: Optional[Dict]) -> Dict:
    """The manifest path's launch settings with the library's own values on top."""
    out = {k: v for k, v in (path_launch or {}).items() if k != "sources"}
    if entry and entry.get("launch"):
        lib = entry["launch"]
        if lib.get("app_id") or lib.get("exe"):
            out.pop("app_id", None)
            out.pop("custom_game_exe", None)
            out.pop("exe", None)
        out.update({k: v for k, v in lib.items() if v is not None})
    return out


def parse_shortcuts(dump: str) -> List[Dict]:
    """GameNative home-screen shortcuts from 'dumpsys shortcut': each one carries a game's id and
    store, which is how a store game's GameNative id can be read without root."""
    out, seen = [], set()
    for block in re.split(r"\n\s*ShortcutInfo \{|\n\s*ShortcutInfo\{", dump):
        if "app.gamenative" not in block:
            continue
        app = re.search(r"app_id=(\d+)", block)
        src = re.search(r"game_source=([A-Z_]+)", block)
        if not app:
            continue
        label = re.search(r"short[Ll]abel=([^,\n}]+)", block)
        key = (app.group(1), src.group(1) if src else None)
        if key in seen:
            continue
        seen.add(key)
        out.append({"app_id": int(app.group(1)), "game_source": src.group(1) if src else None,
                    "label": label.group(1).strip() if label else None})
    return out

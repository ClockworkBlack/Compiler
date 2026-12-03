"""NFL Street Reborn on Dolphin for Android: checks your patched image and prepares its settings.

Reborn's launcher and Dolphin fork are Windows/Mac/Linux only, and online play runs through
them (report 03, B6). Offline, the patched US NFL Street 2 image (game ID GN7E69) and Reborn's
texture pack run in stock Dolphin for Android 2609b or newer. Nothing here patches, downloads or
shares game files: you make the image with Reborn's own launcher on a PC from your own disc.
"""

from __future__ import annotations

import hashlib
import os
import shutil
from typing import Dict, Optional

from . import classify, log
from .adb import Adb, AdbError, quote

GAME_ID = "GN7E69"
DOLPHIN_PKG = "org.dolphinemu.dolphinemu"
DOLPHIN_USER = f"/sdcard/Android/data/{DOLPHIN_PKG}/files"


def check_image(path: str) -> Dict:
    s = log.get()
    with s.action("nfl.check", path=path) as res:
        with open(path, "rb") as fh:
            info = classify.parse_console(lambda o, n: (fh.seek(o), fh.read(n))[1]) or {"kind": "unknown"}
        info["path"] = path
        info["size"] = os.path.getsize(path)
        if info.get("kind") != "gc-disc":
            info["ok"] = False
            info["problem"] = ("not a plain GameCube image (ISO/GCM): convert RVZ/GCZ to ISO in Dolphin first"
                               if info.get("kind") == "disc-compressed" else "not a GameCube disc image")
            res.update(status="error", problem=info["problem"])
            return info
        info["ok"] = info.get("game_id") == GAME_ID
        if not info["ok"]:
            info["problem"] = f"game ID is {info.get('game_id')}, expected {GAME_ID} (US NFL Street 2)"
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(8 * 1024 * 1024), b""):
                h.update(chunk)
        info["sha256"] = h.hexdigest()
        res.update(game_id=info.get("game_id"), ok=info["ok"], sha256=info["sha256"])
        return info


def ini_text(scale: int = 2, hires: bool = True, cache_hires: bool = True) -> str:
    """Dolphin game settings for GN7E69. Section and key names follow Dolphin's game INI layout:
    [Core] for the main settings and [Video_Settings] for the graphics 'Settings' section."""
    return "\n".join([
        f"# {GAME_ID} - NFL Street 2 / NFL Street Reborn (offline). Written by the Fold7 Runtime Kit.",
        "# Settings from report 03 (B11): Vulkan, system driver first, 2x (3x as a stretch),",
        "# asynchronous ubershaders, texture replacement and prefetch on.",
        "[Core]",
        "GFXBackend = Vulkan",
        "[Video_Settings]",
        f"InternalResolution = {scale}",
        f"HiresTextures = {'True' if hires else 'False'}",
        f"CacheHiresTextures = {'True' if cache_hires else 'False'}",
        "ShaderCompilationMode = 2",
        "WaitForShadersBeforeStarting = True",
        "",
    ])


def prepare(image: Optional[str], textures: Optional[str], out_dir: str, scale: int = 2) -> Dict:
    """Builds a folder laid out like Dolphin's user folder: GameSettings/GN7E69.ini and
    Load/Textures/GN7E69/ (copied from your Reborn texture folder, if given)."""
    s = log.get()
    res: Dict = {"out": out_dir}
    if image:
        res["image"] = check_image(image)
        if not res["image"].get("ok"):
            s.warn(f"image check: {res['image'].get('problem')}")
    gs = os.path.join(out_dir, "GameSettings")
    os.makedirs(gs, exist_ok=True)
    ini = os.path.join(gs, f"{GAME_ID}.ini")
    with open(ini, "w", encoding="utf-8") as fh:
        fh.write(ini_text(scale))
    s.artifact("Dolphin game settings", ini)
    res["ini"] = ini
    if textures:
        src = textures
        if os.path.basename(os.path.normpath(src)) != GAME_ID and os.path.isdir(os.path.join(src, GAME_ID)):
            src = os.path.join(src, GAME_ID)
        files = sum(len(f) for _, _, f in os.walk(src))
        if not files:
            s.warn(f"texture folder {src} is empty")
        dst = os.path.join(out_dir, "Load", "Textures", GAME_ID)
        with s.action("nfl.copy_textures", src=src, files=files):
            if os.path.isdir(dst):
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
        res["textures"] = {"path": dst, "files": files}
    readme = os.path.join(out_dir, "README-NFL.md")
    with open(readme, "w", encoding="utf-8") as fh:
        fh.write(steps_text(res))
    s.artifact("NFL steps", readme)
    res["readme"] = readme
    return res


def steps_text(res: Dict) -> str:
    img = res.get("image") or {}
    return "\n".join([
        "# NFL Street Reborn on the Fold 7 (offline)",
        "",
        f"Image: {img.get('path', '(not checked)')} - game ID {img.get('game_id', '?')}, SHA-256 {img.get('sha256', '?')}",
        "",
        "1. Copy the patched image to the phone (any folder Dolphin can open), and add that folder in Dolphin.",
        "2. Put this folder's GameSettings and Load/Textures/GN7E69 into Dolphin's user folder,",
        f"   {DOLPHIN_USER}/ . Either run 'f7 nfl push' (adb; may be refused on Android 17),",
        "   or open the Files app and look for Dolphin in its side menu (recent Dolphin builds show their",
        "   user folder there), and copy the two folders in. Dolphin's own Import User Data may replace",
        "   the existing user folder rather than merge into it (not verified): back up first.",
        "3. In Dolphin: Graphics Settings › Advanced: check Load Custom Textures and Prefetch Custom Textures",
        "   are on for this game (the INI sets them; long-press the game › Edit Game Settings shows it).",
        "4. Driver: the system driver first; a current Turnip (a Banners-AIO of 24 Nov 2026 or later, or StevenMXZ's R3;",
        "   not Banners' zip named 'A8xx') through Settings › Graphics Settings › GPU Driver (with no game running)",
        "   only if you see glitches, or as Turnip's arm of the manifest's 'driver' A/B, run last.",
        "5. Measure: 'f7 bench --package org.dolphinemu.dolphinemu --target 60 --minutes 30' from a cool start,",
        "   unplugged, phone open: the manifest's target is 60 fps for 30 minutes.",
        "",
        "Online ranked play needs Reborn's PC launcher: stream it from the PC with Moonlight.",
        "",
    ])


def push(adb: Adb, out_dir: str) -> Dict:
    s = log.get()
    adb.ensure_device()
    results = {}
    for rel in ("GameSettings", os.path.join("Load", "Textures")):
        src = os.path.join(out_dir, rel)
        if not os.path.isdir(src):
            continue
        dest = f"{DOLPHIN_USER}/{rel.replace(os.sep, '/')}"
        try:
            adb.shell(f"mkdir -p {quote(dest)}", check=True, label="nfl.mkdir")
            adb.push(src + os.sep + ".", dest)
            listing = adb.shell(f"ls {quote(dest)}", label="nfl.verify")
            results[rel] = {"ok": True, "dest": dest, "listing": listing.split()[:20]}
        except AdbError as e:
            results[rel] = {"ok": False, "dest": dest, "error": str(e)}
            s.warn(f"adb could not write {dest}: {e}. Use the Files app route in README-NFL.md instead.")
    return results

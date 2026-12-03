"""Game manifests (compiler/manifest@2, stored as JSON, which is also valid YAML), and the
launch commands built from them.

GameNative launches go through its exported intent (app.gamenative.LAUNCH_GAME) with a
container_config extra. GameNative applies that override in memory for one launch and leaves the
saved container unchanged (IntentLaunchManager.kt, master c1dc119), which makes A/B runs
repeatable without touching the user's settings.
"""

from __future__ import annotations

import glob
import json
import os
from typing import Dict, List, Optional, Tuple

from .adb import join

KIT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST_DIR = os.path.join(KIT_DIR, "manifests")
SCHEMA = "compiler/manifest@2"
STATUSES = ("ready", "experimental", "manual", "not-recommended", "unavailable", "primary", "fallback")

# GameNative master c1dc119, com/winlator/container/Container.java DEFAULT_ENV_VARS: the stored default.
# At launch GameNative appends nolrz to TU_DEBUG for driver names with "gen8" (effective noconform,nolrz,
# as the DirectX 12 probe shows) and, under Gamescope (the default renderer since v1.4.0), removes
# MESA_VK_WSI_PRESENT_MODE and WRAPPER_MAX_IMAGE_COUNT. noconform is not an upstream Mesa name
# (research/adreno-830, section 10.2).
GAMENATIVE_DEFAULT_ENV = ("WRAPPER_MAX_IMAGE_COUNT=0 ZINK_DESCRIPTORS=lazy ZINK_DEBUG=compact "
                          "MESA_SHADER_CACHE_DISABLE=false MESA_SHADER_CACHE_MAX_SIZE=512MB mesa_glthread=true "
                          "WINEESYNC=1 MESA_VK_WSI_PRESENT_MODE=mailbox TU_DEBUG=noconform VKD3D_SHADER_MODEL=6_0 "
                          "PULSE_LATENCY_MSEC=144")
# Keys GameNative's launch intent reads from container_config (IntentLaunchManager.parseContainerConfig).
GAMENATIVE_KEYS = {
    "name", "screenSize", "envVars", "graphicsDriver", "graphicsDriverVersion", "dxwrapper", "dxwrapperConfig",
    "audioDriver", "wincomponents", "drives", "execArgs", "executablePath", "installPath", "showFPS",
    "launchRealSteam", "launchBionicSteam", "cpuList", "cpuListWoW64", "wow64Mode", "startupSelection",
    "box86Version", "box64Version", "box86Preset", "box64Preset", "desktopTheme", "csmt", "videoPciDeviceID",
    "offScreenRenderingMode", "strictShaderMath", "videoMemorySize", "mouseWarpOverride", "sdlControllerAPI",
    "enableXInput", "enableDInput", "dinputMapperType", "disableMouseInput", "suspendPolicy", "shaderBackend", "useGLSL",
}
GAME_SOURCES = {"STEAM", "EPIC", "GOG", "AMAZON", "EA", "UBISOFT", "CUSTOM_GAME"}


class ManifestError(ValueError):
    pass


def all_ids() -> List[str]:
    ids = [os.path.splitext(os.path.basename(p))[0] for p in sorted(glob.glob(os.path.join(MANIFEST_DIR, "*.json")))]
    ids += ["template:" + os.path.splitext(os.path.basename(p))[0]
            for p in sorted(glob.glob(os.path.join(MANIFEST_DIR, "templates", "*.json")))]
    return ids


def load(ref: str) -> Dict:
    if os.path.isfile(ref):
        path = ref
    elif ref.startswith("template:"):
        path = os.path.join(MANIFEST_DIR, "templates", ref.split(":", 1)[1] + ".json")
    else:
        path = os.path.join(MANIFEST_DIR, ref + ".json")
    if not os.path.isfile(path):
        raise ManifestError(f"no manifest '{ref}' (known: {', '.join(all_ids())})")
    with open(path, encoding="utf-8") as fh:
        try:
            m = json.load(fh)
        except ValueError as e:
            raise ManifestError(f"{path}: not valid JSON: {e}") from e
    m["_path"] = path
    return m


def validate(m: Dict) -> List[str]:
    """Problems that would break a launch or a bench; an empty list means the manifest is usable."""
    probs = []
    if m.get("schema") != SCHEMA:
        probs.append(f"schema must be {SCHEMA}")
    for key in ("id", "title", "paths"):
        if not m.get(key):
            probs.append(f"missing '{key}'")
    for i, p in enumerate(m.get("paths", [])):
        where = f"paths[{i}]"
        if not isinstance(p.get("rank"), int):
            probs.append(f"{where}: rank must be a number")
        for key in ("kind", "backend", "status"):
            if not p.get(key):
                probs.append(f"{where}: missing '{key}'")
        if p.get("status") and p["status"] not in STATUSES:
            probs.append(f"{where}: unknown status {p['status']!r}")
        bad = set(p.get("container", {})) - GAMENATIVE_KEYS
        if bad:
            probs.append(f"{where}: container keys GameNative does not read: {sorted(bad)}")
        if "dxwrapperConfig" in p.get("container", {}):
            probs.append(f"{where}: dxwrapperConfig replaces the container's whole DX wrapper config with a version "
                         "only, dropping async, asyncCache and the frame-rate setting; set the DXVK version in the app")
        fp = p.get("frame_pacing", {})
        hz, cap = fp.get("refresh_hz"), fp.get("user_cap")
        if hz and cap and hz % cap:
            probs.append(f"{where}: cap {cap} does not divide {hz} Hz (uneven pacing)")
        launch = p.get("launch", {})
        if launch.get("game_source") and launch["game_source"] not in GAME_SOURCES:
            probs.append(f"{where}: unknown game_source {launch['game_source']!r}")
    seen = set()
    for t in m.get("ab_tests", []):
        if t.get("id") in seen:
            probs.append(f"ab_tests: duplicate id {t.get('id')}")
        seen.add(t.get("id"))
        for arm in ("a", "b"):
            if not t.get(arm, {}).get("label"):
                probs.append(f"ab_tests[{t.get('id')}]: arm {arm} needs a label")
            bad = set(t.get(arm, {}).get("container", {})) - GAMENATIVE_KEYS
            if bad:
                probs.append(f"ab_tests[{t.get('id')}].{arm}: unknown container keys {sorted(bad)}")
    return probs


def pick_path(m: Dict, rank: Optional[int] = None, kind: Optional[str] = None) -> Dict:
    paths = m.get("paths", [])
    for p in paths:
        if (rank is None or p.get("rank") == rank) and (kind is None or p.get("kind") == kind):
            return p
    raise ManifestError(f"{m.get('id')}: no path with rank={rank} kind={kind}")


def find_test(m: Dict, test_id: str) -> Dict:
    for t in m.get("ab_tests", []):
        if t.get("id") == test_id:
            return t
    raise ManifestError(f"{m.get('id')}: no A/B test '{test_id}' (has: {[t.get('id') for t in m.get('ab_tests', [])]})")


def merge_env(base: str, changes: Dict[str, Optional[str]]) -> str:
    """GameNative's env string is space-separated KEY=VALUE pairs; a None value removes the key."""
    pairs: List[Tuple[str, str]] = []
    for tok in base.split():
        k, _, v = tok.partition("=")
        pairs.append((k, v))
    keys = [k for k, _ in pairs]
    for k, v in changes.items():
        if k in keys:
            idx = keys.index(k)
            if v is None:
                pairs.pop(idx)
                keys.pop(idx)
            else:
                pairs[idx] = (k, str(v))
        elif v is not None:
            pairs.append((k, str(v)))
            keys.append(k)
    return " ".join(f"{k}={v}" for k, v in pairs)


def gamenative_override(path: Dict, arm: Optional[Dict] = None) -> Dict:
    """The container_config for one launch: the path's container settings and env, then the A/B arm's."""
    cfg = dict(path.get("container", {}))
    env: Dict[str, Optional[str]] = dict(path.get("env", {}))
    if arm:
        cfg.update(arm.get("container", {}))
        env.update(arm.get("env", {}))
    if env:
        cfg["envVars"] = merge_env(GAMENATIVE_DEFAULT_ENV, env)
    return cfg


def launch_args(m: Dict, path: Dict, arm: Optional[Dict] = None, gn_package: str = "app.gamenative") -> Tuple[List[str], str]:
    """Returns (shell arguments for 'adb shell', a one-line description)."""
    launch = path.get("launch", {})
    backend = path.get("backend")
    if backend == "gamenative":
        args = ["am", "start", "-a", f"{gn_package}.LAUNCH_GAME", "-p", gn_package]
        exe = launch.get("exe") or launch.get("custom_game_exe")
        if launch.get("app_id"):
            args += ["--ei", "app_id", str(launch["app_id"]), "--es", "game_source", launch.get("game_source", "STEAM")]
            what = f"{launch.get('game_source', 'STEAM')} app {launch['app_id']}"
        elif exe and not exe.startswith("<"):
            args += ["--es", "exe", exe]
            what = f"custom game {exe}"
        else:
            raise ManifestError(f"{m.get('id')}: no launch id yet. Import the game ('f7 import'), read store ids from "
                                "GameNative shortcuts ('f7 library shortcuts --save'), or set one: "
                                f"'f7 library set {m.get('id')} --game-source STEAM --app-id <id>'")
        cfg = gamenative_override(path, arm)
        if cfg:
            args += ["--es", "container_config", json.dumps(cfg, separators=(",", ":"))]
        if launch.get("exec_args"):
            args += ["--es", "exec_args", launch["exec_args"]]
        return args, f"GameNative: {what}" + (f" with overrides {sorted(cfg)}" if cfg else "")
    if backend == "dolphin":
        f = launch.get("file")
        if not f or f.startswith("<"):
            raise ManifestError(f"{m.get('id')}: set launch.file (the game's path or content:// URI as Dolphin sees it)")
        return (["am", "start", "-n", "org.dolphinemu.dolphinemu/.ui.main.MainActivity", "-a", "android.intent.action.MAIN",
                 "--es", "AutoStartFile", f], f"Dolphin: {f} (AutoStartFile, unverified on this phone)")
    pkg = launch.get("package")
    if pkg and not pkg.startswith("<"):
        return (["monkey", "-p", pkg, "-c", "android.intent.category.LAUNCHER", "1"], f"app {pkg} (main screen)")
    if pkg:
        raise ManifestError(f"{m.get('id')}: launch.package is still a placeholder ({pkg}); put the installed "
                            "app's package name there ('f7 doctor' lists them), or start the game by hand")
    raise ManifestError(f"{m.get('id')}: backend {backend!r} has no scripted launch; start the game by hand")


def shell_line(args: List[str]) -> str:
    return join(args)


def bench_package(m: Dict, path: Dict) -> str:
    launch = path.get("launch", {})
    if path.get("backend") == "gamenative":
        return "app.gamenative"
    if path.get("backend") == "dolphin":
        return "org.dolphinemu.dolphinemu"
    pkg = launch.get("package") or path.get("app", {}).get("package")
    if not pkg or pkg.startswith("<"):
        raise ManifestError(f"{m.get('id')}: set the app's package name (launch.package) for the bench")
    return pkg

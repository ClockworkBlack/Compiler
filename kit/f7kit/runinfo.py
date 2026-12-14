"""How each Windows program in a container runs, read from the F7 Wine build's events.

F7 Wine from patch 0025 on (build 7029) writes, for every process: process.start with pe_arch and
the size of the image's volatile metadata, beside the five FEX_* variables and fex_app_file that
patch 0015 put there; and, for programs outside C:\\windows, process.env with the graphics, pacing
and sync variables that reached it. That log does not hold Config.json: the F7 app's
fs-snapshot.json does. The one-off build 7015 (14 Dec, off the fork's stack) wrote fex.config and
fex.app events instead, with the files' text; both forms are read.

This module turns those into what the program will actually get. FEX reads its settings in
layers, later ones winning (FEX, Source/Common/Config.cpp, read at 5c82a4d, 13 Dec 2026):
its own defaults, Config.json, the per-program file, then FEX_* variables. Nothing is measured
here: it says what was set, which is the first thing to know before judging a run.
"""

from __future__ import annotations

import fnmatch
import json
import re
from typing import Dict, Iterable, List, Optional, Tuple

# FEX's defaults for the options a container's preset touches (FEXCore's Config.json.in at
# 5c82a4d). GameNative ships its own FEX builds, so a default may differ there: a value marked
# "FEX's default" below is read from upstream, not from the phone.
FEX_DEFAULTS = {
    "TSOEnabled": "1",
    "VectorTSOEnabled": "0",
    "MemcpySetTSOEnabled": "0",
    "HalfBarrierTSOEnabled": "1",
    "Multiblock": "1",
    "SMCChecks": "mtrack",
    "X87ReducedPrecision": "0",
    "VolatileMetadata": "1",
    "EnableCodeCachingWIP": "0",
}
_BY_ENV_NAME = {"FEX_" + name.upper(): name for name in FEX_DEFAULTS}
_SMC = {"0": "none", "1": "mtrack", "2": "full"}

ARCH_TEXT = {
    "x86_64": "x64 code, all of it translated by FEX",
    "x86": "32-bit x86 code, translated by FEX's WOW64 side",
    "arm64ec": "ARM64EC code: it runs as ARM64 code, and FEX translates only x64 code it loads",
    "arm64": "ARM64 code: FEX is not used",
    "arm64x": "ARM64X code: it runs as ARM64 code",
}
EMULATED = ("x86_64", "x86")

# process.start's own FEX fields (F7 Wine patch 0015), as the variables they were read from
_START_FIELDS = (
    ("fex_tso", "FEX_TSOENABLED"), ("fex_vtso", "FEX_VECTORTSOENABLED"), ("fex_multiblock", "FEX_MULTIBLOCK"),
    ("fex_smc", "FEX_SMCCHECKS"), ("fex_x87", "FEX_X87REDUCEDPRECISION"),
)
NOT_IN_LOG = "not set by a variable: Config.json or FEX's default (the session's fs-snapshot.json shows which)"

SYNC_LINES = (
    ("ntsync: up and running", "kernel ntsync (/dev/ntsync)"),
    ("using userspace ntsync", "userspace ntsync"),
    ("using server-side synchronization", "the wineserver (no ntsync)"),
)


def _on(value: str) -> bool:
    return str(value).strip().lower() in ("1", "true", "yes", "on")


def parse_config_text(text: str, program: str = "") -> Tuple[Dict[str, str], bool]:
    """The options of a Config.json or per-program file as the event carried it, and whether the
    text was whole. A first matching AppOverrides block is applied over the Config block, as FEX
    does. A text cut short by the event's size limit is read pair by pair."""
    text = (text or "").strip()
    if not text:
        return {}, True
    try:
        doc = json.loads(text)
    except ValueError:
        head = text.split('"AppOverrides"')[0]
        return {k: v for k, v in re.findall(r'"(\w+)"\s*:\s*"([^"]*)"', head)}, False
    if not isinstance(doc, dict):
        return {}, True
    out: Dict[str, str] = {}
    config = doc.get("Config")
    if isinstance(config, dict):
        out.update({str(k): str(v) for k, v in config.items()})
    overrides = doc.get("AppOverrides")
    if program and isinstance(overrides, dict):
        for pattern, block in overrides.items():
            if isinstance(block, dict) and fnmatch.fnmatchcase(program, pattern):
                out.update({str(k): str(v) for k, v in block.items()})
                break
    return out, True


def parse_env_text(text: str) -> Dict[str, str]:
    """The FEX_* variables of a fex.config event ("NAME=value;NAME=value") by option name; a
    variable this module does not know keeps its own name."""
    out: Dict[str, str] = {}
    for part in (text or "").split(";"):
        name, sep, value = part.partition("=")
        if not sep or not name.startswith("FEX_"):
            continue
        out[_BY_ENV_NAME.get(name.upper(), name)] = value
    return out


def effective_fex(program: str, main_cfg: str = "", app_cfg: str = "", env: str = "") -> Dict[str, Dict[str, str]]:
    """Each known option's value and the layer it comes from: "FEX's default", "Config.json",
    "<program>.json" or "a FEX_ variable"."""
    out = {name: {"value": value, "from": "FEX's default"} for name, value in FEX_DEFAULTS.items()}
    layers = (
        (parse_config_text(main_cfg, program)[0], "Config.json"),
        (parse_config_text(app_cfg, program)[0], f"{program}.json"),
        (parse_env_text(env), "a FEX_ variable"),
    )
    for options, source in layers:
        for name, value in options.items():
            if name in out:
                out[name] = {"value": value, "from": source}
    return out


def programs(events: Iterable[Dict]) -> List[Dict]:
    """One entry per process that wrote a process.start with pe_arch (F7 Wine 7029 or newer, or 7015)."""
    by_pid: Dict[Tuple, Dict] = {}
    order: List[Tuple] = []
    for e in events:
        key = (e.get("pid"), e.get("exe"))
        ev = e.get("ev")
        if ev == "process.start" and e.get("pe_arch"):
            by_pid[key] = {"exe": e.get("exe") or "", "pid": e.get("pid"), "image": e.get("image") or "",
                           "arch": e.get("pe_arch"), "machine": e.get("machine"),
                           "vmd_instructions": int(e.get("vmd_access") or 0),
                           "vmd_ranges": int(e.get("vmd_ranges") or 0),
                           "fex": None, "fex_dir": "", "has_main": None, "app_file": "", "vars": None,
                           "main_cfg": "", "app_cfg": "", "fex_env": "", "from_start": False}
            if any(field in e for field, _var in _START_FIELDS):
                p = by_pid[key]
                p["from_start"] = True
                p["fex_env"] = ";".join(f"{var}={e[field]}" for field, var in _START_FIELDS
                                        if e.get(field) not in (None, "", "unset"))
                if e.get("fex_app_file") == "found":
                    p["app_file"] = f"AppConfig/{p['exe']}.json"
            order.append(key)
        elif key in by_pid and ev == "fex.config":
            p = by_pid[key]
            p.update(fex_dir=e.get("dir") or "", has_main=bool(e.get("main")), main_cfg=e.get("main_cfg") or "",
                     fex_env=e.get("env") or "")
        elif key in by_pid and ev == "fex.app":
            by_pid[key].update(app_file=e.get("app_file") or "", app_cfg=e.get("app_cfg") or "")
        elif key in by_pid and ev == "process.env":
            v = e.get("vars")
            by_pid[key]["vars"] = {str(k): str(val) for k, val in v.items()} if isinstance(v, dict) else {}
    out = []
    for key in order:
        p = by_pid[key]
        if p["has_main"] is not None:
            p["fex"] = effective_fex(p["exe"], p["main_cfg"], p["app_cfg"], p["fex_env"])
        elif p["from_start"]:
            p["fex"] = effective_fex(p["exe"], env=p["fex_env"])
            for option in p["fex"].values():
                if option["from"] == "FEX's default":
                    option["from"] = NOT_IN_LOG
        out.append(p)
    return out


def _dxvk_option(config: str, name: str) -> Optional[str]:
    for part in (config or "").strip('"').replace("\n", ";").split(";"):
        key, sep, value = part.partition("=")
        if sep and key.strip() == name:
            return value.strip()
    return None


def notes(p: Dict) -> List[Tuple[str, str]]:
    """What stands out about one program's set-up, as (level, text): warn for a setting with a known
    cost or risk, info for the rest. Device figures name their device (the chain's rule)."""
    out: List[Tuple[str, str]] = []
    arch = p.get("arch") or "unknown"
    emulated = arch in EMULATED
    fex = p.get("fex") or {}

    def opt(name: str) -> str:
        return (fex.get(name) or {}).get("value", "")

    def src(name: str) -> str:
        return (fex.get(name) or {}).get("from", "")

    if emulated and fex:
        tso = _on(opt("TSOEnabled"))
        if p.get("vmd_instructions") or p.get("vmd_ranges"):
            if _on(opt("VolatileMetadata")):
                out.append(("info", f"the image has volatile metadata ({p['vmd_instructions']} instructions, "
                                    f"{p['vmd_ranges']} ranges): with TSO on, FEX keeps exact memory ordering "
                                    "only where the program marks it, so TSO off would gain little"))
            else:
                out.append(("warn", "the image has volatile metadata but VolatileMetadata is off "
                                    f"({src('VolatileMetadata')}), so FEX orders every access"))
        else:
            out.append(("info", "the image has no volatile metadata, so the TSO settings apply to all of its code"))
        if tso:
            out.append(("info", f"TSO on ({src('TSOEnabled')}), half barrier {opt('HalfBarrierTSOEnabled')}, "
                                f"vector {opt('VectorTSOEnabled')}, memcpy {opt('MemcpySetTSOEnabled')}"))
        else:
            out.append(("warn", f"TSO off ({src('TSOEnabled')}): FEX calls this 'highly likely to break any "
                                "multithreaded application'; GTA V crashed after about 90 s with it on a Xiaomi "
                                "17T Pro (chain D7.7). The half-barrier, vector and memcpy settings do nothing "
                                "while it is off"))
        if not _on(opt("Multiblock")):
            out.append(("warn", f"Multiblock off ({src('Multiblock')}): 31 % slower in GTA V's benchmark on a "
                                "Xiaomi 17T Pro (chain D7.7)"))
        smc = _SMC.get(opt("SMCChecks"), opt("SMCChecks")).lower()
        if smc == "none":
            out.append(("warn", f"SMCChecks none ({src('SMCChecks')}): FEX will not notice code the program "
                                "rewrites, which protected games do"))
        elif smc == "full":
            out.append(("info", f"SMCChecks full ({src('SMCChecks')}): every block is checked before it runs (slow)"))
        if _on(opt("EnableCodeCachingWIP")):
            out.append(("info", f"FEX code-map capture is on ({src('EnableCodeCachingWIP')})"))
        if p.get("app_file"):
            shadowed = sorted(n for n in parse_env_text(p.get("fex_env", ""))
                              if n in parse_config_text(p.get("app_cfg", ""), p["exe"])[0])
            if shadowed:
                out.append(("warn", f"{p['app_file']} sets {', '.join(shadowed)}, but FEX_ variables set them "
                                    "too and win"))
            else:
                out.append(("info", f"FEX reads {p['app_file']} for this program"))
        if p.get("has_main") is False:
            out.append(("info", f"no Config.json in {p.get('fex_dir') or 'the FEX folder'}: settings come from "
                                "FEX's defaults and variables only"))

    v = p.get("vars")
    if v is not None:
        tu = v.get("TU_DEBUG", "")
        if "nolrz" in tu.split(","):
            out.append(("info", f"TU_DEBUG={tu}: LRZ is off on Turnip (GameNative adds nolrz to drivers named "
                                "'gen8'; chain L17.2)"))
        elif tu:
            out.append(("info", f"TU_DEBUG={tu}: LRZ is on, on Turnip"))
        mode = v.get("MESA_VK_WSI_PRESENT_MODE")
        out.append(("info", f"present mode variable: {mode}" if mode else
                    "no present-mode variable reached it (under Gamescope the game's own request decides; chain L17.4)"))
        if v.get("VKD3D_SWAPCHAIN_PRESENT_MODE"):
            out.append(("info", f"VKD3D_SWAPCHAIN_PRESENT_MODE={v['VKD3D_SWAPCHAIN_PRESENT_MODE']} "
                                "(VKD3D-Proton 3.1 or newer obeys it)"))
        for name in ("DXVK_FRAME_RATE", "VKD3D_FRAME_RATE"):
            if v.get(name):
                out.append(("info", f"{name}={v[name]} reached the program: official GameNative removes it "
                                    "before launch (chain D17.8), so this app or container differs"))
        if _on(v.get("PROTON_NO_NTSYNC", "")):
            out.append(("warn", "PROTON_NO_NTSYNC=1: ntsync is off; 62 % slower in GTA V's benchmark on a "
                                "Xiaomi 17T Pro (chain D7.7)"))
        if _on(v.get("WINEFSYNC", "")):
            out.append(("info", "WINEFSYNC=1 does nothing here: GameNative's Android build of Proton 11.0-2 "
                                "compiles fsync's support check out"))
        if v.get("WRAPPER_VMEM_MAX_SIZE"):
            out.append(("info", f"Max Device Memory {v['WRAPPER_VMEM_MAX_SIZE']} MB: the driver's heap is "
                                "reported at that size to DXVK and VKD3D-Proton alike"))
        cap = _dxvk_option(v.get("DXVK_CONFIG", ""), "dxgi.maxDeviceMemory")
        if cap:
            out.append(("info", f"dxgi.maxDeviceMemory={cap}: DXGI's adapter description says {cap} MB; the "
                                "budget a game asks for later still follows free memory"))
        if "no_upload_hvv" in v.get("VKD3D_CONFIG", ""):
            out.append(("info", "VKD3D_CONFIG has no_upload_hvv: on a driver with one memory heap it picks the "
                                "same memory as before"))
    return out


def sync_mode(texts: Iterable[str]) -> Optional[str]:
    """How Wine synchronises threads, from the wineserver's own start-up line in logcat."""
    found = None
    for text in texts:
        for marker, name in SYNC_LINES:
            if marker in text:
                found = name
    return found


def describe(p: Dict) -> Dict:
    """One program as a finding: its level, a title and one line of detail."""
    arch = p.get("arch") or "unknown"
    lines = notes(p)
    level = "warn" if any(lv == "warn" for lv, _ in lines) else "info"
    title = f"How {p['exe']}[{p['pid']}] runs: {ARCH_TEXT.get(arch, arch)}"
    return {"level": level, "title": title, "detail": "; ".join(text for _lv, text in lines)}


def findings(events: Iterable[Dict], texts: Iterable[str] = (), limit: int = 6) -> List[Dict]:
    """Findings for the programs worth reading: those outside C:\\windows (they have process.env),
    else, when there are none, nothing but a count."""
    events = list(events)
    progs = programs(events)
    out: List[Dict] = []
    if not progs:
        return out
    games = [p for p in progs if p["vars"] is not None]
    seen = set()
    for p in games:
        # a program started several times with one set-up is told once
        key = (p["exe"], p["arch"], json.dumps(p["fex"], sort_keys=True), json.dumps(p["vars"], sort_keys=True))
        if key in seen:
            continue
        seen.add(key)
        out.append(describe(p))
        if len(out) >= limit:
            break
    counts: Dict[str, int] = {}
    for p in progs:
        counts[p["arch"]] = counts.get(p["arch"], 0) + 1
    out.append({"level": "info", "title": "Programs by code type: "
                + ", ".join(f"{n} {arch}" for arch, n in sorted(counts.items())), "detail": ""})
    mode = sync_mode(texts)
    if mode:
        out.append({"level": "info", "title": f"Wine synchronises through {mode}",
                    "detail": "From the wineserver's start-up line. WINEESYNC and WINEFSYNC change nothing in "
                              "GameNative's Proton 11.0-2: it has no esync, and fsync is compiled out on Android "
                              "(chain D13.56)."})
    return out

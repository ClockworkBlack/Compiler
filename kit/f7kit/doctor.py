"""Day-one device baseline: what the phone is, what it runs, and what will get in the way.

Every read is a plain adb shell command that needs no root. Each raw output is kept in the
session's raw/ folder, and the parsed result goes to doctor.json for 'f7 plan --device'.
"""

from __future__ import annotations

import json
import re
from typing import Dict, List, Optional, Tuple

from . import log, maps, thermal
from .adb import Adb, AdbError, quote

BACKENDS = {
    "app.gamenative": "GameNative (Windows games)",
    "org.dolphinemu.dolphinemu": "Dolphin (GameCube/Wii)",
    "dev.bananative.android": "Banana Native (Switch 2 recompiles), official",
    "dev.nxnative.android.f7": "Banana Native F7 (this repository's build)",
    "com.swap2native": "Swap2-Native (Switch 2 runner)",
    "com.limelight": "Moonlight (streaming)",
    "com.termux": "Termux",
    "com.termux.x11": "Termux:X11",
}
BACKEND_KEYWORDS = re.compile(r"banana|anka|nxnative|oot|shipwright|zelda64|recomp|winlator|gamehub", re.I)

PROBES: List[Tuple[str, str]] = [
    ("props", "getprop | grep -E '\\[(ro.product.model|ro.product.device|ro.build.display.id|ro.build.version.release|"
              "ro.build.version.sdk|ro.build.version.security_patch|ro.bootloader|ro.boot.bootloader|ro.soc.model|"
              "ro.hardware|ro.build.version.oneui|ro.product.first_api_level)\\]'"),
    ("kernel", "uname -r"),
    ("page_size", "getconf PAGE_SIZE"),
    ("max_map_count", "cat /proc/sys/vm/max_map_count 2>&1"),
    # f7-maplimit (kit/tools/maplimit), once 'f7 maps limit --probe' has put it on the phone
    ("map_probe", f"[ -x {maps.PROBE_REMOTE} ] && {maps.PROBE_REMOTE} 2>&1 || echo 'f7-maplimit: not on the phone'"),
    ("meminfo", "head -n 3 /proc/meminfo"),
    ("gles", "dumpsys SurfaceFlinger | grep -i -m 3 GLES"),
    ("cpufreq", "for p in /sys/devices/system/cpu/cpufreq/policy*; do echo \"$p|$(cat $p/related_cpus)|$(cat $p/cpuinfo_max_freq)\"; done"),
    ("cpu_capacity", "for c in /sys/devices/system/cpu/cpu[0-9]*; do echo \"$c|$(cat $c/cpu_capacity 2>&1)\"; done"),
    ("display", "dumpsys display | grep -E -m 40 'mSupportedModes|refreshRate|fps='"),
    ("thermal", "dumpsys thermalservice"),
    ("battery", "dumpsys battery"),
    ("phantom", "echo monitor=$(settings get global settings_enable_monitor_phantom_procs); "
                "echo max=$(device_config get activity_manager max_phantom_processes); "
                "echo flag=$(getprop persist.sys.fflag.override.settings_enable_monitor_phantom_procs)"),
    ("samsung_perf_sdk", "ls -l /system/lib64/libperfsdk.performance.samsung.so 2>&1; "
                         "grep -h perfsdk /system/etc/public.libraries*.txt 2>&1"),
    ("gpu_sysfs", "cat /sys/class/kgsl/kgsl-3d0/gpuclk 2>&1; cat /sys/class/kgsl/kgsl-3d0/max_pwrlevel 2>&1; "
                  "cat /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel 2>&1; "
                  "for f in clock_mhz max_clock_mhz temp gpu_model; do "
                  "echo \"@@$f $(cat /sys/class/kgsl/kgsl-3d0/$f 2>&1)\"; done"),
    ("packages", "pm list packages"),
    ("storage", "df -h /data 2>&1 | tail -n 1"),
    # FPS 07, section 4, reads 5: each back end's game modes (Android's own cap needs the game category)
    ("game_mode", "for p in app.gamenative dev.bananative.android dev.nxnative.android.f7 org.dolphinemu.dolphinemu; "
                  "do echo \"@@$p\"; cmd game list-modes $p 2>&1; done"),
    # FPS 07, section 4, reads 2, 4, 6 and 7: the memory limiter, the game frame-rate override, Samsung's SIOP
    # level and who holds the clocks (a policy clamp shows here; com.sec.android.sdhms on a Tab S8 Ultra [other])
    ("day_one", "echo @@limiter; am memory-limiter status 2>&1 | head -n 20; "
                "echo @@override; getprop ro.surface_flinger.game_default_frame_rate_override; "
                "echo @@siop; getprop sys.siop.level; "
                "echo @@holders; dumpsys vendor.perfservice 2>&1 | grep -i -E 'sdhms|client|pkg|lock' | head -n 40"),
    ("performance_hint", "dumpsys performance_hint 2>&1 | head -n 200"),
]


def parse_performance_hint(text: str) -> Dict:
    """Reads 'dumpsys performance_hint' (ADPF): whether the HAL supports hint sessions, and how many exist.

    The dump's layout varies by Android release, so unknown fields stay None rather than guessed.
    """
    out: Dict = {"hal_support": None, "preferred_rate_ns": None, "sessions": None, "uids": []}
    m = re.search(r"HAL Support:\s*(true|false)", text, re.I)
    if m:
        out["hal_support"] = m.group(1).lower() == "true"
    m = re.search(r"HintSessionPreferredRate:\s*(-?\d+)", text)
    if m:
        out["preferred_rate_ns"] = int(m.group(1))
    pids = re.findall(r"SessionPID:\s*(\d+)", text)
    if pids:
        out["sessions"] = len(pids)
    elif re.search(r"Active Sessions:", text):
        out["sessions"] = len(re.findall(r"^\s*Session:\s*$", text, re.M))
    out["uids"] = sorted({int(u) for u in re.findall(r"(?:SessionUID:|Uid)\s*(\d+)", text)})
    return out


def _props(text: str) -> Dict[str, str]:
    return dict(re.findall(r"\[([^\]]+)\]: \[([^\]]*)\]", text))


def _check(checks: List[Dict], level: str, item: str, msg: str) -> None:
    checks.append({"level": level, "item": item, "msg": msg})


def run(adb: Adb) -> Dict:
    s = log.get()
    serial = adb.ensure_device()
    s.meta["adb"] = adb.version()
    raw: Dict[str, str] = {}
    for name, cmd in PROBES:
        try:
            raw[name] = adb.shell(cmd, timeout=40, label=f"doctor.{name}")
        except AdbError as e:
            raw[name] = f"ERROR: {e}"
            s.warn(f"probe {name} failed: {e}")
        s.raw(f"doctor-{name}", f"$ {cmd}\n{raw[name]}")
    rep: Dict = {"serial_redacted": serial[:2] + "..." if serial else None, "checks": []}
    checks = rep["checks"]
    p = _props(raw["props"])
    rep["model"] = p.get("ro.product.model")
    rep["device"] = p.get("ro.product.device")
    rep["firmware"] = p.get("ro.build.display.id")
    rep["android"] = p.get("ro.build.version.release")
    rep["sdk"] = int(p["ro.build.version.sdk"]) if p.get("ro.build.version.sdk", "").isdigit() else None
    rep["security_patch"] = p.get("ro.build.version.security_patch")
    rep["bootloader"] = p.get("ro.boot.bootloader") or p.get("ro.bootloader")
    rep["soc"] = p.get("ro.soc.model") or p.get("ro.hardware")
    rep["kernel"] = raw["kernel"].strip()
    if rep["model"] and "F966" not in rep["model"]:
        _check(checks, "warn", "model", f"{rep['model']} is not a Galaxy Z Fold 7 (SM-F966x): the kit's defaults assume one")
    else:
        _check(checks, "ok", "model", f"{rep['model']} ({rep['firmware']}, bootloader {rep['bootloader']})")
    if rep["sdk"] and rep["sdk"] >= 37:
        _check(checks, "warn", "android", f"Android {rep['android']} (API {rep['sdk']}): use a GameNative build with "
               "PR #2520 (merged 27 Nov 2026, after v1.4.1) as the safe choice (the crash it fixes was reproduced only "
               "on a later Android 17 base than One UI 9's; FPS research 06), and do not use Vortek")
    else:
        _check(checks, "ok", "android", f"Android {rep['android']} (API {rep['sdk']})")
    ps = raw["page_size"].strip()
    rep["page_size"] = int(ps) if ps.isdigit() else None
    if rep["page_size"] == 16384:
        _check(checks, "warn", "page_size", "16 KB pages: apps whose native libraries are not 16 KB aligned will not load")
    else:
        _check(checks, "ok", "page_size", f"{ps} byte pages")
    sysctl = maps.judge_sysctl(raw["max_map_count"])
    probe = maps.parse_probe(raw.get("map_probe", ""))
    probe = probe if probe["ok"] else None
    rep["max_map_count"] = (probe or {}).get("limit") or sysctl["value"]
    rep["max_map_count_from"] = ("f7-maplimit" if probe and probe.get("limit") else "sysctl" if sysctl["read"]
                                 else "unread")
    rep["map_pad_lines"] = (probe or {}).get("pads")
    _check(checks, "info", "max_map_count", maps.describe_limit(sysctl, probe)
           + ". Banana Native crashes when a game reaches it; watch its 'memory maps:' log lines (f7 maps log)")
    m = re.search(r"MemTotal:\s+(\d+)", raw["meminfo"])
    rep["ram_gb"] = round(int(m.group(1)) / 1024 / 1024, 1) if m else None
    _check(checks, "ok" if (rep["ram_gb"] or 0) >= 14 else "warn", "ram",
           f"{rep['ram_gb']} GB visible to Android" + ("" if (rep["ram_gb"] or 0) >= 14 else
                                                       ": the Switch 2 runner needs its 12 GB memory settings"))
    g = re.search(r"GLES:\s*([^\n]+)", raw["gles"])
    rep["gles"] = g.group(1).strip() if g else None
    v = re.search(r"V@(\d+\.\d+)", rep["gles"] or "")
    rep["qualcomm_driver"] = v.group(1) if v else None
    _check(checks, "info", "gpu_driver", f"system driver: {rep['gles'] or 'unknown'}")
    pol = []
    for ln in raw["cpufreq"].splitlines():
        parts = ln.split("|")
        if len(parts) == 3 and parts[2].strip().isdigit():
            pol.append({"policy": parts[0].rsplit("/", 1)[-1], "cpus": parts[1].split(),
                        "max_mhz": int(parts[2]) // 1000})
    rep["cpu_policies"] = pol
    if pol:
        layout = "; ".join(f"{x['policy']}: cpu{','.join(x['cpus'])} up to {x['max_mhz']} MHz" for x in pol)
        _check(checks, "info", "cpu_layout", layout + " (report 03 inferred policy0 = cpu0-5 at 3.53 GHz, "
               "policy6 = cpu6-7 at 4.47 GHz)")
    rates = sorted({round(float(x)) for x in re.findall(r"(?:fps|refreshRate)=(\d+(?:\.\d+)?)", raw["display"])
                    if float(x) > 1}, reverse=True)
    rep["refresh_rates"] = rates
    _check(checks, "ok" if 120 in rates else "warn", "display",
           f"refresh rates offered: {rates or 'unknown'}" + ("" if 120 in rates else
                                                             ": pick frame caps that divide the real rate"))
    th = thermal.parse_thermalservice(raw["thermal"])
    # each skin sensor with its own SEVERE threshold (the hottest one need not have the lowest threshold)
    sensors = []
    for t in th.get("temps", []):
        if t.get("type") != "skin":
            continue
        tt = th.get("thresholds", {}).get(t["name"]) or {}
        sev = tt.get("severe") if tt.get("type") == "skin" else None
        sensors.append({"name": t["name"], "c": t["value"], "severe_c": sev})
    override = bool(th.get("status_override"))
    rep["thermal"] = {"status": th.get("status"), "skin_c": th.get("skin_max"), "status_override": override,
                      "skin_severe_c": thermal.skin_severe_threshold(th), "skin_sensors": sensors}
    shown = "; ".join(f"{x['name']} {x['c']:.1f} C" + (f" (SEVERE at {x['severe_c']:.1f} C)" if x["severe_c"]
                                                        else " (no SEVERE threshold)") for x in sensors)
    has_threshold = any(x["severe_c"] for x in sensors)
    _check(checks, "warn" if override or not has_threshold else "info", "thermal",
           f"status {thermal.status_name(th.get('status'))}"
           + (" (overridden by a tester: adb shell cmd thermalservice reset)" if override else "")
           + (f", skin {shown}" if sensors else ", no skin sensor reported")
           + ("" if has_threshold else " (no skin SEVERE threshold: the bench headroom column will stay empty)"))
    bat = thermal.parse_battery(raw["battery"])
    rep["battery"] = bat
    ph = dict(re.findall(r"(monitor|max|flag)=(\S*)", raw["phantom"]))
    rep["phantom"] = ph
    # Developer options > 'Disable child process restrictions' writes the persist.sys.fflag.override property
    # (Android 14 and later), not the global setting, which then reads null (chain O17.12)
    if ph.get("monitor") == "false" or ph.get("flag") == "false":
        _check(checks, "ok", "phantom", "phantom-process monitoring is off"
               + (" (Developer options' flag)" if ph.get("flag") == "false" else ""))
    else:
        _check(checks, "warn", "phantom", "Android may kill Wine's child processes (phantom-process limit): turn on "
               "Developer options > 'Disable child process restrictions', or run "
               "'adb shell settings put global settings_enable_monitor_phantom_procs false'")
    perf = raw["samsung_perf_sdk"]
    rep["samsung_perf_sdk"] = "libperfsdk.performance.samsung.so" in perf and "No such file" not in perf
    _check(checks, "info" if rep["samsung_perf_sdk"] else "warn", "samsung_perf_sdk",
           "Samsung Performance SDK library present: GameNative's power control can use it if the app declares it "
           "(kit patch 0002)" if rep["samsung_perf_sdk"] else "Samsung Performance SDK library not found")
    gs = raw["gpu_sysfs"]
    # The three cat answers by file (the @@ lines after them are read below)
    kgsl = thermal.parse_sysfs_values("\n".join(ln for ln in gs.splitlines() if not ln.startswith("@@")),
                                      ("gpuclk", "max_pwrlevel", "thermal_pwrlevel"))
    rep["gpu_sysfs_readable"] = kgsl["gpuclk"] is not None
    # Each answer is kept: the doctor run of 2 Dec 2026 recorded only that gpuclk was refused (chain D11.12)
    rep["gpu_heat_level"], rep["gpu_user_level"] = kgsl["thermal_pwrlevel"], kgsl["max_pwrlevel"]
    # gpuclk is refused on F966U1UES5AYJ3, while clock_mhz, max_clock_mhz, temp and gpu_model read (5 Dec 2026,
    # research/12-fold7-heat-fix/logs/2026-12-05-1458-kgsl-reads.txt).
    mhz = dict(re.findall(r"^@@(\w+) (.*)$", gs, re.M))
    rep["gpu_mhz_files"] = {k: v.strip() for k, v in mhz.items() if re.fullmatch(r"[\w. %-]+", v.strip())
                            and "denied" not in v and "No such" not in v}
    mhz_ok = "clock_mhz" in rep["gpu_mhz_files"]
    if rep["gpu_sysfs_readable"]:
        msg = "GPU clock readable over adb"
    elif mhz_ok:
        msg = ("gpuclk refused, but clock_mhz reads (" + ", ".join(f"{k} {v}" for k, v in rep["gpu_mhz_files"].items())
               + "): bench and heat check read the GPU clock from it")
    else:
        msg = "GPU clock not readable over adb on this firmware: bench's GPU clock column stays empty"
    _check(checks, "ok" if rep["gpu_sysfs_readable"] or mhz_ok else "info", "gpu_sysfs", msg)
    if rep["gpu_heat_level"] is not None:
        _check(checks, "ok", "gpu_levels",
               f"GPU cap levels readable over adb: thermal_pwrlevel {rep['gpu_heat_level']}, max_pwrlevel "
               + ("not readable" if rep["gpu_user_level"] is None else str(rep["gpu_user_level"]))
               + " (0 is the top clock): heat check and bench log the GPU's heat cap as a level")
    else:
        _check(checks, "info", "gpu_levels", "GPU cap level (thermal_pwrlevel) not readable over adb: heat check and "
               "bench cannot see the GPU's heat cap; the runner's own pace line shows it")
    pkgs = sorted(ln.split(":", 1)[1].strip() for ln in raw["packages"].splitlines() if ln.startswith("package:"))
    found = {}
    for pkg in pkgs:
        if pkg in BACKENDS or BACKEND_KEYWORDS.search(pkg):
            try:
                out = adb.shell(f"dumpsys package {quote(pkg)} | grep -m 1 versionName", label="doctor.version")
                found[pkg] = out.strip().split("=", 1)[-1] if "=" in out else "?"
            except AdbError:
                found[pkg] = "?"
    rep["backends"] = found
    for pkg, label in BACKENDS.items():
        if pkg in found:
            _check(checks, "ok", "backend", f"{label}: {pkg} {found[pkg]}")
    extra = [k for k in found if k not in BACKENDS]
    if extra:
        _check(checks, "info", "backend", "other game apps: " + ", ".join(f"{k} {found[k]}" for k in extra))
    if "app.gamenative" not in found:
        _check(checks, "warn", "backend", "GameNative is not installed")
    rep["storage"] = raw["storage"].strip()
    m = re.search(r"\s(\d+(?:\.\d+)?)([GT])\s+\d+%", rep["storage"])
    if m:
        free_gb = float(m.group(1)) * (1024 if m.group(2) == "T" else 1)
        rep["free_gb"] = free_gb
        if free_gb < 150:
            _check(checks, "info", "storage", f"{free_gb:.0f} GB free (GTA V needs about 105-125 GB)")
    rep["game_mode"] = raw["game_mode"].strip()[:300]
    modes = {}
    for block in re.split(r"^@@", raw["game_mode"], flags=re.M)[1:]:
        pkg, _, body = block.partition("\n")
        if pkg.strip() in found:
            modes[pkg.strip()] = " ".join(body.split())[:200]
    rep["game_modes"] = modes
    for pkg, body in modes.items():
        _check(checks, "info", "game_mode", f"{pkg}: {body or 'no answer'}")
    day = dict(re.findall(r"^@@(\w+)\n(.*?)(?=^@@|\Z)", raw.get("day_one", ""), re.M | re.S))
    rep["memory_limiter"] = " ".join(day.get("limiter", "").split())[:300] or None
    rep["frame_rate_override"] = day.get("override", "").strip() or None
    siop = day.get("siop", "").strip()
    rep["siop_level"] = int(siop) if siop.lstrip("-").isdigit() else None
    holders = [ln.strip() for ln in day.get("holders", "").splitlines() if ln.strip()]
    rep["clock_holders"] = holders[:40]
    rep["sdhms_holds"] = any("sdhms" in ln for ln in holders)
    _check(checks, "info", "day_one", f"memory limiter: {rep['memory_limiter'] or 'no answer'}; game frame-rate "
           f"override: {rep['frame_rate_override'] or 'unset'}; SIOP level {rep['siop_level'] if rep['siop_level'] is not None else 'unread'}"
           + ("; Samsung's SSRM (com.sec.android.sdhms) holds a perf lock: a policy clamp" if rep["sdhms_holds"] else ""))
    ph_ = parse_performance_hint(raw["performance_hint"])
    rep["performance_hint"] = ph_
    if ph_["hal_support"] is False:
        _check(checks, "warn", "adpf", "the power HAL reports no hint-session support: GameNative's ADPF path "
               "will do nothing on this firmware")
    elif ph_["hal_support"] is None and ph_["sessions"] is None:
        _check(checks, "info", "adpf", "could not read 'dumpsys performance_hint' (the raw output is saved)")
    else:
        _check(checks, "info", "adpf", f"hint sessions supported; {ph_['sessions'] or 0} active now (run doctor "
               "again with a game on screen to see whether its back end opens one)")
    s.record("doctor.result", report=rep)
    return rep


def render(rep: Dict) -> str:
    marks = {"ok": "OK  ", "info": "INFO", "warn": "WARN", "fail": "FAIL"}
    lines = [f"{marks.get(c['level'], c['level']):4} {c['item']}: {c['msg']}" for c in rep["checks"]]
    return "\n".join(lines)


def load(path: Optional[str]) -> Optional[Dict]:
    if not path:
        return None
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)

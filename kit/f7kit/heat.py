"""Is the phone cool enough to start a game? Reads it over adb (no root) and applies the start
rules of research/12-fold7-heat-fix: thermal status none, skin headroom at or under 0.70, battery
at or under 35 degrees, no CPU cluster capped, not charging, enough free memory.

A session that starts on a hot phone measures the phone's throttling, not the game: the Fold 7 log
of 1 Dec 2026 began at thermal status 4 with the GPU capped at 160 of about 1,100 MHz.
"""

from __future__ import annotations

import re
import time
from typing import Callable, Dict, List, Optional

from . import log, thermal
from .heatlog import CAP_FREE, START_OK_HEADROOM, START_OK_STATUS

BATTERY_OK_C = 35.0          # the kit's cool-down target since report 06
MEM_OK_MIB = 6000            # under about 6 GB free the runner compiles one pipeline at a time and Android swaps
SWAP_BUSY_MIB = 4000         # this much already in compressed swap: other apps are holding memory

CHECK_SCRIPT = (
    "echo @@THERMAL; dumpsys thermalservice 2>&1; "
    "echo @@BATTERY; dumpsys battery 2>&1; "
    "echo @@CPU; for p in /sys/devices/system/cpu/cpufreq/policy*; do "
    "echo \"$p $(cat $p/scaling_max_freq 2>&1) $(cat $p/cpuinfo_max_freq 2>&1)\"; done; "
    "echo @@GPU; cat /sys/class/kgsl/kgsl-3d0/gpuclk 2>&1; cat /sys/class/kgsl/kgsl-3d0/max_gpuclk 2>&1; "
    "echo @@MEM; grep -E 'MemAvailable|SwapTotal|SwapFree' /proc/meminfo 2>&1; "
    "echo @@END"
)


def _sections(text: str) -> Dict[str, str]:
    out: Dict[str, str] = {}
    cur: Optional[str] = None
    buf: List[str] = []
    for ln in text.splitlines():
        if ln.startswith("@@"):
            if cur:
                out[cur] = "\n".join(buf)
            cur, buf = ln[2:].strip(), []
        else:
            buf.append(ln)
    return out


def parse(text: str) -> Dict:
    """One reading of the phone from CHECK_SCRIPT's output."""
    sec = _sections(text)
    th = thermal.parse_thermalservice(sec.get("THERMAL", ""))
    bat = thermal.parse_battery(sec.get("BATTERY", ""))
    severe = thermal.skin_severe_threshold(th)
    skin = th.get("skin_max")
    caps = []
    for ln in sec.get("CPU", "").splitlines():
        m = re.match(r"\S*?(policy\d+) (\d+) (\d+)\s*$", ln.strip())
        if m and int(m.group(3)) > 0:
            caps.append({"policy": m.group(1), "cap_mhz": int(m.group(2)) // 1000, "top_mhz": int(m.group(3)) // 1000})
    gpu = [int(x) for x in re.findall(r"^\s*(\d{6,})\s*$", sec.get("GPU", ""), re.M)]
    mem = {k: int(v) // 1024 for k, v in re.findall(r"(MemAvailable|SwapTotal|SwapFree):\s+(\d+) kB", sec.get("MEM", ""))}
    return {
        "thermal_status": th.get("status"), "skin_c": skin, "skin_severe_c": severe,
        "headroom": thermal.approx_headroom(skin, severe),
        "battery_c": bat.get("temp_c") if bat.get("temp_c") is not None else th.get("battery_max"),
        "battery_level": bat.get("level"),
        "charging": bool(bat.get("charging") or bat.get("ac_powered") or bat.get("usb_powered") or bat.get("wireless_powered")),
        "wireless": bool(bat.get("wireless_powered")),
        "cpu_caps": caps,
        "gpu_mhz": gpu[0] // 1_000_000 if gpu else None, "gpu_cap_mhz": gpu[1] // 1_000_000 if len(gpu) > 1 else None,
        "mem_available_mib": mem.get("MemAvailable"),
        "swap_used_mib": (mem["SwapTotal"] - mem["SwapFree"]) if "SwapTotal" in mem and "SwapFree" in mem else None,
    }


def judge(r: Dict) -> Dict:
    """Sorts one reading into reasons to wait (heat), things to fix first (not heat) and what is fine."""
    wait: List[str] = []
    fix: List[str] = []
    ok: List[str] = []
    st = r.get("thermal_status")
    if st is None:
        fix.append("The thermal status could not be read (dumpsys thermalservice gave no 'Thermal Status' line).")
    elif st > START_OK_STATUS:
        wait.append(f"Thermal status {st} ({thermal.status_name(st)}): wait for 0 (none).")
    else:
        ok.append("Thermal status 0 (none).")
    h = r.get("headroom")
    if h is not None:
        if h > START_OK_HEADROOM:
            under = (r["skin_severe_c"] - thermal.DEGREES_BETWEEN_ZERO_AND_ONE * (1 - START_OK_HEADROOM))
            wait.append(f"Skin {r['skin_c']:.1f} C is headroom {h:.2f}: wait for {START_OK_HEADROOM:.2f} or less "
                        f"(about {under:.0f} C on this phone).")
        else:
            ok.append(f"Skin {r['skin_c']:.1f} C, headroom {h:.2f}.")
    b = r.get("battery_c")
    if b is not None:
        if b > BATTERY_OK_C:
            wait.append(f"Battery {b:.1f} C: wait for {BATTERY_OK_C:g} C or less.")
        else:
            ok.append(f"Battery {b:.1f} C.")
    elif h is None:
        fix.append("Neither a skin threshold nor a battery temperature could be read: use the runner's overlay instead "
                   "(throttle dot green, battery temperature item).")
    low = [c for c in r.get("cpu_caps", []) if c["cap_mhz"] / c["top_mhz"] < CAP_FREE]
    if low:
        wait.append("CPU clocks are capped: " + ", ".join(
            f"{c['policy']} {c['cap_mhz']} of {c['top_mhz']} MHz" for c in low) + ".")
    elif r.get("cpu_caps"):
        ok.append("No CPU cluster is capped.")
    if r.get("charging"):
        fix.append(("Wireless charging: take the phone off the pad." if r.get("wireless") else
                    "The phone is charging: unplug it, or use Game Booster's Pause USB Power Delivery with a "
                    "25 W or stronger PD charger.") + " Charging heats the battery under the game.")
    m = r.get("mem_available_mib")
    if m is not None and m < MEM_OK_MIB:
        fix.append(f"Only {m} MiB of memory is available: restart the phone or close other apps (aim for {MEM_OK_MIB} or more).")
    s = r.get("swap_used_mib")
    if s is not None and s > SWAP_BUSY_MIB:
        fix.append(f"{s} MiB is already in compressed swap: other apps hold memory. Restart the phone before a long session.")
    return {"ready": not wait and not fix, "cool": not wait, "wait": wait, "fix": fix, "ok": ok}


def render(r: Dict, v: Dict) -> str:
    head = "READY: the phone is cool enough to start." if v["ready"] else (
        "NOT YET: the phone is still warm." if v["wait"] else "COOL, but fix this first:")
    lines = [head]
    lines += [f"  [WAIT] {x}" for x in v["wait"]]
    lines += [f"  [FIX]  {x}" for x in v["fix"]]
    lines += [f"  [OK]   {x}" for x in v["ok"]]
    if v["wait"]:
        lines.append("  Cool it screen-off, unfolded, out of its case, on a hard surface, unplugged; a desk fan helps. "
                     "Do not use a fridge or ice (condensation).")
    return "\n".join(lines) + "\n"


def read(adb) -> Dict:
    return parse(adb.shell(CHECK_SCRIPT, timeout=40, label="heat.check"))


def wait(adb, max_min: float, every_s: float = 30.0, sleep: Callable[[float], None] = time.sleep,
         clock: Callable[[], float] = time.time) -> Dict:
    """Polls until the phone is cool (heat reasons only) or max_min passes. Returns the last reading and verdict."""
    s = log.get()
    end = clock() + max_min * 60
    while True:
        r = read(adb)
        v = judge(r)
        s.record("heat.wait", status=r.get("thermal_status"), skin_c=r.get("skin_c"), battery_c=r.get("battery_c"),
                 cool=v["cool"])
        if v["cool"] or clock() >= end:
            return {"reading": r, "verdict": v, "timed_out": not v["cool"]}
        s.info("cooling: " + " ".join(v["wait"]))
        sleep(every_s)

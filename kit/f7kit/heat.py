"""Is the phone cool enough to start a game? Reads it over adb (no root) and applies the start
rules of research/12-fold7-heat-fix: thermal status none, skin headroom at or under 0.70, battery
at or under 35 degrees, no CPU pair below 1,996 / 1,958 MHz and no GPU cap, not on a charger,
enough free memory.

A session that starts on a hot phone measures the phone's throttling, not the game: the Fold 7 log
of 1 Dec 2026 began at thermal status 4 with the GPU capped at 160 of 1,200 MHz.

"Cool" needs a reading: the thermal status and at least one of headroom or battery temperature.
A reading with nothing in it (adb dropped out) is not cool.
"""

from __future__ import annotations

import re
import time
from typing import Callable, Dict, List, Optional

from . import log, thermal
from .adb import AdbError
from .heatlog import (CAP_FREE, GPU_STEPS_MHZ, GPU_TOP_MHZ, SAMSUNG_APP_CEILING_MHZ, START_OK_HEADROOM,
                      START_OK_STATUS)

BATTERY_OK_C = 35.0          # the kit's cool-down target since report 06; not yet tuned on a rested Fold 7
MEM_OK_MIB = 8000            # the game adds about 6 GiB after its first frame; under 4.6 GiB free it compiles one at a time
SWAP_BUSY_MIB = 4000         # this much already in compressed swap: other apps are holding memory
UNREAD_LIMIT = 3             # heat wait stops after this many readings in a row with no thermal reading
FROM_ANDROID = "Android's forecast"
FROM_SKIN = "estimated from the skin sensor"

CHECK_SCRIPT = (
    "echo @@THERMAL; dumpsys thermalservice 2>&1; "
    "echo @@HEADROOM; cmd thermalservice headroom 10 2>&1; "
    "echo @@BATTERY; dumpsys battery 2>&1; "
    "echo @@CPU; for p in /sys/devices/system/cpu/cpufreq/policy*; do "
    "echo \"$p $(cat $p/scaling_max_freq 2>&1) $(cat $p/cpuinfo_max_freq 2>&1)\"; done; "
    "echo @@GPU; cat /sys/class/kgsl/kgsl-3d0/gpuclk 2>&1; cat /sys/class/kgsl/kgsl-3d0/max_gpuclk 2>&1; "
    "echo @@GPUSTEPS; cat /sys/class/kgsl/kgsl-3d0/gpu_available_frequencies 2>&1; "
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


def _gpu_top_mhz(steps_text: str, cap_mhz: Optional[int]) -> Optional[int]:
    """The GPU's top clock: from the kernel's own list when adb may read it, else from the Adreno 830's
    step table when the cap is one of its steps (the Fold 7's GPU)."""
    steps = [int(x) // 1_000_000 for x in re.findall(r"\b(\d{8,})\b", steps_text or "")]
    if steps:
        return max(steps)
    for name, table in GPU_STEPS_MHZ.items():
        if cap_mhz in table:
            return GPU_TOP_MHZ[name]
    return None


def parse(text: str) -> Dict:
    """One reading of the phone from CHECK_SCRIPT's output."""
    sec = _sections(text)
    th = thermal.parse_thermalservice(sec.get("THERMAL", ""))
    bat = thermal.parse_battery(sec.get("BATTERY", ""))
    # Android 15 and later answer "Headroom in 10 seconds: 0.62" (a very small value as 9.5E-4); older or
    # locked-down builds print an error.
    m = re.search(r"Headroom in \d+ seconds:\s*(-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)", sec.get("HEADROOM", ""))
    platform = float(m.group(1)) if m else None
    # Without it: each skin sensor against its own SEVERE threshold, the largest result. The skin temperature
    # and threshold shown are that sensor's; with no usable threshold, the hottest skin sensor is shown.
    est = thermal.skin_headroom(th)
    approx = est["headroom"] if est else None
    skin = est["skin_c"] if est else th.get("skin_max")
    severe = est["severe_c"] if est else None
    caps = []
    for ln in sec.get("CPU", "").splitlines():
        m = re.match(r"\S*?(policy\d+) (\d+) (\d+)\s*$", ln.strip())
        if m and int(m.group(2)) > 0 and int(m.group(3)) > 0:      # a 0 on either side was not readable
            caps.append({"policy": m.group(1), "cap_mhz": int(m.group(2)) // 1000, "top_mhz": int(m.group(3)) // 1000})
    gpu = [int(x) for x in re.findall(r"^\s*(\d{6,})\s*$", sec.get("GPU", ""), re.M)]
    gpu_cap = gpu[1] // 1_000_000 if len(gpu) > 1 else None
    mem = {k: int(v) // 1024 for k, v in re.findall(r"(MemAvailable|SwapTotal|SwapFree):\s+(\d+) kB", sec.get("MEM", ""))}
    wall = bool(bat.get("ac_powered"))
    wireless = bool(bat.get("wireless_powered"))
    usb = bool(bat.get("usb_powered"))
    return {
        "thermal_status": th.get("status"), "status_override": bool(th.get("status_override")),
        "skin_c": skin, "skin_severe_c": severe,
        "headroom": platform if platform is not None else approx,
        "headroom_from": FROM_ANDROID if platform is not None else (FROM_SKIN if approx is not None else None),
        "skin_sensor": est["sensor"] if est else None,
        "battery_c": bat.get("temp_c") if bat.get("temp_c") is not None else th.get("battery_max"),
        "battery_level": bat.get("level"),
        "power": "wireless" if wireless else "charger" if wall else "usb" if usb else "battery",
        "charging": bool(bat.get("charging")),
        "cpu_caps": caps,
        "gpu_mhz": gpu[0] // 1_000_000 if gpu else None, "gpu_cap_mhz": gpu_cap,
        "gpu_top_mhz": _gpu_top_mhz(sec.get("GPUSTEPS", ""), gpu_cap),
        "mem_available_mib": mem.get("MemAvailable"),
        "swap_used_mib": (mem["SwapTotal"] - mem["SwapFree"]) if "SwapTotal" in mem and "SwapFree" in mem else None,
    }


def judge(r: Dict, headroom_ok: float = START_OK_HEADROOM, battery_ok_c: float = BATTERY_OK_C) -> Dict:
    """Sorts one reading into reasons to wait (heat), things to fix first (not heat), notes and what is fine."""
    wait: List[str] = []
    fix: List[str] = []
    note: List[str] = []
    ok: List[str] = []
    st = r.get("thermal_status")
    if st is None:
        fix.append("The thermal status could not be read (dumpsys thermalservice gave no 'Thermal Status' line).")
    elif st > START_OK_STATUS:
        wait.append(f"Thermal status {st} ({thermal.status_name(st)}): wait for 0 (none).")
    else:
        ok.append("Thermal status 0 (none).")
    if r.get("status_override"):
        fix.append("The thermal status is overridden (cmd thermalservice override-status): run "
                   "adb shell cmd thermalservice reset and check again.")
    h = r.get("headroom")
    skin = f"Skin {r['skin_c']:.1f} C, " if r.get("skin_c") is not None else ""
    if h is not None:
        if r.get("headroom_from") == FROM_SKIN:
            shown = f"headroom about {h:.2f} ({FROM_SKIN}; Android's own figure was not readable)"
        else:
            shown = f"headroom {h:.2f} from {r.get('headroom_from') or 'the phone'}"
        if h > headroom_ok:
            target = ""
            if r.get("skin_severe_c"):
                under = r["skin_severe_c"] - thermal.DEGREES_BETWEEN_ZERO_AND_ONE * (1 - headroom_ok)
                target = f" (about {under:.0f} C skin on this phone)"
            wait.append(f"{skin}{shown}: wait for {headroom_ok:.2f} or less{target}.")
        else:
            ok.append(f"{skin}{shown}.")
    b = r.get("battery_c")
    if b is not None:
        if b > battery_ok_c:
            wait.append(f"Battery {b:.1f} C: wait for {battery_ok_c:g} C or less.")
        else:
            ok.append(f"Battery {b:.1f} C.")
    elif h is None:
        fix.append("Neither a skin threshold nor a battery temperature could be read: use the runner's own readings "
                   "instead (the five-second log line and the overlay's battery item; "
                   "research/12-fold7-heat-fix/02-start-cool-checklist.md).")
    if st is not None and h is None and b is not None:
        note.append("No headroom could be read or estimated on this phone: READY then rests on two of the three "
                    "rules, the thermal status and the battery temperature.")
    # Clock caps. At thermal status 0 a pair at or above Samsung's ceiling for a running game is not heat.
    clocks: List[str] = []
    caps = r.get("cpu_caps", [])
    low = [c for c in caps if c["cap_mhz"] / c["top_mhz"] < CAP_FREE]
    ceiling = f"{SAMSUNG_APP_CEILING_MHZ[0]} / {SAMSUNG_APP_CEILING_MHZ[-1]} MHz"
    at_ceiling = bool(caps) and (caps[0]["cap_mhz"] >= SAMSUNG_APP_CEILING_MHZ[0]
                                 and caps[-1]["cap_mhz"] >= SAMSUNG_APP_CEILING_MHZ[-1])
    if low and st == START_OK_STATUS and at_ceiling:
        note.append(f"CPU clocks are at Samsung's usual ceiling for a running game ({ceiling}) or held by a "
                    "performance profile: not heat. Stop the game for a clean reading.")
    elif low:
        clocks.append("CPU clocks are capped: " + ", ".join(
            f"{c['policy']} {c['cap_mhz']} of {c['top_mhz']} MHz" for c in low)
            + (f", below Samsung's usual ceiling for a running game ({ceiling})." if not at_ceiling else "."))
    elif caps:
        ok.append("No CPU cluster is capped.")
    cap, top = r.get("gpu_cap_mhz"), r.get("gpu_top_mhz")
    if cap and top:
        if cap / top < CAP_FREE:
            clocks.append(f"The GPU clock is capped at {cap} of {top} MHz.")
        else:
            ok.append(f"GPU clock cap {cap} MHz.")
    elif not cap:
        note.append("The GPU clock cap is not readable over adb on this firmware; the runner's own pace line shows it.")
    power = r.get("power")
    if power == "wireless":
        fix.append("Wireless charging: take the phone off the pad. The coil sits in the same half as the chip.")
    elif power == "charger" and r.get("charging"):
        fix.append("The phone is charging from a wall charger: unplug it, or set Battery protection to Maximum 80 % "
                   "and start above that level so it runs on charger power without charging.")
    elif power == "charger":
        note.append("Plugged into a charger but not charging (a charge limit or bypass is holding the level): fine "
                    "for play; power readings from the battery are not valid in this state.")
    elif power == "usb":
        note.append("Powered from a USB port (this cable): it charges slowly and adds a little heat. For a measured "
                    "session use wireless debugging and play unplugged.")
    m = r.get("mem_available_mib")
    if m is not None and m < MEM_OK_MIB:
        fix.append(f"Only {m} MiB of memory is available: restart the phone or close other apps (aim for {MEM_OK_MIB} or more).")
    s = r.get("swap_used_mib")
    if s is not None and s > SWAP_BUSY_MIB:
        fix.append(f"{s} MiB is already in compressed swap: other apps hold memory. Restart the phone before a long session.")
    clocks_only = bool(clocks) and not wait      # the only reasons to wait are clock caps
    wait += clocks
    # Cool needs a reading: the thermal status and at least one of headroom or battery temperature. An
    # overridden status is the tester's number, not the phone's, so it does not count as cool either.
    was_read = st is not None and (h is not None or b is not None)
    cool = not wait and was_read and not r.get("status_override")
    return {"ready": cool and not fix, "cool": cool, "read": was_read, "clocks_only": clocks_only,
            "wait": wait, "fix": fix, "note": note, "ok": ok}


def render(r: Dict, v: Dict) -> str:
    if v["ready"]:
        head = "READY: the phone is cool enough to start."
    elif v["wait"]:
        head = "NOT YET: clocks are capped." if v.get("clocks_only") else "NOT YET: the phone is still warm."
    elif not v.get("cool", True):
        head = "NOT READ: fix this first"
    else:
        head = "COOL, but fix this first:"
    lines = [head]
    lines += [f"  [WAIT] {x}" for x in v["wait"]]
    lines += [f"  [FIX]  {x}" for x in v["fix"]]
    lines += [f"  [NOTE] {x}" for x in v.get("note", [])]
    lines += [f"  [OK]   {x}" for x in v["ok"]]
    if v["wait"] and v.get("clocks_only"):
        lines.append("  Nothing else reads warm. Close the game, turn power saving off, wait a minute and check again.")
    elif v["wait"]:
        lines.append("  Cool it with the game closed: screen off, unfolded, out of its case, standing on a hard surface, "
                     "unplugged; a desk fan helps. Do not use a fridge or ice (condensation).")
    return "\n".join(lines) + "\n"


def read(adb) -> Dict:
    return parse(adb.shell(CHECK_SCRIPT, timeout=40, label="heat.check"))


def wait(adb, max_min: float, every_s: float = 30.0, headroom_ok: float = START_OK_HEADROOM,
         battery_ok_c: float = BATTERY_OK_C, sleep: Callable[[float], None] = time.sleep,
         clock: Callable[[], float] = time.time) -> Dict:
    """Polls until the phone is cool (heat reasons only) or max_min passes. Returns the last reading, its
    verdict, how long it took and the cooling curve (one point a poll). A reading with no thermal status,
    or with neither headroom nor battery temperature, is not cool: polling goes on, and after UNREAD_LIMIT
    such readings in a row it stops with an adb error. An overridden thermal status ends the wait at once:
    it does not change by cooling."""
    s = log.get()
    start = clock()
    end = start + max_min * 60
    curve: List[Dict] = []
    unread = 0
    while True:
        r = read(adb)
        v = judge(r, headroom_ok, battery_ok_c)
        point = {"min": round((clock() - start) / 60.0, 2), "status": r.get("thermal_status"),
                 "headroom": r.get("headroom"), "skin_c": r.get("skin_c"), "battery_c": r.get("battery_c")}
        curve.append(point)
        s.record("heat.wait", cool=v["cool"], read=v["read"], **point)
        unread = 0 if v["read"] else unread + 1
        if unread >= UNREAD_LIMIT:
            raise AdbError(f"the phone gave no thermal reading {UNREAD_LIMIT} times in a row: check the connection "
                           "with adb devices, then run heat check")
        if r.get("status_override"):
            return {"reading": r, "verdict": v, "timed_out": False, "minutes": point["min"], "curve": curve}
        if v["cool"] or clock() >= end:
            return {"reading": r, "verdict": v, "timed_out": not v["cool"], "minutes": point["min"], "curve": curve}
        s.info("cooling: " + " ".join(v["wait"]) if v["read"] else "no thermal reading from the phone: trying again")
        sleep(every_s)

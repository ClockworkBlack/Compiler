"""Is the phone cool enough to start a game? Reads it over adb (no root) and applies the start
rules of research/12-fold7-heat-fix: thermal status none, skin headroom at or under 0.70, battery
at or under 35 degrees, no CPU cluster below the warm-skin CPU step (1,996 / 1,958 MHz) or 85 % of
its top clock, the GPU cap at its top clock (or, where adb may not read the clock, the GPU's thermal
level at 0), not charging (from a wall charger or a USB cable), enough free memory. (A session's log
is judged by heatlog, where a GPU cap under 85 % of the top counts as a cut: the start asks more.)

The headroom decides the start, not the CPU pair. The Fold 7 runs of 4 Dec 2026 showed the pair
1,996 / 1,958 MHz is the step Samsung takes on a warm skin (headroom about 0.80), not a fixed ceiling
for the app: at 0.73 and under the same app got the top clocks, 3,532 / 4,473 MHz. So caps at or
above the pair are noted, never a reason to wait; caps below it are heat.

It also records, without judging them, what changes a run's heat but is not heat: the screen
brightness and whether Adaptive brightness is on, and Samsung's heat manager level (sys.siop.level).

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
from .heatlog import (CAP_FREE, GPU_STEPS_MHZ, GPU_TOP_MHZ, REST_CPU_HEADROOM, START_OK_BATTERY_C, START_OK_HEADROOM,
                      START_OK_STATUS, WARM_SKIN_CPU_STEP_MHZ)

BATTERY_OK_C = START_OK_BATTERY_C   # the kit's cool-down target since report 06; not yet tuned on a rested Fold 7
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
    # The GPU's power levels: 0 is its top step. adb may read these on the Fold 7 where gpuclk is refused (4 Dec 2026).
    "echo @@GPULEVEL; for f in thermal_pwrlevel max_pwrlevel num_pwrlevels gpu_model; do "
    "echo \"$f $(cat /sys/class/kgsl/kgsl-3d0/$f 2>&1)\"; done; "
    "echo @@SCREEN; echo \"brightness $(settings get system screen_brightness 2>&1)\"; "
    "echo \"mode $(settings get system screen_brightness_mode 2>&1)\"; "
    "echo @@SIOP; echo \"siop $(getprop sys.siop.level 2>&1)\"; "
    "echo @@END"
)


def _sections(text: str) -> Dict[str, str]:
    """CHECK_SCRIPT's output by section. The last section is kept too, so a reading cut off before @@END keeps
    what it has; parse() then marks it cut off."""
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
    if cur:
        out[cur] = "\n".join(buf)
    return out


def _gpu_clocks(text: str):
    """gpuclk and max_gpuclk from the GPU section, by file: a file adb may not read prints an error naming it, and
    the numbers that are there keep their own place."""
    slots: Dict[str, Optional[int]] = {"now": None, "cap": None}
    order = ["now", "cap"]
    for ln in (text or "").splitlines():
        ln = ln.strip()
        if re.fullmatch(r"\d{6,}", ln):
            if order:
                slots[order.pop(0)] = int(ln)
        elif "max_gpuclk" in ln:
            if "cap" in order:
                order.remove("cap")
        elif "gpuclk" in ln:
            if "now" in order:
                order.remove("now")
    return slots["now"], slots["cap"]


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


def _named_ints(text: str) -> Dict[str, Optional[str]]:
    """'name value' lines (a value adb refused prints an error, kept as text)."""
    out: Dict[str, Optional[str]] = {}
    for ln in (text or "").splitlines():
        name, _, value = ln.strip().partition(" ")
        if name:
            out[name] = value.strip() or None
    return out


def _int_or_none(v: Optional[str]) -> Optional[int]:
    return int(v) if v is not None and re.fullmatch(r"-?\d+", v) else None


def gpu_level_mhz(level: Optional[int], steps_text: str, model: Optional[str]) -> Optional[int]:
    """The clock a KGSL power level stands for: level 0 is the top step. From the kernel's own list of clocks when
    adb may read it, else from the Adreno 830's step table when the GPU names itself as one."""
    if level is None or level < 0:
        return None
    steps = sorted({int(x) // 1_000_000 for x in re.findall(r"\b(\d{8,})\b", steps_text or "")}, reverse=True)
    if not steps and model and "830" in model:
        steps = sorted(GPU_STEPS_MHZ["Adreno (TM) 830"], reverse=True)
    return steps[level] if level < len(steps) else None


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
        m = re.match(r"\S*?(policy\d+) (\S+) (\S+)\s*$", ln.strip())
        if m:                       # a value that is 0 or not a number was not readable: kept as None, and said
            cap_v, top_v = (int(x) // 1000 if x.isdigit() and int(x) > 0 else None for x in (m.group(2), m.group(3)))
            caps.append({"policy": m.group(1), "cap_mhz": cap_v, "top_mhz": top_v})
    gpu_now, gpu_cap_hz = _gpu_clocks(sec.get("GPU", ""))
    gpu_cap = gpu_cap_hz // 1_000_000 if gpu_cap_hz else None
    mem = {k: int(v) // 1024 for k, v in re.findall(r"(MemAvailable|SwapTotal|SwapFree):\s+(\d+) kB", sec.get("MEM", ""))}
    wall = bool(bat.get("ac_powered"))
    wireless = bool(bat.get("wireless_powered"))
    usb = bool(bat.get("usb_powered"))
    powered_read = any(k in bat for k in ("ac_powered", "usb_powered", "wireless_powered"))
    body = [k for k in ("THERMAL", "HEADROOM", "BATTERY", "CPU", "GPU", "MEM") if sec.get(k, "").strip()]
    lv = _named_ints(sec.get("GPULEVEL", ""))
    model = lv.get("gpu_model") if lv.get("gpu_model") and "denied" not in lv.get("gpu_model", "").lower() \
        and "no such" not in lv.get("gpu_model", "").lower() else None
    thermal_level, max_level = _int_or_none(lv.get("thermal_pwrlevel")), _int_or_none(lv.get("max_pwrlevel"))
    scr = _named_ints(sec.get("SCREEN", ""))
    siop = (_named_ints(sec.get("SIOP", "")).get("siop") or "").strip()
    return {
        "complete": "END" in sec, "empty": not body,
        "thermal_status": th.get("status"), "status_override": bool(th.get("status_override")),
        "skin_c": skin, "skin_severe_c": severe,
        "headroom": platform if platform is not None else approx,
        "headroom_from": FROM_ANDROID if platform is not None else (FROM_SKIN if approx is not None else None),
        "skin_sensor": est["sensor"] if est else None,
        "battery_c": bat.get("temp_c") if bat.get("temp_c") is not None else th.get("battery_max"),
        "battery_level": bat.get("level"),
        "power": ("wireless" if wireless else "charger" if wall else "usb" if usb else "battery") if powered_read else None,
        "charging": bool(bat.get("charging")), "charge_status": bat.get("status"),
        "cpu_caps": caps,
        "gpu_mhz": gpu_now // 1_000_000 if gpu_now else None, "gpu_cap_mhz": gpu_cap,
        "gpu_top_mhz": _gpu_top_mhz(sec.get("GPUSTEPS", ""), gpu_cap),
        "mem_available_mib": mem.get("MemAvailable"),
        "swap_used_mib": (mem["SwapTotal"] - mem["SwapFree"]) if "SwapTotal" in mem and "SwapFree" in mem else None,
        "gpu_thermal_level": thermal_level, "gpu_max_level": max_level,
        "gpu_levels": _int_or_none(lv.get("num_pwrlevels")), "gpu_model": model,
        "gpu_thermal_level_mhz": gpu_level_mhz(thermal_level, sec.get("GPUSTEPS", ""), model),
        "screen_brightness": _int_or_none(scr.get("brightness")),
        "adaptive_brightness": {"1": True, "0": False}.get(scr.get("mode") or ""),
        "siop_level": siop if re.fullmatch(r"-?\d+", siop) else None,
    }


def _cpu_ceilings(caps: List[Dict]) -> Dict[str, int]:
    """The warm-skin CPU step, cluster by cluster: matched by top clock (the cluster with the lower top gets the
    first number), only when exactly two clusters have a readable top."""
    tops = sorted((c for c in caps if c.get("top_mhz")), key=lambda c: c["top_mhz"])
    if len(tops) != len(WARM_SKIN_CPU_STEP_MHZ):
        return {}
    return {c["policy"]: m for c, m in zip(tops, WARM_SKIN_CPU_STEP_MHZ)}


def judge(r: Dict, headroom_ok: float = START_OK_HEADROOM, battery_ok_c: float = BATTERY_OK_C) -> Dict:
    """Sorts one reading into reasons to wait (heat), things to fix first (not heat), notes and what is fine."""
    wait: List[str] = []
    fix: List[str] = []
    note: List[str] = []
    ok: List[str] = []
    if r.get("empty"):
        fix.append("No reading came back from the phone (adb printed nothing it could use): check the connection "
                   "with adb devices, then run heat check again.")
        return {"ready": False, "cool": False, "read": False, "clocks_only": False, "empty": True,
                "wait": wait, "fix": fix, "note": note, "ok": ok}
    if not r.get("complete", True):
        fix.append("The reading was cut off before its end (the adb connection may have dropped): run heat check again.")
    override = bool(r.get("status_override"))
    st = r.get("thermal_status")
    if override:
        fix.append(f"The thermal status is overridden (cmd thermalservice override-status): it reads {st} because a "
                   "tester set it, not because of the phone's heat. Run adb shell cmd thermalservice reset and check again.")
    elif st is None:
        fix.append("The thermal status could not be read (dumpsys thermalservice gave no 'Thermal Status' line).")
    elif st > START_OK_STATUS:
        wait.append(f"Thermal status {st} ({thermal.status_name(st)}): wait for 0 (none).")
    else:
        ok.append("Thermal status 0 (none).")
    h = r.get("headroom")
    skin = f"Skin {r['skin_c']:.1f} C, " if r.get("skin_c") is not None else ""
    if h is not None:
        if r.get("headroom_from") == FROM_SKIN:
            sensor = f" '{r['skin_sensor']}'" if r.get("skin_sensor") else ""
            shown = f"headroom about {h:.2f} ({FROM_SKIN}{sensor}; Android's own figure was not readable)"
        else:
            shown = f"headroom {h:.2f} from {r.get('headroom_from') or 'the phone'}"
        if round(h, 2) > headroom_ok:          # (judged at the precision it is printed with)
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
    if st is not None and not override and h is None and b is not None:
        note.append("No headroom could be read or estimated on this phone: READY then rests on two of the three "
                    "rules, the thermal status and the battery temperature.")
    # Clock caps. The headroom decides the start (above); a CPU pair at or above the warm-skin step is noted, never
    # a reason to wait: the Fold 7 runs of 4 Dec 2026 showed it follows the skin's warmth, not a fixed ceiling.
    clocks: List[str] = []
    caps = r.get("cpu_caps", [])
    readable = [c for c in caps if c.get("cap_mhz") and c.get("top_mhz")]
    for c in caps:
        if c not in readable:
            note.append(f"{c['policy']}: its clock cap or top clock was not readable over adb, so it is not judged.")
    ceilings = _cpu_ceilings(caps)
    low = [c for c in readable if c["cap_mhz"] / c["top_mhz"] < CAP_FREE]
    step = f"{WARM_SKIN_CPU_STEP_MHZ[0]} / {WARM_SKIN_CPU_STEP_MHZ[-1]} MHz"
    under = [c for c in low if c["policy"] not in ceilings or c["cap_mhz"] < ceilings[c["policy"]]]
    named = ", ".join(f"{c['policy']} {c['cap_mhz']} of {c['top_mhz']} MHz" for c in low)
    if low and not under:
        note.append(f"CPU caps at the warm-skin step or above ({named}; the step is {step}): Samsung holds them there "
                    f"while the skin is warm, or a running game or a performance profile holds them. On the Fold 7 the "
                    f"top clocks came back at headroom {REST_CPU_HEADROOM:.2f} or less, so close any game and let the "
                    "headroom decide; this is not a reason to wait.")
    elif low:
        below = [c for c in under if c["policy"] in ceilings]
        clocks.append("CPU clocks are capped: " + named
                      + (f", below the warm-skin CPU step ({step}): that is heat." if below else "."))
    elif readable:
        ok.append("No CPU cluster is capped" + (": the top clocks, a rested skin." if ceilings else "."))
    elif caps:
        note.append("No CPU cluster's clock cap was readable over adb, so the CPU is not judged.")
    cap, top = r.get("gpu_cap_mhz"), r.get("gpu_top_mhz")
    level, level_mhz, max_level = r.get("gpu_thermal_level"), r.get("gpu_thermal_level_mhz"), r.get("gpu_max_level")
    if cap and top:
        if cap < top:      # the start asks for the full top clock (a session's log counts a cap under 85 % as a cut)
            clocks.append(f"The GPU clock is capped at {cap} of {top} MHz: wait for {top}.")
        else:
            ok.append(f"GPU clock cap {cap} MHz, the top clock.")
    elif level is not None:
        # gpuclk and max_gpuclk refused (the Fold 7, 4 Dec 2026), the thermal level read: 0 is the top step
        at = f" (a cap of {level_mhz} MHz)" if level_mhz else ""
        if level > 0:
            clocks.append(f"The GPU's thermal level is {level}{at}: heat has taken {level} step"
                          f"{'' if level == 1 else 's'} off its top clock. Wait for level 0.")
        else:
            ok.append("GPU thermal level 0: no heat cut on the GPU (its clock itself is not readable over adb here).")
    elif cap:
        note.append(f"The GPU clock cap reads {cap} MHz, but this GPU's top clock is not known over adb (not one of the "
                    "known clock steps, and the kernel's list is not readable), so it is not judged.")
    else:
        note.append("Neither the GPU clock cap nor its thermal level is readable over adb on this firmware; the "
                    "runner's own pace line shows the cap.")
    if max_level:
        note.append(f"The GPU's top allowed level is {max_level}, not 0: something other than heat (a performance "
                    "profile or a game setting) keeps it off its top step.")
    power, status = r.get("power"), r.get("charge_status")
    fixes_before_power = len(fix)
    if power is None:
        note.append("The charger state was not read (no battery section in the reading).")
    elif power == "wireless":
        fix.append("Wireless charging: take the phone off the pad. The coil sits in the same half as the chip.")
    elif power == "charger" and status == 2:
        fix.append("The phone is charging from a wall charger: unplug it, or set Battery protection to Maximum 80 % "
                   "and start above that level so it runs on charger power without charging.")
    elif power == "charger" and status == 4:
        note.append("Plugged into a charger but not charging (a charge limit or bypass is holding the level): fine "
                    "for play; power readings from the battery are not valid in this state.")
    elif power == "charger" and status == 5:
        fix.append("Plugged into a charger with the battery full: it tops the battery up now and then, which adds heat. "
                   "Unplug it, or use a charge limit or Pause USB PD charging so the phone runs on the charger.")
    elif power == "charger":
        fix.append("Plugged into a charger, and the charging state is not known: unplug it for the session.")
    elif power == "usb" and status in (3, 4):
        note.append("A USB cable is in, but it is not charging the phone: fine for play. For a measured session use "
                    "wireless debugging and take the cable out (power readings are not valid with it in).")
    elif power == "usb":
        what = {2: "is charging the phone", 5: "tops the full battery up now and then"}.get(
            status, "may be charging the phone (its state is not known)")
        fix.append(f"A USB cable {what}: that heats the half that holds the chip, and the 2 Dec start was plugged in "
                   "this way. Take the cable out and use wireless debugging (adb pair, then adb connect).")
    power_fix = fix[fixes_before_power:]          # the charger and cable FIXes: f7 ab and f7 repeat gate on them
    m = r.get("mem_available_mib")
    if m is not None and m < MEM_OK_MIB:
        fix.append(f"Only {m} MiB of memory is available: restart the phone or close other apps (aim for {MEM_OK_MIB} or more).")
    s = r.get("swap_used_mib")
    if s is not None and s > SWAP_BUSY_MIB:
        fix.append(f"{s} MiB is already in compressed swap: other apps hold memory. Restart the phone before a long session.")
    # Recorded, not judged: they change a run's heat without being heat (report 12: the screen is about 0.9 to 1.5 W).
    bright, adaptive = r.get("screen_brightness"), r.get("adaptive_brightness")
    if bright is not None or adaptive is not None:
        level_text = f"Screen brightness {bright} (of 255)" if bright is not None else "Screen brightness not read"
        if adaptive:
            note.append(level_text + ", Adaptive brightness on: for a measured run turn it off (Settings › Display), "
                        "set the slider near the middle and keep it the same for every run.")
        else:
            note.append(level_text + (", Adaptive brightness off" if adaptive is False else "")
                        + ": keep it the same for every run you compare.")
    if r.get("siop_level") is not None:
        note.append(f"Samsung's heat manager level (sys.siop.level): {r['siop_level']}. Recorded beside the run; what "
                    "each level means on this phone is not known yet.")
    # Cool needs a whole reading: the thermal status (not a tester's override) and at least one of headroom or
    # battery temperature.
    was_read = st is not None and not override and (h is not None or b is not None) and r.get("complete", True)
    clocks_only = bool(clocks) and not wait and was_read     # the only reasons to wait are clock caps
    wait += clocks
    cool = not wait and was_read
    return {"ready": cool and not fix, "cool": cool, "read": was_read, "clocks_only": clocks_only,
            "override": override, "power_fix": power_fix, "wait": wait, "fix": fix, "note": note, "ok": ok}


def render(r: Dict, v: Dict) -> str:
    if v["ready"]:
        head = "READY: the phone is cool enough to start."
    elif v.get("override"):
        head = "NOT JUDGED: the thermal status is overridden. Fix this first:"
    elif v.get("empty") or not v.get("read", True):
        head = "NOT READ: fix this first:"
    elif v["wait"]:
        head = "NOT YET: clocks are capped." if v.get("clocks_only") else "NOT YET: the phone is still warm."
    else:
        head = "COOL, but fix this first:"
    lines = [head]
    lines += [f"  [WAIT] {x}" for x in v["wait"]]
    lines += [f"  [FIX]  {x}" for x in v["fix"]]
    lines += [f"  [NOTE] {x}" for x in v.get("note", [])]
    lines += [f"  [OK]   {x}" for x in v["ok"]]
    if v["wait"] and v.get("read", True) and v.get("clocks_only"):
        lines.append("  Nothing else reads warm. Close the game, turn power saving off, wait a minute and check again.")
    elif v["wait"] and v.get("read", True):
        lines.append("  Cool it with the game closed: screen off, unfolded, out of its case, standing on a hard surface, "
                     "unplugged; a desk fan helps. Do not use a fridge or ice (condensation).")
    return "\n".join(lines) + "\n"


def read(adb) -> Dict:
    return parse(adb.shell(CHECK_SCRIPT, timeout=40, label="heat.check"))


def wait(adb, max_min: float, every_s: float = 30.0, headroom_ok: float = START_OK_HEADROOM,
         battery_ok_c: float = BATTERY_OK_C, sleep: Callable[[float], None] = time.sleep,
         clock: Callable[[], float] = time.time, progress: Optional[Callable[[str], None]] = None) -> Dict:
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
    say = progress or s.info
    while True:
        try:
            r = read(adb)
        except AdbError as e:                # one dropped call is one unread reading, not the end of the wait
            s.record("heat.wait.adb_error", error=str(e))
            r = {"empty": True}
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
        say("cooling: " + " ".join(v["wait"]) if v["read"] else "no thermal reading from the phone: trying again")
        sleep(every_s)

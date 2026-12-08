"""Is the phone cool enough to start a game? Reads it over adb (no root) and applies the start
rules of research/12-fold7-heat-fix: thermal status none, skin headroom at or under 0.55 (the mark
`heat check` and `heat wait` use since 5 Dec 2026, heatlog.START_TEST_HEADROOM; judge() alone defaults
to 0.70, the mark a runner log is judged by), battery at or under 35 degrees, no CPU cluster capped
under 85 % of its top clock and the GPU cap at its top clock, read with the game closed, not charging,
enough free memory. There is no fixed CPU pair that passes: with the game open Samsung's limiter caps
it by its load as well as by heat (run E, 4 Dec 2026), so a capped clock at the start means close the
game, or wait. (A session's log is judged by heatlog, which reports the caps in play but reads heat
from the thermal status and the headroom.)

A session that starts on a hot phone measures the phone's throttling, not the game: the Fold 7 log
of 1 Dec 2026 began at thermal status 4 with the GPU capped at 160 of 1,200 MHz.

"Cool" needs a reading: the thermal status and at least one of headroom or battery temperature.
A reading with nothing in it (adb dropped out) is not cool.

The GPU cap: KGSL's max_gpuclk when adb gives it (on the Fold 7 adb refused gpuclk on 2 and 3 Dec 2026 and read
max_gpuclk, 1,200 MHz, on 5 Dec: research/12-fold7-heat-fix/logs/2026-12-05-1458-kgsl-reads.txt), else
max_clock_mhz, which read on the same day; clock_mhz stands in for a refused gpuclk the same way. With neither
cap file, the cap's level from thermal_pwrlevel (0 is the top clock), which adb read on the Fold 7 on 3 Dec 2026.
In Samsung's Galaxy S25+ kernel source both files show the stricter of the two heat caps, the clock and its level
(chain D11.10); that the level rises as the cap falls is not yet seen on this phone, so where adb reads a clock
cap the cap is judged and the level is not. max_pwrlevel, the user cap, is read beside it and noted, never waited for.
freq_table_mhz, gpu_clock_stats and temp give the GPU's busy time per step (KGSL counts only busy microseconds there), for a run's share of each step between two
checks.
"""

from __future__ import annotations

import re
import time
from typing import Callable, Dict, List, Optional

from . import log, thermal
from .adb import AdbError
from .heatlog import (CAP_FREE, GPU_STEPS_MHZ, GPU_TOP_MHZ, START_OK_BATTERY_C,
                      START_OK_HEADROOM, START_OK_STATUS, gpu_level_mhz, gpu_steps_for_model)

BATTERY_OK_C = START_OK_BATTERY_C   # the kit's cool-down target since report 06; not yet tuned on a rested Fold 7
MEM_OK_MIB = 8000            # the game adds about 6 GiB after its first frame; under 4.6 GiB free it compiles one at a time
# This much already in compressed swap: other apps are holding memory. A restart does not keep it down: zram starts
# empty at boot, but on 4 Dec 2026 the Fold 7 was back at 4,706 MiB minutes after one, and closing the other apps,
# then about five minutes, brought it to 3,610 MiB (chain-inbox 2026-12-04-fold7-runs, RD7 and RD24) [F7]. So the
# mark stays where closing apps reaches.
SWAP_BUSY_MIB = 4000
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
    "echo @@GPUSTATS; cat /sys/class/kgsl/kgsl-3d0/freq_table_mhz 2>&1; cat /sys/class/kgsl/kgsl-3d0/gpu_clock_stats 2>&1; "
    "cat /sys/class/kgsl/kgsl-3d0/temp 2>&1; "
    "echo @@GPUMHZ; for f in clock_mhz max_clock_mhz; do echo \"$f $(cat /sys/class/kgsl/kgsl-3d0/$f 2>&1)\"; done; "
    "echo @@GPULEVEL; cat /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel 2>&1; cat /sys/class/kgsl/kgsl-3d0/max_pwrlevel 2>&1; "
    "echo @@MODEL; getprop ro.product.model; "
    "echo @@MEM; grep -E 'MemAvailable|SwapTotal|SwapFree' /proc/meminfo 2>&1; "
    # recorded, not judged: they change a run's heat without being heat (audit of 3 Dec 2026, fix queue item 6)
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


def _kernel_steps(steps_text: str):
    """The GPU's clock steps (MHz, low to high) from the kernel's own list, when adb may read it."""
    return tuple(sorted({int(x) // 1_000_000 for x in re.findall(r"\b(\d{8,})\b", steps_text or "")}))


def _gpu_top_mhz(steps_text: str, cap_mhz: Optional[int], model: Optional[str] = None) -> Optional[int]:
    """The GPU's top clock: from the kernel's own list when adb may read it, else from the Adreno 830's
    step table when the cap is one of its steps, or when the phone is a model the kit knows (the Fold 7)."""
    steps = _kernel_steps(steps_text)
    if steps:
        return max(steps)
    for name, table in GPU_STEPS_MHZ.items():
        if cap_mhz in table:
            return GPU_TOP_MHZ[name]
    known = gpu_steps_for_model(model)
    return max(known) if known else None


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
    # gpuclk is refused on F966U1UES5AYJ3 while clock_mhz and max_clock_mhz read (5 Dec 2026,
    # research/12-fold7-heat-fix/logs/2026-12-05-1458-kgsl-reads.txt): fall back to them.
    mhz = {k: int(v) for k, v in re.findall(r"^(clock_mhz|max_clock_mhz) (\d+)\s*$", sec.get("GPUMHZ", ""), re.M)}
    if gpu_cap is None and mhz.get("max_clock_mhz"):
        gpu_cap = mhz["max_clock_mhz"]
    if gpu_now is None and mhz.get("clock_mhz"):
        gpu_now = mhz["clock_mhz"] * 1_000_000
    gstats = gpu_stats(sec.get("GPUSTATS", ""))
    # KGSL's cap levels (0 is the top clock), named in MHz from the kernel's step list or a known phone's table
    levels = thermal.parse_sysfs_values(sec.get("GPULEVEL", ""), ("thermal_pwrlevel", "max_pwrlevel"))
    model = sec.get("MODEL", "").strip() or None
    steps = _kernel_steps(sec.get("GPUSTEPS", "")) or gpu_steps_for_model(model)
    mem = {k: int(v) // 1024 for k, v in re.findall(r"(MemAvailable|SwapTotal|SwapFree):\s+(\d+) kB", sec.get("MEM", ""))}
    wall = bool(bat.get("ac_powered"))
    wireless = bool(bat.get("wireless_powered"))
    usb = bool(bat.get("usb_powered"))
    powered_read = any(k in bat for k in ("ac_powered", "usb_powered", "wireless_powered"))
    body = [k for k in ("THERMAL", "HEADROOM", "BATTERY", "CPU", "GPU", "MEM") if sec.get(k, "").strip()]
    scr = _named(sec.get("SCREEN", ""))
    siop = (_named(sec.get("SIOP", "")).get("siop") or "").strip()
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
        "gpu_top_mhz": _gpu_top_mhz(sec.get("GPUSTEPS", ""), gpu_cap, model),
        "gpu_stats": gstats,
        # KGSL's heat cap as a level (0 is the top clock; N keeps the GPU N steps below it) and the user cap,
        # read over adb on the Fold 7 on 3 Dec 2026 (chain-inbox/2026-12-04-fold7-runs, RO7)
        "gpu_heat_level": levels["thermal_pwrlevel"], "gpu_heat_cap_mhz": gpu_level_mhz(levels["thermal_pwrlevel"], steps),
        "gpu_user_level": levels["max_pwrlevel"], "gpu_user_cap_mhz": gpu_level_mhz(levels["max_pwrlevel"], steps),
        "model": model,
        "mem_available_mib": mem.get("MemAvailable"),
        "swap_used_mib": (mem["SwapTotal"] - mem["SwapFree"]) if "SwapTotal" in mem and "SwapFree" in mem else None,
        "screen_brightness": _int_or_none(scr.get("brightness")),
        "adaptive_brightness": {"1": True, "0": False}.get(scr.get("mode") or ""),
        "siop_level": siop if re.fullmatch(r"-?\d+", siop) else None,
    }


def _named(text: str) -> Dict[str, Optional[str]]:
    """'name value' lines (a value adb refused prints an error, kept as text)."""
    out: Dict[str, Optional[str]] = {}
    for ln in (text or "").splitlines():
        name, _, value = ln.strip().partition(" ")
        if name:
            out[name] = value.strip() or None
    return out


def _int_or_none(v: Optional[str]) -> Optional[int]:
    return int(v) if v is not None and re.fullmatch(r"-?\d+", v) else None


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
                "power_fix": [], "wait": wait, "fix": fix, "note": note, "ok": ok}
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
    # Clock caps, read with the game closed. No pair is excused: the 1,996 / 1,958 MHz "ceiling for the app" that
    # once passed here is not fixed (run E, 4 Dec 2026), and with the game open the caps follow its load.
    clocks: List[str] = []
    caps = r.get("cpu_caps", [])
    readable = [c for c in caps if c.get("cap_mhz") and c.get("top_mhz")]
    for c in caps:
        if c not in readable:
            note.append(f"{c['policy']}: its clock cap or top clock was not readable over adb, so it is not judged.")
    low = [c for c in readable if c["cap_mhz"] / c["top_mhz"] < CAP_FREE]
    if low:
        named = ", ".join(f"{c['policy']} {c['cap_mhz']} of {c['top_mhz']} MHz" for c in low)
        clocks.append("CPU clocks are capped: " + named + ". If the game is open, close it: Samsung caps a running "
                      "game by its load as well as by heat.")
    elif readable:
        ok.append("No CPU cluster is capped.")
    elif caps:
        note.append("No CPU cluster's clock cap was readable over adb, so the CPU is not judged.")
    # The GPU: its clock cap (max_gpuclk, else max_clock_mhz) against its top clock. Where adb reads a cap, the cap
    # is judged and the heat level is not: that the level follows the cap is not yet seen on this phone.
    cap, top = r.get("gpu_cap_mhz"), r.get("gpu_top_mhz")
    if cap and top:
        if cap < top:      # the start asks for the full top clock (a session's log counts a cap under 85 % as a cut)
            clocks.append(f"The GPU clock is capped at {cap} of {top} MHz: wait for {top}.")
        else:
            ok.append(f"GPU clock cap {cap} MHz, the top clock.")
    elif cap:
        note.append(f"The GPU clock cap reads {cap} MHz, but this GPU's top clock is not known over adb (not one of the "
                    "known clock steps, and the kernel's list is not readable), so it is not judged.")
    elif r.get("gpu_heat_level") is not None:
        # adb gave no clock cap, but thermal_pwrlevel: the same heat cap as a level (Samsung's S25+ source)
        lvl, mhz = r["gpu_heat_level"], r.get("gpu_heat_cap_mhz")
        if lvl > 0:
            clocks.append(f"The GPU's heat cap is at level {lvl}" + (f" ({mhz} MHz)" if mhz else "")
                          + " (thermal_pwrlevel; 0 is the top clock): wait for 0.")
        else:
            ok.append("GPU heat cap at level 0, the top clock" + (f" ({top} MHz)" if top else "")
                      + " (thermal_pwrlevel).")
        note.append("The GPU cap is read from thermal_pwrlevel, as adb gave neither max_gpuclk nor max_clock_mhz here. "
                    "In Samsung's S25+ source it names the same heat cap as the runner's second GPU MHz number; that it "
                    "rises as that cap falls is not yet seen on this phone.")
    else:
        note.append("The GPU clock cap is not readable over adb on this firmware; the runner's own pace line shows it.")
    ulvl = r.get("gpu_user_level")
    if ulvl:
        umhz = r.get("gpu_user_cap_mhz")
        note.append(f"A user cap holds the GPU at level {ulvl}" + (f" ({umhz} MHz)" if umhz else "")
                    + " (max_pwrlevel): not heat, and cooling does not lift it; the GPU's ceiling is the lower of the two caps.")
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
        # a USB cable that charges is a FIX, like a wall charger (audit of 3 Dec 2026, fix queue item 6)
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
        # A restart is no fix: on 4 Dec 2026 the Fold 7 was back at 4,706 MiB in swap minutes after one (zram starts
        # empty at boot); closing the other apps, then about five minutes, brought it to 3,610 (run A's notes and its
        # first [mem] line).
        fix.append(f"{s} MiB is already in compressed swap: other apps hold memory. A restart does not keep it down "
                   "(on 4 Dec it was back at 4,706 MiB minutes after one). Close the other apps (Recents › Close all), "
                   "wait a few minutes and check again: on 4 Dec that brought it to 3,610 MiB. Leave RAM Plus at its default: "
                   "turning it off is a test of its own, one change per run.")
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


def gpu_stats(text: str) -> Dict:
    """The GPU's step table, its busy time per step since boot and its temperature, from the @@GPUSTATS section.

    Read on the Fold 7 on 5 Dec 2026 (research/12-fold7-heat-fix/logs/2026-12-05-1458-kgsl-reads.txt): three lines,
    the 15 steps in MHz from the top, 15 counters in the same order (most likely microseconds: their sum matched the
    time since the phone started [inferred]) and `temp` in millidegrees [inferred]. A line adb may not read is
    left out of the result."""
    lines = [ln.split() for ln in (text or "").splitlines() if ln.strip()]
    nums = [[int(x) for x in ln] for ln in lines if all(x.isdigit() for x in ln)]
    out: Dict = {}
    multi = [n for n in nums if len(n) > 1]
    if len(multi) >= 2 and len(multi[0]) == len(multi[1]):
        out["steps_mhz"], out["time_per_step"] = multi[0], multi[1]
    single = [n[0] for n in nums if len(n) == 1]
    if single and 1000 <= single[-1] <= 150000:
        out["gpu_temp_c"] = round(single[-1] / 1000, 1)
    return out


def step_shares(before: Dict, after: Dict) -> Optional[Dict[int, float]]:
    """A run's GPU busy time per step, in per cent, from two gpu_stats() readings taken before and after it: the
    difference of the counters. None when either reading lacks them, the tables differ or nothing moved (a
    restart between the two resets the counters)."""
    if not before.get("time_per_step") or not after.get("time_per_step") \
            or before.get("steps_mhz") != after.get("steps_mhz"):
        return None
    d = [a - b for a, b in zip(after["time_per_step"], before["time_per_step"])]
    if any(x < 0 for x in d) or not sum(d):
        return None
    return {mhz: round(100.0 * x / sum(d), 1) for mhz, x in zip(after["steps_mhz"], d)}


def previous_gpu_stats(root: str, exclude_dir: Optional[str] = None) -> Optional[Dict]:
    """The newest earlier `heat check` (or `heat wait`) in the session logs under root that recorded the GPU's
    busy time per step: {"t": when, "gpu_stats": {...}}, or None. exclude_dir is the running session's own folder."""
    import json as _json
    import os as _os
    if not root or not _os.path.isdir(root):
        return None
    for name in sorted(_os.listdir(root), reverse=True):
        d = _os.path.join(root, name)
        if exclude_dir and _os.path.abspath(d) == _os.path.abspath(exclude_dir):
            continue
        path = _os.path.join(d, "actions.jsonl")
        if not _os.path.isfile(path):
            continue
        found = None
        try:
            with open(path, encoding="utf-8") as fh:
                for ln in fh:
                    if '"heat.check"' not in ln:
                        continue
                    try:
                        rec = _json.loads(ln)
                    except ValueError:
                        continue
                    g = ((rec.get("reading") or {}).get("gpu_stats")) or {}
                    if rec.get("type") == "heat.check" and g.get("time_per_step"):
                        found = {"t": rec.get("t"), "gpu_stats": g}
        except OSError:
            continue
        if found:
            return found
    return None


def render_shares(shares: Dict[int, float], since: Optional[str] = None) -> str:
    """One line of a run's GPU busy time per step, the steps that held 0.5 % or more, top clock first."""
    parts = [f"{mhz} MHz {pct:g} %" for mhz, pct in sorted(shares.items(), reverse=True) if pct >= 0.5]
    head = f"GPU busy time per step since the check at {since}" if since else "GPU busy time per step since the last check"
    return f"  {head}: " + (", ".join(parts) or "none") + "\n"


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
                 "headroom": r.get("headroom"), "skin_c": r.get("skin_c"), "battery_c": r.get("battery_c"),
                 "gpu_heat_level": r.get("gpu_heat_level")}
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

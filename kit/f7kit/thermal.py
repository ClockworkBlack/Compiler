"""Parses the phone's thermal, battery and power readouts (all readable over adb without root)."""

from __future__ import annotations

import math
import re
from typing import Dict, List, Optional

TEMP_TYPES = {-1: "unknown", 0: "cpu", 1: "gpu", 2: "battery", 3: "skin", 4: "usb_port", 5: "power_amplifier",
              6: "bcl_voltage", 7: "bcl_current", 8: "bcl_percentage", 9: "npu", 10: "tpu", 11: "display",
              12: "modem", 13: "soc"}
STATUS = ["none", "light", "moderate", "severe", "critical", "emergency", "shutdown"]

_TEMP = re.compile(r"Temperature\{mValue=([-\d.NaInf]+), mType=(-?\d+), mName=([^,]+), mStatus=(\d+)")
_THRESH = re.compile(r"TemperatureThreshold\{mType=(-?\d+), mName=([^,]+), mHotThrottlingThresholds=\[([^\]]*)\]")

# Android's ThermalManagerService maps a skin temperature to headroom linearly: 0.0 at 30 degrees
# below the SEVERE threshold and 1.0 at the SEVERE threshold (TemperatureWatcher).
DEGREES_BETWEEN_ZERO_AND_ONE = 30.0


def _float(s: str) -> Optional[float]:
    try:
        v = float(s)
    except ValueError:
        return None
    return None if math.isnan(v) else v


def _block(text: str, header: str) -> str:
    i = text.find(header)
    if i < 0:
        return ""
    rest = text[i + len(header):]
    m = re.search(r"\n[A-Z][^\n]*:\s*\n", rest)  # next top-level "Header:" line
    return rest[:m.start()] if m else rest


def parse_thermalservice(text: str) -> Dict:
    out: Dict = {"status": None, "status_override": None, "temps": [], "thresholds": {}}
    # "cmd thermalservice override-status N" sets this flag; the status below is then the tester's, not the phone's.
    m = re.search(r"IsStatusOverride:\s*(true|false)", text)
    if m:
        out["status_override"] = m.group(1) == "true"
    m = re.search(r"Thermal Status:\s*(\d+)", text)
    if m:
        out["status"] = int(m.group(1))
        out["status_name"] = STATUS[int(m.group(1))] if int(m.group(1)) < len(STATUS) else m.group(1)
    block = _block(text, "Current temperatures from HAL:") or _block(text, "Cached temperatures:") or text
    for v, t, name, st in _TEMP.findall(block):
        val = _float(v)
        if val is None:
            continue
        out["temps"].append({"name": name.strip(), "type": TEMP_TYPES.get(int(t), t), "value": val, "status": int(st)})
    for t, name, arr in _THRESH.findall(text):
        vals = [_float(x.strip()) for x in arr.split(",")]
        if len(vals) >= 4:
            out["thresholds"][name.strip()] = {"type": TEMP_TYPES.get(int(t), t), "hot": vals,
                                               "severe": vals[3]}
    for kind in ("skin", "cpu", "gpu", "battery", "soc"):
        vals = [x["value"] for x in out["temps"] if x["type"] == kind]
        out[f"{kind}_max"] = max(vals) if vals else None
    return out


def skin_severe_threshold(parsed: Dict) -> Optional[float]:
    vals = [v["severe"] for v in parsed.get("thresholds", {}).values() if v.get("type") == "skin" and v.get("severe")]
    return min(vals) if vals else None


def approx_headroom(skin_c: Optional[float], severe_c: Optional[float]) -> Optional[float]:
    """Headroom as Android computes it from one skin reading (without its 10 s forecast)."""
    if skin_c is None or severe_c is None:
        return None
    zero = severe_c - DEGREES_BETWEEN_ZERO_AND_ONE
    return max(0.0, (skin_c - zero) / DEGREES_BETWEEN_ZERO_AND_ONE)


def skin_headroom(parsed: Dict) -> Optional[Dict]:
    """Headroom estimated the way Android does it, without its forecast: each skin sensor against its own
    SEVERE threshold, (value - (severe - 30)) / 30, and the largest of them. A skin sensor without a usable
    threshold is skipped. Returns the headroom with the sensor it came from, or None when no sensor has one."""
    best: Optional[Dict] = None
    for t in parsed.get("temps", []):
        if t.get("type") != "skin":
            continue
        th = parsed.get("thresholds", {}).get(t["name"])
        severe = th.get("severe") if th and th.get("type") == "skin" else None
        h = approx_headroom(t["value"], severe) if severe else None
        if h is not None and (best is None or h > best["headroom"]):
            best = {"headroom": h, "sensor": t["name"], "skin_c": t["value"], "severe_c": severe}
    return best


def parse_battery(text: str) -> Dict:
    out: Dict = {}
    for key, name in (("temperature", "temp_c"), ("level", "level"), ("status", "status"), ("voltage", "voltage_mv")):
        m = re.search(rf"^\s*{key}:\s*(-?\d+)", text, re.M)
        if m:
            out[name] = int(m.group(1))
    if "temp_c" in out:
        out["temp_c"] = out["temp_c"] / 10.0
    for src in ("AC", "USB", "Wireless"):
        m = re.search(rf"{src} powered:\s*(true|false)", text)
        if m:
            out[f"{src.lower()}_powered"] = m.group(1) == "true"
    # Samsung's dumpsys prints the battery current in microamps; over adb the sysfs current_now is refused on the
    # Fold 7 (4 Dec 2026, chain-inbox/2026-12-04-fold7-runs/data.md, RD6), so bench reads this instead
    m = re.search(r"^\s*current now:\s*(-?\d+)", text, re.M)
    if m:
        out["current_now_ua"] = int(m.group(1))
    out["charging"] = out.get("status") == 2
    return out


def power_watts(current_now: Optional[int], voltage_now: Optional[int]) -> Optional[float]:
    """Battery power from current_now/voltage_now. Units differ between kernels: values below
    20,000 are taken as mA (some Samsung kernels), larger ones as microamps."""
    if current_now is None or voltage_now is None or voltage_now <= 0:
        return None
    amps = abs(current_now) / (1000.0 if abs(current_now) < 20000 else 1_000_000.0)
    volts = voltage_now / (1000.0 if voltage_now < 100000 else 1_000_000.0)
    return round(amps * volts, 3)


def parse_sysfs_values(text: str, names) -> Dict[str, Optional[int]]:
    """The values of 'cat a 2>&1; cat b 2>&1; ...', file by file in that order. A number fills the next file still
    waiting; a line naming a waiting file (the shell's 'Permission denied' or 'No such file') takes that file out;
    any other line counts as that next file's value, unreadable. Each name maps to its number, or None."""
    vals: Dict[str, Optional[int]] = {n: None for n in names}
    waiting = list(names)
    for ln in (text or "").splitlines():
        ln = ln.strip()
        if not ln or not waiting:
            continue
        if re.fullmatch(r"-?\d+", ln):
            vals[waiting.pop(0)] = int(ln)
            continue
        named = [n for n in waiting if re.search(r"(?:^|/)" + re.escape(n) + r"\b", ln)]
        for n in named:
            waiting.remove(n)
        if not named:
            waiting.pop(0)
    return vals


def status_name(n: Optional[int]) -> str:
    if n is None:
        return "?"
    return STATUS[n] if 0 <= n < len(STATUS) else str(n)


def hottest(parsed: Dict, kinds: List[str] = ("skin",)) -> Optional[float]:
    vals = [x["value"] for x in parsed.get("temps", []) if x["type"] in kinds]
    return max(vals) if vals else None

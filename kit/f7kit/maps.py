"""Memory maps: the limit on how many one process may hold, and what fills it in Banana Native.

The research behind this is research/memory-maps/. Each constant names the fact in
research/memory-maps/facts.json that it carries, and kit/tests/test_maps.py checks the two agree,
so a fact that changes there fails the tests until it changes here too.

What the module does:
- reads a Banana Native log's 'memory maps:' lines and its map tables, takes out the lines that are
  not maps ('[page size compat]'), and says how close the game came to the limit (f7 maps log);
- reads the limit on the phone: the sysctl if adb shell may read it, otherwise the f7-maplimit
  probe (kit/tools/maplimit), which finds it by reaching it in its own process (f7 maps limit).
"""

from __future__ import annotations

import re
from typing import Dict, List, Optional

# maps-limit-kernel-default: DEFAULT_MAX_MAP_COUNT = USHRT_MAX - MAPCOUNT_ELF_CORE_MARGIN (5)
KERNEL_DEFAULT_LIMIT = 65530
# maps-limit-fold7: what the Fold 7 is taken to have until f7-maplimit has run on it (inferred, not read)
FOLD7_LIMIT = 65530
FOLD7_LIMIT_STATUS = "inferred"
# maps-pad-lines: lines that /proc/<pid>/maps prints but that are not maps (Android's 16 KB compat padding)
PAD_MARK = "[page size compat]"
# maps-banana-levels: Banana Native's own steps, as fractions of the limit it assumes
BANANA_LEVELS = (
    (0.40, "dirty tracking in blocks of 64 KiB"),
    (0.50, "blocks of 256 KiB; speculative compiles held"),
    (0.60, "blocks of 1 MiB"),
    (0.70, "blocks of 4 MiB"),
    (0.75, "compaction"),
)
# where 'f7 maps limit' puts the probe on the phone (adb shell may run files from here)
PROBE_REMOTE = "/data/local/tmp/f7-maplimit"

_MAPS = re.compile(r"\[vk\] memory maps: (\d+) of (\d+) \(([^,]+), (\d+) %\)(.*)")
_PLACED = re.compile(r"placed memory (\d+) in (\d+) segments")
_GUEST = re.compile(r"guest block anonymous (\d+)")
_OUTSIDE = re.compile(r"outside the guest block (\d+) \((\d+) of them kgsl\)")
_DIRTY = re.compile(r"dirty tracking by (pages|blocks) of (\d+ [KM]iB)")
_LIVE = re.compile(r"Vulkan objects live \(made in all\): (.*)")
_LIVE_ITEM = re.compile(r"([a-z][a-z ]*?) (\d+) \((\d+)\)")
_ARENA = re.compile(r"driver arena: (\d+) blocks live, ([\d.]+) of (\d+) MiB carved, (\d+) carved and (\d+) reused "
                    r"so far, (\d+) refused")
_MALLOC = re.compile(r"malloc in use: ([\d.]+) MiB")
_HIST = re.compile(r"memory maps (outside|inside) the guest block: (\d+)(?: of (\d+) in all)?")
_ROW = re.compile(r"maps (outside|inside) #(\d+): (\d+) maps \([\d.]+ %\), ([\d.]+) MiB: (\S+) (<=\S+) (.+?)\s*$")
_UNMERGED = re.compile(r"(\d+) of those with the same permissions and name")
_SYSCTL = re.compile(r"\] vm\.max_map_count: (.*)")
_FRAME = re.compile(r"\[longframe\] frame (\d+) \(([\d.]+) s\)")


def kind(name: str) -> str:
    """The family of a map, by the name a map table gives it."""
    if name == PAD_MARK:
        return "pad"
    if name.startswith("/kgsl"):
        return "kgsl"
    if name.startswith("/dmabuf"):
        return "dmabuf"
    if "scudo" in name:
        return "scudo"
    if "driver arena" in name:
        return "arena"
    if "nxnative guest" in name:
        return "guest"
    if name == "(anonymous)":
        return "anonymous"
    return "other"


def parse(text: str) -> Dict:
    """The memory-map facts of one Banana Native log."""
    out: Dict = {"samples": [], "tables": [], "sysctl": None, "arena": None, "lines": 0}
    t = None
    cur: Optional[Dict] = None
    table: Optional[Dict] = None
    for n, line in enumerate(text.splitlines(), 1):
        out["lines"] = n
        m = _FRAME.search(line)
        if m:
            t = float(m.group(2))
            continue
        m = _SYSCTL.search(line)
        if m and out["sysctl"] is None:
            rest = m.group(1)
            e = re.search(r"errno (\d+)", rest)
            v = re.search(r"(\d+)", rest[rest.find(":") + 1:] if e else rest)
            out["sysctl"] = {"read": not e and "could not" not in rest, "errno": int(e.group(1)) if e else None,
                             "value": int(v.group(1)) if v else None, "text": rest.strip()}
            continue
        if "DM_VK_HOSTMEM_ARENA:" in line and out["arena"] is None:
            out["arena"] = "range instead of a map each" in line or "one memory map" in line
            continue
        m = _MAPS.search(line)
        if m:
            rest = m.group(5)
            cur = {"line": n, "t": t, "lines": int(m.group(1)), "limit": int(m.group(2)), "limit_from": m.group(3),
                   "pct": int(m.group(4))}
            for rx, keys in ((_PLACED, ("placed", "segments")), (_GUEST, ("guest_anon",)),
                             (_OUTSIDE, ("outside", "kgsl"))):
                mm = rx.search(rest)
                if mm:
                    cur.update({k: int(v) for k, v in zip(keys, mm.groups())})
            mm = _DIRTY.search(rest)
            if mm:
                cur["dirty"] = f"{mm.group(1)} of {mm.group(2)}"
            out["samples"].append(cur)
            table = None
            continue
        m = _LIVE.search(line)
        if m and cur is not None and "live" not in cur:
            cur["live"] = {k.strip(): int(a) for k, a, _ in _LIVE_ITEM.findall(m.group(1))}
            continue
        m = _ARENA.search(line)
        if m and cur is not None and "arena" not in cur:
            cur["arena"] = {"live": int(m.group(1)), "carved_mib": float(m.group(2)), "range_mib": int(m.group(3)),
                            "carved": int(m.group(4)), "reused": int(m.group(5)), "refused": int(m.group(6))}
            continue
        m = _MALLOC.search(line)
        if m and cur is not None and "malloc_mib" not in cur:
            cur["malloc_mib"] = float(m.group(1))
            continue
        m = _HIST.search(line)
        if m:
            where = m.group(1)
            if where == "outside" or table is None:
                table = {"line": n, "total": int(m.group(3)) if m.group(3) else None, "outside": None,
                         "inside": None, "rows": [], "unmerged": None}
                out["tables"].append(table)
            table[where] = int(m.group(2))
            u = _UNMERGED.search(line)
            if u and where == "inside":
                table["unmerged"] = int(u.group(1))
            continue
        m = _ROW.search(line)
        if m and table is not None:
            table["rows"].append({"where": m.group(1), "rank": int(m.group(2)), "maps": int(m.group(3)),
                                  "mib": float(m.group(4)), "perm": m.group(5), "size": m.group(6),
                                  "name": m.group(7), "kind": kind(m.group(7))})
    for tb in out["tables"]:
        tb["by_kind"] = {}
        for r in tb["rows"]:
            key = f"{r['where']}:{r['kind']}"
            tb["by_kind"][key] = tb["by_kind"].get(key, 0) + r["maps"]
    return out


def pad_lines(parsed: Dict) -> int:
    """The most '[page size compat]' lines any map table of the log shows: a floor, since a table lists only its
    largest groups. They stay the same once the libraries are loaded, so one number serves the whole log."""
    return max((tb["by_kind"].get("outside:pad", 0) + tb["by_kind"].get("inside:pad", 0)
                for tb in parsed["tables"]), default=0)


def analyze(parsed: Dict, limit: Optional[int] = None) -> Dict:
    """How close the log came to the limit, counted in real maps."""
    pads = pad_lines(parsed)
    sysctl = parsed.get("sysctl") or {}
    if limit is not None:
        limit_status = "given"
    elif sysctl.get("read") and sysctl.get("value"):
        limit, limit_status = sysctl["value"], "read by the app"
    else:
        limit, limit_status = FOLD7_LIMIT, FOLD7_LIMIT_STATUS
    rows: List[Dict] = []
    prev = None
    for s in parsed["samples"]:
        real = s["lines"] - pads
        row = {"line": s["line"], "t": s["t"], "lines": s["lines"], "real": real, "pct_real": 100.0 * real / limit,
               "pct_app": s["pct"], "guest": (s.get("guest_anon") or 0) + (s.get("placed") or 0),
               "outside": s.get("outside"), "kgsl": s.get("kgsl"), "placed": s.get("placed"),
               "pipelines": (s.get("live") or {}).get("pipelines"), "views": (s.get("live") or {}).get("image views"),
               "images": (s.get("live") or {}).get("images"),
               "allocations": (s.get("live") or {}).get("memory allocations"),
               "arena_live": (s.get("arena") or {}).get("live"), "arena_refused": (s.get("arena") or {}).get("refused"),
               "dirty": s.get("dirty")}
        if prev is not None:
            row["rise"] = real - prev["real"]
            for k in ("pipelines", "views", "images", "kgsl"):
                if row.get(k) is not None and prev.get(k) is not None:
                    row["d_" + k] = row[k] - prev[k]
        rows.append(row)
        prev = row
    rep: Dict = {"limit": limit, "limit_status": limit_status, "pads": pads, "rows": rows, "sysctl": sysctl or None,
                 "arena": parsed.get("arena"), "verdict": "no-data", "findings": []}
    if not rows:
        return rep
    top = max(rows, key=lambda r: r["real"])
    rises = [r for r in rows if r.get("rise") is not None]
    big = max(rises, key=lambda r: r["rise"]) if rises else None
    head = limit - top["real"]
    rep.update(peak=top, headroom=head, biggest_rise=big)
    frac = top["real"] / limit
    rep["verdict"] = "ok" if frac < 0.50 else "watch" if frac < 0.75 else "danger"
    if big and big["rise"] > 0:
        rep["rises_that_fit"] = head // big["rise"]
    f = rep["findings"]
    if pads:
        f.append(f"{pads} lines of the maps file are '{PAD_MARK}' lines, which are not maps; the app counts them, so "
                 f"its percent reads {100.0 * pads / limit:.1f} points high and the crash comes at about "
                 f"{limit + pads:,} of its lines, not {limit:,}")
    refused = [r for r in rows if r.get("arena_refused")]
    if refused:
        f.append(f"the driver arena was full from line {refused[0]['line']}: {refused[-1]['arena_refused']} blocks went "
                 "back to malloc, which costs about two maps each")
    app_limit = max(s["limit"] for s in parsed["samples"])      # the limit the app counted against
    passed = [lvl for lvl, _ in BANANA_LEVELS if top["lines"] >= lvl * app_limit]
    if passed:
        lvl = max(passed)
        f.append(f"the app passed its {int(lvl * 100)} % step ({dict(BANANA_LEVELS)[lvl]})")
    return rep


def _n(v) -> str:
    return "-" if v is None else f"{v:,}" if isinstance(v, int) else f"{v:g}"


def format_report(rep: Dict, name: str = "log") -> str:
    out = [f"{name}: memory maps"]
    if rep["verdict"] == "no-data":
        out.append("  no 'memory maps:' line (the F7 build and v0.3.54 or newer print one every few seconds)")
        return "\n".join(out) + "\n"
    sysctl = rep.get("sysctl") or {}
    how = {"read by the app": "read by the app", "given": "as given",
           "inferred": "assumed: the kernel's default; the Fold 7's own value is unread (f7 maps limit reads it)"}
    out.append(f"  limit: {rep['limit']:,} maps per process, {how.get(rep['limit_status'], rep['limit_status'])}")
    if sysctl and not sysctl.get("read"):
        out.append(f"  the app could not read vm.max_map_count (errno {sysctl.get('errno')}): normal on Android, "
                   "where apps may not read it")
    if rep.get("arena") is not None:
        out.append("  driver arena: " + ("on (the driver's 64 KiB to 1 MiB blocks share one map)" if rep["arena"]
                                         else "off (each driver block over 64 KiB costs about two maps)"))
    p, big = rep["peak"], rep.get("biggest_rise")
    word = {"ok": "OK: under half the limit", "watch": "WATCH: over half the limit",
            "danger": "DANGER: over three quarters of the limit; an area change can end the game"}[rep["verdict"]]
    out.append(f"  {word}. Highest: {p['real']:,} maps ({p['pct_real']:.1f} %; the app said {p['pct_app']} % of "
               f"{p['lines']:,} lines) at line {p['line']}; {rep['headroom']:,} maps to spare")
    if big and big["rise"] > 0:
        parts = [f"{big.get('d_' + k):+,} {label}" for k, label in
                 (("pipelines", "pipelines"), ("views", "image views"), ("images", "images"), ("kgsl", "kgsl maps"))
                 if big.get("d_" + k) is not None]
        out.append(f"  biggest rise between two readings: {big['rise']:+,} maps by line {big['line']}"
                   + (f" ({', '.join(parts)})" if parts else "")
                   + (f"; {rep['rises_that_fit']} more like it fit" if "rises_that_fit" in rep else ""))
    for x in rep["findings"]:
        out.append(f"  - {x}")
    out.append("")
    out.append("  line   time s   lines    real  real %  guest block  outside  kgsl  pipelines  views  arena blocks")
    for r in rep["rows"]:
        out.append(f"  {r['line']:>5}  {_n(r['t']):>7}  {r['lines']:>6,}  {r['real']:>6,}  {r['pct_real']:>5.1f}  "
                   f"{_n(r['guest']):>11}  {_n(r['outside']):>7}  {_n(r['kgsl']):>4}  {_n(r['pipelines']):>9}  "
                   f"{_n(r['views']):>5}  {_n(r['arena_live']):>12}")
    return "\n".join(out) + "\n"


def parse_probe(text: str) -> Dict:
    """The key=value lines that f7-maplimit prints."""
    kv: Dict[str, str] = {}
    for line in text.splitlines():
        for part in line.split():
            if "=" in part and not part.startswith("("):
                k, v = part.split("=", 1)
                kv.setdefault(k, v)
    res: Dict = {"raw": kv, "limit": None, "at_least": None, "pads": None, "kernel": kv.get("kernel"),
                 "sysctl": int(kv["sysctl"]) if kv.get("sysctl", "").isdigit() else None,
                 "page_size": int(kv["page_size"]) if kv.get("page_size", "").isdigit() else None}
    lim = kv.get("limit", "")
    if lim.isdigit():
        res["limit"] = int(lim)
    elif lim.startswith("at_least_") and lim[9:].isdigit():
        res["at_least"] = int(lim[9:])
    if kv.get("pad_lines", "").isdigit():
        res["pads"] = int(kv["pad_lines"])
    if kv.get("mmap_after_refusal", "").isdigit():
        res["mmap_after_refusal"] = int(kv["mmap_after_refusal"])
    res["ok"] = res["limit"] is not None or res["at_least"] is not None
    return res


def judge_sysctl(text: str) -> Dict:
    """What 'cat /proc/sys/vm/max_map_count' over adb shell gave back."""
    t = (text or "").strip()
    if t.isdigit():
        return {"value": int(t), "read": True, "why": None}
    low = t.lower()
    why = ("denied" if "denied" in low or "not permitted" in low else
           "missing" if "no such file" in low else "no answer" if not t else "unclear")
    return {"value": None, "read": False, "why": why, "text": t[:200]}


def describe_limit(sysctl: Dict, probe: Optional[Dict]) -> str:
    """One plain sentence for the doctor and for f7 maps limit."""
    if probe and probe.get("limit"):
        same = "" if sysctl.get("value") in (None, probe["limit"]) else f" (but the sysctl says {sysctl['value']:,})"
        return (f"{probe['limit']:,} memory maps per process, measured by f7-maplimit{same}; Banana Native's map "
                f"count reads {probe.get('pads') or 0} lines high on this phone")
    if probe and probe.get("at_least"):
        return f"at least {probe['at_least']:,} memory maps per process (f7-maplimit stopped at its cap)"
    if sysctl.get("read"):
        return f"{sysctl['value']:,} memory maps per process (vm.max_map_count, read over adb)"
    return (f"not readable over adb ({sysctl.get('why')}; Android allows only its own init to touch it). "
            f"Assume {FOLD7_LIMIT:,}, the kernel's default, until 'f7 maps limit --probe f7-maplimit' has run "
            "(kit/tools/maplimit)")

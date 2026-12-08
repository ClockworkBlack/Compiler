"""No-root benchmark capture over adb: frame times, temperatures, clocks, power and log events.

While a game runs on the phone, this polls SurfaceFlinger for the game layer's present times
(dumpsys SurfaceFlinger --latency), samples thermal, battery, CPU, GPU and power readouts every few
seconds, and follows logcat for crashes, kills, ANRs, GPU faults, thermal changes and the
back ends' own log lines. Everything is written as it arrives, so a crash or Ctrl-C keeps the data:

  frames.csv      present time (ns), interval (ms), seconds from start
  samples.jsonl   one line per sample: skin/CPU/GPU/battery temperature, approximate thermal
                  headroom, thermal status, Samsung's SIOP level, CPU and GPU clocks (the GPU's from
                  clock_mhz where gpuclk is refused), GPU busy, each CPU cluster's and the GPU's ceiling,
                  the GPU's heat and user cap levels (thermal_pwrlevel, max_pwrlevel; 0 is the top clock),
                  battery power, any external power, MemAvailable and swap in use
  events.jsonl    highlighted log lines with their kind and whether they concern the game
  logcat.txt      the full log of the run (main, system, crash and events buffers)
  snapshots/      dumpsys and getprop outputs at the start and the end, who holds the clocks a minute in,
                  SurfaceFlinger's timestats every 5 minutes and Android's exit record for the app
                  (the screen brightness, Adaptive brightness and sys.siop.level at the start and the end go into
                  run.json too)
  summary.json/.md  the statistics, per-minute table, verdict and any warnings
"""

from __future__ import annotations

import collections
import csv
import json
import os
import re
import threading
import time
from typing import Dict, List, Optional, Tuple

from . import heatlog, log, stats, thermal
from .adb import Adb, AdbError, quote

INVALID_TS = {0, 9223372036854775807}

HIGHLIGHTS = [
    ("crash", re.compile(r"FATAL EXCEPTION|Fatal signal \d+|\bF DEBUG\b|SIGSEGV|SIGILL|SIGBUS|SIGABRT|tombstone|\bCRASH sig=")),
    ("anr", re.compile(r"\bANR in\b")),
    ("kill", re.compile(r"lowmemorykiller|\blmkd\b.*kill|Killing \d+:|Killing PhantomProcess|Trimming phantom|"
                        r"\bkill(ed|ing) .*(phantom|excessive|lmk)|has died: (?!fg|vis|prcp)", re.I)),
    ("exit", re.compile(r"PhantomProcessRecord.*died|Process .* has died", re.I)),
    ("device_lost", re.compile(r"VK_ERROR_DEVICE_LOST|DEVICE_LOST|GPU fault|gpu.*page fault|kgsl.*(fault|hang|timeout)", re.I)),
    ("memory_maps", re.compile(r"memory maps: \d+ of \d+|max_map_count|ENOMEM")),
    ("thermal", re.compile(r"[Tt]hermal(Status| status|.*throttl)|ThrottlingStatus|thermal_pwrlevel")),
    ("fps_cap", re.compile(r"PowerTuner|AdaptiveFps|cap:(down|up|probe|redown|ladder)")),
    ("power", re.compile(r"SamsungPerformanceDriver|Samsung Performance SDK|SPerf\b|PowerManager:")),
    ("launch", re.compile(r"IntentLaunchManager|ContainerAffinity|\[IntentLaunch\]")),
    ("wine", re.compile(r"\berr:[a-z0-9_]+:|wine: Unhandled|Unhandled exception")),
    ("runner", re.compile(r"\[RED\]|\bnxhost\b|vk-present")),
]
FAIL_KINDS = ("crash", "anr", "kill", "device_lost")
_LOGCAT_PID = re.compile(r"^\d\d-\d\d\s+\d\d:\d\d:\d\d\.\d+\s+(\d+)\s+(\d+)\s+([VDIWEF])\s")

# gpu_busy_percentage holds only the last completed 1-s window of GPU time, one window shared by every reader
# (a GameNative HUD, Samsung services, this kit), and a read while the GPU sleeps zeroes it for all of them.
# At the default 5-s sample it shows one second in five: fine for a trend, not for short spikes
# (research/adreno-830, sections 6 and 10.4).
CLAMP_SNAPSHOT_S = 60   # FPS 07, section 3, gap 6
CLAMP_SNAPSHOTS = (("perfservice-60s", "dumpsys vendor.perfservice 2>&1 | head -n 200"),
                   ("power-60s", "dumpsys power 2>&1 | grep -i -E 'lock|sustained|perf|boost|mode' | head -n 120"),
                   ("performance-hint-60s", "dumpsys performance_hint 2>&1 | head -n 120"))
LOW_MEM_MIB = 1200   # FPS 07, section 7: "MemAvailable falls towards 1 GiB" before a memory collapse
CAP_FREE = 0.85   # a cap under 85 % of its top clock is a ceiling drop (as heatlog.CAP_FREE)

SAMPLE_SCRIPT = (
    "echo @@THERMAL; dumpsys thermalservice 2>&1; "
    "echo @@BATTERY; dumpsys battery 2>&1; "
    "echo @@CPU; for p in /sys/devices/system/cpu/cpufreq/policy*; do echo \"$p $(cat $p/scaling_cur_freq 2>&1)\"; done; "
    "echo @@GPU; cat /sys/class/kgsl/kgsl-3d0/gpuclk 2>&1; cat /sys/class/kgsl/kgsl-3d0/gpu_busy_percentage 2>&1; "
    "echo @@GPUMHZ; cat /sys/class/kgsl/kgsl-3d0/clock_mhz 2>&1; "
    # The GPU's cap as a level (0 is the top clock): thermal_pwrlevel, the stricter heat cap in Samsung's S25+ source,
    # and max_pwrlevel, the user cap. adb read both on the Fold 7 on 3 Dec 2026, where it refused gpuclk; that
    # thermal_pwrlevel rises as the cap falls is not yet seen there. It works for any app: GameNative and Dolphin too.
    "echo @@GPULEVEL; cat /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel 2>&1; cat /sys/class/kgsl/kgsl-3d0/max_pwrlevel 2>&1; "
    "echo @@POWER; cat /sys/class/power_supply/battery/current_now 2>&1; cat /sys/class/power_supply/battery/voltage_now 2>&1; "
    # the ceilings (FPS 07, section 3, gaps 3 and 6): each cluster's cap and top clock, the GPU's cap and step table
    "echo @@CEIL; for p in /sys/devices/system/cpu/cpufreq/policy*; do echo \"$p $(cat $p/scaling_max_freq 2>&1) "
    "$(cat $p/cpuinfo_max_freq 2>&1)\"; done; "
    "echo \"gpu $(cat /sys/class/kgsl/kgsl-3d0/max_clock_mhz 2>&1) $(cat /sys/class/kgsl/kgsl-3d0/freq_table_mhz 2>&1)\"; "
    "echo @@SIOP; getprop sys.siop.level 2>&1; "
    "echo @@MEM; grep -E 'MemAvailable|SwapFree|SwapTotal' /proc/meminfo 2>&1; "   # FPS 07, section 3, gap 8
    "echo @@PS; ps -A -o PID,UID,NAME 2>&1"
)


# Read at the start and the end of a run: the screen changes a run's heat without being heat (report 12: about 0.9 to
# 1.5 W between 200 nits and the manual maximum), and the audit of 3 Dec 2026 found no run recorded it. Samsung's heat
# manager level is read here too, beside the per-sample level, so the start and the end stand in run.json.
CONTEXT_SCRIPT = ("echo \"brightness $(settings get system screen_brightness 2>&1)\"; "
                  "echo \"brightness_mode $(settings get system screen_brightness_mode 2>&1)\"; "
                  "echo \"siop $(getprop sys.siop.level 2>&1)\"")


def parse_context(text: str) -> Dict:
    """CONTEXT_SCRIPT's output: screen brightness (0-255), whether Adaptive brightness is on, and Samsung's heat
    manager level; None for what was not readable."""
    vals = {}
    for ln in (text or "").splitlines():
        k, _, v = ln.strip().partition(" ")
        vals[k] = v.strip()
    num = lambda v: int(v) if v and re.fullmatch(r"-?\d+", v) else None    # noqa: E731
    mode = num(vals.get("brightness_mode"))
    return {"screen_brightness": num(vals.get("brightness")),
            "adaptive_brightness": None if mode is None else mode == 1,
            "siop_level": num(vals.get("siop"))}


def parse_latency(text: str) -> Tuple[Optional[int], List[int]]:
    """Returns (refresh period ns, actual present times ns) from 'dumpsys SurfaceFlinger --latency'."""
    lines = [ln.split() for ln in text.strip().splitlines() if ln.strip()]
    if not lines:
        return None, []
    period = int(lines[0][0]) if len(lines[0]) == 1 and lines[0][0].isdigit() else None
    out = []
    for parts in lines[1 if period else 0:]:
        if len(parts) >= 2 and all(p.lstrip("-").isdigit() for p in parts[:3]):
            actual = int(parts[1])
            if actual not in INVALID_TS and actual > 0:
                out.append(actual)
    return period, sorted(set(out))


def parse_flips(text: str) -> Optional[int]:
    """Whole-screen page-flip counter from 'service call SurfaceFlinger 1013': Result: Parcel(00000000 0001a2b3 ...)."""
    m = re.search(r"Parcel\(\s*([0-9a-fA-F]{8})\s+([0-9a-fA-F]{8})", text)
    if not m or int(m.group(1), 16) != 0:
        return None
    return int(m.group(2), 16)


def pick_layer(listing: str, package: str) -> List[str]:
    """Candidate layers for a package, best first."""
    cands = []
    for ln in listing.splitlines():
        name = ln.strip()
        m = re.match(r"RequestedLayerState\{\S+ (.+?) parentId=", name)
        if m:
            name = m.group(1)
        if package not in name:
            continue
        if re.search(r"Background|Bounds|ActivityRecord|Task=|WindowToken|Splash|Starting", name):
            continue
        score = (3 if "SurfaceView[" in name else 0) + (2 if "BLAST" in name else 0)
        cands.append((score, name))
    cands.sort(key=lambda x: -x[0])
    return [n for _, n in cands]


def _sections(text: str) -> Dict[str, str]:
    out, cur, buf = {}, None, []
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


def _int(s: str) -> Optional[int]:
    s = s.strip().split()[0] if s.strip() else ""
    return int(s) if s.lstrip("-").isdigit() else None


def parse_sample(text: str, severe_c: Optional[float], uid: Optional[int],
                 start_thresholds: Optional[Dict] = None, gpu_steps=None) -> Dict:
    sec = _sections(text)
    th = thermal.parse_thermalservice(sec.get("THERMAL", ""))
    bat = thermal.parse_battery(sec.get("BATTERY", ""))
    cpu = {}
    for ln in sec.get("CPU", "").splitlines():
        parts = ln.split()
        if len(parts) == 2 and parts[1].isdigit():
            cpu[os.path.basename(parts[0])] = int(parts[1]) // 1000  # MHz
    gpu_lines = [ln for ln in sec.get("GPU", "").splitlines() if ln.strip()]
    gpu_hz = _int(gpu_lines[0]) if gpu_lines else None
    gpu_busy = _int(gpu_lines[1].replace("%", "")) if len(gpu_lines) > 1 else None
    # gpuclk is refused on F966U1UES5AYJ3 while clock_mhz reads (5 Dec 2026,
    # research/12-fold7-heat-fix/logs/2026-12-05-1458-kgsl-reads.txt): fall back to it, in MHz.
    if gpu_hz is None:
        mhz = [ln.strip() for ln in sec.get("GPUMHZ", "").splitlines() if ln.strip()]
        if mhz and mhz[0].isdigit():
            gpu_hz = int(mhz[0]) * 1_000_000
    levels = thermal.parse_sysfs_values(sec.get("GPULEVEL", ""), ("thermal_pwrlevel", "max_pwrlevel"))
    caps: Dict[str, List[int]] = {}       # name -> [cap MHz, top MHz]
    for ln in sec.get("CEIL", "").splitlines():
        parts = ln.split()
        if len(parts) >= 3 and all(x.isdigit() for x in parts[1:]):
            name = os.path.basename(parts[0])
            if name == "gpu":
                caps["gpu"] = [int(parts[1]), max(int(x) for x in parts[2:])]
            elif len(parts) == 3:
                caps[name] = [int(parts[1]) // 1000, int(parts[2]) // 1000]
    siop = [ln.strip() for ln in sec.get("SIOP", "").splitlines() if ln.strip()]
    siop_level = int(siop[0]) if siop and siop[0].lstrip("-").isdigit() else None
    mem = {k: int(v) // 1024 for k, v in re.findall(r"^(MemAvailable|SwapFree|SwapTotal):\s+(\d+)", sec.get("MEM", ""), re.M)}
    pw = [ln for ln in sec.get("POWER", "").splitlines() if ln.strip()]
    cur = _int(pw[0]) if pw else None
    volt = _int(pw[1]) if len(pw) > 1 else None
    power_w = thermal.power_watts(cur, volt)
    if cur is None and bat.get("current_now_ua") is not None and bat.get("voltage_mv"):
        # sysfs refused (the Fold 7, 4 Dec 2026, RD6): dumpsys battery's current in µA and voltage in mV
        cur = bat["current_now_ua"]
        power_w = round(abs(cur) / 1e6 * bat["voltage_mv"] / 1000.0, 3)
    pids = set()
    if uid is not None:
        for ln in sec.get("PS", "").splitlines()[1:]:
            parts = ln.split()
            if len(parts) >= 3 and parts[1].isdigit() and int(parts[1]) == uid and parts[0].isdigit():
                pids.add(int(parts[0]))
    # Headroom the way Android computes it, without its forecast: each skin sensor against its own SEVERE
    # threshold, the largest result. A sample without thresholds takes each sensor's threshold from the start's
    # reading; only when there is none at all, the hottest skin sensor against the start's lowest threshold.
    if not th.get("thresholds") and start_thresholds:
        th = dict(th, thresholds=start_thresholds)
    est = thermal.skin_headroom(th)
    skin = th.get("skin_max")                                # the hottest skin sensor; the headroom names its own
    headroom = est["headroom"] if est else thermal.approx_headroom(skin, severe_c)
    return {
        "skin_c": skin, "headroom_sensor": est["sensor"] if est else None, "cpu_c": th.get("cpu_max"), "gpu_c": th.get("gpu_max"), "soc_c": th.get("soc_max"),
        "battery_c": bat.get("temp_c") or th.get("battery_max"), "thermal_status": th.get("status"),
        "headroom_approx": stats._r(headroom, 3),
        "cpu_mhz": cpu, "gpu_mhz": round(gpu_hz / 1e6) if gpu_hz and gpu_hz > 1e5 else gpu_hz,
        "gpu_busy_pct": gpu_busy,
        "gpu_heat_level": levels["thermal_pwrlevel"],
        "gpu_heat_cap_mhz": heatlog.gpu_level_mhz(levels["thermal_pwrlevel"], gpu_steps),
        "gpu_user_level": levels["max_pwrlevel"],
        "battery_level": bat.get("level"), "charging": bat.get("charging"),
        # any source on, even with the battery full or not charging: a cable heats the phone and spoils the watts
        "external_power": any(bat.get(f"{src}_powered") for src in ("ac", "usb", "wireless")),
        "power_w": power_w, "caps_mhz": caps or None, "siop_level": siop_level,
        "mem_available_mib": mem.get("MemAvailable"),
        "swap_used_mib": mem["SwapTotal"] - mem["SwapFree"] if "SwapTotal" in mem and "SwapFree" in mem else None,
        "_pids": sorted(pids),
        "_gpu_readable": gpu_hz is not None, "_gpu_level_readable": levels["thermal_pwrlevel"] is not None,
        "_power_readable": cur is not None,
    }


class Bench:
    def __init__(self, adb: Adb, package: str, out_dir: str, minutes: float, label: str = "run",
                 target_fps: Optional[float] = None, refresh_hz: float = 120.0, layer: Optional[str] = None,
                 sample_s: float = 5.0, progress_s: float = 30.0, poll_s: float = 1.0, logcat: bool = True,
                 meta: Optional[Dict] = None):
        # sample_s 5.0 sees one second in five of GPU busy time (see SAMPLE_SCRIPT); use --sample-s 1
        # when GPU busy matters.
        self.adb, self.package, self.out = adb, package, out_dir
        self.minutes, self.label, self.target, self.refresh = minutes, label, target_fps, refresh_hz
        self.layer, self.sample_s, self.progress_s, self.poll_s = layer, sample_s, progress_s, poll_s
        self.use_logcat = logcat
        self.meta = meta or {}
        self.s = log.get()
        self.stop = threading.Event()
        self.frames: List[Tuple[int, float]] = []  # (present ns, interval ms)
        self.samples: List[Dict] = []
        self.events = collections.Counter()
        self.relevant = collections.Counter()
        self.pids: set = set()
        self.uid: Optional[int] = None
        self.severe_c: Optional[float] = None
        self.thresholds0: Optional[Dict] = None       # each skin sensor's thresholds at the start
        self.gpu_steps = None                         # the GPU's clock steps, for a phone the kit knows (the Fold 7)
        self.warnings: List[str] = []
        self.overruns = 0
        self._overruns_fh = None                      # overruns.jsonl: each overrun with its time, in the run folder
        self.refresh_changes: List[List[float]] = []   # [seconds, Hz] each time the layer's period changes (gap 8)
        self.screen: List[Tuple[float, float]] = []  # (monotonic s, whole-screen flips per second)
        self._flips_last: Optional[Tuple[float, int]] = None
        self._flips_ok = True
        self.t0_ns: Optional[int] = None
        self.logcat_proc = None
        self.start_wall = time.time()
        os.makedirs(os.path.join(out_dir, "snapshots"), exist_ok=True)

    # ── helpers ──────────────────────────────────────────────────────────────

    def warn_once(self, key: str, msg: str) -> None:
        if key not in self.warnings:
            self.warnings.append(key)
            self.s.warn(msg)

    def snapshot(self, name: str, command: str) -> str:
        out = self.adb.shell(command, timeout=30, label=f"snapshot.{name}")
        path = os.path.join(self.out, "snapshots", f"{name}.txt")
        with open(path, "w", encoding="utf-8", errors="replace") as fh:
            fh.write(f"$ {command}\n{out}")
        return out

    def find_layer(self) -> str:
        listing = self.adb.shell("dumpsys SurfaceFlinger --list", label="sf.list")
        cands = pick_layer(listing, self.package)
        if not cands:
            self.s.raw("sf-list-no-match", listing)
            raise AdbError(f"no SurfaceFlinger layer for {self.package}: start the game first, or pass --layer "
                           f"(the layer list is saved in the session's raw/ folder)")
        best, best_n = cands[0], -1
        for c in cands[:4]:
            _, ts = parse_latency(self.adb.shell(f"dumpsys SurfaceFlinger --latency {quote(c)}", label="sf.probe"))
            self.s.debug(f"layer candidate {c!r}: {len(ts)} frames")
            if len(ts) > best_n:
                best, best_n = c, len(ts)
        self.s.info(f"Measuring layer: {best}")
        self.s.record("bench.layer", layer=best, candidates=cands[:6], frames_seen=best_n)
        return best

    # ── threads ──────────────────────────────────────────────────────────────

    def _poll_flips(self) -> None:
        """Whole-screen frame count: a second opinion when the layer reports nothing."""
        if not self._flips_ok:
            return
        try:
            n = parse_flips(self.adb.shell("service call SurfaceFlinger 1013", label="sf.flips"))
        except AdbError:
            n = None
        now = time.monotonic()
        if n is None:
            self._flips_ok = False
            self.s.debug("whole-screen frame counter (SurfaceFlinger 1013) not available on this firmware")
            return
        if self._flips_last is not None and now > self._flips_last[0]:
            self.screen.append((now, (n - self._flips_last[1]) / (now - self._flips_last[0])))
        self._flips_last = (now, n)

    def screen_fps(self, seconds: float) -> Optional[float]:
        cut = time.monotonic() - seconds
        vals = [v for t, v in self.screen if t >= cut]
        return round(sum(vals) / len(vals), 1) if vals else None

    def _frames_loop(self, writer) -> None:
        last_ts: Optional[int] = None
        idle_polls = 0
        first_raw_saved = False
        while not self.stop.is_set():
            t_poll = time.monotonic()
            try:
                text = self.adb.shell(f"dumpsys SurfaceFlinger --latency {quote(self.layer)}", label="sf.latency")
            except AdbError as e:
                self.s.error(f"frame poll failed: {e}")
                self.stop.wait(2)
                continue
            if not first_raw_saved:
                self.s.raw("sf-latency-first", text)
                first_raw_saved = True
            self._poll_flips()
            period, ts = parse_latency(text)
            if period:
                hz = round(1e9 / period, 1)
                if not self.refresh_changes or self.refresh_changes[-1][1] != hz:
                    self.refresh_changes.append([round(time.time() - self.start_wall, 1), hz])
            if period and abs(1e9 / period - self.refresh) > 2 and "refresh" not in self.warnings:
                self.warn_once("refresh", f"display runs at {1e9 / period:.1f} Hz, not {self.refresh:g} Hz: "
                                          "caps should divide the real rate")
            new = [t for t in ts if last_ts is None or t > last_ts]
            if last_ts is not None and ts and ts[0] > last_ts and len(ts) >= 120:
                self.overruns += 1  # the 128-frame window moved past us: an unknown number of frames lost
                self.s.debug("frame window overrun: polling slower than the layer's 128-frame history")
                if self._overruns_fh is not None:   # kept in the run folder, so `f7 report` re-judges with it (D7.43)
                    # t: seconds since the bench began (the samples' clock); t_s: the frames' clock, as frames.csv
                    self._overruns_fh.write(json.dumps({
                        "t": round(time.time() - self.start_wall, 1),
                        "t_s": round((ts[0] - self.t0_ns) / 1e9, 3) if self.t0_ns is not None else None,
                        "frames_in_window": len(ts)}) + "\n")
                    self._overruns_fh.flush()
                prev = None
            else:
                prev = last_ts
            if new:
                idle_polls = 0
                for t in new:
                    if self.t0_ns is None:
                        self.t0_ns = t
                    if prev is not None:
                        iv = (t - prev) / 1e6
                        self.frames.append((t, iv))
                        writer.writerow([t, f"{iv:.3f}", f"{(t - self.t0_ns) / 1e9:.3f}"])
                    prev = t
                last_ts = new[-1]
            else:
                idle_polls += 1
                if idle_polls % 10 == 0:            # every 10 polls with no new frame, look for the layer again
                    scr = self.screen_fps(10)
                    if scr is not None and scr < 1:
                        why = "the whole screen is static too, so the game is not drawing (menu, launcher, paused or loading)"
                    elif scr is not None:
                        why = (f"but the screen is updating at about {scr:g} fps, so another layer is drawing "
                               "(an overlay, or the game moved to a new surface)")
                    else:
                        why = "the game is paused, loading, or its surface changed"
                    msg = (f"no new frames on the measured layer for about {idle_polls * self.poll_s:g} s: {why}; "
                           "looking for the layer again")
                    if idle_polls == 10:
                        self.s.warn(msg)
                    else:
                        self.s.debug(msg)
                    self.s.record("bench.idle", layer=self.layer, screen_fps=scr, idle_polls=idle_polls)
                    try:
                        # last_ts is kept: SurfaceFlinger's present times share one clock across layers, so only
                        # frames after the last one counted are new. Resetting it took the layer's whole history
                        # (up to 127 frames) as new again, a second time, with t_s running backwards (D20.71).
                        self.layer = self.find_layer()
                    except AdbError as e:
                        self.s.warn(str(e))
            self.stop.wait(max(0.05, self.poll_s - (time.monotonic() - t_poll)))

    def _sample_loop(self, fh) -> None:
        while not self.stop.is_set():
            try:
                text = self.adb.shell(SAMPLE_SCRIPT, timeout=30, label="sample")
                smp = parse_sample(text, self.severe_c, self.uid, self.thresholds0, self.gpu_steps)
                smp["t"] = round(time.time() - self.start_wall, 1)
                self.pids.update(smp.pop("_pids"))
                level_readable = smp.pop("_gpu_level_readable")
                if not smp.pop("_gpu_readable"):
                    self.warn_once("gpu", "GPU clock is not readable on this firmware (kgsl gpuclk and clock_mhz "
                                          "denied): the GPU clock column stays empty"
                                   + ("; the GPU's heat cap level (thermal_pwrlevel) is logged instead"
                                      if level_readable else ", and so do the GPU cap level columns"))
                if not smp.pop("_power_readable"):
                    self.warn_once("power", "battery current is not readable: power columns stay empty")
                self.samples.append(smp)
                fh.write(json.dumps(smp) + "\n")
                fh.flush()
            except AdbError as e:
                self.s.error(f"sample failed: {e}")
            except Exception as e:  # keep sampling; the traceback goes to errors.log
                self.s.exception(e, "sample parse")
            self.stop.wait(self.sample_s)

    def _logcat_loop(self) -> None:
        path = os.path.join(self.out, "logcat.txt")
        cap = 200 * 1024 * 1024
        written = 0
        try:
            proc = self.adb.popen(["logcat", "-v", "threadtime", "-T", "1", "-b", "main,system,crash,events"])
            self.logcat_proc = proc
        except OSError as e:
            self.s.error(f"logcat could not start: {e}")
            return
        with open(path, "w", encoding="utf-8", errors="replace") as out, \
                open(os.path.join(self.out, "events.jsonl"), "w", encoding="utf-8") as ev:
            while not self.stop.is_set():
                line = proc.stdout.readline()
                if not line:
                    if proc.poll() is not None:
                        self.s.warn("logcat stream ended early")
                        break
                    continue
                if written < cap:
                    out.write(line)
                    written += len(line)
                elif written >= cap and "logcat_cap" not in self.warnings:
                    self.warn_once("logcat_cap", "logcat reached 200 MB: highlights continue, the full log stops")
                for kind, rx in HIGHLIGHTS:
                    if rx.search(line):
                        m = _LOGCAT_PID.match(line)
                        pid = int(m.group(1)) if m else None
                        rel = self.package in line or (pid in self.pids if pid else False)
                        self.events[kind] += 1
                        if rel:
                            self.relevant[kind] += 1
                        rec = {"t": round(time.time() - self.start_wall, 1), "kind": kind, "relevant": rel,
                               "line": line.rstrip()[:600]}
                        ev.write(json.dumps(rec) + "\n")
                        ev.flush()
                        if rel and kind in FAIL_KINDS:
                            self.s.warn(f"{kind} event at {rec['t']:.0f} s: {line.strip()[:200]}")
                        elif kind in ("fps_cap", "thermal") and rel:
                            self.s.info(f"[{kind}] {line.strip()[-160:]}")
                        break
        try:
            proc.terminate()
        except OSError:
            pass

    # ── run ─────────────────────────────────────────────────────────────────

    def run(self) -> Dict:
        s = self.s
        s.info(f"Bench '{self.label}' on {self.package}: {self.minutes:g} min"
               + (f", target {self.target:g} fps" if self.target else ""))
        props = self.snapshot("getprop", "getprop | grep -E 'ro.build.display.id|ro.build.version|ro.product.model|"
                                         "ro.hardware|ro.soc|ro.board'")
        model = re.search(r"\[ro\.product\.model\]: \[([^\]]*)\]", props)
        self.gpu_steps = heatlog.gpu_steps_for_model(model.group(1) if model else None)
        th0 = self.snapshot("thermal-start", "dumpsys thermalservice")
        start_th = thermal.parse_thermalservice(th0)
        self.severe_c = thermal.skin_severe_threshold(start_th)
        self.thresholds0 = start_th.get("thresholds") or None
        if self.severe_c is None:
            self.warn_once("severe", "no skin SEVERE threshold in dumpsys thermalservice: headroom column stays empty")
        self.snapshot("battery-start", "dumpsys battery")
        try:
            context0 = parse_context(self.snapshot("context-start", CONTEXT_SCRIPT))
        except AdbError as e:
            s.warn(f"start snapshot context failed: {e}")
            context0 = {}
        self.snapshot("meminfo-start", f"dumpsys meminfo {quote(self.package)}")
        pkg = self.snapshot("package", f"dumpsys package {quote(self.package)} | grep -E 'userId=|appId=|versionName|versionCode'")
        m = re.search(r"(?:userId|appId)=(\d+)", pkg)
        self.uid = int(m.group(1)) if m else None
        if self.uid is None:
            self.warn_once("uid", f"{self.package} is not installed, or its user id could not be read")
        if not self.layer:
            self.layer = self.find_layer()
        run_meta = dict(self.meta, label=self.label, package=self.package, layer=self.layer, minutes=self.minutes,
                        target_fps=self.target, refresh_hz=self.refresh, started=time.strftime("%Y-%m-%d %H:%M:%S"),
                        start_context=context0)
        with open(os.path.join(self.out, "run.json"), "w", encoding="utf-8") as fh:
            json.dump(run_meta, fh, indent=2)
        try:
            self.adb.shell("dumpsys SurfaceFlinger --timestats -clear -enable", label="timestats.enable")
        except AdbError as e:
            s.warn(f"timestats could not be enabled: {e}")
        frames_fh = open(os.path.join(self.out, "frames.csv"), "w", newline="", encoding="utf-8")
        writer = csv.writer(frames_fh)
        writer.writerow(["present_ns", "interval_ms", "t_s"])
        samples_fh = open(os.path.join(self.out, "samples.jsonl"), "w", encoding="utf-8")
        self._overruns_fh = open(os.path.join(self.out, "overruns.jsonl"), "w", encoding="utf-8")
        threads = [threading.Thread(target=self._frames_loop, args=(writer,), name="frames", daemon=True),
                   threading.Thread(target=self._sample_loop, args=(samples_fh,), name="samples", daemon=True)]
        if self.use_logcat:
            threads.append(threading.Thread(target=self._logcat_loop, name="logcat", daemon=True))
        for t in threads:
            t.start()
        end = time.time() + self.minutes * 60
        stopped_by_user = False
        try:
            next_progress = time.time() + self.progress_s
            clamp_at = self.start_wall + CLAMP_SNAPSHOT_S
            stats_at = self.start_wall + TIMESTATS_EVERY_S
            while time.time() < end:
                time.sleep(0.5)
                if time.time() >= stats_at:
                    stats_at += TIMESTATS_EVERY_S
                    self._timestats(f"timestats-{round((time.time() - self.start_wall) / 60):02d}min")
                if clamp_at and time.time() >= clamp_at:
                    clamp_at = 0
                    self._clamp_snapshots()
                frames_fh.flush()
                if time.time() >= next_progress:
                    next_progress += self.progress_s
                    self._progress()
        except KeyboardInterrupt:
            stopped_by_user = True
            s.warn("stopped by Ctrl-C: summarising what was captured")
        self.stop.set()
        if self.logcat_proc is not None:
            try:
                self.logcat_proc.terminate()  # unblocks the logcat thread's readline
            except OSError:
                pass
        for t in threads:
            t.join(timeout=10)
        frames_fh.close()
        samples_fh.close()
        self._overruns_fh.close()
        for name, cmd in (("thermal-end", "dumpsys thermalservice"), ("battery-end", "dumpsys battery"),
                          ("meminfo-end", f"dumpsys meminfo {quote(self.package)}"),
                          ("dropbox", "dumpsys dropbox 2>&1 | tail -n 60"),
                          # why Android ended the game's processes, if it did (FPS 07, section 3, gap 8)
                          ("exit-info", f"dumpsys activity exit-info {quote(self.package)} 2>&1 | head -n 80"),
                          ("timestats-end", "dumpsys SurfaceFlinger --timestats -dump"),
                          ("timestats-disable", "dumpsys SurfaceFlinger --timestats -disable")):
            try:
                self.snapshot(name, cmd)
            except AdbError as e:
                s.warn(f"end snapshot {name} failed: {e}")
        try:
            context1 = parse_context(self.snapshot("context-end", CONTEXT_SCRIPT))
        except AdbError as e:
            s.warn(f"end snapshot context failed: {e}")
            context1 = {}
        run_meta["end_context"] = context1
        with open(os.path.join(self.out, "run.json"), "w", encoding="utf-8") as fh:
            json.dump(run_meta, fh, indent=2)
        summary = summarise_dir(self.out, extra={"overruns": self.overruns, "warnings": self.warnings,
                                                 "refresh_changes": self.refresh_changes,
                                                 "stopped_by_user": stopped_by_user})
        s.artifact("bench summary", os.path.join(self.out, "summary.md"))
        return summary

    def _timestats(self, name: str) -> None:
        try:
            self.snapshot(name, "dumpsys SurfaceFlinger --timestats -dump")
        except AdbError as e:
            self.s.warn(f"snapshot {name} failed: {e}")

    def _clamp_snapshots(self) -> None:
        """FPS 07, section 3, gap 6: who holds the clocks a minute in (a policy clamp shows here, not in heat)."""
        for name, cmd in CLAMP_SNAPSHOTS:
            try:
                self.snapshot(name, cmd)
            except AdbError as e:
                self.s.warn(f"snapshot {name} failed: {e}")

    def _progress(self) -> None:
        recent = [iv for t, iv in self.frames[-int(self.progress_s * 130):]]
        f = stats.frame_stats(recent, self.target, self.refresh)
        smp = self.samples[-1] if self.samples else {}
        cpu = smp.get("cpu_mhz") or {}
        cpu_s = "/".join(f"{v / 1000:.2f}" for v in cpu.values()) if cpu else "?"

        def v(key):                          # a value not read prints "?", never "None"
            x = smp.get(key)
            return "?" if x is None else x
        lvl, lvl_mhz = smp.get("gpu_heat_level"), smp.get("gpu_heat_cap_mhz")
        gpu_cap = ("" if lvl is None else
                   f" (heat cap level {lvl}" + (f", {lvl_mhz} MHz" if lvl_mhz else "") + ")")
        elapsed = (time.time() - self.start_wall) / 60
        self.s.info(
            f"t={elapsed:5.1f} min | fps med {f.get('median_fps', '-')} | 1% low {f.get('low1_fps', '-')} | "
            f"stutters {f.get('stutters', '-')} | skin {v('skin_c')} C | headroom {v('headroom_approx')}"
            + (f" | screen fps {self.screen_fps(self.progress_s)}" if self.screen else "")
            + f" | CPU {cpu_s} GHz | GPU {v('gpu_mhz')} MHz{gpu_cap} | {v('power_w')} W"
            + (f" | events {dict(self.relevant)}" if self.relevant else ""))
        self.s.record("bench.progress", minute=round(elapsed, 2), frames=f, sample=smp, events=dict(self.relevant),
                      screen_fps=self.screen_fps(self.progress_s))


def _read_jsonl(path: str) -> List[Dict]:
    out = []
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            for ln in fh:
                ln = ln.strip()
                if ln:
                    try:
                        out.append(json.loads(ln))
                    except ValueError:
                        pass
    return out


SAMPLE_COLUMNS = ("t", "skin_c", "cpu_c", "gpu_c", "soc_c", "battery_c", "thermal_status", "siop_level", "headroom_approx",
                  "gpu_mhz", "gpu_busy_pct", "gpu_heat_level", "gpu_heat_cap_mhz", "gpu_user_level",
                  "battery_level", "charging", "external_power", "power_w", "mem_available_mib", "swap_used_mib")


def write_samples_csv(samples: List[Dict], path: str) -> None:
    """Flattens samples.jsonl into one CSV row per sample, with a cpu_<policy>_mhz column per CPU cluster."""
    policies = sorted({p for smp in samples for p in (smp.get("cpu_mhz") or {})})
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(list(SAMPLE_COLUMNS) + [f"cpu_{p}_mhz" for p in policies])
        for smp in samples:
            cpu = smp.get("cpu_mhz") or {}
            w.writerow([("" if smp.get(c) is None else smp.get(c)) for c in SAMPLE_COLUMNS]
                       + [cpu.get(p, "") for p in policies])


TIMESTATS_EVERY_S = 300   # FPS 07, section 2: cumulative, so dump every 5 minutes and subtract
TIMESTATS_LATE_MS = 38    # its buckets are 2 ms wide from 34 to 50 ms: 38 is the first edge past 37.5 ms


def parse_timestats(text: str) -> List[Dict]:
    """'dumpsys SurfaceFlinger --timestats -dump': per layer, totalFrames, averageFPS and the presentToPresent
    histogram ({lower edge ms: frames}). A cross-check of the frame data, not the verdict (FPS 07, section 2)."""
    out = []
    for block in re.split(r"^\s*layerName = ", text, flags=re.M)[1:]:
        name = block.splitlines()[0].strip()
        lay: Dict = {"layer": name, "package": None, "total_frames": None, "average_fps": None, "present_to_present": {}}
        m = re.search(r"^\s*packageName = (\S*)", block, re.M)
        lay["package"] = m.group(1) if m else None
        m = re.search(r"^\s*totalFrames = (\d+)", block, re.M)
        lay["total_frames"] = int(m.group(1)) if m else None
        m = re.search(r"^\s*averageFPS = ([\d.]+)", block, re.M)
        lay["average_fps"] = float(m.group(1)) if m else None
        m = re.search(r"presentToPresent histogram is as below:\s*\n([^\n]*)", block)
        if m:
            lay["present_to_present"] = {int(a): int(b) for a, b in re.findall(r"(\d+)ms=(\d+)", m.group(1))}
        out.append(lay)
    return out


def timestats_summary(text: str, package: str, layer: Optional[str]) -> Dict:
    """The measured layer's timestats over the run: frames, average fps and the share of presents 38 ms or longer."""
    lays = parse_timestats(text)
    pick = [x for x in lays if layer and (x["layer"] == layer or layer in x["layer"] or x["layer"] in layer)]
    pick = pick or [x for x in lays if x["package"] == package or package in x["layer"]]
    if not pick:
        return {}
    lay = max(pick, key=lambda x: x["total_frames"] or 0)
    hist = lay["present_to_present"]
    n = sum(hist.values())
    late = sum(v for k, v in hist.items() if k >= TIMESTATS_LATE_MS)
    return {"layer": lay["layer"], "total_frames": lay["total_frames"], "average_fps": lay["average_fps"],
            "presents": n, "over_38ms_pct": round(100.0 * late / n, 2) if n else None}


def ceilings(samples: List[Dict]) -> Dict:
    """FPS 07, section 3, gap 3: the time to the first ceiling drop (a cap under CAP_FREE of its top clock) and
    each ceiling at minutes 2, 10, 20 and 30 as a per cent of its top clock, from the samples' caps_mhz."""
    with_caps = [s for s in samples if s.get("caps_mhz")]
    if not with_caps:
        return {}
    first = next((s for s in with_caps if any(c < CAP_FREE * t for c, t in s["caps_mhz"].values() if t)), None)
    at = {}
    for m in (2, 10, 20, 30):
        near = [s for s in with_caps if abs(s["t"] - m * 60) <= 30]
        if near:
            s = min(near, key=lambda x: abs(x["t"] - m * 60))
            at[str(m)] = {k: round(100.0 * c / t) for k, (c, t) in sorted(s["caps_mhz"].items()) if t}
    return {"first_ceiling_drop_s": round(first["t"]) if first else None, "ceiling_pct_at_min": at}


def status_changes(samples: List[Dict]) -> List[List[int]]:
    """FPS 07, section 3, gap 3: each thermal-status change as [seconds, new status], the first sample's included."""
    out: List[List[int]] = []
    for s in samples:
        st = s.get("thermal_status")
        if st is not None and (not out or out[-1][1] != st):
            out.append([round(s["t"]), st])
    return out


def classify(floor: Dict, thermal: Dict, events: Dict, samples: List[Dict]) -> List[Dict]:
    """FPS 07, section 7: the likely cause of a run whose floor verdict is FAIL, from the data a bench run holds.
    Pacing, a menu-induced clock cap and a cache warm-up need the game's own log: section 7 says what to read."""
    if "fail" not in ((floor or {}).get("result"), (floor or {}).get("judged_result")):
        return []
    out: List[Dict] = []
    st = [s for s in samples if s.get("thermal_status") is not None]
    first_st = st[0]["thermal_status"] if st else None
    if first_st is not None and first_st >= 2:
        out.append({"cause": "hot start", "why": f"thermal status {first_st} at the first sample",
                    "next": "void: cool the phone until the start check passes; never test back to back"})
    drop = thermal.get("first_ceiling_drop_s")
    if drop is not None and drop <= 60 and first_st == 0:
        at = [s.get("thermal_status") for s in st if abs(s["t"] - drop) <= 5]
        if not at or max(at) == 0:
            out.append({"cause": "policy clamp", "why": f"a ceiling under {CAP_FREE:.0%} of its top at {drop} s, "
                        "thermal status 0", "next": "not a settings problem: report 02"})
    mins = [m for m in floor.get("minutes", []) if m.get("late_pct") is not None]
    if (thermal.get("thermal_status_max") or 0) > (first_st or 0) and len(mins) >= 6:
        early = sum(m["late_pct"] for m in mins[:3]) / 3
        late = sum(m["late_pct"] for m in mins[-3:]) / 3
        if late > early + 1:
            out.append({"cause": "heat", "why": f"thermal status rose to {thermal['thermal_status_max']}; late "
                        f"frames {early:.1f}% in the first judged minutes, {late:.1f}% in the last",
                        "next": "cut the cost per frame, then the cooler arm"})
    low_mem = thermal.get("mem_available_min_mib")
    if events.get("kill") or (low_mem is not None and low_mem < LOW_MEM_MIB):
        why = [f"{events['kill']} low-memory or phantom kill(s) of the game"] if events.get("kill") else []
        if low_mem is not None and low_mem < LOW_MEM_MIB:
            why.append(f"MemAvailable fell to {low_mem} MiB")
        out.append({"cause": "memory", "why": "; ".join(why), "next": "report 06; the run is void for frame rate"})
    return out


def read_overruns(out_dir: str) -> int:
    """The frame-window overruns a capture counted: overruns.jsonl's lines, else an older summary.json's count."""
    path = os.path.join(out_dir, "overruns.jsonl")
    if os.path.isfile(path):
        return len(_read_jsonl(path))
    try:
        with open(os.path.join(out_dir, "summary.json"), encoding="utf-8") as fh:
            return int(json.load(fh).get("overruns") or 0)
    except (OSError, ValueError, AttributeError, TypeError):
        return 0


# The files a capture writes into its run folder: none of them is the app's own log
KIT_FILES = {"frames.csv", "samples.jsonl", "samples.csv", "events.jsonl", "overruns.jsonl", "run.json",
             "summary.json", "summary.md"}


def frame_steps(out_dir: str) -> Dict:
    """The frame step's step-downs a run took, from the app's own log in its run folder (FPS 07, section 3, gap 7).

    The app's log is Banana Native's Share log, copied into the run folder: the first file there, by name, that
    `heat log` reads as a runner log (an `[nxlaunch]` or `[dm]` line; logcat.txt last). A step-down is a
    `frame step: hold A → B` line that raised the hold by itself (heatlog.own_steps). Its time is the game's clock
    from the newest `[longframe]` line before it, so the minutes count from the game's start, not the capture's.
    Returns {"app_log": file name or None, "steps": count or None, "first_step_min": minutes or None}; with no app
    log, steps is None, never 0."""
    out: Dict = {"app_log": None, "steps": None, "first_step_min": None}
    try:
        names = sorted(os.listdir(out_dir), key=lambda n: (n == "logcat.txt", n))
    except OSError:
        return out
    for name in names:
        path = os.path.join(out_dir, name)
        if name in KIT_FILES or not os.path.isfile(path):
            continue
        try:
            with open(path, "rb") as fh:
                parsed = heatlog.parse(heatlog.decode(fh.read()))
        except OSError:
            continue
        if not parsed["runner_log"]:
            continue
        steps = heatlog.own_steps(parsed.get("holds", []))
        out.update(app_log=name, steps=len(steps))
        if steps and steps[0]["at_s"] is not None:
            out["first_step_min"] = round(steps[0]["at_s"] / 60.0, 1)
        return out
    return out


def format_frame_steps(fs: Optional[Dict]) -> str:
    """One run's step-downs in words: "no app log", "0", or "2, the first at 7.3 min" ("at ? min" when no
    `[longframe]` line came before it)."""
    if not fs or fs.get("steps") is None:
        return "no app log"
    if not fs["steps"]:
        return "0"
    first = fs.get("first_step_min")
    return f"{fs['steps']}, the first at {first:g} min" if first is not None else f"{fs['steps']}, the first at ? min"


def summarise_dir(out_dir: str, extra: Optional[Dict] = None) -> Dict:
    """(Re)computes summary.json and summary.md from a run folder's files."""
    with open(os.path.join(out_dir, "run.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    times, ivs = [], []
    with open(os.path.join(out_dir, "frames.csv"), encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            ivs.append(float(row["interval_ms"]))
            times.append(float(row["t_s"]))
    target, refresh = meta.get("target_fps"), meta.get("refresh_hz") or 120.0
    frames = stats.frame_stats(ivs, target, refresh)
    minutes = stats.per_minute(times, ivs)
    samples = _read_jsonl(os.path.join(out_dir, "samples.jsonl"))
    write_samples_csv(samples, os.path.join(out_dir, "samples.csv"))
    events = _read_jsonl(os.path.join(out_dir, "events.jsonl"))
    rel = collections.Counter(e["kind"] for e in events if e.get("relevant"))
    allk = collections.Counter(e["kind"] for e in events)

    def series(key):
        return [s[key] for s in samples if s.get(key) is not None]

    on_battery = [s["power_w"] for s in samples if s.get("power_w") is not None
                  and not s.get("charging") and not s.get("external_power")]
    gpu = [(s["t"], s["gpu_mhz"]) for s in samples if s.get("gpu_mhz")]
    gpu_fail = None
    m1 = [v for t, v in gpu if t <= 60]
    m20 = [v for t, v in gpu if 19 * 60 <= t <= 21 * 60]
    if m1 and m20:
        gpu_fail = (sum(m20) / len(m20)) < 0.5 * (sum(m1) / len(m1))
    # The GPU's heat cap as a level (0 is the top clock), where adb reads thermal_pwrlevel and not the clock
    levels = [(s["t"], s["gpu_heat_level"]) for s in samples if s.get("gpu_heat_level") is not None]
    level_caps = [s["gpu_heat_cap_mhz"] for s in samples if s.get("gpu_heat_cap_mhz")]
    th = {
        "skin_start_c": series("skin_c")[0] if series("skin_c") else None,
        "skin_end_c": series("skin_c")[-1] if series("skin_c") else None,
        "skin_max_c": max(series("skin_c")) if series("skin_c") else None,
        "headroom_max": max(series("headroom_approx")) if series("headroom_approx") else None,
        "thermal_status_max": max(series("thermal_status")) if series("thermal_status") else None,
        "gpu_mhz_first_min": round(sum(m1) / len(m1)) if m1 else None,
        "gpu_mhz_min20": round(sum(m20) / len(m20)) if m20 else None,
        "gpu_fail": gpu_fail,
        "gpu_heat_level_max": max(v for _, v in levels) if levels else None,
        "gpu_heat_capped_pct": round(100.0 * sum(1 for _, v in levels if v > 0) / len(levels)) if levels else None,
        "gpu_heat_level_first_min": max((v for t, v in levels if t <= 60), default=None),
        "gpu_heat_cap_mhz_min": min(level_caps) if level_caps else None,
        # watts only from samples on the battery alone: with a cable in, current_now is the battery's net
        # current, a plausible wrong number (FPS 07, section 3, gap 5)
        "power_w_avg": stats._r(sum(on_battery) / len(on_battery), 2) if on_battery else None,
        "power_samples_skipped": len(series("power_w")) - len(on_battery),
    }
    th.update(ceilings(samples))
    th["thermal_status_changes"] = status_changes(samples)
    mem = series("mem_available_mib")
    th["mem_available_min_mib"] = min(mem) if mem else None
    swap = series("swap_used_mib")
    th["swap_used_max_mib"] = max(swap) if swap else None
    if th["power_w_avg"] and frames.get("avg_fps"):
        th["fps_per_watt"] = stats._r(frames["avg_fps"] / th["power_w_avg"], 2)
    summary = {"run": meta, "frames": frames, "per_minute": minutes, "sustained_ratio": stats.sustained_ratio(minutes),
               "thermal": th, "events": dict(rel), "events_all": dict(allk)}
    summary.update(extra or {})
    if "overruns" not in (extra or {}):
        # `f7 report`: the capture's overrun count, from the run folder, so a verdict voided by lost frames stays
        # void (D7.43). overruns.jsonl holds one line an overrun (since 8 Dec 2026); an older folder has only the
        # count its capture wrote into summary.json.
        summary["overruns"] = read_overruns(out_dir)
    summary["verdict"] = stats.verdict(summary, target)
    # the floor is judged against --floor when it differs from the cap (a 30 cap judged as a 20 floor, FPS 07 gap 2)
    floor_fps = meta.get("floor_fps") or target
    summary["floor"] = stats.floor_test(times, ivs, floor_fps, refresh, overruns=int(summary.get("overruns") or 0),
                                        charging=any(s.get("charging") or s.get("external_power") for s in samples),
                                        warm_start=meta.get("start_void"))
    # a run that starts at thermal status 2 or more is void (STATE.md, "Decisions already made"; FPS 07 gap 4)
    st0 = next((smp.get("thermal_status") for smp in samples if smp.get("thermal_status") is not None), None)
    if st0 is not None and st0 >= 2 and summary["floor"].get("result") != "void":
        summary["floor"]["judged_result"] = summary["floor"]["result"]
        summary["floor"]["result"] = "void"
        summary["floor"]["reasons"].append(f"the run started at thermal status {st0} (2 or more voids a run)")
    ts_path = os.path.join(out_dir, "snapshots", "timestats-end.txt")
    if os.path.exists(ts_path):
        with open(ts_path, encoding="utf-8", errors="replace") as fh:
            summary["timestats"] = timestats_summary(fh.read(), meta.get("package") or "", meta.get("layer"))
    summary["causes"] = classify(summary["floor"], th, dict(rel), samples)
    summary["frame_steps"] = frame_steps(out_dir)
    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)
    with open(os.path.join(out_dir, "summary.md"), "w", encoding="utf-8") as fh:
        fh.write(render_md(summary))
    return summary


def _context_text(c: Optional[Dict]) -> str:
    if not c:
        return "not read"
    parts = [f"brightness {c['screen_brightness'] if c.get('screen_brightness') is not None else '?'}"
             + {True: " (adaptive on)", False: " (adaptive off)"}.get(c.get("adaptive_brightness"), "")]
    parts.append(f"sys.siop.level {c['siop_level'] if c.get('siop_level') is not None else '?'}")
    return ", ".join(parts)


def _start_text(st: Dict) -> str:
    bits = []
    for key, label, fmt in (("thermal_status", "thermal status", "{}"), ("headroom", "headroom", "{:.2f}"),
                            ("battery_c", "battery", "{:.1f} C"), ("minutes_waited", "waited", "{:g} min")):
        if st.get(key) is not None:
            bits.append(f"{label} " + fmt.format(st[key]))
    return ", ".join(bits) or "read nothing"


def render_md(sm: Dict) -> str:
    r, f, th = sm["run"], sm["frames"], sm["thermal"]
    v = sm["verdict"]
    lines = [
        f"# Bench: {r.get('label')} ({r.get('package')})",
        "",
        f"- Started {r.get('started')}, planned {r.get('minutes')} min, target {r.get('target_fps') or '-'} fps, "
        + (f"floor judged at {r['floor_fps']:g} fps, " if r.get("floor_fps") else "")
        + f"display {r.get('refresh_hz')} Hz",
        f"- Layer: `{r.get('layer')}`",
        f"- Manifest: {r.get('manifest') or '-'}; variant: {r.get('variant') or '-'}",
    ]
    if r.get("start_context") is not None or r.get("end_context") is not None:
        lines.append(f"- Screen and Samsung's heat level: start {_context_text(r.get('start_context'))}; "
                     f"end {_context_text(r.get('end_context'))}")
    if r.get("start_check"):
        lines.append(f"- Start check: {_start_text(r['start_check'])}")
    if r.get("start_void"):
        lines.append(f"- **This run started warm and does not count:** {r['start_void']}")
    lines += [
        "",
        f"**Floor (late-frame test): {(sm.get('floor') or {}).get('result', 'void').upper()}.** "
        + "; ".join((sm.get("floor") or {}).get("reasons", [])) + ".",
        "",
    ]
    ts = sm.get("timestats") or {}
    if ts.get("presents"):
        lines += [f"Second source (SurfaceFlinger timestats, layer `{ts['layer']}`): {ts['total_frames']} frames, "
                  f"{ts['average_fps']} fps average, {ts['over_38ms_pct']}% of presents 38 ms or longer "
                  "(a cross-check; its buckets do not sit on 37.5 ms).", ""]
    rc = sm.get("refresh_changes") or []
    if len(rc) > 1:
        lines += ["Refresh rate changed during the run: " + ", ".join(f"{hz:g} Hz at {t:g} s" for t, hz in rc)
                  + " (a cap must divide the rate the display runs at).", ""]
    if sm.get("causes"):
        lines += ["Likely cause (FPS 07, section 7): " + "; ".join(
            f"**{c['cause']}** ({c['why']}; next: {c['next']})" for c in sm["causes"]) + ".", ""]
    elif (sm.get("floor") or {}).get("result") == "fail":
        lines += ["Likely cause: none the kit can tell; read the game's log against FPS 07, section 7 "
                  "(pacing, a menu clock cap, a cache warm-up).", ""]
    lines += [
        f"Old verdict (median and 1% low, too loose for a floor): {'PASS' if v['pass'] else 'FAIL'}. " + " ".join(v["reasons"]),
        "",
        "| Metric | Value |",
        "|---|---|",
    ]
    for k in ("frames", "seconds", "median_fps", "avg_fps", "low1_fps", "low01_fps", "frametime_p99_ms",
              "frametime_stdev_ms", "on_pace_pct", "stutters", "stutters_per_min", "gaps_over_1s"):
        if k in f:
            lines.append(f"| {k} | {f[k]} |")
    lines.append(f"| sustained_ratio (last/first fifth) | {sm.get('sustained_ratio')} |")
    for k, val in th.items():
        lines.append(f"| {k} | {val} |")
    lines += ["", f"Log events concerning the game: {sm.get('events') or 'none'}",
              f"All highlighted log events: {sm.get('events_all') or 'none'}"]
    if sm.get("overruns"):
        lines.append(f"Frame window overruns (frames lost between polls): {sm['overruns']}")
    fs = sm.get("frame_steps")
    if fs is not None:
        lines.append(f"Frame step-downs the game took by itself: {format_frame_steps(fs)}"
                     + (f" (from {fs['app_log']}, minutes on the game's clock)" if fs.get("app_log") else
                        " (copy the game's Share log into the run folder and run 'f7 report' again)"))
    if sm.get("warnings"):
        lines.append(f"Warnings: {', '.join(sm['warnings'])}")
    if sm.get("per_minute"):
        late = {m["minute"]: m for m in (sm.get("floor") or {}).get("minutes", [])}
        fl = sm.get("floor") or {}
        if fl.get("late_pct_95") and fl["late_pct_95"][0] is not None:
            lo, hi = fl["late_pct_95"]
            lines += ["", f"Late frames {fl.get('late_pct')}% (95% interval {lo}–{hi}%) in {fl.get('late_events')} "
                          "late event(s): runs of late frames, as one step-up fails a strict minute on its own."]
        lines += ["", "| Minute | Median fps | 1% low | Late frames | Late events | Over 66.7 ms |",
                  "|---|---|---|---|---|---|"]
        lines += [f"| {m['minute']} | {m['median_fps']} | {m['low1_fps']} | "
                  f"{str(late[m['minute']]['late_pct']) + '%' if m['minute'] in late else '(left out)'} | "
                  f"{late[m['minute']].get('late_events', '') if m['minute'] in late else ''} | "
                  f"{late[m['minute']]['over_66_7'] if m['minute'] in late else ''} |" for m in sm["per_minute"]]
    return "\n".join(lines) + "\n"

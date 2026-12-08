"""No-root benchmark capture over adb: frame times, temperatures, clocks, power and log events.

While a game runs on the phone, this polls SurfaceFlinger for the game layer's present times
(dumpsys SurfaceFlinger --latency), samples thermal, battery, CPU, GPU and power readouts every few
seconds, and follows logcat for crashes, kills, ANRs, GPU faults, thermal changes and the
back ends' own log lines. Everything is written as it arrives, so a crash or Ctrl-C keeps the data:

  frames.csv      present time (ns), interval (ms), seconds from start
  samples.jsonl   one line per sample: skin/CPU/GPU/battery temperature, approximate thermal
                  headroom, thermal status, CPU clocks and their caps (scaling_max_freq), the GPU clock,
                  busy share and thermal level, battery power (from current_now, or from dumpsys
                  battery's "current now" where adb may not read the file, as on the Fold 7)
  events.jsonl    highlighted log lines with their kind and whether they concern the game
  logcat.txt      the full log of the run (main, system, crash and events buffers)
  snapshots/      dumpsys and getprop outputs at the start and the end, and the screen brightness and
                  Samsung's heat manager level (sys.siop.level) at both, which also go into run.json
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

from . import log, stats, thermal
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
SAMPLE_SCRIPT = (
    "echo @@THERMAL; dumpsys thermalservice 2>&1; "
    "echo @@BATTERY; dumpsys battery 2>&1; "
    "echo @@CPU; for p in /sys/devices/system/cpu/cpufreq/policy*; do "
    "echo \"$p $(cat $p/scaling_cur_freq 2>&1) $(cat $p/scaling_max_freq 2>&1)\"; done; "
    "echo @@GPU; cat /sys/class/kgsl/kgsl-3d0/gpuclk 2>&1; cat /sys/class/kgsl/kgsl-3d0/gpu_busy_percentage 2>&1; "
    "echo @@GPULEVEL; cat /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel 2>&1; "
    "echo @@POWER; cat /sys/class/power_supply/battery/current_now 2>&1; cat /sys/class/power_supply/battery/voltage_now 2>&1; "
    "echo @@PS; ps -A -o PID,UID,NAME 2>&1"
)


# Read at the start and the end of a run: they change its heat without being heat (report 12: the screen is about
# 0.9 to 1.5 W between 200 nits and the manual maximum), and the audit of 3 Dec 2026 found no run recorded them.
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
                 start_thresholds: Optional[Dict] = None) -> Dict:
    sec = _sections(text)
    th = thermal.parse_thermalservice(sec.get("THERMAL", ""))
    bat = thermal.parse_battery(sec.get("BATTERY", ""))
    cpu, caps = {}, {}
    for ln in sec.get("CPU", "").splitlines():
        # "<policy path> <scaling_cur_freq> <scaling_max_freq>"; a file adb may not read prints an error instead
        parts = ln.split(None, 2)
        if len(parts) >= 2 and parts[1].isdigit():
            name = os.path.basename(parts[0])
            cpu[name] = int(parts[1]) // 1000  # MHz
            if len(parts) == 3 and parts[2].strip().isdigit():
                caps[name] = int(parts[2]) // 1000
    gpu_lines = [ln for ln in sec.get("GPU", "").splitlines() if ln.strip()]
    gpu_hz = _int(gpu_lines[0]) if gpu_lines else None
    gpu_busy = _int(gpu_lines[1].replace("%", "")) if len(gpu_lines) > 1 else None
    level_lines = [ln for ln in sec.get("GPULEVEL", "").splitlines() if ln.strip()]
    gpu_level = _int(level_lines[0]) if level_lines else None
    pw = [ln for ln in sec.get("POWER", "").splitlines() if ln.strip()]
    cur = _int(pw[0]) if pw else None
    volt = _int(pw[1]) if len(pw) > 1 else None
    power_from = "current_now" if cur is not None and volt is not None else None
    if power_from is None and bat.get("current_now") is not None and bat.get("voltage_mv"):
        # the Fold 7 refuses the battery files to adb (4 Dec 2026); its battery service prints the current
        cur, volt, power_from = bat["current_now"], bat["voltage_mv"], "dumpsys battery"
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
        "cpu_mhz": cpu, "cpu_cap_mhz": caps, "gpu_mhz": round(gpu_hz / 1e6) if gpu_hz and gpu_hz > 1e5 else gpu_hz,
        "gpu_busy_pct": gpu_busy, "gpu_thermal_level": gpu_level,
        "battery_level": bat.get("level"), "charging": bat.get("charging"), "plugged": bat.get("plugged"),
        "power_w": thermal.power_watts(cur, volt), "power_from": power_from, "_pids": sorted(pids),
        "_gpu_readable": gpu_hz is not None or gpu_level is not None, "_power_readable": power_from is not None,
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
        self.warnings: List[str] = []
        self.overruns = 0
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
            if period and abs(1e9 / period - self.refresh) > 2 and "refresh" not in self.warnings:
                self.warn_once("refresh", f"display runs at {1e9 / period:.1f} Hz, not {self.refresh:g} Hz: "
                                          "caps should divide the real rate")
            new = [t for t in ts if last_ts is None or t > last_ts]
            if last_ts is not None and ts and ts[0] > last_ts and len(ts) >= 120:
                self.overruns += 1  # the 128-frame window moved past us: an unknown number of frames lost
                self.s.debug("frame window overrun: polling slower than the layer's 128-frame history")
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
                if idle_polls == 10:
                    scr = self.screen_fps(10)
                    if scr is not None and scr < 1:
                        why = "the whole screen is static too, so the game is not drawing (menu, launcher, paused or loading)"
                    elif scr is not None:
                        why = (f"but the screen is updating at about {scr:g} fps, so another layer is drawing "
                               "(an overlay, or the game moved to a new surface)")
                    else:
                        why = "the game is paused, loading, or its surface changed"
                    self.s.warn(f"no new frames on the measured layer for about 10 s: {why}; looking for the layer again")
                    self.s.record("bench.idle", layer=self.layer, screen_fps=scr)
                    try:
                        self.layer = self.find_layer()
                        last_ts = None
                    except AdbError as e:
                        self.s.warn(str(e))
            self.stop.wait(max(0.05, self.poll_s - (time.monotonic() - t_poll)))

    def _sample_loop(self, fh) -> None:
        while not self.stop.is_set():
            try:
                text = self.adb.shell(SAMPLE_SCRIPT, timeout=30, label="sample")
                smp = parse_sample(text, self.severe_c, self.uid, self.thresholds0)
                smp["t"] = round(time.time() - self.start_wall, 1)
                self.pids.update(smp.pop("_pids"))
                if not smp.pop("_gpu_readable"):
                    self.warn_once("gpu", "neither the GPU clock nor its thermal level is readable on this firmware "
                                          "(kgsl sysfs denied): GPU columns stay empty")
                if not smp.pop("_power_readable"):
                    self.warn_once("power", "battery current is not readable (neither current_now nor dumpsys "
                                            "battery's 'current now'): power columns stay empty")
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
        self.snapshot("getprop", "getprop | grep -E 'ro.build.display.id|ro.build.version|ro.product.model|"
                                 "ro.hardware|ro.soc|ro.board'")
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
        frames_fh = open(os.path.join(self.out, "frames.csv"), "w", newline="", encoding="utf-8")
        writer = csv.writer(frames_fh)
        writer.writerow(["present_ns", "interval_ms", "t_s"])
        samples_fh = open(os.path.join(self.out, "samples.jsonl"), "w", encoding="utf-8")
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
            while time.time() < end:
                time.sleep(0.5)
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
        for name, cmd in (("thermal-end", "dumpsys thermalservice"), ("battery-end", "dumpsys battery"),
                          ("meminfo-end", f"dumpsys meminfo {quote(self.package)}"),
                          ("dropbox", "dumpsys dropbox 2>&1 | tail -n 60")):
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
                                                 "stopped_by_user": stopped_by_user})
        s.artifact("bench summary", os.path.join(self.out, "summary.md"))
        return summary

    def _progress(self) -> None:
        recent = [iv for t, iv in self.frames[-int(self.progress_s * 130):]]
        f = stats.frame_stats(recent, self.target, self.refresh)
        smp = self.samples[-1] if self.samples else {}
        cpu = smp.get("cpu_mhz") or {}
        cpu_s = "/".join(f"{v / 1000:.2f}" for v in cpu.values()) if cpu else "?"
        caps = smp.get("cpu_cap_mhz") or {}
        if caps:
            cpu_s += " (caps " + "/".join(f"{v / 1000:.2f}" for v in caps.values()) + ")"

        def v(key):                          # a value not read prints "?", never "None"
            x = smp.get(key)
            return "?" if x is None else x
        elapsed = (time.time() - self.start_wall) / 60
        self.s.info(
            f"t={elapsed:5.1f} min | fps med {f.get('median_fps', '-')} | 1% low {f.get('low1_fps', '-')} | "
            f"stutters {f.get('stutters', '-')} | skin {v('skin_c')} C | headroom {v('headroom_approx')}"
            + (f" | screen fps {self.screen_fps(self.progress_s)}" if self.screen else "")
            + f" | CPU {cpu_s} GHz | GPU {v('gpu_mhz')} MHz"
            + (f" (thermal level {smp['gpu_thermal_level']})" if smp.get("gpu_thermal_level") is not None else "")
            + f" | {v('power_w')} W"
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


SAMPLE_COLUMNS = ("t", "skin_c", "cpu_c", "gpu_c", "soc_c", "battery_c", "thermal_status", "headroom_approx",
                  "gpu_mhz", "gpu_busy_pct", "gpu_thermal_level", "battery_level", "charging", "plugged", "power_w",
                  "power_from")


def write_samples_csv(samples: List[Dict], path: str) -> None:
    """Flattens samples.jsonl into one CSV row per sample, with a cpu_<policy>_mhz column per CPU cluster and,
    beside it, a cpu_<policy>_cap_mhz column with that cluster's cap (scaling_max_freq)."""
    policies = sorted({p for smp in samples for p in (smp.get("cpu_mhz") or {})})
    capped = sorted({p for smp in samples for p in (smp.get("cpu_cap_mhz") or {})})
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(list(SAMPLE_COLUMNS) + [f"cpu_{p}_mhz" for p in policies] + [f"cpu_{p}_cap_mhz" for p in capped])
        for smp in samples:
            cpu, caps = smp.get("cpu_mhz") or {}, smp.get("cpu_cap_mhz") or {}
            w.writerow([("" if smp.get(c) is None else smp.get(c)) for c in SAMPLE_COLUMNS]
                       + [cpu.get(p, "") for p in policies] + [caps.get(p, "") for p in capped])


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

    gpu = [(s["t"], s["gpu_mhz"]) for s in samples if s.get("gpu_mhz")]
    gpu_fail = None
    m1 = [v for t, v in gpu if t <= 60]
    m20 = [v for t, v in gpu if 19 * 60 <= t <= 21 * 60]
    if m1 and m20:
        gpu_fail = (sum(m20) / len(m20)) < 0.5 * (sum(m1) / len(m1))
    th = {
        "skin_start_c": series("skin_c")[0] if series("skin_c") else None,
        "skin_end_c": series("skin_c")[-1] if series("skin_c") else None,
        "skin_max_c": max(series("skin_c")) if series("skin_c") else None,
        "headroom_max": max(series("headroom_approx")) if series("headroom_approx") else None,
        "thermal_status_max": max(series("thermal_status")) if series("thermal_status") else None,
        "gpu_mhz_first_min": round(sum(m1) / len(m1)) if m1 else None,
        "gpu_mhz_min20": round(sum(m20) / len(m20)) if m20 else None,
        "gpu_fail": gpu_fail,
    }
    # Battery watts only mean the phone's draw with no cable feeding it: samples on a charger or a cable are left out.
    unplugged = [smp["power_w"] for smp in samples if smp.get("power_w") is not None and not smp.get("charging")
                 and not smp.get("plugged")]
    th["power_w_avg"] = stats._r(sum(unplugged) / len(unplugged), 2) if unplugged else None
    if len(unplugged) < len(series("power_w")):
        th["power_w_samples_left_out"] = len(series("power_w")) - len(unplugged)
    froms = {smp.get("power_from") for smp in samples if smp.get("power_from")}
    if froms:
        th["power_from"] = ", ".join(sorted(froms))
    policies = sorted({p for smp in samples for p in (smp.get("cpu_cap_mhz") or {})})
    if policies:
        th["cpu_cap_mhz_lowest"] = {p: min(smp["cpu_cap_mhz"][p] for smp in samples if p in (smp.get("cpu_cap_mhz") or {}))
                                    for p in policies}
    levels = series("gpu_thermal_level")
    if levels:
        th["gpu_thermal_level_max"] = max(levels)
    if th["power_w_avg"] and frames.get("avg_fps"):
        th["fps_per_watt"] = stats._r(frames["avg_fps"] / th["power_w_avg"], 2)
    summary = {"run": meta, "frames": frames, "per_minute": minutes, "sustained_ratio": stats.sustained_ratio(minutes),
               "thermal": th, "events": dict(rel), "events_all": dict(allk)}
    summary.update(extra or {})
    summary["verdict"] = stats.verdict(summary, target)
    summary["floor"] = stats.floor_test(times, ivs, target, refresh, overruns=int(summary.get("overruns") or 0),
                                        charging=any(s.get("charging") for s in samples),
                                        warm_start=meta.get("start_void"))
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
        f"display {r.get('refresh_hz')} Hz",
        f"- Layer: `{r.get('layer')}`",
        f"- Manifest: {r.get('manifest') or '-'}; variant: {r.get('variant') or '-'}",
        f"- Screen and Samsung's heat level: start {_context_text(r.get('start_context'))}; "
        f"end {_context_text(r.get('end_context'))}",
    ]
    if r.get("start_check"):
        lines.append(f"- Start check: {_start_text(r['start_check'])}")
    if r.get("start_void"):
        lines.append(f"- **This run started warm and does not count:** {r['start_void']}")
    lines += [
        "",
        f"**Floor (late-frame test): {(sm.get('floor') or {}).get('result', 'void').upper()}.** "
        + "; ".join((sm.get("floor") or {}).get("reasons", [])) + ".",
        "",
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
    if sm.get("warnings"):
        lines.append(f"Warnings: {', '.join(sm['warnings'])}")
    if sm.get("per_minute"):
        late = {m["minute"]: m for m in (sm.get("floor") or {}).get("minutes", [])}
        lines += ["", "| Minute | Median fps | 1% low | Late frames | Over 66.7 ms |", "|---|---|---|---|---|"]
        lines += [f"| {m['minute']} | {m['median_fps']} | {m['low1_fps']} | "
                  f"{str(late[m['minute']]['late_pct']) + '%' if m['minute'] in late else '(left out)'} | "
                  f"{late[m['minute']]['over_66_7'] if m['minute'] in late else ''} |" for m in sm["per_minute"]]
    return "\n".join(lines) + "\n"

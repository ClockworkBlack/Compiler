"""Wine diagnostics for GameNative: collect, read and watch the F7 Wine build's events.

The F7 Wine build (kit/wine) reports what Wine does not report by itself, one JSON object per
line: each process start and command line, image names it fixed or could not make, unhandled
exceptions, and signature checks that failed or took 50 ms or more. The lines go to
/storage/emulated/0/Download/F7/wine-events.log (or the file WINE_F7_EVENTLOG names) and to
logcat, where GameNative copies the game's output under the tag ProcessOutput, prefixed
"f7diag: ".

collect  pulls those files, GameNative's logcat lines and a little device context into a folder,
         with sign-in codes, tokens, account names and addresses taken out, and writes report.md.
analyze  reads such a folder, plus any Rockstar or Wine logs copied from the container, and says
         what happened and what to do next.
watch    prints the events and Wine's errors from logcat as they happen.
"""

from __future__ import annotations

import io
import json
import os
import re
import time
import zipfile
from typing import Dict, Iterable, List, Optional, Tuple

from . import log, runinfo
from .adb import quote

F7_PREFIX = "f7diag: "
SHARED_DIRS = ["/sdcard/Download/F7", "/sdcard/Download/GameNative"]
PULL_EXT = (".log", ".txt", ".jsonl", ".json")
PULL_MAX_BYTES = 50 * 1024 * 1024
LOGCAT_KEYWORDS = ("processoutput", "f7diag", "gamenative", "wine", "fex", "xserver", "rockstar", "steam", "proton")

# ── redaction ────────────────────────────────────────────────────────────────

_KEYED = re.compile(
    r"(?i)\b(auth_?code|login_?guid|access_?token|refresh_?token|id_?token|token|ticket|session_?ticket|"
    r"session_?key|password|passwd|cookie|authorization|signature|nickname|display_?name|user_?name|"
    r"e_?mail|rockstar_?id|account_?id|steam_?id)(\\?[\"']?\s*[:=]\s*\\?[\"']?)([^\"'\s&,;}\\<>]+)")
_BEARER = re.compile(r"(?i)\b(Bearer|Basic)\s+[A-Za-z0-9._~+/=\-]{8,}")
_JWT = re.compile(r"\beyJ[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]{5,}")
_STEAM_ID = re.compile(r"\b7656119\d{10}\b")
_STEAM_LINK = re.compile(r"https?://s\.team/\S+")
_BLOB = re.compile(r"(?<![A-Za-z0-9+/_\-])[A-Za-z0-9+/_\-]{80,}={0,2}")


def redact(text: str, secrets: Optional[List[str]] = None) -> str:
    """log.redact (e-mail, IP and MAC addresses, Wi-Fi and account names, serials, home path) plus
    what Rockstar, Steam and web sign-ins put in logs: codes, tokens, tickets, Steam IDs, sign-in
    links and account names."""
    text = log.redact(text, secrets)
    text = _STEAM_LINK.sub("<steam-sign-in-link>", text)
    text = _JWT.sub("<token>", text)
    text = _BEARER.sub(lambda m: m.group(1) + " <token>", text)
    text = _KEYED.sub(lambda m: m.group(1) + m.group(2) + "<redacted>", text)
    text = _STEAM_ID.sub("<steamid>", text)
    text = _BLOB.sub("<blob>", text)
    return text


# ── events ───────────────────────────────────────────────────────────────────

_DECODER = json.JSONDecoder()

def parse_event(line: str) -> Optional[Dict]:
    """The event in a line of the events file, a logcat line or a Wine log line, else None."""
    i = line.find(F7_PREFIX)
    text = (line[i + len(F7_PREFIX):] if i >= 0 else line).strip()
    if not text.startswith("{"):
        return None
    try:
        ev, _end = _DECODER.raw_decode(text)  # anything after the object is ignored
    except ValueError:
        return None
    if not isinstance(ev, dict) or "ev" not in ev or "pid" not in ev:
        return None
    return ev


def _event_key(ev: Dict) -> Tuple:
    return (ev.get("t"), ev.get("pid"), ev.get("tid"), ev.get("ev"), json.dumps(ev, sort_keys=True))


def events_from_texts(texts: Iterable[str]) -> List[Dict]:
    """Events from any number of texts, each once (the file and logcat hold the same lines)."""
    seen, out = set(), []
    for text in texts:
        for line in text.splitlines():
            ev = parse_event(line)
            if ev is None:
                continue
            key = _event_key(ev)
            if key in seen:
                continue
            seen.add(key)
            out.append(ev)
    out.sort(key=lambda e: (str(e.get("t", "")), e.get("pid", 0)))
    return out


_DETAIL_ORDER = ("reason", "file", "path", "target_pid", "ms", "result", "status", "code", "module", "offset",
                 "message", "pe_arch", "parent_pid", "image", "cmdline", "dll_overrides", "build", "app_file",
                 "app_cfg", "main_cfg", "env", "vars")


def describe_event(ev: Dict, width: int = 160) -> str:
    """One line for a person: time, program, event and the details that matter."""
    t = str(ev.get("t", ""))
    clock = t[11:19] if len(t) >= 19 else t
    head = f"{clock} {ev.get('exe', '?')}[{ev.get('pid', '?')}] {ev.get('ev', '?')}"
    parts = []
    for k in _DETAIL_ORDER:
        if k in ev and ev[k] not in ("", None):
            v = ev[k]
            if k == "result" and isinstance(v, str):
                v = f"{v} ({code_name(v)})" if code_name(v) else v
            if isinstance(v, dict):
                v = ",".join(f"{name}={value}" for name, value in v.items())
            parts.append(f"{k}={v}")
    line = head + (" " + " ".join(parts) if parts else "")
    return line if len(line) <= width else line[:width - 3] + "..."


_CODES = {
    0x00000000: "success",
    0x800B0100: "TRUST_E_NOSIGNATURE: no signature",
    0x80096010: "TRUST_E_BAD_DIGEST: the file does not match its signature",
    0x800B0109: "CERT_E_UNTRUSTEDROOT: root certificate not trusted",
    0x800B010A: "CERT_E_CHAINING: certificate chain could not be built",
    0x800B0101: "CERT_E_EXPIRED: certificate expired",
    0x800B010C: "CERT_E_REVOKED: certificate revoked",
    0x800B0004: "TRUST_E_SUBJECT_NOT_TRUSTED",
    0x800B0111: "TRUST_E_EXPLICIT_DISTRUST",
    0x80092003: "CRYPT_E_FILE_ERROR: the file could not be read",
    0x80092012: "CRYPT_E_NO_REVOCATION_CHECK",
    0x80092013: "CRYPT_E_REVOCATION_OFFLINE",
    0x80096019: "TRUST_E_BASIC_CONSTRAINTS",
    0xC000000E: "STATUS_NO_SUCH_DEVICE (error 433)",
    0xC0000023: "STATUS_BUFFER_TOO_SMALL",
    0xC0000022: "STATUS_ACCESS_DENIED",
    0xC0000008: "STATUS_INVALID_HANDLE",
    0xC000010A: "STATUS_PROCESS_IS_TERMINATING",
    0xC0000005: "access violation",
    0xC00000FD: "stack overflow",
    0xC000001D: "illegal instruction",
    0xC0000096: "privileged instruction",
    0xC0000409: "fail-fast (stack buffer overrun or a program's own fatal error)",
    0xC0000374: "heap corruption",
    0x80000003: "breakpoint",
    0xE06D7363: "unhandled C++ exception",
    0x80000100: "Wine: call to an unimplemented function",
}


def code_name(value) -> str:
    try:
        n = int(str(value), 16) if isinstance(value, str) else int(value)
    except ValueError:
        return ""
    return _CODES.get(n & 0xFFFFFFFF, "")


# ── reading logs ─────────────────────────────────────────────────────────────

def _kind(name: str) -> str:
    n = os.path.basename(name).lower()
    if "wine-events" in n or n.startswith("f7-wine-events"):
        return "events"
    if n.startswith("launcher") and n.endswith(".log"):
        return "launcher"
    if n.startswith("service_log"):
        return "service"
    if n.startswith("installer_log"):
        return "installer"
    if n.startswith("gameprocess_log"):
        return "gameprocess"
    if "logcat" in n:
        return "logcat"
    if "wine_debug" in n or n.endswith(".log") or n.endswith(".txt"):
        return "wine"
    return "other"


def read_inputs(paths: List[str]) -> List[Tuple[str, str, str]]:
    """(name, kind, text) for every text file under the paths: files, folders or zip files."""
    out = []

    def add(name: str, data: bytes) -> None:
        if not name.lower().endswith(PULL_EXT + (".md",)) or name.lower().endswith("report.md"):
            return
        out.append((name, _kind(name), data.decode("utf-8", errors="replace")))

    for p in paths:
        if os.path.isdir(p):
            for root, _dirs, files in os.walk(p):
                for f in sorted(files):
                    fp = os.path.join(root, f)
                    with open(fp, "rb") as fh:
                        add(os.path.relpath(fp, p), fh.read())
        elif zipfile.is_zipfile(p):
            with zipfile.ZipFile(p) as zf:
                for info in zf.infolist():
                    if not info.is_dir() and info.file_size <= PULL_MAX_BYTES:
                        add(info.filename, zf.read(info))
        elif os.path.isfile(p):
            with open(p, "rb") as fh:
                add(os.path.basename(p), fh.read())
        else:
            raise FileNotFoundError(f"no such file or folder: {p}")
    return out


def _finding(level: str, title: str, detail: str = "", next_step: str = "") -> Dict:
    return {"level": level, "title": title, "detail": detail, "next": next_step}


_NOTABLE = re.compile(r"(?i)\b(error|fail(ed|ure)?|timed out|exception|unable|denied|crash)")


def _forward_finding(exe, importer, forward, why) -> Dict:
    """A forwarded export with no target. For ICU 68 this is the .NET start-up abort (exit code 3)."""
    forward = str(forward or "")
    importer = str(importer or "")
    target = forward.split(".")[0]
    who = f" in {exe}" if exe else ""
    if re.match(r"(?i)icu(uc|in|dt)\d+$", target):
        return _finding(
            "error", f"{os.path.basename(importer.replace(chr(92), '/'))} forwards to {target}.dll, which is not there{who}",
            f"Forward {forward} ({why}). Wine's icu.dll only forwards to ICU 68 (icuuc68.dll, icuin68.dll, with their data "
            "in icudt68.dll); this Wine package has no such libraries. A self-contained .NET 5 to 9 program loads "
            "icu.dll, fails at its first ICU call and stops with exit code 3.",
            "Use F7 Wine 7030 or later (its package has ICU 68, and its loader leaves icu.dll out when they are "
            "missing), or GameNative F7 with patch 0079, which sets DOTNET_SYSTEM_GLOBALIZATION_USENLS=1. By hand: "
            "the game's menu > Edit container > Environment > +, DOTNET_SYSTEM_GLOBALIZATION_USENLS = 1.")
    return _finding("error", f"A forwarded export found no target{who}: {forward}",
                    f"Used by {importer} ({why}). The library that should hold it is missing from the prefix.")


def _notable_lines(text: str, limit: int = 25) -> List[str]:
    seen, out = set(), []
    for line in text.splitlines():
        s = line.strip()
        if not s or not _NOTABLE.search(s):
            continue
        key = re.sub(r"^\[[^\]]*\]\s*", "", s)  # without the time stamp
        key = re.sub(r"\d+", "#", key)
        if key in seen:
            continue
        seen.add(key)
        out.append(s if len(s) <= 220 else s[:217] + "...")
        if len(out) >= limit:
            break
    return out


def analyze(inputs: List[Tuple[str, str, str]]) -> Dict:
    """Findings, most serious first, and the event timeline."""
    findings: List[Dict] = []
    by_kind: Dict[str, List[Tuple[str, str]]] = {}
    for name, kind, text in inputs:
        by_kind.setdefault(kind, []).append((name, text))
    events = events_from_texts(text for _name, _kind_, text in inputs)

    def joined(kind: str) -> str:
        return "\n".join(t for _n, t in by_kind.get(kind, []))

    # The F7 build itself
    starts = [e for e in events if e.get("ev") == "process.start"]
    if events:
        procs = sorted({f"{e.get('exe')}[{e.get('pid')}]" for e in events})
        build = next((e.get("build") for e in starts if e.get("build")), "")
        findings.append(_finding("ok", f"The F7 Wine build is running: {len(events)} events from {len(procs)} processes",
                                 (f"Wine build {build}. " if build else "") + "Processes: " + ", ".join(procs[:12])
                                 + (" ..." if len(procs) > 12 else "")))
        if any(e.get("ev") == "f7diag.limit_reached" for e in events):
            findings.append(_finding("info", "A process hit the limit of 1000 events; later ones were not written"))
    elif inputs:
        findings.append(_finding(
            "warn", "No F7 events in these files",
            "Either the container still runs another Wine version, or the events went somewhere not collected.",
            "In GameNative, open the game's container settings and check that Wine version is "
            "proton-11.0-2-arm64ec-7001. Run collect again right after the problem, so logcat still has it."))

    # How each program runs: its code type, FEX settings and run variables (F7 Wine patch 0025)
    for f in runinfo.findings(events, (text for _n, _k, text in inputs)):
        findings.append(_finding(f["level"], f["title"], f["detail"]))

    # Image names (the Rockstar service's check of the launcher)
    fixed = [e for e in events if e.get("ev") == "image_name.drive_case_fixed"]
    failed = [e for e in events if e.get("ev") == "image_name.failed"]
    if fixed:
        e = fixed[0]
        findings.append(_finding(
            "ok", f"The lowercase drive letter fix was used ({len(fixed)} time(s))",
            f"{e.get('exe')} asked for the native image name of process {e.get('target_pid')}, "
            f"started as {e.get('path')}; Wine returned it instead of error 433."))
    for e in failed[:5]:
        findings.append(_finding(
            "warn", f"{e.get('exe')} could not get the image name of process {e.get('target_pid')}: {e.get('reason')}",
            f"{e.get('path') or '(no path)'}; status {e.get('status')} {code_name(e.get('status', ''))}".strip()))

    # Signature checks
    verifies = [e for e in events if e.get("ev") == "verify"]
    for e in verifies:
        result = str(e.get("result", ""))
        if code_name(result) != "success":
            findings.append(_finding(
                "error", f"Signature check failed in {e.get('exe')}: {result} {code_name(result)}".strip(),
                f"File {e.get('file') or '(not a file check)'}, {e.get('ms')} ms."))
    slow = [e for e in verifies if isinstance(e.get("ms"), int) and e["ms"] >= 250]
    if slow:
        worst = max(slow, key=lambda e: e["ms"])
        findings.append(_finding(
            "warn", f"Slow signature check: {worst['ms']} ms in {worst.get('exe')}",
            f"File {worst.get('file')}. Rockstar's launcher waits 0.5 s for its service's first reply, and the "
            "service checks the launcher's signature before it answers."))
    elif verifies:
        findings.append(_finding("ok", f"Signature checks that took 50 ms or more: {len(verifies)}, the slowest "
                                       f"{max(e.get('ms', 0) for e in verifies)} ms"))

    # Crashes
    for e in [e for e in events if e.get("ev") == "exception.unhandled"][:8]:
        where = f"{e.get('module')}+{e.get('offset')}" if e.get("module") else str(e.get("address"))
        findings.append(_finding(
            "error", f"Unhandled exception in {e.get('exe')}[{e.get('pid')}]: {e.get('message') or e.get('code')}",
            f"Code {e.get('code')} ({code_name(e.get('code', ''))}) at {where}, thread {e.get('fault_tid')}."))

    # Forwarded exports that found no target (F7 Wine patch 0026), and the same from Wine's own error line
    # (any Wine): a library that loads and then fails at the first call.
    forward_fails = [e for e in events if e.get("ev") == "dll.forward_fail"]
    seen_forwards = set()
    for e in forward_fails:
        key = (str(e.get("importer", "")).lower(), str(e.get("forward", "")).split(".")[0].lower())
        if key in seen_forwards:
            continue
        seen_forwards.add(key)
        findings.append(_forward_finding(e.get("exe"), e.get("importer"), e.get("forward"), e.get("why")))
    all_text = "\n".join(t for _n, _k, t in inputs)
    for m in re.finditer(r"find_forwarded_export (module|function) not found for forward '([^']+)' used by L\"([^\"]+)\"",
                         all_text):
        importer = m.group(3).replace("\\\\", "\\")
        key = (importer.lower(), m.group(2).split(".")[0].lower())
        if key in seen_forwards:
            continue
        seen_forwards.add(key)
        findings.append(_forward_finding(None, importer, m.group(2), m.group(1) + " not found"))
    hidden = [e for e in events if e.get("ev") == "dll.icu_hidden"]
    if hidden:
        e = hidden[0]
        findings.append(_finding(
            "info", f"Wine left icu.dll out for {len({h.get('pid') for h in hidden})} process(es): {e.get('missing')} is missing",
            "icu.dll only forwards to ICU 68; without it the program gets 'not found' for icu.dll and a .NET program "
            "uses Windows' own NLS functions. Nothing to fix for .NET; a program that needs ICU itself needs the "
            "libraries (F7 Wine 7030's package has them; a prefix made by an older Wine may not)."))

    # Rockstar's launcher, service and installer logs
    launcher = joined("launcher")
    if launcher:
        if re.search(r"Handshake received from service|Received response from service", launcher):
            findings.append(_finding("ok", "The launcher's service answered the handshake"))
        if "Handshake with service timed out" in launcher:
            findings.append(_finding(
                "error", "The launcher's handshake with its service timed out",
                "The service did not answer within 0.5 s of the launcher connecting.",
                "With the F7 build, the events show what the service did then: look for verify and image_name "
                "events from RockstarService.exe at that time."))
        if "Failed to connect to the Rockstar Games Library Service" in launcher:
            findings.append(_finding("error", "The launcher gave up on its service (Failed to connect to the "
                                              "Rockstar Games Library Service)"))
        if "allocation failure" in launcher:
            findings.append(_finding("warn", "The service reported an allocation failure to the launcher"))
    service = joined("service")
    if service:
        n433 = service.count("Last error: 433")
        if n433:
            findings.append(_finding(
                "error", f"Rockstar's service failed to read the launcher's image name {n433} time(s) (error 433)",
                "This is the Wine behaviour the F7 build changes (QueryFullProcessImageNameW with a lowercase "
                "drive letter).",
                "If these lines are from a run with the F7 build, the container was not using it: check its "
                "Wine version." if not fixed else "The same files also show the fix working: these 433 lines "
                                                  "are probably from an earlier run."))
        n_unhandled = service.count("Unhandled message")
        if n_unhandled:
            findings.append(_finding("warn", f"Rockstar's service logged 'Unhandled message' {n_unhandled} time(s)"))
    installer = joined("installer")
    for m in re.finditer(r"App launched: (.+?) with args: (\S*).*?Exit code: (-?\d+)", installer, re.S):
        code = int(m.group(3))
        if code:
            findings.append(_finding("error", f"{os.path.basename(m.group(1))} {m.group(2)} ended with {code} "
                                              f"({code_name(code & 0xFFFFFFFF) or hex(code & 0xFFFFFFFF)})"))
    gameprocess = joined("gameprocess")
    if gameprocess:
        if re.search(r"(?i)\bgta5\.exe", gameprocess):
            findings.append(_finding("ok", "GTA5.exe was started"))
        elif re.search(r"(?i)launcher\.exe", gameprocess):
            findings.append(_finding("info", "Steam's process log shows the Rockstar launcher but no GTA5.exe"))

    # Wine's own output (logcat or wine_debug.log)
    wine_text = joined("wine") + "\n" + joined("logcat")
    stubs = sorted(set(re.findall(r"unimplemented function (\S+?)(?:,| called|\s|$)", wine_text)))
    for s in stubs[:10]:
        findings.append(_finding("error", f"A program called a function Wine does not have: {s}"))
    crashes = sorted(set(re.findall(r"wine: Unhandled [^\n]{0,160}", wine_text)))
    for c in crashes[:5]:
        findings.append(_finding("error", c.strip()))
    errs: Dict[str, int] = {}
    for m in re.finditer(r"\berr:([\w]+):([\w]+)", wine_text):
        k = f"err:{m.group(1)}:{m.group(2)}"
        errs[k] = errs.get(k, 0) + 1
    if errs:
        top = sorted(errs.items(), key=lambda kv: -kv[1])[:8]
        findings.append(_finding("info", "Wine error lines by source", ", ".join(f"{k} x{v}" for k, v in top)))

    rank = {"error": 0, "warn": 1, "info": 2, "ok": 3}
    findings.sort(key=lambda f: rank.get(f["level"], 9))
    return {
        "inputs": [{"name": n, "kind": k, "bytes": len(t)} for n, k, t in inputs],
        "findings": findings,
        "events": events,
        "launcher_lines": _notable_lines(launcher),
        "service_lines": _notable_lines(service),
    }


def format_report(rep: Dict) -> str:
    marks = {"error": "[error]", "warn": "[warn] ", "info": "[info] ", "ok": "[ok]   "}
    lines = ["# Wine diagnostics", "", f"Read {len(rep['inputs'])} file(s): "
             + ", ".join(f"{i['name']} ({i['kind']})" for i in rep["inputs"][:20]), "", "## Findings", ""]
    if not rep["findings"]:
        lines.append("Nothing to report: no events and no known messages in these files.")
    for f in rep["findings"]:
        lines.append(f"- {marks.get(f['level'], f['level'])} {f['title']}")
        if f["detail"]:
            lines.append(f"  {f['detail']}")
        if f["next"]:
            lines.append(f"  Next: {f['next']}")
    events = rep["events"]
    if events:
        lines += ["", f"## Events ({len(events)})", "", "Times are UTC.", "", "```"]
        lines += [describe_event(e) for e in events[:400]]
        if len(events) > 400:
            lines.append(f"... {len(events) - 400} more")
        lines.append("```")
    for key, title in (("launcher_lines", "launcher.log: lines with errors"),
                       ("service_lines", "service_log.txt: lines with errors")):
        if rep.get(key):
            lines += ["", f"## {title}", "", "```"] + rep[key] + ["```"]
    return "\n".join(lines) + "\n"


# ── the phone ────────────────────────────────────────────────────────────────

def _keep_logcat_line(line: str, pids: List[str]) -> bool:
    low = line.lower()
    if any(k in low for k in LOGCAT_KEYWORDS):
        return True
    cols = line.split()
    return len(cols) > 3 and cols[2] in pids


def collect(adb, out_dir: str, gn_package: str = "app.gamenative", extra_dirs: Optional[List[str]] = None) -> Dict:
    """Pulls the events and logs into out_dir (redacted), and writes report.md there."""
    session = log.get()
    adb.ensure_device()
    os.makedirs(out_dir, exist_ok=True)
    files: List[str] = []
    for remote_dir in SHARED_DIRS + list(extra_dirs or []):
        listing = adb.shell(f"find {quote(remote_dir)} -maxdepth 2 -type f -size -51200k 2>/dev/null",
                            label="winediag.find")
        for remote in [ln.strip() for ln in listing.splitlines() if ln.strip()]:
            if not remote.lower().endswith(PULL_EXT):
                continue
            rel = remote.lstrip("/").replace("/", os.sep)
            local = os.path.join(out_dir, "device", rel)
            os.makedirs(os.path.dirname(local), exist_ok=True)
            adb.pull(remote, local)
            if os.path.exists(local):
                files.append(local)

    pids = adb.shell(f"pidof {quote(gn_package)}", label="winediag.pidof").split()
    logcat = adb.run(["logcat", "-d", "-v", "threadtime"], timeout=120, check=False, label="adb.logcat")
    kept = [ln for ln in logcat.splitlines() if _keep_logcat_line(ln, pids)]
    crash = adb.run(["logcat", "-d", "-b", "crash", "-v", "threadtime"], timeout=60, check=False,
                    label="adb.logcat.crash")
    kept_crash = [ln for ln in crash.splitlines() if _keep_logcat_line(ln, pids)]
    for name, lines in (("logcat-gamenative.txt", kept), ("logcat-crash.txt", kept_crash)):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + ("\n" if lines else ""))
        files.append(path)

    props = {k: adb.shell(f"getprop {k}", label="winediag.getprop").strip()
             for k in ("ro.product.model", "ro.build.version.release", "ro.build.version.sdk")}
    version = ""
    for ln in adb.shell(f"dumpsys package {quote(gn_package)}", label="winediag.dumpsys").splitlines():
        if "versionName=" in ln:
            version = ln.split("versionName=", 1)[1].strip()
            break
    device = os.path.join(out_dir, "device.txt")
    with open(device, "w", encoding="utf-8") as fh:
        fh.write(f"collected: {time.strftime('%Y-%m-%d %H:%M:%S %z')}\n")
        for k, v in props.items():
            fh.write(f"{k}: {v}\n")
        fh.write(f"{gn_package} versionName: {version or 'not installed?'}\n")
        fh.write(f"logcat lines kept: {len(kept)} of {len(logcat.splitlines())}\n")
    files.append(device)

    for path in files:  # nothing leaves this folder unredacted
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(redact(text, session.secrets))

    rep = analyze(read_inputs([out_dir]))
    report = os.path.join(out_dir, "report.md")
    with open(report, "w", encoding="utf-8") as fh:
        fh.write(format_report(rep))
    session.artifact("winediag", out_dir)
    return {"dir": out_dir, "files": files, "report": report, "findings": rep["findings"]}


def zip_folder(folder: str, out_path: str) -> str:
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _dirs, files in os.walk(folder):
            for f in sorted(files):
                p = os.path.join(root, f)
                zf.write(p, os.path.relpath(p, os.path.dirname(os.path.normpath(folder))))
    return out_path


_WINE_LINE = re.compile(r"(\berr:|wine: |Unhandled|unimplemented function|FEX.*(error|fault))", re.I)


def watch_lines(lines: Iterable[str], out: io.TextIOBase, keep: Optional[io.TextIOBase] = None) -> int:
    """Prints events and Wine errors from logcat lines as they come; returns how many it printed."""
    shown = 0
    for line in lines:
        ev = parse_event(line)
        if ev is not None:
            out.write(describe_event(ev) + "\n")
        elif "ProcessOutput" in line and _WINE_LINE.search(line):
            text = line.split("ProcessOutput", 1)[1].lstrip(": ").strip()
            out.write("wine " + redact(text)[:200] + "\n")
        else:
            continue
        shown += 1
        out.flush()
        if keep is not None:
            keep.write(redact(line.rstrip("\n")) + "\n")
            keep.flush()
    return shown

"""Session logging for every kit command.

Each run of a command gets its own folder (default ~/.f7kit/logs/<time>-<command>-<id>/, or
$F7_LOG_DIR) holding:

  session.json   what ran, on what, when, and how it ended (status, exit code, counts)
  actions.jsonl  one JSON line per action and event: every adb call with its arguments,
                 duration, exit code and output size; every file written; every warning
  console.log    the same run as readable text, including debug lines not shown on screen
  errors.log     full tracebacks and failing command output
  raw/           raw outputs kept for troubleshooting (always kept for failed calls)

'f7 logs' lists sessions and 'f7 bundle' zips them with personal details redacted, ready to
attach to an issue or hand to an AI for troubleshooting.
"""

from __future__ import annotations

import contextlib
import datetime as _dt
import json
import os
import platform
import re
import sys
import threading
import time
import traceback
import uuid
import zipfile
from typing import Dict, Iterator, List, Optional

from . import __version__

LEVELS = {"debug": 10, "info": 20, "warn": 30, "error": 40}
TEXT_EXT = (".txt", ".log", ".jsonl", ".json", ".md", ".csv", ".ini", ".xml")


def default_root() -> str:
    return os.environ.get("F7_LOG_DIR") or os.path.join(os.path.expanduser("~"), ".f7kit", "logs")


def _now() -> str:
    return _dt.datetime.now().astimezone().isoformat(timespec="milliseconds")


class Session:
    """A log for one command run. Thread-safe: the bench writes from several threads."""

    current: Optional["Session"] = None

    def __init__(self, command: str, argv: Optional[List[str]] = None, root: Optional[str] = None,
                 verbose: bool = False, quiet: bool = False, enabled: bool = True):
        self.command = command
        self.verbose = verbose
        self.quiet = quiet
        self.enabled = enabled
        self.counts = {"actions": 0, "failed_actions": 0, "warnings": 0, "errors": 0}
        self.secrets: List[str] = []  # exact strings to redact in bundles (device serials)
        self._lock = threading.Lock()
        self._seq = 0
        self._raw_seq = 0
        self.started = time.time()
        stamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        self.id = f"{stamp}-{re.sub(r'[^a-z0-9]+', '-', command.lower())}-{uuid.uuid4().hex[:6]}"
        self.dir = os.path.join(root or default_root(), self.id)
        self.meta: Dict = {
            "id": self.id,
            "command": command,
            "argv": argv or sys.argv[1:],
            "started": _now(),
            "kit_version": __version__,
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "cwd": os.getcwd(),
            "log_dir": self.dir,
        }
        if enabled:
            os.makedirs(os.path.join(self.dir, "raw"), exist_ok=True)
            self._actions = open(os.path.join(self.dir, "actions.jsonl"), "a", encoding="utf-8")
            self._console = open(os.path.join(self.dir, "console.log"), "a", encoding="utf-8")
            self._errors = open(os.path.join(self.dir, "errors.log"), "a", encoding="utf-8")
            self._write_meta()
        Session.current = self

    # ── writing ──────────────────────────────────────────────────────────────

    def _write_meta(self) -> None:
        with open(os.path.join(self.dir, "session.json"), "w", encoding="utf-8") as fh:
            json.dump(self.meta, fh, indent=2)

    def record(self, rtype: str, **fields) -> None:
        if not self.enabled or self._actions.closed:
            return  # logging must never break a command
        with self._lock:
            self._seq += 1
            rec = {"t": _now(), "seq": self._seq, "type": rtype}
            rec.update(fields)
            self._actions.write(json.dumps(rec, default=str) + "\n")
            self._actions.flush()

    def log(self, level: str, msg: str, **fields) -> None:
        stamp = _dt.datetime.now().strftime("%H:%M:%S.%f")[:-3]
        line = f"[{stamp}] {level.upper():5} {msg}"
        if level == "warn":
            self.counts["warnings"] += 1
        elif level == "error":
            self.counts["errors"] += 1
        show = (LEVELS[level] >= LEVELS["warn"]) or (not self.quiet and (level != "debug" or self.verbose))
        if show:
            print(line if (self.verbose or level != "info") else msg, file=sys.stderr if level != "info" else sys.stdout)
        if self.enabled and not self._console.closed:
            with self._lock:
                self._console.write(line + "\n")
                self._console.flush()
        self.record("log", level=level, msg=msg, **fields)

    def debug(self, msg: str, **f) -> None:
        self.log("debug", msg, **f)

    def info(self, msg: str, **f) -> None:
        self.log("info", msg, **f)

    def warn(self, msg: str, **f) -> None:
        self.log("warn", msg, **f)

    def error(self, msg: str, **f) -> None:
        self.log("error", msg, **f)

    def exception(self, exc: BaseException, context: str = "") -> str:
        """Logs a traceback to errors.log and returns the path to show the user."""
        tb = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
        if self.enabled and not self._errors.closed:
            with self._lock:
                self._errors.write(f"--- {_now()} {context}\n{tb}\n")
                self._errors.flush()
        self.record("exception", context=context, error=repr(exc), traceback=tb)
        self.counts["errors"] += 1
        return os.path.join(self.dir, "errors.log")

    def raw(self, name: str, text: str, force: bool = True) -> Optional[str]:
        """Keeps a raw output for troubleshooting; returns its path relative to the session."""
        if not self.enabled or not (force or self.verbose):
            return None
        with self._lock:
            self._raw_seq += 1
            safe = re.sub(r"[^A-Za-z0-9._-]+", "_", name)[:60]
            rel = os.path.join("raw", f"{self._raw_seq:04d}-{safe}.txt")
        with open(os.path.join(self.dir, rel), "w", encoding="utf-8", errors="replace") as fh:
            fh.write(text)
        return rel

    def path(self, *parts: str) -> str:
        p = os.path.join(self.dir, *parts)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        return p

    def artifact(self, label: str, path: str) -> None:
        self.record("artifact", label=label, path=path)
        self.debug(f"wrote {label}: {path}")

    @contextlib.contextmanager
    def action(self, name: str, **fields) -> Iterator[Dict]:
        """Times an action; whatever the block puts in the yielded dict is logged with its end."""
        result: Dict = {}
        self.counts["actions"] += 1
        t0 = time.monotonic()
        self.record("action.start", action=name, **fields)
        try:
            yield result
        except BaseException as exc:
            self.counts["failed_actions"] += 1
            rec = dict(result)
            if rec.get("status", "ok") == "ok":
                rec["status"] = "error"
            rec.setdefault("error", repr(exc))
            self.record("action.end", action=name, ms=round((time.monotonic() - t0) * 1000, 1), **rec)
            raise
        status = result.pop("status", "ok")
        if status != "ok":
            self.counts["failed_actions"] += 1
        self.record("action.end", action=name, status=status, ms=round((time.monotonic() - t0) * 1000, 1), **result)

    def close(self, status: str = "ok", exit_code: int = 0) -> None:
        if not self.enabled:
            return
        self.meta.update(ended=_now(), seconds=round(time.time() - self.started, 1), status=status,
                         exit_code=exit_code, counts=self.counts,
                         secrets=sorted(set(self.secrets)))  # local only: bundle() redacts and drops these
        self._write_meta()
        self.record("session.end", status=status, exit_code=exit_code, counts=self.counts)
        for fh in (self._actions, self._console, self._errors):
            fh.close()
        if Session.current is self:
            Session.current = None
        if not self.quiet or status != "ok":
            print(f"Logs: {self.dir}", file=sys.stderr)


def get() -> Session:
    """The current session; a quiet throwaway one (no files) when none was opened."""
    return Session.current or Session("library", enabled=False, quiet=True)


# ── finding, redacting and bundling sessions ────────────────────────────────

def list_sessions(root: Optional[str] = None) -> List[Dict]:
    root = root or default_root()
    out = []
    if not os.path.isdir(root):
        return out
    for name in sorted(os.listdir(root)):
        meta_path = os.path.join(root, name, "session.json")
        if os.path.isfile(meta_path):
            try:
                with open(meta_path, encoding="utf-8") as fh:
                    meta = json.load(fh)
            except (OSError, ValueError):
                meta = {"id": name, "status": "unreadable"}
            meta["dir"] = os.path.join(root, name)
            out.append(meta)
    return out


_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
_IPV4 = re.compile(r"(?<![\w.\-/v])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?![\w.\-])")


def _ip_or_version(m: "re.Match") -> str:
    # Version strings look like addresses ("0.2.0.2", "1.4.1.0"): keep a match that starts with 0
    # or has only one-digit parts, redact the rest.
    parts = [int(x) for x in m.group(0).split(".")]
    if parts[0] == 0 or all(x < 10 for x in parts):
        return m.group(0)
    return "<ip>"
_MAC = re.compile(r"\b(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}\b")
_SSID = re.compile(r"(SSID[\"']?\s*[:=]\s*)(\"[^\"]*\"|[^\s,;]+)")
_ACCOUNT = re.compile(r"(Account\s*\{\s*name=)([^,}]+)")


def redact(text: str, secrets: Optional[List[str]] = None) -> str:
    """Removes personal details from logs: e-mail addresses, IP and MAC addresses, Wi-Fi names,
    account names, device serials and the home folder path."""
    for s in sorted(set(secrets or []), key=len, reverse=True):
        if s and len(s) >= 4:
            text = text.replace(s, "<serial>")
    home = os.path.expanduser("~")
    if home and home not in ("/", "~"):
        text = text.replace(home, "~")
    text = _EMAIL.sub("<email>", text)
    text = _MAC.sub("<mac>", text)
    text = _IPV4.sub(_ip_or_version, text)
    text = _SSID.sub(lambda m: m.group(1) + "<ssid>", text)
    text = _ACCOUNT.sub(lambda m: m.group(1) + "<account>", text)
    return text


def bundle(session_dirs: List[str], out_path: str, do_redact: bool = True) -> str:
    """Zips sessions for sharing; text files are redacted unless do_redact is False."""
    secrets: List[str] = []
    for d in session_dirs:
        try:
            with open(os.path.join(d, "session.json"), encoding="utf-8") as fh:
                secrets += json.load(fh).get("secrets", [])
        except (OSError, ValueError):
            pass
    listing = []
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for d in session_dirs:
            base = os.path.basename(os.path.normpath(d))
            for root, _dirs, files in os.walk(d):
                for f in sorted(files):
                    p = os.path.join(root, f)
                    arc = os.path.join(base, os.path.relpath(p, d))
                    if f.lower().endswith(TEXT_EXT):
                        with open(p, encoding="utf-8", errors="replace") as fh:
                            text = fh.read()
                        if f == "session.json":
                            try:
                                meta = json.loads(text)
                                meta.pop("secrets", None)
                                text = json.dumps(meta, indent=2)
                            except ValueError:
                                pass
                        zf.writestr(arc, redact(text, secrets) if do_redact else text)
                    else:
                        zf.write(p, arc)
                    listing.append(arc)
        note = [
            "# Fold7 Runtime Kit log bundle",
            "",
            f"Created {_now()} by kit {__version__}.",
            f"Redacted: {'yes (e-mail, IP and MAC addresses, Wi-Fi names, account names, serials, home path)' if do_redact else 'NO'}.",
            "Review the files before sharing: logcat can hold other app messages.",
            "",
            "Start with each session's session.json (status and counts), then errors.log, then",
            "actions.jsonl (every step, in order) and the bench summary.md if there is one.",
            "",
            "## Files",
            "",
        ] + [f"- {a}" for a in listing]
        zf.writestr("BUNDLE.md", "\n".join(note) + "\n")
    return out_path

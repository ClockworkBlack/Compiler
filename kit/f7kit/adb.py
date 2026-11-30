"""Thin adb wrapper. Every call is a read or an app launch; nothing here needs root.

Every call is logged to the current session (see log.py): the arguments, how long it took, the
exit code, how much it printed, the start of any error text, and, for failed calls (or all calls
with --verbose), the full output under raw/.
"""

from __future__ import annotations

import shlex
import shutil
import subprocess
from typing import List, Optional

from . import log


class AdbError(RuntimeError):
    pass


def _short(args: List[str], limit: int = 400) -> str:
    s = " ".join(args)
    return s if len(s) <= limit else s[:limit] + f"... ({len(s)} chars)"


class Adb:
    def __init__(self, serial: Optional[str] = None, adb_path: Optional[str] = None, timeout: float = 20.0):
        self.serial = serial
        self.adb_path = adb_path or shutil.which("adb") or "adb"
        self.timeout = timeout
        if serial:
            log.get().secrets.append(serial)

    def _base(self) -> List[str]:
        cmd = [self.adb_path]
        if self.serial:
            cmd += ["-s", self.serial]
        return cmd

    def run(self, args: List[str], timeout: Optional[float] = None, check: bool = True, label: str = "adb") -> str:
        s = log.get()
        with s.action(label, args=_short(args), timeout=timeout or self.timeout) as res:
            try:
                proc = subprocess.run(self._base() + args, capture_output=True, text=True, errors="replace",
                                      timeout=timeout or self.timeout)
            except FileNotFoundError as e:
                res["status"] = "error"
                res["error"] = "adb not found"
                raise AdbError("adb not found: install Android platform-tools and put adb on PATH "
                               "(or pass --adb /path/to/adb)") from e
            except subprocess.TimeoutExpired as e:
                res["status"] = "error"
                res["error"] = "timeout"
                s.raw(f"{label}-timeout", f"$ adb {' '.join(args)}\n(timed out after {timeout or self.timeout} s)\n")
                raise AdbError(f"adb timed out after {timeout or self.timeout} s: {_short(args, 160)}") from e
            res.update(rc=proc.returncode, out_bytes=len(proc.stdout), err=(proc.stderr or "").strip()[:300])
            failed = proc.returncode != 0
            if failed or s.verbose:
                res["raw"] = s.raw(label, f"$ adb {' '.join(args)}\n--- rc={proc.returncode}\n--- stdout\n"
                                          f"{proc.stdout}\n--- stderr\n{proc.stderr}\n", force=True)
            if failed:
                res["status"] = "error" if check else "nonzero"
            if failed and check:
                msg = (proc.stderr or proc.stdout).strip() or f"adb exited {proc.returncode}"
                if "unauthorized" in msg:
                    msg += " (unlock the phone and accept the USB debugging prompt)"
                elif "no devices" in msg or "not found" in msg:
                    msg += " (connect the phone with USB debugging on, or 'adb connect' for wireless debugging)"
                raise AdbError(msg)
            return proc.stdout

    def shell(self, command: str, timeout: Optional[float] = None, check: bool = False, label: str = "adb.shell") -> str:
        """Runs one command line in the phone's shell. Quote arguments with quote()."""
        return self.run(["shell", command], timeout=timeout, check=check, label=label)

    def devices(self) -> List[str]:
        out = self.run(["devices"], check=False, label="adb.devices")
        found = [ln.split()[0] for ln in out.splitlines()[1:] if ln.strip().endswith("device")]
        log.get().secrets.extend(found)
        return found

    def ensure_device(self) -> str:
        found = self.devices()
        if self.serial:
            if self.serial not in found:
                raise AdbError(f"device {self.serial} is not connected (connected: {len(found)})")
            return self.serial
        if not found:
            raise AdbError("no phone found: connect it with USB debugging on and accept the prompt, "
                           "or pair wireless debugging and run 'adb connect <ip:port>'")
        if len(found) > 1:
            raise AdbError(f"{len(found)} devices connected: pick one with --serial")
        self.serial = found[0]
        return self.serial

    def version(self) -> str:
        try:
            return self.run(["version"], check=False, label="adb.version").splitlines()[0].strip()
        except AdbError:
            return "unavailable"

    def push(self, local: str, remote: str) -> str:
        return self.run(["push", local, remote], timeout=900, label="adb.push")

    def pull(self, remote: str, local: str, check: bool = False) -> str:
        return self.run(["pull", remote, local], timeout=900, check=check, label="adb.pull")

    def install(self, apk: str) -> str:
        return self.run(["install", "-r", apk], timeout=900, label="adb.install")

    def popen(self, args: List[str]) -> subprocess.Popen:
        """Starts a long-running adb command (logcat) and returns the process."""
        log.get().record("action.start", action="adb.popen", args=_short(args))
        return subprocess.Popen(self._base() + args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, errors="replace", bufsize=1)


def quote(arg: str) -> str:
    """Quotes one argument for the phone's /system/bin/sh."""
    return shlex.quote(arg)


def join(args: List[str]) -> str:
    return " ".join(quote(a) for a in args)

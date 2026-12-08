"""winediag: reading the F7 Wine build's events and Rockstar's logs, redaction, collect and watch.

The logs here are made up for the tests; none comes from a real phone or account."""

import io
import json
import os
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout

import helpers  # noqa: F401  (puts kit/ on sys.path)

from f7kit import cli, winediag


def event(ev, pid=100, exe="RockstarService.exe", t="2026-12-02T10:00:00.100Z", **members):
    out = {"t": t, "pid": pid, "tid": pid + 4, "exe": exe, "src": "kernelbase", "ev": ev}
    out.update(members)
    return json.dumps(out, separators=(",", ":"))


START = event("process.start", pid=200, exe="Launcher.exe", parent_pid=150, machine="0x8664",
              build="wine-11.0-2", image="c:\\\\program files\\\\rockstar games\\\\launcher\\\\launcher.exe",
              dll_overrides="dxgi,d3d11=b")
FIXED = event("image_name.drive_case_fixed", t="2026-12-02T10:00:01.000Z", reason="lowercase_drive",
              target_pid=200, flags=1, path="c:\\\\program files\\\\rockstar games\\\\launcher\\\\launcher.exe",
              status="0x00000000")
VERIFY_FAST = event("verify", t="2026-12-02T10:00:01.050Z", src="wintrust",
                    file="C:\\\\Program Files\\\\Rockstar Games\\\\Launcher\\\\Launcher.exe", result="0x00000000",
                    ms=61, state_action=1, union_choice=1)
VERIFY_SLOW = event("verify", t="2026-12-02T10:00:01.050Z",
                    file="C:\\\\Program Files\\\\Rockstar Games\\\\Launcher\\\\Launcher.exe", result="0x00000000",
                    ms=420, state_action=1, union_choice=1)
CRASH = event("exception.unhandled", pid=300, exe="Launcher.exe", code="0xc0000005", flags="0x0",
              address="0000000140001234", module="libcef.dll", offset="0x1234", fault_tid=304,
              message="Unhandled page fault on read access to 0000000000000000 at address 0000000140001234")


def logcat_line(text, pid=4242):
    return f"12-02 10:00:01.123  {pid}  {pid + 9} I ProcessOutput: [PID:77][stderr] {text}"


class Folder:
    def __init__(self, files):
        self.dir = tempfile.mkdtemp(prefix="winediag-")
        for name, text in files.items():
            path = os.path.join(self.dir, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)

    def __enter__(self):
        return self.dir

    def __exit__(self, *exc):
        shutil.rmtree(self.dir, ignore_errors=True)


def levels(rep):
    return [(f["level"], f["title"]) for f in rep["findings"]]


class EventsTest(unittest.TestCase):
    def test_parse_from_file_logcat_and_wine_log(self):
        self.assertEqual(winediag.parse_event(START)["ev"], "process.start")
        self.assertEqual(winediag.parse_event(logcat_line("f7diag: " + FIXED))["target_pid"], 200)
        self.assertEqual(winediag.parse_event("0123:0124:f7diag: " + VERIFY_FAST)["ms"], 61)
        self.assertIsNone(winediag.parse_event(logcat_line("wine: something else")))
        self.assertIsNone(winediag.parse_event('{"not": "an event"}'))
        self.assertIsNone(winediag.parse_event("f7diag: {broken"))

    def test_the_same_event_in_two_places_counts_once(self):
        events = winediag.events_from_texts([START + "\n" + FIXED, logcat_line("f7diag: " + FIXED)])
        self.assertEqual([e["ev"] for e in events], ["process.start", "image_name.drive_case_fixed"])

    def test_describe_names_result_codes(self):
        bad = json.loads(VERIFY_FAST)
        bad["result"] = "0x800b0100"
        line = winediag.describe_event(bad)
        self.assertIn("RockstarService.exe[100] verify", line)
        self.assertIn("TRUST_E_NOSIGNATURE", line)
        self.assertTrue(line.startswith("10:00:01 "))


class RedactTest(unittest.TestCase):
    def test_sign_in_codes_tokens_and_ids_go(self):
        text = ("GET https://signin.example/cb?authCode=ABCDEF123456&loginGuid=0f0f-1e1e&state=1\n"
                '{"nickname":"SomePlayer","ticket":"deadbeefcafe","steamid":"76561198000000001"}\n'
                "Authorization: Bearer abcdefghijklmnopqrstuvwxyz0123456789\n"
                "token eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxIn0.c2lnbmF0dXJlc2lnbmF0dXJl\n"
                "open https://s.team/q/1/1234567890 on your phone\n"
                "blob " + "Ab3+" * 30 + "\n"
                "owner 76561198000000002 mail me@example.com from 192.168.1.20\n")
        out = winediag.redact(text)
        for secret in ("ABCDEF123456", "0f0f-1e1e", "SomePlayer", "deadbeefcafe", "76561198000000001",
                       "abcdefghijklmnopqrstuvwxyz0123456789", "eyJhbGci", "s.team/q", "Ab3+Ab3+",
                       "76561198000000002", "me@example.com", "192.168.1.20"):
            self.assertNotIn(secret, out, secret)
        self.assertIn("authCode=<redacted>", out)
        self.assertIn("state=1", out)

    def test_events_and_versions_survive(self):
        line = logcat_line("f7diag: " + START) + " service 1.0.110.3150 steamAppId=271590"
        out = winediag.redact(line)
        self.assertEqual(winediag.parse_event(out)["exe"], "Launcher.exe")
        self.assertIn("1.0.110.3150", out)
        self.assertIn("steamAppId=271590", out)


class AnalyzeTest(unittest.TestCase):
    def test_fixed_run(self):
        files = {
            "device/sdcard/Download/F7/wine-events.log": "\n".join([START, FIXED, VERIFY_FAST]) + "\n",
            "launcher.log": "[2026-12-02 10:00:01.200] [DISPLAY] [svc] Handshake received from service\n",
            "gameprocess_log.txt": "tracked c:\\program files\\rockstar games\\launcher\\launcher.exe\n"
                                   "tracked C:\\...\\GTA5.exe\n",
        }
        with Folder(files) as d:
            rep = winediag.analyze(winediag.read_inputs([d]))
        found = levels(rep)
        self.assertFalse([f for f in found if f[0] in ("error", "warn")], found)
        titles = " | ".join(t for _l, t in found)
        self.assertIn("The F7 Wine build is running: 3 events", titles)
        self.assertIn("lowercase drive letter fix was used", titles)
        self.assertIn("service answered the handshake", titles)
        self.assertIn("GTA5.exe was started", titles)
        self.assertEqual(len(rep["events"]), 3)

    def test_run_on_the_official_wine(self):
        files = {
            "service_log.txt": "[10:00:01] Last error: 433\n[10:00:01] Unhandled message\n"
                               "[10:00:02] Last error: 433\n[10:00:02] Unhandled message\n",
            "launcher.log": "[2026-12-02 10:00:01.600] [ERROR] [svc] Handshake with service timed out\n"
                            "[2026-12-02 10:00:40.000] Failed to connect to the Rockstar Games Library Service\n",
        }
        with Folder(files) as d:
            rep = winediag.analyze(winediag.read_inputs([d]))
        found = levels(rep)
        self.assertEqual(found[0][0], "error")
        titles = " | ".join(t for _l, t in found)
        self.assertIn("No F7 events", titles)
        self.assertIn("image name 2 time(s) (error 433)", titles)
        self.assertIn("handshake with its service timed out", titles)
        self.assertIn("Unhandled message' 2 time(s)", titles)
        report = winediag.format_report(rep)
        self.assertIn("## Findings", report)
        self.assertIn("launcher.log: lines with errors", report)

    def test_crash_slow_check_stub_and_installer(self):
        wine = ("0024:err:module:import_dll Library d3dx9_43.dll not found\n"
                "wine: Call from 00006FFFFFC0A1B4 to unimplemented function d3d10_1.dll.D3D10CreateDevice1, aborting\n"
                "wine: Unhandled page fault on read access to 0000000000000000 at address 0000000140001234\n")
        installer = ("App launched: C:\\Program Files\\Rockstar Games\\Launcher\\RockstarService.exe "
                     "with args: uninstall\nExit code: -1073741819\n")
        files = {"wine-events.log": "\n".join([START, VERIFY_SLOW, CRASH]) + "\n", "wine_debug.log": wine,
                 "installer_log.txt": installer}
        with Folder(files) as d:
            rep = winediag.analyze(winediag.read_inputs([d]))
        titles = " | ".join(t for _l, t in levels(rep))
        self.assertIn("Unhandled exception in Launcher.exe[300]", titles)
        self.assertIn("Slow signature check: 420 ms", titles)
        self.assertIn("d3d10_1.dll.D3D10CreateDevice1", titles)
        self.assertIn("RockstarService.exe uninstall ended with -1073741819 (access violation)", titles)
        self.assertIn("Wine error lines by source", titles)
        crash = [f for f in rep["findings"] if f["title"].startswith("Unhandled exception")][0]
        self.assertIn("libcef.dll+0x1234", crash["detail"])

    def test_enhanced_graphics_message_boxes_and_tso(self):
        # F7 Wine 7014's events for a GTA V Enhanced start (made up): the game on the preset, the launcher with TSO,
        # VKD3D-Proton's d3d12.dll, d3d12core.dll after it, and the fatal message box of the Mac report.
        game = dict(pid=500, exe="GTA5_Enhanced.exe")
        events = [
            event("process.start", t="2026-12-08T10:00:00.000Z", parent_pid=400, machine="0x8664", build="7014",
                  image="C:\\\\Program Files (x86)\\\\Steam\\\\steamapps\\\\common\\\\GTA V Enhanced\\\\GTA5_Enhanced.exe",
                  fex_tso="", vkd3d_fl="12_1", f7=14, **game),
            event("process.start", t="2026-12-08T09:59:00.000Z", pid=300, exe="Launcher.exe", fex_tso="1", f7=14),
            event("dll.load", t="2026-12-08T10:00:00.100Z", src="kernelbase", name="dxgi.dll", kind="native",
                  machine="0x8664", size=1, at_start=True, path="C:\\\\windows\\\\system32\\\\dxgi.dll", **game),
            event("dll.load", t="2026-12-08T10:00:01.000Z", name="d3d12.dll", kind="native", machine="0x8664", size=1,
                  at_start=False, path="C:\\\\windows\\\\system32\\\\d3d12.dll", **game),
            event("dll.load", t="2026-12-08T10:00:01.200Z", name="d3d12core.dll", kind="native", machine="0x8664",
                  size=1, at_start=False, path="C:\\\\windows\\\\system32\\\\d3d12core.dll", **game),
            event("msgbox.show", t="2026-12-08T10:00:02.000Z", src="user32", style="0x10", caption="Error",
                  text="ERR_GFX_D3D_NOD3D12: DirectX 12 (feature level 12_0) is required", **game),
        ]
        files = {"wine-events.log": "\n".join(events) + "\n",
                 "gameprocess_log.txt": "tracked C:\\...\\PlayGTAV.exe\ntracked C:\\...\\GTA5_Enhanced.exe\n"}
        with Folder(files) as d:
            rep = winediag.analyze(winediag.read_inputs([d]))
        titles = " | ".join(t for _l, t in levels(rep))
        self.assertIn("GTA5_Enhanced.exe was started (GTA V Enhanced)", titles)
        self.assertNotIn("GTA5.exe was started", titles)
        self.assertIn("GTA5_Enhanced.exe loaded VKD3D-Proton's d3d12.dll (native)", titles)
        self.assertIn("GTA5_Enhanced.exe loaded d3d12core.dll at 2026-12-08T10:00:01.200Z, after d3d12.dll", titles)
        self.assertIn("Graphics libraries GTA5_Enhanced.exe[500] loaded: dxgi.dll (native), d3d12.dll (native), "
                      "d3d12core.dll (native)", titles)
        self.assertIn(("error", "GTA5_Enhanced.exe showed ERR_GFX_D3D_NOD3D12: it got no DirectX 12 device"), levels(rep))
        self.assertIn("FEX memory ordering by program (fex_tso)", titles)
        fex = [f for f in rep["findings"] if f["title"].startswith("FEX memory ordering")][0]
        self.assertIn("GTA5_Enhanced.exe the preset", fex["detail"])
        self.assertIn("Launcher.exe TSO 1", fex["detail"])
        self.assertIn(("warn", "GTA5_Enhanced.exe ran with VKD3D_FEATURE_LEVEL 12_1"), levels(rep))
        self.assertIn("msgbox.show", winediag.format_report(rep))

    def test_wine_d3d12_and_tso_off_and_no_game(self):
        game = dict(pid=600, exe="GTA5_Enhanced.exe")
        events = [event("process.start", fex_tso="0", vkd3d_fl="12_0", **game),
                  event("dll.load", name="d3d12.dll", kind="builtin", at_start=False, path="C:\\\\x\\\\d3d12.dll", **game),
                  event("dll.load", name="dxgi.dll", kind="builtin", at_start=True, path="C:\\\\x\\\\dxgi.dll", **game),
                  event("msgbox.show", caption="Grand Theft Auto V", text="Please reinstall", **game)]
        with Folder({"wine-events.log": "\n".join(events) + "\n"}) as d:
            rep = winediag.analyze(winediag.read_inputs([d]))
        found = levels(rep)
        self.assertIn(("error", "GTA5_Enhanced.exe loaded Wine's own d3d12.dll, not VKD3D-Proton's"), found)
        self.assertIn(("warn", "GTA5_Enhanced.exe loaded Wine's own dxgi.dll, not DXVK's"), found)
        self.assertIn(("info", "GTA5_Enhanced.exe never loaded d3d12core.dll in these events"), found)
        self.assertIn(("warn", "GTA5_Enhanced.exe ran with FEX's TSO off"), found)
        self.assertIn(("warn", "GTA5_Enhanced.exe showed a message box"), found)
        self.assertFalse([t for _l, t in found if "VKD3D_FEATURE_LEVEL" in t])
        # Steam's process log with the launcher and no game names both games
        with Folder({"gameprocess_log.txt": "tracked c:\\...\\launcher.exe\n"}) as d:
            rep = winediag.analyze(winediag.read_inputs([d]))
        self.assertIn("neither GTA5.exe nor GTA5_Enhanced.exe was started", " | ".join(t for _l, t in levels(rep)))
        # the no-events advice names the current F7 Wine, not 7001
        with Folder({"launcher.log": "[x] nothing\n"}) as d:
            rep = winediag.analyze(winediag.read_inputs([d]))
        advice = [f["next"] for f in rep["findings"] if f["title"] == "No F7 events in these files"][0]
        self.assertIn("7014", advice)
        self.assertNotIn("7001", advice)

    def test_zip_input(self):
        with Folder({"wine-events.log": FIXED + "\n"}) as d:
            z = os.path.join(d, "bundle.zip")
            winediag.zip_folder(d, z)
            rep = winediag.analyze(winediag.read_inputs([z]))
        self.assertTrue(any("fix was used" in f["title"] for f in rep["findings"]))


class CollectAdb:
    """Answers the calls collect() makes, like a phone with GameNative and the F7 build."""

    def __init__(self):
        self.serial = "R5CXTEST1234"
        self.pulled = []

    def ensure_device(self):
        return self.serial

    def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
        if cmd.startswith("find '/sdcard/Download/F7'") or cmd.startswith("find /sdcard/Download/F7"):
            return "/sdcard/Download/F7/wine-events.log\n/sdcard/Download/F7/picture.png\n"
        if cmd.startswith("find"):
            return ""
        if cmd.startswith("pidof"):
            return "4242\n"
        if cmd.startswith("getprop ro.product.model"):
            return "SM-F966U1\n"
        if cmd.startswith("getprop"):
            return "17\n"
        if cmd.startswith("dumpsys package"):
            return "    versionCode=141 minSdk=28\n    versionName=1.4.1\n"
        return ""

    def pull(self, remote, local, check=False):
        self.pulled.append(remote)
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(START + "\n" + FIXED + "\n" + "note authCode=TOPSECRET99 from 10.20.30.40\n")
        return ""

    def run(self, args, timeout=None, check=True, label="adb"):
        if "crash" in args:
            return "12-02 10:00:05.000  9999  9999 F libc    : Fatal signal 11 in some.other.app\n"
        return "\n".join([
            logcat_line("f7diag: " + VERIFY_FAST),
            logcat_line("0024:err:ntdll:RtlpWaitForCriticalSection section 0x1 wait timed out"),
            "12-02 10:00:02.000  1111  1112 I OtherApp: a private message",
            "12-02 10:00:03.000  4242  4250 D SomeTag: line from GameNative's own process",
        ]) + "\n"


class CollectTest(unittest.TestCase):
    def test_collect_pulls_redacts_and_reports(self):
        out = tempfile.mkdtemp(prefix="winediag-out-")
        try:
            adb = CollectAdb()
            res = winediag.collect(adb, os.path.join(out, "diag"))
            self.assertEqual(adb.pulled, ["/sdcard/Download/F7/wine-events.log"])
            with open(res["report"], encoding="utf-8") as fh:
                report = fh.read()
            self.assertIn("The F7 Wine build is running: 3 events", report)
            texts = {}
            for root, _dirs, files in os.walk(res["dir"]):
                for f in files:
                    with open(os.path.join(root, f), encoding="utf-8") as fh:
                        texts[f] = fh.read()
            everything = "".join(texts.values())
            self.assertNotIn("TOPSECRET99", everything)
            self.assertNotIn("10.20.30.40", everything)
            self.assertNotIn("a private message", texts["logcat-gamenative.txt"])
            self.assertIn("line from GameNative's own process", texts["logcat-gamenative.txt"])
            self.assertNotIn("some.other.app", texts["logcat-crash.txt"])
            self.assertIn("SM-F966U1", texts["device.txt"])
            self.assertIn("versionName: 1.4.1", texts["device.txt"])
        finally:
            shutil.rmtree(out, ignore_errors=True)


class WatchAndCliTest(unittest.TestCase):
    def test_watch_shows_events_and_wine_errors_only(self):
        lines = [logcat_line("f7diag: " + FIXED), logcat_line("ordinary output"),
                 logcat_line("0024:err:module:import_dll Library x.dll not found"),
                 "12-02 10:00:01.000 I OtherApp: f7 nothing"]
        out, keep = io.StringIO(), io.StringIO()
        n = winediag.watch_lines(lines, out, keep)
        self.assertEqual(n, 2)
        shown = out.getvalue().splitlines()
        self.assertIn("image_name.drive_case_fixed", shown[0])
        self.assertTrue(shown[1].startswith("wine "))
        self.assertEqual(len(keep.getvalue().splitlines()), 2)

    def test_cli_analyze(self):
        with Folder({"wine-events.log": START + "\n" + CRASH + "\n"}) as d:
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = cli.main(["--no-log", "-q", "winediag", "analyze", d])
        self.assertEqual(rc, 0)
        self.assertIn("[error] Unhandled exception in Launcher.exe[300]", buf.getvalue())


if __name__ == "__main__":
    unittest.main()

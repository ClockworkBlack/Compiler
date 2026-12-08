"""GameNative's exported run file (Export last run metrics): read and judged by `f7 report FILE`.

The files here are made up for the tests from the field names in GameNative's SessionReport.kt; none comes from
the owner's phone."""

import contextlib
import io
import json
import os
import tempfile
import unittest

import helpers  # noqa: F401  (puts kit/ on sys.path)

from f7kit import cli, gnrun, log

COOL = {
    "exit_reason": "user", "fps_cap_configured": 30, "display_refresh_hz": 120,
    "fps_by_5min": [30, 30, 29, 30], "frame_p50_ms": 33.3, "frame_p99_ms": 41.0, "frame_p99_clamped": False,
    "battery_temp_start_c": 29, "battery_temp_c": 37, "charging_start": False, "charging": False,
    "battery_start_pct": 80, "battery_end_pct": 61,
    "thermal_transitions": [{"t": 0, "status": 0}, {"t": 840, "status": 1}], "thermal_peak": 1,
    "thermal_status": 1, "thermal_headroom": 0.86, "recorded_at_ms": 1796000000000,
    "container_config": {"graphicsDriverVersion": "Turnip Gen8 V30"},
    "device": {"manufacturer": "samsung", "model": "SM-F966U1"},
}


def judge(run, target=None):
    rep = gnrun.analyze(gnrun.parse(json.dumps(run)), target)
    return rep, gnrun.format_report(rep, "GTA_V_last_run.json")


def kinds(rep, needle):
    return [k for k, t in rep["findings"] if needle in t]


class RunFileTest(unittest.TestCase):
    def test_a_cool_run(self):
        rep, text = judge(COOL)
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(rep["start"], {"thermal": 0, "battery_c": 29.0, "plugged": False})
        self.assertEqual(kinds(rep, "Thermal status 0 (none) at the start."), ["ok"])
        self.assertEqual(kinds(rep, "Frame rate by five minutes: 30, 30, 29, 30 fps, every block at or over 29"), ["ok"])
        self.assertEqual(kinds(rep, "The panel ran at 120 Hz with GameNative in front"), ["note"])
        self.assertEqual(kinds(rep, "No floor verdict from this file"), ["note"])
        self.assertIn("Battery: 80 % to 61 %", text)
        self.assertIn("Battery 37 C at the exit (+8 C over the run).", text)
        self.assertEqual(rep["fields"].count("fps_by_5min"), 1)

    def test_a_warm_plugged_start_that_throttles(self):
        run = dict(COOL, battery_temp_start_c=38, charging_start=True, thermal_peak=3, time_to_throttle_s=95,
                   thermal_transitions=[{"t": 0, "status": 1}, {"t": 95, "status": 2}, {"t": 400, "status": 3}],
                   fps_by_5min=[30, 24, 21], build_fingerprint="samsung/x/y:16/ABC/123:user/release-keys")
        rep, text = judge(run)
        self.assertEqual(rep["verdict"], "hot")
        self.assertEqual(kinds(rep, "The run began warm: thermal status 1"), ["warn"])
        self.assertEqual(kinds(rep, "The battery was 38 C at the start"), ["warn"])
        self.assertEqual(kinds(rep, "plugged in at the start"), ["warn"])
        self.assertEqual(kinds(rep, "Thermal status reached 3 (severe), status 2 first at 95 s"), ["fail"])
        self.assertEqual(kinds(rep, "blocks 2, 3 under the pass mark of 29 at a target of 30"), ["slow"])
        self.assertEqual(kinds(rep, "take it out before the file goes"), ["note"])
        rep, _ = judge(dict(COOL, thermal_transitions=[{"t": 0, "status": 2}]))
        self.assertEqual(kinds(rep, "The run began hot: thermal status 2"), ["fail"])

    def test_fields_are_optional_and_the_target_can_be_given(self):
        rep, text = judge({"fps_by_5min": [20, 19]})
        self.assertEqual(rep["verdict"], "no-data")
        self.assertEqual(kinds(rep, "no thermal status at the start"), ["note"])
        self.assertEqual(kinds(rep, "(no target: pass --target"), ["note"])
        rep, _ = judge({"fps_by_5min": [20, 19], "fps_cap_configured": 0}, target=20)
        self.assertEqual(kinds(rep, "block 2 under the pass mark of 19.5 at a target of 20"), ["slow"])
        self.assertEqual(kinds(rep, "FPS limiter: off."), ["note"])
        rep, _ = judge({"display_refresh_hz": 120, "fps_cap_configured": 50, "frame_p99_ms": 250,
                        "frame_p99_clamped": True})
        self.assertEqual(kinds(rep, "a cap of 50 does not divide it"), ["warn"])
        self.assertEqual(kinds(rep, "the top of GameNative's histogram"), ["note"])
        # a field one level down (a wrapper object) is found too
        rep = gnrun.analyze(gnrun.parse(json.dumps({"run": {"thermal_transitions": [[0, 0]]}})))
        self.assertEqual(rep["start"]["thermal"], 0)

    def test_csv_exports(self):
        table = "thermal_transitions,fps_by_5min,display_refresh_hz,battery_temp_start_c\n" \
                '"[{""t"": 0, ""status"": 0}]",30;29;30,120,30\n'
        rep = gnrun.analyze(gnrun.parse(table))
        self.assertEqual((rep["verdict"], rep["fps_by_5min"], rep["start"]["thermal"]), ("cool", [30.0, 29.0, 30.0], 0))
        pairs = "fps_by_5min,30 29\ncharging_start,true\nbattery_temp_start_c,31\n"
        rep = gnrun.analyze(gnrun.parse(pairs))
        self.assertEqual((rep["start"]["plugged"], rep["fps_by_5min"]), (True, [30.0, 29.0]))
        for bad in ("", "[1, 2]", '{"something": "else"}', "just text"):
            with self.assertRaises(gnrun.RunFileError):
                gnrun.parse(bad)

    def test_cli_report_reads_a_run_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "GTA_V_last_run.json")
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(COOL, fh)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = cli.main(["--log-dir", os.path.join(tmp, "logs"), "-q", "report", path])
            log.Session.current = None
            self.assertEqual(rc, cli.EXIT_OK)
            self.assertIn("GameNative run GTA_V_last_run.json: heat verdict COOL", out.getvalue())
            hot = os.path.join(tmp, "hot.json")
            with open(hot, "w", encoding="utf-8") as fh:
                json.dump(dict(COOL, thermal_transitions=[{"t": 0, "status": 3}]), fh)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(cli.main(["--log-dir", os.path.join(tmp, "logs"), "-q", "report", hot]), cli.EXIT_FAIL)
            log.Session.current = None
            bad = os.path.join(tmp, "notes.txt")
            with open(bad, "w", encoding="utf-8") as fh:
                fh.write("hello")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(cli.main(["--log-dir", os.path.join(tmp, "logs"), "-q", "report", bad]), cli.EXIT_USAGE)
            log.Session.current = None


if __name__ == "__main__":
    unittest.main()

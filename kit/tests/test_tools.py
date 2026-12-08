import io
import json
import os
import shlex
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout

from helpers import FIXTURES, FakeAdb, gamecube, pe

from f7kit import cli, doctor, log, manifest, nfl, watch


class ManifestTest(unittest.TestCase):
    def test_all_manifests_valid(self):
        for mid in manifest.all_ids():
            self.assertEqual(manifest.validate(manifest.load(mid)), [], mid)

    def test_merge_env(self):
        env = manifest.merge_env("A=1 WINEESYNC=1 B=2", {"WINEESYNC": None, "C": "3", "A": "9"})
        self.assertEqual(env, "A=9 B=2 C=3")

    def test_gamenative_launch_round_trips_through_the_shell(self):
        m = manifest.load("gtav-legacy")
        path = manifest.pick_path(m, 3)
        arm = manifest.find_test(m, "sync")["b"]
        args, desc = manifest.launch_args(m, path, arm)
        self.assertIn("app.gamenative.LAUNCH_GAME", args)
        line = manifest.shell_line(args)
        self.assertEqual(shlex.split(line), args)
        cfg = json.loads(args[args.index("container_config") + 1])
        self.assertIn("PROTON_NO_NTSYNC=1", cfg["envVars"])
        self.assertIn("WINEESYNC=1", cfg["envVars"])  # GameNative's defaults stay
        self.assertEqual(cfg["screenSize"], "1280x720")
        self.assertIn("STEAM app 271590", desc)

    def test_enhanced_manifest_launches_the_probed_set_up(self):
        # kit/wine/ENHANCED.md, step 4: Steam app 3240220, Turnip Gen8 V30 at 1280x720, -nobattleye, no environment
        m = manifest.load("gtav-enhanced")
        path = manifest.pick_path(m, 3)
        args, desc = manifest.launch_args(m, path)
        cfg = json.loads(args[args.index("container_config") + 1])
        self.assertEqual(cfg, {"screenSize": "1280x720", "graphicsDriver": "Wrapper",
                               "graphicsDriverVersion": "Turnip Gen8 V30", "execArgs": "-nobattleye"})
        self.assertNotIn("envVars", cfg)                  # no WINEDLLOVERRIDES, no STEAMHOST_LAUNCH_PARAMS
        self.assertIn("STEAM app 3240220", desc)
        self.assertEqual((path["frame_pacing"]["user_cap"], m["targets"]["sustained_fps"]), (30, 30))
        settings = " ".join(path["settings_in_app"])
        for needle in ("VKD3D Feature Level 12_0", "VKD3D Version 3.1", "proton-11.0-2-arm64ec-7014",
                       "FEXCore Preset Intermediate", "FPS limiter"):
            self.assertIn(needle, settings)

    def test_placeholder_launch_is_refused(self):
        m = manifest.load("oot-switch2")
        with self.assertRaises(manifest.ManifestError):
            manifest.launch_args(m, manifest.pick_path(m, 1))


class WatchTest(unittest.TestCase):
    GH = [{"tag_name": "v1.3.0", "name": "v1.3.0", "published_at": "2099-01-01T00:00:00Z", "html_url": "https://x/r",
           "prerelease": False, "assets": [{"name": "Port-Windows-x64.zip", "size": 10, "browser_download_url": "u1"},
                                           {"name": "Port-Linux-ARM64.AppImage", "size": 20, "browser_download_url": "u2"}]},
          {"tag_name": "v1.2.0", "published_at": "2000-01-01T00:00:00Z", "assets": []}]

    def test_run_reports_new_once(self):
        orig = watch.fetch
        watch.fetch = lambda p, token=None, limit=10: {"releases": watch.normalise(self.GH)}
        try:
            state = os.path.join(tempfile.mkdtemp(), "state.json")
            projects = [{"id": "demo", "repo": "o/demo", "role": "port", "family": "n64recomp"}]
            rep = watch.run(projects, since_hours=48, state_path=state)
            self.assertEqual([e["tag"] for e in rep["new"]], ["v1.3.0"])
            self.assertEqual(rep["new"][0]["paths"][0]["kind"], "gamenative-x64")
            self.assertIn("Release watch", watch.render_md(rep))
            again = watch.run(projects, since_hours=48, state_path=state)
            self.assertEqual(again["new"], [])
        finally:
            watch.fetch = orig

    def test_projects_file(self):
        projects = watch.load_projects()
        self.assertTrue(all(p.get("repo") and p.get("role") for p in projects))
        self.assertEqual(len({p["id"] for p in projects}), len(projects))
        urls = [watch.release_url(p) for p in projects]
        self.assertTrue(all(u.startswith("https://") for u in urls))


class NflTest(unittest.TestCase):
    def test_check_and_prepare(self):
        d = tempfile.mkdtemp()
        img = os.path.join(d, "nfl.iso")
        with open(img, "wb") as fh:
            fh.write(gamecube())
        info = nfl.check_image(img)
        self.assertTrue(info["ok"])
        self.assertEqual(len(info["sha256"]), 64)
        tex = os.path.join(d, "GN7E69")
        os.makedirs(tex)
        with open(os.path.join(tex, "a.png"), "wb") as fh:
            fh.write(b"png")
        res = nfl.prepare(img, tex, os.path.join(d, "out"))
        with open(res["ini"], encoding="utf-8") as fh:
            ini = fh.read()
        self.assertIn("[Video_Settings]", ini)
        self.assertIn("HiresTextures = True", ini)
        self.assertTrue(os.path.isfile(os.path.join(d, "out", "Load", "Textures", "GN7E69", "a.png")))
        wrong = os.path.join(d, "other.iso")
        with open(wrong, "wb") as fh:
            fh.write(gamecube("GALE01"))
        self.assertFalse(nfl.check_image(wrong)["ok"])


class LogTest(unittest.TestCase):
    def test_session_files_redaction_and_bundle(self):
        root = tempfile.mkdtemp()
        s = log.Session("test", ["x"], root=root, quiet=True)
        s.secrets.append("R5CXTEST1234")
        with s.action("demo", serial="R5CXTEST1234") as res:
            res["out"] = "user me@example.com on 192.168.1.20"
        try:
            raise RuntimeError("boom")
        except RuntimeError as e:
            s.exception(e, "test")
        s.raw("dump", "SSID: \"HomeNet\" mac aa:bb:cc:dd:ee:ff version 0.2.0.2 v1.2.3.4")
        s.close("ok", 0)
        for f in ("session.json", "actions.jsonl", "errors.log", "console.log"):
            self.assertTrue(os.path.isfile(os.path.join(s.dir, f)), f)
        out = os.path.join(root, "b.zip")
        log.bundle([s.dir], out)
        with zipfile.ZipFile(out) as zf:
            text = "".join(zf.read(n).decode() for n in zf.namelist() if n.endswith((".jsonl", ".txt", ".json")))
        for leaked in ("me@example.com", "192.168.1.20", "R5CXTEST1234", "HomeNet", "aa:bb:cc:dd:ee:ff"):
            self.assertNotIn(leaked, text)
        self.assertIn("0.2.0.2", text)  # version numbers survive
        self.assertIn("v1.2.3.4", text)
        log.Session.current = None


class DoctorTest(unittest.TestCase):
    def test_checks(self):
        with open(os.path.join(FIXTURES, "thermalservice.txt"), encoding="utf-8") as fh:
            therm = fh.read()
        table = [
            ("getprop", "[ro.product.model]: [SM-F966U1]\n[ro.build.version.sdk]: [37]\n[ro.build.version.release]: [17]\n"
                        "[ro.build.display.id]: [F966U1UESECZK2]\n[ro.bootloader]: [F966U1UESECZK2]\n"),
            ("getconf", "4096\n"), ("max_map_count", "65530\n"), ("meminfo", "MemTotal:       15528520 kB\n"),
            ("GLES", "GLES: Qualcomm, Adreno (TM) 830, OpenGL ES 3.2 V@0800.64 (GIT@abc)\n"),
            ("cpufreq/policy", "/sys/devices/system/cpu/cpufreq/policy0|0 1 2 3 4 5|3532800\n"
                               "/sys/devices/system/cpu/cpufreq/policy6|6 7|4473600\n"),
            ("dumpsys display", "mSupportedModes=[{id=1, width=1968, height=2184, fps=120.0}, {id=2, fps=60.0}]\n"),
            ("thermalservice", therm), ("dumpsys battery", "  level: 80\n  temperature: 330\n"),
            ("phantom", "monitor=null\nmax=null\n"), ("perfsdk", "/system/lib64/libperfsdk.performance.samsung.so\n"),
            ("kgsl", "/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/gpuclk: Permission denied\n"),
            ("pm list packages", "package:app.gamenative\npackage:org.dolphinemu.dolphinemu\npackage:com.example\n"),
            ("versionName", "    versionName=1.4.1\n"), ("df -h", "/dev/block/dm-48  921G 412G 509G  45% /data\n"),
        ]
        table = [("@@limiter", "@@limiter\nmemory limiter: disabled\n@@override\nfalse\n@@siop\n0\n@@holders\n"
                               "client pkg=com.sec.android.sdhms lock 0x41800000\n"),
                 ("list-modes", "@@app.gamenative\nstandard performance battery\n@@org.dolphinemu.dolphinemu\nstandard\n")] + table
        table = [t for t in table if t[0] == "phantom"] + [t for t in table if t[0] != "phantom"]   # its command holds getprop
        rep = doctor.run(FakeAdb(table))
        levels = {(c["item"], c["level"]) for c in rep["checks"]}
        self.assertIn(("android", "warn"), levels)
        self.assertIn(("phantom", "warn"), levels)
        # Developer options' switch writes the persist flag; the global setting still reads null (chain O17.12)
        flagged = [(k, "monitor=null\nmax=null\nflag=false\n") if k == "phantom" else (k, v) for k, v in table]
        rep2 = doctor.run(FakeAdb(flagged))
        self.assertIn(("phantom", "ok"), {(c["item"], c["level"]) for c in rep2["checks"]})
        self.assertIn(("display", "ok"), levels)
        self.assertEqual(rep["cpu_policies"][1]["cpus"], ["6", "7"])
        self.assertEqual(rep["qualcomm_driver"], "0800.64")
        self.assertFalse(rep["gpu_sysfs_readable"])
        self.assertEqual(rep["gpu_mhz_files"], {})
        self.assertEqual((rep["gpu_heat_level"], rep["gpu_user_level"]), (None, None))
        self.assertIn(("gpu_levels", "info"), levels)
        self.assertIn("app.gamenative", rep["backends"])
        # FPS 07, section 4, reads 2, 4, 5, 6 and 7
        self.assertEqual(rep["game_modes"]["app.gamenative"], "standard performance battery")
        self.assertEqual(rep["siop_level"], 0)
        self.assertEqual(rep["frame_rate_override"], "false")
        self.assertTrue(rep["sdhms_holds"])
        self.assertIn("WARN android", doctor.render(rep))
        # 5 Dec 2026: gpuclk refused, clock_mhz and its neighbours read (logs/2026-12-05-1458-kgsl-reads.txt)
        table2 = [(k, ("/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/gpuclk: Permission denied\n0\n0\n"
                       "@@clock_mhz 222\n@@max_clock_mhz 1200\n@@temp 33600\n@@gpu_model Adreno830v2\n")
                   if k == "kgsl" else v) for k, v in table]
        rep2 = doctor.run(FakeAdb(table2))
        self.assertFalse(rep2["gpu_sysfs_readable"])
        self.assertEqual(rep2["gpu_mhz_files"]["clock_mhz"], "222")
        self.assertIn(("gpu_sysfs", "ok"), {(c["item"], c["level"]) for c in rep2["checks"]})
        self.assertEqual((rep2["gpu_heat_level"], rep2["gpu_user_level"]), (0, 0))     # the @@ lines are read apart
        # as the Fold 7 answered on 3 Dec 2026: gpuclk refused, both cap levels readable; each answer is kept
        kgsl = "/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/gpuclk: Permission denied\n0\n0\n"
        rep = doctor.run(FakeAdb([(k, kgsl if k == "kgsl" else v) for k, v in table]))
        self.assertFalse(rep["gpu_sysfs_readable"])
        self.assertEqual((rep["gpu_heat_level"], rep["gpu_user_level"]), (0, 0))
        self.assertIn("OK   gpu_levels: GPU cap levels readable over adb: thermal_pwrlevel 0, max_pwrlevel 0",
                      doctor.render(rep))


class CliTest(unittest.TestCase):
    def run_cli(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cli.main(["--log-dir", self.root, "-q", *args])
        log.Session.current = None
        return rc, buf.getvalue()

    def setUp(self):
        self.root = tempfile.mkdtemp()

    def test_commands(self):
        exe = os.path.join(self.root, "Game.exe")
        with open(exe, "wb") as fh:
            fh.write(pe(0x8664))
        rc, out = self.run_cli("classify", exe)
        self.assertEqual(rc, 0)
        self.assertIn("pe windows x64", out)
        self.assertEqual(self.run_cli("validate")[0], 0)
        rc, out = self.run_cli("ladder", "show", "--cap", "60")
        self.assertIn("[60, 40, 30, 24, 20]", out)
        rc, out = self.run_cli("plan", "--assets", "Port-Windows-x64.zip,Port-Linux-ARM64.AppImage", "--family", "n64recomp",
                               "--write", os.path.join(self.root, "draft.json"))
        self.assertEqual(rc, 0)
        self.assertIn("-> rank 3 [ready]", out)
        with open(os.path.join(self.root, "draft.json"), encoding="utf-8") as fh:
            self.assertEqual(json.load(fh)["schema"], manifest.SCHEMA)
        rc, out = self.run_cli("launch", "gtav-legacy", "--ab", "cores", "--arm", "b", "--dry-run")
        self.assertEqual(rc, 0)
        self.assertIn("LAUNCH_GAME", out)
        self.assertIn("2,3,4,5,6,7", out)
        rc, _ = self.run_cli("launch", "oot-switch2", "--dry-run")
        self.assertEqual(rc, 2)  # placeholder package: refused with a clear message
        rc, out = self.run_cli("bundle", "--last", "3", "--out", os.path.join(self.root, "logs.zip"))
        self.assertEqual(rc, 0)
        self.assertTrue(os.path.isfile(os.path.join(self.root, "logs.zip")))
        sessions = log.list_sessions(self.root)
        self.assertTrue(any(s.get("status") == "invalid-input" for s in sessions))


if __name__ == "__main__":
    unittest.main()

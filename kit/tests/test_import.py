import hashlib
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout

from helpers import apk, gamecube, pe

from f7kit import cli, importer, library, log, manifest, sources


def mkfile(path, data=b"x"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)
    return path


class Env(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self._old = os.environ.get("F7_HOME")
        os.environ["F7_HOME"] = os.path.join(self.tmp, "home")  # never touch the real library

    def tearDown(self):
        if self._old is None:
            os.environ.pop("F7_HOME", None)
        else:
            os.environ["F7_HOME"] = self._old
        log.Session.current = None


class DetectTest(Env):
    def test_steam_library_folder(self):
        lib = os.path.join(self.tmp, "SteamLibrary", "steamapps")
        game = os.path.join(lib, "common", "Grand Theft Auto V")
        mkfile(os.path.join(game, "GTA5.exe"), pe(0x8664))
        mkfile(os.path.join(game, "PlayGTAV.exe"), pe(0x8664))
        mkfile(os.path.join(game, "steam_api64.dll"), pe(0x8664, dll=True))
        with open(os.path.join(lib, "appmanifest_271590.acf"), "w") as fh:
            fh.write('"AppState"\n{\n\t"appid"\t\t"271590"\n\t"name"\t\t"Grand Theft Auto V Legacy"\n'
                     '\t"installdir"\t\t"Grand Theft Auto V"\n}\n')
        d = sources.detect_pc_folder(game)
        self.assertEqual(d["source"], "steam")
        self.assertEqual(d["steam_manifest"]["appid"], 271590)
        self.assertTrue(any("Rockstar" in a for a in d["advice"]))
        p = importer.plan(game, name="GTA")
        self.assertEqual(p["name"], "Grand Theft Auto V")  # Steam matching needs the install-folder name
        self.assertEqual(p["launch"], {"game_source": "STEAM", "app_id": 271590})
        self.assertIn("kept the folder name", " ".join(p["warnings"]))
        self.assertFalse(p.get("blocked"))

    def test_store_locked_and_unsupported(self):
        ubi = os.path.join(self.tmp, "UbiGame")
        mkfile(os.path.join(ubi, "Game.exe"), pe(0x8664))
        mkfile(os.path.join(ubi, "uplay_r1_loader64.dll"), pe(0x8664, dll=True))
        self.assertEqual(sources.detect_pc_folder(ubi)["source"], "ubisoft")
        self.assertIn("Ubisoft", importer.plan(ubi)["blocked"])
        self.assertFalse(importer.plan(ubi, force=True).get("blocked"))
        ms = os.path.join(self.tmp, "MsGame")
        mkfile(os.path.join(ms, "Game.exe"), pe(0x8664))
        mkfile(os.path.join(ms, "appxmanifest.xml"), b"<x/>")
        self.assertIn("Microsoft Store", importer.plan(ms, force=True)["blocked"])

    def test_gog_and_epic_services(self):
        gog = os.path.join(self.tmp, "GogGame")
        mkfile(os.path.join(gog, "game.exe"), pe(0x8664))
        mkfile(os.path.join(gog, "goggame-1207658924.info"), json.dumps({"name": "Demo"}).encode())
        d = sources.detect_pc_folder(gog)
        self.assertEqual((d["source"], d["gog_id"], d["gog_name"]), ("pc-folder", 1207658924, "Demo"))
        eos = os.path.join(self.tmp, "EosGame")
        mkfile(os.path.join(eos, "game.exe"), pe(0x8664))
        mkfile(os.path.join(eos, "EOSSDK-Win64-Shipping.dll"), pe(0x8664, dll=True))
        self.assertEqual(sources.detect_pc_folder(eos)["source"], "pc-folder")

    def test_unique_exe_rule(self):
        a = os.path.join(self.tmp, "A")
        mkfile(os.path.join(a, "game.exe"))
        mkfile(os.path.join(a, "unins000.exe"))
        self.assertEqual(sources.find_unique_exe(a), "game.exe")
        b = os.path.join(self.tmp, "B")
        mkfile(os.path.join(b, "Binaries", "Win64", "x.dll"))
        mkfile(os.path.join(b, "Bin", "Game-Win64-Shipping.exe"))
        self.assertEqual(sources.find_unique_exe(b), "Bin/Game-Win64-Shipping.exe")
        c = os.path.join(self.tmp, "C")
        mkfile(os.path.join(c, "one.exe"))
        mkfile(os.path.join(c, "two.exe"))
        self.assertIsNone(sources.find_unique_exe(c))

    def test_stable_id(self):
        self.assertEqual(sources.stable_id("Hollow Knight"), sources.stable_id("hollow knight "))
        self.assertTrue(0 < sources.stable_id("x") < 2 ** 31)


class LibraryTest(Env):
    def test_put_get_resolve(self):
        library.put("gtav-legacy", {"source": "epic", "launch": {"game_source": "EPIC", "app_id": 42}})
        e = library.for_manifest("gtav-legacy")
        self.assertEqual(e["launch"]["app_id"], 42)
        merged = library.resolve_launch({"game_source": "STEAM", "app_id": 271590, "note": "n"}, e)
        self.assertEqual((merged["game_source"], merged["app_id"], merged["note"]), ("EPIC", 42, "n"))
        library.put("gtav-legacy", {"launch": {"exe": "GTA5.exe"}})
        self.assertEqual(library.get("gtav-legacy")["launch"]["exe"], "GTA5.exe")
        self.assertTrue(library.remove("gtav-legacy"))
        self.assertIsNone(library.get("gtav-legacy"))

    def test_shortcuts(self):
        dump = ("  Package: app.gamenative  UID: 10321\n    ShortcutInfo {id=game_1, flags=0x2, packageName=app.gamenative, "
                "shortLabel=Hades, intents=[Intent { act=app.gamenative.LAUNCH_GAME }/PersistableBundle[{app_id=1145360, "
                "game_source=STEAM}]]}\n    ShortcutInfo {id=game_2, packageName=app.gamenative, shortLabel=Control, "
                "intentPersistableExtras=[PersistableBundle[{game_source=EPIC, app_id=77}]]}\n"
                "    ShortcutInfo {id=x, packageName=com.other, shortLabel=Other, app_id=9}\n")
        found = library.parse_shortcuts(dump)
        self.assertEqual([(f["app_id"], f["game_source"], f["label"]) for f in found],
                         [(1145360, "STEAM", "Hades"), (77, "EPIC", "Control")])


class FakeImportAdb:
    """Simulates the phone's side of an import."""

    def __init__(self, files=0, kb=0, size=None, sha=None, avail_kb=900 * 1024 * 1024, packages_after=None):
        self.files, self.kb, self.size, self.sha, self.avail = files, kb, size, sha, avail_kb
        self.calls, self.pushed = [], []
        self.packages = ["package:app.gamenative"]
        self.packages_after = packages_after
        self.serial = "R5CXIMPORT01"

    def ensure_device(self):
        return self.serial

    def shell(self, cmd, timeout=None, check=False, label=""):
        self.calls.append(cmd)
        if cmd.startswith("df -k"):
            return f"/dev/fuse 1000000000 100000000 {self.avail} 10% /storage/emulated\n"
        if cmd.startswith("du -sk"):
            return f"{self.kb}\t/x\n" if self.pushed else ""
        if "wc -l" in cmd:
            return f"  {self.files}\n"
        if cmd.startswith("stat -c"):
            return f"{self.size}\n"
        if cmd.startswith("sha256sum"):
            return f"{self.sha}  /x\n"
        if cmd.startswith("pm list packages"):
            out = self.packages if not self.pushed else (self.packages + (self.packages_after or []))
            return "\n".join(out) + "\n"
        return ""

    def popen(self, args):
        self.pushed.append(args)

        class P:
            stdout = io.StringIO("1 file pushed, 0 skipped. 100 MB/s\n")

            def wait(self):
                return 0
        return P()

    def install(self, apk_path):
        self.pushed.append(["install", apk_path])
        return "Success"

    def run(self, args, timeout=None, check=True, label=""):
        self.pushed.append(args)
        return "Success"


class ImportRunTest(Env):
    def test_pc_folder_import(self):
        game = os.path.join(self.tmp, "Celeste")
        mkfile(os.path.join(game, "Celeste.exe"), pe(0x8664))
        mkfile(os.path.join(game, "Content", "a.bin"), b"y" * 5000)
        p = importer.plan(game)
        self.assertEqual((p["kind"], p["source"], p["launch"]["game_source"]), ("pc-folder", "pc-folder", "CUSTOM_GAME"))
        fake = FakeImportAdb(files=p["files"], kb=p["bytes"] // 1024 + 8)
        res = importer.execute(fake, p)
        self.assertTrue(res["verify"]["ok"])
        self.assertTrue(any(".gamenative" in c and str(p["gamenative_id"]) in c for c in fake.calls))
        self.assertTrue(fake.pushed[0][:2] == ["push", "--sync"])
        e = library.get("celeste")
        self.assertEqual(e["launch"], {"game_source": "CUSTOM_GAME", "app_id": p["gamenative_id"]})
        m, path = cli._target("celeste")
        args, _ = manifest.launch_args(m, path)
        self.assertEqual(args[args.index("app_id") + 1], str(p["gamenative_id"]))
        self.assertEqual(args[args.index("game_source") + 1], "CUSTOM_GAME")

    def test_short_copy_is_caught(self):
        game = os.path.join(self.tmp, "Short")
        mkfile(os.path.join(game, "g.exe"), pe(0x8664))
        mkfile(os.path.join(game, "data.bin"), b"z" * 10000)
        p = importer.plan(game)
        with self.assertRaises(importer.ImportError_):
            importer.execute(FakeImportAdb(files=1, kb=1), p)

    def test_disc_image_and_space(self):
        img = mkfile(os.path.join(self.tmp, "NFL Street 2.iso"), gamecube())
        p = importer.plan(img)
        self.assertEqual((p["kind"], p["backend"]), ("dump", "dolphin"))
        self.assertTrue(p["remote"].startswith("/sdcard/Games/GameCube/"))
        with open(img, "rb") as fh:
            sha = hashlib.sha256(fh.read()).hexdigest()
        res = importer.execute(FakeImportAdb(size=os.path.getsize(img), sha=sha), p)
        self.assertTrue(res["verify"]["sha256_match"])
        with self.assertRaises(importer.ImportError_):
            importer.execute(FakeImportAdb(size=1, sha="0" * 64), importer.plan(img))
        with self.assertRaises(importer.ImportError_):
            importer.execute(FakeImportAdb(avail_kb=1), importer.plan(img))

    def test_apk_and_blocked_kinds(self):
        a = mkfile(os.path.join(self.tmp, "port.apk"), apk())
        p = importer.plan(a)
        res = importer.execute(FakeImportAdb(packages_after=["package:com.example.port"]), p)
        self.assertEqual(res["package"], "com.example.port")
        self.assertEqual(library.get("port")["launch"], {"package": "com.example.port"})
        old = mkfile(os.path.join(self.tmp, "old.apk"), apk(libs=(("armeabi-v7a", 0x1000),)))
        self.assertIn("32-bit", importer.plan(old)["blocked"])
        inst = mkfile(os.path.join(self.tmp, "setup_game.exe"), pe(0x8664) + b"Inno Setup Setup Data")
        self.assertIn("installer", importer.plan(inst)["blocked"])


class ImportCliTest(Env):
    def test_dry_run_and_library_commands(self):
        root = os.path.join(self.tmp, "logs")
        game = os.path.join(self.tmp, "Hades")
        mkfile(os.path.join(game, "Hades.exe"), pe(0x8664))

        def run(*a):
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = cli.main(["--log-dir", root, "-q", *a])
            log.Session.current = None
            return rc, buf.getvalue()

        rc, out = run("import", game, "--dry-run")
        self.assertEqual(rc, 0)
        self.assertIn("pc-folder", out)
        self.assertIn("Add custom game", out)
        rc, out = run("library", "set", "gtav-legacy", "--source", "epic", "--game-source", "EPIC", "--app-id", "4242")
        self.assertEqual(rc, 0)
        rc, out = run("launch", "gtav-legacy", "--dry-run")
        self.assertIn("--ei app_id 4242 --es game_source EPIC", out)
        rc, out = run("library", "list")
        self.assertIn("EPIC 4242", out)
        rc, out = run("sources")
        self.assertIn("UBISOFT", out.upper())
        rc, _ = run("library", "set", "x", "--game-source", "NOPE")
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()


class SwitchDumpTest(Env):
    def nsp(self, names):
        import struct
        strings = b"".join(n.encode() + b"\0" for n in names)
        hdr = b"PFS0" + struct.pack("<III", len(names), len(strings), 0)
        entries = b"".join(struct.pack("<QQII", 0, 0, 0, 0) for _ in names)
        return hdr + entries + strings + b"\0" * 64

    def test_xci_and_encrypted_nsp_refused(self):
        enc = mkfile(os.path.join(self.tmp, "game.nsp"), self.nsp(["abc.nca", "def.cnmt.nca"]))
        self.assertIn("encrypted retail NSP", importer.plan(enc)["blocked"])
        plain = mkfile(os.path.join(self.tmp, "plain.nsp"), self.nsp(["main", "main.npdm", "romfs.bin"]))
        self.assertFalse(importer.plan(plain).get("blocked"))
        xci = mkfile(os.path.join(self.tmp, "game.xci"), b"\0" * 0x100 + b"HEAD" + b"\0" * 0x400)
        self.assertIn("XCI", importer.plan(xci)["blocked"])
        nup = mkfile(os.path.join(self.tmp, "game.nup"), b"anything")
        self.assertEqual(importer.plan(nup)["backend"], "banana-native")

    def test_dump_folder_layout_and_pack(self):
        root = os.path.join(self.tmp, "Switch")
        game = os.path.join(root, "Ocarina")
        for d in ("base/exefs/main", "base/romfs/x", "updates/131072/exefs/main", "updates/131072/romfs/y"):
            mkfile(os.path.join(game, d))
        mkfile(os.path.join(root, "0400486024DEC000-work", "android-pack", "pack.tsv"))
        p = importer.plan(game, manifest_id="oot-switch2")
        self.assertEqual((p["kind"], p["backend"]), ("dump-folder", "banana-native"))
        self.assertFalse(p.get("blocked"))
        self.assertTrue(p["pack_remote"].endswith("0400486024DEC000-work/android-pack"))
        self.assertFalse(any("2.0" in w for w in p["warnings"]))
        os.rename(os.path.join(game, "updates", "131072"), os.path.join(game, "updates", "65536"))
        self.assertTrue(any("2.0" in w for w in importer.plan(game, manifest_id="oot-switch2")["warnings"]))
        bad = os.path.join(self.tmp, "Bad")
        mkfile(os.path.join(bad, "base", "exefs", "main"))
        self.assertIn("romfs", importer.plan(bad)["blocked"])

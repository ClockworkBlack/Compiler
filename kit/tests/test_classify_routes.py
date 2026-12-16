import os
import tempfile
import unittest
import zipfile

from helpers import apk, elf, gamecube, n64, pe

from f7kit import classify, routes


def _write(tmp, name, data):
    p = os.path.join(tmp, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as fh:
        fh.write(data)
    return p


class ClassifyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def test_pe_machines_and_hybrids(self):
        cases = [(pe(0x8664), "x64"), (pe(0xAA64), "arm64"), (pe(0x8664, chpe=0x140001000), "arm64ec"),
                 (pe(0xAA64, chpe=0x140001000), "arm64x"), (pe(0x014C), "x86")]
        for data, arch in cases:
            info = classify.classify_path(_write(self.tmp, f"{arch}.exe", data))
            self.assertEqual(info["kind"], "pe")
            self.assertEqual(info["arch"], arch, info)
        dll = classify.classify_path(_write(self.tmp, "a.dll", pe(0x8664, dll=True)))
        self.assertTrue(dll["dll"])

    def test_pe_volatile_metadata(self):
        """The table FEX uses to keep exact memory ordering only where the program needs it."""
        with_table = classify.classify_path(_write(self.tmp, "new.exe", pe(0x8664, volatile=(12, 3))))
        self.assertEqual(with_table["volatile_metadata"], {"instructions": 12, "ranges": 3})
        self.assertEqual(with_table["arch"], "x64")
        without = classify.classify_path(_write(self.tmp, "old.exe", pe(0x8664)))
        self.assertIs(without["volatile_metadata"], False)

    def test_elf_android_linux_and_alignment(self):
        a = classify.classify_path(_write(self.tmp, "a", elf(interp="/system/bin/linker64", align=0x1000)))
        self.assertEqual((a["arch"], a["os"], a["page_16k_ready"]), ("aarch64", "android", False))
        g = classify.classify_path(_write(self.tmp, "g", elf(interp="/lib/ld-linux-aarch64.so.1")))
        self.assertEqual((g["os"], g["page_16k_ready"]), ("linux", True))
        x = classify.classify_path(_write(self.tmp, "x", elf(machine=0x3E, interp="/lib64/ld-linux-x86-64.so.2")))
        self.assertEqual(x["arch"], "x86_64")
        ai = classify.classify_path(_write(self.tmp, "Game.AppImage", elf(appimage=True)))
        self.assertTrue(ai["appimage"])

    def test_console_images(self):
        gc = classify.classify_path(_write(self.tmp, "nfl.iso", gamecube()))
        self.assertEqual((gc["kind"], gc["game_id"]), ("gc-disc", "GN7E69"))
        for order in ("z64", "v64"):
            rom = classify.classify_path(_write(self.tmp, f"oot.{order}", n64(order=order)))
            self.assertEqual((rom["kind"], rom["game_code"]), ("n64-rom", "NZLE"), order)
        self.assertEqual(classify.classify_path(_write(self.tmp, "d.xex", b"XEX2" + b"\0" * 2000))["kind"], "x360")
        self.assertEqual(classify.classify_path(_write(self.tmp, "g.nsp", b"PFS0" + b"\0" * 2000))["kind"], "switch-package")

    def test_apk_abis_and_16k(self):
        good = classify.classify_path(_write(self.tmp, "good.apk", apk()))
        self.assertEqual((good["kind"], good["arch"], good["page_16k_ready"]), ("apk", "arm64-v8a", True))
        old = classify.classify_path(_write(self.tmp, "old.apk", apk(libs=(("arm64-v8a", 0x1000),))))
        self.assertFalse(old["page_16k_ready"])
        v7 = classify.classify_path(_write(self.tmp, "v7.apk", apk(libs=(("armeabi-v7a", 0x1000),))))
        self.assertEqual(v7["abis"], ["armeabi-v7a"])

    def test_zip_release_finds_main_programs(self):
        p = os.path.join(self.tmp, "Game-Windows.zip")
        with zipfile.ZipFile(p, "w") as zf:
            zf.writestr("Game/Game.exe", pe(0x8664))
            zf.writestr("Game/SDL2.dll", pe(0x8664, dll=True))
            zf.writestr("Game/readme.txt", "hi")
        info = classify.classify_path(p)
        self.assertEqual(info["kind"], "archive")
        self.assertEqual(info["platforms"], ["windows/x64"])
        self.assertEqual([m["name"] for m in info["main_programs"]], ["Game/Game.exe"])

    def test_names(self):
        n = classify.classify_name
        self.assertEqual((n("Zelda64Recompiled-Windows.zip")["os"], n("Zelda64Recompiled-Windows.zip")["arch"]), ("windows", "x64"))
        self.assertEqual(n("Game-Linux-ARM64.AppImage")["arch"], "arm64")
        self.assertEqual(n("Game-Linux-ARM64.AppImage")["os"], "linux")
        self.assertEqual(n("Game-arm64-v8a.apk")["kind"], "apk")
        self.assertEqual(n("Game-macOS.dmg")["os"], "macos")
        self.assertEqual(n("Game-win-arm64.zip")["arch"], "arm64")
        self.assertNotEqual(n("WindWakerHD-Linux.tar.gz")["os"], "windows")


class RoutesTest(unittest.TestCase):
    def kinds(self, paths):
        return [(p["kind"], p["status"]) for p in paths]

    def test_day_one_x64_release(self):
        paths = routes.select([classify.classify_name("Port-Windows-x64.zip"), classify.classify_name("Port-Linux-ARM64.AppImage")],
                              family="n64recomp", has_source=True)
        self.assertEqual(paths[0]["kind"], "gamenative-x64")
        self.assertEqual(paths[0]["status"], "ready")
        kinds = [p["kind"] for p in paths]
        self.assertLess(kinds.index("linux-arm64"), kinds.index("stream"))
        self.assertIn("native-apk", kinds)  # manual: build from source

    def test_apk_first_and_32bit_unavailable(self):
        paths = routes.select([{"kind": "apk", "abis": ["arm64-v8a"], "name": "a.apk", "page_16k_ready": True}])
        self.assertEqual(paths[0]["kind"], "native-apk")
        bad = routes.select([{"kind": "apk", "abis": ["armeabi-v7a"], "name": "old.apk"}])
        self.assertEqual(dict(self.kinds(bad))["native-apk"], "unavailable")
        self.assertEqual(bad[-1]["kind"], "native-apk")

    def test_switch2_recomp_goes_to_runner(self):
        paths = routes.select([classify.classify_name("Hookshot-Windows-x64.zip")], family="switch2-recomp")
        self.assertEqual(paths[0]["kind"], "switch2-runner")
        self.assertEqual(dict(self.kinds(paths))["gamenative-x64"], "not-recommended")

    def test_console_routes(self):
        self.assertEqual(routes.select([{"kind": "gc-disc", "game_id": "GN7E69", "name": "nfl.iso"}])[0]["kind"], "dolphin")
        oot = routes.select([{"kind": "n64-rom", "game_code": "NZLE", "name": "oot.z64"}])[0]
        self.assertEqual((oot["kind"], oot["status"]), ("n64-port", "ready"))
        self.assertIn("Ship of Harkinian", oot["notes"][0])


if __name__ == "__main__":
    unittest.main()

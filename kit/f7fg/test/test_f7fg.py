"""Desktop tests of F7 frame generation: python3 -m unittest test_f7fg (from this folder).

Builds the three test programs with the system C compiler into a temporary folder. The picture test needs
EGL and OpenGL ES 3 headers and a software renderer (Mesa); it is skipped where they are missing.
"""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "src"
CC = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")


def build(out, sources, flags=(), libs=()):
    cmd = [CC, "-O2", "-Wall", "-Wextra", *flags, "-o", str(out), *map(str, sources), *libs]
    return subprocess.run(cmd, capture_output=True, text=True)


@unittest.skipUnless(CC, "no C compiler")
class F7FrameGeneration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="f7fg-"))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_timing(self):
        """The in-between frame goes first, the game frame after it; no buffer or fence is lost or used late."""
        exe = self.tmp / "host_present"
        r = build(exe, [HERE / "host_present.c", SRC / "f7fg_present.c"], ["-g", "-fsanitize=address,undefined"], ["-lpthread"])
        self.assertEqual(r.returncode, 0, r.stderr)
        r = subprocess.run([str(exe)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("all timing tests passed", r.stdout)

    def test_import_hook(self):
        """One library's dlsym import is redirected; nothing else changes."""
        lib = self.tmp / "libvictim.so"
        r = build(lib, [HERE / "victim.c"], ["-shared", "-fPIC", "-Wl,-z,now"], ["-ldl"])
        self.assertEqual(r.returncode, 0, r.stderr)
        exe = self.tmp / "host_hook"
        r = build(exe, [HERE / "host_hook.c", SRC / "f7fg_hook.c"], [], ["-ldl"])
        self.assertEqual(r.returncode, 0, r.stderr)
        r = subprocess.run([str(exe), str(lib)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_picture(self):
        """Against the true middle frame of drawn scenes: clearly better than a plain mix, exact when nothing moves."""
        exe = self.tmp / "host_core"
        r = build(exe, [HERE / "host_core.c", SRC / "f7fg_core.c"], [], ["-lEGL", "-lGLESv2", "-lm"])
        if r.returncode != 0:
            self.skipTest("no EGL / OpenGL ES 3 development files: " + r.stderr.strip().splitlines()[-1][:120])
        try:
            import numpy  # noqa: F401
        except ImportError:
            self.skipTest("no numpy")
        import run_scenes

        try:
            rows = {name: (ours, mix, later) for name, ours, mix, _, later, _ in run_scenes.run(str(exe))}
        except RuntimeError as e:
            if "no EGL display" in str(e) or "no GLES 3 context" in str(e):
                self.skipTest("no software OpenGL ES 3 here")
            raise
        # (scene, how many dB better than the plain mix it must be)
        for name, gain in [("pan4", 5), ("pan16", 9), ("pan40", 7), ("pan90", 5), ("pan_diag", 4), ("pan_odd", 6),
                           ("hud_pan24", 6), ("hud_pan60", 6), ("sprites", 1), ("sprites_pan16", 3), ("zoom4", 6), ("thin_fast", 0)]:
            ours, mix, _ = rows[name]
            self.assertGreaterEqual(ours, mix + gain, f"{name}: {ours:.2f} dB against a plain mix's {mix:.2f} dB")
        self.assertGreaterEqual(rows["still"][0], 60, "a still picture must come out unchanged")
        self.assertGreaterEqual(rows["cut"][2], 45, "at a cut the later frame must be shown, not a mix")
        # Two unrelated pictures that look alike are not told from fast motion: a mix for one frame is accepted.
        self.assertGreaterEqual(rows["cut_soft"][0], rows["cut_soft"][1] - 1.5)


if __name__ == "__main__":
    unittest.main()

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

        def fast_pans():
            S = run_scenes.S
            w = S.world(1)
            return [(name, S.hud(S.view(w, 300, 200)), S.hud(S.view(w, 300 + dx, 200 + dy)), S.hud(S.view(w, 300 + dx // 2, 200 + dy // 2)))
                    for name, dx, dy in [("pan120", 120, 0), ("pan150", 150, 0), ("pan200", 200, 0), ("pan_d150", 130, 70), ("pan_up120", 0, 120)]]

        try:
            rows = {}
            for group in (run_scenes.S.scenes, run_scenes.S.game_scenes, fast_pans):
                rows.update({r[0]: (r[1], r[2], r[4], r[6]) for r in run_scenes.run(str(exe), scenes=group)})
        except RuntimeError as e:
            if "no EGL display" in str(e) or "no GLES 3 context" in str(e):
                self.skipTest("no software OpenGL ES 3 here")
            raise
        # (scene, how many dB better than the plain mix it must be): a few dB under what it reaches today.
        for name, gain in [("pan4", 7), ("pan16", 13), ("pan40", 18), ("pan90", 16), ("pan_diag", 10), ("pan_odd", 9),
                           ("pan12", 11), ("pan_up12", 10), ("pan_up40", 19),
                           ("hud_pan24", 10), ("hud_pan60", 11), ("sprites", 2), ("sprites_pan16", 5), ("zoom4", 9), ("thin_fast", 0),
                           # built like a game: a fixed object over a moving scene, fences, a see-through HUD, a turn
                           ("chase24", 13), ("chase56", 14), ("chase_diag", 9), ("fence16", 8), ("fence40", 13),
                           ("glass_hud", 9), ("glass_slow", 7), ("turn", 9),
                           # thin things crossing faster than the scene: the known weak spot, only a little better than a mix
                           ("posts", 1.5), ("posts_fast", 2.5), ("street", 3),
                           # past the first search's reach (96 px): the long search. A plain mix before it.
                           ("pan120", 12), ("pan150", 6), ("pan200", 7), ("pan_d150", 8), ("pan_up120", 9)]:
            ours, mix = rows[name][:2]
            self.assertGreaterEqual(ours, mix + gain, f"{name}: {ours:.2f} dB against a plain mix's {mix:.2f} dB")
        # The worst 2 % of 32x32 squares, in dB: local faults that the whole-picture figure averages away.
        # A fast pan's edge strips (13 dB before the edge rule), a fence (11 dB before the half steps).
        for name, floor in [("pan90", 21), ("pan_up40", 31), ("chase56", 21), ("fence40", 19)]:
            self.assertGreaterEqual(rows[name][3], floor, f"{name}: its worst areas reach {rows[name][3]:.2f} dB")
        self.assertGreaterEqual(rows["still"][0], 60, "a still picture must come out unchanged")
        self.assertGreaterEqual(rows["cut"][2], 45, "at a cut the later frame must be shown, not a mix")
        # Two unrelated pictures that look alike are not told from fast motion: a mix for one frame is accepted
        # (the long search finds a little more chance likeness in them: 2.1 dB under a mix, 1.5 before it).
        self.assertGreaterEqual(rows["cut_soft"][0], rows["cut_soft"][1] - 2.5)

        # The generator's own check (a real frame held out and made again) must read what is true: its error
        # follows the error measured here against the scene's true middle frame, and it names the cause.
        w = run_scenes.S.world(1)
        hud, view = run_scenes.S.hud, run_scenes.S.view
        extra = [(f"pan{d}", hud(view(w, 300, 200)), hud(view(w, 300 + d, 200)), hud(view(w, 300 + d // 2, 200))) for d in (150, 400)]
        wanted = {"still", "pan16", "pan40", "chase56", "posts", "street", "fence40"}
        chosen = [s for group in (run_scenes.S.scenes, run_scenes.S.game_scenes) for s in group() if s[0] in wanted]
        checks = run_scenes.probe(str(exe), chosen + extra)
        for name, c in checks.items():
            self.assertLessEqual(c["error"], c["true"] * 1.15 + 0.001, f"{name}: the check reads {c['error']:.4f}, the truth is {c['true']:.4f}")
            self.assertGreaterEqual(c["error"], c["true"] * 0.55 - 0.001, f"{name}: the check reads {c['error']:.4f}, the truth is {c['true']:.4f}")
            self.assertAlmostEqual(c["why_fast"] + c["why_edge"] + c["why_match"] + c["why_new"], c["wrong"], delta=0.002, msg=name)
        self.assertEqual(checks["still"]["wrong"], 0.0)
        self.assertLess(checks["pan16"]["wrong"], 0.02, "a slow pan is made nearly everywhere right")
        self.assertLess(checks["pan150"]["wrong"], 0.25, "a 150 px pan is within the long search's reach (75 % wrong before it)")
        self.assertGreater(checks["pan400"]["why_fast"], 0.6, "a pan past the search's reach is named as whole areas lost")
        self.assertGreater(checks["posts"]["wrong"], 0.1, "thin posts crossing fast are the known weak spot: the check must see them")
        self.assertGreater(checks["posts"]["why_edge"], checks["posts"]["wrong"] * 0.8, "posts are wrong along lines, not over areas")


if __name__ == "__main__":
    unittest.main()

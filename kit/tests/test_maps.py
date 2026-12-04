"""Memory maps: the log reader, the probe's output, the doctor's check, and research/memory-maps/facts.json."""

from __future__ import annotations

import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

from helpers import FIXTURES, FakeAdb

from f7kit import cli, doctor, log, maps

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FACTS = os.path.join(REPO, "research", "memory-maps", "facts.json")
PROBE_C = os.path.join(REPO, "kit", "tools", "maplimit", "maplimit.c")
LABELS = {"[F7]", "[8E]", "[other]", "[doc]", "[vendor]", "[report]", "[inferred]", "[lead]"}
STATUSES = {"measured", "read", "inferred", "open", "superseded"}

# what f7-maplimit printed on the Linux test machine (research/memory-maps/results/), with pad lines as on a phone
PROBE_OUT = """f7-maplimit 1
kernel=6.6.77-android15-8-test
page_size=4096
sysctl=unreadable errno=13 (Permission denied)
baseline_lines=60 pad_lines=12 gate_lines=0 baseline_maps=48
splits=32741 stopped=ENOMEM
maps_at_stop=65530 lines_at_stop=65542 pad_lines=12 gate_lines=0
mmap_after_refusal=1 peak_maps=65531
limit=65530
In words: one process on this device may hold 65530 memory maps. This program's own /proc/self/maps has 12 line(s) that are not maps, so a count of lines reads that much high.
"""


def _log_text() -> str:
    with open(os.path.join(FIXTURES, "runner-maps.log"), encoding="utf-8") as fh:
        return fh.read()


def _slug(heading: str) -> str:
    """GitHub's anchor for a Markdown heading."""
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


class LogTest(unittest.TestCase):
    """The excerpt in fixtures/runner-maps.log is the map lines of the Fold 7's log of 1 Dec 2026, 23:30."""

    def setUp(self):
        self.p = maps.parse(_log_text())

    def test_parse(self):
        p = self.p
        self.assertEqual(p["sysctl"]["errno"], 13)
        self.assertFalse(p["sysctl"]["read"])
        self.assertEqual(p["sysctl"]["value"], 65530)
        self.assertTrue(p["arena"])
        self.assertEqual([s["lines"] for s in p["samples"]], [6431, 11767, 13945, 22900, 27371, 31694])
        last = p["samples"][-1]
        self.assertEqual((last["placed"], last["guest_anon"], last["outside"], last["kgsl"]), (4188, 14083, 13423, 3613))
        self.assertEqual(last["placed"] + last["guest_anon"] + last["outside"], last["lines"])
        self.assertEqual(last["live"]["pipelines"], 1875)
        self.assertEqual(last["live"]["image views"], 3161)
        self.assertEqual(last["live"]["memory allocations"], 4172)
        self.assertEqual(last["arena"]["live"], 2236)
        self.assertEqual(last["arena"]["refused"], 0)
        self.assertEqual(len(p["tables"]), 3)
        self.assertEqual(p["tables"][-1]["unmerged"], 1795)
        self.assertEqual(p["tables"][-1]["by_kind"]["outside:dmabuf"], 4044)
        self.assertEqual(maps.pad_lines(p), 631)          # 463 + 168, from the first table

    def test_analyze(self):
        rep = maps.analyze(self.p)
        self.assertEqual(rep["limit"], 65530)
        self.assertEqual(rep["limit_status"], "inferred")
        self.assertEqual(rep["peak"]["real"], 31694 - 631)
        self.assertEqual(rep["headroom"], 65530 - 31063)
        self.assertEqual(rep["verdict"], "ok")
        self.assertEqual(rep["biggest_rise"]["rise"], 8955)
        self.assertEqual(rep["rises_that_fit"], 3)
        text = maps.format_report(rep, "fold7")
        self.assertIn("631 lines", text)
        self.assertIn("66,161", text)
        self.assertIn("40 % step", text)
        self.assertEqual(maps.analyze(self.p, limit=40000)["verdict"], "danger")   # 31,063 is 78 % of 40,000
        self.assertEqual(maps.analyze(self.p, limit=60000)["verdict"], "watch")

    def test_no_lines(self):
        rep = maps.analyze(maps.parse("[dm] something else\n"))
        self.assertEqual(rep["verdict"], "no-data")
        self.assertIn("no 'memory maps:' line", maps.format_report(rep))

    def test_refused_arena_and_readable_sysctl(self):
        text = ("[dm] vm.max_map_count: 262144\n"
                "[dm] [vk] memory maps: 200000 of 262144 (vm.max_map_count, 76 %): placed memory 1 in 1 segments, "
                "guest block anonymous 1, outside the guest block 199998 (5 of them kgsl)\n"
                "[dm] [vk] driver arena: 9000 blocks live, 8000.0 of 8192 MiB carved, 9000 carved and 1 reused so far, "
                "12 refused (range full: malloc)\n")
        rep = maps.analyze(maps.parse(text))
        self.assertEqual((rep["limit"], rep["limit_status"]), (262144, "read by the app"))
        self.assertEqual(rep["verdict"], "danger")
        self.assertTrue(any("arena was full" in f for f in rep["findings"]))


class ProbeTest(unittest.TestCase):
    def test_parse_probe(self):
        r = maps.parse_probe(PROBE_OUT)
        self.assertEqual((r["limit"], r["pads"], r["sysctl"], r["page_size"]), (65530, 12, None, 4096))
        self.assertEqual(r["mmap_after_refusal"], 1)
        self.assertTrue(r["ok"])
        capped = maps.parse_probe("limit=at_least_5000\n")
        self.assertEqual((capped["limit"], capped["at_least"], capped["ok"]), (None, 5000, True))
        self.assertFalse(maps.parse_probe("f7-maplimit: not on the phone\n")["ok"])

    def test_judge_sysctl(self):
        self.assertEqual(maps.judge_sysctl("65530\n")["value"], 65530)
        j = maps.judge_sysctl("/system/bin/sh: cat: /proc/sys/vm/max_map_count: Permission denied\n")
        self.assertEqual((j["read"], j["why"]), (False, "denied"))
        self.assertIn("65,530", maps.describe_limit(j, None))
        self.assertIn("measured by f7-maplimit", maps.describe_limit(j, maps.parse_probe(PROBE_OUT)))

    def test_doctor_denied_then_probe(self):
        base = [("getprop", "[ro.product.model]: [SM-F966U1]\n[ro.build.version.sdk]: [36]\n"), ("getconf", "4096\n")]
        rep = doctor.run(FakeAdb(base + [("max_map_count", "cat: /proc/sys/vm/max_map_count: Permission denied\n")]))
        self.assertIsNone(rep["max_map_count"])
        self.assertEqual(rep["max_map_count_from"], "unread")
        msg = next(c["msg"] for c in rep["checks"] if c["item"] == "max_map_count")
        self.assertIn("not readable over adb (denied", msg)
        self.assertNotIn("Permission denied memory maps", msg)
        rep = doctor.run(FakeAdb(base + [("max_map_count", "Permission denied\n"), ("f7-maplimit", PROBE_OUT)]))
        self.assertEqual((rep["max_map_count"], rep["max_map_count_from"], rep["map_pad_lines"]), (65530, "f7-maplimit", 12))

    @unittest.skipUnless(sys.platform.startswith("linux") and (shutil.which("cc") or shutil.which("gcc")),
                         "needs Linux and a C compiler")
    def test_probe_builds_and_runs(self):
        cc = shutil.which("cc") or shutil.which("gcc")
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d, ignore_errors=True)
        exe = os.path.join(d, "f7-maplimit")
        subprocess.run([cc, "-O2", "-Wall", "-Wextra", "-Werror", "-std=c11", "-o", exe, PROBE_C], check=True)
        out = subprocess.run([exe, "--max", "3000"], check=True, capture_output=True, text=True, timeout=60).stdout
        r = maps.parse_probe(out)
        self.assertTrue(r["ok"], out)
        if r["at_least"] is not None:                   # the usual case: the cap came first
            self.assertGreaterEqual(r["at_least"], 2990)
        else:                                           # a machine whose limit is under 3,000
            self.assertLess(r["limit"], 3000)
        try:
            with open("/proc/sys/vm/max_map_count") as fh:
                sysctl = int(fh.read())
        except (OSError, ValueError):
            sysctl = None
        if sysctl and sysctl <= 300000:                 # the whole probe: a fraction of a second at 65,530
            full = maps.parse_probe(subprocess.run([exe], check=True, capture_output=True, text=True,
                                                   timeout=120).stdout)
            self.assertEqual(full["limit"], sysctl)
            self.assertEqual(full.get("mmap_after_refusal", 1), 1)    # absent when it could not be checked


class CliTest(unittest.TestCase):
    def run_cli(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cli.main(["--log-dir", self.root, "-q", *args])
        log.Session.current = None
        return rc, buf.getvalue()

    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)

    def test_maps_log(self):
        path = os.path.join(FIXTURES, "runner-maps.log")
        rc, out = self.run_cli("maps", "log", path)
        self.assertEqual(rc, cli.EXIT_OK)
        self.assertIn("OK: under half the limit", out)
        rc, out = self.run_cli("maps", "log", path, "--limit", "40000")
        self.assertEqual(rc, cli.EXIT_FAIL)
        self.assertIn("DANGER", out)
        rc, out = self.run_cli("maps", "log", path, "--json")
        self.assertEqual(json.loads(out)[0]["report"]["peak"]["real"], 31063)

    def test_maps_limit(self):
        class PushAdb(FakeAdb):
            def __init__(self, table):
                super().__init__(table)
                self.pushed = []

            def push(self, local, remote):
                self.pushed.append((local, remote))
                return ""
        fake = PushAdb([("max_map_count", "/system/bin/sh: cat: /proc/sys/vm/max_map_count: Permission denied\n"),
                        ("echo yes", "yes\n"), ("f7-maplimit 2>&1", PROBE_OUT)])
        probe = os.path.join(self.root, "f7-maplimit")
        with open(probe, "wb") as fh:
            fh.write(b"\x7fELF")
        with mock.patch.object(cli, "_adb", lambda args: fake):
            rc, out = self.run_cli("maps", "limit", "--probe", probe)
        self.assertEqual(rc, cli.EXIT_OK)
        self.assertEqual(fake.pushed, [(probe, maps.PROBE_REMOTE)])
        self.assertIn("65,530 memory maps per process, measured by f7-maplimit", out)
        self.assertIn("kernel 6.6.77-android15-8-test", out)
        bare = PushAdb([("max_map_count", "Permission denied\n"), ("echo yes", "no\n")])
        with mock.patch.object(cli, "_adb", lambda args: bare):
            rc, out = self.run_cli("maps", "limit")
        self.assertEqual(rc, cli.EXIT_FAIL)
        self.assertIn("not readable over adb", out)
        self.assertIn("To measure it", out)


class FactsTest(unittest.TestCase):
    """research/memory-maps/facts.json: every link of the chain resolves, and the kit carries the same numbers."""

    @classmethod
    def setUpClass(cls):
        with open(FACTS, encoding="utf-8") as fh:
            cls.doc = json.load(fh)
        cls.facts = {f["id"]: f for f in cls.doc["facts"]}
        cls.ledger = ""                                 # the claims ledger, and the notes that hold every claim id
        notes = os.path.join(REPO, "research", "fps", "notes")
        for path in [os.path.join(REPO, "research", "fps", "08-claims-ledger.md")] + sorted(
                os.path.join(notes, n) for n in os.listdir(notes) if n.endswith(".md")):
            with open(path, encoding="utf-8") as fh:
                cls.ledger += fh.read()

    def test_records(self):
        self.assertEqual(self.doc["schema"], "f7-facts/1")
        self.assertEqual(len(self.facts), len(self.doc["facts"]), "duplicate ids")
        for f in self.doc["facts"]:
            with self.subTest(fact=f["id"]):
                self.assertTrue(f["id"].startswith("maps-"))
                self.assertIn(f["label"], LABELS)
                self.assertIn(f["status"], STATUSES)
                self.assertTrue(f["statement"])
                for s in f["source"]:
                    self.assertIn(s["ref"], self.doc["sources"])
                if f["status"] in ("measured", "read"):
                    self.assertTrue(f["source"], "a measurement or a reading needs a source")
                if f["status"] == "inferred":
                    self.assertTrue(f["rests_on"], "an inference needs what it rests on")
                if f["status"] == "open":
                    self.assertTrue(f.get("settle"))
                if f["status"] == "superseded":
                    self.assertIn(f.get("superseded_by"), self.facts)
                if f["label"] == "[F7]":
                    self.assertIn("Fold 7", f.get("device", ""))

    def test_chain(self):
        for f in self.doc["facts"]:
            for dep in f["rests_on"]:
                with self.subTest(fact=f["id"], rests_on=dep):
                    if dep.startswith("ledger:"):
                        self.assertTrue(re.search(rf"\b{re.escape(dep[7:])}\b", self.ledger), dep)
                    else:
                        self.assertIn(dep, self.facts)
        state = {}                                      # no fact rests on itself, however far down

        def visit(i):
            if state.get(i) == 1:
                self.fail(f"a loop in rests_on through {i}")
            if state.get(i) == 2 or i not in self.facts:
                return
            state[i] = 1
            for dep in self.facts[i]["rests_on"]:
                visit(dep)
            state[i] = 2
        for i in self.facts:
            visit(i)

    def test_places(self):
        for key, s in self.doc["sources"].items():
            if not s["where"].startswith("http"):
                with self.subTest(source=key):
                    self.assertTrue(os.path.exists(os.path.join(REPO, s["where"])), s["where"])
        here = os.path.dirname(FACTS)
        anchors = {}
        for f in self.doc["facts"]:
            for old in f.get("supersedes", []):
                with self.subTest(fact=f["id"], supersedes=old["file"]):
                    self.assertTrue(os.path.exists(os.path.join(REPO, old["file"])))
            if "doc" in f:
                name, _, anchor = f["doc"].partition("#")
                with self.subTest(fact=f["id"], doc=f["doc"]):
                    if name not in anchors:
                        with open(os.path.join(here, name), encoding="utf-8") as fh:
                            anchors[name] = {_slug(h) for h in re.findall(r"^#+ (.+)$", fh.read(), re.M)}
                    if anchor:
                        self.assertIn(anchor, anchors[name])

    def test_kit_matches(self):
        f = self.facts
        self.assertEqual(f["maps-limit-kernel-default"]["value"], maps.KERNEL_DEFAULT_LIMIT)
        self.assertEqual(f["maps-limit-fold7"]["value"], maps.FOLD7_LIMIT)
        self.assertEqual(f["maps-limit-fold7"]["status"], maps.FOLD7_LIMIT_STATUS)
        self.assertEqual(f["maps-pad-mark"]["value"], maps.PAD_MARK)
        self.assertEqual(f["maps-banana-levels"]["value"], [lvl for lvl, _ in maps.BANANA_LEVELS])
        self.assertEqual(f["maps-pad-lines-fold7"]["value"], maps.pad_lines(maps.parse(_log_text())))
        with open(PROBE_C, encoding="utf-8") as fh:
            self.assertIn(f'#define PAD_MARK "{maps.PAD_MARK}"', fh.read())


if __name__ == "__main__":
    unittest.main()

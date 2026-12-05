"""chain-inbox/rejected-data/: every staged line that did not pass, kept for review (kit/f7kit/rejected.py)."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import judge, prep, rejected, schemas  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def rec(sid, verdicts, status):
    return {"id": sid, "folder": "f", "file": "chain-inbox/f/data.md", "row": 3, "data": f"fact {sid}",
            "label": "[F7]", "source": {"cell": "a log"}, "digest": "abc", "status": status,
            "judged": {"run": "1", "at": "2026-12-05T00:00:00Z", "model": "m", "prompt_version": "j8",
                       "procedure": "p2", "verdicts": {q: {"v": v, "r": f"why {q}"}
                                                       for q, v in zip(judge.VERDICTS, verdicts)}}}


P, F, U = judge.PASS, judge.FAIL, judge.UNSURE


class RejectedTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        (self.tmp / "chain-inbox").mkdir()
        self.lines = {"f": [rec("AD1", [P, P, P, P], "passed"), rec("AD2", [P, F, U, P], "has a fail"),
                            rec("AD3", [U, P, P, P], "needs a person")]}

    def test_fails_and_cannot_tells_are_collected_and_passes_are_not(self):
        out = rejected.write(self.tmp, self.lines, today="2026-12-05")
        self.assertEqual([(e["id"], e["kind"]) for e in out], [("AD2", "failed"), ("AD3", "unsure")])
        self.assertEqual([a["question"] for a in out[0]["answers"]], ["one_fact", "faithful"])  # fails first
        d = self.tmp / rejected.OUT
        self.assertIn("### AD2", (d / "failed.md").read_text(encoding="utf-8"))
        self.assertIn("why one_fact", (d / "failed.md").read_text(encoding="utf-8"))
        self.assertIn("### AD3", (d / "unsure.md").read_text(encoding="utf-8"))
        self.assertNotIn("AD1", (d / "failed.md").read_text(encoding="utf-8") + (d / "unsure.md").read_text())
        self.assertIn("1 lines failed, 1 need a person", (d / "README.md").read_text(encoding="utf-8"))

    def test_a_line_that_passes_drops_out_and_one_that_leaves_the_inbox_stays(self):
        rejected.write(self.tmp, self.lines, today="2026-12-05")
        later = {"f": [rec("AD3", [P, P, P, P], "passed")]}     # AD3 fixed; AD2 deleted from the inbox
        out = rejected.write(self.tmp, later, today="2026-12-07")
        self.assertEqual([(e["id"], e["gone_since"], e["first_seen"]) for e in out], [("AD2", "2026-12-07", "2026-12-05")])
        again = rejected.write(self.tmp, later, today="2026-12-09")
        self.assertEqual(again[0]["gone_since"], "2026-12-07")
        self.assertIn("left the inbox 2026-12-07", (self.tmp / rejected.OUT / "failed.md").read_text(encoding="utf-8"))

    def test_an_audit_problem_counts_as_failed(self):
        (self.tmp / "chain-inbox" / "audit.json").write_text(json.dumps(
            {"staged": [{"id": "AD1", "ok": False, "problems": ["no label"]}]}), encoding="utf-8")
        out = rejected.write(self.tmp, self.lines, today="2026-12-05")
        self.assertEqual(out[0]["id"], "AD1")
        self.assertEqual(out[0]["audit"], ["no label"])

    def test_the_folder_is_never_read_as_staged_lines_and_passes_its_schema(self):
        rejected.write(self.tmp, self.lines, today="2026-12-05")
        (self.tmp / rejected.OUT / "copy.md").write_text("| ID | Data |\n|---|---|\n| AD9 | x |\n", encoding="utf-8")
        self.assertEqual(judge.staged_files(self.tmp), [])
        shutil.copytree(ROOT / schemas.SCHEMAS, self.tmp / schemas.SCHEMAS)
        self.assertEqual(schemas.validate_all(self.tmp).get("chain-inbox/rejected-data/lines.json"), [])

    def test_the_repository_folder_matches_the_judges_latest_verdicts(self):
        from f7kit import staged_lines
        doc = json.loads((ROOT / rejected.OUT / "lines.json").read_text(encoding="utf-8"))
        now = rejected.build(ROOT, staged_lines.collect(ROOT), doc["lines"], today="2026-12-05")
        self.assertEqual(sorted(e["id"] for e in now), sorted(e["id"] for e in doc["lines"]))


if __name__ == "__main__":
    unittest.main()

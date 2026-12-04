"""The no-AI prep: the pool's staged lines and the audit of the inbox."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import prep  # noqa: E402
from f7kit.chain import Chain  # noqa: E402


class PrepTest(unittest.TestCase):
    def test_every_staged_line_passes_the_audit(self):
        c = Chain()
        bad = [l for l in prep.audit(c.root or c.folder.parent, c)["staged"] if not l["ok"]]
        self.assertEqual(bad, [], "fix the staged lines, then run python3 kit/f7.py chain prep")

    def test_the_checks_catch_private_details(self):
        self.assertTrue(prep.PRIVATE["time zone"].search("at 09:00 EST"))
        self.assertTrue(prep.PRIVATE["e-mail address"].search("someone@example.com"))
        self.assertFalse(prep.PRIVATE["time zone"].search("15 steps from 1,200 MHz"))
        self.assertTrue(prep.STAGED_ID.match("PD12") and not prep.STAGED_ID.match("D5.3"))
        # software names and ordinary words are not personal details
        self.assertFalse(prep.PRIVATE["e-mail address"].search("vendor.samsung.hardware.thermal@1.0 and health@2.1-service"))
        self.assertFalse(prep.PRIVATE["device serial"].search("Reproducibility Guidelines; recommended"))
        self.assertTrue(prep.PRIVATE["device serial"].search("serial R5CX12AB34C"))
        self.assertFalse(prep.PRIVATE["time zone"].search('SSRM "PST … (W:15)"'))
        self.assertFalse(prep.PRIVATE["home or temp path"].search("/data/local/tmp/dolphin and /tmp/perf-1.map"))
        self.assertTrue(prep.PRIVATE["home or temp path"].search("/home/user/x"))

    def test_the_plan_is_current_and_names_every_link(self):
        """chain-inbox/PLAN.md is what `chain plan --write` writes now, and it has a row for every link."""
        from f7kit import plan
        c = Chain()
        root = c.root
        text = plan.render_plan(plan.plan(root, c), c)
        for n in c.links:
            self.assertIn(f"\n| {n} | ", text)
        self.assertIn("## Room on each page", text)
        self.assertEqual((root / "chain-inbox" / "PLAN.md").read_text(encoding="utf-8"), text,
                         "a staged line or a chain page changed: run python3 kit/f7.py chain plan --write")


if __name__ == "__main__":
    unittest.main()

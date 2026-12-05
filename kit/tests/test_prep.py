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
        self.assertTrue(prep.PRIVATE["time zone"].search("2026-12-04T03:16:00+14:00"))      # an ISO offset
        self.assertFalse(prep.PRIVATE["time zone"].search("03:16-03:24, 03:16:00+00:00"))    # a range; UTC
        self.assertTrue(prep.PRIVATE["device serial"].search("R5CX12ABCDE"))
        self.assertFalse(prep.PRIVATE["device serial"].search("runCatching, refreshRate, relaunching"))
        self.assertFalse(prep.PRIVATE["e-mail address"].search("Qualcomm's V@0800.72"))
        self.assertTrue(prep.STAGED_ID.match("PD12") and not prep.STAGED_ID.match("D5.3"))


if __name__ == "__main__":
    unittest.main()

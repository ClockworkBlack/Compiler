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
        serial = prep.PRIVATE["device serial"]
        self.assertTrue(serial.search("adb -s R5CX12ABC3D shell") and serial.search("ro.serialno=abc123"))
        for word in ("reservation", "reproducing", "resolutions", "Resurrected", "RESOLUTIONS"):
            self.assertFalse(serial.search(word), word)
        self.assertTrue(prep.STAGED_ID.match("PD12") and not prep.STAGED_ID.match("D5.3"))


if __name__ == "__main__":
    unittest.main()

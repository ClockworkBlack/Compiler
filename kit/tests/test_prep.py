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
        self.assertTrue(prep.PRIVATE["home or temp path"].search("saved to `/tmp/claude-0/x/scratchpad/y`"))
        self.assertFalse(prep.PRIVATE["home or temp path"].search("https://docs.example.com/nav/home/sdp.html"))
        self.assertTrue(prep.PRIVATE["time zone"].search("TZ=America/Chicago"))
        self.assertFalse(prep.PRIVATE["time zone"].search("sold in Asia/Pacific and Europe/Africa"))

    def test_whole_inbox_files_hold_no_personal_detail(self):
        """A note, a table or a script beside a slice is as public as the slice: every file is scanned."""
        c = Chain()
        self.assertEqual(prep.scan_files(c.root or c.folder.parent), [],
                         "take the detail out of the file, then run python3 kit/f7.py chain prep")

    def test_the_file_scan_finds_a_detail_outside_a_table(self):
        import tempfile
        from pathlib import Path
        root = Path(tempfile.mkdtemp(prefix="f7-prep-"))
        folder = root / "chain-inbox" / "2026-12-04-x"
        folder.mkdir(parents=True)
        (folder / "note.md").write_text("# Note\n\nCopies are in /tmp/claude-0/abc/scratchpad/x.\n\nSeen at 9 Dec 10:15.\n",
                                        encoding="utf-8")
        (folder / "run.sh").write_text("#!/bin/sh\n# mail someone@example.com\n", encoding="utf-8")
        (root / "chain-inbox" / "AUDIT.md").write_text("| X | /home/user/x |\n", encoding="utf-8")
        found = prep.scan_files(root)
        self.assertEqual([(f["where"], f["what"]) for f in found],
                         [("chain-inbox/2026-12-04-x/note.md:3", "possible home or temp path"),
                          ("chain-inbox/2026-12-04-x/run.sh:2", "possible e-mail address")])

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

    def test_the_plan_reads_which_chain_lines_a_staged_line_contests(self):
        """The words of a Belongs to cell say what a staged line does to each chain line it names."""
        from f7kit.plan import contested_ids
        self.assertEqual(contested_ids("link 5: contradicts C5.13 and L5.26 (the chain lines are older); refines L5.25"),
                         ["C5.13", "L5.26"])
        self.assertEqual(contested_ids("link 13; corrects D13.18's count"), ["D13.18"])
        self.assertEqual(contested_ids("link 5: answers O9.1, adds to D5.38"), ["O9.1"])
        self.assertEqual(contested_ids("link 5: O9.2 is answered for Auto, not for the plan's 150 (Medium)"), ["O9.2"])
        self.assertEqual(contested_ids("link 5: O9.2 (answered for Auto only); link 7: L7.16"), ["O9.2"])
        self.assertEqual(contested_ids("link 19: updates D19.10 for releases after 2609b"), ["D19.10"])
        self.assertEqual(contested_ids("link 12; adds to D12.7; confirms L12.4; with C12.3"), [])
        self.assertEqual(contested_ids("link 7: refines C7.1; link 5: C5.4"), [])
        self.assertEqual(contested_ids(""), [])
        c = Chain()
        from f7kit import plan
        moves = {m["id"]: m for m in plan.plan(c.root, c)["moves"]}
        for i in moves:
            self.assertIn(i, c.rows)
        p = plan.plan(c.root, c)
        text = plan.render_plan(p, c)
        self.assertIn("## Chain lines a staged line says it contradicts, corrects, updates or answers", text)
        # a fact staged under two IDs waits once
        waiting = {i for l in p["links"] for i in l["lines"]} | set(p["no_link"])
        self.assertFalse(waiting & set(p["twins"]))
        self.assertIn("staged again as", text)


if __name__ == "__main__":
    unittest.main()

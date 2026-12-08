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
        result = prep.audit(c.root or c.folder.parent, c)
        bad = [l for l in result["staged"] if not l["ok"]]
        self.assertEqual(bad, [], "fix the staged lines, then run python3 kit/f7.py chain prep")
        # the queue counts every status a section can have, the sections a staged line cites included
        from f7kit.chainindex import STAGED, STATUSES
        self.assertTrue(all(tuple(v) == STATUSES for v in result["queue"].values()))
        self.assertGreater(sum(v[STAGED] for v in result["queue"].values()), 0)

    def test_the_audit_s_queue_table_has_a_staged_column(self):
        from f7kit.chainindex import NEEDS_LABEL, NOTHING, READY, STAGED
        q = {"research/a": {READY: 1, NEEDS_LABEL: 2, STAGED: 3, NOTHING: 4},
             "research/b": {READY: 0, NEEDS_LABEL: 1, STAGED: 10, NOTHING: 0}}
        text = prep.render_audit({"staged": [], "queue": q, "files": []})
        self.assertIn("| Folder | Ready | Needs a label | Staged | Nothing |\n|---|---|---|---|---|\n", text)
        self.assertIn("| research/a | 1 | 2 | 3 | 4 |", text)
        self.assertIn("| all | 1 | 3 | 13 | 4 |", text)

    def test_the_checks_catch_private_details(self):
        self.assertTrue(prep.PRIVATE["time zone"].search("at 09:00 EST"))
        self.assertTrue(prep.PRIVATE["e-mail address"].search("someone@example.com"))
        self.assertFalse(prep.PRIVATE["time zone"].search("15 steps from 1,200 MHz"))
        self.assertTrue(prep.PRIVATE["time zone"].search("2026-12-04T03:16:00+14:00"))      # an ISO offset
        self.assertFalse(prep.PRIVATE["time zone"].search("03:16-03:24, 03:16:00+00:00"))    # a range; UTC
        self.assertFalse(prep.PRIVATE["time zone"].search("03:16:09-03:24:39: four lines"))  # a range with seconds
        self.assertTrue(prep.PRIVATE["time zone"].search("03:16:09-03:00 and 03:16:09+05:30."))  # offsets still caught
        self.assertTrue(prep.PRIVATE["device serial"].search("R5CX12ABCDE"))
        self.assertFalse(prep.PRIVATE["device serial"].search("runCatching, refreshRate, relaunching"))
        self.assertFalse(prep.PRIVATE["e-mail address"].search("Qualcomm's V@0800.72"))
        self.assertTrue(prep.STAGED_ID.match("PD12") and not prep.STAGED_ID.match("D5.3"))
        # software names and ordinary words are not personal details
        self.assertFalse(prep.PRIVATE["e-mail address"].search("vendor.samsung.hardware.thermal@1.0 and health@2.1-service"))
        self.assertFalse(prep.PRIVATE["device serial"].search("Reproducibility Guidelines; recommended"))
        self.assertTrue(prep.PRIVATE["device serial"].search("serial R5CX12AB34C"))
        self.assertTrue(prep.PRIVATE["device serial"].search("adb -s R5CX12AB34Z shell"))
        self.assertFalse(prep.PRIVATE["device serial"].search("robustness2 and swapchain"))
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

    def test_the_firmness_order_knows_every_label(self):
        """A label the chain accepts must have a place in both firmness orders: a missing one made the staged list's
        writer fail and the audit rank the line as its weakest (5 Dec 2026, when [F7-other] was added)."""
        from f7kit import inbox
        from f7kit.chain import LABELS
        for order in (prep.FIRMNESS, inbox.FIRMNESS):
            self.assertEqual(sorted(order), sorted(LABELS))
        # another person's Fold 7 stands firmer than another device and below this phone's own data
        self.assertLess(prep.FIRMNESS.index("[8E]"), prep.FIRMNESS.index("[F7-other]"))
        self.assertLess(prep.FIRMNESS.index("[F7-other]"), prep.FIRMNESS.index("[F7]"))
        self.assertEqual(inbox.weakest(["[F7]", "[F7-other]"]), "[F7-other]")
        self.assertEqual(inbox.label_of("[F7-other] (a reviewer's Fold 7)"), ["[F7-other]"])

    def test_the_plan_is_current_and_names_every_link(self):
        """chain-inbox/PLAN.md is what `chain plan --write` writes now, and it has a row for every link."""
        from f7kit import plan
        from f7kit.manifest import ManifestError
        c = Chain()
        root = c.root
        p = plan.plan(root, c)
        text = plan.render_plan(p, c)
        for n in c.links:
            self.assertIn(f"\n| {n} | ", text)
        self.assertIn("## Room on each page", text)
        self.assertEqual((root / "chain-inbox" / "PLAN.md").read_text(encoding="utf-8"), text,
                         "a staged line or a chain page changed: run python3 kit/f7.py chain plan --write")
        # `chain plan N`: one link's staged lines; a link with no row is a usage error, not a crash (StopIteration)
        self.assertIn("## Link 5: the staged lines", plan.render_plan(p, c, 5))
        with self.assertRaisesRegex(ManifestError, "^no link 99 "):
            plan.render_plan(p, c, 99)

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

    def test_the_plan_counts_only_what_waits(self):
        """A rejected claim (an X line) is kept so it is not staged again, and never waits; a logic or conclusion
        line with no link of its own is counted where most of the staged lines it follows from belong."""
        from f7kit import plan
        self.assertEqual(plan.named_staged("HD10–HD13, RL9; rejected HX2–HX4"), ["HD10", "HD11", "HD12", "HD13", "RL9"])
        self.assertEqual(plan.named_staged("RD36-38 and QAD5"), ["RD36", "RD37", "RD38", "QAD5"])
        lines = [{"id": "ZD1", "kind": "D", "links": [5], "from": ""}, {"id": "ZD2", "kind": "D", "links": [10], "from": ""},
                 {"id": "ZD3", "kind": "D", "links": [10], "from": ""}, {"id": "ZD4", "kind": "D", "links": [], "from": ""},
                 {"id": "ZL1", "kind": "L", "links": [], "from": "ZD1, ZD2, ZD3"},
                 {"id": "ZL2", "kind": "L", "links": [], "from": "ZD1, ZD2"},        # a tie: the first named wins
                 {"id": "ZC1", "kind": "C", "links": [], "from": "ZL1"},             # through a logic line
                 {"id": "ZL3", "kind": "L", "links": [], "from": "ZD4, the phone"},  # nothing to take a link from
                 {"id": "ZO1", "kind": "O", "links": [], "from": "ZD1"}]             # an open item keeps its own
        self.assertEqual(plan.inherit_links(lines), ["ZL1", "ZL2", "ZC1"])
        self.assertEqual({l["id"]: l["links"] for l in lines if l["kind"] != "D"},
                         {"ZL1": [10], "ZL2": [5], "ZC1": [10], "ZL3": [], "ZO1": []})
        c = Chain()
        p = plan.plan(c.root, c)
        waiting = {i for l in p["links"] for i in l["lines"]} | set(p["no_link"])
        self.assertTrue(p["rejected"])
        self.assertFalse(waiting & set(p["rejected"]))
        self.assertTrue(set(p["inherited"]) <= waiting)
        self.assertIn("claims the checkers rejected", plan.render_plan(p, c))

    def test_an_open_item_is_counted_under_a_link(self):
        """An open item that names no link goes where the staged lines its row names belong, or else where its
        slice was cut for; one in a file that is no slice of a link keeps none."""
        import tempfile
        from pathlib import Path
        from f7kit import plan
        root = Path(tempfile.mkdtemp(prefix="f7-plan-"))
        folder = root / "chain-inbox" / "b"
        folder.mkdir(parents=True)
        (folder / "research-x-link7-02.md").write_text(
            "| ZO1 | missing | read it; expected as ZD1 and ZD2 | phone | decides |\n| ZO2 | missing | ask | adb | decides |\n",
            encoding="utf-8")
        (folder / "notes.md").write_text("| ZO3 | missing | ask | adb | decides |\n", encoding="utf-8")
        lines = [{"id": "ZD1", "kind": "D", "links": [5], "where": "x:1"}, {"id": "ZD2", "kind": "D", "links": [5], "where": "x:1"},
                 {"id": "ZO1", "kind": "O", "links": [], "where": "chain-inbox/b/research-x-link7-02.md:1"},
                 {"id": "ZO2", "kind": "O", "links": [], "where": "chain-inbox/b/research-x-link7-02.md:2"},
                 {"id": "ZO3", "kind": "O", "links": [], "where": "chain-inbox/b/notes.md:1"}]
        self.assertEqual(plan.place_open_items(lines, root, {5, 7}), ["ZO1", "ZO2"])
        self.assertEqual([l["links"] for l in lines[2:]], [[5], [7], []])
        c = Chain()
        p = plan.plan(c.root, c)
        waiting = {i for l in p["links"] for i in l["lines"]}
        self.assertTrue(p["placed"])
        self.assertTrue(set(p["placed"]) <= waiting | set(p["twins"]))
        self.assertFalse(set(p["placed"]) & set(p["no_link"]))


if __name__ == "__main__":
    unittest.main()

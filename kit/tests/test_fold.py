"""chain fold: staged lines written into the chain by decisions, exactly and with their trail."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from f7kit import chain, fold  # noqa: E402
from test_chain import fixture  # noqa: E402

SLICE = """# notes, link 1: a test slice

> **Slice:** `notes-link1` · **Prefix:** `TT` · **Sections:** 1 · **Prepared:** 5 Dec 2026 · **Checked at the source:** 2 of 2 data lines

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2.1 | [notes](../../chain/notes.md), section 2.1 | TTD1, TTD2, TTD3 | D1.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TTD1 | The phone read 46.0 °C on a second day | [F7] | repo | [notes](../../chain/notes.md), section 2.1 | link 1; refines D1.1 |
| TTD2 | The phone read 45.0 °C | [F7] | repo | [notes](../../chain/notes.md), section 2.1 | link 1; same as D1.1 |
| TTD3 | A rumour about a fix | [lead] | report | [notes](../../chain/notes.md), section 2 | link 1 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TTL1 | The limit holds on a second day | TTD1, D1.5 | link 1 |
| TTL2 | The rumour holds | TTD3 | link 1 |
"""


def tree():
    c = fixture(outside={"chain-inbox/t/notes-link1.md": SLICE, "chain-inbox/FOLDED.tsv": "staged_id\tchain_id\tdate\thow_checked\n"})
    return c.root


def run(root, decisions, write=True):
    path = Path(tempfile.mkdtemp()) / "d.jsonl"
    path.write_text("\n".join(json.dumps(d) for d in decisions) + "\n", encoding="utf-8")
    return fold.fold(root, [path], "2026-12-05", write=write)


D1 = {"staged": "TTD1", "action": "fold", "link": 1, "kind": "D", "checked": "repo: notes.md 2.1, read 5 Dec",
      "cells": {"fact": "The phone read 46.0 °C on a second day", "label": "[F7]",
                "source": "[notes](../../chain/notes.md), section 2.1"},
      "marks": [{"id": "D1.1", "how": "refined", "note": "a second day, 1 °C higher"}]}
L1 = {"staged": "TTL1", "action": "fold", "link": 1, "kind": "L", "checked": "follows from TTD1 and D1.5",
      "cells": {"from": "TTD1, D1.5", "therefore": "The limit holds on a second day"}}


class FoldTest(unittest.TestCase):
    def test_a_fold_writes_rows_marks_and_the_trail(self):
        root = tree()
        res = run(root, [D1, L1, {"staged": "TTD2", "action": "held", "same_as": "D1.1", "checked": "same reading"},
                         {"staged": "TTD3", "action": "hold", "reason": "a rumour: no source"},
                         {"staged": "TTL2", "action": "hold", "reason": "rests on TTD3"}])
        self.assertEqual(res.problems, [])
        self.assertEqual(res.folded, [("TTD1", "D1.6"), ("TTL1", "L1.4")])
        self.assertEqual(res.held, [("TTD2", "D1.1")])
        c = chain.Chain(root / "chain", root=root)
        self.assertEqual(c.check(), [])
        self.assertEqual(c.rows["D1.6"].cells["source"], "[notes](notes.md), section 2.1", "the link is rebased to chain/")
        self.assertEqual(c.rows["L1.4"].cells["from"], "D1.6, D1.5", "a staged ID becomes the chain ID it got")
        self.assertTrue(c.rows["D1.1"].cells["fact"].endswith("Refined by D1.6."), "the marked line takes the short mark")
        self.assertTrue(c.rows["D1.6"].cells["fact"].endswith("Refines D1.1: a second day, 1 °C higher."),
                        "the note goes on the new line, whose page has room")
        self.assertEqual(c.rows["D1.6"].cells["fact"],
                         "The phone read 46.0 °C on a second day. Refines D1.1: a second day, 1 °C higher.",
                         "a fact that ends without a full stop gets one before the note")
        self.assertTrue(c.rows["D1.1"].stands)
        folded = fold.folded_map(root)
        self.assertEqual(folded, {"TTD1": "D1.6", "TTL1": "L1.4", "TTD2": "D1.1"})
        held = (root / fold.HELD).read_text(encoding="utf-8")
        self.assertIn("TTD3\t2026-12-05\ta rumour: no source", held)
        slice_text = (root / "chain-inbox/t/notes-link1.md").read_text(encoding="utf-8")
        for gone in ("| TTD1 |", "| TTD2 |", "| TTL1 |"):
            self.assertNotIn(gone, slice_text)
        for stays in ("| TTD3 |", "| TTL2 |", "TTD1, TTD2, TTD3"):
            self.assertIn(stays, slice_text)
        self.assertIn("**Checked at the source:** 0 of 1 data lines (as staged: 2 of 2)", slice_text,
                      "the meta block counts the lines that stay, and keeps the count as staged")
        # the second run sees them as folded
        res = run(root, [dict(D1)], write=False)
        self.assertIn("TTD1 is not a staged line (folded already as D1.6)", res.problems[0])

    def test_a_dry_run_writes_nothing(self):
        root = tree()
        before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
        res = run(root, [D1, L1], write=False)
        self.assertEqual(res.folded, [("TTD1", "D1.6"), ("TTL1", "L1.4")])
        self.assertEqual({p: p.read_bytes() for p in root.rglob("*") if p.is_file()}, before)

    def test_a_line_that_rests_on_a_line_left_out_is_held_back(self):
        root = tree()
        res = run(root, [L1])
        self.assertEqual(res.folded, [])
        self.assertEqual(res.holds, [("TTL1", "names staged lines that are not folded in: TTD1")])
        self.assertNotIn("L1.4", chain.Chain(root / "chain", root=root).rows)

    def test_a_replaced_line_leaves_work_that_an_edit_does(self):
        root = tree()
        d = dict(D1, marks=[{"id": "D1.1", "how": "replaced", "note": "the second day's reading is newer"}])
        res = run(root, [d])
        self.assertTrue(any("L1.1 still rests on D1.1" in p for p in res.problems), "the chain must hold after a write")
        self.assertIn("nothing was written", res.problems)
        res = run(root, [d, {"edit": "L1.1", "column": "from", "old": "D1.1", "new": "D1.6"}])
        self.assertEqual(res.problems, [])
        c = chain.Chain(root / "chain", root=root)
        self.assertEqual(c.rows["D1.1"].state, "replaced")
        self.assertEqual(c.rows["D1.1"].replaced_by, ["D1.6"])
        self.assertTrue(c.rows["D1.1"].cells["fact"].startswith('**Replaced by D1.6.** Was: "The phone read 45.0 °C"'))
        self.assertTrue(c.rows["D1.6"].cells["fact"].endswith("Replaces D1.1: the second day's reading is newer."))
        self.assertEqual(c.check(), [])

    def test_a_full_page_opens_the_next(self):
        root = tree()
        old = chain.LINK_BUDGET
        try:
            c = chain.Chain(root / "chain", root=root)
            chain.LINK_BUDGET = chain.counted_bytes("01-one.md", c.texts["01-one.md"]) + fold.MARGIN + 20
            res = run(root, [D1, L1])
            self.assertEqual(res.problems, [])
            self.assertEqual(res.pages, ["01-one.2.md"])
            c = chain.Chain(root / "chain", root=root)
            self.assertEqual(c.rows["D1.6"].file, "01-one.2.md")
            self.assertEqual(c.rows["L1.4"].file, "01-one.2.md")
            self.assertEqual(c.check(), [])
        finally:
            chain.LINK_BUDGET = old

    def test_one_staged_line_may_become_several_and_a_twin_follows_its_fact(self):
        root = tree()
        split = {"staged": "TTD1", "action": "fold", "link": 1, "checked": "repo: notes.md 2.1",
                 "parts": [{"kind": "D", "cells": {"fact": "The phone read 46.0 °C", "label": "[F7]",
                                                   "source": "[notes](../../chain/notes.md), section 2.1"}},
                           {"kind": "D", "cells": {"fact": "It was the second day", "label": "[F7]",
                                                   "source": "[notes](../../chain/notes.md), section 2.1"}}]}
        twin = {"staged": "TTD2", "action": "held", "same_as": "TTD1", "checked": "staged twice"}
        res = run(root, [split, twin, L1])
        self.assertEqual(res.problems, [])
        self.assertEqual(res.folded, [("TTD1", "D1.6, D1.7"), ("TTL1", "L1.4")])
        self.assertEqual(res.held, [("TTD2", "D1.6, D1.7")])
        c = chain.Chain(root / "chain", root=root)
        self.assertEqual(c.rows["L1.4"].grounds, ["D1.6", "D1.7", "D1.5"])
        self.assertEqual(c.check(), [])
        # a twin of a line held back is held back too
        root = tree()
        res = run(root, [{"staged": "TTD1", "action": "hold", "reason": "unread"}, twin], write=False)
        self.assertIn(("TTD2", "held as the same fact as TTD1, which is held back: unread"), res.holds)

    def test_words_shaped_like_staged_ids_are_not_staged_ids(self):
        """CRC32, ARM64 or AVX2 are names, not staged lines: only a staged or folded line's ID counts as one."""
        root = tree()
        d = dict(D1, cells=dict(D1["cells"], fact="The CRC32 and ARM64 paths read 46.0 °C, as TTD3 says"))
        res = run(root, [d], write=False)
        self.assertEqual(res.holds, [("TTD1", "names staged lines that are not folded in: TTD3")])
        d = dict(D1, cells=dict(D1["cells"], fact="The CRC32 and ARM64 paths, with CC4 and LD7, read 46.0 °C"))
        res = run(root, [d], write=False)
        self.assertEqual(res.folded, [("TTD1", "D1.6")])

    def test_only_ids_the_decisions_name_are_rewritten(self):
        """A word shaped like a staged ID that happens to be some earlier fold's ID (MD5 became D18.85 on 5 Dec;
        SL6 is also a check's name) stays as written in free text, unless this run's decisions name it: as a
        decision's staged line, or in a From, Rests on or It decides cell. Those cells always take the chain ID."""
        root = tree()
        with open(root / fold.FOLDED, "a", encoding="utf-8") as f:
            f.write("MD5\tD1.5\t2026-12-05\tan earlier fold\nSL6\tL1.1\t2026-12-05\tan earlier fold\n"
                    "RD9\tD1.1\t2026-12-05\tan earlier fold\n")
        d = dict(D1, cells=dict(D1["cells"], fact="An MD5 of the log matched; the phone read 46.0 °C",
                                source="[notes](../../chain/notes.md), section 2.1 (and check SL6)"))
        later = {"staged": "TTL1", "action": "fold", "link": 1, "kind": "L", "checked": "follows from TTD1 and RD9",
                 "cells": {"from": "TTD1, RD9", "therefore": "As RD9 and TTD1 show, the limit holds on a second day"}}
        res = run(root, [d, later,
                         {"edit": "L1.2", "column": "therefore", "old": "Other phones agree",
                          "new": "Other phones agree (their MD5 sums match)"},
                         {"edit": "L1.2", "column": "from", "old": "D1.3, D1.5", "new": "D1.3, D1.5, RD9"}])
        self.assertEqual(res.problems, [])
        c = chain.Chain(root / "chain", root=root)
        self.assertEqual(c.rows["D1.6"].cells["fact"], "An MD5 of the log matched; the phone read 46.0 °C. "
                         "Refines D1.1: a second day, 1 °C higher.", "MD5 is a hash here, not a line")
        self.assertEqual(c.rows["D1.6"].cells["source"], "[notes](notes.md), section 2.1 (and check SL6)")
        self.assertEqual(c.rows["L1.4"].cells["from"], "D1.6, D1.1", "a From cell takes every chain ID")
        self.assertEqual(c.rows["L1.4"].cells["therefore"], "As D1.1 and D1.6 show, the limit holds on a second day",
                         "an ID a decision names is rewritten in the text too")
        self.assertEqual(c.rows["L1.2"].cells["therefore"], "Other phones agree (their MD5 sums match)")
        self.assertEqual(c.rows["L1.2"].cells["from"], "D1.3, D1.5, D1.1")
        self.assertEqual(c.check(), [])

    def test_text_in_backticks_keeps_its_spaces(self):
        """A cell is one line with single spaces, except inside backticks, where log text is quoted as written
        (gtest's `[  PASSED  ]`, DXVK's `Driver   :`); a line break there is a space, as in Markdown."""
        self.assertEqual(fold.cell_text("DXVK logs  `Driver   : Turnip`\nand  `[  PASSED  ] 3 tests.`  "),
                         "DXVK logs `Driver   : Turnip` and `[  PASSED  ] 3 tests.`")
        self.assertEqual(fold.cell_text("`a  |  b`\n`c\n  d`"), "`a  \\|  b` `c   d`", "pipes escaped, breaks made spaces")
        self.assertEqual(fold.cell_text("an odd ` backtick  here"), "an odd ` backtick here", "no span: collapsed")
        self.assertEqual(fold.cell_text("``a ` b``   and  ``c  d``"), "``a ` b`` and ``c  d``")
        root = tree()
        d = dict(D1, cells=dict(D1["cells"], fact="DXVK wrote `Driver   : Turnip` and the phone read 46.0 °C"))
        res = run(root, [d, {"edit": "L1.1", "column": "therefore", "old": "The phone sits at its limit",
                             "new": "The phone sits at its limit (`[  PASSED  ]`)"}])
        self.assertEqual(res.problems, [])
        c = chain.Chain(root / "chain", root=root)
        self.assertTrue(c.rows["D1.6"].cells["fact"].startswith("DXVK wrote `Driver   : Turnip` and the phone"))
        self.assertTrue(c.rows["D1.1"].cells["fact"].endswith("Refined by D1.6."))
        self.assertEqual(c.rows["L1.1"].cells["therefore"], "The phone sits at its limit (`[  PASSED  ]`)")
        # a later mark rewrites the cell: the spaces survive it
        res = run(root, [{"staged": "TTD2", "action": "fold", "link": 1, "kind": "D", "checked": "repo",
                          "cells": {"fact": "The phone read 45.0 °C", "label": "[F7]", "source": "notes"},
                          "marks": [{"id": "D1.6", "how": "refined", "note": "x"}]}])
        self.assertEqual(res.problems, [])
        c = chain.Chain(root / "chain", root=root)
        self.assertTrue(c.rows["D1.6"].cells["fact"].startswith("DXVK wrote `Driver   : Turnip` and the phone"))
        self.assertTrue(c.rows["D1.6"].cells["fact"].endswith("Refined by D1.7."))

    def test_a_write_that_fails_puts_everything_back(self):
        """All or nothing: marks and edits past a full page's reserve, or an edit that cannot apply, leave every
        file as it was."""
        root = tree()
        before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
        res = run(root, [D1, {"edit": "L1.1", "column": "from", "old": "no such text", "new": "x"}])
        self.assertIn("nothing was written", res.problems)
        self.assertEqual({p: p.read_bytes() for p in root.rglob("*") if p.is_file()}, before)
        old, reserve = chain.LINK_BUDGET, chain.LINK_RESERVE
        try:
            c = chain.Chain(root / "chain", root=root)
            chain.LINK_BUDGET = chain.counted_bytes("01-one.md", c.texts["01-one.md"])      # page 1 is full
            chain.LINK_RESERVE = 0
            res = run(root, [dict(D1, marks=[{"id": "D1.1", "how": "replaced", "note": "newer"}]),
                             {"edit": "L1.1", "column": "from", "old": "D1.1", "new": "D1.6"}])
            self.assertTrue(any("past its budget and reserve" in p for p in res.problems), res.problems)
            self.assertEqual({p: p.read_bytes() for p in root.rglob("*") if p.is_file()}, before)
            chain.LINK_RESERVE = 4096
            self.assertEqual(run(root, [dict(D1, marks=[{"id": "D1.1", "how": "replaced", "note": "newer"}]),
                                        {"edit": "L1.1", "column": "from", "old": "D1.1", "new": "D1.6"}]).problems, [])
            self.assertEqual(chain.Chain(root / "chain", root=root).check(), [])
        finally:
            chain.LINK_BUDGET, chain.LINK_RESERVE = old, reserve

    def test_decisions_are_checked_before_anything_is_written(self):
        root = tree()
        bad = dict(D1, cells={"fact": "x", "label": "F7", "source": "s"})
        res = run(root, [bad], write=False)
        self.assertIn("label 'F7' is none of", res.holds[0][1])
        res = run(root, [dict(D1, checked="")], write=False)
        self.assertIn("no 'checked'", res.holds[0][1])
        res = run(root, [dict(D1, link=21)], write=False)
        self.assertIn("link 21 is retired", res.holds[0][1])
        res = run(root, [D1, D1], write=False)
        self.assertIn("TTD1 has a decision already", res.problems[0])
        res = run(root, [{"staged": "TTD2", "action": "held", "same_as": "D1.99", "checked": "x"}], write=False)
        self.assertIn("same_as 'D1.99'", res.problems[0])


if __name__ == "__main__":
    unittest.main()

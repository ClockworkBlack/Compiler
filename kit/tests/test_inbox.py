"""The chain inbox: staged slice files are read as data, and their form is checked."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import inbox  # noqa: E402

REPORT = """# A report

## 1. Clocks

The GPU tops out at 1,200 MHz [doc].

## Pitfalls

Nothing below 160 MHz [doc].
"""

SLICE = """# research/x, link 11: clocks

> **Slice:** `x-link11` · **Prefix:** `QQ` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines

Two facts.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Clocks | [x/r](../../research/x/r.md), section 1 | QQD1 | — |
| Pitfalls | [x/r](../../research/x/r.md), "Pitfalls" | QQD2 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QQD1 | The top step is 1,200 MHz (`a|b` in a code span) | [doc] | src | [x/r](../../research/x/r.md), section 1 | link 11 |
| QQD2 | The floor is 160 MHz | [doc] | report | [x/r](../../research/x/r.md), "Pitfalls" | link 11 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QQL1 | The range is 160 to 1,200 MHz | QQD1, QQD2 | link 11 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QQO1 | The clock on this phone | a log | phone | QQL1 |

## Corrections found

None.
"""


class InboxTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "research/x").mkdir(parents=True)
        (self.root / "research/x/r.md").write_text(REPORT, encoding="utf-8")
        self.dir = self.root / "chain-inbox/2026-12-04-queue"
        self.dir.mkdir(parents=True)
        self.path = self.dir / "x-link11.md"
        self.path.write_text(SLICE, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_a_good_slice_has_no_problems(self):
        ib = inbox.Inbox(self.root)
        self.assertEqual([s.name for s in ib.slices], ["x-link11"])
        self.assertEqual(ib.problems(), {"chain-inbox/2026-12-04-queue/x-link11.md": []})

    def test_export(self):
        d = inbox.Inbox(self.root).export()
        self.assertEqual(d["totals"]["data"], 2)
        self.assertEqual(d["totals"]["checked_src"], 1)
        line = d["slices"][0]["lines"][0]
        self.assertEqual(line["source"][0], {"file": "research/x/r.md", "section": "1", "heading": "",
                                             "found_at_line": 3})
        self.assertEqual(line["links"], [11])
        self.assertIn("a|b", line["text"])
        self.assertEqual(inbox.cells("| a \\| b | c |"), ["a | b", "c"])
        self.assertEqual(inbox.staged_in("QAD1–QAD3, QAL2"), ["QAD1", "QAD2", "QAD3", "QAL2"])
        self.assertEqual(inbox.weakest(["[F7]", "[inferred]", "[8E]"]), "[inferred]")
        self.assertEqual(d["slices"][0]["lines"][2]["from_staged"], ["QQD1", "QQD2"])

    def test_staged_citations(self):
        cites = inbox.Inbox(self.root).staged_citations()
        self.assertIn(("QQD1", "1", ""), cites["research/x/r.md"])
        self.assertIn(("QQD2", "", "Pitfalls"), cites["research/x/r.md"])

    def test_problems_are_found(self):
        bad = (SLICE.replace("| [doc] | report |", "| none | maybe |")
               .replace('"Pitfalls" | QQD2', '"No such heading" | QQD9')
               .replace("QQL1 | The range", "QQX1 | The range")
               .replace("Two facts.", "Read at 23:30."))
        self.path.write_text(bad, encoding="utf-8")
        found = " / ".join(inbox.Inbox(self.root).problems()["chain-inbox/2026-12-04-queue/x-link11.md"])
        for words in ("no label of the project's set", "Checked must be", "no section", "no staged file defines", "not QQ + D, L",
                      "clock time"):
            self.assertIn(words, found)


class RepositoryInboxTest(unittest.TestCase):
    def test_every_slice_is_in_form(self):
        from f7kit.chain import Chain
        ib = inbox.Inbox(chain=Chain())
        bad = {k: v for k, v in ib.problems().items() if v}
        self.assertEqual(bad, {}, "fix them: python3 kit/f7.py chain inbox --check")

    def test_staged_json_is_current(self):
        self.assertFalse(inbox.Inbox().stale(), "run: python3 kit/f7.py chain inbox --write")


if __name__ == "__main__":
    unittest.main()

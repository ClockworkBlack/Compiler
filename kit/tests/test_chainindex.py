"""Each research folder's CHAIN-INDEX.md is what `f7 chain index --write` would write now."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import chainindex  # noqa: E402


class ChainIndexTest(unittest.TestCase):
    def test_every_index_is_current(self):
        self.assertEqual(chainindex.Index().stale(), [],
                         "a report or a chain link changed: run python3 kit/f7.py chain index --write")

    def test_every_research_folder_has_one(self):
        ix = chainindex.Index()
        names = [chainindex.posix(f.relative_to(ix.root)) for f, _ in chainindex.folders(ix.root)]
        for d in sorted(p for p in (ix.root / "research").iterdir() if p.is_dir()):
            self.assertIn(f"research/{d.name}", names)

    def test_the_queue_lists_only_uncited_sections(self):
        ix = chainindex.Index()
        for folder, deep in chainindex.folders(ix.root):
            queue = ix.queue(folder, deep)
            self.assertEqual(len(queue), [t for t in ix.totals() if t[0] == chainindex.posix(
                folder.relative_to(ix.root))][0][4])
            for q in queue:
                self.assertIn(q["status"], chainindex.STATUSES)
                self.assertTrue((ix.root / q["file"]).is_file())
                if q["status"] == chainindex.READY:
                    self.assertTrue(q["labels"] or q["folder_label"])
            break  # one folder is enough: the totals walk every file

    def test_the_inbox_is_not_queued_for_staging_again(self):
        """A file in chain-inbox/ is staging, not research: none of its sections waits to be staged."""
        ix = chainindex.Index()
        seen = 0
        for folder, deep in chainindex.folders(ix.root):
            if not chainindex.posix(folder.relative_to(ix.root)).startswith("chain-inbox/"):
                continue
            for q in ix.queue(folder, deep):
                seen += 1
                self.assertIn(q["status"], (chainindex.STAGED, chainindex.NOTHING), q["file"])
        self.assertTrue(seen)

    def test_likely_links(self):
        self.assertEqual(chainindex.likely_links("research/fps", "research/fps/x.md", "Turnip and LRZ", "mesa mesa"),
                         [12])
        self.assertEqual(chainindex.likely_links("research/fps", "research/fps/x.md", "Method", "nothing"), [7])

    def test_a_citation_finds_its_section(self):
        lines = ["# Title", "## 2. Two", "text", "## 12. Twelve", "### 2.1 Inside", "**How it was checked.** so"]
        self.assertEqual(chainindex.cited_line(lines, "2", ""), 1)       # the heading numbered 2, not 12 or 2.1
        self.assertEqual(chainindex.cited_line(lines, "2.1", ""), 4)
        self.assertEqual(chainindex.cited_line(lines, "", "How it was checked"), 5)
        self.assertIsNone(chainindex.cited_line(lines, "", ""))
        self.assertEqual([h[2] for h in chainindex.headings(["# A", "```", "# not one", "```", "## B"])], ["A", "B"])


if __name__ == "__main__":
    unittest.main()


class LinkWordsTest(unittest.TestCase):
    def test_every_chain_link_has_words_and_every_folder_link_exists(self):
        """A new link needs its words in LINK_WORDS so the queue can guess where a section belongs; a folder may
        only be mapped to links that exist."""
        from f7kit import chain as chain_mod
        numbers = set(chain_mod.Chain().links)
        self.assertEqual(sorted(numbers - set(chainindex.LINK_WORDS) - chain_mod.RETIRED_LINKS), [],
                         "links with no words in LINK_WORDS")
        self.assertEqual(sorted(set(chainindex.LINK_WORDS) & chain_mod.RETIRED_LINKS), [],
                         "LINK_WORDS names a retired link: the queue would guess sections into it")
        self.assertEqual(sorted(set(chainindex.LINK_WORDS) - numbers), [], "LINK_WORDS names links that do not exist")
        self.assertEqual(sorted({l for v in chainindex.FOLDER_LINKS.values() for l in v} - numbers), [])


"""`f7 chain find`: a word matches its stem, its other spelling, its parts and its synonyms; lines that hold every word
come first, standing lines before replaced ones; the lines staged in chain-inbox/ are searched too; and the recall
benchmark (chain/exam/grading/recall.json) holds on the real chain."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import chain, recall, search  # noqa: E402

LINK = """# Link 1: One

**Question.** What?

**Rests on:** nothing.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D1.1 | The Fold 7 has no vapour chamber; its colour is grey | [F7] | [r](r.md) |
| D1.2 | **Replaced by D1.3.** Was: "The flicker comes from the driver" | [doc] | [r](r.md) |
| D1.3 | Flickering fences: the flicker has no proven cause; 64-wide waves keep shader model 6.6 | [F7] | [r](r.md) |
| D1.4 | DirectX 11 games run in 12 GB of memory | [doc] | [r](r.md) |
| D1.5 | Direct3D 12 needs VKD3D-Proton; the Anti-Cheat switch stays off, and V-Sync too | [doc] | [r](r.md) |
| D1.6 | The frame rate holds 30 when cool; optimisation of the cache at 1,996 MHz | [F7] | [r](r.md) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L1.1 | D1.3 | The alpha fault needs a kernel fix |
"""
STAGED = """# Staged

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| XD1 | A humid room moves the cooler toward the dew point | [F7] | r | link 1 |
| XD2 | The cooler's ring plate sits on the bare back | [F7] | [notes](../../notes.md), section 2 | link 1 |
"""
NOTES = "# Notes\n\nOpening.\n\n## 1. First\n\nOne.\n\n## 2. Plate\n\nThe ring plate goes on the bare back.\n\n## 3. Third\n\nThree.\n"


def fixture():
    base = Path(tempfile.mkdtemp(prefix="f7-search-"))
    (base / "chain").mkdir()
    (base / "chain" / "01-one.md").write_text(LINK, encoding="utf-8")
    (base / "chain-inbox" / "runs").mkdir(parents=True)
    (base / "chain-inbox" / "runs" / "README.md").write_text(STAGED, encoding="utf-8")
    (base / "notes.md").write_text(NOTES, encoding="utf-8")
    return chain.Chain(base / "chain", root=base)


def ids(found):
    return [r.id for r in found.rows]


class WordsTest(unittest.TestCase):
    def test_porter_as_published(self):
        published = {"caresses": "caress", "ponies": "poni", "agreed": "agre", "motoring": "motor", "hopping": "hop",
                     "falling": "fall", "filing": "file", "happy": "happi", "relational": "relat",
                     "conditional": "condit", "generalizations": "gener", "oscillators": "oscil",
                     "connecting": "connect", "triplicate": "triplic", "formalize": "formal", "electrical": "electr",
                     "adjustable": "adjust", "replacement": "replac", "adoption": "adopt", "effective": "effect",
                     "controll": "control", "roll": "roll"}
        for word, stem in published.items():
            self.assertEqual(search.porter(word), stem, word)

    def test_forms_and_spellings(self):
        same = [("flickering", "flicker"), ("throttled", "throttling"), ("vapor", "vapour"), ("colors", "colour"),
                ("behavior", "behaviour"), ("gray", "grey"), ("optimize", "optimise"),
                ("optimization", "optimisation"), ("analyze", "analysed"), ("license", "licence"),
                ("modeling", "modelling"), ("caching", "cache")]
        for a, b in same:
            self.assertEqual(search.canon(a), search.canon(b), (a, b))
        self.assertNotEqual(search.canon("literal"), search.canon("litre"))
        self.assertTrue(search.respelled("vapor") and search.respelled("optimise"))
        self.assertFalse(search.respelled("flicker"))

    def test_words_numbers_ids_and_parts(self):
        self.assertEqual(search.words("1,996 / 1,958 MHz at 0.80, D5.3 and 512.800.39; V-Sync; e.g. 1,2"),
                         ["1996", "1958", "mhz", "at", "0.80", "d5.3", "and", "512.800.39", "vsync", "1", "2"])
        self.assertEqual(search.parts("wave64"), ["wave", "64"])
        self.assertEqual(search.parts("d5.3"), [])
        self.assertEqual(search.parts("512.800.39"), [])

    def test_a_query_is_parsed_into_units(self):
        frame_rate = search.parse(["frame", "rate"])
        self.assertEqual([u.typed for u in frame_rate], ["frame rate"])
        self.assertIn("fps", [a.shown for a in frame_rate[0].alts])
        wave = search.parse(["wave64"])[0]
        self.assertIn(("wave", "64"), [a.terms for a in wave.alts])
        self.assertIn(("64", "wide"), [a.terms for a in wave.alts])
        self.assertEqual([u.typed for u in search.parse(["which", "dxvk"])], ["dxvk"])
        self.assertEqual([u.typed for u in search.parse(["which"])], ["which"])     # nothing else to look for
        self.assertEqual([a.terms for a in search.parse(["in-game"])[0].alts], [("ingam",)])
        self.assertEqual(search.parse(["vapor"])[0].note(), "vapor (either spelling)")

    def test_holds(self):
        self.assertTrue(search.holds("phone, adb, a cooler", ["coolers"]))
        self.assertFalse(search.holds("phone, adb, a cooler", ["fan"]))


class ChainSearchTest(unittest.TestCase):
    def setUp(self):
        self.c = fixture()

    def test_word_forms_find_the_line(self):
        c = self.c
        self.assertEqual(ids(c.search(["vapor", "chamber"])), ["D1.1"])
        self.assertEqual(ids(c.search(["color"])), ["D1.1"])
        self.assertEqual(ids(c.search(["gray"])), ["D1.1"])
        self.assertEqual(ids(c.search(["wave64"])), ["D1.3"])
        self.assertEqual(ids(c.search(["anticheat"])), ["D1.5"])
        self.assertEqual(ids(c.search(["vsync"])), ids(c.search(["v-sync"])))
        self.assertEqual(ids(c.search(["fps"])), ["D1.6"])
        self.assertEqual(ids(c.search(["optimization"])), ["D1.6"])
        self.assertEqual(ids(c.search(["1996"])), ["D1.6"])
        self.assertEqual(ids(c.search(["alpha", "bug", "kernel"])), ["L1.1"])

    def test_a_phrase_must_stand_together(self):
        self.assertEqual(ids(self.c.search(["dx11"])), ["D1.4"])
        self.assertEqual(ids(self.c.search(["dx12"])), ["D1.5"])        # not 'DirectX 11 ... 12 GB'

    def test_standing_lines_first_then_replaced(self):
        found = self.c.search(["flickering"])
        self.assertEqual(ids(found), ["D1.3", "D1.2"])
        self.assertEqual(ids(self.c.search(["flickering"], standing=True)), ["D1.3"])

    def test_every_word_then_one_missing_then_closest(self):
        found = self.c.search(["flicker", "driver"])
        self.assertTrue(found.every_word)
        self.assertEqual(ids(found), ["D1.2", "D1.3"])
        self.assertEqual(found.held, {"D1.2": 2, "D1.3": 1})
        closest = self.c.search(["flicker", "fences", "zebra"])
        self.assertFalse(closest.every_word)
        self.assertEqual(ids(closest), ["D1.3", "D1.2"])
        self.assertIn("No line holds every word", chain.render_found(closest))

    def test_an_id_finds_its_line_first(self):
        self.assertEqual(ids(self.c.search(["D1.3"]))[:2], ["D1.3", "L1.1"])

    def test_filters_and_the_search_before(self):
        self.assertEqual(ids(self.c.search(["flicker"], kinds="L")), [])
        self.assertEqual(ids(self.c.search(["flicker"], exact=True)), ["D1.2", "D1.3"])
        self.assertEqual(ids(self.c.search(["flickering"], exact=True)), ["D1.3"])
        self.assertEqual([r.id for r in self.c.find(["flickering"])], ["D1.3", "D1.2"])
        self.assertEqual(ids(self.c.search([], kinds="D", standing=True)), ["D1.1", "D1.3", "D1.4", "D1.5", "D1.6"])

    def test_staged_lines_are_searched_and_kept_apart(self):
        found = self.c.search(["dew", "point"])
        self.assertEqual(ids(found), [])
        self.assertEqual([s.id for s in found.staged], ["XD1"])
        self.assertEqual(found.staged[0].file, "chain-inbox/runs/README.md")
        self.assertIn("Staged in chain-inbox/", chain.render_found(found))
        self.assertEqual(self.c.search(["dew", "point"], inbox=False).staged, [])

    def test_show_prints_a_staged_line_in_full(self):
        text = chain.render_show_staged(self.c, ["XD1"])
        self.assertTrue(text.startswith("XD1  staged  chain-inbox/runs/README.md:"))
        self.assertIn("not in the chain yet", text)
        self.assertIn("dew point", text.lower())
        self.assertEqual(chain.render_show_staged(self.c, ["XD9"]), "")

    def test_read_prints_the_section_a_staged_line_cites(self):
        text = chain.render_read_staged(self.c, ["XD2"])
        self.assertTrue(text.startswith("XD2  staged  chain-inbox/runs/README.md:"))
        self.assertIn("── notes.md, section 2:", text)
        self.assertIn("ring plate goes on the bare back", text)
        self.assertNotIn("Three.", text)
        self.assertIn("link to no file", chain.render_read_staged(self.c, ["XD1"]))

    def test_the_judges_pages_and_rows_that_only_name_a_line_are_not_staged_lines(self):
        """The judge's report and the rejected lines' pages quote staged IDs in their tables, and a "Line | Change |
        From" table names a line defined elsewhere: none of them is a staged line (5 Dec 2026: `chain show MD10`
        printed two rows of judge/REPORT.md as MD10)."""
        base = self.c.root
        quote = ("# {0}\n\n| ID | Verdict | Reason |\n|---|---|---|\n"
                 "| XD1 | one fact: fail | It combines two questions |\n")
        for rel in ("judge/REPORT.md", "rejected-data/failed.md"):
            (base / "chain-inbox" / rel).parent.mkdir(parents=True)
            (base / "chain-inbox" / rel).write_text(quote.format(rel), encoding="utf-8")
        (base / "chain-inbox" / "notes").mkdir()
        (base / "chain-inbox" / "notes" / "README.md").write_text(
            "# Notes\n\n| Line | Change | From |\n|---|---|---|\n| XD2 | read again | x |\n", encoding="utf-8")
        c = chain.Chain(base / "chain", root=base)
        self.assertEqual([(s.id, s.file) for s in c.staged()],
                         [("XD1", "chain-inbox/runs/README.md"), ("XD2", "chain-inbox/runs/README.md")])
        self.assertEqual(chain.render_show_staged(c, ["XD1"]).count("  staged  "), 1)
        self.assertEqual([s.id for s in c.search(["combines", "questions"]).staged], [])


class RealChainTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = chain.Chain()

    def test_the_searches_that_found_nothing_on_4_dec(self):
        for words, line in ((["flickering"], "L6.3"), (["vapor", "chamber"], "D5.8"), (["wave64"], "S15.5")):
            self.assertIn(line, ids(self.c.search(words))[:10], words)
        dew = self.c.search(["dew", "point"])
        self.assertIn("L5.35", ids(dew)[:10])   # staged as RL9 on 4 Dec, folded on 5 Dec
        self.assertTrue(self.c.search(["which", "dxvk"]).rows[0].stands)

    def test_every_synonym_group_names_something_the_chain_or_inbox_says(self):
        text = "\n".join(self.c.texts.values()) + "\n" + "\n".join(
            " ".join(s.cells.values()) for s in self.c.staged())
        corpus = search.Index([("all", [(text, 1.0)])])
        for group in search.SYNONYMS:
            present = [e for e in group
                       if corpus._holds("all", search.Alt(search._phrase(e), True, 1.0, "word"))]
            self.assertTrue(present, f"no name of {group} is in the chain or the inbox")

    def test_recall_benchmark(self):
        result = recall.run(self.c)
        self.assertEqual(result["problems"], [])
        self.assertEqual(result["ranked"]["missed_required"], 0, recall.render(result))
        self.assertGreaterEqual(result["ranked"]["recall"], 0.9, recall.render(result))
        self.assertGreater(result["ranked"]["recall"], result["before"]["recall"])


if __name__ == "__main__":
    unittest.main()

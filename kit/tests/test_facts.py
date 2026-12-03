"""f7 facts reads chain/ as it is: every row, its cells, labels, states, references and grounds."""
import io
import json
import os
import re
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from helpers import FIXTURES

from f7kit import cli, facts

SAMPLE = Path(FIXTURES) / "chain"


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        rc = cli.main(["--no-log", "facts", "--chain", str(SAMPLE)] + list(argv))
    return rc, out.getvalue()


class ParseTest(unittest.TestCase):
    def setUp(self):
        self.chain = facts.load(SAMPLE)
        self.f = self.chain["facts"]

    def test_every_row_and_link(self):
        self.assertEqual(sorted(self.f, key=facts.sort_key),
                         ["D1.1", "D1.2", "D1.3", "D1.4", "L1.1", "L1.2", "C1.1", "C1.2", "D2.1", "C2.1", "C2.2", "O2.1"])
        self.assertEqual([l["number"] for l in self.chain["links"]], [1, 2])
        self.assertEqual(self.chain["links"][0]["counts"], {"data": 4, "logic": 2, "conclusion": 2, "open item": 0})
        self.assertEqual(self.f["D1.1"]["file"], "chain/01-sample.md")
        self.assertEqual(self.f["D1.1"]["link_title"], "Link 1: sample widgets")
        self.assertEqual(self.f["O2.1"]["section"], "Open items")

    def test_cells_are_named_by_the_header(self):
        self.assertEqual(self.f["D1.1"]["cells"], {"Fact": "Sample widget A weighs 3 kg", "Label": "[F7] (test bench)",
                                                  "Source": "sample source 1"})
        self.assertEqual(self.f["L1.1"]["text"], "Widgets A and B both exist")
        self.assertEqual(self.f["O2.1"]["cells"]["It decides"], "C2.1")
        self.assertEqual(self.f["C1.1"]["status"], "Holds; a standing decision")

    def test_a_bar_in_code_or_escaped_stays_in_its_cell(self):
        self.assertEqual(self.f["D1.2"]["text"], "Sample widget B runs `a | b` in its shell")
        self.assertEqual(self.f["D1.4"]["cells"]["Source"], "sample source 4 | with an escaped bar")

    def test_an_extra_cell_joins_the_last_column(self):
        self.assertEqual(self.f["D2.1"]["cells"]["Source"], "sample log | a stray extra cell")

    def test_labels(self):
        self.assertEqual(self.f["D1.1"]["labels"], ["F7"])
        self.assertEqual(self.f["D1.2"]["labels"], ["doc", "inferred"])
        self.assertEqual(self.f["C1.1"]["labels"], [])

    def test_states(self):
        self.assertEqual(self.f["D1.3"]["state"], "replaced")
        self.assertEqual(self.f["D1.4"]["state"], "")
        self.assertEqual(self.f["C1.1"]["state"], "holds")
        self.assertEqual(self.f["C1.2"]["state"], "replaced")
        self.assertEqual(self.f["C2.1"]["state"], "open")
        self.assertEqual(self.f["C2.2"]["state"], "other")
        for status, state in [("Partly replaced: the cap is 30", "partly replaced"), ("**Partly replaced by C8.5.**", "partly replaced"),
                              ("Weakened: memory", "weakened"), ("Built in CI on 2 Dec", "built"),
                              ("Provisional until O9.1", "open"), ("Ship of Harkinian has not run on the phone", "open"),
                              ("The route holds.", "holds"), ("Done in link 3", "built")]:
            self.assertEqual(facts.conclusion_state(status), state, status)

    def test_ranges_and_who_names_a_row(self):
        self.assertEqual(facts.ids_in("C1.1–C1.4 and D5.2"), ["C1.1", "C1.2", "C1.3", "C1.4", "D5.2"])
        self.assertEqual(self.f["L1.1"]["refs"], ["D1.1", "D1.2"])
        self.assertEqual(self.f["D1.4"]["cited_by"], ["D1.3", "L1.2", "C1.2"])
        self.assertEqual(facts.missing_refs(self.chain), {})

    def test_what_a_row_rests_on(self):
        self.assertEqual(self.f["L1.1"]["rests_on"], ["D1.1", "D1.2"])
        self.assertEqual(self.f["L1.2"]["rests_on"], ["D1.4", "L1.1"])
        self.assertEqual(self.f["C1.1"]["rests_on"], ["L1.2"])  # from the README's arrows
        self.assertEqual(self.f["C1.2"]["rests_on"], ["D1.3", "D1.4"])  # C2.1 is a later link: what replaced it
        self.assertEqual(self.f["D2.1"]["rests_on"], [])  # an arrow into data is not a ground
        self.assertEqual(self.f["O2.1"]["rests_on"], [])

    def test_trace_goes_back_to_the_data(self):
        self.assertEqual(facts.trace(self.chain, "C1.1"),
                         [(1, "L1.2"), (2, "D1.4"), (2, "L1.1"), (3, "D1.1"), (3, "D1.2")])

    def test_select(self):
        ids = lambda rows: [r["id"] for r in rows]
        self.assertEqual(ids(facts.select(self.chain, ["widget", "GREEN"])), ["D1.4", "C1.2", "C2.1"])
        self.assertEqual(ids(facts.select(self.chain, ["widget", "green"], current=True)), ["D1.4", "C2.1"])
        self.assertEqual(ids(facts.select(self.chain, labels=["f7"])), ["D1.1", "D2.1"])
        self.assertEqual(ids(facts.select(self.chain, kinds=["conclusion"], links=[2])), ["C2.1", "C2.2"])
        self.assertEqual(ids(facts.select(self.chain, states=["replaced"])), ["D1.3", "C1.2"])
        self.assertEqual(facts.normalise_id(" c8.3 "), "C8.3")
        self.assertIsNone(facts.normalise_id("X8.3"))


class CliTest(unittest.TestCase):
    def test_summary(self):
        rc, out = run()
        self.assertEqual(rc, 0)
        self.assertIn("2 links: 5 data lines, 2 logic steps, 4 conclusions, 1 open item", out)
        self.assertIn("C1.2 [replaced]", out)
        self.assertIn("O2.1  A second reading of widget C", out)
        self.assertNotIn("Problems in chain/", out)

    def test_lookup_and_trace(self):
        rc, out = run("c1.1", "--trace")
        self.assertEqual(rc, 0)
        self.assertIn("C1.1 [holds]  conclusion · Link 1: sample widgets · chain/01-sample.md", out)
        self.assertIn("  Status: Holds; a standing decision", out)
        self.assertIn("      D1.1 [F7]  Sample widget A weighs 3 kg", out)

    def test_search_shows_full_rows_when_few(self):
        rc, out = run("widget", "green", "--current")
        self.assertEqual(rc, 0)
        self.assertIn("  Source: sample source 4 | with an escaped bar", out)
        self.assertNotIn("D1.3", out.split("Named by")[0])

    def test_json(self):
        rc, out = run("--json")
        self.assertEqual(rc, 0)
        data = json.loads(out)
        self.assertEqual(data["count"], 12)
        self.assertEqual(data["facts"][0]["id"], "D1.1")
        rc, out = run("C1.1", "--trace", "--json")
        self.assertEqual(json.loads(out)["trace"]["C1.1"][0], {"level": 1, "id": "L1.2"})

    def test_bad_input_exits_2(self):
        self.assertEqual(run("C9.9")[0], 2)
        self.assertEqual(run("widget", "--trace")[0], 2)
        with tempfile.TemporaryDirectory() as tmp:
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(cli.main(["--no-log", "facts", "--chain", os.path.join(tmp, "none")]), 2)


@unittest.skipUnless(facts.CHAIN.is_dir(), "no chain/ folder in this checkout")
class RepositoryChainTest(unittest.TestCase):
    """The repository's own chain/: every row it holds is read (its content is test_chain.py's to check)."""

    def test_every_row_is_read(self):
        chain = facts.load()
        lines = 0
        for path in facts.CHAIN.glob("*.md"):
            if re.match(r"\d", path.name):
                lines += sum(1 for l in path.read_text(encoding="utf-8").splitlines() if facts.ROW.match(l))
        self.assertEqual(len(chain["facts"]) + len(chain["duplicates"]), lines)
        self.assertTrue(facts.summary(chain))

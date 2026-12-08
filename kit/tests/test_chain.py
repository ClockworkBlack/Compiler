"""The chain of thought in chain/ stays traceable: IDs resolve, links open, grounds stand.

The first class reads the Markdown with its own few regular expressions; the second asks the kit's chain reader
(f7kit.chain, the 'f7 chain' command). Two readers that must agree: a mistake in one shows up against the other.
"""
import contextlib
import io
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import chain, cli  # noqa: E402

CHAIN = Path(__file__).resolve().parents[2] / "chain"
KINDS = "DLCSBOM"
ID = re.compile(rf"\b([{KINDS}])(\d+)\.(\d+)\b")
DEFINITION = re.compile(rf"^\| ([{KINDS}]\d+\.\d+) \|", re.M)
RANGE = re.compile(rf"\b([{KINDS}])(\d+)\.(\d+)–[{KINDS}]\2\.(\d+)\b")
LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")
LABELS = ("[F7]", "[F7-other]", "[8E]", "[other]", "[doc]", "[vendor]", "[report]", "[inferred]", "[lead]")


def cells_of(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]


class ChainTest(unittest.TestCase):
    def setUp(self):
        self.files = sorted(CHAIN.glob("*.md"))
        self.text = {f: f.read_text(encoding="utf-8") for f in self.files}

    def definitions(self):
        found = []
        for text in self.text.values():
            found += DEFINITION.findall(text)
        return found

    def rows(self, kind):
        for f, text in self.text.items():
            header = []
            for line in text.splitlines():
                if line.startswith("| ID |"):
                    header = [c.lower() for c in cells_of(line)]
                elif re.match(rf"^\| {kind}\d+\.\d+ \|", line):
                    yield f, line, dict(zip(header, cells_of(line)))

    def test_links_are_numbered_and_in_the_spine(self):
        names = [f.name for f in self.files]
        self.assertIn("README.md", names)
        heads = sorted(int(n[:2]) for n in names if n[:2].isdigit() and chain.page_of(n)[1] == 1)
        self.assertGreaterEqual(len(heads), 9)
        self.assertEqual(heads, list(range(1, len(heads) + 1)), "a link number is missing or used twice")
        spine = self.text[CHAIN / "README.md"]
        for n in names:
            number, page = chain.page_of(n)
            if number is None:
                continue
            if page == 1:
                self.assertIn(f"]({n})", spine, f"the spine in README.md has no row for {n}")
            else:       # a continuation page is opened by its link's head page
                head = next(f for f in names if chain.page_of(f) == (number, 1))
                self.assertIn(f"]({n})", self.text[CHAIN / head], f"{head} does not open its page {n}")

    def test_no_stray_digits_from_a_fold(self):
        """A fold that cuts a mark out of a cell can leave its number behind ("stand.344. Refines"): chain check
        names it; versions, decimals and IDs pass (step 7, 8 Dec: nine such lines were found by hand)."""
        stray = ["stand.344. Refines", "copy.56.245. Refines", "granularity 2.348.362.371. Refines",
                 "(D12.7).472. Refines", "`formats`.197.370. Refines"]
        fine = ["both .64. Only", "Vulkan 1.3.284. It", "0.75–0.80. The", "1.0.110.3150, the", "D12.344. Refines",
                "512.800.39. Then", "as 0.800.39. The", "Mesa 26.0.12. It", "×1.43. At"]
        self.assertTrue(all(chain.STRAY_DIGITS.search(x) for x in stray))
        self.assertFalse(any(chain.STRAY_DIGITS.search(x) for x in fine))
        self.assertFalse([p for p in chain.Chain().check() if "digits a fold left" in p])

    def test_each_id_is_defined_once(self):
        defs = self.definitions()
        twice = sorted({d for d in defs if defs.count(d) > 1})
        self.assertEqual(twice, [])

    def test_ids_live_in_their_own_link(self):
        for f, text in self.text.items():
            if f.name[:2].isdigit():
                for d in DEFINITION.findall(text):
                    self.assertEqual(int(ID.match(d).group(2)), int(f.name[:2]), f"{d} in {f.name}")

    def test_every_id_named_is_defined(self):
        defs = set(self.definitions())
        missing = set()
        for f, text in self.text.items():
            for kind, link, first, last in RANGE.findall(text):
                for n in range(int(first), int(last) + 1):
                    if f"{kind}{link}.{n}" not in defs:
                        missing.add(f"{f.name}: {kind}{link}.{n}")
            for kind, link, n in ID.findall(text):
                if f"{kind}{link}.{n}" not in defs:
                    missing.add(f"{f.name}: {kind}{link}.{n}")
        self.assertEqual(sorted(missing), [])

    def test_every_logic_step_names_its_grounds(self):
        for f, line, cells in self.rows("L"):
            self.assertTrue(ID.search(cells.get("from", "")), f"{f.name}: {line[:40]}")

    def test_every_conclusion_setting_and_build_names_its_grounds(self):
        """A conclusion says which lines it follows from, so it can be traced to its evidence. A dash is allowed
        only where the chain holds no supporting line, and the row then says so."""
        for kind in "CSB":
            for f, line, cells in self.rows(kind):
                if kind == "C" and "from" not in cells:
                    continue                    # a Conclusions table that has no From column yet
                grounds = cells.get("from", cells.get("rests on", ""))
                self.assertTrue(ID.search(grounds) or grounds == "—", f"{f.name}: {line[:40]}")

    def test_every_data_line_carries_a_label(self):
        """The label cell says where a figure comes from; a dash marks a line that records missing data."""
        for f, line, cells in self.rows("D"):
            label = cells.get("label", "")
            self.assertTrue(label == "—" or any(tag in label for tag in LABELS), f"{f.name}: {line[:40]}")

    def test_every_open_item_says_what_it_decides(self):
        for f, line, cells in self.rows("O"):
            if re.match(r"\W*answered", cells.get("the missing data", ""), re.I):
                continue
            self.assertTrue(ID.search(cells.get("it decides", "")), f"{f.name}: {line[:40]}")

    def test_file_links_open(self):
        for f, text in self.text.items():
            for target in LINK.findall(text):
                if "://" in target:
                    continue
                self.assertTrue((f.parent / target).exists(), f"{f.name}: {target}")

    def test_the_kit_reader_finds_the_same_lines_and_no_fault(self):
        c = chain.Chain()
        self.assertEqual(sorted(c.rows), sorted(self.definitions()))
        self.assertEqual(c.check(), [])


FIXTURE = {
    "README.md": "# Spine\n\n| Link | Thought |\n|---|---|\n| [1. One](01-one.md) | a |\n| [2. Two](02-two.md) | b |\n",
    "01-one.md": """# Link 1: one

**Question.** Why?

**Rests on:** nothing.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D1.1 | The phone read 45.0 °C | [F7] | [notes](notes.md), section 2.1 |
| D1.2 | **Replaced by D1.3.** Was: "a pipe \\| in a cell" | [report] | [notes](notes.md), "Heat" |
| D1.3 | A review measured 44 °C on another phone | [other] | [notes](notes.md), "Heat" |
| D1.4 | **Withdrawn: not in the source.** Was: a rumour | [lead] | notes |
| D1.5 | A document says the limit is 45 °C | [doc] | [notes](notes.md), "How it was read" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L1.1 | D1.1, D1.5 | The phone sits at its limit |
| L1.2 | D1.3, D1.5 | Other phones agree |
| L1.3 | D1.4 (withdrawn), D1.5 | The rumour is not a fix |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C1.1 | L1.1 | Start cool | Holds |
| C1.2 | L1.2, L1.3 | Others see it too, and the rumour is no fix | Holds (O2.1) |
| C1.3 | — | A standing decision of the owner; no line supports it | Holds |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M1.1 | Heat | [notes](notes.md), section 2 | every reading |
""",
    "02-two.md": """# Link 2: two

**Question.** What next?

**Rests on:** C1.1.

## Settings

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|
| S2.1 | The cap | Settings › Cap | holds 30 | untested: never run | C1.1, D1.3 |

## Builds

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|
| B2.1 | A cool-start check | C1.1 | a logged run | idea |

## Open items

| ID | The missing data | How to get it | It decides |
|---|---|---|---|
| O2.1 | A cool reading | read the phone | C1.2, S2.1 |
""",
    "notes.md": "# Notes\n\n## 2. Heat\n\n### 2.1 The reading\n\ntext\n\n**How it was read.** By hand.\n",
}


def fixture(changes=None, outside=None):
    """The chain above in a folder of its own; with outside, also pages beside it that restate its lines."""
    base = Path(tempfile.mkdtemp(prefix="f7-chain-"))
    folder = base / "chain"
    folder.mkdir()
    files = dict(FIXTURE)
    for name, (old, new) in (changes or {}).items():
        assert old in files[name], old
        files[name] = files[name].replace(old, new)
    for name, text in files.items():
        (folder / name).write_text(text, encoding="utf-8")
    for name, text in (outside or {}).items():
        (base / name).parent.mkdir(parents=True, exist_ok=True)
        (base / name).write_text(text, encoding="utf-8")
    return chain.Chain(folder, root=base if outside is not None else None)


class ChainReaderTest(unittest.TestCase):
    def test_a_sound_chain_has_no_fault(self):
        self.assertEqual(fixture().check(), [])

    def test_rows_columns_and_states(self):
        c = fixture()
        self.assertEqual(c.rows["D1.1"].label, "[F7]")
        self.assertEqual(c.rows["D1.2"].state, "replaced")
        self.assertEqual(c.rows["D1.2"].replaced_by, ["D1.3"])
        self.assertIn("a pipe \\| in a cell", c.rows["D1.2"].text)
        self.assertEqual(c.rows["D1.4"].state, "withdrawn")
        self.assertEqual(c.rows["C1.1"].state, "live")
        self.assertEqual(chain.ids_in("D8.3–D8.6 and L8.1, then D8.4"), ["D8.3", "D8.4", "D8.5", "D8.6", "L8.1"])
        self.assertEqual(c.rows["L1.3"].grounds, ["D1.4", "D1.5"])
        self.assertEqual(c.rows["L1.3"].knowing, ["D1.4"])        # the step is about the withdrawn line, and says so
        self.assertEqual(c.rows["C1.2"].mentions, ["O2.1"])
        self.assertEqual(c.links[2].question, "What next?")
        self.assertEqual(c.links[1].counts, {"D": 5, "L": 3, "C": 3, "M": 1})

    def test_a_moved_line_is_found_under_its_new_id(self):
        c = fixture(outside={chain.RENUMBERED: "old_id\tnew_id\tdate\twhere\twhy\n"
                                              "D99.1\tD1.1, D1.3\t2026-12-06\tchain/01-one.md\tmoved in the merge\n"
                                              "TTD1\tTTD9\t2026-12-06\tchain-inbox/t\ta staged ID renamed\n"})
        moved = chain.moved_lines(c.root)
        self.assertEqual(moved["D99.1"]["new"], ["D1.1", "D1.3"])
        self.assertNotIn("TTD1", moved, "a renamed staged ID is no chain line")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = cli.main(["--no-log", "chain", "show", "--dir", str(c.folder), "D99.1"])
        self.assertEqual(rc, 0)
        self.assertIn("D99.1 is now D1.1, D1.3", err.getvalue())
        self.assertIn("D1.1", out.getvalue())
        self.assertIn("D1.3", out.getvalue())

    def test_trace_goes_down_to_the_data(self):
        c = fixture()
        self.assertEqual(c.below("S2.1"), ["D1.1", "D1.3", "D1.5", "L1.1", "C1.1"])
        self.assertEqual(c.firmness("C1.1")["by_label"], {"[F7]": 1, "[doc]": 1})
        text = chain.render_trace(c, "S2.1")
        self.assertIn("Rests on 3 data lines: 1 [F7], 1 [other], 1 [doc].", text)
        self.assertIn("    L1.1 from D1.1, D1.5:", text)

    def test_uses_is_what_to_redo(self):
        c = fixture()
        self.assertEqual(c.users("D1.5"), ["L1.1", "L1.2", "L1.3"])
        self.assertEqual(c.firmness("C1.2")["gone"], [])           # the withdrawn line is named knowingly
        self.assertEqual(c.all_users("D1.1"), ["L1.1", "C1.1", "S2.1", "B2.1"])
        self.assertEqual(c.deciders("C1.2"), ["O2.1"])
        self.assertIn("Open items that would move it or what rests on it: O2.1", chain.render_uses(c, "D1.3"))

    def test_find_weak_next_and_export(self):
        c = fixture()
        self.assertEqual([r.id for r in c.find(["phone"], kinds="D")], ["D1.1", "D1.3"])
        self.assertEqual([r.id for r in c.find(["phone"], label="F7")], ["D1.1"])
        self.assertEqual([r.id for r in c.find([], kinds="D", standing=True)], ["D1.1", "D1.3", "D1.5"])
        weak = {r.id: why for r, why in chain.weak(c)}
        self.assertIn("nothing under it was measured on this phone (1 [other], 1 [doc])", weak["C1.2"])
        self.assertEqual(weak["C1.3"], "no data line under it")
        self.assertNotIn("C1.1", weak)
        stale = fixture({"01-one.md": ("| L1.1 | D1.1, D1.5 |", "| L1.1 | D1.2, D1.5 |")})
        self.assertIn("lines that no longer stand: D1.2", {r.id: why for r, why in chain.weak(stale)}["C1.1"])
        self.assertEqual(c.next_free(1)["D"], "D1.6")
        self.assertEqual(c.next_free(2)["O"], "O2.2")
        self.assertIn('"id": "B2.1"', chain.export(c))

    def test_faults_are_named(self):
        def faults(name, old, new):
            return "\n".join(fixture({name: (old, new)}).check())

        self.assertIn("L1.1 still rests on D1.2, which is replaced", faults("01-one.md", "| L1.1 | D1.1, D1.5 |",
                                                                             "| L1.1 | D1.2, D1.5 |"))
        self.assertIn("C1.1 names no line it follows from", faults("01-one.md", "| C1.1 | L1.1 |", "| C1.1 | see above |"))
        self.assertIn("D1.9 is named and not defined", faults("01-one.md", "| L1.1 | D1.1, D1.5 |", "| L1.1 | D1.9 |"))
        self.assertIn("D1.1 carries no label", faults("01-one.md", "| [F7] | [notes](notes.md), section 2.1", "| mine | x"))
        self.assertIn("notes.md has no section 7.3", faults("01-one.md", "section 2.1", "section 7.3"))
        self.assertIn('notes.md has no heading "Cold"', faults("01-one.md", '"Heat" |\n| D1.3', '"Cold" |\n| D1.3'))
        self.assertIn("is defined twice", faults("01-one.md", "| D1.5 | A document", "| D1.1 | A document"))
        self.assertIn("is not in link 2's own file", faults("01-one.md", "| M1.1 |", "| M2.1 |"))
        self.assertIn("S2.1: its State does not start with", faults("02-two.md", "untested: never run", "maybe"))
        self.assertIn("B2.1: its Status does not start with", faults("02-two.md", "| idea |", "| soon |"))
        # a later line's mark at the head of the cell: the state words are checked inside its Was quote
        self.assertNotIn("B2.1: its Status does not start with",
                         faults("02-two.md", "| idea |", '| **Replaced by B2.2.** Was: "idea" |'))
        self.assertIn("B2.1: its Status does not start with",
                      faults("02-two.md", "| idea |", '| **Replaced by B2.2.** Was: "soon" |'))
        self.assertNotIn("S2.1: its State does not start with",
                         faults("02-two.md", "untested: never run", '**Replaced by S2.2.** Was: "untested: never run"'))
        self.assertIn("O2.1: 'It decides' names no line", faults("02-two.md", "| C1.2, S2.1 |", "| the cap |"))
        self.assertIn("no row that opens 02-two.md", faults("README.md", "| [2. Two](02-two.md) | b |\n", ""))
        self.assertIn("rests on itself", faults("01-one.md", "| L1.1 | D1.1, D1.5 |", "| L1.1 | D1.1, C1.1 |"))
        self.assertIn("B2.1: a 'no' keeps its way back", faults("02-two.md", "| idea |", "| rejected: too slow |"))
        self.assertNotIn("way back", faults("02-two.md", "| idea |", "| rejected: too slow; reopen if it gets faster |"))
        self.assertIn("S2.1: a 'no' keeps its way back", faults("02-two.md", "untested: never run", "ruled out: hot"))

    def test_a_link_may_continue_on_a_second_page(self):
        """02-two.2.md is page 2 of link 2: its IDs are link 2's, the head page opens it, each page has its own
        budget, and the spine still opens only the head page."""
        page2 = ("# Link 2, page 2: two, continued\n\n## Open items\n\n| ID | The missing data | How to get it | "
                 "It decides |\n|---|---|---|---|\n| O2.2 | A second reading | read it again | C1.1 |\n")
        pages = "\n## Pages\n\n| Page | Holds |\n|---|---|\n| [2](02-two.2.md) | O2.2 |\n"
        c = fixture({"02-two.md": ("## Settings", pages + "\n## Settings")}, outside={"02-two.2.md": ""})
        (c.folder / "02-two.2.md").write_text(page2, encoding="utf-8")
        c = chain.Chain(c.folder)
        self.assertEqual(c.check(), [])
        self.assertEqual(c.links[2].pages, ["02-two.md", "02-two.2.md"])
        self.assertEqual(c.rows["O2.2"].file, "02-two.2.md")
        self.assertEqual(c.next_free(2)["O"], "O2.3")
        self.assertIn("chain/02-two.md, chain/02-two.2.md", chain.render_link(c, 2))
        self.assertIn("(+1 page)", chain.render_list(c))
        self.assertEqual([r["file"] for r in c.room()], ["README.md", "01-one.md", "02-two.md", "02-two.2.md"])
        self.assertEqual(chain.next_page_name("02-two.2.md"), "02-two.3.md")
        self.assertEqual(chain.page_of("05-heat.md"), (5, 1))
        self.assertEqual(chain.page_of("README.md"), (None, 1))
        # faults: a page the head does not open, a wrong heading, an ID of another link on the page
        (c.folder / "02-two.md").write_text(c.texts["02-two.md"].replace("| [2](02-two.2.md) | O2.2 |\n", ""),
                                            encoding="utf-8")
        faults = "\n".join(chain.Chain(c.folder).check())
        self.assertIn("02-two.md: does not open its page 2 (02-two.2.md)", faults)
        (c.folder / "02-two.md").write_text(c.texts["02-two.md"], encoding="utf-8")
        (c.folder / "02-two.2.md").write_text(page2.replace("# Link 2, page 2:", "# Link 2:"), encoding="utf-8")
        self.assertIn("02-two.2.md: its first heading is not '# Link 2, page 2: ...'", "\n".join(chain.Chain(c.folder).check()))
        (c.folder / "02-two.2.md").write_text(page2.replace("O2.2", "O1.9"), encoding="utf-8")
        self.assertIn("O1.9 is not in link 1's own file", "\n".join(chain.Chain(c.folder).check()))
        (c.folder / "02-two.2.md").unlink()
        (c.folder / "03-three.2.md").write_text("# Link 3, page 2: lost\n", encoding="utf-8")
        self.assertIn("03-three.2.md: page 2 of link 3, whose first page is missing", "\n".join(chain.Chain(c.folder).check()))

    def test_a_full_first_page_can_still_open_its_second_page(self):
        """The Pages table only opens the other pages, so it is not counted against the first page's budget: a
        page with no byte left still gets its second page. The new page carries the first page's tables with no
        lines, and a page that is still empty is used before another is opened."""
        old, reserve = chain.LINK_BUDGET, chain.LINK_RESERVE
        try:
            chain.LINK_BUDGET, chain.LINK_RESERVE = 2000, 0
            pad = chain.LINK_BUDGET - len(FIXTURE["02-two.md"].encode("utf-8"))
            rests = "**Rests on:** C1.1.\n"
            c = fixture({"02-two.md": (rests, rests + "\n" + "x" * (pad - 2) + "\n")})      # exactly full
            full = c.texts["02-two.md"]
            self.assertEqual([r["free"] for r in c.room() if r["file"] == "02-two.md"], [0])
            self.assertEqual(c.new_page(2)["file"], "02-two.2.md")
            self.assertFalse((c.folder / "02-two.2.md").exists(), "new_page writes nothing")
            self.assertEqual(c.write_page(2), "02-two.2.md")
            c = chain.Chain(c.folder)
            self.assertEqual(c.check(), [])
            self.assertEqual([r["free"] for r in c.room() if r["file"] == "02-two.md"], [0])
            head = c.texts["02-two.md"]
            self.assertIn("## Pages\n\n| Page | Holds |\n|---|---|\n| [2](02-two.2.md) | no lines yet |\n\n## Settings",
                          head)
            self.assertEqual(head.replace(chain.pages_section(head), ""), full, "no line changed")
            page = c.texts["02-two.2.md"]
            self.assertTrue(page.startswith("# Link 2, page 2: two, continued\n\nPage 2 of [link 2](02-two.md)"))
            for table in ("## Settings\n\n| ID | Setting | Where | Effect | State | From |\n|---|---|---|---|---|---|\n",
                          "## Builds\n\n| ID | Build | Rests on | Proof | Status |\n|---|---|---|---|---|\n",
                          "## Open items\n\n| ID | The missing data | How to get it | It decides |\n|---|---|---|---|\n"):
                self.assertIn(table, page)
            self.assertEqual(c.page_rows("02-two.2.md"), [])
            self.assertEqual(c.holds("02-two.md"), "S2.1 · B2.1 · O2.1")
            self.assertEqual(c.holds("02-two.2.md"), "no lines")
            with self.assertRaisesRegex(ValueError, "has no line yet"):
                c.new_page(2)
            # a line on page 2, under the columns the first page gave it; then page 3 joins the same table
            (c.folder / "02-two.2.md").write_text(page.replace(
                "| ID | The missing data | How to get it | It decides |\n|---|---|---|---|\n",
                "| ID | The missing data | How to get it | It decides |\n|---|---|---|---|\n"
                "| O2.2 | A second reading | read it again | C1.1 |\n"), encoding="utf-8")
            c = chain.Chain(c.folder)
            self.assertIn("02-two.md: its Pages table says 02-two.2.md holds 'no lines yet'", "\n".join(c.check()))
            self.assertEqual(c.sync_pages(), ["02-two.md"])
            self.assertEqual(c.check(), [])
            self.assertEqual(c.rows["O2.2"].cells["it decides"], "C1.1")
            self.assertEqual(c.write_page(2), "02-two.3.md")
            c = chain.Chain(c.folder)
            self.assertEqual(c.check(), [])
            self.assertIn("| [2](02-two.2.md) | O2.2 |\n| [3](02-two.3.md) | no lines yet |\n\n## Settings",
                          c.texts["02-two.md"])
            self.assertEqual(c.links[2].pages, ["02-two.md", "02-two.2.md", "02-two.3.md"])
            # a line too many on the full first page is still caught, and the message names the page to use
            (c.folder / "02-two.md").write_text(c.texts["02-two.md"] + "\nOne more sentence.\n", encoding="utf-8")
            self.assertIn("continue the link on a new page: 02-two.4.md", "\n".join(chain.Chain(c.folder).check()))
        finally:
            chain.LINK_BUDGET, chain.LINK_RESERVE = old, reserve

    def test_a_link_grows_to_any_number_of_pages(self):
        """A link is never full: page after page opens, each with its own budget; the Pages table's budget grows a
        row a page, and its Holds cells are the kit's, so one left stale is caught and `chain page --write` (the
        sync) rewrites it."""
        old = chain.LINK_BUDGET
        try:
            chain.LINK_BUDGET = 3 * 1024
            c = fixture()
            n = 2
            for page in range(2, 13):
                name = c.write_page(2)
                self.assertEqual(name, f"02-two.{page}.md")
                c = chain.Chain(c.folder)
                text = c.texts[name]
                rows = "".join(f"| O2.{n + k} | Reading {n + k} | read it | C1.1 |\n" for k in range(3))
                text = text.replace("| ID | The missing data | How to get it | It decides |\n|---|---|---|---|\n",
                                    "| ID | The missing data | How to get it | It decides |\n|---|---|---|---|\n" + rows)
                (c.folder / name).write_text(text, encoding="utf-8")
                n += 3
                c = chain.Chain(c.folder)
            self.assertEqual(len(c.links[2].pages), 12)
            self.assertIn("02-two.md: its Pages table says 02-two.12.md holds 'no lines yet', and it holds "
                          "'O2.32–O2.34'", "\n".join(c.check()))
            self.assertEqual(c.sync_pages(), ["02-two.md"])
            c = chain.Chain(c.folder)
            self.assertEqual(c.check(), [])
            self.assertEqual(c.sync_pages(), [], "a second sync changes nothing")
            self.assertIn("| [2](02-two.2.md) | O2.2–O2.4 |\n", c.texts["02-two.md"])
            self.assertEqual(c.next_free(2)["O"], "O2.35")
            self.assertEqual(c.rows["O2.20"].file, "02-two.8.md")
            self.assertLessEqual(len(chain.pages_section(c.texts["02-two.md"]).encode("utf-8")), chain.pages_budget(12))
            self.assertEqual(c.write_page(2), "02-two.13.md", "page 12 is used, so page 13 opens")
        finally:
            chain.LINK_BUDGET = old

    def test_the_pages_table_holds_only_pages(self):
        """What is not counted must not hold lines or long text: the table has a small budget of its own."""
        pages = "\n## Pages\n\n| Page | Holds |\n|---|---|\n| [2](02-two.2.md) | no lines yet |\n"
        page2 = "# Link 2, page 2: two, continued\n"

        def faults(extra):
            c = fixture({"02-two.md": ("## Settings", pages + extra + "\n## Settings")})
            (c.folder / "02-two.2.md").write_text(page2, encoding="utf-8")
            return "\n".join(chain.Chain(c.folder).check())

        self.assertEqual(faults(""), "")
        self.assertIn("02-two.md: its Pages table holds a chain line",
                      faults("\n| ID | The missing data | How to get it | It decides |\n|---|---|---|---|\n"
                             "| O2.2 | Hidden | here | C1.1 |\n"))
        self.assertIn("02-two.md: its Pages table is ", faults("\n" + "Long text. " * 200 + "\n"))
        self.assertEqual(chain.pages_section("# Link 2: two\n\ntext\n"), "")
        self.assertEqual(chain.counted_bytes("02-two.2.md", "# x\n" + pages), len(("# x\n" + pages).encode("utf-8")),
                         "only a first page's table is left out")
        self.assertEqual(chain.counted_bytes("README.md", "# x\n" + pages), len(("# x\n" + pages).encode("utf-8")))

    def test_budgets(self):
        old, reserve = chain.LINK_BUDGET, chain.LINK_RESERVE
        try:
            chain.LINK_BUDGET, chain.LINK_RESERVE = 200, 0
            self.assertIn("02-two.md is ", "\n".join(fixture().check()))
            # a page past its budget but inside its reserve (its marks and edits) still holds; past both, it fails
            size = chain.counted_bytes("02-two.md", fixture().texts["02-two.md"])
            chain.LINK_BUDGET, chain.LINK_RESERVE = size - 10, 10
            self.assertNotIn("02-two.md is ", "\n".join(fixture().check()))
            chain.LINK_RESERVE = 9
            self.assertIn("02-two.md is ", "\n".join(fixture().check()))
        finally:
            chain.LINK_BUDGET, chain.LINK_RESERVE = old, reserve
        self.assertEqual(fixture().check(), [])

    def test_the_spine_grows_a_row_a_link(self):
        """The spine's budget is a base plus an allowance a link, so a new link brings its own room; a row of its
        table may not pass SPINE_ROW_MAX."""
        self.assertEqual(chain.spine_budget(19), 14352, "at 19 links, the 14 KB the spine had before 5 Dec 2026")
        self.assertEqual(chain.spine_budget(20) - chain.spine_budget(19), chain.SPINE_PER_LINK)
        c = fixture()
        self.assertEqual(c.budget("README.md"), chain.spine_budget(len(c.links)))
        self.assertEqual(c.budget("02-two.md"), chain.LINK_BUDGET)
        self.assertEqual(c.budget("02-two.7.md"), chain.LINK_BUDGET)
        row = next(l for l in c.texts["README.md"].splitlines() if chain.SPINE_ROW.match(l))
        long = row.replace(" |", " " + "a reason " * 80 + "|", 1)
        faults = "\n".join(fixture({"README.md": (row, long)}).check())
        self.assertIn("the spine's row is ", faults)
        self.assertIn(f"a row may take {chain.SPINE_ROW_MAX}", faults)

    def test_state_continues_on_topic_pages(self):
        """STATE.md's topic pages (research/STATE.<topic>.md) restate lines as STATE.md does: the same ID checks,
        a budget of their own, and STATE.md must open each."""
        c = fixture(outside={"research/STATE.md": "Fixes in short (C1.1): [STATE.fixes.md](STATE.fixes.md).\n",
                             "research/STATE.fixes.md": "Every fix (C1.1).\n"})
        self.assertEqual(c.state_pages(), ["research/STATE.fixes.md"])
        self.assertEqual(c.check(), [])
        self.assertEqual([r["file"] for r in c.outside_room()], ["research/STATE.md", "research/STATE.fixes.md"])
        self.assertEqual(c.outside_room()[1]["budget"], chain.STATE_PAGE_BUDGET)
        (c.root / "research" / "STATE.open-items.md").write_text("Item 1 rests on D1.9.\n", encoding="utf-8")
        faults = "\n".join(c.check())
        self.assertIn("research/STATE.md: does not open its topic page research/STATE.open-items.md", faults)
        self.assertIn("research/STATE.open-items.md:1: names D1.9, which is not a line of the chain", faults)
        old = chain.STATE_PAGE_BUDGET
        try:
            chain.STATE_PAGE_BUDGET = 10
            self.assertIn("research/STATE.fixes.md is 18 bytes; its budget is 10 (move detail to a report, or a topic "
                          "to a new page", "\n".join(c.check()))
        finally:
            chain.STATE_PAGE_BUDGET = old

    def test_a_page_budget_counts_the_text_not_its_line_ends(self):
        """A Windows checkout ends lines with CR LF; a budget counts the text as a session reads it."""
        old = chain.OUTSIDE_BUDGETS
        try:
            chain.OUTSIDE_BUDGETS = {"research/STATE.md": 39}
            c = fixture(outside={"research/STATE.md": ""})
            state = c.root / "research" / "STATE.md"
            state.write_bytes(b"Start cool (C1.1).\r\n" * 2)              # 40 bytes on disk, 38 as text
            self.assertNotIn("bytes; its budget", "\n".join(c.check()))
            state.write_bytes(b"Start cool (C1.1).\n" * 3)                # 57 bytes as text
            self.assertIn("research/STATE.md is 57 bytes; its budget is 39", "\n".join(c.check()))
        finally:
            chain.OUTSIDE_BUDGETS = old


class ChainNavigationTest(unittest.TestCase):
    """The commands that save reading: one link, one cited section, the lines citing a file, what nothing tests."""

    def test_read_prints_only_the_cited_section(self):
        c = fixture()
        text = chain.render_read(c, "D1.1")
        self.assertIn("### 2.1 The reading", text)
        self.assertIn("text", text)
        self.assertNotIn("## 2. Heat", text)                             # not the section around it
        self.assertIn("By hand.", chain.render_read(c, "D1.5"))          # a bold paragraph opener is a section too
        self.assertIn("## 2. Heat", chain.render_read(c, "M1.1"))
        self.assertIn("names no file that opens", chain.render_read(c, "D1.4"))
        self.assertIn("more lines", chain.render_read(c, "M1.1", limit=1))

    def test_a_cited_section_number_finds_its_own_heading_first(self):
        path = Path(tempfile.mkdtemp(prefix="f7-sections-")) / "report.md"
        path.write_text("# R\n\n## 2. Two\n\n### 2.7 Sub\n\nsub\n\n## 7. Seven\n\nseven\n\n### 7.1 Part\n\npart\n\n"
                        "## 9.3 Only a sub\n\nnine\n", encoding="utf-8")
        self.assertEqual(chain.section_lines(path, "7")[0], "## 7. Seven")            # not 2.7, which comes first
        self.assertIn("### 7.1 Part", chain.section_lines(path, "7"))                 # a section keeps its parts
        self.assertEqual(chain.section_lines(path, "2.7")[0], "### 2.7 Sub")
        self.assertEqual(chain.section_lines(path, "7.1")[0], "### 7.1 Part")
        self.assertEqual(chain.section_lines(path, "3")[0], "## 9.3 Only a sub")      # no heading 3: the loose match

    def test_link_and_sources(self):
        c = fixture()
        text = chain.render_link(c, 2)
        self.assertIn("## Settings", text)
        self.assertIn("S2.1", text)
        self.assertEqual([r.id for r in c.citing("notes.md", "2.1")], ["D1.1"])
        self.assertEqual([r.id for r in c.citing("notes.md", "2")], ["D1.1", "M1.1"])
        self.assertEqual([r.id for r in c.citing("notes.md", "Heat")], ["D1.2", "D1.3"])
        self.assertEqual(len(c.citing("notes.md")), 5)

    def test_gaps_depth_assumptions_and_open(self):
        c = fixture()
        gaps = dict(c.gaps())
        self.assertEqual(gaps["Builds whose proof names no open item"][0][0], "B2.1")
        self.assertEqual(gaps["Settings nobody has tried, that no open item would settle"], [])   # O2.1 decides S2.1
        self.assertEqual(gaps["Data nothing rests on or names"], [])
        self.assertEqual(gaps["Open items that decide no standing line"], [])
        link1 = c.depth()[0]
        self.assertEqual(link1["by_label"], {"[F7]": 1, "[other]": 1, "[doc]": 1})
        self.assertEqual((link1["conclusions_on_f7"], link1["conclusions"]), (1, 3))
        self.assertEqual([r.id for r in c.assumptions("C1.2")], ["D1.3"])
        self.assertIn("It assumes 1 data line(s)", chain.render_trace(c, "C1.2", assumed=True))
        self.assertIn("No data line under it", chain.render_trace(c, "C1.3", assumed=True))
        self.assertEqual(c.impact(c.rows["O2.1"]), 2)
        self.assertIn("O2.1", chain.render_open(c, needs="read"))
        self.assertEqual(chain.render_open(c, needs="owner"), "No open item.")

    def test_pages_outside_the_chain(self):
        c = fixture(outside={"research/STATE.md": "Start cool (C1.1); the old reading D1.2.\n"
                                                  "The rumour (D1.4, withdrawn).\nSee D1.9.\n",
                             "research/heat/notes.md": "nothing cites this folder\n",
                             "kit/tests/test_x.py": "C1.1 in a test fixture is not a restatement\n"})
        faults = "\n".join(c.check())
        self.assertIn("research/STATE.md:1: names D1.2, which is replaced (by D1.3)", faults)
        self.assertIn("research/STATE.md:3: names D1.9, which is not a line of the chain", faults)
        self.assertNotIn("D1.4", faults)                                 # the page says what became of it
        self.assertIn("research/STATE.md:1  (C1.1)", chain.render_uses(c, "D1.1"))
        self.assertNotIn("test_x", chain.render_uses(c, "D1.1"))
        self.assertEqual(c.unmapped_folders(), ["research/heat"])
        self.assertEqual(fixture().unmapped_folders(), [])              # no tree around it: nothing to map


if __name__ == "__main__":
    unittest.main()

"""The chain of thought in chain/ stays traceable: IDs resolve, links open."""
import re
import unittest
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[2] / "chain"
ID = re.compile(r"\b([DLCO])(\d+)\.(\d+)\b")
DEFINITION = re.compile(r"^\| ([DLCO]\d+\.\d+) \|", re.M)
RANGE = re.compile(r"\b([DLCO])(\d+)\.(\d+)–[DLCO]\2\.(\d+)\b")
LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")
LABELS = ("[F7]", "[8E]", "[other]", "[doc]", "[vendor]", "[report]", "[inferred]", "[lead]")


class ChainTest(unittest.TestCase):
    def setUp(self):
        self.files = sorted(CHAIN.glob("*.md"))
        self.text = {f: f.read_text(encoding="utf-8") for f in self.files}

    def definitions(self):
        found = []
        for text in self.text.values():
            found += DEFINITION.findall(text)
        return found

    def test_nine_links_and_a_spine(self):
        names = [f.name for f in self.files]
        self.assertIn("README.md", names)
        self.assertEqual(sum(n[:2].isdigit() for n in names), 9)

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
        for f, text in self.text.items():
            for line in text.splitlines():
                if re.match(r"^\| L\d+\.\d+ \|", line):
                    grounds = line.split("|")[2]
                    self.assertTrue(ID.search(grounds), f"{f.name}: {line[:40]}")

    def test_every_data_line_carries_a_label(self):
        """The label cell says where a figure comes from; a dash marks a line that records missing data."""
        for f, text in self.text.items():
            for line in text.splitlines():
                if re.match(r"^\| D\d+\.\d+ \|", line):
                    cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
                    label = cells[-2]
                    self.assertTrue(label == "—" or any(tag in label for tag in LABELS), f"{f.name}: {line[:40]}")

    def test_file_links_open(self):
        for f, text in self.text.items():
            for target in LINK.findall(text):
                if "://" in target:
                    continue
                self.assertTrue((f.parent / target).exists(), f"{f.name}: {target}")


if __name__ == "__main__":
    unittest.main()

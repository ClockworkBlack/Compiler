"""`f7 chain verify`: each check reads the evidence itself (the phone's logs and dumps, the probe's result, the kit's
code, the patch folders) and recomputes what the lines it guards say. On the repository every check that needs no
network must hold; a check fails when its evidence changes; a broken check fails loudly; and every line a check
names still exists, so a check cannot outlive the line it guards."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import chain, prep, verify  # noqa: E402


def tree(files):
    base = Path(tempfile.mkdtemp(prefix="f7-verify-"))
    for rel, text in files.items():
        path = base / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return base


def one(root, check):
    return verify.run(root, only=[check])[0]


class RepositoryTest(unittest.TestCase):
    def test_every_check_holds_on_the_repository(self):
        results = verify.run()
        failed = [r for r in results if r["status"] == "fail"]
        self.assertEqual(failed, [], verify.render(failed))
        skipped = {r["id"] for r in results if r["status"] == "skip"}
        self.assertTrue({c.id for c in verify.CHECKS if c.network} <= skipped)

    def test_every_line_a_check_names_still_exists(self):
        c = chain.Chain()
        staged = {s.id for s in c.staged()}
        for check in verify.CHECKS:
            self.assertTrue(check.guards and check.claim and check.evidence, check.id)
            for name in check.guards + check.against:
                if name.startswith(("STATE:", "grading of 4 Dec")):
                    continue
                if prep.STAGED_ID.match(name):
                    self.assertIn(name, staged, f"{check.id} names {name}, no longer staged: name the chain line "
                                                f"it was folded into")
                else:
                    self.assertIn(name, c.rows, f"{check.id} names {name}, not a line of the chain")
        ids = [ch.id for ch in verify.CHECKS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_the_state_paragraphs_a_check_names_are_in_state(self):
        """A "STATE: X" guard names a paragraph of STATE.md or of one of its topic pages (research/STATE.*.md)."""
        state = verify.Ctx().state()
        for check in verify.CHECKS:
            for name in check.guards + check.against:
                if name.startswith("STATE: "):
                    anchor = name[len("STATE: "):].split(" (")[0]      # the words STATE.md heads it with
                    self.assertIn(anchor, state, f"{check.id}: '{anchor}' is not in STATE.md or its topic pages")


class EvidenceTest(unittest.TestCase):
    def test_a_patch_folder_that_changes_fails_its_check(self):
        twelve = {f"kit/wine/patches/{n:04d}-x.patch": "" for n in range(1, 13)}
        self.assertEqual(one(tree(twelve), "V21")["status"], "pass")
        eleven = {k: v for k, v in twelve.items() if not k.endswith("0012-x.patch")}
        self.assertEqual(one(tree(eleven), "V21")["status"], "fail")

    def test_state_must_name_the_folder_s_range(self):
        state = "**GameNative F7 patches** (`kit/gamenative/patches/`, 0001–0006, on GameNative `c1dc119`)"
        six = {f"kit/gamenative/patches/{n:04d}-x.patch": "" for n in range(1, 7)}
        self.assertEqual(one(tree(dict(six, **{"research/STATE.md": state})), "V20")["status"], "pass")
        five = {k: v for k, v in six.items() if "0006" not in k}
        result = one(tree(dict(five, **{"research/STATE.md": state})), "V20")
        self.assertEqual(result["status"], "fail")
        self.assertIn("0001–0005", result["detail"])

    def test_a_changed_log_line_fails_its_check(self):
        log = "[nxlaunch] prewarm: 3286 of 3476 pipeline keys in 4.7 s; 190 left out\n"
        self.assertEqual(one(tree({verify.WARMUP: log}), "V7")["status"], "pass")
        self.assertEqual(one(tree({verify.WARMUP: log.replace("3286", "3476")}), "V7")["status"], "fail")

    def test_a_broken_check_fails_loudly(self):
        result = one(tree({}), "V7")
        self.assertEqual(result["status"], "fail")
        self.assertIn("the check itself broke", result["detail"])

    def test_network_checks_wait_for_refs(self):
        result = verify.run(only=["V40"])[0]
        self.assertEqual(result["status"], "skip")
        self.assertIn("--refs", result["detail"])

    def test_a_marked_line_is_no_longer_wrong_as_written(self):
        standing = verify._standing(verify.REPO)
        self.assertIn("D5.56", standing)            # live
        self.assertNotIn("C5.13", standing)         # replaced by C5.14
        self.assertNotIn("C5.14", standing)         # partly replaced by C5.29: it carries its correction
        self.assertNotIn("L7.22", standing)         # partly replaced: it carries its correction
        self.assertIsNone(verify._standing(Path("/nonexistent")))   # no chain: every contradicted line is named

    def test_the_audit_section(self):
        results = verify.run(only=["V1", "V40"])
        text = verify.render_markdown(results)
        self.assertIn("| Check | Result | Guards | Contradicts | What it found |", text)
        self.assertIn("marked in the chain: C5.13, L7.22", text)
        self.assertIn("already marked in the chain: C5.13, L7.22", verify.render(results))
        self.assertNotIn("Wrong as written", verify.render(results))


if __name__ == "__main__":
    unittest.main()

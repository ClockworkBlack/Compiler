import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from f7kit import coord  # noqa: E402


def board(name, items, updated="2026-12-17T23:10Z"):
    return {"session": name, "updated": updated, "items": items}


GOOD = {"id": "speckle.vt-threads", "kind": "hypothesis", "status": "testing", "owner": "runner",
        "title": "t", "evidence": ["MRD90"]}


class CoordTest(unittest.TestCase):
    def test_repository_boards_are_sound(self):
        boards, _ = coord.load(branches=False)
        self.assertEqual(coord.check(boards, coord.known_chain_ids()), [])

    def test_check_finds_faults(self):
        bad = dict(GOOD, id="Speckle", status="maybe", evidence=["nope"])
        errs = coord.check({"driver": board("driver", [bad])})
        self.assertTrue(any("ID is topic.words" in e for e in errs))
        self.assertTrue(any("status 'maybe'" in e for e in errs))
        self.assertTrue(any("not a chain or inbox ID" in e for e in errs))

    def test_one_owner_per_id(self):
        errs = coord.check({"driver": board("driver", [GOOD]), "runner": board("runner", [GOOD])})
        self.assertTrue(any("one session owns each ID" in e for e in errs))

    def test_run_needs_order(self):
        run = dict(GOOD, id="speckle.run-a", kind="run", owner="owner")
        self.assertTrue(any("needs an 'order'" in e for e in coord.check({"driver": board("driver", [run])})))

    def test_message_is_one_json_line(self):
        items = coord.items({"driver": board("driver", [GOOD])})
        msg = coord.message(items, ["speckle.vt-threads"], "driver", says="s", asks="a")
        self.assertNotIn("\n", msg)
        body = json.loads(msg)
        self.assertEqual(body["coord"], 1)
        self.assertEqual(body["items"][0]["id"], "speckle.vt-threads")
        self.assertNotIn("_session", body["items"][0])
        with self.assertRaises(KeyError):
            coord.message(items, ["gpu.nothing"], "driver")

    def test_newer_local_copy_is_read(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "sessions.json"), "w") as f:
                json.dump({"sessions": {"driver": {"branch": "x"}}}, f)
            with open(os.path.join(d, "driver.json"), "w") as f:
                json.dump(board("driver", [GOOD]), f)
            boards, notes = coord.load(d)
            self.assertEqual(boards["driver"]["_from"], "this tree")
            self.assertEqual(notes, [])


if __name__ == "__main__":
    unittest.main()

"""Unit tests for the pieces: matching, citation classes, the registry's checks, parsers and change helpers."""
from __future__ import annotations

import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sourcepool import build, cited, collect, forge, registry, render, vendor, wayback, web  # noqa: E402
from sourcepool.paths import Paths  # noqa: E402
from sourcepool.textmatch import WordSet, haystack  # noqa: E402

REPO = Path(__file__).resolve().parents[3]


class TextMatch(unittest.TestCase):
    def test_whole_words_any_case(self):
        ws = WordSet.of(["A830", "Fold 7"])
        self.assertEqual(ws.match(haystack("The a830 GPU on the  FOLD\n7")), ["A830", "Fold 7"])
        self.assertEqual(ws.match(haystack("XA8301 and Fold 70")), [])

    def test_with_needs_one_more_word(self):
        ws = WordSet.of({"words": ["Proton"], "with": ["Wine", "Steam"]})
        self.assertEqual(ws.match(haystack("Proton Mail adds a feature")), [])
        self.assertEqual(ws.match(haystack("Proton 11 for Steam")), ["Proton"])

    def test_phrases_with_punctuation(self):
        self.assertEqual(WordSet.of(["tu:"]).match(haystack("tu: fix a8xx")), ["tu:"])
        self.assertEqual(WordSet.of(["512.8"]).match(haystack("driver 512.800.39")), [])


class Classify(unittest.TestCase):
    def cls(self, url):
        return cited.classify(url)

    def test_forge_items(self):
        c = self.cls("https://github.com/utkarshdalal/GameNative/pull/2520")
        self.assertEqual((c.cls, c.item, c.repo_key), ("item", ("pull", 2520), "github.com/utkarshdalal/gamenative"))
        self.assertEqual(self.cls("https://github.com/a/b/issues/3").item, ("issue", 3))
        c = self.cls("https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46551")
        self.assertEqual((c.forge, c.item, c.repo), ("gitlab", ("pull", 46551), "mesa/mesa"))
        c = self.cls("https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629")
        self.assertEqual((c.forge, c.item), ("forgejo", ("pull", 629)))

    def test_files_moving_and_fixed(self):
        self.assertEqual(self.cls("https://github.com/a/b/blob/main/src/x.c").cls, "file")
        self.assertEqual(self.cls("https://github.com/a/b/blob/0123abcd/src/x.c").cls, "fixed")
        self.assertEqual(self.cls("https://github.com/a/b/blob/v1.2/src/x.c").cls, "fixed")
        self.assertEqual(self.cls("https://raw.githubusercontent.com/a/b/refs/heads/main/x.txt").cls, "file")
        c = self.cls("https://git.eden-emu.dev/o/r/src/branch/android/app/build.gradle")
        self.assertEqual((c.cls, c.ref, c.path), ("file", "android", "app/build.gradle"))
        self.assertEqual(self.cls("https://web.archive.org/web/2026/https://x.org/").cls, "fixed")

    def test_never_fetched_and_other(self):
        self.assertEqual(self.cls("https://github.com/a/b/releases/download/v1/app.apk").cls, "download")
        self.assertEqual(self.cls("https://example.org/files/game.iso").cls, "download")
        self.assertEqual(self.cls("https://api.github.com/repos/a/b").cls, "api")
        self.assertEqual(self.cls("https://github.com/ClockworkBlack/Compiler/blob/x/y.md").cls, "self")
        self.assertEqual(self.cls("https://www.xda-developers.com/some-article/").cls, "page")
        self.assertEqual(self.cls("https://github.com/a/b").cls, "repo")

    def test_harvest_reads_research_text_only(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "research" / "pool").mkdir(parents=True)
            (root / "kit").mkdir()
            (root / "research" / "a.md").write_text("See (https://github.com/a/b/pull/1). And https://x.org/p.\n")
            (root / "research" / "pool" / "DIGEST.md").write_text("https://github.com/skip/me/pull/2\n")
            (root / "kit" / "tool.py").write_text("URL = 'https://github.com/code/only'\n")
            found = cited.harvest(root)
            self.assertEqual(sorted(found), ["https://github.com/a/b/pull/1", "https://x.org/p"])
            self.assertEqual(found["https://x.org/p"].files, ["research/a.md"])


def write_registry(root: Path, projects: str, rules: str = "rules: []\n", **more: str):
    """A registry in a temporary repository; `more` adds files by name (settings, pages, feeds)."""
    reg = root / "research" / "pool" / "registry"
    reg.mkdir(parents=True, exist_ok=True)
    (root / "kit").mkdir(exist_ok=True)
    (reg / "projects.yaml").write_text(textwrap.dedent(projects))
    (reg / "rules.yaml").write_text(textwrap.dedent(rules))
    for name, text in more.items():
        (reg / f"{name}.yaml").write_text(textwrap.dedent(text))
    return Paths(root)


class Registry(unittest.TestCase):
    def test_the_real_registry_loads(self):
        reg = registry.load(Paths(REPO))
        self.assertEqual(reg.warnings, [])
        bn = reg.project("banana-native")
        self.assertEqual(bn.key, "git.eden-emu.dev/wick3dphant0m/banananative")
        self.assertTrue(bn.cited_items, "citations at the old moceure address count for the project")
        self.assertNotIn("git.eden-emu.dev/inazuma2k8/banananative", {p.key for p in reg.projects})
        ids = [s["id"] for s in collect.sources(reg)]
        self.assertEqual(len(ids), len(set(ids)))

    def test_problems_are_reported(self):
        with tempfile.TemporaryDirectory() as d:
            paths = write_registry(Path(d), """\
                projects:
                  - {id: Bad Id, forge: github, repo: a/b}
                  - {id: ok, forge: svn, repo: a/b}
                  - {id: ok2, forge: github, repo: a/b, track: [x12]}
                  - {id: ok3, forge: gitlab, repo: a/b}
                """, """\
                rules:
                  - {id: r1, words: [x], kinds: [tweet]}
                  - {id: r2, words: [x], projects: [nope]}
                """)
            with self.assertRaises(registry.RegistryError) as cm:
                registry.load(paths, cited={})
            msg = str(cm.exception)
            for bit in ("id must be", "forge must be", "track entries", "needs a server", "unknown kinds",
                        "no project 'nope'"):
                self.assertIn(bit, msg)

    def test_track_kinds_and_moved_from(self):
        with tempfile.TemporaryDirectory() as d:
            paths = write_registry(Path(d), """\
                projects:
                  - id: mesa
                    forge: gitlab
                    server: gitlab.freedesktop.org
                    repo: mesa/mesa
                    track: [46551, "issue:12"]
                  - id: bn
                    forge: forgejo
                    server: git.eden-emu.dev
                    repo: New/BananaNative
                    moved_from: [git.eden-emu.dev/old/BananaNative]
                    not: [git.eden-emu.dev/copy/BananaNative]
                """)
            found = {u: cited.classify(u) for u in ("https://git.eden-emu.dev/old/BananaNative/pulls/7",
                                                     "https://git.eden-emu.dev/copy/BananaNative/pulls/8")}
            reg = registry.load(paths, cited=found)
            mesa, bn = reg.project("mesa"), reg.project("bn")
            self.assertEqual(mesa.track, {(None, 46551), ("issue", 12)})
            self.assertEqual([i[:2] for i in collect.tracked_items(mesa)], [["issue", 12], ["pull", 46551]])
            self.assertEqual(list(bn.cited_items), [("pull", 7)])
            self.assertEqual(len(reg.projects), 2)          # the copy is never pooled

    def test_refused_sites_and_mirrors(self):
        with tempfile.TemporaryDirectory() as d:
            paths = write_registry(Path(d), """\
                projects:
                  - {id: mesa, forge: gitlab, server: gitlab.freedesktop.org, repo: mesa/mesa, track: [46551]}
                  - {id: wine, forge: github, repo: wine-mirror/wine, mirror_of: gitlab.winehq.org/wine/wine}
                """, settings="""\
                refused_hosts:
                  gitlab.freedesktop.org: "robots.txt disallows everything (test)"
                  gitlab.winehq.org: "a bot check (test)"
                  refuses.example: "403 to crawlers (test)"
                """)
            found = {u: cited.classify(u) for u in (
                "https://gitlab.winehq.org/wine/wine/-/merge_requests/9",
                "https://gitlab.winehq.org/wine/wine/-/blob/master/dlls/ntdll/env.c",
                "https://refuses.example/some/page", "https://www.refuses.example/other",
                "https://fine.example/page")}
            reg = registry.load(paths, cited=found)
            mesa, wine = reg.project("mesa"), reg.project("wine")
            self.assertIn("robots.txt", mesa.refused)
            self.assertEqual(wine.refused, "")
            self.assertEqual(len(reg.projects), 2)                 # the home address is no project of its own
            self.assertEqual(wine.cited_items, {})                 # its merge requests stay at home...
            self.assertEqual(list(wine.cited_files), [("master", "dlls/ntdll/env.c")])   # ...its code is mirrored
            ids = {s["id"] for s in collect.sources(reg)}
            self.assertNotIn("p:mesa", ids)
            self.assertIn("p:wine", ids)
            self.assertEqual({s["id"] for s in collect.link_sources(reg)}, {"links:fine.example"})
            page = render.project_md(reg, mesa, {})
            self.assertIn("refuses automated reading", page)
            self.assertIn("https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46551", page)
            self.assertIn("2 cited pages on refuses.example, www.refuses.example are never checked",
                          render.links_md(reg, {}, {}))

    def test_a_page_on_a_refused_site_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            paths = write_registry(Path(d), "projects: []\n", settings="""\
                refused_hosts: {dolphin-emu.org: "403 to automated clients (test)", "not a host": ""}
                """, pages="""\
                pages:
                  - {id: dl, url: "https://dolphin-emu.org/download/"}
                """, feeds="""\
                feeds:
                  - {id: blog, url: "https://www.dolphin-emu.org/blog/feeds/"}
                """)
            with self.assertRaises(registry.RegistryError) as cm:
                registry.load(paths, cited={})
            msg = str(cm.exception)
            self.assertEqual(msg.count("refuses automated reading"), 2)
            self.assertIn("is not a host name", msg)
            self.assertIn("needs a why", msg)

    def test_pages_to_check_by_hand(self):
        with tempfile.TemporaryDirectory() as d:
            url = "https://support.example/articles/abc/activation"
            paths = write_registry(Path(d), "projects: []\n", pages=f"""\
                pages:
                  - {{id: fine, url: "https://fine.example/page", label: doc, tier: b}}
                by_hand:
                  - {{id: key, url: "{url}", label: vendor, about: Finding the key, why: The game waits for it.}}
                """)
            reg = registry.load(paths, cited={url: cited.classify(url)})
            self.assertEqual([p.id for p in reg.by_hand], ["key"])
            ids = {s["id"] for s in collect.sources(reg)}
            self.assertIn("page:fine", ids)
            self.assertFalse(any(i.endswith(":key") or i == "links:support.example" for i in ids), ids)
            md = render.pages_md(reg, {})
            self.assertIn("## Check by hand", md)
            self.assertIn(url, md)
            self.assertIn("The game waits for it.", md)
            # the same id twice is an error, and a by-hand page needs an address
            paths = write_registry(Path(d), "projects: []\n", pages="""\
                pages:
                  - {id: key, url: "https://fine.example/page"}
                by_hand:
                  - {id: key, url: "https://support.example/a"}
                  - {id: nourl}
                """)
            with self.assertRaises(registry.RegistryError) as cm:
                registry.load(paths, cited={})
            self.assertIn("page:key", str(cm.exception))
            self.assertIn("nourl", str(cm.exception))

    def test_choosing_sources(self):
        self.assertTrue(collect.chosen("p:gamenative", ["gamenative"]))
        self.assertTrue(collect.chosen("p:gamenative", ["p:gamenative"]))
        self.assertTrue(collect.chosen("page:pcgw-gtav", ["feed:xda", "page:*"]))
        self.assertFalse(collect.chosen("p:gamenative", ["page:*", "gamenative-gamescope"]))

    def test_rule_scope(self):
        r = registry.Rule("x", WordSet.of(["a"]), "why", projects=["bn"], kinds=["release"])
        self.assertTrue(r.applies("release", "bn"))
        self.assertFalse(r.applies("issue", "bn"))
        self.assertFalse(r.applies("release", "other"))
        self.assertFalse(registry.Rule("y", WordSet.of(["a"]), "w").applies("news"))
        self.assertTrue(registry.Rule("z", WordSet.of(["a"]), "w", news=True).applies("news"))
        # Steam is noisy like news: only a rule that names it looks at it
        self.assertFalse(registry.Rule("y", WordSet.of(["a"]), "w").applies("steam"))
        self.assertTrue(registry.Rule("s", WordSet.of(["a"]), "w", kinds=["steam"]).applies("steam"))
        self.assertFalse(registry.Rule("s", WordSet.of(["a"]), "w", kinds=["steam"]).applies("release"))


class Parsers(unittest.TestCase):
    def test_release_notes_read_as_plain_text(self):
        notes = ("<!-- template -->## Downloads\n- **`gamenative-v1.3.0.apk`** — Standard build. See [the guide]"
                 "(https://example.org/g \"t\").\n- XR build\n> quoted &amp; <b>bold</b>&nbsp;*em*, 2*3*4, max_map_count")
        out = forge.excerpt(notes, 500)
        self.assertEqual(out, "Downloads\n· gamenative-v1.3.0.apk — Standard build. See the guide.\n· XR build\n"
                              "quoted & bold em, 2*3*4, max_map_count")
        self.assertEqual(forge.excerpt("- first\n- second", 100), "first\n· second")

    def test_tags_are_read_like_the_known_release(self):
        self.assertEqual(forge.tag_shape("wine-11.23"), ("wine-", 2))
        self.assertEqual(forge.tag_shape("wine-20050930"), ("wine-", 1))     # Wine's old date tags
        self.assertEqual(forge.tag_shape("v0.3.54"), ("v", 3))
        tags = ["wine-1.0", "wine-20050930", "wine-11.0-rc1", "wine-10.20", "wine-11.0", "wine-11.2"]
        same = [t for t in tags if forge.tag_shape(t) == forge.tag_shape("wine-10.0")]
        self.assertEqual(sorted(same, key=forge.tag_order, reverse=True),
                         ["wine-11.2", "wine-11.0", "wine-11.0-rc1", "wine-10.20", "wine-1.0"])
        self.assertEqual(sorted(["2609", "2612", "2609b"], key=forge.tag_order), ["2609", "2609b", "2612"])
        self.assertLess(forge.tag_order("v0.3.54"), forge.tag_order("v0.3.55-preview"))
        self.assertLess(forge.tag_order("v0.3.55-preview"), forge.tag_order("v0.3.55"))

    def test_a_feed_without_items_is_an_error(self):
        class Answer:
            status, content = 200, b"<html><body><p>Checking your browser</p></body></html>"

        class Fetcher:
            def get(self, url, **kw):
                return Answer()

        src = {"id": "feed:x", "url": "https://news.example/feed", "pool": {}}
        with self.assertRaises(RuntimeError) as cm:
            list(web.NEWSFEED.crawl(Fetcher(), src, None, None, None, None, None))
        self.assertIn("no items", str(cm.exception))

    def test_a_bot_check_is_left_alone(self):
        class Answer:
            def __init__(self, status, headers=None, content=b"<html>please wait</html>"):
                self.status, self.headers, self.content, self.url = status, headers or {}, content, ""

        class Fetcher:
            def __init__(self, answers):
                self.answers, self.blocked, self.asked = list(answers), [], []
                self.blocklist = self

            def add(self, url, reason, source_id=None):
                self.blocked.append((url, reason, source_id))

            def get(self, url, **kw):
                self.asked.append(url)
                return self.answers.pop(0)

        self.assertEqual(web.bot_check(Answer(202, {"X-Amzn-Waf-Action": "challenge"})),
                         "HTTP 202 bot check (AWS WAF challenge)")
        self.assertEqual(web.bot_check(Answer(405, content=b"<script src='x.token.awswaf.com'>")), "HTTP 405 bot check")
        self.assertEqual(web.bot_check(Answer(405)), "")          # a plain 405 is the server's own answer
        self.assertEqual(web.bot_check(Answer(200)), "")
        # a watched page: the site goes on the block list and the source stops as blocked, not as a page error
        f = Fetcher([Answer(202)])
        src = {"id": "page:nfl", "url": "https://www.example.org/", "pool": {"label": "doc"}}
        with self.assertRaises(web.Blocked):
            list(web.PAGEWATCH.crawl(f, src, None, None, None, None, None))
        self.assertEqual(f.blocked, [("https://www.example.org/", "HTTP 202 bot check", "page:nfl")])
        # a feed likewise
        f = Fetcher([Answer(202)])
        with self.assertRaises(web.Blocked):
            list(web.NEWSFEED.crawl(f, {"id": "feed:x", "url": "https://news.example/feed", "pool": {}},
                                    None, None, None, None, None))
        # the link check marks the page blocked and leaves the rest of the site for later
        f = Fetcher([Answer(202), Answer(200)])
        src = {"id": "links:example.org", "pool": {"host": "example.org", "urls": ["https://example.org/a",
                                                                                 "https://example.org/b"]}}
        recs = list(web.LINKS.crawl(f, src, None, None, None, None, None))
        self.assertEqual([r.meta["status"] for r in recs], ["blocked"])
        self.assertEqual(len(f.asked), 1)

    def test_firmware_listing(self):
        xml = (b'<?xml version="1.0"?><versioninfo><firmware><version><latest o="16">A1B2C3D4/E5F6/A1B2C3D4/A1</latest>'
               b'<upgrade><value>OLD1OLD2/X/Y/</value></upgrade></version></firmware></versioninfo>')
        self.assertEqual(vendor.parse_version_xml(xml),
                         {"latest": "A1B2C3D4/E5F6/A1B2C3D4/A1", "android": "16", "older": ["OLD1OLD2/X/Y/"]})
        evil = b'<?xml version="1.0"?><!DOCTYPE x [<!ENTITY a "aaaa">]><versioninfo/>'
        self.assertIsNone(vendor.parse_version_xml(evil))
        self.assertIsNone(vendor.parse_version_xml(b"<html>not xml"))
        self.assertIsNone(vendor.parse_version_xml(b"<versioninfo><firmware><version><latest o='16'>"
                                                   b"<script>x</script></latest></version></firmware></versioninfo>"))

    def test_redirect_that_only_tidies_the_address(self):
        self.assertTrue(web.same_place("http://x.org/a/", "https://www.x.org/a"))
        self.assertFalse(web.same_place("https://x.org/a", "https://x.org/b"))
        self.assertFalse(web.same_place("https://x.org/a", "https://y.org/a"))

    def test_feed_dates_and_text(self):
        self.assertEqual(web.feed_date("Tue, 02 Dec 2026 10:00:00 GMT"), "2026-12-02T10:00:00+00:00")
        self.assertEqual(web.feed_date("2026-12-02T10:00:00Z"), "2026-12-02T10:00:00+00:00")
        self.assertIsNone(web.feed_date("soon"))
        self.assertEqual(web.plain("<p>A &amp; B</p>"), "A & B")

    def test_forge_shapes(self):
        self.assertEqual(forge.excerpt("<!-- hidden -->Hello ![img](x.png) world", 100), "Hello world")
        self.assertTrue(forge.excerpt("word " * 50, 20).endswith("…"))
        self.assertEqual(forge.state_of({"state": "closed", "pull_request": {"merged_at": "2026-01-01"}}), "merged")
        self.assertEqual(forge.state_of({"state": "opened"}), "open")
        self.assertEqual(forge.item_key("gitlab", "pull", 5), "!5")
        self.assertEqual(forge.item_key("github", "issue", 5), "#5")
        gl = forge.Api("gitlab", "https://gitlab.example/api/v4", "group/sub/proj")
        self.assertEqual(gl.repo_url(), "https://gitlab.example/api/v4/projects/group%2Fsub%2Fproj")
        it = gl.norm_item({"iid": 9, "title": "MR", "state": "merged", "merge_status": "x", "merged_at":
                           "2026-02-01T00:00:00Z", "web_url": "https://g/x"}, 100)
        self.assertEqual((it["kind"], it["state"], it["merged"]), ("pull", "merged", "2026-02-01T00:00:00+00:00"))
        fj = forge.Api("forgejo", "https://f/api/v1", "o/r")
        it = fj.norm_item({"number": 3, "state": "closed", "pull_request": {"merged": True}}, 100)
        self.assertEqual((it["kind"], it["state"]), ("pull", "merged"))


class Helpers(unittest.TestCase):
    def test_diff_lines(self):
        added, removed = build.diff_lines("a\nb\nc", "a\nb2\nc\nd")
        self.assertEqual((added, removed), (["b2", "d"], ["b"]))

    def test_markdown_safety(self):
        self.assertEqual(build.q("*x* [y](z) <b>"), "\\*x\\* \\[y\\](z) \\<b\\>")
        self.assertEqual(build.u("javascript:alert(1)"), "")
        self.assertEqual(build.u("https://a.b/c"), "https://a.b/c")

    def test_new_address_keeps_the_page(self):
        new = "https://git.eden-emu.dev/Wick3dPhant0m/BananaNative"
        key = "git.eden-emu.dev/moceure/banananative"
        self.assertEqual(render.new_address("https://git.eden-emu.dev/moceure/BananaNative/issues/338", key, new),
                         new + "/issues/338")
        self.assertEqual(render.new_address("https://git.eden-emu.dev/moceure/BananaNative", key, new), new)
        self.assertEqual(render.new_address("https://other.host/moceure/BananaNative/wiki", key, new), new)

    def test_reasons_and_versions(self):
        self.assertEqual(build.reason("blocked: x.org: HTTP 403 bot-protection challenge"),
                         "the site blocks automated reading")
        self.assertEqual(build.reason("error (api): RateLimited: spent"), "API rate limit (tried again later)")
        self.assertEqual(build.reason("error (api): RuntimeError: the repository answered HTTP 404"),
                         "not found (HTTP 404)")
        tags = ["v1.9", "v1.10", "v1.2"]
        self.assertEqual(sorted(tags, key=build.version_key), ["v1.2", "v1.9", "v1.10"])
        self.assertEqual(build.nice("2026-12-03T10:00:00+00:00"), "3 Dec 2026")



class Archive(unittest.TestCase):
    def test_parse_cdx(self):
        rows = [["timestamp", "digest", "length"], ["20261201000000", "AB", "910"], ["2026", "x", "1"],
                ["20261120080000", "CD", "-"], "junk"]
        self.assertEqual(wayback.parse_cdx(rows), [{"ts": "20261201000000", "digest": "AB", "length": 910},
                                                   {"ts": "20261120080000", "digest": "CD", "length": None}])
        self.assertEqual(wayback.parse_cdx([]), [])
        self.assertEqual(wayback.parse_cdx({"error": 1}), [])
        self.assertEqual(wayback.ts_day("20261203154501"), "2026-12-03")
        self.assertEqual(wayback.ts_day("nope"), "")

    def test_versions_keep_newest(self):
        with tempfile.TemporaryDirectory() as t:
            paths = Paths(Path(t), Path(t) / "work")
            for i, day in enumerate(("2026-12-01", "2026-12-02", "2026-12-03")):
                self.assertTrue(build.save_version(paths, "pg", day, f"text {i}", keep=2))
            self.assertFalse(build.save_version(paths, "pg", "2026-12-04", "text 2", keep=2))  # same text
            self.assertEqual([p.stem for p in build.versions(paths, "pg")], ["2026-12-02", "2026-12-03"])

    def test_no_wayback_for_refused_or_by_hand(self):
        reg = registry.load(Paths.default(), cited={})
        ids = {s["id"] for s in collect.wayback_sources(reg)}
        self.assertEqual(ids, {f"wayback:{pg.id}" for pg in reg.pages})
        self.assertFalse(ids & {f"wayback:{pg.id}" for pg in reg.by_hand})


if __name__ == "__main__":
    unittest.main()

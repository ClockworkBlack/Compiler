"""End to end, offline: a fake GitHub, Forgejo, GitLab, Samsung firmware server, Steam, news feed, page and cited
pages on a local server; four runs of the real pipeline (OpenCrawl included) and what research/pool/ says after each.

  run 1  baseline: only what is news to the research (a newer release than `known`, a cited item that is gone, a
         cited repository that moved, the first firmware reading)
  run 2  every kind of change at once
  run 3  nothing changed: no event, no generated file changes (only data/state.json, the run log)
  run 4  the work folder is lost: everything is read again from scratch and still nothing is announced twice
  run 5  the work folder is lost and a page changes: compared with the committed version in archive/
  run 6  the work folder and the committed versions are lost and a page changes: compared with the Wayback copy
"""
from __future__ import annotations

import datetime as dt
import json
import shutil
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fakeweb import FakeWeb  # noqa: E402

from sourcepool import cited, registry  # noqa: E402
from sourcepool.collect import run  # noqa: E402
from sourcepool.paths import Paths  # noqa: E402
from sourcepool.render import render  # noqa: E402


def ago(days: float = 0, hours: float = 0) -> str:
    t = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days, hours=hours)
    return t.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def gh_item(n, title, state="open", merged_at=None, pull=False, updated=None, body=""):
    j = {"number": n, "title": title, "state": state, "html_url": f"https://github.com/acme/widget/"
         f"{'pull' if pull else 'issues'}/{n}", "created_at": ago(20), "updated_at": updated or ago(1),
         "closed_at": merged_at, "body": body, "labels": []}
    if pull:
        j["pull_request"] = {"merged_at": merged_at}
    return j


def gh_commit(sha, msg, when):
    return {"sha": sha, "commit": {"message": msg, "committer": {"date": when}},
            "html_url": f"https://github.com/acme/widget/commit/{sha}"}


FOTA = ('<?xml version="1.0" encoding="UTF-8"?><versioninfo><url>http://fota/</url><firmware><model>SM-F966U1</model>'
        '<cc>XAA</cc><version><latest o="{o}">{v}</latest><upgrade><value rcount="1" fwsize="1">'
        'F966U1UES2AYJ1/F966U1OYM2AYJ1/F966U1UES2AYJ1/</value></upgrade></version></firmware></versioninfo>')
PAGE = "<html><head><title>Will it run</title></head><body><main>{}</main></body></html>"
RSS = ('<?xml version="1.0"?><rss version="2.0"><channel><title>Phone news</title>{}</channel></rss>')


def rss_item(guid, title, desc="", when="Tue, 02 Dec 2026 10:00:00 GMT"):
    return (f"<item><title>{title}</title><link>https://news.example.com/{guid}</link><guid>{guid}</guid>"
            f"<pubDate>{when}</pubDate><description>{desc}</description></item>")


class Pipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.web = FakeWeb()
        cls.tmp = Path(tempfile.mkdtemp(prefix="pool-test-"))
        cls.repo = cls.tmp / "repo"
        cls.work = cls.tmp / "work"
        cls._skip = cited.SKIP_HOSTS
        cited.SKIP_HOSTS = set()            # the test's cited pages live on 127.0.0.1
        cls.make_repo()
        cls.serve_run1()

    @classmethod
    def tearDownClass(cls):
        cited.SKIP_HOSTS = cls._skip
        cls.web.close()
        shutil.rmtree(cls.tmp, ignore_errors=True)

    # ------------------------------------------------------------------ the repository under test
    @classmethod
    def make_repo(cls):
        b = cls.web.base
        reg = cls.repo / "research" / "pool" / "registry"
        reg.mkdir(parents=True)
        (cls.repo / "kit").mkdir()
        (cls.repo / "research" / "notes.md").write_text(textwrap.dedent(f"""\
            # Notes
            - The fix is https://github.com/acme/widget/pull/5 and the bug https://github.com/acme/widget/issues/9.
            - Quoted: https://github.com/acme/widget/blob/main/src/core.c (line 10).
            - Old project: https://github.com/acme/oldname
            - Forgejo: https://codeberg.org/team/forge-proj/pulls/3 and GitLab https://gitlab.com/group/glproj/-/merge_requests/11
            - Pages: {b}/docs/guide.html, {b}/docs/old.html, {b}/docs/moved.html
            - A copy, not the project: https://github.com/fake/copy/issues/1
            - Never fetched: https://github.com/acme/widget/releases/download/v1.0/widget.apk
            """))
        (reg / "projects.yaml").write_text(textwrap.dedent("""\
            projects:
              - id: widget
                name: Widget
                forge: github
                repo: acme/widget
                tier: a
                known: {release: v1.0, date: 2026-11-01}
                track: [7]
                keywords: [Adreno 830]
                not: [github.com/fake/copy]
                why: Widget drives the build.
              - id: forge-proj
                forge: forgejo
                server: codeberg.org
                repo: team/forge-proj
                tier: b
              - id: glproj
                forge: gitlab
                server: gitlab.com
                repo: group/glproj
                tier: b
                tags: true
            """))
        (reg / "pages.yaml").write_text(f"pages:\n  - {{id: will-it-run, url: '{b}/page.html', label: report, "
                                        f"tier: a, about: A test page, why: It says what runs}}\n")
        (reg / "feeds.yaml").write_text(textwrap.dedent(f"""\
            feeds:
              - {{id: phonenews, url: '{b}/feed.xml', site: Phone News, label: lead, tier: a}}
            exclude: [deal]
            keywords:
              the phone: [Fold 7]
            """))
        (reg / "vendor.yaml").write_text(textwrap.dedent("""\
            firmware:
              - {id: sm-f966u1, model: SM-F966U1, regions: [XAA], tier: a, why: Do not update yet.}
            steam:
              - {id: gtav-legacy, appid: 271590, name: GTA V Legacy, tier: a}
            """))
        (reg / "rules.yaml").write_text(textwrap.dedent("""\
            rules:
              - {id: heat, words: [throttling], why: Heat is the limit.}
              - {id: firmware, words: [Android 17], with: [Fold, Galaxy, F966U1], news: true, why: Do not update.}
              - {id: gtav-update, kinds: [steam], words: [title update], why: The launcher may change.}
            """))
        (reg / "settings.yaml").write_text(textwrap.dedent(f"""\
            allow_private_networks: true
            min_interval_seconds: 0
            host_intervals: {{}}
            api_endpoints: []
            recheck_days: {{files: 0, links: 0}}
            api_overrides:
              github: {b}/gh
              codeberg.org: {b}/fj/api/v1
              gitlab.com: {b}/gl/api/v4
              fota: {b}/fota
              steam: {b}/steam
              wayback: {b}/wb
            """))

    # ------------------------------------------------------------------ what the fake web serves
    @classmethod
    def serve_run1(cls):
        w = cls.web
        gh = "/gh/repos/acme/widget"
        w.json(gh, {"full_name": "acme/widget", "default_branch": "main", "pushed_at": ago(0),
                    "html_url": "https://github.com/acme/widget", "description": "Widget"})
        cls.releases = [
            {"tag_name": "v1.1", "name": "Widget 1.1", "published_at": ago(5), "html_url":
             "https://github.com/acme/widget/releases/tag/v1.1", "body": "Bug fixes", "assets": [{"name": "w.apk",
                                                                                                    "size": 9}]},
            {"tag_name": "v1.0", "name": "Widget 1.0", "published_at": "2026-11-01T00:00:00Z",
             "html_url": "https://github.com/acme/widget/releases/tag/v1.0", "body": "First"}]
        w.fn(gh + "/releases", lambda q: (200, cls.releases, "application/json", {}))
        cls.pulls = [gh_item(4, "Old merged change", "closed", ago(2), pull=True, updated=ago(2))]
        w.fn(gh + "/pulls", lambda q: (200, cls.pulls, "application/json", {}))
        cls.issues = [gh_item(8, "Crash on start"), gh_item(10, "Throttling on Adreno 830")]
        w.fn(gh + "/issues", lambda q: (200, cls.issues, "application/json", {}))
        w.json(gh + "/issues/5", gh_item(5, "Add memory fix", pull=True))
        w.json(gh + "/issues/7", gh_item(7, "Tracked by the registry"))
        cls.commits = [gh_commit("a" * 40, "Initial", ago(3))]
        cls.file_commits = [gh_commit("b" * 40, "Touch core", ago(4))]
        w.fn(gh + "/commits", lambda q: (200, cls.file_commits if q.get("path") == "src/core.c" else cls.commits,
                                         "application/json", {}))
        w.json("/gh/repos/acme/oldname", {"full_name": "acme/newname", "html_url": "https://github.com/acme/newname"})
        w.json("/gh/repos/acme/oldname/releases", [])
        w.json("/gh/repos/acme/newname/releases", [])
        w.json("/gh/repos/acme/newname/tags", [])

        fj = "/fj/api/v1/repos/team/forge-proj"
        w.json(fj, {"full_name": "team/forge-proj", "default_branch": "main", "updated_at": ago(1),
                    "html_url": "https://codeberg.org/team/forge-proj"})
        w.json(fj + "/releases", [])
        w.json(fj + "/tags", [{"name": "v2.0", "commit": {"sha": "c" * 40, "created": ago(20)}}])
        w.json(fj + "/pulls", [])
        w.json(fj + "/issues", [])
        w.json(fj + "/issues/3", {"number": 3, "title": "Forgejo pull", "state": "open", "pull_request":
                                  {"merged": False, "merged_at": None}, "html_url":
                                  "https://codeberg.org/team/forge-proj/pulls/3", "updated_at": ago(2),
                                  "created_at": ago(9)})

        gl = "/gl/api/v4/projects/group%2Fglproj"
        w.json(gl, {"path_with_namespace": "group/glproj", "default_branch": "main", "last_activity_at": ago(1),
                    "web_url": "https://gitlab.com/group/glproj"})
        w.json(gl + "/releases", [])
        w.json(gl + "/repository/tags", [{"name": "1.0.0", "commit": {"id": "d" * 40, "committed_date": ago(30)}}])
        w.json(gl + "/merge_requests", [])
        w.json(gl + "/issues", [])
        w.json(gl + "/merge_requests/11", {"iid": 11, "title": "Turnip fix", "state": "opened",
                                           "merge_status": "can_be_merged", "updated_at": ago(1),
                                           "created_at": ago(5),
                                           "web_url": "https://gitlab.com/group/glproj/-/merge_requests/11"})

        w.text("/page.html", PAGE.format("<p>GTA V Legacy: playable</p><p>Line B</p><p>Line C</p>"))
        cls.feed_items = [rss_item("a1", "Galaxy Z Fold 7 review"), rss_item("a2", "Fold 7 deal: 300 off"),
                          rss_item("a3", "Some other phone")]
        w.fn("/feed.xml", lambda q: (200, RSS.format("".join(cls.feed_items)), "application/rss+xml", {}))
        cls.fota = ("16", "F966U1UES3AYK1/F966U1OYM3AYK1/F966U1UES3AYK1/F966U1UES3AYK1")
        w.fn("/fota/XAA/SM-F966U1/version.xml",
             lambda q: (200, FOTA.format(o=cls.fota[0], v=cls.fota[1]), "text/xml", {}))
        cls.steam = [{"gid": "1001", "title": "Patch notes", "url": "https://store.steampowered.com/news/app/271590/1001",
                      "contents": "Fixes", "feedlabel": "Community Announcements", "date": 1764600000,
                      "feedname": "steam_community_announcements", "feed_type": 1}]
        w.fn("/steam/ISteamNews/GetNewsForApp/v2/",
             lambda q: (200, {"appnews": {"appid": 271590, "newsitems": cls.steam}}, "application/json", {}))
        # the Wayback Machine: two recent captures of the watched page, the oldest from 2019, and the newest copy
        cdx_head = ["timestamp", "digest", "length"]
        recent = [cdx_head, ["20261120080000", "AAAA", "900"], ["20261201000000", "BBBB", "910"]]
        oldest = [cdx_head, ["20190305120000", "ZZZZ", "400"]]
        w.fn("/wb/cdx/search/cdx", lambda q: (200, oldest if q.get("limit") == "1" else recent, "application/json",
                                              {}))
        w.text(f"/wb/web/20261201000000id_/{cls.web.base}/page.html",
               PAGE.format("<p>GTA V Legacy: broken</p><p>Line B</p><p>Line C</p>"))
        w.text("/docs/guide.html", PAGE.format("<p>Guide</p>"))
        w.text("/docs/old.html", PAGE.format("<p>Old</p>"))
        w.redirect("/docs/moved.html", "/docs/new-home.html")
        w.text("/docs/new-home.html", PAGE.format("<p>New home</p>"))

    @classmethod
    def serve_run2(cls):
        w = cls.web
        cls.releases.insert(0, {"tag_name": "v1.2", "name": "Widget 1.2", "published_at": ago(0, 1),
                                "html_url": "https://github.com/acme/widget/releases/tag/v1.2",
                                "body": "Fixes throttling on Adreno 830 phones", "assets": []})
        w.json("/gh/repos/acme/widget/issues/5", gh_item(5, "Add memory fix", "closed", ago(0, 1), pull=True,
                                                        updated=ago(0, 1)))
        cls.pulls.insert(0, gh_item(20, "Add Fold 7 workaround", "closed", ago(0, 1), pull=True, updated=ago(0, 1)))
        cls.issues.insert(0, gh_item(21, "Throttling after ten minutes", updated=ago(0, 1)))
        cls.file_commits.insert(0, gh_commit("e" * 40, "Rework core", ago(0, 1)))
        cls.commits.insert(0, gh_commit("f" * 40, "Handle Adreno 830 quirk", ago(0, 1)))
        w.text("/page.html", PAGE.format("<p>GTA V Legacy: playable</p><p>Line B2</p><p>Line C</p><p>Line D</p>"))
        cls.feed_items.insert(0, rss_item("a4", "Galaxy Z Fold 7 gets One UI 9 with Android 17"))
        cls.steam.insert(0, {"gid": "1002", "title": "Title Update 1.71", "url":
                             "https://store.steampowered.com/news/app/271590/1002", "contents": "Launcher changes",
                             "feedlabel": "Community Announcements", "date": 1764700000,
                             "feedname": "steam_community_announcements", "feed_type": 1})
        # a weekly event: listed in vendor/steam.md, never in the digest (only a rule naming steam looks at Steam,
        # so the kind-less heat rule does not pick up its "throttling")
        cls.steam.insert(0, {"gid": "1003", "title": "Weekly bonuses", "url":
                             "https://store.steampowered.com/news/app/271590/1003", "contents": "No throttling of rewards",
                             "feedlabel": "Community Announcements", "date": 1764710000,
                             "feedname": "steam_community_announcements", "feed_type": 1})
        cls.fota = ("17", "F966U1UES4AZA1/F966U1OYM4AZA1/F966U1UES4AZA1/F966U1UES4AZA1")
        w.text("/docs/old.html", "gone", status=404)

    # ------------------------------------------------------------------ helpers
    def cycle(self):
        paths = Paths(self.repo, self.work)
        reg = registry.load(paths)
        run(paths, reg, minutes=2, workers=4, force=True, log=lambda *a: None)
        return render(paths, reg, log=lambda *a: None), paths

    def data(self, name):
        return json.loads((self.repo / "research" / "pool" / "data" / f"{name}.json").read_text())

    def snapshot(self):
        root = self.repo / "research" / "pool"
        return {str(p.relative_to(root)): p.read_text() for p in root.rglob("*") if p.is_file()
                and "registry" not in p.parts and p.name != "state.json"}

    # ------------------------------------------------------------------ the runs, in order
    def test_pipeline(self):
        out, paths = self.cycle()
        ids = {e["id"] for e in out["events"]}
        self.assertIn("newer:widget:v1.1", ids)
        self.assertIn("item:widget:#9:gone", ids)
        self.assertIn("moved:acme-oldname:acme/newname", ids)
        self.assertIn("fw:sm-f966u1:XAA:F966U1UES3AYK1/F966U1OYM3AYK1/F966U1UES3AYK1/F966U1UES3AYK1", ids)
        self.assertEqual(len(ids), 4, sorted(ids))       # nothing else is news on a first reading
        proj = self.data("projects")["projects"]
        self.assertEqual(proj["widget"]["items"]["#5"]["state"], "open")
        self.assertEqual(proj["widget"]["items"]["#7"]["state"], "open")
        self.assertEqual(proj["forge-proj"]["items"]["#3"]["state"], "open")
        self.assertEqual(proj["glproj"]["items"]["!11"]["state"], "open")
        self.assertEqual(proj["glproj"]["tags"][0]["tag"], "1.0.0")
        self.assertEqual(proj["forge-proj"]["tags"][0]["tag"], "v2.0")
        self.assertEqual([m["key"] for m in proj["widget"]["matches"]], ["#10"])
        self.assertNotIn("fake-copy", proj)               # a look-alike copy is never pooled
        news = self.data("news")["items"]
        self.assertEqual([v["title"] for v in news.values()], ["Galaxy Z Fold 7 review"])  # deal skipped
        links = self.data("links")["links"]
        b = self.web.base
        self.assertEqual(links[f"{b}/docs/guide.html"]["status"], "ok")
        self.assertEqual(links[f"{b}/docs/moved.html"]["status"], "moved")
        self.assertFalse(any("/releases/download/" in path for path, _ in self.web.hits))
        root = self.repo / "research" / "pool"
        for rel in ("DIGEST.md", "projects/widget.md", "projects/README.md", "pages/README.md", "news/README.md",
                    "vendor/firmware.md", "vendor/steam.md", "links/README.md"):
            self.assertTrue((root / rel).exists(), rel)
        self.assertIn("Cites a copy", (root / "links/README.md").read_text())
        # the page's text is committed, the Wayback Machine's newest copy beside it, and the tracker lists both
        today = dt.datetime.now(dt.timezone.utc).date().isoformat()
        pdir = root / "archive" / "pages" / "will-it-run"
        self.assertIn("Line B", (pdir / f"{today}.txt").read_text())
        self.assertIn("GTA V Legacy: broken", (pdir / "wayback-2026-12-01.txt").read_text())
        arch = self.data("archive")["pages"]["will-it-run"]
        self.assertEqual(arch["versions"], 1)
        self.assertEqual(arch["wayback"]["captures"], 2)
        self.assertEqual(arch["wayback"]["newest"], "2026-12-01")
        self.assertEqual(arch["wayback"]["oldest"], "2019-03-05")
        self.assertFalse(arch["wayback"]["matches_latest"])
        self.assertIn("| [will-it-run](", (root / "archive/README.md").read_text())
        self.assertIn("[archive/](archive/README.md)", (root / "DIGEST.md").read_text())
        self.assertIn("newer than the research knows", (root / "DIGEST.md").read_text())

        # ---- run 2: every kind of change
        self.serve_run2()
        out, _ = self.cycle()
        by = {e["id"]: e for e in out["events"]}
        sec = lambda eid: by[eid]["section"]  # noqa: E731
        self.assertEqual(sec("release:widget:v1.2"), "look")
        self.assertIn("newer than the research knows", by["release:widget:v1.2"]["title"])
        self.assertIn("heat:", by["release:widget:v1.2"]["why"])
        self.assertTrue(any(k.startswith("item:widget:#5:merged") for k in by), sorted(by))
        self.assertEqual(sec("merged:widget:#20"), "merged")
        self.assertEqual(sec("match:widget:#21"), "issue")
        self.assertEqual(sec("commit:widget:" + "f" * 12), "commit")
        self.assertEqual(sec("file:widget:main:src/core.c:" + "e" * 12), "file")
        page = next(e for k, e in by.items() if k.startswith("page:will-it-run:"))
        self.assertEqual(page["section"], "page")
        self.assertIn("added: Line B2", page["detail"])
        self.assertIn("removed: Line B", page["detail"])
        self.assertEqual(sec("news:phonenews|a4"), "look")
        self.assertEqual(sec("steam:gtav-legacy:1002"), "look")
        self.assertIn("gtav-update", by["steam:gtav-legacy:1002"]["why"])
        self.assertNotIn("steam:gtav-legacy:1003", by)
        self.assertIn("Weekly bonuses", (self.repo / "research" / "pool" / "vendor" / "steam.md").read_text())
        self.assertTrue(any(k.startswith("fw:sm-f966u1:XAA:F966U1UES4AZA1") and e["section"] == "look"
                            for k, e in by.items()))
        self.assertTrue(any(k.startswith(f"link:{b}/docs/old.html:gone") for k in by))
        digest = (self.repo / "research" / "pool" / "DIGEST.md").read_text()
        for heading in ("### Needs a look", "### Merged lately", "### Quoted code that changed",
                        "### Pages that changed", "### Broken links"):
            self.assertIn(heading, digest)
        self.assertEqual(self.data("projects")["projects"]["widget"]["items"]["#5"]["state"], "merged")

        # ---- run 3: nothing changed
        before = self.snapshot()
        out, _ = self.cycle()
        self.assertEqual(out["events"], [])
        self.assertEqual(self.snapshot(), before)

        # ---- run 4: the work folder is lost; nothing is announced twice
        shutil.rmtree(self.work)
        out, _ = self.cycle()
        self.assertEqual(out["events"], [], [e["id"] for e in out["events"]])
        self.assertEqual(self.snapshot(), before)

        # ---- run 5: the work folder is lost and the page changes: the committed version is the earlier text
        shutil.rmtree(self.work)
        self.web.text("/page.html", PAGE.format("<p>GTA V Legacy: playable</p><p>Line B2</p><p>Line C</p>"
                                                "<p>Line D</p><p>Line E</p>"))
        out, _ = self.cycle()
        page = next(e for e in out["events"] if e["id"].startswith("page:will-it-run:"))
        self.assertIn("added: Line E", page["detail"])
        self.assertEqual(len(page["detail"]), 1, page["detail"])
        self.assertIn("1 lines added, 0 removed", page["title"])

        # ---- run 6: the work folder and the committed versions are lost: the Wayback copy is the earlier text
        shutil.rmtree(self.work)
        shutil.rmtree(self.repo / "research" / "pool" / "archive" / "pages")
        self.web.text("/page.html", PAGE.format("<p>GTA V Legacy: playable</p><p>Line F</p>"))
        out, _ = self.cycle()
        page = next(e for e in out["events"] if e["id"].startswith("page:will-it-run:"))
        self.assertIn("the Wayback Machine's copy of 1 Dec 2026", page["title"])
        self.assertIn("removed: GTA V Legacy: broken", page["detail"])
        self.assertIn("added: Line F", page["detail"])


if __name__ == "__main__":
    unittest.main()

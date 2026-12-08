# kit/pool: the source pool

Reads every source the research relies on, on a schedule, and writes what changed into [research/pool/](../../research/pool/README.md). Built on [OpenCrawl](https://github.com/ClockworkBlack/OpenCrawl) 1.0: OpenCrawl does the polite fetching (robots.txt, per-host spacing, back-off, a block list, conditional requests, a time budget), the scheduling (tiers, most-overdue first, resume after a time-out) and the storage (SQLite with versions); this package adds the plug-ins and the report.

The owner's guide (what it reads, labels, how to turn it on) is [research/pool/README.md](../../research/pool/README.md).

## How a run works

1. **Registry.** `registry.py` reads `research/pool/registry/*.yaml`, adds every project in `kit/watch/projects.json` the registry doesn't list (weekly), and harvests every URL in the research's text files (`cited.py`): a repository becomes a monthly project, a pull request or issue becomes a tracked item, a code file on a branch becomes a quoted file, and any other page goes to the monthly link check. Downloads, archived copies, API addresses and content pinned to a commit or tag are never re-read. Look-alike copies (`not`) are never pooled; citations at an old address (`moved_from`) or at the home of a project read through its official mirror (`mirror_of`) count for the project. Nothing on a site in settings.yaml `refused_hosts` is ever requested: its projects are listed to check by hand, as are the pages in pages.yaml `by_hand` (single pages a site's robots.txt asks crawlers to skip).
2. **Collect.** `collect.py` turns that into OpenCrawl sources, each pinned to an adapter, and runs the due ones (`opencrawl.scheduler.due` and `run_sources`) inside the time budget:

   | Source id | Adapter | Reads |
   |---|---|---|
   | `p:<project>` | `forge.py` (`github`, `forgejo`, `gitlab`) | the repository (moved, archived, gone), releases or tags, merged pull requests and updated issues since the last run, commits (daily projects), every tracked item, the newest commit of every quoted file |
   | `page:<id>` | `web.py` `pagewatch` | the page's main text |
   | `feed:<id>` | `web.py` `newsfeed` | the feed; only items with the keywords are kept, shopping posts are skipped |
   | `fw:<id>` | `vendor.py` `fota` | Samsung's `version.xml` for the model and region |
   | `steam:<id>` | `vendor.py` `steamnews` | Steam's `GetNewsForApp` for the game |
   | `links:<host>` | `web.py` `links` | each cited page on that site: opens, moved, gone, refused |
   | `wayback:<page id>` | `wayback.py` `wayback` | the Wayback Machine's newest captures of a watched page (CDX server), its oldest, and the text of its newest copy |

3. **Render.** `build.py` builds the state from the database and compares it with the **committed** `research/pool/data/*.json`, not with the database. A source read for the first time is a baseline; only what differs becomes an event. So a lost work folder (a new runner, an expired cache) never re-announces old news and never hides a change. `render.py` writes the digest, the project pages, pages, news, vendor, links and history. Generated files depend only on what the sources say, never on the time of the run, so a quiet run changes nothing but `data/state.json`. Every new text of a watched page is committed to `research/pool/archive/pages/<id>/` (one file per day it changed, `keep.page_versions` kept), so a lost work folder never loses the earlier text; with no committed version either, the Wayback Machine's newest copy stands in, labelled as such. `archive/README.md` tracks what the pool and the Wayback Machine hold of each page.

## Commands

```
pip install -r kit/pool/requirements.txt
cd kit/pool
python -m sourcepool check             # read and check the registry; count the sources (no network)
python -m sourcepool harvest --cls item  # every cited address, by kind (no network)
python -m sourcepool run               # read the due sources, then write research/pool/
python -m sourcepool run --only gamenative,feed:xda,page:* --force   # by id, name or kind
python -m sourcepool render            # rewrite research/pool/ from the work database (no network)
python -m sourcepool status            # what the last run did with each source
```

The work folder is `kit/pool/.work` (or `$POOL_WORK`): OpenCrawl's database, `progress.json`, the HTTP cache, the block list and page snapshots. It is never committed. `GITHUB_TOKEN` (or `POOL_GITHUB_TOKEN`) raises GitHub's limit from 60 requests an hour; it is sent only to api.github.com, and OpenCrawl drops it if a redirect leaves that host.

## The workflow

[`.github/workflows/source-pool.yml`](../../.github/workflows/source-pool.yml):

- **Tests** on every push or pull request that touches `kit/pool/` or the registry: the registry check and the tests below.
- **Live check** after the tests on a push or pull request: reads a sample (projects on GitHub and both Forgejo servers, every watched page and feed, the vendor channels, four sites' cited pages), commits nothing, prints every page it wrote into the job log and keeps them as the run's artifact. The GitLab adapter is tested offline only: the one GitLab project the research follows, Mesa, is on a site that refuses automated reading.
- **Pool**, daily at 09:41 UTC when the repository variable `POOL_ENABLED` is `true`, or by hand (Actions › Source pool › Run workflow): restores the work folder from the Actions cache, runs for at most 30 minutes, saves the work folder, and commits `research/pool/` to the branch it ran on when anything besides `data/state.json` changed (that file alone once a week). Its job summary lists the new events and the sources that did not finish.

## Tests

```
cd kit/pool/tests && python -m unittest -v
```

Offline. `test_pipeline.py` runs the real pipeline, OpenCrawl included, against a local fake web (`fakeweb.py`) that plays GitHub, Forgejo, GitLab, Samsung's firmware server, Steam, a news feed, a watched page and cited pages, six times: a baseline, every kind of change at once, a run with no change (no event, no file changes), a run after the work folder is deleted (still no event), a page change after the work folder is lost (compared with the committed version) and one after the committed versions are lost too (compared with a fake Wayback Machine's copy). `test_units.py` covers matching, citation classes, the registry's checks, the parsers and the change helpers, and loads the real registry. They pass on OpenCrawl 1.0 (the pinned commit) and on 1.1 (branch `ccr-2105ada8-diemwh`).

## Rules the code keeps

- **Labels.** A project's own release, tag, merge, commit or file is [doc]; issues and unmerged pull requests are [report]; Samsung's server and bulletins and the publisher's Steam announcements are [vendor]; press is [lead]. Nothing here is [F7].
- **No game material, no personal details.** Only metadata and page text are read; no release asset, firmware or game file is fetched (`cited.py` never classes a download as anything to fetch). Issue authors are not stored. The crawler's User-Agent names the tool, not the owner or this repository.
- **No regular expressions from the registry.** Keywords and rules are plain phrases matched as whole words (`textmatch.py`), so no edit can make matching slow.
- **Source text is escaped** before it goes into Markdown (no stray links, emphasis or HTML from a title), and only plain http(s) addresses are linked.
- **Polite.** OpenCrawl's spacing per host (settings.yaml `host_intervals`), robots.txt for everything but the documented APIs in `api_endpoints` (each with the reason it may be read), and a block list: a site that answers with bot protection is left alone for a week. A site that refuses automated reading goes into `refused_hosts` with what it answered and when, and is never asked again; the live checks of 3 December found five (Mesa's and Wine's GitLab, dolphin-emu.org, SamMobile, Reddit), plus a feed and pages whose robots.txt asks crawlers to skip them (Samsung Newsroom's feed, Rockstar's support articles: removed, and the pages moved to `by_hand`). OpenCrawl recognises challenges sent as 401, 403, 429 or 503; `web.bot_check` adds AWS WAF's, sent as 202 (challenge) or 405 (CAPTCHA), which NFL Street Reborn's site sent on the third check.
- **Quiet by default.** A rule without `kinds` never looks at news or Steam (both carry press and events); a rule says `news: true` or names `steam` to. Tags are read in full and only those shaped like the project's `known` release count (Wine's 2005 date tags never pass for new releases). Release notes are flattened to plain text before they are kept.

## Adding a kind of source

Write an adapter (an object with `NAME`, `detect`, `probe`, `crawl` and `shard_key`; see OpenCrawl's `docs/extending.md`), register it with `opencrawl.adapters.register`, make `collect.sources` emit sources pinned to it (`channel: api`, `endpoint: <name>:<id>`, the settings in `pool`), and teach `build.py` what a change of its records means. Give each record a `meta.record_id`, so OpenCrawl keeps records that share an address apart.

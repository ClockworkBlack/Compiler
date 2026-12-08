# Source pool

Everything the research relies on, read again on a schedule, with what changed written here. **Open [DIGEST.md](DIGEST.md) first:** what changed, newest first, and what needs a look at the top.

The pool never edits STATE.md or a report. It shows a change and why it may matter; a person (or a Claude session) checks it and then updates STATE.md, the report, and `known` in [registry/projects.yaml](registry/projects.yaml).

## Turn it on (once)

The daily run is off until you switch it on:

1. Merge the branch that built the pool (`ccr-5b0a1fd6-qe3sts`) into the default branch, `claude/fold7-research`. GitHub runs a scheduled workflow, and offers **Run workflow**, only once the workflow is on the default branch.
2. On GitHub, open the repository, then **Settings › Secrets and variables › Actions › Variables › New repository variable**.
3. Name: `POOL_ENABLED`. Value: `true`.

From then on it runs every day at 09:41 UTC and commits to the default branch when something changed (and once a week on Mondays, so you can see it is alive). To run it now: **Actions › Source pool › Run workflow**.

Optional: GitHub answers 1,000 requests an hour for the workflow's own token, so the first run may need two days to read everything. A secret `POOL_GITHUB_TOKEN` (a fine-grained token, public repositories, read-only) raises that to 5,000.

## What it reads

| What | How often | Where it lands |
|---|---|---|
| The 14 projects in [registry/projects.yaml](registry/projects.yaml) (Banana Native, GameNative and its Wine daily; FEX, DXVK, vkd3d-proton, Wine, drivers, Dolphin and others weekly) | daily or weekly | [projects/](projects/README.md) |
| The projects in `kit/watch/projects.json` that the registry doesn't list | weekly | projects/ |
| Every other repository the research cites (about 140) | monthly | projects/ |
| Every pull request, merge request and issue the research cites (about 230): open, merged or closed | open ones every run, the rest weekly | each project's page |
| Every code file the research quotes from a branch (about 200): the newest commit that touched it | every 3 to 6 days | each project's page |
| The pages in [registry/pages.yaml](registry/pages.yaml) (GameNative's "Will it run", PCGamingWiki, the FEX wiki, Mesa's release notes, Samsung's security bulletins, NFL Street Reborn's blog and others) | daily to monthly | [pages/](pages/README.md) |
| The news feeds in [registry/feeds.yaml](registry/feeds.yaml), only items with our words | daily or weekly | [news/](news/README.md) |
| Samsung's firmware listing for SM-F966U1, and Steam's news for GTA V Legacy and Enhanced | daily | [vendor/](vendor/README.md) |
| Every other page the research cites (about 930): does it still open | monthly | [links/](links/README.md) |
| What the Internet Archive's Wayback Machine holds of each watched page: its newest captures, its oldest, and its newest copy | weekly | [archive/](archive/README.md) |

It reads what the sources publish about themselves: release lists, pull request states, page text, feed headlines. It never downloads a release, an APK, firmware or a game file.

**Not read, because the site refuses automated reading** (checked live on 3 December 2026):

- Mesa's GitLab: its project page lists what to check by hand; new Mesa releases come from its release notes page instead.
- Wine's GitLab: Wine is read through its official GitHub mirror.
- dolphin-emu.org: Dolphin's releases are its GitHub tags.
- SamMobile (a bot check) and Samsung Newsroom's feed (its robots.txt): Samsung's firmware listing and security bulletins cover the phone.
- Rockstar's support articles (its robots.txt): [pages/](pages/README.md) lists the three the research relies on under "Check by hand".
- Reddit (its robots.txt turns away every crawler it has not approved): the threads the research cites are never checked ([links/](links/README.md) counts them).

NFL Street Reborn's site sometimes answers with a bot check (it did on the third check, not on the second): the pool then leaves it alone for a week and tries again.

The pool never tries to get past a refusal: the whole sites are in registry/settings.yaml `refused_hosts`, single pages in `by_hand` in registry/pages.yaml.

## Page history

Until 8 December 2026 a page's earlier text lived only in the work folder (the Actions cache), so when that was lost a change could only say "the earlier text was not kept". Now every new text of a watched page is committed to [archive/](archive/README.md), and a change is compared with, in order: the work folder's copy, the newest committed version, or the Wayback Machine's newest copy (the digest then says "against the Wayback Machine's copy of" a date). The Wayback Machine is asked only about pages in `pages`, never about `by_hand` pages or refused sites: reading them through an archive would get around their refusal. Its capture lists come from its documented CDX server; a copy's text is read like any page, robots.txt included.

## Sources added for the audit's expert gaps (8 December 2026)

The audit of 3 December found four things no source covered. Each is now watched, from official sources only:

- **AOSP's thermal and frame-timing code:** the ThermalManagerService, HintManagerService, GameManagerService and SurfaceFlinger FrameTracker source files on android.googlesource.com, Android's frame pacing and ADPF pages, and Perfetto's GPU and FrameTimeline pages; Perfetto's releases (projects.yaml `perfetto`).
- **Qualcomm's driver notes:** Qualcomm's Adreno developer guide (best practices, overview, spec sheets) on docs.qualcomm.com, and its Adreno kernel driver (KGSL) project at CodeLinaro.
- **The measurement literature:** four arXiv searches (thermal throttling on phones, mobile GPU clock scaling, benchmarking method on phones, frame time in mobile games), newest first, as [report].
- **Samsung's kernel source:** opensource.samsung.com asks crawlers not to read it, so it is listed under "Check by hand" in [pages/](pages/README.md), to open when a new firmware build appears.

Every page but three was opened by the pool's own link check on 4–5 December (HTTP 200, robots.txt allowing it); the three on the same site and address form (the main-branch HintManagerService and GameManagerService views, the arXiv API) are confirmed by the first run.

## How far to trust each line

Every line carries a label, as in the rest of the research:

- **[doc]**: a project's own release, tag, merge or file. What the project did, not what it means for the Fold 7.
- **[vendor]**: a company's own channel (Samsung's firmware server and security bulletins, Rockstar's announcements on Steam, the Android blog).
- **[report]**: an issue, an open pull request, a user's page. A claim, not checked.
- **[lead]**: press. The pool read the headline, not the article: open it and check it before citing anything.

None of it is a measurement on the phone. A figure only becomes [F7] when the phone's own logs show it.

## What "Needs a look" means

A change lands there when it can move a decision:

- a new release of a project in the registry or kit/watch, or one newer than the release the research is built on (`known`);
- a pull request or issue the research cites changed state (opened, merged, closed, gone);
- a repository moved, was archived or is gone;
- new firmware for the phone's model;
- anything that matches a rule in [registry/rules.yaml](registry/rules.yaml): the phone, its chip and driver, heat, Samsung's clamps, memory, activation, GTA V Enhanced, frame caps, frame generation, Banana Native's new signing key, Ocarina's picture problems, a GTA V update on Steam. Each rule names the STATE item or report it could overturn. Steam's news also carries press columns and weekly GTA Online events, so only the rule that names Steam looks at it; [vendor/](vendor/README.md) lists every item.

The other sections list the rest: merges, quoted code that changed, pages that changed, vendor news, issues that match our words, news, broken links.

## Folders

| Folder | What is in it |
|---|---|
| [DIGEST.md](DIGEST.md) | What changed, by day, for the last 45 days |
| [projects/](projects/README.md) | One page per project: releases, the pull requests and issues the research follows, merges, matching issues, quoted code |
| [pages/](pages/README.md) | The watched pages and when each last changed |
| [news/](news/README.md) | Matching news, one file a month |
| [vendor/](vendor/README.md) | Firmware listings and Steam news |
| [links/](links/README.md) | Cited pages that no longer open or moved, citations of look-alike copies, old addresses, quoted code that left its branch |
| [archive/](archive/README.md) | Every watched page's text, one file per day it changed (`pages/<id>/YYYY-MM-DD.txt`), the Wayback Machine's newest copy beside it, and the tracker of what the pool and the Wayback Machine each hold |
| history/ | Days older than the digest keeps (appears after the first 45 days) |
| [data/](data) | The same facts as JSON, for scripts and Claude sessions; `data/state.json` says when it last ran and what each source answered |
| [registry/](registry) | What to read and why. **The only files here to edit by hand**; everything else is written by the pipeline |

## Change what it reads

Edit a file in [registry/](registry) (on the phone: open the file on GitHub, then the pencil). The next run uses it, and every push that touches the registry runs its tests first.

- **A new release was taken into a report:** bump `known` (release and date) of that project in `projects.yaml`, so newer releases are flagged against it.
- **A project to follow closely:** add it to `projects.yaml` with a `why`. Projects the research only cites are already followed monthly.
- **A pull request or issue to follow:** cite it in a report, or add its number to the project's `track`.
- **A page, a feed, a word:** `pages.yaml`, `feeds.yaml`, `rules.yaml`. Each file explains its fields at the top.
- **A copy that is not the project:** add it to the project's `not`, so it is never pooled and its citations are listed in links/.
- **A site that refuses automated reading** (the digest lists it under "Sources that could not be read" as blocked or robots): if it refuses everything, add it to `refused_hosts` in `settings.yaml` with what it answered and when, and remove its feeds. Move its pages to `by_hand` at the end of `pages.yaml`, which is also where a single page goes when the site's robots.txt asks crawlers to skip it. If the project has an official mirror, point the entry at the mirror and set `mirror_of`.

How it works, and how to run it on a computer: [kit/pool/README.md](../../kit/pool/README.md).

"""python -m sourcepool <command>

  check     read and check the registry, count what would be read (no network)
  harvest   list every address the research cites, by kind (no network)
  run       read the sources that are due, then write research/pool/ (render)
  render    write research/pool/ from what the work database already holds (no network)
  status    what the last run did with each source

The work folder (OpenCrawl's database, progress, HTTP cache, page snapshots) is kit/pool/.work, or $POOL_WORK.
Set GITHUB_TOKEN (or POOL_GITHUB_TOKEN) so GitHub allows more than 60 API requests an hour.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter

from . import __version__, cited, registry
from .paths import Paths


def _paths(args) -> Paths:
    return Paths.default(args.repo, args.work)


def cmd_check(args) -> int:
    paths = _paths(args)
    try:
        reg = registry.load(paths)
    except registry.RegistryError as exc:
        print(exc, file=sys.stderr)
        return 2
    from .collect import sources

    srcs = sources(reg)
    kinds = Counter(s["id"].split(":", 1)[0] for s in srcs)
    tiers = Counter((p.origin, p.tier) for p in reg.projects)
    items = sum(len(p.cited_items) + len(p.track) for p in reg.projects)
    files = sum(len(p.cited_files) for p in reg.projects)
    print(f"registry ok: {len(reg.projects)} projects " +
          ", ".join(f"{o} tier {t}: {n}" for (o, t), n in sorted(tiers.items())))
    print(f"  {items} pull requests and issues followed, {files} quoted code files")
    print(f"  {len(reg.pages)} pages, {len(reg.feeds)} feeds, {len(reg.firmware)} firmware, {len(reg.steam)} Steam, "
          f"{len(reg.rules)} rules")
    print(f"  {len(srcs)} OpenCrawl sources: " + ", ".join(f"{k} {n}" for k, n in sorted(kinds.items())))
    refused = [p.id for p in reg.projects if p.refused]
    if refused or reg.by_hand:
        n, m = len(refused), len(reg.by_hand)
        print(f"  to check by hand (their sites refuse automated reading): {n} project{'s' * (n != 1)} "
              f"({', '.join(refused) or 'none'}), {m} page{'s' * (m != 1)}")
    for w in reg.warnings:
        print("warning:", w)
    return 0


def cmd_harvest(args) -> int:
    paths = _paths(args)
    found = cited.harvest(paths.repo)
    if args.json:
        print(json.dumps({url: {"class": c.cls, "repo": c.repo_key, "item": c.item, "ref": c.ref, "path": c.path,
                                "files": c.files} for url, c in found.items()}, indent=1))
        return 0
    print(json.dumps(cited.summary(found), indent=1))
    if args.cls:
        for url, c in found.items():
            if c.cls == args.cls:
                print(f"{url}  ({', '.join(c.files[:3])})")
    return 0


def cmd_run(args) -> int:
    paths = _paths(args)
    reg = registry.load(paths)
    if os.environ.get("POOL_GITHUB_TOKEN") and not os.environ.get("GITHUB_TOKEN"):
        os.environ["GITHUB_TOKEN"] = os.environ["POOL_GITHUB_TOKEN"]
    from .collect import run
    from .render import render

    only = [x.strip() for x in (args.only or "").split(",") if x.strip()]
    summary = run(paths, reg, minutes=args.minutes, workers=args.workers, only=only or None, force=args.force)
    events = [] if args.no_render else render(paths, reg)["events"]
    if args.summary:
        _write_summary(args.summary, summary, events)
    return 0


def _write_summary(path: str, summary: dict, events: list[dict]) -> None:
    """A short Markdown report of one run, for the Actions job summary."""
    from collections import Counter

    outcome = Counter(str(msg).split(":")[0].split(" (")[0] for msg in summary.values())
    lines = ["## Source pool run", "", f"{len(summary)} sources read: " +
             (", ".join(f"{n} {k}" for k, n in outcome.most_common()) or "none were due"), ""]
    if events:
        lines += [f"### {len(events)} new events", ""] + [f"- ({e['section']}) {e['title']}" for e in events[:200]]
    else:
        lines.append("Nothing new.")
    problems = [(sid, msg) for sid, msg in sorted(summary.items()) if not str(msg).startswith(("api", "feed"))]
    if problems:
        lines += ["", "### Sources that did not finish", ""] + [f"- {sid}: {str(msg)[:200]}" for sid, msg in problems[:80]]
    with open(path, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def cmd_render(args) -> int:
    paths = _paths(args)
    from .render import render

    out = render(paths, registry.load(paths))
    for e in out["events"]:
        print(f"[{e['section']}] {e['title']}")
    return 0


def cmd_status(args) -> int:
    from .build import load_progress

    progress = load_progress(_paths(args))
    if not progress:
        print("no run yet")
        return 0
    for sid, p in sorted(progress.items()):
        print(f"{sid:48} {str(p.get('last_ok') or '-')[:16]:16}  {str(p.get('status'))[:120]}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="sourcepool", description=__doc__.split("\n\n")[0])
    ap.add_argument("--version", action="version", version=__version__)
    ap.add_argument("--repo", help="the repository root (default: found from this package)")
    ap.add_argument("--work", help="the work folder (default: $POOL_WORK or kit/pool/.work)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="check the registry (no network)").set_defaults(fn=cmd_check)
    h = sub.add_parser("harvest", help="list every cited address by kind (no network)")
    h.add_argument("--json", action="store_true")
    h.add_argument("--cls", help="also list the addresses of one kind (item, file, fixed, repo, download, api, page)")
    h.set_defaults(fn=cmd_harvest)
    r = sub.add_parser("run", help="read the due sources, then write research/pool/")
    r.add_argument("--minutes", type=float, default=25, help="time budget (default 25)")
    r.add_argument("--workers", type=int, default=6)
    r.add_argument("--only", help="comma-separated source ids, names or kinds (p:gamenative, gamenative, feed:xda, "
                                  "page:* for every watched page)")
    r.add_argument("--force", action="store_true", help="read every source now, due or not")
    r.add_argument("--no-render", action="store_true")
    r.add_argument("--summary", help="append a Markdown report of the run to this file (e.g. $GITHUB_STEP_SUMMARY)")
    r.set_defaults(fn=cmd_run)
    sub.add_parser("render", help="write research/pool/ from the work database (no network)").set_defaults(fn=cmd_render)
    sub.add_parser("status", help="what the last run did with each source").set_defaults(fn=cmd_status)
    args = ap.parse_args(argv)
    return args.fn(args)

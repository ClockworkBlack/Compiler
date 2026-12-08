"""The registry: research/pool/registry/*.yaml, merged with kit/watch/projects.json and with every repository,
pull request, issue and code file the research cites (cited.py)."""
from __future__ import annotations

import datetime as dt
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

import yaml

from . import cited as cited_mod
from .paths import Paths
from .textmatch import WordSet, phrases

LABELS = ("doc", "vendor", "report", "lead")
TIERS = ("a", "b", "c")
# kinds of change a rule can be limited to (rules.yaml `kinds`)
CHANGE_KINDS = ("release", "tag", "pull", "issue", "commit", "file", "page", "firmware", "steam", "news")
FORGES = ("github", "forgejo", "gitlab")
TRACK_RX = re.compile(r"^(?:(pull|pr|mr|issue):)?(\d{1,9})$", re.I)
SAFE_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$")
REPO_RX = re.compile(r"^[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)+$")
HOST_RX = re.compile(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)+$")
_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

DEFAULT_SETTINGS = {
    "user_agent": "SourcePool/1.0 (OpenCrawl; checks cited sources for changes)",
    "cadence_days": {"a": 1, "b": 7, "c": 30},
    "min_interval_seconds": 3,
    "host_intervals": {},
    "api_endpoints": [],
    "limits": {"releases": 10, "tracked_per_run": 150, "files_per_run": 60, "links_per_host": 120,
               "excerpt_chars": 600},
    "keep": {"digest_days": 45, "recent_days": 30, "news_months": 6, "page_versions": 30},
    # the Internet Archive's Wayback Machine: what it holds of each watched page (wayback.py)
    "wayback": {"enabled": True, "tier": "b", "captures": 10, "keep_copies": 3},
    "link_check": True,
    "recheck_days": {"files": 3, "links": 25},   # quoted files (tier a; b and c wait twice as long), cited pages
    "allow_private_networks": False,
    "refused_hosts": {},          # host -> why: sites that said no to automated reading; never sent a request
    "api_overrides": {},          # tests only: {"github": "http://127.0.0.1:port/gh", ...}
}


class RegistryError(ValueError):
    pass


def slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9._-]+", "-", text.lower()).strip("-._")
    return (s or "x")[:64]


def _date(v) -> str | None:
    if v in (None, ""):
        return None
    if isinstance(v, (dt.date, dt.datetime)):
        return v.isoformat()[:10]
    s = str(v)
    try:
        return dt.date.fromisoformat(s[:10]).isoformat()
    except ValueError:
        raise RegistryError(f"not a date (YYYY-MM-DD): {s!r}") from None


@dataclass
class Project:
    id: str
    name: str
    forge: str
    repo: str
    server: str = ""
    tier: str = "c"
    label: str = "doc"
    branch: str = ""
    tags: bool = False
    known: dict = field(default_factory=dict)
    learned: list = field(default_factory=list)
    not_: list = field(default_factory=list)
    moved_from: list = field(default_factory=list)
    mirror_of: str = ""               # host/owner/repo of the project's home when this entry is its official mirror
    track: set = field(default_factory=set)            # {(kind or None, number)}; None: whichever it is
    keywords: list = field(default_factory=list)
    why: str = ""
    origin: str = "registry"          # registry | kit | cited
    role: str = ""
    kit_note: str = ""
    cited_items: dict = field(default_factory=dict)   # (kind, number) -> [files]
    cited_files: dict = field(default_factory=dict)   # (ref, path) -> [files]
    cited_urls: int = 0
    refused: str = ""                 # why its site is never read (settings.yaml refused_hosts), or ""

    @property
    def host(self) -> str:
        return "github.com" if self.forge == "github" else self.server

    @property
    def key(self) -> str:
        return f"{self.host}/{self.repo}".lower()

    @property
    def web_url(self) -> str:
        return f"https://{self.host}/{self.repo}"

    @property
    def kw(self) -> WordSet:
        return WordSet(phrases(self.keywords), [])


@dataclass
class Page:
    id: str
    url: str
    label: str = "doc"
    tier: str = "b"
    about: str = ""
    why: str = ""


@dataclass
class Feed:
    id: str
    url: str
    site: str = ""
    label: str = "lead"
    tier: str = "a"
    keywords: list = field(default_factory=list)
    all: bool = False
    exclude: list = field(default_factory=list)


@dataclass
class Firmware:
    id: str
    model: str
    regions: list
    tier: str = "a"
    why: str = ""


@dataclass
class Steam:
    id: str
    appid: int
    name: str
    tier: str = "a"
    why: str = ""


@dataclass
class Rule:
    id: str
    words: WordSet
    why: str
    projects: list = field(default_factory=list)   # only changes of these projects ([] = any)
    kinds: list = field(default_factory=list)      # only these kinds of change ([] = any but news and steam)
    news: bool = False                             # also news items (press is noisy: only where it matters)

    def applies(self, kind: str, project: str = "") -> bool:
        if self.projects and project not in self.projects:
            return False
        if kind == "news":
            return self.news
        if kind == "steam":     # Steam lists press columns and weekly events too: only a rule that names it
            return "steam" in self.kinds
        return not self.kinds or kind in self.kinds


@dataclass
class Registry:
    settings: dict
    projects: list[Project]
    pages: list[Page]
    feeds: list[Feed]
    firmware: list[Firmware]
    steam: list[Steam]
    rules: list[Rule]
    news_keywords: dict            # group name -> WordSet
    cited: dict                    # url -> cited.Cited
    warnings: list[str] = field(default_factory=list)
    by_hand: list[Page] = field(default_factory=list)   # pages whose sites ask crawlers not to read them

    def project(self, pid: str) -> Project | None:
        return next((p for p in self.projects if p.id == pid), None)

    def refused(self, host_or_url: str) -> str:
        """Why this site is never read (settings.yaml refused_hosts), or "" when it may be."""
        return refused_note(self.settings, host_or_url)

    @property
    def look_alikes(self) -> dict[str, str]:
        """lower-case 'host/owner/repo' of every look-alike copy -> the id of the project it is not."""
        return {n.lower().strip("/"): p.id for p in self.projects for n in p.not_}

    @property
    def old_addresses(self) -> dict[str, str]:
        """lower-case 'host/owner/repo' of every old address -> the id of the project that lives on elsewhere now."""
        return {n.lower().strip("/"): p.id for p in self.projects for n in p.moved_from}


def refused_note(settings: dict, host_or_url: str) -> str:
    host = (urlsplit(host_or_url).hostname if "://" in host_or_url else host_or_url) or ""
    host = host.lower().strip(".")
    refused = settings.get("refused_hosts") or {}
    return str(refused.get(host) or refused.get(host.removeprefix("www.")) or "")


def _yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    data = yaml.load(path.read_text(encoding="utf-8"), Loader=_LOADER)
    if data is not None and not isinstance(data, dict):
        raise RegistryError(f"{path.name}: expected a mapping at the top")
    return data or {}


def _merge(base: dict, over: dict) -> dict:
    out = dict(base)
    for k, v in (over or {}).items():
        out[k] = _merge(base[k], v) if isinstance(v, dict) and isinstance(base.get(k), dict) else v
    return out


def _check(cond: bool, errors: list, msg: str):
    if not cond:
        errors.append(msg)


def _https(url: str) -> bool:
    p = urlsplit(url or "")
    return p.scheme in ("https", "http") and bool(p.hostname) and "." in (p.hostname or "")


def load(paths: Paths, cited: dict | None = None, strict: bool = True) -> Registry:
    """Read and check the registry. `cited` is the harvest (cited.harvest); it is read from the repository when None."""
    errors: list[str] = []
    warnings: list[str] = []
    reg_dir = paths.registry
    settings = _merge(DEFAULT_SETTINGS, _yaml(reg_dir / "settings.yaml"))
    if cited is None:
        cited = cited_mod.harvest(paths.repo)

    # ------------------------------------------------------------------ projects from the registry
    projects: list[Project] = []
    seen_ids: set[str] = set()
    for i, raw in enumerate(_yaml(reg_dir / "projects.yaml").get("projects") or []):
        where = f"projects.yaml entry {i + 1} ({raw.get('id', '?') if isinstance(raw, dict) else '?'})"
        if not isinstance(raw, dict):
            errors.append(f"{where}: not a mapping")
            continue
        pid = str(raw.get("id", ""))
        forge = str(raw.get("forge", ""))
        repo = str(raw.get("repo", ""))
        server = str(raw.get("server", "") or ("github.com" if forge == "github" else "")).lower()
        _check(bool(SAFE_ID.match(pid)), errors, f"{where}: id must be lower-case letters, digits, '.', '_' or '-'")
        _check(pid not in seen_ids, errors, f"{where}: id {pid!r} is used twice")
        _check(forge in FORGES, errors, f"{where}: forge must be one of {', '.join(FORGES)}")
        _check(bool(REPO_RX.match(repo)), errors, f"{where}: repo must be owner/name")
        _check(forge == "github" or bool(HOST_RX.match(server)), errors, f"{where}: {forge} needs a server (its host)")
        tier = str(raw.get("tier", "b"))
        _check(tier in TIERS, errors, f"{where}: tier must be a, b or c")
        label = str(raw.get("label", "doc"))
        _check(label in LABELS, errors, f"{where}: label must be one of {', '.join(LABELS)}")
        known = dict(raw.get("known") or {})
        try:
            if "date" in known:
                known["date"] = _date(known["date"])
        except RegistryError as exc:
            errors.append(f"{where}: known.date: {exc}")
        if "release" in known:
            known["release"] = str(known["release"])
        track = set()
        for n in raw.get("track") or []:
            m = TRACK_RX.match(str(n).strip())
            if m and not isinstance(n, bool):
                kind = {"pull": "pull", "mr": "pull", "pr": "pull", "issue": "issue"}.get((m.group(1) or "").lower())
                track.add((kind, int(m.group(2))))
            else:
                errors.append(f"{where}: track entries are numbers (or issue:N, pull:N, mr:N), got {n!r}")
        not_ = [str(n).strip("/") for n in raw.get("not") or []]
        moved = [str(n).strip("/") for n in raw.get("moved_from") or []]
        mirror_of = str(raw.get("mirror_of") or "").strip("/")
        for n in not_ + moved + ([mirror_of] if mirror_of else []):
            _check(n.count("/") >= 2, errors,
                   f"{where}: 'not', 'moved_from' and 'mirror_of' entries are host/owner/repo, got {n!r}")
        seen_ids.add(pid)
        projects.append(Project(
            id=pid, name=str(raw.get("name") or repo), forge=forge, repo=repo, server=server, tier=tier, label=label,
            branch=str(raw.get("branch", "") or ""), tags=bool(raw.get("tags", False)), known=known,
            learned=[str(x) for x in raw.get("learned") or []], not_=not_, moved_from=moved, mirror_of=mirror_of,
            track=track,
            keywords=[str(k) for k in raw.get("keywords") or []], why=" ".join(str(raw.get("why", "")).split()),
            origin="registry"))

    by_key = {p.key: p for p in projects}
    by_id = {p.id: p for p in projects}

    # ------------------------------------------------------------------ kit/watch/projects.json (tier b)
    if paths.kit_watch.exists():
        try:
            kit = json.loads(paths.kit_watch.read_text(encoding="utf-8")).get("projects") or []
        except ValueError as exc:
            kit = []
            warnings.append(f"kit/watch/projects.json could not be read: {exc}")
        for k in kit:
            host = "github.com" if k.get("host", "github") == "github" else str(k.get("server", "")).lower()
            forge = "github" if k.get("host", "github") == "github" else "forgejo"
            key = f"{host}/{k.get('repo', '')}".lower()
            note = str(k.get("on_release") or k.get("note") or "")
            mine = by_id.get(str(k.get("id"))) or by_key.get(key)
            if mine:
                if mine.key != key:
                    warnings.append(f"kit/watch/projects.json has {k.get('id')} at {key}; the registry says {mine.key}")
                mine.kit_note = mine.kit_note or note
                mine.role = mine.role or str(k.get("role", ""))
                continue
            pid = str(k.get("id")) if SAFE_ID.match(str(k.get("id", ""))) and k.get("id") not in by_id else slug(key)
            p = Project(id=pid, name=str(k.get("id")), forge=forge, repo=str(k.get("repo")), server=host, tier="b",
                        origin="kit", role=str(k.get("role", "")), kit_note=note, why=note)
            projects.append(p)
            by_key[p.key], by_id[p.id] = p, p

    # ------------------------------------------------------------------ every repository the research cites (tier c)
    look = {n.lower(): p.id for p in projects for n in p.not_}
    old = {n.lower(): p for p in projects for n in p.moved_from}
    home = {p.mirror_of.lower(): p for p in projects if p.mirror_of}
    for key, items in sorted(cited_mod.by_repo(cited).items()):
        if key in look:
            continue
        p = old.get(key) or home.get(key) or by_key.get(key)
        if p is None:
            first = items[0]
            if first.forge not in FORGES:
                continue
            base = slug(first.repo.replace("/", "-"))
            pid = base if base not in by_id else slug(f"{first.server.split('.')[0]}-{base}")
            n = 2
            while pid in by_id:
                pid, n = f"{base}-{n}", n + 1
            p = Project(id=pid, name=first.repo, forge=first.forge, repo=first.repo, server=first.server, tier="c",
                        origin="cited")
            projects.append(p)
            by_key[key], by_id[pid] = p, p
        for c in items:
            p.cited_urls += 1
            if key in home:
                # cited at the project's home, read through its mirror: the same code at the same paths, but merge
                # requests and issues stay at home (the mirror numbers its own), so only quoted files carry over
                if c.cls == "file" and c.path:
                    k2 = (c.ref, c.path)
                    p.cited_files[k2] = sorted(set(p.cited_files.get(k2, [])) | set(c.files))
                continue
            if c.cls == "item" and c.item:
                p.cited_items.setdefault(c.item, [])
                p.cited_items[c.item] = sorted(set(p.cited_items[c.item]) | set(c.files))
            elif c.cls == "file" and c.path:
                k2 = (c.ref, c.path)
                p.cited_files[k2] = sorted(set(p.cited_files.get(k2, [])) | set(c.files))

    # ------------------------------------------------------------------ sites that refuse automated reading
    refused = settings.get("refused_hosts") or {}
    if not isinstance(refused, dict):
        errors.append("settings.yaml refused_hosts: a mapping of host: why")
        refused = settings["refused_hosts"] = {}
    for host, why in refused.items():
        _check(bool(HOST_RX.match(str(host))), errors, f"settings.yaml refused_hosts: {host!r} is not a host name")
        _check(bool(str(why or "").strip()), errors,
               f"settings.yaml refused_hosts: {host} needs a why (what it answered, and when)")
    for p in projects:
        p.refused = refused_note(settings, p.host)

    # ------------------------------------------------------------------ pages, feeds, vendor channels, rules
    pages = []
    for i, raw in enumerate(_yaml(reg_dir / "pages.yaml").get("pages") or []):
        where = f"pages.yaml entry {i + 1} ({raw.get('id', '?')})"
        pg = Page(id=str(raw.get("id", "")), url=str(raw.get("url", "")), label=str(raw.get("label", "doc")),
                  tier=str(raw.get("tier", "b")), about=" ".join(str(raw.get("about", "")).split()),
                  why=" ".join(str(raw.get("why", "")).split()))
        _check(bool(SAFE_ID.match(pg.id)), errors, f"{where}: bad id")
        _check(_https(pg.url), errors, f"{where}: url must be a web address")
        _check(pg.label in LABELS, errors, f"{where}: label must be one of {', '.join(LABELS)}")
        _check(pg.tier in TIERS, errors, f"{where}: tier must be a, b or c")
        _check(not refused_note(settings, pg.url), errors,
               f"{where}: {urlsplit(pg.url).hostname} refuses automated reading (settings.yaml refused_hosts); "
               f"move it to by_hand")
        pages.append(pg)
    by_hand = []
    for i, raw in enumerate(_yaml(reg_dir / "pages.yaml").get("by_hand") or []):
        where = f"pages.yaml by_hand entry {i + 1} ({raw.get('id', '?')})"
        pg = Page(id=str(raw.get("id", "")), url=str(raw.get("url", "")), label=str(raw.get("label", "doc")),
                  tier="c", about=" ".join(str(raw.get("about", "")).split()),
                  why=" ".join(str(raw.get("why", "")).split()))
        _check(bool(SAFE_ID.match(pg.id)), errors, f"{where}: bad id")
        _check(_https(pg.url), errors, f"{where}: url must be a web address")
        _check(pg.label in LABELS, errors, f"{where}: label must be one of {', '.join(LABELS)}")
        by_hand.append(pg)
    feeds_raw = _yaml(reg_dir / "feeds.yaml")
    feeds = []
    for i, raw in enumerate(feeds_raw.get("feeds") or []):
        where = f"feeds.yaml entry {i + 1} ({raw.get('id', '?')})"
        f = Feed(id=str(raw.get("id", "")), url=str(raw.get("url", "")), site=str(raw.get("site", "")),
                 label=str(raw.get("label", "lead")), tier=str(raw.get("tier", "a")),
                 keywords=[str(k) for k in raw.get("keywords") or []], all=bool(raw.get("all", False)),
                 exclude=[str(k) for k in (raw.get("exclude") or [])] + [str(k) for k in feeds_raw.get("exclude") or []])
        _check(bool(SAFE_ID.match(f.id)), errors, f"{where}: bad id")
        _check(_https(f.url), errors, f"{where}: url must be a web address")
        _check(f.label in LABELS, errors, f"{where}: label must be one of {', '.join(LABELS)}")
        _check(f.tier in TIERS, errors, f"{where}: tier must be a, b or c")
        _check(not refused_note(settings, f.url), errors,
               f"{where}: {urlsplit(f.url).hostname} refuses automated reading (settings.yaml refused_hosts); remove it")
        feeds.append(f)
    news_keywords = {str(name): WordSet.of(spec) for name, spec in (feeds_raw.get("keywords") or {}).items()}
    vendor = _yaml(reg_dir / "vendor.yaml")
    firmware = []
    for raw in vendor.get("firmware") or []:
        fw = Firmware(id=str(raw.get("id", "")), model=str(raw.get("model", "")),
                      regions=[str(r).upper() for r in raw.get("regions") or []], tier=str(raw.get("tier", "a")),
                      why=" ".join(str(raw.get("why", "")).split()))
        _check(bool(SAFE_ID.match(fw.id)), errors, f"vendor.yaml firmware {fw.id!r}: bad id")
        _check(bool(re.match(r"^[A-Z0-9-]{4,20}$", fw.model)), errors, f"vendor.yaml firmware {fw.id}: bad model")
        _check(bool(fw.regions) and all(re.match(r"^[A-Z0-9]{3}$", r) for r in fw.regions), errors,
               f"vendor.yaml firmware {fw.id}: regions are three-letter codes such as XAA")
        firmware.append(fw)
    steam = []
    for raw in vendor.get("steam") or []:
        s = Steam(id=str(raw.get("id", "")), appid=int(raw.get("appid", 0) or 0), name=str(raw.get("name", "")),
                  tier=str(raw.get("tier", "a")), why=" ".join(str(raw.get("why", "")).split()))
        _check(bool(SAFE_ID.match(s.id)) and s.appid > 0, errors, f"vendor.yaml steam {s.id!r}: needs an id and appid")
        steam.append(s)
    rules = []
    for raw in _yaml(reg_dir / "rules.yaml").get("rules") or []:
        r = Rule(id=str(raw.get("id", "")), words=WordSet(phrases(raw.get("words")), phrases(raw.get("with"))),
                 why=" ".join(str(raw.get("why", "")).split()), projects=[str(x) for x in raw.get("projects") or []],
                 kinds=[str(x) for x in raw.get("kinds") or []], news=bool(raw.get("news", False)))
        _check(bool(SAFE_ID.match(r.id)) and bool(r.words.words), errors, f"rules.yaml {r.id!r}: needs an id and words")
        bad = sorted(set(r.kinds) - set(CHANGE_KINDS))
        _check(not bad, errors, f"rules.yaml {r.id}: unknown kinds {', '.join(bad)} (use {', '.join(CHANGE_KINDS)})")
        rules.append(r)

    ids = [f"page:{p.id}" for p in pages + by_hand] + [f"feed:{f.id}" for f in feeds] + [f"fw:{f.id}" for f in firmware] + \
          [f"steam:{s.id}" for s in steam]
    wb = settings.get("wayback") or {}
    _check(str(wb.get("tier", "b")) in TIERS, errors, "settings.yaml wayback: tier must be a, b or c")
    _check(isinstance(wb.get("captures", 10), int) and 1 <= wb.get("captures", 10) <= 50, errors,
           "settings.yaml wayback: captures must be a whole number from 1 to 50")
    dup = sorted({x for x in ids if ids.count(x) > 1})
    _check(not dup, errors, f"ids used twice: {', '.join(dup)}")
    for r in rules:
        for pid in r.projects:
            _check(pid in by_id, errors, f"rules.yaml {r.id}: no project {pid!r}")
    if errors and strict:
        raise RegistryError("the registry has problems:\n- " + "\n- ".join(errors))
    reg = Registry(settings, projects, pages, feeds, firmware, steam, rules, news_keywords, cited, warnings, by_hand)
    reg.errors = errors  # type: ignore[attr-defined]
    return reg

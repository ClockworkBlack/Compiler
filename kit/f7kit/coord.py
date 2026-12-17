"""The sessions' shared board (coord/): what each Claude session working on this project knows, tests and
still has to learn, in JSON, so one session reads another's state without a long message.

Each session writes only its own file, coord/<session>.json, on its own branch. The other sessions' files are
read from their branches (git), as named in coord/sessions.json, and the newer copy wins. See coord/README.md.
"""

import json
import os
import re
import subprocess
from typing import Dict, List, Optional, Tuple

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COORD = os.path.join(ROOT, "coord")

TOPICS = ("speckle", "gpu", "memory", "pace", "other")
KINDS = ("hypothesis", "fix", "learn", "run", "build", "rule")
STATUSES = ("open", "lead", "ready", "testing", "confirmed", "out", "done", "failed")
OWNERS = ("driver", "runner", "fps", "owner", "any")
# A status order for display: live work first, settled last.
STATUS_ORDER = {s: i for i, s in enumerate(("testing", "ready", "open", "lead", "confirmed", "done", "failed", "out"))}
ID_RE = re.compile(r"^[a-z0-9]+(\.[a-z0-9-]+)+$")
CHAIN_ID_RE = re.compile(r"^[A-Z]{1,4}[DLOCSBM]\d+(\.\d+)?$")
UTC_RE = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\dZ$")


def _git_show(ref: str, path: str) -> Optional[str]:
    try:
        out = subprocess.run(["git", "-C", ROOT, "show", f"{ref}:{path}"], capture_output=True, text=True,
                             timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return out.stdout if out.returncode == 0 else None


def sessions(coord_dir: str = COORD) -> Dict[str, dict]:
    with open(os.path.join(coord_dir, "sessions.json"), encoding="utf-8") as f:
        return json.load(f)["sessions"]


def this_session(coord_dir: str = COORD) -> Optional[str]:
    """The session whose branch is checked out here, by coord/sessions.json; None if no session's."""
    try:
        out = subprocess.run(["git", "-C", ROOT, "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True,
                             text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    branch = out.stdout.strip()
    for name, info in sessions(coord_dir).items():
        if info.get("branch") == branch:
            return name
    return None


def load(coord_dir: str = COORD, fetch: bool = False, branches: bool = True) -> Tuple[Dict[str, dict], List[str]]:
    """Every session's board: the local file, or the copy on that session's branch when it is newer."""
    boards: Dict[str, dict] = {}
    notes: List[str] = []
    for name, info in sessions(coord_dir).items():
        local = os.path.join(coord_dir, f"{name}.json")
        cands = []
        if os.path.exists(local):
            with open(local, encoding="utf-8") as f:
                cands.append(("this tree", json.load(f)))
        branch = info.get("branch")
        if branch and branches and coord_dir == COORD:
            if fetch:
                subprocess.run(["git", "-C", ROOT, "fetch", "-q", "origin", branch], capture_output=True, timeout=120)
            text = _git_show(f"origin/{branch}", f"coord/{name}.json")
            if text:
                try:
                    cands.append((f"origin/{branch}", json.loads(text)))
                except ValueError:
                    notes.append(f"{name}: the copy on origin/{branch} is not valid JSON")
        if not cands:
            notes.append(f"{name}: no board yet (coord/{name}.json)")
            continue
        src, board = max(cands, key=lambda c: c[1].get("updated", ""))
        board["_from"] = src
        boards[name] = board
    return boards, notes


def items(boards: Dict[str, dict]) -> List[dict]:
    out = []
    for name, board in boards.items():
        for it in board.get("items", []):
            it = dict(it)
            it["_session"] = name
            out.append(it)
    return out


def check(boards: Dict[str, dict], known_ids: Optional[set] = None) -> List[str]:
    """Problems: unknown words, bad IDs, an ID on two boards, evidence that names no line."""
    errs: List[str] = []
    seen: Dict[str, str] = {}
    for name, board in boards.items():
        if board.get("session") != name:
            errs.append(f"{name}: 'session' reads {board.get('session')!r}")
        if not UTC_RE.match(board.get("updated", "")):
            errs.append(f"{name}: 'updated' must be UTC like 2026-12-17T23:05Z")
        for it in board.get("items", []):
            iid = it.get("id", "")
            where = f"{name}/{iid or '?'}"
            if not ID_RE.match(iid):
                errs.append(f"{where}: an ID is topic.words, lower case (e.g. speckle.vt-threads)")
            elif iid.split(".")[0] not in TOPICS:
                errs.append(f"{where}: its ID must start with a topic: {', '.join(TOPICS)}")
            if iid in seen:
                errs.append(f"{where}: also on {seen[iid]}'s board; one session owns each ID")
            seen[iid] = name
            for key, allowed in (("kind", KINDS), ("status", STATUSES), ("owner", OWNERS)):
                if it.get(key) not in allowed:
                    errs.append(f"{where}: {key} {it.get(key)!r} is not one of {', '.join(allowed)}")
            if not it.get("title"):
                errs.append(f"{where}: no title")
            for e in it.get("evidence", []):
                if not CHAIN_ID_RE.match(e):
                    errs.append(f"{where}: evidence {e!r} is not a chain or inbox ID")
                elif known_ids is not None and e not in known_ids:
                    errs.append(f"{where}: evidence {e} is defined nowhere in chain/ or chain-inbox/")
            if it.get("kind") == "run" and not isinstance(it.get("order"), int):
                errs.append(f"{where}: a run needs an 'order' number")
            sw = it.get("switch")
            if sw is not None and not (isinstance(sw, dict) and sw.get("name")):
                errs.append(f"{where}: 'switch' needs at least a name")
    return errs


def known_chain_ids(root: str = ROOT, refs: Tuple[str, ...] = ()) -> set:
    """Every line ID defined in chain/ and chain-inbox/ here, and on the given git refs (a board read from
    another session's branch may cite lines only that branch holds yet)."""
    found = set()
    for ref in refs:
        out = subprocess.run(["git", "-C", root, "grep", "-h", "-E", r"^\| (\*\*)?[A-Z]{1,4}[DLOCSBM][0-9]", ref,
                              "--", "chain", "chain-inbox"], capture_output=True, text=True, timeout=60)
        for line in out.stdout.splitlines():
            m = re.match(r"^\| (?:\*\*)?([A-Z]{1,4}[DLOCSBM]\d+(?:\.\d+)?)(?:\*\*)? \|", line)
            if m:
                found.add(m.group(1))
    for base in ("chain", "chain-inbox"):
        for dirpath, _, files in os.walk(os.path.join(root, base)):
            for fn in files:
                if fn.endswith(".md"):
                    with open(os.path.join(dirpath, fn), encoding="utf-8") as f:
                        for line in f:
                            m = re.match(r"^\| (?:\*\*)?([A-Z]{1,4}[DLOCSBM]\d+(?:\.\d+)?)(?:\*\*)? \|", line)
                            if m:
                                found.add(m.group(1))
    return found


def _sw(it: dict) -> str:
    sw = it.get("switch")
    if not sw:
        return ""
    s = sw["name"] + (f"={sw['value']}" if sw.get("value") not in (None, "") else "")
    return f" [{s}{' on ' + sw['build'] if sw.get('build') else ''}]"


def render(all_items: List[dict], topic: str = "", only: Tuple[str, ...] = ()) -> str:
    rows = [i for i in all_items if (not topic or i["id"].startswith(topic + "."))]
    if only:
        rows = [i for i in rows if i.get("kind") in only]
    if only == ("run",):
        rows.sort(key=lambda i: i.get("order", 999))
        return "\n".join(f"  {i.get('order', '?'):>2}. {i['status']:<8} {i['id']:<28} {i['title']}{_sw(i)}"
                         + (f"\n      expect: {i['expect']}" if i.get("expect") else "") for i in rows)
    rows.sort(key=lambda i: (TOPICS.index(i["id"].split(".")[0]) if i["id"].split(".")[0] in TOPICS else 9,
                             i.get("order", 999) if i.get("kind") == "run" else 999,
                             STATUS_ORDER.get(i.get("status"), 9), i["id"]))
    lines, cur = [], None
    for i in rows:
        t = i["id"].split(".")[0]
        if t != cur:
            lines.append(f"\n{t}")
            cur = t
        ev = f" ({', '.join(i['evidence'])})" if i.get("evidence") else ""
        lines.append(f"  {i['status']:<9} {i['id']:<28} {i['kind']:<10} {i['owner']:<6} {i['title']}{_sw(i)}{ev}")
        for key in ("expect", "next"):
            if i.get(key):
                lines.append(f"  {'':<9} {'':<28} {key}: {i[key]}")
    return "\n".join(lines).lstrip("\n")


def message(all_items: List[dict], ids: List[str], sender: str, says: str = "", asks: str = "") -> str:
    """A message for send_message: one JSON object, then nothing else to parse."""
    by_id = {i["id"]: i for i in all_items}
    missing = [i for i in ids if i not in by_id]
    if missing:
        raise KeyError(", ".join(missing))
    body = {"coord": 1, "from": sender, "items": [{k: v for k, v in by_id[i].items() if not k.startswith("_")}
                                                  for i in ids]}
    if says:
        body["says"] = says
    if asks:
        body["asks"] = asks
    return json.dumps(body, ensure_ascii=False, separators=(",", ":"))

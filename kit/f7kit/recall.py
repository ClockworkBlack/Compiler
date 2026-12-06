"""How well `f7 chain find` reaches the lines a reader needs: the benchmark in chain/exam/grading/recall.json.

    python3 kit/f7.py chain recall            # each case, its best rank now and with the search until 5 Dec 2026
    python3 kit/f7.py chain recall --k 5      # count a line as reached only in the first 5

A case is a query and the lines that hold the fact it is after. It is reached when any of its lines is among the
first k lines found (and, for 'staged', among the first k staged lines; for 'first_stands', when the first line found
still stands). The same cases are run through the search as it was until 5 Dec 2026 (every word as written, in ID
order), so the two can be compared. Exit status 1 when a case marked 'required' is not reached.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, Optional

from .chain import Chain, shorten

RECALL = "chain/exam/grading/recall.json"


def _rank(ids: List[str], want: List[str]) -> Dict[str, Optional[int]]:
    return {i: (ids.index(i) + 1 if i in ids else None) for i in want}


def _reached(ranks: Dict[str, Optional[int]], k: int) -> bool:
    return any(v is not None and v <= k for v in ranks.values())


def _best(ranks: Dict[str, Optional[int]]) -> Optional[int]:
    found = [v for v in ranks.values() if v is not None]
    return min(found) if found else None


def run(chain: Chain, k: Optional[int] = None, path: Optional[Path] = None) -> Dict:
    root = chain.root or chain.folder.parent
    data = json.loads(Path(path or root / RECALL).read_text(encoding="utf-8"))
    k = k or int(data.get("k", 10))
    cases = []
    problems: List[str] = []
    for case in data["cases"]:
        query, expect, staged = case["query"], case.get("expect", []), case.get("staged", [])
        for i in expect:
            if i not in chain.rows:
                problems.append(f"{case['id']}: {i} is not a line of the chain")
            elif not chain.rows[i].stands:
                problems.append(f"{case['id']}: {i} no longer stands ({chain.rows[i].state}); name the line that "
                                f"replaced it")
        ranked = chain.search(query)
        before = chain.search(query, exact=True, inbox=False)
        r_now = _rank([r.id for r in ranked.rows], expect)
        r_before = _rank([r.id for r in before.rows], expect)
        s_now = _rank([s.id for s in ranked.staged], staged)
        now = (not expect or _reached(r_now, k)) and (not staged or _reached(s_now, k))
        was = bool(expect) and _reached(r_before, k) and not staged
        first_now = bool(ranked.rows) and ranked.rows[0].stands
        first_was = bool(before.rows) and before.rows[0].stands
        if case.get("first_stands"):
            now, was = now and first_now, was and first_was
        cases.append({"id": case["id"], "query": query, "from": case.get("from", ""),
                      "required": bool(case.get("required")), "reached": now, "reached_before": was,
                      "best_rank": _best(r_now), "best_rank_before": _best(r_before),
                      "staged_rank": _best(s_now) if staged else None,
                      "found": len(ranked.rows), "found_before": len(before.rows),
                      "every_word": ranked.every_word, "ranks": r_now, "ranks_before": r_before})
    total = len(cases) or 1
    summary = {
        "ranked": {"reached": sum(c["reached"] for c in cases), "recall": sum(c["reached"] for c in cases) / total,
                   "missed_required": sum(1 for c in cases if c["required"] and not c["reached"])},
        "before": {"reached": sum(c["reached_before"] for c in cases),
                   "recall": sum(c["reached_before"] for c in cases) / total},
    }
    return dict(summary, k=k, cases=cases, problems=problems, file=RECALL)


def render(result: Dict) -> str:
    k = result["k"]
    out = [f"Search recall at {k}: {RECALL}", "",
           f"{'case':5} {'now':>4} {'was':>4}  query (best rank now / with the search until 5 Dec)"]
    for c in result["cases"]:
        mark = lambda ok: "yes" if ok else "NO"     # noqa: E731
        now = c["best_rank"] if c["best_rank"] is not None else "-"
        was = c["best_rank_before"] if c["best_rank_before"] is not None else "-"
        staged = f", staged {c['staged_rank'] or '-'}" if c["staged_rank"] is not None or c["ranks"] == {} else ""
        req = " (required)" if c["required"] else ""
        out.append(f"{c['id']:5} {mark(c['reached']):>4} {mark(c['reached_before']):>4}  "
                   f"{shorten(' '.join(c['query']), 60)}  [{now} / {was}{staged}]{req}")
    n = len(result["cases"])
    out += ["", f"Reached in the first {k}: {result['ranked']['reached']} of {n} now "
                f"({result['ranked']['recall']:.0%}); {result['before']['reached']} of {n} with the search until "
                f"5 Dec ({result['before']['recall']:.0%}).",
            f"Required cases missed: {result['ranked']['missed_required']}."]
    if result["problems"]:
        out += ["", "The benchmark needs updating:"] + [f"  {p}" for p in result["problems"]]
    return "\n".join(out)

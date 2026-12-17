"""Score the record of predictions.

    python3 chain-inbox/2026-12-05-predictive-models/score.py        (from the repository root)

Reads predictions.tsv and writes scores.tsv beside it. No AI, no network. When a prediction's data arrives,
fill in `status` (held, partly, failed), `observed` and `observed_source` in predictions.tsv, never change
`lo`, `hi`, `level` or `p`, and run this again.

Per row, where it can be computed:
    inside        1 when lo <= observed <= hi
    miss_pct      how far outside the range, as a share of the nearer bound (0 when inside)
    winkler       the interval score for a stated level: width + (2 / (1 - level)) x the miss; lower is better
    brier         (p - outcome)^2 for a yes/no prediction with a stated probability; 0.25 is a coin toss
Per kind: counts by status; the share held (partly counts a half); the share of numeric predictions inside;
the mean Brier score. Kinds: desk (code, releases and logs read at a desk), phone (a chain prediction that met
a measurement on the Fold 7), hindcast (a model against data it was not fitted on), forecast (registered
before its run).
"""
from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def num(s):
    try:
        return float(str(s).replace(",", ""))
    except ValueError:
        return None


def main():
    rows = list(csv.DictReader((HERE / "predictions.tsv").open(), delimiter="\t"))
    out, by = [], {}
    for r in rows:
        lo, hi, obs, level, p = (num(r[k]) for k in ("lo", "hi", "observed", "level", "p"))
        inside = miss = wink = brier = ""
        if r["status"] != "open" and None not in (lo, hi, obs):
            inside = int(lo <= obs <= hi)
            gap = (lo - obs) if obs < lo else (obs - hi) if obs > hi else 0.0
            miss = round(100.0 * gap / (lo if obs < lo else hi), 1) if gap else 0.0
            if level:
                wink = round((hi - lo) + 2.0 / (1.0 - level) * gap, 2)
        if p is not None and r["status"] in ("held", "failed"):
            brier = round((p - (1.0 if r["status"] == "held" else 0.0)) ** 2, 3)
        out.append([r["id"], r["kind"], r["status"], inside, miss, wink, brier])
        k = by.setdefault(r["kind"], {"n": 0, "held": 0, "partly": 0, "failed": 0, "undecided": 0, "open": 0,
                                      "inside": [], "brier": []})
        k["n"] += 1
        k[r["status"]] += 1
        if inside != "":
            k["inside"].append(inside)
        if brier != "":
            k["brier"].append(brier)
    with (HERE / "scores.tsv").open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["id", "kind", "status", "inside", "miss_pct", "winkler", "brier"])
        w.writerows(out)
        w.writerow([])
        w.writerow(["kind", "n", "held", "partly", "failed", "undecided", "open", "share_held_of_decided",
                    "numeric_inside", "mean_brier"])
        for kind, k in by.items():
            dec = k["held"] + k["partly"] + k["failed"]
            share = round((k["held"] + 0.5 * k["partly"]) / dec, 2) if dec else ""
            ins = f"{sum(k['inside'])} of {len(k['inside'])}" if k["inside"] else ""
            br = round(sum(k["brier"]) / len(k["brier"]), 3) if k["brier"] else ""
            line = [kind, k["n"], k["held"], k["partly"], k["failed"], k["undecided"], k["open"], share, ins, br]
            w.writerow(line)
            print("\t".join(map(str, line)))


if __name__ == "__main__":
    main()

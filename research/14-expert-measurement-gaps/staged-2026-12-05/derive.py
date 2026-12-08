"""Derived numbers, with error bars, from the 3-4 Dec runs' five-second windows.

Reads ../../12-fold7-heat-fix/runs-2026-12-04/timeline.tsv and writes derived.tsv beside this file.
Run from the repository root:  python3 research/14-expert-measurement-gaps/staged-2026-12-05/derive.py

Method (no AI, no network):
- Scenes are selected exactly as in the 5 Dec brief (draw-count bands, clock-time spans, cap).
- Each 95 % interval on a median is a stationary bootstrap (Politis and Romano 1994) with the
  automatic block length of Politis and White (2004) as corrected by Patton, Politis and White
  (2009), 10,000 resamples, percentile interval, fixed seed.
- The GPU clock-scaling exponent alpha = ln(T_A / T_E) / ln(f_E / f_A) uses, for each run, the
  median GPU time and the harmonic mean of the window clocks (time-weighted clock). Both runs are
  resampled independently, block by block, and alpha is recomputed in every resample.
- Windows are 5 s, so their order is time order; gaps between scenes are not bridged.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TIMELINE = HERE.parents[2] / "research" / "12-fold7-heat-fix" / "runs-2026-12-04" / "timeline.tsv"
OUT = HERE / "derived.tsv"
B = 10_000
RNG = np.random.default_rng(20261205)


def load():
    with TIMELINE.open() as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def num(r, k):
    try:
        return float(r[k])
    except (TypeError, ValueError):
        return math.nan


def hhmmss(r):
    return r["clock"][11:19]


SCENES = {
    "A_house": lambda r: r["run"] == "run-a" and 1000 <= num(r, "draws") <= 1100 and num(r, "cap_fps") == 30,
    "A_porch": lambda r: r["run"] == "run-a" and 3200 <= num(r, "draws") <= 3400,
    "E_house": lambda r: r["run"] == "run-e" and "03:12:00" <= hhmmss(r) <= "03:24:59" and 950 <= num(r, "draws") <= 1100,
    "E_porch_s0": lambda r: r["run"] == "run-e" and "03:35:00" <= hhmmss(r) <= "03:41:59" and num(r, "draws") > 2500,
    "E_porch_s2": lambda r: r["run"] == "run-e" and "03:25:00" <= hhmmss(r) <= "03:33:59" and num(r, "draws") > 2500,
}


def acf(x, kmax):
    x = np.asarray(x, float) - np.mean(x)
    d = np.dot(x, x)
    return np.array([np.dot(x[: len(x) - k], x[k:]) / d if d > 0 else 0.0 for k in range(kmax + 1)])


def pw_block(x):
    """Politis-White (2004) stationary-bootstrap block length with the Patton-Politis-White (2009) fix."""
    n = len(x)
    if n < 8 or np.std(x) == 0:
        return 1.0
    kn = max(5, int(math.ceil(math.sqrt(math.log10(n)))))
    mmax = int(math.ceil(math.sqrt(n))) + kn
    c = 2 * math.sqrt(math.log10(n) / n)
    rho = acf(x, min(mmax, n - 1))
    mhat = None
    for m in range(1, len(rho) - kn):
        if np.all(np.abs(rho[m : m + kn]) < c):
            mhat = m
            break
    if mhat is None:
        mhat = mmax
    M = min(2 * mhat, mmax, n - 1)
    gam = acf(x, M) * np.var(x)
    k = np.arange(-M, M + 1)
    lam = np.where(np.abs(k / M) <= 0.5, 1.0, 2 * (1 - np.abs(k / M)))
    g = np.concatenate([gam[:0:-1], gam])
    G = np.sum(lam * np.abs(k) * g)
    ghat0 = np.sum(lam * g)
    D = 2 * ghat0 ** 2
    if D <= 0 or G == 0:
        return 1.0
    b = (2 * G ** 2 / D) ** (1 / 3) * n ** (1 / 3)
    return float(min(max(b, 1.0), n / 3))


def sb_indices(n, b, reps):
    """Stationary-bootstrap index arrays: geometric block lengths with mean b, wrapping around."""
    p = 1.0 / b
    idx = np.empty((reps, n), dtype=np.int64)
    start = RNG.integers(0, n, size=(reps, n))
    new = RNG.random((reps, n)) < p
    new[:, 0] = True
    cur = start[:, 0].copy()
    for t in range(n):
        if t:
            cur = np.where(new[:, t], start[:, t], (cur + 1) % n)
        idx[:, t] = cur
    return idx


def ci(stat_samples):
    lo, hi = np.percentile(stat_samples, [2.5, 97.5])
    return float(lo), float(hi)


def main():
    rows = load()
    data = {k: [r for r in rows if f(r)] for k, f in SCENES.items()}
    out = []
    boots = {}
    for scene, R in data.items():
        for col in ("fps", "gpu_ms_p50", "replay_cpu_ms", "draws", "gpu_mhz_now"):
            x = np.array([num(r, col) for r in R])
            x = x[~np.isnan(x)]
            b = pw_block(x)
            I = sb_indices(len(x), b, B)
            med = np.median(x[I], axis=1)
            lo, hi = ci(med)
            rho1 = float(acf(x, 1)[1]) if len(x) > 2 and np.std(x) > 0 else float("nan")
            out.append([scene, col, len(x), f"{np.median(x):.2f}", f"{lo:.2f}", f"{hi:.2f}", f"{b:.1f}", f"{rho1:.2f}"])
            boots[(scene, col)] = (x, I)

    def alpha_row(name, a, e, per_draw):
        ta, ia = boots[(a, "gpu_ms_p50")]
        te, ie = boots[(e, "gpu_ms_p50")]
        fa = boots[(a, "gpu_mhz_now")][0]
        fe = boots[(e, "gpu_mhz_now")][0]
        da = boots[(a, "draws")][0]
        de = boots[(e, "draws")][0]

        def alpha(ix_a, ix_e):
            Ta = np.median(ta[ix_a], axis=-1)
            Te = np.median(te[ix_e], axis=-1)
            Fa = 1 / np.mean(1 / fa[ix_a], axis=-1)
            Fe = 1 / np.mean(1 / fe[ix_e], axis=-1)
            if per_draw:
                Ta = Ta / np.median(da[ix_a], axis=-1)
                Te = Te / np.median(de[ix_e], axis=-1)
            return np.log(Ta / Te) / np.log(Fe / Fa)

        point = float(alpha(np.arange(len(ta)), np.arange(len(te))))
        s = alpha(ia, ie)
        lo, hi = ci(s)
        out.append([name, "alpha" + ("_per_draw" if per_draw else ""), f"{len(ta)}+{len(te)}",
                    f"{point:.3f}", f"{lo:.3f}", f"{hi:.3f}", "per series", "-"])

    alpha_row("porch_A_to_E_s0", "A_porch", "E_porch_s0", False)
    alpha_row("porch_A_to_E_s0", "A_porch", "E_porch_s0", True)
    alpha_row("house_A_to_E", "A_house", "E_house", False)
    alpha_row("house_A_to_E", "A_house", "E_house", True)

    # cooler house gain in fps (difference of medians), runs resampled independently
    xa, ia = boots[("A_house", "fps")]
    xe, ie = boots[("E_house", "fps")]
    d = np.median(xe[ie], axis=1) - np.median(xa[ia], axis=1)
    lo, hi = ci(d)
    out.append(["house_E_minus_A", "fps_gain", f"{len(xa)}+{len(xe)}",
                f"{np.median(xe) - np.median(xa):.2f}", f"{lo:.2f}", f"{hi:.2f}", "per series", "-"])

    # 1/f prediction of run E porch GPU time from run A (alpha = 1), with run A's bootstrap
    ta, ia = boots[("A_porch", "gpu_ms_p50")]
    fa = boots[("A_porch", "gpu_mhz_now")][0]
    fe = boots[("E_porch_s0", "gpu_mhz_now")][0]
    Fe = 1 / np.mean(1 / fe)
    pred = np.median(ta[ia], axis=1) * (1 / np.mean(1 / fa[ia], axis=1)) / Fe
    lo, hi = ci(pred)
    out.append(["porch_E_pred_1_over_f", "gpu_ms", len(ta),
                f"{np.median(ta) * (1 / np.mean(1 / fa)) / Fe:.2f}", f"{lo:.2f}", f"{hi:.2f}", "per series", "-"])

    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["scene", "quantity", "n_windows", "point", "ci95_lo", "ci95_hi", "block_len", "acf_lag1"])
        w.writerows(out)
    for r in out:
        print("\t".join(map(str, r)))


if __name__ == "__main__":
    main()

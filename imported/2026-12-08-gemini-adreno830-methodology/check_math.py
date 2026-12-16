"""Recompute every number in the Gemini report (8 Dec 2026) that follows from
arithmetic alone: the OPP ratios, the share-regime ranges, the collinearity
figures, the exact rank cut-offs and the sample sizes.

Inputs: the GPU OPP table of mainline Linux arch/arm64/boot/dts/qcom/sm8750.dtsi
(bin 0x01) and, for comparison, the default DDR votes of Samsung's SM8750 kernel
(chain D11.6). Run from the repository root: python3 chain-inbox/2026-12-08-gemini-adreno830-methodology/check_math.py
(needs numpy and scipy, which the kit does not; output: derived.txt).
"""
import itertools
import math

import numpy as np
from scipy import stats, optimize

TOP_KBPS = 18_597_656
# Mainline sm8750.dtsi, gpu_opp_table, entries whose opp-supported-hw has bit 0x01.
MAINLINE = {160: 2_136_718, 222: 2_136_718, 342: 5_285_156, 389: 6_074_218,
            443: 6_074_218, 525: 6_074_218, 607: 8_171_875, 660: 8_171_875,
            734: 12_449_218, 832: 16_500_000, 900: 16_500_000, 967: 18_597_656,
            1050: 18_597_656, 1100: 18_597_656, 1200: 18_597_656}
# Samsung SM8750 kernel (Galaxy S25/S25+ sources, chain D11.6): default DDR MHz per step.
SAMSUNG_DDR = {160: 547, 222: 547, 342: 1353, 389: 1555, 443: 1555, 525: 1555,
               607: 2092, 660: 2092, 734: 3187, 832: 4224, 900: 4224, 967: 4224,
               1050: 4761, 1100: 4761, 1200: 4761}


def out(label, value):
    print(f"{label}: {value}")


def section(title):
    print(f"\n## {title}")


section("1. OPP table")
out("steps in bin 0x01", len(MAINLINE))
out("kBps per DDR MHz (mainline/Samsung), every step",
    sorted({round(MAINLINE[f] / SAMSUNG_DDR[f], 2) for f in MAINLINE}))
out("steps where mainline vote != Samsung default",
    [f for f in MAINLINE if abs(MAINLINE[f] - SAMSUNG_DDR[f] * 3906.25) > 1])


def fmem(f, table="mainline"):
    if table == "mainline":
        return 1.2 * MAINLINE[f] / TOP_KBPS
    return 1.2 * SAMSUNG_DDR[f] / 4761


section("2. Ratio table (Gemini's section a)")
for f in (734, 607, 443, 160):
    rc, rm = 1200 / f, 1.2 / fmem(f)
    lo_bw = 1 / rm
    reg = [(0.65, 0.25, 0.10), (0.35, 0.35, 0.30)]
    real = [a / rc + b / rm + c for a, b, c in reg]
    out(f"{f} MHz", f"f_mem,eq {fmem(f)*1000:.1f} MHz, r_core {rc:.3f}, r_mem {rm:.3f}, "
        f"naive {1/rc:.3f}, pure-BW {lo_bw:.3f}, regimes {real[0]:.3f}-{real[1]:.3f}, "
        f"vs naive {real[0]*rc-1:+.1%} to {real[1]*rc-1:+.1%}; pure-BW vs naive {lo_bw*rc-1:+.1%}")
    if f == 967:
        pass
rc, rm = 1200 / 967, 1.2 / fmem(967, "samsung")
out("967 MHz on Samsung's default vote", f"r_mem {rm:.3f} (mainline 1.000)")

section("3. The phone's own pair (chain-inbox XD1-XD3): run A porch 734 MHz median, run E 1,200")
obs = 48.6 / 76.0
out("T1200/T734 observed", f"{obs:.3f}")
rc, rm = 1200 / 734, 1.2 / fmem(734)
# shares at the hot step (s_a + s_b + s_c = 1) consistent with obs
sa_if_c0 = (1 / rm - obs) / (1 / rm - 1 / rc)
sc_if_b0 = (obs - 1 / rc) / (1 - 1 / rc)
out("if c = 0: compute share at 734", f"{sa_if_c0:.3f}")
out("largest fixed share (b = 0)", f"{sc_if_b0:.3f}")
for feff in (660, 700, 734):
    out(f"naive ratio at {feff} MHz", f"{feff/1200:.3f}; observed is {obs/(feff/1200)-1:+.1%} vs naive")
out("alpha from the pair at 734", f"{math.log(76.0/48.6)/math.log(1200/734):.3f}")


def vif(steps, table="mainline"):
    x1 = np.array([1 / (f / 1000) for f in steps])
    x2 = np.array([1 / fmem(f, table) for f in steps])
    r = np.corrcoef(x1, x2)[0, 1]
    X = np.column_stack([x1, x2])
    Xs = (X - X.mean(0)) / X.std(0)
    cond = np.linalg.cond(np.column_stack([np.ones(len(steps)), X]) /
                          np.linalg.norm(np.column_stack([np.ones(len(steps)), X]), axis=0))
    return r, 1 / (1 - r * r), cond


section("4. Collinearity (VIF)")
for steps in ([443, 734, 967], [389, 525, 660, 832, 967, 1200],
              [443, 525, 607, 660, 967, 1200]):
    for tab in ("mainline", "samsung"):
        r, v, c = vif(steps, tab)
        out(f"{steps} {tab}", f"corr {r:.4f}, VIF {v:.2f}, scaled cond {c:.2f}")

section("5. Mann-Whitney: smallest two-sided p")
for n in (3, 4):
    out(f"n = {n} per arm", f"{2/math.comb(2*n, n):.4f}")


def mw_cdf(n1, n2):
    """Exact null distribution of U (counts)."""
    # dynamic programming over (i, j) -> polynomial in U
    from functools import lru_cache

    @lru_cache(None)
    def f(i, j):
        if i == 0 or j == 0:
            return (1,)
        a, b = f(i - 1, j), f(i, j - 1)
        # U shift: adding an x from sample 1 larger than all j y's contributes j
        res = [0] * (i * j + 1)
        for k, v in enumerate(a):
            res[k + j] += v
        for k, v in enumerate(b):
            res[k] += v
        return tuple(res)
    counts = f(n1, n2)
    tot = sum(counts)
    return np.cumsum(counts) / tot


section("6. Two-sample HL interval cut-offs (Bauer 1972)")
for n, k in ((8, 15), (10, 25), (20, 129)):
    cdf = mw_cdf(n, n)
    cov = 1 - 2 * cdf[k - 2]  # P(U <= k-1) each tail
    # largest k with coverage >= 0.95
    kbest = max(kk for kk in range(1, n * n // 2) if 1 - 2 * cdf[kk - 2] >= 0.95) if n else None
    out(f"n = {n}: [{k}, {n*n+1-k}]", f"coverage {cov:.4%}; widest-k giving >= 95 %: {kbest}")


def wsr_cdf(m):
    counts = [1]
    for r in range(1, m + 1):
        new = [0] * (len(counts) + r)
        for s, v in enumerate(counts):
            new[s] += v
            new[s + r] += v
        counts = new
    return np.cumsum(counts) / 2 ** m


section("7. Wilcoxon signed-rank")
for m in (5, 6):
    out(f"m = {m}: smallest two-sided p", f"{2 ** (1 - m):.5f}")
cdf = wsr_cdf(8)
for k in (4, 5, 6):
    out(f"m = 8: Walsh [{k}, {36+1-k}]", f"coverage {1 - 2*cdf[k-2]:.4%}")

section("8. Log effects and log SDs")
for cv in (0.022, 0.05, 0.10, 0.15, 0.25):
    out(f"CV {cv}", f"sigma_ln {math.sqrt(math.log(1+cv*cv)):.4f}")
for e in (1.10, 1.35):
    out(f"+{e-1:.0%} speed-up", f"ln {math.log(e):.4f}")
for e in (0.90, 0.65):
    out(f"{e-1:.0%} frame time", f"-ln {-math.log(e):.4f}")


def power_unpaired(n, d, s, alpha=0.05):
    df = 2 * n - 2
    nc = d / (s * math.sqrt(2 / n))
    t = stats.t.ppf(1 - alpha / 2, df)
    return 1 - stats.nct.cdf(t, df, nc) + stats.nct.cdf(-t, df, nc)


def power_paired(m, d, sd, alpha=0.05):
    df = m - 1
    nc = d / (sd / math.sqrt(m))
    t = stats.t.ppf(1 - alpha / 2, df)
    return 1 - stats.nct.cdf(t, df, nc) + stats.nct.cdf(-t, df, nc)


def nmin(fn, target, *a):
    for n in range(2, 2000):
        if fn(n, *a) >= target:
            return n


section("9. Sample sizes (spot checks of Gemini's power table)")
cells = [(0.10, 0.0953), (0.10, 0.3001), (0.05, 0.0953), (0.15, 0.0953), (0.25, 0.0953), (0.25, 0.3001)]
for cv, d in cells:
    s = math.sqrt(math.log(1 + cv * cv))
    n80 = nmin(power_unpaired, 0.8, d, s)
    n90 = nmin(power_unpaired, 0.9, d, s)
    mw = math.ceil(n80 * math.pi / 3)
    m0 = nmin(power_paired, 0.8, d, math.sqrt(2) * s)
    m5 = nmin(power_paired, 0.8, d, s)
    out(f"CV {cv:.0%}, delta {d}", f"unpaired t {n80}/{n90}; MW ~{max(mw, 4)}; paired rho0 t {m0}; rho0.5 t {m5}")

section("10. Worked example B (illustration) recomputed")
q = np.array([15.80, 16.10, 15.65, 16.35, 15.90, 16.50, 15.75, 16.05])
t_ = np.array([18.90, 19.45, 18.70, 19.85, 19.10, 20.15, 18.85, 19.30])
D = np.sort([math.log(a) - math.log(b) for a in t_ for b in q])
out("medians", f"{np.median(q):.3f} / {np.median(t_):.3f}")
out("CVs", f"{q.std(ddof=1)/q.mean():.2%} / {t_.std(ddof=1)/t_.mean():.2%}")
out("HL ratio", f"{math.exp(np.median(D)):.3f}; CI [15,50] {math.exp(D[14]):.3f}-{math.exp(D[49]):.3f}")
out("MW", stats.mannwhitneyu(t_, q, alternative="two-sided", method="exact"))
out("Jensen", f"mean {(950*19.1+50*220)/1000:.2f} ms; mean of fps {(950*1000/19.1+50*1000/220)/1000:.2f}; "
    f"true fps {1000/((950*19.1+50*220)/1000):.2f}")

section("11. Worked example C (illustration) recomputed")
A = np.array([22.40, 22.95, 22.70, 22.15, 22.60, 23.10, 22.35, 22.85])
B = np.array([21.65, 21.85, 21.90, 21.40, 21.70, 22.05, 21.55, 21.80])
d = np.log(B / A)
W = np.sort([(d[i] + d[j]) / 2 for i in range(8) for j in range(i, 8)])
out("paired HL", f"{math.exp(np.median(W)):.4f}; CI [5,32] {math.exp(W[4]):.4f}-{math.exp(W[31]):.4f}")
tci = stats.t.interval(0.95, 7, loc=d.mean(), scale=d.std(ddof=1) / math.sqrt(8))
out("paired t CI", f"{math.exp(tci[0]):.4f}-{math.exp(tci[1]):.4f}")

section("12. Worked example A (illustration): refit")
fs = [443, 525, 607, 734, 832, 967]
T = np.array([41.10, 37.55, 30.80, 23.85, 20.20, 17.95])
SE = np.array([0.35, 0.30, 0.25, 0.22, 0.20, 0.18])
X = np.column_stack([[1 / (f / 1000) for f in fs], [1 / fmem(f) for f in fs], np.ones(6)])
w = 1 / SE
sol, _ = optimize.nnls(X * w[:, None], T * w)
out("W-NNLS a, b, c", np.round(sol, 2))
out("T1200", f"{sol[0]/1.2 + sol[1]/1.2 + sol[2]:.2f} ms; naive from 443 {41.10*443/1200:.2f}")

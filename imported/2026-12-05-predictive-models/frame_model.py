"""The frame-time model: fitted from the five-second windows, checked out of sample, then used to forecast.

    python3 chain-inbox/2026-12-05-predictive-models/frame_model.py        (from the repository root)

Reads windows.tsv (extract.py) and writes, beside this file:
    frame-model.json        every fitted number with its 95 % interval, and the checks' summary
    frame-validation.tsv    each check: which form or fit, on which windows, its error
    frame-forecast.tsv      the forecast grid: draws x GPU clock x cap, with 90 % intervals

The model (all times in ms a frame; D = draws a frame; f = GPU clock in MHz):

    period = max( 1000 / cap,  C,  G + c_g )
    C      = R + E - V                      the CPU chain: the replay thread, then the encoder's left-over
    G      = (g0 + g1 D) (1200 / f)^alpha   GPU busy time
    R      = (r0 + r1 D) x^-bR              replay thread on a core
    E      = (e0 + e1 D) x^-bE              encoder thread on a core
    V      = (v0 + v1 D) x^-bV              encoder work done while the replay thread still records
    x      = CPU speed against the regime's reference (below)

Two CPU regimes are fitted apart, because the logs show the hot threads on different clusters (data.md, KD9):
    cool       run E (cooler on):   x = min(cap of cpu0-5, 2745) / 2745
    throttled  run A (bare, hot):   x = cap of cpu6-7 / 1958

No AI, no network, numpy only, fixed seed. Fits are least squares on a grid over the exponent (the rest is
linear), with one pass that drops residuals over 4 scaled MADs. Intervals: moving-block bootstrap (blocks of
12 windows, one minute, inside each run), 1,000 resamples, percentile.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RNG = np.random.default_rng(20261205)
B = 1000
BLOCK = 12
F_GOV = 2745.0      # the step the governor chose at the cooled porch under a 3,532 MHz cap (KD10)
A_REF = 1958.0      # run A's commonest cpu6-7 cap


# ── data ────────────────────────────────────────────────────────────────────

def load():
    rows = []
    with (HERE / "windows.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            rows.append({k: (float(v) if v not in ("", None) and k != "run" else (v if k == "run" else math.nan))
                         for k, v in r.items()})
    return rows


def col(rows, k):
    return np.array([r[k] for r in rows], float)


def scene(r):
    d, run, t = r["draws"], r["run"], r["t_s"]
    if run == "run-a":
        if 1000 <= d <= 1100 and r["cap_fps"] == 30 and t > 830:
            return "A_house"
        if 3200 <= d <= 3400 and r["cap_fps"] == 20:
            return "A_porch"
        return "A_other"
    if 950 <= d <= 1100 and r["cap_fps"] == 30:
        return "E_house"
    if d > 2500 and r["cap_fps"] == 20:
        return "E_porch_seated" if t >= 1640 else "E_porch_slipped"
    return "E_other"


def play(rows, runs=("run-a", "run-e")):
    """Windows in play: the floor at 100 %, a real scene, no loading hitch, thread times present."""
    out = []
    for r in rows:
        if r["run"] in runs and r["floor_pct"] == 100 and r["draws"] >= 300 and r["fps"] > 5 \
                and not math.isnan(r["enc_core_ms"]):
            r = dict(r)
            r["P"] = 1000.0 / r["fps"]
            r["V"] = r["enc_core_ms"] - r["rec_enc_drain_ms"]
            r["scene"] = scene(r)
            r["x"] = (min(r["cpu0_mhz_cap"], F_GOV) / F_GOV) if r["run"] == "run-e" else r["cpu6_mhz_cap"] / A_REF
            out.append(r)
    return out


# ── fits ────────────────────────────────────────────────────────────────────

def _lin(X, y, w=None):
    if w is not None:
        X, y = X * w[:, None], y * w
    return np.linalg.lstsq(X, y, rcond=None)[0]


def fit_power(D, s, y, exps, relative):
    """y = (a + b D) s^-e. Grid over e, linear in (a, b). relative: minimise the relative error."""
    best = None
    for e in exps:
        k = s ** (-e)
        X = np.stack([k, D * k], axis=1)
        w = 1.0 / y if relative else None
        keep = np.ones(len(y), bool)
        for _ in range(2):                              # second pass without the far residuals
            a, b = _lin(X[keep], y[keep], None if w is None else w[keep])
            res = (X @ np.array([a, b]) - y) * (w if w is not None else 1.0)
            mad = np.median(np.abs(res - np.median(res))) * 1.4826 + 1e-12
            keep = np.abs(res - np.median(res)) <= 4 * mad
        sse = float(np.sum(res[keep] ** 2))
        if best is None or sse < best[0]:
            best = (sse, float(a), float(b), float(e))
    return best[1:]


EXP_G = np.round(np.arange(0.50, 1.21, 0.01), 2)
EXP_C = np.round(np.arange(0.0, 1.51, 0.05), 2)


def fit_all(P):
    """Every sub-model from a list of play windows. Returns a flat dict."""
    D = col(P, "draws")
    m = {}
    m["g0"], m["g1"], m["alpha"] = fit_power(D, col(P, "gpu_mhz_now") / 1200.0, col(P, "gpu_ms_p50"), EXP_G, True)
    for reg, run in (("cool", "run-e"), ("throttled", "run-a")):
        Q = [r for r in P if r["run"] == run]
        Dq, x = col(Q, "draws"), col(Q, "x")
        for name, key in (("r", "replay_core_ms"), ("e", "enc_core_ms"), ("v", "V")):
            a, b, e = fit_power(Dq, x, col(Q, key), EXP_C, False)
            m[f"{reg}_{name}0"], m[f"{reg}_{name}1"], m[f"{reg}_b{name.upper()}"] = a, b, e
    gb = [r for r in P if r["rec_wait_slot_ms"] >= 5.0]          # the GPU held the frame back
    m["c_g"] = float(np.median(col(gb, "P") - col(gb, "gpu_ms_p50"))) if len(gb) >= 5 else 2.0
    return m


def stages(m, D, f, x, reg):
    D, f, x = np.asarray(D, float), np.asarray(f, float), np.asarray(x, float)
    G = (m["g0"] + m["g1"] * D) * (1200.0 / f) ** m["alpha"]
    R = (m[f"{reg}_r0"] + m[f"{reg}_r1"] * D) * x ** -m[f"{reg}_bR"]
    E = (m[f"{reg}_e0"] + m[f"{reg}_e1"] * D) * x ** -m[f"{reg}_bE"]
    V = (m[f"{reg}_v0"] + m[f"{reg}_v1"] * D) * x ** -m[f"{reg}_bV"]
    return G, R, E, V


def period(m, D, f, x, reg, cap):
    G, R, E, V = stages(m, D, f, x, reg)
    return np.maximum(np.maximum(1000.0 / np.asarray(cap, float), R + E - V), G + m["c_g"])


def predict_rows(m, P):
    out = np.empty(len(P))
    for reg, run in (("cool", "run-e"), ("throttled", "run-a")):
        ix = [i for i, r in enumerate(P) if r["run"] == run]
        if ix:
            Q = [P[i] for i in ix]
            out[ix] = period(m, col(Q, "draws"), col(Q, "gpu_mhz_now"), col(Q, "x"), reg, col(Q, "cap_fps"))
    return out


def block_resample(P):
    """Moving blocks of BLOCK windows, drawn inside each run, to the run's own length."""
    out = []
    for run in ("run-a", "run-e"):
        Q = [r for r in P if r["run"] == run]
        n = len(Q)
        if n == 0:
            continue
        starts = RNG.integers(0, max(1, n - BLOCK + 1), size=math.ceil(n / BLOCK))
        ix = np.concatenate([np.arange(s, min(s + BLOCK, n)) for s in starts])[:n]
        out += [Q[i] for i in ix]
    return out


# ── checks ──────────────────────────────────────────────────────────────────

def err(pred, obs):
    e = np.asarray(pred) - np.asarray(obs)
    return {"n": int(len(e)), "bias_ms": round(float(np.median(e)), 2), "mae_ms": round(float(np.mean(np.abs(e))), 2),
            "mape_pct": round(float(np.mean(np.abs(e) / np.asarray(obs)) * 100), 1)}


def main():
    rows = load()
    P = play(rows)
    m = fit_all(P)
    val = []                                           # check, fitted on, tested on, n, bias, mae, mape

    def add(check, fit_on, test_on, e):
        val.append([check, fit_on, test_on, e["n"], e["bias_ms"], e["mae_ms"], e["mape_pct"]])

    scenes = sorted({r["scene"] for r in P})

    # 1. Which form? From the measured stage times of each window (no sub-model for R, E, G).
    obsP = col(P, "P")
    R_, E_, G_ = col(P, "replay_core_ms"), col(P, "enc_core_ms"), col(P, "gpu_ms_p50")
    capms = 1000.0 / col(P, "cap_fps")
    Vhat = np.empty(len(P))
    for reg, run in (("cool", "run-e"), ("throttled", "run-a")):
        ix = [i for i, r in enumerate(P) if r["run"] == run]
        Q = [P[i] for i in ix]
        Vhat[ix] = stages(m, col(Q, "draws"), col(Q, "gpu_mhz_now"), col(Q, "x"), reg)[3]
    forms = {
        "max(R, E, G)": np.maximum(capms, np.maximum(np.maximum(R_, E_), G_)),
        "R + E + G": np.maximum(capms, R_ + E_ + G_),
        "max(R + E, G)": np.maximum(capms, np.maximum(R_ + E_, G_)),
        "max(R + E - V, G + c_g)": np.maximum(capms, np.maximum(R_ + E_ - Vhat, G_ + m["c_g"])),
    }
    for name, pred in forms.items():
        add("form: " + name, "measured stage times", "all play windows", err(pred, obsP))
        for s in scenes:
            ix = [i for i, r in enumerate(P) if r["scene"] == s]
            add("form: " + name, "measured stage times", s, err(pred[ix], obsP[ix]))

    # 2. The accounting identity behind the chosen form.
    ident = col(P, "replay_core_ms") + col(P, "rec_enc_drain_ms") + col(P, "rec_wait_slot_ms")
    add("identity: recording = replay on a core + encoder drain + wait for the GPU", "none", "all play windows",
        err(ident, col(P, "rec_ms")))
    add("identity: period = recording", "none", "all play windows", err(col(P, "rec_ms"), obsP))

    # 3. End to end, from draws, clocks and the cap only. In sample.
    pred = predict_rows(m, P)
    add("end to end, in sample", "runs A and E", "all play windows", err(pred, obsP))
    for s in scenes:
        ix = [i for i, r in enumerate(P) if r["scene"] == s]
        add("end to end, in sample", "runs A and E", s, err(pred[ix], obsP[ix]))

    # 4. End to end, out of sample: fit on the two fixed views of each run, predict the walk between them.
    fixed = [r for r in P if not r["scene"].endswith("_other")]
    walk = [r for r in P if r["scene"].endswith("_other")]
    m_fixed = fit_all(fixed)
    add("end to end, out of sample: the walks between the views", "house and porch windows", "A_other + E_other",
        err(predict_rows(m_fixed, walk), col(walk, "P")))
    mid = [r for r in walk if 1150 <= r["draws"] <= 2900]
    add("end to end, out of sample: walks with 1,150-2,900 draws", "house and porch windows",
        "A_other + E_other, 1,150-2,900 draws", err(predict_rows(m_fixed, mid), col(mid, "P")))

    # 5. GPU model across runs (the clock exponent out of sample), and on the older builds' hot starts.
    for fit_run, test_run in (("run-e", "run-a"), ("run-a", "run-e")):
        Q = [r for r in P if r["run"] == fit_run]
        T = [r for r in P if r["run"] == test_run]
        g0, g1, al = fit_power(col(Q, "draws"), col(Q, "gpu_mhz_now") / 1200.0, col(Q, "gpu_ms_p50"), EXP_G, True)
        gp = (g0 + g1 * col(T, "draws")) * (1200.0 / col(T, "gpu_mhz_now")) ** al
        e = err(gp, col(T, "gpu_ms_p50"))
        e["alpha"] = al
        add(f"GPU time, out of sample (alpha {al:.2f})", fit_run, test_run, e)
    old = [r for r in rows if r["run"] in ("d1-2330", "d2-1624") and r["floor_pct"] == 100 and r["draws"] >= 300
           and r["fps"] > 5 and r["gpu_ms_p50"] > 0]
    if old:
        gp = (m["g0"] + m["g1"] * col(old, "draws")) * (1200.0 / col(old, "gpu_mhz_now")) ** m["alpha"]
        add("GPU time, out of sample: 1-2 Dec hot starts at 160-443 MHz (older builds, other views)", "runs A and E",
            "d1-2330 + d2-1624", err(gp, col(old, "gpu_ms_p50")))

    # 6. Bootstrap: parameters, thresholds, forecasts.
    grid_D = np.arange(500, 3501, 250)
    grid_f = [1200.0, 900.0, 734.0, 660.0]
    boots, thr, fc = [], [], []
    for _ in range(B):
        mb = fit_all(block_resample(P))
        boots.append(mb)
        c0 = mb["cool_r0"] + mb["cool_e0"] - mb["cool_v0"]
        c1 = mb["cool_r1"] + mb["cool_e1"] - mb["cool_v1"]
        thr.append([(50.0 - c0) / c1, (1000 / 30 - c0) / c1, (50.0 - mb["c_g"] - mb["g0"]) / mb["g1"],
                    (1000 / 30 - mb["c_g"] - mb["g0"]) / mb["g1"], c0, c1])
        fc.append([[np.concatenate(stages(mb, grid_D, f, 1.0, "cool")).reshape(4, -1)] for f in grid_f])
    thr = np.array(thr)
    fc = np.array(fc)[:, :, 0]                         # B x f x (G, R, E, V) x D

    def ci(a, q=(2.5, 97.5)):
        lo, hi = np.percentile(a, q)
        return [round(float(lo), 4), round(float(hi), 4)]

    params = {k: {"value": round(v, 5), "ci95": ci([b[k] for b in boots])} for k, v in m.items()}
    c0 = m["cool_r0"] + m["cool_e0"] - m["cool_v0"]
    c1 = m["cool_r1"] + m["cool_e1"] - m["cool_v1"]
    derived = {
        "cool_chain_ms_at_0_draws": {"value": round(c0, 2), "ci95": ci(thr[:, 4])},
        "cool_chain_ms_per_draw": {"value": round(c1, 5), "ci95": ci(thr[:, 5])},
        "draws_for_20fps_cpu_chain": {"value": round((50 - c0) / c1), "ci95": [round(v) for v in ci(thr[:, 0])]},
        "draws_for_30fps_cpu_chain": {"value": round((1000 / 30 - c0) / c1), "ci95": [round(v) for v in ci(thr[:, 1])]},
        "draws_for_20fps_gpu_at_1200": {"value": round((50 - m["c_g"] - m["g0"]) / m["g1"]),
                                        "ci95": [round(v) for v in ci(thr[:, 2])]},
        "draws_for_30fps_gpu_at_1200": {"value": round((1000 / 30 - m["c_g"] - m["g0"]) / m["g1"]),
                                        "ci95": [round(v) for v in ci(thr[:, 3])]},
    }

    # scene-level error of the end-to-end model: the spread a forecast of a new view must carry
    sc_err = []
    for s in scenes:
        ix = [i for i, r in enumerate(P) if r["scene"] == s]
        sc_err.append(float(np.median(pred[ix] - obsP[ix]) / np.median(obsP[ix])))
    walk_rel = (predict_rows(m_fixed, mid) - col(mid, "P")) / col(mid, "P")
    s_rel = float(np.sqrt(np.mean(np.array(sc_err) ** 2)))                  # between views, in sample
    s_new = float(max(s_rel, np.sqrt(np.mean(walk_rel ** 2))))              # a view never fitted
    derived["relative_error_between_views"] = round(s_rel, 4)
    derived["relative_error_new_view"] = round(s_new, 4)

    # 7. The forecast grid: cool regime (cooler on, status 0, CPU caps at the top), per GPU clock.
    out = []
    for fi, f in enumerate(grid_f):
        G, R, E, V = stages(m, grid_D, f, 1.0, "cool")
        Cb = fc[:, fi, 1] + fc[:, fi, 2] - fc[:, fi, 3]
        Gb = fc[:, fi, 0]
        noise = RNG.normal(0.0, s_new, size=(B, 1))    # one shared relative error a resample: a view's offset
        Pb = np.maximum(Cb, Gb + np.array([b["c_g"] for b in boots])[:, None]) * (1 + noise)
        for j, D in enumerate(grid_D):
            C = R[j] + E[j] - V[j]
            raw = max(C, G[j] + m["c_g"])
            lo, hi = np.percentile(Pb[:, j], [5, 95])
            row = [int(D), int(f), round(G[j], 1), round(R[j], 1), round(E[j], 1), round(V[j], 1), round(C, 1),
                   round(raw, 1), round(lo, 1), round(hi, 1), "CPU chain" if C >= G[j] + m["c_g"] else "GPU"]
            for cap in (20, 30):
                capms_ = 1000.0 / cap
                row += [round(1000.0 / max(raw, capms_), 1), round(1000.0 / max(hi, capms_), 1),
                        round(1000.0 / max(lo, capms_), 1), round(float(np.mean(Pb[:, j] <= capms_ * 1.025)), 2)]
            out.append(row)
    with (HERE / "frame-forecast.tsv").open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["draws", "gpu_mhz", "gpu_ms", "replay_ms", "encoder_ms", "overlap_ms", "cpu_chain_ms", "period_ms",
                    "period_lo90", "period_hi90", "bound_by", "fps_cap20", "fps_cap20_lo90", "fps_cap20_hi90",
                    "p_holds_19.5", "fps_cap30", "fps_cap30_lo90", "fps_cap30_hi90", "p_holds_29.3"])
        w.writerows(out)
    with (HERE / "frame-validation.tsv").open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["check", "fitted_on", "tested_on", "n_windows", "median_error_ms", "mean_abs_error_ms",
                    "mean_abs_error_pct"])
        w.writerows(val)
    counts = {s: sum(1 for r in P if r["scene"] == s) for s in scenes}
    med = {s: {k: round(float(np.median(col([r for r in P if r["scene"] == s], k))), 1)
               for k in ("P", "rec_ms", "replay_core_ms", "enc_core_ms", "rec_enc_drain_ms", "V", "rec_wait_slot_ms",
                         "gpu_ms_p50", "draws", "gpu_mhz_now", "cpu0_mhz_cap", "cpu6_mhz_cap", "cpu0_mhz_now",
                         "cpu6_mhz_now", "enc_passes_ms", "enc_partsubmit_ms", "headroom")} for s in scenes}
    busy = {}
    for s in scenes:
        Q = [r for r in P if r["scene"] == s]
        busy[s] = {"cpu6_7_idle_share": round(float(np.mean(col(Q, "cpu6_mhz_now") <= 1100)), 2),
                   "cpu6_7_at_cap_share": round(float(np.mean(col(Q, "cpu6_mhz_now") == col(Q, "cpu6_mhz_cap"))), 2),
                   "cpu0_5_idle_share": round(float(np.mean(col(Q, "cpu0_mhz_now") <= 1200)), 2),
                   "cpu0_5_at_cap_share": round(float(np.mean(col(Q, "cpu0_mhz_now") == col(Q, "cpu0_mhz_cap"))), 2)}
    json.dump({"model": "period = max(1000/cap, R + E - V, G + c_g); see frame_model.py",
               "play_windows": len(P), "scene_windows": counts, "scene_medians": med, "cluster_use": busy,
               "parameters": params, "derived": derived,
               "validation": [dict(zip(["check", "fitted_on", "tested_on", "n", "bias_ms", "mae_ms", "mape_pct"], v))
                              for v in val if v[2] in ("all play windows", "A_other + E_other", "run-a", "run-e",
                                                       "d1-2330 + d2-1624",
                                                       "A_other + E_other, 1,150-2,900 draws")]},
              (HERE / "frame-model.json").open("w"), indent=1)
    print(json.dumps(params, indent=0)[:3000])
    print(json.dumps(derived, indent=1))
    for v in val:
        print("\t".join(map(str, v)))


if __name__ == "__main__":
    main()

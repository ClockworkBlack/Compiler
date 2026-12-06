"""The thermal model: skin headroom as a function of load and time, and when each thermal status arrives.

    python3 chain-inbox/2026-12-05-predictive-models/thermal_model.py        (from the repository root)

Reads windows.tsv (extract.py), frame-model.json (frame_model.py) and the cool-down readings of
../2026-12-04-fold7-runs/readings.tsv (RR5). Writes, beside this file:
    thermal-model.json       fitted numbers, the clock table against headroom, every check
    thermal-validation.tsv   observed against predicted, check by check
    time-to-status.tsv       start headroom x view x cap -> seconds to status 1, 2 and 3 (bare phone)

Headroom h = (skin - 15) / 30 (the phone's own table, RD1), so 0.01 of headroom is 0.3 C. The model:

    h      = b + x_fast + x_slow
    x_i'   = (share_i * u - x_i) / tau_i          share_fast = phi, share_slow = 1 - phi
    u      = k_gpu * (GPU busy share) * (f / 1200)^gamma + k_cpu * (thread-seconds a second) * (cap / 3532)^gamma
    b      = b_on with the game in front (the title screen's level without its load), b_off screen off

u is a power proxy, not watts: nothing on this phone has measured watts in play (KO4). gamma cannot be told
from one heating run, so the model is fitted for gamma 1, 2 and 3 and the three are kept as an ensemble; a
forecast's range is the ensemble's range widened by the fit's residual.

Forward runs close the loop: the clocks come from the phone's own table of caps against headroom (medians of
the logged windows), the load from the frame model at those clocks, the heat from the load.

No AI, no network, numpy only. Valid for: the bare phone, open on a stand, room 20.6-21.1 C, a start from the
title screen at headroom 0.80 or less. The checks show where it fails (a hot-soaked start).
"""
from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LIGHT, MODERATE, SEVERE = 0.8333, 0.90, 1.00          # RD1: status 1, 2, 3
B_OFF = 0.47                                          # RR6: 15 min unplugged, screen off, room 20.6 C
GAMMAS = (1.0, 2.0, 3.0)
TRANSIENT_WEIGHT = 5.0                                # run A's first 200 s of play, against 1 elsewhere


def nelder_mead(f, x0, iters=5000, tol=1e-11):
    x0 = np.asarray(x0, float)
    n = len(x0)
    S = [x0] + [x0 + np.eye(n)[i] * (0.2 * abs(x0[i]) if x0[i] else 0.05) for i in range(n)]
    F = [f(s) for s in S]
    for _ in range(iters):
        o = np.argsort(F)
        S, F = [S[i] for i in o], [F[i] for i in o]
        if abs(F[-1] - F[0]) < tol:
            break
        c = np.mean(S[:-1], axis=0)
        xr = c + (c - S[-1])
        fr = f(xr)
        if fr < F[0]:
            xe = c + 2 * (c - S[-1])
            fe = f(xe)
            S[-1], F[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < F[-2]:
            S[-1], F[-1] = xr, fr
        else:
            xc = c + 0.5 * (S[-1] - c)
            fc = f(xc)
            if fc < F[-1]:
                S[-1], F[-1] = xc, fc
            else:
                S = [S[0]] + [S[0] + 0.5 * (s - S[0]) for s in S[1:]]
                F = [F[0]] + [f(s) for s in S[1:]]
    i = int(np.argmin(F))
    return S[i], F[i]


# ── data ────────────────────────────────────────────────────────────────────

def load_windows():
    runs = {}
    with (HERE / "windows.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            f = lambda k: float(r[k]) if r[k] != "" else 0.0
            fps = f("fps")
            runs.setdefault(r["run"], []).append({
                "t": f("t_s"), "dt": f("window_s"), "h": f("headroom"), "thermal": int(f("thermal")),
                "gb": min(1.0, f("gpu_ms_p50") * fps / 1000.0),                     # GPU busy share
                "cb": (f("replay_core_ms") + f("enc_core_ms")) * fps / 1000.0,      # the two threads, core-seconds a second
                "f": f("gpu_mhz_now"), "fcap": f("gpu_mhz_cap"), "c0": f("cpu0_mhz_cap"), "c6": f("cpu6_mhz_cap"),
                "draws": f("draws"), "floor": f("floor_pct"), "cap": f("cap_fps"), "w": 1.0})
    return runs


def cooldown():
    """RR5: skin every 30 s after run A stopped (screen off, open, unplugged)."""
    with (HERE.parent / "2026-12-04-fold7-runs" / "readings.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["id"] == "RR5":
                skin = [float(v) for v in re.search(r"readings ([\d./]+) C", r["note"]).group(1).split("/")]
                return [(30.0 * i, (s - 15.0) / 30.0) for i, s in enumerate(skin)]
    raise SystemExit("RR5 not found")


def col(Q, k):
    return np.array([r[k] for r in Q], float)


# ── the model ───────────────────────────────────────────────────────────────

def proxy(Q, th, gamma):
    return th["kg"] * col(Q, "gb") * (col(Q, "f") / 1200.0) ** gamma + \
           th["kc"] * col(Q, "cb") * (col(Q, "c0") / 3532.0) ** gamma


def step(xf, xs, u, dt, th):
    tf_, ts_ = th["phi"] * u, (1 - th["phi"]) * u
    return tf_ + (xf - tf_) * math.exp(-dt / th["tf"]), ts_ + (xs - ts_) * math.exp(-dt / th["ts"])


def simulate(Q, th, gamma, xs0):
    """Open loop: the logged load drives the model. The slow state starts at xs0, the fast at its target."""
    u = proxy(Q, th, gamma)
    xf, xs = th["phi"] * u[0], xs0
    out = np.empty(len(Q))
    for i, r in enumerate(Q):
        xf, xs = step(xf, xs, u[i], r["dt"], th)
        out[i] = th["b"] + xf + xs
    return out, xf, xs


NAMES = ("b", "kg", "kc", "phi", "tf", "ts")


def fit(train, cool, gamma, start):
    """train: {name: windows}. cool: the cool-down readings, joined to the end of run A when it is trained on."""
    keys = list(train)

    def unpack(p):
        return dict(zip(NAMES, p[:6])), p[6:]

    def cost(p):
        th, x0 = unpack(p)
        if not (0 <= th["phi"] <= 1 and 2 <= th["tf"] <= 60 and th["tf"] < th["ts"] <= 3000 and th["kg"] >= 0
                and th["kc"] >= 0):
            return 1e9
        sse, n = 0.0, 0
        for k, name in enumerate(keys):
            sim, xf, xs = simulate(train[name], th, gamma, x0[k])
            e = sim - col(train[name], "h")
            w = col(train[name], "w")
            sse += float((w * e) @ e)
            n += float(w.sum())
            if name == "run-a" and cool:
                # screen off: the load goes, the base falls to b_off; weighted as one window a second of gap
                h_end = sim[-1]
                for t, h in cool[1:]:
                    pf = xf * math.exp(-t / th["tf"])
                    ps = xs * math.exp(-t / th["ts"])
                    pred = B_OFF + (th["b"] - B_OFF) * math.exp(-t / th["ts"]) + pf + ps
                    sse += 6 * (pred - h) ** 2
                    n += 6
                del h_end
        return math.sqrt(sse / n)

    best = None
    for s in start:
        x, v = nelder_mead(cost, s)
        x, v = nelder_mead(cost, x)
        if best is None or v < best[1]:
            best = (x, v)
    th, x0 = unpack(best[0])
    return th, dict(zip(keys, x0)), best[1]


def cool_curve(th, xf, xs, times):
    return [B_OFF + (th["b"] - B_OFF) * math.exp(-t / th["ts"]) + xf * math.exp(-t / th["tf"])
            + xs * math.exp(-t / th["ts"]) for t in times]


# ── the phone's clock table and the frame model, for closed-loop runs ───────

def cap_table(runs):
    """Median caps by headroom, from run A's windows in play: the bare phone only. With the cooler on, the
    clocks stood at their top at headroom 0.85-0.94 (KD14), so the cooled run's caps do not belong here."""
    edges = [0.0, 0.74, 0.80, 0.86, 0.90, 0.94, 0.965, 0.985, 9.0]
    W = [r for r in runs["run-a"] if r["floor"] == 100 and r["draws"] >= 300]
    rows = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        Q = [r for r in W if lo <= r["h"] < hi]
        if Q:
            rows.append({"h_lo": lo, "h_hi": hi, "n": len(Q), "gpu_cap": float(np.median(col(Q, "fcap"))),
                         "cpu0_cap": float(np.median(col(Q, "c0"))), "cpu6_cap": float(np.median(col(Q, "c6")))})
    return rows


def caps_at(table, h):
    for r in table:
        if r["h_lo"] <= h < r["h_hi"]:
            return r
    return table[-1]


def frame(fm, D, f, c6, cap):
    """The frame model's throttled regime (bare phone): period, GPU busy share, thread-seconds a second."""
    p = {k: v["value"] for k, v in fm["parameters"].items()}
    x = c6 / 1958.0
    G = (p["g0"] + p["g1"] * D) * (1200.0 / f) ** p["alpha"]
    R = (p["throttled_r0"] + p["throttled_r1"] * D) * x ** -p["throttled_bR"]
    E = (p["throttled_e0"] + p["throttled_e1"] * D) * x ** -p["throttled_bE"]
    V = (p["throttled_v0"] + p["throttled_v1"] * D) * x ** -p["throttled_bV"]
    P = max(1000.0 / cap, R + E - V, G + p["c_g"])
    return P, min(1.0, G / P), (R + E) / P


def closed_loop(th, gamma, table, fm, h0, D, cap, title_u, seconds=1800):
    """From the title screen's balance at headroom h0 into play. Returns the times of status 1, 2, 3 and h(t)."""
    xf = th["phi"] * title_u
    xs = h0 - th["b"] - xf
    h, out, hit = h0, [], {}
    for t in range(1, seconds + 1):
        c = caps_at(table, h)
        P, gb, cb = frame(fm, D, c["gpu_cap"], c["cpu6_cap"], cap)
        u = th["kg"] * gb * (c["gpu_cap"] / 1200.0) ** gamma + th["kc"] * cb * (c["cpu0_cap"] / 3532.0) ** gamma
        xf, xs = step(xf, xs, u, 1.0, th)
        h = th["b"] + xf + xs
        out.append(h)
        for name, line in (("s1", LIGHT), ("s2", MODERATE), ("s3", SEVERE)):
            if name not in hit and h >= line:
                hit[name] = t
    return hit, out


def load_start(Q):
    """The end of the last quiet window before play: the first window whose two threads use half a core."""
    i = next(i for i, r in enumerate(Q) if r["cb"] >= 0.5)
    return Q[i - 1]["t"]


def first_time(Q, t0, line):
    for r in Q:
        if r["t"] > t0 and r["h"] >= line:
            return r["t"] - t0
    return None


# ── main ────────────────────────────────────────────────────────────────────

def main():
    runs = load_windows()
    cool = cooldown()
    fm = json.load((HERE / "frame-model.json").open())
    table = cap_table(runs)
    A, W = runs["run-a"], runs["warmup"]
    t_load = load_start(A)
    for r in A:                                        # the heating transient is what the forecast is for
        if t_load < r["t"] <= t_load + 200:
            r["w"] = TRANSIENT_WEIGHT
    starts = [[0.68, 0.4, 0.4, 0.10, 9, 250, 0.10, 0.03], [0.66, 0.1, 0.5, 0.2, 15, 400, 0.12, 0.05],
              [0.69, 0.7, 0.3, 0.07, 8, 300, 0.09, 0.02], [0.67, 0.3, 0.6, 0.3, 6, 200, 0.10, 0.03],
              [0.68, 1.0, 0.5, 0.15, 12, 500, 0.10, 0.03], [0.68, 0.2, 0.8, 0.25, 5, 150, 0.10, 0.03]]
    val, models = [], {}

    def add(check, gamma, what, obs, pred, unit):
        val.append([check, gamma, what, obs, pred, unit])

    title = [r for r in A if r["t"] < t_load - 30 and r["t"] > 400]
    for g in GAMMAS:
        th, x0, rmse = fit({"warmup": W, "run-a": A}, cool, g, starts)
        title_u = float(np.median(proxy(title, th, g)))
        simA, xfA, xsA = simulate(A, th, g, x0["run-a"])
        models[g] = {"theta": th, "x0": x0, "rmse": rmse, "title_u": title_u}
        add("fit, in sample: RMS error of headroom, warm-up + run A + cool-down", g, "all", "", round(rmse, 4), "headroom")
        cc = cool_curve(th, xfA, xsA, [t for t, _ in cool])
        add("fit, in sample: cool-down after run A, 180 s", g, "headroom at 180 s", round(cool[-1][1], 3),
            round(cc[-1], 3), "headroom")
        # the plateau the model would reach at run A's held clocks, and at full clocks with no cut
        hold = [r for r in A if r["t"] > 1100 and r["floor"] == 100]
        add("balance at run A's throttled load (minutes 18-41)", g, "headroom", round(float(np.median(col(hold, "h"))), 3),
            round(th["b"] + float(np.median(proxy(hold, th, g))), 3), "headroom")
        first = [r for r in A if t_load < r["t"] <= t_load + 15 and r["floor"] == 100]
        add("balance if nothing cut the clocks (the first 15 s of play, held)", g, "headroom", "",
            round(th["b"] + float(np.max(proxy(first, th, g))), 2), "headroom")

        # closed loop from run A's own start: only h0, the view and the cap are given
        hit, _ = closed_loop(th, g, table, fm, 0.71, 1055, 30, title_u)
        for name, line in (("s1", LIGHT), ("s2", MODERATE), ("s3", SEVERE)):
            add("closed loop from run A's start (0.71, house, cap 30); parameters fitted on run A", g,
                f"seconds to status {name[1]}", round(first_time(A, t_load, line)), hit.get(name, "not reached"), "s")

        # out of sample 1: refit without run A's first 190 s of play, predict that transient
        th2, x02, _ = fit({"warmup": W, "run-a-title": [r for r in A if r["t"] < t_load],
                           "run-a-late": [r for r in A if r["t"] > t_load + 190]}, None, g,
                          [s + [0.3] for s in starts])
        tu2 = float(np.median(proxy(title, th2, g)))
        hit2, _ = closed_loop(th2, g, table, fm, 0.71, 1055, 30, tu2)
        for name, line in (("s1", LIGHT), ("s2", MODERATE), ("s3", SEVERE)):
            add("out of sample: run A's first 190 s of play left out of the fit, then forecast closed loop", g,
                f"seconds to status {name[1]}", round(first_time(A, t_load, line)), hit2.get(name, "not reached"), "s")

        # out of sample 2: the cooled run's first seconds of play (the fast part does not know about the cooler)
        E = runs["run-e"]
        tE = load_start(E)
        h0 = next(r["h"] for r in E if r["t"] >= tE)
        firstE = [r for r in E if tE < r["t"] <= tE + 15]
        uE = proxy(firstE, th, g)
        xf, xs = th["phi"] * title_u, h0 - th["b"] - th["phi"] * title_u
        for r, u in zip(firstE, uE):
            xf, xs = step(xf, xs, u, r["dt"], th)
        add("out of sample: run E (cooler), rise over the first 15 s of play", g, "headroom rise",
            round(firstE[-1]["h"] - h0, 3), round(th["b"] + xf + xs - h0, 3), "headroom")

        # out of sample 3: the 2 Dec hot start (another build, a hot-soaked body)
        Q = runs["d2-1624"]
        u = proxy(Q, th, g)
        xf, xs = th["phi"] * u[0], Q[0]["h"] - th["b"] - th["phi"] * u[0]
        for r, uu in zip(Q[1:], u[1:]):
            xf, xs = step(xf, xs, uu, r["dt"], th)
        add("out of sample: 2 Dec hot start, change over its 67 s (outside the model's range)", g, "headroom change",
            round(Q[-1]["h"] - Q[0]["h"], 3), round(th["b"] + xf + xs - Q[0]["h"], 3), "headroom")

        # out of sample 4: the title screen's fall on 3 Dec when only run A is fitted
        th3, x03, _ = fit({"run-a": A}, cool, g, [s[:7] for s in starts])
        simW, _, _ = simulate(W, th3, g, W[0]["h"] - th3["b"] - th3["phi"] * float(proxy(W[:1], th3, g)[0]))
        add("out of sample: 3 Dec title screen, fall over 410 s, fitted on run A alone", g, "headroom at the end",
            round(W[-1]["h"], 3), round(float(simW[-1]), 3), "headroom")

    # ── forecasts: seconds to status 1 and 2, bare phone, by start and view ──
    # Raw: the ensemble's closed-loop times. Anchored: raw x (run A's measured time / the same member's time
    # for run A's start), the usual correction of a model's known bias by its one measured case.
    # Status 3 is not forecast: the phone holds headroom at 0.98-1.00 there, inside the fit's error.
    obs = {"s1": first_time(A, t_load, LIGHT), "s2": first_time(A, t_load, MODERATE)}
    ref = {g: closed_loop(models[g]["theta"], g, table, fm, 0.71, 1055, 30, models[g]["title_u"])[0] for g in GAMMAS}
    anchor = {g: {k: obs[k] / ref[g][k] for k in obs} for g in GAMMAS}
    views = [("house", 1055, 30), ("porch", 3240, 20), ("porch at 1,740 draws", 1740, 20)]
    grid = []
    resid = max(m["rmse"] for m in models.values())
    fmt = lambda v: "over 1800" if math.isinf(v) else int(round(v))
    for h0 in (0.47, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.78):
        for name, D, cap in views:
            row = [h0, name, D, cap]
            for sname in ("s1", "s2"):
                raw, anch = [], []
                for g in GAMMAS:
                    m = models[g]
                    for dh in (-resid, 0.0, resid):          # the fit's residual, as a shift of the start
                        t = closed_loop(m["theta"], g, table, fm, h0 - dh, D, cap, m["title_u"])[0].get(sname, math.inf)
                        raw.append(t)
                        anch.append(t * anchor[g][sname])
                row += [fmt(float(np.median(raw))), fmt(float(np.median(anch))), fmt(min(anch)), fmt(max(anch))]
            grid.append(row)
    with (HERE / "time-to-status.tsv").open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["start_headroom", "view", "draws", "cap_fps", "s_to_status1_raw", "s_to_status1", "s1_lo", "s1_hi",
                    "s_to_status2_raw", "s_to_status2", "s2_lo", "s2_hi"])
        w.writerows(grid)
    with (HERE / "thermal-validation.tsv").open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["check", "gamma", "quantity", "observed", "predicted", "unit"])
        w.writerows(val)
    json.dump({"model": "h = b + x_fast + x_slow; see thermal_model.py", "b_off": B_OFF,
               "status_lines_headroom": {"1": LIGHT, "2": MODERATE, "3": SEVERE},
               "ensemble": {str(int(g)): {"theta": {k: round(v, 4) for k, v in m["theta"].items()},
                                          "slow_state_at_start": {k: round(v, 4) for k, v in m["x0"].items()},
                                          "rmse_headroom": round(m["rmse"], 4), "title_screen_u": round(m["title_u"], 4)}
                            for g, m in models.items()},
               "anchor_factor": {str(int(g)): {k: round(v, 3) for k, v in anchor[g].items()} for g in GAMMAS},
               "run_a_observed_s": obs, "cap_table": table}, (HERE / "thermal-model.json").open("w"), indent=1)
    for g, m in models.items():
        print(g, {k: round(float(v), 3) for k, v in m["theta"].items()}, round(m["rmse"], 4), round(m["title_u"], 4))
    for v in val:
        print("\t".join(map(str, v)))
    for r in table:
        print(r)
    for r in grid:
        print("\t".join(map(str, r)))


if __name__ == "__main__":
    main()

"""Validation of the hidden universe, v0.2 (carry-and-drop drag; no LLM calls).

Checks, each written to results/validation.json (figures alongside):
  V1 long track : constant-speed law, local boost, remote slowdown and the
                  effort needed to detect it (K = 1,000,000, capped load)
  V2 loop       : round-trip invariance vs a fitted boost patch; time-gap motif
  V3 small array: discreteness of crossing times
  V4 fronts     : collective load transport under a stream of movers
  V5 carry      : how far carried load travels, in cells, vs local load

Usage:  python validate.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from universe import DEFAULTS, Universe

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
KAPPA, GAMMA, ETA, JIT, CARRY = (DEFAULTS[k] for k in ("kappa", "gamma", "eta", "jitter", "carry"))
f = lambda a: (1 + KAPPA * np.asarray(a, float)) ** (-GAMMA)
res = {"constants": DEFAULTS}


def v1():
    K, seg, step, R = 1_000_000, 2000, 100, 400
    stops = list(range(step - 1, seg, step))
    centers = np.array(stops[:-1]) + step / 2
    lumps = {"empty": None, "capped_1000_units": (900, 950, 20), "big_4000_units": (800, 1000, 20)}
    out, base = {}, None
    fig, ax = plt.subplots(figsize=(7, 4))
    for name, lump in lumps.items():
        load = np.zeros(K, np.int64)
        if lump:
            load[lump[0]:lump[1]] = lump[2]
        speeds = []
        for s in range(R):
            u = Universe(K, load, seed=s)
            u.add_mover(0, +1)
            t = np.array([c[0] for c in u.run(seg * 1.6, detectors=stops)["crossings"]])
            speeds.append(step / np.diff(t))
        speeds = np.array(speeds)
        inside = np.array([load[b + 1:b + 1 + step].any() for b in stops[:-1]])
        per_run = speeds[:, ~inside].mean(1)
        S = f(load[:seg]).sum() + (K - seg)
        d = dict(mean_speed_outside=float(per_run.mean()), se=float(per_run.std(ddof=1) / np.sqrt(R)),
                 sd_single_run=float(per_run.std(ddof=1)), remote_slowdown_exact=float(1 - S / K))
        if base is None:
            base = d
        else:
            d["remote_slowdown_measured"] = base["mean_speed_outside"] - d["mean_speed_outside"]
            d["measured_se"] = float(np.hypot(d["se"], base["se"]))
            d["boost_inside_frac"] = float(speeds[:, inside].mean(0).max() - 1)
            # two-sample comparison (with and without lump), full 2000-cell runs each
            d["runs_each_for_3sigma"] = float(2 * (3 * d["sd_single_run"] / d["remote_slowdown_exact"]) ** 2)
        out[name] = d
        ax.plot(centers[~inside], (speeds.mean(0)[~inside] - 1) * 1e5, "o-", ms=3, label=name)
    ax.set(xlabel="cell", ylabel="(speed - 1) x 1e5, outside the lump", title="V1 long track (K = 1,000,000): remote slowdown")
    ax.legend(); fig.tight_layout(); fig.savefig(OUT / "v1_long_track.png", dpi=130); plt.close(fig)
    res["v1_long_track"] = out


def lap_times(K, load, laps, seed, **kw):
    u = Universe(K, load, seed=seed, **kw)
    u.add_mover(0, +1)
    rec = u.run(duration=(laps + 0.5) * K, detectors=[K - 1])
    return np.diff([c[0] for c in rec["crossings"]]), u


def v2():
    K = 200
    rng = np.random.default_rng(0)
    configs = {"empty": np.zeros(K, int)}
    a = np.zeros(K, int); a[40:80] = 20; configs["one_lump"] = a
    a = np.zeros(K, int); a[10:30] = 30; a[120:160] = 10; configs["two_lumps"] = a
    configs["random"] = rng.integers(0, 25, K)
    out = {}
    for name, load in configs.items():
        exact, _ = lap_times(K, load, 3, 0, eta=0.0, jitter=0.0)
        noisy, _ = lap_times(K, load, 30, 1, eta=0.0)
        drag, u = lap_times(K, load, 200, 2)
        patch_T = float(f(load).sum())
        out[name] = dict(T_exact_static=float(exact.mean()), T_static_spread=float(np.ptp(exact)),
                         T_jitter_mean=float(noisy.mean()), T_jitter_sd=float(noisy.std(ddof=1)),
                         T_with_carry_mean=float(drag.mean()), T_with_carry_se=float(drag.std(ddof=1) / np.sqrt(len(drag))),
                         pickups=int(u.n_drag), boost_patch_prediction=patch_T, patch_error_frac=float(patch_T / K - 1))
    u = Universe(K, configs["two_lumps"], seed=3, eta=0.0, jitter=0.0)
    u.add_mover(0, +1); u.add_mover(7, +1)
    rec = u.run(duration=1.2 * K, detectors=[50, 100, 150])
    out["time_gap_motif"] = {}
    for b in (50, 100, 150):
        ts = sorted(c[0] for c in rec["crossings"] if c[2] == b)[:2]
        out["time_gap_motif"][str(b)] = float(abs(ts[1] - ts[0]))
    res["v2_loop"] = out


def v3():
    K = 12
    load = np.array([0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5])
    u = Universe(K, load, seed=4, eta=0.0)
    u.add_mover(0, +1)
    rec = u.run(duration=400 * K, detectors=range(K))
    t = np.array([c[0] for c in rec["crossings"]]); b = np.array([c[2] for c in rec["crossings"]])
    dt, cell = np.diff(t), b[1:]
    levels = {int(a): float(dt[load[cell] == a].mean()) for a in range(6)}
    sd = float(np.mean([dt[load[cell] == a].std(ddof=1) for a in range(6)]))
    gaps = np.abs(np.diff([levels[a] for a in range(6)]))
    u2 = Universe(K, load, seed=5)
    u2.add_mover(0, +1)
    c2 = u2.run(duration=3000 * K, detectors=[K - 1, 0])["crossings"]
    t0 = np.array([c[0] for c in c2 if c[2] == K - 1]); t1 = np.array([c[0] for c in c2 if c[2] == 0])
    n = min(len(t0), len(t1) - 1); cell0 = t1[1:n + 1] - t0[:n]
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
    axs[0].hist(dt, bins=200); axs[0].set(xlabel="single-cell crossing time", ylabel="count", title="V3: static load 0..5, K=12")
    axs[1].plot(cell0, ".", ms=2); axs[1].set(xlabel="lap", ylabel="crossing time of cell 0", title="V3: with carry-and-drop")
    fig.tight_layout(); fig.savefig(OUT / "v3_small_array.png", dpi=130); plt.close(fig)
    res["v3_small_array"] = dict(level_means=levels, within_level_sd=sd, min_level_gap=float(gaps.min()),
                                 gap_over_sd=float(gaps.min() / sd), pickups=int(u2.n_drag))


def v4():
    K, M, T, seeds = 200, 100, 2000.0, 8
    times = [0, 250, 500, 1000, 2000]
    prof = np.zeros((len(times), K)); hops = []; conserved = True
    for s in range(seeds):
        load = np.zeros(K, int); load[50:90] = 4
        u = Universe(K, load, seed=100 + s)
        for m in range(M):
            u.add_mover(m * K // M, +1, frac_done=0.5)
        rec = u.run(T, snapshot_times=times)
        for i, (_, a) in enumerate(rec["snapshots"]):
            prof[i] += a / seeds
        hops += [(d - p) % K for p, d in u.hops]
        conserved &= (u.a.sum() + u.carrying.sum() == 160)
    x = np.arange(K)
    def circ_centroid(p):
        ang = 2 * np.pi * x / K
        return float((np.angle((p * np.exp(1j * ang)).sum()) % (2 * np.pi)) * K / (2 * np.pi))
    fig, ax = plt.subplots(figsize=(7, 4))
    for t_, p in zip(times, prof):
        ax.plot(x, p, label=f"t={t_}")
    ax.set(xlabel="cell", ylabel="mean load (8 seeds)", title="V4: load under a stream of 100 movers (carry-and-drop)")
    ax.legend(); fig.tight_layout(); fig.savefig(OUT / "v4_fronts.png", dpi=130); plt.close(fig)
    res["v4_fronts"] = dict(times=times, centroid=[circ_centroid(p) for p in prof],
                            peak_load=[float(p.max()) for p in prof],
                            cells_holding_90pct=[int((np.cumsum(np.sort(p)[::-1]) < 0.9 * p.sum()).sum() + 1) for p in prof],
                            mean_hop_cells=float(np.mean(hops)), total_load_conserved=bool(conserved))


def v5():
    K = 200
    out = {}
    cases = {"uniform_load_1": np.ones(K, int), "uniform_load_20": np.full(K, 20)}
    lump = np.zeros(K, int); lump[40:120] = 20; lump[120:] = 1; lump[:40] = 1
    cases["lump_20_in_background_1"] = lump
    for name, load in cases.items():
        u = Universe(K, load, seed=7, jitter=0.0)
        for m in range(10):
            u.add_mover(m * 20, +1)
        u.run(60.0)
        w = u.W * f(load) / f(load).sum()
        groups = {"all": lambda p: True}
        if "lump" in name:
            groups = {"picked_inside_lump": lambda p: 45 <= p < 105, "picked_outside_lump": lambda p: 130 <= p < 190}
        for g, cond in groups.items():
            h = [(d - p) % K for p, d in u.hops if cond(p)]
            p0 = 60 if g != "picked_outside_lump" else 150
            out[f"{name}/{g}"] = dict(n=len(h), mean_hop_cells=float(np.mean(h)) if h else None,
                                      predicted_hop_cells=int(np.floor(CARRY / w[p0]) + 1), cell_width=float(w[p0]))
    res["v5_carry_distance"] = out


if __name__ == "__main__":
    for fn in (v1, v2, v3, v4, v5):
        fn(); print(fn.__name__, "done", flush=True)
    (OUT / "validation.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))

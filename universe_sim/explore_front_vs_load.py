"""Exploration: does a heavier lump give a more compact travelling front on the loop?

Compares lumps of load 4 and load 20 (40 cells wide, K=200, 100 same-heading movers)
at matched centroid displacement. Writes results/front_vs_load.json.
Usage: python explore_front_vs_load.py
"""
import json
from pathlib import Path
import numpy as np
from universe import Universe

OUT = Path(__file__).resolve().parent / "results"
K, M, seeds = 200, 100, 3
x = np.arange(K)

def centroid(p):
    return (np.angle((p * np.exp(2j * np.pi * x / K)).sum()) % (2 * np.pi)) * K / (2 * np.pi)

def best_window_frac(p, width=40):
    pp = np.concatenate([p, p[:width]])
    return float(np.convolve(pp, np.ones(width), "valid")[:K].max() / p.sum())

res = {}
for a0, T in ((4, 2000.0), (20, 10000.0)):
    times = list(np.linspace(0, T, 11))
    prof = np.zeros((len(times), K))
    for s in range(seeds):
        load = np.zeros(K, int); load[50:90] = a0
        u = Universe(K, load, seed=200 + s)
        for m in range(M):
            u.add_mover(m * K // M, +1, frac_done=0.5)
        for i, (_, a) in enumerate(u.run(T, snapshot_times=times)["snapshots"]):
            prof[i] += a / seeds
    res[f"load_{a0}"] = [dict(t=float(t), centroid_shift=float((centroid(p) - 69.5) % K),
                              frac_in_best_40_cells=best_window_frac(p)) for t, p in zip(times, prof)]
(OUT / "front_vs_load.json").write_text(json.dumps(res, indent=1))
for k, v in res.items():
    print(k)
    for r in v:
        print(f"  t={r['t']:7.0f}  shift={r['centroid_shift']:6.1f}  frac in best 40 cells={r['frac_in_best_40_cells']:.2f}")

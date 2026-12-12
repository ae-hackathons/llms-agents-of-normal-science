"""Exploratory check (2026-12-11): is the kiv-kiv "group speedup" reported in C/D runs produced by carry-and-drop (P5)?
Simulates a tagged kiv released alone or with 9 others on a 200-station ring with a 120-station block of 60 sarn,
with carry on (eta=0.05) and off (eta=0). Local only. Contains hidden-side constants: never give to agents."""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "universe_sim"))
from universe import Universe
N, A = 200, 60
load = np.zeros(N, dtype=np.int64); load[0:120] = A          # one long loaded block
gates = list(range(0, 60))
def hop_times(m, eta, seeds=60):
    out = []
    for sd in range(seeds):
        u = Universe(N, load.copy(), seed=sd, jitter=0.0, eta=eta)
        for _ in range(m):
            u.add_mover(0, 1)
        rec = u.run(80, detectors=gates, snapshot_times=[], snapshot_cells=np.zeros(0, dtype=np.int64))
        t = {}
        for time, k, b, h in rec["crossings"]:
            if k == 0 and b not in t:
                t[b] = time
        ts = [t[g] for g in gates if g in t]
        out.append(np.diff(ts))
    L = min(len(x) for x in out)
    return np.mean([x[:L] for x in out], axis=0)
for eta in (0.05, 0.0):
    h1, h10 = hop_times(1, eta), hop_times(10, eta)
    L = min(len(h1), len(h10))
    frac = (h10[:L] - h1[:L]) / h1[:L] / 9
    print(f"eta={eta}: per-extra-kiv fractional change per hop, hops 1-5: {np.round(frac[:5]*1e4,2)} e-4; hops 6-40 mean: {frac[5:40].mean()*1e4:.2f} e-4")

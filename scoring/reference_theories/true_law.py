"""Reference theory with the exact principles (hidden side; for validating the scorer only).
Deterministic: no jitter; carry-and-drop simulated in expectation by averaging 200 seeds (20 when no gauges are read)."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "universe_sim"))

def predict(experiment):
    from universe import Universe
    N = experiment["stations"]; a = np.zeros(N, dtype=np.int64)
    for d in experiment.get("sarn", []):
        for s in (range(d["from"], d["to"]) if "from" in d else [d["station"]]):
            a[s] += int(d["amount"])
    runs = []
    n = 200 if experiment["gauges"]["stations"] else 20
    for seed in range(n):
        u = Universe(N, a, seed=1000 + seed, jitter=0.0)
        for k in experiment["kivs"]:
            u.add_mover(k["station"], k["direction"])
        gs = np.array(experiment["gauges"]["stations"], dtype=np.int64)
        runs.append((u.run(experiment["duration"], detectors=experiment["gates"], snapshot_times=experiment["gauges"]["times"], snapshot_cells=gs), gs))
    ev = runs[0][0]["crossings"]
    gauge = []
    if len(runs[0][1]):
        for i, (t, _) in enumerate(runs[0][0]["snapshots"]):
            vals = np.mean([r["snapshots"][i][1] for r, _ in runs], axis=0)
            gauge += [[t, int(s), float(v)] for s, v in zip(runs[0][1], vals)]
    return {"gate_events": [[t, k, b, h] for t, k, b, h in ev], "gauge": gauge}

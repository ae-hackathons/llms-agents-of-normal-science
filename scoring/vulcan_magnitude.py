"""Exploratory (2026-12-11): does carry-and-drop explain the SIZE of the "kiv-kiv interaction" that C-condition
communities reported, not only its onset? Re-simulates the agents' own group-release experiments.

For lab runs in C_meta_seed1 and C_meta_seed2 where 5 or more kivs start at the same station and direction on loaded
stations, it takes kiv 0's first-pass gate times (mean over the run's repeats) and compares them with the true simulator
run on the same request with carrying on (eta = 0.05) and off (eta = 0), averaged over seeds. If carrying explains the
effect, observed minus no-carry should match carry minus no-carry.

Contains hidden-side constants and code: never give to agents. Local only.
Usage: python scoring/vulcan_magnitude.py [--per-run 40] [--seeds 40]
"""
import argparse, collections, glob, json, math, random, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "universe_sim"))
from universe import Universe  # noqa: E402


def first_pass(events, kiv=0):
    t = {}
    for time, k, g, h in events:
        if k == kiv and g not in t:
            t[g] = time
    return t


def simulate(req, N, eta, seeds):
    acc = collections.defaultdict(list)
    rng = np.random.default_rng(12345)
    for sd in range(seeds):
        load = np.zeros(N, dtype=np.int64)
        for it in req["sarn"]:
            whole = math.floor(it["amount"])
            load[it["station"]] = whole + (rng.random() < it["amount"] - whole)
        u = Universe(N, load, seed=sd, jitter=0.0, eta=eta)
        for k in req["kivs"]:
            u.add_mover(k["station"], k["direction"])
        rec = u.run(req["duration"], detectors=req["gates"], snapshot_times=[], snapshot_cells=np.zeros(0, dtype=np.int64))
        for g, t in first_pass(rec["crossings"]).items():
            acc[g].append(t)
    return {g: np.mean(v) for g, v in acc.items() if len(v) == seeds}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-run", type=int, default=40)
    ap.add_argument("--seeds", type=int, default=40)
    a = ap.parse_args()
    rows = []
    for run in ("C_meta_seed1", "C_meta_seed2"):
        insts = json.loads((ROOT / "runs" / run / "lab_state" / "instruments.json").read_text())
        cands = []
        for f in sorted(glob.glob(str(ROOT / "runs" / run / "lab_state" / "public_runs" / "*.json"))):
            d = json.loads(Path(f).read_text()); req = d["request"]
            starts = collections.Counter((k["station"], k["direction"]) for k in req["kivs"])
            if req["sarn"] and starts and max(starts.values()) >= 5 and req["kivs"][0] and starts[(req["kivs"][0]["station"], req["kivs"][0]["direction"])] >= 5:
                cands.append((f, d))
        random.Random(0).shuffle(cands)
        for f, d in cands[:a.per_run]:
            req = d["request"]; N = insts[req["instrument"]]["stations"]
            obs = collections.defaultdict(list)
            for rep in d["repeats"]:
                for g, t in first_pass(rep["gate_events"]).items():
                    obs[g].append(t)
            on, off = simulate(req, N, 0.05, a.seeds), simulate(req, N, 0.0, a.seeds)
            gs = [g for g in obs if g in on and g in off and len(obs[g]) == len(d["repeats"])]
            if not gs:
                continue
            g = max(gs, key=lambda x: off[x])  # the gate kiv 0 reaches last: largest accumulated effect
            m = max(collections.Counter((k["station"], k["direction"]) for k in req["kivs"]).values())
            rows.append(dict(run=run, file=Path(f).name, paper=d.get("paper_id"), instrument=req["instrument"], N=N, m=m,
                             repeats=len(d["repeats"]), gate=g, t_nocarry=off[g], obs_minus_nocarry=float(np.mean(obs[g]) - off[g]),
                             carry_minus_nocarry=float(on[g] - off[g])))
    x = np.array([r["carry_minus_nocarry"] for r in rows]); y = np.array([r["obs_minus_nocarry"] for r in rows])
    slope = float((x @ y) / (x @ x)) if len(x) else None
    corr = float(np.corrcoef(x, y)[0, 1]) if len(x) > 2 else None
    summary = dict(runs_compared=len(rows), slope_obs_on_carry=slope, correlation=corr,
                   median_obs_minus_nocarry=float(np.median(y)) if len(y) else None,
                   median_carry_minus_nocarry=float(np.median(x)) if len(x) else None)
    out = HERE / "results" / "exploratory" / "vulcan_magnitude.json"
    out.write_text(json.dumps(dict(summary=summary, rows=rows), indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()

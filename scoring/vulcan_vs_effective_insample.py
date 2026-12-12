"""Exploratory (2026-12-11), in-sample half of question 3 of the "Vulcan or effective theory?" check.

How well do the communities' FINAL interaction theories (their own theory.py, unchanged) predict the group-release
experiments their community actually ran in generations 4-5 (the data they were fitted to)?
For each such lab run: observed effect = mean over repeats and over the largest release group's kivs of the first-pass
time at the furthest gate all of them reached, minus the true no-carry time (simulator with eta = 0, same request,
averaged over seeds; this removes fractional-deposit rounding and closure exactly). Predicted effect = theory time
minus the theory's own closure baseline sum f(a_i)/mean f (with deposited, possibly fractional, amounts).

Contains hidden-side code: never give to agents. Local only, no API calls.
Usage: ~/.venvs/paradigm_universe/bin/python scoring/vulcan_vs_effective_insample.py [--max-runs 80] [--nsim 16]
Writes scoring/results/exploratory/vulcan_vs_effective/insample.json
"""
import argparse, collections, glob, json, math, random, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "universe_sim"))
sys.path.insert(0, str(HERE))
from universe import Universe  # noqa: E402
from vulcan_vs_effective_oos import load_theory, THEORIES  # noqa: E402

OUT = HERE / "results" / "exploratory" / "vulcan_vs_effective"
COMMUNITY = {"C_meta_seed1": ["C1_final", "C2_final"], "C_meta_seed2": ["C2_final", "C1_final"]}


def first_pass(events):
    t = {}
    for time, k, g, h in events:
        t.setdefault((int(k), int(g)), float(time))
    return t


def nocarry(args):
    req, N, nsim = args
    rng = np.random.default_rng(7)
    acc = collections.defaultdict(list)
    for sd in range(nsim):
        load = np.zeros(N, dtype=np.int64)
        for it in req["sarn"]:
            whole = math.floor(it["amount"])
            load[it["station"]] += whole + (rng.random() < it["amount"] - whole)
        u = Universe(N, load, seed=sd, eta=0.0)
        for k in req["kivs"]:
            u.add_mover(k["station"], k["direction"])
        rec = u.run(req["duration"], detectors=req["gates"], snapshot_times=[], snapshot_cells=np.zeros(0, dtype=np.int64))
        for key, t in first_pass(rec["crossings"]).items():
            acc[key].append(t)
    return {f"{k}|{g}": float(np.mean(v)) for (k, g), v in acc.items()}


def closure(req, N, k, gate):
    a = np.zeros(N)
    for it in req["sarn"]:
        a[it["station"]] += it["amount"]
    w = (1 + 0.03 * a) ** -0.7; w = w / w.mean()
    kv = req["kivs"][k]; x, d, t = kv["station"], kv["direction"], 0.0
    for _ in range(N):
        t += w[x]
        if (x if d > 0 else (x - 1) % N) == gate:
            return t
        x = (x + d) % N
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-runs", type=int, default=80)
    ap.add_argument("--nsim", type=int, default=16)
    a = ap.parse_args()
    theories = {k: load_theory(v) for k, v in THEORIES.items()}
    cases = []
    for run in COMMUNITY:
        insts = json.loads((ROOT / "runs" / run / "lab_state" / "instruments.json").read_text())
        files = []
        for f in sorted(glob.glob(str(ROOT / "runs" / run / "lab_state" / "public_runs" / "*.json"))):
            d = json.loads(Path(f).read_text()); req = d["request"]
            if not (d.get("paper_id") or "").startswith(("G04", "G05")) or not req["sarn"]:
                continue
            st = collections.Counter((k["station"], k["direction"]) for k in req["kivs"])
            if st and max(st.values()) >= 2:
                files.append((f, d))
        random.Random(0).shuffle(files)
        for f, d in files[:a.max_runs]:
            req = d["request"]; N = insts[req["instrument"]]["stations"]
            st = collections.Counter((k["station"], k["direction"]) for k in req["kivs"])
            key = max(st, key=st.get)
            focal = [i for i, k in enumerate(req["kivs"]) if (k["station"], k["direction"]) == key]
            obs = collections.defaultdict(list)
            for rep in d["repeats"]:
                for kk, t in first_pass(rep["gate_events"]).items():
                    obs[kk].append(t)
            full = [g for g in req["gates"] if all(len(obs.get((k, g), [])) == len(d["repeats"]) for k in focal)]
            if not full:
                continue
            cl = {g: closure(req, N, focal[0], g) for g in full}
            gate = max((g for g in full if cl[g] is not None), key=lambda g: cl[g], default=None)
            if gate is None:
                continue
            cases.append(dict(run=run, file=Path(f).name, paper=d.get("paper_id"), instrument=req["instrument"], N=N,
                              m=len(focal), focal=focal, gate=gate, req=req,
                              obs=float(np.mean([np.mean(obs[(k, gate)]) for k in focal])),
                              obs_se=float(np.mean([np.std(obs[(k, gate)]) for k in focal]) / math.sqrt(len(d["repeats"])))))
    with Pool(12) as p:
        base = p.map(nocarry, [(c["req"], c["N"], a.nsim) for c in cases])
    rows = []
    for c, b in zip(cases, base):
        ks = [k for k in c["focal"] if f"{k}|{c['gate']}" in b]
        if not ks:
            continue
        obs_eff = c["obs"] - float(np.mean([b[f"{k}|{c['gate']}"] for k in ks]))
        exp = dict(instrument=c["instrument"], stations=c["N"], **{k: c["req"][k] for k in ("sarn", "kivs", "gates", "gauges", "duration")})
        pred = {}
        for name in COMMUNITY[c["run"]]:
            out = theories[name][0](json.loads(json.dumps(exp)))
            fp = first_pass(out.get("gate_events", []))
            vals = [fp[(k, c["gate"])] - closure(c["req"], c["N"], k, c["gate"]) for k in ks if (k, c["gate"]) in fp]
            pred[name] = float(np.mean(vals)) if vals else None
        rows.append(dict(run=c["run"], file=c["file"], paper=c["paper"], instrument=c["instrument"], N=c["N"], m=c["m"],
                         gate=c["gate"], obs_effect=obs_eff, obs_se=c["obs_se"], pred_effect=pred))
    summary = {}
    for run, names in COMMUNITY.items():
        for name in names:
            R = [r for r in rows if r["run"] == run and r["pred_effect"].get(name) is not None]
            if not R:
                continue
            x = np.array([r["pred_effect"][name] for r in R]); y = np.array([r["obs_effect"] for r in R])
            se = np.array([r["obs_se"] for r in R])
            summary[f"{run}|{name}"] = dict(n=len(R), slope_obs_on_pred=float(x @ y / (x @ x)) if x @ x > 0 else None,
                                            corr=float(np.corrcoef(x, y)[0, 1]) if len(R) > 2 and x.std() > 0 else None,
                                            rms_resid=float(np.sqrt(np.mean((y - x) ** 2))), rms_obs_effect=float(np.sqrt(np.mean(y ** 2))),
                                            median_abs_resid_over_se=float(np.median(np.abs(y - x) / np.maximum(se, 1e-9))))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "insample.json").write_text(json.dumps(dict(nsim=a.nsim, summary=summary, rows=rows), indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()

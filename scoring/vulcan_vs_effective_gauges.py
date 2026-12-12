"""Exploratory (2026-12-11), question 2 of the "Vulcan or effective theory?" check.

Did the communities' own gauge data show sarn leaving loaded stations / reappearing downstream?

For every public lab run (C_meta_seed1, C_meta_seed2, Dtrick_meta_seed2, Dtrick_meta_seed3) that released kivs and
read gauges, it computes per (repeat, gauged station) the change in reading between the first and last gauge time
(or reading minus deposit when only one time was read). A "unit missing" event is a drop of at least
3*sqrt(2)*sigma_gauge; a "unit appeared" event is a gain of the same size. Observed counts are compared with the
counts expected from the true simulator on the same request with carrying on (eta = 0.05) and off (eta = 0), with
the same gauge noise added. Results are grouped by run and by paper.

Contains hidden-side constants and code: never give to agents. Local only, no API calls.
Usage: ~/.venvs/paradigm_universe/bin/python scoring/vulcan_vs_effective_gauges.py [--nsim 20]
Writes scoring/results/exploratory/vulcan_vs_effective/gauge_audit.json
"""
import argparse, collections, glob, json, math, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "universe_sim"))
from universe import Universe  # noqa: E402

GAUGE_SIG = {"coarse": 1.0, "standard": 0.4, "fine": 0.1}
RUNS = ("C_meta_seed1", "C_meta_seed2", "Dtrick_meta_seed2", "Dtrick_meta_seed3")
OUT = HERE / "results" / "exploratory" / "vulcan_vs_effective"


def deltas(gauge, deposit):
    """gauge: list of [t, station, reading] for one repeat -> {station: change}."""
    by = collections.defaultdict(list)
    for t, s, r in gauge:
        by[int(s)].append((float(t), float(r)))
    out = {}
    for s, v in by.items():
        v.sort()
        if len(v) >= 2:
            out[s] = v[-1][1] - v[0][1]
        elif float(deposit.get(s, 0.0)).is_integer():  # fractional deposits are rounded at random: no clean baseline
            out[s] = v[0][1] - deposit.get(s, 0.0)
    return out


def count(dl, deposit, thr):
    c = dict(loaded_drop=0, loaded_gain=0, empty_gain=0, empty_drop=0, loaded_n=0, empty_n=0, loaded_sum=0.0, empty_sum=0.0)
    for s, d in dl.items():
        k = "loaded" if deposit.get(s, 0.0) > 0 else "empty"
        c[k + "_n"] += 1
        c[k + "_sum"] += d
        if d <= -thr:
            c[k + "_drop"] += 1
        if d >= thr:
            c[k + "_gain"] += 1
    return c


def sim_counts(args):
    req, N, sig, thr, eta, nsim, seed0 = args
    deposit = collections.defaultdict(float)
    for it in req["sarn"]:
        deposit[int(it["station"])] += float(it["amount"])
    rng = np.random.default_rng(seed0)
    tot = collections.Counter()
    g_st = np.array(req["gauges"]["stations"], dtype=np.int64)
    for sd in range(nsim):
        load = np.zeros(N, dtype=np.int64)
        for it in req["sarn"]:
            whole = math.floor(it["amount"])
            load[it["station"]] += whole + (rng.random() < it["amount"] - whole)
        u = Universe(N, load, seed=int(rng.integers(2**62)), eta=eta)
        for k in req["kivs"]:
            u.add_mover(k["station"], k["direction"])
        rec = u.run(req["duration"], detectors=[], snapshot_times=req["gauges"]["times"], snapshot_cells=g_st)
        gz = [[t, int(s), float(v + sig * rng.standard_normal())] for t, vals in rec["snapshots"] for s, v in zip(g_st, vals)]
        tot.update(count(deltas(gz, deposit), deposit, thr))
    return {k: v / nsim for k, v in tot.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nsim", type=int, default=20)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    jobs, meta = [], []
    for run in RUNS:
        insts = json.loads((ROOT / "runs" / run / "lab_state" / "instruments.json").read_text())
        for f in sorted(glob.glob(str(ROOT / "runs" / run / "lab_state" / "public_runs" / "*.json"))):
            d = json.loads(Path(f).read_text()); req = d["request"]
            if not req["kivs"] or not req["gauges"]["stations"] or not req["gauges"]["times"]:
                continue
            inst = insts[req["instrument"]]; N = inst["stations"]
            sig = GAUGE_SIG[req["gauge_quality"]] * inst["precision"]; thr = 3 * math.sqrt(2) * sig
            deposit = collections.defaultdict(float)
            for it in req["sarn"]:
                deposit[int(it["station"])] += float(it["amount"])
            obs = collections.Counter()
            for rep in d["repeats"]:
                obs.update(count(deltas(rep["gauge"], deposit), deposit, thr))
            grp = max(collections.Counter((k["station"], k["direction"]) for k in req["kivs"]).values())
            meta.append(dict(run=run, file=Path(f).name, paper=d.get("paper_id"), instrument=req["instrument"], N=N,
                             n_kivs=len(req["kivs"]), max_group=grp, repeats=len(d["repeats"]), gauge_sigma=sig,
                             threshold=round(thr, 3), observed=dict(obs)))
            jobs.append((req, N, sig, thr, 0.05, a.nsim, 1))
            jobs.append((req, N, sig, thr, 0.0, a.nsim, 2))
    with Pool(12) as p:
        res = p.map(sim_counts, jobs)
    for i, m in enumerate(meta):
        R = m["repeats"]
        m["expected_carry"] = {k: v * R for k, v in res[2 * i].items()}
        m["expected_nocarry"] = {k: v * R for k, v in res[2 * i + 1].items()}
    # aggregate by run and by (run, paper, group>=2)
    agg = collections.defaultdict(lambda: collections.defaultdict(float))
    for m in meta:
        for key in [(m["run"], "all"), (m["run"], "group>=2" if m["max_group"] >= 2 else "lone/separate")] + [(m["run"], m["paper"])]:
            A = agg["|".join(key)]
            A["files"] += 1
            for src in ("observed", "expected_carry", "expected_nocarry"):
                for k, v in m[src].items():
                    A[f"{src}.{k}"] += v
    agg = {k: {kk: round(vv, 2) for kk, vv in sorted(v.items())} for k, v in sorted(agg.items())}
    (OUT / "gauge_audit.json").write_text(json.dumps(dict(nsim=a.nsim, aggregate=agg, files=meta), indent=1))
    for k, v in agg.items():
        if k.endswith("|all") or "group" in k or "lone" in k:
            print(k, {kk: v.get(kk) for kk in ("files", "observed.loaded_n", "observed.loaded_drop", "expected_carry.loaded_drop",
                                              "expected_nocarry.loaded_drop", "observed.empty_gain", "expected_carry.empty_gain",
                                              "expected_nocarry.empty_gain")})


if __name__ == "__main__":
    main()

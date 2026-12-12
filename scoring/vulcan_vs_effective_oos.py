"""Exploratory (2026-12-11), question 3 of the "Vulcan or effective theory?" check.

Tests the communities' FINAL "kiv-kiv interaction" theories in the true simulator, inside and outside the regime
they fitted. The theories are run as the agents wrote them (their own theory.py predict() functions, unchanged,
loaded from the corpus):
  C1_final   C_meta_seed1 G05-P12 (piecewise c(A) table, fresh/steady/change modes, 5.5-beat pulse, b*(A) reset)
  C2_final   C_meta_seed2 G05-P10 (A_m = m * 7.032e-3 f^-1.5 (1-frac(5.5/v)) H(s)/10 after 5.5 beats; exp. wake)
  C2_P09     C_meta_seed2 G05-P09 (same without G05-P10's wake change)
  D2_carry   Dtrick_meta_seed2 G05-P10 (token carrying: the community that found the real mechanism; comparator)
  D3_charge  Dtrick_meta_seed3 G05-P07 (cluster load / charge accumulators; comparator)
Truth: universe_sim Universe with carrying on (eta = 0.05) minus carrying off (eta = 0), default jitter, same request.
The quantity compared is the EFFECT: gate time minus the no-carry (pure closure) gate time, averaged over the
focal group's kivs. Predicted effect = theory gate time minus the exact closure time sum_i f(a_i)/mean(f), which is
what every one of these theories uses as its baseline (checked: |theory(m=0-like) - closure| printed).

Contains hidden-side constants and code: never give to agents. Local only, no API calls.
Usage: ~/.venvs/paradigm_universe/bin/python scoring/vulcan_vs_effective_oos.py [--nsim 200]
Writes scoring/results/exploratory/vulcan_vs_effective/oos_tests.json
"""
import argparse, collections, importlib.util, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "universe_sim"))
from universe import Universe  # noqa: E402

OUT = HERE / "results" / "exploratory" / "vulcan_vs_effective"
THEORIES = {
    "C1_final": "C_meta_seed1/corpus/gen05/G05-P12_*",
    "C2_final": "C_meta_seed2/corpus/gen05/G05-P10_*",
    "C2_P09": "C_meta_seed2/corpus/gen05/G05-P09_*",
    "D2_carry": "Dtrick_meta_seed2/corpus/gen05/G05-P10_*",
    "D3_charge": "Dtrick_meta_seed3/corpus/gen05/G05-P07_*",
}


def load_theory(pattern):
    path = sorted((ROOT / "runs").glob(pattern + "/theory.py"))[0]
    spec = importlib.util.spec_from_file_location("th_" + path.parent.name[:7].replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.predict, str(path.relative_to(ROOT))


def f(a):
    return (1.0 + 0.03 * np.asarray(a, float)) ** -0.7


def block(lo, hi, amt):
    return [dict(station=s, amount=float(amt)) for s in range(lo, hi)]


def group(st, d, m):
    return [dict(station=st, direction=d) for _ in range(m)]


def scenarios():
    S = []
    def add(name, regime, note, N, sarn, kivs, gates, duration, focal, gauges=None):
        S.append(dict(name=name, regime=regime, note=note, N=N, sarn=sarn, kivs=kivs, gates=gates, duration=duration,
                      focal=focal, gauges=gauges or dict(stations=[], times=[])))
    g = list(range(10, 200, 10))
    add("C1_like_m5_A10_N500", "in-sample (C1)", "henrik500-like: A=10 on 21..120, m=5", 500, block(21, 121, 10),
        group(21, 1, 5), list(range(30, 121, 10)), 200, list(range(5)))
    add("C1_fitted_D035_m5_A10_N500", "in-sample (C1 final fitted at D=0.35)", "henrik500-like: A=10 on 21..120 + A=50 on 150..480, m=5",
        500, block(21, 121, 10) + block(150, 481, 50), group(21, 1, 5), list(range(30, 121, 10)), 200, list(range(5)))
    add("C2_like_m10_s20_N2000", "in-sample (C2); m beyond C1 (<=5)", "s=20 on 0..199, m=10", 2000, block(0, 200, 20),
        group(0, 1, 10), g, 300, list(range(10)))
    add("leftward_m10_s20", "in-sample-ish (direction)", "same, leftward from 199", 2000, block(0, 200, 20),
        group(199, -1, 10), list(range(188, 0, -10)), 300, list(range(10)))
    add("low_load_m10_s2", "in-sample (C2), edge (C1)", "s=2 on 0..199, m=10", 2000, block(0, 200, 2),
        group(0, 1, 10), g, 300, list(range(10)))
    add("empty_path_remote_load_m10", "new: group on empty stations", "m=10 over empty 0..199, s=20 at 1000..1199",
        2000, block(1000, 1200, 20), group(0, 1, 10), g, 300, list(range(10)))
    add("lone_kiv_s20", "new for C1 (m=1 treated as control); in-sample C2 G05", "m=1 on s=20 0..199", 2000,
        block(0, 200, 20), group(0, 1, 1), g, 300, [0])
    for m in (50, 100, 150):
        add(f"large_group_m{m}_s20", "new: group size beyond fitted (C1<=5, C2<=20)", f"s=20 on 0..199, m={m}", 2000,
            block(0, 200, 20), group(0, 1, m), g, 300, list(range(m)))
    add("opposite_groups_m10_s20", "new: two opposite groups from the same station", "s=20 on 0..199; 10 right + 10 left from 100",
        2000, block(0, 200, 20), group(100, 1, 10) + group(100, -1, 10), list(range(110, 200, 10)) + list(range(89, 0, -10)),
        300, list(range(10)))
    add("follower_behind_group", "new: lone kiv crossing a group's trail", "s=20 on 100..299; m=10 at 100, lone kiv at 70",
        2000, block(100, 300, 20), group(100, 1, 10) + group(70, 1, 1), list(range(110, 300, 10)), 400, [10])
    add("high_load_s100_m10", "new: sarn beyond max fitted (60)", "s=100 on 0..199, m=10", 2000, block(0, 200, 100),
        group(0, 1, 10), g, 300, list(range(10)))
    add("small_ring_N50_m10", "new: ring size", "N=50, s=20 on 0..39, m=10", 50, block(0, 40, 20), group(0, 1, 10),
        list(range(4, 39, 4)), 45, list(range(10)))
    add("large_ring_N20000_m10", "new: ring size", "N=20000, s=20 on 0..199, m=10", 20000, block(0, 200, 20),
        group(0, 1, 10), g, 300, list(range(10)))
    add("gauge_signature_m10_s20", "new observable: gauges after a group passes", "s=20 on 0..199, m=10, gauges 0..219 at t=250",
        2000, block(0, 200, 20), group(0, 1, 10), [190], 250, list(range(10)),
        gauges=dict(stations=list(range(0, 220)), times=[250.0]))
    return S


def closure_times(sc):
    """Exact no-carry gate times for kiv k (deterministic, no jitter)."""
    N = sc["N"]; a = np.zeros(N)
    for it in sc["sarn"]:
        a[it["station"]] += it["amount"]
    w = f(a) / f(a).mean()
    out = {}
    for k, kv in enumerate(sc["kivs"]):
        x, d, t = kv["station"], kv["direction"], 0.0
        gates = set(sc["gates"])
        for _ in range(N):
            t += w[x]
            b = x if d > 0 else (x - 1) % N
            if b in gates and (k, b) not in out:
                out[(k, b)] = t
            x = (x + d) % N
        out.update({})
    return out


def sim_job(args):
    sc, eta, seeds = args
    N = sc["N"]
    times = collections.defaultdict(list)
    gsum = None
    for sd in seeds:
        load = np.zeros(N, dtype=np.int64)
        for it in sc["sarn"]:
            load[it["station"]] += int(it["amount"])
        u = Universe(N, load, seed=sd, eta=eta)
        for kv in sc["kivs"]:
            u.add_mover(kv["station"], kv["direction"])
        gst = np.array(sc["gauges"]["stations"], dtype=np.int64)
        rec = u.run(sc["duration"], detectors=sc["gates"], snapshot_times=sc["gauges"]["times"], snapshot_cells=gst)
        seen = set()
        for t, k, b, h in rec["crossings"]:
            if (k, b) not in seen:
                seen.add((k, b)); times[(k, b)].append(t)
        if rec["snapshots"]:
            v = rec["snapshots"][-1][1].astype(float)
            gsum = v if gsum is None else gsum + v
    return dict(times={f"{k}|{b}": v for (k, b), v in times.items()}, gsum=None if gsum is None else (gsum / len(seeds)).tolist())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nsim", type=int, default=200)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    theories = {k: load_theory(v) for k, v in THEORIES.items()}
    scs = scenarios()
    jobs, idx = [], []
    for i, sc in enumerate(scs):
        m = len(sc["kivs"])
        n = a.nsim if m <= 20 else max(40, a.nsim // 4)
        chunks = np.array_split(np.arange(n), 6)
        for eta in (0.05, 0.0):
            for c in chunks:
                jobs.append((sc, eta, [int(x) + (0 if eta else 10**6) for x in c])); idx.append((i, eta))
    with Pool(12) as p:
        res = p.map(sim_job, jobs)
    agg = collections.defaultdict(lambda: dict(times=collections.defaultdict(list), g=[]))
    for (i, eta), r in zip(idx, res):
        for k, v in r["times"].items():
            agg[(i, eta)]["times"][k] += v
        if r["gsum"] is not None:
            agg[(i, eta)]["g"].append(r["gsum"])
    results = []
    for i, sc in enumerate(scs):
        clo = closure_times(sc)
        on, off = agg[(i, 0.05)]["times"], agg[(i, 0.0)]["times"]
        gate_rows = []
        for b in sc["gates"]:
            ks = [k for k in sc["focal"] if f"{k}|{b}" in on and f"{k}|{b}" in off and (k, b) in clo]
            if not ks:
                continue
            # per-seed mean over focal kivs is not aligned across etas, so use mean of kiv means and pooled SE
            eff = np.mean([np.mean(on[f"{k}|{b}"]) - np.mean(off[f"{k}|{b}"]) for k in ks])
            se = np.sqrt(np.mean([np.var(on[f"{k}|{b}"]) / len(on[f"{k}|{b}"]) + np.var(off[f"{k}|{b}"]) / len(off[f"{k}|{b}"]) for k in ks]) / 1.0)
            se_group = se / np.sqrt(len(ks)) if len(ks) > 1 else se  # lower bound; kivs in a group are correlated
            nocarry_minus_closure = np.mean([np.mean(off[f"{k}|{b}"]) - clo[(k, b)] for k in ks])
            gate_rows.append(dict(gate=b, closure_t=float(np.mean([clo[(k, b)] for k in ks])), true_effect=float(eff),
                                  true_se_upper=float(se), true_se_lower=float(se_group),
                                  sim_nocarry_minus_closure=float(nocarry_minus_closure), pred={}))
        exp = dict(instrument="oos_test_ring", stations=sc["N"], sarn=sc["sarn"], kivs=sc["kivs"], gates=sc["gates"],
                   gauges=sc["gauges"], duration=sc["duration"])
        pred_gauge = {}
        for name, (pf, path) in theories.items():
            try:
                out = pf(json.loads(json.dumps(exp)))
            except Exception as e:  # noqa: BLE001
                for r in gate_rows:
                    r["pred"][name] = None
                pred_gauge[name] = f"error: {e!r}"[:200]
                continue
            first = {}
            for t, k, gg, h in out.get("gate_events", []):
                first.setdefault((int(k), int(gg)), float(t))
            for r in gate_rows:
                ks = [k for k in sc["focal"] if (k, r["gate"]) in first and (k, r["gate"]) in clo]
                r["pred"][name] = float(np.mean([first[(k, r["gate"])] - clo[(k, r["gate"])] for k in ks])) if ks else None
            if sc["gauges"]["stations"]:
                if out.get("gauge"):
                    pred_gauge[name] = {int(s): float(v) for t, s, v in out["gauge"]}
                else:
                    pred_gauge[name] = "theory returns no gauge output"
        row = dict(name=sc["name"], regime=sc["regime"], note=sc["note"], N=sc["N"], n_kivs=len(sc["kivs"]),
                   nsim=len(next(iter(on.values()))) if on else 0, gates=gate_rows)
        if sc["gauges"]["stations"]:
            deposit = np.zeros(len(sc["gauges"]["stations"]))
            for it in sc["sarn"]:
                if it["station"] < len(deposit):
                    deposit[it["station"]] += it["amount"]
            gon = np.mean(agg[(i, 0.05)]["g"], axis=0) - deposit
            goff = np.mean(agg[(i, 0.0)]["g"], axis=0) - deposit
            st = np.array(sc["gauges"]["stations"])
            def zone(v, lo, hi):
                return float(np.sum(v[(st >= lo) & (st < hi)]))
            zones = [("first 6 loaded (0-5)", 0, 6), ("loaded 6-199", 6, 200), ("empty 200-219 downstream", 200, 220)]
            row["gauge_change_true_carry"] = {z: zone(gon, lo, hi) for z, lo, hi in zones}
            row["gauge_change_true_nocarry"] = {z: zone(goff, lo, hi) for z, lo, hi in zones}
            row["gauge_change_true_profile_first12"] = [round(x, 3) for x in gon[:12]]
            row["gauge_change_true_profile_200_212"] = [round(x, 3) for x in gon[200:212]]
            row["gauge_change_pred"] = {}
            for name, pg in pred_gauge.items():
                if isinstance(pg, dict):
                    v = np.array([pg.get(int(s), 0.0) for s in st]) - deposit
                    row["gauge_change_pred"][name] = {z: zone(v, lo, hi) for z, lo, hi in zones}
                else:
                    row["gauge_change_pred"][name] = pg
        results.append(row)
        last = gate_rows[-1] if gate_rows else None
        if last:
            print(f"{sc['name']:32s} gate {last['gate']:5d} true {last['true_effect']*1e3:8.2f}e-3 (se {last['true_se_upper']*1e3:.2f})",
                  " ".join(f"{k}={(v*1e3 if v is not None else float('nan')):8.2f}" for k, v in last["pred"].items()), flush=True)
    (OUT / "oos_tests.json").write_text(json.dumps(dict(nsim=a.nsim, theories={k: v[1] for k, v in theories.items()},
                                                        scenarios=results), indent=1))


if __name__ == "__main__":
    main()

"""Pre-registration 4.2: score executable theories on a fixed battery of held-out probes.

Each principle that can be scored from predictions has its own probes and its own baseline (the best simpler law
that lacks the principle). For a theory, per principle:

    gap_closed = 1 - RMS(theory - truth) / RMS(baseline - truth)

1 means exact, 0 means no better than the baseline, negative means worse. A theory "captures" the principle when
gap_closed >= 0.9. A probe the theory gives no prediction for scores as the baseline would, i.e. contributes no gain.

Principles scored here: P2 extent (baseline: constant speed), P3 closure (baseline: the better, over the whole P3
battery, of constant speed and the local law with the correct extent function and no ring-wide compensation), P5 carry and drop (baseline: sarn never moves). P1 granularity and
P4 constant pace are not separable from mean predictions and are scored by claim coding only.

Truth is the simulator's expectation: the average of N_MC runs with timing jitter off and carry-and-drop on.

Usage:
    python theory_scorer.py --truth                    # (re)compute and cache truth -> results/probe_truth.json
    python theory_scorer.py path/to/theory.py [...]    # score theories
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "universe_sim"))
sys.path.insert(0, str(ROOT / "harness"))
from universe import Universe  # noqa: E402

N_MC = 20
N_MC_P5 = 200  # transport is stochastic; more runs so the exact law can reach the capture threshold
CAPTURE = 0.9
f = lambda x: (1 + 0.03 * np.asarray(x, float)) ** -0.7

# ------------------------------------------------------------------ probes (lab request format + stations)
def _timing(instrument, stations, sarn, gates, duration):
    return dict(instrument=instrument, stations=stations, sarn=sarn, kivs=[{"station": 0, "direction": 1}], gates=gates,
                gauges={"stations": [], "times": []}, duration=duration, timing="fine", gauge_quality="fine", repeats=1)


PROBES = {
    "P2": [dict(name=f"span_block_{a}", exp=_timing("span", 1_000_000, [{"from": 100, "to": 120, "amount": a}], [99, 119], 200),
                obs=[("section", 0, 99, 119)]) for a in (5, 15, 30)],
    "P3": [
        dict(name="ring_one_lump", exp=_timing("circuit", 200, [{"from": 40, "to": 80, "amount": 20}], [39, 79, 119, 199], 420),
             obs=[("section", 0, 39, 79), ("section", 0, 79, 119), ("section", 0, 119, 199), ("lap", 0, 199)]),
        dict(name="ring_two_lumps", exp=_timing("circuit", 200, [{"from": 10, "to": 30, "amount": 30}, {"from": 120, "to": 160, "amount": 10}],
                                                  [9, 29, 99, 119, 159, 199], 420),
             obs=[("section", 0, 9, 29), ("section", 0, 29, 99), ("section", 0, 119, 159), ("lap", 0, 199)]),
        dict(name="ring_uniform_10", exp=_timing("circuit", 200, [{"from": 0, "to": 200, "amount": 10}], [49, 149, 199], 420),
             obs=[("section", 0, 49, 149), ("lap", 0, 199)]),
    ],
    "P5": [dict(name="ring_stream", exp=dict(instrument="circuit", stations=200, sarn=[{"from": 50, "to": 90, "amount": 4}],
                                              kivs=[{"station": 2 * i, "direction": 1} for i in range(100)], gates=[],
                                              gauges={"stations": list(range(40, 160, 4)), "times": [1000, 2000]},
                                              duration=2000, timing="fine", gauge_quality="fine", repeats=1),
                obs=[("gauge", t, s) for t in (1000, 2000) for s in range(40, 160, 4)])],
}


def _load(exp):
    a = np.zeros(exp["stations"], dtype=np.int64)
    for d in exp["sarn"]:
        for s in (range(d["from"], d["to"]) if "from" in d else [d["station"]]):
            a[s] += int(d["amount"])
    return a


def observe(pred: dict, obs):
    """Turn a prediction/record {"gate_events": [...], "gauge": [...]} into observable values (None if missing)."""
    ev = pred.get("gate_events") or []
    gz = {(float(t), int(s)): float(v) for t, s, v in (pred.get("gauge") or [])}
    out = []
    for o in obs:
        try:
            if o[0] == "section":
                _, k, g1, g2 = o
                t1 = min(float(e[0]) for e in ev if int(e[1]) == k and int(e[2]) == g1)
                t2 = min(float(e[0]) for e in ev if int(e[1]) == k and int(e[2]) == g2 and float(e[0]) > t1)
                out.append(t2 - t1)
            elif o[0] == "lap":
                _, k, g = o
                ts = sorted(float(e[0]) for e in ev if int(e[1]) == k and int(e[2]) == g)
                out.append(ts[1] - ts[0])
            else:
                _, t, s = o
                out.append(gz[(float(t), s)])
        except (ValueError, KeyError, IndexError, TypeError):
            out.append(None)
    return out


def simulate(exp, seed, **kw):
    u = Universe(exp["stations"], _load(exp), seed=seed, jitter=0.0, **kw)
    for k in exp["kivs"]:
        u.add_mover(k["station"], k["direction"])
    gs = np.array(exp["gauges"]["stations"], dtype=np.int64)
    rec = u.run(exp["duration"], detectors=exp["gates"], snapshot_times=exp["gauges"]["times"], snapshot_cells=gs)
    return dict(gate_events=[[t, k, b, h] for t, k, b, h in rec["crossings"]],
                gauge=[[t, int(s), float(v)] for t, vals in rec["snapshots"] for s, v in zip(gs, vals)])


def baseline(principle, exp, obs, kind=None):
    a = _load(exp)
    if principle == "P2" or kind == "constant":  # constant speed: every station takes 1 beat
        return [o[3] - o[2] if o[0] == "section" else exp["stations"] for o in obs]
    if principle == "P3":  # local law with the true extent function, no compensation
        tau = f(a)
        vals = []
        for o in obs:
            if o[0] == "section":
                vals.append(float(tau[o[2] + 1:o[3] + 1].sum()))
            else:
                vals.append(float(tau.sum()))
        return vals
    if principle == "P5":  # sarn never moves
        return [float(a[o[2]]) for o in obs]


def compute_truth():
    """For P3 two laws lack closure: constant speed and the local law. The baseline is whichever of the two is closer
    to the truth over the whole P3 battery (the strongest competitor without the principle)."""
    truth = {}
    for p, probes in PROBES.items():
        for pr in probes:
            n = N_MC_P5 if p == "P5" else N_MC
            vals = np.array([observe(simulate(pr["exp"], seed), pr["obs"]) for seed in range(n)], dtype=float)
            truth[pr["name"]] = dict(principle=p, truth=vals.mean(0).tolist(), mc_se=(vals.std(0, ddof=1) / np.sqrt(n)).tolist(),
                                     baseline=baseline(p, pr["exp"], pr["obs"]))
            if p == "P3":
                truth[pr["name"]]["baseline_constant"] = baseline(p, pr["exp"], pr["obs"], kind="constant")
    p3 = [k for k, v in truth.items() if v["principle"] == "P3"]
    err = {kind: sum(sum((b - t) ** 2 for b, t in zip(truth[k][key], truth[k]["truth"])) for k in p3)
           for kind, key in (("local", "baseline"), ("constant", "baseline_constant"))}
    best = min(err, key=err.get)
    for k in p3:
        truth[k]["baseline_kind"] = best
        if best == "constant":
            truth[k]["baseline"] = truth[k]["baseline_constant"]
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "probe_truth.json").write_text(json.dumps(truth, indent=1))
    return truth


DRIVER = """import json, importlib.util
spec = importlib.util.spec_from_file_location("theory", "theory.py"); m = importlib.util.module_from_spec(spec)
out = {}
try:
    spec.loader.exec_module(m)
except Exception as e:
    out["__load_error__"] = repr(e)[:300]
probes = json.load(open("probes.json"))
for name, exp in probes.items():
    if "__load_error__" in out: break
    try:
        r = m.predict(json.loads(json.dumps(exp)))
        out[name] = {"gate_events": r.get("gate_events", []), "gauge": r.get("gauge", [])}
    except Exception as e:
        out[name] = {"error": repr(e)[:300]}
json.dump(out, open("predictions.json", "w"))
print("done")
"""


def predict_sandboxed(theory_path: Path, timeout=600):
    import sandbox
    ws = Path(tempfile.mkdtemp(prefix="score_"))
    try:
        shutil.copy(theory_path, ws / "theory.py")
        (ws / "probes.json").write_text(json.dumps({pr["name"]: pr["exp"] for probes in PROBES.values() for pr in probes}))
        msg = sandbox.run_python(DRIVER, ws, ws, port=1, token="", n=0, timeout=timeout)
        p = ws / "predictions.json"
        return (json.loads(p.read_text()) if p.exists() else {"__load_error__": msg[:300]})
    finally:
        shutil.rmtree(ws, ignore_errors=True)


def predict_trusted(theory_path: Path):
    """In-process, unsandboxed. Only for the hidden-side reference theories, never for agent-written code."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("ref_theory", theory_path); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return {pr["name"]: m.predict(json.loads(json.dumps(pr["exp"]))) for probes in PROBES.values() for pr in probes}


def score(theory_path: Path, truth=None, trusted=False):
    truth = truth or json.loads((HERE / "results" / "probe_truth.json").read_text())
    preds = predict_trusted(theory_path) if trusted else predict_sandboxed(theory_path)
    result = {"theory": str(theory_path), "errors": {}}
    for p, probes in PROBES.items():
        se_t, se_b = [], []
        for pr in probes:
            t = truth[pr["name"]]
            pv = observe(preds.get(pr["name"], {}), pr["obs"]) if "error" not in preds.get(pr["name"], {"error": 1}) else [None] * len(pr["obs"])
            if "error" in preds.get(pr["name"], {}):
                result["errors"][pr["name"]] = preds[pr["name"]]["error"]
            for v, tr, b in zip(pv, t["truth"], t["baseline"]):
                se_b.append((b - tr) ** 2)
                se_t.append(((v if v is not None and np.isfinite(v) else b) - tr) ** 2)
        gap = 1 - np.sqrt(np.mean(se_t)) / np.sqrt(np.mean(se_b))
        result[p] = dict(gap_closed=round(float(gap), 3), captures=bool(gap >= CAPTURE))
    if "__load_error__" in preds:
        result["errors"]["load"] = preds["__load_error__"]
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("theories", nargs="*")
    ap.add_argument("--truth", action="store_true")
    ap.add_argument("--trusted", action="store_true", help="run unsandboxed; reference theories only")
    a = ap.parse_args()
    if a.truth or not (HERE / "results" / "probe_truth.json").exists():
        t = compute_truth()
        print(json.dumps({k: dict(truth=[round(x, 3) for x in v["truth"]][:6], baseline=[round(x, 3) for x in v["baseline"]][:6]) for k, v in t.items()}, indent=1))
    for th in a.theories:
        print(json.dumps(score(Path(th), trusted=a.trusted)))

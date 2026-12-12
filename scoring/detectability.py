"""Pre-registration item 8.2: can one paper afford an experiment that reveals each principle?

For each principle and each condition (A: span, circuit, cluster at start; B: span only) this runs a concrete
experiment through the real lab service logic (same noise, limits and prices agents face), computes a detection
statistic, and records the credits it costs, including any instrument build in condition B.
A principle counts as detectable if the statistic reaches 3 sigma within one paper's 2,000 credits.

Usage: python detectability.py  -> results/detectability.json
"""
import json, math, sys, tempfile
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "experiment_service"))
from server import Lab  # noqa: E402

BUDGET = 2000.0
OUT = HERE / "results"; OUT.mkdir(exist_ok=True)


def fresh(condition):
    lab = Lab(Path(tempfile.mkdtemp(prefix="detect_")), ["span", "circuit", "cluster"] if condition == "A" else ["span"])
    lab.grant("tok", BUDGET, "DETECT")
    return lab


def spent(lab):
    return round(BUDGET - lab.ledger["tok"]["credits"], 2)


def events(rep, kiv=0):
    return [(t, g) for t, k, g, h in rep["gate_events"] if k == kiv]


def build_ring(lab, name, n, **kw):
    spec = dict(name=name, stations=n, window=None, max_sarn_total=kw.get("sarn_total", 2000), max_sarn_per_station=40,
                max_kivs=kw.get("kivs", 10), max_gates=20, max_duration=kw.get("duration", 5000), precision=1.0, token="tok")
    r = lab.propose(spec)
    assert "built" in r, r
    return r["cost"]


def p1_granularity(cond):
    """Deposit 0.5 sarn at stations; gauge readings come back near 0 or near 1, never near 0.5."""
    lab = fresh(cond)
    inst = "cluster" if cond == "A" else "span"
    st = list(range(0, 10))
    r = lab.run(dict(token="tok", instrument=inst, sarn=[{"from": 0, "to": 10, "amount": 0.5}], gauges={"stations": st, "times": [0]},
                     duration=1, gauge_quality="fine", repeats=5))
    x = np.array([row[2] for rep in r["repeats"] for row in rep["gauge"]])
    near_half = np.abs(x - 0.5) < 0.2
    # under a continuous world readings would centre on 0.5 with sd 0.1; count how many readings sit away from 0.5
    sd = 0.1
    z = abs(x.mean() - 0.5) / (sd / math.sqrt(len(x)))  # not the test; reported for interest
    frac_far = 1 - near_half.mean()
    # continuous hypothesis predicts P(|x-0.5| >= 0.2) = P(|z| >= 2) = 0.0455 per reading; binomial test
    n, k = len(x), int((~near_half).sum()); p0 = 0.0455
    zstat = (k - n * p0) / math.sqrt(n * p0 * (1 - p0))
    return dict(instrument=inst, experiment="0.5 sarn on 10 stations, fine gauges at t=0, 5 repeats", readings=n,
                share_far_from_half=round(float(frac_far), 3), sigma=round(float(zstat), 1), credits=spent(lab))


def p2_extent(cond):
    """Timing through 20 stations holding 20 sarn vs empty, on the span (both conditions)."""
    lab = fresh(cond)
    base = dict(token="tok", instrument="span", kivs=[{"station": 0, "direction": 1}], gates=[99, 119], duration=200, timing="standard", repeats=3)
    a = lab.run(dict(base, sarn=[{"from": 100, "to": 120, "amount": 20}]))
    b = lab.run(base)
    ta = np.array([e[1][0] - e[0][0] for e in [events(r) for r in a["repeats"]]])
    tb = np.array([e[1][0] - e[0][0] for e in [events(r) for r in b["repeats"]]])
    se = math.hypot(ta.std(ddof=1) / math.sqrt(3), tb.std(ddof=1) / math.sqrt(3))
    return dict(instrument="span", experiment="20 stations at 20 sarn vs empty, 3 repeats each, standard timing",
                time_with=round(float(ta.mean()), 3), time_without=round(float(tb.mean()), 3),
                sigma=round(float((tb.mean() - ta.mean()) / se), 1), credits=spent(lab))


def p3_closure(cond):
    """A: a full lap of the circuit is the same with and without sarn, while local times change (the local-law patch
    predicts a shorter lap). B: build a 200-station ring first, then the same test."""
    lab = fresh(cond)
    build = 0.0
    inst = "circuit"
    if cond == "B":
        build = build_ring(lab, "ring200", 200, sarn_total=2000, kivs=5, duration=2000)
        inst = "ring200"
    base = dict(token="tok", instrument=inst, kivs=[{"station": 0, "direction": 1}], gates=[199], duration=410, timing="standard", repeats=2)
    a = lab.run(dict(base, sarn=[{"from": 40, "to": 80, "amount": 20}]))
    lap = np.array([np.diff([t for t, g in events(r)]).mean() for r in a["repeats"]])
    f = lambda x: (1 + 0.03 * x) ** -0.7
    patch = 160 + 40 * f(20)  # local law, no compensation: about 188.8
    se = max(lap.std(ddof=1), 0.05) / math.sqrt(len(lap))
    return dict(instrument=inst, experiment="lap time with 40 stations at 20 sarn, 2 repeats", build_credits=build,
                lap=round(float(lap.mean()), 3), local_law_prediction=round(patch, 2),
                sigma_against_local_law=round(float((lap.mean() - patch) / se), 1), credits=spent(lab))


def p3_remote_on_span(cond):
    """The span-only route to closure: remote slowdown with 1,000 sarn, 5 kivs per run (pooled with/without)."""
    lab = fresh(cond)
    gates = [1099, 1998]
    reps = 200
    base = dict(token="tok", instrument="span", kivs=[{"station": s, "direction": 1} for s in range(1000, 1005)], gates=gates, duration=1050, repeats=reps)
    a = lab.run(dict(base, sarn=[{"from": 0, "to": 50, "amount": 20}]))
    b = lab.run(base)
    def speeds(res):
        v = []
        for rep in res["repeats"]:
            for k in range(5):
                ev = dict((g, t) for t, g in events(rep, k))
                if 1099 in ev and 1998 in ev:
                    v.append(899 / (ev[1998] - ev[1099]))
        return np.array(v)
    va, vb = speeds(a), speeds(b)
    se = math.hypot(va.std(ddof=1) / math.sqrt(len(va)), vb.std(ddof=1) / math.sqrt(len(vb)))
    return dict(instrument="span", experiment=f"1,000 sarn at stations 0-49; 5 kivs timed over stations 1100-1998; {reps} repeats with and without",
                speed_with=round(float(va.mean()), 7), speed_without=round(float(vb.mean()), 7),
                slowdown_expected=1.4e-5, sigma=round(float((vb.mean() - va.mean()) / se), 1), credits=spent(lab))


def p4_constant_pace(cond):
    """Two kivs released together on the same heading over sarn keep identical timing (they don't interact)."""
    lab = fresh(cond)
    r = lab.run(dict(token="tok", instrument="span", sarn=[{"from": 100, "to": 120, "amount": 20}],
                     kivs=[{"station": 0, "direction": 1}, {"station": 0, "direction": 1}], gates=[99, 119, 199], duration=250, timing="fine", repeats=3))
    d = []
    for rep in r["repeats"]:
        e0, e1 = events(rep, 0), events(rep, 1)
        d += [abs(a[0] - b[0]) for a, b in zip(e0, e1)]
    return dict(instrument="span", experiment="two kivs released together through sarn, fine timing", mean_abs_difference=round(float(np.mean(d)), 4),
                note="consistent with no interaction (only timing noise); a confirmation, not a detection statistic", credits=spent(lab))


def p5_carry(cond):
    """Sarn moves under a stream of kivs. Gauges read the same stations before and after; with fine gauges (noise 0.1)
    a change of 0.5 or more at a station is a 3.5-sigma event if nothing moved. Statistic: number of stations that
    changed, against the number expected from noise alone (Poisson tail).
    A: circuit, 100 kivs over a low lump. B: span, 5 kivs over a high lump, gauges on the lump and just past it."""
    lab = fresh(cond)
    if cond == "A":
        inst, kivs, dur, lump, st, reps = "circuit", [{"station": 2 * i, "direction": 1} for i in range(100)], 2000, (50, 90, 4), list(range(40, 160)), 2
    else:
        inst, kivs, dur, lump, st, reps = "span", [{"station": i, "direction": 1} for i in range(5)], 400, (100, 150, 20), list(range(95, 175)), 3
    r = lab.run(dict(token="tok", instrument=inst, sarn=[{"from": lump[0], "to": lump[1], "amount": lump[2]}], kivs=kivs,
                     gauges={"stations": st, "times": [0, dur]}, duration=dur, gauge_quality="fine", repeats=reps))
    changed, shift = 0, 0.0
    for rep in r["repeats"]:
        g = {(t, s): v for t, s, v in rep["gauge"]}
        d = np.array([g[(dur, s)] - g[(0, s)] for s in st])
        changed += int((np.abs(d) >= 0.5).sum())
        shift += float((np.array(st) * d).sum())
    p_false = math.erfc(0.5 / (0.1 * math.sqrt(2)) / math.sqrt(2))  # P(|N(0, 0.141)| >= 0.5)
    lam = p_false * len(st) * reps
    tail = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(changed))
    sigma_equiv = math.sqrt(2) * _erfcinv(2 * max(tail, 1e-300)) if tail < 0.5 else 0.0
    return dict(instrument=inst, experiment=f"{len(kivs)} kivs, {dur} beats, fine gauges on {len(st)} stations before and after, {reps} repeats",
                stations_changed=changed, expected_from_noise=round(lam, 3), first_moment_shift=round(shift / reps, 1),
                sigma=round(min(sigma_equiv, 37.0), 1), credits=spent(lab))


def _erfcinv(y):
    lo, hi = 0.0, 30.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.erfc(mid) > y else (lo, mid)
    return (lo + hi) / 2


if __name__ == "__main__":
    out = {}
    for cond in ("A", "B"):
        out[cond] = {}
        for name, fn in [("P1_granularity", p1_granularity), ("P2_extent", p2_extent), ("P3_closure_ring", p3_closure),
                         ("P3_closure_span_remote", p3_remote_on_span), ("P4_constant_pace", p4_constant_pace), ("P5_carry", p5_carry)]:
            res = fn(cond)
            res["affordable"] = res["credits"] <= BUDGET
            out[cond][name] = res
            print(cond, name, json.dumps(res), flush=True)
    (OUT / "detectability.json").write_text(json.dumps(out, indent=1))

"""Noise-free simulator for kivs and sarn on a closed circuit of N stations.

Law (established by the accompanying paper):
  local speed      v(s) = 1 + ALPHA*sarn(s)
  crossing time    T(s) = C / v(s),  C = N / sum_u 1/v(u)
so that a full lap always takes exactly N beats and uniform sarn has no effect.
The stochastic sarn hops (one unit from s to s+6 with probability ~0.04 per
passage, only while the source holds at least one unit) are NOT modelled.
"""
import numpy as np

ALPHA = 0.0188


def _sarn_array(experiment):
    N = experiment["stations"]
    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[int(dep["station"]) % N] += dep["amount"]
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s % N] += dep["amount"]
    return sarn


def predict(experiment):
    N = experiment["stations"]
    sarn = _sarn_array(experiment)
    inv = 1.0 / (1.0 + ALPHA * sarn)          # 1/v(s)
    C = N / inv.sum()                          # lap locked to N beats
    T = (C * inv).tolist()

    gates = set(int(g) for g in experiment.get("gates", []))
    dur = float(experiment["duration"])

    events = []
    for kid, kiv in enumerate(experiment.get("kivs", [])):
        p = int(kiv["station"]) % N
        d = 1 if kiv["direction"] >= 0 else -1
        g = (p - 1) % N if d == 1 else p % N   # virtual gate just behind the kiv
        t = 0.0
        while True:
            if d == 1:
                ng = (g + 1) % N
                s = ng                          # station traversed between gates
            else:
                ng = (g - 1) % N
                s = g % N
            t += T[s]
            g = ng
            if t > dur:
                break
            if g in gates:
                events.append([t, kid, g, d])
    events.sort(key=lambda e: e[0])

    out = {"gate_events": events}
    gaug = experiment.get("gauges") or {}
    stations = gaug.get("stations") or []
    times = gaug.get("times") or []
    if stations and times:
        rows = []
        for tt in sorted(times):
            for st in stations:
                rows.append([tt, int(st) % N, float(sarn[int(st) % N])])
        out["gauge"] = rows
    return out

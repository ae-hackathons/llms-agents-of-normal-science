import math
# Multiplicative-normalization theory for the sarn/kiv system.
# tau(s) = f(S_s) / fbar,  fbar = (1/N) sum_j f(S_j),  f(S) = (1+S/_C)^(-_P).
_C = 34.67
_P = 0.7182
_N_DEFAULT = {"span": 1000000, "ring20": 20, "r5a": 5, "r40a": 40}

def _f(S):
    if S <= 0.0:
        return 1.0
    return (1.0 + S / _C) ** (-_P)

def predict(experiment):
    N = experiment.get("stations")
    if not N:
        N = _N_DEFAULT.get(experiment.get("instrument"), 20)
    N = int(N)
    dep = {}
    for d in (experiment.get("sarn") or []):
        amt = float(d.get("amount", 0.0))
        if d.get("station") is not None:
            ss = [int(d["station"])]
        else:
            ss = list(range(int(d["from"]), int(d["to"])))
        for s in ss:
            dep[s % N] = dep.get(s % N, 0.0) + amt
    dep = {s: a for s, a in dep.items() if a != 0.0}
    # mean f over every station of the closed circuit (f(0)=1)
    fbar = ((N - len(dep)) + sum(_f(a) for a in dep.values())) / float(N)
    def tau(s):
        return _f(dep.get(s % N, 0.0)) / fbar
    duration = float(experiment.get("duration", 0.0))
    gates = set(int(g) for g in (experiment.get("gates") or []))
    events = []
    for ki, kv in enumerate(experiment.get("kivs") or []):
        pos = int(kv["station"])
        d = 1 if int(kv["direction"]) > 0 else -1
        t = 0.0
        while True:
            t += tau(pos)
            if t > duration + 1e-9:
                break
            g = (pos % N) if d == 1 else ((pos - 1) % N)
            if g in gates:
                events.append([t, ki, g, d])
            pos += d
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gspec = experiment.get("gauges") or {}
    for tt in (gspec.get("times") or []):
        for st in (gspec.get("stations") or []):
            gauge.append([tt, int(st), dep.get(int(st) % N, 0.0)])
    return {"gate_events": events, "gauge": gauge}

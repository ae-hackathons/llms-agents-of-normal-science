import math

_INSTRUMENT_STATIONS = {"span": 1000000, "ring20": 20, "r5a": 5, "r40a": 40,
                        "win60": 60, "r6b": 6, "r7b": 7, "r8b": 8}


def _f(a):
    if a <= 0.0:
        return 1.0
    return (1.0 + 0.03 * a) ** (-0.70)


def _field(exp, N):
    dep = {}
    for d in exp.get("sarn", []) or []:
        if d.get("station") is not None:
            s = int(d["station"]) % N
            dep[s] = dep.get(s, 0.0) + float(d.get("amount", 0.0))
        elif d.get("from") is not None:
            a = int(d["from"]); b = int(d.get("to")); x = float(d.get("amount", 0.0))
            for s in range(a, b):
                ss = s % N
                dep[ss] = dep.get(ss, 0.0) + x
    return dep


def realize_sarn(dep, rng=None):
    """Exact realized field: floor(x) + Bernoulli(frac(x)) per station (G02-P07)."""
    import random
    rng = rng or random
    out = {}
    for s, v in dep.items():
        n = math.floor(v)
        out[s] = n + (1 if rng.random() < (v - n) else 0)
    return out


def predict(experiment):
    """Mean-field, noise-free records.  The exact realized sarn field is an
    integer draw from realize_sarn(); here the requested amount (its
    expectation) is used, so gate times and gauge values are ensemble means.
    Dwell law: tau(s)=f(a_s)/F, F = mean over all N stations,
    f(a)=(1+0.03a)^-0.70.  Sarn transport (six-cell carry, p(a)=P a/(a+1))
    is stochastic and is not simulated event by event."""
    exp = experiment or {}
    N = exp.get("stations") or _INSTRUMENT_STATIONS.get(exp.get("instrument"), 2000)
    N = int(N)
    dep = _field(exp, N)
    sum_f = sum(_f(v) for v in dep.values()) + (N - len(dep)) * 1.0
    F = sum_f / float(N)

    def tau(s):
        return _f(dep.get(s % N, 0.0)) / F

    duration = float(exp.get("duration", 0.0))
    gates = set(int(g) % N for g in (exp.get("gates") or []))
    events = []
    for ki, kv in enumerate(exp.get("kivs") or []):
        pos = int(kv.get("station", 0)) % N
        dr = 1 if int(kv.get("direction", 1)) > 0 else -1
        t = 0.0
        steps = 0
        maxsteps = int(duration * 4) + 200000
        while steps < maxsteps:
            t += tau(pos)
            if t > duration:
                break
            g = pos if dr == 1 else (pos - 1) % N
            if g in gates:
                events.append([t, ki, g, dr])
            pos = (pos + dr) % N
            steps += 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gs = exp.get("gauges") or {}
    g = []
    for st in gs.get("stations") or []:
        for tm in gs.get("times") or []:
            g.append([tm, int(st), dep.get(int(st) % N, 0.0)])
    if g:
        out["gauge"] = g
    return out

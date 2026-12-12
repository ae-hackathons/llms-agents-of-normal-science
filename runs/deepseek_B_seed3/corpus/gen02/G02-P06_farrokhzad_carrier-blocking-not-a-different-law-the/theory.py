import math

_INSTRUMENT_STATIONS = {"span": 1000000, "ring20": 20, "r5a": 5, "r40a": 40,
                        "win60": 60, "r6b": 6, "r7b": 7, "r8b": 8}

# Empty-carrier per-passage pickup probability, corrected for carrier blocking.
P_AMP = 0.050
K_HALF = 1.0


def pickup_probability(a, p_amp=P_AMP, k=K_HALF):
    """Probability that an EMPTY carrier picks up one unit at a station
    holding sarn a (per passage)."""
    if a <= 0.0:
        return 0.0
    return p_amp * a / (a + k)


def apparent_rate(a_probe, upstream_a, p_amp=P_AMP, k=K_HALF):
    """Expected per-passage pickup rate at a probe given the sarn at each of
    the loaded stations ahead of it (within five cells, direction of travel)."""
    frac_empty = 1.0
    for a in upstream_a:
        frac_empty *= (1.0 - pickup_probability(a, p_amp, k))
    return pickup_probability(a_probe, p_amp, k) * frac_empty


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


def predict(experiment):
    """Noise-free gate records from tau(s)=f(a_s)/F, F=(1/N) sum_j f(a_j)
    (G01-P06).  Transport is stochastic (six-cell carry, unit capacity,
    pickup p(a)=0.050 a/(a+1)); individual stochastic events are not
    simulated, so the gauge output is the initially deposited field."""
    exp = experiment or {}
    N = exp.get("stations")
    if not N:
        N = _INSTRUMENT_STATIONS.get(exp.get("instrument"), 2000)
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

import math

_INSTRUMENT_STATIONS = {"span": 1000000, "ring20": 20, "r5a": 5, "r40a": 40, "win60": 60}

# Pickup law measured by this paper: probability per empty carrier passage
# at a station holding sarn a.  Fitted p_inf=0.0455, lambda=1.18; a simpler
# lambda=1 fit gives p_inf=0.0442 and is statistically indistinguishable.
P_INF = 0.0455
LAMBDA = 1.18


def pickup_probability(a, p_inf=P_INF, lam=LAMBDA):
    """Probability that an empty kiv picks up one unit at a station with sarn a."""
    if a <= 0.0:
        return 0.0
    return p_inf * (1.0 - math.exp(-a / lam))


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
    """Noise-free gate records from the established multiplicative dwell law
    tau(s) = f(a_s)/F, F = mean over all N stations, f(a) = (1+0.03a)^-0.70.

    Sarn transport is stochastic: an empty kiv picks up at station s with
    probability pickup_probability(a_s), carries at most one unit, and deposits
    it at s+6d after six cell traversals (G01-P10, G01-P12).  Individual
    stochastic events are not simulated here, so the gauge output is the
    deposited field, valid while transport is negligible.  The pickup law
    itself is available from pickup_probability().
    """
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

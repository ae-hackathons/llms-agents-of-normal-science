import math

_INSTRUMENT_STATIONS = {"span": 1000000, "ring20": 20, "r5a": 5, "r40a": 40,
                        "win60": 60, "r6b": 6, "r7b": 7, "r8b": 8,
                        "r40k50": 40}

T_STAR = 5.51  # beats, measured from the departure from the pickup station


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


def deposit_offset(field, s, direction=1, N=40, T=T_STAR):
    """Carry-threshold deposit law (this paper).

    A unit picked up as the carrier departs station s is released during the
    dwell at the first station s + direction*d for which

        S_d = sum_{i=1..d} f(a_{s + direction*i}) / F  >=  T,

    with F = (1/N) sum_j f(a_j).  The source cell is NOT traversed after
    pickup, so the source's own sarn enters only through F.  In an empty
    field S_6 = 6 >= T, S_5 = 5 < T, so d = 6: the classical six-cell carry.
    `field` is a dict station -> sarn."""
    F = sum(_f(field.get(j, 0.0)) for j in range(N)) / float(N)
    S = 0.0
    for d in range(1, 4 * N + 1):
        S += _f(field.get((s + direction * d) % N, 0.0)) / F
        if S >= T:
            return d
    return N


def predict(experiment):
    """Noise-free kiv kinematics tau(s) = f(a_s)/F (G01-P06) on the initial
    field.  Gate crossings are exact; the initial field is returned as the
    gauge.  `deposit_offset` above encodes this paper's transport law and may
    be applied externally to each pickup station."""
    exp = experiment or {}
    N = exp.get("stations")
    if not N:
        N = _INSTRUMENT_STATIONS.get(exp.get("instrument"), 2000)
    N = int(N)
    dep = _field(exp, N)
    F = (sum(_f(v) for v in dep.values()) + (N - len(dep)) * 1.0) / float(N)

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
        maxsteps = int(duration * 8) + 400000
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

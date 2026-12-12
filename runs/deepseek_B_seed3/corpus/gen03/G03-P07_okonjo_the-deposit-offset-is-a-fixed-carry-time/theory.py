import math

_INSTRUMENT_STATIONS = {"span": 1000000, "ring20": 20, "r5a": 5, "r40a": 40,
                        "win60": 60, "r6b": 6, "r7b": 7, "r8b": 8, "r40k50": 40}

T_STAR = 6.54  # beats; bracket [6.530, 6.545) from this paper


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


def deposit_offset(a, s, direction=1, N=40, T=T_STAR):
    """Carry-time deposit law of this paper.

    A unit picked up at station s is deposited at s + direction*d, where d is
    the largest integer with sum_{i=1..d} tau(s + direction*i) <= T, and
    tau(j) = f(a_j)/F, F = (1/N) sum_j f(a_j).  The source cell itself is not
    traversed.  With an empty field this is d = 6, the established six-cell
    carry."""
    F = sum(_f(a.get(j, 0.0)) for j in range(N)) / float(N)
    S = 0.0
    d = 0
    for k in range(1, 4 * N + 1):
        S += _f(a.get((s + direction * k) % N, 0.0)) / F
        if S <= T:
            d = k
        else:
            break
    return max(d, 1)


def predict(experiment):
    """Noise-free kiv kinematics from tau(s)=f(a_s)/F (G01-P06) evaluated on the
    initial sarn field, plus the initial field as gauge.  The stochastic pickup
    transport is not simulated; `deposit_offset` above implements this paper's
    deposit law for use by callers."""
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

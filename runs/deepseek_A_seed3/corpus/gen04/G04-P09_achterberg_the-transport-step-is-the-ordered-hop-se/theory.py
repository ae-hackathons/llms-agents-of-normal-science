import math

def _w(sig, a=33.5, p=0.704):
    if sig <= 0.0:
        return 1.0
    return (1.0 + sig/a) ** (-p)

def _field(experiment, N):
    dep = {}
    for d in experiment.get("sarn", []) or []:
        amt = float(d["amount"])
        if "station" in d:
            s = int(d["station"]) % N
            dep[s] = dep.get(s, 0.0) + amt
        else:
            for s in range(int(d["from"]), int(d["to"])):
                dep[s % N] = dep.get(s % N, 0.0) + amt
    return dep

def predict(experiment):
    N = int(experiment.get("stations", 24))
    dep = _field(experiment, N)
    Z = 1.0 + sum(_w(v) - 1.0 for v in dep.values()) / float(N)
    if Z <= 1e-12:
        Z = 1e-12
    def T(s):
        return _w(dep.get(s % N, 0.0)) / Z
    dur = float(experiment.get("duration", 0.0))
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    events = []
    for i, k in enumerate(experiment.get("kivs", []) or []):
        pos = int(k["station"]) % N
        dirn = 1 if int(k["direction"]) >= 0 else -1
        t = 0.0
        steps = 0
        while True:
            t += T(pos)
            if t > dur + 1e-9:
                break
            g = pos if dirn == 1 else (pos - 1) % N
            if g in gates:
                events.append([t, i, g, dirn])
            pos = (pos + dirn) % N
            steps += 1
            if steps > 5000000:
                break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    if not (experiment.get("kivs", []) or []):
        gg = experiment.get("gauges", {}) or {}
        sts = gg.get("stations", []) or []
        tms = gg.get("times", []) or []
        if sts and tms:
            out["gauge"] = [[float(tt), int(s), dep.get(int(s) % N, 0.0)]
                            for tt in tms for s in sts]
    return out

def first_deposit(experiment):
    """Station of the first sarn deposit for a single source, from the initial field.
    Source/direction taken from the first released kiv. Returns (station, step, Z)."""
    N = int(experiment.get("stations", 24))
    dep = _field(experiment, N)
    Z = 1.0 + sum(_w(v) - 1.0 for v in dep.values()) / float(N)
    kivs = experiment.get("kivs", []) or []
    if not kivs:
        return None
    src = int(kivs[0]["station"]) % N
    dirn = 1 if int(kivs[0]["direction"]) >= 0 else -1
    t = 0.0; c = src; step = 0; tpick = None
    while True:
        t += _w(dep.get(c % N, 0.0)) / Z
        c = (c + dirn) % N; step += 1
        if tpick is None:
            tpick = t
        if t > tpick + 5.5 - 1e-12:
            return ((c - dirn) % N, step - 1, Z)
        if step > 1000:
            return None

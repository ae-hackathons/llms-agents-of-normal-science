import math

B = 33.74
P = 0.706
_INSTR = {"ring20": 20, "span": 1000000}

def _f(a):
    a = max(0.0, float(a))
    return (1.0 + a / B) ** (-P)

def predict(experiment):
    exp = experiment or {}
    N = int(exp.get("stations") or _INSTR.get(exp.get("instrument"), 2000))
    dep = {}
    for d in exp.get("sarn", []) or []:
        if d.get("station") is not None:
            s = int(d["station"]); dep[s % N] = dep.get(s % N, 0.0) + float(d.get("amount", 0.0))
        elif d.get("from") is not None:
            a = int(d["from"]); b = int(d["to"]); x = float(d.get("amount", 0.0))
            for s in range(min(a, b), max(a, b)):
                dep[s % N] = dep.get(s % N, 0.0) + x
    S = 0.0
    for v in dep.values():
        S += _f(v) - 1.0
    F = 1.0 + S / float(N)          # <f> over all N circuit stations
    def tau(s):
        return _f(dep.get(s % N, 0.0)) / F
    duration = float(exp.get("duration", 0.0))
    gates = set(int(g) for g in (exp.get("gates") or []))
    events = []
    for i, k in enumerate(exp.get("kivs") or []):
        pos = int(k.get("station", 0)); d = 1 if int(k.get("direction", 1)) > 0 else -1
        t = 0.0; n = 0; nmax = int(duration) + 5
        while n < nmax:
            t += tau(pos)
            if t > duration:
                break
            g = pos % N if d == 1 else (pos - 1) % N
            if g in gates:
                events.append([round(t, 5), i, g, d])
            pos += d; n += 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gs = exp.get("gauges") or {}
    sts = gs.get("stations") or []; tms = gs.get("times") or []
    if sts and tms:
        ggg = []
        for t in tms:
            for s in sts:
                ggg.append([round(float(t), 5), int(s), float(dep.get(int(s) % N, 0.0))])
        out["gauge"] = ggg
    return out

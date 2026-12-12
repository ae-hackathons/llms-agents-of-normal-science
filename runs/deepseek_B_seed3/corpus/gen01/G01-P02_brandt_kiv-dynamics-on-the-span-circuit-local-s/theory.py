import math

def _sarn_map(exp):
    sarn = {}
    for dep in exp.get("sarn", []) or []:
        if "station" in dep and dep["station"] is not None:
            st = int(dep["station"]); amt = float(dep.get("amount", 0.0))
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and dep.get("from") is not None:
            a = int(dep["from"]); b = int(dep.get("to")); amt = float(dep.get("amount", 0.0))
            for s in range(min(a, b), max(a, b)):
                sarn[s] = sarn.get(s, 0.0) + amt
    return sarn

def _v(a):
    a = max(0.0, float(a))
    return (1.0 + a / 33.0199) ** 0.6949652

def _a(sarn, s):
    return sarn.get(s, 0.0)

def predict(experiment):
    exp = experiment or {}
    sarn = _sarn_map(exp)
    gates = set(int(g) for g in (exp.get("gates") or []))
    duration = float(exp.get("duration", 0.0))
    kivs = exp.get("kivs") or []
    events = []
    for i, k in enumerate(kivs):
        s0 = int(k.get("station", 0)); d = int(k.get("direction", 1))
        c = s0; t = 0.0
        nsteps = 0
        maxsteps = int(duration) + 5
        while nsteps < maxsteps:
            dt = 1.0 / _v(_a(sarn, c))
            t += dt
            g = c if d == 1 else c - 1
            if t > duration:
                break
            if g in gates:
                events.append([round(t, 5), i, g, d])
            c += d
            nsteps += 1
    events.sort(key=lambda e: e[0])
    out = {"gate_events": events}
    gspec = exp.get("gauges") or {}
    sts = gspec.get("stations") or []
    tms = gspec.get("times") or []
    if sts and tms:
        ggg = []
        for t in tms:
            for s in sts:
                ggg.append([round(float(t), 5), int(s), _a(sarn, int(s))])
        out["gauge"] = ggg
    return out

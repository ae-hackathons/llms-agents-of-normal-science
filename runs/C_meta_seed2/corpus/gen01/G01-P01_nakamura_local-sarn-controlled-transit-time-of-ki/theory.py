import math

_TABLE = [(0.0,1.0),(0.1,0.998134),(0.5,0.989354),(1.0,0.979347),(2.0,0.959987),(3.0,0.941442),(5.0,0.906480),(7.0,0.874846),(10.0,0.832070),(12.0,0.806271),(20.0,0.719575),(25.0,0.675676),(30.0,0.637902)]

def _tau(s):
    if s <= 0:
        return 1.0
    # Fitted power law tau = (1 + p s)^-q, p=0.030176, q=0.697286
    # (round form p=0.03, q=0.70 agrees within 3.2e-4 beats)
    return (1.0 + 0.030176 * s) ** (-0.697286)

def predict(experiment):
    exp = experiment or {}
    n = int(exp.get("stations", 2000) or 2000)
    duration = float(exp.get("duration", 1e18))
    # sarn map: deposits stack additively if repeated
    sarn = {}
    for dep in exp.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    gate_events = []
    for idx, kv in enumerate(exp.get("kivs", []) or []):
        x = int(kv["station"]); d = int(kv["direction"])
        t = 0.0
        # step out of station x: rightward crosses gate x, leftward crosses gate x-1
        while 0 <= x < n:
            t += _tau(sarn.get(x, 0.0))
            if t > duration:
                break
            gate = x if d == 1 else x - 1
            if gate in gates:
                gate_events.append([t, idx, gate, d])
            x += d
    gate_events.sort(key=lambda e: e[0])
    gauge = []
    gspec = exp.get("gauges", {}) or {}
    for t in gspec.get("times", []) or []:
        for st in gspec.get("stations", []) or []:
            gauge.append([float(t), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

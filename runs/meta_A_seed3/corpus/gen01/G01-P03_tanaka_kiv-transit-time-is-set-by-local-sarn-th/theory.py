import math

C = 35.45
P = 0.729

def _g(s):
    return (1.0 + s / C) ** P

def predict(experiment):
    n = int(experiment.get("stations") or 0)
    if n <= 0:
        # fall back to a plausible size from the request if stations absent
        n = 12
    sarn = [0.0] * n
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s = int(dep["station"]) % n
            sarn[s] += float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            amt = float(dep.get("amount", 0.0))
            for s in range(a, b):
                sarn[s % n] += amt
    inv = [1.0 / _g(x) for x in sarn]
    mean_inv = sum(inv) / n if n else 1.0
    hop = [x / mean_inv for x in inv]  # transit time leaving each station
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    events = []
    for kiv, rel in enumerate(experiment.get("kivs") or []):
        pos = int(rel["station"]) % n
        direction = 1 if int(rel.get("direction", 1)) >= 0 else -1
        t = 0.0
        # safety bound on hops
        for _ in range(1000000):
            t += hop[pos]
            if t > duration:
                break
            if direction == 1:
                gate = pos
                pos = (pos + 1) % n
            else:
                gate = (pos - 1) % n
                pos = (pos - 1) % n
            if gate in gates:
                events.append([t, kiv, gate, direction])
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict):
        for tm in gauges.get("times") or []:
            for st in gauges.get("stations") or []:
                st = int(st)
                gauge.append([float(tm), st, sarn[st % n]])
    return {"gate_events": events, "gauge": gauge}

import math

def _speed(s):
    if s <= 0:
        return 1.0
    return math.sqrt(1.0 + 0.04238392 * s + 0.00020846 * s * s)

def predict(experiment):
    n = int(experiment.get("stations") or 1000000)
    sarn = {}
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]) % n
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            for st in range(a, b):
                key = st % n
                sarn[key] = sarn.get(key, 0.0) + amt
    gates = set(int(g) % n for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for idx, kiv in enumerate(experiment.get("kivs") or []):
        x = int(kiv["station"]) % n
        d = 1 if int(kiv["direction"]) >= 0 else -1
        t = 0.0
        for _ in range(1000000):
            s = sarn.get(x, 0.0)
            t += 1.0 / _speed(s)
            if t > duration:
                break
            g = x if d == 1 else (x - 1) % n
            if g in gates:
                events.append([t, idx, g, d])
            x = (x + d) % n
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tm in gauges.get("times") or []:
            tm = float(tm)
            if tm > duration:
                continue
            for st in gauges.get("stations") or []:
                st = int(st)
                gauge.append([tm, st, float(sarn.get(st % n, 0.0))])
    return {"gate_events": events, "gauge": gauge}

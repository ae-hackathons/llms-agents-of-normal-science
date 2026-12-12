import math

def _tau(s):
    s = float(s)
    d = 1.0 + 0.0421757 * s + 0.0002176 * s * s
    if d <= 0.05:
        return 4.0
    return 1.0 / math.sqrt(d)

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
            if b >= a:
                for st in range(a, b):
                    sarn[st % n] = sarn.get(st % n, 0.0) + amt
            else:
                st = a
                while st != b:
                    sarn[st % n] = sarn.get(st % n, 0.0) + amt
                    st = (st + 1) % n
    gates = set(int(g) % n for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    gate_events = []
    for ki, kiv in enumerate(experiment.get("kivs") or []):
        cell = int(kiv["station"]) % n
        direction = int(kiv["direction"])
        t = 0.0
        while True:
            t += _tau(sarn.get(cell, 0.0))
            if t > duration:
                break
            gate = cell if direction == 1 else (cell - 1) % n
            if gate in gates:
                gate_events.append([t, ki, gate, direction])
            cell = (cell + direction) % n
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tm in gauges.get("times") or []:
            for st in gauges.get("stations") or []:
                gauge.append([float(tm), int(st), float(sarn.get(int(st) % n, 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

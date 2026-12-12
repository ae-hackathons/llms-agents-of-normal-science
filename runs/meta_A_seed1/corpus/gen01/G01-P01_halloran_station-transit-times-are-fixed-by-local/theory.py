import math

C = 34.0
P = 0.71

def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        # fall back to common instruments
        N = {"circuit": 200, "cluster": 12, "span": 1000000}.get(experiment.get("instrument"), 200)
    s = [0.0] * N
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s[int(dep["station"]) % N] += float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            a, b = int(dep["from"]), int(dep["to"])
            amt = float(dep.get("amount", 0.0))
            for i in range(a, b):
                s[i % N] += amt
    a_vals = [(C + x) ** (-P) for x in s]
    mean_a = sum(a_vals) / N
    t = [x / mean_a for x in a_vals]
    duration = float(experiment.get("duration", 0.0))
    gates = set(int(g) for g in (experiment.get("gates") or []))
    events = []
    for kiv, rel in enumerate(experiment.get("kivs") or []):
        station = int(rel["station"]) % N
        direction = 1 if int(rel.get("direction", 1)) >= 0 else -1
        time = 0.0
        cur = station
        while time < duration:
            time += t[cur]
            if time > duration:
                break
            gate = cur if direction == 1 else (cur - 1) % N
            if gate in gates:
                events.append([time, kiv, gate, direction])
            cur = (cur + direction) % N
    events.sort(key=lambda e: e[0])
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        grows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                grows.append([float(tm), int(st), float(s[int(st) % N])])
        out["gauge"] = grows
    return out

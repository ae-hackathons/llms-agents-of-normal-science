C = 33.07
P = 0.6966

def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        N = {"circuit": 200, "cluster": 12, "span": 1000000, "highsarn": 200}.get(experiment.get("instrument"), 200)
    s = {}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            st = int(dep["station"]) % N
            s[st] = s.get(st, 0.0) + float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            amt = float(dep.get("amount", 0.0))
            for i in range(int(dep["from"]), int(dep["to"])):
                st = i % N
                s[st] = s.get(st, 0.0) + amt
    a0 = C ** (-P)
    total_a = a0 * (N - len(s)) + sum((C + v) ** (-P) for v in s.values())
    mean_a = total_a / N
    def transit(st):
        return ((C + s.get(st, 0.0)) ** (-P)) / mean_a
    duration = float(experiment.get("duration") or 0.0)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    events = []
    for kiv, rel in enumerate(experiment.get("kivs") or []):
        cur = int(rel["station"]) % N
        direction = 1 if int(rel.get("direction", 1)) >= 0 else -1
        t = 0.0
        while True:
            t += transit(cur)
            if t > duration + 1e-9:
                break
            gate = cur if direction == 1 else (cur - 1) % N
            if gate in gates:
                events.append([t, kiv, gate, direction])
            cur = (cur + direction) % N
    events.sort(key=lambda e: e[0])
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        out["gauge"] = [[float(tm), int(st), float(s.get(int(st) % N, 0.0))] for tm in gauges["times"] for st in gauges["stations"]]
    return out

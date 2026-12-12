def predict(experiment):
    # v(s) = 1 + k*(sarn(s) - mean_sarn), k=0.021; traversal time of a station = 1/v
    k = 0.021
    N = int(experiment.get("stations", 0) or 0)
    sarn = {}
    total = 0.0
    for d in experiment.get("sarn", []) or []:
        if "station" in d:
            s = int(d["station"]); a = float(d["amount"])
            sarn[s] = sarn.get(s, 0.0) + a; total += a
        elif "from" in d:
            a0 = int(d["from"]); b0 = int(d["to"]); a = float(d["amount"])
            for s in range(a0, b0):
                sarn[s] = sarn.get(s, 0.0) + a
            total += a * max(0, b0 - a0)
    mean = total / N if N > 0 else 0.0
    def trav(s):
        v = 1.0 + k * (sarn.get(s % N, 0.0) - mean) if N > 0 else 1.0
        return 1.0 / v if v > 0.2 else 5.0
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0) or 0)
    events = []
    for ki, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]); direction = int(kv["direction"])
        t = 0.0
        # current station is s; first gate crossed is s (dir+) or s-1 (dir-) after traversing s
        cur = s
        while t <= duration:
            t += trav(cur)
            g = cur if direction == 1 else cur - 1
            if N > 0:
                g = g % N
            if g in gates and t <= duration:
                events.append([t, ki, g, direction])
            cur = cur + direction
            if t > duration:
                break
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}

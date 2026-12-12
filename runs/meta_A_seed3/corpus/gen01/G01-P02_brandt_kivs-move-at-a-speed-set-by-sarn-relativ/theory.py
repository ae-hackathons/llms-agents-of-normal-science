import math

def predict(experiment):
    n = int(experiment.get("stations") or 0)
    if n <= 0:
        # fall back to a large circuit if size is not supplied
        n = 200
    sarn = [0.0] * n
    for item in experiment.get("sarn") or []:
        if "station" in item:
            s = int(item["station"]) % n
            sarn[s] += float(item.get("amount", 0.0))
        elif "from" in item and "to" in item:
            a = int(item["from"]); b = int(item["to"])
            amt = float(item.get("amount", 0.0))
            for s in range(a, b):
                sarn[s % n] += amt
    mean = sum(sarn) / n if n else 0.0
    gates_wanted = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for kiv, rel in enumerate(experiment.get("kivs") or []):
        p = int(rel["station"]) % n
        d = int(rel["direction"])
        t = 0.0
        # simulate station by station; a step uses the sarn of the
        # station being left, relative to the instrument-wide mean
        while t < duration:
            delta = sarn[p] - mean
            a = 0.016 if delta >= 0 else 0.013
            step = math.exp(-a * delta)
            t += step
            if t > duration:
                break
            if d == 1:
                gate = p % n          # gate p is between p and p+1
            else:
                gate = (p - 1) % n    # gate p-1 is between p-1 and p
            if gate in gates_wanted:
                events.append([t, kiv, gate, d])
            p = (p + d) % n
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    gst = gauges.get("stations") or []
    gtm = gauges.get("times") or []
    if gst and gtm:
        rows = []
        for tm in gtm:
            for st in gst:
                rows.append([float(tm), int(st), float(sarn[int(st) % n])])
        out["gauge"] = rows
    return out

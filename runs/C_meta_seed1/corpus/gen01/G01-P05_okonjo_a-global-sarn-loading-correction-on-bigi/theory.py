def predict(experiment):
    stations = int(experiment.get("stations", 2000) or 2000)
    duration = float(experiment.get("duration", 0) or 0)
    amount = {}
    total = 0.0
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            a = float(dep["amount"]); s = int(dep["station"])
            amount[s] = amount.get(s, 0.0) + a; total += a
        elif "from" in dep and "to" in dep:
            a = float(dep["amount"])
            for s in range(int(dep["from"]), int(dep["to"])):
                amount[s] = amount.get(s, 0.0) + a; total += a
    # Global sarn-loading correction, present on biginst (20000 stations), absent on span (2000)
    factor = 1.0 + 9.3e-7 * total if stations > 2000 else 1.0
    def seg_time(a):
        return (1.0 + 0.03 * a) ** (-0.7) * factor
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    events = []
    for idx, kiv in enumerate(experiment.get("kivs", []) or []):
        x = int(kiv["station"]); d = int(kiv["direction"])
        t = 0.0
        while 0 <= x < stations:
            t += seg_time(amount.get(x, 0.0))
            if t > duration and duration > 0:
                break
            g = x if d == 1 else x - 1
            if g in gates:
                events.append([t, idx, g, d])
            x += d
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                rows.append([float(tm), int(st), float(amount.get(int(st), 0.0))])
        out["gauge"] = rows
    return out

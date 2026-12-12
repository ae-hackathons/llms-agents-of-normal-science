def predict(experiment):
    stations = int(experiment.get("stations", 2000) or 2000)
    duration = float(experiment.get("duration", 0) or 0)
    amount = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            amount[int(dep["station"])] = amount.get(int(dep["station"]), 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                amount[s] = amount.get(s, 0.0) + float(dep["amount"])
    def seg_time(a):
        return (1.0 + 0.03 * a) ** (-0.7)
    # Global deficit correction: present on biginst (20000 stations), absent on span.
    # Applies in both directions and regardless of deposit position/visitation.
    instrument = str(experiment.get("instrument", "") or "")
    is_big = (instrument == "biginst") or (stations >= 10000)
    factor = 1.0
    if is_big:
        deficit = 0.0
        for a in amount.values():
            if a:
                deficit += 1.0 - seg_time(a)
        factor = 1.0 + deficit / 20000.0
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    events = []
    for idx, kiv in enumerate(experiment.get("kivs", []) or []):
        x = int(kiv["station"]); d = int(kiv["direction"])
        t = 0.0
        while 0 <= x < stations:
            t += seg_time(amount.get(x, 0.0)) * factor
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

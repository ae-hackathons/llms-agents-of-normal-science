def predict(experiment):
    stations = int(experiment.get("stations", 2000))
    sarn = [0.0] * stations
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"])
            if 0 <= s < stations:
                sarn[s] += amt
        elif "from" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            for s in range(max(0, a), min(stations, b)):
                sarn[s] += amt
    def tau(x):
        s = sarn[x]
        v = 1.0 + 0.020788 * s - 0.00006334 * s * s
        if v <= 0.05:
            v = 0.05
        return 1.0 / v
    gates = list(experiment.get("gates", []) or [])
    events = []
    for kiv, k in enumerate(experiment.get("kivs", []) or []):
        start = int(k["station"]); direction = int(k["direction"])
        t = 0.0; prev = None
        ordered = sorted(gates, reverse=(direction < 0))
        for G in ordered:
            G = int(G)
            if direction > 0:
                if G < start:
                    continue
                if prev is not None and G < prev:
                    break
                xs = range(start, G + 1) if prev is None else range(prev + 1, G + 1)
            else:
                if G >= start:
                    continue
                if prev is not None and G > prev:
                    break
                xs = range(G + 1, start + 1) if prev is None else range(G + 1, prev + 1)
            t += sum(tau(x) for x in xs if 0 <= x < stations)
            events.append([t, kiv, G, direction])
            prev = G
    events.sort(key=lambda e: e[0])
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        rows = []
        for tt in gauges["times"]:
            for st in gauges["stations"]:
                st = int(st)
                rows.append([float(tt), st, sarn[st] if 0 <= st < stations else 0.0])
        out["gauge"] = rows
    return out

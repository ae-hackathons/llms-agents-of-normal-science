def predict(experiment):
    instrument = str(experiment.get("instrument", "") or "")
    known = {"span": 2000, "biginst": 20000, "g2n5000": 5000, "g2n10000": 10000, "g2n20000": 20000, "g2n40000": 40000, "midinst5k": 5000, "testinst2k": 2000, "zofia2000": 2000, "zofia10000": 10000, "zofiaspanlike": 2000, "amara200": 200}
    if experiment.get("stations"):
        stations = int(experiment["stations"])
    elif instrument in known:
        stations = known[instrument]
    else:
        stations = 2000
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
    factor = 1.0
    if instrument != "span":
        deficit = 0.0
        for a in amount.values():
            if a:
                deficit += 1.0 - seg_time(a)
        mean_t = 1.0 - deficit / float(stations)
        if mean_t > 0:
            factor = 1.0 / mean_t
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    events = []
    for idx, kiv in enumerate(experiment.get("kivs", []) or []):
        x = int(kiv["station"]); d = int(kiv["direction"]); t = 0.0
        while 0 <= x < stations:
            if (d == 1 and x >= stations - 1) or (d == -1 and x <= 0):
                break
            t += seg_time(amount.get(x, 0.0)) * factor
            if duration > 0 and t > duration:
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

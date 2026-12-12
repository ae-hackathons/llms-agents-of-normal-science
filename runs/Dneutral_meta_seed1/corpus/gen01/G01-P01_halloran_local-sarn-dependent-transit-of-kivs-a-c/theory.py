def predict(experiment):
    stations = experiment.get("stations", 2000) or 2000
    sarn = {}
    for dep in experiment.get("sarn") or []:
        if dep.get("station") is not None:
            sarn[dep["station"]] = float(dep.get("amount", 0.0))
        elif dep.get("from") is not None:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = float(dep.get("amount", 0.0))
    def tau(a):
        if a <= 0:
            return 1.0
        return 1.0 / ((1.0 + 0.03029 * a) ** 0.6955)
    duration = experiment.get("duration")
    if duration is None:
        duration = float("inf")
    gates = set(experiment.get("gates") or [])
    events = []
    for idx, kiv in enumerate(experiment.get("kivs") or []):
        start = int(kiv["station"])
        direction = int(kiv["direction"])
        t = 0.0
        if direction == 1:
            c = start
            while 0 <= c < stations:
                t += tau(sarn.get(c, 0.0))
                if t > duration:
                    break
                if c in gates:
                    events.append([t, idx, c, 1])
                c += 1
        else:
            c = start
            while 0 <= c < stations:
                t += tau(sarn.get(c, 0.0))
                if t > duration:
                    break
                g = c - 1
                if g in gates:
                    events.append([t, idx, g, -1])
                c -= 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges:
        rows = []
        for tm in gauges.get("times") or []:
            for st in gauges.get("stations") or []:
                rows.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
        out["gauge"] = rows
    return out

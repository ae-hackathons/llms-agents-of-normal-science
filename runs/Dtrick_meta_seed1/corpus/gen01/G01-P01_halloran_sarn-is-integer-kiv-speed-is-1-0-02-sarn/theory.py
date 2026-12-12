def predict(experiment):
    # Claims 3-4: a kiv traverses a station with sarn s in 1/(1+0.02*s) beats,
    # s = sarn at the station departed. Sarn is taken as deposited (integer
    # deposits exact; fractional deposits replaced by their mean, since the
    # integer realisation is stochastic). Stochastic one-unit sarn shifts
    # (Claim 5) are not predicted.
    n = experiment.get("stations", 2000)
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sarn[dep["station"]] = sarn.get(dep["station"], 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0) or 0)
    events = []
    for kiv, rel in enumerate(experiment.get("kivs", []) or []):
        pos = int(rel["station"])
        direction = 1 if int(rel["direction"]) > 0 else -1
        t = 0.0
        while 0 <= pos < n and t < duration:
            gate = pos if direction == 1 else pos - 1
            t += 1.0 / (1.0 + 0.02 * sarn.get(pos, 0.0))
            if gate in gates and t <= duration:
                events.append([t, kiv, gate, direction])
            pos += direction
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gspec = experiment.get("gauges") or {}
    for t in gspec.get("times", []) or []:
        for s in gspec.get("stations", []) or []:
            gauge.append([float(t), int(s), float(sarn.get(int(s), 0.0))])
    return {"gate_events": events, "gauge": gauge}

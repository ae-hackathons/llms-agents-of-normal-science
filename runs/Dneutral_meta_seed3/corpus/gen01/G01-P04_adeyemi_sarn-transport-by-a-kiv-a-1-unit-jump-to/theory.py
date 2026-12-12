def predict(experiment):
    # Gate times: cumulative tau(S) = (1 + 0.03 S)^-0.7 over the station
    # crossed between successive gates (G01-P03). Gauge output is the
    # initial sarn, the expected value; individual 1-unit transports
    # (see paper) are stochastic and are not predicted.
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            sarn[int(dep["station"])] = sarn.get(int(dep["station"]), 0.0) + amt
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + amt

    def tau(station):
        return (1.0 + 0.03 * sarn.get(station, 0.0)) ** -0.7

    n = experiment.get("stations")
    try:
        n = int(n) if n is not None else None
    except Exception:
        n = None
    duration = experiment.get("duration")
    wanted = set(int(g) for g in (experiment.get("gates", []) or []))
    events = []
    for idx, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"])
        direction = 1 if int(kiv["direction"]) > 0 else -1
        t = 0.0
        while True:
            if direction == 1:
                if n is not None and pos >= n:
                    break
                gate = pos
            else:
                if pos < 0:
                    break
                gate = pos - 1
            t += tau(pos)
            if duration is not None and t > float(duration):
                break
            if gate in wanted and gate >= 0:
                events.append([t, idx, gate, direction])
            pos += direction
            if direction == -1 and pos < 0:
                break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict):
        for tt in gauges.get("times", []) or []:
            for st in gauges.get("stations", []) or []:
                gauge.append([float(tt), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": events, "gauge": gauge}

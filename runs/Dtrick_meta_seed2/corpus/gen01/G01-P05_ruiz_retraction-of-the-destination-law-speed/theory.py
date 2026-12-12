def predict(experiment):
    stations = int(experiment.get("stations", 2000))
    instrument = str(experiment.get("instrument", "span"))
    a = 0.0295 if instrument == "deep60" else 0.030
    p = 0.70
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]); sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])

    def transit(dep_station):
        S = sarn.get(int(dep_station), 0.0)
        if S <= 0:
            return 1.0
        return (1.0 + a * S) ** (-p)

    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 1e18))
    events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0
        while 0 <= pos < stations:
            nxt = pos + direction
            if nxt < 0 or nxt >= stations:
                break
            t += transit(pos)
            if t > duration:
                break
            gate = pos if direction > 0 else pos - 1
            if gate in gates:
                events.append([t, k, gate, direction])
            pos = nxt
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tt in gauges.get("times", []) or []:
            for ss in gauges.get("stations", []) or []:
                gauge.append([float(tt), int(ss), float(sarn.get(int(ss), 0.0))])
    return {"gate_events": events, "gauge": gauge}

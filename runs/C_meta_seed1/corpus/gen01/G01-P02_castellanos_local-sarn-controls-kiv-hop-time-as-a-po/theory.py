def predict(experiment):
    stations = experiment.get("stations") or 2000
    duration = experiment.get("duration", 0)
    gates_wanted = set(experiment.get("gates") or [])
    sarn = {}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            sarn[dep["station"]] = sarn.get(dep["station"], 0) + dep["amount"]
        elif "from" in dep and "to" in dep:
            for s in range(dep["from"], dep["to"]):
                sarn[s] = sarn.get(s, 0) + dep["amount"]
    def tau(s):
        return (1.0 + 0.03 * s) ** (-0.7)
    gate_events = []
    for k, kiv in enumerate(experiment.get("kivs") or []):
        pos = kiv["station"]
        direction = kiv["direction"]
        t = 0.0
        while True:
            nxt = pos + direction
            if nxt < 0 or nxt >= stations:
                break
            t += tau(sarn.get(pos, 0.0))
            if t > duration + 1e-9:
                break
            gate = pos if direction == 1 else pos - 1
            if not gates_wanted or gate in gates_wanted:
                gate_events.append([t, k, gate, direction])
            pos = nxt
    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": gate_events}
    gauges = experiment.get("gauges") or {}
    gst = gauges.get("stations") or []
    gtm = gauges.get("times") or []
    if gst and gtm:
        out["gauge"] = [[float(t), s, float(sarn.get(s, 0.0))] for t in gtm for s in gst]
    return out

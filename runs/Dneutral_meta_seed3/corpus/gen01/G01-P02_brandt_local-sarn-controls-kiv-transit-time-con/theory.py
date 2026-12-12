def predict(experiment):
    # Build sarn map (static).
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sarn[int(dep["station"])] = float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = float(dep["amount"])
    n = experiment.get("stations")
    try:
        n = int(n)
    except Exception:
        n = None
    def tau(s_amount):
        a = float(s_amount)
        if a <= 0:
            return 1.0
        return (1.0 + 0.0305 * a) ** (-0.6913)
    wanted = set()
    for g in experiment.get("gates", []) or []:
        wanted.add(int(g))
    duration = float(experiment.get("duration", 0) or 0)
    events = []
    for idx, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"])
        direction = 1 if int(kiv["direction"]) > 0 else -1
        t = 0.0
        while True:
            nxt = pos + direction
            if n is not None and not (0 <= nxt < n):
                break
            if n is None and nxt < 0:
                break
            t += tau(sarn.get(pos, 0.0))
            if duration and t > duration:
                break
            gate = pos if direction > 0 else pos - 1
            if gate in wanted:
                events.append([t, idx, gate, direction])
            pos = nxt
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge_out = []
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict):
        for tt in gauges.get("times", []) or []:
            for ss in gauges.get("stations", []) or []:
                gauge_out.append([float(tt), int(ss), float(sarn.get(int(ss), 0.0))])
    return {"gate_events": events, "gauge": gauge_out}

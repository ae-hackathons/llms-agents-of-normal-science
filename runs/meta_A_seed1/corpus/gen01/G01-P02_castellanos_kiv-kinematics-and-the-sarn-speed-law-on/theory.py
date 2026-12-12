def predict(experiment):
    N = experiment.get("stations") or 200
    sarn = {}
    total = 0.0
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s = dep["station"]; amt = float(dep.get("amount", 0.0))
            sarn[s] = sarn.get(s, 0.0) + amt; total += amt
        elif "from" in dep:
            amt = float(dep.get("amount", 0.0))
            for s in range(dep["from"], dep["to"]):
                sarn[s] = sarn.get(s, 0.0) + amt; total += amt
    G = 1.0 + 5.8e-5 * total
    gates_wanted = set(experiment.get("gates") or [])
    duration = float(experiment.get("duration") or 0.0)
    events = []
    for kiv_id, kiv in enumerate(experiment.get("kivs") or []):
        cur = int(kiv["station"]); direction = int(kiv["direction"])
        t = 0.0
        while True:
            a = sarn.get(cur, 0.0)
            dt = G * (1.0 + a / 34.5) ** (-0.715)
            t += dt
            if t > duration + 1e-9:
                break
            gate = cur if direction == 1 else (cur - 1) % N
            if gate in gates_wanted:
                events.append([t, kiv_id, gate, direction])
            cur = (cur + direction) % N
    events.sort(key=lambda e: e[0])
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    gst = gauges.get("stations") or []
    gtm = gauges.get("times") or []
    if gst and gtm:
        out["gauge"] = [[float(t), int(s), float(sarn.get(int(s), 0.0))] for t in gtm for s in gst]
    return out

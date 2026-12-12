def predict(experiment):
    N = int(experiment["stations"])
    a = 34.1
    p = 0.710
    sigma = [0.0] * N
    for dep in experiment.get("sarn", []):
        if "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sigma[s % N] += dep["amount"]
        else:
            sigma[int(dep["station"]) % N] += dep["amount"]
    raw = [(1.0 + s / a) ** (-p) for s in sigma]
    Z = sum(raw) / N
    tau = [r / Z for r in raw]
    gates = set(int(g) for g in experiment.get("gates", []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for i, kiv in enumerate(experiment.get("kivs", [])):
        s = int(kiv["station"]) % N
        d = 1 if kiv["direction"] >= 0 else -1
        t = 0.0
        while True:
            t += tau[s]
            if t > duration:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, i, g, d])
            s = (s + d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gg = experiment.get("gauges", {}) or {}
    stations = gg.get("stations", []) or []
    times = gg.get("times", []) or []
    if stations and times:
        gauge = []
        for tt in times:
            for st in stations:
                gauge.append([float(tt), int(st), sigma[int(st) % N]])
        out["gauge"] = gauge
    return out

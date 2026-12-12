def predict(experiment):
    N = int(experiment["stations"])
    a = 32.3
    p = 0.683
    sigma = [0.0] * N
    for dep in experiment.get("sarn", []):
        if "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sigma[s] += dep["amount"]
        else:
            sigma[int(dep["station"])] += dep["amount"]
    x = [1.0 + s / a for s in sigma]
    Z = sum(v ** (-p) for v in x) / N
    tau = [v ** (-p) / Z for v in x]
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
    gauge = []
    gg = experiment.get("gauges", {}) or {}
    for tt in gg.get("times", []):
        for st in gg.get("stations", []):
            gauge.append([float(tt), int(st), sigma[int(st) % N]])
    out = {"gate_events": events}
    if gauge:
        out["gauge"] = gauge
    return out

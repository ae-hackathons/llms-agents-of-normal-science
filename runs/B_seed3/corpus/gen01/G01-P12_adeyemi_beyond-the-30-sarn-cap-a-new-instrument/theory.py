def predict(experiment):
    inst = experiment.get("instrument", "span")
    if inst == "span_hi60":
        c, p = 0.02996, 0.6964
    else:
        c, p = 0.0303, 0.695
    N = experiment.get("stations", 2000)
    sarn = {}
    for s in experiment.get("sarn", []):
        if "from" in s:
            for k in range(int(s["from"]), int(s["to"])):
                sarn[k] = sarn.get(k, 0) + s["amount"]
        else:
            sarn[int(s["station"])] = sarn.get(int(s["station"]), 0) + s["amount"]
    def tau(st):
        n = int(round(sarn.get(st, 0)))
        return (1 + c * n) ** (-p)
    T = float(experiment["duration"])
    gates = experiment.get("gates", [])
    ev = []
    for i, kv in enumerate(experiment.get("kivs", [])):
        s0, d = int(kv["station"]), int(kv["direction"])
        t = 0.0; pos = s0
        steps = int(T) + 5
        for _ in range(steps):
            t += tau(pos)
            if t > T: break
            g = pos if d == 1 else pos - 1
            if g in gates:
                ev.append([round(t, 5), i, g, d])
            pos += d
            if pos < 0 or pos >= N: break
    ev.sort(key=lambda r: r[0])
    return {"gate_events": ev}

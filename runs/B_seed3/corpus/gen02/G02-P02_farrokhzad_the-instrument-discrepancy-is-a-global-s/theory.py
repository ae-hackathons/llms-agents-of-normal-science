def predict(experiment):
    N = int(experiment.get("stations", 2000))
    sarn = {}
    for s in experiment.get("sarn", []):
        if "from" in s:
            for k in range(int(s["from"]), int(s["to"])):
                sarn[k] = sarn.get(k, 0) + float(s["amount"])
        else:
            k = int(s["station"])
            sarn[k] = sarn.get(k, 0) + float(s["amount"])
    S = sum(sarn.values())
    rho = S / N
    F = 1.0 + 0.01216 * rho + 0.0006 * rho * rho
    def tau(st):
        n = int(round(sarn.get(st, 0.0)))
        return (1.0 + 0.0303 * n) ** (-0.695) * F
    T = float(experiment["duration"])
    gates = set(experiment.get("gates", []))
    ev = []
    for i, kv in enumerate(experiment.get("kivs", [])):
        s0, d = int(kv["station"]), int(kv["direction"])
        t = 0.0
        pos = s0
        for _ in range(int(T) + 5):
            t += tau(pos)
            if t > T:
                break
            g = pos if d == 1 else pos - 1
            if g in gates:
                ev.append([round(t, 5), i, g, d])
            pos += d
            if pos < 0 or pos >= N:
                break
    ev.sort(key=lambda r: r[0])
    return {"gate_events": ev}

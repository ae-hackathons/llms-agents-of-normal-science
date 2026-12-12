def predict(experiment):
    """Noise-free prediction for the closed-circuit laboratory (G01-P05).

    sarn is a static scalar field.  A kiv spends T_s = w(sigma_s)/Z beats
    traversing station s, where
        w(x) = (1 + x/32.3) ** (-0.683),
        Z    = (1/N) * sum_{j=0}^{N-1} w(sigma_j),
    N being the total number of stations of the instrument (not the
    accessible window).  Hence sum_s T_s = N: every lap costs exactly N
    beats and uniform sarn has no effect.  A gate is recorded on arrival:
    direction +1 from station s records gate s; direction -1 records
    gate s-1.
    """
    N = int(experiment["stations"])
    sigma = [0.0] * N
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep["amount"])
        if "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sigma[s % N] += amt
        else:
            sigma[int(dep["station"]) % N] += amt

    a, p = 32.3, 0.683
    w = [(1.0 + s / a) ** (-p) for s in sigma]
    Z = sum(w) / N
    if Z <= 0.0:
        Z = 1.0
    tau = [x / Z for x in w]

    gates = set(int(g) for g in experiment.get("gates", []) or [])
    duration = float(experiment.get("duration", 0.0))
    events = []
    for i, kiv in enumerate(experiment.get("kivs", []) or []):
        s = int(kiv["station"]) % N
        d = 1 if int(kiv["direction"]) >= 0 else -1
        t = 0.0
        while True:
            t += tau[s]
            if t > duration + 1e-12:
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
        rows = []
        for tt in times:
            for st in stations:
                rows.append([float(tt), int(st), sigma[int(st) % N]])
        out["gauge"] = rows
    return out

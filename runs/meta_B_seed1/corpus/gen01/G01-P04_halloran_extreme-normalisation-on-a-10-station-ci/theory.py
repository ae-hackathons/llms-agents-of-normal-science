def predict(experiment):
    # Law: tau_i = f(s_i) / <f>,  f(s) = (1 + 0.03*s) ** -0.7,
    # where <f> is the arithmetic mean of f over ALL N stations of the circuit.
    # Deposit semantics (measured): amounts at a station ADD (overlapping
    # deposits sum before f is applied); a range {"from": a, "to": b} expands
    # literally as range(a, b), so a >= b deposits NOTHING (it does not wrap).
    # Sarn is static; gauge reading = total deposited sarn at that station.
    def f(s):
        return (1.0 + 0.03 * float(s)) ** (-0.7)
    n = int(experiment.get("stations") or 1000000)
    sarn = {}
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]) % n
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            for st in range(a, b):  # empty when b <= a: no wrap-around
                stn = st % n
                sarn[stn] = sarn.get(stn, 0.0) + amt
    if sarn:
        avgf = ((n - len(sarn)) * f(0.0) + sum(f(v) for v in sarn.values())) / n
    else:
        avgf = f(0.0)
    def tau(st):
        return f(sarn.get(st, 0.0)) / avgf
    gates = set(int(g) % n for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    gate_events = []
    for ki, kiv in enumerate(experiment.get("kivs") or []):
        cell = int(kiv["station"]) % n
        direction = int(kiv["direction"])
        t = 0.0
        max_steps = int(duration * 3) + 10000
        for _ in range(max_steps):
            t += tau(cell)
            if t > duration:
                break
            gate = cell if direction == 1 else (cell - 1) % n
            if gate in gates:
                gate_events.append([t, ki, gate, direction])
            cell = (cell + direction) % n
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tm in gauges.get("times") or []:
            for st in gauges.get("stations") or []:
                gauge.append([float(tm), int(st), float(sarn.get(int(st) % n, 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

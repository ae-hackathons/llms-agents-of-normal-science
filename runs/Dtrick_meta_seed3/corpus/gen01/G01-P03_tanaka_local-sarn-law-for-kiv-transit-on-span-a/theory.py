def predict(experiment):
    # Local law: crossing time tau(s) for sarn s in the cell being crossed.
    # Quartic fit to measured tau table, 0<=s<=30 (see paper).
    def tau(s):
        if s <= 0:
            return 0.99989
        if s >= 30:
            s = 30.0
        return (0.999893 - 0.0209956461 * s + 0.000504973537 * s * s
                - 9.75980770e-06 * s * s * s + 9.49916508e-08 * s * s * s * s)
    stations = experiment.get("stations") or 2000
    # Build sarn map, handling both {"station":..} and {"from","to"} deposits.
    sarn = {}
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            sarn[int(dep["station"])] = sarn.get(int(dep["station"]), 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for kiv_idx, kiv in enumerate(experiment.get("kivs") or []):
        cur = int(kiv["station"])
        direction = int(kiv["direction"])
        t = 0.0
        # Safety bound on steps.
        for _ in range(100000):
            if cur < 0 or cur >= int(stations):
                break
            t += tau(sarn.get(cur, 0.0))
            if t > duration + 1e-9:
                break
            gate = cur if direction == 1 else cur - 1
            if gate in gates:
                events.append([t, kiv_idx, gate, direction])
            cur += direction
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    return {"gate_events": events}

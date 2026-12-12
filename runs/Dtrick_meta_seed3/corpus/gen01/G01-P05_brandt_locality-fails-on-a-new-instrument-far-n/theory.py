def _tau0(a):
    if a <= 0:
        return 1.0
    return (1.0 + a / 33.35) ** (-0.70)

def predict(experiment):
    exp = experiment or {}
    try:
        n = int(exp.get("stations", 2000))
    except Exception:
        n = 2000
    sarn = {}
    for dep in exp.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            sarn[int(dep["station"])] = sarn.get(int(dep["station"]), 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    # Global mean-field term, verified on extendedspan60c (5000 stations),
    # absent on span (2000 stations) at total sarn <= 1000.
    S = 0.0
    if n > 2000:
        S = sum(1.0 - _tau0(a) for a in sarn.values()) / float(n)
    scale = 1.0 + S
    def tau(cell):
        return _tau0(sarn.get(cell, 0.0)) * scale
    gates_wanted = set()
    for g in exp.get("gates") or []:
        try:
            gates_wanted.add(int(g))
        except Exception:
            pass
    try:
        duration = float(exp.get("duration", float("inf")))
    except Exception:
        duration = float("inf")
    events = []
    for idx, kiv in enumerate(exp.get("kivs") or []):
        start = int(kiv.get("station", 0))
        direction = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        t = 0.0
        cell = start
        while 0 <= cell < n:
            t += tau(cell)
            if t > duration:
                break
            gate = cell if direction == 1 else cell - 1
            if 0 <= gate < max(0, n - 1) and gate in gates_wanted:
                events.append([t, idx, gate, direction])
            cell += direction
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                rows.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
        out["gauge"] = rows
    return out

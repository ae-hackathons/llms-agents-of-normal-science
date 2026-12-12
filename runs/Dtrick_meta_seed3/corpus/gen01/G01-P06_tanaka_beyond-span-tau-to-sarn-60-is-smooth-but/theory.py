TABLE = [(0.0,0.99989),(0.2,0.99675),(0.5,0.99032),(0.8,0.983383),(1.0,0.97953),(1.5,0.969055),(2.0,0.96000),(3.0,0.941661),(4.0,0.92368),(5.0,0.906477),(8.0,0.85988),(12.0,0.80643),(16.0,0.76024),(20.0,0.72013),(24.0,0.68430),(30.0,0.63795)]

def _tau(s):
    if s <= 0:
        return 1.0
    for (x0, y0), (x1, y1) in zip(TABLE, TABLE[1:]):
        if x0 <= s <= x1:
            return y0 + (y1 - y0) * (s - x0) / (x1 - x0)
    return (1.0 + s / 33.35) ** (-0.70)

def predict(experiment):
    # span-only local law (see paper Claim 5); not claimed for deep/deep60
    exp = experiment or {}
    # If a non-span instrument is specified, still return the span law as a
    # baseline; the paper explicitly flags this as missing a correction.
    stations = exp.get("stations")
    try:
        n = int(stations) if stations is not None else 10**9
    except Exception:
        n = 10**9
    sarn = {}
    for dep in exp.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            sarn[int(dep["station"])] = sarn.get(int(dep["station"]), 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    gates_wanted = set()
    for g in exp.get("gates") or []:
        try:
            gates_wanted.add(int(g))
        except Exception:
            pass
    duration = exp.get("duration")
    try:
        duration = float(duration) if duration is not None else float("inf")
    except Exception:
        duration = float("inf")
    events = []
    for kiv_index, kiv in enumerate(exp.get("kivs") or []):
        start = int(kiv.get("station", 0))
        direction = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        t = 0.0
        cell = start
        while 0 <= cell < n:
            t += _tau(sarn.get(cell, 0.0))
            if t > duration:
                break
            gate = cell if direction == 1 else cell - 1
            if 0 <= gate < max(0, n - 1) and gate in gates_wanted:
                events.append([t, kiv_index, gate, direction])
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

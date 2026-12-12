def predict(experiment):
    exp = experiment or {}
    try:
        stations = int(exp.get("stations", 2000))
    except Exception:
        stations = 2000
    inst = str(exp.get("instrument", "") or "").lower()
    params = {
        "span": (0.03019323, 0.69721),
        "span60": (0.02993621, 0.69444779),
        "highsarnx": (0.03011632, 0.69545062),
        "highspan": (0.03011632, 0.69545062),
    }
    a, b = params.get(inst, (0.0300, 0.6950))
    sarn = {}
    for dep in exp.get("sarn") or []:
        if not isinstance(dep, dict):
            continue
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    gates = set()
    for g in exp.get("gates") or []:
        try: gates.add(int(g))
        except Exception: pass
    dur = exp.get("duration")
    duration = float("inf") if dur is None else float(dur)
    def tau(s):
        return (1.0 + a * float(s)) ** (-b) if s > 0 else 1.0
    events = []
    for idx, kv in enumerate(exp.get("kivs") or []):
        if not isinstance(kv, dict): continue
        pos = int(kv.get("station", 0)); direction = 1 if int(kv.get("direction", 1)) >= 0 else -1
        t = 0.0
        for _ in range(stations + 3):
            if pos < 0 or pos >= stations: break
            t += tau(sarn.get(pos, 0.0))
            if t > duration: break
            dest = pos + direction
            gate = pos if direction == 1 else dest
            if gate in gates:
                events.append([t, idx, gate, direction])
            pos = dest
            if pos < 0 or pos >= stations: break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        gauge = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                gauge.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
        out["gauge"] = gauge
    return out

def predict(experiment):
    exp = experiment or {}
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
    T = sum(sarn.values())
    inst = str(exp.get("instrument", "") or "").lower()
    ST = {"span": 2000, "span60": 2000, "highspan": 5000, "highsarnx": 5000, "span5k": 5000,
          "per30win2000": 2000, "total1000null2000": 2000}
    try:
        stations = int(exp.get("stations", ST.get(inst, 2000)))
    except Exception:
        stations = 2000
    if stations <= 0:
        stations = 2000
    if inst == "span":
        scale = 0.09
    else:
        scale = 2000.0 / stations
    cT = 8.6e-6 * scale
    csT = 2.5e-7 * scale
    def tau(s):
        arg = 1.0 + 0.03000 * float(s) - cT * T - csT * float(s) * T
        if arg < 0.05:
            arg = 0.05
        return arg ** (-0.7)
    gates = set()
    for g in exp.get("gates") or []:
        try:
            gates.add(int(g))
        except Exception:
            pass
    dur = exp.get("duration")
    duration = float("inf") if dur is None else float(dur)
    events = []
    for idx, kv in enumerate(exp.get("kivs") or []):
        if not isinstance(kv, dict):
            continue
        pos = int(kv.get("station", 0)); direction = 1 if int(kv.get("direction", 1)) >= 0 else -1; t = 0.0
        for _ in range(stations + 3):
            if pos < 0 or pos >= stations:
                break
            t += tau(sarn.get(pos, 0.0))
            if t > duration:
                break
            dest = pos + direction; gate = pos if direction == 1 else dest
            if gate in gates:
                events.append([t, idx, gate, direction])
            pos = dest
            if pos < 0 or pos >= stations:
                break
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

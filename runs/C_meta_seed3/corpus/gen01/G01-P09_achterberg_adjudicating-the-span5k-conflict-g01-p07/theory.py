def predict(experiment):
    exp = experiment or {}
    try:
        stations = int(exp.get("stations", 2000))
    except Exception:
        stations = 2000
    # Corrected per-instrument a in tau=(1+a*s)^-0.7 (b=0.7 universal).
    # span5k is 0.02985 (G01-P08 runs, weighted), not G01-P07's 0.03022.
    A = {"span": 0.03003, "span60": 0.029616, "highspan": 0.029877,
         "highsarnx": 0.029829, "span5k": 0.02985}
    name = str(exp.get("instrument", "") or "").lower()
    if name in A:
        a_coef = A[name]
    else:
        # uncalibrated null-window / per-60 instrument: a = 0.0300 - 0.75/N
        a_coef = 0.0300 - 0.75 / max(stations, 1)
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
        try:
            gates.add(int(g))
        except Exception:
            pass
    dur = exp.get("duration")
    duration = float("inf") if dur is None else float(dur)
    def tau(s):
        return (1.0 + a_coef * float(s)) ** (-0.7) if s > 0 else 1.0
    events = []
    for idx, kv in enumerate(exp.get("kivs") or []):
        if not isinstance(kv, dict):
            continue
        pos = int(kv.get("station", 0)); direction = 1 if int(kv.get("direction", 1)) >= 0 else -1
        t = 0.0
        for _ in range(stations + 3):
            if pos < 0 or pos >= stations:
                break
            t += tau(sarn.get(pos, 0.0))
            if t > duration:
                break
            dest = pos + direction
            gate = pos if direction == 1 else dest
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

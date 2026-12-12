def predict(experiment):
    exp = experiment or {}
    st = exp.get("stations", 2000)
    if isinstance(st, (list, tuple)):
        n_stations = int(st[1]) if len(st) >= 2 else int(st[0])
        base = int(st[0]) if len(st) >= 2 else 0
    else:
        try:
            n_stations = int(st)
        except Exception:
            n_stations = 2000
        base = 0
    sarn = {}
    for dep in exp.get("sarn", []) or []:
        if not isinstance(dep, dict):
            continue
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            sarn[int(dep["station"])] = sarn.get(int(dep["station"]), 0.0) + amt
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + amt
    gates_wanted = set()
    for g in exp.get("gates", []) or []:
        try:
            gates_wanted.add(int(g))
        except Exception:
            pass
    duration = float(exp.get("duration", 0.0) or 0.0)
    def tau(s):
        return (1.0 + 0.0306 * float(s)) ** (-0.69)
    gate_events = []
    for kiv_id, kv in enumerate(exp.get("kivs", []) or []):
        if not isinstance(kv, dict):
            continue
        pos = int(kv.get("station", 0))
        direction = 1 if int(kv.get("direction", 1)) >= 0 else -1
        t = 0.0
        for _ in range(n_stations + 3):
            if pos < base or pos >= base + n_stations:
                break
            t += tau(sarn.get(pos, 0.0))
            if t > duration:
                break
            new_pos = pos + direction
            gate = new_pos - 1 if direction == 1 else new_pos
            if gate in gates_wanted:
                gate_events.append([t, kiv_id, gate, direction])
            pos = new_pos
            if pos < base or pos >= base + n_stations:
                break
    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": gate_events}
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        gauge = []
        for tm in gauges["times"]:
            for s in gauges["stations"]:
                gauge.append([float(tm), int(s), float(sarn.get(int(s), 0.0))])
        out["gauge"] = gauge
    return out

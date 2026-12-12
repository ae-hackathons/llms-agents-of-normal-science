def predict(experiment):
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def tau(cell):
        s = sarn.get(int(cell), 0.0)
        return (1.0 + 0.03 * s) ** -0.7 if s > 0 else 1.0
    n_stations = experiment.get("stations")
    try:
        n_stations = int(n_stations) if n_stations is not None else None
    except Exception:
        n_stations = None
    duration = experiment.get("duration")
    gates_wanted = set(int(g) for g in (experiment.get("gates", []) or []))
    gate_events = []
    for kiv, rel in enumerate(experiment.get("kivs", []) or []):
        start = int(rel["station"]); direction = int(rel["direction"])
        if direction == 0:
            continue
        t = 0.0; cell = start; steps = 0
        while steps < 10000:
            steps += 1
            if direction == 1:
                if n_stations is not None and cell >= n_stations:
                    break
                gate = cell
            else:
                if cell < 0:
                    break
                gate = cell - 1
            t += tau(cell)
            if duration is not None and t > float(duration):
                break
            if gate in gates_wanted and gate >= 0:
                gate_events.append([t, kiv, gate, direction])
            cell += direction
            if direction == -1 and cell < 0:
                break
            if n_stations is None and duration is None:
                if direction == 1 and gates_wanted and cell > max(gates_wanted) + 1:
                    break
                if direction == -1 and gates_wanted and cell < min(gates_wanted):
                    break
                if not gates_wanted:
                    break
    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []; gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict):
        for time in gauges.get("times", []) or []:
            for st in gauges.get("stations", []) or []:
                gauge.append([float(time), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

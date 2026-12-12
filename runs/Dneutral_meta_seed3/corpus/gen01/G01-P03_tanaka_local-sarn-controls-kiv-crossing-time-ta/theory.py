def predict(experiment):
    # Sarn amount per station, default 0
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            sarn[int(dep["station"])] = sarn.get(int(dep["station"]), 0.0) + amt
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + amt

    def tau(s):
        return (1.0 + 0.03 * sarn.get(s, 0.0)) ** -0.7

    n_stations = experiment.get("stations")
    try:
        n_stations = int(n_stations) if n_stations is not None else None
    except Exception:
        n_stations = None
    duration = experiment.get("duration")
    gates_wanted = set(int(g) for g in (experiment.get("gates", []) or []))
    gate_events = []
    for kiv, rel in enumerate(experiment.get("kivs", []) or []):
        start = int(rel["station"])
        direction = int(rel["direction"])
        t = 0.0
        cell = start
        while True:
            if direction == 1:
                if n_stations is not None and cell >= n_stations:
                    break
                gate = cell  # crossing cell rightward ends at gate cell
            else:
                if cell < 0:
                    break
                gate = cell - 1  # crossing cell leftward ends at gate cell-1
            t += tau(cell)
            if duration is not None and t > float(duration):
                break
            if gate in gates_wanted and gate >= 0:
                gate_events.append([t, kiv, gate, direction])
            cell += direction
            # Leftward crossing of cell 0 exits with no gate; loop will stop
            # after adding its tau because next cell is -1.
            if direction == -1 and cell < 0:
                break
    gauge = []
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict):
        for time in gauges.get("times", []) or []:
            for st in gauges.get("stations", []) or []:
                gauge.append([float(time), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

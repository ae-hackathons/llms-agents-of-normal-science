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
    def init_p(cell):
        s = sarn.get(int(cell), 0.0)
        if s <= 0:
            return 0.0
        return min(0.02349 * (s ** 0.25505), 0.9)
    n_stations = experiment.get("stations")
    try:
        n_stations = int(n_stations) if n_stations is not None else None
    except Exception:
        n_stations = None
    duration = experiment.get("duration")
    gates_wanted = set(int(g) for g in (experiment.get("gates", []) or []))
    gauges = experiment.get("gauges") or {}
    gauge_times = []
    if isinstance(gauges, dict):
        gauge_times = [float(t) for t in (gauges.get("times", []) or [])]
    max_time = 0.0
    if duration is not None:
        max_time = max(max_time, float(duration))
    if gauge_times:
        max_time = max(max_time, max(gauge_times))
    DELAY = 5.5
    gate_events = []
    contrib = []
    for kiv, rel in enumerate(experiment.get("kivs", []) or []):
        start = int(rel["station"]); direction = int(rel["direction"])
        if direction == 0:
            continue
        cells = []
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
            entry = t
            t += tau(cell)
            exit_t = t
            cells.append((cell, entry, exit_t, gate))
            if gate in gates_wanted and gate >= 0 and (duration is None or exit_t <= float(duration)):
                gate_events.append([exit_t, kiv, gate, direction])
            cell += direction
            if direction == -1 and cell < 0:
                break
            if n_stations is None and duration is not None and t > float(duration) + DELAY + 2:
                break
            if n_stations is None and duration is None and cells and t > max_time + DELAY + 2 and not gates_wanted:
                break
        free_mass = 1.0
        busy = []
        busy_idx = 0
        for (cell_st, entry, exit_t, gate) in cells:
            while busy_idx < len(busy) and busy[busy_idx][0] <= entry:
                free_mass += busy[busy_idx][1]
                busy_idx += 1
            if sarn.get(cell_st, 0.0) <= 0:
                continue
            e = init_p(cell_st) * free_mass
            if e <= 0:
                continue
            deposit = exit_t + DELAY
            dest = None
            for (c2, e2, x2, g2) in cells:
                if e2 <= deposit < x2:
                    dest = c2
                    break
            contrib.append((exit_t, cell_st, -e))
            if dest is not None:
                contrib.append((deposit, dest, e))
            free_mass -= e
            busy.append([deposit, e])
    gate_events.sort(key=lambda ev: (ev[0], ev[1], ev[2]))
    gauge = []
    if isinstance(gauges, dict):
        for tt in gauges.get("times", []) or []:
            for st in gauges.get("stations", []) or []:
                st = int(st); tt = float(tt)
                val = float(sarn.get(st, 0.0))
                for (ct, cs, d) in contrib:
                    if cs == st and ct < tt:
                        val += d
                gauge.append([tt, st, val])
    return {"gate_events": gate_events, "gauge": gauge}

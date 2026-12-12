import bisect

def predict(experiment):
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"])
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def tau(cell):
        s = sarn.get(int(cell), 0.0)
        return (1.0 + 0.03 * s) ** -0.7 if s > 0 else 1.0
    def init_p(cell):
        s = sarn.get(int(cell), 0.0)
        return 0.0 if s <= 0 else 0.0258 + 0.00105 * s
    try:
        n_stations = int(experiment["stations"]) if experiment.get("stations") is not None else None
    except Exception:
        n_stations = None
    duration = experiment.get("duration")
    gates_wanted = set(int(g) for g in (experiment.get("gates", []) or []))
    gauges = experiment.get("gauges") or {}
    gauge_times = [float(t) for t in gauges.get("times", [])] if isinstance(gauges, dict) else []
    need_time = 0.0
    if duration is not None:
        need_time = max(need_time, float(duration))
    if gauge_times:
        need_time = max(need_time, max(gauge_times))
    DELAY = 5.5
    gate_events = []
    contrib = []
    for kiv, rel in enumerate(experiment.get("kivs", []) or []):
        start = int(rel["station"])
        direction = int(rel["direction"])
        if direction == 0:
            continue
        if direction == 1:
            ahead = [g for g in gates_wanted if g >= start]
            last_gate = max(ahead) if ahead else None
        else:
            ahead = [g for g in gates_wanted if g < start]
            last_gate = min(ahead) if ahead else None
        cells = []
        entries = []
        t = 0.0
        cell = start
        for _ in range(100000):
            if direction == 1 and n_stations is not None and cell >= n_stations:
                break
            if direction == -1 and cell < 0:
                break
            gate = cell if direction == 1 else cell - 1
            entry = t
            t += tau(cell)
            cells.append((cell, entry, t))
            entries.append(entry)
            if gate in gates_wanted and gate >= 0 and (duration is None or t <= float(duration)):
                gate_events.append([t, kiv, gate, direction])
            gates_done = last_gate is None or (direction == 1 and cell >= last_gate) or (direction == -1 and cell <= last_gate + 1)
            if t > need_time + DELAY + 2 and gates_done:
                break
            if need_time == 0.0 and not gates_wanted:
                break
            cell += direction
            if direction == -1 and cell < 0:
                break
        pending = []
        for (cell_st, entry, exit_t) in cells:
            pending = [(d, e) for (d, e) in pending if d > entry]
            if sarn.get(cell_st, 0.0) <= 0:
                continue
            free_mass = 1.0 - sum(e for (_, e) in pending)
            e = init_p(cell_st) * free_mass
            if e <= 0:
                continue
            deposit = exit_t + DELAY
            idx = bisect.bisect_right(entries, deposit) - 1
            dest = cells[idx][0] if idx >= 0 and deposit < cells[idx][2] else None
            contrib.append((exit_t, cell_st, -e))
            if dest is not None:
                contrib.append((deposit, dest, e))
            pending.append((deposit, e))
    gate_events.sort(key=lambda ev: (ev[0], ev[1], ev[2]))
    gauge = []
    if isinstance(gauges, dict):
        for tt in gauges.get("times", []) or []:
            tt = float(tt)
            for st in gauges.get("stations", []) or []:
                st = int(st)
                val = float(sarn.get(st, 0.0))
                for (ct, cs, d) in contrib:
                    if cs == st and ct < tt:
                        val += d
                gauge.append([tt, st, val])
    return {"gate_events": gate_events, "gauge": gauge}

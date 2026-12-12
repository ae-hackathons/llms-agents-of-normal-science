def predict(experiment):
    exp = experiment or {}
    name = str(exp.get("instrument", "") or "")
    try:
        n = int(exp.get("stations")) if exp.get("stations") is not None else 2000
    except Exception:
        n = 2000
    if n <= 0:
        n = 2000
    sarn = {}
    for dep in exp.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]); sarn[s] = sarn.get(s, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def f(a):
        return (1.0 + 0.03 * a) ** (-0.70) if a > 0 else 1.0
    if name == "span":
        mean_f = 1.0; n_cells = 2000
    else:
        n_cells = n; total_S = 0.0
        for st, a in sarn.items():
            if 0 <= st < n: total_S += 1.0 - f(a)
        mean_f = 1.0 - total_S / float(n)
        if mean_f <= 0: mean_f = 1e-12
    gates_wanted = set()
    for g in exp.get("gates") or []:
        try: gates_wanted.add(int(g))
        except Exception: pass
    try: duration = float(exp.get("duration"))
    except Exception: duration = float("inf")
    kivs = exp.get("kivs") or []
    # Pass 1: base trajectories, recording (cell, t_in, t_out) per kiv
    base = []
    for kv in kivs:
        start = int(kv.get("station", 0)); direction = 1 if int(kv.get("direction", 1)) >= 0 else -1
        t = 0.0; cell = start; traj = []
        while 0 <= cell < n_cells and len(traj) < 200000:
            dt = f(sarn.get(cell, 0.0)) / mean_f
            traj.append((cell, t, t + dt)); t += dt; cell += direction
            if t > duration + 1000: break
        base.append((start, direction, traj))
    # co-location count per (kiv, cell index in its traj) from time overlap of same cell
    # index cells by station for speed
    by_cell = {}
    for ki, (_, _, traj) in enumerate(base):
        for ci, (cell, tin, tout) in enumerate(traj):
            by_cell.setdefault(cell, []).append((tin, tout, ki, ci))
    co = [[1]*len(traj) for (_, _, traj) in base]
    for cell, lst in by_cell.items():
        for i in range(len(lst)):
            tin, tout, ki, ci = lst[i]
            c = 1
            for j in range(len(lst)):
                if j != i and lst[j][0] < tout and tin < lst[j][1]: c += 1
            co[ki][ci] = c
    import math
    def d_inf(a, c):
        if a <= 0: return 0.0
        x = math.sqrt(1.0 + 0.03 * a)
        phase = ((x - 1.06) / 0.12) % 1.0
        saw = 1.0 - phase
        envelope = math.exp(-max(0.0, a - 5.0) / 60.0)
        amp = 0.0007 + max(0, c - 1) * 0.000525
        return amp * saw * envelope
    events = []
    for ki, (start, direction, traj) in enumerate(base):
        t = 0.0; state = 0.0
        for ci, (cell, tin, tout) in enumerate(traj):
            a = sarn.get(cell, 0.0); c = co[ki][ci]
            if a > 0:
                target = d_inf(a, c)
                state += (target - state) * (1.0 - math.exp(-1.0/4.0))
                deficit = state
            else:
                state += (0.0 - state) * (1.0 - math.exp(-1.0/2.5))
                deficit = 0.25 * state
            dt = f(a) / mean_f - deficit
            if dt < 0.05: dt = 0.05
            t += dt
            if t > duration: break
            gate = cell if direction == 1 else cell - 1
            if gate in gates_wanted:
                events.append([t, ki, gate, direction])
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

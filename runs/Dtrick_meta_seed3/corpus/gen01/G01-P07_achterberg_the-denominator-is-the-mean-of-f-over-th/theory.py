def predict(experiment):
    exp = experiment or {}
    # N = instrument's TOTAL station count. For span the window (2000) is not
    # the total: measurements bound its effective N above ~2e4, so it is
    # treated as unnormalised within its accessible range.
    name = str(exp.get("instrument", "") or "")
    try:
        n = int(exp.get("stations")) if exp.get("stations") is not None else 2000
    except Exception:
        n = 2000
    if name == "span":
        n = 10 ** 9
    if n <= 0:
        n = 2000
    sarn = {}
    for dep in exp.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"])
            sarn[s] = sarn.get(s, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def f(a):
        if a <= 0:
            return 1.0
        return (1.0 + 0.03 * a) ** (-0.70)
    # mean_f = 1 - (1/N) * sum_j (1 - f(a_j)); undeposited stations contribute 0.
    total_S = 0.0
    for st, a in sarn.items():
        if 0 <= st < n:
            total_S += 1.0 - f(a)
    mean_f = 1.0 - total_S / float(n)
    if mean_f <= 0:
        mean_f = 1e-12
    gates_wanted = set()
    for g in exp.get("gates") or []:
        try:
            gates_wanted.add(int(g))
        except Exception:
            pass
    try:
        duration = float(exp.get("duration")) if exp.get("duration") is not None else float("inf")
    except Exception:
        duration = float("inf")
    events = []
    for kiv_index, kiv in enumerate(exp.get("kivs") or []):
        start = int(kiv.get("station", 0))
        direction = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        t = 0.0
        cell = start
        steps = 0
        while 0 <= cell < n and steps < 1000000:
            t += f(sarn.get(cell, 0.0)) / mean_f
            steps += 1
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

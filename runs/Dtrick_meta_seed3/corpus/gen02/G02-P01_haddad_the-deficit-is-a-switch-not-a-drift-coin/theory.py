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
        mean_f = 1.0
    else:
        total_S = 0.0
        for st, a in sarn.items():
            if 0 <= st < n:
                total_S += 1.0 - f(a)
        mean_f = 1.0 - total_S / float(n)
        if mean_f <= 0:
            mean_f = 1e-12
    # measured D100(a) table (m=100, beats/cell), linear interpolation in a
    DPTS = [(0.0,0.0),(2.0,0.0110),(4.0,0.0020),(6.0,0.0311),(8.0,0.0230),
            (12.0,0.0075),(16.0,0.0270),(20.0,0.0096),(24.0,0.0),
            (30.0,0.0081),(60.0,0.0073)]
    def D100(a):
        if a <= 0:
            return 0.0
        if a <= DPTS[0][0]:
            return DPTS[0][1]
        for (x0,y0),(x1,y1) in zip(DPTS, DPTS[1:]):
            if a <= x1:
                if x1 == x0:
                    return y1
                return y0 + (y1-y0)*(a-x0)/(x1-x0)
        return DPTS[-1][1]
    def h(m):
        if m <= 1:
            return 0.0
        return ((m-1)/99.0) ** 0.8
    kivs = exp.get("kivs") or []
    # coincident cluster size: same release station and direction
    from collections import Counter
    cnt = Counter()
    for kv in kivs:
        try:
            cnt[(int(kv.get("station",0)), 1 if int(kv.get("direction",1))>=0 else -1)] += 1
        except Exception:
            pass
    gates_wanted = set()
    for g in exp.get("gates") or []:
        try: gates_wanted.add(int(g))
        except Exception: pass
    try:
        duration = float(exp.get("duration")) if exp.get("duration") is not None else float("inf")
    except Exception:
        duration = float("inf")
    events = []
    for kiv_index, kiv in enumerate(kivs):
        start = int(kiv.get("station", 0))
        direction = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        m_eff = cnt.get((start, direction), 1)
        t = 0.0
        cell = start
        steps = 0
        sarn_time = 0.0  # cumulative time traversing cells with a>0
        while 0 <= cell < n and steps < 1000000:
            a = sarn.get(cell, 0.0)
            tau = f(a) / mean_f
            if a > 0 and sarn_time > 6.0:
                tau = tau - D100(a) * h(m_eff)
                if tau < 0.05:
                    tau = 0.05
            t += tau
            if a > 0:
                sarn_time += tau
            steps += 1
            if t > duration:
                break
            gate = cell if direction == 1 else cell - 1
            if gate in gates_wanted:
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

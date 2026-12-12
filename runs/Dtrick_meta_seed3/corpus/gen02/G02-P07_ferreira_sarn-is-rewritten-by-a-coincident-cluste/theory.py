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
    MU = [(0.0,0.0),(2.0,0.0049),(4.0,0.0011),(6.0,0.0213),(8.0,0.0165),(13.0,0.0029),(14.0,0.0270),(16.0,0.0214),(20.0,0.0102),(24.0,0.0004),(30.0,0.0131),(33.0,0.0046),(60.0,0.0046)]
    def mu_z(a):
        if a <= 0: return 0.0
        for (x0,y0),(x1,y1) in zip(MU, MU[1:]):
            if a <= x1:
                return y0 + (y1-y0)*(a-x0)/(x1-x0) if x1>x0 else y1
        return MU[-1][1]
    gates_wanted = set()
    for g in exp.get("gates") or []:
        try: gates_wanted.add(int(g))
        except Exception: pass
    try: duration = float(exp.get("duration"))
    except Exception: duration = float("inf")
    kivs = exp.get("kivs") or []
    from collections import Counter
    cnt = Counter()
    for kv in kivs:
        try: cnt[(int(kv.get("station",0)), 1 if int(kv.get("direction",1))>=0 else -1)] += 1
        except Exception: pass
    groups = []
    seen = {}
    for idx, kv in enumerate(kivs):
        key = (int(kv.get("station",0)), 1 if int(kv.get("direction",1))>=0 else -1)
        if key not in seen:
            seen[key] = len(groups); groups.append((key, []))
        groups[seen[key]][1].append(idx)
    events = []
    current = dict(sarn)
    for (start, direction), idxs in groups:
        m_eff = cnt.get((start, direction), 1)
        t = 0.0; cell = start; steps = 0; sarn_time = 0.0; sarn_cells = 0
        rewritten = {}
        rep_events = []
        while 0 <= cell < n_cells and steps < 1000000:
            a = current.get(cell, 0.0)
            Y = 0.0
            if a > 0:
                sarn_cells += 1
                if m_eff >= 2 and sarn_time > 6.0:
                    Y = m_eff * mu_z(a)
                tau = f(a + Y) / mean_f
                sarn_time += tau
                rewritten[cell] = (0.42 * a) if sarn_cells <= 7 else a
            else:
                tau = f(a) / mean_f
            t += tau; steps += 1
            if t > duration: break
            gate = cell if direction == 1 else cell - 1
            if gate in gates_wanted:
                rep_events.append((t, gate, direction))
            cell += direction
        for idx in idxs:
            for (tt, g, dirc) in rep_events:
                events.append([tt, idx, g, dirc])
        for st, val in rewritten.items():
            current[st] = val
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                rows.append([float(tm), int(st), float(current.get(int(st), 0.0))])
        out["gauge"] = rows
    return out

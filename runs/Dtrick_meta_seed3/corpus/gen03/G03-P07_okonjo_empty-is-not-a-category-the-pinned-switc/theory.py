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
    T = 5.51
    import math
    KM = [(1,0.0),(2,0.08),(5,0.19),(10,0.36),(20,0.72),(100,2.64)]
    def Kof(m):
        if m <= 1: return 0.0
        for (m0,k0),(m1,k1) in zip(KM, KM[1:]):
            if m <= m1:
                if k0 <= 0: return k1 * (m-1) / max(1, m1-1)
                t = (math.log(m)-math.log(m0)) / (math.log(m1)-math.log(m0)) if m1 > m0 else 0.0
                return math.exp(math.log(k0) + t * (math.log(k1)-math.log(k0)))
        t = (math.log(m)-math.log(20)) / (math.log(100)-math.log(20))
        return math.exp(math.log(0.72) + t * (math.log(2.64)-math.log(0.72)))
    def Rof(tau):
        if tau <= 0: return 0.0
        z = T / tau
        r = math.ceil(z - 1e-12) - z
        return r if r > 0 else 0.0
    def collapse_delay(a):
        if a >= 2.7: return float("inf")
        if a <= 1.0: return 4.5
        return 4.5 * math.exp(1.15 * (a - 1.0))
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
    groups = []; seen = {}
    for idx, kv in enumerate(kivs):
        key = (int(kv.get("station",0)), 1 if int(kv.get("direction",1))>=0 else -1)
        if key not in seen:
            seen[key] = len(groups); groups.append((key, []))
        groups[seen[key]][1].append(idx)
    events = []; current = dict(sarn)
    ALPHA = 0.55
    for (start, direction), idxs in groups:
        m_eff = cnt.get((start, direction), 1); K = Kof(m_eff)
        t = 0.0; cell = start; steps = 0; sarn_time = 0.0
        switched = False; pending = False; R_s = None
        mode = "fresh"  # fresh -> pinned -> local
        low_run = 0; low_a = None; rewritten = {}
        n_sarn = 0; load = 0.0
        rep_events = []
        while 0 <= cell < n_cells and steps < 1000000:
            a = current.get(cell, 0.0)
            tau0 = f(a) / mean_f
            R_loc = Rof(tau0)
            if pending:
                switched = True; pending = False
                if mode == "fresh": mode = "pinned"
                if R_s is None: R_s = R_loc
            # collapse countdown in low-a region while pinned
            if mode == "pinned" and switched and a < 2.7:
                if low_a is None or abs(a - low_a) > 1e-9:
                    low_a = a; low_run = 0
                low_run += 1
                if low_run > collapse_delay(a):
                    mode = "local"; low_run = 0
            else:
                low_run = 0; low_a = a if a < 2.7 else None
            if a > 0:
                if not switched and (sarn_time + tau0 > T):
                    pending = True
                sarn_time += tau0
                n_sarn += 1
            # Y by mode
            if mode == "pinned" and switched and R_s is not None and K > 0:
                Y = K * R_s
            elif mode == "local" and K > 0:
                scale = min(1.0, 0.6 + 0.1 * a)
                Y = K * R_loc * scale
            elif mode == "fresh" and K > 0 and R_s is not None and a > 0:
                Y = 0.0
            else:
                Y = 0.0
            tau = f(a + Y) / mean_f if K > 0 else tau0
            # update R_s in pinned mode: only to non-null R >= 0.30 (a=3, R=0.15 pins)
            if mode == "pinned" and a > 0 and R_loc >= 0.30 and R_s is not None:
                R_s = R_s + ALPHA * (R_loc - R_s)
            elif mode == "fresh" and a > 0 and R_s is None:
                R_s = R_loc
            # gauges mean: first 7 sarn cells depleted, leak in low cells
            if m_eff >= 2:
                if a > 0:
                    if n_sarn <= 7:
                        absorbed = 0.58 * a; load += absorbed; rewritten[cell] = a - absorbed
                    else:
                        rewritten[cell] = a
                else:
                    dep = min(load, 1.0) if load > 0 else 0.0
                    load -= dep; rewritten[cell] = a + dep
            else:
                rewritten[cell] = a
            t += tau; steps += 1
            if t > duration: break
            gate = cell if direction == 1 else cell - 1
            if gate in gates_wanted: rep_events.append((t, gate, direction))
            cell += direction
        for idx in idxs:
            for (tt, g, dirc) in rep_events: events.append([tt, idx, g, dirc])
        for st, val in rewritten.items(): current[st] = val
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]: rows.append([float(tm), int(st), float(current.get(int(st), 0.0))])
        out["gauge"] = rows
    return out

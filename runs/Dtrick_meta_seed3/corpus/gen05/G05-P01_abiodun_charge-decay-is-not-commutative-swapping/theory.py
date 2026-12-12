import math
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
    KM = [(1,0.0),(2,0.08),(5,0.19),(10,0.36),(20,0.72),(100,2.64)]
    def Kof(m):
        if m <= 1: return 0.0
        for (m0,k0),(m1,k1) in zip(KM, KM[1:]):
            if m <= m1:
                if k0 <= 0: return k1 * (m-1) / max(1, m1-1)
                tt = (math.log(m)-math.log(m0)) / (math.log(m1)-math.log(m0)) if m1 > m0 else 0.0
                return math.exp(math.log(k0) + tt * (math.log(k1)-math.log(k0)))
        return 2.64
    def Rof(tau):
        if tau <= 0: return 0.0
        z = T / tau; r = math.ceil(z - 1e-12) - z
        return r if r > 0 else 0.0
    def qof(a):
        if a <= 4.0: return 0.0
        pts=[(4.0,0.0),(5.0,0.25),(5.5,0.34),(6.0,0.42),(7.0,0.48),(8.0,0.52),(14.0,0.55),(20.0,0.60),(30.0,0.45),(48.0,0.38),(60.0,0.32)]
        if a>=pts[-1][0]: return pts[-1][1]
        for (a0,q0),(a1,q1) in zip(pts,pts[1:]):
            if a<=a1: return q0+(q1-q0)*(a-a0)/(a1-a0)
        return 0.0
    def Dof(a):
        if a >= 4.0: return 0.0
        pts=[(0.0,0.30),(1.0,0.29),(2.0,0.27),(3.0,0.18),(3.5,0.09),(4.0,0.0)]
        for (a0,d0),(a1,d1) in zip(pts,pts[1:]):
            if a<=a1: return d0+(d1-d0)*(a-a0)/(a1-a0)
        return 0.0
    def decay_low(a, a_last=6.0):
        if a >= 4.0: return 0.0
        scale=6.0/max(4.5, a_last)
        return Dof(a)*scale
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
    for (start, direction), idxs in groups:
        m_eff = cnt.get((start, direction), 1); K = Kof(m_eff)
        t = 0.0; cell = start; steps = 0; sarn_time = 0.0
        switched = False; pending = False; R_s = None
        mode = "fresh"; low_run = 0; empty_total = 0; load = 0.0; n_sarn = 0; rewritten = {}
        Q = 0.0; a_last = 6.0; rep_events = []
        while 0 <= cell < n_cells and steps < 1000000:
            a = current.get(cell, 0.0); tau0 = f(a) / mean_f; R_loc = Rof(tau0)
            if a == 0:
                Q = max(0.0, Q - decay_low(0.0, a_last))
            if pending:
                switched = True; pending = False; mode = "pinned"
                if R_loc >= 0.10:
                    R_s = R_loc
                else:
                    R_s = 1.0 if Q >= 1.0 else R_loc
            if mode == "pinned" and switched:
                if a == 0:
                    empty_total += 1; low_run += 1
                    if empty_total >= 5:
                        mode = "fresh"; switched = False; sarn_time = 0.0; R_s = None; low_run = 0; empty_total = 0; n_sarn = 0
                elif a < 2.7:
                    low_run += 1
                    if low_run >= 9:
                        mode = "fresh"; switched = False; sarn_time = 0.0; R_s = None; low_run = 0; Q = 0.0; n_sarn = 0
                else:
                    if R_loc >= 0.50:
                        low_run = 0
                    else:
                        low_run = max(0, low_run - 1)
                    if R_s is not None and R_loc >= 0.10:
                        alpha = min(0.55, max(0.0, R_loc - 0.20))
                        R_s = R_s + alpha * (R_loc - R_s)
            if a > 0:
                if not switched:
                    if a >= 4.0:
                        Q = min(5.0, Q + qof(a))
                        if a>4.0: a_last=a
                    else:
                        Q = max(0.0, Q - decay_low(a, a_last))
                    if (sarn_time + tau0 > T): pending = True
                sarn_time += tau0; n_sarn += 1
            if mode == "pinned" and switched and R_s is not None and K > 0:
                Y = K * R_s
            else:
                Y = 0.0
            tau = f(a + Y) / mean_f if K > 0 else tau0
            if m_eff >= 2:
                if a > 0:
                    if n_sarn <= 7:
                        absorbed = 0.58 * a; load += absorbed; rewritten[cell] = a - absorbed
                    else: rewritten[cell] = a
                else:
                    dep = min(load, 1.0) if load > 0 else 0.0; load -= dep; rewritten[cell] = a + dep
            else: rewritten[cell] = a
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

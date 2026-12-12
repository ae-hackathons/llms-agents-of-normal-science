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
    def Ttarget(a):
        pts=[(4.0,0.35),(5.0,0.55),(6.0,0.75),(8.0,0.85),(14.0,0.95),(20.0,1.0),(30.0,0.85),(48.0,0.75),(60.0,0.65)]
        if a>=pts[-1][0]: return pts[-1][1]
        for (a0,t0),(a1,t1) in zip(pts,pts[1:]):
            if a<=a1: return t0+(t1-t0)*(a-a0)/(a1-a0)
        return 0.0
    def alpha_low(a):
        if a>=4.0: return 0.0
        pts=[(0.0,0.17),(1.0,0.17),(2.0,0.12),(3.0,0.08),(3.5,0.04),(4.0,0.0)]
        for (a0,t0),(a1,t1) in zip(pts,pts[1:]):
            if a<=a1: return t0+(t1-t0)*(a-a0)/(a1-a0)
        return 0.0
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
        mode = "fresh"; low_run = 0; empty_total = 0; n_sarn = 0
        L = 0.0; empty_run = 0; rep_events = []
        while 0 <= cell < n_cells and steps < 1000000:
            a = current.get(cell, 0.0); tau0 = f(a) / mean_f; R_loc = Rof(tau0)
            if not switched:
                if a > 4.0:
                    L = L + 0.45 * (Ttarget(a) - L); empty_run = 0
                elif a == 4.0:
                    empty_run = 0
                elif a == 0.0:
                    empty_run += 1
                    if empty_run >= 5: L = 0.0
                    else: L = L * (1.0 - alpha_low(0.0))
                elif a < 4.0:
                    L = L * (1.0 - alpha_low(a)); empty_run = 0
            if pending:
                switched = True; pending = False; mode = "pinned"
                if R_loc >= 0.10:
                    R_s = R_loc
                else:
                    R_s = 1.0 if L >= 0.44 else R_loc
            if mode == "pinned" and switched:
                if a == 0:
                    empty_total += 1; low_run += 1
                    if empty_total >= 5:
                        mode = "fresh"; switched = False; sarn_time = 0.0; R_s = None; low_run = 0; empty_total = 0; n_sarn = 0; L = 0.0
                elif a < 2.7:
                    low_run += 1
                    if low_run >= 9:
                        mode = "fresh"; switched = False; sarn_time = 0.0; R_s = None; low_run = 0; L = 0.0; n_sarn = 0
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
                    if (sarn_time + tau0 > T): pending = True
                sarn_time += tau0; n_sarn += 1
            if mode == "pinned" and switched and R_s is not None and K > 0:
                Y = K * R_s
            else:
                Y = 0.0
            tau = f(a + Y) / mean_f if K > 0 else tau0
            t += tau; steps += 1
            if t > duration: break
            gate = cell if direction == 1 else cell - 1
            if gate in gates_wanted: rep_events.append((t, gate, direction))
            cell += direction
        for idx in idxs:
            for (tt, g, dirc) in rep_events: events.append([tt, idx, g, dirc])
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]: rows.append([float(tm), int(st), float(current.get(int(st), 0.0))])
        out["gauge"] = rows
    return out

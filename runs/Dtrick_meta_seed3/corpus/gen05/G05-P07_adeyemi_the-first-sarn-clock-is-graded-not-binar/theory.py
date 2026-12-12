import math
def predict(experiment):
    exp = experiment or {}
    name = str(exp.get("instrument", "") or "")
    try:
        n = int(exp.get("stations")) if exp.get("stations") is not None else 2000
    except Exception:
        n = 2000
    if n <= 0: n = 2000
    sarn = {}
    for dep in exp.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]); sarn[s] = sarn.get(s, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])): sarn[st] = sarn.get(st, 0.0) + amt
    def f(a): return (1.0 + 0.03 * a) ** (-0.70) if a > 0 else 1.0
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
        pts=[(4.0,0.0),(5.0,0.28),(5.5,0.36),(6.0,0.49),(7.0,0.58),(8.0,0.65),(14.0,0.88),(20.0,0.95),(30.0,0.75),(48.0,0.55),(60.0,0.40)]
        if a>=pts[-1][0]: return pts[-1][1]
        for (a0,q0),(a1,q1) in zip(pts,pts[1:]):
            if a<=a1: return q0+(q1-q0)*(a-a0)/(a1-a0)
        return 0.0
    def Dof(a):
        if a >= 4.0: return 0.0
        pts=[(0.0,1.20),(1.0,1.10),(2.0,0.90),(3.0,0.40),(3.5,0.20),(4.0,0.0)]
        for (a0,d0),(a1,d1) in zip(pts,pts[1:]):
            if a<=a1: return d0+(d1-d0)*(a-a0)/(a1-a0)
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
        if key not in seen: seen[key] = len(groups); groups.append((key, []))
        groups[seen[key]][1].append(idx)
    events = []; current = dict(sarn)
    for (start, direction), idxs in groups:
        m_eff = cnt.get((start, direction), 1); K = Kof(m_eff)
        t = 0.0; cell = start; steps = 0
        bump_time = 0.0; full_time = 0.0
        bump_pending = False; full_pending = False
        bump_on = False; full_on = False; R_s = None
        bump_R = 0.0; first_sarn_a = None; strong_seen = False
        mode = "fresh"; low_run = 0; load = 0.0; n_sarn = 0; rewritten = {}
        Q = 0.0; a_last = 6.0; rep_events = []
        empty_pre = 0; onset_age = -1; A_alive = True; post_empty = 0; B_fail = False
        while 0 <= cell < n_cells and steps < 1000000:
            a = current.get(cell, 0.0); tau0 = f(a) / mean_f; R_loc = Rof(tau0)
            if a > 0 and first_sarn_a is None: first_sarn_a = a
            if a > 4.0: strong_seen = True
            if full_pending:
                full_on = True; full_pending = False; mode = "pinned"; onset_age = 0
                R_s = R_loc if R_loc >= 0.10 else (1.0 if (Q >= 1.0 and A_alive) else R_loc)
                B_fail = empty_pre >= 3
            elif bump_pending:
                bump_pending = False
                # onset-only bump: graded R, visible in null only if Q>=1
                if Q >= 1.0:
                    bump_on = True
                    bump_R = 1.0 - math.exp(-(first_sarn_a or 0.0) / 5.0)
                    if R_loc >= 0.10: R_s = bump_R if bump_R > R_loc else R_loc
                    else: R_s = bump_R
                    mode = "pinned"; onset_age = 0
            if not full_on:
                # charge (setters only, as in corpus codes)
                if a > 4.0:
                    Q = min(5.0, Q + qof(a)); a_last = a
                elif a >= 4.0:
                    pass
                elif a == 0.0:
                    if strong_seen: Q = max(0.0, Q - Dof(0.0) * 6.0 / max(4.5, a_last))
                    else: empty_pre += 1
                else:
                    Q = max(0.0, Q - Dof(a) * 6.0 / max(4.5, a_last))
                # bump clock: graded advance before strong, full tau after first sarn for empty post-strong
                if first_sarn_a is not None:
                    if a == 0.0:
                        adv = tau0 if strong_seen else 0.0
                    else:
                        adv = tau0 * min(1.0, a / 2.0)
                    if bump_time + adv > T: bump_pending = True
                    bump_time += adv
                # full clock: from first strong cell, all cells count
                if strong_seen:
                    if full_time + tau0 > T: full_pending = True
                    full_time += tau0
            if mode == "pinned" and (full_on or bump_on):
                onset_age += 1
                if a == 0:
                    post_empty += 1
                    if post_empty >= 5: A_alive = False; R_s = R_loc
                else: post_empty = 0
                if bump_on and not full_on:
                    # bump dies after a few cells unless full clock fires (onset-only)
                    pass
            Y = K * R_s if (mode == "pinned" and R_s is not None and K > 0) else 0.0
            tau = f(a + Y) / mean_f if K > 0 else tau0
            if m_eff >= 2:
                if a > 0:
                    if n_sarn <= 7: absorbed = 0.58 * a; load += absorbed; rewritten[cell] = a - absorbed
                    else: rewritten[cell] = a
                else:
                    dep = min(load, 1.0) if load > 0 else 0.0; load -= dep; rewritten[cell] = a + dep
            else: rewritten[cell] = a
            n_sarn += 1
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

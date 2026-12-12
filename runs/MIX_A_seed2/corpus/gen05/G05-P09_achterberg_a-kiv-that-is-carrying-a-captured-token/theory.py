import heapq, math
K = 0.030132
P = 0.69857
C_HILL = 0.049
K_HILL = 1.0
DELAY = 5.53
def _phi(a):
    return (1.0 + K * max(a, 0.0)) ** (-P)
def _r(a):
    return C_HILL * a / (a + K_HILL) if a > 0 else 0.0
def _expected_cap_seq(m, a):
    if a <= 0 or m <= 0:
        return 0.0
    mf = float(m)
    m0 = int(math.floor(mf))
    if mf - m0 < 1e-9:
        return _cap_int(m0, a)
    return _cap_int(m0, a) + (mf-m0)*(_cap_int(m0+1, a)-_cap_int(m0, a))
def _cap_int(m, a):
    if a <= 0 or m <= 0:
        return 0.0
    dist = {float(a): 1.0}
    for _ in range(int(m)):
        nd = {}
        for av, p in dist.items():
            if av <= 1e-12:
                nd[av] = nd.get(av, 0.0) + p
                continue
            rr = _r(av)
            nd[av] = nd.get(av, 0.0) + p * (1.0 - rr)
            nav = av - 1.0
            if nav < 0.0:
                nav = 0.0
            nd[nav] = nd.get(nav, 0.0) + p * rr
        dist = nd
    return float(a) - sum(av * p for av, p in dist.items())
def predict(experiment):
    n = int(experiment.get("stations", 200))
    a = [0.0] * n
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            a[int(dep["station"]) % n] += float(dep["amount"])
        else:
            lo, hi = int(dep["from"]), int(dep["to"])
            for s in range(lo, hi):
                a[s % n] += float(dep["amount"])
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0) or 0)
    kivs = experiment.get("kivs", []) or []
    groups = {}
    order = []
    for ki, kiv in enumerate(kivs):
        key = (int(kiv["station"]) % n, int(kiv["direction"]))
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(ki)
    ent = []
    for key in order:
        s0, d = key
        ent.append({"s": s0, "d": d, "m": len(groups[key]), "members": groups[key], "sched": []})
    heap = []
    for idx in range(len(ent)):
        heapq.heappush(heap, (0.0, idx))
    events = []
    while heap:
        t, idx = heapq.heappop(heap)
        if t >= duration:
            continue
        e = ent[idx]
        s = e["s"]
        d = e["d"]
        m = e["m"]
        a_before = a[s]
        mean_phi = sum(_phi(x) for x in a) / n
        tau_base = _phi(a_before) / mean_phi
        dep_all = 0.0
        dep_tau = 0.0
        new_sched = []
        carried_at_dep = 0.0
        for tm, amt in e["sched"]:
            if tm < t:
                dep_all += amt
                dep_tau += amt
            elif tm <= t + tau_base:
                dep_all += amt
                frac = (tm - t) / tau_base if tau_base > 0 else 0.0
                dep_tau += amt * max(0.0, 1.0 - frac)
            else:
                new_sched.append((tm, amt))
            if tm > t + tau_base:
                carried_at_dep += amt
        e["sched"] = new_sched
        a_dep = a_before + dep_all
        m_avail = max(0.0, m - carried_at_dep)
        cap = _expected_cap_seq(m_avail, a_dep)
        if cap > 1e-9:
            e["sched"].append((t + tau_base + DELAY, cap))
        tau = _phi(a_before + dep_tau) / mean_phi if dep_tau > 0 else tau_base
        a[s] = a_dep - cap
        t_new = t + tau
        if t_new > duration:
            continue
        gate = s if d == 1 else (s - 1) % n
        if gate in gates:
            for ki in e["members"]:
                events.append([t_new, ki, gate, d])
        e["s"] = (s + d) % n
        heapq.heappush(heap, (t_new, idx))
    events.sort(key=lambda ev: (ev[0], ev[1]))
    return {"gate_events": events}

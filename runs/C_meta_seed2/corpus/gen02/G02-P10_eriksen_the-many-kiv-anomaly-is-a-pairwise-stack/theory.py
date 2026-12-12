def predict(experiment):
    exp = experiment or {}
    known = {"span":2000,"deep60":2000,"wide60":2000,"span60":2000,"test60tot1000":2000,"test30tot3000":2000,"t30tot1000g50":2000,"spanclone":2000,"tot3000g25":2000,"t59tot1000g49":2000,"low10tot1000g5":2000,"n1000jun":1000,"win1000of2000":2000,"n1000w1000":1000,"n2000w1000":2000,"n4000win":4000,"n300priya":300}
    inst = str(exp.get("instrument","")).strip().lower()
    try:
        n = int(exp.get("stations", 0) or 0)
    except Exception:
        n = 0
    if n <= 0:
        n = known.get(inst, 2000)
    sarn = {}
    for dep in exp.get("sarn", []) or []:
        try:
            amt = float(dep.get("amount", 0.0))
        except Exception:
            amt = 0.0
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    p, q = 0.030, 0.70
    def tau_loc(s):
        if s > 0:
            return (1.0 + p * s) ** (-q)
        if s < 0:
            v = 1.0 + p * s
            return v ** (-q) if v > 0 else 1.0
        return 1.0
    built = inst != "span"
    M = 1.0
    if built and n:
        M = sum(tau_loc(sarn.get(st, 0.0)) for st in range(n)) / n
        if M <= 0:
            M = 1.0
    def tau(s):
        t = tau_loc(s)
        return t / M if built else t
    taus = {st: tau(sarn.get(st, 0.0)) for st in range(n)}
    try:
        duration = float(exp.get("duration", 1e18))
    except Exception:
        duration = 1e18
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    gate_events = []
    C_PAIR = 2.7e-5 if built else 0.0
    states = []
    for kv in exp.get("kivs", []) or []:
        x = int(kv["station"]); d = int(kv["direction"])
        if built:
            x %= n
        states.append([x, d, 0.0, True])
    min_tau = min(taus.values()) if taus else 1.0
    if min_tau <= 0:
        min_tau = 1.0
    max_iter = int(duration / min_tau) * max(1, len(states)) + 100 if duration < 1e12 else 2000000
    it = 0
    while any(s[3] for s in states) and it < max_iter:
        it += 1
        active = [i for i, s in enumerate(states) if s[3]]
        tmin = min(states[i][2] for i in active)
        first = next(i for i in active if abs(states[i][2] - tmin) < 1e-7)
        pos = states[first][0]
        group = [i for i in active if states[i][0] == pos and abs(states[i][2] - tmin) < 1e-7]
        m = len(group)
        pairs = m * (m - 1) / 2.0
        factor = 1.0 - C_PAIR * pairs
        if factor < 0.5:
            factor = 0.5
        for i in group:
            x, d, t, _ = states[i]
            if not (0 <= x < n):
                states[i][3] = False
                continue
            t2 = t + taus[x] * factor
            if t2 > duration:
                states[i][3] = False
                states[i][2] = t2
                continue
            gate = x if d == 1 else x - 1
            if built:
                gate %= n
            if gate in gates:
                gate_events.append([t2, i, gate, d])
            x2 = (x + d) % n if built else x + d
            states[i] = [x2, d, t2, (0 <= x2 < n if not built else True)]
    gate_events.sort(key=lambda e: e[0])
    gauge = []
    gspec = exp.get("gauges", {}) or {}
    for tt in gspec.get("times", []) or []:
        for st in gspec.get("stations", []) or []:
            gauge.append([float(tt), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

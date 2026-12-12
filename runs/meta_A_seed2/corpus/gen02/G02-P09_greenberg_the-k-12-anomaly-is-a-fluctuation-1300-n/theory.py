def predict(experiment):
    import heapq
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        return {"gate_events": []}
    sarn = {}
    raw = experiment.get("sarn") or []
    items = [{"station": int(k), "amount": float(v)} for k, v in raw.items()] if isinstance(raw, dict) else raw
    for e in items:
        if not isinstance(e, dict):
            continue
        amt = float(e.get("amount", 0.0))
        if "station" in e:
            st = int(e["station"]) % N
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                s = st % N
                sarn[s] = sarn.get(s, 0.0) + amt
    gates = set(int(x) for x in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    kv_list = experiment.get("kivs") or []
    cur = []
    frac = []
    direc = []
    for kv in kv_list:
        if isinstance(kv, dict):
            cur.append(int(kv.get("station", 0)) % N); direc.append(1 if int(kv.get("direction", 1)) >= 0 else -1)
        else:
            cur.append(int(kv[0]) % N); direc.append(1 if int(kv[1]) >= 0 else -1)
        frac.append(0.0)
    K = len(cur)
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or [])) if isinstance(gauges, dict) else []
    gauge_stations = [int(s) for s in (gauges.get("stations") or [])] if isinstance(gauges, dict) else []
    gauge_rows = []
    def gval(s):
        return (1.0 + 0.03 * s) ** -0.7 if s > 0 else 1.0
    def mean_g():
        if not sarn:
            return 1.0
        return ((N - len(sarn)) * 1.0 + sum(gval(v) for v in sarn.values())) / N
    DELAY = 5.50
    events = []
    arrivals = []
    if K == 0:
        for t in gauge_times:
            for st in gauge_stations:
                gauge_rows.append([float(t), st, float(sarn.get(st % N, 0.0))])
        return {"gate_events": [], "gauge": gauge_rows}
    t = 0.0
    gi = 0
    eps = 1e-9
    guard = 0
    while t < duration - eps and guard < 5000000:
        guard += 1
        mg = mean_g()
        next_t = duration
        dvals = [0.0]*K
        for i in range(K):
            d = gval(sarn.get(cur[i], 0.0)) / mg
            dvals[i] = d
            te = t + (1.0 - frac[i]) * d
            if te < next_t: next_t = te
        if arrivals and arrivals[0][0] < next_t: next_t = arrivals[0][0]
        if gi < len(gauge_times) and gauge_times[gi] < next_t: next_t = gauge_times[gi]
        if next_t > duration: next_t = duration
        dt = next_t - t
        if dt > eps:
            for i in range(K):
                frac[i] += dt / dvals[i]
                if frac[i] > 1.0: frac[i] = 1.0
            t = next_t
        while arrivals and arrivals[0][0] <= t + 1e-9:
            _, carrier, amt = heapq.heappop(arrivals)
            st = cur[carrier]
            sarn[st] = sarn.get(st, 0.0) + amt
        while gi < len(gauge_times) and gauge_times[gi] <= t + 1e-9:
            for st in gauge_stations:
                gauge_rows.append([float(gauge_times[gi]), st, float(sarn.get(st % N, 0.0))])
            gi += 1
        if t >= duration - eps:
            break
        for i in range(K):
            if frac[i] >= 1.0 - 1e-9:
                gate = cur[i] if direc[i] == 1 else (cur[i] - 1) % N
                if gate in gates:
                    events.append([float(t), i, gate, direc[i]])
                amt = sarn.get(cur[i], 0.0)
                if amt > 1e-12:
                    _fl = int(amt)
                    _fr = amt - _fl
                    def _q(_k):
                        return 0.05 * _k / (_k + 1.0) if _k > 0 else 0.0
                    move = (_q(_fl) if _fr < 1e-12 else (1.0 - _fr) * _q(_fl) + _fr * _q(_fl + 1))
                    if move > amt: move = amt
                    if move > 0:
                        sarn[cur[i]] = amt - move
                        if sarn[cur[i]] <= 1e-12: del sarn[cur[i]]
                        heapq.heappush(arrivals, (t + DELAY, i, move))
                cur[i] = (cur[i] + direc[i]) % N
                frac[i] = 0.0
    while gi < len(gauge_times):
        for st in gauge_stations:
            gauge_rows.append([float(gauge_times[gi]), st, float(sarn.get(st % N, 0.0))])
        gi += 1
    events.sort(key=lambda x: (x[0], x[1]))
    return {"gate_events": events, "gauge": gauge_rows}

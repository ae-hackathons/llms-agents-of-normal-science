def predict(experiment):
    N = int(experiment.get("stations"))
    sarn = {}
    raw = experiment.get("sarn") or []
    if isinstance(raw, dict):
        items = [{"station": int(k), "amount": float(v)} for k, v in raw.items()]
    else:
        items = raw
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
    g = {}
    for st, amt in sarn.items():
        g[st] = (1.0 + 0.03 * amt) ** -0.7
    if N > 0:
        mean_g = ((N - len(g)) * 1.0 + sum(g.values())) / N
    else:
        mean_g = 1.0
    gates = set(int(x) for x in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for idx, kv in enumerate(experiment.get("kivs") or []):
        if isinstance(kv, dict):
            start = int(kv.get("station", 0)) % N
            direction = int(kv.get("direction", 1))
        else:
            start = int(kv[0]) % N
            direction = int(kv[1])
        if direction not in (1, -1):
            direction = 1 if direction >= 0 else -1
        t = 0.0
        cur = start
        for _ in range(10000000):
            d = g.get(cur, 1.0) / mean_g
            t += d
            if t > duration + 1e-9:
                break
            gate = cur if direction == 1 else (cur - 1) % N
            if gate in gates:
                events.append([t, idx, gate, direction])
            cur = (cur + direction) % N
    events.sort(key=lambda x: x[0])
    gauge = []
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict):
        for t in gauges.get("times") or []:
            for st in gauges.get("stations") or []:
                gauge.append([float(t), int(st), float(sarn.get(int(st) % N, 0.0))])
    return {"gate_events": events, "gauge": gauge}

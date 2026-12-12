def predict(experiment):
    import math
    N = int(experiment.get("stations") or 0)
    sarn = {}
    for e in (experiment.get("sarn") or []):
        if not isinstance(e, dict):
            continue
        amt = float(e.get("amount", 0.0))
        if "station" in e:
            s = int(e["station"]) % N
            sarn[s] = sarn.get(s, 0.0) + amt
        elif "from" in e and "to" in e:
            for s in range(int(e["from"]), int(e["to"])):
                sarn[s % N] = sarn.get(s % N, 0.0) + amt
    def gval(a):
        return (1.0 + 0.03 * a) ** -0.7 if a > 0 else 1.0
    if N > 0:
        mean_g = ((N - len(sarn)) * 1.0 + sum(gval(a) for a in sarn.values())) / N
    else:
        mean_g = 1.0
    D = {s: gval(sarn.get(s, 0.0)) / mean_g for s in range(N)} if N > 0 else {}
    duration = float(experiment.get("duration", 0.0) or 0.0)
    gates = set(int(x) for x in (experiment.get("gates") or []))
    # passage events [time, kiv, station_traversed, direction]
    passages = []
    events = []
    for idx, kv in enumerate(experiment.get("kivs") or []):
        start = int(kv.get("station", 0)) % N
        direction = int(kv.get("direction", 1))
        if direction not in (1, -1):
            direction = 1 if direction >= 0 else -1
        t = 0.0
        cur = start
        while t <= duration + 1e-9:
            t += D.get(cur, 1.0)
            if t > duration + 1e-9:
                break
            gate = cur if direction == 1 else (cur - 1) % N
            passages.append((t, idx, cur, direction))
            if gate in gates:
                events.append([t, idx, gate, direction])
            cur = (cur + direction) % N
    passages.sort(key=lambda x: x[0])
    # transport: per passage transfer 0.014*D*sqrt(s_current) to +6 in kiv
    # direction, arriving 15 beats later (absent from gauges meanwhile)
    cur_sarn = dict(sarn)
    arrivals = []  # (time, station, amount)
    gauge_times = []
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict):
        gauge_times = sorted(float(t) for t in (gauges.get("times") or []))
    gauge_stations = [int(s) for s in (gauges.get("stations") or [])] if isinstance(gauges, dict) else []
    gauge = []
    ai = 0
    arrivals.sort(key=lambda x: x[0])
    def apply_arrivals(upto):
        nonlocal ai
        while ai < len(arrivals) and arrivals[ai][0] <= upto + 1e-9:
            _, st, amt = arrivals[ai]
            cur_sarn[st] = cur_sarn.get(st, 0.0) + amt
            ai += 1
    # merge passages and gauge times in chronological order
    pi = 0
    for gt in gauge_times:
        while pi < len(passages) and passages[pi][0] <= gt + 1e-9:
            t, idx, st, direction = passages[pi]
            apply_arrivals(t)
            s_amt = cur_sarn.get(st, 0.0)
            if s_amt > 0:
                j = 0.014 * D.get(st, 1.0) * math.sqrt(s_amt)
                j = min(j, s_amt)
                cur_sarn[st] = s_amt - j
                arrivals.append((t + 15.0, (st + 6 * direction) % N, j))
                arrivals.sort(key=lambda x: x[0])
            pi += 1
        apply_arrivals(gt)
        for st in gauge_stations:
            gauge.append([gt, st, float(cur_sarn.get(st % N, 0.0))])
    # process remaining passages (not needed for gauges, kept for completeness)
    events.sort(key=lambda x: x[0])
    return {"gate_events": events, "gauge": gauge}

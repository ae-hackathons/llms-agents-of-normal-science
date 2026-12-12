def predict(experiment):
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
    kivs = experiment.get("kivs") or []
    # state per kiv: [t, cur_station, direction]
    state = []
    for kv in kivs:
        if isinstance(kv, dict):
            state.append([0.0, int(kv.get("station", 0)) % N, 1 if int(kv.get("direction", 1)) >= 0 else -1])
        else:
            state.append([0.0, int(kv[0]) % N, 1 if int(kv[1]) >= 0 else -1])
    def gval(s):
        return (1.0 + 0.03 * s) ** -0.7
    def mean_g():
        if not sarn:
            return 1.0
        return ((N - len(sarn)) * 1.0 + sum(gval(v) for v in sarn.values())) / N
    events = []
    gauge_times = []
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict):
        gauge_times = sorted(float(t) for t in (gauges.get("times") or []))
    gauge_stations = [int(s) for s in (gauges.get("stations") or [])] if isinstance(gauges, dict) else []
    gauge_rows = []
    gi = 0
    # Mean-field transport rate per kiv pass through a station.
    RATE = 0.05
    def snapshot(t):
        for st in gauge_stations:
            gauge_rows.append([float(t), st, float(sarn.get(st % N, 0.0))])
    # simulate in chronological order using next-event selection (small kiv counts)
    while state:
        # pick kiv with smallest current time
        idx = min(range(len(state)), key=lambda i: state[i][0])
        t, cur, direction = state[idx]
        if t > duration:
            break
        # snapshot gauges at or before this pass time
        while gi < len(gauge_times) and gauge_times[gi] <= t:
            snapshot(gauge_times[gi]); gi += 1
        d = gval(sarn.get(cur, 0.0)) / mean_g() if N > 0 else 1.0
        t2 = t + d
        if t2 <= duration:
            gate = cur if direction == 1 else (cur - 1) % N
            if gate in gates:
                events.append([t2, idx, gate, direction])
        # transport: move RATE (capped) 6 steps in kiv direction
        amt = sarn.get(cur, 0.0)
        if amt > 0:
            move = min(RATE, amt)
            dest = (cur + 6 * direction) % N
            sarn[cur] = amt - move
            if sarn[cur] <= 0:
                del sarn[cur]
            sarn[dest] = sarn.get(dest, 0.0) + move
        state[idx] = [t2, (cur + direction) % N, direction]
        if t2 > duration and all(s[0] > duration for s in state):
            break
    while gi < len(gauge_times):
        snapshot(gauge_times[gi]); gi += 1
    events.sort(key=lambda x: x[0])
    return {"gate_events": events, "gauge": gauge_rows}

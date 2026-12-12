def predict(experiment):
    import math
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
    state = []
    for kv in kivs:
        if isinstance(kv, dict):
            state.append([0.0, int(kv.get("station", 0)) % N, 1 if int(kv.get("direction", 1)) >= 0 else -1])
        else:
            state.append([0.0, int(kv[0]) % N, 1 if int(kv[1]) >= 0 else -1])
    def gval(s):
        return (1.0 + 0.03 * s) ** -0.7 if s > 0 else 1.0
    def mean_g():
        if not sarn:
            return 1.0
        return ((N - len(sarn)) * 1.0 + sum(gval(v) for v in sarn.values())) / N
    def dval(st, mg):
        return gval(sarn.get(st, 0.0)) / mg
    A, B, DELAY = 0.029, 0.26, 5.50
    events = []
    arrivals = []
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or [])) if isinstance(gauges, dict) else []
    gauge_stations = [int(s) for s in (gauges.get("stations") or [])] if isinstance(gauges, dict) else []
    gauge_rows = []
    def apply_arrivals(upto):
        arrivals.sort(key=lambda x: x[0])
        while arrivals and arrivals[0][0] <= upto + 1e-9:
            _, st, amt = arrivals.pop(0)
            sarn[st] = sarn.get(st, 0.0) + amt
    def snapshot(t):
        apply_arrivals(t)
        for st in gauge_stations:
            gauge_rows.append([float(t), st, float(sarn.get(st % N, 0.0))])
    gi = 0
    guard = 0
    while state and guard < 2000000:
        guard += 1
        idx = min(range(len(state)), key=lambda i: state[i][0])
        t, cur, direction = state[idx]
        if t > duration:
            break
        mg = mean_g()
        d = dval(cur, mg)
        t2 = t + d
        while gi < len(gauge_times) and gauge_times[gi] <= t2:
            snapshot(gauge_times[gi]); gi += 1
        apply_arrivals(t2)
        mg = mean_g()
        if t2 <= duration:
            gate = cur if direction == 1 else (cur - 1) % N
            if gate in gates:
                events.append([t2, idx, gate, direction])
        amt = sarn.get(cur, 0.0)
        if amt > 0 and t2 <= duration:
            q = A * gval(amt) * (amt ** B)
            move = min(q, amt)
            if move > 0:
                sarn[cur] = amt - move
                if sarn[cur] <= 1e-12:
                    del sarn[cur]
                mg2 = mean_g()
                pos = cur
                cum = 0.0
                land = cur
                for _ in range(N + 2):
                    pos = (pos + direction) % N
                    cum += dval(pos, mg2)
                    land = pos
                    if cum >= DELAY:
                        break
                arrivals.append((t2 + DELAY, land, move))
        state[idx] = [t2, (cur + direction) % N, direction]
        if t2 > duration and all(s[0] > duration for s in state):
            break
    while gi < len(gauge_times):
        snapshot(gauge_times[gi]); gi += 1
    events.sort(key=lambda x: x[0])
    return {"gate_events": events, "gauge": gauge_rows}

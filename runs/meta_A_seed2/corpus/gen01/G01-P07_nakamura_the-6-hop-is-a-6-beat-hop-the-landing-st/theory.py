def predict(experiment):
    import math
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        return {"gate_events": []}
    sarn = {}
    def gval(s):
        return (1.0 + 0.03 * s) ** -0.7 if s > 0 else 1.0
    sum_g = float(N)
    def set_sarn(st, val):
        nonlocal sum_g
        st %= N
        old = sarn.get(st, 0.0)
        sum_g += gval(val) - gval(old)
        if val <= 1e-12:
            sarn.pop(st, None)
        else:
            sarn[st] = val
    raw = experiment.get("sarn") or []
    items = [{"station": int(k), "amount": float(v)} for k, v in raw.items()] if isinstance(raw, dict) else raw
    for e in items:
        if not isinstance(e, dict):
            continue
        amt = float(e.get("amount", 0.0))
        if "station" in e:
            st = int(e["station"]) % N
            set_sarn(st, sarn.get(st, 0.0) + amt)
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                s = st % N
                set_sarn(s, sarn.get(s, 0.0) + amt)
    def mean_g():
        return sum_g / N if N else 1.0
    def D_at(st):
        return gval(sarn.get(st % N, 0.0)) / mean_g()
    gates = set(int(x) for x in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    state = []
    for kv in (experiment.get("kivs") or []):
        if isinstance(kv, dict):
            state.append([0.0, int(kv.get("station", 0)) % N, 1 if int(kv.get("direction", 1)) >= 0 else -1])
        else:
            state.append([0.0, int(kv[0]) % N, 1 if int(kv[1]) >= 0 else -1])
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or [])) if isinstance(gauges, dict) else []
    gauge_stations = [int(s) for s in (gauges.get("stations") or [])] if isinstance(gauges, dict) else []
    gauge_rows = []
    arrivals = []
    events = []
    Acoef = 0.016
    T_TOK = 6.0
    def apply_arrivals(upto):
        arrivals.sort(key=lambda x: x[0])
        while arrivals and arrivals[0][0] <= upto + 1e-9:
            _, st, amt = arrivals.pop(0)
            set_sarn(st, sarn.get(st, 0.0) + amt)
    def snapshot(t):
        apply_arrivals(t)
        for st in gauge_stations:
            gauge_rows.append([float(t), st, float(sarn.get(st % N, 0.0))])
    gi = 0
    while state:
        idx = min(range(len(state)), key=lambda i: state[i][0])
        t_start, cur, direction = state[idx]
        if t_start > duration:
            break
        d = D_at(cur)
        t_end = t_start + d
        while gi < len(gauge_times) and gauge_times[gi] < t_end - 1e-9:
            snapshot(gauge_times[gi]); gi += 1
        if t_end > duration:
            break
        apply_arrivals(t_end)
        d = D_at(cur); t_end = t_start + d
        gate = cur if direction == 1 else (cur - 1) % N
        if gate in gates:
            events.append([t_end, idx, gate, direction])
        amt = sarn.get(cur, 0.0)
        if amt > 0:
            q = Acoef * gval(amt) * math.sqrt(amt)
            move = min(q, amt)
            if move > 0:
                set_sarn(cur, amt - move)
                cum = 0.0; st = cur; dest = None; dest_time = None
                for _ in range(10000):
                    st = (st + direction) % N
                    cum += D_at(st)
                    if cum >= T_TOK - 1e-9:
                        dest = st; dest_time = t_end + cum; break
                if dest is not None:
                    arrivals.append([dest_time, dest, move])
        state[idx] = [t_end, (cur + direction) % N, direction]
    while gi < len(gauge_times):
        snapshot(gauge_times[gi]); gi += 1
    events.sort(key=lambda x: x[0])
    return {"gate_events": events, "gauge": gauge_rows}

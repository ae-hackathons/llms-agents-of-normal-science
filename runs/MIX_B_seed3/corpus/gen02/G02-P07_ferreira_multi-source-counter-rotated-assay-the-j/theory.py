K = 0.03035
P = 0.694
PM = 0.052
EX = 0.46
def _s(amount):
    return (1.0 + K * float(amount)) ** (-P)
def _p(amount):
    a = float(amount)
    if a <= 0:
        return 0.0
    r = a ** EX
    return PM * r / (1.0 + r)
def predict(experiment):
    stations = int(experiment.get("stations") or 1000000)
    A = {}
    for item in experiment.get("sarn") or []:
        amount = float(item.get("amount", 0.0))
        if "station" in item:
            s = int(item["station"]) % stations
            A[s] = A.get(s, 0.0) + amount
        elif "from" in item and "to" in item:
            a = int(item["from"]); b = int(item["to"]); s = a; guard = 0
            while s != b and guard <= stations + 1:
                A[s % stations] = A.get(s % stations, 0.0) + amount
                s += 1; guard += 1
    duration = float(experiment.get("duration", 4000.0))
    wanted = set(int(g) for g in (experiment.get("gates") or []))
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or []))
    gauge_stations = [int(s) % stations for s in (gauges.get("stations") or [])]
    snapshots = {}
    kivs = []
    for entry in experiment.get("kivs") or []:
        kivs.append([0.0, int(entry["station"]) % stations, int(entry["direction"])])
    events = []
    gi = 0
    total_steps = 0
    max_steps = 2000000
    while total_steps < max_steps:
        next_t = min((k[0] for k in kivs), default=None)
        if next_t is None:
            break
        while gi < len(gauge_times) and gauge_times[gi] < next_t:
            snapshots[gauge_times[gi]] = dict(A)
            gi += 1
        if next_t > duration:
            break
        idx = min(range(len(kivs)), key=lambda i: kivs[i][0])
        t, s, d = kivs[idx]
        mean_s = 1.0 + sum(_s(a) - 1.0 for a in A.values()) / stations
        if mean_s <= 0:
            mean_s = 1.0
        tau = _s(A.get(s, 0.0)) / mean_s
        t2 = t + tau
        kivs[idx][0] = t2
        total_steps += 1
        if t2 > duration:
            continue
        ns = (s + d) % stations
        gate = s if d == 1 else ns
        if gate in wanted:
            events.append([t2, idx, gate, d])
        dest = (s + 6 * d) % stations
        if A.get(s, 0.0) > 0:
            move = min(_p(A.get(s, 0.0)), A.get(s, 0.0))
            A[s] = A.get(s, 0.0) - move
            A[dest] = A.get(dest, 0.0) + move
        kivs[idx][1] = ns
    while gi < len(gauge_times):
        snapshots[gauge_times[gi]] = dict(A)
        gi += 1
    events.sort(key=lambda e: e[0])
    result = {"gate_events": events}
    if gauge_times and gauge_stations:
        rows = []
        for time in gauge_times:
            snap = snapshots.get(time, A)
            for st in gauge_stations:
                rows.append([float(time), int(st), float(snap.get(st, 0.0))])
        result["gauge"] = rows
    return result

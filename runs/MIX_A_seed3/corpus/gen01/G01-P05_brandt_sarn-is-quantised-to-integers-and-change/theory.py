def predict(experiment):
    import math
    N = int(experiment.get("stations") or {"circuit": 200, "cluster": 12, "span": 1000000}.get(experiment.get("instrument"), 200))
    duration = float(experiment.get("duration", 0) or 0)
    # Expected g at each station, averaging over stochastic rounding of deposits to integers.
    exp_g = [1.0] * N
    # accumulate deposits per station
    dep = {}
    for d in experiment.get("sarn") or []:
        amt = float(d.get("amount", 0))
        if "station" in d:
            st = int(d["station"]) % N
            dep[st] = dep.get(st, 0.0) + amt
        elif "from" in d:
            a = int(d["from"]); b = int(d["to"])
            for j in range(a, b):
                st = j % N
                dep[st] = dep.get(st, 0.0) + amt
    def g(s):
        return (1.0 + 0.03 * s) ** -0.7
    tau = [0.0] * N
    gs = []
    for st in range(N):
        x = dep.get(st, 0.0)
        lo = math.floor(x); frac = x - lo
        eg = (1.0 - frac) * g(lo) + frac * g(lo + 1) if frac > 0 else g(lo)
        gs.append(eg)
    mean_g = sum(gs) / N if N else 1.0
    tau = [v / mean_g for v in gs]
    # prefix sums for interval sums
    pref = [0.0]
    for v in tau:
        pref.append(pref[-1] + v)
    def interval(start, end, direction):
        # sum of tau of cells traversed from start (inclusive) to end (inclusive) in direction
        if direction == 1:
            steps = ((end - start) % N) + 1
            return pref[start + steps] - pref[start] if start + steps <= N else (pref[N] - pref[start]) + pref[steps - (N - start)]
        else:
            # cells start, start-1, ..., end
            steps = ((start - end) % N) + 1
            # sum over indices end..start in forward order is same set
            return pref[start + 1] - pref[end] if end <= start else (pref[start + 1] - pref[0]) + (pref[N] - pref[end])
    events = []
    for ki, kiv in enumerate(experiment.get("kivs") or []):
        start = int(kiv["station"]) % N
        direction = int(kiv["direction"])
        for gate in experiment.get("gates") or []:
            gate = int(gate)
            if direction == 1:
                first = interval(start, gate, 1)
            else:
                first = interval(start, (gate + 1) % N, -1)
            t = first
            while t <= duration + 1e-9:
                events.append([float(t), int(ki), int(gate), int(direction)])
                t += N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges and gauges.get("stations") and gauges.get("times"):
        grows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                x = dep.get(int(st) % N, 0.0)
                grows.append([float(tm), int(st), float(x)])
        out["gauge"] = grows
    return out

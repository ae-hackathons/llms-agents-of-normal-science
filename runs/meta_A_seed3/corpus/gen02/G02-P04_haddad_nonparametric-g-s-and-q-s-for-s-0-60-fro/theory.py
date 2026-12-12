import heapq, math
C = 33.05
P = 0.6965
def _g(s):
    return (1.0 + max(s, 0.0) / C) ** P
def _ig(s):
    return 1.0 / _g(s)
def _q(s):
    if s <= 0:
        return 0.0
    if s < 1.0:
        return 0.025 * s
    return 0.05 * s / (s + 1.0)
def predict(experiment):
    n = int(experiment.get("stations") or 200)
    s = [0.0] * n
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s[int(dep["station"]) % n] += float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"]); amt = float(dep.get("amount", 0.0))
            for i in range(a, b):
                s[i % n] += amt
    sum_inv = sum(_ig(x) for x in s)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    kivs = experiment.get("kivs") or []
    pos = []; direc = []
    for kv in kivs:
        pos.append(int(kv["station"]) % n); direc.append(1 if int(kv.get("direction", 1)) >= 0 else -1)
    steps = [0] * len(kivs); drops = [[] for _ in kivs]
    events = []; gauge_rows = []
    gauges = experiment.get("gauges") or {}
    gtimes = sorted(float(x) for x in (gauges.get("times") or []))
    gstations = [int(x) for x in (gauges.get("stations") or [])]
    heap = []
    for i in range(len(kivs)):
        heapq.heappush(heap, (0.0, i))
    gi = 0
    def snapshot(tm):
        for st in gstations:
            gauge_rows.append([float(tm), st, float(s[st % n])])
    def set_s(idx, newval):
        nonlocal sum_inv
        old = s[idx]
        if newval != old:
            sum_inv += _ig(newval) - _ig(old)
            s[idx] = newval
    while heap:
        t, i = heapq.heappop(heap)
        while gi < len(gtimes) and gtimes[gi] < t:
            snapshot(gtimes[gi]); gi += 1
        if t > duration:
            break
        p = pos[i]; d = direc[i]
        mean_inv = sum_inv / n if n else 1.0
        t2 = t + (_ig(s[p]) / mean_inv if mean_inv else 1.0)
        gate = p if d == 1 else (p - 1) % n
        if t2 <= duration and gate in gates:
            events.append([t2, i, gate, d])
        pos[i] = (p + d) % n; steps[i] += 1
        nd = []
        for stp, stn, amt in drops[i]:
            if stp <= steps[i] - 1:
                set_s(stn, s[stn] + amt)
            else:
                nd.append([stp, stn, amt])
        drops[i] = nd
        carried = sum(amt for _, _, amt in drops[i])
        if s[p] > 0:
            amt = _q(s[p]) * (1.0 - min(carried, 1.0))
            amt = max(0.0, min(amt, s[p]))
            if amt > 0:
                set_s(p, s[p] - amt)
                drops[i].append([steps[i] + 5, (p + 6 * d) % n, amt])
        if t2 <= duration:
            heapq.heappush(heap, (t2, i))
    while gi < len(gtimes):
        snapshot(gtimes[gi]); gi += 1
    events.sort(key=lambda e: (e[0], e[1])); gauge_rows.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out

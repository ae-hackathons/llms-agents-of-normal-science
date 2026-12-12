import heapq
C = 35.45
P = 0.729

def _g(s):
    return (1.0 + s / C) ** P

def _q(s):
    if s <= 0:
        return 0.0
    return 0.044 * s / (s + 1.5)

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
    inv = [1.0 / _g(x) for x in s]
    mi = sum(inv) / n if n else 1.0
    hop = [x / mi for x in inv]
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    kivs = experiment.get("kivs") or []
    pos = []; direc = []; steps = []
    for kv in kivs:
        pos.append(int(kv["station"]) % n)
        direc.append(1 if int(kv.get("direction", 1)) >= 0 else -1)
        steps.append(0)
    drops = [[] for _ in kivs]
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
    while heap:
        t, i = heapq.heappop(heap)
        while gi < len(gtimes) and gtimes[gi] < t:
            snapshot(gtimes[gi]); gi += 1
        if t > duration:
            break
        p = pos[i]; d = direc[i]
        if s[p] > 0:
            amt = _q(s[p]) * 1.0
            amt = min(amt, s[p])
            s[p] -= amt
            drops[i].append([steps[i] + 6, amt])
        t2 = t + hop[p]
        gate = p if d == 1 else (p - 1) % n
        if t2 <= duration and gate in gates:
            events.append([t2, i, gate, d])
        pos[i] = (p + d) % n; steps[i] += 1
        nd = []
        for stp, amt in drops[i]:
            if stp <= steps[i]:
                s[pos[i]] += amt
            else:
                nd.append([stp, amt])
        drops[i] = nd
        if t2 <= duration:
            heapq.heappush(heap, (t2, i))
    while gi < len(gtimes):
        snapshot(gtimes[gi]); gi += 1
    events.sort(key=lambda e: (e[0], e[1]))
    gauge_rows.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out

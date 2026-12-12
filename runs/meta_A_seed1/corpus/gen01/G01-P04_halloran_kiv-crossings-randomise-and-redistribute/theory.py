import heapq

C = 33.07
P = 0.697

def _delta(s):
    return 0.00262 * (s ** 0.38) if s > 0 else 0.0

def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        N = {"circuit": 200, "cluster": 12, "span": 1000000, "highsarn": 200}.get(experiment.get("instrument"), 200)
    s = {}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            st = int(dep["station"]) % N
            s[st] = s.get(st, 0.0) + float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            amt = float(dep.get("amount", 0.0))
            for i in range(int(dep["from"]), int(dep["to"])):
                st = i % N
                s[st] = s.get(st, 0.0) + amt
    a0 = C ** (-P)
    total_a = a0 * (N - len(s)) + sum((C + v) ** (-P) for v in s.values())
    def transit(st):
        return ((C + s.get(st, 0.0)) ** (-P)) / (total_a / N)
    duration = float(experiment.get("duration") or 0.0)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    events = []
    heap = []
    state = []
    for kiv, rel in enumerate(experiment.get("kivs") or []):
        cur = int(rel["station"]) % N
        direction = 1 if int(rel.get("direction", 1)) >= 0 else -1
        state.append([cur, direction])
        heapq.heappush(heap, (transit(cur), kiv))
    while heap:
        t, kiv = heapq.heappop(heap)
        if t > duration + 1e-9:
            continue
        cur, direction = state[kiv]
        gate = cur if direction == 1 else (cur - 1) % N
        if gate in gates:
            events.append([t, kiv, gate, direction])
        # per-crossing effective loss at the station just left
        sv = s.get(cur, 0.0)
        if sv > 0:
            nv = max(0.0, sv - _delta(sv))
            if nv != sv:
                total_a += (C + nv) ** (-P) - (C + sv) ** (-P)
                s[cur] = nv
        cur = (cur + direction) % N
        state[kiv][0] = cur
        heapq.heappush(heap, (t + transit(cur), kiv))
    events.sort(key=lambda e: e[0])
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        # gauge expectation is the (conserved) deposited sarn; use original-like values
        out["gauge"] = [[float(tm), int(st), float(s.get(int(st) % N, 0.0))] for tm in gauges["times"] for st in gauges["stations"]]
    return out

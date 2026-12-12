import heapq
import math
C = 33.07
P = 0.697
CARRY = 6.0

def _q(s):
    return 0.0454 * (1.0 - math.exp(-s / 1.66)) if s > 0 else 0.0

def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        N = {"circuit": 200, "cluster": 12, "span": 1000000, "highsarn": 200}.get(experiment.get("instrument"), 200)
    s = [0.0] * N
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s[int(dep["station"]) % N] += float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            amt = float(dep.get("amount", 0.0))
            for i in range(int(dep["from"]), int(dep["to"])):
                s[i % N] += amt
    total_a = sum((C + v) ** (-P) for v in s)
    def transit(st):
        return ((C + s[st]) ** (-P)) / (total_a / N)
    duration = float(experiment.get("duration") or 0.0)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    gauges = experiment.get("gauges") or {}
    g_stations = [int(x) % N for x in (gauges.get("stations") or [])]
    g_times = sorted(float(x) for x in (gauges.get("times") or []))
    gauge_out = []
    g_idx = 0
    def record_upto(tlim):
        nonlocal g_idx
        while g_idx < len(g_times) and g_times[g_idx] <= tlim:
            tm = g_times[g_idx]
            for st in g_stations:
                gauge_out.append([tm, st, float(s[st])])
            g_idx += 1
    events = []
    heap = []
    state = []
    for kiv, rel in enumerate(experiment.get("kivs") or []):
        cur = int(rel["station"]) % N
        direction = 1 if int(rel.get("direction", 1)) >= 0 else -1
        state.append([cur, direction])
        heapq.heappush(heap, (transit(cur), kiv))
    record_upto(0.0)
    steps = 0
    while heap:
        t, kiv = heapq.heappop(heap)
        if t > duration + 1e-9:
            break
        record_upto(t)
        cur, direction = state[kiv]
        gate = cur if direction == 1 else (cur - 1) % N
        if gate in gates:
            events.append([t, kiv, gate, direction])
        sv = s[cur]
        q = _q(sv)
        if q > 0:
            dest = cur
            cum = 0.0
            st = cur
            for _ in range(4 * N + 10):
                cum += transit(st)
                dest = st
                if cum >= CARRY:
                    break
                st = (st + direction) % N
            s[cur] = sv - q
            s[dest] = s[dest] + q
            total_a += (C + s[cur]) ** (-P) - (C + sv) ** (-P)
            total_a += (C + s[dest]) ** (-P) - (C + (s[dest] - q)) ** (-P)
        cur = (cur + direction) % N
        state[kiv][0] = cur
        heapq.heappush(heap, (t + transit(cur), kiv))
        steps += 1
        if steps > 2000000:
            break
    record_upto(max(duration, g_times[-1] if g_times else 0.0) + 1.0)
    events.sort(key=lambda e: e[0])
    out = {"gate_events": events}
    if g_stations and g_times:
        out["gauge"] = gauge_out
    return out

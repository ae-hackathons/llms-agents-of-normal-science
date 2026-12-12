import heapq
def predict(experiment):
    def f(s):
        return (1.0 + 0.03 * float(s)) ** (-0.7)
    n = int(experiment.get("stations") or 1000000)
    sarn = {}
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]) % n
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            for st in range(a, b):
                stn = st % n
                sarn[stn] = sarn.get(stn, 0.0) + amt
    sumf = (n - len(sarn)) * f(0.0) + sum(f(v) for v in sarn.values())
    gates = set(int(g) % n for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    kivs = experiment.get("kivs") or []
    heap = []
    for ki, kiv in enumerate(kivs):
        cell = int(kiv["station"]) % n
        d = int(kiv["direction"])
        tau = f(sarn.get(cell, 0.0)) / (sumf / n)
        heapq.heappush(heap, (tau, ki, cell, d))
    gate_events = []
    gauge = []
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or []))
    gauge_stations = [int(st) % n for st in (gauges.get("stations") or [])]
    gi = 0
    while heap:
        t, ki, cell, d = heapq.heappop(heap)
        while gi < len(gauge_times) and gauge_times[gi] < t:
            for st in gauge_stations:
                gauge.append([gauge_times[gi], st, float(sarn.get(st, 0.0))])
            gi += 1
        if t > duration:
            break
        gate = cell if d == 1 else (cell - 1) % n
        if gate in gates:
            gate_events.append([t, ki, gate, d])
        s_here = sarn.get(cell, 0.0)
        tau_here = f(s_here) / (sumf / n)
        if s_here > 0:
            p_hop = 0.03 / tau_here if tau_here > 0 else 0.0
            if p_hop > 1.0:
                p_hop = 1.0
            delta = p_hop * min(1.0, s_here)
            dest = (cell + 6 * d) % n
            if dest != cell and delta > 0:
                old_dest = sarn.get(dest, 0.0)
                new_here = s_here - delta
                new_dest = old_dest + delta
                sumf += (f(new_here) - f(s_here)) + (f(new_dest) - f(old_dest))
                sarn[cell] = new_here
                sarn[dest] = new_dest
        nxt = (cell + d) % n
        tau = f(sarn.get(nxt, 0.0)) / (sumf / n)
        heapq.heappush(heap, (t + tau, ki, nxt, d))
    while gi < len(gauge_times):
        if gauge_times[gi] <= duration or duration == 0:
            for st in gauge_stations:
                gauge.append([gauge_times[gi], st, float(sarn.get(st, 0.0))])
        gi += 1
    gate_events.sort(key=lambda r: (r[0], r[1]))
    return {"gate_events": gate_events, "gauge": gauge}

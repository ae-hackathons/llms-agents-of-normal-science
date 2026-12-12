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
                sarn[st % n] = sarn.get(st % n, 0.0) + amt
    sumf = (n - len(sarn)) * f(0.0) + sum(f(v) for v in sarn.values())
    gates = set(int(g) % n for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    kivs = experiment.get("kivs") or []
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or []))
    gauge_stations = [int(st) % n for st in (gauges.get("stations") or [])]
    gate_events = []
    gauge = []
    # event types: 0=drop, 1=exit, 2=entry ; process in time order
    heap = []
    seq = [0]
    def push(t, kind, ki, cell, d, delta=0.0):
        heapq.heappush(heap, (t, kind, seq[0], ki, cell, d, delta)); seq[0] += 1
    cur_cell = {}
    cur_dir = {}
    for ki, kiv in enumerate(kivs):
        cell = int(kiv["station"]) % n; d = int(kiv["direction"])
        cur_cell[ki] = cell; cur_dir[ki] = d
        push(0.0, 2, ki, cell, d)
    gi = 0
    def flush_gauges(upto):
        nonlocal gi
        while gi < len(gauge_times) and gauge_times[gi] < upto:
            for st in gauge_stations:
                gauge.append([gauge_times[gi], st, float(sarn.get(st, 0.0))])
            gi += 1
    while heap:
        t, kind, _, ki, cell, d, delta = heapq.heappop(heap)
        if t > duration and kind != 0:
            # still need gauges up to duration; drops after duration irrelevant
            if t > duration:
                break
        flush_gauges(t)
        if kind == 2:  # entry to cell
            cur_cell[ki] = cell; cur_dir[ki] = d
            tau = f(sarn.get(cell, 0.0)) / (sumf / n) if sumf > 0 else 1.0
            push(t + tau, 1, ki, cell, d)
            s_here = sarn.get(cell, 0.0)
            if s_here > 0 and t <= duration:
                tau_here = tau
                p_hop = 0.03 / tau_here if tau_here > 0 else 0.05
                if p_hop > 0.05:
                    p_hop = 0.05
                delta_hop = p_hop * min(1.0, s_here)
                if delta_hop > 0:
                    # remove now, drop 6 beats after mid-cell passage
                    new_here = s_here - delta_hop
                    sumf += f(new_here) - f(s_here)
                    sarn[cell] = new_here
                    push(t + tau_here / 2.0 + 6.0, 0, ki, cell, d, delta_hop)
        elif kind == 1:  # exit cell: gate event, then enter next
            if t <= duration:
                gate = cell if d == 1 else (cell - 1) % n
                if gate in gates:
                    gate_events.append([t, ki, gate, d])
            nxt = (cell + d) % n
            push(t, 2, ki, nxt, d)
        elif kind == 0:  # drop carried delta at kiv's current cell
            if t <= duration and delta > 0:
                dest = cur_cell.get(ki, cell)
                old_dest = sarn.get(dest, 0.0)
                new_dest = old_dest + delta
                sumf += f(new_dest) - f(old_dest)
                sarn[dest] = new_dest
    while gi < len(gauge_times):
        if gauge_times[gi] <= duration or duration == 0:
            for st in gauge_stations:
                gauge.append([gauge_times[gi], st, float(sarn.get(st, 0.0))])
        gi += 1
    gate_events.sort(key=lambda r: (r[0], r[1]))
    return {"gate_events": gate_events, "gauge": gauge}

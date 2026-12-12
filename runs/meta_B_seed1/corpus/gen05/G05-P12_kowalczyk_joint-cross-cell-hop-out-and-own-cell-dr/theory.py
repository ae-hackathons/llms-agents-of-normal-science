import heapq
def predict(experiment):
    def f(s):
        return (1.0 + 0.03 * float(s)) ** (-0.7)
    n = int(experiment.get("stations") or 1000000)
    raw = {}
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]) % n
            raw[st] = raw.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            for st in range(a, b):
                raw[st % n] = raw.get(st % n, 0.0) + amt
    dist = {}; Ef = {}; sumEf = float(n) * f(0.0)
    def make_dist(amt):
        if amt <= 0: return {0: 1.0}
        lo = int(amt // 1); frac = amt - lo
        if frac < 1e-12: return {lo: 1.0}
        if frac > 1 - 1e-12: return {lo + 1: 1.0}
        return {lo: 1.0 - frac, lo + 1: frac}
    def ef_of(d): return sum(pr * f(s) for s, pr in d.items())
    for st, amt in raw.items():
        d = make_dist(amt)
        if d == {0: 1.0}: continue
        dist[st] = d; e = ef_of(d); Ef[st] = e; sumEf += e - f(0.0)
    gates = set(int(g) % n for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    kivs = experiment.get("kivs") or []
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or []))
    gauge_stations = [int(st) % n for st in (gauges.get("stations") or [])]
    gate_events = []; gauge = []; heap = []; seq = [0]
    def push(t, kind, ki, cell, d, delta=0.0, token=0):
        heapq.heappush(heap, (t, kind, seq[0], ki, cell, d, delta, token)); seq[0] += 1
    cur_cell = {}; carried = {}; token = {}; tau_cur = {}; tau_start = {}; exit_time = {}; prog = {}
    for ki, kiv in enumerate(kivs):
        cell = int(kiv["station"]) % n; d = int(kiv["direction"])
        cur_cell[ki] = cell; carried[ki] = 0.0; token[ki] = 0
        push(0.0, 2, ki, cell, d)
    gi = 0
    def expected_s(st):
        d = dist.get(st); return 0.0 if d is None else sum(s * pr for s, pr in d.items())
    def flush(upto):
        nonlocal gi
        while gi < len(gauge_times) and gauge_times[gi] < upto:
            for st in gauge_stations: gauge.append([gauge_times[gi], st, float(expected_s(st))])
            gi += 1
    def rescale_all(t, exclude=None):
        for ki in list(cur_cell.keys()):
            if ki == exclude: continue
            if ki not in exit_time: continue
            if exit_time[ki] <= t: continue
            if t > duration: continue
            cell = cur_cell[ki]
            ef_cell = Ef.get(cell, f(0.0))
            new_tau = ef_cell / (sumEf / n) if sumEf > 0 else 1.0
            old_tau = tau_cur.get(ki, new_tau)
            if old_tau <= 0: continue
            prog[ki] = prog.get(ki, 0.0) + (t - tau_start[ki]) / old_tau
            if prog[ki] < 0: prog[ki] = 0.0
            if prog[ki] > 1: prog[ki] = 1.0
            if abs(new_tau - old_tau) < 1e-15: continue
            new_exit = t + (1.0 - prog[ki]) * new_tau
            tau_cur[ki] = new_tau; tau_start[ki] = t; exit_time[ki] = new_exit
            token[ki] += 1
            d = int(kivs[ki]["direction"])
            push(new_exit, 1, ki, cell, d, 0.0, token[ki])
    while heap:
        t, kind, _, ki, cell, d, delta, tok = heapq.heappop(heap)
        if kind == 1 and tok != token.get(ki, 0): continue
        if t > duration and kind != 0: break
        flush(t)
        if kind == 2:
            cur_cell[ki] = cell
            ef_cell = Ef.get(cell, f(0.0))
            tau = ef_cell / (sumEf / n) if sumEf > 0 else 1.0
            tau_cur[ki] = tau; tau_start[ki] = t; prog[ki] = 0.0; exit_time[ki] = t + tau
            token[ki] += 1
            push(t + tau, 1, ki, cell, d, 0.0, token[ki])
        elif kind == 1:
            if t <= duration:
                gate = cell if d == 1 else (cell - 1) % n
                if gate in gates: gate_events.append([t, ki, gate, d])
            exit_time.pop(ki, None)
            if t <= duration:
                dist_cell = dist.get(cell)
                if dist_cell and carried.get(ki, 0.0) < 1.0:
                    supp = max(0.0, 1.0 - carried.get(ki, 0.0))
                    hop_prob = 0.0; nd = {}
                    for s, pr in dist_cell.items():
                        if s > 0:
                            p_hop = 0.050 * s / (s + 1.0) * supp
                            hop_prob += pr * p_hop
                            nd[s] = nd.get(s, 0.0) + pr * (1.0 - p_hop)
                            nd[s - 1] = nd.get(s - 1, 0.0) + pr * p_hop
                        else:
                            nd[s] = nd.get(s, 0.0) + pr
                    if hop_prob > 1e-15:
                        nd = {s: pr for s, pr in nd.items() if pr > 1e-12}
                        tot = sum(nd.values()); nd = {s: pr / tot for s, pr in nd.items()}
                        old_ef = Ef.get(cell, f(0.0)); new_ef = ef_of(nd)
                        if nd == {0: 1.0}: dist.pop(cell, None); Ef.pop(cell, None)
                        else: dist[cell] = nd; Ef[cell] = new_ef
                        sumEf += new_ef - old_ef
                        carried[ki] = carried.get(ki, 0.0) + hop_prob
                        push(t + 5.5, 0, ki, cell, d, hop_prob)
                        rescale_all(t, exclude=ki)
            push(t, 2, ki, (cell + d) % n, d)
        elif kind == 0:
            if t <= duration and delta > 0:
                carried[ki] = carried.get(ki, 0.0) - delta
                dest = cur_cell.get(ki, cell)
                ddist = dist.get(dest, {0: 1.0}); nd = {}
                for s, pr in ddist.items():
                    nd[s] = nd.get(s, 0.0) + pr * (1.0 - delta)
                    nd[s + 1] = nd.get(s + 1, 0.0) + pr * delta
                old_ef = Ef.get(dest, f(0.0)); new_ef = ef_of(nd)
                dist[dest] = nd; Ef[dest] = new_ef; sumEf += new_ef - old_ef
                rescale_all(t, exclude=None)
    while gi < len(gauge_times):
        if gauge_times[gi] <= duration or duration == 0:
            for st in gauge_stations: gauge.append([gauge_times[gi], st, float(expected_s(st))])
        gi += 1
    gate_events.sort(key=lambda r: (r[0], r[1]))
    return {"gate_events": gate_events, "gauge": gauge}

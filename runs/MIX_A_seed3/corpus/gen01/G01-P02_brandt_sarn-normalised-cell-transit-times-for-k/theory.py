import bisect

def predict(experiment):
    N = int(experiment.get("stations") or {"circuit":200,"cluster":12,"span":1000000}.get(experiment.get("instrument"), 200))
    duration = float(experiment.get("duration", 0) or 0)
    sarn = {}
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0))
        if "station" in dep:
            st = int(dep["station"]) % N
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            st = a % N
            steps = b - a
            if steps < 0:
                steps = ((b % N) - st) % N
            for i in range(steps):
                s = (st + i) % N
                sarn[s] = sarn.get(s, 0.0) + amt
    def g(s):
        return (1.0 + 0.03 * s) ** -0.7
    sum_g = (N - len(sarn)) * 1.0
    tau_dep = {}
    for st, s in sarn.items():
        gv = g(s)
        sum_g += gv
        tau_dep[st] = gv
    mean_g = sum_g / N if N else 1.0
    tau0 = 1.0 / mean_g
    tau_dep = {st: gv / mean_g for st, gv in tau_dep.items()}
    dep_sorted = sorted(tau_dep.keys())
    def interval_tau_sum(start, end, direction):
        if direction == 1:
            steps = ((end - start) % N) + 1
            total = steps * tau0
            if dep_sorted:
                if start <= end:
                    lo = bisect.bisect_left(dep_sorted, start); hi = bisect.bisect_right(dep_sorted, end)
                    idxs = dep_sorted[lo:hi]
                else:
                    lo = bisect.bisect_left(dep_sorted, start); idxs = dep_sorted[lo:]
                    hi = bisect.bisect_right(dep_sorted, end); idxs += dep_sorted[:hi]
                for st in idxs:
                    total += tau_dep[st] - tau0
            return total
        else:
            steps = ((start - end) % N) + 1
            total = steps * tau0
            if dep_sorted:
                if end <= start:
                    lo = bisect.bisect_left(dep_sorted, end); hi = bisect.bisect_right(dep_sorted, start)
                    idxs = dep_sorted[lo:hi]
                else:
                    hi = bisect.bisect_right(dep_sorted, start); idxs = dep_sorted[:hi]
                    lo = bisect.bisect_left(dep_sorted, end); idxs += dep_sorted[lo:]
                for st in idxs:
                    total += tau_dep[st] - tau0
            return total
    gates = experiment.get("gates") or []
    events = []
    for ki, kiv in enumerate(experiment.get("kivs") or []):
        start = int(kiv["station"]) % N
        direction = int(kiv["direction"])
        for gate in gates:
            gate = int(gate)
            if direction == 1:
                first = interval_tau_sum(start, gate, 1)
            else:
                first = interval_tau_sum(start, (gate + 1) % N, -1)
            t = first
            while t <= duration + 1e-9:
                events.append([float(t), int(ki), int(gate), int(direction)])
                t += N
                if N == 0:
                    break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges and gauges.get("stations") and gauges.get("times"):
        grows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                grows.append([float(tm), int(st), float(sarn.get(int(st) % N, 0.0))])
        out["gauge"] = grows
    return out

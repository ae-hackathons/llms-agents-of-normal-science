import math, random, heapq

def predict(experiment):
    N = int(experiment.get("stations") or {"circuit": 200, "cluster": 12, "span": 1000000, "wide_circuit_1000": 1000}.get(experiment.get("instrument"), 200))
    duration = float(experiment.get("duration", 0) or 0)
    THRESH = 5.5
    def P_of(n):
        return 0.0525 * n / (n + 1.45) if n > 0 else 0.0
    E0 = {}
    for d in experiment.get("sarn") or []:
        amt = float(d.get("amount", 0))
        if "station" in d:
            st = int(d["station"]) % N; E0[st] = E0.get(st, 0.0) + amt
        elif "from" in d:
            for j in range(int(d["from"]), int(d["to"])):
                st = j % N; E0[st] = E0.get(st, 0.0) + amt
    def g(s):
        return (1.0 + 0.03 * s) ** -0.7 if s >= 0 else 1.0
    # Mean-field run for gate events and fallback gauge.
    E = dict(E0)
    gb = sum(g(E.get(i, 0.0)) for i in range(N)) / N if N else 1.0
    def tau_mf(st):
        return g(E.get(st, 0.0)) / gb
    def landing_mf(st, dirn):
        cum = 0.0; cur = st
        for _ in range(max(1, N)):
            cur = (cur + dirn) % N
            cum += g(E.get(cur, 0.0)) / gb
            if cum >= THRESH: break
        return cur
    gates = set(int(x) for x in (experiment.get("gates") or []))
    events = []; kivs = []
    for ki, kv in enumerate(experiment.get("kivs") or []):
        st = int(kv["station"]) % N
        kivs.append({"ki": ki, "st": st, "dir": int(kv["direction"]), "arr": tau_mf(st)})
    def delta_mf(e):
        if e <= 0: return 0.0
        return P_of(e) * min(1.0, e) if e >= 1.0 else P_of(1.0) * e
    while kivs:
        k = min(kivs, key=lambda x: x["arr"])
        if k["arr"] > duration + 1e-9: break
        st = k["st"]; dirn = k["dir"]; t = k["arr"]
        gate = st if dirn == 1 else (st - 1) % N
        if gate in gates:
            events.append([float(t), int(k["ki"]), int(gate), int(dirn)])
        ei = E.get(st, 0.0)
        if ei > 1e-12:
            d = delta_mf(ei); dest = landing_mf(st, dirn)
            old_s = ei; old_d = E.get(dest, 0.0)
            E[st] = ei - d; E[dest] = old_d + d
            gb += (g(E[st]) - g(old_s) + g(E[dest]) - g(old_d)) / N if dest != st else (g(E[st]) - g(old_s)) / N
        k["st"] = (st + dirn) % N
        k["arr"] = t + tau_mf(k["st"])
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    gauge_mean = {}
    if gauges and gauges.get("stations") and gauges.get("times"):
        for tm in gauges["times"]:
            for s in gauges["stations"]:
                gauge_mean[(float(tm), int(s) % N)] = float(E.get(int(s) % N, 0.0))
    # Monte-Carlo replica average for gauge: integer units, p at CURRENT amount.
    gauge_mc = None
    try:
        nk = len(experiment.get("kivs") or [])
        visits = max(1, int(nk * max(duration, 1)))
        if nk and gauges and gauges.get("stations") and gauges.get("times"):
            nreps = 400 if visits <= 20000 else 120 if visits <= 80000 else 40 if visits <= 300000 else 0
            if nreps:
                rng = random.Random(20240501)
                gtimes = sorted(float(x) for x in gauges["times"])
                gst = [int(s) % N for s in gauges["stations"]]
                sums = {(tm, s): 0.0 for tm in gtimes for s in gst}
                def run_replica():
                    E = [0]*N
                    for st, amt in E0.items():
                        base = int(math.floor(amt + 1e-12)); frac = amt - base
                        E[st] += base + (1 if rng.random() < frac else 0)
                    gb = sum(g(x) for x in E)/N
                    heap = []
                    for ki, kv in enumerate(experiment.get("kivs") or []):
                        st = int(kv["station"]) % N; dirn = int(kv["direction"])
                        heapq.heappush(heap, (g(E[st])/gb, ki, st, dirn))
                    gi = 0; snaps = {}
                    while heap:
                        t, ki, st, dirn = heapq.heappop(heap)
                        while gi < len(gtimes) and t > gtimes[gi] + 1e-9:
                            snaps[gtimes[gi]] = [E[s] for s in gst]; gi += 1
                        if t > duration + 1e-9: break
                        ei = E[st]
                        if ei > 0 and rng.random() < P_of(ei):
                            cum = 0.0; cur = st; dest = st
                            for _ in range(N):
                                cur = (cur + dirn) % N
                                cum += g(E[cur])/gb
                                if cum >= THRESH: dest = cur; break
                            if dest != st:
                                os_, od = E[st], E[dest]
                                E[st] = os_-1; E[dest] = od+1
                                gb += (g(E[st])-g(os_)+g(E[dest])-g(od))/N
                        nst = (st + dirn) % N
                        heapq.heappush(heap, (t + g(E[nst])/gb, ki, nst, dirn))
                    while gi < len(gtimes):
                        snaps[gtimes[gi]] = [E[s] for s in gst]; gi += 1
                    return snaps
                for _ in range(nreps):
                    snaps = run_replica()
                    for tm in gtimes:
                        row = snaps.get(tm)
                        if row:
                            for s, v in zip(gst, row): sums[(tm, s)] += v
                gauge_mc = {k: v/nreps for k, v in sums.items()}
    except Exception:
        gauge_mc = None
    if gauges and gauges.get("stations") and gauges.get("times"):
        src = gauge_mc if gauge_mc is not None else gauge_mean
        out["gauge"] = [[float(tm), int(s), float(src.get((float(tm), int(s) % N), gauge_mean.get((float(tm), int(s) % N), 0.0)))] for tm in gauges["times"] for s in gauges["stations"]]
    return out

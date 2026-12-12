import math

def predict(experiment):
    N = int(experiment.get("stations") or {"circuit": 200, "cluster": 12, "span": 1000000}.get(experiment.get("instrument"), 200))
    duration = float(experiment.get("duration", 0) or 0)
    P = 0.04
    CARRY_BEATS = 6.0
    E = {}
    for d in experiment.get("sarn") or []:
        amt = float(d.get("amount", 0))
        if "station" in d:
            st = int(d["station"]) % N
            E[st] = E.get(st, 0.0) + amt
        elif "from" in d:
            a = int(d["from"]); b = int(d["to"])
            for j in range(a, b):
                st = j % N
                E[st] = E.get(st, 0.0) + amt
    def g(s):
        return (1.0 + 0.03 * s) ** -0.7 if s >= 0 else 1.0
    def sum_g():
        return N + sum(g(v) - 1.0 for v in E.values())
    def tau(st):
        return g(E.get(st, 0.0)) / (sum_g() / N)
    def landing(st, dirn):
        # station reached after about CARRY_BEATS of travel:
        # walk accumulating tau of cells after the source until the
        # cumulative time reaches CARRY_BEATS - 0.5 (nearest station
        # to the six-beat point).
        cum = 0.0
        cur = st
        for _ in range(max(1, int(N))):
            cur = (cur + dirn) % N
            cum += tau(cur)
            if cum >= CARRY_BEATS - 0.5:
                break
        return cur
    gates = set(int(x) for x in (experiment.get("gates") or []))
    events = []
    kivs = []
    for ki, kv in enumerate(experiment.get("kivs") or []):
        st = int(kv["station"]) % N
        dirn = int(kv["direction"])
        kivs.append({"ki": ki, "st": st, "dir": dirn, "t": 0.0, "arr": tau(st)})
    while kivs:
        k = min(kivs, key=lambda x: x["arr"])
        if k["arr"] > duration + 1e-9:
            break
        st = k["st"]; dirn = k["dir"]; t = k["arr"]
        gate = st if dirn == 1 else (st - 1) % N
        if gate in gates:
            events.append([float(t), int(k["ki"]), int(gate), int(dirn)])
        ei = E.get(st, 0.0)
        if ei > 1e-12:
            delta = P * min(1.0, ei)
            dest = landing(st, dirn)
            before = {s: tau(s) for s in (st, dest)}
            E[st] = ei - delta
            E[dest] = E.get(dest, 0.0) + delta
            after = {s: tau(s) for s in (st, dest)}
            for other in kivs:
                if other is k:
                    continue
                if other["st"] in (st, dest):
                    other["arr"] += (after[other["st"]] - before[other["st"]])
        k["t"] = t
        k["st"] = (st + dirn) % N
        k["arr"] = t + tau(k["st"])
        if N == 0:
            break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges and gauges.get("stations") and gauges.get("times"):
        grows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                grows.append([float(tm), int(st), float(E.get(int(st) % N, 0.0))])
        out["gauge"] = grows
    return out

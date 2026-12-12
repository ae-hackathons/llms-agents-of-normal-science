import math
def predict(experiment):
    N = int(experiment.get("stations") or {"circuit": 200, "cluster": 12, "span": 1000000, "wide_circuit_1000": 1000}.get(experiment.get("instrument"), 200))
    duration = float(experiment.get("duration", 0) or 0)
    THRESH = 5.5
    def P_of(n):
        return 0.0525 * n / (n + 1.45) if n > 0 else 0.0
    E = {}
    for d in experiment.get("sarn") or []:
        amt = float(d.get("amount", 0))
        if "station" in d:
            st = int(d["station"]) % N; E[st] = E.get(st, 0.0) + amt
        elif "from" in d:
            for j in range(int(d["from"]), int(d["to"])):
                st = j % N; E[st] = E.get(st, 0.0) + amt
    def g(s):
        return (1.0 + 0.03 * s) ** -0.7 if s >= 0 else 1.0
    def gbar():
        return sum(g(E.get(i, 0.0)) for i in range(N)) / N if N else 1.0
    def tau(st):
        return g(E.get(st, 0.0)) / gbar()
    def landing(st, dirn):
        cum = 0.0; cur = st
        for _ in range(max(1, N)):
            cur = (cur + dirn) % N
            cum += tau(cur)
            if cum >= THRESH: break
        return cur
    gates = set(int(x) for x in (experiment.get("gates") or []))
    events = []; kivs = []
    for ki, kv in enumerate(experiment.get("kivs") or []):
        st = int(kv["station"]) % N
        kivs.append({"ki": ki, "st": st, "dir": int(kv["direction"]), "arr": tau(st)})
    while kivs:
        k = min(kivs, key=lambda x: x["arr"])
        if k["arr"] > duration + 1e-9: break
        st = k["st"]; dirn = k["dir"]; t = k["arr"]
        gate = st if dirn == 1 else (st - 1) % N
        if gate in gates:
            events.append([float(t), int(k["ki"]), int(gate), int(dirn)])
        ei = E.get(st, 0.0)
        if ei > 1e-12:
            delta = P_of(ei) * min(1.0, ei)
            dest = landing(st, dirn)
            E[st] = ei - delta
            E[dest] = E.get(dest, 0.0) + delta
        k["st"] = (st + dirn) % N
        k["arr"] = t + tau(k["st"])
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges and gauges.get("stations") and gauges.get("times"):
        out["gauge"] = [[float(tm), int(s), float(E.get(int(s) % N, 0.0))] for tm in gauges["times"] for s in gauges["stations"]]
    return out

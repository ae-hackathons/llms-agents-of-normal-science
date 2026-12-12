def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        inst = str(experiment.get("instrument", "circuit"))
        N = {"circuit": 200, "cluster": 12, "span": 1000000}.get(inst, 200)
    a = [0.0] * N
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            a[int(dep["station"]) % N] += amt
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                a[s % N] += amt
    def phi(x):
        if x <= 0:
            return 1.0
        H = x / (48.05 + 1.158 * x)
        return 1.0 - H
    phis = [phi(x) for x in a]
    mean_phi = sum(phis) / N if N else 1.0
    tau = [p / mean_phi for p in phis]
    gates_wanted = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    gate_events = []
    for kiv_idx, kv in enumerate(experiment.get("kivs") or []):
        cur = int(kv.get("station", 0)) % N
        direction = int(kv.get("direction", 1))
        t = 0.0
        for _ in range(int(duration * 3) + 10000):
            t += tau[cur]
            if t > duration:
                break
            nxt = (cur + direction) % N
            gate = cur if direction == 1 else nxt
            if gate in gates_wanted:
                gate_events.append([t, kiv_idx, gate, direction])
            cur = nxt
    gate_events.sort(key=lambda x: x[0])
    gauge = []
    g = experiment.get("gauges") or {}
    for tm in g.get("times") or []:
        for st in g.get("stations") or []:
            st = int(st)
            gauge.append([float(tm), st, float(a[st % N])])
    return {"gate_events": gate_events, "gauge": gauge}

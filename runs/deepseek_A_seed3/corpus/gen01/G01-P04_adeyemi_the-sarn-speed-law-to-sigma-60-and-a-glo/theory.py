def predict(experiment):
    """Noise-free prediction: static sarn; hop from station s takes
    tau(s) = w(sarn_s)/Z, Z = N^{-1} sum_{all N stations} w(sarn_j),
    w(sigma) = (1+sigma/a)^(-p), a=33.5, p=0.704, w(0)=1.
    A gate event is recorded on arrival at the far station of the gate pair:
    gate = departure station for direction +1, gate = arrival station for -1.
    """
    N = int(experiment["stations"])
    a = 33.5
    p = 0.704

    dep = {}
    for d in experiment.get("sarn", []) or []:
        amt = float(d["amount"])
        if "station" in d:
            s = int(d["station"]) % N
            dep[s] = dep.get(s, 0.0) + amt
        else:
            for s in range(int(d["from"]), int(d["to"])):
                ss = s % N
                dep[ss] = dep.get(ss, 0.0) + amt

    def w(sig):
        if sig <= 0.0:
            return 1.0
        return (1.0 + sig / a) ** (-p)

    Z = 1.0 + sum(w(v) - 1.0 for v in dep.values()) / float(N)
    if Z <= 1e-12:
        Z = 1e-12

    def T(s):
        return w(dep.get(s % N, 0.0)) / Z

    dur = float(experiment.get("duration", 0.0))
    gates = set(int(g) for g in experiment.get("gates", []) or [])
    events = []
    for i, k in enumerate(experiment.get("kivs", []) or []):
        pos = int(k["station"]) % N
        dirn = 1 if int(k["direction"]) >= 0 else -1
        t = 0.0
        steps = 0
        while True:
            t += T(pos)
            if t > dur + 1e-9:
                break
            g = pos if dirn == 1 else (pos - 1) % N
            if g in gates:
                events.append([t, i, g, dirn])
            pos = (pos + dirn) % N
            steps += 1
            if steps > 5000000:
                break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}

    gg = experiment.get("gauges", {}) or {}
    sts = gg.get("stations", []) or []
    tms = gg.get("times", []) or []
    if sts and tms:
        rows = []
        for tt in tms:
            for s in sts:
                rows.append([float(tt), int(s), dep.get(int(s) % N, 0.0)])
        out["gauge"] = rows
    return out

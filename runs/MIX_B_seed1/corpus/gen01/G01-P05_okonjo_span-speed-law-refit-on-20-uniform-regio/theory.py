def predict(experiment):
    # Local speed law (G01-P05 best fit): v(s) = (1 + A*s)**B, A=0.030295, B=0.6951.
    # Step out of station u takes 1/v(s_u). Forward u->u+1 crosses gate u; backward u->u-1 crosses gate u-1.
    N = experiment.get("stations") or 1000000
    A, B = 0.030295, 0.6951
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            k = dep["station"] % N; sarn[k] = sarn.get(k, 0) + dep.get("amount", 0)
        elif "from" in dep and "to" in dep:
            for s_ in range(dep["from"], dep["to"]):
                k = s_ % N; sarn[k] = sarn.get(k, 0) + dep.get("amount", 0)
    gates = set(experiment.get("gates", []) or [])
    duration = experiment.get("duration", 4000)
    events = []
    for ki, kiv in enumerate(experiment.get("kivs", []) or []):
        u = kiv.get("station", 0); d = kiv.get("direction", 1); t = 0.0
        for _ in range(int(duration * 2) + 100):
            t += 1.0 / (1.0 + A * sarn.get(u % N, 0.0)) ** B
            if t > duration: break
            if d == 1:
                if u % N in gates: events.append([t, ki, u % N, 1])
                u += 1
            else:
                u -= 1
                if u % N in gates: events.append([t, ki, u % N, -1])
    events.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    g = experiment.get("gauges") or {}
    if isinstance(g, dict) and g.get("stations"):
        out["gauge"] = [[tm, st, sarn.get(st % N, 0.0)] for tm in g.get("times", [0]) for st in g["stations"]]
    return out

def predict(experiment):
    # Segment g (between stations g and g+1) transit time is 1/v(sarn at g+1),
    # with v the empirical fit for sarn in [0,30] (Claim 5). Sarn is taken as
    # the initial deposit; the stochastic +-1 transports of Claim 7 are not
    # predicted, as they do not affect a kiv's own gate times to first order.
    def v(s):
        if s < 0.0:
            s = 0.0
        return 0.999685 + 0.0211425 * s - 0.0000980029 * s * s + 8.1786e-07 * s ** 3
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sarn[int(dep["station"])] = sarn.get(int(dep["station"]), 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + float(dep["amount"])
    def seg_time(g):
        # segment g depends on sarn at its right-hand station g+1
        return 1.0 / v(sarn.get(g + 1, 0.0))
    gates = [int(g) for g in (experiment.get("gates", []) or [])]
    gate_set = set(gates)
    n_stations = experiment.get("stations", 2000)
    try:
        n_stations = int(n_stations)
    except Exception:
        n_stations = 2000
    events = []
    for kiv_idx, kiv in enumerate(experiment.get("kivs", []) or []):
        start = int(kiv["station"])
        direction = int(kiv["direction"])
        t = 0.0
        if direction == 1:
            g = start
            while g <= n_stations - 2:
                t += seg_time(g)
                if g in gate_set:
                    events.append([t, kiv_idx, g, 1])
                g += 1
        else:
            g = start - 1
            while g >= 0:
                t += seg_time(g)
                if g in gate_set:
                    events.append([t, kiv_idx, g, -1])
                g -= 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        grows = []
        for tt in gauges["times"]:
            for st in gauges["stations"]:
                grows.append([float(tt), int(st), float(sarn.get(int(st), 0.0))])
        out["gauge"] = grows
    return out

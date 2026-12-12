def predict(experiment):
    P_EV = 0.037  # per-traversal probability of moving one unit, flat for s>=1
    def p_s(s):
        return 0.0 if s <= 0 else P_EV
    stations = experiment.get("stations") or 1000000
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            k = dep["station"] % stations; sarn[k] = sarn.get(k, 0) + dep["amount"]
        elif "from" in dep and "to" in dep:
            for st in range(dep["from"], dep["to"]):
                k = st % stations; sarn[k] = sarn.get(k, 0) + dep["amount"]
    kivs = experiment.get("kivs", []) or []
    out = {"gate_events": []}
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations"):
        rows = []
        for tm in gauges.get("times", [0]):
            adj = {}
            for k, s in sarn.items():
                m = 0
                for kiv in kivs:
                    d = kiv.get("direction", 1); u = kiv.get("station", 0)
                    if (d == 1 and k >= u) or (d == -1 and k <= u):
                        m += 1
                if m == 0:
                    continue
                units = m * p_s(s)
                dirn = kivs[0].get("direction", 1) if kivs else 1
                recip = (k + 6 * dirn) % stations
                adj[k] = adj.get(k, 0) - units
                adj[recip] = adj.get(recip, 0) + units
            for st in gauges["stations"]:
                k = st % stations
                rows.append([tm, st, sarn.get(k, 0.0) + adj.get(k, 0.0)])
        out["gauge"] = rows
    return out

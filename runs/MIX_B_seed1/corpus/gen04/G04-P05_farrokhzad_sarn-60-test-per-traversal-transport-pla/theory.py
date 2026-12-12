def predict(experiment):
    # Expected (noise-free) gauge readings after sarn transport.
    # Per-traversal transport prob: saturating law fitted to donor-loss data
    # (G04-P05): p(s) = 0.052 * s / (s + 1.3), p(0) = 0.
    # Each traversal moves one unit 6 stations in the kiv direction (mean-field).
    import math
    stations = experiment.get("stations") or 1000000
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            k = dep["station"] % stations
            sarn[k] = sarn.get(k, 0.0) + dep["amount"]
        elif "from" in dep and "to" in dep:
            for st in range(dep["from"], dep["to"]):
                k = st % stations
                sarn[k] = sarn.get(k, 0.0) + dep["amount"]
    kivs = experiment.get("kivs", []) or []
    def p_of(s):
        if s <= 0:
            return 0.0
        return 0.052 * s / (s + 1.3)
    adj = {}
    for k, s in sarn.items():
        # count traversals per direction
        for dirn in (1, -1):
            m = 0
            for kiv in kivs:
                d = kiv.get("direction", 1)
                u = kiv.get("station", 0)
                if d != dirn:
                    continue
                if d == 1 and k >= u:
                    m += 1
                if d == -1 and k <= u:
                    m += 1
            if m == 0:
                continue
            units = m * p_of(s)
            recip = (k + 6 * dirn) % stations
            adj[k] = adj.get(k, 0.0) - units
            adj[recip] = adj.get(recip, 0.0) + units
    out = {"gate_events": []}
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations"):
        rows = []
        for tm in gauges.get("times", [0]):
            for st in gauges["stations"]:
                k = st % stations
                rows.append([tm, st, sarn.get(k, 0.0) + adj.get(k, 0.0)])
        out["gauge"] = rows
    return out

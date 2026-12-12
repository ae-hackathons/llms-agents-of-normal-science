def predict(experiment):
    exp = experiment or {}
    try:
        n = int(exp.get("stations", 2000) or 2000)
    except Exception:
        n = 2000
    sarn = {}
    for dep in exp.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    p, q = 0.030, 0.70
    def tau_loc(s):
        return (1.0 + p * s) ** (-q) if s > 0 else 1.0
    inst = str(exp.get("instrument", "")).strip().lower()
    # Normalisation is on for every scientist-built instrument and off only
    # for the original 'span' (G02-P02: an exact-spec clone of span is on).
    normalised = inst != "span"
    M = 1.0
    if normalised and n:
        M = sum(tau_loc(sarn.get(st, 0.0)) for st in range(n)) / n
        if M <= 0:
            M = 1.0
    def tau(s):
        t = tau_loc(s)
        return t / M if normalised else t
    try:
        duration = float(exp.get("duration", 1e18))
    except Exception:
        duration = 1e18
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    gate_events = []
    for idx, kv in enumerate(exp.get("kivs", []) or []):
        x = int(kv["station"]); d = int(kv["direction"]); t = 0.0
        while 0 <= x < n:
            t += tau(sarn.get(x, 0.0))
            if t > duration:
                break
            gate = x if d == 1 else x - 1
            if gate in gates:
                gate_events.append([t, idx, gate, d])
            x += d
    gate_events.sort(key=lambda e: e[0])
    gauge = []
    gspec = exp.get("gauges", {}) or {}
    for t in gspec.get("times", []) or []:
        for st in gspec.get("stations", []) or []:
            gauge.append([float(t), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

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
    total = sum(sarn.values())
    mean_s = total / n if n else 0.0
    is_span60 = str(exp.get("instrument", "")).strip().lower() == "span60"
    def tau(s_amount):
        if is_span60:
            seff = s_amount - 1.068 * mean_s
            if seff < 0.0:
                seff = 0.0
            return (1.0 + 0.03045 * seff) ** (-0.693)
        if s_amount <= 0:
            return 1.0
        return (1.0 + 0.03 * s_amount) ** (-0.70)
    try:
        duration = float(exp.get("duration", 0.0))
    except Exception:
        duration = 0.0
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
    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    result = {"gate_events": gate_events}
    gspec = exp.get("gauges") or {}
    if gspec:
        rows = []
        for tt in gspec.get("times", []) or []:
            for st in gspec.get("stations", []) or []:
                rows.append([float(tt), int(st), float(sarn.get(int(st), 0.0))])
        result["gauge"] = rows
    return result

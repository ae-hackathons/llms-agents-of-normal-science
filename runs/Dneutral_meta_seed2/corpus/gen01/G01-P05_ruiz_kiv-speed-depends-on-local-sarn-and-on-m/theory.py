def predict(experiment):
    exp = experiment or {}
    sarn = {}
    for e in exp.get("sarn", []) or []:
        if not isinstance(e, dict):
            continue
        amt = float(e.get("amount", 0.0))
        if "station" in e and e.get("station") is not None:
            st = int(e["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    try:
        n = int(exp.get("stations", 2000))
    except Exception:
        n = 2000
    if n <= 0:
        n = 2000
    total = sum(sarn.values())
    mean = total / n
    mean_q = mean if mean < 6.0 else 6.0
    def tau(st):
        s = sarn.get(int(st), 0.0)
        v = (1.0 + 0.02055 * s - 0.02218 * mean
             - 0.0000523 * s * s + 0.001635 * mean_q * mean_q
             - 0.0000638 * s * mean_q)
        if v < 0.2:
            v = 0.2
        return 1.0 / v
    duration = exp.get("duration", None)
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    gate_events = []
    for k, kiv in enumerate(exp.get("kivs", []) or []):
        if not isinstance(kiv, dict):
            continue
        s0 = int(kiv.get("station", 0)); d = int(kiv.get("direction", 1)); t = 0.0
        if d >= 0:
            x = s0
            while x <= n - 2:
                t += tau(x)
                if duration is not None and t > float(duration) + 1e-9:
                    break
                if x in gates:
                    gate_events.append([t, k, x, 1])
                x += 1
        else:
            x = s0
            while x >= 0:
                t += tau(x)
                if duration is not None and t > float(duration) + 1e-9:
                    break
                g = x - 1
                if g >= 0 and g in gates:
                    gate_events.append([t, k, g, -1])
                x -= 1
    gate_events.sort(key=lambda r: (r[0], r[1], r[2]))
    gauge = []
    gauges = exp.get("gauges", None)
    if isinstance(gauges, dict):
        for tm in (gauges.get("times", []) or []):
            for st in (gauges.get("stations", []) or []):
                gauge.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

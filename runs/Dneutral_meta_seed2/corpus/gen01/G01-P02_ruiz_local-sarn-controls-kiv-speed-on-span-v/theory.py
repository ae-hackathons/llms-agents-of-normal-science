def predict(experiment):
    exp = experiment or {}
    # Build sarn map station -> amount (sum deposits)
    sarn = {}
    for e in exp.get("sarn", []) or []:
        if not isinstance(e, dict):
            continue
        amt = float(e.get("amount", 0.0))
        if "station" in e and e.get("station") is not None:
            st = int(e["station"])
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    n = exp.get("stations", 2000)
    try:
        n = int(n)
    except Exception:
        n = 2000
    A, P = 0.0304, 0.694
    def tau(st):
        s = sarn.get(int(st), 0.0)
        base = 1.0 + A * s
        if base <= 0:
            base = 1e-9
        return 1.0 / (base ** P)
    duration = exp.get("duration", None)
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    gate_events = []
    for k, kiv in enumerate(exp.get("kivs", []) or []):
        if not isinstance(kiv, dict):
            continue
        s0 = int(kiv.get("station", 0))
        d = int(kiv.get("direction", 1))
        t = 0.0
        if d >= 0:
            x = s0
            # gate x is crossed after traversing station x; valid gates 0..n-2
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
        sts = gauges.get("stations", []) or []
        tms = gauges.get("times", []) or []
        for tm in tms:
            for st in sts:
                gauge.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}

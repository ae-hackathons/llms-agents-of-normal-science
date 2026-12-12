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
    inst = str(exp.get("instrument", ""))
    coeff = {
        "span": (0.0304, 0.694),
        "highsarn": (0.02981, 0.6953),
        "highsarn2": (0.0299, 0.6955),
        "spanlike": (0.03005, 0.695),
    }
    a, p = coeff.get(inst, (0.0300, 0.695))
    def tau(st):
        s = sarn.get(int(st), 0.0)
        base = 1.0 + a * s
        if base <= 0:
            base = 1e-9
        return 1.0 / (base ** p)
    duration = exp.get("duration", None)
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    events = []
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
                    events.append([t, k, x, 1])
                x += 1
        else:
            x = s0
            while x >= 0:
                t += tau(x)
                if duration is not None and t > float(duration) + 1e-9:
                    break
                g = x - 1
                if g >= 0 and g in gates:
                    events.append([t, k, g, -1])
                x -= 1
    events.sort(key=lambda r: (r[0], r[1], r[2]))
    out = {"gate_events": events, "gauge": []}
    gauges = exp.get("gauges", None)
    if isinstance(gauges, dict):
        rows = []
        for tm in (gauges.get("times", []) or []):
            for st in (gauges.get("stations", []) or []):
                rows.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
        out["gauge"] = rows
    return out

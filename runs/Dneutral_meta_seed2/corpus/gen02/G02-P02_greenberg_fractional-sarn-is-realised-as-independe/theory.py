def predict(experiment):
    import math
    exp = experiment or {}
    inst = str(exp.get("instrument", ""))
    known_n = {"span60": 2000, "highsarn": 2000, "highsarn2": 2500,
               "spanlike": 4000, "full300": 300}
    try:
        given = int(exp.get("stations")) if exp.get("stations") is not None else None
    except Exception:
        given = None
    if inst in known_n:
        n = known_n[inst]
    elif given is not None and given > 0:
        n = given
    else:
        n = 2000
    window = exp.get("window", None)
    if isinstance(window, (list, tuple)) and len(window) == 2:
        try:
            w_lo, w_hi = int(window[0]), int(window[1]) - 1
        except Exception:
            w_lo, w_hi = 0, n - 1
        ring = False
    elif inst in ("span", "spanlike"):
        w_lo, w_hi = 0, 1999
        ring = False
    else:
        w_lo, w_hi = 0, n - 1
        ring = True
    sarn = {}
    for e in exp.get("sarn", []) or []:
        if not isinstance(e, dict):
            continue
        try:
            amt = float(e.get("amount", 0.0))
        except Exception:
            continue
        if e.get("station") is not None:
            try:
                st = int(e["station"])
            except Exception:
                continue
            sarn[st] = sarn.get(st, 0.0) + amt
        elif e.get("from") is not None and e.get("to") is not None:
            for st in range(int(e["from"]), int(e["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def tau0(s):
        base = 1.0 + 0.03 * s
        return (base if base > 1e-12 else 1e-12) ** -0.7
    def etau0(s):
        # Fractional sarn is realised per station/repeat as floor or ceil
        # integers with probabilities 1-f and f. Expected tau0 is the mixture mean.
        try:
            lo = math.floor(s)
            hi = lo + 1
            f = s - lo
        except Exception:
            return tau0(s)
        if f <= 0.0:
            return tau0(float(lo))
        return (1.0 - f) * tau0(float(lo)) + f * tau0(float(hi))
    if inst == "span" and not (given is not None and given > 2000):
        mean_tau = 1.0
    else:
        inside = [sv for st, sv in sarn.items() if 0 <= st < n]
        deficit = sum(1.0 - etau0(sv) for sv in inside)
        mean_tau = 1.0 - deficit / n if n > 0 else 1.0
        if mean_tau <= 1e-12:
            mean_tau = 1e-12
    def tau(st):
        return etau0(sarn.get(int(st), 0.0)) / mean_tau
    try:
        duration = float(exp.get("duration")) if exp.get("duration") is not None else None
    except Exception:
        duration = None
    gates = set()
    for g in exp.get("gates", []) or []:
        try:
            gates.add(int(g))
        except Exception:
            pass
    events = []
    for k, kiv in enumerate(exp.get("kivs", []) or []):
        if not isinstance(kiv, dict):
            continue
        try:
            s0 = int(kiv.get("station", 0)); d = int(kiv.get("direction", 1))
        except Exception:
            continue
        d = 1 if d >= 0 else -1
        if not (w_lo <= s0 <= w_hi):
            continue
        t = 0.0
        x = s0
        steps = 0
        while True:
            t += tau(x)
            steps += 1
            if duration is not None and t > duration + 1e-9:
                break
            if ring:
                g = x if d > 0 else (x - 1) % n
                if g in gates:
                    events.append([t, k, g, d])
                if duration is None and steps >= n:
                    break
                x = (x + d) % n
            else:
                if d > 0:
                    if x < w_hi and x in gates:
                        events.append([t, k, x, 1])
                    if x >= w_hi:
                        break
                    x += 1
                else:
                    g = x - 1
                    if x > w_lo and g in gates:
                        events.append([t, k, g, -1])
                    if x <= w_lo:
                        break
                    x -= 1
    events.sort(key=lambda r: (r[0], r[1], r[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges", None)
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                try:
                    sti = int(st)
                    rows.append([float(tm), sti, float(sarn.get(sti, 0.0))])
                except Exception:
                    continue
        out["gauge"] = rows
    return out

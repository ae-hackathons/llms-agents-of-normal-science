def predict(experiment):
    import math
    exp = experiment or {}
    inst = str(exp.get("instrument", ""))
    known_n = {"span60": 2000, "highsarn": 2000, "highsarn2": 2500, "spanlike": 4000, "full300": 300, "winring4000": 4000}
    known_window = {"span": (0, 2000), "spanlike": (0, 2000), "winring4000": (0, 3900)}
    try:
        given = int(exp.get("stations")) if exp.get("stations") is not None else None
    except Exception:
        given = None
    if inst in known_n:
        n = known_n[inst]
    elif given is not None and given > 0:
        n = given
    elif inst == "span":
        n = 200000
    else:
        n = 2000
    window = exp.get("window", None)
    if isinstance(window, (list, tuple)) and len(window) == 2:
        try:
            w_lo, w_hi = int(window[0]), int(window[1])
        except Exception:
            w_lo, w_hi = 0, n
    elif inst in known_window:
        w_lo, w_hi = known_window[inst]
    else:
        w_lo, w_hi = 0, n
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
        if s < 0:
            return tau0(s)
        lo = math.floor(s)
        f = s - lo
        if f <= 0.0:
            return tau0(float(lo))
        return (1.0 - f) * tau0(float(lo)) + f * tau0(float(lo + 1))
    amounts = {}
    for st, sv in sarn.items():
        if 0 <= st < n:
            amounts[st] = sv
    if inst == "span" and inst not in known_n and not (given is not None and given > 2000):
        mean_tau = 1.0
        deficit = 0.0
    else:
        deficit = sum(1.0 - etau0(sv) for sv in amounts.values())
        mean_tau = 1.0 - deficit / n if n > 0 else 1.0
        if mean_tau <= 1e-12:
            mean_tau = 1e-12
    dn = deficit / n if n > 0 else 0.0
    def thr_for(sv):
        if sv <= 2.5:
            return 0.12
        if sv <= 3.5:
            return 0.153
        if sv <= 9.0:
            return 0.175
        if sv <= 12.0:
            return 0.11
        if sv <= 25.0:
            return 0.115
        return 0.11
    def tau(st):
        sv = amounts.get(int(st), 0.0)
        base = etau0(sv) / mean_tau
        if sv == 0.0:
            return base
        et = etau0(sv)
        z = dn / et if et > 0 else 0.0
        thr = thr_for(sv)
        if z <= thr:
            f = (z + 0.015) / 0.075
            if f > 1.0:
                f = 1.0
            eps = 0.00042 * f
        else:
            excess = dn - thr * et
            if 9.0 <= sv <= 35.0:
                slope = 0.0030
            elif sv < 9.0:
                slope = 0.0015
            else:
                slope = 0.0005
            eps_ratio = slope * excess
            if eps_ratio > 0.00045:
                eps_ratio = 0.00045
            eps = eps_ratio / mean_tau if mean_tau > 0 else eps_ratio
        val = base - eps
        return val if val > 1e-9 else 1e-9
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
        if not (w_lo <= s0 < w_hi):
            continue
        t = 0.0; x = s0; steps = 0
        while True:
            t += tau(x); steps += 1
            if duration is not None and t > duration + 1e-9:
                break
            if duration is None and steps >= n:
                break
            g = x if d > 0 else (x - 1) % n
            if g in gates:
                events.append([t, k, g, d])
            x = (x + d) % n
            if duration is None and steps >= n:
                break
    events.sort(key=lambda r: (r[0], r[1], r[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges", None)
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                try:
                    sti = int(st); rows.append([float(tm), sti, float(amounts.get(sti, 0.0))])
                except Exception:
                    continue
        out["gauge"] = rows
    return out

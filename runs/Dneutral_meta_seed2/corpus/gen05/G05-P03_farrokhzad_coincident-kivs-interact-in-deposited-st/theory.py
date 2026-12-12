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
    keys = [1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 40, 50, 60]
    def dev_pred(sv):
        if sv == 0.0:
            return 0.0
        k = min(keys, key=lambda x: abs(x - sv))
        tl = etau0(sv)
        dn1 = 0.11 * tl
        dn2 = 1.0 - tl / 1.10
        dn3 = 1.0 - tl / 1.38
        if k == 1:
            if dn >= dn3:
                return -min(210.0, 4000.0 * (dn - dn3))
            return -360.0 * min(1.0, dn / 0.05) if dn < dn2 else -min(210.0, 4500.0 * (dn - dn2))
        if k == 2:
            if dn >= dn3:
                return -min(230.0, 4000.0 * (dn - dn3))
            return -397.0 * min(1.0, dn / 0.05) if dn < dn2 else -min(230.0, 4500.0 * (dn - dn2))
        if k == 3:
            if dn >= dn3:
                return -min(600.0, 2800.0 * (dn - dn3))
            return -415.0 * min(1.0, dn / 0.05) if dn < dn2 else -min(600.0, 2800.0 * (dn - dn2))
        if k in (4, 5, 6, 8):
            if dn >= dn3:
                return -min(600.0, 4000.0 * (dn - dn3))
            bpre = {4: 4128.0, 5: 3050.0, 6: 2741.0, 8: 2778.0}[k]
            return -bpre * dn if dn < dn2 else -min(600.0, 4000.0 * (dn - dn2))
        if k == 10:
            if dn >= dn3:
                return -min(600.0, 4000.0 * (dn - dn3))
            if dn < dn1:
                return -410.0 * min(1.0, dn / 0.05)
            if dn < dn2:
                return -min(490.0, 3800.0 * (dn - dn1))
            return -min(600.0, 4000.0 * (dn - dn2))
        if k == 15:
            da = 0.155
            if dn < da:
                return -2395.0 * dn
            if dn < dn2:
                return -min(250.0, 2500.0 * (dn - da))
            if dn < dn3:
                return -min(250.0, 3500.0 * (dn - dn2))
            return -min(250.0, 4000.0 * (dn - dn3))
        if k == 20:
            if dn < dn1:
                return -301.0 * min(1.0, dn / 0.05)
            if dn < 0.42:
                return -min(210.0, 2800.0 * (dn - dn1))
            return -110.0
        if k == 30:
            if dn < dn1:
                return -216.0 * min(1.0, dn / 0.05)
            return -180.0
        if k == 40:
            if dn < dn1:
                return -59.0 * min(1.0, dn / 0.05)
            if dn < 0.30:
                return -min(240.0, 550.0 * (dn - dn1))
            return -120.0
        if k in (50, 60):
            a, ds, b, cap = {50: (19.0, 0.075, 700.0, 80.0), 60: (73.0, 0.108, 1160.0, 70.0)}[k]
            if dn < ds:
                return -a * min(1.0, dn / 0.05)
            if dn < dn2:
                return -min(cap, b * (dn - ds))
            return -min(cap, b * (dn - dn2))
        return 0.0
    slopes = {1: 117.5, 2: 136.5, 3: 128.5, 5: 443.8, 10: 310.8, 60: 80.3}
    def coinc_slope(sv):
        if sv == 0.0:
            return 0.0
        k = min(slopes, key=lambda x: abs(x - sv))
        return slopes[k]
    def tau(st, extra):
        sv = amounts.get(int(st), 0.0)
        if sv == 0.0:
            return etau0(sv) / mean_tau
        return (etau0(sv) + (dev_pred(sv) - coinc_slope(sv) * extra) * 1e-6) / mean_tau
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
    kiv_list = exp.get("kivs", []) or []
    group = {}
    for kk, kiv in enumerate(kiv_list):
        if isinstance(kiv, dict):
            try:
                group[kk] = sum(1 for kv in kiv_list if isinstance(kv, dict) and kv.get("station") == kiv.get("station") and kv.get("direction") == kiv.get("direction"))
            except Exception:
                group[kk] = 1
        else:
            group[kk] = 1
    events = []
    for kk, kiv in enumerate(kiv_list):
        if not isinstance(kiv, dict):
            continue
        try:
            s0 = int(kiv.get("station", 0)); d = int(kiv.get("direction", 1))
        except Exception:
            continue
        d = 1 if d >= 0 else -1
        if not (w_lo <= s0 < w_hi):
            continue
        extra = max(0, group.get(kk, 1) - 1)
        t = 0.0; x = s0; steps = 0
        while True:
            t += tau(x, extra); steps += 1
            if duration is not None and t > duration + 1e-9:
                break
            if duration is None and steps >= n:
                break
            g = x if d > 0 else (x - 1) % n
            if g in gates:
                events.append([t, kk, g, d])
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

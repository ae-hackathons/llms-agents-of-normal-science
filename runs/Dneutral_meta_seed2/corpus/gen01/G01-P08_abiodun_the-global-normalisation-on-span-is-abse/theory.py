def predict(experiment):
    exp = experiment or {}
    # --- instrument station count N (denominator of the global mean) ---
    inst = str(exp.get("instrument", ""))
    known = {"span60": 2000, "highsarn": 2000, "highsarn2": 2500, "spanlike": 4000}
    given = exp.get("stations", None)
    try:
        given = int(given) if given is not None else None
    except Exception:
        given = None
    if inst in known:
        n = known[inst]
    elif inst == "span":
        # span shows no detectable normalisation (see paper): treat as unnormalised.
        # If a caller supplies a station count larger than span's 2000-station
        # window, respect it as the instrument size.
        n = given if (given is not None and given > 2000) else None
    else:
        n = given if given is not None else 2000
    # --- sarn per station (overlapping deposits add) ---
    sarn = {}
    for e in exp.get("sarn", []) or []:
        if not isinstance(e, dict):
            continue
        try:
            amt = float(e.get("amount", 0.0))
        except Exception:
            continue
        if "station" in e and e.get("station") is not None:
            st = int(e["station"])
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def tau0(s):
        base = 1.0 + 0.03 * s
        if base <= 1e-12:
            base = 1e-12
        return base ** -0.7
    if n is None:
        mean_tau = 1.0
    else:
        # mean of tau0 over all n stations; stations outside the deposited
        # set (and outside the window) contribute tau0(0)=1.
        # Only deposited stations with 0 <= st < n can be inside the instrument.
        inside = {st: sv for st, sv in sarn.items() if 0 <= st < n}
        deficit = sum(1.0 - tau0(sv) for sv in inside.values())
        mean_tau = 1.0 - deficit / n
        if mean_tau <= 1e-12:
            mean_tau = 1e-12
    def tau(st):
        return tau0(sarn.get(int(st), 0.0)) / mean_tau
    duration = exp.get("duration", None)
    try:
        duration = float(duration) if duration is not None else None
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
        if d >= 0:
            hi = (n - 2) if n is not None else 1998
            targets = sorted(g for g in gates if s0 <= g <= hi)
            if not targets:
                continue
            last = targets[-1]
            t = 0.0; x = s0
            while x <= last:
                t += tau(x)
                if duration is not None and t > duration + 1e-9:
                    break
                if x in gates:
                    events.append([t, k, x, 1])
                x += 1
        else:
            targets = sorted((g for g in gates if g < s0), reverse=True)
            if not targets:
                continue
            last = targets[-1]
            t = 0.0; x = s0
            while x >= last + 1:
                t += tau(x)
                if duration is not None and t > duration + 1e-9:
                    break
                g = x - 1
                if g in gates:
                    events.append([t, k, g, -1])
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

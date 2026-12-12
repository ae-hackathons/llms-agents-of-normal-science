def predict(experiment):
    exp = experiment or {}
    A = 0.03
    B = 0.7
    KNOWN_N = {"span60": 2000, "highspan": 5000, "highsarnx": 5000, "span5k": 5000,
               "per30null2000": 2000, "per60win2000": 2000, "twinp30null2000": 2000,
               "twinp60win2000": 2000, "per30null2k": 2000, "per60win2k": 2000,
               "per30win2000": 2000, "total1000null2000": 2000, "span200": 200,
               "small200": 200, "big1000": 1000, "win100n5000": 5000, "full200": 200}
    inst = str(exp.get("instrument", "") or "").lower()
    if inst == "span":
        N = None
    else:
        try:
            N = int(exp.get("stations"))
            if N <= 0:
                N = KNOWN_N.get(inst, 2000)
        except Exception:
            N = KNOWN_N.get(inst, 2000)
    sarn = {}
    for dep in exp.get("sarn") or []:
        if not isinstance(dep, dict):
            continue
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def tau0(s):
        return (1.0 + A * float(s)) ** (-B) if s > 0 else 1.0
    if N is None:
        denom = 1.0
        Nsteps = 2000
    else:
        total = 0.0
        nd = 0
        for st, amt in sarn.items():
            if 0 <= st < N:
                total += tau0(amt); nd += 1
        # Mean over ALL N stations, on either side of any kiv release.
        denom = ((N - nd) + total) / N
        Nsteps = N
    gates = set()
    for g in exp.get("gates") or []:
        try:
            gates.add(int(g))
        except Exception:
            pass
    dur = exp.get("duration")
    duration = float("inf") if dur is None else float(dur)
    events = []
    for idx, kv in enumerate(exp.get("kivs") or []):
        if not isinstance(kv, dict):
            continue
        pos = int(kv.get("station", 0))
        direction = 1 if int(kv.get("direction", 1)) >= 0 else -1
        t = 0.0
        for _ in range(Nsteps + 3):
            if pos < 0 or pos >= Nsteps:
                break
            t += tau0(sarn.get(pos, 0.0)) / denom
            if t > duration:
                break
            dest = pos + direction
            gate = pos if direction == 1 else dest
            if gate in gates:
                events.append([t, idx, gate, direction])
            pos = dest
            if pos < 0 or pos >= Nsteps:
                break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        gauge = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                gauge.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
        out["gauge"] = gauge
    return out

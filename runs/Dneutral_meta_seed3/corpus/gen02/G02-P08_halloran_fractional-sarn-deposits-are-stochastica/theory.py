import heapq

def predict(experiment):
    sarn0 = {}
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]); sarn0[st] = sarn0.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn0[st] = sarn0.get(st, 0.0) + amt
    sarn = dict(sarn0)
    n = experiment.get("stations")
    try:
        n = int(n) if n is not None else None
    except Exception:
        n = None
    duration = experiment.get("duration")
    gates_wanted = set(int(g) for g in (experiment.get("gates", []) or []))
    gauges = experiment.get("gauges") or {}
    gauge_times = []
    if isinstance(gauges, dict):
        gauge_times = [float(t) for t in (gauges.get("times", []) or [])]
    max_time = 0.0
    if duration is not None:
        max_time = max(max_time, float(duration))
    if gauge_times:
        max_time = max(max_time, max(gauge_times))
    if n is None and max_time == 0.0:
        max_time = 10000.0
    def tau_of(s):
        if s <= 0:
            return 1.0
        return (1.0 + 0.03 * s) ** -0.7
    def speed(cell):
        s = sarn.get(int(cell), 0.0)
        if s <= 0:
            return 1.0
        fl = int(s // 1)
        f = s - fl
        if f < 1e-12:
            return 1.0 / tau_of(s)
        etau = (1.0 - f) * tau_of(fl) + f * tau_of(fl + 1)
        return 1.0 / etau
    def init_p(s):
        if s <= 0:
            return 0.0
        return 0.0506 * s / (s + 0.91)
    def init_p_eff(s):
        if s <= 0:
            return 0.0
        fl = int(s // 1)
        f = s - fl
        if f < 1e-12:
            return init_p(s)
        p_lo = init_p(fl) if fl > 0 else 0.0
        return (1.0 - f) * p_lo + f * init_p(fl + 1)
    events = []
    seq = 0
    def push(t, typ, kiv, cell, extra=None, version=0):
        nonlocal seq
        heapq.heappush(events, (float(t), typ, seq, int(kiv), int(cell), extra, int(version))); seq += 1
    kivs = []
    for rel in experiment.get("kivs", []) or []:
        kivs.append({"dir": int(rel["direction"]), "cell": int(rel["station"]), "active": True,
                     "pending": [], "remaining": 1.0, "speed": 1.0, "last": 0.0, "version": 0, "in_cell": False})
        push(0.0, 1, len(kivs) - 1, int(rel["station"]))
    gate_events = []
    contrib = []
    steps = 0
    while events and steps < 500000:
        steps += 1
        t, typ, _, k, cell, extra, version = heapq.heappop(events)
        if n is None and t > max_time + 1e-9:
            continue
        st = kivs[k]
        if typ == 1:
            if not st["active"]:
                continue
            if st["dir"] == 1 and n is not None and cell >= n:
                st["active"] = False; continue
            if st["dir"] == -1 and cell < 0:
                st["active"] = False; continue
            st["cell"] = cell; st["in_cell"] = True; st["remaining"] = 1.0
            st["speed"] = speed(cell); st["last"] = t; st["version"] += 1
            push(t + 1.0 / st["speed"], 0, k, cell, None, st["version"])
        elif typ == 0:
            if not st["active"] or not st["in_cell"] or version != st["version"]:
                continue
            gate = cell if st["dir"] == 1 else cell - 1
            if gate in gates_wanted and gate >= 0 and (duration is None or t <= float(duration) + 1e-9):
                gate_events.append([t, k, gate, st["dir"]])
            st["in_cell"] = False
            s_now = sarn.get(cell, 0.0)
            if s_now > 0:
                free = 1.0 - sum(e for (dt, e) in st["pending"] if dt > t + 1e-12)
                if free > 0:
                    e = init_p_eff(s_now) * free
                    if e > 0:
                        sarn[cell] = s_now - e
                        contrib.append((t, cell, -e))
                        st["pending"].append((t + 5.5, e))
                        push(t + 5.5, 2, k, cell, e)
            nxt = cell + st["dir"]
            if st["dir"] == -1 and nxt < 0:
                st["active"] = False
            elif st["dir"] == 1 and n is not None and nxt >= n:
                st["active"] = False
            else:
                push(t, 1, k, nxt)
        else:
            e = extra if extra is not None else 0.0
            if not st["active"] or not st["in_cell"]:
                continue
            dest = st["cell"]
            sarn[dest] = sarn.get(dest, 0.0) + e
            contrib.append((t, dest, e))
            for k2, st2 in enumerate(kivs):
                if not st2["active"] or not st2["in_cell"] or st2["cell"] != dest:
                    continue
                elapsed = t - st2["last"]
                if elapsed < 0:
                    elapsed = 0.0
                st2["remaining"] = max(0.0, st2["remaining"] - st2["speed"] * elapsed)
                st2["speed"] = speed(dest); st2["last"] = t; st2["version"] += 1
                push(t + st2["remaining"] / st2["speed"], 0, k2, dest, None, st2["version"])
    gate_events.sort(key=lambda ev: (ev[0], ev[1], ev[2]))
    gauge = []
    if isinstance(gauges, dict):
        for tt in gauges.get("times", []) or []:
            for s in gauges.get("stations", []) or []:
                s = int(s); tt = float(tt); val = float(sarn0.get(s, 0.0))
                for ct, cs, d in contrib:
                    if cs == s and ct < tt:
                        val += d
                gauge.append([tt, s, val])
    return {"gate_events": gate_events, "gauge": gauge}

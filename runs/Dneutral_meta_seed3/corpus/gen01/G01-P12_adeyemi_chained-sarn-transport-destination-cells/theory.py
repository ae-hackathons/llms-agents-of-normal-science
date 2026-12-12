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
    def tau_of(cell):
        s = sarn.get(int(cell), 0.0)
        return (1.0 + 0.03 * s) ** -0.7 if s > 0 else 1.0
    def p_of(cell, kiv_dir):
        s = sarn.get(int(cell), 0.0)
        if s <= 0:
            return 0.0
        p = 0.02349 * (s ** 0.25505)
        prev = int(cell) - int(kiv_dir)
        if sarn0.get(prev, 0.0) > 0:
            p *= 0.833
        return min(0.25, p)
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
    if gates_wanted and duration is None and n is None:
        max_time = max(max_time, 10000.0)
    events = []; seq = 0
    def push(t, typ, kiv, cell, extra=None):
        nonlocal seq
        heapq.heappush(events, (float(t), typ, seq, kiv, int(cell), extra)); seq += 1
    state = []
    for rel in experiment.get("kivs", []) or []:
        state.append({"dir": int(rel["direction"]), "cell": int(rel["station"]), "active": True, "pending": []})
        push(0.0, 2, len(state) - 1, int(rel["station"]))
    gate_events = []; contrib = []; steps = 0
    while events and steps < 200000:
        steps += 1
        t, typ, _, k, cell, extra = heapq.heappop(events)
        if t > max_time + 1e-9:
            continue
        st = state[k]
        if typ == 2:
            if not st["active"]:
                continue
            if st["dir"] == 1 and n is not None and cell >= n:
                st["active"] = False; continue
            if st["dir"] == -1 and cell < 0:
                st["active"] = False; continue
            st["cell"] = cell
            push(t + tau_of(cell), 1, k, cell)
        elif typ == 1:
            if not st["active"]:
                continue
            gate = cell if st["dir"] == 1 else cell - 1
            if gate in gates_wanted and gate >= 0 and (duration is None or t <= float(duration) + 1e-9):
                gate_events.append([t, k, gate, st["dir"]])
            s_now = sarn.get(cell, 0.0)
            if s_now > 0:
                free = 1.0 - sum(e for (dt, e) in st["pending"] if dt > t + 1e-12)
                if free > 0:
                    if sarn0.get(cell, 0.0) > 0:
                        e = p_of(cell, st["dir"]) * free
                    else:
                        e = s_now * 0.02349 * free
                    if e > 0:
                        sarn[cell] = s_now - e
                        contrib.append((t, cell, -e))
                        st["pending"].append((t + 5.5, e))
                        push(t + 5.5, 0, k, cell, e)
            nxt = cell + st["dir"]
            if st["dir"] == -1 and nxt < 0:
                st["active"] = False
            elif st["dir"] == 1 and n is not None and nxt >= n:
                st["active"] = False
            else:
                push(t, 2, k, nxt)
        else:
            e = extra if extra is not None else 0.0
            if st["active"]:
                dest = st["cell"]
                sarn[dest] = sarn.get(dest, 0.0) + e
                contrib.append((t, dest, e))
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

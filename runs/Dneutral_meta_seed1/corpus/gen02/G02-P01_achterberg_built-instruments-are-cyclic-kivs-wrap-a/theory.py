def _tau0(a):
    if a <= 0:
        return 1.0
    return 1.0 / ((1.0 + 0.03 * a) ** 0.7)

_KNOWN_STATIONS = {"span": 2000, "hi3000": 2000, "twinspan": 2000, "win500": 2000, "big4000": 4000, "halfwindow2000": 2000, "mid1000full": 1000, "offset2000": 2000, "strong500": 500}

def predict(experiment):
    instrument = experiment.get("instrument")
    stations = experiment.get("stations")
    if stations is None:
        stations = _KNOWN_STATIONS.get(instrument, 2000)
    stations = int(stations or 2000)
    sarn = [0.0] * stations
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if dep.get("station") is not None:
            st = int(dep["station"])
            if 0 <= st < stations:
                sarn[st] += amt
        elif dep.get("from") is not None:
            a = int(dep["from"]); b = int(dep["to"])
            for st in range(max(a, 0), min(b, stations)):
                sarn[st] += amt
    tau0 = [_tau0(x) for x in sarn]
    is_native = (instrument is None or instrument == "span")
    if is_native:
        tau = tau0[:]
    else:
        mean = sum(tau0) / float(stations) if stations else 1.0
        scale = mean if mean != 0 else 1.0
        tau = [t / scale for t in tau0]
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = experiment.get("duration", None)
    events = []
    for kiv_idx, kiv in enumerate(experiment.get("kivs") or []):
        start = int(kiv["station"]); direction = int(kiv["direction"])
        t = 0.0
        st = start
        steps = 0
        while 0 <= st < stations:
            if duration is None and steps >= stations:
                break
            t += tau[st]
            steps += 1
            if duration is not None and t > float(duration) + 1e-9:
                break
            if direction > 0:
                if st in gates:
                    events.append([t, kiv_idx, st, 1])
                st += 1
                if st >= stations:
                    if is_native:
                        break
                    st = 0
            else:
                gate = st - 1
                if gate in gates:
                    events.append([t, kiv_idx, gate, -1])
                st -= 1
                if st < 0:
                    if is_native:
                        break
                    st = stations - 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges", None)
    if gauges:
        rows = []
        for tm in gauges.get("times", []):
            for st in gauges.get("stations", []):
                st_i = int(st)
                reading = sarn[st_i] if 0 <= st_i < stations else 0.0
                rows.append([float(tm), st_i, float(reading)])
        out["gauge"] = rows
    return out

def _tau0(a):
    if a <= 0:
        return 1.0
    return 1.0 / ((1.0 + 0.03 * a) ** 0.7)

def predict(experiment):
    stations = int(experiment.get("stations", 2000) or 2000)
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
    instrument = experiment.get("instrument")
    if instrument is None or instrument == "span":
        scale = 1.0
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
        if direction > 0:
            st = start
            while 0 <= st < stations:
                t += tau[st]
                if duration is not None and t > float(duration) + 1e-9:
                    break
                if st in gates:
                    events.append([t, kiv_idx, st, 1])
                st += 1
        else:
            st = start
            while 0 <= st < stations:
                t += tau[st]
                if duration is not None and t > float(duration) + 1e-9:
                    break
                gate = st - 1
                if gate in gates:
                    events.append([t, kiv_idx, gate, -1])
                st -= 1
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

def predict(experiment):
    import math
    stations = int(experiment.get("stations", 1000000) or 1000000)
    duration = float(experiment.get("duration", 0) or 0)
    # sarn per station
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            st = int(dep["station"]) % stations
            sarn[st] = sarn.get(st, 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            amt = float(dep["amount"])
            for st in range(int(dep["from"]), int(dep["to"])):
                st_m = st % stations
                sarn[st_m] = sarn.get(st_m, 0.0) + amt
    def tau(s):
        if s <= 0:
            return 1.0
        return (1.0 + 0.03030171 * s) ** (-0.69527589)
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    gate_events = []
    for kiv_id, kiv in enumerate(experiment.get("kivs", []) or []):
        st = int(kiv["station"]) % stations
        direction = int(kiv["direction"])
        t = 0.0
        # step station by station; at most ~10000 steps needed for duration<=4000
        for _ in range(200000):
            if t > duration:
                break
            t += tau(sarn.get(st, 0.0))
            if direction == 1:
                g = st
            else:
                g = (st - 1) % stations
            if g in gates and t <= duration + 1e-9:
                gate_events.append([t, kiv_id, g, direction])
            st = (st + direction) % stations
    gate_events.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": gate_events}
    gauges = experiment.get("gauges") or {}
    if gauges and gauges.get("stations") and gauges.get("times"):
        gauge = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                gauge.append([float(tm), int(st), float(sarn.get(int(st) % stations, 0.0))])
        out["gauge"] = gauge
    return out

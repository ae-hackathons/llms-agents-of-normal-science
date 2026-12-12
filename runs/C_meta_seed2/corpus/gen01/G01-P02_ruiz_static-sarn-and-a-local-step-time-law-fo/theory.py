def predict(experiment):
    stations = experiment.get("stations", 2000)
    try:
        stations = int(stations)
    except Exception:
        stations = 2000
    # Build sarn profile: overlapping deposits add.
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        amount = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"])
            sarn[s] = sarn.get(s, 0.0) + amount
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + amount

    def tau(s_amount):
        # Step time from a station with this sarn. Claim 3.
        val = 1.0 + 0.03 * s_amount
        if val <= 0:
            val = 1e-12
        return val ** (-0.70)

    duration = float(experiment.get("duration", 0.0))
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    gate_events = []
    for kiv_index, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"])
        direction = int(kiv["direction"])
        t = 0.0
        if direction == 1:
            while 0 <= pos < stations:
                t += tau(sarn.get(pos, 0.0))
                if t > duration:
                    break
                gate = pos  # crossing pos -> pos+1
                if gate in gates:
                    gate_events.append([t, kiv_index, gate, 1])
                pos += 1
        elif direction == -1:
            while 0 <= pos < stations:
                t += tau(sarn.get(pos, 0.0))
                if t > duration:
                    break
                gate = pos - 1  # crossing pos -> pos-1
                if gate in gates:
                    gate_events.append([t, kiv_index, gate, -1])
                pos -= 1
    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    result = {"gate_events": gate_events}
    gauges = experiment.get("gauges") or {}
    if gauges:
        gauge_rows = []
        for time in gauges.get("times", []) or []:
            for station in gauges.get("stations", []) or []:
                st = int(station)
                gauge_rows.append([float(time), st, float(sarn.get(st, 0.0))])
        result["gauge"] = gauge_rows
    return result

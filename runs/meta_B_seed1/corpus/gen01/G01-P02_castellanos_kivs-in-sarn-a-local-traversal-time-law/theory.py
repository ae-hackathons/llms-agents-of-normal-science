def predict(experiment):
    # Empirical law: traversal time of a station with sarn s is
    # f(s) = (1 + 0.0303*s) ** (-0.695); empty f(0)=1.
    # Gate times are cumulative sums of f over stations traversed,
    # starting with the release station. Sarn is static.
    def f(s):
        return (1.0 + 0.0303 * s) ** (-0.695)
    stations = experiment.get("stations") or 1000000
    # Build sarn map station -> amount
    sarn = {}
    for item in experiment.get("sarn") or []:
        if "from" in item and "to" in item:
            a = int(item["from"]); b = int(item["to"]); amt = float(item.get("amount", 0))
            for st in range(a, b):
                sarn[st % stations] = sarn.get(st % stations, 0.0) + amt
        elif "station" in item:
            st = int(item["station"]) % stations
            sarn[st] = sarn.get(st, 0.0) + float(item.get("amount", 0))
    gates_wanted = set(int(g) % stations for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0)
    gate_events = []
    for kiv_id, kiv in enumerate(experiment.get("kivs") or []):
        start = int(kiv["station"]) % stations
        direction = int(kiv.get("direction", 1))
        t = 0.0
        station = start
        # Walk station by station; at most enough steps to exceed duration
        # by a safe margin (speed <= ~1.57 for s<=30, but allow faster bound).
        max_steps = int(duration * 3) + 10000
        for _ in range(max_steps):
            t += f(sarn.get(station, 0.0))
            if t > duration and duration > 0:
                break
            if direction == 1:
                gate = station  # gate between station and station+1
                next_station = (station + 1) % stations
            else:
                gate = (station - 1) % stations  # gate between station-1 and station
                next_station = (station - 1) % stations
            if gate in gates_wanted:
                gate_events.append([t, kiv_id, gate, direction])
            station = next_station
    gate_events.sort(key=lambda r: (r[0], r[1]))
    result = {"gate_events": gate_events}
    gauges = experiment.get("gauges") or {}
    if gauges:
        gstations = gauges.get("stations") or []
        gtimes = gauges.get("times") or []
        gauge = []
        for tm in gtimes:
            for st in gstations:
                gauge.append([float(tm), int(st), float(sarn.get(int(st) % stations, 0.0))])
        result["gauge"] = gauge
    return result

def predict(experiment):
    n = int(experiment.get("stations", experiment.get("instrument_stations", 0)))
    if n <= 0:
        raise ValueError("experiment must include a positive 'stations' field")
    sarn = [0.0] * n
    for d in experiment.get("sarn", []):
        if "station" in d:
            sarn[int(d["station"]) % n] += float(d["amount"])
        else:
            a, b, x = int(d["from"]), int(d["to"]), float(d["amount"])
            for j in range(a, b):
                sarn[j % n] += x
    total = sum(sarn)
    selected = set(int(g) % n for g in experiment.get("gates", []))
    duration = float(experiment.get("duration", 0))
    events = []
    for k, kiv in enumerate(experiment.get("kivs", [])):
        station = int(kiv["station"]) % n
        direction = int(kiv["direction"])
        t = 0.0
        for _ in range(1000000):
            dt = 1.0 + total / 640.0 - 3.0 * sarn[station] / 160.0
            t += dt
            gate = station if direction == 1 else (station - 1) % n
            station = (station + direction) % n
            if t > duration:
                break
            if gate in selected:
                events.append([t, k, gate, direction])
    events.sort(key=lambda row: (row[0], row[1], row[2]))
    return {"gate_events": events}

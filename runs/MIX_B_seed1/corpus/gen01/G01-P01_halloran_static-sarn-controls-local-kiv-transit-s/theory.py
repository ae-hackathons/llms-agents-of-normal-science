def predict(experiment):
    n = int(experiment.get("stations", 1000000))
    deposits = [0.0] * n
    for item in experiment.get("sarn", []):
        if "station" in item:
            deposits[int(item["station"]) % n] += float(item["amount"])
        else:
            a, b, amount = int(item["from"]), int(item["to"]), float(item["amount"])
            for j in range(a, b):
                deposits[j % n] += amount
    selected = set(int(g) % n for g in experiment.get("gates", []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for kiv, release in enumerate(experiment.get("kivs", [])):
        pos = int(release["station"]) % n
        direction = 1 if int(release["direction"]) > 0 else -1
        t = 0.0
        while True:
            source = pos
            t += 1.0 / (1.0 + 0.02 * deposits[source])
            if t > duration:
                break
            gate = source if direction == 1 else (source - 1) % n
            if gate in selected:
                events.append([t, kiv, gate, direction])
            pos = (source + direction) % n
    events.sort(key=lambda row: row[0])
    gauge = []
    request = experiment.get("gauges", {})
    for time in request.get("times", []):
        for station in request.get("stations", []):
            gauge.append([float(time), int(station), deposits[int(station) % n]])
    return {"gate_events": events, "gauge": gauge}

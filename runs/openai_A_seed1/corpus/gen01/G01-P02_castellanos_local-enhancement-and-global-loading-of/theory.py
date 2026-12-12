def predict(experiment):
    n = int(experiment.get("stations", 0))
    if n <= 0:
        return {"gate_events": [], "gauge": []}
    field = [0.0] * n
    for dep in experiment.get("sarn", []):
        amount = float(dep.get("amount", 0.0))
        if "station" in dep:
            field[int(dep["station"]) % n] += amount
        else:
            a, b = int(dep["from"]), int(dep["to"])
            for s in range(a, b):
                field[s % n] += amount
    total = sum(field)
    gates = set(int(g) for g in experiment.get("gates", []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for k, release in enumerate(experiment.get("kivs", [])):
        s = int(release["station"]) % n
        d = 1 if int(release["direction"]) > 0 else -1
        t = 0.0
        # Validated only where each predicted rate is positive.
        for _ in range(1000000):
            rate = 1.0 + 0.020 * field[s] - 0.0015 * total
            if rate <= 0.0:
                break
            t += 1.0 / rate
            if t > duration + 1e-12:
                break
            gate = s if d == 1 else (s - 1) % n
            if gate in gates:
                events.append([t, k, gate, d])
            s = (s + d) % n
    events.sort(key=lambda row: (row[0], row[1], row[2]))
    gauge = []
    request = experiment.get("gauges", {}) or {}
    for time in request.get("times", []):
        for station in request.get("stations", []):
            gauge.append([float(time), int(station), field[int(station) % n]])
    return {"gate_events": events, "gauge": gauge}

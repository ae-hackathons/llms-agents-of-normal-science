def predict(experiment):
    n = int(experiment.get("stations", 1000000))
    sarn = [0.0] * n
    for d in experiment.get("sarn", []):
        a = float(d.get("amount", 0.0))
        if "station" in d:
            sarn[int(d["station"]) % n] += a
        elif "from" in d and "to" in d:
            for x in range(int(d["from"]), int(d["to"])):
                sarn[x % n] += a
    gates = set(int(g) for g in experiment.get("gates", []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for ki, k in enumerate(experiment.get("kivs", [])):
        pos = int(k["station"]) % n
        direction = int(k["direction"])
        t = 0.0
        while True:
            a = sarn[pos]
            rate = 1.0 + 0.0209 * a - 0.000073 * a * a
            if rate <= 0:
                break
            t += 1.0 / rate
            if t > duration:
                break
            gate = pos if direction == 1 else (pos - 1) % n
            if gate in gates:
                events.append([t, ki, gate, direction])
            pos = (pos + direction) % n
    events.sort(key=lambda row: (row[0], row[1]))
    result = {"gate_events": events}
    gauges = experiment.get("gauges", {})
    gauge_rows = []
    for t in gauges.get("times", []):
        for station in gauges.get("stations", []):
            gauge_rows.append([float(t), int(station), sarn[int(station) % n]])
    if gauge_rows:
        result["gauge"] = gauge_rows
    return result

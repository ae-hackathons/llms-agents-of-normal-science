def predict(experiment):
    n = int(experiment["stations"])
    sarn = [0.0] * n
    for dep in experiment.get("sarn", []):
        amount = float(dep["amount"])
        if "station" in dep:
            sarn[int(dep["station"]) % n] += amount
        else:
            a, b = int(dep["from"]), int(dep["to"])
            for j in range(a, b):
                sarn[j % n] += amount
    gates = set(int(g) for g in experiment.get("gates", []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for ki, kiv in enumerate(experiment.get("kivs", [])):
        pos = int(kiv["station"]) % n
        direction = int(kiv["direction"])
        t = 0.0
        while True:
            t += 1.0 / (1.0 + 0.0195 * sarn[pos])
            if t > duration:
                break
            gate = pos if direction == 1 else (pos - 1) % n
            if gate in gates:
                events.append([t, ki, gate, direction])
            pos = (pos + direction) % n
    events.sort(key=lambda row: (row[0], row[1], row[2]))
    return {"gate_events": events}

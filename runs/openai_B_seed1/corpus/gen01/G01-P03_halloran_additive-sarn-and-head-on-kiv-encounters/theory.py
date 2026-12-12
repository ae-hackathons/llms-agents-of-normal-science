def predict(experiment):
    n = experiment.get('stations', 1000000)
    if isinstance(n, dict):
        n = n.get('stations', 1000000)
    n = int(n)
    cells = [0.0] * n
    for item in experiment.get('sarn', []):
        amount = float(item.get('amount', 0.0))
        if 'station' in item:
            cells[int(item['station']) % n] += amount
        elif 'from' in item and 'to' in item:
            for s in range(int(item['from']), int(item['to'])):
                cells[s % n] += amount
    allowed = set(int(g) % n for g in experiment.get('gates', []))
    duration = float(experiment.get('duration', 0.0))
    events = []
    for k, kiv in enumerate(experiment.get('kivs', [])):
        pos = int(kiv['station']) % n
        direction = int(kiv['direction'])
        t = 0.0
        for _ in range(1000000):
            t += (1.0 + 0.03 * cells[pos]) ** (-0.7)
            if t > duration + 1e-12:
                break
            gate = pos if direction == 1 else (pos - 1) % n
            if gate in allowed:
                events.append([t, k, gate, direction])
            pos = (pos + direction) % n
    events.sort(key=lambda row: (row[0], row[1], row[2]))
    result = {'gate_events': events}
    request = experiment.get('gauges', {}) or {}
    gauges = []
    for t in request.get('times', []):
        for station in request.get('stations', []):
            s = int(station)
            gauges.append([float(t), s, cells[s % n]])
    if gauges:
        result['gauge'] = gauges
    return result
